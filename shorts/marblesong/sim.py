"""Marble song: every note of Beethoven's 'Ode to Joy' (public domain) is one marble that drops onto the tuned bar of that
pitch exactly on the beat, bounces off and falls away. Shared by video.py and score.py."""
import math, random
BPM_Q = 0.40                                   # seconds per quarter note
NOTES = ['C4', 'D4', 'E4', 'F4', 'G4', 'A4', 'B4', 'C5']
MEL = ('E4 1,E4 1,F4 1,G4 1,G4 1,F4 1,E4 1,D4 1,C4 1,C4 1,D4 1,E4 1,E4 1.5,D4 .5,D4 2,'
       'E4 1,E4 1,F4 1,G4 1,G4 1,F4 1,E4 1,D4 1,C4 1,C4 1,D4 1,E4 1,D4 1.5,C4 .5,C4 2'
       '')
T0 = 1.6
EVENTS = []                                    # (time, note index)
t = T0
for tok in [x for x in MEL.split(',') if x.strip()]:
    n, b = tok.split(); EVENTS.append((t, NOTES.index(n))); t += float(b) * BPM_Q
# final flourish: C E G C up the bars
for k, n in enumerate(['C4', 'E4', 'G4', 'C5']): EVENTS.append((t + 0.4 + k * 0.16, NOTES.index(n)))
END_NOTE = t + 0.4 + 3 * 0.16
TOTAL = round(END_NOTE + 3.2, 2)
NB = len(NOTES); BW, BH = 108, 30
def bar_pos(i): return 128 + i * 118, 1380 - i * 84
G = 2400.0; R = 22; SPAWN_Y = 380
rng = random.Random(4)
MARBLES = []
for (th, i) in EVENTS:
    bx, by = bar_pos(i); y_hit = by - BH / 2 - R
    tf = math.sqrt(2 * (y_hit - SPAWN_Y) / G); v_hit = G * tf
    MARBLES.append({'th': th, 'i': i, 'x': bx + rng.uniform(-12, 12), 'yh': y_hit, 'tf': tf,
                    'vb': -0.42 * v_hit, 'vx': rng.choice([-1, 1]) * rng.uniform(90, 200)})
def mpos(m, t):
    if t < m['th'] - m['tf']: return None
    if t < m['th']:
        dt = m['th'] - t; return m['x'], m['yh'] - 0.5 * G * dt * dt, 1.0
    dt = t - m['th']; y = m['yh'] + m['vb'] * dt + 0.5 * G * dt * dt
    if y > 1700: return None
    return m['x'] + m['vx'] * dt, y, max(0.0, 1 - max(0, y - 1450) / 250)
