"""LogicCoreLab ASMR short - Harmonograph. Two damped pendulums move one pen; the drawing builds up line by line
on dark paper. Incremental canvas, rendered in parallel chunks.  python3 video.py preview T | render"""
import math, os, sys, subprocess
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import W, H, S, P, FPS
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import curve as C
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out')
TOTAL = C.TOTAL; NF = int(round(TOTAL * FPS))
CX, CY, SC = 1080, 1900, 900          # 4K pixel space
INK = (226, 204, 156, 120); WET = (255, 236, 196, 235)
F_THIN = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraLight.otf'
F_LIGHT = '/usr/share/fonts/opentype/inter/InterDisplay-Light.otf'
_fc = {}
def font(p, sz):
    k = (p, int(sz * S))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, int(sz * S))
    return _fc[k]
def spaced(d, cx, y, s, f, fill, sp):
    tw = sum(d.textlength(c, font=f) for c in s) + P(sp) * (len(s) - 1); x = P(cx) - tw / 2
    for c in s: d.text((x, P(y)), c, font=f, fill=fill, anchor='ls'); x += d.textlength(c, font=f) + P(sp)
def spaced_a(im, cx, y, s, f, rgb, a, sp):
    """letter-spaced text with real alpha (PIL ignores fill alpha for text): draw on a band layer, then composite."""
    if a <= 2: return
    top, bot = P(y) - int(f.size * 1.05), P(y) + int(f.size * 0.35)
    band = Image.new('RGBA', (im.width, bot - top), (0, 0, 0, 0)); d = ImageDraw.Draw(band)
    tw = sum(d.textlength(c, font=f) for c in s) + P(sp) * (len(s) - 1); x = P(cx) - tw / 2
    for c in s: d.text((x, P(y) - top), c, font=f, fill=rgb + (255,), anchor='ls'); x += d.textlength(c, font=f) + P(sp)
    if a < 255: band.putalpha(band.getchannel('A').point(lambda v: v * a // 255))
    im.paste(band, (0, top), band)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def make_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - CX) / W, (yy - CY) / H * 0.75)
    v = 22 - 14 * np.clip(r / 0.6, 0, 1) ** 1.5
    g = np.random.default_rng(3).normal(0, 1.4, (H, W)).astype(np.float32)
    a = np.stack([v * 1.0 + g, v * 0.96 + g, v * 0.9 + g], -1)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
BG = make_bg()
def glow(rad, col):
    n = rad * 2 + 1; yy, xx = np.mgrid[0:n, 0:n] - rad; r = np.hypot(xx, yy) / rad
    a = np.clip(1 - r, 0, 1) ** 2.2
    im = np.zeros((n, n, 4), np.uint8); im[..., :3] = col; im[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(im)
GLOW = glow(P(40), (255, 226, 170)); CORE = glow(P(7), (255, 250, 235))
def pts(i0, i1):
    return list(zip((CX + SC * C.X_ALL[i0:i1 + 1]).tolist(), (CY + SC * C.Y_ALL[i0:i1 + 1]).tolist()))
def idx(t): return int(C.sim_time(t) / C.DS)
def draw_ink(canvas, i0, i1):
    if i1 > i0: ImageDraw.Draw(canvas, 'RGBA').line(pts(i0, i1), fill=INK, width=P(1.25), joint=None)
def overlay(canvas, t):
    im = canvas.copy(); d = ImageDraw.Draw(im, 'RGBA'); i = idx(t)
    pen = C.T0 - 0.2 < t < C.T1 + 0.3
    if pen and i > 0:
        j = max(0, i - int(0.35 / C.DS)); d.line(pts(j, i), fill=WET, width=P(1.6))
    if pen:
        x, y = CX + SC * C.X_ALL[i], CY + SC * C.Y_ALL[i]
        a = ease((t - (C.T0 - 0.6)) / 0.6) * (1 - ease((t - C.T1) / 0.5))
        for sp in (GLOW, CORE):
            s2 = sp.copy(); s2.putalpha(s2.getchannel('A').point(lambda v: int(v * a)))
            im.paste(s2, (int(x) - sp.width // 2, int(y) - sp.height // 2), s2)
    d = ImageDraw.Draw(im, 'RGBA')
    spaced_a(im, 540, 250, 'HARMONOGRAPH', font(F_THIN, 78), (240, 234, 222), 255, 14)
    la = ease((t - 0.4) / 0.8)
    spaced_a(im, 540, 335, 'TWO PENDULUMS  ·  ONE PEN', font(F_LIGHT, 34), (200, 190, 170), int(255 * la), 8)
    d.line([(P(500), P(372)), (P(580), P(372))], fill=(200, 190, 170, int(170 * la)), width=P(1.5))
    b1 = ease((t - 3.0) / 1.0) * (1 - ease((t - 30.0) / 0.8))
    spaced_a(im, 540, 1560, 'NOBODY IS DRAWING THIS', font(F_THIN, 40), (205, 196, 178), int(235 * b1), 8)
    spaced_a(im, 540, 1615, 'ONLY GRAVITY AND FRICTION', font(F_THIN, 40), (205, 196, 178), int(235 * b1), 8)
    b2 = ease((t - 31.4) / 1.0)
    spaced_a(im, 540, 1560, 'ONE CONTINUOUS LINE', font(F_THIN, 40), (225, 214, 192), int(245 * b2), 8)
    spaced_a(im, 540, 1615, f'{C.SIM / (2 * math.pi) * C.FY:.0f} SWINGS', font(F_THIN, 40), (205, 196, 178), int(235 * b2), 8)
    fo = 1 - ease((t - (TOTAL - 0.8)) / 0.8)
    if fo < 1: im = Image.blend(Image.new('RGB', im.size, (0, 0, 0)), im, fo)
    return im
def canvas_at(t):
    cv = BG.copy(); draw_ink(cv, 0, idx(t)); return cv
def chunk(args):
    k, f0, f1 = args
    path = os.path.join(OUT, f'chunk_{k}.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium',
                          '-crf', '16', '-threads', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path],
                         stdin=subprocess.PIPE)
    cv = canvas_at(f0 / FPS); last = idx(f0 / FPS)
    for f in range(f0, f1):
        t = f / FPS; i = idx(t); draw_ink(cv, last, i); last = i
        p.stdin.write(overlay(cv, t).tobytes())
        if f % 60 == 0: print('chunk', k, f, flush=True)
    p.stdin.close(); p.wait(); return path
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == 'info': print(TOTAL)
    elif sys.argv[1] == 'preview':
        for a in sys.argv[2:]:
            t = float(a); overlay(canvas_at(t), t).resize((540, 960), Image.LANCZOS).save(os.path.join(OUT, f'prev_{a}.jpg'), quality=90)
    else:
        nw = 3; b = [round(NF * k / nw) for k in range(nw + 1)]
        with Pool(nw) as pool: paths = pool.map(chunk, [(k, b[k], b[k + 1]) for k in range(nw)])
        with open(os.path.join(OUT, 'list.txt'), 'w') as fh: fh.writelines(f"file '{os.path.basename(x)}'\n" for x in paths)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', os.path.join(OUT, 'list.txt'), '-c', 'copy',
                        os.path.join(OUT, 'video_4k.mp4')], check=True)
        print('RENDER_OK', NF, 'frames')
