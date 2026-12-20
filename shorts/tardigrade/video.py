"""LogicCoreLab EN short - Tardigrades survived open space. FOTON-M3 mission, Sept 2007 (Jonsson et al., Current Biology
2008): dried tardigrades exposed to space vacuum (and some to solar UV) for 10 days; many survived and some laid eggs
that hatched. Survival trick: anhydrobiosis, curling into a 'tun' with metabolism near zero.
FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('earth', '1f30d'), ('sat', '1f6f0'), ('egg', '1f95a'), ('rocket', '1f680'), ('drop', '1f4a7'), ('micro', '1f52c')]:
    load_icon(name, code)

EN = {1: "This tiny animal survived open space, without a spacesuit.",
      2: "In two thousand seven, scientists sent tardigrades into orbit and exposed them to the vacuum of space for ten days.",
      3: "Many came back alive, and some even laid eggs that hatched.",
      4: "Their trick: they dry out, curl into a ball called a tun, and almost completely shut down."}
SUB = dict(EN)
SUB[2] = "In 2007, scientists sent tardigrades into orbit|and exposed them to the vacuum of space for 10 days."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
SKIN = (232, 196, 176); SKIN2 = (205, 160, 140); PINK = (244, 114, 182)
_rs = random.Random(3); STARS = [(_rs.uniform(0, 1080), _rs.uniform(380, 1400), _rs.uniform(1.5, 4)) for _ in range(90)]

def stars(d, t, a=1.0):
    for k, (x, y, r) in enumerate(STARS):
        al = int(a * 255 * (0.5 + 0.5 * math.sin(t * 2 + k)))
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(255, 255, 255, al))
def tardi(d, cx, cy, sz, t, tun=0.0, rot=0.0):
    """Code-drawn tardigrade. tun=0 active (legs walking), tun=1 curled dry ball."""
    sc = sz / 400; ca, sa = math.cos(rot), math.sin(rot)
    def pt(x, y): return (P(cx + (x * ca - y * sa) * sc), P(cy + (x * sa + y * ca) * sc))
    L = 1 - 0.55 * tun; Hh = 1 + 0.35 * tun
    # legs (4 pairs) under the body, shrink into tun
    for k in range(4):
        x = (-120 + k * 80) * L; sw = math.sin(t * 6 + k * 1.3) * 14 * (1 - tun)
        ln = 70 * (1 - tun) + 4
        for side in (1,):
            x0, y0 = x + sw, 40 * Hh; x1, y1 = x + sw * 1.6, 40 * Hh + ln
            d.line([pt(x0, y0), pt(x1, y1)], fill=SKIN2 + (255,), width=P(30 * sc))
            if tun < 0.7:
                for c in (-10, 0, 10): d.line([pt(x1, y1), pt(x1 + c, y1 + 18)], fill=(90, 70, 60, 255), width=P(5 * sc))
    # body segments
    for k in range(5):
        x = (-150 + k * 75) * L; ry = (70 + (12 if 0 < k < 4 else 0)) * Hh; rx = 70 * (1 - 0.3 * tun) + 25 * tun
        box = [pt(x - rx, -ry), pt(x + rx, ry)]
        d.ellipse([min(box[0][0], box[1][0]), min(box[0][1], box[1][1]), max(box[0][0], box[1][0]), max(box[0][1], box[1][1])], fill=SKIN + (255,), outline=SKIN2 + (255,), width=P(4 * sc))
    for k in range(1, 5):
        x = (-150 + k * 75 - 37) * L
        d.line([pt(x, -60 * Hh), pt(x, 50 * Hh)], fill=SKIN2 + (180,), width=P(4 * sc))
    if tun < 0.8:   # head: eyes + mouth
        hx = -150 * L - 40
        for ey in (-22,): d.ellipse([pt(hx + 8, ey - 8)[0], pt(hx + 8, ey - 8)[1], pt(hx + 24, ey + 8)[0], pt(hx + 24, ey + 8)[1]], fill=(30, 20, 20, 255))
        d.ellipse([pt(hx - 22, 0)[0], pt(hx - 22, 0)[1] - P(10 * sc), pt(hx - 4, 0)[0], pt(hx - 4, 0)[1] + P(10 * sc)], fill=(150, 90, 90, 255))
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    title(d, ['IT SURVIVED SPACE', 'NO SPACESUIT'], t, colors=[WHITE, PINK])
    stars(d, t)
    tardi(d, 540, 820 + 15 * math.sin(t * 1.6), 560, t, rot=0.08 * math.sin(t * 1.1))
    pill(d, 'SMALLER THAN 1 MM', 540, 1160, 44, CYAN, DARK, back(prog(t, ev(1, 'tiny') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['2007: 10 DAYS', 'IN OPEN SPACE'], t, t0=ST[1] + 0.02, colors=[YEL, WHITE])
    stars(d, t)
    icon(fr, 'earth', 540, 860, 380)
    a = (t - ST[1]) * 1.3
    sx, sy = 540 + 330 * math.cos(a), 860 + 130 * math.sin(a)
    icon(fr, 'sat', sx, sy, 140)
    u = prog(t, ev(2, 'vacuum') - 0.3, 1.8); days = int(10 * eo(u))
    if u > 0:
        txt(d, f'DAY {days}', 540, 1180, 90, YEL, stroke=6, shadow=True)
        pill(d, 'VACUUM · COLD · RADIATION', 540, 1290, 36, RED, WHITE, back(prog(t, ev(2, 'vacuum') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['MANY CAME', 'BACK ALIVE'], t, t0=ST[2] + 0.02, colors=[WHITE, GREEN])
    tardi(d, 540, 740, 480, t, rot=0.05 * math.sin(t * 3))
    for k in range(3):
        s = back(prog(t, ev(3, 'eggs') - 0.3 + k * 0.15, 0.4))
        if s > 0: icon(fr, 'egg', 330 + k * 210, 1040, 120 * s)
    pill(d, 'AND THE EGGS HATCHED', 540, 1220, 46, GREEN, DARK, back(prog(t, ev(3, 'hatched') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['THE TRICK:', 'BECOME A "TUN"'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    u = eio(prog(t, ev(4, 'curl') - 0.4, 1.4))
    tardi(d, 540, 780, 520, t, tun=u)
    for k, (lab, w) in enumerate([('DRIES OUT', 'dry'), ('CURLS UP', 'curl'), ('SHUTS DOWN', 'shut')]):
        s = back(prog(t, ev(4, w) - 0.3, 0.4))
        pill(d, lab, 540, 1040 + k * 80, 40, [CYAN, YEL, RED][k], DARK, s)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
