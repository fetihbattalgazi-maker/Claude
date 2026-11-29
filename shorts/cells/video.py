"""LogicCoreLab EN short - Your body makes ~3.8 million new cells every second (Sender & Milo, Nature Medicine 2021).
4K vertical, logo watermark + end card. python3 video.py info | preview t1 t2 ... | render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('blood', '1fa78'), ('burger', '1f354'), ('lock', '1f512'), ('brain', '1f9e0'), ('cal', '1f4c5')]:
    load_icon(name, code)

EN = {1: "Right now, your body is making about three point eight million new cells every second.",
      2: "That's about three hundred thirty billion new cells every single day.",
      3: "Almost ninety percent of them are blood cells.",
      4: "Next come the cells lining your gut, which take a beating from everything you eat.",
      5: "In about three months, you make as many new cells as your whole body contains.",
      6: "But not everything gets replaced. Most of the neurons in your brain stay with you for life.",
      7: "Follow LogicCoreLab for more about your amazing body."}
SUB = dict(EN); SUB[7] = "Follow LogicCoreLab for more about your amazing body!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
BLOODC = (220, 38, 38); GUT = (244, 164, 96); SKIN = (120, 170, 255)
_r = random.Random(38)
SPARK = [(_r.uniform(-1, 1), _r.uniform(-1, 1), _r.random()) for _ in range(160)]

def body(d, cx, cy, s, col, a=1.0, fill_frac=None, fill_col=None):
    """Simple human silhouette (head + torso + limbs). fill_frac fills it bottom-up with fill_col."""
    A = int(255 * a)
    def shapes(dd, c):
        dd.ellipse([P(cx - 60 * s), P(cy - 330 * s), P(cx + 60 * s), P(cy - 210 * s)], fill=c)
        dd.rounded_rectangle([P(cx - 110 * s), P(cy - 195 * s), P(cx + 110 * s), P(cy + 80 * s)], radius=P(50 * s), fill=c)
        dd.rounded_rectangle([P(cx - 175 * s), P(cy - 185 * s), P(cx - 120 * s), P(cy + 60 * s)], radius=P(28 * s), fill=c)
        dd.rounded_rectangle([P(cx + 120 * s), P(cy - 185 * s), P(cx + 175 * s), P(cy + 60 * s)], radius=P(28 * s), fill=c)
        dd.rounded_rectangle([P(cx - 100 * s), P(cy + 70 * s), P(cx - 15 * s), P(cy + 360 * s)], radius=P(36 * s), fill=c)
        dd.rounded_rectangle([P(cx + 15 * s), P(cy + 70 * s), P(cx + 100 * s), P(cy + 360 * s)], radius=P(36 * s), fill=c)
    shapes(d, col + (A,))
    if fill_frac:
        from PIL import Image as _I, ImageDraw as _D
        m = _I.new('L', (W, H), 0); shapes(_D.Draw(m), 255)
        top = cy + 360 * s - (690 * s) * fill_frac
        band = _I.new('L', (W, H), 0); _D.Draw(band).rectangle([0, P(top), W, H], fill=255)
        from PIL import ImageChops as _C
        mm = _C.multiply(m, band)
        d._image.paste(fill_col + (255,), (0, 0, W, H), mm)
def s1(fr, d, t):
    title(d, ['3.8 MILLION', 'NEW CELLS A SECOND'], t, sz=74, colors=[YEL, WHITE])
    body(d, 540, 830, 1.0, (60, 80, 150))
    for x, y, ph in SPARK:
        p = (t * 1.5 + ph) % 1.0; a = math.sin(math.pi * p)
        px, py = 540 + x * 150, 800 + y * 300
        d.ellipse([P(px - 7), P(py - 7), P(px + 7), P(py + 7)], fill=(150, 230, 255, int(230 * a)))
    n = int(3.8e6 * max(0.0, t - 0.2))
    txt(d, f'{n:,}', 540, 1260, 82, CYAN, stroke=5, shadow=True)
def s2(fr, d, t):
    title(d, ['EVERY', 'SINGLE DAY'], t, t0=ST[1] + 0.05, colors=[WHITE, YEL])
    c = eo(prog(t, T[2] - 0.1, D[2] * 0.85))
    cx, cy, r = 540, 760, 220
    d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], outline=(255, 255, 255, 80), width=P(14))
    if c > 0: d.arc([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], -90, -90 + 360 * c, fill=YEL + (255,), width=P(14))
    txt(d, f'{round(24 * c)} H', cx, cy, 110, WHITE, stroke=5)
    txt(d, f'{int(330e9 * c):,}', 540, 1100, 78, YEL, stroke=5, shadow=True)
    txt(d, 'NEW CELLS', 540, 1190, 46, WHITE, c, stroke=3)
def s3(fr, d, t):
    title(d, ['MOSTLY', 'BLOOD'], t, t0=ST[2] + 0.05, colors=[WHITE, BLOODC])
    p = prog(t, T[3], D[3] * 0.85)
    for k in range(100):
        r_, c_ = divmod(k, 10); x = 180 + c_ * 80; y = 520 + r_ * 62
        red = k < int(90 * eo(p))
        d.ellipse([P(x - 28), P(y - 24), P(x + 28), P(y + 24)], fill=(BLOODC if red else (110, 120, 150)) + (255,))
        if red: d.ellipse([P(x - 11), P(y - 9), P(x + 11), P(y + 9)], fill=(170, 20, 20, 255))
    icon(fr, 'blood', 860, 1210, 120 * back(prog(t, ev(3, 'blood') - 0.2, 0.4)))
    pill(d, '~90% BLOOD CELLS', 440, 1210, 52, BLOODC, WHITE, back(prog(t, ev(3, 'ninety') - 0.2, 0.4)))
def s4(fr, d, t):
    title(d, ['THEN', 'YOUR GUT'], t, t0=ST[3] + 0.05, colors=[WHITE, GUT])
    a = prog(t, ST[3] + 0.1, 0.4); A = int(255 * a)
    pts = [(P(200 + 680 * (j / 60)), P(800 + 160 * math.sin(j / 60 * 3 * math.pi))) for j in range(61)]
    d.line(pts, fill=GUT + (A,), width=P(110), joint='curve')
    d.line(pts, fill=(255, 200, 150, A), width=P(70), joint='curve')
    for k in range(10):
        u = (t * 0.25 + k / 10) % 1.0; j = u * 60; x = 200 + 680 * u; y = 800 + 160 * math.sin(j / 60 * 3 * math.pi)
        d.ellipse([P(x - 14), P(y - 14), P(x + 14), P(y + 14)], fill=(120, 80, 40, A))
    icon(fr, 'burger', 170, 560, 160 * back(prog(t, ev(4, 'eat') - 0.4, 0.4)))
    pill(d, 'GUT LINING: RENEWED NONSTOP', 540, 1180, 40, GUT, DARK, back(prog(t, ev(4, 'lining') - 0.2, 0.4)))
def s5(fr, d, t):
    title(d, ['A WHOLE', 'NEW YOU?'], t, t0=ST[4] + 0.05, colors=[WHITE, CYAN])
    f = eio(prog(t, T[5] + 0.2, D[5] * 0.85))
    body(d, 540, 820, 0.95, (60, 80, 150), fill_frac=max(0.001, f), fill_col=CYAN)
    txt(d, f'DAY {round(90 * f)}', 540, 1240, 80, CYAN, stroke=5, shadow=True)
def s6(fr, d, t):
    title(d, ['EXCEPT', 'YOUR BRAIN'], t, t0=ST[5] + 0.05, colors=[WHITE, (244, 114, 182)])
    icon(fr, 'brain', 540, 780, 360 * back(prog(t, ST[5] + 0.1, 0.45)))
    icon(fr, 'lock', 700, 900, 140 * back(prog(t, ev(6, 'neurons') - 0.2, 0.4)))
    pill(d, 'MOST NEURONS STAY FOR LIFE', 540, 1150, 44, (244, 114, 182), DARK, back(prog(t, ev(6, 'life') - 0.3, 0.4)))
def s7(fr, d, t):
    body(d, 540, 760, 0.8, (60, 80, 150), fill_frac=1.0, fill_col=CYAN)
    s = back(prog(t, T[7], 0.4)); txt(d, 'ALWAYS REBUILDING', 540, 1150, 70 * s, CYAN, stroke=5, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
