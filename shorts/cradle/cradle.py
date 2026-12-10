"""Newton's cradle motion model (shared by video.py and score.py). Idealised: k balls in -> k balls out,
amplitude loses 1.2% per collision. Phases: 1 ball, 2 balls, 3 balls, 1 ball from each side."""
import math
NB = 5; L = 460.0; R = 56.0; TH0 = math.radians(26); G_T = 2 * math.pi * math.sqrt(L / 2.0 / 9.81 / 100)  # visual period
T = 0.86; DAMP = 0.988
PHASES = [(1, 9.6), (2, 9.6), (3, 9.6), ('both', 9.0)]
XF = 0.7
STARTS = []; t = 0.0
for _, dur in PHASES: STARTS.append(t); t += dur
TOTAL = t
def phase_at(t):
    for i in range(len(PHASES) - 1, -1, -1):
        if t >= STARTS[i]: return i, t - STARTS[i]
    return 0, t
def angles(t):
    """list of 5 angles (rad, + = swing to the right) and collision count"""
    i, tau = phase_at(t); kind = PHASES[i][0]; a = [0.0] * NB
    if kind == 'both':
        n = int((tau + T / 4) // (T / 2)); amp = TH0 * DAMP ** n
        m = amp * abs(math.cos(2 * math.pi * tau / T))
        a[0] = -m; a[-1] = m; return a
    k = kind
    if tau < T / 4:
        m = TH0 * math.cos(2 * math.pi * tau / T)
        for j in range(k): a[j] = -m
        return a
    s = tau - T / 4; n = int(s // (T / 2)); u = s - n * T / 2; amp = TH0 * DAMP ** n
    m = amp * math.sin(2 * math.pi * u / T)
    if n % 2 == 0:
        for j in range(NB - k, NB): a[j] = m
    else:
        for j in range(k): a[j] = -m
    return a
def collisions():
    """(time, strength, k)"""
    out = []
    for i, (kind, dur) in enumerate(PHASES):
        t0 = STARTS[i]; c = T / 4; n = 0
        while c < dur - 0.15:
            out.append((t0 + c, DAMP ** n, 2 if kind == 'both' else kind)); c += T / 2; n += 1
    return out
