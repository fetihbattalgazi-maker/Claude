"""Ambient score for DRIFT (~4 min): slow evolving pads (Dmaj9 - Bm11 - Gmaj7#11 - Em9), sub drone, sparse soft bells,
air texture, a gentle swell at every image crossfade. Long reverb. Entirely synthesized (no credits)."""
import os, sys, wave, math
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, bp, hz
sys.argv = ['x', 'info']
import video as V
T = V.TOTAL; sc = Score(T + 8, seed=21); rng = np.random.default_rng(8)
CH = [(['D3', 'A3', 'C#4', 'E4', 'F#4'], 'D2'), (['B2', 'F#3', 'A3', 'D4', 'E4'], 'B1'),
      (['G2', 'D3', 'F#3', 'A3', 'C#4'], 'G1'), (['E3', 'B3', 'D4', 'F#4', 'G4'], 'E2')]
SEG = 16.0; k = 0; t0 = 0.0
while t0 < T:
    ch, root = CH[k % 4]
    sc.pad(ch, t0, SEG + 2, 0.11, 900 + 300 * math.sin(k * 0.9), att=5.0, rel=6.0)
    n = int((SEG + 6) * SR); tt = np.arange(n) / SR; f = hz(root)
    drone = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(4 * np.pi * f * tt)) * sc.env(n, 4.0, 6.0)
    sc.add(drone, t0, 0.10)
    # sparse bells from the chord, an octave or two up
    tb = t0 + rng.uniform(1.5, 3.5)
    while tb < t0 + SEG - 1:
        nt = rng.choice(ch); o = int(nt[-1]) + int(rng.choice([1, 2])); nt = nt[:-1] + str(min(6, o))
        sc.bell(nt, tb, 0.035 + 0.02 * rng.random(), float(rng.uniform(-0.7, 0.7)))
        tb += rng.uniform(2.0, 4.5)
    k += 1; t0 += SEG
# air texture
n = int((T + 4) * SR); tt = np.arange(n) / SR
air = lp(hp(rng.standard_normal(n), 300), 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 23.0)) * 0.012
sc.add(air, 0, 1.0, -0.2); sc.add(lp(hp(rng.standard_normal(n), 400), 2200) * 0.010, 0, 1.0, 0.25)
# swell at each crossfade
for j in range(1, V.N):
    tc = j * V.STEP; m = int(5.0 * SR); tt2 = np.arange(m) / SR
    sw = bp(rng.standard_normal(m), 500, 3000) * np.sin(np.pi * tt2 / 5.0) ** 2
    sc.add(sw, tc - 1.0, 0.03, 0.0)
L = sc.L; ir_n = int(5.0 * SR); ti = np.arange(ir_n) / SR
ir = rng.standard_normal((ir_n, 2)) * np.exp(-ti / 1.4)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 4500)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.6 + wet * 0.7).T, 30).T[:int(T * SR)]
fi, fo = int(3 * SR), int(5 * SR); mix[:fi] *= np.linspace(0, 1, fi)[:, None]; mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.1) / np.tanh(1.1) * 0.8
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'ambient.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', round(len(mix) / SR, 1))
