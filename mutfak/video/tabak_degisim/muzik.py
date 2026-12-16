"""'Ev yapımı tatlı mı arıyorsun?' Reels müziği: 120 BPM, Fa majör (F - C - Dm - Bb), neşeli.
Zaman çizelgesi (sn): kanca 0-2 | ürünler 2-4 (her vuruşta bir ürün, kick + pizz) | DM 4-6.5 (mesaj 'pop' sesleri
4.6, 5.3, 5.9) | kapanış 6.5-10 (darbe + çan arpeji + konfeti pırıltısı).
Kullanım: python3 mutfak/video/tabak_degisim/muzik.py <cikti.wav>
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from muzik3 import Sinema  # noqa: E402
from synthlib import SR  # noqa: E402  (muzik3 yolu ekledi)

BEAT = 0.5
TOPLAM = 10.0
F = (['F3', 'A3', 'C4'], 'F2')
C = (['E3', 'G3', 'C4'], 'C2')
Dm = (['D3', 'F3', 'A3'], 'D2')
Bb = (['D3', 'F3', 'Bb3'], 'Bb1')


class Muzik(Sinema):
    def pop(self, t0, gain=0.22):
        n = int(0.12 * SR)
        t = np.arange(n) / SR
        f = 900 + 700 * np.exp(-t / 0.02)
        self.add(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.035), t0, gain, 0.1)


def main(path):
    s = Muzik(TOPLAM, seed=12)
    # kanca: piyano akoru + yumuşak yaylı, merak
    for j, nt in enumerate(F[0]):
        s.piyano(nt, 0.05 + j * 0.03, 0.15, 2.0, -0.2 + 0.2 * j)
    s.yayli(F[0], 0, 2.0, 0.07)
    s.k808(F[1], 0, 1.8, 0.4)
    for k in range(4):
        s.hat(k * BEAT + BEAT / 2, 0.03)
    s.swoosh(2.0, 0.6, 0.12)
    # ürünler: her vuruşta değişim -> kick + akor stab + pizz melodisi
    akorlar = [F, C, Dm, Bb]
    melodi = ['C5', 'E5', 'F5', 'A5']
    for k in range(4):
        t0 = 2.0 + k * BEAT
        ch, kok = akorlar[k]
        s.kick2(t0, 0.5)
        s.stab(ch, t0, 0.11)
        s.k808(kok, t0, BEAT * 0.9, 0.5)
        s.pizz(melodi[k], t0, 0.22, 0.15 * (k - 1.5))
        s.hat(t0 + BEAT / 2, 0.05)
        if k % 2:
            s.trampet(t0, 0.22)
    # DM: hafif ritim + mesaj sesleri
    s.swoosh(4.0, 0.5, 0.1)
    for k in range(5):
        t0 = 4.0 + k * BEAT
        ch, kok = akorlar[k % 4]
        if k % 2 == 0:
            s.kick2(t0, 0.35)
        s.hat(t0, 0.035)
        s.hat(t0 + BEAT / 2, 0.025)
        s.marimba(ch[-1].replace('3', '5').replace('4', '5'), t0, 0.12, 0.2)
    s.k808(F[1], 4.0, 1.0, 0.35)
    s.k808(C[1], 5.0, 1.0, 0.35)
    s.k808(Dm[1], 6.0, 0.5, 0.35)
    for t in (4.6, 5.3, 5.9):
        s.pop(t)
    # kapanış: darbe + çan arpeji + konfeti pırıltısı
    s.swoosh(6.5, 0.6, 0.14)
    s.boom(6.5, 0.55)
    s.kick2(6.5, 0.5)
    for j, nt in enumerate(['F4', 'A4', 'C5', 'F5', 'A5', 'C6']):
        s.bell(nt, 6.55 + j * 0.09, 0.12, -0.4 + 0.16 * j)
    for j, nt in enumerate(F[0] + ['F4']):
        s.piyano(nt, 6.5 + j * 0.02, 0.14, 3.2, -0.2 + 0.13 * j)
    s.yayli(F[0], 6.5, 3.0, 0.08)
    rng = np.random.default_rng(3)
    for t in np.sort(rng.uniform(6.55, 8.6, 22)):
        s.hat(t, 0.02 + 0.01 * rng.random(), acik=True)
    dur = s.write(path, fade=1.2)
    print(f'{path}: {dur:.2f} sn')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'tabak_degisim.wav')
