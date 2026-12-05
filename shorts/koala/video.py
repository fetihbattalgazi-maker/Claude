"""LogicCoreLab EN short - Koala fingerprints are nearly indistinguishable from human ones (Henneberg, Lambert & Leigh, Nature 1996).
Short (~30 s). Hook withholds the animal. 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('koala', '1f428'), ('mag', '1f50e'), ('cop', '1f46e'), ('siren', '1f6a8'), ('hand', '1f590'), ('leaf', '1f33f'), ('q', '2753'), ('tree', '1f333')]:
    load_icon(name, code)

EN = {1: "There's an animal whose fingerprints are so similar to ours, they could confuse a crime scene.",
      2: "It's the koala.",
      3: "Under a microscope, koala fingerprints have the same loops and swirls as human ones.",
      4: "And we're not closely related at all. Our last common ancestor lived well over a hundred million years ago.",
      5: "Scientists think both of us evolved them for the same reason: a better grip and a finer sense of touch. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[1] = "There's an animal whose fingerprints are so similar to ours,|they could confuse a crime scene."
SUB[3] = "Under a microscope, koala fingerprints have|the same loops and swirls as human ones."
SUB[4] = "And we're not closely related at all. Our last common ancestor|lived well over 100 million years ago."
SUB[5] = "Scientists think both of us evolved them for the same reason:|a better grip and a finer sense of touch. Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[5] + D[5] + 0.45
INK = (148, 163, 184); EUC = (74, 222, 128)
def print_(d, cx, cy, s, seed, a=1.0, col=INK, reveal=1.0):
    """drawn fingerprint: noisy concentric loops"""
    rr = random.Random(seed); A = int(255 * a); n = int(13 * reveal)
    ph = [rr.uniform(0, 6.28) for _ in range(4)]
    for k in range(1, n + 1):
        rx = s * k / 13; ry = rx * 1.3
        pts = []
        for j in range(0, 64):
            th = j / 64 * 6.283
            w = 1 + 0.06 * math.sin(3 * th + ph[0] + k * 0.4) + 0.04 * math.sin(5 * th + ph[1])
            pts.append((P(cx + rx * w * math.cos(th)), P(cy + ry * w * math.sin(th) + (k * 3 if seed % 2 else -k * 2))))
        gap = 6 + (k * 7 + seed) % 10
        d.line(pts[gap:] , fill=col + (A,), width=P(5))
def tape(d, x, y, w, a=1.0):
    A = int(255 * a)
    for k in range(int(w / 60)):
        x0 = x - w / 2 + k * 60
        d.polygon([(P(x0), P(y - 18)), (P(x0 + 30), P(y - 18)), (P(x0 + 50), P(y + 18)), (P(x0 + 20), P(y + 18))], fill=YEL + (A,))
    d.rectangle([P(x - w / 2), P(y - 18), P(x + w / 2), P(y + 18)], outline=YEL + (A,), width=P(3))
def s1(fr, d, t):
    title(d, ['THIS ANIMAL HAS', 'YOUR FINGERPRINTS'], t, sz=72, colors=[WHITE, YEL])
    tape(d, 540, 470, 1100, 1.0)
    print_(d, 300, 800, 150, 1, 1, INK, 1.0)
    print_(d, 780, 800, 150, 2, 1, INK, 1.0)
    txt(d, 'HUMAN', 300, 1080, 44, WHITE, 1, stroke=3)
    txt(d, '???', 780, 1080, 54, YEL, 1, stroke=4)
    icon(fr, 'siren', 540, 640, 120 * back(prog(t, ev(1, 'crime') - 0.3, 0.4)) * (1 + 0.1 * abs(math.sin(t * 8))))
    pill(d, 'WHICH ANIMAL?', 540, 1260, 52, YEL, DARK, back(prog(t, ev(1, 'scene') - 0.3, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['THE', 'KOALA'], t, t0=ST[1] + 0.05, colors=[WHITE, EUC])
    u = prog(t, ev(2, 'koala') - 0.3, 0.35); fl = 1 - u
    icon(fr, 'tree', 540, 900, 520 * back(prog(t, ST[1] + 0.05, 0.4)))
    icon(fr, 'koala', 540, 820, 360 * back(u) if u > 0 else 0)
    if 0 < fl < 1: d.ellipse([P(240), P(520), P(840), P(1120)], fill=(255, 255, 255, int(110 * fl)))
    icon(fr, 'leaf', 830, 600, 120 * back(prog(t, ev(2, 'koala'), 0.4)))
def s3(fr, d, t):
    title(d, ['SAME LOOPS,', 'SAME SWIRLS'], t, t0=ST[2] + 0.05, colors=[WHITE, YEL])
    a = prog(t, ST[2] + 0.1, 0.3)
    print_(d, 290, 790, 150, 5, a, INK); print_(d, 790, 790, 150, 5, a, INK)
    icon(fr, 'hand', 300, 1140, 120 * back(prog(t, ST[2] + 0.2, 0.4))); icon(fr, 'koala', 780, 1140, 120 * back(prog(t, ST[2] + 0.4, 0.4)))
    m = prog(t, ev(3, 'microscope') - 0.3, 1.8)
    mx = 300 + 480 * eio(m); icon(fr, 'mag', mx, 760, 260 * back(prog(t, ev(3, 'microscope') - 0.3, 0.4)))
    s = back(prog(t, ev(3, 'same') - 0.3, 0.4)); txt(d, '=', 540, 800, 120 * s, YEL, stroke=6, shadow=True)
def s4(fr, d, t):
    title(d, ['NOT EVEN', 'CLOSE RELATIVES'], t, t0=ST[3] + 0.05, colors=[WHITE, RED])
    # simple tree of life: split > 100 Mya
    a = prog(t, ST[3] + 0.1, 0.4); A = int(255 * a)
    bx, by, top = 540, 1150, 620
    d.line([(P(bx), P(by)), (P(bx), P(950))], fill=WHITE + (A,), width=P(10))
    g = eo(prog(t, ST[3] + 0.4, 0.9))
    d.line([(P(bx), P(950)), (P(bx - 260 * g), P(950 - 300 * g))], fill=CYAN + (A,), width=P(10))
    d.line([(P(bx), P(950)), (P(bx + 260 * g), P(950 - 300 * g))], fill=EUC + (A,), width=P(10))
    person(d, bx - 260, 560, 130 * g, CYAN); icon(fr, 'koala', bx + 260, 560, 160 * g)
    d.ellipse([P(bx - 22), P(950 - 22), P(bx + 22), P(950 + 22)], fill=YEL + (A,))
    s = back(prog(t, ev(4, 'hundred') - 0.3, 0.45))
    txt(d, '100+ MILLION YEARS', 540, 1080, 62 * s, YEL, stroke=5, shadow=True)
    pill(d, 'LAST COMMON ANCESTOR', 540, 1200, 42, WHITE, DARK, back(prog(t, ev(4, 'ancestor') - 0.3, 0.4)))
def s5(fr, d, t):
    title(d, ['SAME REASON:', 'GRIP & TOUCH'], t, t0=ST[4] + 0.05, colors=[WHITE, EUC])
    icon(fr, 'koala', 360, 760, 260 * back(prog(t, ST[4] + 0.1, 0.4)))
    icon(fr, 'leaf', 560, 640 + 10 * math.sin(t * 3), 130 * back(prog(t, ev(5, 'reason') - 0.3, 0.4)))
    icon(fr, 'hand', 760, 760, 240 * back(prog(t, ev(5, 'grip') - 0.1, 0.4)))
    pill(d, 'CONVERGENT EVOLUTION', 540, 1060, 48, YEL, DARK, back(prog(t, ev(5, 'evolved') - 0.3, 0.4)))

frame = make_frame([s1, s2, s3, s4, s5], ST, fade_in={1, 2, 3, 4}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
