"""LogicCoreLab EN short - Artemis II crew (Wiseman, Glover, Koch, Hansen) reached ~406,771 km from Earth on April 6, 2026,
beating Apollo 13's 400,171 km (April 1970) by ~6,600 km; splashdown in the Pacific off San Diego April 10, 2026
(9 d 1 h 32 m). Footage: NASA "Artemis II Mission Recap" + "Welcome Home, Artemis II" (public domain).
python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
HERE = os.path.dirname(os.path.abspath(__file__))

EN = {1: "These four people have traveled farther from Earth than any humans in history.",
      2: "On Artemis II, they looped around the Moon and reached about four hundred and six thousand kilometers from home.",
      3: "That beat Apollo 13's record by about sixty-six hundred kilometers. A record that had stood for fifty-six years.",
      4: "After nine days in space, they splashed down safely in the Pacific."}
SUB = dict(EN)
SUB[2] = "On Artemis II, they looped around the Moon|and reached about 406,000 km from home."
SUB[3] = "That beat Apollo 13's record by about 6,600 km.|A record that had stood for 56 years."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
R, H2 = 'artemis_recap.mp4', 'artemis_home.mp4'
C = [Clip(HERE, 'c1', [(R, 4.0, 2.9, None, 0.5)], DUR[0]),
     Clip(HERE, 'c2', [(R, 36.0, 0.9, 1.5, 0.5), (R, 98.0, 'x0.8', 2.0, 0.5), (R, 102.0, 'x0.8', None, 0.6)], DUR[1]),
     Clip(HERE, 'c3', [(R, 96.0, 1.9, 3.0, 0.55), (H2, 43.1, 'x0.8', None, 0.5)], DUR[2]),
     Clip(HERE, 'c4', [(R, 158.0, None, 1.8, 0.5), (R, 178.2, 1.6, 1.6, 0.5), (R, 180.0, None, None, 0.45)], DUR[3])]

def chip(d, s, t, t0, col=CYAN):
    p = back(prog(t, t0, 0.35))
    if p > 0: pill(d, s, PX + 40 + text_w(d, s, 30) / 2 + 10, PY + 50, 30, (8, 10, 28), col, p)
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    d = show(fr, C[0], t)
    title(d, ['FARTHEST HUMANS', 'IN HISTORY'], t, sz=78, colors=[WHITE, YEL])
    chip(d, 'THE ARTEMIS II CREW', t, 0.5)
def s2(fr, d, t):
    lt = t - ST[1]; d = show(fr, C[1], lt)
    title(d, ['AROUND THE MOON'], t, t0=ST[1] + 0.02, sz=70, colors=[WHITE])
    t0 = ev(2, 'four') - 0.4; p = eo(prog(t, t0, 1.6))
    if t > t0: txt(d, f'{int(round(406771 * p)):,} KM', 540, 372, 92, YEL, stroke=6, shadow=True)
    chip(d, 'ARTEMIS II · APRIL 6, 2026', t, ST[1] + 0.3)
def s3(fr, d, t):
    lt = t - ST[2]; d = show(fr, C[2], lt)
    title(d, ['NEW RECORD', '+6,600 KM'], t, t0=ST[2] + 0.02, sz=74, colors=[WHITE, GREEN])
    a = eo(prog(t, ST[2] + 0.2, 0.4))
    if a > 0:
        y0 = PY + PH - 250
        d.rounded_rectangle([P(PX + 20), P(y0), P(PX + PW - 20), P(PY + PH - 20)], radius=P(26), fill=(6, 8, 22, int(200 * a)))
        L = PW - 560; x0 = PX + 330
        txt(d, 'SCALE ZOOMED IN', PX + PW - 50, y0 + 22, 18, GRAY, a, anchor='rm')
        for k, (lab, val, col, t0) in enumerate([('APOLLO 13 · 1970', 400171, GRAY, ST[2] + 0.3), ('ARTEMIS II · 2026', 406771, YEL, ST[2] + 0.9)]):
            y = y0 + 70 + k * 100; u = eo(prog(t, t0, 0.8))
            txt(d, lab, PX + 50, y, 28, WHITE, a, anchor='lm')
            # scale zoomed to 390k..410k so the gap is visible
            f = (val - 390000) / 20000
            d.rounded_rectangle([P(x0), P(y - 20), P(x0 + L), P(y + 20)], radius=P(20), fill=(255, 255, 255, int(30 * a)))
            if u > 0:
                xe = x0 + max(40, L * f * u)
                d.rounded_rectangle([P(x0), P(y - 20), P(xe), P(y + 20)], radius=P(20), fill=col + (255,))
                txt(d, f'{int(round(val * u / 1000))}K KM' if u < 1 else f'{val:,}', xe + 14, y, 26, col, anchor='lm')
    p = back(prog(t, ev(3, 'fifty') - 0.3, 0.4))
    if p > 0: pill(d, 'STOOD FOR 56 YEARS', 540, PY + 60, 32, RED, WHITE, p)
def s4(fr, d, t):
    lt = t - ST[3]; d = show(fr, C[3], lt)
    title(d, ['HOME SAFE'], t, t0=ST[3] + 0.02, sz=78, colors=[GREEN])
    chip(d, 'PACIFIC SPLASHDOWN · APRIL 10, 2026', t, ST[3] + 0.3, WHITE)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
