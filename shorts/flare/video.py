"""LogicCoreLab EN short - solar flares. Footage: NASA SDO 4K, M6.7 flare of April 17, 2016 (public domain).
Facts: NASA: a large flare can release energy equivalent to millions of 100-megaton hydrogen bombs; sunlight takes ~8 min 20 s
to reach Earth; strong flares cause radio blackouts and GPS errors; SDO observes the Sun continuously (images every ~12 s).
python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from footage import Clip, show, PX, PY, PW, PH
HERE = os.path.dirname(os.path.abspath(__file__))

EN = {1: "This bright flash on the Sun is a solar flare.",
      2: "A big flare can release as much energy as millions of hydrogen bombs, all at once.",
      3: "Its light races to Earth in just over eight minutes.",
      4: "Strong flares can disrupt radio and GPS, so NASA's Solar Dynamics Observatory watches the Sun nonstop."}
SUB = dict(EN)
SUB[4] = "Strong flares can disrupt radio and GPS,|so NASA's Solar Dynamics Observatory watches the Sun nonstop."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
DUR = [ST[1] - ST[0], ST[2] - ST[1], ST[3] - ST[2], TOTAL - ST[3]]
F = 'flare.mp4'
C = [Clip(HERE, 'c1', [(F, 43.6, 'x0.8', None, 0.78)], DUR[0]),
     Clip(HERE, 'c2', [(F, 24.5, None, None, 0.62)], DUR[1]),
     Clip(HERE, 'c3', [(F, 10.0, None, None, 0.5)], DUR[2]),
     Clip(HERE, 'c4', [(F, 51.0, None, 3.0, 0.5), (F, 21.0, None, None, 0.5)], DUR[3])]

def chip(d, s, t, t0, col=CYAN):
    p = back(prog(t, t0, 0.35))
    if p > 0: pill(d, s, PX + 40 + text_w(d, s, 30) / 2 + 10, PY + 50, 30, (8, 10, 28), col, p)
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    d = show(fr, C[0], t, zoom=0.08)
    title(d, ['THIS FLASH IS A', 'SOLAR FLARE'], t, sz=76, colors=[WHITE, GOLD])
    chip(d, 'NASA SDO · APRIL 17, 2016', t, 0.4, GOLD)
def s2(fr, d, t):
    lt = t - ST[1]; d = show(fr, C[1], lt)
    title(d, ['ENERGY OF', 'MILLIONS OF H-BOMBS'], t, t0=ST[1] + 0.02, sz=72, colors=[WHITE, RED])
    p = back(prog(t, ev(2, 'all at once') - 0.2, 0.4))
    if p > 0: pill(d, 'ALL AT ONCE', 540, PY + PH - 70, 40, RED, WHITE, p)
def s3(fr, d, t):
    lt = t - ST[2]; d = show(fr, C[2], lt)
    title(d, ['SUN → EARTH'], t, t0=ST[2] + 0.02, sz=70, colors=[WHITE])
    u = eo(prog(t, ST[2] + 0.2, DUR[2] - 0.5)); s = int(round(500 * u))
    txt(d, f'{s // 60} MIN {s % 60:02d} S', 540, 372, 92, YEL, alpha=min(1, prog(t, ST[2], 0.2)), stroke=6, shadow=True)
    y = PY + PH - 70; x0, x1 = PX + 80, PX + PW - 80
    d.line([(P(x0), P(y)), (P(x1), P(y))], fill=(255, 255, 255, 90), width=P(4))
    txt(d, 'SUN', x0, y - 36, 26, GOLD, anchor='mm', stroke=2, sfill=(0, 0, 0)); txt(d, 'EARTH', x1, y - 36, 26, CYAN, anchor='mm', stroke=2, sfill=(0, 0, 0))
    xx = x0 + (x1 - x0) * u
    d.line([(P(x0), P(y)), (P(xx), P(y))], fill=YEL + (255,), width=P(8))
    d.ellipse([P(xx - 14), P(y - 14), P(xx + 14), P(y + 14)], fill=(255, 250, 200, 255))
def s4(fr, d, t):
    lt = t - ST[3]; d = show(fr, C[3], lt)
    title(d, ['WATCHED', 'NONSTOP'], t, t0=ST[3] + 0.02, sz=76, colors=[WHITE, CYAN])
    for k, (s, w) in enumerate([('RADIO BLACKOUTS', 'radio'), ('GPS ERRORS', 'gps')]):
        p = back(prog(t, ev(4, w) - 0.2, 0.4))
        if p > 0: pill(d, s, 540, PY + PH - 150 + k * 90, 38, RED, WHITE, p)
    chip(d, 'NASA SOLAR DYNAMICS OBSERVATORY', t, ev(4, 'solar') - 0.2, GOLD)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
