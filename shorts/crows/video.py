"""LogicCoreLab EN short - Crows remember human faces (Marzluff, Univ. of Washington mask study, Seattle 2006+):
crows trapped by people in a 'dangerous' mask scolded/mobbed that mask for years, including birds never caught
(social learning). FAST LOOP FORMAT, mini subscribe pill instead of end card.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('crow', '1f426-200d-2b1b'), ('mask', '1f47a'), ('angry', '1f620'), ('face', '1f9d1')]:
    load_icon(name, code)
import engine as _E
_E._raw['crowR'] = _E._raw['crow'].transpose(Image.FLIP_LEFT_RIGHT)

EN = {1: "If you annoy a crow, it might remember your face for years.",
      2: "Scientists in Seattle wore a scary mask while they trapped a few crows, and then let them go.",
      3: "For years afterward, crows scolded and mobbed anyone wearing that mask. Even crows that were never caught.",
      4: "They had taught the others who to hate. So be nice to crows, because..."}
SUB = dict(EN)
SUB[3] = "For years afterward, crows scolded and mobbed anyone wearing that mask.|Even crows that were never caught."
SUB[4] = "They had taught the others who to hate.|So be nice to crows, because..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
SKIN = (150, 160, 190)

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def human(fr, d, cx, cy, size, masked=0.0, col=SKIN):
    person(d, cx, cy, size, col)
    hy = cy - size * 0.25
    if masked > 0: icon(fr, 'mask', cx, hy, size * 0.62 * masked)
    else: icon(fr, 'face', cx, hy, size * 0.5)
def crow(fr, cx, cy, sz, t=0.0, flap=0.0, a=1.0, right=False):
    icon(fr, 'crowR' if right else 'crow', cx, cy + flap * 10 * math.sin(t * 14), sz, a)
def s1(fr, d, t):
    title(d, ['CROWS NEVER', 'FORGET A FACE'], t, sz=86, colors=[WHITE, YEL])
    crow(fr, 300, 760, 330, t, 0.3, right=True)
    human(fr, d, 790, 900, 420)
    sc = prog(t, 0.0, 1.0)
    # scan beam from crow eye to face
    for k in range(3):
        yy = 680 + k * 55 + 40 * math.sin(t * 5 + k)
        d.line([(P(410), P(705)), (P(700), P(yy))], fill=CYAN + (int(140 * sc),), width=P(4))
    bx = 790; by = 795; r = 115 + 6 * math.sin(t * 6)
    for c in [(bx - r, by - r), (bx + r, by - r), (bx - r, by + r), (bx + r, by + r)]:
        sx = 1 if c[0] < bx else -1; sy = 1 if c[1] < by else -1
        d.line([(P(c[0]), P(c[1])), (P(c[0] + 40 * sx), P(c[1]))], fill=CYAN + (230,), width=P(7))
        d.line([(P(c[0]), P(c[1])), (P(c[0]), P(c[1] + 40 * sy))], fill=CYAN + (230,), width=P(7))
    txt(d, 'FACE SAVED', bx, by - r - 40, 38, CYAN, stroke=4)
    pill(d, 'FOR YEARS', 540, 1240, 54, RED, WHITE, back(prog(t, ev(1, 'years') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['THE SCARY', 'MASK TEST'], t, t0=ST[1] + 0.02, colors=[WHITE, RED])
    pill(d, 'SEATTLE, USA', 540, 470, 40, CYAN, DARK, back(prog(t, ev(2, 'Seattle') - 0.3, 0.4)))
    m = eo(prog(t, ev(2, 'mask') - 0.4, 0.5))
    human(fr, d, 330, 1010, 440, masked=m)
    tr = prog(t, ev(2, 'trapped') - 0.3, 0.4); go = eio(prog(t, ev(2, 'go') - 0.5, 1.2))
    # net trap
    x0, y0 = 610, 880
    for k in range(3):
        cx = 700 + k * 110; cy = 1080 - go * (500 + k * 120); cx += go * (80 + k * 60)
        crow(fr, cx, cy, 130, t + k, go, min(1, tr * 2) if go < 1 else 1 - prog(t, ev(2, 'go') + 0.7, 0.3))
    if tr > 0 and go < 0.3:
        A = int(220 * tr * (1 - go / 0.3))
        for i in range(8):
            d.line([(P(x0 + i * 50), P(y0)), (P(x0 + i * 50), P(1150))], fill=WHITE + (A,), width=P(3))
        for j in range(6):
            d.line([(P(x0), P(y0 + j * 54)), (P(x0 + 350), P(y0 + j * 54))], fill=WHITE + (A,), width=P(3))
    pill(d, 'CAUGHT... THEN RELEASED', 640, 1250, 40, YEL, DARK, back(prog(t, ev(2, 'go') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['CROWS ATTACKED', 'THE MASK'], t, t0=ST[2] + 0.02, colors=[WHITE, RED])
    cx, cy = 540, 960
    human(fr, d, cx, cy + 60, 400, masked=1)
    n = int(2 + 10 * prog(t, ev(3, 'mobbed') - 0.8, 2.0))
    for k in range(n):
        a = k * 2.4 + t * (1.4 + 0.15 * (k % 3)); rr = 300 + 40 * math.sin(t * 2 + k)
        crow(fr, cx + rr * math.cos(a), cy - 40 + rr * 0.75 * math.sin(a), 120, t + k, 0.6)
    s = prog(t, ev(3, 'scolded') - 0.3, 0.3)
    for k, (x, y) in enumerate([(200, 560), (860, 610), (180, 1210), (900, 1180)]):
        txt(d, 'CAW!', x, y + 8 * math.sin(t * 9 + k), 54 * back(prog(t, ev(3, 'scolded') - 0.3 + k * 0.15, 0.3)), RED, stroke=5, shadow=True)
    pill(d, 'EVEN CROWS NEVER CAUGHT', 540, 1300, 42, YEL, DARK, back(prog(t, ev(3, 'Even') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['THEY TAUGHT', 'THE OTHERS'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    hub = (540, 760); crow(fr, *hub, 210, t, 0.2)
    nodes = [(220, 620), (860, 620), (200, 960), (880, 960), (380, 1130), (700, 1130)]
    for k, (x, y) in enumerate(nodes):
        u = prog(t, ev(4, 'taught') - 0.3 + k * 0.18, 0.5)
        if u <= 0: continue
        ex = hub[0] + (x - hub[0]) * eo(u); ey = hub[1] + (y - hub[1]) * eo(u)
        d.line([(P(hub[0]), P(hub[1])), (P(ex), P(ey))], fill=RED + (200,), width=P(6))
        crow(fr, x, y, 120 * back(u), t + k, 0.3, right=x < 540)
        icon(fr, 'angry', x + 55, y - 55, 55 * back(prog(t, ev(4, 'hate') - 0.3 + k * 0.08, 0.3)))
    icon(fr, 'mask', 540, 960, 120 * back(prog(t, ev(4, 'hate') - 0.3, 0.4)))
    m = back(prog(t, ev(4, 'nice') - 0.3, 0.4))
    pill(d, 'BE NICE TO CROWS', 540, 1240, 48, GREEN, DARK, m * (1 + 0.04 * math.sin(t * 6)))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
