"""ASMR score for Newton's cradle: every collision = a synthesized chrome click (bright noise transient +
inharmonic steel partials + soft body thump), timed from cradle.collisions(). Quiet low drone + small room reverb.
No narration, no music beds that compete with the clicks."""
import os, sys, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp
import cradle as C
sc = Score(C.TOTAL + 1, seed=7); rng = sc.rng
def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)
def click(t0, g, k):
    n = int(0.25 * SR); t = np.arange(n) / SR
    nz = bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t / 0.004)
    parts = sum(a * np.sin(2 * np.pi * f * (1 + rng.uniform(-.01, .01)) * t + rng.uniform(0, 6)) * np.exp(-t / d)
                for f, a, d in [(2830, .5, .055), (4620, .35, .04), (7110, .25, .03), (9850, .12, .02)])
    thump = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.012) * 0.6
    s = nz * 0.9 + parts + thump * (1 + 0.3 * (k - 1))
    s[:12] *= np.linspace(0, 1, 12)
    pan = rng.uniform(-0.12, 0.12)
    sc.add(s, t0, 0.32 * g ** 1.2 * (1 + 0.15 * (k - 1)), pan)
for t0, g, k in C.collisions():
    click(t0, g, k)
# barely-there room tone
n = sc.L.shape[0]; tt = np.arange(n) / SR
room = lp(rng.standard_normal(n), 300) * 0.006
drone = (np.sin(2 * np.pi * 55 * tt) + 0.5 * np.sin(2 * np.pi * 82.4 * tt)) * 0.004 * (1 + 0.3 * np.sin(2 * np.pi * tt / 9))
sc.L += np.stack([room + drone, np.roll(room, 997) + drone], 1)
L = sc.L
ir_n = int(0.9 * SR); t2 = np.arange(ir_n) / SR
ir = rng.standard_normal((ir_n, 2)) * np.exp(-t2 / 0.18)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 7000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L + wet * 0.25).T, 35).T[:int(C.TOTAL * SR)]
f = int(0.6 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.3) / np.tanh(1.3) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
