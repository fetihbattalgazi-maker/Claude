"""LogicCoreLab relaxing long video (16:9 4K) - DRIFT: a quiet journey through real NASA / Hubble / Webb / Cassini images.
Slow Ken Burns moves, long crossfades, thin typography, ambient score (score.py). No narration.
python3 video.py info | preview t1 t2 ... | render"""
import os, sys, math, subprocess
from multiprocessing import Process
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, 'img'); OUT = os.path.join(HERE, 'out')
W, H, FPS = 3840, 2160, 30
F_THIN = '/usr/share/fonts/opentype/inter/InterDisplay-ExtraLight.otf'
F_LIGHT = '/usr/share/fonts/opentype/inter/InterDisplay-Light.otf'
SHOT, XF = 26.0, 4.0
# file, crop box (fractions), move: (zoom0, zoom1, (cx0, cy0), (cx1, cy1)) in crop-relative centre coords, title, sub
SHOTS = [
    ('iss040e062704.jpg', (0.0, 0.06, 1.0, 1.0), (1.0, 1.09, (0.5, 0.52), (0.52, 0.56)), 'Earth', 'From the International Space Station  ·  400 km up'),
    ('PIA06193.jpg', (0.0, 0.0, 1.0, 1.0), (1.18, 1.0, (0.5, 0.5), (0.5, 0.5)), 'Saturn', 'Cassini spacecraft  ·  1.4 billion km from the Sun'),
    ('carina_nebula.png', (0.0, 0.0, 1.0, 1.0), (1.0, 1.14, (0.5, 0.5), (0.58, 0.56)), 'The Cosmic Cliffs', 'Carina Nebula  ·  James Webb Space Telescope  ·  7,600 light-years'),
    ('GSFC_20171208_Archive_e000842.jpg', (0.0, 0.0, 1.0, 1.0), (1.0, 1.0, (0.5, 0.78), (0.5, 0.3)), 'Pillars of Creation', 'Eagle Nebula  ·  Hubble Space Telescope  ·  6,500 light-years'),
    ('GSFC_20171208_Archive_e002064.jpg', (0.0, 0.0, 1.0, 1.0), (1.0, 1.0, (0.5, 0.25), (0.5, 0.6)), 'Mystic Mountain', 'Carina Nebula  ·  Hubble Space Telescope  ·  7,500 light-years'),
    ('GSFC_20171208_Archive_e001955.jpg', (0.0, 0.0, 1.0, 1.0), (1.12, 1.0, (0.45, 0.5), (0.55, 0.5)), 'Lagoon Nebula', 'Hubble Space Telescope  ·  4,000 light-years'),
    ('GSFC_20171208_Archive_e001518.jpg', (0.0, 0.0, 1.0, 1.0), (1.0, 1.0, (0.5, 0.62), (0.5, 0.38)), 'Horsehead Nebula', 'Orion  ·  Hubble Space Telescope  ·  1,500 light-years'),
    ('PIA03606.jpg', (0.04, 0.04, 0.96, 0.96), (1.0, 1.0, (0.5, 0.35), (0.5, 0.62)), 'Crab Nebula', 'Remains of a star seen exploding in 1054  ·  6,500 light-years'),
    ('GSFC_20171208_Archive_e001925.jpg', (0.0, 0.0, 1.0, 1.0), (1.0, 1.0, (0.5, 0.33), (0.5, 0.58)), 'Whirlpool Galaxy', 'M51  ·  Hubble Space Telescope  ·  31 million light-years'),
    ('GSFC_20171208_Archive_e002154.jpg', (0.0, 0.0, 1.0, 1.0), (1.0, 1.16, (0.5, 0.5), (0.52, 0.5)), 'NGC 1300', 'Barred spiral galaxy  ·  Hubble Space Telescope  ·  69 million light-years'),
    ('GSFC_20171208_Archive_e001651.jpg', (0.0, 0.0, 1.0, 1.0), (1.0, 1.22, (0.5, 0.5), (0.5, 0.5)), 'Hubble eXtreme Deep Field', 'About 5,500 galaxies in a patch of sky smaller than the Moon'),
]
N = len(SHOTS); STEP = SHOT - XF; TOTAL = N * SHOT - (N - 1) * XF
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
_src = {}
def source(k):
    """crop to the shot's box, then scale so a 16:9 window at zoom 1 is >= 1.25x output on its short side"""
    if k not in _src:
        f, box, mv, *_ = SHOTS[k]
        im = Image.open(os.path.join(IMG, f)).convert('RGB'); w, h = im.size
        im = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
        w, h = im.size; s = max(W * 1.15 / w, H * 1.15 / h, 1.0) if w / h > W / H else max(W * 1.15 / w, 1.0)
        s = max(W * 1.15 / w, H * 1.15 / h)
        if s > 1: im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
        if len(_src) > 3: _src.clear()
        _src[k] = im
    return _src[k]
def shot_frame(k, u):
    im = source(k); w, h = im.size; _, _, (z0, z1, c0, c1), *_ = SHOTS[k]
    e = ease(u) * 0.6 + u * 0.4
    z = z0 + (z1 - z0) * e; cx = c0[0] + (c1[0] - c0[0]) * e; cy = c0[1] + (c1[1] - c0[1]) * e
    ww = min(w, h * W / H) / z; hh = ww * H / W
    x0 = min(max(cx * w - ww / 2, 0), w - ww); y0 = min(max(cy * h - hh / 2, 0), h - hh)
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + ww, y0 + hh))
_fc = {}
def font(path, sz):
    if (path, sz) not in _fc: _fc[(path, sz)] = ImageFont.truetype(path, sz)
    return _fc[(path, sz)]
def spaced(d, xy, s, f, fill, sp, anchor='l'):
    x, y = xy; tw = sum(d.textlength(c, font=f) for c in s) + sp * (len(s) - 1)
    if anchor == 'm': x -= tw / 2
    for c in s: d.text((x, y), c, font=f, fill=fill, anchor='ls'); x += d.textlength(c, font=f) + sp
VIG = None
def vignette():
    global VIG
    if VIG is None:
        m = Image.new('L', (W // 8, H // 8), 0); d = ImageDraw.Draw(m)
        d.ellipse([-W // 8 * 0.15, -H // 8 * 0.25, W // 8 * 1.15, H // 8 * 1.25], fill=255)
        m = m.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR)
        v = Image.eval(m, lambda v: int(255 - v * 0.55 - 255 * 0.45))  # alpha of black overlay
        g = Image.new('L', (1, H // 8)); g.putdata([int(150 * max(0, (y / (H // 8) - 0.62) / 0.38) ** 1.5) for y in range(H // 8)])
        g = g.resize((W, H), Image.BILINEAR)
        VIG = Image.eval(Image.merge('RGB', (v, g, g)).convert('L'), lambda x: x) if False else Image.composite(Image.new('L', (W, H), 255), v, Image.eval(g, lambda x: 0)) 
        from PIL import ImageChops
        VIG = ImageChops.lighter(v, g)
    return VIG
LOGO = None
def frame(t):
    k = min(N - 1, int(t // STEP)); u0 = t - k * STEP
    im = shot_frame(k, u0 / SHOT)
    if k > 0 and u0 < XF:
        prev = shot_frame(k - 1, (u0 + STEP) / SHOT); im = Image.blend(prev, im, ease(u0 / XF))
    blk = Image.new('RGB', (W, H), (0, 0, 0)); im = Image.composite(blk, im, vignette())
    d = ImageDraw.Draw(im, 'RGBA')
    # caption (lower left), fades in 3 s after the cut, out 3 s before the next crossfade
    a = ease((u0 - 3.0) / 2.0) * (1 - ease((u0 - (STEP - 3.5)) / 2.0)) if k < N - 1 else ease((u0 - 3.0) / 2.0) * (1 - ease((u0 - 14) / 2))
    if k == 0: a *= ease((t - 9.0) / 2.0)
    dk = 0.38 * ease((t - 0.5) / 1.5) * (1 - ease((t - 7.5) / 2.0))
    if dk > 0: im = Image.blend(im, blk, dk); d = ImageDraw.Draw(im, 'RGBA')
    if a > 0.01:
        A = int(255 * a); x0, y0 = 220, 1880
        d.line([(x0, y0 - 150), (x0 + 120, y0 - 150)], fill=(255, 255, 255, int(A * 0.7)), width=3)
        spaced(d, (x0, y0 - 52), SHOTS[k][3].upper(), font(F_LIGHT, 84), (255, 255, 255, A), 10)
        d.text((x0, y0 + 30), SHOTS[k][4], font=font(F_THIN, 46), fill=(225, 230, 240, int(A * 0.9)), anchor='ls')
    # intro title
    ai = ease((t - 1.0) / 2.5) * (1 - ease((t - 7.0) / 2.0))
    if ai > 0.01:
        spaced(d, (W / 2, H / 2), 'DRIFT', font(F_THIN, 230), (255, 255, 255, int(255 * ai)), 60, 'm')
        spaced(d, (W / 2, H / 2 + 130), 'A QUIET JOURNEY THROUGH REAL IMAGES OF SPACE', font(F_THIN, 46), (230, 235, 245, int(230 * ai)), 12, 'm')
    # outro line + wordmark
    if k == N - 1:
        ao = ease((u0 - 14.5) / 2.5) * (1 - ease((t - (TOTAL - 2.5)) / 2.0))
        if ao > 0.01:
            spaced(d, (W / 2, H / 2 - 20), 'ALMOST EVERY POINT OF LIGHT HERE IS A GALAXY', font(F_THIN, 72), (255, 255, 255, int(255 * ao)), 14, 'm')
            global LOGO
            if LOGO is None:
                LOGO = Image.open(os.path.join(os.path.dirname(HERE), 'assets', 'logo.png')).convert('RGBA'); s = 520 / LOGO.width
                LOGO = LOGO.resize((520, int(LOGO.height * s)), Image.LANCZOS)
            lg = LOGO.copy(); lg.putalpha(Image.eval(lg.getchannel('A'), lambda v: int(v * ao * 0.9)))
            im.paste(lg, (W // 2 - lg.width // 2, H // 2 + 90), lg)
    fo = ease((t - (TOTAL - 2.5)) / 2.5) if t > TOTAL - 2.5 else 0
    fi = 1 - ease(t / 1.5)
    f = max(fo, fi)
    if f > 0: im = Image.blend(im, blk, f)
    return im
def encode(a, b, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
                          '-threads', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', path], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait()
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); mode = sys.argv[1]
    if mode == 'info': print(round(TOTAL, 1), 's', N, 'shots')
    elif mode == 'preview':
        for ts in sys.argv[2:]: frame(float(ts)).resize((960, 540), Image.LANCZOS).save(os.path.join(OUT, f'prev_{ts}.jpg'), quality=88)
    elif mode == 'render':
        F = int(TOTAL * FPS); nw = 4; step = (F + nw - 1) // nw; ps = []
        for i in range(nw):
            p = Process(target=encode, args=(i * step, min(F, (i + 1) * step), os.path.join(OUT, f'chunk_{i}.mp4'))); p.start(); ps.append(p)
        for p in ps: p.join()
        with open(os.path.join(OUT, 'list.txt'), 'w') as f:
            for i in range(nw): f.write(f"file 'chunk_{i}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', os.path.join(OUT, 'list.txt'), '-c', 'copy', os.path.join(OUT, 'video_4k.mp4')], check=True)
        print('RENDER_OK', F, 'frames')
