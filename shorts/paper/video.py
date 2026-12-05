"""LogicCoreLab EN short - Fold paper 42 times -> 0.1 mm * 2^42 ~ 440,000 km > Earth-Moon distance (384,400 km).
Short (~30 s) by design. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('paper', '1f4c4'), ('moon', '1f315'), ('ball', '1f3c8'), ('rocket', '1f680'), ('hand', '1f590'), ('earth', '1f30d'), ('q', '2753'), ('ruler', '1f4cf')]:
    load_icon(name, code)

EN = {1: "Fold a piece of paper forty-two times, and it would reach the Moon.",
      2: "A sheet is about a tenth of a millimeter thick, and every fold doubles it.",
      3: "Ten folds: about ten centimeters. Twenty folds: a hundred meters, taller than a football field.",
      4: "Thirty folds: over a hundred kilometers, into space. And at forty-two: about four hundred and forty thousand kilometers. Past the Moon.",
      5: "The catch? Nobody has managed more than about thirteen folds. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "Fold a piece of paper 42 times,|and it would reach the Moon."
SUB[2] = "A sheet is about 0.1 mm thick,|and every fold doubles it."
SUB[3] = "10 folds: about 10 cm. 20 folds: 100 meters,|taller than a football field."
SUB[4] = "30 folds: over 100 km, into space. And at 42:|about 440,000 km. Past the Moon."
SUB[5] = "The catch? Nobody has managed more than about 13 folds.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[5] + D[5] + 0.45
PAP = (241, 245, 249); MOONC = (226, 232, 240)
def fmt(mm):
    if mm < 10: return f'{mm:.1f} mm'
    if mm < 1000: return f'{mm / 10:.0f} cm'
    if mm < 1e6: return f'{mm / 1000:,.0f} m'
    return f'{mm / 1e6:,.0f} km'
def stack(d, x, base, n, hmax=520, a=1.0):
    """drawn paper tower: n folds, height on a log scale"""
    A = int(255 * a); h = 30 + (hmax - 30) * min(1, n / 42)
    layers = min(2 ** n, 64); lh = h / layers
    for k in range(layers):
        y1 = base - k * lh; c = PAP if k % 2 == 0 else (203, 213, 225)
        d.rectangle([P(x - 70), P(y1 - lh), P(x + 70), P(y1)], fill=c + (A,))
    return base - h
def counter(d, n, mm, a=1.0, y=1150, x=540):
    txt(d, f'FOLDS: {n}', x, y, 64, YEL, a, stroke=5, shadow=True)
    txt(d, fmt(mm), x, y + 95, 84, WHITE, a, stroke=6, shadow=True)
def s1(fr, d, t):
    title(d, ['FOLD PAPER 42 TIMES', '= REACH THE MOON?'], t, sz=72, colors=[WHITE, YEL])
    icon(fr, 'moon', 820, 520 + 10 * math.sin(t * 2), 200)
    n = int(42 * eo(prog(t, 0.0, 2.2)))
    top = stack(d, 300, 1080, n, 560)
    d.line([(P(300), P(top - 20)), (P(300 + (820 - 300) * eo(prog(t, 2.6, 0.8))), P(top - 20 + (620 - top) * eo(prog(t, 2.6, 0.8))))], fill=YEL + (200,), width=P(4)) if t > 2.6 else None
    txt(d, f'{n}', 300, 1150, 90, YEL, stroke=6, shadow=True)
    pill(d, 'THE MATH SAYS YES', 540, 1290, 50, YEL, DARK, back(prog(t, ev(1, 'moon') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['EVERY FOLD', 'DOUBLES IT'], t, t0=ST[1] + 0.05, colors=[WHITE, YEL])
    icon(fr, 'paper', 540, 640, 200 * back(prog(t, ST[1] + 0.1, 0.4)))
    txt(d, '0.1 mm', 540, 800, 70 * back(prog(t, ev(2, 'tenth') - 0.3, 0.4)), WHITE, stroke=5, shadow=True)
    dt = ev(2, 'doubles') - 0.4
    for k in range(5):
        s = back(prog(t, dt + k * 0.35, 0.3))
        if s <= 0: continue
        x = 150 + k * 195; n = 2 ** k
        for j in range(n):
            d.rectangle([P(x - 60 * s), P(1120 - (j + 1) * 22), P(x + 60 * s), P(1120 - j * 22 - 4)], fill=(PAP if j % 2 == 0 else (203, 213, 225)) + (255,))
        txt(d, f'×{n}', x, 1170, 46 * s, YEL, stroke=4)
def s3(fr, d, t):
    title(d, ['10 FOLDS...', '20 FOLDS...'], t, t0=ST[2] + 0.05, colors=[WHITE, YEL])
    t10, t20 = ev(3, 'ten') - 0.3, ev(3, 'twenty') - 0.3
    n = int(10 * eo(prog(t, t10, 0.8))) + int(10 * eo(prog(t, t20, 0.8)))
    top = stack(d, 360, 1040, n, 560)
    if t < t20:
        icon(fr, 'hand', 650, 960, 200 * back(prog(t, ev(3, 'centimeters') - 0.4, 0.4)))
    else:
        s = back(prog(t, ev(3, 'football') - 0.4, 0.4))
        d.rectangle([P(560), P(1000), P(1000), P(1040)], fill=(34, 197, 94, int(255 * min(1, s))))
        icon(fr, 'ball', 780, 930, 120 * s); txt(d, '~100 m', 780, 840, 50 * s, GREEN, stroke=4)
    counter(d, n, 0.1 * 2 ** n, prog(t, t10, 0.2))
def s4(fr, d, t):
    title(d, ['30 FOLDS: SPACE', '42 FOLDS: THE MOON'], t, t0=ST[3] + 0.05, sz=70, colors=[CYAN, YEL])
    t30, t42 = ev(4, 'thirty') - 0.3, ev(4, 'two') - 0.6
    n = 20 + int(10 * eo(prog(t, t30, 0.9))) + int(12 * eio(prog(t, t42, 2.2)))
    sp = prog(t, ev(4, 'space') - 0.4, 0.5)
    icon(fr, 'earth', 540, 1040, 240)
    top = 920 - 400 * eio(prog(t, t30, 3.0 + (t42 - t30)))
    d.rectangle([P(525), P(top), P(555), P(930)], fill=PAP + (255,))
    if sp > 0: icon(fr, 'rocket', 300, 700, 120 * back(sp)); txt(d, 'SPACE', 300, 800, 44, CYAN, sp, stroke=3)
    m = prog(t, ev(4, 'moon') - 0.6, 0.5)
    icon(fr, 'moon', 540, 520, 150 * back(m) if m > 0 else 0)
    counter(d, n, 0.1 * 2 ** n, 1, 660, 820)
def s5(fr, d, t):
    title(d, ['THE CATCH'], t, t0=ST[4] + 0.05, colors=[RED])
    icon(fr, 'paper', 540, 760, 300 * back(prog(t, ST[4] + 0.1, 0.4)) * (1 + 0.04 * math.sin(t * 5)))
    s = back(prog(t, ev(5, 'thirteen') - 0.4, 0.45))
    txt(d, 'RECORD: ~13 FOLDS', 540, 1060, 74 * s, YEL, stroke=6, shadow=True)
    icon(fr, 'q', 820, 600, 120 * back(prog(t, ev(5, 'catch') - 0.3, 0.4)))
    pill(d, 'CAN YOU BEAT 7?', 540, 1190, 48, WHITE, DARK, back(prog(t, ev(5, 'follow') - 0.3, 0.4)))

frame = make_frame([s1, s2, s3, s4, s5], ST, fade_in={1, 2, 3, 4}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
