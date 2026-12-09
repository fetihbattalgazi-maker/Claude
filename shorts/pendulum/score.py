"""ASMR score for the pendulum wave: each pendulum = one pentatonic note (marimba) at its right turning point,
a soft wood click at its left turning point, quiet Cmaj9 drone. Rendered for 2 cycles and the 2nd cycle kept,
so the audio loops seamlessly with the video (all pendulums re-sync at GAMMA)."""
import os, sys, math, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
GAMMA = 40.0; NP = 15
FREQ = [(20 + k) / GAMMA for k in range(NP)]
NOTES = ['C3', 'D3', 'E3', 'G3', 'A3', 'C4', 'D4', 'E4', 'G4', 'A4', 'C5', 'D5', 'E5', 'G5', 'A5']
sc = Score(2 * GAMMA + 1, seed=91)
def click(t0, f, gain, pan):
    n = int(0.05 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.012); s[:20] *= np.linspace(0, 1, 20); sc.add(s, t0, gain, pan)
for k in range(NP):
    T = 1 / FREQ[k]; n = 0
    while n * T < 2 * GAMMA + 0.5:
        sc.marimba(NOTES[k], n * T, 0.10, 0.45)
        click(n * T + T / 2, 1400 + 60 * k, 0.035, -0.45)
        n += 1
for k in range(4):
    sc.pad(['C3', 'G3', 'D4', 'E4', 'B4'], k * 20.0, 20.0 + 3, 0.05, 700, att=3.0, rel=3.0)
L = sc.L; rng = sc.rng
ir_n = int(2.2 * SR); tt = np.arange(ir_n) / SR
ir = rng.standard_normal((ir_n, 2)) * np.exp(-tt / 0.6)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 5000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.8 + wet * 0.45).T, 40).T
mix = mix[int(GAMMA * SR):int(2 * GAMMA * SR)]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.2) / np.tanh(1.2) * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
