"""LogicCoreLab EN short - Turritopsis dohrnii, the 'immortal jellyfish': reverts medusa -> cyst -> polyp under stress.
Hook = 'cheats death by doing something impossible' (withheld until s4). 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('jelly', '1fabc'), ('skull', '1f480'), ('baby', '1f476'), ('old', '1f9d3'), ('restart', '1f504'), ('lab', '1f9ea'),
                   ('fish', '1f41f'), ('q', '2753'), ('cake', '1f382')]:
    load_icon(name, code)

EN = {1: "This tiny jellyfish has found a way to cheat death, and it does it by doing something impossible.",
      2: "Turritopsis dohrnii is smaller than your fingernail.",
      3: "When it's starving, hurt, or old, it doesn't die. Instead...",
      4: "it turns its body back into a baby, a blob that grows into a brand-new polyp.",
      5: "In one lab, jellyfish did this up to ten times in two years.",
      6: "That's why scientists call it the immortal jellyfish. It can still be eaten or get sick, but old age? Not a problem.",
      7: "Imagine hitting restart at eighty. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "This tiny jellyfish has found a way to cheat death,|and it does it by doing something impossible."
SUB[5] = "In one lab, jellyfish did this|up to 10 times in 2 years."
SUB[6] = "That's why scientists call it the immortal jellyfish. It can still|be eaten or get sick, but old age? Not a problem."
SUB[7] = "Imagine hitting restart at 80.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
SEA = (56, 189, 248); PINK = (244, 114, 182); VIO = (167, 139, 250)
_r = random.Random(11)
BUB = [(_r.uniform(60, 1020), _r.uniform(0, 1), _r.uniform(5, 14), _r.uniform(0.15, 0.35)) for _ in range(30)]

def bubbles(d, t, a=1.0):
    for x, ph, r, sp in BUB:
        p = (ph + t * sp) % 1.0; y = 1400 - 1000 * p; xx = x + 15 * math.sin(t * 2 + ph * 9)
        d.ellipse([P(xx - r), P(y - r), P(xx + r), P(y + r)], outline=SEA + (int(120 * a * (1 - p)),), width=P(3))
def jelly(fr, x, y, sz, t, a=1.0):
    icon(fr, 'jelly', x + 6 * math.sin(t * 1.3), y + 18 * math.sin(t * 2.2), sz * (1 + 0.04 * math.sin(t * 4.4)), alpha=a)
def polyp(d, x, by, h, a=1.0):
    if h <= 0: return
    A = int(255 * a)
    d.line([(P(x), P(by)), (P(x), P(by - h))], fill=PINK + (A,), width=P(16))
    for k in range(-3, 4):
        ang = -math.pi / 2 + k * 0.32
        d.line([(P(x), P(by - h)), (P(x + 0.45 * h * math.cos(ang)), P(by - h + 0.45 * h * math.sin(ang)))], fill=PINK + (A,), width=P(7))
    d.ellipse([P(x - 14), P(by - h - 14), P(x + 14), P(by - h + 14)], fill=(255, 190, 220, A))
def blob(d, x, y, r, t, a=1.0):
    if r <= 0: return
    pts = [(P(x + r * (1 + 0.08 * math.sin(3 * k * 0.314 + t * 3)) * math.cos(k * 0.314)), P(y + r * 0.85 * (1 + 0.08 * math.sin(3 * k * 0.314 + t * 3)) * math.sin(k * 0.314))) for k in range(20)]
    d.polygon(pts, fill=PINK + (int(220 * a),))
def s1(fr, d, t):
    title(d, ['THE JELLYFISH THAT', 'CHEATS DEATH'], t, sz=72, colors=[WHITE, PINK])
    bubbles(d, t)
    jelly(fr, 540, 760, 380, t)
    s = back(prog(t, ev(1, 'death') - 0.3, 0.4))
    icon(fr, 'skull', 860, 640, 150 * s)
    if s > 0.3:
        d.line([(P(780), P(560)), (P(940), P(720))], fill=RED + (255,), width=P(14)); d.line([(P(940), P(560)), (P(780), P(720))], fill=RED + (255,), width=P(14))
    icon(fr, 'q', 230, 620, 140 * back(prog(t, ev(1, 'impossible') - 0.4, 0.4)) * (1 + 0.08 * math.sin(t * 7)))
    pill(d, 'HOW? WAIT FOR IT...', 540, 1230, 50, YEL, DARK, back(prog(t, ev(1, 'impossible') - 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['TURRITOPSIS', 'DOHRNII'], t, t0=ST[1] + 0.05, colors=[WHITE, PINK])
    bubbles(d, t)
    a = prog(t, ST[1] + 0.1, 0.4)
    d.rounded_rectangle([P(140), P(1030), P(940), P(1090)], radius=P(10), fill=(250, 204, 21, int(255 * a)))
    for k in range(9):
        x = 160 + k * 95; d.line([(P(x), P(1030)), (P(x), P(1060 if k % 2 else 1075))], fill=DARK + (int(255 * a),), width=P(4))
        if k % 2 == 0: txt(d, str(k // 2), x, 1115, 30, WHITE, a, stroke=3)
    txt(d, 'cm', 960, 1115, 30, WHITE, a, stroke=3)
    s = back(prog(t, ev(2, 'smaller') - 0.3, 0.45))
    jelly(fr, 225, 985, 64 * s, t)
    d.rounded_rectangle([P(560), P(700), P(760), P(980)], radius=P(80), outline=(255, 220, 200, int(255 * s)), width=P(8))
    txt(d, 'YOUR', 660, 810, 38 * s, WHITE, stroke=3); txt(d, 'NAIL', 660, 860, 38 * s, WHITE, stroke=3)
    pill(d, '~4.5 mm WIDE', 540, 1240, 50, PINK, DARK, back(prog(t, ev(2, 'fingernail') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['IT SHOULD', 'DIE...'], t, t0=ST[2] + 0.05, colors=[WHITE, RED])
    fade = 1 - 0.5 * prog(t, ev(3, 'old'), 1.0)
    jelly(fr, 540, 760, 320, t, fade)
    for k, (lab, key) in enumerate([('STARVING', 'starving'), ('HURT', 'hurt'), ('OLD', 'old')]):
        pill(d, lab, 540, 1060 + k * 95, 46, RED, DARK, back(prog(t, ev(3, key) - 0.3, 0.4)))
    s = prog(t, ev(3, 'die') - 0.3, 0.4)
    icon(fr, 'skull', 860, 560, 130 * back(s))
    icon(fr, 'q', 860, 560, 0)
    txt(d, 'INSTEAD...', 540, 480, 72 * back(prog(t, ev(3, 'instead') - 0.3, 0.4)), YEL, stroke=6, shadow=True)
def s4(fr, d, t):
    title(d, ['IT TURNS BACK', 'INTO A BABY'], t, t0=ST[3] + 0.05, colors=[WHITE, PINK])
    bubbles(d, t, 0.6)
    sh = eio(prog(t, ST[3] + 0.1, 1.2)); bl = prog(t, ev(4, 'blob') - 0.3, 0.6)
    if bl < 1: jelly(fr, 540, 740, 320 * (1 - 0.7 * sh), t, 1 - bl)
    blob(d, 540, 800, 90 * eo(bl) * (1 - prog(t, ev(4, 'polyp') - 0.3, 0.6) * 0.5), t, 1.0)
    g = eo(prog(t, ev(4, 'grows') - 0.3, 1.2))
    d.line([(P(200), P(1010)), (P(880), P(1010))], fill=(120, 110, 100, int(255 * min(1, g * 3))), width=P(10))
    for k, x in enumerate([400, 540, 680]):
        polyp(d, x, 1005, (150 - 30 * abs(k - 1)) * g, 1)
    icon(fr, 'baby', 850, 600, 130 * back(prog(t, ev(4, 'baby') - 0.3, 0.4)))
    icon(fr, 'restart', 230, 600, 130 * back(prog(t, ev(4, 'back') - 0.3, 0.4)) * (1 + 0.05 * math.sin(t * 5)))
    pill(d, 'ADULT → BLOB → POLYP', 540, 1200, 46, PINK, DARK, back(prog(t, ev(4, 'polyp') - 0.2, 0.4)))
def s5(fr, d, t):
    title(d, ['AGAIN AND', 'AGAIN'], t, t0=ST[4] + 0.05, colors=[WHITE, YEL])
    icon(fr, 'lab', 540, 620, 160 * back(prog(t, ev(5, 'lab') - 0.3, 0.4)))
    n = int(10 * prog(t, ev(5, 'ten') - 0.3, 1.6) + 0.001)
    for k in range(10):
        x = 150 + (k % 5) * 195; y = 860 + (k // 5) * 190
        s = back(prog(t, ev(5, 'ten') - 0.3 + k * 0.16, 0.35))
        if s > 0: icon(fr, 'restart', x, y, 120 * s)
    txt(d, f'{n}×', 540, 1260, 120, YEL, prog(t, ev(5, 'ten') - 0.3, 0.2), stroke=7, shadow=True)
    pill(d, 'IN 2 YEARS', 540, 1370, 46, WHITE, DARK, back(prog(t, ev(5, 'years') - 0.3, 0.4)))
def s6(fr, d, t):
    title(d, ['THE IMMORTAL', 'JELLYFISH'], t, t0=ST[5] + 0.05, colors=[WHITE, PINK])
    bubbles(d, t)
    jelly(fr, 540, 700, 300, t)
    txt(d, '∞', 540, 470, 120 * back(prog(t, ev(6, 'immortal') - 0.3, 0.4)) * (1 + 0.05 * math.sin(t * 5)), YEL, stroke=6, shadow=True)
    s = back(prog(t, ev(6, 'eaten') - 0.3, 0.4)); icon(fr, 'fish', 230, 1000, 150 * s)
    txt(d, 'EATEN', 230, 1110, 40 * s, RED, stroke=4)
    s = back(prog(t, ev(6, 'sick') - 0.3, 0.4)); txt(d, 'SICK', 540, 1000, 60 * s, RED, stroke=5, shadow=True)
    s = back(prog(t, ev(6, 'age') - 0.3, 0.4)); icon(fr, 'old', 850, 1000, 150 * s)
    if prog(t, ev(6, 'problem') - 0.3, 0.3) > 0:
        d.line([(P(770), P(920)), (P(930), P(1080))], fill=RED + (255,), width=P(14)); d.line([(P(930), P(920)), (P(770), P(1080))], fill=RED + (255,), width=P(14))
        txt(d, 'NOT A PROBLEM', 850, 1130, 36, GREEN, stroke=4)
def s7(fr, d, t):
    bubbles(d, t)
    s = back(prog(t, ST[6] + 0.1, 0.4)); icon(fr, 'old', 330, 760, 230 * s)
    u = prog(t, ev(7, 'restart') - 0.3, 0.5)
    icon(fr, 'restart', 540, 760, 120 * back(u) * (1 + 0.05 * math.sin(t * 6)))
    icon(fr, 'baby', 760, 760, 230 * back(prog(t, ev(7, 'restart'), 0.4)))
    txt(d, 'RESTART', 540, 1030, 90 * back(u), YEL, stroke=6, shadow=True)
    txt(d, 'AT 80?', 540, 1130, 90 * back(prog(t, ev(7, 'eighty') - 0.3, 0.4)), PINK, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
