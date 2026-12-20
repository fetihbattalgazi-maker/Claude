"""LogicCoreLab EN short - You're taller in the morning: spinal discs compress by day (~1-2 cm), rehydrate lying down;
astronauts grow up to ~3% (~5 cm) in microgravity (NASA). FAST LOOP FORMAT ~22 s, mini subscribe pill instead of end card.
python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('sun', '2600'), ('moon', '1f319'), ('bed', '1f6cc'), ('drop', '1f4a7'), ('astro', '1f468-200d-1f680'), ('ruler', '1f4cf'), ('earth', '1f30d')]:
    load_icon(name, code)

EN = {1: "You are taller right now than you'll be tonight.",
      2: "During the day, gravity squeezes the soft discs between the bones of your spine, and you shrink by about one to two centimeters.",
      3: "When you lie down to sleep, they soak up fluid and expand again.",
      4: "In space, with no gravity, astronauts can grow up to about five centimeters. So measure yourself tomorrow morning, because..."}
SUB = dict(EN)
SUB[2] = "During the day, gravity squeezes the soft discs between the bones of your spine,|and you shrink by about 1 to 2 cm."
SUB[4] = "In space, with no gravity, astronauts can grow up to about 5 cm.|So measure yourself tomorrow morning, because..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
BONE = (241, 232, 214); DISC = (96, 165, 250)

def sub_pill(fr, d, t):
    """mini subscribe nudge during the last line (no end card -> keeps the loop)"""
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def spine(d, cx, base, disc_h, n=6, vh=64, w=150, a=1.0, horiz=False):
    A = int(255 * a); pos = base
    for k in range(n):
        if horiz:
            d.rounded_rectangle([P(pos), P(cx - w / 2), P(pos + vh), P(cx + w / 2)], radius=P(14), fill=BONE + (A,), outline=(180, 160, 130, A), width=P(3))
            pos += vh
            if k < n - 1:
                d.rounded_rectangle([P(pos + 2), P(cx - w * 0.42), P(pos + disc_h - 2), P(cx + w * 0.42)], radius=P(10), fill=DISC + (A,)); pos += disc_h
        else:
            d.rounded_rectangle([P(cx - w / 2), P(pos - vh), P(cx + w / 2), P(pos)], radius=P(14), fill=BONE + (A,), outline=(180, 160, 130, A), width=P(3))
            pos -= vh
            if k < n - 1:
                d.rounded_rectangle([P(cx - w * 0.42), P(pos - disc_h + 2), P(cx + w * 0.42), P(pos - 2)], radius=P(10), fill=DISC + (A,)); pos -= disc_h
    return pos
def tall(d, x, foot, h, col, a=1.0):
    person(d, x, foot - h * 0.5, h, col, a)
def s1(fr, d, t):
    title(d, ["YOU'RE TALLER", 'RIGHT NOW'], t, sz=86, colors=[WHITE, YEL])
    foot = 1220; hm, hn = 560, 560 - 70 * eio(prog(t, 0.2, 1.2))
    for x, h, col, ic in [(330, hm, CYAN, 'sun'), (750, hn, (167, 139, 250), 'moon')]:
        d.ellipse([P(x - 150), P(foot - 20), P(x + 150), P(foot + 20)], fill=(0, 0, 0, 90))
        person(d, x, foot - h * 0.47, h, col)
        icon(fr, ic, x, foot - h * 1.0 - 30, 110)
    yt, yb = foot - hm * 0.97, foot - hn * 0.97
    for y, c in [(yt, YEL), (yb, RED)]:
        for xx in range(120, 960, 36): d.line([(P(xx), P(y)), (P(xx + 18), P(y))], fill=c + (230,), width=P(5))
    txt(d, 'MORNING', 330, 1290, 44, YEL, stroke=4); txt(d, 'NIGHT', 750, 1290, 44, (167, 139, 250), stroke=4)
    s = back(prog(t, ev(1, 'tonight') - 0.3, 0.4))
    pill(d, '-1 TO 2 CM', 950, (yt + yb) / 2, 34, RED, WHITE, s)
def s2(fr, d, t):
    title(d, ['GRAVITY SQUEEZES', 'YOUR SPINE'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    sq = eio(prog(t, ev(2, 'squeezes') - 0.3, 1.6))
    top = spine(d, 540, 1230, 34 - 20 * sq, a=prog(t, ST[1] + 0.05, 0.3))
    ar = prog(t, ev(2, 'gravity') - 0.3, 0.4)
    if ar > 0:
        y0 = top - 210 + 25 * math.sin(t * 6)
        d.rectangle([P(510), P(y0), P(570), P(y0 + 110)], fill=RED + (int(255 * ar),))
        d.polygon([(P(460), P(y0 + 110)), (P(620), P(y0 + 110)), (P(540), P(y0 + 180))], fill=RED + (int(255 * ar),))
        txt(d, 'GRAVITY', 760, y0 + 90, 46, RED, ar, stroke=4)
    s = back(prog(t, ev(2, 'discs') - 0.3, 0.4))
    d.line([(P(640), P(1000)), (P(800), P(930))], fill=DISC + (int(255 * min(1, s)),), width=P(5))
    txt(d, 'SOFT DISCS', 860, 900, 40 * s, DISC, stroke=4)
    pill(d, 'YOU SHRINK 1-2 CM', 540, 1320, 48, YEL, DARK, back(prog(t, ev(2, 'shrink') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['SLEEP RESETS IT'], t, t0=ST[2] + 0.02, colors=[GREEN])
    icon(fr, 'bed', 540, 600, 260 * back(prog(t, ST[2] + 0.05, 0.4)))
    ex = eo(prog(t, ev(3, 'soak') - 0.3, 1.6))
    spine(d, 1000, 150, 14 + 22 * ex, a=prog(t, ST[2] + 0.1, 0.3), horiz=True)
    for k in range(5):
        u = prog(t, ev(3, 'fluid') - 0.6 + k * 0.15, 0.6)
        if 0 < u < 1: icon(fr, 'drop', 250 + k * 150, 820 + 160 * eio(u), 80 * (1 - u * 0.5))
    pill(d, 'DISCS REFILL WITH FLUID', 540, 1200, 44, CYAN, DARK, back(prog(t, ev(3, 'expand') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['ASTRONAUTS', 'GROW ~5 CM'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    icon(fr, 'earth', 860, 1150, 220)
    a = back(prog(t, ST[3] + 0.1, 0.4))
    icon(fr, 'astro', 430, 760 + 25 * math.sin(t * 2), 330 * a)
    g = eio(prog(t, ev(4, 'grow') - 0.3, 1.0))
    x = 700; yb = 960; h = 220 + 50 * g
    d.rectangle([P(x - 18), P(yb - h), P(x + 18), P(yb)], fill=YEL + (int(255 * min(1, a)),))
    txt(d, f'+{5 * g:.0f} CM', x + 130, yb - h, 54, YEL, min(1, a) * prog(t, ev(4, 'grow') - 0.3, 0.3), stroke=5, shadow=True)
    m = back(prog(t, ev(4, 'measure') - 0.3, 0.4))
    icon(fr, 'ruler', 250, 1150, 150 * m)
    pill(d, 'MEASURE YOURSELF TOMORROW', 540, 1240, 40, GREEN, DARK, m * (1 + 0.04 * math.sin(t * 6)))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
