"""LogicCoreLab ASMR short - Sunflower spiral: 900 seeds placed one by one, each turned 137.5 deg (the golden angle) from the
last, at radius ~ sqrt(n) (Vogel's model, 1979). The packing that appears is a real sunflower head; at the end its Fibonacci
spirals (34 one way, 55 the other) are traced. No narration; each seed is a soft pluck (score.py).  python3 video.py ..."""
import math, os, sys, colorsys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
N = 900; GA = math.pi * (3 - math.sqrt(5)); CX, CY = 540, 880; C = 15.0
T0, T1, TOTAL = 0.6, 12.6, 18.0
def n_at(t): return int(N * clamp((t - T0) / (T1 - T0)) ** 1.5)
def t_of(n): return T0 + (T1 - T0) * (n / N) ** (1 / 1.5)
SEEDS = []
for n in range(N):
    r = C * math.sqrt(n + 0.5); a = n * GA
    f = (n / N) ** 0.6; rgb = colorsys.hsv_to_rgb(0.085 + 0.05 * f, 0.55 + 0.35 * f, 0.55 + 0.45 * f)
    SEEDS.append((CX + r * math.cos(a), CY + r * math.sin(a), 4.5 + 6.5 * math.sqrt(n / N), tuple(int(v * 255) for v in rgb), t_of(n)))
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(12 + 8 * f), int(11 + 6 * f), int(14 + 9 * f)))
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W // 8 * 0.1, H // 8 * 0.24, W // 8 * 0.9, H // 8 * 0.68], fill=(255, 180, 60, 26))
    g = g.filter(ImageFilter.GaussianBlur(28)).resize((W, H), Image.BILINEAR)
    return Image.alpha_composite(bg.convert('RGBA'), g)
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy(); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for (x, y, s, c, ts) in SEEDS:
        if t < ts: break
        u = clamp((t - ts) / 0.25); k = back(u) if u < 1 else 1.0; rr = s * k
        hl = math.exp(-(t - ts) / 0.18)
        cc = tuple(min(255, int(c[j] + (255 - c[j]) * 0.7 * hl)) for j in range(3))
        d.ellipse([P(x - rr), P(y - rr), P(x + rr), P(y + rr)], fill=cc + (255,))
        d.ellipse([P(x - rr * 0.45 - rr * 0.2), P(y - rr * 0.45 - rr * 0.2), P(x + rr * 0.45 - rr * 0.2), P(y + rr * 0.45 - rr * 0.2)], fill=(255, 240, 200, 60))
    for m, col, t0, t_out in ((34, (255, 214, 120), 13.3, 14.6), (55, (120, 220, 255), 15.0, 99)):
        u = prog(t, t0, 1.0); fa = 1 - prog(t, t_out, 0.4)
        if u <= 0 or fa <= 0: continue
        for k in range(m):
            pts = [(P(SEEDS[n][0]), P(SEEDS[n][1])) for n in range(k + 220 - (220 % m), N, m) if n < N]
            pts = pts[:max(2, int(len(pts) * eio(u)))]
            d.line(pts, fill=col + (int(210 * fa),), width=P(4))
    fr.alpha_composite(ov); d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    txt(d, 'ONE SIMPLE RULE', 540, 240, 78, WHITE, stroke=5, shadow=True)
    txt(d, 'TURN 137.5° EACH TIME', 540, 325, 60, GOLD, stroke=5, shadow=True)
    n = n_at(t)
    txt(d, f'SEEDS  {n:03d}', 540, 1430, 56, WHITE, 0.95, stroke=4)
    a = 1 - prog(t, 13.0, 0.3)
    if a > 0: txt(d, 'Watch what nature builds', 540, 1520, 40, GRAY, a, stroke=3)
    s1 = back(prog(t, 13.4, 0.4)); s2 = back(prog(t, 15.1, 0.4))
    if s1 > 0: pill(d, '34 SPIRALS THIS WAY', 540, 1520, 40, (255, 214, 120), DARK, s1)
    if s2 > 0: pill(d, '55 THE OTHER WAY', 540, 1600, 40, (120, 220, 255), DARK, s2)
    s3 = back(prog(t, 15.8, 0.4))
    if s3 > 0: txt(d, 'Fibonacci numbers. Just like a real sunflower.', 540, 1680, 32, WHITE, min(1, s3), stroke=3)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, N)
    else: cli(frame, TOTAL, HERE)
