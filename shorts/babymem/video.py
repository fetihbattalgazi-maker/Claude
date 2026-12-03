"""LogicCoreLab EN short - Infant memory: Yates et al., Science (2025): hippocampal activity in 26 infants (4-25 months)
predicted later recognition, strongest after ~12 months. Hook = 'your brain was recording'. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('baby', '1f476'), ('brain', '1f9e0'), ('lock', '1f512'), ('key', '1f511'), ('cam', '1f4f9'), ('pic', '1f5bc'),
                   ('mag', '1f50d'), ('q', '2753'), ('cake', '1f382')]:
    load_icon(name, code)

EN = {1: "You don't remember being a baby. But a recent study suggests your brain was recording the whole time.",
      2: "Scientists at Yale scanned the brains of twenty-six babies while they looked at pictures.",
      3: "When a baby's hippocampus, the brain's memory center, lit up for a picture, the baby was more likely to recognize it later.",
      4: "This worked especially well in babies older than one year.",
      5: "So those memories were made. The big question is where they went.",
      6: "One idea: they're still in there, just locked away where we can't reach them.",
      7: "Your first memories might not be lost after all. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "You don't remember being a baby. But a recent study suggests|your brain was recording the whole time."
SUB[2] = "Scientists at Yale scanned the brains of 26 babies|while they looked at pictures."
SUB[3] = "When a baby's hippocampus, the brain's memory center, lit up|for a picture, the baby was more likely to recognize it later."
SUB[7] = "Your first memories might not be lost after all.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
PURP = (192, 132, 252); MEM = (253, 186, 116)
_r = random.Random(26)
FLOAT = [(_r.uniform(120, 960), _r.uniform(520, 1100), _r.uniform(0, 6.28), _r.choice(['pic', 'cake', 'baby'])) for _ in range(9)]

def rec(d, x, y, t, a=1.0):
    on = (int(t * 2) % 2 == 0)
    d.ellipse([P(x - 22), P(y - 22), P(x + 22), P(y + 22)], fill=RED + (int(255 * a * (1 if on else 0.35)),))
    txt(d, 'REC', x + 80, y, 44, WHITE, a, stroke=4)
def frame_corners(d, x0, y0, x1, y1, a=1.0):
    A = int(255 * a); L = 60
    for cx, cy, sx, sy in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.line([(P(cx), P(cy)), (P(cx + sx * L), P(cy))], fill=WHITE + (A,), width=P(8))
        d.line([(P(cx), P(cy)), (P(cx), P(cy + sy * L))], fill=WHITE + (A,), width=P(8))
def glow(d, x, y, r, col, a):
    for k in range(6, 0, -1):
        rr = r * k / 6; d.ellipse([P(x - rr), P(y - rr), P(x + rr), P(y + rr)], fill=col + (int(a * 22),))
def s1(fr, d, t):
    title(d, ['YOUR BABY BRAIN', 'WAS RECORDING'], t, sz=74, colors=[WHITE, RED])
    frame_corners(d, 180, 520, 900, 1120)
    rec(d, 230, 580, t)
    icon(fr, 'baby', 540, 820, 340 * (1 + 0.03 * math.sin(t * 3)))
    s = back(prog(t, ev(1, 'brain') - 0.3, 0.4))
    icon(fr, 'brain', 800, 650, 150 * s)
    pill(d, 'SO WHERE DID IT GO?', 540, 1240, 52, YEL, DARK, back(prog(t, ev(1, 'whole') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['26 BABIES', 'IN A SCANNER'], t, t0=ST[1] + 0.05, colors=[YEL, WHITE])
    pill(d, 'YALE UNIVERSITY', 540, 470, 44, WHITE, DARK, back(prog(t, ev(2, 'yale') - 0.3, 0.4)))
    a = prog(t, ST[1] + 0.1, 0.4)
    d.ellipse([P(260), P(580), P(820), P(1140)], outline=(148, 163, 184, int(255 * a)), width=P(60))
    d.ellipse([P(330), P(650), P(750), P(1070)], fill=(30, 41, 80, int(255 * a)))
    icon(fr, 'baby', 540, 860, 220 * back(prog(t, ev(2, 'babies') - 0.4, 0.4)))
    n = int(26 * eo(prog(t, ev(2, 'twenty') - 0.3, 1.0)))
    txt(d, f'{n}', 870, 640, 90, YEL, prog(t, ev(2, 'twenty') - 0.3, 0.2), stroke=6, shadow=True)
    icon(fr, 'pic', 220, 1080, 140 * back(prog(t, ev(2, 'pictures') - 0.3, 0.4)))
    pill(d, 'AGED 4–25 MONTHS', 540, 1240, 44, PURP, DARK, back(prog(t, ev(2, 'looked') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['THE MEMORY', 'CENTER LIT UP'], t, t0=ST[2] + 0.05, colors=[WHITE, MEM])
    icon(fr, 'brain', 540, 760, 400 * back(prog(t, ST[2] + 0.1, 0.4)))
    l = prog(t, ev(3, 'lit') - 0.3, 0.5)
    if l > 0:
        glow(d, 560, 820, 130 * (1 + 0.1 * math.sin(t * 8)), MEM, l)
        d.ellipse([P(535), P(795), P(585), P(845)], fill=(255, 240, 200, int(255 * l)))
    pill(d, 'HIPPOCAMPUS', 540, 1030, 50, MEM, DARK, back(prog(t, ev(3, 'hippocampus') - 0.3, 0.4)))
    s = back(prog(t, ev(3, 'recognize') - 0.3, 0.4))
    icon(fr, 'pic', 360, 1180, 120 * s); txt(d, '→ RECOGNIZED LATER', 640, 1180, 44 * s, GREEN, stroke=4)
def s4(fr, d, t):
    title(d, ['ESPECIALLY', 'AFTER AGE 1'], t, t0=ST[3] + 0.05, colors=[WHITE, YEL])
    base, x0, x1 = 1100, 140, 940
    a = prog(t, ST[3] + 0.1, 0.3)
    d.line([(P(x0), P(base)), (P(x1), P(base))], fill=WHITE + (int(255 * a),), width=P(6))
    for k, h in enumerate([90, 120, 150, 230, 300, 360]):
        s = eo(prog(t, ST[3] + 0.2 + k * 0.12, 0.5)); x = x0 + 70 + k * 130
        col = PURP if k < 3 else MEM
        d.rounded_rectangle([P(x - 45), P(base - h * s), P(x + 45), P(base)], radius=P(10), fill=col + (255,))
    txt(d, '4 MO', x0 + 70, base + 45, 34, WHITE, a, stroke=3); txt(d, '25 MO', x0 + 70 + 5 * 130, base + 45, 34, WHITE, a, stroke=3)
    txt(d, 'ILLUSTRATIVE, NOT REAL DATA', 540, 1290, 28, (190, 200, 230), a, stroke=2)
    o = prog(t, ev(4, 'older') - 0.3, 0.4)
    if o > 0:
        x = x0 + 70 + 2.5 * 130
        d.line([(P(x), P(base + 10)), (P(x), P(650))], fill=YEL + (int(255 * o),), width=P(6))
        icon(fr, 'cake', x, 600, 110 * back(o)); txt(d, '1 YEAR', x, 1200, 50 * back(o), YEL, stroke=4, shadow=True)
def s5(fr, d, t):
    title(d, ['SO WHERE', 'DID THEY GO?'], t, t0=ST[4] + 0.05, colors=[WHITE, YEL])
    fade = prog(t, ev(5, 'where') - 0.3, 1.2)
    for x, y, ph, ic in FLOAT:
        icon(fr, ic, x + 20 * math.sin(t + ph), y + 30 * fade * math.sin(t * 2 + ph) - 120 * fade, 110, alpha=max(0.12, 1 - fade))
    icon(fr, 'mag', 540, 830, 200 * back(prog(t, ev(5, 'question') - 0.3, 0.4)) * (1 + 0.05 * math.sin(t * 4)))
    icon(fr, 'q', 760, 700, 130 * back(prog(t, ev(5, 'went') - 0.3, 0.4)))
def s6(fr, d, t):
    title(d, ['LOCKED', 'AWAY?'], t, t0=ST[5] + 0.05, colors=[WHITE, PURP])
    icon(fr, 'brain', 540, 780, 400 * back(prog(t, ST[5] + 0.1, 0.4)))
    s = back(prog(t, ev(6, 'locked') - 0.3, 0.45))
    icon(fr, 'lock', 540, 800, 180 * s)
    if s > 0: glow(d, 540, 800, 220, PURP, 0.6)
    icon(fr, 'key', 860, 1100, 130 * back(prog(t, ev(6, 'reach') - 0.3, 0.4)))
    pill(d, "STILL IN THERE?", 540, 1230, 48, PURP, DARK, back(prog(t, ev(6, 'still') - 0.3, 0.4)))
def s7(fr, d, t):
    icon(fr, 'baby', 540, 760, 300 * back(prog(t, ST[6] + 0.1, 0.4)))
    frame_corners(d, 260, 520, 820, 1000, prog(t, ST[6] + 0.2, 0.3)); rec(d, 310, 580, t, prog(t, ST[6] + 0.2, 0.3))
    s = back(prog(t, ev(7, 'lost') - 0.3, 0.4))
    txt(d, 'NOT LOST.', 540, 1100, 90 * s, WHITE, stroke=6, shadow=True)
    txt(d, 'JUST LOCKED.', 540, 1200, 80 * s, PURP, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
