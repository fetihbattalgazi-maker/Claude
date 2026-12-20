"""LogicCoreLab EN short - Cats can't taste sweet. The sweet receptor is a T1R2+T1R3 dimer; in cats the Tas1r2 gene is an
unexpressed pseudogene (Li et al., PLoS Genetics 2005), also found in tigers and cheetahs. Obligate carnivores lost the need.
FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('cat', '1f431'), ('candy', '1f36c'), ('cake', '1f9c1'), ('dna', '1f9ec'), ('tiger', '1f42f'), ('meat', '1f969'), ('no', '274c'), ('think', '1f914'), ('tongue', '1f445')]:
    load_icon(name, code)

EN = {1: "Your cat can't taste sweet things at all.",
      2: "Cats are missing a working copy of the gene that builds one half of the sweet taste receptor.",
      3: "So sugar simply tastes like nothing to them. Tigers and cheetahs have the same broken gene.",
      4: "As strict meat eaters, they never needed it. So over millions of years, sweet just switched off."}
SUB = dict(EN)
SUB[2] = "Cats are missing a working copy of the gene|that builds one half of the sweet taste receptor."
SUB[3] = "So sugar simply tastes like nothing to them.|Tigers and cheetahs have the same broken gene."
SUB[4] = "As strict meat eaters, they never needed it.|So over millions of years, sweet just switched off."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
PINK = (244, 114, 182)

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def receptor(d, cx, cy, broken, t):
    """Sweet receptor = two halves (T1R2 + T1R3). broken in 0..1 greys out and cracks the T1R2 half."""
    for k, (lab, col) in enumerate([('T1R2', PINK), ('T1R3', CYAN)]):
        x = cx - 120 + k * 240
        c = col if k == 1 else tuple(int(col[j] * (1 - broken) + 90 * broken) for j in range(3))
        d.rounded_rectangle([P(x - 100), P(cy - 180), P(x + 100), P(cy + 180)], radius=P(60), fill=c + (255,), outline=WHITE + (255,), width=P(6))
        txt(d, lab, x, cy, 52, DARK)
    if broken > 0:
        x = cx - 120; pts = [(x - 70, cy - 150), (x - 10, cy - 60), (x - 50, cy + 10), (x + 20, cy + 80), (x - 20, cy + 160)]
        d.line([(P(a), P(b)) for a, b in pts], fill=(30, 30, 40, int(255 * broken)), width=P(10))
def s1(fr, d, t):
    title(d, ["YOUR CAT CAN'T", 'TASTE SWEET'], t, colors=[WHITE, PINK])
    icon(fr, 'cat', 360, 800, 360 * (1 + 0.02 * math.sin(t * 3)))
    icon(fr, 'cake', 800, 760, 230)
    icon(fr, 'no', 800, 760, 260 * back(prog(t, 0.15, 0.4)), alpha=0.9)
    icon(fr, 'think', 520, 560, 120 * back(prog(t, 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['ONE HALF OF THE', 'RECEPTOR IS BROKEN'], t, t0=ST[1] + 0.02, sz=74, colors=[WHITE, RED])
    icon(fr, 'dna', 160, 600, 150)
    b = eo(prog(t, ev(2, 'missing') - 0.2, 0.8))
    receptor(d, 540, 820, b, t)
    txt(d, 'SWEET RECEPTOR', 540, 590, 44, YEL, stroke=4)
    pill(d, 'GENE Tas1r2: BROKEN', 420, 1100, 42, RED, WHITE, back(prog(t, ev(2, 'gene') - 0.2, 0.4)))
def s3(fr, d, t):
    title(d, ['SUGAR TASTES', 'LIKE NOTHING'], t, t0=ST[2] + 0.02, colors=[YEL, WHITE])
    icon(fr, 'candy', 260, 700, 190)
    txt(d, '→', 450, 700, 110, WHITE, stroke=5)
    icon(fr, 'cat', 660, 700, 230)
    txt(d, '...', 860, 640, 110, WHITE, stroke=5, alpha=0.5 + 0.5 * math.sin(t * 5))
    s = back(prog(t, ev(3, 'tigers') - 0.3, 0.4))
    icon(fr, 'tiger', 540, 1010, 220 * s)
    pill(d, 'TIGERS & CHEETAHS TOO', 540, 1200, 44, YEL, DARK, s)
def s4(fr, d, t):
    title(d, ['MEAT EATERS', 'NEVER NEEDED IT'], t, t0=ST[3] + 0.02, colors=[RED, WHITE])
    icon(fr, 'cat', 330, 720, 280); icon(fr, 'meat', 760, 720, 230)
    u = eio(prog(t, ev(4, 'switched') - 0.4, 0.6))
    cx, cy = 540, 1030
    d.rounded_rectangle([P(cx - 150), P(cy - 70), P(cx + 150), P(cy + 70)], radius=P(70), fill=(tuple(int(GREEN[j] * (1 - u) + 90 * u) for j in range(3))) + (255,))
    kx = cx + 80 - 160 * u
    d.ellipse([P(kx - 58), P(cy - 58), P(kx + 58), P(cy + 58)], fill=WHITE + (255,))
    txt(d, 'SWEET: ' + ('OFF' if u > 0.5 else 'ON'), 540, 1150, 46, WHITE, stroke=4)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
