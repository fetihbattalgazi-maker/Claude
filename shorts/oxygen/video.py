"""LogicCoreLab EN short - Ocean phytoplankton make ~50% of Earth's oxygen (NOAA); Prochlorococcus (Chisholm et al. 1988).
Hook = 'one of your two breaths was made by the ocean'. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('lungs', '1fac1'), ('fish', '1f41f'), ('weed', '1f33f'), ('micro', '1f52c'), ('drop', '1f4a7'), ('sun', '2600'),
                   ('earth', '1f30d'), ('q', '2753'), ('wave', '1f30a')]:
    load_icon(name, code)

EN = {1: "Take two breaths. Scientists estimate that one of them was made by the ocean.",
      2: "Not by fish, and not mainly by seaweed, but by tiny drifting organisms called phytoplankton.",
      3: "They're so small that thousands of them can fit in a single drop of water.",
      4: "Like plants, they use sunlight to make food, and they release oxygen.",
      5: "Together, they produce about half of all the oxygen made on Earth.",
      6: "One of them, Prochlorococcus, wasn't discovered until the nineteen-eighties, and it may be the most abundant photosynthetic organism on the planet.",
      7: "So, every other breath? Thank the ocean. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "Not by fish, and not mainly by seaweed, but by tiny drifting|organisms called phytoplankton."
SUB[6] = "One of them, Prochlorococcus, wasn't discovered until the 1980s,|and it may be the most abundant photosynthetic organism on the planet."
SUB[7] = "So, every other breath? Thank the ocean.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
SEA = (14, 116, 144); SEA2 = (8, 70, 110); PHY = (74, 222, 128); O2C = (186, 230, 253); LAND = (132, 204, 22)
_r = random.Random(2)
CELLS = [(_r.uniform(0, 6.28), _r.uniform(0, 1), _r.uniform(6, 14), _r.choice([0, 1, 2])) for _ in range(120)]
def sea(d, t, y=900, a=1.0):
    A = int(255 * a)
    pts = [(P(x), P(y + 18 * math.sin(x / 90 + t * 2))) for x in range(0, 1081, 20)]
    d.polygon(pts + [(P(1080), P(1920)), (P(0), P(1920))], fill=SEA + (int(200 * a),))
    pts2 = [(P(x), P(y + 60 + 14 * math.sin(x / 70 - t * 1.6))) for x in range(0, 1081, 20)]
    d.polygon(pts2 + [(P(1080), P(1920)), (P(0), P(1920))], fill=SEA2 + (int(200 * a),))
def plank(d, x, y, r, kind, t, a=1.0):
    A = int(255 * a)
    if kind == 0: d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=PHY + (A,), outline=(220, 255, 220, A), width=P(2))
    elif kind == 1:
        d.ellipse([P(x - r * 1.6), P(y - r * 0.7), P(x + r * 1.6), P(y + r * 0.7)], fill=(250, 204, 21, A), outline=(255, 255, 200, A), width=P(2))
    else:
        for k in range(6):
            a2 = k * 1.047 + t; d.line([(P(x), P(y)), (P(x + r * 1.5 * math.cos(a2)), P(y + r * 1.5 * math.sin(a2)))], fill=(45, 212, 191, A), width=P(3))
        d.ellipse([P(x - r * 0.6), P(y - r * 0.6), P(x + r * 0.6), P(y + r * 0.6)], fill=(45, 212, 191, A))
def bubbles(d, t, x0, x1, ybot, a=1.0, n=14, label=False):
    for k in range(n):
        u = (t * 0.35 + k / n) % 1.0; x = x0 + (x1 - x0) * ((k * 0.618) % 1) + 15 * math.sin(t * 2 + k); y = ybot - 420 * u
        r = 16 + 6 * (k % 3); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=O2C + (int(230 * a * (1 - u)),), width=P(4))
        if label and k % 3 == 0: txt(d, 'O₂', x, y, 22, O2C, a * (1 - u))
def s1(fr, d, t):
    title(d, ['HALF YOUR BREATHS', 'COME FROM HERE'], t, sz=72, colors=[WHITE, CYAN])
    sea(d, t, 1000)
    b = 1 + 0.08 * math.sin(t * 2.2)
    icon(fr, 'lungs', 540, 720, 300 * b)
    for k, (x, lab) in enumerate([(300, '1'), (780, '2')]):
        s = back(prog(t, ev(1, 'two') - 0.3 + k * 0.4, 0.4))
        d.ellipse([P(x - 60 * s), P(560 - 60 * s), P(x + 60 * s), P(560 + 60 * s)], fill=(30, 40, 80, 230), outline=WHITE + (255,), width=P(4))
        txt(d, lab, x, 560, 60 * s, YEL if k else WHITE, stroke=3)
    s = prog(t, ev(1, 'ocean') - 0.3, 0.4)
    if s > 0:
        icon(fr, 'wave', 780, 1120, 150 * back(s)); d.line([(P(780), P(640)), (P(780), P(1030))], fill=YEL + (int(255 * s),), width=P(6))
    pill(d, 'MADE BY... WHAT?', 540, 1300, 50, YEL, DARK, back(prog(t, ev(1, 'made') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['NOT FISH.', 'NOT SEAWEED.'], t, t0=ST[1] + 0.05, colors=[WHITE, WHITE])
    sea(d, t, 640)
    for ic, x, key in [('fish', 300, 'fish'), ('weed', 780, 'seaweed')]:
        s = back(prog(t, ev(2, key) - 0.3, 0.4)); icon(fr, ic, x, 850, 200 * s)
        if prog(t, ev(2, key), 0.3) > 0:
            d.line([(P(x - 110), P(740)), (P(x + 110), P(960))], fill=RED + (255,), width=P(14)); d.line([(P(x + 110), P(740)), (P(x - 110), P(960))], fill=RED + (255,), width=P(14))
    n = int(40 * prog(t, ev(2, 'tiny') - 0.3, 1.0))
    for a, r, sz, kd in CELLS[:n]:
        plank(d, 120 + 840 * ((a / 6.28)), 1080 + 180 * r, sz, kd, t)
    pill(d, 'PHYTOPLANKTON', 540, 1320, 54, PHY, DARK, back(prog(t, ev(2, 'phytoplankton') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['THOUSANDS', 'IN ONE DROP'], t, t0=ST[2] + 0.05, colors=[PHY, WHITE])
    a = prog(t, ST[2] + 0.1, 0.4)
    cx, cy, R = 540, 820, 330 * back(a) if a < 1 else 330
    d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], fill=(20, 90, 130, int(220 * min(1, a))), outline=O2C + (int(255 * min(1, a)),), width=P(8))
    n = int(len(CELLS) * eo(prog(t, ev(3, 'thousands') - 0.3, 1.4)))
    for ang, r, sz, kd in CELLS[:n]:
        rr = (R - 30) * math.sqrt(r); plank(d, cx + rr * math.cos(ang + t * 0.1), cy + rr * math.sin(ang + t * 0.1), sz * 0.8, kd, t)
    icon(fr, 'micro', 900, 1120, 160 * back(prog(t, ev(3, 'small') - 0.3, 0.4)))
    icon(fr, 'drop', 180, 560, 120 * back(prog(t, ev(3, 'drop') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['SUNLIGHT IN,', 'OXYGEN OUT'], t, t0=ST[3] + 0.05, colors=[YEL, O2C])
    sea(d, t, 820)
    s = back(prog(t, ev(4, 'sunlight') - 0.3, 0.4)); icon(fr, 'sun', 200, 520, 170 * s * (1 + 0.04 * math.sin(t * 3)))
    if s > 0.3:
        for k in range(5):
            x = 300 + k * 140; d.line([(P(x - 60), P(560)), (P(x + 60), P(1150))], fill=(253, 224, 71, int(70 * min(1, s))), width=P(10))
    for k, (a, r, sz, kd) in enumerate(CELLS[:30]):
        plank(d, 120 + 840 * (a / 6.28), 950 + 300 * r, sz, kd, t)
    o = prog(t, ev(4, 'oxygen') - 0.4, 0.4)
    if o > 0: bubbles(d, t, 140, 940, 1250, o, 16, True)
    pill(d, 'PHOTOSYNTHESIS', 540, 1320, 50, PHY, DARK, back(prog(t, ev(4, 'plants') - 0.3, 0.4)))
def s5(fr, d, t):
    title(d, ['~50% OF', "EARTH'S OXYGEN"], t, t0=ST[4] + 0.05, colors=[CYAN, WHITE])
    cx, cy, R = 540, 820, 270; p = eo(prog(t, ev(5, 'half') - 0.4, 1.0))
    a = prog(t, ST[4] + 0.1, 0.3)
    d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], fill=LAND + (int(255 * a),))
    if p > 0: d.pieslice([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], -90, -90 + 180 * p, fill=CYAN + (255,))
    txt(d, 'OCEAN', cx + 130, cy, 44, DARK, p, stroke=0); txt(d, 'LAND', cx - 130, cy, 44, DARK, a, stroke=0)
    n = int(50 * p); txt(d, f'~{n}%', 540, 1180, 110, CYAN, prog(t, ev(5, 'half') - 0.4, 0.2), stroke=7, shadow=True)
def s6(fr, d, t):
    title(d, ['FOUND ONLY', 'IN THE 1980s'], t, t0=ST[5] + 0.05, colors=[WHITE, YEL])
    icon(fr, 'micro', 220, 640, 170 * back(prog(t, ST[5] + 0.1, 0.4)))
    s = back(prog(t, ev(6, 'prochlorococcus') - 0.3, 0.45))
    for k in range(5):
        a = k * 1.256 + t * 0.4; x = 640 + 150 * math.cos(a) * (k > 0); y = 760 + 150 * math.sin(a) * (k > 0)
        r = (90 if k == 0 else 40) * s
        d.ellipse([P(x - r), P(y - r * 0.9), P(x + r), P(y + r * 0.9)], fill=(34, 197, 94, 255), outline=(200, 255, 210, 255), width=P(4))
    pill(d, 'PROCHLOROCOCCUS', 540, 1020, 50, PHY, DARK, s)
    txt(d, '1980s', 540, 1130, 70 * back(prog(t, ev(6, 'eighties') - 0.3, 0.4)), YEL, stroke=5, shadow=True)
    pill(d, 'MAYBE THE MOST ABUNDANT PHOTOSYNTHESIZER', 540, 1250, 32, WHITE, DARK, back(prog(t, ev(6, 'abundant') - 0.3, 0.4)))
def s7(fr, d, t):
    sea(d, t, 1050)
    icon(fr, 'lungs', 540, 700, 280 * back(prog(t, ST[6] + 0.1, 0.4)) * (1 + 0.08 * math.sin(t * 2.2)))
    bubbles(d, t, 300, 780, 1100, prog(t, ST[6] + 0.2, 0.4), 10, True)
    txt(d, 'EVERY OTHER BREATH:', 540, 960, 62 * back(prog(t, ev(7, 'breath') - 0.3, 0.4)), WHITE, stroke=5, shadow=True)
    txt(d, 'THANK THE OCEAN', 540, 1050, 72 * back(prog(t, ev(7, 'thank') - 0.3, 0.4)), CYAN, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
