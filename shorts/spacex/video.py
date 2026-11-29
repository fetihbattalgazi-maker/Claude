"""LogicCoreLab EN short - FCC approves SpaceX 'Starmind': 1M orbital data-center satellites (Nov 25 2026). 4K vertical.
No company logos used. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('earth', '1f30d'), ('sat', '1f6f0'), ('scope', '1f52d'), ('cloud', '2601'), ('warn', '26a0')]:
    load_icon(name, code)

EN = {1: "The US just approved one million satellites that would be data centers in space.",
      2: "On November twenty-fifth, the FCC gave SpaceX permission for a constellation called Starmind.",
      3: "Right now, there are only about seventeen thousand satellites in orbit.",
      4: "The plan: AI computers orbiting three hundred to six hundred miles up, linked by lasers.",
      5: "SpaceX must launch one hundred thousand by twenty thirty-five, and all one million by twenty forty.",
      6: "Astronomers and rivals like Amazon pushed back, and even SpaceX calls the technology unproven.",
      7: "Would you trust the cloud, in space? Follow LogicCoreLab."}
SUB = dict(EN); SUB[7] = "Would you trust the cloud... in space?|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=0.6)
_r = random.Random(25)
STARS = [(_r.uniform(0, 1080), _r.uniform(200, 1350), _r.uniform(1.5, 3.5), _r.random() * 6.28) for _ in range(90)]
SATS = [(_r.uniform(0, 6.283), _r.uniform(250, 380), _r.uniform(0.15, 0.45), _r.uniform(0.35, 0.9)) for _ in range(260)]
LASER = (255, 80, 120)

def starfield(d, t, a=0.8):
    for x, y, r, ph in STARS:
        al = a * (0.3 + 0.35 * math.sin(t * 2 + ph)); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(255, 255, 255, int(255 * al)))
def swarm(d, cx, cy, t, n, a=1.0, r=5):
    for ang, rad, sp, tilt in SATS[:n]:
        th = ang + t * sp; x = cx + rad * math.cos(th); y = cy + rad * math.sin(th) * tilt
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(200, 230, 255, int(230 * a)))
def s1(fr, d, t):
    starfield(d, t)
    title(d, ['1,000,000', 'SATELLITES'], t, colors=[YEL, WHITE])
    icon(fr, 'earth', 540, 830, 330)
    swarm(d, 540, 830, t, int(40 + 220 * eo(prog(t, 0.2, 3.0))))
    pill(d, 'DATA CENTERS IN SPACE', 540, 1220, 48, CYAN, DARK, back(prog(t, ev(1, 'data centers') - 0.2, 0.4)))
_st = {}
def stamp(fr, text, cx, cy, color, s, angle=-8):
    if s <= 0.01: return
    if text not in _st:
        f = font(110); bb = ImageDraw.Draw(Image.new('RGBA', (8, 8))).textbbox((0, 0), text, font=f, anchor='lt')
        tw, th = bb[2] - bb[0], bb[3] - bb[1]; pad = P(30)
        L = Image.new('RGBA', (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        ld.rounded_rectangle([P(6), P(6), L.width - P(6), L.height - P(6)], radius=P(22), outline=color + (255,), width=P(12))
        ld.text((pad - bb[0], pad - bb[1]), text, font=f, fill=color + (255,)); _st[text] = L
    L = _st[text]; L2 = L.resize((max(2, int(L.width * s * 0.8)), max(2, int(L.height * s * 0.8))), Image.BICUBIC).rotate(-angle, resample=Image.BICUBIC, expand=True)
    fr.paste(L2, (P(cx) - L2.width // 2, P(cy) - L2.height // 2), L2)
def s2(fr, d, t):
    starfield(d, t, 0.5)
    title(d, ['IT\'S OFFICIAL'], t, t0=ST[1] + 0.05, colors=[GREEN])
    pill(d, 'NOV 25, 2026', 540, 460, 46, GOLD, DARK, back(prog(t, ev(2, 'november') - 0.1, 0.4)))
    icon(fr, 'sat', 540, 720, 300 * back(prog(t, ST[1] + 0.1, 0.5)))
    tp = ev(2, 'permission') - 0.2
    ss = 2.0 - 1.0 * eo(prog(t, tp, 0.2)) if t >= tp else 0
    stamp(fr, 'APPROVED', 540, 980, GREEN, ss)
    pill(d, 'PROJECT: STARMIND', 540, 1190, 48, CYAN, DARK, back(prog(t, ev(2, 'starmind') - 0.2, 0.4)))
def s3(fr, d, t):
    starfield(d, t, 0.5)
    title(d, ['TODAY vs', 'THE PLAN'], t, t0=ST[2] + 0.05, colors=[WHITE, YEL])
    x0, x1 = 120, 960
    for y, label, val, col, t0 in [(620, 'IN ORBIT TODAY', 17000, CYAN, T[3] + 0.3), (900, 'STARMIND PLAN', 1000000, YEL, T[3] + D[3] * 0.6)]:
        a = prog(t, t0 - 0.3, 0.3)
        if a <= 0: continue
        txt(d, label, x0, y, 48, col, a, anchor='lm', stroke=3)
        d.rounded_rectangle([P(x0), P(y + 50), P(x1), P(y + 140)], radius=P(45), fill=(255, 255, 255, int(28 * a)))
        p = eo(prog(t, t0, 1.0)); w = max(90, (x1 - x0) * val / 1e6 * p)
        d.rounded_rectangle([P(x0), P(y + 50), P(x0 + w), P(y + 140)], radius=P(45), fill=col + (int(255 * a),))
        txt(d, f'~{int(val * p):,}', x1 - 20 if val > 1e5 else x0 + w + 20, y + 95, 46, DARK if val > 1e5 else WHITE, a, anchor='rm' if val > 1e5 else 'lm', stroke=0 if val > 1e5 else 3)
    pill(d, '~59x MORE', 540, 1180, 52, YEL, DARK, back(prog(t, T[3] + D[3] * 0.6 + 1.0, 0.4)))
def s4(fr, d, t):
    starfield(d, t, 0.7)
    title(d, ['AI IN ORBIT'], t, t0=ST[3] + 0.05, colors=[CYAN])
    a = prog(t, ST[3] + 0.1, 0.4); A = int(255 * a)
    cx, cy, R = 540, 1500, 700
    d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], fill=(18, 52, 120, A), outline=(120, 200, 255, A), width=P(6))
    for rr, lab in [(R + 140, '300 MI'), (R + 330, '600 MI')]:
        d.arc([P(cx - rr), P(cy - rr), P(cx + rr), P(cy + rr)], 200, 340, fill=(255, 255, 255, int(90 * a)), width=P(3))
        txt(d, lab, cx + rr * math.cos(math.radians(330)) + 10, cy + rr * math.sin(math.radians(330)), 32, GRAY, a, anchor='lm')
    pts = []
    for k in range(7):
        ang = math.radians(215 + k * 18 + 6 * math.sin(t * 0.5 + k)); rr = R + 180 + 100 * math.sin(k * 1.3) ** 2
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    lz = prog(t, ev(4, 'lasers') - 0.3, 0.6)
    for k in range(len(pts) - 1):
        if lz > k / 6:
            (x1, y1), (x2, y2) = pts[k], pts[k + 1]; d.line([(P(x1), P(y1)), (P(x2), P(y2))], fill=LASER + (int(230 * a),), width=P(5))
    for k, (x, y) in enumerate(pts): icon(fr, 'sat', x, y, 110 * back(prog(t, ST[3] + 0.2 + k * 0.08, 0.35)))
    pill(d, 'LINKED BY LASERS', 540, 1200, 46, LASER, WHITE, back(lz))
def s5(fr, d, t):
    starfield(d, t, 0.5)
    title(d, ['THE DEADLINES'], t, t0=ST[4] + 0.05, colors=[YEL])
    base = 1150; x = 175
    for yr, val, key in [(2033, 1, None), (2035, 100000, 'hundred'), (2038, 500000, None), (2040, 1000000, 'forty')]:
        t0 = ST[4] + 0.3 if key is None and yr == 2033 else (ev(5, key) - 0.2 if key else (ev(5, 'hundred') + ev(5, 'forty')) / 2)
        p = eo(prog(t, t0, 0.8)); h = max(8, 560 * val / 1e6 * p)
        a = prog(t, t0 - 0.2, 0.2)
        if a > 0:
            d.rounded_rectangle([P(x - 70), P(base - h), P(x + 70), P(base)], radius=P(14), fill=(YEL if yr == 2040 else CYAN) + (int(255 * a),))
            txt(d, str(yr), x, base + 45, 40, WHITE, a, stroke=2)
            lab = f'{int(val * p):,}' if val > 1 else '1st'
            txt(d, lab, x, base - h - 40, 38, WHITE, a, stroke=3)
        x += 243
def s6(fr, d, t):
    starfield(d, t, 0.4)
    title(d, ['NOT EVERYONE', 'IS HAPPY'], t, t0=ST[5] + 0.05, colors=[WHITE, RED])
    icon(fr, 'scope', 300, 640, 200 * back(prog(t, ev(6, 'astronomers') - 0.2, 0.4)))
    pill(d, 'ASTRONOMERS', 300, 790, 40, WHITE, DARK, back(prog(t, ev(6, 'astronomers'), 0.4)))
    pill(d, 'RIVALS (AMAZON, VIASAT)', 700, 700, 36, ORANGE if False else (251, 146, 60), DARK, back(prog(t, ev(6, 'amazon') - 0.2, 0.4)))
    icon(fr, 'warn', 540, 1000, 170 * back(prog(t, ev(6, 'unproven') - 0.4, 0.4)) * (0.95 + 0.05 * pulse(t, 2)))
    pill(d, 'SPACEX: TECH IS UNPROVEN', 540, 1180, 42, RED, WHITE, back(prog(t, ev(6, 'unproven') - 0.2, 0.4)))
def s7(fr, d, t):
    starfield(d, t)
    icon(fr, 'cloud', 540, 650, 300 * back(prog(t, ST[6] + 0.05, 0.45)))
    swarm(d, 540, 650, t, 80, 0.8)
    s = back(prog(t, T[7], 0.45)); txt(d, 'THE CLOUD... IN SPACE?', 540, 930, 64 * s, WHITE, stroke=5, shadow=True)
    tb = ev(7, 'follow') - 0.1
    s = back(prog(t, tb, 0.4)); txt(d, 'LogicCoreLab', 540, 1060, 100 * s, CYAN, stroke=5, shadow=True)
    pill(d, 'FOLLOW FOR MORE', 540, 1190, 46, YEL, DARK, back(prog(t, tb + 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
