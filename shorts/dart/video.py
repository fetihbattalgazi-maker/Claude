"""LogicCoreLab EN short - NASA DART (Double Asteroid Redirection Test): launched Nov 2021, hit Dimorphos on Sept 26, 2022
at ~6.1 km/s (~22,000 km/h); orbit period around Didymos shortened by ~32 min (11 h 55 -> 11 h 23). First planetary-defense
test. Footage: NASA "DART Recap Video" (DRACO + LICIACube images, animation; public domain).  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
from _fshort import chip, bottom_pill, sub_pill, bignum
HERE = os.path.dirname(os.path.abspath(__file__))
EN = {1: "In 2022, NASA crashed a spacecraft into an asteroid. On purpose.",
      2: "The DART spacecraft flew for ten months, then hit the asteroid Dimorphos at about twenty-two thousand kilometers per hour.",
      3: "These are its last images, sent back seconds before impact.",
      4: "And it worked. The asteroid's orbit got thirty-two minutes shorter. Humanity's first real test of planetary defense."}
SUB = dict(EN)
SUB[2] = "The DART spacecraft flew for ten months, then hit the asteroid Dimorphos|at about 22,000 km per hour."
SUB[4] = "And it worked. The asteroid's orbit got 32 minutes shorter.|Humanity's first real test of planetary defense."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
V = 'dart.mp4'
C = [Clip(HERE, 'c1', [(V, 92.0, None, None, (0.5, 0.45, 1.25))], DUR[0]),
     Clip(HERE, 'c2', [(V, 45.0, None, 2.6, (0.5, 0.5, 1.1)), (V, 48.3, 'x0.8', None, (0.62, 0.35, 1.35))], DUR[1]),
     Clip(HERE, 'c3', [(V, 56.6, 'x0.75', None, (0.62, 0.35, 1.8))], DUR[2]),
     Clip(HERE, 'c4', [(V, 87.0, None, 2.6, (0.6, 0.4, 1.3)), (V, 93.0, 'x0.5', None, (0.5, 0.45, 1.25))], DUR[3])]
CR = 'VIDEO: NASA/JHUAPL/ASI'
def s1(fr, d, t):
    d = show(fr, C[0], t, credit=CR)
    title(d, ['NASA HIT AN', 'ASTEROID'], t, sz=82, colors=[WHITE, YEL])
    chip(d, 'ON PURPOSE', t, ev(1, 'purpose') - 0.25, RED)
def s2(fr, d, t):
    d = show(fr, C[1], t - ST[1], credit=CR)
    title(d, ['DART VS', 'DIMORPHOS'], t, t0=ST[1] + 0.02, sz=82, colors=[WHITE, CYAN])
    bottom_pill(d, '~22,000 KM/H', t, ev(2, 'twenty') - 0.3, YEL, sz=48)
def s3(fr, d, t):
    d = show(fr, C[2], t - ST[2], credit=CR, zoom=0.1)
    title(d, ['ITS LAST', 'IMAGES'], t, t0=ST[2] + 0.02, sz=82, colors=[WHITE, RED])
    chip(d, 'REAL CAMERA · SEPT 26, 2022', t, ST[2] + 0.3, WHITE)
def s4(fr, d, t):
    d = show(fr, C[3], t - ST[3], credit=CR)
    title(d, ['IT', 'WORKED'], t, t0=ST[3] + 0.02, sz=82, colors=[WHITE, GREEN])
    bignum(d, 'ORBIT: -32 MIN', t, ev(4, 'thirty') - 0.3, YEL, y=1180, sz=70)
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
