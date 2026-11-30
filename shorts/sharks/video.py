"""LogicCoreLab EN short - Sharks are older than trees (~450 Mya vs ~390 Mya); ocean sharks & rays -71% since 1970
(Pacoureau et al., Nature 2021). 4K vertical, logo watermark + subscribe-bar end card. python3 video.py info | preview | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('shark', '1f988'), ('tree', '1f333'), ('dino', '1f995'), ('flower', '1f338'), ('comet', '2604'),
                   ('hook', '1f3a3'), ('q', '2753')]:
    load_icon(name, code)

EN = {1: "Sharks are older than trees.",
      2: "The first sharks showed up about four hundred and fifty million years ago.",
      3: "The first real trees didn't appear until about three hundred and ninety million years ago.",
      4: "That makes sharks older than dinosaurs, older than flowers, and way older than us.",
      5: "They made it through at least four of Earth's five mass extinctions, including the one that wiped out the dinosaurs.",
      6: "But since nineteen seventy, ocean shark numbers have dropped by about seventy percent, mostly from overfishing.",
      7: "Four hundred and fifty million years of survival. Let's not end it now. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "The first sharks showed up about 450 million years ago."
SUB[3] = "The first real trees didn't appear|until about 390 million years ago."
SUB[6] = "But since 1970, ocean shark numbers have dropped|by about 70%, mostly from overfishing."
SUB[7] = "450 million years of survival. Let's not end it now.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
SEA = (56, 189, 248); TREE = (74, 222, 128); DINO = (163, 230, 53); FLO = (244, 114, 182)
AX0, AX1, AXY = 110, 970, 1000
def mx(mya): return AX0 + (AX1 - AX0) * (500 - mya) / 500
MARKS = [('shark', 450, SEA, 'SHARKS', 450), ('tree', 390, TREE, 'TREES', 390), ('dino', 230, DINO, 'DINOSAURS', 230),
         ('flower', 130, FLO, 'FLOWERS', 130), (None, 0.3, WHITE, 'HUMANS', 0)]

def swim(fr, x, y, size, t, a=1.0):
    icon(fr, 'shark', x + 12 * math.sin(t * 2.2), y + 14 * math.sin(t * 3.1), size, alpha=a)
def axis(d, a, shown_to=500):
    A = int(255 * a)
    d.line([(P(AX0), P(AXY)), (P(AX1), P(AXY))], fill=WHITE + (A,), width=P(6))
    for m in (500, 400, 300, 200, 100, 0):
        x = mx(m); d.line([(P(x), P(AXY - 12)), (P(x), P(AXY + 12))], fill=WHITE + (A,), width=P(4))
        txt(d, str(m), x, AXY + 45, 32, WHITE, a)
    txt(d, 'MILLION YEARS AGO', 540, AXY + 100, 34, (190, 200, 230), a)
def marker(fr, d, k, s, t):
    ic, mya, col, lab, num = MARKS[k]
    if s <= 0.02: return
    x = mx(mya); up = 1 if k % 2 == 0 else 0
    yi = AXY - (330 if up else 170)
    d.line([(P(x), P(AXY)), (P(x), P(yi + 70 * s))], fill=col + (int(220 * min(1, s)),), width=P(5))
    d.ellipse([P(x - 14), P(AXY - 14), P(x + 14), P(AXY + 14)], fill=col + (255,))
    if ic: icon(fr, ic, x, yi, 130 * s)
    else: person(d, x - 10, yi + 10, 120 * s, WHITE)
    txt(d, lab, x, yi - 95 * s, 34 * s, col, stroke=3)
def s1(fr, d, t):
    title(d, ['SHARKS ARE', 'OLDER THAN TREES'], t, colors=[WHITE, SEA])
    swim(fr, 380, 760, 420, t)
    icon(fr, 'tree', 830, 860, 220 * (0.9 + 0.1 * math.sin(t * 2)))
    icon(fr, 'q', 900, 680, 110 * back(prog(t, 0.6, 0.4)))
    pill(d, 'NO, REALLY', 540, 1130, 52, YEL, DARK, back(prog(t, ev(1, 'trees') - 0.1, 0.4)))
def s2(fr, d, t):
    title(d, ['450 MILLION', 'YEARS AGO'], t, t0=ST[1] + 0.05, colors=[SEA, WHITE])
    a = prog(t, ST[1] + 0.1, 0.3); axis(d, a)
    marker(fr, d, 0, back(prog(t, ev(2, 'first') - 0.2, 0.45)), t)
    n = int(450 * eo(prog(t, ev(2, 'four') - 0.3, 1.2)))
    txt(d, f'{n},000,000 YEARS', 540, 1260, 70, SEA, prog(t, ev(2, 'four') - 0.3, 0.2), stroke=5, shadow=True)
def s3(fr, d, t):
    title(d, ['TREES CAME', 'LATER'], t, t0=ST[2] + 0.05, colors=[WHITE, TREE])
    axis(d, 1.0); marker(fr, d, 0, 1.0, t)
    marker(fr, d, 1, back(prog(t, ev(3, 'trees') - 0.2, 0.45)), t)
    g = prog(t, ev(3, 'ninety') - 0.2, 0.5)
    if g > 0:
        x0, x1 = mx(450), mx(390); y = AXY + 160
        d.line([(P(x0), P(y)), (P(x0 + (x1 - x0) * eo(g)), P(y))], fill=YEL + (255,), width=P(8))
        pill(d, '~60 MILLION YEARS EARLIER', 540, 1260, 44, YEL, DARK, back(g))
def s4(fr, d, t):
    title(d, ['OLDER THAN', 'EVERYTHING'], t, t0=ST[3] + 0.05, colors=[WHITE, YEL])
    axis(d, 1.0)
    for k, key in enumerate([None, None, 'dinosaurs', 'flowers', 'us']):
        s = 1.0 if key is None else back(prog(t, ev(4, key) - 0.3, 0.45))
        marker(fr, d, k, s, t)
def s5(fr, d, t):
    title(d, ['SURVIVED', 'MASS EXTINCTIONS'], t, t0=ST[4] + 0.05, colors=[WHITE, RED])
    xs = [150, 345, 540, 735, 930]; labs = ['445', '372', '252', '201', '66']
    for k, (x, lab) in enumerate(zip(xs, labs)):
        a = back(prog(t, ST[4] + 0.2 + k * 0.15, 0.4))
        if a <= 0.02: continue
        d.ellipse([P(x - 75 * a), P(700 - 75 * a), P(x + 75 * a), P(700 + 75 * a)], fill=(255, 255, 255, 30), outline=RED + (255,), width=P(5))
        txt(d, lab, x, 700, 46 * a, WHITE, stroke=3); txt(d, 'MYA', x, 810, 30 * a, (190, 200, 230))
        c = prog(t, ev(5, 'four') - 0.2 + k * 0.12, 0.3) if k > 0 else 0
        if c > 0:
            d.line([(P(x - 30), P(890)), (P(x - 8), P(915)), (P(x + 32), P(860))], fill=GREEN + (int(255 * c),), width=P(12), joint='curve')
        if k == 0: icon(fr, 'q', x, 890, 70 * back(prog(t, ev(5, 'four') - 0.2, 0.4)))
    kt = ev(5, 'dinosaurs') - 0.6
    if t > kt:
        u = eo(prog(t, kt, 0.6)); icon(fr, 'comet', 930 + 300 * (1 - u), 520 - 250 * (1 - u), 150)
        if u >= 1: icon(fr, 'dino', 930, 1060, 150 * (1 - prog(t, kt + 0.7, 0.6)))
    swim(fr, 400, 1080, 200 * back(prog(t, ev(5, 'made') - 0.2, 0.4)), t)
def s6(fr, d, t):
    title(d, ['BUT NOW', '−71%'], t, t0=ST[5] + 0.05, colors=[WHITE, RED])
    p = eio(prog(t, ev(6, 'dropped') - 0.3, 1.6))
    n = 14; alive = round(n * (1 - 0.71 * p))
    for k in range(n):
        r_, c_ = divmod(k, 7); x = 170 + c_ * 123; y = 560 + r_ * 150
        icon(fr, 'shark', x, y, 110, alpha=1.0 if k < alive else 0.18)
    base, full = 1150, 300
    for x, lab, f, col in [(330, '1970', 1.0, SEA), (750, 'TODAY', 1 - 0.71 * p, RED)]:
        hgt = full * f; d.rounded_rectangle([P(x - 100), P(base - hgt), P(x + 100), P(base)], radius=P(14), fill=col + (255,))
        txt(d, lab, x, base + 40, 40, WHITE, stroke=3)
    icon(fr, 'hook', 540, 960, 150 * back(prog(t, ev(6, 'overfishing') - 0.3, 0.4)))
    pill(d, 'OCEANIC SHARKS & RAYS', 540, 1260, 40, WHITE, DARK, back(prog(t, ev(6, 'ocean') - 0.2, 0.4)))
def s7(fr, d, t):
    swim(fr, 540, 760, 420 * back(prog(t, ST[6] + 0.05, 0.45)), t)
    s = back(prog(t, T[7] + 0.2, 0.4)); txt(d, '450,000,000 YEARS', 540, 1040, 70 * s, SEA, stroke=6, shadow=True)
    s2_ = back(prog(t, ev(7, 'end') - 0.3, 0.4)); txt(d, "LET'S NOT END IT", 540, 1140, 70 * s2_, WHITE, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
