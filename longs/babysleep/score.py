"""Baby sleep music, 1 hour. Original lullaby in F major, 3/4 at 60 bpm: a soft music-box melody (two 8-bar themes with
variations: low octave, thirds, sparse), a gentle lower arpeggio, warm pads and a very quiet brown-noise 'womb' bed.
A 10-minute master is synthesised, then looped 6x with 10 s crossfades and a 3-minute fade-out. No samples."""
import os, sys, wave
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'music'))
from synthlib import Score, SR, lp, hp, hz
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out')
BEAT = 1.0; BAR = 3 * BEAT
A = [[('A5', 2), ('C6', 1)], [('A5', 2), ('F5', 1)], [('G5', 2), ('Bb5', 1)], [('A5', 3)],
     [('F5', 2), ('A5', 1)], [('C6', 2), ('A5', 1)], [('G5', 1), ('F5', 1), ('E5', 1)], [('F5', 3)]]
B = [[('D6', 2), ('C6', 1)], [('A5', 2), ('F5', 1)], [('Bb5', 2), ('A5', 1)], [('G5', 3)],
     [('A5', 2), ('G5', 1)], [('F5', 2), ('D5', 1)], [('E5', 2), ('G5', 1)], [('F5', 3)]]
CA = ['F', 'Dm', 'Gm', 'F', 'Dm', 'F', 'C', 'F']; CB = ['Bb', 'F', 'Bb', 'C', 'Am', 'Dm', 'C', 'F']
CH = {'F': ['F2', 'C3', 'A3'], 'Dm': ['D2', 'A2', 'F3'], 'Gm': ['G2', 'D3', 'Bb3'], 'C': ['C2', 'G2', 'E3'],
      'Bb': ['Bb1', 'F2', 'D3'], 'Am': ['A1', 'E2', 'C3']}
PADN = {'F': ['F3', 'A3', 'C4'], 'Dm': ['D3', 'F3', 'A3'], 'Gm': ['G3', 'Bb3', 'D4'], 'C': ['E3', 'G3', 'C4'],
        'Bb': ['D3', 'F3', 'Bb3'], 'Am': ['E3', 'A3', 'C4']}
NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def shift(n, semis):
    nm, o = n[:-1], int(n[-1]); i = {'Db': 1, 'D#': 3, 'G#': 8, 'A#': 10}.get(nm, None)
    i = NAMES.index(nm) if i is None else i; k = i + semis + 12 * o; return NAMES[k % 12] + str(k // 12)
SCALE = ['F', 'G', 'A', 'Bb', 'C', 'D', 'E']
def third_below(n):
    nm, o = n[:-1], int(n[-1]); i = SCALE.index(nm); j = i - 2; oo = o - (1 if (j < 0) else 0)
    nn = SCALE[j % 7]; oo = oo - (1 if NAMES.index(nn) > NAMES.index(nm) and j >= 0 else 0); return nn + str(oo)
MASTER = 600.0
sc = Score(MASTER + 8, seed=3); rng = np.random.default_rng(9)
def mbox(note, t0, gain, pan=0.0, dec=1.6):
    n = int(dec * 3 * SR); t = np.arange(n) / SR; f = hz(note)
    s = (np.sin(2*np.pi*f*t) * np.exp(-t/dec) + 0.30*np.sin(2*np.pi*f*2*t) * np.exp(-t/(dec*0.45))
         + 0.10*np.sin(2*np.pi*f*3.01*t) * np.exp(-t/(dec*0.25)) + 0.05*np.sin(2*np.pi*f*5.4*t) * np.exp(-t/0.12))
    s[:int(0.004*SR)] *= np.linspace(0, 1, int(0.004*SR)); s = lp(s, 4500)
    sc.add(s, t0 + rng.normal(0, 0.006), gain * rng.uniform(0.9, 1.05), pan)
def play(theme, chords, t0, var):
    for b in range(8):
        tb = t0 + b * BAR; ch = chords[b]
        # lower arpeggio: root, fifth, third (soft)
        for k, nt in enumerate(CH[ch]): mbox(shift(nt, 12), tb + k * BEAT, 0.05 if var != 'sparse' else 0.035, -0.3 + 0.3 * k, 1.8)
        sc.pad(PADN[ch], tb - 0.2, BAR + 0.4, 0.045, 700, att=1.2, rel=1.6)
        if var == 'rest': continue
        tt = tb
        for (nt, d) in theme[b]:
            if var == 'sparse' and d < 2: tt += d * BEAT; continue
            n2 = shift(nt, -12) if var == 'low' else nt
            mbox(n2, tt, 0.11 if var != 'low' else 0.12, 0.15, 2.2)
            if var == 'thirds': mbox(third_below(nt), tt + 0.02, 0.06, -0.15, 2.0)
            tt += d * BEAT
# form of the 10-minute master (each block = 8 bars = 24 s); starts & ends with 'rest' blocks for seamless looping
FORM = [('A', 'rest'), ('A', 'norm'), ('B', 'norm'), ('A', 'thirds'), ('B', 'low'), ('A', 'rest'), ('A', 'low'),
        ('B', 'sparse'), ('A', 'norm'), ('B', 'thirds'), ('A', 'sparse'), ('B', 'rest'), ('A', 'thirds'), ('B', 'norm'),
        ('A', 'low'), ('B', 'low'), ('A', 'rest'), ('A', 'norm'), ('B', 'sparse'), ('A', 'thirds'), ('B', 'norm'),
        ('A', 'sparse'), ('B', 'low'), ('A', 'low'), ('A', 'rest')]
t = 0.0
for th, var in FORM:
    play(A if th == 'A' else B, CA if th == 'A' else CB, t, var); t += 8 * BAR
print('form length', t)
L = sc.L[:int(MASTER * SR)]
ir_n = int(4.0 * SR); ti = np.arange(ir_n) / SR
ir = sc.rng.standard_normal((ir_n, 2)) * np.exp(-ti / 1.1)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 4000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
# circular reverb tail so the loop point has the same ambience
tail = np.stack([fftconvolve(L[-ir_n:, c], ir[:, c])[ir_n:] for c in range(2)], 1); wet[:len(tail)] += tail
mix = L * 0.7 + wet * 0.6
mix = lp(mix.T, 6000).T
# brown-noise bed (constant, loops invisibly)
bn = np.cumsum(rng.standard_normal((len(mix), 2)), 0); bn = hp(bn.T, 30).T; bn = lp(bn.T, 500).T; bn /= np.abs(bn).max()
mix = mix / np.abs(mix).max() * 0.55 + bn * 0.06
mix = np.tanh(mix * 1.1) / np.tanh(1.1) * 0.7
np.save(os.path.join(OUT, 'master.npy'), mix.astype(np.float32))
# 1 hour: 6 loops with crossfade, 3-minute fade-out; stream to wav
HOUR = 3600; XF = int(10 * SR); n = len(mix)
with wave.open(os.path.join(OUT, 'music_1h.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    written = 0; total = HOUR * SR; pos = 0
    fadein = np.linspace(0, 1, XF)[:, None]
    buf = mix.copy(); buf[:int(3*SR)] *= np.linspace(0, 1, int(3*SR))[:, None]
    while written < total:
        seg = buf[:n - XF] if written + n - XF < total else buf
        seg = seg[:total - written].copy()
        idx = np.arange(written, written + len(seg))
        g = np.clip((total - idx) / (180 * SR), 0, 1)[:, None]
        w.writeframes((seg * g * 32767).astype('<i2').tobytes()); written += len(seg)
        # next loop: crossfade its head with this loop's tail
        nxt = mix.copy(); nxt[:XF] = mix[:XF] * fadein + mix[n - XF:] * (1 - fadein); buf = nxt
print('wav ok', written / SR)
