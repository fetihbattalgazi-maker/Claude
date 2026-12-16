"""Marble elimination race physics. 8 marbles drop through a fixed obstacle course (peg fields, zigzag ramps, spinning
bars). At each checkpoint, the marble in last place when the leader crosses is eliminated; 3 reach the finish (podium).
Course is fixed; the seed only jitters start positions. Units = design px (x 60..1020)."""
import math, random
FPS, SUB = 30, 10
DT = 1 / (FPS * SUB)
G = 1500; R = 23; REST = 0.45; FRIC = 0.9993
XL, XR = 60, 1020
NAMES = ['RED', 'ORANGE', 'YELLOW', 'GREEN', 'CYAN', 'BLUE', 'PURPLE', 'PINK']
COLS = [(240, 60, 60), (255, 145, 40), (250, 215, 50), (60, 210, 100), (50, 215, 235), (60, 110, 255), (165, 80, 245), (255, 100, 190)]
GATE_T = 1.2
CHECK = [1900, 3700, 5000, 6600, 7800]; FINISH = 8400
SEGS = []; PEGS = []; SPIN = []  # SPIN: (cx, cy, L, omega, phase)
def build():
    SEGS.clear(); PEGS.clear(); SPIN.clear()
    SEGS.append(((XL, -400), (XL, FINISH + 600))); SEGS.append(((XR, -400), (XR, FINISH + 600)))
    # start funnel
    SEGS.append(((XL, 250), (440, 420))); SEGS.append(((XR, 250), (640, 420)))
    y = 560
    while y < 1800:  # peg field
        off = 55 if (int(y) // 95) % 2 else 0
        x = XL + 60 + off
        while x < XR - 55: PEGS.append((x, y, 11)); x += 110
        y += 95
    y = 1980; side = 0
    for i in range(6):  # zigzag ramps
        if side == 0: SEGS.append(((XL, y), (XR - 150, y + 160)))
        else: SEGS.append(((XR, y), (XL + 150, y + 160)))
        side ^= 1; y += 280
    for j, (cx, cy, om) in enumerate([(330, 3850, 2.4), (750, 4050, -2.8), (300, 4300, 3.1), (760, 4550, -2.2), (540, 4780, 2.6)]):
        SPIN.append((cx, cy, 300, om, j))
    for (px, py) in [(540, 3900), (540, 4200), (130, 4100), (950, 4350), (540, 4450), (150, 4650), (930, 4800)]: PEGS.append((px, py, 22))
    y = 5150; side = 1
    for i in range(5):
        if side == 0: SEGS.append(((XL, y), (XR - 170, y + 150)))
        else: SEGS.append(((XR, y), (XL + 170, y + 150)))
        PEGS.append(((XR - 90) if side == 0 else (XL + 90), y + 230, 16))
        side ^= 1; y += 290
    y = 6750
    while y < 7650:
        off = 40 if (int(y) // 80) % 2 else 0
        x = XL + 70 + off
        while x < XR - 60: PEGS.append((x, y, 9)); x += 80
        y += 80
    SEGS.append(((XL, 7800), (430, 8050))); SEGS.append(((XR, 7800), (650, 8050)))
    SEGS.append(((430, 8050), (430, FINISH + 600))); SEGS.append(((650, 8050), (650, FINISH + 600)))
build()
def spin_seg(s, t):
    cx, cy, L, om, ph = s; a = ph * 1.1 + om * t
    dx, dy = math.cos(a) * L / 2, math.sin(a) * L / 2
    return (cx - dx, cy - dy), (cx + dx, cy + dy), om, (cx, cy)
def collide_seg(m, a, b, om=0.0, c=None):
    ax, ay = a; bx, by = b; px, py = m[0], m[1]
    vx, vy = bx - ax, by - ay; L2 = vx * vx + vy * vy
    u = max(0, min(1, ((px - ax) * vx + (py - ay) * vy) / L2)); qx, qy = ax + u * vx, ay + u * vy
    dx, dy = px - qx, py - qy; d2 = dx * dx + dy * dy
    if d2 >= R * R or d2 == 0: return False
    d = math.sqrt(d2); nx, ny = dx / d, dy / d
    m[0] += nx * (R - d); m[1] += ny * (R - d)
    sx = sy = 0.0
    if om: sx, sy = -om * (qy - c[1]), om * (qx - c[0])
    rvx, rvy = m[2] - sx, m[3] - sy; vn = rvx * nx + rvy * ny
    if vn < 0:
        rvx -= (1 + REST) * vn * nx; rvy -= (1 + REST) * vn * ny
        m[2], m[3] = rvx * FRIC + sx, rvy * FRIC + sy
        return -vn
    return False
def run(seed, t_max=60):
    rng = random.Random(seed)
    order = list(range(8)); rng.shuffle(order)
    M = []
    for slot, i in enumerate(order):
        M.append([140 + slot * 115 + rng.uniform(-8, 8), 150 + rng.uniform(-30, 30), rng.uniform(-40, 40), 0.0, i])
    alive = [True] * 8; out_t = [None] * 8; fin = []; fin_t = {}; elim = []; hits = []
    frames = []; t = 0.0; ci = 0; leaders = []
    while t < t_max:
        for _ in range(SUB):
            for m in M:
                if m[1] > FINISH + 400 or not alive[m[4]]: continue
                m[3] += G * DT; m[2] *= 0.9997; m[0] += m[2] * DT; m[1] += m[3] * DT
            for m in M:
                if not alive[m[4]]: continue
                for (a, b) in SEGS:
                    if abs(m[1] - (a[1] + b[1]) / 2) > abs(a[1] - b[1]) / 2 + 40: continue
                    v = collide_seg(m, a, b)
                    if v and v > 250: hits.append((t, 's', m[4], v, m[0]))
                if t < GATE_T: collide_seg(m, (XL, 260), (XR, 260))
                for (px, py, pr) in PEGS:
                    dx, dy = m[0] - px, m[1] - py
                    if abs(dx) > R + pr or abs(dy) > R + pr: continue
                    d2 = dx * dx + dy * dy
                    if d2 < (R + pr) ** 2 and d2 > 0:
                        d = math.sqrt(d2); nx, ny = dx / d, dy / d; m[0] += nx * (R + pr - d); m[1] += ny * (R + pr - d)
                        vn = m[2] * nx + m[3] * ny
                        if vn < 0:
                            m[2] -= (1 + REST) * vn * nx; m[3] -= (1 + REST) * vn * ny
                            m[2] += (12 if dx >= 0 else -12)
                            if -vn > 250: hits.append((t, 'p', m[4], -vn, m[0]))
                for s in SPIN:
                    if abs(m[1] - s[1]) > 190: continue
                    a, b, om, c = spin_seg(s, t); v = collide_seg(m, a, b, om, c)
                    if v and v > 250: hits.append((t, 'b', m[4], v, m[0]))
            for i in range(8):
                for j in range(i + 1, 8):
                    a, b = M[i], M[j]
                    if not (alive[a[4]] and alive[b[4]]): continue
                    dx, dy = b[0] - a[0], b[1] - a[1]; d2 = dx * dx + dy * dy
                    if 0 < d2 < (2 * R) ** 2:
                        d = math.sqrt(d2); nx, ny = dx / d, dy / d; o = (2 * R - d) / 2
                        a[0] -= nx * o; a[1] -= ny * o; b[0] += nx * o; b[1] += ny * o
                        vn = (b[2] - a[2]) * nx + (b[3] - a[3]) * ny
                        if vn < 0:
                            imp = -(1 + 0.8) * vn / 2; a[2] -= imp * nx; a[3] -= imp * ny; b[2] += imp * nx; b[3] += imp * ny
                            if -vn > 200: hits.append((t, 'm', a[4], -vn, a[0]))
            t += DT
        # race logic per frame
        live = [m for m in M if alive[m[4]] and m[4] not in fin_t]
        if live:
            lead = max(live, key=lambda m: m[1])
            if ci < len(CHECK) and lead[1] >= CHECK[ci]:
                last = min([m for m in M if alive[m[4]]], key=lambda m: m[1])
                alive[last[4]] = False; out_t[last[4]] = t; elim.append((t, last[4], ci)); ci += 1
        for m in M:
            if alive[m[4]] and m[4] not in fin_t and m[1] >= FINISH: fin_t[m[4]] = t; fin.append(m[4])
        rank = sorted(range(8), key=lambda i: (0 if i in fin_t else 1, fin.index(i) if i in fin_t else 0, not alive[i], -next(m[1] for m in M if m[4] == i)))
        leaders.append(rank[0])
        frames.append(([(m[0], m[1], m[2], m[3]) if True else None for m in sorted(M, key=lambda m: m[4])], list(alive), rank, t))
        if len(fin) == 3 and t > fin_t[fin[-1]] + 3.5: break
        if t > 8 and max(m[1] for m in M) < 400: break
    return dict(frames=frames, elim=elim, fin=fin, fin_t=fin_t, hits=hits, leaders=leaders, t=t)
if __name__ == '__main__':
    import sys
    for s in range(int(sys.argv[1]), int(sys.argv[2])):
        r = run(s)
        lc = sum(1 for a, b in zip(r['leaders'], r['leaders'][1:]) if a != b)
        ft = [round(r['fin_t'][i], 2) for i in r['fin']]
        print(s, round(r['t'], 1), 'fin', [NAMES[i] for i in r['fin']], ft, 'lead changes', lc, 'elim', [(round(a, 1), NAMES[b]) for a, b, c in r['elim']], flush=True)
