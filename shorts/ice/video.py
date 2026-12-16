"""LogicCoreLab EN short - BioPykrete (Hebrew University of Jerusalem, Colloids and Surfaces B, 2026): ice reinforced with
cellulose nanocrystals + engineered protein CBM3a-AFPIII; ~10x the compressive strength of pure ice (close to ordinary
concrete) and ~70x the energy absorbed before failure; lab-only, proposed for polar construction.  python3 video.py ..."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, snow, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('ice', '1f9ca'), ('brick', '1f9f1'), ('plant', '1f33f'), ('tube', '1f9ea'), ('drop', '1f4a7'), ('house', '1f3e0'), ('snow', '2744'), ('hammer', '1f528')]: load_icon(name, code)
ICE = (147, 210, 255)
EN = {1: "Scientists just made ice that's almost as strong as concrete.",
      2: "They froze water with cellulose nanocrystals from plants, plus an engineered protein that glues those fibers to the ice.",
      3: "The result, called BioPykrete, is about ten times stronger than normal ice, and absorbs about seventy times more energy before it breaks.",
      4: "It's still lab-only. But one day, it could help build in the Arctic, using the one material that's already everywhere there: ice."}
SUB = dict(EN)
SUB[2] = "They froze water with cellulose nanocrystals from plants,|plus an engineered protein that glues those fibers to the ice."
SUB[3] = "The result, called BioPykrete, is about 10 times stronger than normal ice,|and absorbs about 70 times more energy before it breaks."
SUB[4] = "It's still lab-only. But one day, it could help build in the Arctic,|using the one material that's already everywhere there: ice."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
def s1(fr, d, t):
    title(d, ['ICE AS STRONG', 'AS CONCRETE'], t, colors=[ICE, WHITE])
    snow(d, t, 0.6); glow(fr, 540, 820, 380, ICE, 0.3)
    icon(fr, 'ice', 360, 820 + 10 * math.sin(t * 2), 300 * back(prog(t, 0.1, 0.5)))
    s = back(prog(t, ev(1, 'concrete') - 0.3, 0.5)); icon(fr, 'brick', 720, 820 - 10 * math.sin(t * 2), 280 * s)
    if s > 0: txt(d, '≈', 540, 820, 120, WHITE, s, stroke=6)
    pill(d, 'ALMOST', 540, 1150, 50, YEL, DARK, back(prog(t, ev(1, 'almost') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['THE', 'RECIPE'], t, t0=ST[1] + 0.02, colors=[WHITE, ICE])
    items = [('drop', 'WATER', 'froze'), ('plant', 'PLANT CELLULOSE', 'cellulose'), ('tube', 'GLUE PROTEIN', 'protein')]
    for k, (ic, lab, w) in enumerate(items):
        s = back(prog(t, ev(2, w) - 0.3, 0.45)); y = 560 + k * 230
        icon(fr, ic, 300, y, 170 * s)
        if s > 0: txt(d, lab, 420, y, 48, [ICE, GREEN, YEL][k], min(1, s), anchor='lm', stroke=4)
        if k and s > 0: txt(d, '+', 300, y - 118, 60, WHITE, min(1, s), stroke=4)
def s3(fr, d, t):
    title(d, ['BIOPYKRETE'], t, t0=ST[2] + 0.02, colors=[ICE])
    icon(fr, 'hammer', 900, 520, 150 * back(prog(t, ST[2] + 0.2, 0.4)))
    hbar(d, 'STRENGTH vs NORMAL ICE', '10x', 120, 700, 840, 0.30, ICE, t, ev(3, 'ten') - 0.4)
    hbar(d, 'ENERGY ABSORBED BEFORE BREAKING', '70x', 120, 900, 840, 0.98, YEL, t, ev(3, 'seventy') - 0.4)
    pill(d, 'BENDS INSTEAD OF SHATTERING', 540, 1110, 38, GREEN, DARK, back(prog(t, ev(3, 'breaks') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['BUILT FROM', 'ICE'], t, t0=ST[3] + 0.02, colors=[WHITE, ICE])
    snow(d, t, 0.8)
    a = prog(t, ST[3] + 0.1, 0.5)
    d.ellipse([P(140), P(960), P(940), P(1260)], fill=(220, 238, 255, int(70 * a)))
    for k in range(3):
        s = back(prog(t, ev(4, 'build') - 0.3 + k * 0.15, 0.45)); icon(fr, 'house', 300 + k * 240, 900 - (40 if k == 1 else 0), 200 * s)
    pill(d, 'LAB-ONLY FOR NOW', 540, 620, 40, YEL, DARK, back(prog(t, ev(4, 'lab') - 0.3, 0.4)))
    pill(d, 'ARCTIC CONSTRUCTION', 540, 1150, 42, ICE, DARK, back(prog(t, ev(4, 'Arctic') - 0.3, 0.4)))
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
