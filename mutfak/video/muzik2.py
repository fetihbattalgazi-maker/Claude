"""Bi Tepsi Reels müziği v2: hareketli, enerjik, mutfak groove'u.

124 BPM, Fa majör (F - C - Dm - Bb). Ölçü = 1.935 sn. 31 ölçü = 60.0 sn.
Yapı (ölçü, video kurgusuyla eşli):
              0 kanca (riff + el çırpma + kick)
              1-15 groove A (taban ve dolgu hazırlığı)
              15-17 yükseliş (trampet dolgusu, riser) -> 17'de krema dökülüşü
              17-25 groove B, drop (tam enerji: akor vuruşları, üst riff, açık hi-hat; krema, limon, böğürtlen)
              25-27 kırılma (yarım tempo, böğürtlen ve zaman atlaması)
              27-29 final (crash + tam groove, "Afiyet olsun")
              29-31 kapanış (büyük vuruş + çan, logo)
Örnek ses veya yapay zekâ yok; her şey music/synthlib.py ve aşağıdaki davul sesleriyle sentezlenir.
Kullanım: python3 mutfak/video/muzik2.py <cikti.wav>
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'music'))
from synthlib import SR, Score, bp, hp, hz  # noqa: E402

BPM = 124
BEAT = 60 / BPM
BAR = 4 * BEAT
S16 = BEAT / 4
NBAR = 31
TOPLAM = NBAR * BAR

F_ = (['F3', 'A3', 'C4'], 'F2')
C_ = (['C4', 'E4', 'G4'], 'C2')
Dm = (['D4', 'F4', 'A4'], 'D2')
Bb = (['Bb3', 'D4', 'F4'], 'Bb1')
DONGU = [F_, C_, Dm, Bb]


class Groove(Score):
    def hat(self, t0, gain=0.05, acik=False):
        n = int((0.22 if acik else 0.035) * SR)
        t = np.arange(n) / SR
        s = hp(self.rng.standard_normal(n), 7000) * np.exp(-t / (0.07 if acik else 0.009))
        self.add(s, t0, gain, 0.25)

    def snare(self, t0, gain=0.16):
        n = int(0.22 * SR)
        t = np.arange(n) / SR
        s = bp(self.rng.standard_normal(n), 1200, 7000) * np.exp(-t / 0.06)
        s += 0.6 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04)
        self.add(s, t0, gain, -0.1)

    def crash(self, t0, gain=0.09):
        n = int(2.2 * SR)
        t = np.arange(n) / SR
        self.add(hp(self.rng.standard_normal(n), 4500) * np.exp(-t / 0.7), t0, gain, 0.15)

    def stab(self, ch, t0, gain=0.12):
        n = int(0.16 * SR)
        t = np.arange(n) / SR
        s = sum(np.sign(np.sin(2 * np.pi * hz(c.replace('3', '4')) * t)) for c in ch) / len(ch)
        from synthlib import lp
        s = lp(s, 2400, 2) * np.exp(-t / 0.07)
        self.add(s, t0, gain, 0.0)

    def bas_okt(self, root, t0, gain=0.3):
        """Oktav zıplayan 8'lik bas: kök - üst oktav."""
        yuk = root[:-1] + str(int(root[-1]) + 1)
        for i in range(8):
            nota = root if i % 2 == 0 else yuk
            self.bass(nota, t0 + i * BEAT / 2, BEAT / 2 * 0.9, gain * (1.0 if i % 2 == 0 else 0.75))


RIFF = (0, 2, 1, 2, 0, 1, 2, 1)  # senkoplu marimba deseni (16'lıklar üzerinde, bazıları atlanır)
RIFF_ZAMAN = (0, 3, 4, 6, 8, 10, 11, 14)


def riff(s, ch, t0, oktav, gain):
    notalar = [c[:-1] + str(int(c[-1]) + oktav) for c in ch[0]]
    for z, i in zip(RIFF_ZAMAN, RIFF):
        s.marimba(notalar[i], t0 + z * S16, gain, 0.3 if z % 4 else -0.3)


def main(path):
    s = Groove(TOPLAM + 0.5, seed=11)
    for b in range(NBAR):
        t0 = b * BAR
        ch = DONGU[b % 4]
        giris = False
        yukselis = b in (15, 16)
        kirilma = b in (25, 26)
        kapanis = b >= 29
        if kapanis:
            continue
        # pad her yerde, hafif
        s.pad(ch[0], t0, BAR, 0.07 if not kirilma else 0.11, 1300, att=0.05, rel=0.4)
        # riff
        riff(s, ch, t0, 1, 0.2 if not giris else 0.24)
        if 17 <= b < 25 or 27 <= b < 29:
            riff(s, ch, t0 + S16 * 2, 2, 0.09)  # üst oktav cevap
        # el çırpma 2 ve 4
        for v in (1, 3):
            s.clap(t0 + v * BEAT, 0.12 if not kirilma else 0.08)
        if giris:
            continue
        if kirilma:
            # yarım tempo: kick 1 ve 3'te değil, sadece 1'de; bas uzun
            s.kick(t0, 0.36)
            s.bass(ch[1], t0, BAR, 0.3)
            for k in range(8):
                s.hat(t0 + k * BEAT / 2, 0.03)
            continue
        # düz kick
        for v in range(4):
            s.kick(t0 + v * BEAT, 0.42 if v % 2 == 0 else 0.36)
        s.bas_okt(ch[1], t0, 0.26)
        # 16'lık hi-hat, vurgulu
        for k in range(16):
            s.hat(t0 + k * S16, 0.05 if k % 4 == 2 else 0.028)
        if (17 <= b < 25 or 27 <= b < 29) and not yukselis:
            for v in range(4):
                s.hat(t0 + v * BEAT + BEAT / 2, 0.045, acik=True)
            # akor vuruşları offbeat
            for v in range(4):
                s.stab(ch[0], t0 + v * BEAT + BEAT / 2, 0.08)
        if yukselis:
            # trampet dolgusu: 8'likten 16'lığa sıklaşır
            adim = BEAT / 2 if b == 15 else S16
            k = 0
            while k * adim < BAR - 0.01:
                s.snare(t0 + k * adim, 0.07 + 0.06 * (k * adim / BAR) + (0.04 if b == 16 else 0))
                k += 1
    # bölüm başı crash'ler
    for b in (1, 17, 27):
        s.crash(b * BAR, 0.1)
    s.riser(17 * BAR, 2 * BAR, 0.08)
    s.riser(27 * BAR, 2 * BAR, 0.07)
    s.riser(29 * BAR, 1 * BAR, 0.06)
    # kapanış: büyük vuruş + çan
    t = 29 * BAR
    s.hit(t, 0.55, root='F')
    s.crash(t, 0.12)
    s.pad(F_[0], t, 2 * BAR, 0.15, 1500, att=0.02, rel=1.4)
    for i, n in enumerate(['F5', 'A5', 'C6', 'F6']):
        s.bell(n, t + 0.2 + i * BEAT / 2, 0.15)
    dur = s.write(path, fade=1.0)
    print(f'{path}: {dur:.2f} sn, {BPM} BPM, ölçü {BAR:.3f} sn, {NBAR} ölçü')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'bitepsi_muzik2.wav')
