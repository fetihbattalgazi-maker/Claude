"""LogicCoreLab ASMR short - Pendulum wave: 15 pendulums, pendulum k makes N_k = 20 + k full swings in GAMMA = 40 s
(lengths L = g / (2 pi f)^2, ~0.99 m .. 0.34 m). Snakes, 4/3/2-group patterns, then perfect re-sync at 40 s = seamless loop.
No narration; every pendulum rings its own note at its right turning point (score.py).  python3 video.py preview|render"""
import math, os, sys, colorsys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
import engine as _E
HERE = os.path.dirname(os.path.abspath(__file__))

GAMMA = 40.0; NP = 15; TH0 = 0.36; G = 9.81
FREQ = [(20 + k) / GAMMA for k in range(NP)]
LEN = [G / (2 * math.pi * f) ** 2 for f in FREQ]
ZS = [0.13 * k for k in range(NP)]
CX = 540
TOTAL = GAMMA
def hue(k):
    r, g, b = colorsys.hsv_to_rgb((0.55 + k / NP * 0.85) % 1.0, 0.55, 1.0); return (int(r * 255), int(g * 255), int(b * 255))
COLS = [hue(k) for k in range(NP)]
ROW0, ROWSTEP, AMP, PXM, TILT = 470, 60, 0.2, 1850, 70
def pos(k, t):
    """top-down view with slight tilt: row runs down the screen, bobs swing left-right (equal amplitude AMP m)"""
    L = LEN[k]; x = AMP * math.cos(2 * math.pi * FREQ[k] * t); y = math.sqrt(max(0, L * L - x * x))
    return CX + PXM * x, ROW0 + ROWSTEP * k + TILT * y, 1 - 0.25 * (L - 0.34)
def angle(k, t): return TH0 * math.cos(2 * math.pi * FREQ[k] * t)
_spr = {}
def sphere(col, px):
    key = (col, px)
    if key not in _spr:
        n = px * 3; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i in range(24, 0, -1):  # glow
            r = n / 2 * i / 24; a = int(70 * (1 - i / 24) ** 2)
            d.ellipse([n / 2 - r, n / 2 - r, n / 2 + r, n / 2 + r], fill=col + (a,))
        c = n / 2; R = px / 2
        for i in range(40, 0, -1):  # shaded ball, light from top-left
            f = i / 40; rr = R * f; ox, oy = -R * 0.35 * (1 - f), -R * 0.35 * (1 - f)
            sh = 0.45 + 0.55 * (1 - f) ** 0.7
            cc = tuple(min(255, int(col[j] * sh + 255 * max(0, (1 - f) - 0.75) * 2.2)) for j in range(3))
            d.ellipse([c + ox - rr, c + oy - rr, c + ox + rr, c + oy + rr], fill=cc + (255,))
        _spr[key] = im
    return _spr[key]
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; c = (int(10 + 14 * f), int(10 + 8 * f), int(28 + 22 * f)); d.rectangle([0, y, W, y + 4], fill=c)
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W // 8 * 0.05, H // 8 * 0.18, W // 8 * 0.95, H // 8 * 0.62], fill=(90, 80, 255, 60))
    g = g.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR)
    bg = Image.alpha_composite(bg.convert('RGBA'), g)
    d = ImageDraw.Draw(bg, 'RGBA')
    for k in range(NP):
        y = ROW0 + ROWSTEP * k
        d.line([(P(CX - PXM * AMP - 40), P(y + TILT * LEN[k])), (P(CX + PXM * AMP + 40), P(y + TILT * LEN[k]))], fill=(140, 150, 255, 18), width=P(2))
    return bg.convert('RGB')
PHR = [(10.0, '4 GROUPS'), (13.33, '3 GROUPS'), (20.0, '2 GROUPS'), (26.67, '3 GROUPS'), (30.0, '4 GROUPS')]
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy().convert('RGBA'); d = ImageDraw.Draw(fr, 'RGBA')
    watermark(d, fr)
    d.rounded_rectangle([P(CX - 9), P(ROW0 - 30), P(CX + 9), P(ROW0 + ROWSTEP * (NP - 1) + 30)], radius=P(9), fill=(200, 210, 240, 255))
    for k in range(NP):
        X, Y, sc = pos(k, t); py = ROW0 + ROWSTEP * k
        for j in range(18, 0, -1):
            q = pos(k, t - j * 0.009); r = 24 * q[2] * (1 - j * 0.04)
            d.ellipse([P(q[0] - r), P(q[1] - r), P(q[0] + r), P(q[1] + r)], fill=COLS[k] + (int(26 * (1 - j / 19)),))
        d.line([(P(CX), P(py)), (P(X), P(Y))], fill=(230, 235, 255, 170), width=P(2.5))
        d.ellipse([P(CX - 6), P(py - 6), P(CX + 6), P(py + 6)], fill=(240, 240, 255, 255))
        sp = sphere(COLS[k], int(P(54 * sc))); fr.alpha_composite(sp, (P(X) - sp.width // 2, P(Y) - sp.height // 2))
    d = ImageDraw.Draw(fr, 'RGBA')
    # hook title (visible on frame 0)
    txt(d, '15 PENDULUMS', 540, 250, 84, WHITE, stroke=5, shadow=True)
    txt(d, 'WAIT FOR THE SYNC', 540, 345, 70, YEL, stroke=5, shadow=True)
    # pattern labels
    for tc, lab in PHR:
        u = prog(t, tc - 0.6, 0.3) * (1 - prog(t, tc + 1.0, 0.4))
        if u > 0: pill(d, lab, 540, 1405, 50, CYAN, DARK, back(min(1, u * 1.05)) if u < 1 else 1.0)
    s = prog(t, GAMMA - 1.3, 0.35)
    if s > 0: pill(d, 'BACK IN SYNC', 540, 1405, 56, GREEN, DARK, back(s) * (1 + 0.05 * math.sin(t * 9)))
    # sync countdown bar
    rem = GAMMA - t; f = t / GAMMA
    d.rounded_rectangle([P(190), P(1490), P(890), P(1514)], radius=P(12), fill=(255, 255, 255, 40))
    d.rounded_rectangle([P(190), P(1490), P(190 + 700 * f + 1), P(1514)], radius=P(12), fill=YEL + (230,))
    txt(d, f'SYNC IN {rem:04.1f} s', 540, 1570, 46, WHITE, 0.9, stroke=4)
    txt(d, 'Each one swings a little faster than the one behind it', 540, 1640, 30, GRAY, 0.9)
    return fr.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, [round(l, 3) for l in LEN])
    else: cli(frame, TOTAL, HERE)
