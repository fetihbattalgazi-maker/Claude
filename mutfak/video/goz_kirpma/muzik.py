"""'Gözünü kırpma.' Reels müziği: 110 BPM, 4 vuruşluk üç sahne + kapanış; her kesmede vuruş ve swoosh.
Sahne süreleri (sn): 1) 0-2.18  2) 2.18-4.36  3) 4.36-6.55  kapanış 6.55-9.3 (boom + piyano kuyruğu).
Kullanım: python3 mutfak/video/goz_kirpma/muzik.py <cikti.wav>
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from muzik3 import Fm, Db, Ab, Eb, Sinema  # noqa: E402

BPM = 110
BEAT = 60 / BPM
SAHNE = 4 * BEAT
TOPLAM = 3 * SAHNE + 2.75


def main(path):
    s = Sinema(TOPLAM, seed=9)
    for i, (ch, kok) in enumerate([Fm, Db, Eb]):
        t0 = i * SAHNE
        for j, nt in enumerate(ch):
            s.piyano(nt, t0 + j * 0.012, 0.15, 2.2, -0.2 + 0.13 * j)
        s.k808(kok, t0, SAHNE * 0.9, 0.6 + 0.08 * i)
        s.kick2(t0, 0.5 + 0.05 * i)
        s.trampet(t0 + 2 * BEAT, 0.22 + 0.04 * i)
        # tik-tak gerilimi: sahne ilerledikçe sıklaşan hi-hat
        adim = BEAT / (2 if i == 0 else 4)
        k = 0
        while k * adim < SAHNE - 0.01:
            s.hat(t0 + k * adim, 0.05 if (k * adim) % BEAT < 0.01 else 0.03)
            k += 1
        if i:
            s.swoosh(t0, 0.5, 0.13)
        s.yayli(ch, t0, SAHNE, 0.06 + 0.04 * i)
    son = 3 * SAHNE
    s.swoosh(son, 0.7, 0.14)
    s.boom(son, 0.7)
    for j, nt in enumerate(['F3', 'Ab3', 'C4', 'F4']):
        s.piyano(nt, son + 0.05 + j * 0.16, 0.14, 3.0, -0.2 + 0.13 * j)
    s.yayli(Fm[0], son, 2.5, 0.08)
    dur = s.write(path, fade=1.0)
    print(f'{path}: {dur:.2f} sn')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'goz_kirpma.wav')
