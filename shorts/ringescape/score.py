"""Ring-escape score: every wall hit is a glassy tone pitched by the ring (inner = high, outer = low) on a minor scale;
each break = sub-bass drop + glass shatter + whoosh; a drone that rises in pitch and grows as rings fall; escape = big chord.
Self-synthesised, no samples."""
import os, sys, math, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
import sim
sys.argv = ['x', 'info']; import video as V
TOTAL = V.TOTAL; RUN = V.RUN; ESC = V.ESC
sc = Score(TOTAL + 1, seed=7); rng = np.random.default_rng(3)
SCALE = ['A5', 'G5', 'E5', 'D5', 'C5', 'A4', 'G4', 'E4', 'D4', 'A3']
def tone(t0, f, gain, pan, tau=0.35):
    n = int(tau * 4 * SR); t = np.arange(n) / SR
    s = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*f*2.01*t)*np.exp(-t/0.08) + 0.18*np.sin(2*np.pi*f*3.0*t)) * np.exp(-t/tau)
    s[:24] *= np.linspace(0, 1, 24); sc.add(s, t0, gain, pan)
last = -1
for (t, k, ang, vn) in RUN['hits']:
    if t - last < 0.035: continue
    last = t; g = 0.05 + 0.05 * min(1, vn / 1000)
    tone(t, hz(SCALE[k]), g, 0.6 * math.cos(ang))
def burst(t0, k):
    n = int(1.6 * SR); t = np.arange(n) / SR
    f0 = 70 - 3 * k; sub = np.sin(2*np.pi*(f0 * t + 40 * (1 - np.exp(-t/0.05)) * 0.05)) * np.exp(-t/0.5)
    sc.add(sub, t0, 0.32, 0)
    nz = rng.standard_normal(n) * np.exp(-t/0.18); gl = hp(nz, 3500)
    sc.add(gl, t0, 0.06, -0.3); sc.add(hp(rng.standard_normal(n) * np.exp(-t/0.12), 5000), t0 + 0.01, 0.05, 0.3)
    for i in range(14):  # tinkling shards
        tone(t0 + rng.uniform(0.02, 0.9), rng.uniform(2500, 6000), 0.012, rng.uniform(-0.9, 0.9), tau=0.05)
    m = int(0.8 * SR); tw = np.arange(m) / SR; w = lp(rng.standard_normal(m), 1800) * np.sin(np.pi * tw / 0.8) ** 2
    sc.add(w, t0 - 0.15, 0.06, 0)
for (tb, k, a) in RUN['broke']: burst(tb, k)
# rising tension drone: two detuned saws through a lowpass, pitch climbs as rings fall
n = int(ESC * SR); t = np.arange(n) / SR
cnt = np.zeros(n)
for (tb, k, a) in RUN['broke']: cnt[int(tb * SR):] += 1
f = 55 * 2 ** (cnt / 12 * 1.0 + t / ESC * 0.25)
ph = np.cumsum(f) / SR
dr = (2 * (ph % 1) - 1) + (2 * ((ph * 1.006) % 1) - 1) + 0.6 * np.sin(2 * np.pi * ph * 0.5)
dr = lp(dr, 500) * (0.35 + 0.65 * t / ESC) * np.minimum(1, t / 1.0)
dr[-int(0.12 * SR):] *= np.linspace(1, 0, int(0.12 * SR))
sc.add(dr, 0.0, 0.05, 0)
# heartbeat in the long last-ring wait
tl = RUN['broke'][-2][0]
b = tl + 1.0
while b < ESC - 0.3:
    for dt_, g in ((0, 0.25), (0.22, 0.16)):
        m = int(0.3 * SR); tt = np.arange(m) / SR; sc.add(np.sin(2*np.pi*48*tt) * np.exp(-tt/0.09), b + dt_, g, 0)
    b += max(0.45, 0.9 - (b - tl) * 0.06)
# escape
sc.pad(['A2', 'E3', 'A3', 'C#4', 'E4', 'B4'], ESC, TOTAL - ESC + 0.5, 0.13, 1800, att=0.05, rel=2.0)
for i, nn in enumerate(['A4', 'C#5', 'E5', 'A5', 'E6']): sc.bell(nn, ESC + 0.1 + i * 0.09, 0.07, 0.0)
L = sc.L; rg = sc.rng
ir_n = int(2.4 * SR); tt = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-tt / 0.6)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 7000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.85 + wet * 0.4).T, 28).T[:int(TOTAL * SR)]
fade = np.ones(len(mix)); nf = int(1.0 * SR); fade[-nf:] = np.linspace(1, 0, nf); mix *= fade[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.5) / np.tanh(1.5) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR, len(RUN['hits']))
