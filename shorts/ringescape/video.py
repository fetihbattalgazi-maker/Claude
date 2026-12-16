"""LogicCoreLab ASMR short - Ring escape: one glowing ball trapped inside 10 rotating neon rings, each with a single gap.
Every escape shatters that ring (shards + shockwave + bass hit); the last ring makes you wait. Physics in sim.py (seed 26),
sound in score.py. No narration.  python3 video.py preview T.. | render"""
import math, os, sys, colorsys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import sim
from sim import CX, CY, NR, TH, BR, GAP, omega, radius
HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 26
RUN = sim.run(SEED, 40); FR = RUN['frames']; BROKE = RUN['broke']; ESC = RUN['esc']; PH = RUN['phase']
TOTAL = round(min(len(FR) / sim.FPS, ESC + 3.0), 2)
def rcol(k):
    r, g, b = colorsys.hsv_to_rgb((0.86 - 0.36 * k / (NR - 1)) % 1, 0.75, 1.0); return (int(r * 255), int(g * 255), int(b * 255))
COL = [rcol(k) for k in range(NR)]
SHARDS = []
for (tb, k, ang) in BROKE:
    rr = random.Random(int(tb * 1000) + k); Rk = radius(k)
    for i in range(46):
        a = rr.uniform(0, 2 * math.pi); sp = rr.uniform(250, 780); L = rr.uniform(0.05, 0.16)
        SHARDS.append((tb, k, a, L, sp, rr.uniform(-9, 9)))
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(7 + 6 * f), int(7 + 5 * f), int(14 + 10 * f)))
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W // 8 * 0.05, H // 8 * 0.22, W // 8 * 0.95, H // 8 * 0.72], fill=(120, 60, 255, 40))
    return Image.alpha_composite(bg.convert('RGBA'), g.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR))
def state(t):
    i = min(len(FR) - 1, max(0, int(t * sim.FPS))); return FR[i]
def shake(t):
    s = 0.0
    for (tb, k, a) in BROKE:
        if 0 <= t - tb < 0.35: s = max(s, (1 - (t - tb) / 0.35) * (10 + 2 * k))
    return s * math.sin(t * 90), s * math.cos(t * 77)
def draw_scene(d, t, ox, oy, sc=1.0, glow=False):
    (p, cur, _) = state(t)
    for k in range(NR):
        if k < cur: continue
        Rk = radius(k) * sc; rot = PH[k] + omega(k) * t
        a0 = math.degrees(rot + GAP / 2); a1 = math.degrees(rot + 2 * math.pi - GAP / 2)
        c = COL[k]; w = (TH + (14 if glow else 0)) * sc
        box = [(CX + ox) * sc - Rk if False else (CX + ox - radius(k)) * sc, (CY + oy - radius(k)) * sc, (CX + ox + radius(k)) * sc, (CY + oy + radius(k)) * sc]
        al = 255 if k == cur else 170
        d.arc(box, a0, a1, fill=c + (al,), width=max(1, int(w)))
    return p, cur
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy(); ox, oy = shake(t)
    # glow layer at 1/4 res
    q = 0.25 * S
    gl = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    p, cur = draw_scene(gd, t, ox, oy, q, glow=True)
    bx, by = CX + ox + p[0], CY + oy + p[1]
    gd.ellipse([(bx - 40) * q, (by - 40) * q, (bx + 40) * q, (by + 40) * q], fill=(255, 255, 255, 120))
    gl = gl.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    fr.alpha_composite(gl)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    draw_scene(d, t, ox, oy, S)
    # shards + shockwaves
    for (tb, k, a, L, sp, spin) in SHARDS:
        dt = t - tb
        if 0 <= dt < 1.6:
            Rk = radius(k) + sp * dt; aa = a + spin * dt * 0.05; fade = 1 - dt / 1.6
            x0, y0 = CX + ox + Rk * math.cos(aa), CY + oy + Rk * math.sin(aa) + 260 * dt * dt
            x1, y1 = x0 + Rk * L * 0.25 * math.cos(aa + 1.57 + spin * dt), y0 + Rk * L * 0.25 * math.sin(aa + 1.57 + spin * dt)
            d.line([(P(x0), P(y0)), (P(x1), P(y1))], fill=COL[k] + (int(255 * fade),), width=P(5))
    for (tb, k, a) in BROKE:
        dt = t - tb
        if 0 <= dt < 0.6:
            rr = radius(k) + 500 * dt; f = 1 - dt / 0.6
            d.ellipse([P(CX + ox - rr), P(CY + oy - rr), P(CX + ox + rr), P(CY + oy + rr)], outline=COL[k] + (int(200 * f),), width=P(3 + 6 * f))
    # ball trail + ball
    for j in range(12, 0, -1):
        pj = state(t - j / sim.FPS)[0]; r = BR * (1 - j / 16)
        d.ellipse([P(CX + ox + pj[0] - r), P(CY + oy + pj[1] - r), P(CX + ox + pj[0] + r), P(CY + oy + pj[1] + r)], fill=(255, 255, 255, int(90 * (1 - j / 13))))
    d.ellipse([P(bx - BR), P(by - BR), P(bx + BR), P(by + BR)], fill=(255, 255, 255, 255))
    fr.alpha_composite(lay)
    if ESC and t >= ESC:
        f = math.exp(-(t - ESC) / 0.18)
        if f > 0.02: fr.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(110 * f))))
    d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    txt(d, 'CAN IT ESCAPE?', 540, 240, 84, WHITE, stroke=5, shadow=True)
    txt(d, '10 RINGS · 1 BALL', 540, 325, 54, (255, 120, 230), stroke=5, shadow=True)
    left = NR - cur
    if not (ESC and t >= ESC):
        txt(d, f'{left}', 540, 1460, 140, COL[min(cur, NR - 1)], stroke=7, shadow=True)
        txt(d, 'RINGS LEFT' if left > 1 else 'LAST RING...', 540, 1560, 42, WHITE, 0.9, stroke=3)
        txt(d, f'{t:05.1f} s', 540, 1640, 40, GRAY, 0.9, stroke=3)
    else:
        s = back(prog(t, ESC + 0.05, 0.45))
        pill(d, 'ESCAPED!', 540, 1480, 80, WHITE, DARK, s)
        txt(d, f'in {ESC:.1f} seconds', 540, 1600, 46, GOLD, min(1, s), stroke=4)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, ESC, [round(b[0], 2) for b in BROKE])
    else: cli(frame, TOTAL, HERE)
