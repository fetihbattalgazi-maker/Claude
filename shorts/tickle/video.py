"""LogicCoreLab EN short - Why you can't tickle yourself: sensory prediction cancels self-touch (Blakemore, Wolpert & Frith 1998/2000;
delayed robot touch feels more ticklish). Interactive hook. ~30 s. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('brain', '1f9e0'), ('lol', '1f923'), ('hand', '270b'), ('point', '1f448'), ('pointr', '1f449m'), ('robot', '1f916'), ('timer', '23f1'), ('q', '2753'), ('meh', '1f610')]:
    load_icon(name, code)

EN = {1: "Try to tickle yourself right now. It doesn't work, and your brain is the reason.",
      2: "Every time you move, your brain predicts exactly what you're about to feel.",
      3: "When the touch matches that prediction, your brain turns the feeling down.",
      4: "That's why only a surprise touch from someone else can really tickle you.",
      5: "In one experiment, a robot added a tiny delay to people's own touch, and suddenly it felt ticklish again. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "Try to tickle yourself right now.|It doesn't work, and your brain is the reason."
SUB[2] = "Every time you move, your brain predicts|exactly what you're about to feel."
SUB[3] = "When the touch matches that prediction,|your brain turns the feeling down."
SUB[4] = "That's why only a surprise touch|from someone else can really tickle you."
SUB[5] = "In one experiment, a robot added a tiny delay to people's own touch,|and suddenly it felt ticklish again. Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[5] + D[5] + 0.45
PINK = (244, 114, 182)
def wiggle(fr, x, y, s, t, a=1.0):
    icon(fr, 'point', x + 18 * math.sin(t * 14), y + 10 * math.cos(t * 11), s, alpha=a)
def meter(d, x, y, v, a=1.0, label='TICKLE'):
    A = int(255 * a); w, h = 120, 360
    d.rounded_rectangle([P(x - w / 2), P(y - h), P(x + w / 2), P(y)], radius=P(20), outline=WHITE + (A,), width=P(5))
    hh = (h - 20) * max(0, min(1, v)); col = GREEN if v < 0.4 else (YEL if v < 0.75 else PINK)
    if hh > 2: d.rounded_rectangle([P(x - w / 2 + 10), P(y - 10 - hh), P(x + w / 2 - 10), P(y - 10)], radius=P(12), fill=col + (A,))
    txt(d, label, x, y + 40, 32, WHITE, a, stroke=3)
def s1(fr, d, t):
    title(d, ["YOU CAN'T TICKLE", 'YOURSELF. TRY IT.'], t, sz=72, colors=[WHITE, PINK])
    person(d, 420, 860, 300, CYAN)
    wiggle(fr, 600, 820, 150, t)
    meter(d, 860, 1000, 0.08 + 0.04 * math.sin(t * 5))
    icon(fr, 'meh', 420, 560, 130 * back(prog(t, ev(1, "doesn't") - 0.3, 0.4)))
    icon(fr, 'brain', 860, 500, 120 * back(prog(t, ev(1, 'brain') - 0.3, 0.4)) * (1 + 0.06 * math.sin(t * 6)))
    pill(d, 'BLAME YOUR BRAIN', 540, 1230, 52, YEL, DARK, back(prog(t, ev(1, 'reason') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['YOUR BRAIN', 'PREDICTS IT'], t, t0=ST[1] + 0.05, colors=[WHITE, CYAN])
    icon(fr, 'brain', 540, 700, 300 * back(prog(t, ST[1] + 0.1, 0.4)))
    p = prog(t, ev(2, 'predicts') - 0.3, 0.4)
    if p > 0:
        for k in range(3):
            r = 180 + 60 * k + 30 * ((t * 1.5) % 1.0)
            d.arc([P(540 - r), P(700 - r), P(540 + r), P(700 + r)], 200, 340, fill=CYAN + (int(160 * p * (1 - k * 0.3)),), width=P(6))
    s = back(prog(t, ev(2, 'feel') - 0.3, 0.4))
    d.rounded_rectangle([P(160), P(1000), P(920), P(1130)], radius=P(30), fill=(30, 40, 80, int(230 * min(1, s))), outline=CYAN + (int(255 * min(1, s)),), width=P(4))
    txt(d, 'TOUCH COMING: LEFT SIDE, NOW', 540, 1065, 36 * s, CYAN, stroke=3)
def s3(fr, d, t):
    title(d, ['MATCH =', 'VOLUME DOWN'], t, t0=ST[2] + 0.05, colors=[WHITE, GREEN])
    a = prog(t, ST[2] + 0.1, 0.3)
    for k, (lab, x, col) in enumerate([('PREDICTED', 300, CYAN), ('ACTUAL', 780, PINK)]):
        s = back(prog(t, ST[2] + 0.2 + k * 0.4, 0.4))
        d.rounded_rectangle([P(x - 170), P(560), P(x + 170), P(760)], radius=P(24), fill=(30, 40, 80, int(230 * min(1, s))), outline=col + (int(255 * min(1, s)),), width=P(5))
        icon(fr, 'hand', x, 650, 120 * s); txt(d, lab, x, 800, 38 * s, col, stroke=3)
    m = prog(t, ev(3, 'matches') - 0.3, 0.4)
    txt(d, '=', 540, 660, 110 * back(m), YEL, stroke=6, shadow=True)
    v = 0.9 - 0.8 * eo(prog(t, ev(3, 'down') - 0.4, 0.8))
    meter(d, 540, 1210, v, a, 'FEELING')
def s4(fr, d, t):
    title(d, ['SURPRISE', '= TICKLE'], t, t0=ST[3] + 0.05, colors=[WHITE, PINK])
    person(d, 760, 860, 280, CYAN)
    s = back(prog(t, ev(4, 'surprise') - 0.4, 0.4)); person(d, 280, 880, 240 * s, PINK)
    if s > 0.5: icon(fr, 'pointr', 540 + 18 * math.sin(t * 14), 830, 140)
    l = prog(t, ev(4, 'tickle') - 0.4, 0.4)
    icon(fr, 'lol', 760, 520, 150 * back(l) * (1 + 0.1 * abs(math.sin(t * 9))))
    pill(d, 'NO PREDICTION = FULL TICKLE', 540, 1230, 44, PINK, DARK, back(prog(t, ev(4, 'else') - 0.3, 0.4)))
def s5(fr, d, t):
    title(d, ['ADD A DELAY...', 'IT TICKLES AGAIN'], t, t0=ST[4] + 0.05, sz=72, colors=[WHITE, PINK])
    icon(fr, 'robot', 300, 700, 260 * back(prog(t, ev(5, 'robot') - 0.4, 0.4)))
    s = back(prog(t, ev(5, 'delay') - 0.4, 0.4)); icon(fr, 'timer', 760, 640, 170 * s)
    txt(d, '+0.2 s', 760, 790, 60 * s, YEL, stroke=5, shadow=True)
    v = 0.1 + 0.75 * eo(prog(t, ev(5, 'ticklish') - 0.5, 0.8))
    meter(d, 540, 1230, v, prog(t, ev(5, 'touch') - 0.3, 0.3))
    icon(fr, 'lol', 790, 1050, 130 * back(prog(t, ev(5, 'ticklish') - 0.2, 0.4)))

frame = make_frame([s1, s2, s3, s4, s5], ST, fade_in={1, 2, 3, 4}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
