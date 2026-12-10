"""Inky short: sneaky-heist score + sound effects (self-synthesized with music/synthlib.py, no AI, no credits).
Writes out/music.wav and out/fx.wav; engine.mix() ducks the music under the narration."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'music')); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from synthlib import Score, SR, bp, lp, hp, Am, F, C, G, Dm, E, Em
import engine as EN
import timeline as V
S, T, D, TOTAL, ev, CTA_AT = V.ST, V.T, V.D, V.TOTAL, V.ev, V.CTA_AT
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
PIPE = ev(6, 'borunun') - 0.35; SEA = ev(6, 'sonunda') + 0.25
B = 0.6  # beat (s)

m = Score(TOTAL, seed=41)
def tiptoe(t0, t1, notes, g=0.2, step=B / 2):
    t, i = t0, 0
    while t < t1 - 0.05:
        m.pizz(notes[i % len(notes)], t, g, -0.3 if i % 2 else 0.3, 0.25); t += step; i += 1
def bubbles(sc, t0, t1, g=0.05, rate=(0.15, 0.5)):
    t = t0
    while t < t1:
        n = int(0.06 * SR); tt = np.arange(n) / SR; f0 = sc.rng.uniform(500, 1300)
        sc.add(np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f0 * 2.2, n)) / SR) * np.exp(-tt / 0.02), t, g, sc.rng.uniform(-0.6, 0.6))
        t += sc.rng.uniform(*rate)
# hook: sneaky tiptoe pizzicato in A minor
tiptoe(0.1, S[1], ['A3', 'C4', 'E4', 'D#4', 'E4', 'C4'], 0.2)
m.pad(['A2', 'E3'], 0.0, S[1], 0.12, 600, att=0.2, rel=0.3); m.bass('A1', 0.0, S[1], 0.25)
# the aquarium by day: warm marimba
m.progression([C, G, Am, F], S[1], S[2], B / 2, inst='marimba', argain=0.18, padg=0.13, cut=1300)
bubbles(m, S[1], S[2], 0.035)
# evening, the lid: soft and a little suspicious
m.progression([Dm, Am, Dm, E], S[2], S[3], B, inst='pizz', argain=0.16, padg=0.13, cut=900)
# the escape: tiptoe gets busier, ticking clock
tiptoe(S[3], S[4], ['A3', 'B3', 'C4', 'E4', 'C4', 'B3'], 0.2, B / 3)
m.pad(['A2', 'E3', 'A3'], S[3], S[4] - S[3], 0.13, 700, att=0.2, rel=0.3); m.bass('A1', S[3], S[4] - S[3], 0.28)
m.ticks(S[3], S[4], B / 2, 0.04)
# the drain: tension, then the pipe (riser), then the sea (hit + bright bells)
m.progression([Dm, E], S[4], PIPE, B / 3, inst='pizz', argain=0.18, padg=0.14, cut=1000)
m.riser(PIPE, 1.2, 0.07); m.riser(SEA, PIPE - SEA + 1.9, 0.05)
m.pad(['A2', 'E3', 'A3'], PIPE, SEA - PIPE, 0.16, 1400, att=0.05, rel=0.2)
m.hit(SEA, 0.42, 'C')
for k, nt in enumerate(['C5', 'E5', 'G5', 'C6']): m.bell(nt, SEA + 0.05 + k * 0.1, 0.1, 0.3 * (k - 1.5))
m.progression([C, G], SEA, S[5], B / 2, inst='marimba', argain=0.18, padg=0.14, cut=1600)
# how? a held question
m.pad(['D3', 'G3', 'C4'], S[5], S[6] - S[5], 0.15, 900, att=0.4, rel=0.6)
for k, t in enumerate(np.arange(S[5] + 0.3, S[6] - 0.3, B)): m.marimba(['G4', 'C5', 'D5', 'C5'][k % 4], t, 0.12, 0.3)
# no bones: mysterious marimba
m.progression([Dm, Am, F, E], S[6], S[7], B / 2, inst='marimba', argain=0.17, padg=0.15, cut=900, pat=(2, 1, 0, 1))
# the water balloon + the octopus follows: playful bounce
m.progression([F, G, Am, C], S[7], S[8], B / 2, inst='pizz', argain=0.2, padg=0.14, cut=1400)
t = S[7]
while t < S[8] - 0.1: m.kick(t, 0.09); m.clap(t + B / 2, 0.04); t += B
# morning: the music drops out to a hush, then the ending warms up
m.hit(S[8], 0.3, 'A')
m.pad(['A2', 'E3', 'C4'], S[8], S[9] - S[8], 0.12, 700, att=0.1, rel=0.5)
m.pad(['C3', 'G3', 'C4', 'E4'], S[9], TOTAL - S[9], 0.16, 1500, att=0.6, rel=1.5); m.bass('C2', S[9], CTA_AT - S[9], 0.25)
for k, nt in enumerate(['E5', 'G5', 'C6']): m.bell(nt, ev(12, 'dönmedi') + k * 0.15, 0.08)
m.hit(CTA_AT, 0.3, 'C')
print('music', round(m.write(os.path.join(HERE, 'out', 'music.wav'), fade=1.2), 2), 's')

fx = Score(TOTAL, seed=42)
def tone_sweep(t0, f0, f1, dur, g, decay=None, pan=0.0, vib=0.0):
    n = int(dur * SR); x = np.arange(n) / SR
    f = np.geomspace(f0, f1, n) * (1 + vib * np.sin(2 * np.pi * 9 * x))
    env = np.exp(-x / decay) if decay else Score.env(n, 0.01, dur * 0.4)
    fx.add(np.sin(2 * np.pi * np.cumsum(f) / SR) * env, t0, g, pan)
def squish(t0, g=0.12):   # wet sucker step
    n = int(0.12 * SR); x = np.arange(n) / SR
    fx.add(lp(fx.rng.standard_normal(n), 900) * np.exp(-x / 0.03) + 0.4 * np.sin(2 * np.pi * np.cumsum(np.linspace(260, 120, n)) / SR) * np.exp(-x / 0.04), t0, g, fx.rng.uniform(-0.4, 0.4))
def crawl(t0, t1, g=0.1, step=0.21):
    t = t0
    while t < t1: squish(t, g * fx.rng.uniform(0.7, 1.0)); t += step * fx.rng.uniform(0.85, 1.15)
def gloop(t0, g=0.3):     # slipping down a drain
    tone_sweep(t0, 700, 140, 0.45, g, 0.18); tone_sweep(t0 + 0.12, 420, 90, 0.5, g * 0.6, 0.2)
def thump(t0, g=0.25):
    n = int(0.25 * SR); x = np.arange(n) / SR
    fx.add(np.sin(2 * np.pi * np.cumsum(90 + 80 * np.exp(-x / 0.02)) / SR) * np.exp(-x / 0.07), t0, g)
def clink(t0, g=0.2):
    n = int(0.5 * SR); x = np.arange(n) / SR
    fx.add(sum(a * np.sin(2 * np.pi * fr * x) * np.exp(-x / d) for fr, a, d in [(1800, 1, 0.12), (2900, 0.5, 0.07), (4700, 0.25, 0.04)]), t0, g, -0.2)
def whoosh(t0, g=0.2, dur=0.6, lo=300, hi=3000):
    n = int(dur * SR); fx.add(bp(fx.rng.standard_normal(n), lo, hi) * np.sin(np.linspace(0, np.pi, n)) ** 2, t0, g)
def pop(t0, g=0.22):
    n = int(0.09 * SR); x = np.arange(n) / SR
    fx.add(np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1400, n)) / SR) * np.exp(-x / 0.03), t0, g)
def step(t0, g=0.08):
    n = int(0.08 * SR); x = np.arange(n) / SR
    fx.add(lp(fx.rng.standard_normal(n), 1200) * np.exp(-x / 0.02), t0, g, -0.3)
# scene changes
for k in range(1, len(S)): whoosh(S[k] - 0.3, 0.16)
# hook: crawling, then down the drain
crawl(0.15, ev(1, 'giderden') + 0.1); gloop(ev(1, 'giderden') + 0.3); thump(ev(1, 'kaçtı'), 0.15)
bubbles(fx, ev(1, 'giderden') + 0.3, S[1] - 0.2, 0.05, (0.06, 0.15))
# the lid: keeper sets it down (clunk), footsteps away
clink(ev(3, 'aralık') - 0.05, 0.22); thump(ev(3, 'aralık') - 0.05, 0.12)
t = ev(3, 'aralık') + 0.4
while t < ev(3, 'Sadece') + 0.6: step(t); t += 0.42
# the escape: rubbery squeeze through the gap, squeak down the glass, landing, crawl
tone_sweep(S[3] + 0.2, 300, 650, 1.0, 0.12, vib=0.04)
tone_sweep(ev(4, 'yere') - 0.1, 1900, 900, 0.7, 0.09, vib=0.02, pan=-0.2)
thump(ev(4, 'kaydı'), 0.3); squish(ev(4, 'kaydı') + 0.05, 0.2)
crawl(ev(4, 'odanın') - 0.2, ev(5, 'gider') + 0.1)
# into the drain, the pipe (rushing water), out into the sea (splash + bubbles)
gloop(ev(5, 'içine')); thump(ev(5, 'süzüldü'), 0.15)
n = int((SEA - PIPE) * SR); fx.add(bp(fx.rng.standard_normal(n), 250, 2500) * Score.env(n, 0.15, 0.2) * np.linspace(0.6, 1.0, n), PIPE, 0.2)
whoosh(PIPE - 0.1, 0.22, 0.8); whoosh(SEA - 0.35, 0.25, 0.7, 500, 5000)
n = int(0.8 * SR); x = np.arange(n) / SR; fx.add(bp(fx.rng.standard_normal(n), 400, 6000) * np.exp(-x / 0.18), SEA, 0.3)
bubbles(fx, SEA, S[5] - 0.1, 0.06, (0.04, 0.12))
# how? the question mark pops
pop(ev(7, 'nasıl') - 0.2, 0.25)
# no bones: wobble, x-ray zap, two glow chimes
for k in range(3): tone_sweep(S[6] + 0.25 + k * 0.42, 220, 330, 0.3, 0.07, vib=0.06)
n = int(0.6 * SR); x = np.arange(n) / SR
fx.add(np.sign(np.sin(2 * np.pi * 120 * x)) * 0.3 * np.exp(-x / 0.25) + bp(fx.rng.standard_normal(n), 2000, 8000) * np.exp(-x / 0.1), ev(8, 'kemiği') - 0.15, 0.12)
fx.bell('E6', ev(8, 'gagası') - 0.1, 0.09); fx.bell('B6', ev(8, 'beynini') - 0.1, 0.09)
# the balloon squeezes through (rubber squeak), the octopus follows (squish + bloop)
tone_sweep(ev(9, 'Sıktığında') - 0.2, 380, 900, 1.6, 0.08, vib=0.05)
pop(ev(9, 'akar') + 0.1, 0.2)
crawl(T[10] + 0.2, ev(10, 'arkasından') + 0.4, 0.09, 0.18)
tone_sweep(ev(10, 'sığarsa') - 0.1, 300, 700, 0.6, 0.08, vib=0.05); pop(ev(10, 'arkasından') + 0.5, 0.2)
# morning: a door, steps, a gasp-like sting is left to the music; drips near the drain at the end
step(S[8] + 0.2, 0.1); step(S[8] + 0.6, 0.1)
for k, t in enumerate(np.arange(ev(12, 'mesaj') - 0.3, CTA_AT - 0.2, 0.9)): tone_sweep(t, 1500, 700, 0.12, 0.08, 0.05)
# end card: clicks, pops, the bell (same as autoscore.make)
for tp in EN.CTA_TAPS:
    n = int(0.04 * SR); x = np.arange(n) / SR
    fx.add(bp(fx.rng.standard_normal(n), 1500, 6000) * np.exp(-x / 0.006), CTA_AT + tp, 0.35); pop(CTA_AT + tp + 0.03, 0.18)
n = int(1.0 * SR); x = np.arange(n) / SR
fx.add((np.sin(2 * np.pi * 1318.5 * x) + 0.6 * np.sin(2 * np.pi * 1760 * x)) * np.exp(-x / 0.25) * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * x)), CTA_AT + EN.CTA_TAPS[-1] + 0.05, 0.2)
whoosh(CTA_AT - 0.1, 0.2)
print('fx', round(fx.write(os.path.join(HERE, 'out', 'fx.wav'), fade=0.3), 2), 's')
