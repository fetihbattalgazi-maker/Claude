"""LogicCoreLab ASMR short - 'Every bounce = +1 ball': one ball in a ring; every wall hit spawns a new ball, until 500.
Exponential growth you can hear: every hit rings a pentatonic note chosen by where it lands on the ring (score.py).
No narration.  python3 video.py preview T.. | render"""
import math, os, sys, colorsys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
from sim import *
HERE = os.path.dirname(os.path.abspath(__file__))
def col(k):
    r, g, b = colorsys.hsv_to_rgb((0.11 + 0.42 * min(1, k / CAP)) % 1, 0.55, 1.0); return (int(r * 255), int(g * 255), int(b * 255))
_spr = {}
def dot(c):
    if c not in _spr:
        n = P(BR * 4); im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); m = n / 2
        for i in range(14, 0, -1):
            rr = n / 2 * i / 14; d.ellipse([m - rr, m - rr, m + rr, m + rr], fill=c + (int(60 * (1 - i / 14) ** 2),))
        rr = P(BR); d.ellipse([m - rr, m - rr, m + rr, m + rr], fill=c + (255,))
        rr = P(BR * 0.45); d.ellipse([m - rr - P(2), m - rr - P(2), m + rr - P(2), m + rr - P(2)], fill=(255, 255, 255, 150))
        _spr[c] = im
    return _spr[c]
COLS = [col(k) for k in range(0, CAP, 10)]
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(10 + 8 * f), int(11 + 8 * f), int(20 + 14 * f)))
    return bg.convert('RGBA')
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fi = min(len(FR_POS) - 1, int(round(t * FPS))); ps = FR_POS[fi]; n = FR_N[fi]
    fr = BGI.copy()
    # ring flash from recent hits
    rec = [e for e in EVENTS[-4000:] if t - 0.25 < e[0] <= t] if n > 1 else [e for e in EVENTS if t - 0.25 < e[0] <= t]
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    gl = min(1.0, len(rec) / 25)
    d.ellipse([P(CX - RING - 6), P(CY - RING - 6), P(CX + RING + 6), P(CY + RING + 6)], outline=(255, 255, 255, int(110 + 120 * gl)), width=P(5))
    for (te, a, _) in rec[-60:]:
        u = 1 - (t - te) / 0.25; x, y = CX + RING * math.cos(a), CY + RING * math.sin(a)
        d.arc([P(CX - RING - 6), P(CY - RING - 6), P(CX + RING + 6), P(CY + RING + 6)], math.degrees(a) - 9, math.degrees(a) + 9, fill=(255, 236, 180, int(255 * u)), width=P(9))
    fr.alpha_composite(ov)
    for k in range(n):
        sp = dot(COLS[min(len(COLS) - 1, k // 10)]); x, y = ps[k]
        fr.alpha_composite(sp, (P(x) - sp.width // 2, P(y) - sp.height // 2))
    d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    txt(d, 'EVERY BOUNCE', 540, 240, 82, WHITE, stroke=5, shadow=True)
    txt(d, '= +1 BALL', 540, 330, 70, GOLD, stroke=5, shadow=True)
    txt(d, f'{n}', 540, 1420, 120, GOLD if n >= CAP else WHITE, stroke=7, shadow=True)
    txt(d, 'BALLS', 540, 1510, 40, GRAY, stroke=3)
    s = back(prog(t, T_CAP + 0.3, 0.45))
    if s > 0: pill(d, 'FROM 1 TO 500 IN SECONDS', 540, 1610, 44, GOLD, DARK, s)
    else: txt(d, 'Wait for 500...', 540, 1610, 44, WHITE, 0.85, stroke=3)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, T_CAP, len(EVENTS))
    else: cli(frame, TOTAL, HERE)
