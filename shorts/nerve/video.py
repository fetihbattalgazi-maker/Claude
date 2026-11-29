"""LogicCoreLab EN short - Mount Sinai finds AHR 'molecular brake' on nerve regeneration (Nature). 4K vertical.
python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('stop', '1f6d1'), ('mouse', '1f401'), ('pill', '1f48a'), ('leg', '1f9b5'), ('warn', '26a0')]:
    load_icon(name, code)

EN = {1: "Why don't damaged nerves heal? Scientists may have found the brake.",
      2: "When a nerve is injured, a protein called AHR switches the cell into survival mode.",
      3: "It protects the cell, but it also shuts down the proteins needed to regrow.",
      4: "Researchers at Mount Sinai blocked AHR in mice with nerve and spinal cord injuries.",
      5: "The damaged nerve fibers grew back, and the mice regained movement and feeling.",
      6: "Drugs that block AHR are already being tested for other diseases, but treatments for people are still years away.",
      7: "Release one brake, and the body may heal itself. Follow LogicCoreLab."}
SUB = dict(EN); SUB[7] = "Release one brake, and the body may heal itself.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=0.6)
NEU = (167, 139, 250); AX = (196, 181, 253); AHR = (251, 146, 60)
_r = random.Random(9)
DOTS = [(_r.uniform(0, 6.283), _r.uniform(30, 85)) for _ in range(18)]

def neuron(d, cx, cy, t, gap=1.0, grow=0.0, glow=0.0, a=1.0, x_end=960):
    """Cell body at (cx,cy); axon to the right. gap>0 shows the injury break; grow (0..1) regrows across it."""
    A = int(255 * a)
    for k in range(6):
        ang = math.radians(110 + k * 28); L = 90 + 25 * math.sin(k * 2.3)
        x2, y2 = cx + L * math.cos(ang) * 1.2, cy + L * math.sin(ang)
        d.line([(P(cx), P(cy)), (P(x2), P(y2))], fill=AX + (A,), width=P(14))
        d.line([(P(x2), P(y2)), (P(x2 - 30), P(y2 + 25 * math.sin(k)))], fill=AX + (A,), width=P(6))
    if glow > 0:
        for k in range(6, 0, -1):
            rr = 70 + k * 14; d.ellipse([P(cx - rr), P(cy - rr), P(cx + rr), P(cy + rr)], fill=AHR + (int(glow * a * (12 + (6 - k) * 8)),))
    d.ellipse([P(cx - 85), P(cy - 85), P(cx + 85), P(cy + 85)], fill=NEU + (A,), outline=WHITE + (A,), width=P(6))
    d.ellipse([P(cx - 32), P(cy - 32), P(cx + 32), P(cy + 32)], fill=(90, 60, 180, A))
    bx = cx + 70 + (x_end - cx - 70) * 0.45; gx0, gx1 = bx - 60, bx + 160 * gap
    seg = lambda x0, x1: d.line([(P(x0), P(cy)), (P(x1), P(cy))], fill=AX + (A,), width=P(26))
    seg(cx + 70, gx0)
    if gap > 0:
        g = gx0 + (gx1 - gx0) * grow
        if grow > 0: d.line([(P(gx0), P(cy)), (P(g), P(cy))], fill=GREEN + (A,), width=P(26))
        if grow < 1:
            for k in range(3):
                d.line([(P(gx0 + 40 + k * 45), P(cy - 45)), (P(gx0 + 60 + k * 45), P(cy + 45))], fill=RED + (int(A * (1 - grow)),), width=P(9))
    seg(gx1, x_end)
    for k in range(4):
        ang = math.radians(-40 + k * 27); d.line([(P(x_end), P(cy)), (P(x_end + 60 * math.cos(ang)), P(cy + 60 * math.sin(ang)))], fill=AX + (A,), width=P(7))
def s1(fr, d, t):
    title(d, ['WHY NERVES', "DON'T HEAL"], t, colors=[WHITE, NEU])
    neuron(d, 200, 800, t, gap=1.0)
    s = back(prog(t, ev(1, 'brake') - 0.3, 0.45))
    icon(fr, 'stop', 650, 800, 200 * s * (0.95 + 0.05 * pulse(t, 2)))
    pill(d, 'A MOLECULAR BRAKE', 540, 1080, 52, RED, WHITE, back(prog(t, ev(1, 'brake') - 0.1, 0.4)))
def s2(fr, d, t):
    title(d, ['SURVIVAL', 'MODE'], t, t0=ST[1] + 0.05, colors=[WHITE, AHR])
    g = prog(t, ev(2, 'ahr') - 0.3, 0.6)
    neuron(d, 300, 800, t, gap=1.0, glow=g)
    for ang, rr in DOTS:
        if g <= 0: break
        a = ang + t * 1.5; x, y = 300 + rr * math.cos(a), 800 + rr * math.sin(a)
        d.ellipse([P(x - 9), P(y - 9), P(x + 9), P(y + 9)], fill=AHR + (int(255 * g),))
    pill(d, 'AHR', 300, 620, 52, AHR, DARK, back(g))
    pill(d, 'SURVIVAL MODE: ON', 540, 1080, 50, AHR, DARK, back(prog(t, ev(2, 'survival') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['THE TRADE-OFF'], t, t0=ST[2] + 0.05, colors=[YEL])
    x0, x1 = 140, 940
    for y, lab, col, key, up in [(620, 'CELL PROTECTION', GREEN, 'protects', True), (900, 'REGROWTH PROTEINS', RED, 'shuts', False)]:
        a = prog(t, ev(3, key) - 0.4, 0.3)
        if a <= 0: continue
        txt(d, lab, x0, y, 46, col, a, anchor='lm', stroke=3)
        d.rounded_rectangle([P(x0), P(y + 45), P(x1), P(y + 135)], radius=P(45), fill=(255, 255, 255, int(28 * a)))
        p = eo(prog(t, ev(3, key) - 0.2, 1.0)); f = 0.35 + 0.6 * p if up else 0.8 - 0.65 * p
        d.rounded_rectangle([P(x0), P(y + 45), P(x0 + (x1 - x0) * f), P(y + 135)], radius=P(45), fill=col + (int(255 * a),))
        txt(d, 'UP' if up else 'DOWN', x1 - 30, y + 90, 40, WHITE, a, anchor='rm', stroke=3)
    pill(d, 'SO THE NERVE CAN\'T REGROW', 540, 1200, 42, RED, WHITE, back(prog(t, ev(3, 'regrow') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['THE', 'EXPERIMENT'], t, t0=ST[3] + 0.05, colors=[WHITE, CYAN])
    pill(d, 'MOUNT SINAI', 540, 470, 46, CYAN, DARK, back(prog(t, ev(4, 'mount') - 0.2, 0.4)))
    icon(fr, 'mouse', 300, 780, 260 * back(prog(t, ev(4, 'mice') - 0.4, 0.45)))
    s = back(prog(t, ev(4, 'blocked') - 0.2, 0.45))
    if s > 0:
        icon(fr, 'stop', 760, 760, 180 * s)
        d.line([(P(660), P(660)), (P(860), P(860))], fill=WHITE + (255,), width=P(16))
        pill(d, 'AHR BLOCKED', 760, 920, 42, GREEN, DARK, s)
    pill(d, 'NERVE + SPINAL CORD INJURIES', 540, 1130, 38, WHITE, DARK, back(prog(t, ev(4, 'spinal') - 0.3, 0.4)))
def s5(fr, d, t):
    title(d, ['THEY', 'GREW BACK'], t, t0=ST[4] + 0.05, colors=[WHITE, GREEN])
    gr = eio(prog(t, T[5] + 0.2, 1.6))
    neuron(d, 200, 720, t, gap=1.0, grow=gr)
    icon(fr, 'leg', 330, 1020, 170 * back(prog(t, ev(5, 'movement') - 0.3, 0.45)))
    pill(d, 'MOVEMENT', 330, 1170, 42, GREEN, DARK, back(prog(t, ev(5, 'movement') - 0.2, 0.4)))
    pill(d, 'FEELING', 750, 1170, 42, CYAN, DARK, back(prog(t, ev(5, 'feeling') - 0.2, 0.4)))
    if t > ev(5, 'feeling') - 0.2:
        for k in range(3):
            r = 40 + ((t * 60 + k * 40) % 120); d.ellipse([P(750 - r), P(1020 - r), P(750 + r), P(1020 + r)], outline=CYAN + (int(200 * (1 - (r - 40) / 120)),), width=P(5))
def s6(fr, d, t):
    title(d, ['WHAT ABOUT', 'HUMANS?'], t, t0=ST[5] + 0.05, colors=[WHITE, YEL])
    icon(fr, 'pill', 540, 720, 240 * back(prog(t, ev(6, 'drugs') - 0.2, 0.45)))
    pill(d, 'ALREADY TESTED FOR OTHER DISEASES', 540, 940, 36, GREEN, DARK, back(prog(t, ev(6, 'tested') - 0.2, 0.4)))
    icon(fr, 'warn', 540, 1080, 110 * back(prog(t, ev(6, 'years') - 0.4, 0.4)))
    pill(d, 'HUMAN TREATMENT: YEARS AWAY', 540, 1210, 40, YEL, DARK, back(prog(t, ev(6, 'years') - 0.2, 0.4)))
def s7(fr, d, t):
    neuron(d, 200, 680, t, gap=1.0, grow=1.0)
    s = back(prog(t, T[7], 0.4)); txt(d, 'RELEASE THE BRAKE,', 540, 920, 62 * s, WHITE, stroke=5, shadow=True)
    txt(d, 'LET IT HEAL', 540, 1000, 62 * s, GREEN, stroke=5, shadow=True)
    tb = ev(7, 'follow') - 0.1
    s = back(prog(t, tb, 0.4)); txt(d, 'LogicCoreLab', 540, 1130, 96 * s, CYAN, stroke=5, shadow=True)
    pill(d, 'FOLLOW FOR MORE', 540, 1260, 44, YEL, DARK, back(prog(t, tb + 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
