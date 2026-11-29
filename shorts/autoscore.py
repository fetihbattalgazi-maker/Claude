"""Mood-based background score + sound effects for any short (self-synthesized, no AI, no credits).
usage in a short's score.py:
    import video as V; from autoscore import make
    make(V, mood='space', payoff=t_hit, pops=[...], ticks=[(t0, t1, n)], out_dir=...)"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'music'))
from synthlib import Score, SR, bp, Am, F, C, G, Dm, E, Em

Bb = (['Bb2', 'D3', 'F3'], 'Bb1'); Gm = (['G3', 'Bb3', 'D4'], 'G2')
MOODS = {
    #           progression per scene                 inst       step  cut   bpm-beat  groove  outro root
    'curious': ([Am, F, C, G],                         'pizz',    0.5,  1100, 0.6,      False,  'C'),
    'space':   ([Dm, Bb, F, C],                        'marimba', 0.5,  900,  0.7,      False,  'D'),
    'news':    ([Am, F, C, G],                         'pizz',    0.5,  1100, 0.55,     True,   'C'),
    'warm':    ([C, G, Am, F],                         'marimba', 0.5,  1300, 0.62,     False,  'C'),
    'tense':   ([Dm, Am, E, Am],                       'pizz',    0.5,  900,  0.6,      True,   'A'),
}

def make(V, mood='curious', payoff=None, pops=(), ticks=(), out_dir=None, seed=7, cta_at=None):
    S, T, D, TOTAL = V.ST, V.T, V.D, V.TOTAL
    prog, inst, stepf, cut, B, groove, root = MOODS[mood]
    out_dir = out_dir or os.path.join(os.path.dirname(os.path.abspath(V.__file__)), 'out')
    m = Score(TOTAL, seed=seed)
    n = len(S)
    for k in range(n - 1):
        a, b = S[k], S[k + 1]
        chords = prog[k % 2 * 2:] + prog[:k % 2 * 2]
        lift = 1 + 0.12 * k
        m.progression(chords, a, b, B * stepf if k < n - 2 else B * stepf / 2, inst=inst, argain=0.2,
                      padg=0.15, cut=int(cut * lift))
        if groove or mood in ('space',):
            t = a; i = 0
            while t < b - 0.05:
                if groove:
                    if i % 2 == 0: m.kick(t, 0.13)
                    else: m.clap(t, 0.06)
                m.tick(t + B / 2, 0.03, True); t += B; i += 1
        m.riser(b, 0.9, 0.05)
    if mood == 'space':
        t = 0.3; notes = ['D5', 'A5', 'F5', 'C6']
        while t < S[-1]: m.bell(notes[int(t / B) % 4], t, 0.05, 0.4); t += B
    if payoff is not None:
        m.riser(payoff, 1.2, 0.08); m.hit(payoff, 0.45, 'A' if mood == 'tense' else 'C')
        for k, nt in enumerate(['C5', 'E5', 'G5']): m.bell(nt, payoff + 0.05 + k * 0.1, 0.09)
    a = S[-1]
    m.hit(a, 0.35, root)
    chord = {'C': ['C3', 'G3', 'C4', 'E4'], 'D': ['D3', 'F#3', 'A3', 'D4'], 'A': ['A2', 'E3', 'A3', 'C#4']}[root]
    m.pad(chord, a, TOTAL - a, 0.2, 1700, att=0.2, rel=1.2); m.bass(root + '2', a, TOTAL - a, 0.3)
    for k, nt in enumerate([chord[1].replace('3', '5'), chord[2].replace('3', '5').replace('4', '5'), chord[3].replace('4', '6')]):
        m.bell(nt, a + 0.15 + k * 0.12, 0.1)
    m.write(os.path.join(out_dir, 'music.wav'), fade=1.2)

    fx = Score(TOTAL, seed=seed + 1)
    def pop(t0, g=0.22):
        nn = int(0.09 * SR); x = np.arange(nn) / SR
        fx.add(np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1400, nn)) / SR) * np.exp(-x / 0.03), t0, g)
    def whoosh(t0, g=0.22, dur=0.6):
        nn = int(dur * SR); fx.add(bp(fx.rng.standard_normal(nn), 300, 3000) * np.sin(np.linspace(0, np.pi, nn)) ** 2, t0, g)
    for k in range(1, n): whoosh(S[k] - 0.3)
    for p in pops: pop(p)
    for t0, t1, cnt in ticks:
        for j in range(cnt): fx.tick(t0 + j * (t1 - t0) / cnt, 0.11)
    if cta_at is not None:
        import engine as E
        for k, tp in enumerate(E.CTA_TAPS):
            nn = int(0.04 * SR); x = np.arange(nn) / SR
            fx.add(bp(fx.rng.standard_normal(nn), 1500, 6000) * np.exp(-x / 0.006), cta_at + tp, 0.35)
            pop(cta_at + tp + 0.03, 0.18)
        nn = int(1.0 * SR); x = np.arange(nn) / SR
        fx.add((np.sin(2 * np.pi * 1318.5 * x) + 0.6 * np.sin(2 * np.pi * 1760 * x)) * np.exp(-x / 0.25) * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * x)), cta_at + E.CTA_TAPS[-1] + 0.05, 0.2)
        whoosh(cta_at - 0.1, 0.2)
    fx.write(os.path.join(out_dir, 'fx.wav'), fade=0.3)
    print('score ok', mood, round(TOTAL, 2), 's')
