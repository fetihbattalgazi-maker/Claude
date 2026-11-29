"""LogicCoreLab EN short - Virginia Tech turns PVC into synthetic engine-oil base (Nature, Nov 2026). 4K vertical.
python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('oil', '1f6e2'), ('tube', '1f9ea'), ('trash', '1f5d1'), ('factory', '1f3ed'), ('therm', '1f321'), ('car', '1f697')]:
    load_icon(name, code)

EN = {1: "Scientists just turned one of the hardest plastics to recycle into engine oil.",
      2: "That plastic is PVC, used in pipes, cables and window frames.",
      3: "Its chlorine and additives make it a nightmare to recycle, so very little of it ever gets a second life.",
      4: "A team at Virginia Tech mixed it with a solvent, aluminum chloride, and small molecules called alpha-olefins.",
      5: "Heated to just seventy degrees Celsius for three hours, it became a thick oil, the base of synthetic engine lubricants.",
      6: "The study was published in Nature, and the team is now looking at scaling it up.",
      7: "Today's trash could be tomorrow's engine oil. Follow LogicCoreLab."}
SUB = dict(EN); SUB[7] = "Today's trash could be tomorrow's engine oil.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=0.6)
PVC = (200, 205, 215); OILC = (214, 160, 40); CL = (74, 222, 128)

def pipe(d, cx, cy, s, a=1.0):
    A = int(255 * a); w, h = 260 * s, 80 * s
    d.rounded_rectangle([P(cx - w / 2), P(cy - h / 2), P(cx + w / 2), P(cy + h / 2)], radius=P(12 * s), fill=PVC + (A,))
    d.ellipse([P(cx + w / 2 - 25 * s), P(cy - h / 2 - 8 * s), P(cx + w / 2 + 25 * s), P(cy + h / 2 + 8 * s)], fill=(170, 175, 185, A))
    d.ellipse([P(cx + w / 2 - 14 * s), P(cy - h / 2 + 10 * s), P(cx + w / 2 + 14 * s), P(cy + h / 2 - 10 * s)], fill=(60, 62, 70, A))
def oilpool(d, cx, cy, s, t, a=1.0):
    A = int(255 * a)
    d.ellipse([P(cx - 170 * s), P(cy - 40 * s), P(cx + 170 * s), P(cy + 40 * s)], fill=OILC + (A,))
    d.ellipse([P(cx - 90 * s), P(cy - 18 * s), P(cx + 20 * s), P(cy + 4 * s)], fill=(255, 225, 140, int(A * 0.6)))
def arrow(d, x0, x1, y, p, col=WHITE):
    if p <= 0: return
    xe = x0 + (x1 - x0) * p
    d.line([(P(x0), P(y)), (P(xe), P(y))], fill=col + (255,), width=P(12))
    d.polygon([(P(xe + 30), P(y)), (P(xe - 10), P(y - 28)), (P(xe - 10), P(y + 28))], fill=col + (255,))
def s1(fr, d, t):
    title(d, ['PLASTIC INTO', 'ENGINE OIL'], t, colors=[WHITE, OILC])
    pipe(d, 260, 800, 1.0)
    arrow(d, 420, 600, 800, eo(prog(t, 0.6, 0.8)))
    icon(fr, 'oil', 810, 790, 260 * back(prog(t, 1.2, 0.5)))
    pill(d, 'HARDEST TO RECYCLE', 540, 1080, 50, RED, WHITE, back(prog(t, ev(1, 'hardest') - 0.2, 0.4)))
    icon(fr, 'car', 540, 1230, 130 * back(prog(t, ev(1, 'engine') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['MEET PVC'], t, t0=ST[1] + 0.05, colors=[YEL])
    txt(d, 'PVC', 540, 600, 200 * back(prog(t, ST[1] + 0.1, 0.5)), PVC, stroke=8, shadow=True)
    sp = back(prog(t, ev(2, 'pipes') - 0.2, 0.4)); sc = back(prog(t, ev(2, 'cables') - 0.2, 0.4)); sw = back(prog(t, ev(2, 'window') - 0.2, 0.4))
    if sp > 0: pipe(d, 230, 900, 0.75 * sp)
    if sc > 0:
        for k in range(5):
            r = (40 + k * 18) * sc; d.arc([P(540 - r), P(900 - r), P(540 + r), P(900 + r)], 0, 300, fill=(60, 60, 70, 255) if k % 2 else (230, 60, 60, 255), width=P(10))
    if sw > 0:
        d.rectangle([P(850 - 110 * sw), P(900 - 110 * sw), P(850 + 110 * sw), P(900 + 110 * sw)], outline=PVC + (255,), width=P(20))
        d.line([(P(850), P(900 - 110 * sw)), (P(850), P(900 + 110 * sw))], fill=PVC + (255,), width=P(14))
        d.line([(P(850 - 110 * sw), P(900)), (P(850 + 110 * sw), P(900))], fill=PVC + (255,), width=P(14))
    for x, lab, s in [(230, 'PIPES', sp), (540, 'CABLES', sc), (850, 'WINDOWS', sw)]:
        if s > 0: txt(d, lab, x, 1080, 42 * s, WHITE, stroke=3)
def atom(d, x, y, r, col, lab, a=1.0):
    A = int(255 * a)
    d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=col + (A,), outline=WHITE + (A,), width=P(4))
    txt(d, lab, x, y, r * 0.9, DARK, a)
def s3(fr, d, t):
    title(d, ['A RECYCLING', 'NIGHTMARE'], t, t0=ST[2] + 0.05, colors=[WHITE, RED])
    pipe(d, 540, 640, 1.2, prog(t, ST[2] + 0.1, 0.3))
    c = prog(t, ev(3, 'chlorine') - 0.2, 0.5)
    for k in range(5):
        a = math.radians(k * 72 + t * 40); s = back(prog(t, ev(3, 'chlorine') - 0.2 + k * 0.08, 0.35))
        if s > 0: atom(d, 540 + 230 * math.cos(a), 660 + 120 * math.sin(a), 46 * s, CL, 'Cl')
    pill(d, 'CHLORINE + ADDITIVES', 540, 870, 42, CL, DARK, back(prog(t, ev(3, 'additives') - 0.2, 0.4)))
    icon(fr, 'trash', 540, 1080, 190 * back(prog(t, ev(3, 'little') - 0.3, 0.45)))
    pill(d, 'RARELY RECYCLED', 540, 1240, 46, RED, WHITE, back(prog(t, ev(3, 'second') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['THE RECIPE'], t, t0=ST[3] + 0.05, colors=[CYAN])
    pill(d, 'VIRGINIA TECH', 540, 430, 44, (134, 31, 65), WHITE, back(prog(t, ev(4, 'virginia') - 0.2, 0.4)))
    # beaker
    a = prog(t, ST[3] + 0.1, 0.3); A = int(255 * a)
    d.line([(P(370), P(700)), (P(390), P(1120)), (P(690), P(1120)), (P(710), P(700))], fill=WHITE + (A,), width=P(8), joint='curve')
    lv = 0
    for k, (lab, key, col) in enumerate([('PVC', None, PVC), ('SOLVENT', 'solvent', CYAN), ('AlCl3', 'aluminum', YEL), ('ALPHA-OLEFINS', 'alpha', GREEN)]):
        t0 = (ST[3] + 0.4) if key is None else ev(4, key) - 0.2
        p = prog(t, t0, 0.6)
        if p <= 0: continue
        y = 560 + (1000 - k * 70 - 560) * eo(p)
        if p < 1: pill(d, lab, 540, y, 38, col, DARK)
        else:
            lv += 1; yy = 1110 - lv * 70
            d.rectangle([P(398), P(yy), P(682), P(yy + 70)], fill=col + (170,))
            txt(d, lab, 540, yy + 35, 30, DARK)
def s5(fr, d, t):
    title(d, ['70°C, 3 HOURS'], t, t0=ST[4] + 0.05, colors=[YEL])
    hp_ = eo(prog(t, T[5], D[5] * 0.45))
    icon(fr, 'therm', 260, 700, 260 * back(prog(t, ST[4] + 0.1, 0.4)))
    txt(d, f'{round(70 * hp_)}°C', 260, 900, 80, RED if hp_ > 0.8 else WHITE, stroke=4)
    hrs = eo(prog(t, ev(5, 'three') - 0.2, 1.2))
    d.ellipse([P(680), P(570), P(940), P(830)], outline=WHITE + (255,), width=P(8))
    ang = math.radians(-90 + 360 * 3 * hrs)
    d.line([(P(810), P(700)), (P(810 + 100 * math.cos(ang)), P(700 + 100 * math.sin(ang)))], fill=YEL + (255,), width=P(8))
    txt(d, f'{hrs * 3:.1f} H', 810, 900, 70, WHITE, stroke=4)
    o = prog(t, ev(5, 'oil') - 0.3, 0.8)
    if o > 0: oilpool(d, 540, 1080, back(o), t)
    pill(d, 'SYNTHETIC ENGINE OIL BASE', 540, 1230, 40, OILC, DARK, back(prog(t, ev(5, 'synthetic') - 0.2, 0.4)))
def s6(fr, d, t):
    title(d, ['WHAT\'S NEXT'], t, t0=ST[5] + 0.05, colors=[GREEN])
    pill(d, 'PUBLISHED IN NATURE', 540, 560, 54, WHITE, DARK, back(prog(t, ev(6, 'nature') - 0.3, 0.4)))
    s = back(prog(t, ev(6, 'scaling') - 0.4, 0.5))
    for k in range(3): icon(fr, 'factory', 300 + k * 240, 860 - k * 40, (150 + k * 50) * s)
    arrow(d, 260, 820, 1080, eo(prog(t, ev(6, 'scaling') - 0.2, 0.8)), GREEN)
    pill(d, 'SCALING UP', 540, 1200, 50, GREEN, DARK, back(prog(t, ev(6, 'up') - 0.2, 0.4)))
def s7(fr, d, t):
    icon(fr, 'trash', 290, 700, 220 * back(prog(t, ST[6] + 0.05, 0.4)))
    arrow(d, 430, 620, 700, eo(prog(t, ST[6] + 0.3, 0.6)), YEL)
    icon(fr, 'oil', 790, 690, 240 * back(prog(t, ST[6] + 0.6, 0.45)))
    s = back(prog(t, T[7], 0.4)); txt(d, 'TRASH TODAY,', 540, 960, 68 * s, WHITE, stroke=5, shadow=True)
    txt(d, 'OIL TOMORROW', 540, 1045, 68 * s, OILC, stroke=5, shadow=True)
    tb = ev(7, 'follow') - 0.1
    s = back(prog(t, tb, 0.4)); txt(d, 'LogicCoreLab', 540, 1160, 96 * s, CYAN, stroke=5, shadow=True)
    pill(d, 'FOLLOW FOR MORE', 540, 1280, 44, YEL, DARK, back(prog(t, tb + 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
