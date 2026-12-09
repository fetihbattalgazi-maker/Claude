"""LogicCoreLab ASMR short - Bouncing ball in a circle: gravity + elastic bounces (sim.py), the ball grows 3 px per bounce
and every bounce plays a note (score.py). Ends when the ball fills the circle -> pop -> loop.  python3 video.py preview|render"""
import math, os, sys, colorsys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import sim
HERE = os.path.dirname(os.path.abspath(__file__))
DR = 3.0
FR, BN = sim.run(DR)
T_END = len(FR) / FPS; HOLD, POP, REST = 0.25, 0.8, 0.35
TOTAL = T_END + HOLD + POP + REST
CXY, R = sim.CXY, sim.R
BT = [b[0] for b in BN]
def hue(h, s=0.6, v=1.0):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, s, v); return (int(r * 255), int(g * 255), int(b * 255))
def nb(t):
    lo, hi = 0, len(BT)
    while lo < hi:
        m = (lo + hi) // 2
        if BT[m] <= t: lo = m + 1
        else: hi = m
    return lo
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(8 + 12 * f), int(8 + 6 * f), int(22 + 20 * f)))
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    cx, cy = CXY[0] * S / 8, CXY[1] * S / 8; rr = R * S / 8 * 1.25
    gd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(90, 70, 255, 55))
    g = g.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR)
    return Image.alpha_composite(bg.convert('RGBA'), g).convert('RGB')
def ring(d, x, y, r, col, a, w):
    d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=col + (int(255 * max(0, min(1, a))),), width=max(1, P(w)))
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy(); d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    i = min(len(FR) - 1, int(t * FPS)); n = nb(min(t, T_END))
    cx, cy = CXY
    # outer ring with glow, flashes on each bounce
    last = BT[n - 1] if n else -9; fl = max(0, 1 - (t - last) / 0.25) if t <= T_END + 0.05 else 0
    rc = hue(0.55 + n * 0.013, 0.35)
    for k, al in [(26, 0.10 + 0.25 * fl), (14, 0.25 + 0.35 * fl)]: ring(d, cx, cy, R + 4, rc, al, k)
    ring(d, cx, cy, R + 4, (240, 240, 255), 1, 7)
    if t <= T_END + HOLD:
        # trail of past outlines
        for j in range(40, 0, -2):
            k = i - j
            if k < 0: continue
            x, y, r = FR[k]; ring(d, x, y, r, hue(0.55 + nb(k / FPS) * 0.07), 0.55 * (1 - j / 41), 3)
        # contact ripples
        for b in BN[max(0, n - 6):n]:
            u = (t - b[0]) / 0.45
            if 0 <= u < 1:
                ring(d, b[1], b[2], 8 + 55 * u, (255, 255, 255), 0.55 * (1 - u), 3)
        x, y, r = FR[i]; col = hue(0.55 + n * 0.07)
        if t > T_END: x, y, r = cx, cy, R * 0.985
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=col + (255,))
        d.ellipse([P(x - r * 0.78), P(y - r * 0.82), P(x + r * 0.42), P(y + r * 0.38)], fill=(255, 255, 255, 46))
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=(255, 255, 255, 235), width=max(2, P(4)))
        if t > T_END:
            u = (t - T_END) / HOLD; d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], fill=(255, 255, 255, int(200 * u)))
    else:
        u = (t - T_END - HOLD) / POP
        if u < 1:
            rnd = random.Random(7)
            for k in range(140):
                a = rnd.uniform(0, 6.283); sp = rnd.uniform(0.3, 1.0); rr = R * (0.2 + 1.2 * sp * eo(min(1, u)))
                px, py = cx + rr * math.cos(a), cy + rr * math.sin(a) + 200 * u * u
                s = rnd.uniform(6, 16) * (1 - u)
                d.ellipse([P(px - s), P(py - s), P(px + s), P(py + s)], fill=hue(rnd.random()) + (int(255 * (1 - u)),))
            ring(d, cx, cy, R * (1 + 0.6 * eo(min(1, u))), (255, 255, 255), 1 - u, 10)
    # texts
    txt(d, 'WILL IT FILL', 540, 250, 86, WHITE, stroke=5, shadow=True)
    txt(d, 'THE CIRCLE?', 540, 345, 86, YEL, stroke=5, shadow=True)
    cnt = n if t <= T_END + HOLD else len(BN)
    txt(d, f'BOUNCES  {cnt}', 540, 1400, 64, WHITE, stroke=5, shadow=True)
    fill = (FR[i][2] / R) ** 2 if t <= T_END else 1.0
    d.rounded_rectangle([P(240), P(1470), P(840), P(1494)], radius=P(12), fill=(255, 255, 255, 40))
    d.rounded_rectangle([P(240), P(1470), P(240 + 600 * fill + 1), P(1494)], radius=P(12), fill=hue(0.55 + n * 0.07) + (235,))
    txt(d, f'{int(fill * 100)}% FULL', 540, 1545, 40, GRAY, stroke=3)
    if t > T_END: pill(d, 'IT FILLED IT!', 540, 1400 - 110, 52, GREEN, DARK, back(prog(t, T_END, 0.3)))
    return fr
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), len(BN))
    else: cli(frame, TOTAL, HERE)
