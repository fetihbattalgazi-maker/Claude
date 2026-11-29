"""LogicCoreLab EN short - Denisovans identified in Xujiayao fossils (northern China) via ancient proteins. 4K vertical,
logo watermark + end card. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('skull', '1f480'), ('bone', '1f9b4'), ('dna', '1f9ec'), ('mag', '1f50d'), ('globe', '1f30f'),
                   ('cabinet', '1f5c4'), ('pin', '1f4cd'), ('q', '2753')]:
    load_icon(name, code)

# EN = exactly what was spoken (timing); SUB = what is shown (correct spelling of Xujiayao).
EN = {1: "A mysterious human species was hiding in a Chinese fossil collection all along.",
      2: "Denisovans were first discovered in two thousand ten, from DNA in a tiny finger bone in a Siberian cave.",
      3: "But we've found very few of their bones.",
      4: "Now scientists pulled eighteen ancient proteins from a skull and jaw found at Shoo-jya-yow, in northern China.",
      5: "One tiny clue gave them away: a single building block in a collagen protein that Neanderthals and modern humans don't have.",
      6: "So these bones, studied for decades, belonged to Denisovans.",
      7: "Our extinct cousins are hiding in plain sight. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[2] = "Denisovans were first discovered in 2010,|from DNA in a tiny finger bone in a Siberian cave."
SUB[4] = "Now scientists pulled 18 ancient proteins|from a skull and jaw found at Xujiayao, in northern China."
SUB[7] = "Our extinct cousins are hiding in plain sight.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
AMB = (245, 180, 80); DEN = (45, 212, 191); NEA = (167, 139, 250); HUM = (96, 165, 250); ROCK = (92, 74, 60)

def s1(fr, d, t):
    title(d, ['A HIDDEN', 'HUMAN SPECIES'], t, colors=[WHITE, AMB])
    icon(fr, 'cabinet', 540, 860, 380)
    icon(fr, 'skull', 540 + 10 * math.sin(t * 5), 700 - 60 * eo(prog(t, 0.4, 0.8)), 190)
    mx = 540 + 200 * math.cos(t * 1.6); my = 760 + 110 * math.sin(t * 2.1)
    icon(fr, 'mag', mx, my, 200)
    icon(fr, 'q', 820, 560, 120 * back(prog(t, 0.8, 0.4)) * (1 + 0.05 * math.sin(t * 6)))
    pill(d, 'IN A FOSSIL COLLECTION', 540, 1130, 46, AMB, DARK, back(prog(t, ev(1, 'fossil') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ['FIRST FOUND', 'IN 2010'], t, t0=ST[1] + 0.05, colors=[WHITE, DEN])
    a = prog(t, ST[1] + 0.1, 0.4); A = int(255 * a)
    d.pieslice([P(190), P(560), P(890), P(1260)], 180, 360, fill=ROCK + (A,))
    d.pieslice([P(320), P(720), P(760), P(1160)], 180, 360, fill=(20, 16, 14, A))
    d.rectangle([P(190), P(908), P(890), P(924)], fill=ROCK + (A,))
    yr = int(1990 + 20 * eo(prog(t, ev(2, 'two') - 0.3, 1.0)))
    txt(d, str(yr), 540, 1180, 90, YEL, a, stroke=5, shadow=True)
    s = back(prog(t, ev(2, 'finger') - 0.3, 0.45))
    icon(fr, 'bone', 540, 860, 120 * s)
    if s > 0:
        for k in range(3):
            r = 70 + ((t * 70 + k * 35) % 105); d.ellipse([P(540 - r), P(860 - r), P(540 + r), P(860 + r)], outline=DEN + (int(200 * (1 - (r - 70) / 105)),), width=P(4))
    icon(fr, 'dna', 830, 700, 150 * back(prog(t, ev(2, 'dna') - 0.3, 0.4)))
    pill(d, 'DENISOVA CAVE, SIBERIA', 540, 1050, 42, DEN, DARK, back(prog(t, ev(2, 'siberian') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['BUT BARELY', 'ANY BONES'], t, t0=ST[2] + 0.05, colors=[WHITE, RED])
    for k in range(12):
        r_, c_ = divmod(k, 4); x = 250 + c_ * 195; y = 560 + r_ * 190
        a = prog(t, ST[2] + 0.1 + k * 0.04, 0.3)
        d.rounded_rectangle([P(x - 80), P(y - 75), P(x + 80), P(y + 75)], radius=P(22), outline=(255, 255, 255, int(90 * a)), width=P(4))
        if k in (1, 6, 11): icon(fr, 'bone', x, y, 110 * back(a))
        elif a > 0: txt(d, '?', x, y, 70, (255, 255, 255), 0.25 * a)
    pill(d, 'ONLY A HANDFUL OF FOSSILS', 540, 1180, 44, RED, WHITE, back(prog(t, ev(3, 'few') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['THE NEW', 'DISCOVERY'], t, t0=ST[3] + 0.05, colors=[WHITE, AMB])
    icon(fr, 'globe', 300, 680, 300 * back(prog(t, ST[3] + 0.1, 0.45)))
    ps = back(prog(t, ev(4, 'found') - 0.2, 0.4))
    icon(fr, 'pin', 340, 560 + 30 * (1 - ps), 110 * ps)
    icon(fr, 'skull', 790, 640, 220 * back(prog(t, ev(4, 'skull') - 0.3, 0.45)))
    n = int(18 * eo(prog(t, ev(4, 'eighteen') - 0.2, 1.4)))
    for k in range(n):
        ang = k / 18 * 6.283 + t * 0.6; x = 790 + 165 * math.cos(ang); y = 640 + 165 * math.sin(ang)
        d.ellipse([P(x - 13), P(y - 13), P(x + 13), P(y + 13)], fill=DEN + (255,))
    txt(d, f'{n} PROTEINS', 790, 880, 52, DEN, prog(t, ev(4, 'eighteen') - 0.2, 0.3), stroke=4)
    pill(d, 'XUJIAYAO, NORTHERN CHINA', 540, 1060, 44, AMB, DARK, ps)
def s5(fr, d, t):
    title(d, ['ONE TINY', 'CLUE'], t, t0=ST[4] + 0.05, colors=[WHITE, YEL])
    rows = [('DENISOVAN', DEN, 560, ST[4] + 0.2), ('NEANDERTHAL', NEA, 790, ev(5, 'neanderthals') - 0.3), ('MODERN HUMAN', HUM, 1020, ev(5, 'modern') - 0.3)]
    hi = prog(t, ev(5, 'single') - 0.2, 0.4)
    for lab, col, y, t0 in rows:
        a = prog(t, t0, 0.35)
        if a <= 0: continue
        txt(d, lab, 120, y - 70, 40, col, a, anchor='lm', stroke=3)
        for k in range(9):
            x = 140 + k * 100; yy = y + 12 * math.sin(t * 2 + k * 0.8)
            if k < 8: d.line([(P(x), P(yy)), (P(x + 100), P(y + 12 * math.sin(t * 2 + (k + 1) * 0.8)))], fill=(255, 255, 255, int(120 * a)), width=P(5))
            odd = k == 4 and lab == 'DENISOVAN' and hi > 0
            c = YEL if odd else col; r = 30 * (1 + 0.35 * hi * (0.8 + 0.2 * math.sin(t * 8))) if odd else 30
            d.ellipse([P(x - r), P(yy - r), P(x + r), P(yy + r)], fill=c + (int(255 * a),), outline=WHITE + (int(200 * a),), width=P(3))
        if lab != 'DENISOVAN' and a > 0.5 and hi > 0:
            d.line([(P(500), P(y - 40)), (P(580), P(y + 40))], fill=RED + (int(255 * a),), width=P(8)); d.line([(P(580), P(y - 40)), (P(500), P(y + 40))], fill=RED + (int(255 * a),), width=P(8))
    pill(d, 'A UNIQUE COLLAGEN VARIANT', 540, 1200, 44, YEL, DARK, back(prog(t, ev(5, 'collagen') - 0.2, 0.4)))
def s6(fr, d, t):
    title(d, ['MYSTERY', 'SOLVED'], t, t0=ST[5] + 0.05, colors=[WHITE, DEN])
    icon(fr, 'skull', 540, 760, 320 * back(prog(t, ST[5] + 0.1, 0.45)))
    sc = prog(t, ev(6, 'denisovans') - 0.3, 0.35); s = 1 + 1.5 * (1 - eo(sc))
    if sc > 0:
        f = font(64 * s); bb = d.textbbox((P(540), P(760)), 'DENISOVAN', font=f, anchor='mm')
        d.rounded_rectangle([bb[0] - P(30), bb[1] - P(22), bb[2] + P(30), bb[3] + P(22)], radius=P(16), outline=DEN + (int(255 * sc),), width=P(9))
        txt(d, 'DENISOVAN', 540, 760, 64 * s, DEN, sc, stroke=4)
    pill(d, 'STUDIED FOR DECADES', 540, 1080, 44, AMB, DARK, back(prog(t, ev(6, 'decades') - 0.3, 0.4)))
def s7(fr, d, t):
    for k, (x, col) in enumerate([(300, HUM), (540, DEN), (780, NEA)]):
        person(d, x, 720, 230 * back(prog(t, ST[6] + 0.05 + k * 0.12, 0.4)), col)
    s = back(prog(t, ev(7, 'hiding') - 0.3, 0.4)); txt(d, 'HIDING IN', 540, 1000, 72 * s, WHITE, stroke=5, shadow=True)
    txt(d, 'PLAIN SIGHT', 540, 1090, 72 * s, DEN, stroke=5, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
