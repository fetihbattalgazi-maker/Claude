"""LogicCoreLab EN short - Webb's First Deep Field (SMACS 0723, July 2022): patch of sky ~ a grain of sand at arm's length;
thousands of galaxies; some light >13 billion years old; infrared sees through dust (Cosmic Cliffs, Carina Nebula).
Footage: NASA "First Images from the James Webb Space Telescope (Official NASA Highlights)" (public domain).
python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
from _fshort import chip, bottom_pill, sub_pill, bignum
HERE = os.path.dirname(os.path.abspath(__file__))
EN = {1: "Almost every speck of light in this picture is a whole galaxy.",
      2: "This is Webb's first deep field. It covers a patch of sky about the size of a grain of sand held at arm's length.",
      3: "Some of that light left its galaxy more than thirteen billion years ago.",
      4: "And because Webb sees in infrared, it can look through cosmic dust, revealing these cliffs where new stars are born."}
SUB = dict(EN)
SUB[2] = "This is Webb's first deep field. It covers a patch of sky|about the size of a grain of sand held at arm's length."
SUB[3] = "Some of that light left its galaxy|more than 13 billion years ago."
SUB[4] = "And because Webb sees in infrared, it can look through cosmic dust,|revealing these cliffs where new stars are born."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
V = 'webb.mp4'
C = [Clip(HERE, 'c1', [(V, 47.0, 'x0.9', None, 0.5)], DUR[0]),
     Clip(HERE, 'c2', [(V, 37.0, 'x0.55', None, 0.55)], DUR[1]),
     Clip(HERE, 'c3', [(V, 173.0, 'x0.42', None, 0.6)], DUR[2]),
     Clip(HERE, 'c4', [(V, 79.0, 'x0.28', None, 0.5)], DUR[3])]
CR = 'IMAGES: NASA, ESA, CSA, STScI'
def s1(fr, d, t):
    d = show(fr, C[0], t, credit=CR, zoom=0.08)
    title(d, ['EVERY DOT IS', 'A GALAXY'], t, sz=82, colors=[WHITE, CYAN])
    chip(d, 'JAMES WEBB SPACE TELESCOPE', t, 0.5, GOLD)
def s2(fr, d, t):
    d = show(fr, C[1], t - ST[1], credit=CR, zoom=0.1)
    title(d, ['THIS TINY PATCH', 'OF SKY'], t, t0=ST[1] + 0.02, sz=80, colors=[WHITE, YEL])
    bottom_pill(d, "= A GRAIN OF SAND AT ARM'S LENGTH", t, ev(2, 'grain') - 0.3, WHITE, sz=34)
def s3(fr, d, t):
    d = show(fr, C[2], t - ST[2], credit=CR, zoom=0.06)
    title(d, ['LIGHT THAT LEFT'], t, t0=ST[2] + 0.02, sz=74, colors=[WHITE])
    bignum(d, '13+ BILLION YEARS AGO', t, ev(3, 'thirteen') - 0.3, YEL, sz=72)
def s4(fr, d, t):
    d = show(fr, C[3], t - ST[3], credit=CR, zoom=0.06)
    title(d, ['IT SEES', 'THROUGH DUST'], t, t0=ST[3] + 0.02, sz=82, colors=[WHITE, GOLD])
    chip(d, 'INFRARED · CARINA NEBULA', t, ev(4, 'infrared') - 0.2, CYAN)
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
