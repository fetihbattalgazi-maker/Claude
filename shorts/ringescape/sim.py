"""Ring escape: a ball under gravity is trapped inside 10 concentric rotating rings, each with one gap. It bounces off the
innermost intact ring; when it slips through that ring's gap the ring shatters. Records per-frame state + events."""
import math, sys
import numpy as np
FPS = 30; SUB = 16; DT = 1 / (FPS * SUB)
CX, CY = 540, 900; NR = 10; R0, DR, TH = 100, 38, 9; BR = 13
GAP = math.radians(58); G = 950.0; VMIN, VMAX = 560.0, 1050.0
def omega(k): return (0.75 + 0.11 * k) * (1 if k % 2 == 0 else -1)
def radius(k): return R0 + k * DR
def run(seed, t_max=60.0):
    rng = np.random.default_rng(seed)
    p = np.array([0.0, -20.0]); v = np.array([rng.uniform(-260, 260), 0.0]); phase = rng.uniform(0, 2 * math.pi, NR)
    cur = 0; t = 0.0; broke = []; hits = []; frames = []; esc_t = None
    for f in range(int(t_max * FPS)):
        for s in range(SUB):
            v[1] += G * DT; p += v * DT; t += DT
            if cur < NR:
                Rk = radius(cur); dist = math.hypot(*p)
                if dist + BR > Rk - TH / 2:
                    ang = math.atan2(p[1], p[0]); rel = (ang - (phase[cur] + omega(cur) * t)) % (2 * math.pi)
                    margin = (BR + 2) / Rk
                    in_gap = (rel < GAP / 2 - margin) or (rel > 2 * math.pi - GAP / 2 + margin)
                    if not in_gap and dist < Rk + TH:
                        n = p / dist; vn = v @ n
                        if vn > 0:
                            v -= 2 * vn * n
                            tang = np.array([-n[1], n[0]]); v += tang * (omega(cur) * Rk - v @ tang) * 0.08
                            sp = math.hypot(*v); tgt = min(VMAX, max(VMIN, sp * 1.02)); v *= tgt / sp
                            hits.append((t, cur, ang, vn))
                        p = n * (Rk - TH / 2 - BR - 0.3)
                    elif dist - BR > Rk + TH / 2:
                        broke.append((t, cur, ang)); cur += 1
                        if cur == NR: esc_t = t
            if esc_t is not None and t > esc_t + 3.0: break
        frames.append((p.copy(), cur, t))
        if esc_t is not None and t > esc_t + 3.0: break
    return dict(frames=frames, broke=broke, hits=hits, esc=esc_t, phase=phase)
if __name__ == '__main__':
    for seed in range(int(sys.argv[1]), int(sys.argv[2])):
        r = run(seed); b = [round(x[0], 1) for x in r['broke']]
        print(seed, r['esc'] and round(r['esc'], 1), b)
