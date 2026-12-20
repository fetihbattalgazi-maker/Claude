"""LogicCoreLab EN short - Days used to be shorter: ~23.5 h in the late Cretaceous (~70 Myr), ~19 h about 1-1.4 Gyr ago;
lunar tides brake Earth's spin, the Moon recedes ~3.8 cm/yr (laser ranging), day lengthens ~1.7-2.3 ms per century.
FAST LOOP FORMAT, mini subscribe pill instead of end card.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('earth', '1f30d'), ('dino', '1f995'), ('trex', '1f996'), ('wave', '1f30a'), ('clock', '1f570')]:
    load_icon(name, code)

EN = {1: "A day on Earth didn't always last twenty-four hours.",
      2: "When dinosaurs lived, a day was about half an hour shorter. And over a billion years ago, it lasted only around nineteen hours.",
      3: "The reason is the Moon. Its gravity pulls on our oceans and slowly brakes Earth's spin, while the Moon drifts away about four centimeters every year.",
      4: "So every century, the day gets about two thousandths of a second longer. Which means..."}
SUB = dict(EN)
SUB[1] = "A day on Earth didn't always last 24 hours."
SUB[2] = "When dinosaurs lived, a day was about half an hour shorter.|And over a billion years ago, it lasted only around 19 hours."
SUB[3] = "The reason is the Moon.|Its gravity pulls on our oceans and slowly brakes Earth's spin,|while the Moon drifts away about 4 cm every year."
SUB[4] = "So every century, the day gets about 2 thousandths of a second longer.|Which means..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
MOON = (200, 205, 215)

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def dial(d, cx, cy, r, hours, col, label, a=1.0):
    A = int(255 * a)
    d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=(15, 20, 50, A), outline=(90, 110, 180, A), width=P(6))
    d.pieslice([P(cx - r + 14), P(cy - r + 14), P(cx + r - 14), P(cy + r - 14)], -90, -90 + 360 * hours / 24, fill=col + (int(A * 0.85),))
    for k in range(24):
        ang = math.radians(k * 15 - 90); r1 = r - (26 if k % 6 == 0 else 14)
        d.line([(P(cx + r1 * math.cos(ang)), P(cy + r1 * math.sin(ang))), (P(cx + (r - 4) * math.cos(ang)), P(cy + (r - 4) * math.sin(ang)))], fill=WHITE + (A,), width=P(4))
    d.ellipse([P(cx - r * 0.48), P(cy - r * 0.48), P(cx + r * 0.48), P(cy + r * 0.48)], fill=(15, 20, 50, A))
    txt(d, label, cx, cy, r * 0.32, WHITE, a, stroke=3)
def spin_arrow(d, cx, cy, r, t, col, spd=1.0, a=1.0):
    a0 = (t * 120 * spd) % 360
    d.arc([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], a0, a0 + 250, fill=col + (int(220 * a),), width=P(9))
    e = math.radians(a0 + 250); x, y = cx + r * math.cos(e), cy + r * math.sin(e); tg = e + math.pi / 2
    pts = [(x + 28 * math.cos(tg), y + 28 * math.sin(tg)), (x + 18 * math.cos(e), y + 18 * math.sin(e)), (x - 18 * math.cos(e), y - 18 * math.sin(e))]
    d.polygon([(P(px), P(py)) for px, py in pts], fill=col + (int(220 * a),))
def s1(fr, d, t):
    title(d, ["A DAY WASN'T", 'ALWAYS 24 HOURS'], t, sz=84, colors=[WHITE, YEL])
    h = 24 - 5 * eio(prog(t, ev(1, 'always') - 0.2, 1.2))
    dial(d, 540, 820, 300, h, CYAN, f'{h:.0f}H')
    s = back(prog(t, ev(1, 'twenty') - 0.2, 0.4))
    txt(d, '1 DAY = 24 HOURS?', 540, 1210, 60, WHITE, stroke=5, shadow=True)
    if s > 0: d.line([(P(560), P(1235)), (P(560 + 290 * min(1, s)), P(1185))], fill=RED + (255,), width=P(12))
def s2(fr, d, t):
    title(d, ['DAYS WERE', 'SHORTER'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    a = back(prog(t, ev(2, 'dinosaurs') - 0.3, 0.4))
    icon(fr, 'trex', 230, 640, 190 * a); icon(fr, 'dino', 230, 820, 150 * a)
    u = eio(prog(t, ev(2, 'half') - 0.3, 0.8))
    dial(d, 600, 720, 190, 24 - 0.5 * u, GREEN, '23.5H', min(1, a))
    txt(d, '70 MILLION YEARS AGO', 540, 950, 38, GREEN, min(1, a), stroke=4)
    b = back(prog(t, ev(2, 'billion') - 0.3, 0.4))
    if b > 0:
        h = 24 - 5 * eio(prog(t, ev(2, 'nineteen') - 0.5, 0.8))
        dial(d, 600, 1140, 150 * min(b, 1.2), h, RED, f'{h:.0f}H')
        icon(fr, 'earth', 230, 1140, 150 * b)
    pill(d, '1 BILLION+ YEARS AGO', 540, 1325, 42, RED, WHITE, back(prog(t, ev(2, 'billion') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['THE MOON IS', 'BRAKING EARTH'], t, t0=ST[2] + 0.02, colors=[WHITE, YEL])
    ex, ey = 360, 820
    bul = eo(prog(t, ev(3, 'oceans') - 0.3, 0.8))
    d.ellipse([P(ex - 150 - 60 * bul), P(ey - 150), P(ex + 150 + 60 * bul), P(ey + 150)], fill=(60, 140, 255, int(150 * bul)))
    icon(fr, 'earth', ex, ey, 300)
    sp = 1.0 - 0.7 * eio(prog(t, ev(3, 'brakes') - 0.3, 2.5))
    spin_arrow(d, ex, ey, 200, t, CYAN, sp, prog(t, ST[2] + 0.1, 0.4))
    dr = eio(prog(t, ev(3, 'drifts') - 0.3, 2.0))
    mx = 780 + 140 * dr; my = 820
    d.ellipse([P(mx - 60), P(my - 60), P(mx + 60), P(my + 60)], fill=MOON + (255,))
    for (ox, oy, rr) in [(-20, -15, 14), (18, 20, 10), (22, -24, 8)]:
        d.ellipse([P(mx + ox - rr), P(my + oy - rr), P(mx + ox + rr), P(my + oy + rr)], fill=(160, 165, 178, 255))
    txt(d, 'MOON', mx, my + 95, 38, MOON, stroke=4)
    g = prog(t, ev(3, 'gravity') - 0.3, 0.4)
    for k in range(5):
        xx = ex + 210 + k * ((mx - 70 - ex - 210) / 5)
        d.line([(P(xx), P(my)), (P(xx + 30), P(my))], fill=YEL + (int(220 * g),), width=P(6))
    s = back(prog(t, ev(3, 'brakes') - 0.3, 0.4))
    pill(d, "EARTH'S SPIN SLOWS", 360, 1080, 40, CYAN, DARK, s)
    if dr > 0:
        d.line([(P(780), P(940)), (P(mx), P(940))], fill=GREEN + (255,), width=P(6))
        d.polygon([(P(mx), P(925)), (P(mx + 24), P(940)), (P(mx), P(955))], fill=GREEN + (255,))
    pill(d, '+3.8 CM EVERY YEAR', 540, 1260, 46, GREEN, DARK, back(prog(t, ev(3, 'four') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['DAYS KEEP', 'GETTING LONGER'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    icon(fr, 'clock', 540, 640, 260 * back(prog(t, ST[3] + 0.05, 0.4)))
    u = eio(prog(t, ev(4, 'two') - 0.4, 1.0))
    txt(d, f'24:00:00.{int(2 * u):03d}', 540, 900, 92, WHITE, stroke=6, shadow=True)
    pill(d, '+0.002 SECONDS', 540, 1030, 46, YEL, DARK, back(prog(t, ev(4, 'thousandths') - 0.3, 0.4)))
    pill(d, 'EVERY 100 YEARS', 540, 1130, 40, CYAN, DARK, back(prog(t, ev(4, 'century') - 0.3, 0.4)))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
