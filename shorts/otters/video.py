"""LogicCoreLab EN short - Sea otters hold paws while resting so they don't drift apart (rafting), wrap in kelp to anchor,
keep a favourite rock in a loose skin pouch under the forearm and crack shellfish on their bellies (tool use).
FAST LOOP FORMAT, mini subscribe pill instead of end card.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
import engine as _E
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('otter', '1f9a6'), ('rock', '1faa8'), ('oyster', '1f9aa'), ('heart', '2764'), ('zzz', '1f4a4'), ('boom', '1f4a5')]:
    load_icon(name, code)
_E._raw['otterR'] = _E._raw['otter'].rotate(40, resample=Image.BICUBIC)  # head on the left
_E._raw['otterL'] = _E._raw['otter'].transpose(Image.FLIP_LEFT_RIGHT).rotate(-40, resample=Image.BICUBIC)  # head on the right

EN = {1: "Sea otters hold hands while they sleep.",
      2: "They nap floating on their backs, and holding paws keeps them from drifting apart.",
      3: "Some wrap themselves in seaweed like a blanket. And each otter has a pocket of loose skin under its arm, where it keeps its favorite rock.",
      4: "They use that rock to smash open shellfish, right on their bellies. Send this to the person you'd hold hands with, because..."}
SUB = dict(EN)
SUB[3] = "Some wrap themselves in seaweed like a blanket.|And each otter has a pocket of loose skin under its arm,|where it keeps its favorite rock."
SUB[4] = "They use that rock to smash open shellfish, right on their bellies.|Send this to the person you'd hold hands with, because..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
SEA = (37, 99, 235); KELP = (34, 160, 90); PINK = (244, 114, 182)
WL = 980

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def water(d, t, top=WL):
    pts = [(P(x), P(top + 14 * math.sin(x / 70 + t * 2.5))) for x in range(0, 1101, 20)]
    d.polygon(pts + [(P(1080), P(1300)), (0, P(1300))], fill=SEA + (150,))
    d.line(pts, fill=(147, 197, 253, 230), width=P(6))
def bob(t, k=0): return 10 * math.sin(t * 2.2 + k)
def pair(fr, d, t, gap, holding=1.0, cy=WL - 40):
    lx, rx = 540 - gap, 540 + gap
    icon(fr, 'otterL', lx, cy + bob(t), 300); icon(fr, 'otterR', rx, cy + bob(t, 1), 300)
    if holding > 0:
        y = cy - 20 + (bob(t) + bob(t, 1)) / 2
        d.line([(P(lx + 60), P(y)), (P(rx - 60), P(y))], fill=(120, 80, 50, int(255 * holding)), width=P(18))
        d.ellipse([P(540 - 22), P(y - 22), P(540 + 22), P(y + 22)], fill=(150, 100, 60, int(255 * holding)))
def s1(fr, d, t):
    title(d, ['SEA OTTERS', 'HOLD HANDS'], t, sz=90, colors=[WHITE, PINK])
    water(d, t)
    pair(fr, d, t, 175)
    for k in range(3):
        u = ((t * 0.5 + k / 3) % 1.0)
        icon(fr, 'heart', 540 + 30 * math.sin(t * 3 + k * 2), 820 - 260 * u, 90 * (1 - u) + 20, 1 - u)
    icon(fr, 'zzz', 800, 650 + 8 * math.sin(t * 3), 110)
    pill(d, 'WHILE THEY SLEEP', 540, 1240, 50, YEL, DARK, back(prog(t, ev(1, 'sleep') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ["SO THEY DON'T", 'DRIFT APART'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    water(d, t)
    dr = math.sin(math.pi * prog(t, ST[1] + 0.3, max(0.5, ev(2, 'holding') - ST[1] - 0.3)))
    hold = prog(t, ev(2, 'holding') - 0.1, 0.4)
    pair(fr, d, t, 175 + 210 * dr * (1 - hold), hold)
    for k in range(3):
        x = (t * 160 + k * 380) % 1180 - 50
        d.line([(P(x), P(1120 + k * 50)), (P(x + 110), P(1120 + k * 50))], fill=WHITE + (110,), width=P(5))
        d.polygon([(P(x + 110), P(1105 + k * 50)), (P(x + 135), P(1120 + k * 50)), (P(x + 110), P(1135 + k * 50))], fill=WHITE + (110,))
    if dr > 0.3 and hold < 0.5: txt(d, 'DRIFTING...', 540, 700, 48, RED, stroke=4)
    pill(d, 'HOLDING PAWS = NO DRIFTING', 540, 1250, 42, GREEN, DARK, back(prog(t, ev(2, 'apart') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['KELP BLANKET +', 'A ROCK POCKET'], t, t0=ST[2] + 0.02, colors=[GREEN, YEL])
    water(d, t)
    ox, oy = 420, WL - 50 + bob(t)
    icon(fr, 'otterR', ox, oy, 380)
    k = prog(t, ev(3, 'seaweed') - 0.3, 0.8)
    for j in range(5):
        x0 = 200 + j * 110
        pts = [(P(x0 + 30 * math.sin(yy / 40 + t * 2 + j)), P(yy)) for yy in range(int(WL + 260 - 380 * k), WL + 261, 12)]
        if len(pts) > 1: d.line(pts, fill=KELP + (235,), width=P(14), joint='curve')
    p = prog(t, ev(3, 'pocket') - 0.3, 0.4)
    if p > 0:
        px, py = ox + 40, oy + 20
        d.ellipse([P(px - 70), P(py - 45), P(px + 70), P(py + 45)], outline=YEL + (int(255 * p),), width=P(7))
        d.line([(P(px + 70), P(py - 20)), (P(820), P(620))], fill=YEL + (int(255 * p),), width=P(5))
        txt(d, 'SKIN POCKET', 860, 590, 42, YEL, p, stroke=4)
    r = eio(prog(t, ev(3, 'rock') - 0.6, 0.8))
    if r > 0:
        icon(fr, 'rock', 860 + (ox + 40 - 860) * r, 760 + (oy + 20 - 760) * r, 130 * (1 - 0.4 * r))
    pill(d, 'ITS FAVORITE ROCK', 540, 1250, 46, YEL, DARK, back(prog(t, ev(3, 'favorite') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['ITS BELLY IS', 'A KITCHEN TABLE'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    water(d, t)
    ox, oy = 540, WL - 40 + bob(t)
    icon(fr, 'otterR', ox, oy, 420)
    icon(fr, 'oyster', ox + 10, oy - 110, 120)
    sm = prog(t, ev(4, 'smash') - 0.4, 0.2)
    hit = abs(math.sin(t * 9)) if sm > 0 and t < ev(4, 'bellies') + 0.6 else 1
    icon(fr, 'rock', ox + 10, oy - 210 - 90 * hit, 110)
    if sm > 0 and hit < 0.25 and t < ev(4, 'bellies') + 0.6: icon(fr, 'boom', ox + 10, oy - 150, 170)
    h = back(prog(t, ev(4, 'Send') - 0.3, 0.4))
    icon(fr, 'heart', 220, 640, 110 * h * (1 + 0.08 * math.sin(t * 8))); icon(fr, 'heart', 860, 640, 110 * h * (1 + 0.08 * math.sin(t * 8 + 1)))
    pill(d, 'SEND THIS TO YOUR PERSON', 540, 1235, 42, PINK, DARK, h)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
