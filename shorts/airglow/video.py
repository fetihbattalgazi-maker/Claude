"""LogicCoreLab EN short - airglow. Footage: NASA Goddard "The Secrets behind Earth's Multi-colored Glow" (ICON, 2018; ISS
imagery; public domain). Facts: atoms/molecules excited by daytime sunlight emit light at night; green 557.7 nm oxygen line
peaks ~90-100 km; red 630 nm oxygen line comes from ~150-300 km.  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
HERE = os.path.dirname(os.path.abspath(__file__))

EN = {1: "Earth glows in the dark, even far away from city lights.",
      2: "From space, astronauts see a thin band of green and red light wrapping the whole planet. It's called airglow.",
      3: "By day, sunlight energizes atoms and molecules high in the atmosphere. At night, they release that energy as light.",
      4: "Green comes mostly from oxygen about a hundred kilometers up. Red comes from oxygen even higher."}
SUB = dict(EN)
SUB[2] = "From space, astronauts see a thin band of green and red light|wrapping the whole planet. It's called airglow."
SUB[3] = "By day, sunlight energizes atoms and molecules high in the atmosphere.|At night, they release that energy as light."
SUB[4] = "Green comes mostly from oxygen about 100 km up.|Red comes from oxygen even higher."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
A = 'airglow.mp4'
C = [Clip(HERE, 'c1', [(A, 76.2, None, None, 0.5)], DUR[0]),
     Clip(HERE, 'c2', [(A, 25.0, None, 4.5, 0.5), (A, 162.0, None, None, 0.5)], DUR[1]),
     Clip(HERE, 'c3', [(A, 31.0, None, 2.9, 0.4), (A, 157.0, None, None, 0.5)], DUR[2]),
     Clip(HERE, 'c4', [(A, 36.0, 'x0.6', None, 0.34)], DUR[3])]

def chip(d, s, t, t0, col=CYAN):
    p = back(prog(t, t0, 0.35))
    if p > 0: pill(d, s, PX + 40 + text_w(d, s, 30) / 2 + 10, PY + 50, 30, (8, 10, 28), col, p)
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    d = show(fr, C[0], t)
    title(d, ['EARTH GLOWS', 'IN THE DARK'], t, sz=80, colors=[WHITE, GREEN])
    chip(d, 'VIEW FROM THE SPACE STATION', t, 0.4)
def s2(fr, d, t):
    lt = t - ST[1]; d = show(fr, C[1], lt)
    title(d, ["IT'S CALLED"], t, t0=ST[1] + 0.02, sz=66, colors=[WHITE])
    p = back(prog(t, ev(2, 'airglow') - 0.25, 0.45))
    if p > 0: txt(d, 'AIRGLOW', 540, 365, 100 * p, GREEN, stroke=6, shadow=True)
    for k, (s, col, w) in enumerate([('GREEN', GREEN, 'green'), ('RED', RED, 'red')]):
        q = back(prog(t, ev(2, w) - 0.15, 0.35))
        if q > 0: pill(d, s, 430 + k * 220, PY + PH - 70, 40, (8, 10, 28), col, q)
def s3(fr, d, t):
    lt = t - ST[2]; d = show(fr, C[2], lt)
    title(d, ['SUNLIGHT BY DAY →', 'LIGHT AT NIGHT'], t, t0=ST[2] + 0.02, sz=70, colors=[GOLD, CYAN])
    chip(d, 'DAY: ATOMS ABSORB ENERGY', t, ST[2] + 0.3, GOLD)
    p = back(prog(t, ev(3, 'at night') - 0.2, 0.4))
    if p > 0: pill(d, 'NIGHT: THEY GLOW', 540, PY + PH - 70, 40, (8, 10, 28), CYAN, p)
def s4(fr, d, t):
    lt = t - ST[3]; d = show(fr, C[3], lt)
    title(d, ['GREEN: ~100 KM UP'], t, t0=ST[3] + 0.02, sz=70, colors=[GREEN])
    p = prog(t, ev(4, 'red') - 0.2, 0.45)
    if p > 0: txt(d, 'RED: EVEN HIGHER', 540, 362, 70 * back(p), RED, stroke=5, shadow=True)
    chip(d, 'BOTH FROM OXYGEN', t, ST[3] + 0.4, WHITE)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
