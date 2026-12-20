"""LogicCoreLab EN short - WHICH GLASS FILLS FIRST? Pipe-and-glass logic puzzle. Water flow is simulated
(lowest open outlet takes all the inflow, blocked pipes are dead ends, pipes have travel delay); the answer is the
first glass the simulation fills, never hard-coded. No narration (0 credits). python3 video.py info | preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
GW, GH = 140, 190                                  # glass size (design px)
G = {1: (540, 590), 2: (210, 880), 3: (870, 880), 4: (540, 1150), 5: (870, 1330), 6: (210, 1330)}
def top(g): return G[g][1] - GH / 2
def bot(g): return G[g][1] + GH / 2
def wall(g, side, h): return (G[g][0] + side * GW / 2, bot(g) - h * GH)
# pipes: (src, side, outlet height, target, bend points, blocked)
def mk(src, side, h, tgt, mids, blocked=False, dx=0):
    x0, y0 = wall(src, side, h); pts = [(x0, y0)] + mids + [(G[tgt][0] + dx, top(tgt) - 30)]
    return dict(src=src, side=side, h=h, tgt=tgt, pts=pts, blocked=blocked)
PIPES = [
    mk(1, -1, 0.30, 2, [(G[2][0], wall(1, -1, 0.30)[1])], blocked=True),
    mk(1, +1, 0.62, 3, [(G[3][0], wall(1, +1, 0.62)[1])]),
    mk(3, -1, 0.28, 4, [(G[4][0], wall(3, -1, 0.28)[1])]),
    mk(3, +1, 0.55, 5, [(1015, wall(3, +1, 0.55)[1]), (1015, 1150), (G[5][0] + 30, 1150)], dx=30),
    mk(4, -1, 0.70, 6, [(G[6][0] + 30, wall(4, -1, 0.70)[1])], dx=30),
    mk(4, +1, 0.42, 5, [(G[5][0] - 30, wall(4, +1, 0.42)[1])], blocked=True, dx=-30),
    mk(2, -1, 0.35, 6, [(75, wall(2, -1, 0.35)[1]), (75, 1180), (G[6][0] - 30, 1180)], dx=-30),
]
for p in PIPES:   # path length + blocked cap position
    segs = list(zip(p['pts'], p['pts'][1:])); p['segs'] = segs
    p['len'] = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs)
    p['cap'] = 0.45 * p['len'] if p['blocked'] else None
SPEED = 700.0                                      # water front speed in pipes (px/s)
def at_len(p, L):
    for a, b in p['segs']:
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        if L <= l: u = L / l if l else 0; return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        L -= l
    return p['pts'][-1]
# ---------- timeline + simulation ----------
T_TAP = 7.4; Q = 0.42                              # tap opens; glass-fulls per second
DT = 1 / 240
def simulate():
    n = int(40 / DT); lvl = {g: 0.0 for g in G}; hist = []; pipe_on = {i: None for i in range(len(PIPES))}
    out_hist = {i: [] for i in range(len(PIPES))}; delay = {i: int(PIPES[i]['len'] / SPEED / DT) for i in range(len(PIPES))}
    winner = None; t_win = None
    for k in range(n):
        t = T_TAP + k * DT
        inflow = {g: 0.0 for g in G}; inflow[1] += Q
        for i, p in enumerate(PIPES):
            j = k - delay[i]
            if j >= 0 and out_hist[i][j] > 0: inflow[p['tgt']] += out_hist[i][j]
        outs = {i: 0.0 for i in range(len(PIPES))}
        for g in G:
            open_h = sorted((p['h'], i) for i, p in enumerate(PIPES) if p['src'] == g and not p['blocked'])
            r = inflow[g]
            if open_h and lvl[g] >= open_h[0][0] - 1e-9 and r > 0:
                lvl[g] = open_h[0][0]; outs[open_h[0][1]] = r
            else:
                lvl[g] = min(1.0, lvl[g] + r * DT)
            for i, p in enumerate(PIPES):
                if p['src'] == g and lvl[g] >= p['h'] - 1e-9 and pipe_on[i] is None: pipe_on[i] = t
            if lvl[g] >= 1.0 and winner is None: winner, t_win = g, t
        for i in outs: out_hist[i].append(outs[i])
        hist.append(dict(lvl))
        if winner is not None: break
    return hist, pipe_on, winner, t_win, out_hist
HIST, PIPE_ON, WINNER, T_WIN, OUT_HIST = simulate()
T_REVEAL = T_WIN + 0.35; TOTAL = T_REVEAL + 5.0
def levels(t):
    if t < T_TAP: return {g: 0.0 for g in G}
    k = min(len(HIST) - 1, int((t - T_TAP) / DT)); return HIST[k]
def flowing(i, t):
    """is water currently entering pipe i (and how far has the front got)"""
    on = PIPE_ON[i]
    if on is None or t < on: return 0.0
    return (t - on) * SPEED
# ---------- drawing ----------
WATER = (60, 160, 255); WATER_HI = (150, 210, 255); PIPE_C = (70, 90, 130); PIPE_IN = (25, 30, 55)
def pipe(d, p, front, t):
    pts = [(P(x), P(y)) for x, y in p['pts']]
    d.line(pts, fill=PIPE_C + (255,), width=P(30), joint='curve')
    d.line(pts, fill=PIPE_IN + (255,), width=P(18), joint='curve')
    lim = p['cap'] if p['blocked'] else p['len']; f = min(front, lim)
    if f > 2:   # water inside the pipe up to the front
        acc = [p['pts'][0]]; L = 0
        for a, b in p['segs']:
            l = math.hypot(b[0] - a[0], b[1] - a[1])
            if L + l <= f: acc.append(b); L += l
            else: acc.append(at_len(p, f)); break
        d.line([(P(x), P(y)) for x, y in acc], fill=WATER + (255,), width=P(14), joint='curve')
    if p['blocked']:
        cx, cy = at_len(p, p['cap']); r = 24
        d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], fill=(225, 50, 60, 255), outline=(255, 255, 255, 255), width=P(3))
        k = 10; d.line([P(cx - k), P(cy - k), P(cx + k), P(cy + k)], fill=WHITE + (255,), width=P(5))
        d.line([P(cx - k), P(cy + k), P(cx + k), P(cy - k)], fill=WHITE + (255,), width=P(5))
def stream(d, x, y0, y1, w=12):
    if y1 > y0: d.line([P(x), P(y0), P(x), P(y1)], fill=WATER + (230,), width=P(w))
def glass(d, g, lvl, t, hl=0.0):
    cx, cy = G[g]; x0, x1, y0, y1 = cx - GW / 2, cx + GW / 2, top(g), bot(g)
    d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(14), fill=(180, 220, 255, 22))
    if lvl > 0.003:
        wy = y1 - lvl * GH + 2 * math.sin(t * 6 + g)
        wy = min(wy, y1 - 9)
        d.rounded_rectangle([P(x0 + 6), P(wy), P(x1 - 6), P(y1 - 6)], radius=P(min(10, (y1 - 6 - wy) / 2)), fill=WATER + (215,))
        d.line([P(x0 + 8), P(wy), P(x1 - 8), P(wy)], fill=WATER_HI + (255,), width=P(4))
    col = GOLD if hl > 0 else (230, 240, 255)
    w = P(7 if hl > 0 else 5)
    d.line([P(x0), P(y0 - 6), P(x0), P(y1 - 14)], fill=col + (255,), width=w)
    d.line([P(x1), P(y0 - 6), P(x1), P(y1 - 14)], fill=col + (255,), width=w)
    d.arc([P(x0), P(y1 - 28), P(x0 + 28), P(y1)], 90, 180, fill=col + (255,), width=w)
    d.arc([P(x1 - 28), P(y1 - 28), P(x1), P(y1)], 0, 90, fill=col + (255,), width=w)
    d.line([P(x0 + 14), P(y1), P(x1 - 14), P(y1)], fill=col + (255,), width=w)
    r = 30; bx, by = cx, y1 + 42
    d.ellipse([P(bx - r), P(by - r), P(bx + r), P(by + r)], fill=(GOLD if hl > 0 else (40, 50, 90)) + (255,), outline=(255, 255, 255, 200), width=P(3))
    txt(d, str(g), bx, by, 34, DARK if hl > 0 else WHITE, 1)
def frame(t):
    fr = bg(); d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    L = levels(t)
    if t < T_REVEAL:
        txt(d, 'WHICH GLASS', 540, 255, 84, WHITE, 1, stroke=6, shadow=True)
        txt(d, 'FILLS FIRST?', 540, 345, 84, CYAN, 1, stroke=6, shadow=True)
    else:
        txt(d, 'THE ANSWER', 540, 255, 60, CYAN, 1, stroke=5)
        txt(d, f'GLASS {WINNER}', 540, 345, 110 * back(prog(t, T_REVEAL, 0.4)), GOLD, 1, stroke=7, shadow=True)
    for i, p in enumerate(PIPES): pipe(d, p, flowing(i, t), t)
    # tap
    d.rounded_rectangle([P(500), P(395), P(580), P(430)], radius=P(10), fill=PIPE_C + (255,))
    d.rectangle([P(527), P(430), P(553), P(458)], fill=PIPE_C + (255,))
    on = t >= T_TAP
    d.ellipse([P(465), P(398), P(495), P(428)], fill=(GREEN if on else RED) + (255,))
    if on: stream(d, 540, 458, bot(1) - L[1] * GH, 16 * min(1, (t - T_TAP) / 0.2))
    for i, p in enumerate(PIPES):   # pouring streams from pipe ends
        if not p['blocked'] and flowing(i, t) >= p['len']:
            delay = p['len'] / SPEED; k = int((t - T_TAP - delay) / DT)
            if 0 <= k < len(OUT_HIST[i]) and OUT_HIST[i][k] > 0 or (k >= len(OUT_HIST[i]) and OUT_HIST[i][-1] > 0):
                x, y = p['pts'][-1]; stream(d, x, y, bot(p['tgt']) - L[p['tgt']] * GH)
    hl = prog(t, T_REVEAL, 0.3)
    for g in G: glass(d, g, L[g], t, hl if g == WINNER else 0)
    if t >= T_REVEAL:
        cx, cy = G[WINNER]; u = eo(prog(t, T_REVEAL, 0.5)); r = 130 * u + 1
        d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], outline=GOLD + (int(255 * u),), width=P(7))
    # bottom
    if t < T_TAP:
        k = math.ceil(T_TAP - 1.2 - t)
        if t > 1.0 and k >= 1: txt(d, str(k), 540, 1580, 120 * back(prog(1 - ((T_TAP - 1.2 - t) % 1.0), 0, 0.25)), YEL, 1, stroke=7)
        txt(d, 'RED  = BLOCKED', 540, 1680, 40, (255, 120, 130), prog(t, 0.3, 0.3), stroke=3)
        txt(d, 'COMMENT YOUR ANSWER', 540, 1745, 44, WHITE, prog(t, 0.6, 0.3), stroke=4)
        if k < 1: txt(d, 'OPENING THE TAP…', 540, 1580, 60, CYAN, 1, stroke=5)
    elif t < T_REVEAL:
        txt(d, 'WATCH CLOSELY…', 540, 1600, 56, CYAN, 1, stroke=5)
    else:
        s = back(prog(t, T_REVEAL + 0.5, 0.4))
        txt(d, 'DID YOU GET IT?', 540, 1590, 64 * s, WHITE, 1, stroke=5)
        txt(d, 'Follow the water, not the pipes', 540, 1670, 40, GRAY, prog(t, T_REVEAL + 1.0, 0.4), stroke=3)
        pill(d, cta_word() + '  +1 PUZZLE A DAY', 540, 1760, 36, cta_col(), WHITE, back(prog(t, T_REVEAL + 1.4, 0.4)) * (1 + 0.04 * math.sin(t * 7)))
    return fr
if __name__ == "__main__":
    if sys.argv[1] == "info":
        print('WINNER', WINNER, 't_win', round(T_WIN, 2), 'TOTAL', round(TOTAL, 2), 'pipe on', {i: (round(v, 2) if v else None) for i, v in PIPE_ON.items()})
    else: cli(frame, TOTAL, HERE)
