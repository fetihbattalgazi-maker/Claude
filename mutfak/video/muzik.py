"""Bi Tepsi tanıtım videosu müziği: sıcak, neşeli, ev mutfağı havası.

108 BPM, Do majör. Bar = 2.222 sn. 18 bar = 40 sn.
Yapı: 0-2 bar giriş (marimba + pad), 2-14 bar ana groove (kick, clap, tık, bas),
14-16 bar yükselen geçiş, 16-18 bar final vuruşu + çan (logo ekranı).
Örnek ses veya yapay zekâ kullanılmaz; her şey music/synthlib.py ile sentezlenir.
Kullanım: python3 mutfak/video/muzik.py <cikti.wav>
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'music'))
from synthlib import Score  # noqa: E402

BPM = 108
BEAT = 60 / BPM
BAR = 4 * BEAT
TOPLAM = 18 * BAR  # 40.0 sn

C = (['C4', 'E4', 'G4'], 'C3')
G = (['G3', 'B3', 'D4'], 'G2')
Am = (['A3', 'C4', 'E4'], 'A2')
F = (['F3', 'A3', 'C4'], 'F2')
DONGU = [C, G, Am, F]


def main(path):
    s = Score(TOPLAM + 0.5, seed=7)
    # giriş: marimba arpej + yumuşak pad (bar 0-2)
    for k in range(2):
        ch, _ = DONGU[k]
        s.pad(ch, k * BAR, BAR, 0.10, 900, att=0.6)
        s.arp([c.replace('3', '4').replace('4', '5') for c in ch], k * BAR, (k + 1) * BAR, BEAT / 2, 'marimba', 0.22)
    # ana bölüm: 3 tur akor döngüsü (bar 2-14)
    for k in range(2, 14):
        ch, root = DONGU[k % 4]
        t0 = k * BAR
        s.pad(ch, t0, BAR, 0.12, 1100)
        s.bass(root, t0, BAR * 0.5, 0.32)
        s.bass(root, t0 + BAR * 0.5, BAR * 0.5, 0.28)
        s.arp([c.replace('3', '4') for c in ch], t0, t0 + BAR, BEAT / 2, 'marimba', 0.2, (0, 2, 1, 2))
        if k >= 4:
            s.arp([c.replace('3', '5').replace('4', '5') for c in ch], t0, t0 + BAR, BEAT, 'pizz', 0.12, (2, 1, 0, 1))
        for b in range(4):
            s.kick(t0 + b * BEAT, 0.34 if b % 2 == 0 else 0.22)
            if b % 2 == 1:
                s.clap(t0 + b * BEAT, 0.11)
        s.ticks(t0, t0 + BAR, BEAT / 2, 0.035)
    # yükselen geçiş (bar 14-16): davul seyrelir, riser
    for k in (14, 15):
        ch, root = DONGU[k % 4]
        t0 = k * BAR
        s.pad(ch, t0, BAR, 0.14, 1400)
        s.bass(root, t0, BAR, 0.25)
        s.arp([c.replace('3', '5').replace('4', '5') for c in ch], t0, t0 + BAR, BEAT / 4, 'marimba', 0.16, (0, 1, 2, 1))
    for b in range(8):
        s.kick(15 * BAR + b * BEAT / 2, 0.12 + 0.03 * b)
    s.riser(16 * BAR, 2 * BAR, 0.09)
    # final (bar 16-18): vuruş + çan, logo ekranı
    t = 16 * BAR
    s.hit(t, 0.5, root='C')
    s.pad(C[0], t, 2 * BAR, 0.16, 1200, att=0.05, rel=1.6)
    for i, n in enumerate(['C5', 'E5', 'G5', 'C6']):
        s.bell(n, t + 0.25 + i * BEAT / 2, 0.16)
    dur = s.write(path, fade=1.2)
    print(f'{path}: {dur:.2f} sn, {BPM} BPM, bar {BAR:.3f} sn')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'bitepsi_muzik.wav')
