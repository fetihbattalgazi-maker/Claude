"""LogicCoreLab EN short - More trees on Earth (~3.04 trillion, Crowther et al., Nature 2015) than stars in the Milky Way
(~100-400 billion). 4K vertical, logo watermark + subscribe-bar end card. python3 video.py info | preview | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('tree', '1f333'), ('galaxy', '1f30c'), ('sat', '1f6f0'), ('globe', '1f30e'), ('axe', '1fa93'), ('star', '2b50')]:
    load_icon(name, code)

EN = {1: "There are more trees on Earth than stars in our galaxy.",
      2: "In twenty fifteen, scientists combined over four hundred thousand forest counts with satellite images.",
      3: "Their answer: about three trillion trees.",
      4: "Our Milky Way has somewhere between one hundred and four hundred billion stars.",
      5: "That was over four hundred trees per person. But before humans started cutting, there were nearly twice as many.",
      6: "Look up at the stars tonight, then look around. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "In 2015, scientists combined over 400,000 forest counts|with satellite images."
SUB[4] = "Our Milky Way has somewhere between|100 and 400 billion stars."
SUB[5] = "That was over 400 trees per person. But before humans|started cutting, there were nearly twice as many."
SUB[6] = "Look up at the stars tonight, then look around.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[6] + D[6] + 0.45
LEAF = (74, 222, 128); STARC = (253, 230, 138)
_r = random.Random(3)
STARS = [(_r.uniform(40, 1040), _r.uniform(420, 820), _r.uniform(2, 7), _r.uniform(0, 6.28)) for _ in range(140)]
PLOTS = [(_r.uniform(0, 6.28), _r.uniform(0.15, 0.95)) for _ in range(70)]

def stars(d, t, y0=420, y1=820, a=1.0, n=140):
    for x, y, r, ph in STARS[:n]:
        yy = y0 + (y - 420) * (y1 - y0) / 400; tw = 0.5 + 0.5 * math.sin(t * 3 + ph)
        d.ellipse([P(x - r), P(yy - r), P(x + r), P(yy + r)], fill=STARC + (int(255 * a * (0.4 + 0.6 * tw)),))
def forest(fr, t, y, n, size, a=1.0, x0=80, x1=1000):
    for k in range(n):
        x = x0 + (x1 - x0) * (k + 0.5) / n
        icon(fr, 'tree', x, y + 8 * math.sin(t * 2 + k), size * (0.85 + 0.15 * ((k * 7) % 5) / 4), alpha=a)
def s1(fr, d, t):
    title(d, ['MORE TREES THAN', 'STARS IN OUR GALAXY'], t, sz=74, colors=[LEAF, STARC])
    stars(d, t, 430, 800)
    icon(fr, 'galaxy', 540, 600, 200 * (1 + 0.04 * math.sin(t * 2)))
    txt(d, 'VS', 540, 880, 70, WHITE, stroke=5, shadow=True)
    forest(fr, t, 1080, 7, 170); forest(fr, t, 1210, 8, 150)
def s2(fr, d, t):
    title(d, ['HOW DO YOU', 'COUNT TREES?'], t, t0=ST[1] + 0.05, colors=[WHITE, LEAF])
    s = back(prog(t, ST[1] + 0.1, 0.45)); icon(fr, 'globe', 540, 820, 420 * s)
    ang = t * 1.2; icon(fr, 'sat', 540 + 330 * math.cos(ang), 820 + 120 * math.sin(ang), 130 * s)
    n = int(len(PLOTS) * eo(prog(t, ev(2, 'four') - 0.3, 1.5)))
    for a, r in PLOTS[:n]:
        x = 540 + 190 * r * math.cos(a); y = 820 + 190 * r * math.sin(a)
        d.ellipse([P(x - 9), P(y - 9), P(x + 9), P(y + 9)], fill=LEAF + (255,), outline=WHITE + (255,), width=P(2))
    c = int(400000 * eo(prog(t, ev(2, 'four') - 0.3, 1.5)))
    txt(d, f'{c:,}+ FOREST COUNTS', 540, 1150, 56, LEAF, prog(t, ev(2, 'four') - 0.3, 0.2), stroke=5, shadow=True)
    pill(d, '+ SATELLITE IMAGES', 540, 1250, 44, CYAN, DARK, back(prog(t, ev(2, 'satellite') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['THE ANSWER'], t, t0=ST[2] + 0.05, colors=[YEL])
    p = eo(prog(t, ev(3, 'three') - 0.3, 1.2))
    rows = int(5 * p + 0.999)
    for r in range(rows):
        cols = 8 if r < rows - 1 or p >= 1 else max(1, int(8 * (5 * p - r)))
        forest(fr, t, 500 + r * 120, cols, 110, x0=80, x1=80 + 920 * cols / 8)
    txt(d, f'{int(3.04e12 * p):,}', 540, 1180, 80, LEAF, prog(t, ev(3, 'three') - 0.3, 0.2), stroke=6, shadow=True)
    pill(d, '≈ 3 TRILLION TREES', 540, 1280, 50, LEAF, DARK, back(prog(t, ev(3, 'trillion') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['3 TRILLION', 'VS 400 BILLION'], t, t0=ST[3] + 0.05, colors=[LEAF, STARC])
    base, full = 1180, 620
    a = prog(t, ST[3] + 0.1, 0.3)
    hs = full * 0.4 / 3.04 * eo(prog(t, ev(4, 'hundred') - 0.3, 0.8)); ht = full * eo(prog(t, ST[3] + 0.2, 0.9))
    d.rounded_rectangle([P(220), P(base - hs), P(460), P(base)], radius=P(16), fill=STARC + (255,))
    d.rounded_rectangle([P(620), P(base - ht), P(860), P(base)], radius=P(16), fill=LEAF + (255,))
    icon(fr, 'star', 340, base - hs - 70, 90 * a)
    icon(fr, 'tree', 740, base - ht - 70, 120 * a)
    txt(d, 'STARS', 340, base + 45, 44, STARC, a, stroke=3); txt(d, 'TREES', 740, base + 45, 44, LEAF, a, stroke=3)
    txt(d, '100–400 B', 340, base - hs - 170, 44, WHITE, prog(t, ev(4, 'hundred') - 0.2, 0.3), stroke=3)
    pill(d, 'UP TO 30× MORE TREES', 540, 1300, 46, LEAF, DARK, back(prog(t, ev(4, 'stars') - 0.1, 0.4)))
def s5(fr, d, t):
    title(d, ['400+ TREES', 'PER PERSON'], t, t0=ST[4] + 0.05, colors=[LEAF, WHITE])
    s = back(prog(t, ST[4] + 0.1, 0.4)); person(d, 540, 640, 150 * s, CYAN)
    n = int(24 * eo(prog(t, ev(5, 'four') - 0.3, 1.0)))
    for k in range(n):
        a = k / 24 * 6.283; icon(fr, 'tree', 540 + 230 * math.cos(a), 640 + 170 * math.sin(a), 64)
    b = prog(t, ev(5, 'before') - 0.3, 0.4)
    if b > 0:
        base, full = 1230, 300
        for x, lab, f, col in [(330, 'BEFORE HUMANS', 1.0, (34, 197, 94)), (750, 'NOW', 3.04 / 5.6, LEAF)]:
            hgt = full * f * eo(b); d.rounded_rectangle([P(x - 100), P(base - hgt), P(x + 100), P(base)], radius=P(14), fill=col + (255,))
            txt(d, lab, x, base + 40, 36, WHITE, b, stroke=3)
        txt(d, '~5.6 T', 330, base - full - 40, 46, WHITE, b, stroke=3); txt(d, '~3 T', 750, base - full * 3.04 / 5.6 - 40, 46, WHITE, b, stroke=3)
        icon(fr, 'axe', 750, base - full * 3.04 / 5.6 - 130, 110 * back(prog(t, ev(5, 'cutting') - 0.3, 0.4)))
def s6(fr, d, t):
    stars(d, t, 420, 860)
    forest(fr, t, 1060, 7, 170, a=prog(t, ST[5] + 0.1, 0.4))
    s = back(prog(t, T[6] + 0.2, 0.4)); txt(d, 'LOOK UP,', 540, 640, 84 * s, STARC, stroke=6, shadow=True)
    s2_ = back(prog(t, ev(6, 'around') - 0.3, 0.4)); txt(d, 'THEN LOOK AROUND', 540, 740, 72 * s2_, LEAF, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6], ST, fade_in={1, 2, 3, 4, 5}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
