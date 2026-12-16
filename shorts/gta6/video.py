"""LogicCoreLab EN short - GTA VI records: ~$3.79B in first 24 h (Rockstar/Take-Two estimate, through Nov 19 2026) =
~$44k per second; ~4.6x GTA V's $815.7M day one (Guinness); >3x Avengers: Endgame's ~$1.2B global opening weekend;
trailer 1 = 90.4M YouTube views in 24 h (Guinness), still the non-music record; Game of the Year 2026. No game footage.
python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('pad', '1f3ae'), ('bag', '1f4b0'), ('bill', '1f4b5'), ('film', '1f3ac'), ('watch', '23f1'), ('cup', '1f3c6')]: load_icon(name, code)
PINK = (255, 90, 170); MINT = (80, 230, 170)
EN = {1: "GTA Six made about three point eight billion dollars in its first twenty-four hours. That's around forty-four thousand dollars every single second.",
      2: "Nearly five times GTA Five's launch day, and more than three times Avengers Endgame's entire opening weekend.",
      3: "Its first trailer still holds YouTube's record: over ninety million views in one day, for a non-music video.",
      4: "And this month, it was crowned Game of the Year."}
SUB = dict(EN)
SUB[1] = "GTA 6 made about $3.8 billion in its first 24 hours.|That's around $44,000 every single second."
SUB[2] = "Nearly 5 times GTA 5's launch day, and more than 3 times|Avengers: Endgame's entire opening weekend."
SUB[3] = "Its first trailer still holds YouTube's record:|over 90 million views in one day, for a non-music video."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
def s1(fr, d, t):
    title(d, ['GTA VI', 'DAY ONE'], t, colors=[PINK, WHITE])
    glow(fr, 540, 560, 280, PINK, 0.25)
    icon(fr, 'pad', 540, 560 + 8 * math.sin(t * 2), 240 * back(prog(t, 0.0, 0.5)))
    t0 = ev(1, 'three point') - 0.4; u = eo(prog(t, t0, 1.6))
    if t > t0:
        txt(d, f'${3.79 * u:.2f} BILLION', 540, 850, 96, MINT, 1, stroke=6)
        txt(d, 'IN 24 HOURS', 540, 945, 44, WHITE, 1, stroke=4)
    t1 = ev(1, 'forty-four') - 0.4; s = back(prog(t, t1, 0.45))
    if s > 0:
        icon(fr, 'watch', 300, 1130, 130 * s)
        el = max(0.0, t - t1); per = int(43866 * min(el, 9.9))
        txt(d, '$44,000', 400, 1100, 84, GOLD, min(1, s), stroke=5, anchor='lm')
        txt(d, 'EVERY SECOND', 404, 1175, 38, WHITE, min(1, s), stroke=3, anchor='lm')
        for k in range(min(14, int(el * 3))):  # bills raining
            x = 160 + (k * 137) % 760; y = 1240 + ((el * 260 + k * 53) % 120)
            icon(fr, 'bill', x, y, 56)
def s2(fr, d, t):
    title(d, ['BIGGER THAN', 'HOLLYWOOD'], t, t0=ST[1] + 0.02, colors=[WHITE, GOLD])
    icon(fr, 'film', 860, 520, 130 * back(prog(t, ST[1] + 0.1, 0.4)))
    mx = 3.79
    hbar(d, 'GTA V · DAY ONE (2013)', '$0.82B', 120, 700, 840, 0.8157 / mx, (120, 140, 190), t, ev(2, 'gta five') - 0.4)
    hbar(d, 'AVENGERS: ENDGAME · OPENING WEEKEND', '$1.2B', 120, 880, 840, 1.2 / mx, (120, 140, 190), t, ev(2, 'avengers') - 0.4)
    hbar(d, 'GTA VI · DAY ONE (2026)', '$3.79B', 120, 1060, 840, 1.0, PINK, t, ST[1] + 0.4)
    pill(d, '≈ 4.6× GTA V', 540, 1230, 44, MINT, DARK, back(prog(t, ev(2, 'launch day') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['TRAILER 1'], t, t0=ST[2] + 0.02, colors=[PINK])
    s = back(prog(t, ST[2] + 0.1, 0.45))
    if s > 0:  # generic red play button (drawn, no logo)
        w, h = 300 * s, 210 * s
        d.rounded_rectangle([P(540 - w / 2), P(600 - h / 2), P(540 + w / 2), P(600 + h / 2)], radius=P(50 * s), fill=(235, 40, 40, 255))
        d.polygon([(P(510), P(600 - 50 * s)), (P(510), P(600 + 50 * s)), (P(510 + 90 * s), P(600))], fill=(255, 255, 255, 255))
    t0 = ev(3, 'ninety') - 0.5; u = eo(prog(t, t0, 1.4))
    if t > t0:
        txt(d, f'{90.4 * u:.1f} MILLION', 540, 860, 92, WHITE, 1, stroke=6)
        txt(d, 'YOUTUBE VIEWS IN 24 HOURS', 540, 950, 40, GOLD, 1, stroke=3)
    pill(d, 'STILL THE RECORD', 540, 1100, 50, MINT, DARK, back(prog(t, ev(3, 'record') - 0.2, 0.4)))
    pill(d, 'NON-MUSIC VIDEOS', 540, 1200, 36, (90, 100, 130), WHITE, back(prog(t, ev(3, 'non-music') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['GAME OF', 'THE YEAR'], t, t0=ST[3] + 0.02, colors=[WHITE, GOLD])
    glow(fr, 540, 760, 320, GOLD, 0.3)
    icon(fr, 'cup', 540, 760 + 8 * math.sin(t * 2), 320 * back(prog(t, ST[3] + 0.1, 0.5)))
    pill(d, '2026', 540, 1010, 56, GOLD, DARK, back(prog(t, ev(4, 'crowned') - 0.2, 0.4)))
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
