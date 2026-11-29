"""LogicCoreLab EN short - Mars may still be volcanically alive (ExoMars TGO, HCl over Alba Mons). 4K vertical.
python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('sat', '1f6f0'), ('microbe', '1f9a0'), ('warn', '26a0')]:
    load_icon(name, code)

EN = {1: "Mars might not be dead after all.",
      2: "Europe's ExoMars orbiter spotted spikes of hydrogen chloride gas above cracks on a giant Martian volcano called Alba Mons.",
      3: "The strange part: the gas showed up in the same place, in the same season, year after year.",
      4: "Scientists think it could be leaking from hot magma still hiding underground.",
      5: "If that magma meets underground water, it could create warm, wet pockets, the kind of places where life might survive.",
      6: "It's still only eight detections, so more proof is needed.",
      7: "But the red planet may be more alive than we thought. Follow LogicCoreLab."}
SUB = dict(EN); SUB[7] = "But the red planet may be more alive than we thought.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=0.6)
MARS = (190, 82, 45); MB = [(220, 120, 70), (160, 62, 35), (210, 105, 60), (150, 55, 30)]
GAS = (170, 255, 140); MAGMA = (255, 110, 30); WATER = (70, 160, 255); SOIL = (120, 55, 35)
_r = random.Random(6)
STARS = [(_r.uniform(0, 1080), _r.uniform(200, 1350), _r.uniform(1.5, 3.5), _r.random() * 6.28) for _ in range(80)]
PUFF = [(_r.uniform(-1, 1), _r.random(), _r.uniform(10, 22)) for _ in range(40)]

def starfield(d, t, a=0.7):
    for x, y, r, ph in STARS:
        al = a * (0.3 + 0.3 * math.sin(t * 2 + ph)); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(255, 255, 255, int(255 * al)))
def gas(d, xs, ybase, t, a=1.0, h=260):
    for dx, ph, r in PUFF:
        x0 = xs[int((dx + 1) * 10) % len(xs)]; p = (t * 0.35 + ph) % 1.0
        x = x0 + 30 * math.sin(t * 2 + ph * 6) + dx * 20; y = ybase - h * p; rr = r * (0.6 + p)
        d.ellipse([P(x - rr), P(y - rr), P(x + rr), P(y + rr)], fill=GAS + (int(170 * a * (1 - p)),))
def ground(d, a, y0=980):
    A = int(255 * a)
    d.polygon([(P(0), P(y0)), (P(250), P(y0 - 40)), (P(540), P(y0 - 150)), (P(830), P(y0 - 40)), (P(1080), P(y0)), (P(1080), P(1340)), (P(0), P(1340))], fill=(176, 82, 48, A))
    for x in (440, 560, 650):
        d.line([(P(x), P(y0 - 120 + abs(x - 540) * 0.35)), (P(x + 18), P(y0 - 60)), (P(x - 6), P(y0 + 10))], fill=(70, 25, 15, A), width=P(7))
def s1(fr, d, t):
    starfield(d, t)
    title(d, ['MARS IS', 'NOT DEAD?'], t, colors=[WHITE, (255, 120, 80)])
    planet(fr, 540, 830, 290, MARS, MB, rot=t * 0.4, glow=(255, 120, 70), glow_a=0.6)
    pill(d, 'NEW EVIDENCE', 540, 1230, 52, YEL, DARK, back(prog(t, T[1] + 0.6, 0.4)))
def s2(fr, d, t):
    starfield(d, t, 0.5)
    title(d, ['GAS FROM A', 'GIANT VOLCANO'], t, t0=ST[1] + 0.05, colors=[WHITE, GAS])
    a = prog(t, ST[1] + 0.1, 0.4); ground(d, a)
    icon(fr, 'sat', 300 + 40 * math.sin(t * 0.6), 530, 170 * back(prog(t, ev(2, 'exomars') - 0.2, 0.45)))
    pill(d, 'EXOMARS ORBITER', 300, 650, 34, CYAN, DARK, back(prog(t, ev(2, 'exomars'), 0.4)))
    g = prog(t, ev(2, 'hydrogen') - 0.3, 0.6)
    if g > 0: gas(d, [450, 560, 650], 920, t, g)
    pill(d, 'HCl GAS', 800, 700, 44, GAS, DARK, back(prog(t, ev(2, 'hydrogen'), 0.4)))
    pill(d, 'ALBA MONS', 540, 1150, 46, WHITE, DARK, back(prog(t, ev(2, 'alba') - 0.2, 0.4)))
def s3(fr, d, t):
    starfield(d, t, 0.4)
    title(d, ['SAME PLACE,', 'SAME SEASON'], t, t0=ST[2] + 0.05, colors=[WHITE, YEL])
    for k in range(4):
        x0 = 120 + k * 220; y0, y1 = 560, 980
        a = prog(t, T[3] + 0.3 + k * 0.45, 0.3)
        if a <= 0: continue
        d.rounded_rectangle([P(x0), P(y0), P(x0 + 180), P(y1)], radius=P(20), fill=(255, 255, 255, int(22 * a)), outline=(255, 255, 255, int(70 * a)), width=P(3))
        pts = []
        for j in range(31):
            u = j / 30; v = 0.08 + 0.05 * math.sin(j * 1.9 + k) + 0.75 * math.exp(-((u - 0.62) / 0.06) ** 2)
            pts.append((P(x0 + 15 + 150 * u), P(y1 - 20 - (y1 - y0 - 60) * v * min(1, a * 1.5))))
        d.line(pts, fill=GAS + (int(255 * a),), width=P(5), joint='curve')
        txt(d, f'YEAR {k + 1}', x0 + 90, y1 + 40, 34, WHITE, a, stroke=2)
    pill(d, 'EARLY SUMMER SPIKES', 540, 1150, 46, GAS, DARK, back(prog(t, ev(3, 'season') - 0.2, 0.4)))
def s4(fr, d, t):
    starfield(d, t, 0.3)
    title(d, ['HOT MAGMA', 'UNDERGROUND?'], t, t0=ST[3] + 0.05, colors=[MAGMA, WHITE])
    a = prog(t, ST[3] + 0.1, 0.4); A = int(255 * a)
    d.rectangle([P(0), P(620), P(1080), P(1340)], fill=SOIL + (A,))
    d.rectangle([P(0), P(580), P(1080), P(640)], fill=(176, 82, 48, A))
    m = prog(t, ev(4, 'magma') - 0.5, 0.8)
    if m > 0:
        for k in range(6, 0, -1):
            rx, ry = 230 + k * 22, 110 + k * 12
            d.ellipse([P(540 - rx), P(1080 - ry), P(540 + rx), P(1080 + ry)], fill=MAGMA + (int(m * (20 + (6 - k) * 18)),))
        d.ellipse([P(330), P(1000), P(750), P(1160)], fill=(255, 150, 50, int(255 * m)))
        for x in (470, 560, 640):
            d.line([(P(540 + (x - 540) * 0.4), P(1000)), (P(x), P(800)), (P(x + 10), P(600))], fill=(255, 140, 60, int(200 * m)), width=P(6))
        gas(d, [470, 560, 650], 600, t, m, 120)
    pill(d, 'LEAKING FROM BELOW?', 540, 1260, 44, MAGMA, DARK, back(prog(t, ev(4, 'leaking') - 0.2, 0.4)))
def s5(fr, d, t):
    starfield(d, t, 0.3)
    title(d, ['A HOME', 'FOR LIFE?'], t, t0=ST[4] + 0.05, colors=[WHITE, GREEN])
    a = prog(t, ST[4] + 0.1, 0.4); A = int(255 * a)
    d.rectangle([P(0), P(560), P(1080), P(1340)], fill=SOIL + (A,))
    d.ellipse([P(380), P(1080), P(700), P(1220)], fill=MAGMA + (A,))
    w = prog(t, ev(5, 'water') - 0.3, 0.5)
    if w > 0: d.rounded_rectangle([P(120), P(820), P(960), P(900)], radius=P(30), fill=WATER + (int(220 * w),))
    p = prog(t, ev(5, 'warm') - 0.2, 0.6)
    if p > 0:
        for k in range(6, 0, -1):
            rr = 80 + k * 18; d.ellipse([P(540 - rr), P(950 - rr * 0.6), P(540 + rr), P(950 + rr * 0.6)], fill=(255, 190, 120, int(p * (14 + (6 - k) * 9))))
    icon(fr, 'microbe', 540, 950, 150 * back(prog(t, ev(5, 'life') - 0.3, 0.45)) * (0.95 + 0.05 * pulse(t, 2)))
    pill(d, 'WARM + WET = LIFE?', 540, 1270, 46, GREEN, DARK, back(prog(t, ev(5, 'life') - 0.1, 0.4)))
def s6(fr, d, t):
    starfield(d, t, 0.4)
    title(d, ['ONLY 8', 'DETECTIONS'], t, t0=ST[5] + 0.05, colors=[YEL, WHITE])
    for k in range(8):
        r_, c_ = divmod(k, 4); x = 270 + c_ * 180; y = 720 + r_ * 200
        s = back(prog(t, T[6] + 0.2 + k * 0.15, 0.35))
        if s > 0:
            d.ellipse([P(x - 55 * s), P(y - 55 * s), P(x + 55 * s), P(y + 55 * s)], fill=GAS + (255,))
            txt(d, str(k + 1), x, y, 52 * s, DARK)
    icon(fr, 'warn', 540, 1110, 120 * back(prog(t, ev(6, 'proof') - 0.3, 0.4)))
    pill(d, 'MORE PROOF NEEDED', 540, 1240, 48, YEL, DARK, back(prog(t, ev(6, 'proof') - 0.1, 0.4)))
def s7(fr, d, t):
    starfield(d, t)
    planet(fr, 540, 700, 230, MARS, MB, rot=t * 0.4, glow=(255, 120, 70), glow_a=0.5 + 0.3 * pulse(t, 1))
    s = back(prog(t, T[7] + 0.1, 0.45)); txt(d, 'MORE ALIVE THAN', 540, 1000, 66 * s, WHITE, stroke=5, shadow=True)
    txt(d, 'WE THOUGHT?', 540, 1080, 66 * s, (255, 120, 80), stroke=5, shadow=True)
    tb = ev(7, 'follow') - 0.1
    s = back(prog(t, tb, 0.4)); txt(d, 'LogicCoreLab', 540, 1190, 96 * s, CYAN, stroke=5, shadow=True)
    pill(d, 'FOLLOW FOR MORE', 540, 1300, 44, YEL, DARK, back(prog(t, tb + 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
