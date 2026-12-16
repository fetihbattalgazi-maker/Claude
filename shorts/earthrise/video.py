"""LogicCoreLab EN short - Earthrise: photographed by Apollo 8's Bill Anders on Dec 24, 1968. Quote (Anders): "We came all
this way to explore the Moon, and the most important thing is that we discovered the Earth." Footage: NASA "Earthrise:
A Conversation with Apollo 8 Astronaut Bill Anders" (public domain).  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
from _fshort import chip, bottom_pill, sub_pill, bignum
HERE = os.path.dirname(os.path.abspath(__file__))
EN = {1: "This one photo changed how we see our own planet.",
      2: "On Christmas Eve, 1968, Apollo 8 astronaut Bill Anders saw Earth rising over the Moon, and grabbed a color camera.",
      3: "His picture, Earthrise, showed our whole world as a small, fragile marble in the dark.",
      4: "As Anders put it: we came all this way to explore the Moon, and the most important thing is that we discovered the Earth."}
SUB = dict(EN)
SUB[2] = "On Christmas Eve, 1968, Apollo 8 astronaut Bill Anders|saw Earth rising over the Moon, and grabbed a color camera."
SUB[4] = "As Anders put it: we came all this way to explore the Moon,|and the most important thing is that we discovered the Earth."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
V = 'earthrise.mp4'
C = [Clip(HERE, 'c1', [(V, 68.0, None, None, 0.5)], DUR[0]),
     Clip(HERE, 'c2', [(V, 160.5, 'x1.3', None, 0.5)], DUR[1]),
     Clip(HERE, 'c3', [(V, 246.0, None, None, 0.5)], DUR[2]),
     Clip(HERE, 'c4', [(V, 39.0, None, 4.5, 0.55), (V, 69.5, None, None, 0.5)], DUR[3])]
CR = 'VIDEO: NASA'
def s1(fr, d, t):
    d = show(fr, C[0], t, credit=CR, zoom=0.08)
    title(d, ['THE PHOTO THAT', 'CHANGED EVERYTHING'], t, sz=72, colors=[WHITE, CYAN])
    chip(d, 'EARTHRISE · APOLLO 8', t, 0.5, GOLD)
def s2(fr, d, t):
    d = show(fr, C[1], t - ST[1], credit=CR)
    title(d, ['CHRISTMAS EVE', '1968'], t, t0=ST[1] + 0.02, sz=82, colors=[WHITE, YEL])
    bottom_pill(d, '"HAND ME A ROLL OF COLOR, QUICK!"', t, ev(2, 'grabbed') - 0.3, WHITE, sz=32)
def s3(fr, d, t):
    d = show(fr, C[2], t - ST[2], credit=CR)
    title(d, ['A FRAGILE MARBLE', 'IN THE DARK'], t, t0=ST[2] + 0.02, sz=76, colors=[WHITE, CYAN])
def s4(fr, d, t):
    d = show(fr, C[3], t - ST[3], credit=CR, zoom=0.05)
    title(d, ['"WE DISCOVERED', 'THE EARTH"'], t, t0=ST[3] + 0.02, sz=80, colors=[WHITE, GREEN])
    chip(d, 'BILL ANDERS, APOLLO 8', t, ST[3] + 0.4, GOLD)
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
