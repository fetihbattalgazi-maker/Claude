"""LogicCoreLab EN short - Silver rollercoaster: ~$30/oz at start of 2025 -> record ~$121.6 (Jan 2026) -> ~$42 now
(-65%). Best electrical conductor of all metals; >50% of demand is industrial (solar PV, electronics).
Chart is a simplified path through the anchor prices. python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('coin', '1fa99'), ('up', '1f4c8'), ('down', '1f4c9'), ('bolt', '26a1'), ('sun', '2600'), ('phone', '1f4f1'), ('plug', '1f50c')]: load_icon(name, code)
SILV = (205, 215, 230); MINT = (80, 230, 170)
EN = {1: "Silver started 2025 at about thirty dollars an ounce. By January 2026, it hit a record of over one hundred and twenty.",
      2: "Why? Silver is the best electrical conductor of any metal, and more than half of all silver now goes into industry, from solar panels to electronics.",
      3: "But then it crashed. Today silver trades around forty-two dollars, about sixty-five percent below its peak.",
      4: "One metal, two years: a four-times rise, and a two-thirds fall."}
SUB = dict(EN)
SUB[1] = "Silver started 2025 at about $30 an ounce.|By January 2026, it hit a record of over $120."
SUB[3] = "But then it crashed. Today silver trades around $42,|about 65% below its peak."
SUB[4] = "One metal, two years:|a 4x rise, and a two-thirds fall."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
# simplified price path (month index from Jan 2025, $/oz) through the anchor points
PTS = [(0, 30), (3, 33), (6, 36), (8, 41), (9, 46), (10, 52), (11, 72), (12, 95), (12.8, 121.6), (13.5, 98), (15, 80),
       (17, 66), (19, 55), (21, 47), (23, 42)]
CX0, CX1, CY0, CY1 = 130, 950, 1180, 560   # chart box: x for month 0..23, y for $0..$130
def mx(m): return CX0 + (CX1 - CX0) * m / 23
def py(p): return CY0 + (CY1 - CY0) * p / 130
def path(m_end):
    out = []
    for (m0, p0), (m1, p1) in zip(PTS, PTS[1:]):
        for k in range(12):
            m = m0 + (m1 - m0) * k / 12
            if m > m_end: return out
            u = eio(k / 12); out.append((m, p0 + (p1 - p0) * u))
    out.append(PTS[-1]); return out
def price_at(m):
    pts = path(m); return pts[-1][1] if pts else 30
def chart(fr, d, t, m_end, a=1.0):
    for p in (0, 40, 80, 120):
        d.line([P(CX0), P(py(p)), P(CX1), P(py(p))], fill=(255, 255, 255, int(30 * a)), width=P(2))
        txt(d, f'${p}', CX0 - 14, py(p), 28, GRAY, a, anchor='rm')
    for m, lab in ((0, '2025'), (12, '2026')):
        txt(d, lab, mx(m), CY0 + 40, 32, GRAY, a, anchor='lm')
    pts = path(m_end)
    if len(pts) > 1:
        xy = [(P(mx(m)), P(py(p))) for m, p in pts]
        poly = xy + [(xy[-1][0], P(CY0)), (xy[0][0], P(CY0))]
        d.polygon(poly, fill=SILV + (int(40 * a),))
        d.line(xy, fill=SILV + (int(255 * a),), width=P(9), joint='curve')
        x, y = xy[-1]; r = P(14)
        d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE + (int(255 * a),))
def s1(fr, d, t):
    title(d, ['SILVER', 'ROLLERCOASTER'], t, colors=[SILV, GOLD])
    icon(fr, 'coin', 900, 480, 100 * back(prog(t, 0.1, 0.4)))
    t0 = ev(1, 'by january') - 0.6; u = eio(prog(t, t0, ev(1, 'record') + 0.4 - t0))
    m = 0.01 + 12.8 * u; chart(fr, d, t, m)
    p = price_at(m); x, y = mx(m), py(p)
    txt(d, f'${p:.0f}', min(x + 30, 880), y - 50, 64, WHITE, prog(t, 0.2, 0.3), stroke=5, anchor='lm' if x < 700 else 'rm')
    pill(d, 'RECORD $121.62', 540, 1310, 48, GOLD, DARK, back(prog(t, ev(1, 'record') + 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['WHY?'], t, t0=ST[1] + 0.02, colors=[GOLD])
    s = back(prog(t, ev(2, 'best') - 0.3, 0.45))
    glow(fr, 540, 560, 200, YEL, 0.2 * min(1, s))
    icon(fr, 'bolt', 540, 560 + 6 * math.sin(t * 3), 200 * s)
    txt(d, '#1 ELECTRICAL CONDUCTOR', 540, 720, 52, WHITE, min(1, s), stroke=4)
    txt(d, 'OF ALL METALS', 540, 785, 40, SILV, min(1, s), stroke=3)
    hbar(d, 'INDUSTRIAL USE', '> 50%', 120, 960, 840, 0.55, MINT, t, ev(2, 'more than half') - 0.3)
    for k, (nm, w) in enumerate([('sun', 'solar panels'), ('phone', 'electronics'), ('plug', 'electronics')]):
        sk = back(prog(t, ev(2, w) - 0.3 + 0.15 * k, 0.4))
        icon(fr, nm, 300 + 240 * k, 1170, 130 * sk)
def s3(fr, d, t):
    title(d, ['THEN IT', 'CRASHED'], t, t0=ST[2] + 0.02, colors=[WHITE, RED])
    t0 = ST[2] + 0.3; u = eio(prog(t, t0, ev(3, 'forty-two') - t0))
    m = 12.8 + 10.2 * u; chart(fr, d, t, m)
    pk = (mx(12.8), py(121.6)); txt(d, '$121.62', pk[0], pk[1] - 50, 40, GOLD, 1, stroke=4)
    p = price_at(m)
    txt(d, f'${p:.0f}', mx(m) - 20, py(p) - 60, 64, WHITE, 1, stroke=5, anchor='rm')
    pill(d, '−65% FROM THE PEAK', 540, 1310, 50, RED, WHITE, back(prog(t, ev(3, 'sixty-five') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['ONE METAL', 'TWO YEARS'], t, t0=ST[3] + 0.02, colors=[SILV, WHITE])
    chart(fr, d, t, 23, a=0.55)
    s = back(prog(t, ev(4, 'four-times') - 0.3, 0.4))
    if s > 0:
        icon(fr, 'up', 300, 640, 110 * s); txt(d, '4× UP', 300, 740, 64, MINT, min(1, s), stroke=5)
    s = back(prog(t, ev(4, 'two-thirds') - 0.3, 0.4))
    if s > 0:
        icon(fr, 'down', 820, 560, 110 * s); txt(d, '2/3 DOWN', 820, 660, 60, RED, min(1, s), stroke=5)
    sub_pill(d, t, T[4], TOTAL + 0.0)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
