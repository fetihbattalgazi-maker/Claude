"""LogicCoreLab ASMR short - Marble elimination race. 8 glossy marbles, fixed obstacle course, camera follows the leader,
live standings, one marble knocked out at each red line, podium at the finish. Physics in sim.py (seed 21), sound in score.py."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import sim
from sim import R, XL, XR, NAMES, COLS, CHECK, FINISH, SEGS, PEGS, SPIN, spin_seg
HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 47; PRE = 1.6
RUN = sim.run(SEED, 60); FR = RUN['frames']; ELIM = RUN['elim']; FIN = RUN['fin']; FIN_T = RUN['fin_t']
END = FIN_T[FIN[-1]] + 2.8
TOTAL = round(PRE + END, 2)
SCY = 1180  # screen y of the camera target
cams = []; c = 150.0
for (ps, al, rank, t) in FR:
    ys = [ps[i][1] for i in range(8) if al[i] and (i not in FIN_T or t - FIN_T[i] < 0.5)]
    tgt = min(max(ys) if ys else FINISH, FINISH + 120); tgt = max(tgt, 700)
    c += (tgt - c) * 0.12; cams.append(c)
def fi(t): return min(len(FR) - 1, max(0, int((t - PRE) * sim.FPS)))
def sprite(col, r):
    n = int(r * 2 * S) + 4; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = cy = n / 2; rr = r * S
    for k in range(40, 0, -1):
        f = k / 40; ox, oy = -0.35 * rr * (1 - f), -0.35 * rr * (1 - f)
        sh = 0.45 + 0.75 * (1 - f) ** 1.3
        cc = tuple(min(255, int(v * sh + (255 - v) * max(0, (1 - f) - 0.75) * 1.6)) for v in col)
        d.ellipse([cx + ox - rr * f, cy + oy - rr * f, cx + ox + rr * f, cy + oy + rr * f], fill=cc + (255,))
    d.ellipse([cx - rr * 0.55, cy - rr * 0.62, cx - rr * 0.12, cy - rr * 0.25], fill=(255, 255, 255, 200))
    return im
SPR = [sprite(c_, R) for c_ in COLS]
BIG = [sprite(c_, 34) for c_ in COLS]
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(14 + 8 * f), int(15 + 8 * f), int(24 + 12 * f)))
    return bg.convert('RGBA')
def sy(y, cam): return y - cam + SCY
def draw_course(d, cam, t):
    top, bot = cam - SCY - 50, cam - SCY + 1970
    # walls
    for x in (XL, XR): d.line([(P(x), 0), (P(x), H)], fill=(90, 100, 140, 255), width=P(6))
    for (a, b) in SEGS[2:]:
        if max(a[1], b[1]) < top or min(a[1], b[1]) > bot: continue
        pts = [(P(a[0]), P(sy(a[1], cam))), (P(b[0]), P(sy(b[1], cam)))]
        d.line(pts, fill=(70, 80, 120, 255), width=P(16)); d.line(pts, fill=(150, 170, 230, 255), width=P(5))
        for (x, y) in pts: d.ellipse([x - P(8), y - P(8), x + P(8), y + P(8)], fill=(150, 170, 230, 255))
    for (px, py, pr) in PEGS:
        if py < top or py > bot: continue
        Y = sy(py, cam)
        d.ellipse([P(px - pr), P(Y - pr), P(px + pr), P(Y + pr)], fill=(170, 180, 205, 255))
        d.ellipse([P(px - pr * 0.6), P(Y - pr * 0.7), P(px + pr * 0.1), P(Y - pr * 0.1)], fill=(235, 240, 255, 255))
    for s in SPIN:
        if s[1] < top - 200 or s[1] > bot + 200: continue
        a, b, om, cc = spin_seg(s, t)
        pts = [(P(a[0]), P(sy(a[1], cam))), (P(b[0]), P(sy(b[1], cam)))]
        d.line(pts, fill=(255, 190, 60, 255), width=P(14))
        X, Y = P(cc[0]), P(sy(cc[1], cam)); d.ellipse([X - P(13), Y - P(13), X + P(13), Y + P(13)], fill=(60, 50, 30, 255), outline=(255, 190, 60, 255), width=P(4))
    for i, y in enumerate(CHECK):
        if top < y < bot:
            Y = P(sy(y, cam)); passed = i < len(ELIM) and t >= ELIM[i][0]
            col = (255, 60, 70, 230) if not passed else (255, 60, 70, 90)
            for x in range(XL, XR, 40): d.line([(P(x), Y), (P(x + 24), Y)], fill=col, width=P(5))
            txt(d, f'ELIMINATION {i + 1}/5', 540, sy(y, cam) - 26, 30, (255, 90, 100), 0.9 if not passed else 0.35, stroke=3)
    if top < FINISH < bot:
        Y = sy(FINISH, cam)
        for j, x in enumerate(range(430, 650, 22)):
            for r_ in range(2):
                if (j + r_) % 2 == 0: d.rectangle([P(x), P(Y - 11 + r_ * 11), P(x + 22), P(Y + r_ * 11)], fill=(255, 255, 255, 255))
                else: d.rectangle([P(x), P(Y - 11 + r_ * 11), P(x + 22), P(Y + r_ * 11)], fill=(20, 20, 20, 255))
        txt(d, 'FINISH', 540, Y - 50, 44, WHITE, stroke=4)
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    i = fi(t); ps, al, rank, st = FR[i]; cam = cams[i]; tt = max(0.0, t - PRE)
    fr = BGI.copy(); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    draw_course(d, cam, tt)
    fr.alpha_composite(lay)
    gl = Image.new('RGBA', (W // 4, H // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl); q = S / 4
    for k in range(8):
        if not al[k]: continue
        for j in range(8, 0, -1):
            pj = FR[max(0, i - j)][0][k]; Y = sy(pj[1], cam); rr = R * (1 - j / 10)
            gd.ellipse([(pj[0] - rr) * q, (Y - rr) * q, (pj[0] + rr) * q, (Y + rr) * q], fill=COLS[k] + (int(110 * (1 - j / 9)),))
        Y = sy(ps[k][1], cam); gd.ellipse([(ps[k][0] - R * 1.8) * q, (Y - R * 1.8) * q, (ps[k][0] + R * 1.8) * q, (Y + R * 1.8) * q], fill=COLS[k] + (90,))
    fr.alpha_composite(gl.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR))
    for k in range(8):
        x, y = ps[k][0], ps[k][1]
        out = next((e for e in ELIM if e[1] == k), None)
        if out and tt >= out[0]:
            dt = tt - out[0]
            if dt > 0.8: continue
            x, y = FR[min(len(FR) - 1, int(out[0] * sim.FPS))][0][k][:2]; sc_ = 1 + dt * 1.5; a = 1 - dt / 0.8
            im = SPR[k].resize((int(SPR[k].width * sc_), int(SPR[k].height * sc_))); im.putalpha(im.getchannel('A').point(lambda v: int(v * a)))
        else: im = SPR[k]
        Y = sy(y, cam)
        if -40 < Y < 1960: fr.alpha_composite(im, (int(P(x) - im.width / 2), int(P(Y) - im.height / 2)))
    lead = rank[0]
    if al[lead] and not (lead in FIN_T and tt >= FIN_T[lead]) and tt > 0:
        x, y = ps[lead][0], sy(ps[lead][1], cam); dd = ImageDraw.Draw(fr)
        dd.polygon([(P(x - 12), P(y - 46)), (P(x + 12), P(y - 46)), (P(x), P(y - 30))], fill=(255, 215, 80))
    # header panel
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle([0, 0, W, P(420)], fill=(10, 11, 20, 235)); fr.alpha_composite(ov)
    d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    txt(d, 'MARBLE ELIMINATION RACE', 540, 205, 54, WHITE, stroke=4)
    # standings row
    for pos, k in enumerate(rank):
        x = 105 + pos * 124; y = 305
        dead = not al[k]
        im = BIG[k]
        if dead:
            im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * 0.25)))
        fr.alpha_composite(im, (int(P(x) - im.width / 2), int(P(y) - im.height / 2)))
        if dead:
            d.line([(P(x - 22), P(y - 22)), (P(x + 22), P(y + 22))], fill=(255, 70, 80), width=P(6)); d.line([(P(x - 22), P(y + 22)), (P(x + 22), P(y - 22))], fill=(255, 70, 80), width=P(6))
        else: txt(d, str(pos + 1), x, y + 2, 30, WHITE, stroke=3)
        if k in FIN_T and tt >= FIN_T[k]: txt(d, ['1ST', '2ND', '3RD'][FIN.index(k)], x, y + 52, 24, GOLD, stroke=3)
    if t < PRE + 0.6:
        a = 1 - prog(t, PRE, 0.6)
        pill(d, 'PICK YOUR COLOR', 540, 760, 64, WHITE, DARK, back(prog(t, 0.1, 0.4)), a)
        n = 3 - int(t / (PRE / 3)) if t < PRE else 0
        txt(d, str(n) if n > 0 else 'GO!', 540, 900, 120, GOLD, a, stroke=6)
    for (te, k, ci) in ELIM:
        dt = tt - te
        if 0 <= dt < 1.6 and not (FIN and tt >= FIN_T[FIN[0]]):
            s = back(prog(dt, 0, 0.3)); a = 1 - prog(dt, 1.2, 0.4)
            pill(d, f'{NAMES[k]} IS OUT', 540, 1640, 64, COLS[k], WHITE if k not in (2, 4) else DARK, s, a)
            txt(d, f'{7 - ci} LEFT', 540, 1730, 40, WHITE, a, stroke=3)
    # finish
    if FIN and tt >= FIN_T[FIN[0]]:
        dt = tt - FIN_T[FIN[0]]
        pill(d, f'{NAMES[FIN[0]]} WINS!', 540, 720, 74, COLS[FIN[0]], WHITE if FIN[0] not in (2, 4) else DARK, back(prog(dt, 0, 0.35)))
        if len(FIN) > 1 and tt >= FIN_T[FIN[1]]:
            gap = FIN_T[FIN[1]] - FIN_T[FIN[0]]
            if gap < 0.3: txt(d, f'PHOTO FINISH · {gap:.2f} s', 540, 820, 44, GOLD, prog(tt, FIN_T[FIN[1]], 0.3), stroke=4)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, [(round(a, 2), NAMES[b]) for a, b, c in ELIM], [(NAMES[k], round(FIN_T[k], 2)) for k in FIN])
    else: cli(frame, TOTAL, HERE)
