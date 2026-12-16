"""LogicCoreLab ASMR short - Kinetic sculpture: 225 chrome spheres hanging on threads, a slow orbiting camera, depth of
field and fog. The field morphs through six shapes (wave, diagonal, ripple, saddle, interference, dome) then falls flat.
3D projection + depth-sorted sprites, drawn in code. Sound in score.py.  python3 video.py preview T.. | render"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
N = 15; TOTAL = 32.0
gx, gz = np.meshgrid(np.arange(N) - (N - 1) / 2, np.arange(N) - (N - 1) / 2); gx = gx.ravel(); gz = gz.ravel()
rr = np.sqrt(gx ** 2 + gz ** 2)
def sh_flat(t): return np.zeros_like(gx)
def sh_wave(t): return 1.6 * np.sin(gx * 0.55 - t * 2.2)
def sh_diag(t): return 1.6 * np.sin((gx + gz) * 0.42 - t * 2.4)
def sh_ripple(t): return 1.8 * np.sin(rr * 0.75 - t * 2.6) * np.exp(-rr * 0.05)
def sh_saddle(t):
    a = t * 0.6; u = gx * math.cos(a) - gz * math.sin(a); v = gx * math.sin(a) + gz * math.cos(a); return (u * u - v * v) * 0.045
def sh_interf(t):
    r1 = np.sqrt((gx + 3.5) ** 2 + (gz + 2) ** 2); r2 = np.sqrt((gx - 3.5) ** 2 + (gz - 2) ** 2)
    return 1.0 * np.sin(r1 * 0.9 - t * 2.8) + 1.0 * np.sin(r2 * 0.9 - t * 2.8)
def sh_dome(t): return 3.8 * np.cos(np.clip(rr / 7.5, 0, 1) * math.pi / 2) - 1.4 + 0.15 * np.sin(rr * 1.2 - t * 3)
SEQ = [(0.0, sh_flat), (2.0, sh_wave), (7.0, sh_diag), (12.0, sh_ripple), (17.0, sh_saddle), (22.0, sh_interf), (26.5, sh_dome)]
NAMES = {sh_wave: 'WAVE', sh_diag: 'DIAGONAL', sh_ripple: 'RIPPLE', sh_saddle: 'SADDLE', sh_interf: 'INTERFERENCE', sh_dome: 'DOME'}
MORPH = 1.6
def heights(t):
    h = None
    for i, (ts, f) in enumerate(SEQ):
        if t < ts: break
        cur = f(t)
        if h is None: h = cur
        else:
            # morph sweeps outward from the centre so shapes 'ripple' into each other
            k = np.clip((t - ts) / MORPH - rr / 22, 0, 1); k = k * k * (3 - 2 * k); h = h * (1 - k) + cur * k
    if t > 30.0:  # final cascade to flat, row by row
        k = np.clip((t - 30.0) / 1.2 - (gz + 7) / 18, 0, 1); k = k * k * (3 - 2 * k); h = h * (1 - k)
    return h
def cam(t):
    az = 0.55 + t * 0.075; el = 0.62 - 0.1 * math.sin(t * 0.2); dist = 31.0
    return az, el, dist
def project(t, h):
    az, el, dist = cam(t)
    x = gx * math.cos(az) - gz * math.sin(az); z = gx * math.sin(az) + gz * math.cos(az); y = h
    # rotate by elevation (camera above, looking down)
    y2 = y * math.cos(el) + z * math.sin(el); z2 = -y * math.sin(el) + z * math.cos(el) + dist
    f = 1500.0; sx = 540 + f * x / z2; sy = 1080 - f * y2 / z2
    # thread anchor far above (y=+12)
    ya = 12.0; ya2 = ya * math.cos(el) + z * math.sin(el); za = -ya * math.sin(el) + z * math.cos(el) + dist
    ax = 540 + f * x / za; ay = 1080 - f * ya2 / za
    return sx, sy, z2, f / z2, ax, ay
BLURS = [0, 2, 4, 7, 11]
def chrome(rad, blur):
    n = int(rad * 2.6) + 4; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); c = n / 2
    yy, xx = np.mgrid[0:n, 0:n]; dx = (xx - c) / rad; dy = (yy - c) / rad; d2 = dx * dx + dy * dy; m = d2 <= 1
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    ry = dy * 1.0  # reflection: sky above (bright cool), floor below (dark warm), sharp horizon
    sky = np.clip(1 - (ry + 0.15) * 1.2, 0, 1)
    col = np.zeros((n, n, 3))
    hor = 1 / (1 + np.exp((ry - 0.08) * 28))
    top = np.stack([150 + 90 * sky, 165 + 80 * sky, 190 + 60 * sky], -1)
    bot = np.stack([40 + 25 * (1 - ry), 34 + 18 * (1 - ry), 32 + 14 * (1 - ry)], -1)
    col = top * hor[..., None] + bot * (1 - hor[..., None])
    rim = np.clip(1 - nz, 0, 1) ** 2.5; col = col * (1 - 0.55 * rim[..., None])
    spec = np.exp(-((dx + 0.35) ** 2 + (dy + 0.42) ** 2) / 0.012); col += 255 * spec[..., None] * np.array([1, 0.97, 0.9])
    warm = np.exp(-((dx - 0.45) ** 2 + (dy - 0.5) ** 2) / 0.05) * 0.6; col += warm[..., None] * np.array([255, 140, 60])
    a = np.where(m, 255, 0).astype(np.uint8)
    # antialias edge
    edge = np.clip((1 - np.sqrt(d2)) * rad * 1.5, 0, 1); a = (edge * 255).astype(np.uint8)
    arr = np.dstack([np.clip(col, 0, 255).astype(np.uint8), a]); im = Image.fromarray(arr, 'RGBA')
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur * S / 2))
    return im
CACHE = {}
def spr(px, b):
    key = (int(px), b)
    if key not in CACHE: CACHE[key] = chrome(max(3, int(px)), BLURS[b])
    return CACHE[key]
BGI = None
def make_bg():
    yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
    base = np.zeros((H, W, 3))
    g = 1 - yy
    base[..., 0] = 10 + 10 * g; base[..., 1] = 11 + 12 * g; base[..., 2] = 16 + 20 * g
    cone = np.exp(-(xx ** 2) / (0.12 + 0.5 * yy) ** 2) * np.clip(1.1 - yy, 0, 1) * 38   # volumetric light from above
    base += cone[..., None] * np.array([0.9, 0.95, 1.0])
    floor = np.exp(-((yy - 0.78) ** 2) / 0.01) * np.exp(-(xx ** 2) / 0.5) * 22; base += floor[..., None] * np.array([1, 0.8, 0.6])
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    h = heights(t); sx, sy, z, sc, ax, ay = project(t, h)
    fr = BGI.copy()
    order = np.argsort(-z)
    zf = np.median(z); zr = (z.max() - z.min()) / 2 + 1e-6
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in order:
        fog = np.clip((z[i] - zf) / zr, -1, 1)
        a = int(70 - 35 * fog)
        d.line([(P(ax[i]), P(ay[i])), (P(sx[i]), P(sy[i]))], fill=(200, 210, 230, a), width=max(1, int(P(1.2 * sc[i] / 80))))
    fr.alpha_composite(lay)
    for i in order:
        rad = 0.38 * sc[i] * S; dz = abs(z[i] - zf) / zr; b = min(4, int(dz * 4.5))
        im = spr(rad, b); fog = np.clip((z[i] - zf) / zr, 0, 1)
        if fog > 0.05:
            im = im.copy(); arr = np.array(im).astype(np.float32); arr[..., :3] = arr[..., :3] * (1 - 0.55 * fog) + np.array([22, 26, 36]) * 0.55 * fog
            im = Image.fromarray(arr.astype(np.uint8), 'RGBA')
        fr.alpha_composite(im, (int(P(sx[i]) - im.width / 2), int(P(sy[i]) - im.height / 2)))
    d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    a0 = 1 - prog(t, 4.0, 0.8)
    txt(d, '225 SPHERES', 540, 250, 78, WHITE, max(a0, 0), stroke=4, shadow=True)
    txt(d, 'ONE THREAD EACH', 540, 335, 48, (190, 205, 230), max(a0, 0), stroke=3)
    for i, (ts, f) in enumerate(SEQ[1:]):
        te = SEQ[i + 2][0] if i + 2 < len(SEQ) else 30.0
        if ts + 0.4 < t < te - 0.2:
            a = min(1, (t - ts - 0.4) / 0.5, (te - 0.2 - t) / 0.5)
            txt(d, NAMES[f], 540, 1720, 46, (215, 225, 240), a * 0.85, stroke=3)
            txt(d, f'{i + 1} / 6', 540, 1785, 32, (140, 150, 170), a * 0.8, stroke=2)
    if t > 30.4: txt(d, 'and... rest.', 540, 1740, 52, (215, 225, 240), prog(t, 30.4, 0.6), stroke=3)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL)
    else: cli(frame, TOTAL, HERE)
