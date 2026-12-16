"""LogicCoreLab EN short - Turmeric for knee osteoarthritis (Cochrane review, Shirinsky et al., Nov 2026): 9 RCTs, 1,245 people,
up to 90 days; pain reduced 0.72 points vs placebo at 3 months (0-10 scale), below the 1.5-point clinically important threshold;
low-certainty evidence; 10 trials set aside after trustworthiness screening.  python3 video.py info|preview|render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from _dshort import sub_pill, hbar, snow, glow
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('root', '1fada'), ('leg', '1f9b5'), ('search', '1f50d'), ('chart', '1f4c9')]: load_icon(name, code)
TUR = (245, 158, 11)
EN = {1: "Turmeric for knee pain? A big new review says it barely helps.",
      2: "Cochrane researchers pooled nine trials, with more than twelve hundred people living with knee arthritis.",
      3: "After three months, turmeric cut pain by less than one point on a ten-point scale. That's too small for most people to even notice.",
      4: "Earlier reviews looked better. But this one set aside ten trials it couldn't fully trust."}
SUB = dict(EN)
SUB[2] = "Cochrane researchers pooled 9 trials,|with more than 1,200 people living with knee arthritis."
SUB[3] = "After 3 months, turmeric cut pain by less than 1 point on a 10-point scale.|That's too small for most people to even notice."
SUB[4] = "Earlier reviews looked better.|But this one set aside 10 trials it couldn't fully trust."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, "audio"), lead=0.1, tail=0.2, end_pad=0.2)
def s1(fr, d, t):
    title(d, ['TURMERIC FOR', 'KNEE PAIN?'], t, colors=[TUR, WHITE])
    glow(fr, 540, 820, 380, TUR, 0.3)
    icon(fr, 'root', 390, 820 + 10 * math.sin(t * 2), 300 * back(prog(t, 0.1, 0.5)))
    icon(fr, 'leg', 700, 820 - 10 * math.sin(t * 2), 300 * back(prog(t, ev(1, 'knee') - 0.3, 0.5)))
    pill(d, 'BARELY HELPS', 540, 1150, 54, RED, WHITE, back(prog(t, ev(1, 'barely') - 0.2, 0.4)))
def s2(fr, d, t):
    lt = t - ST[1]
    title(d, ['THE BIGGEST', 'CHECK YET'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    for k in range(9):
        r, c = divmod(k, 3); s = back(prog(lt, 0.1 + k * 0.08, 0.35))
        x, y = 330 + c * 210, 520 + r * 150
        if s > 0:
            d.rounded_rectangle([P(x - 85 * s), P(y - 60 * s), P(x + 85 * s), P(y + 60 * s)], radius=P(16), fill=(255, 255, 255, 30), outline=CYAN + (220,), width=P(3))
            txt(d, f'TRIAL {k + 1}', x, y, 28, WHITE, s, stroke=2)
    u = prog(t, ev(2, 'twelve') - 0.4, 1.0)
    if u > 0: txt(d, f'{int(1245 * eo(u)):,} PEOPLE', 540, 1040, 84, YEL, stroke=6, shadow=True)
    pill(d, 'COCHRANE REVIEW · 2026', 540, 1160, 38, CYAN, DARK, back(prog(t, ev(2, 'Cochrane') - 0.1, 0.4)))
def s3(fr, d, t):
    title(d, ['PAIN RELIEF', 'ON A 0-10 SCALE'], t, t0=ST[2] + 0.02, colors=[WHITE, TUR])
    x0, x1, y = 120, 960, 760; seg = (x1 - x0) / 10
    a = prog(t, ST[2] + 0.1, 0.4)
    for k in range(11):
        txt(d, str(k), x0 + k * seg, y + 90, 34, GRAY, a, stroke=2)
        d.line([(P(x0 + k * seg), P(y + 40)), (P(x0 + k * seg), P(y + 56))], fill=(200, 200, 220, int(200 * a)), width=P(3))
    d.rounded_rectangle([P(x0), P(y - 36), P(x1), P(y + 36)], radius=P(36), fill=(255, 255, 255, int(28 * a)))
    u = eo(prog(t, ev(3, 'less') - 0.4, 1.0))
    if u > 0:
        d.rounded_rectangle([P(x0), P(y - 36), P(x0 + max(72, seg * 0.72 * u)), P(y + 36)], radius=P(36), fill=TUR + (240,))
        txt(d, f'-{0.72 * u:.2f}', x0 + seg * 0.72 * u + 90, y - 100, 64, TUR, stroke=5)
    v = prog(t, ev(3, 'notice') - 0.6, 0.5)
    if v > 0:
        xx = x0 + seg * 1.5
        d.line([(P(xx), P(y - 70)), (P(xx), P(y + 70))], fill=GREEN + (int(255 * v),), width=P(6))
        txt(d, 'NOTICEABLE: 1.5', xx + 20, y + 170, 40, GREEN, v, anchor='lm', stroke=3)
    pill(d, 'TOO SMALL TO FEEL', 540, 1180, 48, RED, WHITE, back(prog(t, ev(3, 'small') - 0.3, 0.4)))
def s4(fr, d, t):
    lt = t - ST[3]
    title(d, ['10 TRIALS', 'SET ASIDE'], t, t0=ST[3] + 0.02, colors=[RED, WHITE])
    cut = prog(t, ev(4, 'aside') - 0.3, 0.6)
    for k in range(19):
        r, c = divmod(k, 5); x, y = 220 + c * 160, 500 + r * 150; s = back(prog(lt, 0.05 + k * 0.03, 0.3))
        bad = k >= 9
        if s <= 0: continue
        col = (RED if bad and cut > 0 else CYAN)
        al = 0.35 if bad and cut > 0.5 else 1.0
        d.rounded_rectangle([P(x - 62 * s), P(y - 52 * s), P(x + 62 * s), P(y + 52 * s)], radius=P(14), fill=(255, 255, 255, int(30 * al)), outline=col + (int(230 * al),), width=P(3))
        if bad and cut > 0:
            e = cut; d.line([(P(x - 40), P(y - 32)), (P(x - 40 + 80 * e), P(y - 32 + 64 * e))], fill=RED + (255,), width=P(7))
            d.line([(P(x + 40), P(y - 32)), (P(x + 40 - 80 * e), P(y - 32 + 64 * e))], fill=RED + (255,), width=P(7))
    pill(d, 'TRUSTWORTHINESS CHECK', 540, 1150, 40, YEL, DARK, back(prog(t, ev(4, 'trust') - 0.3, 0.4)))
    sub_pill(d, t, T[4], TOTAL)
frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang="en"))
if __name__ == "__main__":
    if sys.argv[1] == "info": print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
