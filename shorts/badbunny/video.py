"""LogicCoreLab EN short - Bad Bunny 2026 in numbers: Grammy Album of the Year (DeBÍ TiRAR MÁS FOTOS, Feb 2026);
Super Bowl LX halftime = first performed mostly in Spanish, 135M+ viewers (preliminary); Spotify Wrapped 2026 top global
artist for a record 5th time, ~19.5B streams -> x3 min = ~111,000 years of audio. No photos/likeness: icons only.
python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('note', '1f3b5'), ('notes', '1f3b6'), ('cup', '1f3c6'), ('ball', '1f3c8'), ('mic', '1f3a4'),
                   ('phones', '1f3a7'), ('disc', '1f4bf'), ('tv', '1f4fa'), ('cal', '1f4c5'), ('globe', '1f30d')]: load_icon(name, code)
PINK = (255, 90, 170); MINT = (80, 230, 170); SPOT = (30, 215, 96)
EN = {1: "Bad Bunny just had one of the biggest years any musician has ever had.",
      2: "In February, he won the Grammy for Album of the Year, then headlined the Super Bowl: the first halftime show performed mostly in Spanish, with over one hundred and thirty-five million viewers.",
      3: "On Spotify, he was the world's most-streamed artist for a record fifth time, with about nineteen and a half billion streams.",
      4: "At about three minutes a song, that's more than one hundred thousand years of music, in a single year."}
SUB = dict(EN)
SUB[2] = "In February, he won the Grammy for Album of the Year,|then headlined the Super Bowl: the first halftime show|performed mostly in Spanish, with over 135 million viewers."
SUB[3] = "On Spotify, he was the world's most-streamed artist|for a record 5th time, with about 19.5 billion streams."
SUB[4] = "At about 3 minutes a song, that's more than|100,000 years of music, in a single year."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
def s1(fr, d, t):
    title(d, ['BAD BUNNY', 'IN NUMBERS'], t, colors=[PINK, WHITE])
    glow(fr, 540, 700, 300, PINK, 0.25)
    icon(fr, 'mic', 540, 700 + 8 * math.sin(t * 2), 280 * back(prog(t, 0.0, 0.5)))
    for k, nm in enumerate(['note', 'notes', 'note', 'notes', 'note']):
        a = t * 0.9 + k * 2 * math.pi / 5; s = back(prog(t, 0.3 + 0.12 * k, 0.4))
        icon(fr, nm, 540 + 400 * math.cos(a), 700 + 290 * math.sin(a), 100 * s)
    pill(d, '2026', 540, 1060, 64, GOLD, DARK, back(prog(t, ev(1, 'biggest') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['GRAMMY +', 'SUPER BOWL'], t, t0=ST[1] + 0.02, colors=[GOLD, WHITE])
    s = back(prog(t, ST[1] + 0.1, 0.45))
    icon(fr, 'cup', 280, 560, 190 * s)
    txt(d, 'ALBUM OF', 400, 530, 50, WHITE, min(1, s), stroke=4, anchor='lm')
    txt(d, 'THE YEAR', 400, 595, 50, GOLD, min(1, s), stroke=4, anchor='lm')
    s2_ = back(prog(t, ev(2, 'super bowl') - 0.3, 0.45))
    icon(fr, 'ball', 280, 790, 170 * s2_)
    txt(d, 'HALFTIME SHOW', 400, 760, 50, WHITE, min(1, s2_), stroke=4, anchor='lm')
    txt(d, 'MOSTLY IN SPANISH', 400, 825, 44, MINT, min(1, s2_), stroke=4, anchor='lm')
    pill(d, 'A FIRST', 540, 940, 42, PINK, WHITE, back(prog(t, ev(2, 'first halftime') - 0.2, 0.4)))
    t0 = ev(2, 'one hundred') - 0.4; u = eo(prog(t, t0, 1.4))
    if t > t0:
        icon(fr, 'tv', 230, 1120, 130)
        txt(d, f'{135 * u:.0f}M+', 330, 1100, 104, WHITE, 1, stroke=6, anchor='lm')
        txt(d, 'VIEWERS', 336, 1185, 40, GOLD, 1, stroke=3, anchor='lm')
def s3(fr, d, t):
    title(d, ['#1 ON SPOTIFY', '5TH TIME'], t, t0=ST[2] + 0.02, colors=[SPOT, WHITE])
    for k in range(5):  # five crowns-of-the-year as discs
        s = back(prog(t, ST[2] + 0.2 + 0.18 * k, 0.4)); on = t > ev(3, 'fifth') - 0.2 or k < 4
        if s > 0:
            icon(fr, 'disc', 160 + 190 * k, 580, 130 * s, alpha=1.0 if on else 0.35)
            txt(d, str(k + 1), 160 + 190 * k, 680, 40, SPOT if k == 4 else WHITE, min(1, s), stroke=3)
    pill(d, 'RECORD', 540, 770, 46, SPOT, DARK, back(prog(t, ev(3, 'record') - 0.2, 0.4)))
    t0 = ev(3, 'nineteen') - 0.4; u = eo(prog(t, t0, 1.6))
    if t > t0:
        icon(fr, 'phones', 540, 950, 170)
        txt(d, f'{19.5 * u:.1f} BILLION', 540, 1110, 100, WHITE, 1, stroke=6)
        txt(d, 'STREAMS IN 2026', 540, 1200, 42, SPOT, 1, stroke=3)
def s4(fr, d, t):
    title(d, ['THE MATH'], t, t0=ST[3] + 0.02, colors=[GOLD])
    s = prog(t, ST[3] + 0.15, 0.4)
    txt(d, '19.5B × 3 MIN', 540, 470, 70, WHITE, s, stroke=5)
    txt(d, '= 58.5 BILLION MINUTES', 540, 550, 44, GRAY, prog(t, ev(4, 'three minutes') + 0.2, 0.4), stroke=3)
    t0 = ev(4, 'one hundred') - 0.4; u = eo(prog(t, t0, 1.6))
    if t > t0:
        glow(fr, 540, 780, 260, GOLD, 0.25)
        icon(fr, 'notes', 540, 760, 190 * back(prog(t, t0, 0.4)))
        txt(d, f'{111 * u:.0f},000', 540, 960, 120, GOLD, 1, stroke=7)
        txt(d, 'YEARS OF MUSIC', 540, 1060, 52, WHITE, 1, stroke=4)
    pill(d, 'IN ONE YEAR', 540, 1170, 46, PINK, WHITE, back(prog(t, ev(4, 'single') - 0.2, 0.4)))
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
