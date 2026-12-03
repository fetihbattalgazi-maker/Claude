"""LogicCoreLab EN short - Lake Natron (Tanzania): caustic, hot, preserves carcasses; yet it is the main breeding ground of
lesser flamingos. Hook = open loop (who raises babies here?) paid off at ~70%. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
import engine as _E
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('flamingo', '1f9a9'), ('egg', '1f95a'), ('therm', '1f321'), ('fox', '1f98a'), ('salt', '1f9c2'), ('q', '2753')]:
    load_icon(name, code)
_fl = _E._raw['flamingo']
_E._raw['shadow'] = Image.merge('RGBA', (*[Image.new('L', _fl.size, 8)] * 3, _fl.getchannel('A')))
_g = ImageOps.grayscale(_fl.convert('RGB')).point(lambda v: 150 + v // 3)
_E._raw['stone'] = Image.merge('RGBA', (_g, _g, _g, _fl.getchannel('A')))

EN = {1: "There's a lake in Africa that seems to turn animals into stone, yet one animal raises its babies there on purpose.",
      2: "Lake Natron, in Tanzania, is so alkaline that its water can burn skin and eyes, and it can get as hot as sixty degrees Celsius.",
      3: "Animals that die there get coated in salty minerals and dry out, so they look like statues.",
      4: "It's the same kind of salt ancient Egyptians used to make mummies: natron.",
      5: "So who would raise a family here? Flamingos. Most of the world's lesser flamingos are born on this lake.",
      6: "Their tough legs can handle the water, and predators can't reach their nests. The deadliest lake is the safest nursery. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "There's a lake in Africa that seems to turn animals into stone,|yet one animal raises its babies there on purpose."
SUB[2] = "Lake Natron, in Tanzania, is so alkaline that its water can burn|skin and eyes, and it can get as hot as 60°C."
SUB[6] = "Their tough legs can handle the water, and predators can't reach|their nests. The deadliest lake is the safest nursery. Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[6] + D[6] + 0.45
LAKE = (200, 50, 40); PINK = (251, 113, 133); SALT = (240, 236, 225)
_r = random.Random(8)
FLOCK = [(_r.uniform(90, 990), _r.uniform(940, 1180), _r.uniform(70, 120), _r.uniform(0, 6.28)) for _ in range(22)]
CRUST = [(_r.uniform(-1, 1), _r.uniform(-1, 1), _r.uniform(4, 10)) for _ in range(60)]

def lake(d, t, y=1060, a=1.0, w=980, h=330):
    A = int(255 * a)
    for k in range(6):
        f = k / 6; c = (int(LAKE[0] + 50 * f), int(LAKE[1] + 60 * f), int(LAKE[2] + 30 * f))
        d.ellipse([P(540 - w / 2 * (1 - f * 0.6)), P(y - h / 2 * (1 - f * 0.6)), P(540 + w / 2 * (1 - f * 0.6)), P(y + h / 2 * (1 - f * 0.6))], fill=c + (A,))
    for k in range(5):
        xx = 540 + (k - 2) * 170 + 30 * math.sin(t + k); yy = y + 40 * math.sin(k * 1.7)
        d.arc([P(xx - 60), P(yy - 10), P(xx + 60), P(yy + 10)], 200, 340, fill=(255, 200, 180, int(120 * a)), width=P(4))
def steam(d, t, y, a=1.0):
    for k in range(8):
        p = (t * 0.5 + k / 8) % 1.0; x = 160 + k * 110 + 20 * math.sin(t * 2 + k); yy = y - 220 * p
        r = 18 + 30 * p; d.ellipse([P(x - r), P(yy - r), P(x + r), P(yy + r)], fill=(255, 255, 255, int(60 * a * (1 - p))))
def s1(fr, d, t):
    title(d, ['THE LAKE THAT TURNS', 'ANIMALS TO STONE'], t, sz=72, colors=[WHITE, LAKE])
    lake(d, t, 1120, 1.0, 1000, 300)
    icon(fr, 'stone', 300, 760, 300)
    s = prog(t, ev(1, 'yet') - 0.3, 0.5)
    icon(fr, 'shadow', 760, 760, 300 * back(s) if s > 0 else 0)
    if s > 0:
        icon(fr, 'q', 760, 720, 160 * back(prog(t, ev(1, 'yet'), 0.4)) * (1 + 0.08 * math.sin(t * 7)))
        icon(fr, 'egg', 860, 920, 110 * back(prog(t, ev(1, 'babies') - 0.3, 0.4)))
    pill(d, 'WHO LIVES HERE?', 540, 1300, 54, YEL, DARK, back(prog(t, ev(1, 'purpose') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['BURNING', 'WATER'], t, t0=ST[1] + 0.05, colors=[WHITE, LAKE])
    lake(d, t, 1080); steam(d, t, 1000)
    pill(d, 'LAKE NATRON, TANZANIA', 540, 500, 44, WHITE, DARK, back(prog(t, ev(2, 'natron') - 0.3, 0.4)))
    s = back(prog(t, ev(2, 'alkaline') - 0.3, 0.45)); txt(d, 'pH ~10.5', 300, 690, 90 * s, YEL, stroke=6, shadow=True)
    txt(d, 'CAUSTIC', 300, 790, 46 * s, RED, stroke=4)
    s2_ = back(prog(t, ev(2, 'hot') - 0.3, 0.45))
    icon(fr, 'therm', 700, 720, 150 * s2_); txt(d, '60°C', 830, 720, 80 * s2_, RED, stroke=6, shadow=True)
def s3(fr, d, t):
    title(d, ['NATURE\'S', 'STATUES'], t, t0=ST[2] + 0.05, colors=[WHITE, SALT])
    d.polygon([(P(300), P(1010)), (P(380), P(900)), (P(720), P(890)), (P(800), P(1010))], fill=(70, 60, 55, 255))
    c = prog(t, ev(3, 'coated') - 0.3, 1.4)
    icon(fr, 'flamingo' if c < 0.5 else 'stone', 550, 720, 330)
    if c > 0:
        for x, y, r in CRUST[:int(60 * c)]:
            d.ellipse([P(550 + 140 * x - r), P(720 + 150 * y - r), P(550 + 140 * x + r), P(720 + 150 * y + r)], fill=SALT + (220,))
    pill(d, 'COATED IN MINERALS', 540, 1100, 46, SALT, DARK, back(prog(t, ev(3, 'minerals') - 0.3, 0.4)))
    pill(d, 'DRIED OUT', 540, 1200, 46, YEL, DARK, back(prog(t, ev(3, 'dry') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['MUMMY', 'SALT'], t, t0=ST[3] + 0.05, colors=[WHITE, YEL])
    a = prog(t, ST[3] + 0.1, 0.4); A = int(255 * a)
    d.polygon([(P(330), P(1000)), (P(560), P(620)), (P(790), P(1000))], fill=(234, 196, 120, A))
    d.polygon([(P(560), P(620)), (P(790), P(1000)), (P(600), P(1000))], fill=(0, 0, 0, int(50 * a)))
    icon(fr, 'salt', 870, 900, 170 * back(prog(t, ev(4, 'salt') - 0.3, 0.4)))
    s = back(prog(t, ev(4, 'natron') - 0.3, 0.45)); txt(d, 'NATRON', 540, 1120, 110 * s, SALT, stroke=7, shadow=True)
    pill(d, 'USED BY ANCIENT EGYPTIANS', 540, 1240, 42, YEL, DARK, back(prog(t, ev(4, 'egyptians') - 0.3, 0.4)))
def s5(fr, d, t):
    tf = ev(5, 'flamingos') - 0.3
    if t < tf: title(d, ['WHO WOULD', 'NEST HERE?'], t, t0=ST[4] + 0.05, colors=[WHITE, YEL])
    else: title(d, ['THE ANSWER:', 'FLAMINGOS'], t, t0=tf, colors=[WHITE, PINK])
    lake(d, t, 1080)
    if t < tf:
        icon(fr, 'shadow', 540, 720, 340); icon(fr, 'q', 540, 680, 170 * (1 + 0.08 * math.sin(t * 7)))
    else:
        u = prog(t, tf, 0.35); flash = 1 - u
        icon(fr, 'flamingo', 540, 720, 340 * (1 + 0.1 * flash))
        if flash > 0: d.ellipse([P(540 - 300), P(720 - 300), P(540 + 300), P(720 + 300)], fill=(255, 255, 255, int(120 * flash)))
        n = int(len(FLOCK) * eo(prog(t, ev(5, 'most') - 0.3, 1.0)))
        for x, y, sz, ph in FLOCK[:n]: icon(fr, 'flamingo', x, y + 6 * math.sin(t * 3 + ph), sz)
    pill(d, 'MOST LESSER FLAMINGOS ARE BORN HERE', 540, 1290, 36, PINK, DARK, back(prog(t, ev(5, 'born') - 0.3, 0.4)))
def s6(fr, d, t):
    title(d, ['WHY IT', 'WORKS'], t, t0=ST[5] + 0.05, colors=[WHITE, GREEN])
    lake(d, t, 1060, 1.0, 1000, 280)
    d.ellipse([P(380), P(990), P(700), P(1100)], fill=SALT + (255,))
    icon(fr, 'flamingo', 470, 900, 200); icon(fr, 'egg', 600, 1010, 90)
    pill(d, 'TOUGH LEGS', 280, 620, 42, PINK, DARK, back(prog(t, ev(6, 'legs') - 0.3, 0.4)))
    s = back(prog(t, ev(6, 'predators') - 0.3, 0.4))
    icon(fr, 'fox', 860, 650, 160 * s)
    if s > 0.3:
        d.line([(P(780), P(570)), (P(940), P(730))], fill=RED + (255,), width=P(14)); d.line([(P(940), P(570)), (P(780), P(730))], fill=RED + (255,), width=P(14))
    s2_ = back(prog(t, ev(6, 'deadliest') - 0.3, 0.4))
    txt(d, 'DEADLIEST LAKE =', 540, 1230, 66 * s2_, WHITE, stroke=6, shadow=True)
    txt(d, 'SAFEST NURSERY', 540, 1320, 66 * s2_, PINK, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6], ST, fade_in={1, 2, 3, 4, 5}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
