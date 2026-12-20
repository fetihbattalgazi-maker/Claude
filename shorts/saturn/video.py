"""LogicCoreLab EN short - Saturn could float on water. Mean density ~0.687 g/cm3 (NASA Saturn fact sheet), ~69% of
water; volume ~763 Earths, mass ~95 Earths; rings are mostly water ice (density ~0.92, would also float).
FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('earth', '1f30d'), ('drop', '1f4a7'), ('ice', '1f9ca'), ('ringed', '1fa90')]:
    load_icon(name, code)

EN = {1: "Saturn could float on water.",
      2: "It's mostly hydrogen and helium, so on average it's only about seventy percent as dense as water.",
      3: "About seven hundred sixty Earths could fit inside it, yet it's only ninety-five times heavier.",
      4: "So in a bathtub big enough, this giant would float... and so would its icy rings."}
SUB = dict(EN)
SUB[2] = "It's mostly hydrogen and helium,|so it's only about 70% as dense as water."
SUB[3] = "About 760 Earths could fit inside it,|yet it's only 95 times heavier."
SUB[4] = "So in a bathtub big enough, this giant would float...|and so would its icy rings."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
TAN = (226, 196, 140); BANDS = [(240, 214, 160), (200, 160, 100), (236, 206, 150), (190, 150, 95), (228, 198, 140), (205, 170, 110)]
WATER = (40, 130, 220)

def rings(d, cx, cy, r, half, a=1.0):
    """half='back' draws the upper half of the rings (behind the planet), 'front' the lower half."""
    rng = (180, 360) if half == 'back' else (0, 180)
    for k, (f, col, w) in enumerate([(1.45, (214, 190, 140), 14), (1.62, (236, 214, 170), 20), (1.82, (200, 176, 130), 12), (1.95, (180, 160, 120), 6)]):
        rx, ry = r * f * 1.05, r * f * 0.30
        d.arc([P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)], rng[0], rng[1], fill=col + (int(235 * a),), width=P(w))
def saturn(fr, cx, cy, r, t, a=1.0):
    d = ImageDraw.Draw(fr, 'RGBA'); rings(d, cx, cy, r, 'back', a)
    planet(fr, cx, cy, r, TAN, BANDS, rot=t * 0.8, alpha=a, glow=(255, 220, 150), glow_a=0.6)
    d = ImageDraw.Draw(fr, 'RGBA'); rings(d, cx, cy, r, 'front', a)
def water(d, top, t, x0=0, x1=1080, bot=1920, col=WATER, a=170):
    pts = [(P(x), P(top + 10 * math.sin(x / 70 + t * 2.4) + 5 * math.sin(x / 31 - t * 3.1))) for x in range(x0, x1 + 10, 10)]
    d.polygon(pts + [(P(x1), P(bot)), (P(x0), P(bot))], fill=col + (a,))
    d.line(pts, fill=(190, 230, 255, 220), width=P(5))
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    title(d, ['SATURN COULD', 'FLOAT ON WATER'], t, colors=[TAN, CYAN])
    y = 860 + 14 * math.sin(t * 2.2)
    saturn(fr, 540, y, 230, t)
    d = ImageDraw.Draw(fr, 'RGBA'); water(d, 930, t)
def s2(fr, d, t):
    title(d, ['LIGHTER THAN', 'WATER?!'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    for k, (lab, col, at) in enumerate([('H', (150, 200, 255), 'hydrogen'), ('He', (255, 170, 200), 'helium')]):
        s = back(prog(t, ev(2, at) - 0.3, 0.4)); x = 330 + k * 420
        if s > 0:
            d.ellipse([P(x - 70 * s), P(560 - 70 * s), P(x + 70 * s), P(560 + 70 * s)], fill=col + (255,), outline=WHITE + (255,), width=P(5))
            txt(d, lab, x, 560, 70 * s, DARK)
    base, Hmax = 1200, 460
    u = eo(prog(t, ev(2, 'average') - 0.3, 1.2))
    for x, val, col, lab, ic in [(330, 1.0, WATER, 'WATER', 'drop'), (750, 0.687, TAN, 'SATURN', 'ringed')]:
        h = Hmax * val * u
        d.rounded_rectangle([P(x - 95), P(base - Hmax - 10), P(x + 95), P(base)], radius=P(30), outline=(90, 110, 180, 255), width=P(5), fill=(15, 20, 50, 200))
        if h > 4: d.rounded_rectangle([P(x - 82), P(base - h), P(x + 82), P(base - 6)], radius=P(24), fill=col + (255,))
        icon(fr, ic, x, base + 75, 100)
        if u > 0: txt(d, f'{val * u:.2f}', x, base - h - 45, 56, WHITE, stroke=5, shadow=True)
    txt(d, 'g / cm³', 540, 690, 38, GRAY, alpha=u)
    pill(d, '≈ 70% OF WATER', 540, 1330, 50, CYAN, DARK, back(prog(t, ev(2, 'seventy') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['760 EARTHS', 'FIT INSIDE'], t, t0=ST[2] + 0.02, colors=[CYAN, WHITE])
    cx, cy, R = 540, 820, 330
    d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], fill=TAN + (60,), outline=TAN + (255,), width=P(6))
    n = round(760 * eo(prog(t, ev(3, 'seven') - 0.2, 2.2)))
    gold = 2.399963
    for k in range(n):
        rr = R * 0.95 * math.sqrt((k + 0.5) / 760); a = k * gold
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        d.ellipse([P(x - 9), P(y - 9), P(x + 9), P(y + 9)], fill=(60, 150, 255, 255))
    txt(d, f'{n}', cx, cy, 120, WHITE, stroke=7, shadow=True)
    s = back(prog(t, ev(3, 'ninety') - 0.3, 0.4))
    pill(d, 'BUT ONLY 95X THE MASS', 540, 1250, 50, YEL, DARK, s)
def s4(fr, d, t):
    title(d, ['IT WOULD', 'FLOAT'], t, t0=ST[3] + 0.02, colors=[WHITE, CYAN])
    # bathtub drawn in code
    tx0, tx1, ttop, tbot = 90, 990, 820, 1180
    d.rounded_rectangle([P(tx0), P(ttop), P(tx1), P(tbot)], radius=P(120), fill=(235, 240, 250, 255))
    d.rounded_rectangle([P(tx0 + 28), P(ttop + 10), P(tx1 - 28), P(tbot - 30)], radius=P(100), fill=(170, 190, 215, 255))
    for x in (220, 860): d.rounded_rectangle([P(x - 22), P(tbot - 10), P(x + 22), P(tbot + 60)], radius=P(14), fill=(200, 205, 215, 255))
    y = 800 + 12 * math.sin(t * 2.0)
    saturn(fr, 540, y, 150, t)
    for k, x in enumerate((240, 830)):
        s = back(prog(t, ev(4, 'rings') - 0.3 + k * 0.15, 0.4))
        if s > 0: icon(fr, 'ice', x, 880 + 8 * math.sin(t * 2.5 + k), 125 * s)
    d = ImageDraw.Draw(fr, 'RGBA'); water(d, 900, t, tx0 + 28, tx1 - 28, tbot - 30, (80, 170, 240), 150)
    d.rounded_rectangle([P(tx0 - 10), P(ttop - 14), P(tx1 + 10), P(ttop + 16)], radius=P(14), fill=(250, 252, 255, 255))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
