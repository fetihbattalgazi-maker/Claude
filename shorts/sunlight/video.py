"""LogicCoreLab EN short - Sunlight is ~8 min 20 s old (1 AU / c), but the energy needed thousands to ~170,000 years
(estimates vary, NASA: 'tens to hundreds of thousands') to random-walk out of the Sun's radiative zone. Great Pyramid ~4,500
years old. FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('sun', '2600'), ('earth', '1f30d'), ('cool', '1f60e'), ('watch', '23f1'), ('spark', '2728')]:
    load_icon(name, code)

EN = {1: "The sunlight on your face right now left the Sun about eight minutes ago.",
      2: "But that's just the last leg of its journey.",
      3: "Its energy was made deep in the Sun's core, and took thousands of years, maybe over a hundred thousand, to bounce its way to the surface.",
      4: "So the light warming you today began its trip before the pyramids were even built."}
SUB = dict(EN)
SUB[1] = "The sunlight on your face right now|left the Sun about 8 minutes ago."
SUB[3] = "Its energy was made deep in the Sun's core,|and took thousands of years, maybe over 100,000,|to bounce its way to the surface."
SUB[4] = "So the light warming you today|began its trip before the pyramids were even built."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
ORANGE = (251, 146, 60); SUNY = (255, 214, 90)

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def photon(d, x, y, r=16):
    for k, a in [(3.2, 40), (2.0, 90), (1.0, 255)]:
        d.ellipse([P(x - r * k), P(y - r * k), P(x + r * k), P(y + r * k)], fill=(255, 240, 160, a))
def trip(fr, d, t, t0, dur, y=760, lab=True):
    icon(fr, 'sun', 190, y, 260 * (1 + 0.03 * math.sin(t * 3)))
    icon(fr, 'earth', 900, y, 170)
    d.line([(P(320), P(y)), (P(810), P(y))], fill=(255, 230, 150, 120), width=P(5))
    u = prog(t, t0, dur); photon(d, 320 + 490 * u, y)
    if lab:
        sec = int(500 * u); txt(d, f'{sec // 60}:{sec % 60:02d}', 540, y + 200, 110, YEL, stroke=6, shadow=True)
        txt(d, 'MIN TO REACH EARTH', 540, y + 290, 38, WHITE, stroke=4)
def s1(fr, d, t):
    title(d, ['THIS SUNLIGHT IS', '8 MINUTES OLD'], t, colors=[WHITE, YEL])
    trip(fr, d, t, 0.2, max(1.0, ev(1, 'ago') - 0.2))
    icon(fr, 'cool', 900, 560, 130 * back(prog(t, ev(1, 'face') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ["BUT THAT'S ONLY", 'THE LAST LEG'], t, t0=ST[1] + 0.02, colors=[WHITE, ORANGE])
    trip(fr, d, t, ST[1], 0.01, lab=False)
    s = back(prog(t, ev(2, 'last') - 0.3, 0.4))
    if s > 0:
        d.line([(P(330), P(860)), (P(330), P(890)), (P(800), P(890)), (P(800), P(860))], fill=YEL + (255,), width=P(6))
        pill(d, 'LAST 8 MINUTES', 565, 960, 46 * s, YEL, DARK)
    q = back(prog(t, ev(2, 'journey') - 0.2, 0.4))
    txt(d, '?', 190, 1110, 200 * q, ORANGE, stroke=8, shadow=True)
def s3(fr, d, t):
    title(d, ['TRAPPED INSIDE', 'THE SUN'], t, t0=ST[2] + 0.02, colors=[ORANGE, YEL])
    cx, cy, R = 540, 820, 380
    for f, col in [(1.0, (230, 90, 30)), (0.72, (245, 140, 40)), (0.25, (255, 235, 140))]:
        d.ellipse([P(cx - R * f), P(cy - R * f), P(cx + R * f), P(cy + R * f)], fill=col + (255,))
    txt(d, 'CORE', cx, cy, 40, DARK, alpha=prog(t, ev(3, 'core') - 0.3, 0.3))
    # photon random walk outward
    u = prog(t, ev(3, 'took') - 0.5, (ev(3, 'surface') - ev(3, 'took')) + 0.3)
    rng = random.Random(5); x, y = cx, cy; pts = [(x, y)]; N = 700; n = int(N * u)
    for k in range(n):
        a = rng.uniform(0, 6.283); x2, y2 = x + 22 * math.cos(a), y + 22 * math.sin(a)
        r = math.hypot(x2 - cx, y2 - cy); tgt = R * 0.97 * ((k + 1) / N) ** 0.8
        nr = 0.8 * r + 0.2 * tgt
        if r > 0: x2, y2 = cx + (x2 - cx) * nr / r, cy + (y2 - cy) * nr / r
        x, y = x2, y2; pts.append((x, y))
    if len(pts) > 1: d.line([(P(a), P(b)) for a, b in pts], fill=(255, 255, 220, 200), width=P(4))
    photon(d, x, y, 13)
    yrs = int(170000 * eo(u)) // 1000 * 1000
    if u > 0:
        txt(d, f'{yrs:,}', 540, 1290, 100, YEL, stroke=6, shadow=True)
        txt(d, 'YEARS  ·  ESTIMATES VARY', 540, 1365, 38, WHITE, stroke=4)
def pyramid(d, cx, base, w, a=1.0):
    h = w * 0.62
    d.polygon([(P(cx - w / 2), P(base)), (P(cx), P(base - h)), (P(cx + w / 2), P(base))], fill=(222, 180, 110, int(255 * a)))
    d.polygon([(P(cx), P(base - h)), (P(cx + w / 2), P(base)), (P(cx + w * 0.08), P(base))], fill=(170, 125, 70, int(255 * a)))
def s4(fr, d, t):
    title(d, ['OLDER THAN', 'THE PYRAMIDS'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    icon(fr, 'sun', 820, 560, 200 * (1 + 0.04 * math.sin(t * 3)))
    d.rectangle([0, P(1010), P(1080), P(1060)], fill=(200, 160, 100, 255))
    pyramid(d, 330, 1010, 460); pyramid(d, 680, 1010, 330); pyramid(d, 880, 1010, 200)
    s = back(prog(t, ev(4, 'pyramids') - 0.3, 0.4))
    pill(d, 'PYRAMIDS: 4,500 YEARS', 540, 1130, 40, (200, 160, 100), DARK, s)
    s2 = back(prog(t, ev(4, 'pyramids') + 0.4, 0.4))
    pill(d, 'THIS LIGHT: UP TO 170,000', 540, 1220, 40, YEL, DARK, s2)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
