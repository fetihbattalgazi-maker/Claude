"""LogicCoreLab EN short - Cleopatra (b. 69 BC) lived closer to the Moon landing (1969) than to the Great Pyramid (~2560 BC).
4K vertical, logo watermark + subscribe-bar end card. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('crown', '1f451'), ('rocket', '1f680'), ('moon', '1f311'), ('hour', '23f3'), ('scroll', '1f4dc')]:
    load_icon(name, code)

EN = {1: "Cleopatra lived closer in time to the Moon landing than to the building of the Great Pyramid.",
      2: "The Great Pyramid of Giza was finished around twenty-five sixty B.C.",
      3: "Cleopatra was born in sixty-nine B.C., about twenty-five hundred years later.",
      4: "The Moon landing was in nineteen sixty-nine, about two thousand years after her.",
      5: "So to Cleopatra, the pyramids were already ancient history, older to her than she is to us.",
      6: "History is way longer than it feels. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "The Great Pyramid of Giza was finished around 2560 BC."
SUB[3] = "Cleopatra was born in 69 BC,|about 2,500 years later."
SUB[4] = "The Moon landing was in 1969,|about 2,000 years after her."
SUB[6] = "History is way longer than it feels.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[6] + D[6] + 0.45
SAND = (234, 196, 120); GOLD2 = (250, 204, 21); SPACE = (147, 197, 253)
AXY = 1080
def X(year): return 90 + 900 * (year + 2700) / 4800
PY, CL, MO = -2560, -69, 1969

def pyramid(d, cx, by, w, h, build=1.0, a=1.0):
    if build <= 0: return
    A = int(255 * a); rows = 9; top = by - h * build
    for r in range(rows):
        y0 = by - h * r / rows; y1 = by - h * (r + 1) / rows
        if y1 < top - 0.5: break
        hw0 = w / 2 * (1 - r / rows); hw1 = w / 2 * (1 - (r + 1) / rows)
        sh = (SAND[0] - r * 4, SAND[1] - r * 4, SAND[2] - r * 4)
        d.polygon([(P(cx - hw0), P(y0)), (P(cx + hw0), P(y0)), (P(cx + hw1), P(y1)), (P(cx - hw1), P(y1))], fill=sh + (A,))
        d.line([(P(cx - hw0), P(y0)), (P(cx + hw0), P(y0))], fill=(160, 120, 60, A), width=P(3))
    d.polygon([(P(cx), P(by - h)), (P(cx + w / 2), P(by)), (P(cx + w * 0.1), P(by))], fill=(0, 0, 0, int(50 * a)))
def axis(d, a=1.0, show=(True, True, True)):
    A = int(255 * a)
    d.line([(P(70), P(AXY)), (P(1010), P(AXY))], fill=WHITE + (A,), width=P(6))
    for (yr, lab, col), sh in zip([(PY, '2560 BC', SAND), (CL, '69 BC', GOLD2), (MO, '1969', SPACE)], show):
        if not sh: continue
        x = X(yr); d.ellipse([P(x - 16), P(AXY - 16), P(x + 16), P(AXY + 16)], fill=col + (A,))
        txt(d, lab, x, AXY + 50, 38, col, a, stroke=3)
def bracket(d, y0, y1, yy, u, col, label, a=1.0):
    if u <= 0: return
    xa, xb = X(y0), X(y0) + (X(y1) - X(y0)) * eo(u)
    d.line([(P(xa), P(yy)), (P(xb), P(yy))], fill=col + (int(255 * a),), width=P(10))
    d.line([(P(xa), P(yy - 22)), (P(xa), P(yy + 22))], fill=col + (255,), width=P(8))
    if u >= 1: d.line([(P(xb), P(yy - 22)), (P(xb), P(yy + 22))], fill=col + (255,), width=P(8))
    txt(d, label, (xa + xb) / 2, yy - 50, 46, col, prog(u, 0.5, 0.5), stroke=4, shadow=True)
def s1(fr, d, t):
    title(d, ['CLEOPATRA WAS CLOSER', 'TO THE MOON LANDING'], t, sz=70, colors=[GOLD2, SPACE])
    pyramid(d, 230, 900, 300, 210)
    icon(fr, 'crown', 560, 790, 170 * (1 + 0.04 * math.sin(t * 3)))
    icon(fr, 'moon', 880, 650, 130); icon(fr, 'rocket', 860 + 10 * math.sin(t * 4), 830 - 15 * math.sin(t * 2), 150)
    axis(d)
    pill(d, 'THAN TO THE PYRAMIDS', 540, 1250, 48, SAND, DARK, back(prog(t, ev(1, 'pyramid') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['THE GREAT', 'PYRAMID'], t, t0=ST[1] + 0.05, colors=[WHITE, SAND])
    pyramid(d, 540, 960, 680, 460, eio(prog(t, ST[1] + 0.1, 1.6)))
    s = back(prog(t, ev(2, 'finished') - 0.3, 0.4))
    txt(d, '~2560 BC', 540, 1080, 96 * s, SAND, stroke=6, shadow=True)
    pill(d, 'GIZA, EGYPT', 540, 1190, 44, WHITE, DARK, back(prog(t, ev(2, 'giza') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['THEN CAME', 'CLEOPATRA'], t, t0=ST[2] + 0.05, colors=[WHITE, GOLD2])
    pyramid(d, X(PY), 900, 220, 160)
    icon(fr, 'crown', X(CL), 820, 170 * back(prog(t, ev(3, 'cleopatra') - 0.3, 0.45)))
    axis(d, 1.0, (True, prog(t, ev(3, 'sixty') - 0.3, 0.3) > 0, False))
    bracket(d, PY, CL, 1210, prog(t, ev(3, 'twenty') - 0.4, 0.9), SAND, '~2,500 YEARS')
def s4(fr, d, t):
    title(d, ['THEN THE', 'MOON LANDING'], t, t0=ST[3] + 0.05, colors=[WHITE, SPACE])
    pyramid(d, X(PY), 900, 220, 160); icon(fr, 'crown', X(CL), 820, 170)
    l = prog(t, ev(4, 'moon') - 0.4, 1.4)
    icon(fr, 'moon', X(MO) - 40, 560, 150 * back(prog(t, ST[3] + 0.2, 0.4)))
    icon(fr, 'rocket', X(MO) - 20 - 20 * eo(l), 900 - 300 * eio(l), 150 * (1 - 0.4 * l) if l < 1 else 0)
    axis(d, 1.0)
    bracket(d, PY, CL, 1210, 1.0, SAND, '~2,500 YEARS')
    bracket(d, CL, MO, 1300, prog(t, ev(4, 'two') - 0.4, 0.9), SPACE, '~2,000 YEARS')
def s5(fr, d, t):
    title(d, ['OLDER TO HER', 'THAN SHE IS TO US'], t, t0=ST[4] + 0.05, sz=74, colors=[SAND, GOLD2])
    base, full = 1180, 500
    for x, lab, yrs, col, key in [(330, 'PYRAMID → CLEOPATRA', 2491, SAND, 'pyramids'), (750, 'CLEOPATRA → TODAY', 2095, GOLD2, 'us')]:
        a = prog(t, ev(5, key) - 0.4, 0.3)
        if a <= 0: continue
        h = full * yrs / 2491 * eo(prog(t, ev(5, key) - 0.3, 0.8))
        d.rounded_rectangle([P(x - 120), P(base - h), P(x + 120), P(base)], radius=P(16), fill=col + (255,))
        txt(d, f'{int(yrs * eo(prog(t, ev(5, key) - 0.3, 0.8))):,} YRS', x, base - h - 45, 50, WHITE, a, stroke=4)
        txt(d, lab, x, base + 45, 32, col, a, stroke=3)
    pyramid(d, 330, 600, 160, 110, prog(t, ev(5, 'pyramids') - 0.3, 0.5))
    icon(fr, 'crown', 750, 640, 100 * back(prog(t, ev(5, 'us') - 0.3, 0.4)))
def s6(fr, d, t):
    pyramid(d, X(PY) + 30, 900, 260, 190); icon(fr, 'crown', X(CL), 820, 160); icon(fr, 'rocket', X(MO) - 30, 820, 150)
    axis(d)
    icon(fr, 'hour', 540, 440, 150 * back(prog(t, ST[5] + 0.1, 0.4)) * (1 + 0.05 * math.sin(t * 4)))
    s = back(prog(t, T[6] + 0.2, 0.4)); txt(d, 'HISTORY IS LONGER', 540, 610, 70 * s, WHITE, stroke=6, shadow=True)
    txt(d, 'THAN IT FEELS', 540, 700, 70 * s, GOLD2, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6], ST, fade_in={1, 2, 3, 4, 5}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
