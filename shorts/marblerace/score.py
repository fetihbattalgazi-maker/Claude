"""Marble race score: driving 124 bpm groove (kick, hat, plucked bass) that gets denser each elimination; peg hits =
tiny glass ticks, ramp/spinner hits = wooden knocks, marble collisions = clacks; elimination = low buzzer stab + riser;
finish = fanfare chord + bells. Self-synthesised, no samples."""
import os, sys, math, wave
import numpy as np
from scipy.signal import fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'music'))
from synthlib import Score, SR, lp, hp, hz
sys.argv = ['x', 'info']; import video as V
TOTAL = V.TOTAL; PRE = V.PRE; RUN = V.RUN; ELIM = V.ELIM; FIN_T = V.FIN_T; FIN = V.FIN
sc = Score(TOTAL + 1, seed=11); rng = np.random.default_rng(4)
def env_s(n_s, tau, f, harm=((1, 1),), noise=0.0):
    n = int(n_s * SR); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * h * t) for h, a in harm) + noise * rng.standard_normal(n)
    s *= np.exp(-t / tau); s[:12] *= np.linspace(0, 1, 12); return s
last = {}
for (t, kind, k, v, x) in RUN['hits']:
    key = (kind, k)
    if t - last.get(key, -1) < 0.06: continue
    last[key] = t; T = t + PRE; pan = (x - 540) / 560; g = min(1, v / 900)
    if kind == 'p': sc.add(env_s(0.06, 0.012, rng.uniform(3000, 4200), ((1, 1), (2.7, 0.4))), T, 0.018 * g + 0.006, pan)
    elif kind == 'm': sc.add(env_s(0.08, 0.015, rng.uniform(2200, 2800), ((1, 1), (1.5, 0.6)), 0.2), T, 0.03 * g + 0.01, pan)
    else: sc.add(env_s(0.12, 0.03, rng.uniform(380, 520), ((1, 1), (2.3, 0.5)), 0.15), T, 0.05 * g + 0.015, pan)
# groove
bpm = 124; beat = 60 / bpm; t0 = PRE; tend = FIN_T[FIN[0]] + PRE
lvl = lambda t: sum(1 for e in ELIM if e[0] + PRE <= t)
bass_notes = ['A1', 'A1', 'C2', 'G1', 'F1', 'F1', 'G1', 'E1']
b = 0
while t0 + b * beat < tend:
    T = t0 + b * beat; L_ = lvl(T)
    n = int(0.35 * SR); tt = np.arange(n) / SR
    kick = np.sin(2 * np.pi * (45 * tt + 80 * 0.04 * (1 - np.exp(-tt / 0.04)))) * np.exp(-tt / 0.18)
    sc.add(kick, T, 0.22, 0)
    if L_ >= 1 or b % 2: sc.add(hp(rng.standard_normal(int(0.05 * SR)) * np.exp(-np.arange(int(0.05 * SR)) / SR / 0.01), 7000), T + beat / 2, 0.03, 0.2)
    if L_ >= 2: sc.add(hp(rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR / 0.006), 8000), T + beat / 4, 0.015, -0.3); sc.add(hp(rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR / 0.006), 8000), T + 3 * beat / 4, 0.015, 0.3)
    if L_ >= 3 and b % 2 == 1:
        n2 = int(0.2 * SR); sn = lp(rng.standard_normal(n2), 5000) * np.exp(-np.arange(n2) / SR / 0.06); sc.add(sn, T, 0.07, 0)
    f = hz(bass_notes[(b // 4) % 8]); m = int(beat * 0.9 * SR); tt = np.arange(m) / SR
    saw = 2 * ((f * tt) % 1) - 1; bs = lp(saw, 300 + 250 * L_) * np.exp(-tt / 0.25)
    sc.add(bs, T, 0.09, 0)
    if L_ >= 4: sc.add(lp(2 * ((2 * f * tt) % 1) - 1, 900) * np.exp(-tt / 0.1), T + beat / 2, 0.04, 0)
    b += 1
for (te, k, ci) in ELIM:
    T = te + PRE; n = int(0.7 * SR); tt = np.arange(n) / SR
    bz = (np.sign(np.sin(2 * np.pi * 92 * tt)) + np.sign(np.sin(2 * np.pi * 92.7 * tt))) * np.exp(-tt / 0.25)
    sc.add(lp(bz, 1400), T, 0.07, 0)
    m = int(0.9 * SR); tw = np.arange(m) / SR; w = hp(rng.standard_normal(m), 1500) * (tw / 0.9) ** 2
    sc.add(w, T - 0.9, 0.035, 0)
for i, k in enumerate(FIN):
    sc.bell(['E6', 'C#6', 'A5'][i], FIN_T[k] + PRE, 0.1, 0)
T = FIN_T[FIN[0]] + PRE
sc.pad(['A2', 'E3', 'A3', 'C#4', 'E4', 'A4'], T, TOTAL - T + 0.5, 0.12, 2200, att=0.03, rel=1.8)
for i, nn in enumerate(['A4', 'C#5', 'E5', 'A5']): sc.marimba(nn, T + 0.6 + i * 0.11, 0.08, 0)
# countdown beeps
for i in range(3): sc.add(env_s(0.18, 0.06, 880), i * PRE / 3, 0.05, 0)
sc.add(env_s(0.4, 0.15, 1760, ((1, 1), (2, 0.3))), PRE, 0.06, 0)
L = sc.L; rg = sc.rng
ir_n = int(1.6 * SR); tt = np.arange(ir_n) / SR
ir = rg.standard_normal((ir_n, 2)) * np.exp(-tt / 0.35)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 6000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = hp((L * 0.9 + wet * 0.25).T, 30).T[:int(TOTAL * SR)]
fade = np.ones(len(mix)); nf = int(1.0 * SR); fade[-nf:] = np.linspace(1, 0, nf); mix *= fade[:, None]
mix = np.tanh(mix / np.max(np.abs(mix)) * 1.6) / np.tanh(1.6) * 0.88
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
with wave.open(os.path.join(HERE, 'out', 'asmr.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('score ok', len(mix) / SR, len(RUN['hits']))
