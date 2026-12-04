"""LogicCoreLab EN short - HD 189733 b: blue hot Jupiter (Hubble 2013), silicate clouds, ~8,700 km/h winds -> 'sideways glass rain'.
Hook = 'a planet where it rains glass sideways'. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('earth', '1f30d'), ('tele', '1f52d'), ('therm', '1f321'), ('wind', '1f32c'), ('q', '2753'), ('skull', '1f480')]:
    load_icon(name, code)

EN = {1: "There's a planet where it rains glass, and the rain falls sideways.",
      2: "It's called HD 189733 b, about sixty-four light-years from Earth.",
      3: "From far away, it looks like a beautiful deep-blue marble, a lot like Earth.",
      4: "But it's a gas giant, slightly bigger than Jupiter, and so close to its star that it's over a thousand degrees Celsius.",
      5: "Its blue color likely comes from clouds full of tiny silicate particles. Basically, glass.",
      6: "And winds of about eight thousand kilometers per hour could whip that glass sideways.",
      7: "The prettiest planet we know might have the worst weather. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "It's called HD 189733 b,|about 64 light-years from Earth."
SUB[4] = "But it's a gas giant, slightly bigger than Jupiter, and so close|to its star that it's over 1,000°C."
SUB[5] = "Its blue color likely comes from clouds full of tiny|silicate particles. Basically, glass."
SUB[6] = "And winds of about 8,000 km/h|could whip that glass sideways."
SUB[7] = "The prettiest planet we know might have the worst weather.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
BLUE = (37, 99, 235); BL2 = [(29, 78, 216), (59, 130, 246), (30, 64, 175), (96, 165, 250), (37, 99, 235)]
GLASS = (186, 230, 253); STAR = (255, 170, 60)
JUP = (201, 160, 110); JB = [(170, 120, 80), (230, 200, 160), (150, 100, 70), (220, 180, 130), (180, 140, 100)]
_r = random.Random(189)
SHARDS = [(_r.uniform(0, 1), _r.uniform(380, 1400), _r.uniform(18, 46), _r.uniform(0.6, 1.4)) for _ in range(55)]
STARS = [(_r.uniform(0, 1080), _r.uniform(300, 1500), _r.uniform(1.5, 4)) for _ in range(90)]

def sky(d, t, a=1.0):
    for x, y, r in STARS:
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(255, 255, 255, int(a * 150 * (0.5 + 0.5 * math.sin(t * 2 + x)))))
def hdb(fr, cx, cy, r, t, a=1.0, glow=0.8): planet(fr, cx, cy, r, BLUE, BL2, rot=t * 1.4, alpha=a, glow=(96, 165, 250), glow_a=glow)
def rain(d, t, a=1.0, speed=1.0, angle=0.12, n=55):
    for ph, y, ln, sp in SHARDS[:n]:
        x = ((ph + t * 0.9 * sp * speed) % 1.2) * 1300 - 120; yy = y + x * angle
        dx = ln * speed * 1.6; dy = dx * angle
        d.line([(P(x - dx), P(yy - dy)), (P(x), P(yy))], fill=GLASS + (int(220 * a),), width=P(5))
        d.polygon([(P(x), P(yy - 6)), (P(x + 12), P(yy)), (P(x), P(yy + 6))], fill=(255, 255, 255, int(255 * a)))
def s1(fr, d, t):
    title(d, ['IT RAINS GLASS', 'SIDEWAYS HERE'], t, colors=[GLASS, WHITE])
    sky(d, t); hdb(fr, 540, 820, 300, t)
    rain(d, t, prog(t, 0.2, 0.5), 1.0, 0.08, 40)
    icon(fr, 'q', 830, 560, 120 * back(prog(t, ev(1, 'sideways') - 0.3, 0.4)) * (1 + 0.08 * math.sin(t * 7)))
    pill(d, 'WHERE IS THIS?', 540, 1250, 52, YEL, DARK, back(prog(t, ev(1, 'sideways') - 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['HD 189733 b'], t, t0=ST[1] + 0.05, colors=[CYAN])
    sky(d, t)
    icon(fr, 'earth', 180, 1000, 130 * back(prog(t, ST[1] + 0.1, 0.4)))
    p = eo(prog(t, ev(2, 'sixty') - 0.4, 1.4))
    hdb(fr, 880, 700, 120 * back(prog(t, ev(2, 'hd') - 0.2, 0.45)), t, glow=0.6)
    for k in range(24):
        f = k / 24
        if f > p: break
        x = 180 + (880 - 180) * f; y = 1000 + (700 - 1000) * f
        d.ellipse([P(x - 5), P(y - 5), P(x + 5), P(y + 5)], fill=WHITE + (200,))
    n = int(64 * p); txt(d, f'{n} LIGHT-YEARS', 540, 1180, 66, YEL, prog(t, ev(2, 'sixty') - 0.4, 0.2), stroke=5, shadow=True)
def s3(fr, d, t):
    title(d, ['A DEEP-BLUE', 'MARBLE'], t, t0=ST[2] + 0.05, colors=[WHITE, (96, 165, 250)])
    sky(d, t)
    icon(fr, 'tele', 220, 1080, 160 * back(prog(t, ST[2] + 0.1, 0.4)))
    hdb(fr, 540, 760, 260 * back(prog(t, ST[2] + 0.15, 0.5)), t)
    s = back(prog(t, ev(3, 'earth') - 0.3, 0.4)); icon(fr, 'earth', 860, 1060, 150 * s)
    txt(d, '≈', 720, 1060, 80 * s, WHITE, stroke=4)
    pill(d, 'SEEN BY HUBBLE (2013)', 540, 1260, 42, WHITE, DARK, back(prog(t, ev(3, 'marble') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['BUT...', 'OVER 1,000°C'], t, t0=ST[3] + 0.05, colors=[WHITE, RED])
    sky(d, t, 0.6)
    s = prog(t, ev(4, 'jupiter') - 0.4, 0.4)
    hdb(fr, 380 if s > 0 else 540, 760, 200, t, glow=0.5)
    if s > 0:
        planet(fr, 740, 760, 177 * back(s), JUP, JB, rot=t * 0.5)
        txt(d, 'HD 189733 b', 380, 1000, 38, CYAN, s, stroke=3); txt(d, 'JUPITER', 740, 1000, 38, JUP, s, stroke=3)
    h = prog(t, ev(4, 'star') - 0.4, 0.5)
    if h > 0:
        for k in range(6, 0, -1):
            r = 200 * k / 6 * eo(h); d.ellipse([P(-60 - r), P(1180 - r), P(-60 + r), P(1180 + r)], fill=STAR + (int(40 * h),))
        icon(fr, 'therm', 900, 1150, 150 * back(prog(t, ev(4, 'thousand') - 0.3, 0.4)))
        txt(d, '1,000°C+', 650, 1150, 80 * back(prog(t, ev(4, 'thousand') - 0.3, 0.4)), RED, stroke=6, shadow=True)
def s5(fr, d, t):
    title(d, ['CLOUDS MADE', 'OF GLASS'], t, t0=ST[4] + 0.05, colors=[WHITE, GLASS])
    sky(d, t, 0.6)
    hdb(fr, 540, 760, 260, t)
    z = prog(t, ev(5, 'silicate') - 0.4, 0.6)
    if z > 0:
        A = int(255 * z)
        d.ellipse([P(640), P(580), P(940), P(880)], fill=(10, 20, 50, int(230 * z)), outline=WHITE + (A,), width=P(6))
        d.line([(P(600), P(700)), (P(660), P(700))], fill=WHITE + (A,), width=P(5))
        for k in range(14):
            a = k * 2.3 + t * 0.6; r = 30 + 90 * ((k * 37) % 10) / 10
            x = 790 + r * math.cos(a); y = 730 + r * math.sin(a)
            d.polygon([(P(x), P(y - 14)), (P(x + 10), P(y)), (P(x), P(y + 14)), (P(x - 10), P(y))], fill=GLASS + (A,), outline=WHITE + (A,))
    pill(d, 'SILICATE PARTICLES', 540, 1100, 46, GLASS, DARK, back(prog(t, ev(5, 'silicate') - 0.3, 0.4)))
    s = back(prog(t, ev(5, 'glass') - 0.3, 0.45)); txt(d, '= GLASS', 540, 1220, 84 * s, GLASS, stroke=6, shadow=True)
def s6(fr, d, t):
    title(d, ['8,000 KM/H', 'WINDS'], t, t0=ST[5] + 0.05, colors=[YEL, WHITE])
    w = prog(t, ev(6, 'winds') - 0.3, 0.6)
    rain(d, t, 0.4 + 0.6 * w, 1 + 2.5 * w, 0.03)
    icon(fr, 'wind', 200, 760, 180 * back(prog(t, ST[5] + 0.1, 0.4)))
    n = int(8000 * eo(prog(t, ev(6, 'eight') - 0.3, 1.2)))
    txt(d, f'{n:,} km/h', 600, 760, 96, YEL, prog(t, ev(6, 'eight') - 0.3, 0.2), stroke=7, shadow=True)
    pill(d, '~6× SPEED OF SOUND ON EARTH', 540, 900, 42, WHITE, DARK, back(prog(t, ev(6, 'kilometers') - 0.2, 0.4)))
    pill(d, 'GLASS BLOWN SIDEWAYS', 540, 1200, 48, GLASS, DARK, back(prog(t, ev(6, 'sideways') - 0.3, 0.4)))
def s7(fr, d, t):
    sky(d, t); hdb(fr, 540, 760, 280 * back(prog(t, ST[6] + 0.05, 0.45)), t)
    rain(d, t, prog(t, ev(7, 'worst') - 0.3, 0.4), 2.5, 0.05)
    txt(d, 'PRETTIEST PLANET,', 540, 1120, 72 * back(prog(t, ev(7, 'prettiest') - 0.3, 0.4)), (96, 165, 250), stroke=6, shadow=True)
    txt(d, 'WORST WEATHER', 540, 1210, 72 * back(prog(t, ev(7, 'worst') - 0.3, 0.4)), RED, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
