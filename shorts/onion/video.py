"""LogicCoreLab EN short - Why onions make you cry (propanethial S-oxide). 4K vertical, logo watermark + end card.
python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('onion', '1f9c5'), ('cry', '1f62d'), ('knife', '1f52a'), ('eye', '1f441'), ('drop', '1f4a7'), ('bug', '1f41b')]:
    load_icon(name, code)

EN = {1: "Why do onions make you cry? It's chemical warfare.",
      2: "When you cut an onion, you break open its cells and mix chemicals that were kept apart.",
      3: "An enzyme turns them into a sulfur compound, and a second enzyme turns that into a gas called propanethial S-oxide.",
      4: "The gas floats up, nerves in your eyes detect it, and your tear glands start flushing it away.",
      5: "It's the onion's way of fighting back against anything that bites it.",
      6: "Tip: a sharp knife crushes fewer cells, so you may cry a little less.",
      7: "Follow LogicCoreLab for more everyday science."}
SUB = dict(EN); SUB[3] = "An enzyme turns them into a sulfur compound,|and a second enzyme turns that into a gas: propanethial S-oxide."
SUB[7] = "Follow LogicCoreLab for more everyday science!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
PURP = (192, 132, 252); GAS = (190, 242, 100); ONI = (232, 190, 120)
_r = random.Random(11)
CELLS = [(170 + (k % 6) * 150 + (75 if (k // 6) % 2 else 0), 620 + (k // 6) * 130) for k in range(30)]
GASP = [(_r.uniform(-1, 1), _r.random(), _r.uniform(8, 16)) for _ in range(36)]

def tears(fr, x, y, t, a=1.0, n=3):
    for k in range(n):
        p = (t * 0.9 + k / n) % 1.0; icon(fr, 'drop', x + (k - 1) * 40, y + 260 * p, 60, alpha=a * (1 - p))
def s1(fr, d, t):
    title(d, ['WHY ONIONS', 'MAKE YOU CRY'], t, colors=[WHITE, ONI])
    icon(fr, 'onion', 540, 800, 400)
    kx = 540 + 260 * math.cos(t * 3); icon(fr, 'knife', kx, 640 + 40 * math.sin(t * 6), 180)
    icon(fr, 'cry', 880, 1060, 170 * back(prog(t, 0.6, 0.4)))
    if t > 0.8: tears(fr, 880, 1110, t, 1.0, 2)
    pill(d, 'CHEMICAL WARFARE', 450, 1120, 48, RED, WHITE, back(prog(t, ev(1, 'warfare') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['YOU BREAK', 'ITS CELLS'], t, t0=ST[1] + 0.05, colors=[WHITE, ONI])
    kx = -100 + 1300 * eio(prog(t, ev(2, 'cut') - 0.2, 1.4))
    for k, (x, y) in enumerate(CELLS):
        a = prog(t, ST[1] + 0.1 + k * 0.01, 0.3)
        if a <= 0: continue
        cut = kx > x and abs(y - 800) < 220
        mix = prog(t, ev(2, 'mix') - 0.3, 0.6) if cut else 0
        d.ellipse([P(x - 62), P(y - 58), P(x + 62), P(y + 58)], fill=(250, 235, 200, int(70 * a)), outline=ONI + (int(255 * a),), width=P(4))
        if not cut or mix < 0.5:
            d.line([(P(x), P(y - 50)), (P(x), P(y + 50))], fill=ONI + (int(200 * a),), width=P(3))
            ox = 22 * (1 - mix)
            d.ellipse([P(x - 30 - ox), P(y - 14), P(x - 2 - ox), P(y + 14)], fill=PURP + (int(255 * a),))
            d.ellipse([P(x + 2 + ox), P(y - 14), P(x + 30 + ox), P(y + 14)], fill=GREEN + (int(255 * a),))
        else:
            for j in range(4):
                ang = t * 3 + j * 1.6 + k; d.ellipse([P(x + 22 * math.cos(ang) - 10), P(y + 18 * math.sin(ang) - 10), P(x + 22 * math.cos(ang) + 10), P(y + 18 * math.sin(ang) + 10)], fill=(PURP if j % 2 else GREEN) + (255,))
    if 0 < kx < 1180: d.line([(P(kx), P(540)), (P(kx), P(1040))], fill=(230, 235, 245, 255), width=P(8))
    pill(d, 'CHEMICALS MIX', 540, 1200, 48, YEL, DARK, back(prog(t, ev(2, 'mix') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['THE CHAIN', 'REACTION'], t, t0=ST[2] + 0.05, colors=[WHITE, GAS])
    steps = [('SULFUR COMPOUNDS', PURP, ST[2] + 0.2), ('ENZYME 1', CYAN, ev(3, 'enzyme') - 0.2), ('SULFENIC ACID', YEL, ev(3, 'sulfur') - 0.1),
             ('ENZYME 2 (LFS)', CYAN, ev(3, 'second') - 0.2), ('PROPANETHIAL S-OXIDE', GAS, ev(3, 'propanethial') - 0.2)]
    y = 540
    for k, (lab, col, t0) in enumerate(steps):
        s = back(prog(t, t0, 0.4))
        if s > 0:
            enz = 'ENZYME' in lab
            pill(d, lab, 540, y, 36 if enz else 44, col, DARK, s)
            if k < len(steps) - 1 and prog(t, t0 + 0.2, 0.3) > 0:
                a = prog(t, t0 + 0.2, 0.3); d.line([(P(540), P(y + 40)), (P(540), P(y + 95))], fill=WHITE + (int(220 * a),), width=P(6))
                d.polygon([(P(540), P(y + 110)), (P(522), P(y + 88)), (P(558), P(y + 88))], fill=WHITE + (int(220 * a),))
        y += 145
    g = prog(t, ev(3, 'gas') - 0.2, 0.6)
    for dx, ph, r in GASP[:20]:
        if g <= 0: break
        p = (t * 0.4 + ph) % 1.0; x = 540 + 300 * dx; yy = 1170 - 120 * p
        d.ellipse([P(x - r), P(yy - r), P(x + r), P(yy + r)], fill=GAS + (int(160 * g * (1 - p)),))
def s4(fr, d, t):
    title(d, ['IT HITS', 'YOUR EYES'], t, t0=ST[3] + 0.05, colors=[WHITE, GAS])
    icon(fr, 'onion', 540, 1150, 220 * back(prog(t, ST[3] + 0.1, 0.4)))
    for dx, ph, r in GASP:
        p = (t * 0.45 + ph) % 1.0; x = 540 + 160 * dx * (1 - p) + 30 * math.sin(t * 2 + ph * 6); y = 1040 - 420 * p
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=GAS + (int(170 * (1 - p) * prog(t, ST[3] + 0.2, 0.4)),))
    icon(fr, 'eye', 540, 560, 200 * back(prog(t, ev(4, 'eyes') - 0.4, 0.4)))
    ne = prog(t, ev(4, 'nerves') - 0.2, 0.4)
    if ne > 0:
        for k in range(3):
            r = 120 + ((t * 120 + k * 50) % 150); d.ellipse([P(540 - r), P(560 - r * 0.7), P(540 + r), P(560 + r * 0.7)], outline=YEL + (int(200 * ne * (1 - (r - 120) / 150)),), width=P(4))
    if t > ev(4, 'tear') - 0.2: tears(fr, 540, 660, t)
    pill(d, 'NERVES DETECT IT', 260, 820, 36, YEL, DARK, back(ne))
    pill(d, 'TEARS FLUSH IT', 820, 820, 36, CYAN, DARK, back(prog(t, ev(4, 'tear') - 0.2, 0.4)))
def s5(fr, d, t):
    title(d, ['A DEFENSE', 'WEAPON'], t, t0=ST[4] + 0.05, colors=[WHITE, RED])
    icon(fr, 'onion', 540, 820, 330 * back(prog(t, ST[4] + 0.1, 0.4)))
    bt = ev(5, 'bites') - 0.6; bx = 980 - 260 * eo(prog(t, bt, 0.5)) + 380 * eio(prog(t, bt + 0.7, 0.6))
    icon(fr, 'bug', bx, 830, 160)
    if t > bt + 0.5:
        g = 1 - prog(t, bt + 1.4, 0.5)
        for dx, ph, r in GASP[:14]:
            ang = ph * 6.28; rr = 60 + 140 * ((t * 0.8 + ph) % 1.0)
            d.ellipse([P(700 + rr * math.cos(ang) - r), P(830 + rr * math.sin(ang) - r), P(700 + rr * math.cos(ang) + r), P(830 + rr * math.sin(ang) + r)], fill=GAS + (int(170 * g),))
    pill(d, 'BITE IT? GET GASSED', 540, 1150, 46, RED, WHITE, back(prog(t, ev(5, 'fighting') - 0.2, 0.4)))
def s6(fr, d, t):
    title(d, ['PRO TIP'], t, t0=ST[5] + 0.05, colors=[YEL])
    for x, lab, col, n_broken, key in [(300, 'DULL KNIFE', RED, 9, 'tip'), (780, 'SHARP KNIFE', GREEN, 3, 'sharp')]:
        s = back(prog(t, ev(6, key) - 0.2, 0.4))
        if s <= 0: continue
        icon(fr, 'knife', x, 560, 150 * s)
        for k in range(9):
            r_, c_ = divmod(k, 3); cx, cy = x - 110 + c_ * 110, 760 + r_ * 110
            broken = k < n_broken and prog(t, ev(6, 'crushes') - 0.2, 0.3) > 0
            d.ellipse([P(cx - 45 * s), P(cy - 42 * s), P(cx + 45 * s), P(cy + 42 * s)], fill=((RED if broken else ONI) + (220,)))
        txt(d, lab, x, 1110, 40 * s, col, stroke=3)
    pill(d, 'SHARP KNIFE = FEWER TEARS', 540, 1230, 44, GREEN, DARK, back(prog(t, ev(6, 'less') - 0.3, 0.4)))
def s7(fr, d, t):
    icon(fr, 'onion', 540, 760, 300 * back(prog(t, ST[6] + 0.05, 0.4)))
    s = back(prog(t, T[7], 0.4)); txt(d, 'EVERYDAY SCIENCE', 540, 1060, 70 * s, ONI, stroke=5, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
