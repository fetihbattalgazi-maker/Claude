"""LogicCoreLab EN short - Wombats poop cubes (Yang et al. 2018; Yang et al., Soft Matter 2021; Ig Nobel Physics 2019).
Hook = 'only one animal poops cubes', withheld animal + mechanism. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('q', '2753'), ('au', '1f1e6-1f1fa'), ('moon', '1f319'), ('trophy', '1f3c6'), ('rock', '1faa8'), ('log', '1fab5'), ('sci', '1f468-200d-1f52c')]:
    load_icon(name, code)

EN = {1: "Only one animal in the world is known to poop perfect cubes, and scientists finally figured out how.",
      2: "It's the wombat, a chubby, burrowing marsupial from Australia.",
      3: "Every night, it leaves around eighty to a hundred little cubes.",
      4: "And no, its butt is not square.",
      5: "The end of its intestine has stiff and stretchy sections. As the poop dries out, they squeeze it into flat sides and sharp corners.",
      6: "Why cubes? Wombats leave them on rocks and logs to mark their territory, and flat sides probably help them stay put instead of rolling away.",
      7: "This research even won an Ig Nobel Prize. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[3] = "Every night, it leaves around|80 to 100 little cubes."
SUB[5] = "The end of its intestine has stiff and stretchy sections. As the poop|dries out, they squeeze it into flat sides and sharp corners."
SUB[6] = "Why cubes? Wombats leave them on rocks and logs to mark their territory,|and flat sides probably help them stay put instead of rolling away."
SUB[7] = "This research even won an Ig Nobel Prize.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
FUR = (139, 107, 79); FUR2 = (110, 82, 58); POO = (120, 80, 45); POO2 = (92, 60, 32); POO3 = (150, 104, 62); EARTH = (180, 140, 90)
_r = random.Random(4)
PILE = [(_r.uniform(120, 960), _r.uniform(560, 1180), _r.uniform(30, 46), _r.uniform(-0.3, 0.3)) for _ in range(90)]

def cube(d, x, y, s, a=1.0, rot=0.0):
    if s <= 1: return
    A = int(255 * a); h = s / 2; o = s * 0.35
    c, sn = math.cos(rot), math.sin(rot)
    def R(px, py): return (P(x + px * c - py * sn), P(y + px * sn + py * c))
    d.polygon([R(-h, -h), R(h, -h), R(h, h), R(-h, h)], fill=POO + (A,))
    d.polygon([R(-h, -h), R(-h + o, -h - o), R(h + o, -h - o), R(h, -h)], fill=POO3 + (A,))
    d.polygon([R(h, -h), R(h + o, -h - o), R(h + o, h - o), R(h, h)], fill=POO2 + (A,))
def wombat(d, x, y, s, t, a=1.0, flip=False):
    if s <= 1: return
    A = int(255 * a); k = s / 300; f = -1 if flip else 1; b = 4 * math.sin(t * 3) * k
    for lx in (-90, -30, 60, 110):
        d.rounded_rectangle([P(x + f * lx * k - 22 * k), P(y + 40 * k), P(x + f * lx * k + 22 * k), P(y + 105 * k)], radius=P(10 * k), fill=FUR2 + (A,))
    d.ellipse([P(x - 170 * k), P(y - 110 * k + b), P(x + 150 * k), P(y + 90 * k + b)], fill=FUR + (A,))
    hx = x + f * 150 * k; hy = y - 40 * k + b
    d.ellipse([P(hx - 85 * k), P(hy - 75 * k), P(hx + 85 * k), P(hy + 70 * k)], fill=FUR + (A,))
    for ex in (-45, 30):
        d.ellipse([P(hx + f * ex * k - 22 * k), P(hy - 100 * k), P(hx + f * ex * k + 22 * k), P(hy - 50 * k)], fill=FUR2 + (A,))
    d.ellipse([P(hx + f * 40 * k - 38 * k), P(hy - 5 * k), P(hx + f * 40 * k + 38 * k), P(hy + 45 * k)], fill=(60, 45, 40, A))
    for ex in (-15, 30):
        d.ellipse([P(hx + f * ex * k - 10 * k), P(hy - 30 * k), P(hx + f * ex * k + 10 * k), P(hy - 10 * k)], fill=(20, 16, 20, A))
def s1(fr, d, t):
    title(d, ['THIS ANIMAL', 'POOPS CUBES'], t, colors=[WHITE, EARTH])
    rot = t * 0.8
    cube(d, 540, 800 + 20 * math.sin(t * 2), 260 * back(prog(t, 0.0, 0.5)), 1, 0.08 * math.sin(t * 1.5))
    for k in range(3):
        cube(d, 250 + k * 290, 1080, 70 * back(prog(t, 0.5 + k * 0.25, 0.4)))
    s = back(prog(t, ev(1, 'animal') - 0.3, 0.4))
    d.ellipse([P(760), P(500), P(980), P(720)], fill=(30, 30, 50, int(230 * min(1, s))))
    icon(fr, 'q', 870, 610, 150 * s * (1 + 0.08 * math.sin(t * 7)))
    pill(d, 'WHICH ANIMAL? HOW?', 540, 1240, 50, YEL, DARK, back(prog(t, ev(1, 'figured') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['MEET THE', 'WOMBAT'], t, t0=ST[1] + 0.05, colors=[WHITE, EARTH])
    d.ellipse([P(140), P(950), P(940), P(1060)], fill=(70, 55, 40, int(255 * prog(t, ST[1] + 0.1, 0.3))))
    wombat(d, 500, 880, 360 * back(prog(t, ev(2, 'wombat') - 0.3, 0.45)), t)
    icon(fr, 'au', 860, 560, 140 * back(prog(t, ev(2, 'australia') - 0.3, 0.4)))
    pill(d, 'MARSUPIAL • DIGS BURROWS', 540, 1200, 44, EARTH, DARK, back(prog(t, ev(2, 'marsupial') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['80–100 CUBES', 'EVERY NIGHT'], t, t0=ST[2] + 0.05, colors=[EARTH, WHITE])
    icon(fr, 'moon', 880, 480, 120 * back(prog(t, ST[2] + 0.1, 0.4)))
    n = int(90 * eo(prog(t, ev(3, 'eighty') - 0.4, 1.8)))
    for x, y, s, r in sorted(PILE[:n], key=lambda p: p[1]): cube(d, x, y, s, 1, r)
    c = int(100 * eo(prog(t, ev(3, 'eighty') - 0.4, 1.8)))
    txt(d, f'{c}', 540, 1270, 110, YEL, prog(t, ev(3, 'eighty') - 0.4, 0.2), stroke=7, shadow=True)
def s4(fr, d, t):
    title(d, ['SQUARE BUTT?', ''], t, t0=ST[3] + 0.05, colors=[WHITE, WHITE])
    wombat(d, 640, 820, 380 * back(prog(t, ST[3] + 0.1, 0.4)), t, flip=False)
    s = back(prog(t, ev(4, 'square') - 0.3, 0.4))
    d.rectangle([P(150), P(700), P(310), P(860)], outline=RED + (255,), width=P(10)) if s > 0.3 else None
    if s > 0.3:
        d.line([(P(130), P(680)), (P(330), P(880))], fill=RED + (255,), width=P(14)); d.line([(P(330), P(680)), (P(130), P(880))], fill=RED + (255,), width=P(14))
    txt(d, 'NOPE.', 540, 1150, 120 * back(prog(t, ev(4, 'no') - 0.3, 0.4)), RED, stroke=7, shadow=True)
def s5(fr, d, t):
    title(d, ['THE SECRET:', 'THE INTESTINE'], t, t0=ST[4] + 0.05, colors=[WHITE, EARTH])
    x0, x1, y = 90, 990, 760
    a = prog(t, ST[4] + 0.1, 0.3)
    segs = 6
    for k in range(segs):
        xa = x0 + (x1 - x0) * k / segs; xb = x0 + (x1 - x0) * (k + 1) / segs
        stiff = k % 2 == 0; sq = 0.5 + 0.5 * math.sin(t * 4 + k)
        hh = 120 if stiff else 120 - 18 * sq
        col = (220, 110, 120) if stiff else (250, 170, 180)
        d.rounded_rectangle([P(xa + 4), P(y - hh), P(xb - 4), P(y + hh)], radius=P(30), fill=col + (int(255 * a),))
    s1_ = prog(t, ev(5, 'stiff') - 0.3, 0.4)
    if s1_ > 0:
        for k in range(segs):
            xm = x0 + (x1 - x0) * (k + 0.5) / segs
            txt(d, 'STIFF' if k % 2 == 0 else 'STRETCHY', xm, y - 160, 28, YEL if k % 2 == 0 else CYAN, s1_, stroke=3)
    p = prog(t, ev(5, 'dries') - 0.5, 2.4)
    px = x0 + 40 + (x1 - x0 - 80) * eio(p)
    sq = eo(prog(t, ev(5, 'squeeze') - 0.3, 1.0))
    r = 70 * (1 - 0.15 * sq)
    if sq < 0.98: d.ellipse([P(px - r), P(y - r * (1 - 0.1 * sq)), P(px + r), P(y + r * (1 - 0.1 * sq))], fill=POO + (int(255 * a * (1 - sq)),))
    cube(d, px, y, 110 * sq, sq)
    pill(d, 'DRYING + SQUEEZING', 540, 1050, 46, EARTH, DARK, back(prog(t, ev(5, 'dries') - 0.3, 0.4)))
    pill(d, 'FLAT SIDES + SHARP CORNERS', 540, 1150, 44, YEL, DARK, back(prog(t, ev(5, 'corners') - 0.4, 0.4)))
def s6(fr, d, t):
    title(d, ['WHY', 'CUBES?'], t, t0=ST[5] + 0.05, colors=[WHITE, EARTH])
    g = 1 - prog(t, ev(6, 'rocks') - 0.5, 0.3)
    if g > 0:
        cube(d, 540, 820, 200 * back(prog(t, ST[5] + 0.1, 0.4)) * g, 1, 0.1 * math.sin(t * 2))
        icon(fr, 'q', 720, 640, 120 * back(prog(t, ST[5] + 0.3, 0.4)) * g * (1 + 0.08 * math.sin(t * 7)))
    icon(fr, 'rock', 330, 870, 300 * back(prog(t, ev(6, 'rocks') - 0.3, 0.4)))
    icon(fr, 'log', 760, 930, 260 * back(prog(t, ev(6, 'logs') - 0.3, 0.4)))
    s = prog(t, ev(6, 'rocks') - 0.1, 0.4)
    if s > 0: cube(d, 330, 690 + 30 * (1 - eo(s)), 80, s)
    s = prog(t, ev(6, 'logs') - 0.1, 0.4)
    if s > 0: cube(d, 760, 810 + 30 * (1 - eo(s)), 80, s)
    pill(d, 'MARKING TERRITORY', 540, 560, 46, YEL, DARK, back(prog(t, ev(6, 'territory') - 0.3, 0.4)))
    r = prog(t, ev(6, 'rolling') - 0.5, 1.0)
    if r > 0:
        bx = 220 + 300 * eo(r); d.ellipse([P(bx - 40), P(1140), P(bx + 40), P(1220)], fill=POO + (255,))
        d.line([(P(bx - 25), P(1180)), (P(bx + 25), P(1180))], fill=POO2 + (255,), width=P(5))
        cube(d, 800, 1180, 80, 1)
        txt(d, 'ROLLS', 360, 1260, 34, RED, r, stroke=3); txt(d, 'STAYS', 800, 1260, 34, GREEN, r, stroke=3)
def s7(fr, d, t):
    icon(fr, 'trophy', 540, 640, 260 * back(prog(t, ev(7, 'prize') - 0.5, 0.45)) * (1 + 0.04 * math.sin(t * 4)))
    cube(d, 540, 590, 90 * back(prog(t, ev(7, 'prize') - 0.2, 0.4)))
    txt(d, 'IG NOBEL PRIZE', 540, 880, 84 * back(prog(t, ev(7, 'nobel') - 0.3, 0.4)), GOLD, stroke=6, shadow=True)
    txt(d, 'PHYSICS, 2019', 540, 970, 54 * back(prog(t, ev(7, 'prize'), 0.4)), WHITE, stroke=5, shadow=True)
    wombat(d, 540, 1150, 200 * back(prog(t, ST[6] + 0.2, 0.4)), t)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
