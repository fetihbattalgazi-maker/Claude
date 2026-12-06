"""LogicCoreLab EN short - Every planet fits between Earth and the Moon (at apogee).
Diameters (km): Mercury 4,879 · Venus 12,104 · Mars 6,779 · Jupiter 139,820 · Saturn 116,460 · Uranus 50,724 · Neptune 49,244
= 380,010 km. Apogee centre-centre ~405,500 km -> surface gap ~397,400 km -> ~17,000 km spare (rings excluded).
FAST LOOP FORMAT: ~26 s, no end card, last line "So yes..." flows back into the first. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('earth', '1f30d'), ('moon', '1f315'), ('ok', '2705'), ('ruler', '1f4cf')]:
    load_icon(name, code)

EN = {1: "Every planet in the solar system could fit in the gap between Earth and the Moon.",
      2: "When the Moon is at its farthest, that gap is about four hundred thousand kilometers.",
      3: "Now line up Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune. Side by side, they add up to about three hundred eighty thousand kilometers.",
      4: "They all fit, with room to spare. That's how empty space really is. So yes..."}
SUB = dict(EN)
SUB[1] = "Every planet in the solar system could fit|in the gap between Earth and the Moon."
SUB[2] = "When the Moon is at its farthest,|that gap is about 400,000 km."
SUB[3] = "Now line up Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune.|Side by side, they add up to about 380,000 km."
SUB[4] = "They all fit, with room to spare.|That's how empty space really is. So yes..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)

MOON_Y, EARTH_Y = 470, 1290; GAP_TOP, GAP_BOT = 520, 1215
GAP_KM = 397400; K = (GAP_BOT - GAP_TOP) / GAP_KM
PL = [('MERCURY', 4879, (160, 160, 165), [(120, 120, 125)]),
      ('VENUS', 12104, (232, 196, 128), [(214, 170, 100)]),
      ('MARS', 6779, (214, 104, 62), [(170, 80, 50)]),
      ('JUPITER', 139820, (214, 176, 130), [(180, 120, 80), (240, 220, 190), (190, 130, 90), (235, 210, 175), (170, 110, 70)]),
      ('SATURN', 116460, (228, 204, 150), [(205, 180, 120), (240, 225, 185), (200, 170, 110)]),
      ('URANUS', 50724, (150, 222, 232), [(130, 205, 220)]),
      ('NEPTUNE', 49244, (70, 112, 226), [(55, 90, 200), (90, 135, 240)])]
POS = []; y = GAP_BOT
for nm, dk, base, bands in PL:
    r = dk * K / 2; POS.append((y - r, r)); y -= 2 * r
TOP_OF_STACK = y

def ends(fr, d, a=1.0):
    icon(fr, 'moon', 540, MOON_Y, 100 * a)
    icon(fr, 'earth', 540, EARTH_Y, 150 * a)
def gapline(d, a=1.0):
    A = int(150 * a)
    for yy in range(GAP_TOP, GAP_BOT, 26): d.line([(P(540), P(yy)), (P(540), P(yy + 12))], fill=WHITE + (A,), width=P(3))
def ring(d, cx, cy, r, a, front):
    A = int(220 * a); rx, ry = r * 2.2, r * 0.45
    box = [P(cx - rx), P(cy - ry), P(cx + rx), P(cy + ry)]
    d.arc(box, 0 if front else 180, 180 if front else 360, fill=(235, 215, 160, A), width=P(max(3, r * 0.18)))
def draw_planet(fr, k, cx, cy, s, label=True, side=None):
    nm, dk, base, bands = PL[k]; r = POS[k][1] * s
    if r <= 0.3: return
    d = ImageDraw.Draw(fr, 'RGBA')
    if nm == 'SATURN': ring(d, cx, cy, r, min(1, s), False)
    if r * S >= 3: planet(fr, cx, cy, r, base, bands, rot=0.4 * k)
    else: d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=base + (255,))
    if nm == 'SATURN': ring(ImageDraw.Draw(fr, 'RGBA'), cx, cy, r, min(1, s), True)
    if label and s > 0.6:
        sd = side if side is not None else (-1 if k % 2 == 0 else 1)
        lx = cx + sd * (max(r * (2.4 if nm == 'SATURN' else 1), 14) + 24)
        txt(ImageDraw.Draw(fr, 'RGBA'), nm, lx, cy, 28 if r < 30 else 34, base, min(1, s), stroke=3, anchor='rm' if sd < 0 else 'lm')
def stack(fr, t, times, label=True):
    for k in range(len(PL)):
        u = prog(t, times[k], 0.35)
        if u <= 0: continue
        cy, r = POS[k]; yy = cy - 260 * (1 - eo(u))
        draw_planet(fr, k, 540, yy, eo(u) if r > 20 else 1.0, label)
def total_at(t, times):
    return sum(PL[k][1] * eo(prog(t, times[k], 0.35)) for k in range(len(PL)))

def s1(fr, d, t):
    title(d, ['EVERY PLANET FITS', 'BETWEEN EARTH & MOON'], t, sz=72, colors=[WHITE, YEL])
    gapline(d); ends(fr, d)
    stack(fr, t, [-10] * 7, label=False)
    pill(d, 'PLANETS TO SCALE', 190, 1300, 30, WHITE, DARK, back(prog(t, 2.2, 0.4)))
def s2(fr, d, t):
    title(d, ['THE GAP:', '~400,000 KM'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    gapline(d); ends(fr, d)
    g = eo(prog(t, ev(2, 'gap') - 0.5, 0.8)); A = int(255 * prog(t, ev(2, 'gap') - 0.5, 0.2))
    yb = GAP_BOT - (GAP_BOT - GAP_TOP) * g
    d.line([(P(820), P(GAP_BOT)), (P(820), P(yb))], fill=CYAN + (A,), width=P(8))
    for yy in (GAP_BOT, yb): d.line([(P(790), P(yy)), (P(850), P(yy))], fill=CYAN + (A,), width=P(8))
    km = 400000 * eo(prog(t, ev(2, 'four') - 0.3, 1.2))
    if km > 0:
        txt(d, f'{km:,.0f}', 820, 870 - 10, 54, WHITE, stroke=5, shadow=True)
        txt(d, 'KM', 820, 930, 44, CYAN, stroke=4)
    s = back(prog(t, ev(2, 'farthest') - 0.4, 0.4))
    pill(d, 'MOON AT ITS FARTHEST', 540, 590, 36, YEL, DARK, s)
def s3(fr, d, t):
    title(d, ['LINE UP', 'ALL 7 PLANETS'], t, t0=ST[2] + 0.02, colors=[WHITE, YEL])
    gapline(d, 0.6); ends(fr, d)
    times = [ev(3, w) - 0.25 for w in ('mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune')]
    stack(fr, t, times)
    tot = total_at(t, times)
    a = prog(t, times[0], 0.2)
    if a > 0:
        txt(d, 'TOTAL', 150, 1130, 36, GRAY, a, stroke=3)
        txt(d, f'{tot:,.0f}', 150, 1185, 50, WHITE, a, stroke=5, shadow=True)
        txt(d, 'KM', 150, 1237, 36, YEL, a, stroke=3)
    s = back(prog(t, ev(3, 'three') - 0.3, 0.4))
    pill(d, '≈ 380,000 KM', 160, 1310, 36, YEL, DARK, s)
def s4(fr, d, t):
    title(d, ['THEY ALL FIT', 'WITH ROOM TO SPARE'], t, t0=ST[3] + 0.02, colors=[GREEN, WHITE])
    ends(fr, d)
    stack(fr, t, [-10] * 7, label=False)
    sp = prog(t, ev(4, 'spare') - 0.5, 0.4); A = int(255 * sp)
    if sp > 0:
        d.rectangle([P(470), P(GAP_TOP), P(610), P(TOP_OF_STACK)], fill=GREEN + (int(120 * sp),))
        d.line([(P(620), P((GAP_TOP + TOP_OF_STACK) / 2)), (P(760), P(620))], fill=GREEN + (A,), width=P(5))
        txt(d, '~17,000 KM', 860, 640, 44, GREEN, sp, stroke=4, shadow=True)
        txt(d, 'TO SPARE', 860, 690, 36, WHITE, sp, stroke=3)
    icon(fr, 'ok', 860, 1000, 150 * back(prog(t, ev(4, 'fit') - 0.3, 0.4)))
    e = back(prog(t, ev(4, 'empty') - 0.3, 0.4))
    txt(d, 'SPACE IS', 160, 980, 38 * e, CYAN, stroke=4, shadow=True)
    txt(d, 'MOSTLY EMPTY', 160, 1030, 38 * e, CYAN, stroke=4, shadow=True)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], round(TOP_OF_STACK, 1))
    else: cli(frame, TOTAL, HERE)
