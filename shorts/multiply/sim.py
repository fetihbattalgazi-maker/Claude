"""'Every bounce = +1 ball': balls fly in straight lines inside a ring; each wall hit spawns one new ball at the hit point
(direction rotated a few degrees) until 500 balls. Fixed-step simulation, recorded once per video frame; bounce events
(time, angle on the ring) drive the score."""
import math
import numpy as np
FPS = 30; SUB = 8; DT = 1 / (FPS * SUB)
CX, CY, RING, BR = 540, 900, 410, 9
CAP = 500; T_START = 0.5; TOTAL = 15.0; SPEED = 500.0; SPAWN_P = 0.72
rng = np.random.default_rng(3)
pos = np.zeros((CAP, 2)); vel = np.zeros((CAP, 2)); born = np.full(CAP, 1e9); n = 0
pos[0] = (CX, CY - 150); ang = 0.35; vel[0] = (SPEED * math.cos(ang), SPEED * math.sin(ang)); n = 1; born[0] = T_START
FR_POS = []; FR_N = []; EVENTS = []      # EVENTS: (t, angle on ring)
t = 0.0
for f in range(int(TOTAL * FPS) + 1):
    for s in range(SUB):
        if t >= T_START:
            pos[:n] += vel[:n] * DT
            d = pos[:n] - (CX, CY); r = np.hypot(d[:, 0], d[:, 1]); hit = np.where(r >= RING - BR)[0]
            for i in hit:
                nrm = d[i] / r[i]; vn = vel[i] @ nrm
                if vn <= 0: continue
                vel[i] -= 2 * vn * nrm; pos[i] = (CX, CY) + nrm * (RING - BR - 0.5)
                EVENTS.append((t, math.atan2(nrm[1], nrm[0]), n))
                if n < CAP and rng.random() < SPAWN_P:
                    a = rng.uniform(0.45, 1.2) * rng.choice([-1, 1]); c, s_ = math.cos(a), math.sin(a)
                    v = vel[i]; pos[n] = pos[i]; vel[n] = (v[0] * c - v[1] * s_, v[0] * s_ + v[1] * c); born[n] = t; n += 1
        t += DT
    FR_POS.append(pos[:n].copy()); FR_N.append(n)
BORN = born
T_CAP = next((e[0] for e in EVENTS if e[2] >= CAP - 1), TOTAL)
