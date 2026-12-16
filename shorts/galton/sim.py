"""Galton board simulation shared by video.py and score.py: 400 steel balls, 12 rows of pegs, 13 bins."""
import math, random
N = 400; ROWS = 12; NB = ROWS + 1; DX = 69; X0 = 540
PEG_Y0, PEG_DY = 470, 33; BIN_TOP, BIN_BOT = 885, 1500; R = 10; ROW_DT = 0.07; G = 2600.0
REL0, REL_SPAN = 1.2, 26.0; TOTAL = 34.0
def peg(r, j): return X0 + (j - r / 2) * DX, PEG_Y0 + r * PEG_DY
def bin_x(b): return X0 + (b - ROWS / 2) * DX
rng = random.Random(7)
BALLS = []
for i in range(N):
    rel = REL0 + REL_SPAN * (i / N) ** 0.85
    ch = [rng.random() < 0.5 for _ in range(ROWS)]
    BALLS.append({'rel': rel, 'ch': ch, 'bin': sum(ch)})
# arrival in bin + slot (order of arrival)
for b in BALLS:
    t_last = b['rel'] + 0.18 + ROWS * ROW_DT
    b['t_exit'] = t_last
order = sorted(range(N), key=lambda i: BALLS[i]['t_exit'])
cnt = [0] * NB
for i in order:
    b = BALLS[i]; s = cnt[b['bin']]; cnt[b['bin']] += 1; b['slot'] = s
    col, row = s % 3, s // 3
    b['sx'] = bin_x(b['bin']) + (col - 1) * 20.5 + (5 if row % 2 else 0) * (1 if col < 2 else -1)
    b['sy'] = BIN_BOT - R - 1 - row * 19.2
    y_from = PEG_Y0 + (ROWS - 1) * PEG_DY - 14
    b['t_land'] = b['t_exit'] + math.sqrt(2 * max(1.0, b['sy'] - y_from) / G)
def pos(b, t):
    """position of ball b at time t, or None if not yet released"""
    if t < b['rel']: return None
    lt = t - b['rel']
    if lt < 0.18:                                    # drop from funnel onto the first peg
        u = lt / 0.18; return X0, 400 + (PEG_Y0 - 14 - 400) * u * u
    k = (lt - 0.18) / ROW_DT
    if k < ROWS - 1:
        r = int(k); u = k - r; j = sum(b['ch'][:r])
        xa, ya = peg(r, j); xb, yb = peg(r + 1, j + (1 if b['ch'][r] else 0))
        e = 0.5 - 0.5 * math.cos(math.pi * u)
        return xa + (xb - xa) * e, ya - 14 + (yb - ya) * u * u - 10 * math.sin(math.pi * u)
    if t < b['t_land']:                              # last bounce off the bottom row, then free fall into the bin
        j = sum(b['ch'][:ROWS - 1]); xa, ya = peg(ROWS - 1, j); ya -= 14
        ft = t - b['t_exit'] + 0.0; ft = max(0.0, ft)
        tot = b['t_land'] - b['t_exit']; u = min(1, ft / tot) if tot > 0 else 1
        x = xa + (b['sx'] - xa) * (0.5 - 0.5 * math.cos(math.pi * min(1, u * 1.6)))
        return x, ya + 0.5 * G * ft * ft
    return b['sx'], b['sy']
