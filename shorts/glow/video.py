"""LogicCoreLab EN short - Humans glow: ultra-weak visible photon emission from the body, ~1000x below what the eye can see,
imaged with cooled CCD cameras in total darkness; brightest ~4 PM, dimmest ~10 AM; linked to metabolic free-radical
reactions (Kobayashi, Kikuchi & Okamura, PLoS ONE 2009). FAST LOOP FORMAT: ~23 s, no end card.
python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('cam', '1f4f8'), ('eye', '1f441'), ('clock', '1f553'), ('spark', '2728'), ('sun', '1f31e'), ('moon', '1f311')]:
    load_icon(name, code)

EN = {1: "Right now, your body is glowing. You just can't see it.",
      2: "In 2009, Japanese scientists filmed people in total darkness with ultra-sensitive cameras, and their faces gave off visible light.",
      3: "It comes from chemical reactions in your cells, and it's about a thousand times too weak for your eyes.",
      4: "And it rises and falls through the day, brightest in the late afternoon. So right now..."}
SUB = dict(EN)
SUB[1] = "Right now, your body is glowing.|You just can't see it."
SUB[2] = "In 2009, Japanese scientists filmed people in total darkness|with ultra-sensitive cameras, and their faces gave off visible light."
SUB[3] = "It comes from chemical reactions in your cells,|and it's about 1,000 times too weak for your eyes."
SUB[4] = "And it rises and falls through the day,|brightest in the late afternoon. So right now..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
GLOW = (120, 255, 200); NIGHT = (4, 6, 18)

def dark(d, a):
    d.rectangle([0, 0, W, H], fill=NIGHT + (int(190 * a),))
def aura(d, cx, cy, rx, ry, t, a=1.0, col=GLOW):
    for k in range(10, 0, -1):
        e = k * 14 * (1 + 0.08 * math.sin(t * 3 + k)); al = int(a * (40 - k * 3.4))
        if al > 0: d.ellipse([P(cx - rx - e), P(cy - ry - e), P(cx + rx + e), P(cy + ry + e)], fill=col + (al,))
def glow_person(d, cx, cy, sz, t, a=1.0):
    aura(d, cx, cy - sz * 0.15, sz * 0.38, sz * 0.62, t, a)
    person(d, cx, cy, sz, (30, 60, 70), outline=None)
    person(d, cx, cy, sz * 0.96, (110, 240, 190), alpha=0.55 + 0.25 * math.sin(t * 3))
def face(d, cx, cy, t, a=1.0, glow=1.0):
    """front view head as a photon-count map: brighter cheeks, forehead, neck"""
    A = int(255 * a)
    d.ellipse([P(cx - 170), P(cy - 220), P(cx + 170), P(cy + 210)], fill=(20, 24, 50, A), outline=(80, 90, 140, A), width=P(4))
    d.rectangle([P(cx - 70), P(cy + 190), P(cx + 70), P(cy + 300)], fill=(20, 24, 50, A))
    for (dx, dy, r, w) in [(0, -150, 95, 0.8), (-95, 30, 70, 1.0), (95, 30, 70, 1.0), (0, 250, 60, 0.9), (0, 110, 50, 0.6)]:
        for k in range(6, 0, -1):
            rr = r * k / 6; al = int(glow * a * w * 60 * (1 + 0.15 * math.sin(t * 4 + dx)))
            col = (255, 220, 90) if k <= 2 else ((255, 120, 60) if k <= 4 else (120, 40, 160))
            d.ellipse([P(cx + dx - rr), P(cy + dy - rr * 0.8), P(cx + dx + rr), P(cy + dy + rr * 0.8)], fill=col + (al,))
    for ex in (-65, 65): d.ellipse([P(cx + ex - 26), P(cy - 50), P(cx + ex + 26), P(cy - 26)], fill=(8, 8, 20, A))

def s1(fr, d, t):
    dark(d, 1)
    title(d, ['YOU ARE GLOWING', 'RIGHT NOW'], t, sz=84, colors=[GLOW, WHITE])
    glow_person(d, 540, 960, 520, t)
    for k in range(14):
        rr = random.Random(k); ang = rr.uniform(0, 6.28); sp = rr.uniform(0.6, 1.2)
        ph = (t * sp + rr.random()) % 1.0; r_ = 200 + 260 * ph
        x, y = 540 + r_ * math.cos(ang), 880 + r_ * 1.2 * math.sin(ang)
        d.ellipse([P(x - 5), P(y - 5), P(x + 5), P(y + 5)], fill=GLOW + (int(220 * (1 - ph)),))
    s = back(prog(t, ev(1, 'see') - 0.4, 0.4))
    icon(fr, 'eye', 860, 640, 140 * s)
    if s > 0.3: d.line([(P(790), P(570)), (P(930), P(710))], fill=RED + (255,), width=P(14))
    pill(d, "YOU JUST CAN'T SEE IT", 540, 1300, 50, GLOW, DARK, s * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    dark(d, prog(t, ev(2, 'darkness') - 0.4, 0.5) * 0.9 + 0.1)
    title(d, ['CAUGHT ON CAMERA', 'IN TOTAL DARKNESS'], t, t0=ST[1] + 0.02, sz=72, colors=[WHITE, GLOW])
    pill(d, '2009 STUDY • JAPAN', 540, 470, 40, YEL, DARK, back(prog(t, ST[1] + 0.1, 0.4)))
    g = prog(t, ev(2, 'faces') - 0.5, 0.8)
    face(d, 600, 880, t, prog(t, ST[1] + 0.1, 0.4), g)
    icon(fr, 'cam', 220, 760, 190 * back(prog(t, ev(2, 'cameras') - 0.5, 0.4)))
    if t > ev(2, 'cameras'):
        for k in range(3):
            u = ((t - ev(2, 'cameras')) * 1.2 + k / 3) % 1.0
            d.arc([P(220 - 60 - 220 * u), P(760 - 60 - 220 * u), P(220 + 60 + 220 * u), P(760 + 60 + 220 * u)], -30, 30, fill=CYAN + (int(200 * (1 - u)),), width=P(5))
    s = back(prog(t, ev(2, 'visible') - 0.4, 0.4))
    txt(d, 'VISIBLE LIGHT', 600, 1240, 64 * s, YEL, stroke=6, shadow=True)
def s3(fr, d, t):
    title(d, ['1,000× TOO WEAK', 'FOR YOUR EYES'], t, t0=ST[2] + 0.02, colors=[YEL, WHITE])
    a = back(prog(t, ST[2] + 0.1, 0.4))
    cx, cy, r = 360, 760, 190 * a
    if r > 1:
        d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=(40, 90, 110, 200), outline=GLOW + (255,), width=P(6))
        d.ellipse([P(cx - r * 0.35), P(cy - r * 0.3), P(cx + r * 0.25), P(cy + r * 0.3)], fill=(90, 60, 150, 230))
    for k in range(10):
        rr = random.Random(k + 40); ph = (t * rr.uniform(0.8, 1.6) + rr.random()) % 1.0
        x, y = cx + rr.uniform(-130, 130), cy + rr.uniform(-130, 130)
        if prog(t, ev(3, 'chemical') - 0.4, 0.3) > 0 and r > 100:
            s_ = 40 * math.sin(math.pi * ph); icon(fr, 'spark', x, y, s_)
    txt(d, 'YOUR CELLS', cx, cy + 250, 44 * a, GLOW, stroke=4)
    # brightness bars: your glow vs eye threshold (log scale)
    m = prog(t, ev(3, 'thousand') - 0.5, 0.9)
    bx = 790; base = 1140
    d.rectangle([P(bx - 160), P(base - 2), P(bx + 160), P(base + 2)], fill=WHITE + (int(200 * m),))
    hh = 480 * eo(m); d.rectangle([P(bx + 30), P(base - hh), P(bx + 130), P(base)], fill=YEL + (int(255 * m),))
    d.rectangle([P(bx - 130), P(base - 5), P(bx - 30), P(base)], fill=GLOW + (int(255 * m),))
    txt(d, '1/1000', bx - 80, base - 60, 36, GLOW, m, stroke=3)
    d.ellipse([P(bx - 92), P(base - 18), P(bx - 68), P(base + 6)], fill=GLOW + (int(255 * m),))
    icon(fr, 'eye', bx + 80, base - hh - 70, 100 * m)
    txt(d, 'YOU', bx - 80, base + 40, 34, GLOW, m, stroke=3); txt(d, 'EYE LIMIT', bx + 80, base + 40, 34, YEL, m, stroke=3)
def s4(fr, d, t):
    title(d, ['BRIGHTEST AT', '~4 PM'], t, t0=ST[3] + 0.02, colors=[WHITE, GLOW])
    a = prog(t, ST[3] + 0.1, 0.3); A = int(255 * a)
    x0, x1, yb, yt = 160, 920, 1130, 620
    d.line([(P(x0), P(yb)), (P(x1), P(yb))], fill=WHITE + (A,), width=P(4))
    for h, lab in [(6, '6AM'), (10, '10AM'), (16, '4PM'), (22, '10PM')]:
        x = x0 + (x1 - x0) * (h - 6) / 16; txt(d, lab, x, yb + 40, 32, GRAY, a, stroke=2)
    def lvl(h): return 0.45 - 0.3 * math.exp(-((h - 10) / 2.2) ** 2) + 0.5 * math.exp(-((h - 16) / 3.0) ** 2) - 0.1 * (h > 19) * (h - 19) / 3
    g = eo(prog(t, ev(4, 'rises') - 0.4, 2.0)); pts = []
    for k in range(int(80 * g) + 1):
        h = 6 + 16 * k / 80; pts.append((P(x0 + (x1 - x0) * k / 80), P(yb - (yb - yt) * lvl(h))))
    if len(pts) > 1: d.line(pts, fill=GLOW + (A,), width=P(9), joint='curve')
    p = back(prog(t, ev(4, 'brightest') - 0.3, 0.4))
    px = x0 + (x1 - x0) * 10 / 16; py = yb - (yb - yt) * lvl(16)
    if p > 0:
        aura(d, px, py, 14, 14, t, p)
        icon(fr, 'clock', px, py - 110, 120 * p)
    icon(fr, 'sun', 220, 560, 90 * a); icon(fr, 'moon', 880, 560, 80 * a)
    s = back(prog(t, ev(4, 'so') - 0.3, 0.4))
    pill(d, 'RIGHT NOW...', 540, 1300, 60, GLOW, DARK, s * (1 + 0.05 * math.sin(t * 7)))

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
