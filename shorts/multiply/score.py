"""'Every bounce = +1 ball' audio: each wall hit rings a soft pentatonic chime whose pitch comes from where it hits the ring
(angle -> note) and whose pan follows x. As hits pile up they are thinned per 25 ms window and the gain falls with density, so
the growth turns into a shimmering wash instead of noise. Warm drone underneath. Self-synthesised."""
import os, sys, wave, math
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
from sim import *
sc = Score(TOTAL + 1, seed=21)
SCALE = ['D4', 'E4', 'F#4', 'A4', 'B4', 'D5', 'E5', 'F#5', 'A5', 'B5', 'D6']
cache = {}
def chime(note):
    if note not in cache:
        n = int(1.4 * SR); t = np.arange(n) / SR; f = hz(note)
        s = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.5) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.15)
        s[:20] *= np.linspace(0, 1, 20); cache[note] = s
    return cache[note]
win = {}
for (t, a, nb) in EVENTS:
    w = int(t / 0.025); win[w] = win.get(w, 0) + 1
    if win[w] > 3: continue
    k = int(((a + math.pi) / (2 * math.pi)) * len(SCALE)) % len(SCALE)
    g = 0.16 / (1 + nb / 60) ** 0.6
    sc.add(chime(SCALE[k]), t, g, math.cos(a) * 0.8)
sc.pad(['D3', 'A3', 'F#4'], 0.0, TOTAL, 0.05, 700, att=2.0, rel=2.0)
sc.pad(['D2', 'A2'], T_CAP - 0.5, TOTAL - T_CAP + 0.5, 0.06, 400, att=1.0, rel=1.5)
L = sc.L; rg = sc.rng
ir_n = int(2.0 * SR); tt = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-tt / 0.5)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 6000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.8 + wet * 0.4).T, 40).T[:int(TOTAL * SR)]
nf = int(1.0 * SR); mix[-nf:] *= np.linspace(1, 0, nf)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.4) / np.tanh(1.4) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
