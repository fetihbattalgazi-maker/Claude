"""Baby sleep video visuals: a 60-second seamless night loop (moon with halo, twinkling stars, slow cloud wisps, drifting
warm light motes, dark hills). Every motion has a period that divides 60 s, so the loop repeats invisibly for 1 hour.
Drawn at 1920x1080 and upscaled to 4K.  python3 video.py preview T | frames"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out')
ASSETS = os.path.join(HERE, '..', '..', 'shorts', 'assets')
W, H = 1920, 1080; FPS = 24; LOOP = 60.0
rng = np.random.default_rng(12)
def build_static():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    top = np.array([5, 8, 22]); bot = np.array([22, 26, 52])
    img = top + (bot - top) * (y[..., None] ** 1.3)
    img = img + 0 * x[..., None]
    mx, my = 1480 / W, 250 / H
    d2 = ((x - mx) * W / H) ** 2 + (y - my) ** 2
    img += np.exp(-d2 / 0.06)[..., None] * np.array([40, 42, 50])   # wide moon halo
    img += np.exp(-d2 / 0.006)[..., None] * np.array([60, 58, 55])
    img += np.exp(-((y - 1.0) ** 2) / 0.02)[..., None] * np.array([18, 12, 10])  # faint warm horizon
    bg = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')
    # moon disc with subtle maria texture
    R = 78; n = 2 * R + 4; yy, xx = np.mgrid[0:n, 0:n]; dx = (xx - n / 2) / R; dy = (yy - n / 2) / R; dd = np.sqrt(dx * dx + dy * dy)
    tex = np.zeros((n, n))
    for _ in range(14):
        cx, cy, r = rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6), rng.uniform(0.12, 0.4)
        tex += np.exp(-((dx - cx) ** 2 + (dy - cy) ** 2) / (r * r)) * rng.uniform(0.04, 0.1)
    shade = 1 - 0.18 * np.clip(dx * 0.6 + dy * 0.3 + 0.2, 0, 1)
    col = np.stack([248 - 120 * tex, 240 - 120 * tex, 220 - 110 * tex], -1) * shade[..., None]
    a = np.clip((1 - dd) * R * 1.2, 0, 1) * 255
    moon = Image.fromarray(np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8), 'RGBA')
    bg.alpha_composite(moon, (1480 - n // 2, 250 - n // 2))
    # hills silhouettes (two layers)
    hills = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hills)
    for layer, (base, amp, col_) in enumerate([(880, 60, (14, 17, 34, 255)), (960, 45, (8, 10, 22, 255))]):
        pts = [(0, H)]
        for xi in range(0, W + 20, 20):
            yv = base - amp * (0.6 * math.sin(xi / 310 + layer * 2) + 0.4 * math.sin(xi / 130 + layer)) 
            pts.append((xi, yv))
        pts.append((W, H)); d.polygon(pts, fill=col_)
    # a few small tree silhouettes on the far hill
    for xi in [220, 260, 300, 1180, 1215, 1660, 1700, 1730]:
        yv = 880 - 60 * (0.6 * math.sin(xi / 310) + 0.4 * math.sin(xi / 130)) + 4
        h = rng.uniform(40, 70); d.polygon([(xi, yv - h), (xi - h * 0.28, yv + 2), (xi + h * 0.28, yv + 2)], fill=(14, 17, 34, 255))
    return bg, hills
def build_clouds():
    c = Image.new('RGBA', (W + 400, H), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    for _ in range(26):
        cx, cy = rng.uniform(0, W + 400), rng.uniform(120, 620); w, h = rng.uniform(250, 600), rng.uniform(30, 70)
        d.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=(150, 160, 200, int(rng.uniform(14, 30))))
    return c.filter(ImageFilter.GaussianBlur(28))
STARS = [(rng.uniform(0, W), rng.uniform(0, 820) ** 1.0, rng.uniform(0.5, 1.8), rng.integers(1, 6), rng.uniform(0, 2 * math.pi), rng.uniform(0.3, 1.0)) for _ in range(420)]
MOTES = [(rng.uniform(100, W - 100), rng.uniform(500, 1000), rng.uniform(40, 160), rng.integers(1, 3), rng.uniform(0, 2 * math.pi), rng.uniform(10, 20), rng.integers(1, 4)) for _ in range(34)]
logo = Image.open(os.path.join(ASSETS, 'logo_word.png')).convert('RGBA'); lw = 200; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
la = logo.getchannel('A').point(lambda v: int(v * 0.35)); logo.putalpha(la)
STATIC = None
def frame(t):
    global STATIC
    if STATIC is None: STATIC = build_static() + (build_clouds(),)
    bg, hills, clouds = STATIC
    fr = bg.copy(); d = ImageDraw.Draw(fr, 'RGBA')
    for (x, y, r, k, ph, b) in STARS:
        if math.hypot(x - 1480, y - 250) < 120: continue
        a = b * (0.55 + 0.45 * math.sin(2 * math.pi * k * t / LOOP + ph))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 238, 255, int(255 * a)))
    off = 200 + 160 * math.sin(2 * math.pi * t / LOOP)
    fr.alpha_composite(clouds, (int(-off), 0))
    # moon breathing glow
    g = 0.5 + 0.5 * math.sin(2 * math.pi * t / 12)
    gl = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    gd.ellipse([1480 / 4 - 40, 250 / 4 - 40, 1480 / 4 + 40, 250 / 4 + 40], fill=(255, 245, 220, int(18 + 14 * g)))
    for (x0, y0, rad, k, ph, sz, kk) in MOTES:
        a = 2 * math.pi * k * t / LOOP + ph
        x = x0 + rad * math.cos(a); y = y0 + rad * 0.5 * math.sin(a * 1.0)
        al = 0.5 + 0.5 * math.sin(2 * math.pi * kk * t / LOOP + ph * 2)
        gd.ellipse([x / 4 - sz / 4, y / 4 - sz / 4, x / 4 + sz / 4, y / 4 + sz / 4], fill=(255, 205, 140, int(170 * al)))
    fr.alpha_composite(gl.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR))
    fr.alpha_composite(hills)
    d = ImageDraw.Draw(fr, 'RGBA')
    for (x0, y0, rad, k, ph, sz, kk) in MOTES:
        a = 2 * math.pi * k * t / LOOP + ph; x = x0 + rad * math.cos(a); y = y0 + rad * 0.5 * math.sin(a)
        al = 0.5 + 0.5 * math.sin(2 * math.pi * kk * t / LOOP + ph * 2)
        d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=(255, 230, 190, int(220 * al)))
    fr.alpha_composite(logo, (W - lw - 40, H - logo.height - 30))
    return fr.convert('RGB')
def work(args):
    i0, i1 = args
    for i in range(i0, i1): frame(i / FPS).save(os.path.join(OUT, 'fr', f'{i:05d}.jpg'), quality=94)
if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        for t in sys.argv[2:]: frame(float(t)).save(os.path.join(OUT, f'prev_{t}.jpg'), quality=92)
    else:
        from multiprocessing import Pool
        os.makedirs(os.path.join(OUT, 'fr'), exist_ok=True); N = int(LOOP * FPS); k = 4
        with Pool(k) as p: p.map(work, [(N * j // 16, N * (j + 1) // 16) for j in range(16)])
        print('FRAMES_OK', N)
