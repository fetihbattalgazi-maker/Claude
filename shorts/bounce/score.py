"""ASMR score for the bouncing ball: every bounce plays the next note of an original pentatonic melody (bell + marimba),
pitch window rises as the ball grows; very close bounces are thinned; final pop = chord + shimmer. Loop-friendly."""
import os, sys, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp
import sim
FR, BN = sim.run(3.0); T_END = len(FR) / 30; TOTAL = T_END + 0.25 + 0.8 + 0.35
SCALE = ['C', 'D', 'E', 'G', 'A']
MEL = [0, 2, 4, 3, 2, 4, 5, 7, 6, 4, 5, 3, 2, 1, 2, 4]  # scale-degree steps (original motif)
def note(deg):
    o, k = divmod(deg, 5); return SCALE[k] + str(4 + o)
sc = Score(TOTAL + 2, seed=5); last = -1
for i, (t, x, y, _) in enumerate(BN):
    if t - last < 0.045: continue
    last = t; shift = min(5, i // 28)
    nt = note(MEL[i % len(MEL)] + shift); pan = (x - 540) / 420 * 0.7
    sc.bell(nt, t, 0.10, pan); sc.marimba(nt, t, 0.10, pan)
for k, n in enumerate(['C4', 'E4', 'G4', 'C5', 'E5', 'G5']):
    sc.bell(n, T_END + 0.25 + k * 0.03, 0.09, -0.5 + k * 0.2)
n = int(1.2 * SR); tt = np.arange(n) / SR
sc.add(hp(sc.rng.standard_normal(n), 4000) * np.exp(-tt / 0.3), T_END + 0.25, 0.05)
sc.pad(['C3', 'G3', 'E4'], 0, TOTAL, 0.04, 650, att=1.0, rel=0.4)
L = sc.L; ir_n = int(2.0 * SR); ti = np.arange(ir_n) / SR
ir = sc.rng.standard_normal((ir_n, 2)) * np.exp(-ti / 0.5)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 5500)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.8 + wet * 0.4).T, 40).T
tail = mix[int(TOTAL * SR):int((TOTAL + 1.5) * SR)]; mix = mix[:int(TOTAL * SR)].copy()
mix[:len(tail)] += tail  # wrap reverb tail into the start -> seamless loop
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.2) / np.tanh(1.2) * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', round(len(mix) / SR, 2))
