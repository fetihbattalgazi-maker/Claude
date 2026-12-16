"""LogicCoreLab short - Scale shock: count one number per second, nonstop. 1 million s = 11.6 days, 1 billion s = 31.7
years, 1 trillion s = 31,700 years (you would have started in the Ice Age). A timeline that zooms out twice so the
previous answer shrinks to a sliver. Drawn in code, no narration.  python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for n, c in [('cal', '1f4c5'), ('watch', '23f1'), ('baby', '1f476'), ('old', '1f9d1'), ('mam', '1f9a3'), ('farm', '1f33e'), ('write', '270d')]: load_icon(n, c)
TOTAL = 29.0
X0, X1, TY = 90, 990, 1360
# sections: (t_count0, t_count1, target, span_in_days, result, sub, colour)
SEC = [(1.4, 6.4, 1e6, 1e6 / 86400, '11.6 DAYS', 'less than two weeks', (90, 200, 255)),
       (9.0, 14.0, 1e9, 1e9 / 86400, '31.7 YEARS', 'born today → 31 years old', (255, 170, 60)),
       (17.2, 22.6, 1e12, 1e12 / 86400, '31,700 YEARS', 'you would have started in the ICE AGE', (255, 80, 110))]
BG = (9, 10, 16)
def sec_at(t):
    i = 0
    for k, s in enumerate(SEC):
        if t >= s[0] - 1.4: i = k
    return i
def fmt(n): return f'{int(n):,}'
def draw_ticks(d, span_days, a, i):
    if a <= 0: return
    if i == 0: step, lab = 1, lambda v: f'{int(v)}d'; total = span_days; every = 2
    elif i == 1: step, lab = 365.25 * 5, lambda v: f'{int(round(v / 365.25))}y'; total = span_days; every = 1
    else: step, lab = 365.25 * 5000, lambda v: f'{int(round(v / 365.25 / 1000))}k y'; total = span_days; every = 1
    v = 0.0; k = 0
    while v <= total * 1.0001:
        x = X0 + (X1 - X0) * v / total
        d.line([(P(x), P(TY + 34)), (P(x), P(TY + 52))], fill=(120, 130, 160, int(255 * a)), width=P(2))
        if k % every == 0: txt(d, lab(v), x, TY + 78, 24, (140, 150, 175), a, stroke=0)
        v += step; k += 1
def frame(t):
    fr = Image.new('RGBA', (W, H), BG + (255,)); d = ImageDraw.Draw(fr, 'RGBA')
    # faint vertical grid for depth
    for x in range(0, 1080, 60): d.line([(P(x), 0), (P(x), H)], fill=(20, 22, 34, 255), width=1)
    watermark(d, fr)
    i = sec_at(t); s0, s1, tgt, span, res, sub, col = SEC[i]
    txt(d, 'COUNT 1 NUMBER PER SECOND', 540, 220, 46, (170, 180, 205), stroke=3)
    txt(d, 'NONSTOP. NO SLEEP.', 540, 280, 40, (120, 130, 155), stroke=3)
    # counter
    p = eio(prog(t, s0, s1 - s0)); cur = tgt * (p ** 3 if i else p ** 2)
    if t < s0: cur = 0
    zoom_in = back(prog(t, s0 - 1.4, 0.5))
    txt(d, fmt(cur), 540, 560, 96 if i < 2 else 80, WHITE, 1, stroke=6)
    txt(d, 'SECONDS', 540, 660, 44, col, 1, stroke=4)
    # target label
    names = ['ONE MILLION', 'ONE BILLION', 'ONE TRILLION']
    pill(d, f'{names[i]} = ?', 540, 440, 50, col, DARK if i != 2 else WHITE, zoom_in)
    # timeline
    zt = prog(t, s0 - 1.3, 1.1)  # zoom-out progress from previous span
    if i > 0 and zt < 1:
        prev = SEC[i - 1][3]; sp = math.exp(math.log(prev) + (math.log(span) - math.log(prev)) * eio(zt))
    else: sp = span
    d.line([(P(X0), P(TY)), (P(X1), P(TY))], fill=(60, 66, 90, 255), width=P(6))
    draw_ticks(d, sp, prog(t, s0 - 0.2, 0.5) if i > 0 else 1.0, i)
    # bar for current count
    days = cur / 86400; xe = X0 + (X1 - X0) * min(1, days / sp)
    if xe > X0 + 1:
        d.rounded_rectangle([P(X0), P(TY - 16), P(xe), P(TY + 16)], radius=P(16), fill=col + (255,))
        g = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.rounded_rectangle([X0 * S / 4, (TY - 30) * S / 4, xe * S / 4, (TY + 30) * S / 4], radius=8, fill=col + (110,))
        fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)); d = ImageDraw.Draw(fr, 'RGBA')
    # previous answers shrinking to slivers
    for j in range(i):
        pj = SEC[j]; w = (X1 - X0) * (pj[3] / sp); xw = X0 + max(w, 3)
        d.rounded_rectangle([P(X0), P(TY - 16 - 40 * (i - j)), P(xw), P(TY + 16 - 40 * (i - j))], radius=P(4), fill=pj[6] + (255,))
        a = prog(t, s0 - 0.4, 0.4) * (1 - prog(t, s1 + 0.2, 0.5))
        if a > 0:
            pct = pj[3] / span * 100
            lbl = f'← {pj[4].lower()} = {pct:.1f}%' if pct >= 0.1 else f'← {pj[4].lower()} = {pct:.3f}%'
            if pct < 0.001: lbl = f'← {pj[4].lower()} = invisible'
            txt(d, lbl, X0 + 20, TY - 16 - 40 * (i - j), 30, pj[6], a, stroke=3, anchor='lm')
    # events on the trillion timeline (years ago if you finish today)
    if i == 2:
        ev = [(31700, 'mam', 'mammoths roam Europe'), (11700, 'farm', 'farming begins'), (5200, 'write', 'writing is invented'), (4500, None, 'Great Pyramid')]
        tot = 31700
        for k, (ago, ic, lab) in enumerate(ev):
            fx = 1 - ago / tot; x = X0 + (X1 - X0) * fx
            a = prog(days / sp if sp else 0, fx - 0.02, 0.04) if t < s1 + 0.1 else 1.0
            a *= 1 - prog(t, 25.8, 0.5)
            if a <= 0: continue
            yy = TY - 150 if k == 2 else TY - 310
            d.line([(P(x), P(yy + 50)), (P(x), P(TY - 22))], fill=(200, 205, 225, int(140 * a)), width=P(2))
            if ic: icon(fr, ic, x, yy, 70 * a)
            else: d.polygon([(P(x), P(yy - 34)), (P(x - 38), P(yy + 28)), (P(x + 38), P(yy + 28))], fill=(230, 190, 110, int(255 * a)))
            lx = min(max(x + {1: -40, 3: 45}.get(k, 0), 190), 930)
            txt(d, lab, lx, yy + 70, 26, WHITE, a, stroke=3)
            txt(d, f'{ago:,} yrs ago', lx, yy + 100, 22, GRAY, a, stroke=2)
        txt(d, 'TODAY', X1, TY + 120, 26, GOLD, prog(t, s0, 0.5) * (1 - prog(t, 25.8, 0.5)), stroke=2)
    # icons per section
    if i == 0: icon(fr, 'cal', 540, 1620, 130 * back(prog(t, s1, 0.4)))
    if i == 1:
        a = back(prog(t, s1, 0.4)); icon(fr, 'baby', 440, 1620, 110 * a); icon(fr, 'old', 640, 1620, 110 * a)
        txt(d, '→', 540, 1620, 70, WHITE, min(1, a), stroke=3)
    # result
    rs = back(prog(t, s1, 0.45)); fade = 1 - prog(t, (SEC[i + 1][0] - 1.6) if i < 2 else 30, 0.3)
    if rs > 0:
        pill(d, res, 540, 820, 92, col, DARK if i != 2 else WHITE, rs, fade)
        txt(d, sub, 540, 930, 40, WHITE, prog(t, s1 + 0.3, 0.4) * fade, stroke=3)
    if i == 2 and t > 25.6:
        a = prog(t, 25.6, 0.5); icon(fr, 'mam', 540, 1140, 260 * back(prog(t, 25.6, 0.6)))
        txt(d, 'If you finished counting today,', 540, 1530, 44, WHITE, a, stroke=3)
        txt(d, 'you started while mammoths', 540, 1595, 44, WHITE, prog(t, 25.9, 0.5), stroke=3)
        txt(d, 'walked the Earth.', 540, 1660, 44, GOLD, prog(t, 26.2, 0.5), stroke=3)
        txt(d, 'Which one shocked you most?', 540, 1790, 34, GRAY, prog(t, 27.2, 0.5), stroke=2)
    if t < 1.4:
        a = 1 - prog(t, 1.1, 0.3)
        txt(d, 'Million. Billion. Trillion.', 540, 1550, 50, WHITE, a * prog(t, 0.0, 0.3), stroke=4)
        txt(d, 'They sound close. They are NOT.', 540, 1620, 40, GOLD, a * prog(t, 0.4, 0.3), stroke=3)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL)
    else: cli(frame, TOTAL, HERE)
