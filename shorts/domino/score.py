"""ASMR sound for the domino short: wooden 'tock' for every placement, crisp clack for every domino hitting the next,
a soft thud for the last one, faint warm pad. All synthesized, loop-friendly (reverb tail wrapped to the start)."""
import os, sys, wave, math
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, bp
import scene as SC
sc = Score(SC.TOTAL + 2, seed=12); rng = np.random.default_rng(3)
def wood(t0, f, gain, pan, dec=0.035, noise=0.5):
    n = int(0.18 * SR); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.71 * t) * np.exp(-t / 0.01)) * np.exp(-t / dec)
    s += noise * bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.004)
    s[:12] *= np.linspace(0, 1, 12); sc.add(s, t0, gain, pan)
for i in range(SC.N):
    x = SC.DOM[i][0]; pan = max(-0.8, min(0.8, x / 9))
    wood(SC.place_t(i) + 0.17, 620 + rng.uniform(-60, 60), 0.10, pan, 0.03, 0.35)        # placed on the table
    wood(SC.fall_t(i) + SC.FALL * 0.75, 1250 + rng.uniform(-120, 120), 0.13, pan, 0.02, 0.8)  # clack into the next one
wood(SC.T_LAST, 180, 0.35, 0, 0.12, 0.3)
sc.pad(['D3', 'A3', 'F#4'], 0, SC.TOTAL, 0.025, 600, att=2.0, rel=1.0)
L = sc.L; ir_n = int(1.2 * SR); ti = np.arange(ir_n) / SR
ir = sc.rng.standard_normal((ir_n, 2)) * np.exp(-ti / 0.25)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 6000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.85 + wet * 0.3).T, 50).T
tot = int(SC.TOTAL * SR); tail = mix[tot:tot + SR]; mix = mix[:tot].copy(); mix[:len(tail)] += tail
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.3) / np.tanh(1.3) * 0.85
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', round(len(mix) / SR, 2))
