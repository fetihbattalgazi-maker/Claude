"""Real lullaby version: a bright music box (steel-comb tines: sharp 'ding', inharmonic 6.27x mode, clean decay) playing
public-domain lullabies - Brahms' Lullaby (Wiegenlied, 1868) and Twinkle Twinkle Little Star - plus one original tune,
with a light music-box bass, gentle spring rubato and a small-room reverb. No pads, no noise bed. 1 hour, fade-out end."""
import os, sys, wave
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'music'))
from synthlib import Score, SR, lp, hp, hz
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out')
rng = np.random.default_rng(4)
def parse(s):  # "E5:.5 G5:1.5 ..." -> list of (beat, note, dur); 'r' = rest; '|' ignored
    out = []; b = 0.0
    for tok in s.split():
        if tok == '|': continue
        n, d = tok.split(':'); d = float(d)
        if n != 'r': out.append((b, n, d))
        b += d
    return out, b
BRAHMS = parse("E5:.5 E5:.5 | G5:1.5 E5:.5 E5:1 | G5:2 E5:.5 G5:.5 | C6:1 B5:1.5 A5:.5 | A5:1 G5:1 D5:.5 E5:.5 | "
               "F5:1 D5:1 D5:.5 E5:.5 | F5:2 D5:.5 F5:.5 | B5:.5 A5:.5 G5:1 B5:1 | C6:2 C5:.5 C5:.5 | C6:2 A5:.5 F5:.5 | "
               "G5:2 E5:.5 C5:.5 | F5:1 G5:1 A5:1 | G5:2 C5:.5 C5:.5 | C6:2 A5:.5 F5:.5 | G5:2 F5:.5 D5:.5 | C5:3")
BR_CH = [(0, 'C'), (1, 'C'), (4, 'C'), (7, 'G'), (10, 'G'), (13, 'G'), (16, 'G'), (19, 'G'), (22, 'C'), (25, 'F'),
         (28, 'C'), (31, 'G'), (34, 'C'), (37, 'F'), (40, 'G'), (43, 'C')]
TWINKLE = parse("C5:1 C5:1 G5:1 G5:1 | A5:1 A5:1 G5:2 | F5:1 F5:1 E5:1 E5:1 | D5:1 D5:1 C5:2 | G5:1 G5:1 F5:1 F5:1 | "
                "E5:1 E5:1 D5:2 | G5:1 G5:1 F5:1 F5:1 | E5:1 E5:1 D5:2 | C5:1 C5:1 G5:1 G5:1 | A5:1 A5:1 G5:2 | "
                "F5:1 F5:1 E5:1 E5:1 | D5:1 D5:1 C5:2")
TW_CH = [(0, 'C'), (4, 'F'), (6, 'C'), (8, 'F'), (10, 'C'), (12, 'G'), (14, 'C'), (16, 'C'), (18, 'F'), (20, 'C'), (22, 'G'),
         (24, 'C'), (26, 'F'), (28, 'C'), (30, 'G'), (32, 'C'), (34, 'F'), (36, 'C'), (40, 'F'), (42, 'C'), (44, 'G'), (46, 'C')]
ORIG = parse("A5:2 C6:1 | A5:2 F5:1 | G5:2 Bb5:1 | A5:3 | F5:2 A5:1 | C6:2 A5:1 | G5:1 F5:1 E5:1 | F5:3 | "
             "D6:2 C6:1 | A5:2 F5:1 | Bb5:2 A5:1 | G5:3 | A5:2 G5:1 | F5:2 D5:1 | E5:2 G5:1 | F5:3")
OR_CH = [(i * 3, c) for i, c in enumerate(['F', 'Dm', 'Gm', 'F', 'Dm', 'F', 'C', 'F', 'Bb', 'F', 'Bb', 'C', 'Am', 'Dm', 'C', 'F'])]
BASS = {'C': ['C4', 'G4', 'E4'], 'F': ['F4', 'C5', 'A4'], 'G': ['G3', 'D4', 'B3'], 'Dm': ['D4', 'A4', 'F4'],
        'Gm': ['G3', 'D4', 'Bb3'], 'Bb': ['Bb3', 'F4', 'D4'], 'Am': ['A3', 'E4', 'C4']}
NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
def up(n, k=12):
    nm, o = n[:-1], int(n[-1]); i = NAMES.index(nm) + k + 12 * o; return NAMES[i % 12] + str(i // 12)
MASTER = 720.0
sc = Score(MASTER + 6, seed=2)
def ding(note, t0, gain, pan=0.0):
    f = hz(note); dec = 1.5 * (523 / f) ** 0.35; n = int(min(4.0, dec * 4) * SR); t = np.arange(n) / SR
    s = (np.sin(2*np.pi*f*t) * np.exp(-t/dec) + 0.22*np.sin(2*np.pi*f*2.0*t) * np.exp(-t/(dec*0.4))
         + 0.35*np.sin(2*np.pi*f*6.27*t) * np.exp(-t/0.09) + 0.12*np.sin(2*np.pi*f*11.3*t) * np.exp(-t/0.03))
    click = rng.standard_normal(int(0.003 * SR)) * np.linspace(1, 0, int(0.003 * SR)) * 0.3; s[:len(click)] += click
    s[:20] *= np.linspace(0, 1, 20)
    sc.add(hp(s, 180), t0, gain, pan)
def play(tune, chords, t0, bpm, var):
    (ev, nb) = tune; spb = 60 / bpm
    def T(b): return t0 + b * spb * (1 + 0.012 * np.sin(b * 0.7))  # music-box spring rubato
    for (b, n, d) in ev:
        nn = up(n) if var == 'high' else n
        ding(nn, T(b), 0.16, rng.uniform(-0.25, 0.25))
        if var == 'harm' and d >= 1: ding(up(n, -3) if n[0] in 'CFG' else up(n, -4), T(b) + 0.01, 0.06, -0.2)
    for k, (b, c) in enumerate(chords):
        nxt = chords[k + 1][0] if k + 1 < len(chords) else nb
        for j, nt in enumerate(BASS[c]):
            bb = b + j
            if bb < nxt - 0.01: ding(nt, T(bb), 0.07, 0.25 - 0.25 * j)
    return T(nb) - t0
FORM = [(BRAHMS, BR_CH, 70, 'plain'), (BRAHMS, BR_CH, 70, 'high'), (TWINKLE, TW_CH, 84, 'plain'), (TWINKLE, TW_CH, 84, 'harm'),
        (ORIG, OR_CH, 66, 'plain'), (ORIG, OR_CH, 66, 'high'), (BRAHMS, BR_CH, 68, 'harm'), (TWINKLE, TW_CH, 80, 'high'),
        (BRAHMS, BR_CH, 66, 'plain'), (ORIG, OR_CH, 64, 'harm'), (TWINKLE, TW_CH, 78, 'plain'), (BRAHMS, BR_CH, 64, 'high'),
        (ORIG, OR_CH, 64, 'plain'), (TWINKLE, TW_CH, 76, 'harm'), (BRAHMS, BR_CH, 64, 'plain'), (ORIG, OR_CH, 62, 'high'),
        (BRAHMS, BR_CH, 62, 'harm')]
t = 1.0
while True:
    for tune, ch, bpm, var in FORM:
        if t > MASTER - 50: break
        t += play(tune, ch, t, bpm, var) + 2.5
    break
print('used', round(t, 1), 's of', MASTER)
MASTER = t + 1.5
L = sc.L[:int(MASTER * SR)]
ir_n = int(1.6 * SR); ti = np.arange(ir_n) / SR
ir = sc.rng.standard_normal((ir_n, 2)) * np.exp(-ti / 0.35)[:, None]
for c in range(2): ir[:, c] = lp(ir[:, c], 7000)
ir /= np.sqrt((ir ** 2).sum(0))
wet = np.stack([fftconvolve(L[:, c], ir[:, c])[:len(L)] for c in range(2)], 1)
mix = L * 0.85 + wet * 0.3
mix = np.tanh(mix / np.abs(mix).max() * 1.2) / np.tanh(1.2) * 0.75
np.save(os.path.join(OUT, 'mbox_master.npy'), mix.astype(np.float32))
HOUR = 3600; n = len(mix)
with wave.open(os.path.join(OUT, 'lullaby_1h.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    written = 0; total = HOUR * SR
    while written < total:   # master starts & ends in silence-ish gaps, so plain concatenation loops cleanly
        seg = mix[:total - written]; idx = np.arange(written, written + len(seg))
        g = np.clip((total - idx) / (150 * SR), 0, 1)[:, None]
        w.writeframes((seg * g * 32767).astype('<i2').tobytes()); written += len(seg)
print('wav ok')
