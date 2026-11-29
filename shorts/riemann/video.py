"""LogicCoreLab EN short - AI-assisted Riemann Hypothesis proof (Nov 2026). 4K vertical, English VO + English subs.
python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('robot', '1f916'), ('money', '1f4b0'), ('scroll', '1f4dc'), ('prof', '1f9d1-200d-1f3eb'), ('think', '1f914')]:
    load_icon(name, code)

EN = {1: "A math problem that stumped geniuses for one hundred sixty-seven years may finally be solved, with help from AI.",
      2: "It's the Riemann Hypothesis, about the hidden pattern behind prime numbers.",
      3: "It's so famous there's a one million dollar prize for solving it.",
      4: "On November twentieth, mathematician Levent Alpoge released a proof built with an unreleased Claude AI model.",
      5: "Computer proof checkers verified every single step.",
      6: "But the AI's full explanation is reportedly over two hundred fifty thousand pages long.",
      7: "So the math checks out, but humans still have to understand why. Follow LogicCoreLab."}
SUB = dict(EN); SUB[7] = "So the math checks out, but humans still have to understand why.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4, 5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=0.6)
PRIMES = {p for p in range(2, 101) if all(p % k for k in range(2, int(p ** 0.5) + 1))}

def check(d, x, y, s, col=GREEN, a=1.0):
    d.line([(P(x - 18 * s), P(y)), (P(x - 4 * s), P(y + 15 * s)), (P(x + 22 * s), P(y - 16 * s))], fill=col + (int(255 * a),), width=P(7 * s), joint='curve')
def s1(fr, d, t):
    title(d, ['167-YEAR-OLD', 'MATH MYSTERY'], t, colors=[YEL, WHITE])
    c = eo(prog(t, 0.2, 1.6)); yr = int(1859 + (2026 - 1859) * c)
    txt(d, str(yr), 540, 760, 230, WHITE, stroke=8, shadow=True)
    txt(d, '1859', 540, 610, 46, GRAY, min(1, t * 2), stroke=2)
    tw = ev(1, 'with help') - 0.1
    if t < tw + 0.1: txt(d, '?', 540, 1060, 220 * (0.95 + 0.05 * pulse(t, 2)), WHITE, 1 - prog(t, tw - 0.1, 0.2), stroke=8, shadow=True)
    icon(fr, 'robot', 540, 1060, 230 * back(prog(t, tw, 0.45)))
    pill(d, 'SOLVED WITH AI?', 540, 1240, 54, CYAN, DARK, back(prog(t, ev(1, 'with help'), 0.4)))
def s2(fr, d, t):
    title(d, ['RIEMANN', 'HYPOTHESIS'], t, t0=ST[1] + 0.05, colors=[WHITE, CYAN])
    x0, y0, cs = 135, 480, 90
    pr = prog(t, ev(2, 'prime') - 0.6, 1.6)
    for n in range(1, 101):
        r_, c_ = divmod(n - 1, 10); x = x0 + c_ * cs; y = y0 + r_ * 70
        on = n in PRIMES and pr * 100 >= n
        a = prog(t, ST[1] + 0.05 + n * 0.006, 0.2)
        if a <= 0: continue
        if on:
            d.rounded_rectangle([P(x - 38), P(y - 28), P(x + 38), P(y + 28)], radius=P(12), fill=YEL + (int(255 * a),))
        txt(d, str(n), x, y, 34, DARK if on else (120, 130, 160), a)
    pill(d, 'THE PATTERN OF PRIMES', 540, 1250, 46, YEL, DARK, back(prog(t, ev(2, 'pattern') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['A MILLION', 'DOLLAR PRIZE'], t, t0=ST[2] + 0.05, colors=[WHITE, GREEN])
    icon(fr, 'money', 540, 780, 360 * back(prog(t, ST[2] + 0.1, 0.5)) * (0.96 + 0.04 * pulse(t, 2)))
    c = eo(prog(t, ev(3, 'million') - 0.3, 1.0))
    if c > 0: txt(d, f'${int(1e6 * c):,}', 540, 1080, 110, GREEN, stroke=6, shadow=True)
    pill(d, 'MILLENNIUM PRIZE PROBLEM', 540, 1220, 40, WHITE, DARK, back(prog(t, ev(3, 'prize') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['THE PROOF'], t, t0=ST[3] + 0.05, colors=[YEL])
    pill(d, 'NOV 20, 2026', 540, 430, 44, GOLD, DARK, back(prog(t, ev(4, 'november') - 0.1, 0.4)))
    sp = back(prog(t, ev(4, 'mathematician') - 0.1, 0.45)); sr = back(prog(t, ev(4, 'claude') - 0.3, 0.45))
    icon(fr, 'prof', 330, 640, 220 * sp); txt(d, '+', 540, 640, 110 * sr, WHITE, stroke=5); icon(fr, 'robot', 750, 640, 220 * sr)
    tv = T[5]
    if t > tv - 0.2:
        x0, y0 = 160, 820
        for k in range(7):
            a = prog(t, tv + k * 0.25, 0.2)
            if a <= 0: continue
            y = y0 + k * 62; w = 380 + 180 * math.sin(k * 2.1) ** 2
            d.rounded_rectangle([P(x0), P(y - 16), P(x0 + w), P(y + 16)], radius=P(8), fill=(140, 160, 210, int(120 * a)))
            check(d, 900, y, 1.1 * back(prog(t, tv + k * 0.25 + 0.1, 0.25)))
        pill(d, 'VERIFIED BY PROOF CHECKERS', 540, 1300, 40, GREEN, DARK, back(prog(t, tv + 1.9, 0.4)))
def s5(fr, d, t):
    title(d, ['250,000', 'PAGES'], t, t0=ST[4] + 0.05, colors=[YEL, WHITE])
    h = eo(prog(t, T[6], D[6] * 0.9)); base = 1180
    n = int(40 * h)
    for k in range(n):
        y = base - k * 14; off = 8 * math.sin(k * 1.7)
        d.rounded_rectangle([P(330 + off), P(y - 10), P(750 + off), P(y + 4)], radius=P(3), fill=(245, 240, 225, 255), outline=(170, 160, 140, 255), width=P(2))
    c = int(250000 * h)
    if h > 0: txt(d, f'{c:,}', 540, base - n * 14 - 80, 90, YEL, stroke=5, shadow=True)
    icon(fr, 'think', 880, 1100, 140 * back(prog(t, ev(6, 'long') - 0.2, 0.4)))
def s6(fr, d, t):
    title(d, ['NOW THE HARD', 'PART'], t, t0=ST[5] + 0.05, colors=[WHITE, CYAN])
    a = back(prog(t, ev(7, 'checks') - 0.2, 0.4)); b = back(prog(t, ev(7, 'humans') - 0.2, 0.4))
    if a > 0:
        d.rounded_rectangle([P(150), P(560), P(930), P(700)], radius=P(30), fill=(255, 255, 255, 24), outline=GREEN + (255,), width=P(5))
        txt(d, 'MATH', 200, 630, 60 * a, GREEN, anchor='lm', stroke=3); check(d, 860, 630, 1.6 * a)
    if b > 0:
        d.rounded_rectangle([P(150), P(760), P(930), P(900)], radius=P(30), fill=(255, 255, 255, 24), outline=YEL + (255,), width=P(5))
        txt(d, 'UNDERSTANDING', 200, 830, 60 * b, YEL, anchor='lm', stroke=3); txt(d, '?', 860, 830, 100 * b, YEL, stroke=4)
    tb = ev(7, 'follow') - 0.1
    s = back(prog(t, tb, 0.4)); txt(d, 'LogicCoreLab', 540, 1060, 100 * s, CYAN, stroke=5, shadow=True)
    pill(d, 'FOLLOW FOR MORE', 540, 1190, 46, YEL, DARK, back(prog(t, tb + 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))

frame = make_frame([s1, s2, s3, s4, s5, s6], ST, fade_in={1, 2, 3, 4, 5}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
