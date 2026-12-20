"""LogicCoreLab EN short - Artemis II saw a ~54-minute total solar eclipse from behind the Moon (April 6, 2026), vs a max of
~7.5 min (7 min 32 s) of totality seen from Earth. Footage: NASA "Welcome Home, Artemis II" (public domain).
python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
HERE = os.path.dirname(os.path.abspath(__file__))

EN = {1: "These astronauts watched a solar eclipse that lasted almost an hour.",
      2: "In April 2026, Artemis II swung around the far side of the Moon.",
      3: "From there, the Moon looked big enough to hide the Sun for nearly fifty-four minutes, leaving only its glowing corona.",
      4: "From Earth, a total eclipse never lasts more than about seven and a half minutes."}
SUB = dict(EN)
SUB[3] = "From there, the Moon looked big enough to hide the Sun|for nearly 54 minutes, leaving only its glowing corona."
SUB[4] = "From Earth, a total eclipse never lasts|more than about 7.5 minutes."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
V = 'artemis_home.mp4'
C = [Clip(HERE, 'c1', [(V, 54.3, 'x0.9', None, 0.62)], DUR[0]),
     Clip(HERE, 'c2', [(V, 39.2, None, 1.6, 0.5), (V, 43.1, 'x0.85', None, 0.5)], DUR[1]),
     Clip(HERE, 'c3', [(V, 35.0, 'x0.9', 2.9, 0.5), (V, 58.6, 'x0.9', None, 0.7)], DUR[2]),
     Clip(HERE, 'c4', [(V, 64.1, None, 2.6, 0.5), (V, 67.9, 'x0.5', None, 0.5)], DUR[3])]

def chip(d, s, t, t0, col=CYAN):
    p = back(prog(t, t0, 0.35))
    if p > 0: pill(d, s, PX + 40 + text_w(d, s, 30) / 2 + 10, PY + 50, 30, (8, 10, 28), col, p)
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    d = show(fr, C[0], t)
    title(d, ['A SOLAR ECLIPSE', 'THAT LASTED ~1 HOUR'], t, sz=74, colors=[WHITE, YEL])
    chip(d, 'SEEN FROM BEHIND THE MOON', t, 0.6, YEL)
def s2(fr, d, t):
    lt = t - ST[1]; d = show(fr, C[1], lt)
    title(d, ['THE FAR SIDE', 'OF THE MOON'], t, t0=ST[1] + 0.02, sz=74, colors=[WHITE, CYAN])
    chip(d, 'ARTEMIS II · APRIL 2026', t, ST[1] + 0.3)
def s3(fr, d, t):
    lt = t - ST[2]; d = show(fr, C[2], lt)
    title(d, ['TOTALITY FROM SPACE'], t, t0=ST[2] + 0.02, sz=70, colors=[WHITE])
    p = eo(prog(t, ev(3, 'fifty') - 0.9, 1.3))
    if t > ev(3, 'fifty') - 0.9:
        txt(d, f'{int(round(54 * p))} MIN', 540, 372, 92, YEL, stroke=6, shadow=True)
    chip(d, 'ONLY THE CORONA GLOWS', t, ev(3, 'corona') - 0.2, WHITE)
def s4(fr, d, t):
    lt = t - ST[3]; d = show(fr, C[3], lt)
    title(d, ['SPACE VS EARTH'], t, t0=ST[3] + 0.02, sz=70, colors=[WHITE])
    # comparison bars on a dark band at the bottom of the panel
    a = eo(prog(t, ST[3] + 0.2, 0.4))
    if a > 0:
        y0 = PY + PH - 250
        d.rounded_rectangle([P(PX + 20), P(y0), P(PX + PW - 20), P(PY + PH - 20)], radius=P(26), fill=(6, 8, 22, int(200 * a)))
        L = PW - 440
        for k, (lab, val, col, t0) in enumerate([('ARTEMIS II', 54.0, YEL, ST[3] + 0.3), ('FROM EARTH', 7.5, CYAN, ev(4, 'seven') - 0.5)]):
            y = y0 + 70 + k * 100; u = eo(prog(t, t0, 0.9))
            txt(d, lab, PX + 50, y, 30, WHITE, a, anchor='lm')
            x0 = PX + 270; d.rounded_rectangle([P(x0), P(y - 20), P(x0 + L), P(y + 20)], radius=P(20), fill=(255, 255, 255, int(30 * a)))
            if u > 0:
                d.rounded_rectangle([P(x0), P(y - 20), P(x0 + max(40, L * val / 54 * u)), P(y + 20)], radius=P(20), fill=col + (255,))
                txt(d, f'{val * u:.1f} MIN' if val < 10 else f'{int(round(val * u))} MIN', x0 + max(40, L * val / 54 * u) + 14, y, 28, col, anchor='lm')
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
