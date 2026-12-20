"""LogicCoreLab EN short - Hummingbird heart rate can exceed ~1,200 bpm (blue-throated hummingbird ~1,260 bpm, Lasiewski 1967);
human resting ~60-100 (~70). Wingbeats ~50+/s (smaller species up to ~80). Daily sugar intake ~half body weight or more
(Audubon / Smithsonian). Nightly torpor: heart rate as low as ~50 bpm. FAST LOOP FORMAT, mini subscribe pill."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('bird', '1f426'), ('heart', '2764'), ('flower', '1f33a'), ('wing', '1fabd'), ('candy', '1f36c'), ('moon', '1f319'), ('zzz', '1f4a4'), ('honey', '1f36f')]:
    load_icon(name, code)

EN = {1: "A hummingbird's heart can beat more than twelve hundred times a minute.",
      2: "Yours beats about seventy. And its wings can flap fifty times every second, or even more.",
      3: "To fuel all that, it can eat about half its body weight in sugar every single day.",
      4: "And at night, it drops into a deep sleep called torpor, slowing its heart to as low as about fifty beats a minute."}
SUB = dict(EN)
SUB[1] = "A hummingbird's heart can beat|more than 1,200 times a minute."
SUB[2] = "Yours beats about 70.|And its wings can flap 50 times every second, or even more."
SUB[4] = "And at night, it drops into a deep sleep called torpor,|slowing its heart to as low as about 50 beats a minute."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
PINK = (244, 114, 182)

def ecg(d, x0, x1, y, bpm, t, col, amp=70, slow=0.6):
    """Scrolling ECG strip. Real beat spacing in seconds, shown at `slow` x speed so 1,200 bpm stays readable."""
    per = 60.0 / bpm / slow; w = x1 - x0; pts = []
    pxs = 420.0   # pixels per (slowed) second
    for i in range(0, int(w) + 1, 3):
        tt = t - (w - i) / pxs; ph = (tt % per) / per
        v = 0.0
        if per > 0.12:
            if 0.30 < ph < 0.34: v = -0.25
            elif 0.34 < ph < 0.38: v = 1.0
            elif 0.38 < ph < 0.42: v = -0.45
            elif 0.55 < ph < 0.70: v = 0.18 * math.sin((ph - 0.55) / 0.15 * math.pi)
        else:
            v = 1.0 if ph < 0.25 else (-0.45 if ph < 0.45 else 0.0)
        pts.append((P(x0 + i), P(y - v * amp)))
    d.line(pts, fill=col + (255,), width=P(5))
def hbird(fr, x, y, sz):
    """Twemoji bird + a long needle beak drawn in code, so it reads as a hummingbird."""
    d = ImageDraw.Draw(fr, 'RGBA'); k = sz / 230
    d.line([(P(x - 95 * k), P(y - 12 * k)), (P(x - 215 * k), P(y + 2 * k))], fill=(40, 40, 50, 255), width=max(2, P(8 * k)))
    icon(fr, 'bird', x, y, sz)
def beat(t, bpm): ph = (t * bpm / 60.0) % 1.0; return 1 + 0.12 * max(0.0, 1 - ph * 4)
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    title(d, ['ITS HEART BEATS', '1,200 TIMES A MINUTE'], t, sz=74, colors=[WHITE, PINK])
    icon(fr, 'flower', 160, 820, 200)
    bx, by = 600 + 8 * math.sin(t * 9), 760 + 10 * math.sin(t * 5)
    for k in (-1, 1):
        icon(fr, 'wing', bx + 10, by - 70 + k * 12 * math.sin(t * 45), 150, alpha=0.55)
    hbird(fr, bx, by, 230)
    icon(fr, 'heart', 540, 1130, 150 * beat(t, 600))
    n = 1200
    txt(d, f'{n:,} BPM', 540, 1270, 70, YEL, stroke=6, shadow=True)
def s2(fr, d, t):
    title(d, ['YOU VS', 'HUMMINGBIRD'], t, t0=ST[1] + 0.02, colors=[CYAN, PINK])
    for k, (lab, bpm, col, y, ic) in enumerate([('YOU', 70, CYAN, 620, 'heart'), ('HUMMINGBIRD', 1200, PINK, 920, 'bird')]):
        a = prog(t, ST[1] + 0.1 + k * 0.5, 0.4)
        if a <= 0: continue
        d.rounded_rectangle([P(80), P(y - 130), P(1000), P(y + 110)], radius=P(28), fill=(10, 14, 40, int(220 * a)), outline=col + (200,), width=P(4))
        txt(d, f'{lab}  {bpm:,} BPM', 540, y - 92, 42, col, stroke=4)
        ecg(d, 110, 970, y + 20, bpm, t, col)
    s = back(prog(t, ev(2, 'wings') - 0.3, 0.4))
    if s > 0:
        icon(fr, 'wing', 330, 1180 + 14 * math.sin(t * 40), 120 * s)
        pill(d, '50+ WINGBEATS / SEC', 620, 1180, 42, YEL, DARK, s)
def s3(fr, d, t):
    title(d, ['HALF ITS WEIGHT', 'IN SUGAR. DAILY.'], t, t0=ST[2] + 0.02, colors=[YEL, WHITE])
    hbird(fr, 300, 760, 260)
    txt(d, '=', 540, 760, 120, WHITE, stroke=6)
    u = eo(prog(t, ev(3, 'half') - 0.4, 1.4))
    for k in range(int(6 * u + 0.999)):
        icon(fr, 'candy', 720 + (k % 3) * 110, 700 + (k // 3) * 110, 130 * min(1, 6 * u - k))
    txt(d, '× ½', 300, 940, 70, YEL, stroke=5, shadow=True, alpha=u)
    base, w = 1180, 760
    d.rounded_rectangle([P(160), P(base - 40), P(160 + w), P(base + 40)], radius=P(40), outline=(90, 110, 180, 255), width=P(5), fill=(15, 20, 50, 220))
    if u > 0.02: d.rounded_rectangle([P(170), P(base - 30), P(170 + (w - 20) * 0.5 * u), P(base + 30)], radius=P(30), fill=YEL + (255,))
    txt(d, f'{int(50 * u)}% OF BODY WEIGHT', 540, base + 90, 40, WHITE, stroke=4, alpha=u)
def s4(fr, d, t):
    title(d, ['AT NIGHT IT', 'POWERS DOWN'], t, t0=ST[3] + 0.02, colors=[WHITE, CYAN])
    icon(fr, 'moon', 820, 520, 170)
    hbird(fr, 470, 720, 240)
    icon(fr, 'zzz', 640, 590 + 10 * math.sin(t * 2), 110 * back(prog(t, ev(4, 'sleep') - 0.3, 0.4)))
    u = eio(prog(t, ev(4, 'slowing') - 0.3, 2.0)); bpm = 1200 - (1200 - 50) * u
    d.rounded_rectangle([P(80), P(900), P(1000), P(1130)], radius=P(28), fill=(10, 14, 40, 220), outline=CYAN + (200,), width=P(4))
    ecg(d, 110, 970, 1030, max(bpm, 50), t, CYAN)
    txt(d, f'{int(bpm):,} BPM', 540, 1210, 70, YEL, stroke=6, shadow=True)
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
