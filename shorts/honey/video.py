"""LogicCoreLab EN short - Why honey (almost) never spoils: low water, acidity, hydrogen peroxide (glucose oxidase).
4K vertical, logo watermark + subscribe-bar end card. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('honey', '1f36f'), ('bee', '1f41d'), ('germ', '1f9a0'), ('orange', '1f34a'), ('aid', '1fa79'),
                   ('vase', '1f3fa'), ('bread', '1f35e'), ('drop', '1f4a7')]:
    load_icon(name, code)

EN = {1: "Archaeologists found honey in ancient Egyptian tombs that was thousands of years old, and it was still edible.",
      2: "Honey has so little water that any bacteria trying to grow in it get sucked dry.",
      3: "It's also acidic, about as acidic as orange juice.",
      4: "And bees add an enzyme that slowly makes hydrogen peroxide, the same stuff in a first aid kit.",
      5: "Keep the lid on and keep water out, and honey can last basically forever.",
      6: "The one food in your kitchen that might outlive you. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "Archaeologists found honey in ancient Egyptian tombs|that was thousands of years old, and it was still edible."
SUB[6] = "The one food in your kitchen that might outlive you.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[6] + D[6] + 0.45
HON = (251, 191, 36); AMB = (217, 119, 6)
_r = random.Random(17)
GERMS = [(_r.uniform(0, 6.28), _r.uniform(0.0, 1.0)) for _ in range(8)]

def glow(d, cx, cy, r, col, a=1.0):
    for k in range(6, 0, -1):
        rr = r * k / 6; d.ellipse([P(cx - rr), P(cy - rr), P(cx + rr), P(cy + rr)], fill=col + (int(a * 14),))
def drip(d, x, y0, t, a=1.0, n=3):
    for k in range(n):
        p = (t * 0.6 + k / n) % 1.0; y = y0 + 220 * p; r = 16 * (1 - p * 0.4)
        d.ellipse([P(x + (k - 1) * 70 - r), P(y - r * 1.3), P(x + (k - 1) * 70 + r), P(y + r)], fill=HON + (int(230 * a * (1 - p)),))
def s1(fr, d, t):
    title(d, ['3,000-YEAR-OLD', 'HONEY'], t, colors=[WHITE, HON])
    glow(d, 540, 780, 380, HON)
    icon(fr, 'vase', 300, 840, 260 * back(prog(t, 0.3, 0.45)))
    icon(fr, 'honey', 620, 780, 380 * (1 + 0.03 * math.sin(t * 3)))
    pill(d, 'FOUND IN EGYPTIAN TOMBS', 540, 1120, 46, HON, DARK, back(prog(t, ev(1, 'egyptian') - 0.3, 0.4)))
    pill(d, 'STILL EDIBLE', 540, 1230, 56, GREEN, DARK, back(prog(t, ev(1, 'edible') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['GERMS GET', 'SUCKED DRY'], t, t0=ST[1] + 0.05, colors=[WHITE, HON])
    a = prog(t, ST[1] + 0.1, 0.3)
    d.ellipse([P(260), P(560), P(820), P(1120)], fill=HON + (int(235 * a),)); glow(d, 540, 840, 420, HON, a)
    d.ellipse([P(330), P(610), P(470), P(700)], fill=(255, 240, 180, int(120 * a)))
    dry = prog(t, ev(2, 'sucked') - 0.4, 1.2)
    for ang, ph in GERMS:
        u = eo(prog(t, ST[1] + 0.3 + ph * 0.6, 0.8)); rr = 420 - 170 * u
        x, y = 540 + rr * math.cos(ang), 840 + rr * math.sin(ang)
        sz = 110 * (1 - 0.65 * dry) * back(prog(t, ST[1] + 0.2 + ph * 0.3, 0.4))
        icon(fr, 'germ', x, y, sz, alpha=1 - 0.5 * dry)
        if dry > 0 and dry < 1:
            for j in range(2):
                q = (dry * 2 + j * 0.5) % 1.0; ox, oy = x + (rr * 0.0 + 90 * q) * math.cos(ang), y + 90 * q * math.sin(ang)
                d.ellipse([P(ox - 8), P(oy - 10), P(ox + 8), P(oy + 8)], fill=(120, 200, 255, int(220 * (1 - q))))
    pill(d, 'ONLY ~17% WATER', 540, 1240, 48, WHITE, DARK, back(prog(t, ev(2, 'water') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['IT\'S', 'ACIDIC'], t, t0=ST[2] + 0.05, colors=[WHITE, YEL])
    a = prog(t, ST[2] + 0.1, 0.4); x0, x1, y = 110, 970, 900
    cols = [(220, 38, 38), (239, 68, 68), (249, 115, 22), (251, 146, 60), (250, 204, 21), (234, 179, 8), (163, 230, 53), (74, 222, 128),
            (45, 212, 191), (34, 211, 238), (56, 189, 248), (96, 165, 250), (129, 140, 248), (139, 92, 246), (124, 58, 237)]
    for k in range(15):
        xa = x0 + (x1 - x0) * k / 15; xb = x0 + (x1 - x0) * (k + 1) / 15
        if prog(t, ST[2] + 0.1 + k * 0.03, 0.2) > 0: d.rectangle([P(xa), P(y - 45), P(xb), P(y + 45)], fill=cols[k] + (255,))
    for v in (0, 7, 14): txt(d, str(v), x0 + (x1 - x0) * (v + 0.5) / 15, y + 90, 40, WHITE, a, stroke=3)
    txt(d, 'ACID', x0 + 40, y - 100, 36, RED, a, stroke=3); txt(d, 'NEUTRAL', 540, y - 100, 36, GREEN, a, stroke=3)
    m = eo(prog(t, ev(3, 'acidic') - 0.3, 0.8)); hx = x0 + (x1 - x0) * (7.5 - 3.6 * m) / 15
    if m > 0:
        d.polygon([(P(hx), P(y + 55)), (P(hx - 26), P(y + 100)), (P(hx + 26), P(y + 100))], fill=WHITE + (255,))
        icon(fr, 'honey', hx, 640, 170)
    icon(fr, 'orange', 720, 640, 150 * back(prog(t, ev(3, 'orange') - 0.3, 0.4)))
    pill(d, 'pH ≈ 3.9', 540, 1150, 60, YEL, DARK, back(prog(t, ev(3, 'acidic') - 0.1, 0.4)))
def s4(fr, d, t):
    title(d, ['BUILT-IN', 'ANTISEPTIC'], t, t0=ST[3] + 0.05, colors=[WHITE, CYAN])
    bx = 220 + 120 * math.sin(t * 1.4); by = 640 + 50 * math.sin(t * 3.1)
    icon(fr, 'bee', bx, by, 200 * back(prog(t, ST[3] + 0.1, 0.4)))
    icon(fr, 'honey', 560, 820, 280 * back(prog(t, ST[3] + 0.2, 0.4)))
    pill(d, 'ENZYME: GLUCOSE OXIDASE', 540, 1060, 40, YEL, DARK, back(prog(t, ev(4, 'enzyme') - 0.2, 0.4)))
    g = prog(t, ev(4, 'hydrogen') - 0.3, 0.4)
    if g > 0:
        for k in range(10):
            p = (t * 0.5 + k / 10) % 1.0; x = 640 + 260 * (k % 5) / 4 - 60; y = 900 - 360 * p
            r = 10 + 8 * (k % 3); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=CYAN + (int(220 * g * (1 - p)),), width=P(4))
        txt(d, 'H₂O₂', 860, 700, 80 * back(g), CYAN, stroke=5, shadow=True)
    icon(fr, 'aid', 860, 1180, 150 * back(prog(t, ev(4, 'aid') - 0.4, 0.4)))
def s5(fr, d, t):
    title(d, ['KEEP IT', 'SEALED'], t, t0=ST[4] + 0.05, colors=[WHITE, GREEN])
    icon(fr, 'honey', 540, 840, 340 * back(prog(t, ST[4] + 0.1, 0.4)))
    l = eo(prog(t, ev(5, 'lid') - 0.3, 0.5))
    if l > 0:
        y = 560 + 112 * l; d.rounded_rectangle([P(400), P(y - 28), P(680), P(y + 28)], radius=P(14), fill=(180, 120, 40, int(255 * l)), outline=WHITE + (int(255 * l),), width=P(4))
    w = prog(t, ev(5, 'water') - 0.3, 0.4)
    if w > 0:
        icon(fr, 'drop', 860, 640, 130 * back(w))
        d.line([(P(800), P(580)), (P(920), P(700))], fill=RED + (255,), width=P(14)); d.line([(P(920), P(580)), (P(800), P(700))], fill=RED + (255,), width=P(14))
    s = back(prog(t, ev(5, 'forever') - 0.3, 0.45))
    txt(d, '∞', 540, 1150, 170 * s * (1 + 0.05 * math.sin(t * 5)), HON, stroke=6, shadow=True)
def s6(fr, d, t):
    glow(d, 540, 760, 360, HON)
    icon(fr, 'bread', 400, 820, 260 * back(prog(t, ST[5] + 0.05, 0.4)))
    icon(fr, 'honey', 660, 740, 280 * back(prog(t, ST[5] + 0.15, 0.4)))
    drip(d, 560, 880, t, prog(t, ST[5] + 0.4, 0.3))
    s = back(prog(t, ev(6, 'outlive') - 0.4, 0.4)); txt(d, 'MIGHT', 540, 1110, 80 * s, WHITE, stroke=6, shadow=True)
    txt(d, 'OUTLIVE YOU', 540, 1200, 80 * s, HON, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6], ST, fade_in={1, 2, 3, 4, 5}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
