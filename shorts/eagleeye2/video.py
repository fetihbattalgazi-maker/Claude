"""LogicCoreLab EN short - EAGLE EYE TEST: follow the gold atom under 25 cups through 6 speed levels, then guess.
No narration (0 credits). Move schedule is generated from SEED; the answer is computed, never hard-coded.
python3 video.py info | preview T.. | render"""
import math, os, sys, random, bisect
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 88
COLS, ROWS = 5, 5; N = COLS * ROWS
def slot_xy(s): return 160 + (s % COLS) * 190, 640 + (s // COLS) * 182
# ---------- timeline ----------
T_LOWER = 0.9; T_GO = 2.6
LEVELS = [('EASY', (80, 230, 170), 1.20), ('HARD', CYAN, 1.08), ('EXPERT', (120, 200, 255), 0.98),
          ('EXTREME', YEL, 0.89), ('INSANE', (255, 150, 60), 0.81), ('IMPOSSIBLE', (230, 90, 255), 0.75)]
LEVEL_LEN = 5.0
T_END = T_GO + LEVEL_LEN * len(LEVELS)          # shuffle ends
T_ASK = T_END + 0.3; T_REVEAL = T_ASK + 3.2; TOTAL = T_REVEAL + 5.4
rng = random.Random(SEED)
slot = list(range(N)); BALL = rng.randrange(N); ball_start = slot[BALL]
cup_at = list(range(N))                          # slot -> cup
SEG = {c: [] for c in range(N)}                  # cup -> [(t0, t1, from_slot, to_slot, side)]
def nbrs(s):
    r, c = divmod(s, COLS)
    return [s2 for s2, ok in ((s - 1, c > 0), (s + 1, c < COLS - 1), (s - COLS, r > 0), (s + COLS, r < ROWS - 1)) if ok]
t = T_GO; swaps = 0
for li, (_, _, dt) in enumerate(LEVELS):
    t_lvl_end = T_GO + (li + 1) * LEVEL_LEN
    while t + dt <= t_lvl_end + 1e-6:
        # random matching of neighbouring slots (domino tiling): every cup swaps with an adjacent one
        best = []
        for _ in range(30):
            order = list(range(N)); rng.shuffle(order); used = set(); pairs = []
            bs = slot[BALL]; first = [bs] + [s for s in order if s != bs]   # ball cup always moves
            for s1 in first:
                if s1 in used: continue
                cand = [s2 for s2 in nbrs(s1) if s2 not in used]
                if cand: s2 = rng.choice(cand); pairs.append((s1, s2)); used |= {s1, s2}
            if len(pairs) > len(best): best = pairs
            if len(best) == N // 2: break
        for s1, s2 in best:
            a_, b_ = cup_at[s1], cup_at[s2]; side = rng.choice((-1, 1))
            SEG[a_].append((t, t + dt * 0.9, s1, s2, side)); SEG[b_].append((t, t + dt * 0.9, s2, s1, side))
            slot[a_], slot[b_] = s2, s1; cup_at[s1], cup_at[s2] = b_, a_; swaps += 1
        t += dt
ANSWER = slot[BALL] + 1                          # 1-based number shown on screen
SEG_T = {c: [s[0] for s in SEG[c]] for c in range(N)}
START_SLOT = {c: c for c in range(N)}
def cup_pos(c, t):
    """(x, y, moving_amount) of cup c at time t"""
    segs = SEG[c]; i = bisect.bisect_right(SEG_T[c], t) - 1
    if i < 0: return (*slot_xy(START_SLOT[c]), 0.0)
    t0, t1, sa, sb, side = segs[i]
    if t >= t1: return (*slot_xy(sb), 0.0)
    u = eio((t - t0) / (t1 - t0)); (xa, ya), (xb, yb) = slot_xy(sa), slot_xy(sb)
    dx, dy = xb - xa, yb - ya; L = math.hypot(dx, dy) or 1
    off = side * 0.27 * L * math.sin(math.pi * u)   # both cups bow the same side -> they pass each other
    return xa + dx * u - dy / L * off, ya + dy * u + dx / L * off, math.sin(math.pi * u)
# ---------- sprites ----------
CW, CH = 150, 150
def make_cup(num=None, dim=False):
    w, h = P(CW), P(CH); im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    m = Image.new('L', (w, h), 0); md = ImageDraw.Draw(m)
    top_w, bot_w = 0.58 * w, 0.96 * w; top_y, bot_y = 0.10 * h, 0.80 * h; eh_t, eh_b = 0.10 * h, 0.15 * h
    md.polygon([(w / 2 - top_w / 2, top_y + eh_t / 2), (w / 2 + top_w / 2, top_y + eh_t / 2), (w / 2 + bot_w / 2, bot_y), (w / 2 - bot_w / 2, bot_y)], fill=255)
    md.ellipse([w / 2 - bot_w / 2, bot_y - eh_b / 2, w / 2 + bot_w / 2, bot_y + eh_b / 2], fill=255)
    md.ellipse([w / 2 - top_w / 2, top_y, w / 2 + top_w / 2, top_y + eh_t], fill=255)
    xs = np.linspace(-1, 1, w)[None, :]; ys = np.linspace(0, 1, h)[:, None]
    shade = 0.28 + 0.75 * np.exp(-((xs + 0.35) / 0.32) ** 2) + 0.25 * np.exp(-((xs - 0.55) / 0.12) ** 2) - 0.25 * xs ** 4
    shade = shade * (1.05 - 0.35 * ys)
    base = np.array([70, 105, 140], float); hi = np.array([215, 235, 250], float)
    rgb = np.clip(base[None, None, :] * (0.5 + shade[..., None]) + hi * np.clip(shade - 0.85, 0, 1)[..., None] * 1.5, 0, 255)
    if dim: rgb = rgb * 0.35
    body = Image.fromarray(rgb.astype(np.uint8), 'RGB').convert('RGBA'); body.putalpha(m)
    im.alpha_composite(body); d = ImageDraw.Draw(im)
    rim = (120, 230, 255, 70 if dim else 200)
    d.ellipse([w / 2 - bot_w / 2, bot_y - eh_b / 2, w / 2 + bot_w / 2, bot_y + eh_b / 2], outline=rim, width=P(3))
    d.ellipse([w / 2 - top_w / 2, top_y, w / 2 + top_w / 2, top_y + eh_t], fill=(235, 245, 255, 90 if dim else 255) if not dim else (90, 100, 115, 255))
    if num is not None:
        f = font(46); d.text((w / 2, h * 0.50), str(num), font=f, fill=(255, 255, 255, 120 if dim else 255), anchor='mm', stroke_width=P(4), stroke_fill=(10, 20, 40, 255))
    return im
CUP = make_cup(); CUPN = {n: make_cup(n) for n in range(1, N + 1)}; CUPD = {n: make_cup(n, dim=True) for n in range(1, N + 1)}
_sh = Image.new('RGBA', (P(CW), P(40)), (0, 0, 0, 0)); ImageDraw.Draw(_sh).ellipse([P(8), P(6), P(CW - 8), P(34)], fill=(0, 0, 0, 120))
SHADOW = _sh.filter(ImageFilter.GaussianBlur(P(6)))
def paste(fr, im, cx, cy, sc=1.0):
    if sc != 1.0: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    fr.paste(im, (P(cx) - im.width // 2, P(cy) - im.height // 2), im)
def atom(fr, d, cx, cy, t, a=1.0, r=36):
    glow_r = r * 3.2
    g = Image.new('RGBA', (P(2 * glow_r) // 4, P(2 * glow_r) // 4), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse([g.width * 0.25, g.height * 0.25, g.width * 0.75, g.height * 0.75], fill=(255, 190, 40, int(200 * a)))
    g = g.filter(ImageFilter.GaussianBlur(g.width / 9)).resize((P(2 * glow_r), P(2 * glow_r)), Image.BILINEAR)
    fr.paste(g, (P(cx - glow_r), P(cy - glow_r)), g)
    for k in range(6):
        rr = r * (1 - k * 0.14); c = (255, int(170 + 14 * k), int(30 + 35 * k), int(255 * a))
        d.ellipse([P(cx - rr - k * 2), P(cy - rr - k * 3), P(cx + rr - k * 4), P(cy + rr - k * 5)], fill=c)
    for k in range(2):  # orbit rings
        ang = t * 2.4 + k * math.pi / 2; pts = []
        for j in range(41):
            q = j / 40 * 2 * math.pi; ex, ey = r * 1.7 * math.cos(q), r * 0.55 * math.sin(q)
            pts.append((P(cx + ex * math.cos(ang) - ey * math.sin(ang)), P(cy + ex * math.sin(ang) + ey * math.cos(ang))))
        d.line(pts, fill=(255, 235, 170, int(200 * a)), width=P(3))
# ---------- frame ----------
def level_at(t): return max(0, min(len(LEVELS) - 1, int((t - T_GO) // LEVEL_LEN)))
def frame(t):
    fr = bg(); d = ImageDraw.Draw(fr, 'RGBA')
    watermark(d, fr)
    # header
    if t < T_GO:
        txt(d, 'EAGLE EYE TEST #2', 540, 270, 92, WHITE, 1, stroke=6, shadow=True)
        txt(d, 'FOLLOW THE GOLD ATOM', 540, 360, 46, GOLD, 1, stroke=4)
    elif t < T_ASK:
        nm, col = LEVELS[level_at(t)][:2]; lt = (t - T_GO) % LEVEL_LEN
        s = back(prog(lt, 0, 0.35)) if t < T_END else 1
        txt(d, f'›››  {nm}  ‹‹‹', 540, 255, 44 * s, col, 1, stroke=4)
        txt(d, 'FOLLOW THE', 400, 345, 84, WHITE, 1, stroke=6, shadow=True)
        txt(d, 'GOLD', 840, 345, 84, GOLD, 1, stroke=6, shadow=True)
    elif t < T_REVEAL:
        txt(d, '›››  LOCK IT IN  ‹‹‹', 540, 255, 44, CYAN, 1, stroke=4)
        txt(d, 'WHICH CUP?', 540, 345, 96 * back(prog(t, T_ASK, 0.35)), WHITE, 1, stroke=6, shadow=True)
    else:
        txt(d, '›››  THE ANSWER  ‹‹‹', 540, 255, 44, CYAN, 1, stroke=4)
        txt(d, f'CUP {ANSWER}', 540, 345, 110 * back(prog(t, T_REVEAL, 0.4)), GOLD, 1, stroke=7, shadow=True)
    # cups: lift amount for the ball cup at start / reveal
    lift_ball = 1 - eio(prog(t, T_LOWER, 0.9)) if t < T_GO else (eo(prog(t, T_REVEAL + 0.15, 0.5)) if t >= T_REVEAL else 0)
    items = []
    for c in range(N):
        x, y, mv = cup_pos(c, t); items.append((mv > 0, y, c, x, mv))
    items.sort()
    bx, by, _ = cup_pos(BALL, t)
    if t >= T_REVEAL:
        u = eo(prog(t, T_REVEAL + 0.2, 0.5)); rr = 95 * u
        if rr > 2: d.ellipse([P(bx - rr), P(by + 30 - rr), P(bx + rr), P(by + 30 + rr)], outline=GOLD + (int(255 * u),), width=P(6))
    if lift_ball > 0.02: atom(fr, d, bx, by + 30, t, a=min(1, lift_ball * 2))
    for moving, y, c, x, mv in items:
        paste(fr, SHADOW, x, y + 52, 0.82)
        sc = 0.82 * (1 + 0.03 * mv)
        if t >= T_ASK:
            n = slot[c] + 1
            if t >= T_REVEAL: im = CUPN[n] if c == BALL else CUPD[n]
            else: im = CUPN[n]
        else: im = CUP
        yy = y - (120 * lift_ball if c == BALL else 0)
        paste(fr, im, x, yy, sc)
    if t >= T_REVEAL and lift_ball > 0.9:  # re-draw the atom on top so it reads clearly
        atom(fr, d, bx, by + 30, t, a=1.0)
    # bottom: timer / prompts
    if t < T_GO:
        a = prog(t, 0.2, 0.3)
        txt(d, 'TRACK THE ATOM', 540, 1600, 52, CYAN, a, stroke=4)
        if t > T_LOWER + 0.9: txt(d, 'GO!', 540, 1700, 80 * back(prog(t, T_LOWER + 0.9, 0.3)), WHITE, 1, stroke=6)
    elif t < T_END:
        li = level_at(t); col = LEVELS[li][1]; rem = T_END - t
        txt(d, f'{math.ceil(rem)}s', 540, 1590, 84, WHITE, 1, stroke=6)
        f = rem / (T_END - T_GO); x0, x1, yb = 240, 840, 1670
        d.rounded_rectangle([P(x0), P(yb - 7), P(x1), P(yb + 7)], radius=P(7), fill=(255, 255, 255, 30))
        d.rounded_rectangle([P(x0), P(yb - 7), P(x0 + (x1 - x0) * f), P(yb + 7)], radius=P(7), fill=col + (255,))
    elif t < T_REVEAL:
        k = 3 - int((t - T_ASK) // 1.0)
        if k >= 1: txt(d, str(k), 540, 1600, 110 * back(prog((t - T_ASK) % 1.0, 0, 0.3)), YEL, 1, stroke=7)
        txt(d, 'COMMENT YOUR NUMBER', 540, 1720, 44, WHITE, prog(t, T_ASK + 0.3, 0.3), stroke=4)
    else:
        s = back(prog(t, T_REVEAL + 0.6, 0.4))
        txt(d, 'DID YOU GET IT?', 540, 1580, 64 * s, WHITE, 1, stroke=5)
        txt(d, 'Comment the level you lost it', 540, 1665, 40, GRAY, prog(t, T_REVEAL + 1.2, 0.4), stroke=3)
        pill(d, cta_word() + '  +1 TEST A DAY', 540, 1770, 36, cta_col(), WHITE, back(prog(t, T_REVEAL + 1.8, 0.4)) * (1 + 0.04 * math.sin(t * 7)))
    return fr
if __name__ == "__main__":
    if sys.argv[1] == "info":
        print('TOTAL', round(TOTAL, 2), 'swaps', swaps, 'ball start', ball_start + 1, 'ANSWER', ANSWER, 'ball moves', len(SEG[BALL]))
    else: cli(frame, TOTAL, HERE)
