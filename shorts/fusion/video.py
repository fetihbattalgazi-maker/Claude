"""LogicCoreLab EN short - Fusion endurance record: Energy Singularity's HH70 (Shanghai) held plasma 19,835 s (~5.5 h,
Dec 11 2026), beating TRIAM-1M's 18,974 s (2003). HTS magnets; no net electricity; company-reported.
python3 video.py preview T.. | render"""
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('sun', '2600'), ('flag', '1f1e8-1f1f3'), ('magnet', '1f9f2'), ('watch', '23f1'), ('bolt', '26a1'), ('bulb', '1f4a1'), ('atom', '269b')]: load_icon(name, code)
PLASMA = (255, 120, 220); HOT = (255, 170, 60); ICE = (120, 200, 255)
EN = {1: "A Chinese company just kept an artificial sun burning for five and a half hours.",
      2: "Its reactor, called HH70, held superheated plasma for nineteen thousand eight hundred and thirty-five seconds, beating a world record that had stood since 2003.",
      3: "The plasma floats inside a magnetic cage made of high-temperature superconductors, because no material on Earth could touch it.",
      4: "It doesn't make electricity yet, but holding plasma this long is one of the hardest steps toward fusion power."}
SUB = dict(EN)
SUB[1] = "A Chinese company just kept an artificial sun|burning for 5 and a half hours."
SUB[2] = "Its reactor, called HH70, held superheated plasma|for 19,835 seconds, beating a world record|that had stood since 2003."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
_r = random.Random(5); PART = [(_r.uniform(0, 6.283), _r.uniform(-1, 1), _r.uniform(0.6, 1.4)) for _ in range(90)]
def torus(fr, d, cx, cy, R, r, t, a=1.0, cage=0.0):
    """tokamak seen at an angle: glowing plasma ring + particles; optional magnet coils"""
    glow(fr, cx, cy, R * 1.5, PLASMA, 0.22 * a)
    for k in range(3):
        rr = max(2, R + (k - 1) * r * 0.35 * min(1, R / 330))
        d.ellipse([P(cx - rr), P(cy - rr * 0.38), P(cx + rr), P(cy + rr * 0.38)], outline=(PLASMA if k == 1 else HOT) + (int(200 * a),), width=P(10 if k == 1 else 5))
    for ph, off, sp in PART:
        an = ph + t * 2.2 * sp; rr = R + off * r * 0.5
        x = cx + rr * math.cos(an); y = cy + rr * 0.38 * math.sin(an) + off * 8
        s = 4 + 3 * (0.5 + 0.5 * math.sin(an))
        d.ellipse([P(x - s), P(y - s), P(x + s), P(y + s)], fill=(255, 230, 250, int(220 * a)))
    if cage > 0:
        for k in range(14):
            an = k * 2 * math.pi / 14; x = cx + R * math.cos(an); y = cy + R * 0.38 * math.sin(an)
            h = r * 0.9 * eo(clamp(cage * 14 - k)); w = r * 0.32
            if h > 1:
                d.ellipse([P(x - w), P(y - h), P(x + w), P(y + h)], outline=ICE + (int(230 * a),), width=P(7))
def s1(fr, d, t):
    title(d, ['ARTIFICIAL SUN', 'RECORD'], t, colors=[HOT, WHITE])
    torus(fr, d, 540, 720, 330 * eo(prog(t, 0, 0.8)) + 1, 120, t)
    icon(fr, 'sun', 540, 720, 150 * back(prog(t, 0.2, 0.5)))
    icon(fr, 'flag', 200, 470, 100 * back(prog(t, ev(1, 'chinese') - 0.2, 0.4)))
    t0 = ev(1, 'five and') - 0.4; u = eo(prog(t, t0, 1.0))
    if t > t0:
        txt(d, f'{5.5 * u:.1f} HOURS', 540, 1060, 110, WHITE, 1, stroke=7)
        txt(d, 'NON-STOP', 540, 1160, 44, HOT, 1, stroke=4)
def s2(fr, d, t):
    title(d, ['HH70 vs', 'THE OLD RECORD'], t, t0=ST[1] + 0.02, colors=[PLASMA, WHITE])
    t0 = ev(2, 'nineteen') - 0.4; u = eo(prog(t, t0, 1.8))
    s = back(prog(t, ST[1] + 0.1, 0.4))
    icon(fr, 'watch', 540, 560, 150 * s)
    if t > t0:
        txt(d, f'{int(19835 * u):,} s', 540, 740, 110, WHITE, 1, stroke=7)
    hbar(d, 'TRIAM-1M · JAPAN · 2003', '18,974 s', 120, 960, 840, 18974 / 19835 * 0.86, (120, 140, 190), t, ev(2, 'world record') - 0.5)
    hbar(d, 'HH70 · CHINA · 2026', '19,835 s', 120, 1130, 840, 0.86, PLASMA, t, ev(2, 'nineteen') - 0.3, dur=1.8)
    pill(d, '+14 MINUTES · 23-YEAR RECORD BROKEN', 540, 1290, 36, GOLD, DARK, back(prog(t, ev(2, 'since') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['A CAGE', 'OF MAGNETS'], t, t0=ST[2] + 0.02, colors=[ICE, WHITE])
    cg = prog(t, ev(3, 'magnetic') - 0.3, 1.4)
    torus(fr, d, 540, 760, 330, 120, t, cage=cg)
    icon(fr, 'magnet', 880, 470, 110 * back(prog(t, ev(3, 'magnetic') - 0.3, 0.4)))
    pill(d, 'HIGH-TEMPERATURE SUPERCONDUCTORS', 540, 1000, 34, ICE, DARK, back(prog(t, ev(3, 'high-temperature') - 0.2, 0.4)))
    s = back(prog(t, ev(3, 'no material') - 0.2, 0.4))
    if s > 0:
        txt(d, 'NOTHING CAN TOUCH IT', 540, 1110, 54, HOT, min(1, s), stroke=5)
        txt(d, 'millions of degrees hot', 540, 1175, 34, GRAY, min(1, s), stroke=3)
def s4(fr, d, t):
    title(d, ['FUSION POWER?', 'NOT YET'], t, t0=ST[3] + 0.02, colors=[HOT, WHITE])
    torus(fr, d, 540, 670, 260, 100, t, a=0.7, cage=1.0)
    s = back(prog(t, ev(4, 'electricity') - 0.3, 0.4))
    if s > 0:
        icon(fr, 'bulb', 400, 930, 130 * s, alpha=0.45)
        d.line([P(330), P(1000), P(470), P(860)], fill=RED + (255,), width=P(12))
        txt(d, 'NO POWER', 490, 905, 48, WHITE, min(1, s), stroke=4, anchor='lm')
        txt(d, 'TO THE GRID YET', 490, 960, 36, GRAY, min(1, s), stroke=3, anchor='lm')
    pill(d, 'BUT A HUGE STEP', 540, 1110, 50, MINT if False else (80, 230, 170), DARK, back(prog(t, ev(4, 'hardest') - 0.2, 0.4)))
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
