"""Self-synthesized music + water sfx for the glass puzzle (0 credits). Writes out/music.wav, muxes out/which_glass_4k.mp4."""
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), '..', 'music'))
sys.argv = ['x', 'info']
import video as V
from synthlib import Score, SR, bp, lp
m = Score(V.TOTAL, seed=55)
# thinking: soft pad + clock ticks + countdown beeps
m.pad(['D3', 'A3', 'D4', 'F4'], 0.0, V.T_TAP, 0.13, 900, att=0.2, rel=0.6); m.bass('D2', 0.0, V.T_TAP, 0.22)
t = 0.0
while t < V.T_TAP - 0.1: m.tick(t, 0.05, int(t * 2) % 2 == 0); t += 0.5
for k in range(1, 6):
    tb = V.T_TAP - 1.2 - k
    if tb > 0.9: m.bell('A5', tb, 0.1)
m.bell('D6', V.T_TAP - 0.2, 0.12)
# flow: groove + rising tension until the first glass is full
a, b = V.T_TAP, V.T_REVEAL
m.pad(['D3', 'F3', 'A3', 'C4'], a, b - a, 0.12, 1100, att=0.3, rel=0.3); m.bass('D2', a, b - a, 0.25)
t = a; i = 0
while t < b - 0.05:
    m.kick(t, 0.14) if i % 2 == 0 else m.clap(t, 0.05); m.tick(t + 0.25, 0.03, True); t += 0.5; i += 1
m.riser(b, 1.5, 0.08)
# water: running-water noise while the tap is open, a bloop when each pipe starts pouring
nn = int((b - a + 0.3) * SR); w = bp(m.rng.standard_normal(nn), 400, 3500) * (0.6 + 0.4 * np.abs(np.sin(np.linspace(0, 90, nn))))
w *= np.minimum(1, np.linspace(0, (b - a) * 6, nn)); m.add(w, a, 0.06)
for i, on in V.PIPE_ON.items():
    if on is None: continue
    n2 = int(0.12 * SR); x = np.arange(n2) / SR
    m.add(np.sin(2 * np.pi * np.cumsum(np.linspace(300, 900, n2)) / SR) * np.exp(-x / 0.04), on, 0.18)
# reveal
m.hit(V.T_REVEAL, 0.5, 'D'); m.pad(['D3', 'F#3', 'A3', 'D4'], V.T_REVEAL, V.TOTAL - V.T_REVEAL, 0.18, 1600, att=0.2, rel=1.0)
for k, nt in enumerate(['D5', 'F#5', 'A5', 'D6']): m.bell(nt, V.T_REVEAL + 0.2 + k * 0.12, 0.11)
O = os.path.join(HERE, 'out'); m.write(os.path.join(O, 'music.wav'), fade=1.0)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(O, 'video_4k.mp4'), '-i', os.path.join(O, 'music.wav'),
                '-filter_complex', f'[1:a]atrim=0:{V.TOTAL:.2f},loudnorm=I=-14:TP=-1.5:LRA=11[a]', '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart',
                os.path.join(O, 'which_glass_4k.mp4')], check=True)
print('FINAL OK which_glass_4k.mp4')
