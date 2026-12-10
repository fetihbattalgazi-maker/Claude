"""LogicCoreLab ASMR short - Newton's cradle. Photoreal-ish chrome spheres (per-pixel environment reflection in numpy),
dark studio, glossy black base with reflections, thin typography. No narration.  python3 video.py preview|render"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import W, H, S, P, FPS, cli
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cradle as C
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = C.TOTAL
CX, BAR_Y, BASE_Y = 540.0, 600.0, 1205.0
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
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# ---------- chrome sphere sprite ----------
def env(rx, ry, rz):
    """studio environment: dark room, big top softbox, right strip light, left dim fill, floor"""
    c = np.full(rx.shape + (3,), 0.0)
    base = 0.09 + 0.09 * np.clip(ry + 0.2, 0, 1)
    c[:] = base[..., None] * np.array([0.9, 0.95, 1.1])
    top = np.exp(-((rx / 0.55) ** 6 + ((rz - 0.15) / 0.6) ** 6)) * (ry > 0.35)
    c += top[..., None] * np.array([1.0, 1.0, 1.0]) * 1.25
    strip = np.exp(-(((rx - 0.85) / 0.12) ** 4 + ((ry - 0.1) / 0.55) ** 6))
    c += strip[..., None] * np.array([0.95, 0.97, 1.0]) * 1.1
    fill = np.exp(-(((rx + 0.9) / 0.25) ** 2 + (ry / 0.5) ** 4))
    c += fill[..., None] * np.array([0.35, 0.45, 0.6]) * 0.6
    floor = (ry < -0.05) * (0.03 + 0.05 * np.exp(-((ry + 0.25) / 0.2) ** 2))
    c = np.where((ry < -0.05)[..., None], floor[..., None] * np.array([1, 1, 1.05]) + 0.6 * fill[..., None] * np.array([0.3, 0.4, 0.5]), c)
    hor = np.exp(-((ry + 0.05) / 0.04) ** 2) * 0.25
    c += hor[..., None]
    return c
def sphere_sprite(rpx):
    n = int(rpx * 2 + 4); ys, xs = np.mgrid[0:n, 0:n].astype(np.float64)
    x = (xs + 0.5 - n / 2) / rpx; y = -(ys + 0.5 - n / 2) / rpx
    rr = x * x + y * y; inside = rr <= 1.0; z = np.sqrt(np.clip(1 - rr, 0, 1))
    # reflection of view vector (0,0,1) about normal (x,y,z): r = 2 (n.v) n - v
    rx, ry, rz = 2 * z * x, 2 * z * y, 2 * z * z - 1
    col = env(rx, ry, rz)
    fres = 0.55 + 0.45 * (1 - z) ** 2
    col = col * (0.75 + 0.25 * fres[..., None]) * np.array([0.98, 0.99, 1.0])
    col = 1 - np.exp(-col * 1.6)  # tone map
    rgb = np.clip(col * 255, 0, 255).astype(np.uint8)
    d = np.sqrt(rr) * rpx; alpha = np.clip(rpx - d + 0.5, 0, 1)
    a = (alpha * 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([rgb, a]), 'RGBA'); return im
SPR = sphere_sprite(P(C.R)); SPR_REF = SPR.transpose(Image.FLIP_TOP_BOTTOM)

# ---------- static background ----------
def make_bg():
    ys = np.linspace(0, 1, H)[:, None]; xs = np.linspace(-1, 1, W)[None, :]
    g = 0.055 + 0.05 * np.exp(-((xs / 0.8) ** 2 + ((ys - 0.38) / 0.35) ** 2))
    img = np.dstack([g * 0.92, g * 0.95, g * 1.08]) * 255
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(im, 'RGBA')
    # glossy black base slab
    top, bot = BASE_Y, BASE_Y + 120; x0, x1 = 10, 1070
    d.polygon([(P(x0 + 40), P(top - 40)), (P(x1 - 40), P(top - 40)), (P(x1), P(top)), (P(x0), P(top))], fill=(14, 14, 18, 255))
    d.rectangle([P(x0), P(top), P(x1), P(bot)], fill=(8, 8, 11, 255))
    d.line([(P(x0), P(top)), (P(x1), P(top))], fill=(110, 115, 130, 255), width=P(2))
    d.line([(P(x0 + 40), P(top - 40)), (P(x1 - 40), P(top - 40))], fill=(60, 62, 72, 255), width=P(2))
    # chrome frame: posts + two top rails (front/back)
    for x in (44, 1036):
        for k, c in enumerate([(70, 72, 80), (200, 204, 214), (120, 124, 134)]):
            d.rectangle([P(x - 7 + k * 4), P(BAR_Y - 30), P(x - 3 + k * 4), P(top - 20)], fill=c + (255,))
    for y, sh in [(BAR_Y - 22, 0.7), (BAR_Y, 1.0)]:
        for k, c in enumerate([(90, 92, 100), (215, 218, 228), (130, 134, 144)]):
            cc = tuple(int(v * sh) for v in c)
            d.rectangle([P(37), P(y - 6 + k * 4), P(1043), P(y - 2 + k * 4)], fill=cc + (255,))
    return im
BG = make_bg()

def ball_pos(j, th):
    px = CX + (j - 2) * 2 * C.R
    return px, px + C.L * math.sin(th), BAR_Y + C.L * math.cos(th)
def frame(t):
    im = BG.copy(); d = ImageDraw.Draw(im, 'RGBA')
    a = C.angles(t)
    # fade between phases
    i, tau = C.phase_at(t); dur = C.PHASES[i][1]
    fade = min(ease(tau / C.XF), 1 - ease((tau - (dur - C.XF)) / C.XF))
    if i == 0: fade = max(fade, 1.0 if tau < 0.5 else fade)
    pos = [ball_pos(j, a[j]) for j in range(C.NB)]
    # shadows + reflections on the base top surface
    for px, bx, by in pos:
        h = (BASE_Y - 40) - by
        s = max(0.2, 1 - h / 400)
        d.ellipse([P(bx - C.R * 1.1 * s), P(BASE_Y - 26 - 7 * s), P(bx + C.R * 1.1 * s), P(BASE_Y - 26 + 7 * s)], fill=(0, 0, 0, int(150 * s)))
    refl = Image.new('RGBA', im.size, (0, 0, 0, 0))
    for px, bx, by in pos:
        ry = 2 * (BASE_Y - 40) - by + 2 * C.R
        refl.paste(SPR_REF, (P(bx) - SPR.width // 2, P(ry) - SPR.height // 2), SPR_REF)
    mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon([(P(80), P(BASE_Y - 40)), (P(1000), P(BASE_Y - 40)), (P(1040), P(BASE_Y)), (P(40), P(BASE_Y))], fill=70)
    ra = refl.getchannel('A').point(lambda v: v) ; m2 = Image.fromarray((np.asarray(ra, np.uint16) * np.asarray(mask, np.uint16) // 255).astype(np.uint8))
    im.paste(refl.convert('RGB'), (0, 0), m2)
    # strings (bifilar: front + back rail), then balls
    for px, bx, by in pos:
        tx, ty = bx - C.R * 0.0 + 0, by - C.R * 0.92
        d.line([(P(px), P(BAR_Y - 22)), (P(tx), P(ty))], fill=(150, 152, 160, 170), width=max(1, P(1.3)))
        d.line([(P(px), P(BAR_Y)), (P(tx), P(ty))], fill=(205, 208, 216, 220), width=max(1, P(1.6)))
        d.ellipse([P(tx - 5), P(ty - 5), P(tx + 5), P(ty + 5)], fill=(190, 192, 200, 255))
    for px, bx, by in pos:
        im.paste(SPR, (P(bx) - SPR.width // 2, P(by) - SPR.height // 2), SPR)
    d = ImageDraw.Draw(im, 'RGBA')
    # typography
    spaced(d, 540, 255, "NEWTON'S CRADLE", font(F_THIN, 76), (240, 242, 248, 255), 12)
    kind = C.PHASES[i][0]
    lab = {1: 'ONE IN  ·  ONE OUT', 2: 'TWO IN  ·  TWO OUT', 3: 'THREE IN  ·  THREE OUT', 'both': 'ONE FROM EACH SIDE'}[kind]
    la = min(ease((tau - 0.3) / 0.6), 1 - ease((tau - (dur - 1.0)) / 0.5))
    spaced(d, 540, 340, lab, font(F_LIGHT, 38), (200, 206, 220, int(255 * la)), 8)
    d.line([(P(500), P(378)), (P(580), P(378))], fill=(200, 206, 220, int(180 * la)), width=P(1.5))
    spaced(d, 540, 1470, 'MOMENTUM AND ENERGY', font(F_THIN, 40), (190, 196, 210, 230), 8)
    spaced(d, 540, 1525, 'ARE BOTH CONSERVED', font(F_THIN, 40), (190, 196, 210, 230), 8)
    if fade < 1:
        im = Image.blend(Image.new('RGB', im.size, (0, 0, 0)), im, max(0.0, fade))
    return im
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL)
    else: cli(frame, TOTAL, HERE)
