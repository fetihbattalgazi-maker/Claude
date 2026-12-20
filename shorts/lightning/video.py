"""LogicCoreLab EN short - Lightning is ~5x hotter than the Sun's surface: return stroke heats air to ~30,000 C (NOAA/NWS)
vs photosphere ~5,500 C; rapid expansion -> shock wave = thunder; ~44-45 flashes per second worldwide (NASA LIS).
FAST LOOP FORMAT, mini subscribe pill instead of end card.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('sun', '2600'), ('storm', '1f329'), ('boom', '1f4a5'), ('ear', '1f442'), ('earth', '1f30d'), ('zap', '26a1')]:
    load_icon(name, code)

EN = {1: "A single bolt of lightning is about five times hotter than the surface of the Sun.",
      2: "The Sun's surface is around five thousand five hundred degrees Celsius. Lightning heats the air to about thirty thousand.",
      3: "That super-heated air expands so fast, it explodes outward. That explosion is the thunder you hear.",
      4: "Lightning flashes about forty-five times every second around the world. And remember, every single bolt..."}
SUB = dict(EN)
SUB[1] = "A single bolt of lightning is about 5 times hotter than the surface of the Sun."
SUB[2] = "The Sun's surface is around 5,500 °C.|Lightning heats the air to about 30,000."
SUB[3] = "That super-heated air expands so fast, it explodes outward.|That explosion is the thunder you hear."
SUB[4] = "Lightning flashes about 45 times every second around the world.|And remember, every single bolt..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
BOLT = (190, 230, 255); ORANGE = (251, 146, 60)
BP = [(0.10, 0), (0.62, 0), (0.38, 0.40), (0.72, 0.40), (0.18, 1.0), (0.36, 0.52), (0.02, 0.52)]

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def bolt(d, cx, top, h, a=1.0, glow=True):
    w = h * 0.62
    pts = [(P(cx - w / 2 + x * w), P(top + y * h)) for x, y in BP]
    if glow:
        for k, al in [(40, 30), (24, 60), (12, 110)]:
            d.line(pts + [pts[0]], fill=(120, 200, 255, int(al * a)), width=P(k), joint='curve')
    d.polygon(pts, fill=BOLT + (int(255 * a),))
    d.line(pts + [pts[0]], fill=WHITE + (int(255 * a),), width=P(4), joint='curve')
def flash(d, a):
    if a > 0.01: d.rectangle([0, 0, P(1080), P(1920)], fill=(220, 235, 255, int(150 * a)))
def flicker(t, t0):
    u = t - t0
    return max(0, 1 - u / 0.25) if u >= 0 else 0
def s1(fr, d, t):
    title(d, ['LIGHTNING IS 5X', 'HOTTER THAN THE SUN'], t, sz=76, colors=[WHITE, YEL])
    icon(fr, 'storm', 380, 560, 240)
    f = 0.75 + 0.25 * math.sin(t * 23) * math.sin(t * 7)
    bolt(d, 380, 660, 520, f)
    icon(fr, 'sun', 820, 900, 260 * (1 + 0.03 * math.sin(t * 3)))
    txt(d, '>', 610, 880, 150, WHITE, stroke=6, shadow=True)
    pill(d, '5X HOTTER', 540, 1250, 56, RED, WHITE, back(prog(t, ev(1, 'five') - 0.3, 0.4)))
    flash(d, flicker(t, 0.6) + flicker(t, ev(1, 'hotter') - 0.1))
def s2(fr, d, t):
    title(d, ['SUN VS', 'LIGHTNING'], t, t0=ST[1] + 0.02, colors=[ORANGE, CYAN])
    base = 1180; Hmax = 640
    u1 = eo(prog(t, ev(2, 'surface') - 0.3, 1.0)); u2 = eo(prog(t, ev(2, 'heats') - 0.3, 1.6))
    for x, val, u, col, ic, lab in [(320, 5500, u1, ORANGE, 'sun', 'SUN SURFACE'), (760, 30000, u2, CYAN, 'zap', 'LIGHTNING')]:
        h = Hmax * val / 30000 * u
        d.rounded_rectangle([P(x - 90), P(base - Hmax - 10), P(x + 90), P(base)], radius=P(30), outline=(90, 110, 180, 255), width=P(5), fill=(15, 20, 50, 200))
        if h > 4: d.rounded_rectangle([P(x - 78), P(base - h), P(x + 78), P(base - 6)], radius=P(24), fill=col + (255,))
        icon(fr, ic, x, base + 80, 110)
        txt(d, lab, x, base - Hmax - 50, 38, col, stroke=4)
        if u > 0: txt(d, f'{int(val * u):,}°C', x, base - h - 50 if h > 60 else base - 120, 58, WHITE, stroke=5, shadow=True)
    pill(d, '5X HOTTER', 540, 1330, 50, RED, WHITE, back(prog(t, ev(2, 'thirty') + 0.6, 0.4)))
    flash(d, flicker(t, ev(2, 'thirty')))
def s3(fr, d, t):
    title(d, ['THUNDER IS AN', 'EXPLOSION'], t, t0=ST[2] + 0.02, colors=[WHITE, RED])
    cx, cy = 400, 820
    bolt(d, cx, 520, 560, 0.8 + 0.2 * math.sin(t * 20))
    e = prog(t, ev(3, 'expands') - 0.3, 2.5)
    for k in range(4):
        r = ((e * 3 + k * 0.25) % 1.0) * 420
        if e > 0 and r > 10: d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], outline=YEL + (int(220 * (1 - r / 420)),), width=P(8))
    icon(fr, 'boom', cx + 10, cy + 40, 260 * back(prog(t, ev(3, 'explodes') - 0.3, 0.4)))
    s = back(prog(t, ev(3, 'thunder') - 0.3, 0.4))
    icon(fr, 'ear', 860, 840, 200 * s)
    for k in range(3):
        a0 = int(255 * min(1, s) * (0.5 + 0.5 * math.sin(t * 10 - k)))
        rr = 70 + k * 45
        d.arc([P(860 - 100 - rr), P(840 - rr), P(860 - 100 + rr), P(840 + rr)], 140, 220, fill=WHITE + (a0,), width=P(7))
    pill(d, "THAT'S THUNDER", 540, 1250, 52, YEL, DARK, s)
    flash(d, flicker(t, ev(3, 'explodes') - 0.05))
def s4(fr, d, t):
    title(d, ['45 FLASHES', 'EVERY SECOND'], t, t0=ST[3] + 0.02, colors=[YEL, WHITE])
    icon(fr, 'earth', 540, 800, 440)
    rnd = random.Random(int(t * 12))
    for k in range(3):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(60, 200)
        bolt(d, 540 + r * math.cos(a), 800 + r * math.sin(a) - 50, 90, 1.0, glow=True)
    n = int(45 * max(0, t - ev(4, 'flashes') + 0.2))
    txt(d, f'{n:,}', 540, 1120, 90, YEL, stroke=6, shadow=True)
    txt(d, 'FLASHES SO FAR', 540, 1190, 38, WHITE, stroke=4)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
