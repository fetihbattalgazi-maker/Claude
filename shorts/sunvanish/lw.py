"""Landscape (16:9, 3840x2160) helpers for LogicCoreLab long videos. Design coords 1920x1080, P() scales x2.
Builds on engine.py (fonts, icons, txt, pill, easing). Photos: NASA (public domain) in ./img."""
import math, os, random, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import engine as E
E.W, E.H = 3840, 2160
from engine import P, clamp, prog, eo, eio, back, txt, pill, icon, load_icon, text_w, font, logo
from engine import CYAN, YEL, WHITE, RED, GREEN, DARK, GRAY, GOLD
W, H, S, FPS = 3840, 2160, 2, 30
DW, DH = 1920, 1080
ORANGE = (255, 150, 40); ICE = (180, 225, 255); DEEP = (6, 8, 22)

# ---------- background: deep space with fixed stars ----------
_BG = [None]
def make_bg():
    a = np.zeros((H // 4, W // 4, 3), np.float32)
    yy, xx = np.mgrid[0:H // 4, 0:W // 4]
    cx, cy = W // 8, H // 8
    r = np.sqrt(((xx - cx) / (W / 4)) ** 2 + ((yy - cy) / (H / 4)) ** 2)
    for k, c in enumerate((8, 10, 28)): a[..., k] = c * (1.2 - r) + 4
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)
    d = ImageDraw.Draw(im); rr = random.Random(3)
    for _ in range(900):
        x, y = rr.uniform(0, W), rr.uniform(0, H); s = rr.choice([1, 1, 1, 2, 2, 3]); b = rr.randint(70, 220)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(b, b, min(255, b + 25)))
    return im
def bg():
    if _BG[0] is None: _BG[0] = make_bg()
    return _BG[0].copy()

# ---------- photos with Ken-Burns camera ----------
_PH, _PC = {}, {}
def ph_load(name, crop=None, fx=None):
    """crop=(x0,y0,x1,y1) fractions; fx: fn(PIL)->PIL applied once."""
    key = (name, crop)
    if key not in _PH:
        im = Image.open(os.path.join(HERE, 'img', f'{name}.jpg')).convert('RGB')
        if crop: w, h = im.size; im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
        if fx: im = fx(im)
        _PH[key] = im
    return _PH[key]
def photo(fr, name, box, t=0.0, z0=1.0, z1=1.12, dur=8.0, pan=(0, 0), alpha=1.0, crop=None, fx=None, tint=None, radius=0, border=None):
    """Draw photo cover-fitted into box (design coords) with slow zoom z0->z1 over dur seconds, pan in fractions."""
    if alpha <= 0.01: return
    im = ph_load(name, crop, fx); x0, y0, x1, y1 = box; bw, bh = P(x1 - x0), P(y1 - y0)
    iw, ih = im.size; s = max(bw / iw, bh / ih)
    z = z0 + (z1 - z0) * eio(clamp(t / dur)); vw, vh = bw / (s * z), bh / (s * z)
    cxp = iw / 2 + pan[0] * iw * clamp(t / dur) * 0.5; cyp = ih / 2 + pan[1] * ih * clamp(t / dur) * 0.5
    cxp = min(max(cxp, vw / 2), iw - vw / 2); cyp = min(max(cyp, vh / 2), ih - vh / 2)
    out = im.resize((bw, bh), Image.BILINEAR, box=(cxp - vw / 2, cyp - vh / 2, cxp + vw / 2, cyp + vh / 2))
    if tint is not None:
        col, k = tint; out = Image.blend(out, Image.new('RGB', out.size, col), k)
    m = None
    if radius or alpha < 1:
        m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=P(radius), fill=int(255 * alpha))
    fr.paste(out, (P(x0), P(y0)), m)
    if border: ImageDraw.Draw(fr, 'RGBA').rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(radius), outline=border, width=P(4))
DISC_CROP = {'earth': (0.074, 0.074, 0.926, 0.926), 'moon': (0.077, 0.077, 0.924, 0.924)}
def disc(fr, name, cx, cy, r, alpha=1.0, crop=None, fx=None, rot=0.0):
    """round object photo (Earth/Moon/Sun) cut to a circle; source must be centred disc."""
    if r < 2 or alpha <= 0.01: return
    if crop is None: crop = DISC_CROP.get(name)
    im = ph_load(name, crop, fx); px = max(4, P(2 * r))
    key = (name, crop, px, round(rot, 1))
    if key not in _PC:
        if len(_PC) > 60: _PC.clear()
        a = im.rotate(rot, resample=Image.BILINEAR) if rot else im
        a = a.resize((px, px), Image.BILINEAR).convert('RGBA')
        m = Image.new('L', (px * 2, px * 2), 0); ImageDraw.Draw(m).ellipse([2, 2, px * 2 - 3, px * 2 - 3], fill=255)
        a.putalpha(m.resize((px, px), Image.LANCZOS)); _PC[key] = a
    a = _PC[key]; m = a.getchannel('A')
    if alpha < 1: m = m.point(lambda v: int(v * alpha))
    fr.paste(a, (P(cx) - px // 2, P(cy) - px // 2), m)
def glow(fr, cx, cy, r, col, a=1.0, spread=2.2):
    if a <= 0.01 or r < 1: return
    sz = int(P(r * spread * 2) / 4) + 2
    g = Image.new('L', (sz, sz), 0); ImageDraw.Draw(g).ellipse([sz * 0.5 - sz / (2 * spread), sz * 0.5 - sz / (2 * spread), sz * 0.5 + sz / (2 * spread), sz * 0.5 + sz / (2 * spread)], fill=255)
    g = g.filter(ImageFilter.GaussianBlur(sz / 9)).resize((sz * 4, sz * 4), Image.BILINEAR)
    g = g.point(lambda v: int(v * a))
    fr.paste(Image.new('RGB', g.size, col), (P(cx) - g.width // 2, P(cy) - g.height // 2), g)

def sun_fx(im):
    """colourise SDO 171A (blue) frame into a fiery orange Sun"""
    g = np.asarray(ImageOps.grayscale(im)).astype(np.float32) / 255.0
    g = np.clip(g * 1.6, 0, 1) ** 0.8
    lut = np.array([[20, 2, 0], [150, 30, 0], [235, 95, 10], [255, 170, 40], [255, 235, 150], [255, 255, 240]], np.float32)
    x = g * (len(lut) - 1); i = np.clip(x.astype(int), 0, len(lut) - 2); f = (x - i)[..., None]
    rgb = lut[i] * (1 - f) + lut[i + 1] * f
    # fill the disc so it is never dark (SDO 171 has dark coronal holes)
    h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w]; rr = np.sqrt((xx - w / 2) ** 2 + (yy - h / 2) ** 2) / (w * 0.39)
    inside = (rr < 1)[..., None]
    base = np.array([245, 120, 20], np.float32) * (1 - 0.35 * np.clip(rr, 0, 1) ** 2)[..., None]
    rgb = np.where(inside, np.maximum(rgb, base), rgb * 0.25)
    out = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    return out.crop((int(w * 0.105), int(h * 0.105), int(w * 0.895), int(h * 0.895)))
def sun(fr, cx, cy, r, a=1.0, t=0.0, red=0.0):
    if r < 1 or a <= 0.01: return
    glow(fr, cx, cy, r * (1.05 + 0.02 * math.sin(t * 2)), (255, 120 - int(60 * red), 20), a * 0.9, 2.6)
    fx = sun_fx if red <= 0 else None
    disc(fr, 'sun', cx, cy, r, a, fx=sun_fx, rot=(t * 2) % 360 if False else 0)
    if red > 0:
        d = ImageDraw.Draw(fr, 'RGBA'); d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=(200, 30, 10, int(170 * red * a)))

# ---------- 3D helpers ("Blender-style" camera moves) ----------
class Cam:
    def __init__(self, pos, yaw=0.0, pitch=0.0, f=900):
        self.pos = np.array(pos, float); self.yaw = yaw; self.pitch = pitch; self.f = f
    def proj(self, pts):
        p = np.asarray(pts, float) - self.pos
        cy, sy = math.cos(self.yaw), math.sin(self.yaw); cp, sp = math.cos(self.pitch), math.sin(self.pitch)
        x = p[..., 0] * cy - p[..., 2] * sy; z = p[..., 0] * sy + p[..., 2] * cy; y = p[..., 1]
        y2 = y * cp - z * sp; z2 = y * sp + z * cp
        zc = np.maximum(z2, 1e-3)
        return DW / 2 + self.f * x / zc, DH / 2 - self.f * y2 / zc, z2
_ST = np.random.default_rng(5).uniform([-3000, -1800, 0], [3000, 1800, 6000], (1400, 3))
def starfield(d, t, speed=600.0, a=1.0, col=(255, 255, 255)):
    """flying through stars: z decreases with time (wraps)"""
    pts = _ST.copy(); pts[:, 2] = (pts[:, 2] - t * speed) % 6000 + 1
    cam = Cam((0, 0, 0), f=800); x, y, z = cam.proj(pts)
    for k in range(len(pts)):
        if 0 < x[k] < DW and 0 < y[k] < DH:
            s = max(0.6, 5 * (1 - z[k] / 6000)); b = int(255 * a * min(1, (6000 - z[k]) / 3000))
            d.ellipse([P(x[k] - s), P(y[k] - s), P(x[k] + s), P(y[k] + s)], fill=col + (b,))
def grid3d(d, cam, dip=0.0, wave=None, a=1.0, n=26, ext=1300, col=(80, 150, 255)):
    """spacetime sheet: y = -dip*exp(-r^2/s^2); wave=(radius,amp) ripple ring"""
    A = int(170 * a); us = np.linspace(-ext, ext, 70)
    def hgt(X, Z):
        r = np.sqrt(X ** 2 + Z ** 2); h = -dip * np.exp(-(r / 260) ** 2)
        if wave: h = h + wave[1] * np.exp(-((r - wave[0]) / 60) ** 2)
        return h
    for k in range(n + 1):
        v = -ext + 2 * ext * k / n
        for X, Z in ((us, np.full_like(us, v)), (np.full_like(us, v), us)):
            pts = np.stack([X, hgt(X, Z), Z], -1); x, y, z = cam.proj(pts)
            seg = [(P(x[i]), P(y[i])) for i in range(len(us)) if z[i] > 20]
            if len(seg) > 1: d.line(seg, fill=col + (A,), width=P(2))

# ---------- text, HUD, subtitles ----------
def headline(d, s, t, t0, y=175, sz=66, col=WHITE, a=1.0):
    p = prog(t, t0, 0.4)
    if p > 0: txt(d, s, DW / 2, y, sz * back(p), col, a * min(1, p * 3), stroke=5, shadow=True)
HUD_DX = [0]
def hud(d, label, value, a=1.0, col=YEL):
    if a <= 0.01: return
    A = int(230 * a); dx = HUD_DX[0]
    d.rounded_rectangle([P(40 + dx), P(36), P(470 + dx), P(130)], radius=P(22), fill=(10, 12, 30, A), outline=col + (A,), width=P(3))
    txt(d, label, 255 + dx, 62, 24, GRAY, a); w_ = text_w(d, value, 40); txt(d, value, 255 + dx, 102, 40 * min(1, 400 / max(w_, 1)), col, a, stroke=2)
def watermark(fr):
    logo(fr, 'mark', 1800, 64, 46, 0.85);
def phrases(text, maxc=34):
    out, cur = [], []
    for x in text.split():
        if cur and len(' '.join(cur + [x])) > maxc: out.append(' '.join(cur)); cur = []
        cur.append(x)
    if cur: out.append(' '.join(cur))
    return out
def build_subs(EN, T, D):
    subs = []
    for i in EN:
        ps = phrases(EN[i]); tot = sum(len(p_) for p_ in ps); tt = T[i]
        for k, p_ in enumerate(ps):
            L = D[i] * len(p_) / tot; subs.append((tt, tt + L + (0.25 if k == len(ps) - 1 else 0), p_)); tt += L
    return subs
def draw_sub(d, subs, t, y=990, base=50):
    for (a, b, g) in subs:
        if a <= t < b:
            age = t - a; sc = 0.85 + 0.15 * eo(age / 0.12); al = min(1.0, age / 0.08 + 0.3)
            w = text_w(d, g, base); fit = min(1.0, 1700 / w) if w else 1
            tw = w * fit * sc
            d.rounded_rectangle([P(DW / 2 - tw / 2 - 26), P(y - 38), P(DW / 2 + tw / 2 + 26), P(y + 38)], radius=P(18), fill=(0, 0, 0, int(140 * al)))
            txt(d, g, DW / 2, y, base * fit * sc, WHITE, al, stroke=4, sfill=(0, 0, 0))
            return

# ---------- frame assembly + render ----------
def make_frame(scene_fns, starts, subs, trf=0.5, no_sub_after=None):
    def scene_abs(k, t):
        fr = bg(); d = ImageDraw.Draw(fr, 'RGBA'); r = scene_fns[k](fr, d, t)
        return r if isinstance(r, Image.Image) else fr
    def frame(t):
        k = max(i for i in range(len(starts)) if starts[i] <= t + 1e-9)
        fr = scene_abs(k, t); lt = t - starts[k]
        if k > 0 and lt < trf: fr = Image.blend(scene_abs(k - 1, starts[k] - 0.001), fr, eio(lt / trf))
        d = ImageDraw.Draw(fr, 'RGBA'); watermark(fr)
        if no_sub_after is None or t < no_sub_after: draw_sub(d, subs, t)
        return fr
    return frame
def encode_chunk(frame_fn, a, b, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium',
                          '-crf', '18', '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-g', '60', path], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(frame_fn(n / FPS).tobytes())
    p.stdin.close(); p.wait()
def cli(frame, total, here, workers=4):
    from multiprocessing import Process
    out = os.path.join(here, 'out'); os.makedirs(out, exist_ok=True); mode = sys.argv[1]
    if mode == 'preview':
        for ts in sys.argv[2:]: frame(float(ts)).resize((960, 540), Image.LANCZOS).save(os.path.join(out, f'prev_{ts}.jpg'), quality=88)
    elif mode == 'render':
        F = int(total * FPS); step = (F + workers - 1) // workers; ps = []
        for i in range(workers):
            p = Process(target=encode_chunk, args=(frame, i * step, min(F, (i + 1) * step), os.path.join(out, f'chunk_{i}.mp4'))); p.start(); ps.append(p)
        for p in ps: p.join()
        with open(os.path.join(out, 'list.txt'), 'w') as f:
            for i in range(workers): f.write(f"file 'chunk_{i}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', os.path.join(out, 'list.txt'), '-c', 'copy',
                        os.path.join(out, 'video_4k.mp4')], check=True)
        print('RENDER_OK', F, 'frames')
