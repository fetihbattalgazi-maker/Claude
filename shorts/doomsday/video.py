"""LogicCoreLab EN short - 1960 'Doomsday equation' predicted Friday 13 Nov 2026 (von Foerster, Mora & Amiot, Science).
4K vertical, logo watermark + subscribe-bar end card. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('cake', '1f382'), ('party', '1f389'), ('baby', '1f476'), ('down', '1f4c9'), ('boom', '1f4a5')]:
    load_icon(name, code)

EN = {1: "In nineteen sixty, scientists calculated the exact day the world would end: Friday, November thirteenth, twenty twenty-six.",
      2: "Three researchers published it in the journal Science, with a doomsday equation.",
      3: "Their math said the human population was growing faster and faster, so it would hit infinity on that day.",
      4: "Funny detail: November thirteenth was the lead author's birthday.",
      5: "So why are we still here? Birth rates fell to about half of what they were in nineteen sixty.",
      6: "Instead of infinity, we're about eight billion people, and growth is slowing down.",
      7: "Doomsday came and went. Follow LogicCoreLab before the next one."}
SUB = dict(EN)
SUB[1] = "In 1960, scientists calculated the exact day the world would end:|Friday, November 13, 2026."
SUB[5] = "So why are we still here?|Birth rates fell to about half of what they were in 1960."
SUB[7] = "Doomsday came and went.|Follow LogicCoreLab before the next one!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
DRED = (220, 38, 38); PAPER = (250, 247, 240)

def calendar(d, cx, cy, s, day='13', top='NOV 2026', bottom='FRIDAY', a=1.0, cross=0.0):
    if s <= 0.02: return
    A = int(255 * a); w, h = 360 * s, 420 * s
    d.rounded_rectangle([P(cx - w / 2 + 10), P(cy - h / 2 + 14), P(cx + w / 2 + 10), P(cy + h / 2 + 14)], radius=P(34 * s), fill=(0, 0, 0, int(90 * a)))
    d.rounded_rectangle([P(cx - w / 2), P(cy - h / 2), P(cx + w / 2), P(cy + h / 2)], radius=P(34 * s), fill=PAPER + (A,))
    d.rounded_rectangle([P(cx - w / 2), P(cy - h / 2), P(cx + w / 2), P(cy - h / 2 + 105 * s)], radius=P(34 * s), fill=DRED + (A,))
    d.rectangle([P(cx - w / 2), P(cy - h / 2 + 60 * s), P(cx + w / 2), P(cy - h / 2 + 105 * s)], fill=DRED + (A,))
    txt(d, top, cx, cy - h / 2 + 55 * s, 52 * s, WHITE, a)
    txt(d, day, cx, cy + 30 * s, 210 * s, (30, 30, 40), a)
    txt(d, bottom, cx, cy + 165 * s, 44 * s, DRED, a)
    if cross > 0:
        L = cross
        d.line([(P(cx - w / 2 + 20), P(cy - h / 2 + 20)), (P(cx - w / 2 + 20 + (w - 40) * L), P(cy - h / 2 + 20 + (h - 40) * L))], fill=DRED + (A,), width=P(22 * s))
        if L > 0.5:
            L2 = (L - 0.5) * 2
            d.line([(P(cx + w / 2 - 20), P(cy - h / 2 + 20)), (P(cx + w / 2 - 20 - (w - 40) * L2), P(cy - h / 2 + 20 + (h - 40) * L2))], fill=DRED + (A,), width=P(22 * s))
POP = [(1900, 1.65), (1950, 2.5), (1960, 3.0), (1970, 3.7), (1980, 4.4), (1990, 5.3), (2000, 6.1), (2010, 6.9), (2020, 7.8), (2026, 8.2)]
def _interp(yr):
    for (a, va), (b, vb) in zip(POP, POP[1:]):
        if yr <= b: return va + (vb - va) * (yr - a) / (b - a)
    return POP[-1][1]
def graph(d, t, x0, y0, x1, y1, a, p_pred, p_real=0.0):
    """Axes from 1900..2030; predicted hyperbola (red) and real population (green)."""
    A = int(255 * a)
    d.line([(P(x0), P(y1)), (P(x1), P(y1))], fill=WHITE + (A,), width=P(5)); d.line([(P(x0), P(y0)), (P(x0), P(y1))], fill=WHITE + (A,), width=P(5))
    for yr in (1900, 1960, 2026):
        x = x0 + (x1 - x0) * (yr - 1900) / 130
        txt(d, str(yr), x, y1 + 40, 34, WHITE if yr != 2026 else DRED, a)
    xa = x0 + (x1 - x0) * 126.87 / 130
    for k in range(0, 40, 2):
        d.line([(P(xa), P(y0 + k * (y1 - y0) / 40)), (P(xa), P(y0 + (k + 1) * (y1 - y0) / 40))], fill=DRED + (int(160 * a),), width=P(4))
    def pts(fn, p):
        out = []
        for j in range(int(200 * p) + 1):
            yr = 1900 + 126.5 * j / 200; v = fn(yr)
            if v is None: break
            yy = y1 - (y1 - y0) * v
            if yy < y0 - 30: out.append((P(x0 + (x1 - x0) * (yr - 1900) / 130), P(y0 - 30))); break
            out.append((P(x0 + (x1 - x0) * (yr - 1900) / 130), P(yy)))
        return out
    pred = lambda yr: (1.79e11 / (2026.87 - yr) ** 0.99) / 9e9
    real = lambda yr: None if yr > 2026 else _interp(yr) / 9
    pp = pts(pred, p_pred)
    if len(pp) > 1: d.line(pp, fill=DRED + (A,), width=P(10), joint='curve')
    rp = pts(real, p_real)
    if len(rp) > 1: d.line(rp, fill=GREEN + (A,), width=P(10), joint='curve')
def s1(fr, d, t):
    title(d, ['THE WORLD WAS', 'SUPPOSED TO END'], t, colors=[WHITE, DRED])
    sh = 8 * math.sin(t * 40) * max(0.0, 1 - t / 0.6)
    calendar(d, 540 + sh, 800, 1.15 * (1 + 0.03 * math.sin(t * 5)))
    for k in range(3):
        r = 260 + ((t * 140 + k * 70) % 210)
        d.ellipse([P(540 - r), P(800 - r), P(540 + r), P(800 + r)], outline=DRED + (int(150 * (1 - (r - 260) / 210)),), width=P(5))
    pill(d, 'PREDICTED IN 1960', 540, 1180, 50, YEL, DARK, back(prog(t, ev(1, 'sixty') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['THE DOOMSDAY', 'EQUATION'], t, t0=ST[1] + 0.05, colors=[WHITE, YEL])
    a = back(prog(t, ST[1] + 0.1, 0.45))
    if a > 0.02:
        w, h = 760 * a, 330 * a
        d.rounded_rectangle([P(540 - w / 2), P(700 - h / 2), P(540 + w / 2), P(700 + h / 2)], radius=P(20), fill=PAPER + (255,))
        txt(d, 'SCIENCE  •  1960', 540, 590, 40 * a, DRED)
        txt(d, 'N = 1.79×10¹¹', 540, 690, 64 * a, (30, 30, 40))
        txt(d, '(2026.87 − t)', 520, 780, 54 * a, (30, 30, 40)); txt(d, '0.99', 738, 748, 32 * a, (30, 30, 40))
        d.line([(P(330), P(728)), (P(750), P(728))], fill=(30, 30, 40, 255), width=P(4 * a))
    for k, x in enumerate([340, 540, 740]):
        person(d, x, 1030, 150 * back(prog(t, ev(2, 'three') - 0.3 + k * 0.12, 0.4)), [CYAN, YEL, GREEN][k])
    pill(d, 'VON FOERSTER, MORA & AMIOT', 540, 1200, 40, WHITE, DARK, back(prog(t, ev(2, 'researchers') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['TO', 'INFINITY'], t, t0=ST[2] + 0.05, colors=[WHITE, DRED])
    a = prog(t, ST[2] + 0.1, 0.3)
    graph(d, t, 160, 470, 940, 1130, a, eio(prog(t, ST[2] + 0.4, D[3] * 0.6)))
    s = back(prog(t, ev(3, 'infinity') - 0.2, 0.4))
    txt(d, '∞', 870, 520, 150 * s * (1 + 0.06 * math.sin(t * 8)), DRED, stroke=6, shadow=True)
    pill(d, 'POPULATION → ∞', 540, 1260, 48, DRED, WHITE, s)
def s4(fr, d, t):
    title(d, ['IT WAS HIS', 'BIRTHDAY'], t, t0=ST[3] + 0.05, colors=[WHITE, YEL])
    calendar(d, 330, 780, 0.85 * back(prog(t, ST[3] + 0.1, 0.4)), bottom='1911 → 2026')
    icon(fr, 'cake', 770, 760, 300 * back(prog(t, ev(4, 'november') - 0.2, 0.45)))
    if t > ev(4, 'birthday') - 0.1: icon(fr, 'party', 880, 560, 160 * back(prog(t, ev(4, 'birthday'), 0.4)))
    pill(d, 'LEAD AUTHOR BORN 13 NOV 1911', 540, 1150, 40, YEL, DARK, back(prog(t, ev(4, 'author') - 0.2, 0.4)))
def s5(fr, d, t):
    title(d, ['SO WHY ARE', 'WE STILL HERE?'], t, t0=ST[4] + 0.05, colors=[WHITE, GREEN])
    icon(fr, 'baby', 540, 560, 170 * back(prog(t, ev(5, 'birth') - 0.4, 0.4)))
    base = 1100; full = 420
    for x, lab, f, col, key in [(340, '1960', 1.0, (148, 156, 180), 'birth'), (740, 'TODAY', 0.5, GREEN, 'half')]:
        a = prog(t, ev(5, key) - 0.3, 0.3)
        if a <= 0: continue
        hgt = full * f * eo(prog(t, ev(5, key) - 0.2, 0.8))
        d.rounded_rectangle([P(x - 110), P(base - hgt), P(x + 110), P(base)], radius=P(16), fill=col + (255,))
        txt(d, lab, x, base + 45, 44, WHITE, a, stroke=3)
    txt(d, 'BIRTH RATE', 540, 1210, 46, WHITE, prog(t, ev(5, 'birth') - 0.2, 0.3), stroke=3)
    pill(d, '≈ HALF', 740, 600, 44, GREEN, DARK, back(prog(t, ev(5, 'half') - 0.1, 0.4)))
def s6(fr, d, t):
    title(d, ['8 BILLION,', 'NOT INFINITY'], t, t0=ST[5] + 0.05, colors=[GREEN, WHITE])
    graph(d, t, 160, 470, 940, 1080, 1.0, 1.0, eio(prog(t, ST[5] + 0.2, D[6] * 0.7)))
    n = int(8e9 * eo(prog(t, ev(6, 'eight') - 0.4, 1.0)))
    txt(d, f'{n:,}', 540, 1200, 76, GREEN, stroke=5, shadow=True)
    icon(fr, 'down', 860, 560, 130 * back(prog(t, ev(6, 'slowing') - 0.3, 0.4)))
def s7(fr, d, t):
    calendar(d, 540, 760, 1.0 * back(prog(t, ST[6] + 0.05, 0.4)), cross=eio(prog(t, ST[6] + 0.4, 0.6)))
    s = back(prog(t, T[7] + 0.3, 0.4)); txt(d, 'DOOMSDAY', 540, 1080, 84 * s, WHITE, stroke=6, shadow=True)
    txt(d, 'CANCELLED', 540, 1180, 84 * s, GREEN, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
