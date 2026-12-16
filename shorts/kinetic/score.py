"""Kinetic sculpture score: slow evolving pad (one chord per shape), soft chimes that follow the wave front (a pentatonic
note each time a crest passes the centre row), a low air drone and a final 'settle' cluster. Self-synthesised."""
import os, sys, math, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
sys.argv = ['x', 'info']; import video as V
TOTAL = V.TOTAL; SEQ = V.SEQ
sc = Score(TOTAL + 1, seed=21); rng = np.random.default_rng(8)
CH = [['D3', 'A3', 'E4', 'F#4'], ['B2', 'F#3', 'D4', 'A4'], ['G2', 'D3', 'B3', 'F#4'], ['E3', 'B3', 'D4', 'G4'],
      ['A2', 'E3', 'C#4', 'G#4'], ['F#2', 'C#3', 'A3', 'E4'], ['D3', 'A3', 'F#4', 'B4']]
for i, (ts, f) in enumerate(SEQ):
    te = SEQ[i + 1][0] if i + 1 < len(SEQ) else TOTAL
    sc.pad(CH[i], max(0, ts - 0.8), te - ts + 2.4, 0.06, 900 + 120 * i, att=1.6, rel=2.4)
PENT = ['D5', 'E5', 'F#5', 'A5', 'B5', 'D6', 'E6', 'F#6', 'A6']
# chime when the height of a 'probe' sphere crosses upward through zero (wave front passing)
probes = [0, 7, 14, 112, 210, 224, 105, 119]
tt = np.arange(0, 30.0, 1 / 60); last = {}
prev = None
for t in tt:
    h = V.heights(t)
    if prev is not None:
        for j, p in enumerate(probes):
            if prev[p] < 0 <= h[p] and t - last.get(p, -9) > 0.5:
                last[p] = t; n = PENT[(j * 2 + int(t / 3)) % len(PENT)]
                sc.bell(n, t, 0.035, (j / (len(probes) - 1)) * 1.4 - 0.7)
    prev = h
# air drone
n = int(TOTAL * SR); t = np.arange(n) / SR
air = lp(rng.standard_normal(n), 400) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 9)); sc.add(air, 0, 0.05, 0)
sub = np.sin(2 * np.pi * 36.7 * t) * 0.5; sub[:SR * 2] *= np.linspace(0, 1, SR * 2); sc.add(sub, 0, 0.05, 0)
# settle: cascade of descending soft marimba as rows fall flat
for r in range(15):
    sc.marimba(PENT[::-1][r % len(PENT)], 30.0 + r * 0.075, 0.04, (r - 7) / 9)
L = sc.L; rg = sc.rng
ir_n = int(3.2 * SR); ti = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-ti / 0.9)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 5500)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.75 + wet * 0.55).T, 30).T[:int(TOTAL * SR)]
fade = np.ones(len(mix)); nf = int(1.5 * SR); fade[-nf:] = np.linspace(1, 0, nf); mix *= fade[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.2) / np.tanh(1.2) * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
