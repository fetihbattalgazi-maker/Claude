"""LogicCoreLab EN short - Stomach acid (HCl, pH ~1.5-3.5) can dissolve metals such as zinc (swallowed post-1982 US pennies
corrode in the stomach). The stomach protects itself with a bicarbonate-rich mucus layer, and its surface epithelial
cells are renewed every ~3-5 days. FAST LOOP FORMAT, mini subscribe pill.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
from PIL import ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('cal', '1f4c5'), ('cycle', '1f504'), ('warn', '26a0'), ('tube', '1f9ea')]:
    load_icon(name, code)

EN = {1: "Your stomach acid is strong enough to dissolve some metals.",
      2: "So why doesn't it digest your stomach?",
      3: "Your stomach coats itself in thick mucus, and keeps replacing its inner lining.",
      4: "Its surface cells are renewed every few days. You basically grow a fresh stomach lining, again and again, your whole life."}
SUB = dict(EN)
SUB[4] = "Its surface cells are renewed every few days.|You basically grow a fresh stomach lining,|again and again, your whole life."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
WALL = (236, 120, 140); WALL2 = (180, 60, 90); CAV = (90, 20, 40); ACID = (190, 235, 60); MUC = (230, 245, 255)
CTRL = [(60, -330, 34), (45, -220, 50), (-40, -110, 130), (-110, 20, 165), (-40, 160, 150), (110, 150, 115), (200, 70, 72), (260, 0, 46)]
def _spline(n=90):
    out = []
    for k in range(n):
        u = k / (n - 1) * (len(CTRL) - 1); i = min(int(u), len(CTRL) - 2); f = u - i
        p0, p1 = CTRL[max(i - 1, 0)], CTRL[i]; p2, p3 = CTRL[i + 1], CTRL[min(i + 2, len(CTRL) - 1)]
        out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * f + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * f * f + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * f ** 3) for j in range(3)))
    return out
PATH = _spline()
def stomach(fr, cx, cy, sc, t, acid=0.55, mucus=0.0, cells=0.0, cell_t=0.0, shake=0.0):
    d = ImageDraw.Draw(fr, 'RGBA')
    cx += shake * math.sin(t * 40) * 6
    for off, col in [(12, WALL2), (0, WALL)]:
        for x, y, r in PATH:
            R = (r + off) * sc; d.ellipse([P(cx + x * sc - R), P(cy + y * sc - R), P(cx + x * sc + R), P(cy + y * sc + R)], fill=col + (255,))
    if mucus > 0:
        for x, y, r in PATH:
            R = (r - 24 + 18 * mucus) * sc
            if R > 2: d.ellipse([P(cx + x * sc - R), P(cy + y * sc - R), P(cx + x * sc + R), P(cy + y * sc + R)], fill=MUC + (int(230 * min(1, mucus * 1.5)),))
    m = Image.new('L', fr.size, 0); md = ImageDraw.Draw(m)
    for x, y, r in PATH:
        R = (r - 32 - 14 * mucus) * sc
        if R > 2: md.ellipse([P(cx + x * sc - R), P(cy + y * sc - R), P(cx + x * sc + R), P(cy + y * sc + R)], fill=255)
    fr.paste(CAV, (0, 0), m)
    if acid > 0:
        lvl = cy + (180 - 330 * acid) * sc
        r_ = Image.new('L', fr.size, 0); rd = ImageDraw.Draw(r_)
        pts = [(P(x), P(lvl + 8 * sc * math.sin(x / 40 + t * 3))) for x in range(0, 1081, 20)]
        rd.polygon(pts + [(P(1080), P(1920)), (0, P(1920))], fill=255)
        fr.paste(ACID, (0, 0), ImageChops.multiply(m, r_))
        rng = random.Random(int(t * 8))
        for k in range(10):
            x = cx + rng.uniform(-160, 160) * sc; y = lvl + rng.uniform(20, 160) * sc
            if m.getpixel((P(x), P(y))) > 0:
                rr = rng.uniform(4, 10) * sc; d.ellipse([P(x - rr), P(y - rr), P(x + rr), P(y + rr)], outline=(240, 255, 200, 230), width=P(3))
    if cells > 0:   # lining cells along the inner wall, freshly renewed ones glow
        for k in range(8, len(PATH) - 6, 3):
            x, y, r = PATH[k]; x2, y2, _ = PATH[k + 1]; nx, ny = -(y2 - y), (x2 - x); nl = math.hypot(nx, ny) or 1
            for side in (1, -1):
                px = cx + (x + side * nx / nl * (r - 20)) * sc; py = cy + (y + side * ny / nl * (r - 20)) * sc
                fresh = (math.sin(cell_t * 2.5 - k * 0.35) + 1) / 2
                col = (255, int(150 + 105 * fresh), int(170 + 85 * fresh))
                rr = 9 * sc * cells; d.ellipse([P(px - rr), P(py - rr), P(px + rr), P(py + rr)], fill=col + (255,))
def coin(d, x, y, r, a=1.0):
    if r < 2: return
    d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(190, 195, 205, int(255 * a)), outline=(120, 125, 140, int(255 * a)), width=P(5))
    txt(d, 'Zn', x, y, r * 0.8, (90, 95, 110), alpha=a)
def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def s1(fr, d, t):
    title(d, ['STOMACH ACID', 'DISSOLVES METAL'], t, colors=[ACID, WHITE])
    stomach(fr, 540, 910, 1.02, t, acid=0.55)
    d = ImageDraw.Draw(fr, 'RGBA')
    u = prog(t, ev(1, 'dissolve') - 0.6, 1.4)
    coin(d, 480, 980 - 40 * (1 - eo(prog(t, 0, 0.6))), 60 * (1 - 0.75 * u), 1 - 0.5 * u)
    pill(d, 'pH 1.5 – 3.5', 540, 1250, 50, ACID, DARK, back(prog(t, ev(1, 'acid') - 0.2, 0.4)))
def s2(fr, d, t):
    title(d, ["WHY DOESN'T IT", 'DIGEST YOU?'], t, t0=ST[1] + 0.02, colors=[WHITE, RED])
    stomach(fr, 540, 910, 1.02, t, acid=0.7, shake=0.4)
    d = ImageDraw.Draw(fr, 'RGBA')
    for k, (x, y) in enumerate([(220, 620), (860, 700), (880, 1040)]):
        txt(d, '?', x, y + 10 * math.sin(t * 4 + k), 140 * back(prog(t, ST[1] + 0.2 + k * 0.2, 0.4)), YEL, stroke=7, shadow=True)
def s3(fr, d, t):
    title(d, ['ITS SECRET', 'SHIELD'], t, t0=ST[2] + 0.02, colors=[WHITE, CYAN])
    mu = eo(prog(t, ev(3, 'mucus') - 0.5, 1.0)); ce = eo(prog(t, ev(3, 'replacing') - 0.4, 0.8))
    stomach(fr, 540, 910, 1.02, t, acid=0.6, mucus=mu, cells=ce, cell_t=t)
    d = ImageDraw.Draw(fr, 'RGBA')
    pill(d, 'MUCUS LAYER', 540, 1200, 44, MUC, DARK, back(prog(t, ev(3, 'mucus') - 0.2, 0.4)))
    pill(d, 'NEW LINING', 540, 1290, 44, (255, 200, 215), DARK, back(prog(t, ev(3, 'lining') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['NEW LINING EVERY', 'FEW DAYS'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    stomach(fr, 400, 930, 0.82, t, acid=0.6, mucus=1.0, cells=1.0, cell_t=t * 2)
    d = ImageDraw.Draw(fr, 'RGBA')
    icon(fr, 'cal', 850, 720, 170)
    day = 1 + int(max(0.0, t - ev(4, 'renewed')) * 1.6) % 5
    txt(d, f'DAY {day}', 850, 870, 64, YEL, stroke=5, shadow=True)
    icon(fr, 'cycle', 850, 1000, 110 * back(prog(t, ev(4, 'again') - 0.3, 0.4)))
    pill(d, 'EVERY 3–5 DAYS', 540, 1200, 46, YEL, DARK, back(prog(t, ev(4, 'few') - 0.2, 0.4)))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
