"""LogicCoreLab EN short - Creatine without exercise (Texas A&M RCT, J. Int. Soc. Sports Nutr., 2026): 64 sedentary adults aged
45-65, 10 g/day creatine or placebo for 12 weeks; in the no-exercise arm creatine gave ~+1.1 kg lean mass vs ~-0.16 kg placebo,
plus bench/leg press 1RM gains. Small, short trial.  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, snow, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('pill', '1f48a'), ('muscle', '1f4aa'), ('lift', '1f3cb'), ('sofa', '1f6cb'), ('cal', '1f4c5'), ('search', '1f50d')]:
    try: load_icon(name, code)
    except Exception: pass
EN = {1: "Taking creatine may build muscle, even if you never go to the gym.",
      2: "In a new study, sixty-four inactive adults, aged forty-five to sixty-five, took either ten grams of creatine a day, or a placebo, for twelve weeks.",
      3: "Even without exercise, the creatine group gained about a kilogram of lean mass, and got stronger on the bench press and leg press.",
      4: "It's one small study, so don't skip the workout. But for keeping muscle as we age, it's a promising clue."}
SUB = dict(EN)
SUB[2] = "In a new study, 64 inactive adults, aged 45 to 65,|took either 10 grams of creatine a day, or a placebo, for 12 weeks."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
def s1(fr, d, t):
    title(d, ['MUSCLE WITHOUT', 'THE GYM?'], t, colors=[WHITE, YEL])
    glow(fr, 540, 830, 360, CYAN, 0.25)
    s = back(prog(t, 0.1, 0.5)); icon(fr, 'pill', 380, 830 + 10 * math.sin(t * 2), 300 * s)
    s2 = back(prog(t, ev(1, 'muscle') - 0.3, 0.5)); icon(fr, 'muscle', 720, 830 - 10 * math.sin(t * 2), 320 * s2)
    if s2 > 0: txt(d, '+', 550, 830, 110, WHITE, s2, stroke=6)
    pill(d, 'CREATINE', 540, 1150, 54, YEL, DARK, back(prog(t, ev(1, 'creatine') - 0.2, 0.4)))
def s2(fr, d, t):
    lt = t - ST[1]
    title(d, ['THE STUDY'], t, t0=ST[1] + 0.02, colors=[WHITE])
    split = prog(t, ev(2, 'either') - 0.2, 0.6)
    for k in range(64):
        r, c = divmod(k, 8); s = back(prog(lt, 0.05 + k * 0.012, 0.3))
        col = (YEL if c < 4 else GRAY) if split > 0 else WHITE
        x = 190 + c * 100 + (split * 40 if c >= 4 else -split * 10); y = 450 + r * 78
        if s > 0: person(d, x, y, 62 * s, col)
    pill(d, 'AGE 45-65 · INACTIVE', 540, 1105, 40, CYAN, DARK, back(prog(t, ev(2, 'forty') - 0.3, 0.4)))
    if split > 0:
        txt(d, '10 G/DAY', 340, 1190, 46, YEL, split, stroke=4); txt(d, 'PLACEBO', 760, 1190, 46, GRAY, split, stroke=4)
    u = prog(t, ev(2, 'twelve') - 0.3, 1.2)
    if u > 0: pill(d, f'WEEK {max(1, int(12 * eo(u)))} / 12', 540, 1290, 44, WHITE, DARK, back(min(1, u * 3)))
def s3(fr, d, t):
    title(d, ['ZERO EXERCISE', 'STILL GAINED'], t, t0=ST[2] + 0.02, colors=[WHITE, GREEN])
    hbar(d, 'CREATINE · LEAN MASS', '+1.1 KG', 140, 820, 800, 0.62, GREEN, t, ev(3, 'kilogram') - 0.5)
    hbar(d, 'PLACEBO · LEAN MASS', '-0.16 KG', 140, 990, 800, 0.0, GRAY, t, ev(3, 'kilogram') - 0.1)
    for k, (lab, w) in enumerate([('BENCH PRESS ↑', 'bench'), ('LEG PRESS ↑', 'leg')]):
        pill(d, lab, 320 + k * 440, 1170, 40, YEL, DARK, back(prog(t, ev(3, w) - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['ONE SMALL', 'STUDY'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    s = back(prog(t, ST[3] + 0.1, 0.5)); icon(fr, 'lift', 540, 760 + 8 * math.sin(t * 3), 360 * s)
    pill(d, "DON'T SKIP THE WORKOUT", 540, 1030, 44, RED, WHITE, back(prog(t, ev(4, 'skip') - 0.3, 0.4)))
    pill(d, 'MUSCLE AS WE AGE · PROMISING', 540, 1130, 38, GREEN, DARK, back(prog(t, ev(4, 'promising') - 0.3, 0.4)))
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
