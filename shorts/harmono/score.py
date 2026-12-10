"""ASMR score for the harmonograph: pen-on-paper scratch whose loudness follows the real pen speed and whose
stereo position follows the pen; a quiet open-fifth pad (the 3:2 drawing ratio is a musical fifth) and sparse bells."""
import os, sys, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp
import curve as C
sc = Score(C.TOTAL + 1, seed=11); rng = sc.rng
N = int(C.TOTAL * SR); t = np.arange(N) / SR
# --- pen scratch ---
u = np.clip((t - C.T0) / (C.T1 - C.T0), 0, 1); s = u * C.SIM
ii = np.minimum((s / C.DS).astype(int), len(C.S_ALL) - 1)
spd = C.SPEED[ii] * C.SIM / (C.T1 - C.T0)          # screen units per video second
spd = spd / np.percentile(spd[(t > C.T0) & (t < C.T1)], 95)
on = ((t > C.T0) & (t < C.T1)).astype(float)
on = sosfilt(butter(1, 8, fs=SR, output='sos'), on)
nz = sosfilt(butter(2, [1600, 7000], btype='band', fs=SR, output='sos'), rng.standard_normal(N))
grain = 1 + 0.6 * lp(rng.standard_normal(N), 60) / 0.05
grain = np.clip(grain, 0.2, 2.2)
lo = sosfilt(butter(2, [300, 900], btype='band', fs=SR, output='sos'), rng.standard_normal(N)) * 0.35
scr = (nz + lo) * grain * np.clip(spd, 0, 1.3) ** 0.8 * on * 0.12
pan = np.clip(C.X_ALL[ii] * 0.6, -0.6, 0.6)
sc.L[:N, 0] += scr * np.cos((pan + 1) * np.pi / 4) * 1.414
sc.L[:N, 1] += scr * np.sin((pan + 1) * np.pi / 4) * 1.414
# pen down / pen lift taps
for tt, g in ((C.T0, 0.25), (C.T1, 0.15)):
    n = int(0.08 * SR); k = np.arange(n) / SR
    sc.add(np.sin(2 * np.pi * 220 * k) * np.exp(-k / 0.01) + lp(rng.standard_normal(n), 3000) * np.exp(-k / 0.004), tt, g)
# --- open-fifth pad (D / A) + sparse bells ---
sc.pad(['D2', 'A2', 'D3', 'A3'], 0.0, 12.5, 0.05, 600, att=3.0, rel=3.0)
sc.pad(['D2', 'A2', 'E3', 'A3'], 11.0, 11.0, 0.05, 650, att=3.0, rel=3.0)
sc.pad(['B1', 'F#2', 'D3', 'A3'], 21.0, 10.5, 0.05, 650, att=3.0, rel=3.0)
sc.pad(['D2', 'A2', 'F#3', 'A3', 'E4'], 30.5, 5.5, 0.06, 800, att=1.2, rel=2.5)
bells = ['A4', 'F#4', 'D5', 'E4', 'A4', 'B4', 'F#5', 'D5', 'A4']
for k, nte in enumerate(bells): sc.bell(nte, 3.2 + k * 3.1, 0.06, (-0.3 if k % 2 else 0.3))
sc.bell('D5', C.T1 + 0.2, 0.08, 0.0); sc.bell('A5', C.T1 + 0.9, 0.05, 0.2)
L = sc.L
ir_n = int(2.0 * SR); t2 = np.arange(ir_n) / SR
ir = rng.standard_normal((ir_n, 2)) * np.exp(-t2 / 0.5)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 5000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L + wet * 0.35).T, 35).T[:N]
f = int(0.8 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.2) / np.tanh(1.2) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
