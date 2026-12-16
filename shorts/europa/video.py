"""LogicCoreLab EN short - Europa may hold about twice the water of Earth's oceans (NASA), under an ice shell estimated
~15-25 km thick; Europa Clipper launched Oct 14, 2024, arrives at Jupiter in 2030, ~49 Europa flybys, assesses habitability.
Footage: NASA/JPL-Caltech Europa Clipper mission trailer (animation + launch; public domain).  python3 video.py ..."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
from _fshort import chip, bottom_pill, sub_pill, bignum
HERE = os.path.dirname(os.path.abspath(__file__))
EN = {1: "This icy moon of Jupiter may hold twice as much water as all of Earth's oceans.",
      2: "It's called Europa. Beneath an ice shell miles thick, scientists believe there's a global ocean of salty water.",
      3: "In 2024, NASA launched Europa Clipper to find out if that ocean could support life.",
      4: "It's set to reach Jupiter in 2030, and fly past Europa dozens of times."}
SUB = dict(EN)
SUB[2] = "It's called Europa. Beneath an ice shell miles thick,|scientists believe there's a global ocean of salty water."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
V = 'europa.mp4'
C = [Clip(HERE, 'c1', [(V, 23.0, None, 2.0, 0.5), (V, 25.0, None, None, 0.55)], DUR[0]),
     Clip(HERE, 'c2', [(V, 27.0, None, 1.6, 0.5), (V, 28.0, 'x0.55', None, 0.5)], DUR[1]),
     Clip(HERE, 'c3', [(V, 31.0, 'x0.68', None, 0.5)], DUR[2]),
     Clip(HERE, 'c4', [(V, 54.0, None, 2.8, 0.5), (V, 61.0, None, None, 0.5)], DUR[3])]
CR = 'VIDEO: NASA/JPL-CALTECH · ANIMATION'
def s1(fr, d, t):
    d = show(fr, C[0], t, credit=CR)
    title(d, ['2X THE WATER OF', "EARTH'S OCEANS"], t, sz=76, colors=[CYAN, WHITE])
    chip(d, "JUPITER'S MOON EUROPA", t, 0.5, GOLD)
def s2(fr, d, t):
    d = show(fr, C[1], t - ST[1], credit=CR)
    title(d, ['AN OCEAN', 'UNDER THE ICE'], t, t0=ST[1] + 0.02, sz=82, colors=[WHITE, CYAN])
    bottom_pill(d, 'SALTY · GLOBAL · HIDDEN', t, ev(2, 'global') - 0.3, CYAN)
def s3(fr, d, t):
    d = show(fr, C[2], t - ST[2], credit=CR)
    title(d, ['COULD IT', 'HOLD LIFE?'], t, t0=ST[2] + 0.02, sz=82, colors=[WHITE, GREEN])
    chip(d, 'EUROPA CLIPPER · LAUNCHED OCT 2024', t, ST[2] + 0.3, WHITE)
def s4(fr, d, t):
    d = show(fr, C[3], t - ST[3], credit=CR)
    title(d, ['ARRIVING', '2030'], t, t0=ST[3] + 0.02, sz=82, colors=[WHITE, YEL])
    bottom_pill(d, 'DOZENS OF EUROPA FLYBYS', t, ev(4, 'dozens') - 0.3, YEL)
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
