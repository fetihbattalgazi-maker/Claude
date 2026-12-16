"""Sunflower spiral audio: each seed is a soft kalimba-like pluck; its pitch comes from the seed's angle (pentatonic, so
the golden-angle walk turns into a gently wandering melody), thinned when seeds arrive fast. A warm pad grows with the
head; two bright swells mark the 34 and 55 spirals. Self-synthesised."""
import os, sys, wave, math
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
sys.argv = ['x', 'info']
import video as V
sc = Score(V.TOTAL + 1, seed=8)
SCALE = ['G3', 'A3', 'B3', 'D4', 'E4', 'G4', 'A4', 'B4', 'D5', 'E5', 'G5']
cache = {}
def pluck(note):
    if note not in cache:
        n = int(1.2 * SR); t = np.arange(n) / SR; f = hz(note)
        s = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.42) + 0.22 * np.sin(2 * np.pi * f * 5.1 * t) * np.exp(-t / 0.05)
        s[:30] *= np.linspace(0, 1, 30); cache[note] = s
    return cache[note]
last = -1.0
for n, (x, y, s, c, ts) in enumerate(V.SEEDS):
    if ts - last < 0.045: continue
    last = ts; a = (n * V.GA) % (2 * math.pi); k = int(a / (2 * math.pi) * len(SCALE))
    sc.add(pluck(SCALE[k]), ts, 0.14, (x - 540) / 600 * 0.8)
sc.pad(['G2', 'D3', 'B3'], 0.0, 9.0, 0.05, 700, att=2.0, rel=2.0)
sc.pad(['E2', 'B2', 'G3', 'D4'], 8.0, 5.5, 0.05, 800, att=2.0, rel=2.0)
sc.pad(['C3', 'G3', 'E4'], 13.0, 2.0, 0.06, 900, att=0.5, rel=1.0)
sc.pad(['G2', 'D3', 'B3', 'D5'], 14.8, V.TOTAL - 14.8, 0.06, 900, att=0.6, rel=1.5)
for k, nt in enumerate(['B4', 'D5', 'G5']): sc.bell(nt, 13.3 + k * 0.12, 0.06)
for k, nt in enumerate(['D5', 'G5', 'B5']): sc.bell(nt, 15.0 + k * 0.12, 0.06)
L = sc.L; rg = sc.rng
ir_n = int(2.4 * SR); tt = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-tt / 0.6)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 5500)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.8 + wet * 0.45).T, 40).T[:int(V.TOTAL * SR)]
nf = int(1.2 * SR); mix[-nf:] *= np.linspace(1, 0, nf)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.3) / np.tanh(1.3) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
