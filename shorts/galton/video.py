"""LogicCoreLab ASMR short - Galton board: 400 steel balls fall through 12 rows of brass pegs into 13 glass bins; every peg is a
50/50 left-right bounce, and the bins fill into a bell curve (binomial -> normal). No narration; each peg ticks and each
landing clacks (score.py).  python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
from sim import *
HERE = os.path.dirname(os.path.abspath(__file__))
BRASS = (214, 170, 92)
def sprite(px, base=(200, 206, 220)):
    n = px * 2; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2; Rr = px / 2
    d.ellipse([c - Rr + px * 0.12, c - Rr + px * 0.22, c + Rr + px * 0.12, c + Rr + px * 0.22], fill=(0, 0, 0, 90))
    for i in range(30, 0, -1):
        f = i / 30; rr = Rr * f; o = -Rr * 0.38 * (1 - f); sh = 0.35 + 0.65 * (1 - f) ** 0.8
        cc = tuple(min(255, int(base[k] * sh + 255 * max(0, (1 - f) - 0.8) * 3)) for k in range(3))
        d.ellipse([c + o - rr, c + o - rr, c + o + rr, c + o + rr], fill=cc + (255,))
    return im
BALL = sprite(P(2 * R)); PEG = sprite(P(12), BRASS)
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(14 + 10 * f), int(13 + 8 * f), int(18 + 14 * f)))
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W // 8 * 0.08, H // 8 * 0.2, W // 8 * 0.92, H // 8 * 0.85], fill=(255, 230, 190, 34))
    g = g.filter(ImageFilter.GaussianBlur(28)).resize((W, H), Image.BILINEAR)
    bg = Image.alpha_composite(bg.convert('RGBA'), g)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov, 'RGBA')
    # glass panel
    d.rounded_rectangle([P(60), P(360), P(1020), P(1530)], radius=P(28), fill=(255, 255, 255, 10), outline=(255, 255, 255, 40), width=P(2))
    # funnel
    d.polygon([(P(330), P(375)), (P(512), P(430)), (P(512), P(445)), (P(318), P(385))], fill=(255, 255, 255, 40))
    d.polygon([(P(750), P(375)), (P(568), P(430)), (P(568), P(445)), (P(762), P(385))], fill=(255, 255, 255, 40))
    bg = Image.alpha_composite(bg, ov); d = ImageDraw.Draw(ov2 := Image.new('RGBA', (W, H), (0, 0, 0, 0)), 'RGBA')
    for r in range(ROWS):
        for j in range(r + 1):
            x, y = peg(r, j); ov2.alpha_composite(PEG, (P(x) - PEG.width // 2, P(y) - PEG.height // 2))
    for b in range(NB + 1):
        x = bin_x(b) - DX / 2
        d.line([(P(x), P(BIN_TOP)), (P(x), P(BIN_BOT))], fill=(220, 230, 255, 70), width=P(3))
    d.rounded_rectangle([P(bin_x(0) - DX / 2 - 6), P(BIN_BOT), P(bin_x(ROWS) + DX / 2 + 6), P(BIN_BOT + 10)], radius=P(5), fill=(220, 230, 255, 110))
    return Image.alpha_composite(bg, ov2)
LAND = {'t': -1.0, 'img': None, 'n': 0}
BY_LAND = sorted(BALLS, key=lambda b: b['t_land'])
def landed_layer(t):
    if LAND['img'] is None or t < LAND['t']:
        LAND['img'] = Image.new('RGBA', (W, H), (0, 0, 0, 0)); LAND['n'] = 0
    im = LAND['img']
    while LAND['n'] < N and BY_LAND[LAND['n']]['t_land'] <= t:
        b = BY_LAND[LAND['n']]; im.alpha_composite(BALL, (P(b['sx']) - BALL.width // 2, P(b['sy']) - BALL.height // 2)); LAND['n'] += 1
    LAND['t'] = t; return im, LAND['n']
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy(); lay, n = landed_layer(t); fr.alpha_composite(lay)
    for b in BALLS:
        if b['rel'] <= t < b['t_land']:
            p = pos(b, t)
            if p: fr.alpha_composite(BALL, (P(p[0]) - BALL.width // 2, P(p[1]) - BALL.height // 2))
    d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    txt(d, '400 BALLS', 540, 240, 80, WHITE, stroke=5, shadow=True)
    txt(d, 'WATCH THE SHAPE', 540, 322, 58, GOLD, stroke=5, shadow=True)
    txt(d, f'{n:03d} / {N}', 540, 1600, 52, WHITE, 0.9, stroke=4)
    txt(d, 'Every peg: a 50/50 bounce left or right', 540, 1670, 32, GRAY, 0.9)
    u = prog(t, 29.5, 1.6)
    if u > 0:   # expected binomial curve over the bins
        pts = []
        for k in range(0, 241):
            x = bin_x(0) - DX / 2 + k / 240 * NB * DX; bb = (x - bin_x(0)) / DX
            m = ROWS / 2; sd = math.sqrt(ROWS) / 2
            e = N / (sd * math.sqrt(2 * math.pi)) * math.exp(-((bb - m) ** 2) / (2 * sd * sd))
            rows = e / 3; pts.append((P(x), P(BIN_BOT - rows * 19.2 - 8)))
        m = int(len(pts) * eio(u)); 
        if m > 1: d.line(pts[:m], fill=GOLD + (240,), width=P(6), joint='curve')
        pill(d, 'THE BELL CURVE', 540, 820, 50, GOLD, DARK, back(prog(t, 30.6, 0.4)))
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, max(b['t_land'] for b in BALLS), max(b['slot'] for b in BALLS))
    else: cli(frame, TOTAL, HERE)
