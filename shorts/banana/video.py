"""LogicCoreLab EN short - Bananas are (slightly) radioactive: K-40, ~15 Bq per banana, ~4,000+ Bq in a human body,
banana equivalent dose ~0.1 uSv vs ~40 uSv coast-to-coast flight. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('banana', '1f34c'), ('rad', '2622'), ('plane', '2708'), ('yum', '1f60b'), ('sci', '1f468-200d-1f52c'), ('q', '2753'), ('warn', '26a0')]:
    load_icon(name, code)

EN = {1: "You've probably eaten something radioactive this week. And here's the weird part: you're radioactive too.",
      2: "Bananas are full of potassium, and a tiny fraction of all natural potassium is radioactive. It's called potassium forty.",
      3: "Inside one banana, about fifteen of those atoms decay every second.",
      4: "But your body has way more. Around four thousand atoms inside you decay every single second.",
      5: "So, are bananas dangerous? Not even close. Your body keeps its potassium level steady, so extra bananas don't build up.",
      6: "One cross-country flight gives you about as much radiation as four hundred bananas.",
      7: "Scientists even use the banana as a joke unit of radiation. Enjoy your snack. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "You've probably eaten something radioactive this week.|And here's the weird part: you're radioactive too."
SUB[2] = "Bananas are full of potassium, and a tiny fraction of all natural|potassium is radioactive. It's called potassium-40."
SUB[3] = "Inside one banana, about 15 of those atoms|decay every second."
SUB[4] = "But your body has way more. Around 4,000 atoms|inside you decay every single second."
SUB[5] = "So, are bananas dangerous? Not even close. Your body keeps|its potassium level steady, so extra bananas don't build up."
SUB[6] = "One cross-country flight gives you about as much radiation|as 400 bananas."
SUB[7] = "Scientists even use the banana as a joke unit of radiation.|Enjoy your snack. Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
BAN = (253, 224, 71); RADG = (163, 230, 53)
_r = random.Random(40)
def flashes(d, t, cx, cy, rx, ry, rate, a=1.0, seed=0, col=RADG):
    """random decay flashes: rate per second (visual, capped)"""
    n = int(rate * 0.5)
    for k in range(n):
        rr = random.Random(seed * 1000 + k + int(t * 6) * 97)
        ph = rr.random()
        x = cx + rx * (rr.random() * 2 - 1); y = cy + ry * (rr.random() * 2 - 1)
        if (x - cx) ** 2 / rx ** 2 + (y - cy) ** 2 / ry ** 2 > 1: continue
        r = 6 + 10 * ph
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=col + (int(255 * a * (0.5 + 0.5 * ph)),))
        d.ellipse([P(x - r * 2.2), P(y - r * 2.2), P(x + r * 2.2), P(y + r * 2.2)], outline=col + (int(120 * a),), width=P(3))
def geiger(d, x, y, val, a=1.0, label='CLICKS/SEC'):
    A = int(255 * a)
    d.rounded_rectangle([P(x - 170), P(y - 80), P(x + 170), P(y + 80)], radius=P(24), fill=(30, 34, 50, A), outline=YEL + (A,), width=P(5))
    txt(d, val, x, y - 10, 70, RADG, a, stroke=4)
    txt(d, label, x, y + 52, 26, WHITE, a, stroke=2)
def s1(fr, d, t):
    title(d, ['YOU ATE SOMETHING', 'RADIOACTIVE'], t, sz=74, colors=[WHITE, RADG])
    icon(fr, 'banana', 380, 800, 330 * (1 + 0.03 * math.sin(t * 3)))
    icon(fr, 'rad', 700, 620, 150 * back(prog(t, 0.3, 0.4)) * (1 + 0.06 * math.sin(t * 6)))
    s = back(prog(t, ev(1, "you're") - 0.3, 0.45))
    person(d, 780, 920, 200 * s, CYAN)
    if s > 0.5: flashes(d, t, 780, 870, 90, 160, 10, 1, 3)
    pill(d, 'AND SO ARE YOU', 540, 1250, 54, YEL, DARK, back(prog(t, ev(1, 'too') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['POTASSIUM', '-40'], t, t0=ST[1] + 0.05, colors=[WHITE, RADG])
    a = prog(t, ST[1] + 0.1, 0.3)
    d.rounded_rectangle([P(380), P(560), P(700), P(880)], radius=P(20), fill=(40, 46, 80, int(255 * a)), outline=WHITE + (int(255 * a),), width=P(5))
    txt(d, '19', 420, 600, 34, WHITE, a); txt(d, 'K', 540, 720, 150, BAN, a, stroke=6); txt(d, 'POTASSIUM', 540, 840, 36, WHITE, a)
    s = back(prog(t, ev(2, 'fraction') - 0.3, 0.4))
    txt(d, '0.012%', 540, 1000, 90 * s, RADG, stroke=6, shadow=True)
    txt(d, 'IS RADIOACTIVE', 540, 1090, 46 * s, WHITE, stroke=4)
    pill(d, 'POTASSIUM-40  (K-40)', 540, 1220, 48, RADG, DARK, back(prog(t, ev(2, 'forty') - 0.3, 0.4)))
    icon(fr, 'banana', 850, 640, 150 * back(prog(t, ev(2, 'bananas') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['ONE BANANA', '~15 PER SECOND'], t, t0=ST[2] + 0.05, colors=[BAN, RADG])
    icon(fr, 'banana', 540, 780, 420 * back(prog(t, ST[2] + 0.1, 0.4)))
    f = prog(t, ev(3, 'decay') - 0.4, 0.3)
    if f > 0: flashes(d, t, 540, 780, 170, 150, 15, f, 1)
    geiger(d, 540, 1150, '~15', back(prog(t, ev(3, 'fifteen') - 0.3, 0.4)), 'DECAYS / SECOND')
def s4(fr, d, t):
    title(d, ['YOU: ~4,000', 'PER SECOND'], t, t0=ST[3] + 0.05, colors=[CYAN, RADG])
    s = back(prog(t, ST[3] + 0.1, 0.45)); person(d, 540, 840, 320 * s, CYAN)
    f = prog(t, ev(4, 'four') - 0.4, 0.5)
    if f > 0: flashes(d, t, 540, 780, 140, 270, 90, f, 2)
    n = int(4000 * eo(prog(t, ev(4, 'four') - 0.3, 1.2)))
    geiger(d, 540, 1220, f'{n:,}', prog(t, ev(4, 'four') - 0.3, 0.2), 'DECAYS / SECOND')
    icon(fr, 'banana', 860, 600, 110 * back(prog(t, ev(4, 'more') - 0.3, 0.4))); txt(d, '15', 860, 700, 44, BAN, prog(t, ev(4, 'more') - 0.3, 0.3), stroke=3)
def s5(fr, d, t):
    title(d, ['IS IT', 'DANGEROUS?'], t, t0=ST[4] + 0.05, colors=[WHITE, RED])
    w = prog(t, ST[4] + 0.1, 0.4); nope = prog(t, ev(5, 'close') - 0.3, 0.4)
    icon(fr, 'warn', 540, 700, 220 * back(w) * (1 - nope))
    if nope > 0:
        txt(d, 'NOT EVEN', 540, 640, 90 * back(nope), GREEN, stroke=6, shadow=True)
        txt(d, 'CLOSE', 540, 740, 90 * back(nope), GREEN, stroke=6, shadow=True)
    b = prog(t, ev(5, 'steady') - 0.4, 0.4)
    if b > 0:
        x0, x1, y = 200, 880, 1000
        d.line([(P(x0), P(y)), (P(x1), P(y))], fill=(255, 255, 255, int(80 * b)), width=P(3))
        pts = [(P(x0 + (x1 - x0) * k / 40), P(y - 12 * math.sin(k * 0.9 + t * 3) * (1 if k % 7 else 2.5))) for k in range(41)]
        d.line(pts, fill=GREEN + (int(255 * b),), width=P(8), joint='curve')
        txt(d, 'K LEVEL', 160, y - 60, 32, WHITE, b, stroke=3)
        for k in range(3):
            x = 330 + k * 200; icon(fr, 'banana', x, 920 - 20 * math.sin(t * 3 + k), 80 * back(prog(t, ev(5, 'extra') - 0.3 + k * 0.15, 0.4)))
    pill(d, "DOESN'T BUILD UP", 540, 1160, 48, GREEN, DARK, back(prog(t, ev(5, 'build') - 0.3, 0.4)))
def s6(fr, d, t):
    title(d, ['1 FLIGHT ≈', '400 BANANAS'], t, t0=ST[5] + 0.05, colors=[CYAN, BAN])
    p = prog(t, ev(6, 'flight') - 0.5, 1.6)
    icon(fr, 'plane', 160 + 760 * eio(p), 600 - 60 * math.sin(p * 3.14), 180 * back(prog(t, ST[5] + 0.1, 0.4)))
    n = int(400 * eo(prog(t, ev(6, 'radiation') - 0.3, 2.4)))
    for k in range(min(n, 400) // 10):
        x = 130 + (k % 10) * 91; y = 760 + (k // 10) * 15
        icon(fr, 'banana', x, y + (k // 10) * 0, 54)
    txt(d, f'{n}', 540, 1200, 110, BAN, prog(t, ev(6, 'radiation') - 0.3, 0.2), stroke=7, shadow=True)
    pill(d, '~40 µSv  vs  ~0.1 µSv EACH', 540, 1310, 40, WHITE, DARK, back(prog(t, ev(6, 'bananas') - 0.2, 0.4)))
def s7(fr, d, t):
    icon(fr, 'sci', 330, 700, 220 * back(prog(t, ST[6] + 0.1, 0.4)))
    icon(fr, 'banana', 730, 700, 220 * back(prog(t, ev(7, 'banana') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 4)))
    s = back(prog(t, ev(7, 'unit') - 0.4, 0.4))
    txt(d, '"BANANA EQUIVALENT', 540, 940, 62 * s, BAN, stroke=5, shadow=True)
    txt(d, 'DOSE"', 540, 1020, 62 * s, BAN, stroke=5, shadow=True)
    icon(fr, 'yum', 540, 1180, 140 * back(prog(t, ev(7, 'snack') - 0.3, 0.4)))

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
