"""LogicCoreLab EN short - Mantis shrimp punch: ~10,000 g acceleration, ~23 m/s, cavitation bubble (Patek & Caldwell 2004/2005).
4K vertical, logo watermark + subscribe-bar end card. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('shrimp', '1f990'), ('crab', '1f980'), ('boom', '1f4a5'), ('fire', '1f525'), ('hand', '270b'), ('zap', '26a1')]:
    load_icon(name, code)
import engine as _E
from PIL import ImageOps
_E._raw['shrimp'] = ImageOps.mirror(_E._raw['shrimp'])

EN = {1: "This tiny shrimp punches so fast, the water around its fist boils.",
      2: "The mantis shrimp swings its club with the acceleration of a twenty-two caliber bullet.",
      3: "It hits about fifty miles per hour in less than three milliseconds.",
      4: "That's so fast the water can't keep up, so a bubble of vapor forms, then collapses.",
      5: "For a split second, that bubble reaches thousands of degrees, and even flashes with light.",
      6: "So every punch hits twice: once from the club, and once from the bubble. That's how it smashes crab shells, and it has even cracked aquarium glass.",
      7: "The hardest punch in nature, from an animal smaller than your hand. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "The mantis shrimp swings its club|with the acceleration of a .22 caliber bullet."
SUB[3] = "It hits about 50 miles per hour (80 km/h)|in less than 3 milliseconds."
SUB[6] = "So every punch hits twice: once from the club, and once from the bubble.|That's how it smashes crab shells, and it has even cracked aquarium glass."
SUB[7] = "The hardest punch in nature, from an animal smaller than your hand.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
SH = (255, 120, 90); CLUB = (255, 170, 60); WAT = (96, 200, 255)
_r = random.Random(4)
BUB = [(_r.uniform(60, 1020), _r.uniform(0, 1920), _r.uniform(5, 16), _r.uniform(0.5, 1.4)) for _ in range(40)]
CRACK = [[(0, 0)] + [(math.cos(a) * r, math.sin(a) * r) for r in (60, 130, 210)] for a in [_r.uniform(0, 6.28) for _ in range(9)]]

def water(d, t, a=1.0):
    for x, y0, r, sp in BUB:
        y = (y0 - t * sp * 90) % 1920; d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=WAT + (int(70 * a),), width=P(3))
def punch_cycle(t, period=1.1, t0=0.0):
    """0..1 punch extension (fast out, slow back) and phase since impact."""
    ph = ((t - t0) % period) / period
    ext = eo(ph / 0.08) if ph < 0.08 else 1 - eio((ph - 0.08) / 0.6) if ph < 0.68 else 0.0
    return ext, ph
def club(d, x0, y0, ext, s=1.0, a=1.0):
    """Shrimp's raptorial appendage: folded arm that snaps out to the right."""
    A = int(255 * a); L = 210 * s; ang = math.radians(-70 + 70 * ext)
    ex, ey = x0 + L * 0.55 * math.cos(ang - 0.6), y0 + L * 0.55 * math.sin(ang - 0.6)
    hx, hy = ex + L * math.cos(ang), ey + L * math.sin(ang)
    d.line([(P(x0), P(y0)), (P(ex), P(ey)), (P(hx), P(hy))], fill=SH + (A,), width=P(30 * s), joint='curve')
    r = 38 * s; d.ellipse([P(hx - r), P(hy - r), P(hx + r), P(hy + r)], fill=CLUB + (A,), outline=WHITE + (A,), width=P(4))
    return hx, hy
def flash(d, cx, cy, u, col=(255, 255, 255), rmax=180):
    if not 0 < u < 1: return
    for k in range(4, 0, -1):
        r = rmax * (0.3 + 0.7 * u) * k / 4; d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=col + (int(90 * (1 - u) / k),))
def s1(fr, d, t):
    title(d, ['THE PUNCH THAT', 'BOILS WATER'], t, colors=[WHITE, WAT])
    water(d, t)
    ext, ph = punch_cycle(t, 1.2, 0.3)
    icon(fr, 'shrimp', 260, 830, 300)
    hx, hy = club(d, 360, 790, ext)
    icon(fr, 'crab', 830 + 25 * (1 - ext) * (ph < 0.3), 800, 230)
    flash(d, 760, 790, ph / 0.25 if ph < 0.25 and t > 0.3 else 0, rmax=220)
    if t > 0.3 and ph < 0.2: icon(fr, 'boom', 750, 760, 200 * (1 - ph / 0.2))
    pill(d, 'MANTIS SHRIMP', 540, 1120, 52, SH, DARK, back(prog(t, 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['FAST AS', 'A BULLET'], t, t0=ST[1] + 0.05, colors=[WHITE, YEL])
    water(d, t, 0.6)
    u = (t - ST[1]) % 1.4 / 1.4
    for k, (y, lab) in enumerate([(620, '.22 BULLET'), (900, 'SHRIMP CLUB')]):
        a = prog(t, ST[1] + 0.2 + k * 0.3, 0.3)
        if a <= 0: continue
        x = 150 + 900 * eo(min(1, u / 0.3))
        for j in range(6): d.line([(P(x - 60 - j * 40), P(y)), (P(x - 100 - j * 40), P(y))], fill=WHITE + (int(120 * a * (1 - j / 6)),), width=P(6))
        if k == 0:
            d.rounded_rectangle([P(x - 70), P(y - 22), P(x + 30), P(y + 22)], radius=P(6), fill=(210, 150, 60, int(255 * a)))
            d.pieslice([P(x - 10), P(y - 22), P(x + 70), P(y + 22)], -90, 90, fill=(190, 120, 50, int(255 * a)))
        else:
            d.ellipse([P(x - 40), P(y - 40), P(x + 40), P(y + 40)], fill=CLUB + (int(255 * a),), outline=WHITE + (int(255 * a),), width=P(4))
        txt(d, lab, 540, y - 90, 44, WHITE, a, stroke=3)
    pill(d, '≈ 10,000 g ACCELERATION', 540, 1150, 46, YEL, DARK, back(prog(t, ev(2, 'acceleration') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['50 MPH', 'IN 3 MS'], t, t0=ST[2] + 0.05, colors=[YEL, WHITE])
    cx, cy, r = 540, 860, 300
    a = prog(t, ST[2] + 0.1, 0.3); A = int(255 * a)
    d.arc([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], 150, 390, fill=(255, 255, 255, int(60 * a)), width=P(30))
    v0 = eo(prog(t, ev(3, 'fifty') - 0.3, 0.5)); v = v0 * (1 + 0.02 * math.sin(t * 30) * (v0 > 0.99))
    d.arc([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], 150, 150 + 240 * v * 0.71, fill=YEL + (A,), width=P(30))
    ang = math.radians(150 + 240 * v * 0.71)
    d.line([(P(cx), P(cy)), (P(cx + (r - 40) * math.cos(ang)), P(cy + (r - 40) * math.sin(ang)))], fill=RED + (A,), width=P(12))
    d.ellipse([P(cx - 26), P(cy - 26), P(cx + 26), P(cy + 26)], fill=WHITE + (A,))
    txt(d, f'{round(50 * v0)} MPH', cx, cy + 130, 80, YEL, a, stroke=5, shadow=True)
    txt(d, f'{round(80 * v0)} KM/H', cx, cy + 210, 44, WHITE, a, stroke=3)
    pill(d, '< 3 MILLISECONDS', 540, 1260, 48, RED, WHITE, back(prog(t, ev(3, 'milliseconds') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['WATER CAN\'T', 'KEEP UP'], t, t0=ST[3] + 0.05, colors=[WHITE, WAT])
    water(d, t)
    icon(fr, 'shrimp', 200, 830, 230)
    tf = ev(4, 'forms') - 0.3; tc = ev(4, 'collapses') - 0.2
    ext = eo(prog(t, tf - 0.6, 0.15))
    hx, hy = club(d, 300, 800, ext, 1.1)
    g = prog(t, tf, 0.6); c = prog(t, tc, 0.35)
    r = 150 * eo(g) * (1 - eio(c))
    if r > 2:
        d.ellipse([P(hx + 60 - r), P(hy - r), P(hx + 60 + r), P(hy + r)], fill=(200, 240, 255, 60), outline=(220, 245, 255, 230), width=P(6))
        d.ellipse([P(hx + 60 - r * 0.5), P(hy - r * 0.7), P(hx + 60 - r * 0.2), P(hy - r * 0.4)], fill=(255, 255, 255, 140))
    flash(d, hx + 60, hy, prog(t, tc + 0.3, 0.5), rmax=260)
    pill(d, 'VAPOR BUBBLE', 700, 1080, 44, WAT, DARK, back(g))
    pill(d, 'POP!', 700, 1180, 54, RED, WHITE, back(c))
def s5(fr, d, t):
    title(d, ['THOUSANDS', 'OF DEGREES'], t, t0=ST[4] + 0.05, colors=[YEL, RED])
    u = prog(t, ev(5, 'thousands') - 0.4, 1.0)
    bx, by0, by1 = 330, 1150, 520
    d.rounded_rectangle([P(bx - 45), P(by1), P(bx + 45), P(by0)], radius=P(45), fill=(255, 255, 255, 50))
    top = by0 - (by0 - by1) * eo(u)
    d.rounded_rectangle([P(bx - 45), P(top), P(bx + 45), P(by0)], radius=P(45), fill=RED + (255,))
    d.ellipse([P(bx - 80), P(by0 - 70), P(bx + 80), P(by0 + 90)], fill=RED + (255,))
    txt(d, f'{int(4000 * eo(u)):,} °C+', 700, 700, 84, YEL, prog(t, ev(5, 'thousands') - 0.4, 0.2), stroke=5, shadow=True)
    lt = ev(5, 'light') - 0.2
    if t > lt:
        p = ((t - lt) % 0.7) / 0.7; flash(d, 700, 940, p, (255, 255, 220), 230)
        for k in range(8):
            a = k * 0.785 + t; d.line([(P(700 + 60 * math.cos(a)), P(940 + 60 * math.sin(a))), (P(700 + (130 + 40 * p) * math.cos(a)), P(940 + (130 + 40 * p) * math.sin(a)))], fill=(255, 250, 200, int(220 * (1 - p))), width=P(6))
    pill(d, '+ A FLASH OF LIGHT', 700, 1130, 42, (255, 250, 200), DARK, back(prog(t, lt, 0.4)))
def s6(fr, d, t):
    title(d, ['EVERY PUNCH', 'HITS TWICE'], t, t0=ST[5] + 0.05, colors=[WHITE, YEL])
    t1, t2 = ev(6, 'club') - 0.2, ev(6, 'bubble') - 0.2
    icon(fr, 'crab', 540, 700, 280 * (1 - 0.08 * math.sin(math.pi * prog(t, t1, 0.25)) - 0.08 * math.sin(math.pi * prog(t, t2, 0.25))))
    flash(d, 540, 700, prog(t, t1, 0.4), CLUB, 220); flash(d, 540, 700, prog(t, t2, 0.4), WAT, 260)
    pill(d, 'HIT 1: CLUB', 300, 980, 40, CLUB, DARK, back(prog(t, t1, 0.4)))
    pill(d, 'HIT 2: BUBBLE', 780, 980, 40, WAT, DARK, back(prog(t, t2, 0.4)))
    g = prog(t, ev(6, 'glass') - 0.3, 0.5)
    if g > 0:
        d.rounded_rectangle([P(140), P(1090), P(940), P(1300)], radius=P(10), fill=(180, 230, 255, int(40 * g)), outline=(200, 240, 255, int(200 * g)), width=P(5))
        for line in CRACK:
            pts = [(P(540 + x * 1.6 * eo(g)), P(1195 + y * 0.45 * eo(g))) for x, y in line]
            d.line(pts, fill=(255, 255, 255, int(230 * g)), width=P(4))
        txt(d, 'AQUARIUM GLASS', 540, 1195, 44, WHITE, g, stroke=4)
def s7(fr, d, t):
    water(d, t, 0.6)
    icon(fr, 'hand', 400, 760, 380 * back(prog(t, ST[6] + 0.05, 0.4)), alpha=0.9)
    icon(fr, 'shrimp', 680, 840, 200 * back(prog(t, ev(7, 'smaller') - 0.4, 0.4)))
    s = back(prog(t, T[7] + 0.2, 0.4)); txt(d, "NATURE'S", 540, 1090, 80 * s, WHITE, stroke=6, shadow=True)
    txt(d, 'HARDEST PUNCH', 540, 1180, 80 * s, SH, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
