"""Marble song audio: each marble hit = a vibraphone-like bar tone (bell partials) + a tiny glassy click, panned by bar
position; soft C-major pad underneath; quiet room reverb. Self-synthesised, Beethoven's melody is public domain."""
import os, sys, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
from sim import *
sc = Score(TOTAL + 1, seed=12)
def vib(note, t0, gain, pan):
    n = int(2.4 * SR); t = np.arange(n) / SR; f = hz(note)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 5.5 * t)
    s = (np.sin(2 * np.pi * f * t) * np.exp(-t / 1.1) * trem + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / 0.25)
         + 0.08 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t / 0.05))
    s[:25] *= np.linspace(0, 1, 25); sc.add(s, t0, gain, pan)
def click(t0, gain, pan):
    n = int(0.03 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 5200 * t) * np.exp(-t / 0.004); sc.add(s, t0, gain, pan)
for th, i in EVENTS:
    pan = (bar_pos(i)[0] - 540) / 600
    vib(NOTES[i], th, 0.22, pan); click(th, 0.05, pan)
    vib(NOTES[i].replace('4', '3').replace('5', '4'), th, 0.04, pan)
chords = [(['C3', 'G3', 'E4'], 0.0), (['G2', 'D3', 'B3'], 4.0), (['C3', 'G3', 'E4'], 8.0), (['G2', 'D3', 'B3'], 10.4), (['C3', 'G3', 'E4', 'C5'], 13.2)]
for k, (ch, st) in enumerate(chords):
    en = chords[k + 1][1] if k + 1 < len(chords) else TOTAL - T0
    sc.pad(ch, T0 + st - 0.3, en - st + 0.3, 0.045, 800, att=0.6, rel=1.5)
L = sc.L; rg = sc.rng
ir_n = int(2.4 * SR); tt = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-tt / 0.55)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 5500)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.8 + wet * 0.4).T, 40).T[:int(TOTAL * SR)]
nf = int(1.0 * SR); mix[-nf:] *= np.linspace(1, 0, nf)[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.2) / np.tanh(1.2) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR)
