"""LogicCoreLab EN short - The ring-finger trick: with the middle finger folded under, the ring finger can't lift
(middle & ring share the extensor digitorum, linked by juncturae tendinum; thumb, index and pinky have their own
extensors). FAST LOOP FORMAT: ~22 s, no end card, last line flows back into the first. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('muscle', '1f4aa'), ('ok', '2705'), ('no', '274c'), ('eyes', '1f440'), ('lock', '1f512'), ('q', '2753')]:
    load_icon(name, code)

EN = {1: "Put your hand flat on a table and fold your middle finger under. Now try to lift your ring finger.",
      2: "You can't. And it's not because you're weak.",
      3: "Your middle and ring fingers are tied together by the same tendon system. Lock one, and the other gets stuck too.",
      4: "Your thumb, index and pinky each have their own extra tendon, so they still move freely. Now try it again."}
SUB = dict(EN)
SUB[1] = "Put your hand flat on a table and fold your middle finger under.|Now try to lift your ring finger."
SUB[3] = "Your middle and ring fingers are tied together by the same tendon system.|Lock one, and the other gets stuck too."
SUB[4] = "Your thumb, index and pinky each have their own extra tendon,|so they still move freely. Now try it again."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.25)
SKIN = (255, 205, 120); SKD = (205, 140, 60); WOOD = (120, 72, 40); WOOD2 = (98, 58, 32)
# finger: name -> (dx, length, width)
FING = {'index': (-108, 215, 64), 'middle': (-36, 240, 66), 'ring': (36, 222, 64), 'pinky': (104, 170, 56)}

def table(d, a=1.0):
    A = int(255 * a)
    d.rounded_rectangle([P(40), P(540), P(1040), P(1370)], radius=P(36), fill=WOOD + (A,))
    for k in range(6):
        y = 610 + k * 125
        d.line([(P(70), P(y)), (P(1010), P(y + 18))], fill=WOOD2 + (A,), width=P(5))

def fpos(nm, cx, cy, sc=1.5):
    """fingertip position of a finger for overlays"""
    if nm == 'thumb':
        th = math.radians(-50); return cx - 130 * sc + 170 * sc * math.sin(th), cy + 60 * sc - 170 * sc * math.cos(th)
    dx, ln, w = FING[nm]; return cx + dx * sc, cy - (10 + ln) * sc
def hand(d, cx, cy, lift=None, glow=None, shake=0.0, tendons=0.0, a=1.0, sc=1.5):
    """top view, palm centre (cx, cy). lift: name->0..1 ; glow: name->colour ; tendons: 0..1 reveal"""
    lift = lift or {}; glow = glow or {}; A = int(255 * a); q = lambda v: v * sc
    tl = lift.get('thumb', 0); th = math.radians(-50); L = q(170)
    bx, by = cx - q(130), cy + q(60)
    tx, ty = bx + L * math.sin(th), by - L * math.cos(th) - q(18) * tl
    for w, c in [(q(70 + 8 * tl), glow.get('thumb', SKD)), (q(58 + 8 * tl), SKIN)]:
        d.line([(P(bx), P(by)), (P(tx), P(ty))], fill=c + (A,), width=P(w))
        d.ellipse([P(tx - w / 2), P(ty - w / 2), P(tx + w / 2), P(ty + w / 2)], fill=c + (A,))
    d.rounded_rectangle([P(cx - q(150)), P(cy - q(30)), P(cx + q(140)), P(cy + q(240))], radius=P(q(70)), fill=SKD + (A,))
    d.rounded_rectangle([P(cx - q(144)), P(cy - q(24)), P(cx + q(134)), P(cy + q(234))], radius=P(q(66)), fill=SKIN + (A,))
    for nm, (dx, ln, w) in FING.items():
        x = cx + q(dx) + (shake * 8 * math.sin(time_ * 60) if nm == 'ring' else 0); w = q(w); ln = q(ln)
        if nm == 'middle':
            d.rounded_rectangle([P(x - w / 2), P(cy - q(85)), P(x + w / 2), P(cy + q(10))], radius=P(w / 2), fill=(225, 165, 85, A))
            d.ellipse([P(x - q(18)), P(cy - q(60)), P(x + q(18)), P(cy - q(30))], fill=SKD + (A,))
            continue
        l_ = lift.get(nm, 0); top = cy - q(10) - ln - q(28) * l_; ww = w + q(10) * l_
        if l_ > 0.02:
            d.rounded_rectangle([P(x - w / 2 + q(18)), P(top + q(40)), P(x + w / 2 + q(18)), P(cy)], radius=P(w / 2), fill=(40, 20, 10, int(110 * l_ * a)))
        oc = glow.get(nm, SKD); bw = 7 if nm in glow else 4
        d.rounded_rectangle([P(x - ww / 2 - bw), P(top - bw), P(x + ww / 2 + bw), P(cy + q(10))], radius=P(ww / 2), fill=oc + (A,))
        d.rounded_rectangle([P(x - ww / 2), P(top), P(x + ww / 2), P(cy + q(10))], radius=P(ww / 2), fill=SKIN + (A,))
        d.rounded_rectangle([P(x - ww / 2 + q(12)), P(top + q(10)), P(x + ww / 2 - q(12)), P(top + q(48))], radius=P(q(14)), fill=(255, 235, 215, A))
        for k in (1, 2): d.line([(P(x - ww / 2 + q(12)), P(top + ln * k / 3)), (P(x + ww / 2 - q(12)), P(top + ln * k / 3))], fill=SKD + (A,), width=P(3))
    if tendons > 0:
        tA = int(255 * tendons * a); wy = cy + q(300)
        ends = {}
        for nm, (dx, ln, w) in FING.items():
            col = YEL if nm in ('middle', 'ring') else GREEN
            y0 = cy - q(60 if nm == 'middle' else ln - 20); x0 = cx + q(dx); x1 = cx + q(dx) * 0.4
            d.line([(P(x0), P(y0)), (P(x1), P(wy))], fill=col + (tA,), width=P(12))
            ends[nm] = (x0, y0, x1)
        d.line([(P(bx + 0.6 * (tx - bx)), P(by + 0.6 * (ty - by))), (P(cx - q(70)), P(wy))], fill=GREEN + (tA,), width=P(12))
        (m0, my0, m1), (r0, ry0, r1) = ends['middle'], ends['ring']
        for k in range(4):
            yy = cy + q(10) + k * q(55)
            xm = m0 + (m1 - m0) * (yy - my0) / (wy - my0); xr = r0 + (r1 - r0) * (yy - ry0) / (wy - ry0)
            d.line([(P(xm), P(yy)), (P(xr), P(yy + q(22)))], fill=YEL + (tA,), width=P(9))

time_ = 0.0
def s1(fr, d, t):
    global time_; time_ = t
    title(d, ['FOLD YOUR MIDDLE FINGER,', 'THEN LIFT YOUR RING FINGER'], t, sz=62, colors=[WHITE, YEL])
    table(d)
    tr = prog(t, ev(1, 'lift') - 0.2, 0.3)
    hand(d, 540, 990, lift={'ring': 0.15 * tr * abs(math.sin(t * 9))}, glow={'ring': RED} if tr > 0 else {}, shake=tr)
    f = prog(t, ev(1, 'fold') - 0.2, 0.3) * (1 - prog(t, ev(1, 'under') + 0.4, 0.3))
    if f > 0: d.ellipse([P(486 - 90), P(905 - 90), P(486 + 90), P(905 + 90)], outline=CYAN + (int(255 * f),), width=P(8))
    if tr > 0:
        txt(d, '↑', 594 + 8 * math.sin(t * 20), 470 - 14 * abs(math.sin(t * 6)), 150 * back(tr), YEL, stroke=6, shadow=True)
        icon(fr, 'q', 800, 560, 110 * back(prog(t, ev(1, 'ring'), 0.4)))
def s2(fr, d, t):
    global time_; time_ = t
    title(d, ["YOU CAN'T."], t, t0=ST[1] + 0.02, sz=110, colors=[RED])
    table(d)
    hand(d, 540, 990, lift={'ring': 0.12 * abs(math.sin(t * 10))}, glow={'ring': RED}, shake=1)
    icon(fr, 'no', 800, 560, 150 * back(prog(t, ST[1] + 0.1, 0.35)))
    s = back(prog(t, ev(2, 'weak') - 0.4, 0.4))
    icon(fr, 'muscle', 250, 640, 150 * s)
    pill(d, "IT'S NOT STRENGTH", 540, 1270, 52, YEL, DARK, s * (1 + 0.04 * math.sin(t * 6)))
def s3(fr, d, t):
    global time_; time_ = t
    title(d, ['ONE SHARED', 'TENDON SYSTEM'], t, t0=ST[2] + 0.02, colors=[WHITE, YEL])
    tn = prog(t, ev(3, 'tied') - 0.4, 0.6)
    hand(d, 540, 960, glow={'ring': YEL, 'middle': YEL} if tn > 0 else {}, tendons=tn)
    lk = back(prog(t, ev(3, 'lock') - 0.3, 0.4))
    icon(fr, 'lock', 486, 870, 120 * lk)
    s = back(prog(t, ev(3, 'stuck') - 0.4, 0.4))
    txt(d, 'STUCK!', 850, 560, 72 * s, RED, stroke=6, shadow=True)
    icon(fr, 'no', 594, 520, 100 * s)
def s4(fr, d, t):
    global time_; time_ = t
    title(d, ['OWN TENDONS', '= FREE TO MOVE'], t, t0=ST[3] + 0.02, colors=[WHITE, GREEN])
    table(d)
    lt = {}; gl = {'ring': RED}
    for k, (nm, w) in enumerate([('thumb', 'thumb'), ('index', 'index'), ('pinky', 'pinky')]):
        u = prog(t, ev(4, w) - 0.2, 0.3)
        if u > 0: lt[nm] = 0.6 + 0.4 * abs(math.sin(t * 5 + k)); gl[nm] = GREEN
    hand(d, 540, 990, lift=lt, glow=gl)
    for nm in ('thumb', 'index', 'pinky'):
        x, y = fpos(nm, 540, 990)
        if nm in lt: icon(fr, 'ok', x, y - 90, 90 * back(prog(t, ev(4, nm), 0.3)))
    x, y = fpos('ring', 540, 990); icon(fr, 'no', x, y - 90, 90 * back(prog(t, ev(4, 'pinky'), 0.3)))
    a = prog(t, ev(4, 'again') - 0.5, 0.3)
    pill(d, 'NOW TRY IT AGAIN', 500, 1300, 58, YEL, DARK, back(a) * (1 + 0.05 * math.sin(t * 8)))
    icon(fr, 'eyes', 930, 1300, 110 * back(a))

frame = make_frame([s1, s2, s3, s4], ST, fade_in={2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
