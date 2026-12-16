"""Real-footage layout for LogicCoreLab shorts (public-domain NASA video etc.).
A rounded 1000x820 panel of sharp footage sits between the hook title and the subtitles; the full frame behind it is the
same footage, blurred and dimmed, so the vertical canvas is always filled.  Frames are pre-extracted with ffmpeg once into
<short>/frames/ (git-ignored) and looked up by time at render.
Segment = (src, t0, src_dur, out_dur, cx)  cx: horizontal crop centre as a fraction of source width (0.5 = centre),
or a tuple (cx, cy, zoom) for a tighter crop centred at (cx, cy)."""
import os, subprocess, glob, hashlib
from PIL import Image, ImageDraw, ImageFilter
from engine import P, FPS, W, H, txt, WHITE, GRAY, clamp

PX, PY, PW, PH = 40, 440, 1000, 820          # panel in design units
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_src')

def _probe(src):
    o = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                 '-of', 'csv=p=0', src]).decode().split(',')
    return int(o[0]), int(o[1])

def _extract(src, t0, sd, od, vf, outdir):
    os.makedirs(outdir, exist_ok=True)
    n = int(round(od * FPS))
    if len(glob.glob(os.path.join(outdir, '*.jpg'))) >= n: return
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0}', '-t', f'{sd + 0.2}', '-i', src, '-an', '-vf',
                    f'setpts={od / sd:.5f}*PTS,fps={FPS},{vf}', '-frames:v', str(n), '-q:v', '2',
                    os.path.join(outdir, '%05d.jpg')], check=True)

class Clip:
    """Sequence of segments played back to back."""
    def __init__(self, here, name, segs, total=None):
        """od=None on the last segment: fill up to `total` seconds. sd=None: real time (sd = od). sd may also be a
        speed factor given as a string like 'x0.6' (source seconds per output second)."""
        self.parts = []; t = 0.0
        fixed = sum(s[3] for s in segs if s[3] is not None)
        for k, (src, t0, sd, od, cx) in enumerate(segs):
            if od is None: od = (total or 0) - fixed + 0.15
            if sd is None: sd = od
            elif isinstance(sd, str): sd = od * float(sd[1:])
            src = os.path.join(SRC, src); sw, sh = _probe(src)
            cy, zk = 0.5, 1.0
            if isinstance(cx, tuple): cx, cy, zk = cx       # (cx, cy, zoom): tighter crop centred at (cx, cy)
            ch = int(sh / zk) // 2 * 2; y = int(clamp(cy * sh - ch / 2, 0, sh - ch))
            cw = min(sw, int(ch * PW / PH) // 2 * 2); x = int(clamp(cx * sw - cw / 2, 0, sw - cw))
            hz = hashlib.md5(repr((src, t0, round(sd, 3), round(od, 3), cx) if zk == 1.0 else (src, t0, round(sd, 3), round(od, 3), cx, cy, zk)).encode()).hexdigest()[:8]
            d1 = os.path.join(here, 'frames', f'{name}_{k}_{hz}'); d2 = d1 + '_bg'
            _extract(src, t0, sd, od, f'crop={cw}:{ch}:{x}:{y},scale={P(PW)}:{P(PH)}:flags=lanczos', d1)
            bw = int(sh * 9 / 16) // 2 * 2; bx = int(clamp(cx * sw - bw / 2, 0, sw - bw))
            _extract(src, t0, sd, od, f'crop={bw}:{sh}:{bx}:0,scale=270:480,gblur=sigma=9', d2)
            fs = sorted(glob.glob(os.path.join(d1, '*.jpg'))); bs = sorted(glob.glob(os.path.join(d2, '*.jpg')))
            self.parts.append((t, t + od, fs, bs)); t += od
        self.dur = t
    def frames(self, lt):
        for a, b, fs, bs in self.parts:
            if lt < b or (a, b, fs, bs) == self.parts[-1]:
                i = int(clamp((lt - a) * FPS, 0, len(fs) - 1)); return fs[i], bs[min(i, len(bs) - 1)]

_mask = None
def _panel_mask():
    global _mask
    if _mask is None:
        _mask = Image.new('L', (P(PW), P(PH)), 0)
        ImageDraw.Draw(_mask).rounded_rectangle([0, 0, P(PW) - 1, P(PH) - 1], radius=P(34), fill=255)
    return _mask

def show(fr, clip, lt, dim=0.55, credit='VIDEO: NASA', zoom=0.04):
    """Paint blurred full-frame background + sharp panel. Slow push-in (Ken Burns) by `zoom` over the clip."""
    f, b = clip.frames(lt)
    bg = Image.open(b).convert('RGB').resize((W, H), Image.BILINEAR)
    bg = Image.blend(bg, Image.new('RGB', (W, H), (6, 8, 22)), dim)
    fr.paste(bg, (0, 0))
    im = Image.open(f).convert('RGB')
    z = 1 + zoom * clamp(lt / max(clip.dur, 0.1))
    if z > 1.001:
        w, h = im.size; cw, ch = int(w / z), int(h / z)
        im = im.crop(((w - cw) // 2, (h - ch) // 2, (w - cw) // 2 + cw, (h - ch) // 2 + ch)).resize((w, h), Image.BILINEAR)
    d = ImageDraw.Draw(fr, 'RGBA')
    d.rounded_rectangle([P(PX) - P(6), P(PY) - P(6), P(PX + PW) + P(6), P(PY + PH) + P(6)], radius=P(40), fill=(255, 255, 255, 40))
    fr.paste(im, (P(PX), P(PY)), _panel_mask())
    if credit:
        txt(d, credit, PX + PW - 18, PY + PH - 22, 22, WHITE, 0.75, anchor='rm', stroke=2, sfill=(0, 0, 0))
    return d
