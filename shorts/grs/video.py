"""LogicCoreLab EN short - Jupiter's Great Red Spot: wider than Earth; observed continuously since 1878 (150+ years);
~41,000 km long axis in the late 1800s, ~16,000 km in 2017; growing taller as it shrinks (Simon et al. 2018, NASA).
Footage: NASA Goddard SVS 12878 (public domain).  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
from _fshort import chip, bottom_pill, sub_pill, bignum
HERE = os.path.dirname(os.path.abspath(__file__))
EN = {1: "This storm on Jupiter is wider than our entire planet.",
      2: "It's called the Great Red Spot, and it has been raging for over a century and a half.",
      3: "But it's shrinking. In the late 1800s, it was about forty-one thousand kilometers across. By 2017, it was about sixteen thousand.",
      4: "And as it shrinks, it's growing taller, like clay on a potter's wheel."}
SUB = dict(EN)
SUB[3] = "But it's shrinking. In the late 1800s, it was about 41,000 km across.|By 2017, it was about 16,000."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
G = 'grs.mp4'
C = [Clip(HERE, 'c1', [(G, 92.0, None, None, 0.5)], DUR[0]),
     Clip(HERE, 'c2', [(G, 33.5, None, 2.6, 0.5), (G, 61.0, None, None, 0.5)], DUR[1]),
     Clip(HERE, 'c3', [(G, 51.4, None, None, 0.55)], DUR[2]),
     Clip(HERE, 'c4', [(G, 115.0, 'x0.6', None, 0.5)], DUR[3])]
def s1(fr, d, t):
    d = show(fr, C[0], t, credit='VIDEO: NASA/GSFC')
    title(d, ['WIDER THAN', 'THE EARTH'], t, sz=82, colors=[WHITE, GOLD])
    chip(d, "THAT'S EARTH, TO SCALE", t, 0.5, CYAN)
def s2(fr, d, t):
    d = show(fr, C[1], t - ST[1], credit='VIDEO: NASA/GSFC')
    title(d, ['THE GREAT', 'RED SPOT'], t, t0=ST[1] + 0.02, sz=82, colors=[WHITE, RED])
    bottom_pill(d, 'RAGING FOR 150+ YEARS', t, ev(2, 'century') - 0.3, GOLD)
def s3(fr, d, t):
    d = show(fr, C[2], t - ST[2], credit='VIDEO: NASA/GSFC')
    title(d, ["IT'S SHRINKING"], t, t0=ST[2] + 0.02, sz=76, colors=[WHITE])
    if t < ev(3, 'by 2017') - 0.3: bignum(d, '1800s: ~41,000 KM', t, ev(3, 'forty') - 0.3, GOLD, sz=78)
    else: bignum(d, '2017: ~16,000 KM', t, ev(3, 'by 2017') - 0.3, CYAN, sz=78)
def s4(fr, d, t):
    d = show(fr, C[3], t - ST[3], credit='VIDEO: NASA/GSFC')
    title(d, ['SMALLER BUT', 'TALLER'], t, t0=ST[3] + 0.02, sz=82, colors=[WHITE, GREEN])
    bottom_pill(d, "LIKE CLAY ON A POTTER'S WHEEL", t, ev(4, 'clay') - 0.3, WHITE)
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
