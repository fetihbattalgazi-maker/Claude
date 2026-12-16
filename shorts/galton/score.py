"""ASMR score for the Galton board: a tiny bright tick per peg bounce (pitch jitter, panned by x), a soft metallic clack when a
ball lands (pitch by bin), a quiet warm pad and a gentle rise as the bell curve is revealed. Self-synthesised, no samples."""
import os, sys, math, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp
from sim import *
sc = Score(TOTAL + 1, seed=33); rng = np.random.default_rng(5)
def click(t0, f, gain, pan, tau=0.010, n_s=0.04):
    n = int(n_s * SR); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / tau); s[:16] *= np.linspace(0, 1, 16)
    sc.add(s, t0, gain, pan)
for b in BALLS:
    for r in range(ROWS):
        tt = b['rel'] + 0.18 + r * ROW_DT; j = sum(b['ch'][:r]); x, _ = peg(r, j)
        click(tt, rng.uniform(3200, 4600), 0.010, (x - 540) / 600, tau=0.006, n_s=0.025)
    x = b['sx']; click(b['t_land'], 900 + b['bin'] * 45 + rng.uniform(-30, 30), 0.045, (x - 540) / 600, tau=0.03, n_s=0.12)
sc.pad(['D3', 'A3', 'E4', 'F#4'], 0.0, 16.0, 0.05, 650, att=3.0, rel=3.0)
sc.pad(['B2', 'F#3', 'D4', 'A4'], 15.0, 15.0, 0.05, 650, att=3.0, rel=3.0)
sc.pad(['D3', 'A3', 'D4', 'F#4', 'A4'], 29.0, 5.5, 0.07, 900, att=1.2, rel=2.0)
for k, n in enumerate(['D5', 'F#5', 'A5', 'D6']): sc.marimba(n, 29.6 + k * 0.18, 0.12, 0.0)
L = sc.L; rg = sc.rng
ir_n = int(1.8 * SR); tt = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-tt / 0.45)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 6000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.85 + wet * 0.35).T, 40).T[:int(TOTAL * SR)]
fade = np.ones(len(mix)); nf = int(1.2 * SR); fade[-nf:] = np.linspace(1, 0, nf); mix *= fade[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.3) / np.tanh(1.3) * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
