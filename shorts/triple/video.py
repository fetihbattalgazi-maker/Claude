"""LogicCoreLab EN short - Water's triple point: 0.01 C and 611.657 Pa (~0.6% of 1 atm, 101,325 Pa), where ice, liquid water
and vapor coexist in equilibrium. In a vacuum chamber, water boils at room temperature, evaporative cooling then freezes the
surface while it still bubbles. FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('ice', '1f9ca'), ('drop', '1f4a7'), ('steam', '2668'), ('thermo', '1f321')]:
    load_icon(name, code)

EN = {1: "Water can boil and freeze at the same time.",
      2: "At one special temperature and pressure, called the triple point, ice, liquid water, and vapor can all exist together.",
      3: "It happens just above zero degrees Celsius, at less than one percent of normal air pressure.",
      4: "Pump the air out of a chamber, and the water bubbles like it's boiling, while ice forms on top of it."}
SUB = dict(EN)
SUB[2] = "At one special temperature and pressure, called the triple point,|ice, liquid water, and vapor can all exist together."
SUB[3] = "It happens just above 0 °C,|at less than 1% of normal air pressure."
SUB[4] = "Pump the air out of a chamber, and the water bubbles like it's boiling,|while ice forms on top of it."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
WATER = (60, 150, 240); ICE = (210, 240, 255); STEAM = (220, 220, 235)

def beaker(d, cx, top, w, h, t, ice=1.0, boil=1.0):
    x0, x1, bot = cx - w / 2, cx + w / 2, top + h; lvl = top + h * 0.25
    d.rectangle([P(x0), P(lvl), P(x1), P(bot)], fill=WATER + (200,))
    rng = random.Random(1)
    for k in range(int(28 * boil)):   # bubbles rising, looping
        bx = rng.uniform(x0 + 20, x1 - 20); sp = rng.uniform(120, 260); ph = rng.uniform(0, 1); r = rng.uniform(6, 16)
        y = bot - 10 - ((t * sp + ph * h) % (bot - lvl - 20))
        d.ellipse([P(bx - r), P(y - r), P(bx + r), P(y + r)], outline=(230, 245, 255, 230), width=P(3))
    if ice > 0:
        th = 40 * ice
        d.rectangle([P(x0), P(lvl - th * 0.3), P(x1), P(lvl + th * 0.7)], fill=ICE + (235,))
        for k in range(7):
            xx = x0 + 30 + k * (w - 60) / 6
            d.line([(P(xx - 15), P(lvl - th * 0.2)), (P(xx + 12), P(lvl + th * 0.6))], fill=(255, 255, 255, int(200 * ice)), width=P(3))
    if boil > 0:
        for k in range(4):
            sx = x0 + w * (0.2 + 0.2 * k); u = ((t * 0.6 + k * 0.25) % 1.0)
            sy = lvl - 40 - u * 200
            d.ellipse([P(sx - 30 - 30 * u), P(sy - 20 - 15 * u), P(sx + 30 + 30 * u), P(sy + 20 + 15 * u)], fill=STEAM + (int(120 * (1 - u) * boil),))
    d.line([(P(x0), P(top)), (P(x0), P(bot)), (P(x1), P(bot)), (P(x1), P(top))], fill=(230, 240, 255, 255), width=P(8))
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    title(d, ['BOILING AND FREEZING', 'AT THE SAME TIME'], t, sz=74, colors=[CYAN, WHITE])
    beaker(d, 540, 600, 520, 560, t, ice=1.0, boil=1.0)
def s2(fr, d, t):
    title(d, ['THE TRIPLE', 'POINT'], t, t0=ST[1] + 0.02, colors=[WHITE, YEL])
    ox, oy, W_, H_ = 170, 1180, 780, 620
    d.line([(P(ox), P(oy - H_)), (P(ox), P(oy)), (P(ox + W_), P(oy))], fill=WHITE + (255,), width=P(6))
    txt(d, 'PRESSURE', ox - 30, oy - H_ - 30, 34, GRAY, anchor='lm'); txt(d, 'TEMPERATURE →', ox + W_, oy + 45, 34, GRAY, anchor='rm')
    tp = (ox + 300, oy - 230)
    u = eo(prog(t, ST[1] + 0.2, 1.2))
    curves = [[(ox + 40, oy - 10), (ox + 170, oy - 120), tp], [tp, (ox + 330, oy - 420), (ox + 350, oy - H_ + 20)], [tp, (ox + 520, oy - 360), (ox + W_ - 20, oy - H_ + 60)]]
    for c in curves:
        n = max(2, int(30 * u)); pts = []
        for i in range(n):
            s_ = i / 29; a, b, cc = c
            x = (1 - s_) ** 2 * a[0] + 2 * (1 - s_) * s_ * b[0] + s_ * s_ * cc[0]; y = (1 - s_) ** 2 * a[1] + 2 * (1 - s_) * s_ * b[1] + s_ * s_ * cc[1]
            pts.append((P(x), P(y)))
        d.line(pts, fill=(200, 210, 240, 255), width=P(6))
    for lab, x, y, col, w in [('ICE', ox + 150, oy - 420, ICE, 'ice'), ('WATER', ox + 470, oy - 500, WATER, 'liquid'), ('VAPOR', ox + 520, oy - 120, STEAM, 'vapor')]:
        s = back(prog(t, ev(2, w) - 0.3, 0.4)); txt(d, lab, x, y, 54 * s, col, stroke=5, shadow=True)
    g = prog(t, ev(2, 'triple') - 0.2, 0.4)
    if g > 0:
        for k, a in [(3, 50), (2, 110), (1, 255)]:
            r = 18 * k * (1 + 0.15 * math.sin(t * 6)); d.ellipse([P(tp[0] - r), P(tp[1] - r), P(tp[0] + r), P(tp[1] + r)], fill=YEL + (int(a * g),))
def s3(fr, d, t):
    title(d, ['0.01 °C', '0.6% AIR PRESSURE'], t, t0=ST[2] + 0.02, colors=[CYAN, YEL])
    icon(fr, 'thermo', 260, 760, 300)
    txt(d, '0.01 °C', 260, 980, 64, CYAN, stroke=5, shadow=True, alpha=prog(t, ev(3, 'zero') - 0.3, 0.3))
    cx, cy, R = 720, 800, 210   # pressure gauge, needle falls from 100% to 0.6%
    d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], fill=(15, 20, 50, 255), outline=WHITE + (255,), width=P(8))
    for k in range(11):
        a = math.radians(225 - 27 * k); d.line([(P(cx + (R - 30) * math.cos(a)), P(cy - (R - 30) * math.sin(a))), (P(cx + (R - 8) * math.cos(a)), P(cy - (R - 8) * math.sin(a)))], fill=WHITE + (255,), width=P(5))
    u = eio(prog(t, ev(3, 'less') - 0.3, 1.4)); val = 100 - (100 - 0.6) * u
    a = math.radians(225 - 270 * val / 100)
    d.line([(P(cx), P(cy)), (P(cx + (R - 45) * math.cos(a)), P(cy - (R - 45) * math.sin(a)))], fill=RED + (255,), width=P(9))
    d.ellipse([P(cx - 16), P(cy - 16), P(cx + 16), P(cy + 16)], fill=RED + (255,))
    txt(d, f'{val:.1f}%' if val < 10 else f'{val:.0f}%', cx, cy + 290, 70, YEL, stroke=5, shadow=True)
    txt(d, 'OF NORMAL AIR PRESSURE', cx, cy + 360, 32, WHITE, stroke=3)
def s4(fr, d, t):
    title(d, ['PUMP OUT', 'THE AIR'], t, t0=ST[3] + 0.02, colors=[WHITE, CYAN])
    jx, jtop, jw, jh = 540, 520, 640, 700
    d.rounded_rectangle([P(jx - jw / 2), P(jtop), P(jx + jw / 2), P(jtop + jh)], radius=P(200), fill=(180, 210, 255, 35), outline=(200, 225, 255, 200), width=P(6))
    d.rectangle([P(jx - jw / 2 - 40), P(jtop + jh - 10), P(jx + jw / 2 + 40), P(jtop + jh + 30)], fill=(120, 130, 160, 255))
    d.line([(P(jx + jw / 2 + 20), P(jtop + jh + 10)), (P(1050), P(jtop + jh + 10))], fill=(120, 130, 160, 255), width=P(24))
    for k in range(3):
        u = (t * 1.2 + k / 3) % 1.0; x = jx + jw / 2 + 60 + u * 200
        txt(d, '→', x, jtop + jh - 40, 60, CYAN, alpha=1 - u)
    b = prog(t, ev(4, 'bubbles') - 0.5, 0.6); i_ = eo(prog(t, ev(4, 'ice') - 0.4, 1.0))
    beaker(d, jx, jtop + 230, 380, 440, t, ice=i_, boil=b)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
