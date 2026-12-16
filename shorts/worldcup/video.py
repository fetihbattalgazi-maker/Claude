"""LogicCoreLab EN short - The 2026 World Cup in numbers: 104 matches (up from 64), 6,810,966 total attendance (record,
beating USA 1994's 3,587,538), 308 goals = 2.96/match (highest since 1970), final Spain 1-0 Argentina (Ferran Torres, 106'),
62.8M US viewers (most-watched soccer telecast in US TV history, Nielsen).  python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('ball', '26bd'), ('cup', '1f3c6'), ('stadium', '1f3df'), ('esp', '1f1ea-1f1f8'), ('arg', '1f1e6-1f1f7'), ('tv', '1f4fa'), ('net', '1f945')]: load_icon(name, code)
GRASS = (70, 200, 110)
EN = {1: "The 2026 World Cup was the biggest in history: one hundred and four matches instead of sixty-four.",
      2: "Six point eight million fans filled the stadiums, breaking an attendance record that had stood since 1994.",
      3: "Three hundred and eight goals. The highest scoring rate since 1970.",
      4: "And the final? Spain beat Argentina one nil, in the hundred and sixth minute, with almost sixty-three million Americans watching."}
SUB = dict(EN)
SUB[1] = "The 2026 World Cup was the biggest in history:|104 matches instead of 64."
SUB[2] = "6.8 million fans filled the stadiums,|breaking an attendance record that had stood since 1994."
SUB[3] = "308 goals.|The highest scoring rate since 1970."
SUB[4] = "And the final? Spain beat Argentina 1-0, in the 106th minute,|with almost 63 million Americans watching."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
def s1(fr, d, t):
    title(d, ['BIGGEST WORLD CUP', 'EVER'], t, colors=[WHITE, GOLD])
    glow(fr, 540, 560, 260, GOLD, 0.25)
    icon(fr, 'cup', 540, 560 + 8 * math.sin(t * 2), 230 * back(prog(t, 0.0, 0.5)))
    # 104 dots: first 64 white (old format), 40 gold (new)
    t0 = ev(1, 'one hundred') - 0.3
    n = int(104 * eo(prog(t, t0, 2.2)))
    for k in range(n):
        r_, c_ = divmod(k, 13); x = 228 + c_ * 52; y = 760 + r_ * 52
        col = WHITE if k < 64 else GOLD
        d.ellipse([P(x - 18), P(y - 18), P(x + 18), P(y + 18)], fill=col + (255,))
    if n:
        txt(d, f'{n}', 540, 1200, 110, GOLD if n > 64 else WHITE, 1, stroke=6)
        txt(d, 'MATCHES', 540, 1285, 44, WHITE, 1, stroke=4)
    pill(d, 'WAS 64', 820, 1200, 40, (90, 100, 130), WHITE, back(prog(t, ev(1, 'sixty') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['6.8 MILLION', 'FANS'], t, t0=ST[1] + 0.02, colors=[GOLD, WHITE])
    icon(fr, 'stadium', 540, 560, 260 * back(prog(t, ST[1] + 0.1, 0.5)))
    hbar(d, 'USA 1994 (old record)', '3.59M', 120, 830, 840, 0.527, (120, 140, 190), t, ST[1] + 0.6)
    hbar(d, '2022 QATAR', '3.40M', 120, 1000, 840, 0.50, (120, 140, 190), t, ST[1] + 0.9)
    hbar(d, '2026 USA · CAN · MEX', '6.81M', 120, 1170, 840, 1.0, GOLD, t, ev(2, 'breaking') - 0.4)
    pill(d, 'NEW RECORD', 540, 1340, 44, GOLD, DARK, back(prog(t, ev(2, 'record') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['308 GOALS'], t, t0=ST[2] + 0.02, colors=[GOLD])
    icon(fr, 'net', 540, 640, 300 * back(prog(t, ST[2] + 0.05, 0.4)))
    for k in range(18):  # balls flying into the net
        tk = ST[2] + 0.15 + k * 0.09; u = prog(t, tk, 0.5)
        if 0 < u < 1:
            x = 540 + (k % 6 - 2.5) * 140 * (1 - u); y = 1100 - 460 * eo(u)
            icon(fr, 'ball', x, y, 70 * (1 - 0.4 * u))
    hbar(d, 'GOALS PER MATCH · 2022', '2.69', 120, 950, 840, 2.69 / 3.0, (120, 140, 190), t, ST[2] + 0.4)
    hbar(d, 'GOALS PER MATCH · 2026', '2.96', 120, 1120, 840, 2.96 / 3.0, GOLD, t, ev(3, 'highest') - 0.4)
    pill(d, 'HIGHEST SINCE 1970', 540, 1300, 44, GRASS, DARK, back(prog(t, ev(3, '1970') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['THE FINAL'], t, t0=ST[3] + 0.02, colors=[GOLD])
    # pitch
    a = prog(t, ST[3], 0.4)
    d.rounded_rectangle([P(110), P(430), P(970), P(860)], radius=P(30), fill=(30, 110, 60, int(200 * a)), outline=(255, 255, 255, int(160 * a)), width=P(4))
    d.line([(P(540), P(430)), (P(540), P(860))], fill=(255, 255, 255, int(120 * a)), width=P(4))
    d.ellipse([P(470), P(575), P(610), P(715)], outline=(255, 255, 255, int(120 * a)), width=P(4))
    s = back(prog(t, ev(4, 'spain') - 0.3, 0.45)); icon(fr, 'esp', 300, 645, 170 * s)
    s2_ = back(prog(t, ev(4, 'argentina') - 0.3, 0.45)); icon(fr, 'arg', 780, 645, 170 * s2_)
    sc = back(prog(t, ev(4, 'one nil') - 0.2, 0.4))
    if sc > 0: pill(d, '1 – 0', 540, 645, 70, WHITE, DARK, sc)
    m = int(106 * eo(prog(t, ev(4, 'hundred and sixth') - 0.6, 1.0)))
    if t > ev(4, 'hundred and sixth') - 0.6: txt(d, f"{m}'", 540, 950, 100, GOLD, 1, stroke=6); txt(d, 'EXTRA TIME WINNER', 540, 1035, 34, WHITE, 1, stroke=3)
    s3_ = back(prog(t, ev(4, 'sixty-three') - 0.3, 0.45))
    icon(fr, 'tv', 250, 1200, 150 * s3_)
    if s3_ > 0:
        txt(d, '62.8 MILLION', 360, 1175, 70, GOLD, min(1, s3_), stroke=5, anchor='lm')
        txt(d, 'US VIEWERS · RECORD', 362, 1245, 34, WHITE, min(1, s3_), stroke=3, anchor='lm')
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
