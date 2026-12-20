"""LogicCoreLab EN short - Botanically, bananas (and grapes, tomatoes, avocados) are berries: fleshy fruit from one flower
with a single ovary, seeds inside. Strawberries are 'aggregate accessory fruits'; the 'seeds' outside are achenes, each a
tiny fruit. FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('banana', '1f34c'), ('straw', '1f353'), ('grape', '1f347'), ('tomato', '1f345'), ('avo', '1f951'), ('flower', '1f338'), ('ok', '2705'), ('no', '274c'), ('micro', '1f52c')]:
    load_icon(name, code)

EN = {1: "Bananas are berries. Strawberries are not.",
      2: "To a botanist, a berry is a fruit that grows from one flower with one ovary, with its seeds inside the flesh.",
      3: "Bananas, grapes, tomatoes, and even avocados fit that rule.",
      4: "Strawberries don't. Their seeds sit on the outside, and each one is actually a tiny fruit of its own."}
SUB = dict(EN)
SUB[2] = "To a botanist, a berry is a fruit that grows from|one flower with one ovary, with its seeds inside the flesh."
SUB[4] = "Strawberries don't. Their seeds sit on the outside,|and each one is actually a tiny fruit of its own."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
BAN = (250, 220, 80); STR = (239, 68, 68)

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    title(d, ['BANANAS ARE BERRIES', "STRAWBERRIES AREN'T"], t, sz=74, colors=[BAN, STR])
    icon(fr, 'banana', 300, 780, 330 * (1 + 0.03 * math.sin(t * 4)))
    icon(fr, 'straw', 780, 780, 300 * (1 + 0.03 * math.sin(t * 4 + 1)))
    icon(fr, 'ok', 300, 1040, 120)
    icon(fr, 'no', 780, 1040, 120 * back(prog(t, ev(1, 'strawberries') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ["WHAT MAKES", 'A BERRY?'], t, t0=ST[1] + 0.02, colors=[WHITE, YEL])
    icon(fr, 'flower', 250, 620, 200)
    txt(d, '→', 430, 620, 110, WHITE, stroke=5, alpha=prog(t, ev(2, 'grows') - 0.3, 0.3))
    s = eo(prog(t, ev(2, 'grows') - 0.1, 0.6))
    if s > 0:   # cross-section: fleshy berry with seeds inside
        cx, cy, r = 720, 620, 150 * s
        d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=(120, 60, 160, 255), outline=(70, 30, 100, 255), width=P(8))
        d.ellipse([P(cx - r * 0.8), P(cy - r * 0.8), P(cx + r * 0.8), P(cy + r * 0.8)], fill=(200, 140, 220, 255))
        for k in range(6):
            a = k * 1.047 + 0.3; x, y = cx + r * 0.4 * math.cos(a), cy + r * 0.4 * math.sin(a)
            d.ellipse([P(x - 14 * s), P(y - 22 * s), P(x + 14 * s), P(y + 22 * s)], fill=(60, 30, 20, 255))
    for k, (lab, w) in enumerate([('ONE FLOWER', 'one flower'), ('ONE OVARY', 'ovary'), ('SEEDS INSIDE', 'seeds')]):
        s = back(prog(t, ev(2, w) - 0.3, 0.4))
        if s > 0:
            icon(fr, 'ok', 300, 900 + k * 110, 80 * s)
            txt(d, lab, 380, 900 + k * 110, 54 * s, WHITE, stroke=5, anchor='lm')
def s3(fr, d, t):
    title(d, ['THESE ARE', 'ALL BERRIES'], t, t0=ST[2] + 0.02, colors=[WHITE, GREEN])
    for k, (ic, w) in enumerate([('banana', 'bananas'), ('grape', 'grapes'), ('tomato', 'tomatoes'), ('avo', 'avocados')]):
        s = back(prog(t, ev(3, w) - 0.3, 0.4)); x, y = 320 + (k % 2) * 440, 650 + (k // 2) * 380
        if s > 0:
            icon(fr, ic, x, y, 260 * s)
            icon(fr, 'ok', x + 110, y + 110, 80 * s)
def s4(fr, d, t):
    title(d, ['STRAWBERRY?', 'NOT A BERRY'], t, t0=ST[3] + 0.02, colors=[STR, WHITE])
    cx, cy = 540, 800
    icon(fr, 'straw', cx, cy, 480)
    s = prog(t, ev(4, 'outside') - 0.3, 0.5)
    if s > 0:
        wob = 10 * math.sin(t * 6)
        txt(d, '→', cx - 300 + wob, cy + 40, 130 * eo(s), YEL, stroke=6, shadow=True)
        txt(d, '←', cx + 300 - wob, cy + 40, 130 * eo(s), YEL, stroke=6, shadow=True)
    pill(d, 'SEEDS ON THE OUTSIDE', 540, 1100, 44, YEL, DARK, back(prog(t, ev(4, 'outside') - 0.2, 0.4)))
    pill(d, 'EACH ONE = A TINY FRUIT', 540, 1200, 44, GREEN, DARK, back(prog(t, ev(4, 'tiny') - 0.3, 0.4)))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
