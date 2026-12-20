"""Self-synthesized music + sfx for the cup game (0 credits). Writes out/music.wav and muxes out/eagle_eye_test_4k.mp4."""
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), '..', 'music'))
sys.argv = ['x', 'info']
import video as V
from synthlib import Score, SR, bp
m = Score(V.TOTAL, seed=91)
# intro: soft pad + reveal of the atom
m.pad(['A2', 'E3', 'A3', 'C4'], 0.0, V.T_GO, 0.14, 900, att=0.3, rel=0.6)
m.bell('E5', 0.35, 0.12); m.bell('A5', 0.55, 0.1)
# shuffle: pulse tempo follows the level speed, drone rises each level
roots = [('A2', ['A2', 'E3', 'A3', 'C4']), ('F2', ['F2', 'C3', 'A3', 'C4']), ('D2', ['D3', 'F3', 'A3', 'D4']),
         ('E2', ['E2', 'B2', 'E3', 'G#3']), ('A2', ['A2', 'E3', 'A3', 'C4']), ('E2', ['E2', 'B2', 'E3', 'G#3'])]
for li, (nm, col, dt, k, pb, md) in enumerate(V.LEVELS):
    a = V.T_GO + li * V.LEVEL_LEN; b = a + V.LEVEL_LEN; bass, ch = roots[li]
    m.pad(ch, a, V.LEVEL_LEN, 0.10 + 0.02 * li, 700 + 250 * li, att=0.1, rel=0.3); m.bass(bass, a, V.LEVEL_LEN, 0.28)
    t = a; i = 0
    while t < b - 0.01:
        if i % 2 == 0: m.kick(t, 0.16 + 0.02 * li)
        else: m.clap(t, 0.05 + 0.01 * li)
        m.tick(t + dt / 2, 0.035, True); t += dt; i += 1
    m.riser(b, min(1.2, V.LEVEL_LEN * 0.4), 0.05 + 0.01 * li)
    if li: m.hit(a, 0.28, 'A')
# ask: heartbeat + countdown beeps; reveal: hit + major bells
for j in range(3):
    t0 = V.T_ASK + j
    m.kick(t0, 0.3); m.kick(t0 + 0.22, 0.2); m.bell('A5', t0 + 0.02, 0.12)
m.hit(V.T_REVEAL, 0.5, 'C')
for k, nt in enumerate(['C5', 'E5', 'G5', 'C6']): m.bell(nt, V.T_REVEAL + 0.25 + k * 0.12, 0.11)
m.pad(['C3', 'G3', 'C4', 'E4'], V.T_REVEAL, V.TOTAL - V.T_REVEAL, 0.18, 1600, att=0.2, rel=1.0)
# swap whooshes (quiet, only for the ball cup so the ear can follow too)
for (t0, t1, sa, sb, side) in V.SEG[V.BALL]:
    nn = int((t1 - t0) * SR); x = bp(m.rng.standard_normal(nn), 800, 5000) * np.sin(np.linspace(0, np.pi, nn)) ** 2
    m.add(x, t0, 0.05)
O = os.path.join(HERE, 'out'); m.write(os.path.join(O, 'music.wav'), fade=1.0)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(O, 'video_4k.mp4'), '-i', os.path.join(O, 'music.wav'),
                '-filter_complex', f'[1:a]atrim=0:{V.TOTAL:.2f},loudnorm=I=-14:TP=-1.5:LRA=11[a]', '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart',
                os.path.join(O, 'eagle_eye_test_4k.mp4')], check=True)
print('FINAL OK eagle_eye_test_4k.mp4')
