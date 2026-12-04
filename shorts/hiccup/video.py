"""LogicCoreLab EN short - Why we hiccup: the gill-ventilation hypothesis (Straus et al., BioEssays 2003).
Hook = '370 million years ago' mystery, payoff = tadpole. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('frog', '1f438'), ('fish', '1f41f'), ('doc', '1f468-200d-1f52c'), ('q', '2753'), ('brain', '1f9e0'), ('speak', '1f5e3'), ('drop', '1f4a7')]:
    load_icon(name, code)

EN = {1: "Every time you hiccup, your body might be replaying something from three hundred and seventy million years ago.",
      2: "A hiccup is a sudden spasm of your diaphragm, and then your vocal cords snap shut. That's the hic.",
      3: "Doctors still aren't sure why we do it. But one theory points to tadpoles.",
      4: "Tadpoles breathe with gills: they gulp water, then close their airway so it doesn't reach their lungs.",
      5: "That's almost exactly the same move as a hiccup, and it's controlled by a similar circuit in the brainstem.",
      6: "So your hiccups could be an ancient breathing reflex, left over from our fish-like ancestors.",
      7: "Next time you hiccup, say hi to your inner tadpole. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "Every time you hiccup, your body might be replaying something|from 370 million years ago."
SUB[2] = "A hiccup is a sudden spasm of your diaphragm,|and then your vocal cords snap shut. That's the \"hic\"."
SUB[4] = "Tadpoles breathe with gills: they gulp water,|then close their airway so it doesn't reach their lungs."
SUB[5] = "That's almost exactly the same move as a hiccup,|and it's controlled by a similar circuit in the brainstem."
SUB[7] = "Next time you hiccup, say hi to your inner tadpole.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
POND = (52, 211, 153); LUNG = (251, 146, 160); SKIN = (253, 220, 180)
def hic_times(t0, t1, gap=1.25): return [t0 + k * gap for k in range(int((t1 - t0) / gap) + 1)]
def jolt(t, times, dur=0.22):
    j = 0
    for h in times:
        if h <= t < h + dur: j = max(j, 1 - (t - h) / dur)
    return j
def torso(d, cx, cy, s, t, jl=0.0, a=1.0):
    A = int(255 * a); sc = s / 300
    d.rounded_rectangle([P(cx - 170 * sc), P(cy - 260 * sc), P(cx + 170 * sc), P(cy + 240 * sc)], radius=P(120 * sc), fill=(40, 60, 110, A), outline=(120, 150, 220, A), width=P(5))
    d.ellipse([P(cx - 70 * sc), P(cy - 420 * sc), P(cx + 70 * sc), P(cy - 280 * sc)], fill=(40, 60, 110, A), outline=(120, 150, 220, A), width=P(5))
    br = 1 + 0.05 * math.sin(t * 2.5) + 0.12 * jl
    for sx in (-1, 1):
        x = cx + sx * 75 * sc; d.ellipse([P(x - 60 * sc * br), P(cy - 200 * sc), P(x + 60 * sc * br), P(cy + 20 * sc)], fill=LUNG + (A,))
    dy = cy + 70 * sc + 40 * sc * jl
    d.arc([P(cx - 160 * sc), P(dy - 50 * sc), P(cx + 160 * sc), P(dy + 120 * sc)], 190, 350, fill=YEL + (A,), width=P(12 * sc))
    return dy
def tadpole(d, x, y, s, t, a=1.0, col=(74, 85, 104)):
    A = int(255 * a); w = math.sin(t * 9)
    pts = [(P(x + s * 0.4 + s * 0.9 * k / 8), P(y + s * 0.18 * w * (k / 8) ** 1.5 * math.sin(k * 0.8 + t * 9))) for k in range(9)]
    d.line(pts, fill=col + (A,), width=P(s * 0.16), joint='curve')
    d.ellipse([P(x - s * 0.5), P(y - s * 0.38), P(x + s * 0.5), P(y + s * 0.38)], fill=col + (A,))
    d.ellipse([P(x - s * 0.3), P(y - s * 0.2), P(x - s * 0.14), P(y - s * 0.04)], fill=WHITE + (A,))
    d.ellipse([P(x - s * 0.25), P(y - s * 0.15), P(x - s * 0.17), P(y - s * 0.07)], fill=DARK + (A,))
def s1(fr, d, t):
    title(d, ['YOUR HICCUPS MAY BE', '370 MILLION YEARS OLD'], t, sz=68, colors=[WHITE, POND])
    hs = hic_times(0.4, ST[1]); jl = jolt(t, hs)
    torso(d, 540, 860 - 25 * jl, 300, t, jl)
    if jl > 0: txt(d, 'HIC!', 820, 620 - 30 * (1 - jl), 90 * (0.8 + 0.4 * jl), YEL, stroke=6, shadow=True)
    icon(fr, 'q', 260, 640, 130 * back(prog(t, ev(1, 'replaying') - 0.3, 0.4)) * (1 + 0.08 * math.sin(t * 7)))
    pill(d, 'A LEFTOVER FROM WHAT?', 540, 1270, 50, YEL, DARK, back(prog(t, ev(1, 'million') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['WHAT IS', 'A HICCUP?'], t, t0=ST[1] + 0.05, colors=[WHITE, YEL])
    td = ev(2, 'diaphragm') - 0.3; tv = ev(2, 'snap') - 0.2; th = ev(2, "that's") + 0.45
    jl = jolt(t, [td, td + 1.4, th], 0.3)
    dy = torso(d, 540, 900, 300, t, jl)
    pill(d, '1. DIAPHRAGM SPASM', 540, 1120, 44, YEL, DARK, back(prog(t, td, 0.4)))
    s = prog(t, tv, 0.3)
    if s > 0:
        x, y = 540, 900 - 350
        c = eo(s) if t < th + 0.4 else 1
        d.line([(P(x - 50), P(y)), (P(x - 50 + 45 * c), P(y))], fill=RED + (255,), width=P(12)); d.line([(P(x + 50), P(y)), (P(x + 50 - 45 * c), P(y))], fill=RED + (255,), width=P(12))
    pill(d, '2. VOCAL CORDS SNAP SHUT', 540, 1215, 44, RED, DARK, back(prog(t, tv, 0.4)))
    j2 = jolt(t, [th], 0.5)
    if t >= th: txt(d, '"HIC"', 840, 640, 100 * (1 + 0.3 * j2) * back(prog(t, th, 0.3)), YEL, stroke=6, shadow=True)
def s3(fr, d, t):
    title(d, ['NOBODY KNOWS', 'WHY...'], t, t0=ST[2] + 0.05, colors=[WHITE, RED])
    icon(fr, 'doc', 540, 760, 300 * back(prog(t, ST[2] + 0.1, 0.4)))
    for k, (x, y) in enumerate([(300, 600), (790, 580), (820, 860)]):
        icon(fr, 'q', x, y + 10 * math.sin(t * 3 + k), 100 * back(prog(t, ev(3, 'sure') - 0.3 + k * 0.15, 0.4)))
    s = back(prog(t, ev(3, 'tadpoles') - 0.4, 0.45))
    tadpole(d, 540, 1120, 120 * s, t)
    pill(d, 'ONE THEORY:', 540, 1260, 46, POND, DARK, back(prog(t, ev(3, 'theory') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['TADPOLES', 'GULP & CLOSE'], t, t0=ST[3] + 0.05, colors=[POND, WHITE])
    a = prog(t, ST[3] + 0.05, 0.3)
    d.rounded_rectangle([P(80), P(520), P(1000), P(1150)], radius=P(40), fill=(16, 90, 110, int(140 * a)))
    tadpole(d, 470, 820, 330 * back(prog(t, ST[3] + 0.1, 0.45)), t)
    g = prog(t, ev(4, 'gulp') - 0.3, 1.4)
    if g > 0:
        for k in range(6):
            p = (g * 2 + k / 6) % 1.0; x = 200 + 170 * p; y = 800 + 30 * math.sin(k * 2)
            icon(fr, 'drop', x, y, 50, alpha=1 - p)
    c = prog(t, ev(4, 'close') - 0.3, 0.3)
    if c > 0:
        d.line([(P(360), P(720)), (P(360), P(720 + 50 * eo(c)))], fill=RED + (255,), width=P(12))
        d.line([(P(360), P(920)), (P(360), P(920 - 50 * eo(c)))], fill=RED + (255,), width=P(12))
    pill(d, 'WATER → GILLS', 330, 1060, 40, CYAN, DARK, back(prog(t, ev(4, 'gills') - 0.3, 0.4)))
    pill(d, 'AIRWAY SHUT', 760, 1060, 40, RED, DARK, back(prog(t, ev(4, 'close') - 0.3, 0.4)))
    pill(d, 'NO WATER IN LUNGS', 540, 1250, 46, LUNG, DARK, back(prog(t, ev(4, 'lungs') - 0.3, 0.4)))
def s5(fr, d, t):
    title(d, ['THE SAME', 'MOVE'], t, t0=ST[4] + 0.05, colors=[WHITE, YEL])
    hs = hic_times(ST[4] + 0.4, ST[5], 1.1); jl = jolt(t, hs)
    torso(d, 300, 800, 220, t, jl, back(prog(t, ST[4] + 0.1, 0.4)) if t < ST[4] + 0.5 else 1)
    tadpole(d, 780, 760 - 20 * jl, 170 * back(prog(t, ST[4] + 0.2, 0.4)), t)
    if prog(t, ev(5, 'same') - 0.3, 0.3) > 0: txt(d, '=', 540, 780, 130 * back(prog(t, ev(5, 'same') - 0.3, 0.4)), YEL, stroke=6, shadow=True)
    if jl > 0: txt(d, 'HIC!', 540, 600, 60 * (0.8 + 0.4 * jl), YEL, stroke=5)
    s = back(prog(t, ev(5, 'brainstem') - 0.4, 0.4))
    icon(fr, 'brain', 540, 1130, 150 * s)
    pill(d, 'SAME BRAINSTEM CIRCUIT', 540, 1270, 44, CYAN, DARK, back(prog(t, ev(5, 'circuit') - 0.3, 0.4)))
def s6(fr, d, t):
    title(d, ['AN ANCIENT', 'LEFTOVER'], t, t0=ST[5] + 0.05, colors=[WHITE, POND])
    y = 820; a = prog(t, ST[5] + 0.1, 0.3)
    d.line([(P(120), P(y + 130)), (P(960), P(y + 130))], fill=WHITE + (int(255 * a),), width=P(6))
    steps = [('fish', 200, 'FISH'), ('frog', 540, 'AMPHIBIANS'), (None, 880, 'YOU')]
    for k, (ic, x, lab) in enumerate(steps):
        s = back(prog(t, ST[5] + 0.3 + k * 0.6, 0.45))
        if ic: icon(fr, ic, x, y, 170 * s)
        else: person(d, x, y + 20, 150 * s, CYAN)
        txt(d, lab, x, y + 190, 38 * s, POND if k < 2 else CYAN, stroke=3)
        if k < 2 and prog(t, ST[5] + 0.6 + k * 0.6, 0.3) > 0: txt(d, '→', x + 170, y, 70, WHITE, prog(t, ST[5] + 0.6 + k * 0.6, 0.3), stroke=4)
    pill(d, 'ANCIENT BREATHING REFLEX', 540, 1240, 46, YEL, DARK, back(prog(t, ev(6, 'reflex') - 0.3, 0.4)))
def s7(fr, d, t):
    hs = hic_times(ST[6] + 0.5, TOTAL, 1.2); jl = jolt(t, hs)
    torso(d, 380, 820, 250, t, jl)
    s = back(prog(t, ev(7, 'tadpole') - 0.4, 0.45))
    tadpole(d, 380, 760, 70 * s, t, col=(60, 160, 110))
    if s > 0.5: d.ellipse([P(380 - 70), P(760 - 60), P(380 + 70), P(760 + 60)], outline=POND + (255,), width=P(5))
    txt(d, 'SAY HI', 780, 720, 90 * back(prog(t, ev(7, 'hi') - 0.3, 0.4)), YEL, stroke=6, shadow=True)
    txt(d, 'TO YOUR', 780, 820, 60 * back(prog(t, ev(7, 'inner') - 0.3, 0.4)), WHITE, stroke=5, shadow=True)
    txt(d, 'INNER TADPOLE', 600, 1150, 80 * s, POND, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
