"""Scale-shock score: a clock tick that speeds up with the counter (tick rate follows the counting speed, capped),
a riser into each answer, a deep impact on every reveal, a whoosh on each zoom-out, a low drone that darkens per section,
and an Ice-Age cold pad at the end. Self-synthesised, no samples."""
import os, sys, math, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
sys.argv = ['x', 'info']; import video as V
TOTAL = V.TOTAL; SEC = V.SEC
sc = Score(TOTAL + 1, seed=5); rng = np.random.default_rng(2)
def tick(t0, f, g):
    n = int(0.03 * SR); tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * tt) + 0.5 * rng.standard_normal(n)) * np.exp(-tt / 0.004); sc.add(hp(s, 1500), t0, g, 0)
for i, (s0, s1, *_r) in enumerate(SEC):
    t = s0; k = 0
    while t < s1:
        p = (t - s0) / (s1 - s0); rate = 3 + 22 * p ** 1.5
        tick(t, 3000 if k % 2 else 2400, 0.05); t += 1 / rate; k += 1
    m = int((s1 - s0) * SR); tt = np.arange(m) / SR; fr_ = 200 * 2 ** (tt / (s1 - s0) * 2)
    rs = lp(np.sin(2 * np.pi * np.cumsum(fr_) / SR) + 0.5 * rng.standard_normal(m), 3000) * (tt / (s1 - s0)) ** 2
    sc.add(rs, s0, 0.03, 0)
    n = int(2.0 * SR); tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (40 * tt + 60 * 0.06 * (1 - np.exp(-tt / 0.06)))) * np.exp(-tt / 0.6)
    sc.add(boom, s1, 0.35, 0); sc.add(hp(rng.standard_normal(int(0.3 * SR)) * np.exp(-np.arange(int(0.3 * SR)) / SR / 0.05), 2000), s1, 0.05, 0)
    sc.bell(['E5', 'C5', 'A4'][i], s1 + 0.05, 0.08, 0)
    if i > 0:
        m = int(1.2 * SR); tw = np.arange(m) / SR; w = lp(rng.standard_normal(m), 2500) * np.sin(np.pi * tw / 1.2) ** 2
        sc.add(w, s0 - 1.4, 0.07, 0)
sc.pad(['A2', 'E3', 'C4', 'E4'], 0, 8.5, 0.05, 800, att=1.0, rel=1.5)
sc.pad(['F2', 'C3', 'A3', 'E4'], 8.0, 8.5, 0.05, 700, att=1.0, rel=1.5)
sc.pad(['D2', 'A2', 'F3', 'C4'], 16.0, 9.0, 0.055, 600, att=1.0, rel=1.5)
sc.pad(['A1', 'E2', 'B2', 'G3', 'D4'], 24.5, TOTAL - 24.5 + 0.5, 0.07, 1200, att=1.5, rel=2.0)
L = sc.L; rg = sc.rng
ir_n = int(2.2 * SR); ti = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-ti / 0.5)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 6000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.85 + wet * 0.35).T, 28).T[:int(TOTAL * SR)]
fade = np.ones(len(mix)); nf = int(1.2 * SR); fade[-nf:] = np.linspace(1, 0, nf); mix *= fade[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.5) / np.tanh(1.5) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
