"""Bi Tepsi sinematik Reels müziği (v3): referans videodaki tarz, sinematik hip-hop.

95 BPM, Fa minör (Fm - Db - Ab - Eb). Ölçü = 2.526 sn. 17 ölçü = 42.9 sn (+ kuyruk).
Referans analizi: ~95 BPM, baştan sona derin alt bas (808), düzenli sert vuruşlar,
8. saniyeden sonra artan akor katmanları, sonda sönme. Şarkı kopyalanmaz; tarzı sentezlenir.
Yapı (ölçü): 0-2 giriş (piyano akorları, alt bas, swoosh, riser; kanca ve ilk detaylar)
             2-8 ritim A (kick, 2 ve 4'te trampet/clap, 16'lık hi-hat, 808 bas)
             8   DROP: darbe (boom) + krema dökülüşü; 8-14 ritim B (yaylılar, hi-hat ritimleri, üst piyano)
             14-15.5 final (yarım tempo, ürünler)
             15.5-17 siyaha kararma + logo: derin boom ve piyano kuyruğu
Kullanım: python3 mutfak/video/muzik3.py <cikti.wav>
Miks sonrası referansa göre EQ ve ses seviyesi (ffmpeg):
  equalizer=f=275:t=h:w=250:g=4,equalizer=f=650:t=h:w=500:g=7,equalizer=f=1200:t=h:w=600:g=9,
  equalizer=f=2750:t=h:w=2500:g=8,highshelf=f=4000:g=3,alimiter=limit=0.9:level=disabled,loudnorm=I=-14:TP=-1:LRA=9
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'music'))
from synthlib import SR, Score, bp, hp, hz, lp  # noqa: E402

BPM = 95
BEAT = 60 / BPM
BAR = 4 * BEAT
S16 = BEAT / 4
NBAR = 17
TOPLAM = NBAR * BAR + 2.5

Fm = (['F3', 'Ab3', 'C4', 'Eb4'], 'F2')
Db = (['Db3', 'F3', 'Ab3', 'C4'], 'Db2')
Ab = (['Ab2', 'C3', 'Eb3', 'G3'], 'Ab1')
Eb = (['Eb3', 'G3', 'Bb3', 'D4'], 'Eb2')
DONGU = [Fm, Db, Ab, Eb]


class Sinema(Score):
    def k808(self, nota, t0, dur, gain=0.5, glide=0.0):
        """808 alt bas: sinüs, başta hafif perde düşüşü, yumuşak doyum."""
        n = int(dur * SR)
        t = np.arange(n) / SR
        f0 = hz(nota)
        f = f0 * (1 + 0.5 * np.exp(-t / 0.03)) * (1 + glide * np.minimum(t / dur, 1))
        s = np.sin(2 * np.pi * np.cumsum(f) / SR)
        s = np.tanh(2.6 * s) * np.exp(-t / max(0.4, dur * 0.9))  # doyum: üst harmonikler telefonda da duyulsun
        s[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
        self.add(s, t0, gain)

    def kick2(self, t0, gain=0.55):
        n = int(0.35 * SR)
        t = np.arange(n) / SR
        f = 50 + 140 * np.exp(-t / 0.025)
        s = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12))
        s += bp(self.rng.standard_normal(n), 2000, 6000) * np.exp(-t / 0.004) * 0.3
        self.add(s, t0, gain)

    def trampet(self, t0, gain=0.3):
        n = int(0.3 * SR)
        t = np.arange(n) / SR
        g = bp(self.rng.standard_normal(n), 1500, 9000) * np.exp(-t / 0.07)
        g += 0.5 * np.sin(2 * np.pi * 200 * t) * np.exp(-t / 0.03)
        cl = sum(bp(self.rng.standard_normal(n), 1000, 5000) * np.exp(-np.maximum(t - d, 0) / 0.012) * (t >= d)
                 for d in (0, 0.009, 0.018))
        self.add(g + 0.6 * cl, t0, gain, 0.05)

    def hat(self, t0, gain=0.06, acik=False):
        n = int((0.25 if acik else 0.04) * SR)
        t = np.arange(n) / SR
        s = hp(self.rng.standard_normal(n), 8000) * np.exp(-t / (0.08 if acik else 0.01))
        self.add(s, t0, gain, 0.3)

    def piyano(self, nota, t0, gain=0.14, dur=2.0, pan=0.0):
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = hz(nota)
        s = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d) for m, a, d in
                [(1, 1.0, 1.4), (2, 0.35, 0.7), (3, 0.12, 0.35)])
        s[:60] *= np.linspace(0, 1, 60)
        self.add(lp(s, 2500), t0, gain, pan)

    def yayli(self, notes, t0, dur, gain=0.08):
        n = int((dur + 1.0) * SR)
        s = np.zeros(n)
        for nt in notes:
            for d in (-0.006, 0.0, 0.006):
                s += self.saw(hz(nt), n, d)
        s = lp(s, 1600, 4) / (3 * len(notes))
        self.add(s * self.env(n, 0.5, 1.0), t0, gain)

    def stab(self, notes, t0, gain=0.1):
        """Kısa, sıcak akor vuruşu (filtreli testere): orta frekans dolgusu."""
        n = int(0.35 * SR)
        t = np.arange(n) / SR
        x = sum(self.saw(hz(nt.replace('2', '3')), n, d) for nt in notes for d in (-0.004, 0.004))
        x = lp(x / (2 * len(notes)), 2200, 2) * np.exp(-t / 0.12)
        x[:80] *= np.linspace(0, 1, 80)
        self.add(x, t0, gain, 0.15)

    def boom(self, t0, gain=0.7):
        """Sinematik darbe: derin düşen sinüs + gürültü kuyruğu."""
        n = int(3.0 * SR)
        t = np.arange(n) / SR
        f = 32 + 90 * np.exp(-t / 0.08)
        s = np.tanh(2.0 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.9))
        s += lp(self.rng.standard_normal(n), 900) * np.exp(-t / 0.5) * 0.35
        self.add(s, t0, gain)

    def swoosh(self, t_end, dur=0.8, gain=0.12):
        """Geçiş sesi: yükselen filtreli gürültü, kesmede biter."""
        n = int(dur * SR)
        t = np.arange(n) / SR
        noise = self.rng.standard_normal(n)
        out = np.zeros(n)
        parca = 8
        for i in range(parca):
            a, b = i * n // parca, (i + 1) * n // parca
            fc = 600 * (12 ** (i / parca))
            out[a:b] = bp(noise, fc * 0.6, min(fc * 1.6, 18000))[a:b]
        self.add(out * (t / dur) ** 2, t_end - dur, gain)


def main(path):
    s = Sinema(TOPLAM, seed=5)
    for b in range(NBAR):
        t0 = b * BAR
        ch, kok = DONGU[b % 4]
        giris = b < 2
        final = 14 <= b < 15.5
        son = b >= 15
        # piyano akorları: her ölçüde akor + senkoplu tekrar
        if not son:
            for i, nt in enumerate(ch):
                s.piyano(nt, t0 + i * 0.012, 0.17, 2.4, -0.2 + 0.13 * i)
            if b >= 8:
                for i, nt in enumerate(ch[1:]):
                    s.piyano(nt.replace('3', '4').replace('2', '3'), t0 + 2.5 * BEAT + i * 0.01, 0.13, 1.4, 0.3)
        if giris:
            s.k808(kok, t0, BAR * 0.95, 0.55)
            s.yayli(ch, t0, BAR, 0.08)
            continue
        if son:
            continue
        # 808: köke ve ölçünün sonunda bir senkop
        s.k808(kok, t0, BEAT * 2.4, 0.75)
        s.k808(kok, t0 + 2.75 * BEAT, BEAT * 1.2, 0.65)
        if final:
            s.kick2(t0, 0.5)
            s.trampet(t0 + 2 * BEAT, 0.28)
            s.yayli(ch, t0, BAR, 0.16)
            for k in range(4):
                s.hat(t0 + k * BEAT, 0.04)
            continue
        # davul: hip-hop kalıbı (kick 1, 2.75, 3.5; trampet 2 ve 4)
        for z in (0, 2.75 * BEAT / BEAT, 3.5):
            s.kick2(t0 + z * BEAT, 0.55)
        for z in (1, 3):
            s.trampet(t0 + z * BEAT, 0.3)
        # hi-hat: 8'likler, ritim B'de 16'lık ve ölçü sonunda üçleme rulosu
        adim = S16 if b >= 8 else BEAT / 2
        k = 0
        while k * adim < BAR - 0.01:
            s.hat(t0 + k * adim, 0.055 if (k * adim) % BEAT < 0.01 else 0.035)
            k += 1
        if b >= 8 and b % 2 == 1:
            for r in range(6):
                s.hat(t0 + 3 * BEAT + r * BEAT / 6, 0.03 + 0.005 * r)
        s.yayli(ch, t0, BAR, 0.16 if b >= 8 else 0.1)
        if b >= 8:
            s.hat(t0 + 1.5 * BEAT, 0.04, acik=True)
            for z in (0.5, 1.75, 2.5, 3.25):
                s.stab(ch, t0 + z * BEAT, 0.12)
    # geçişler ve darbeler
    s.swoosh(2 * BAR, 1.2, 0.12)
    s.riser(8 * BAR, 2 * BAR, 0.09)
    s.swoosh(8 * BAR, 0.9, 0.14)
    s.boom(8 * BAR, 0.75)          # DROP: krema dökülüşü
    s.swoosh(14 * BAR, 0.8, 0.1)
    s.boom(15.5 * BAR, 0.6)        # siyaha kararma + logo
    for i, nt in enumerate(['F3', 'Ab3', 'C4', 'F4']):
        s.piyano(nt, 15.5 * BAR + 0.05 + i * 0.18, 0.13, 4.0, -0.2 + 0.13 * i)
    s.yayli(Fm[0], 15.5 * BAR, 2 * BAR, 0.08)
    dur = s.write(path, fade=1.8)
    print(f'{path}: {dur:.2f} sn, {BPM} BPM, ölçü {BAR:.3f} sn, {NBAR} ölçü')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'bitepsi_muzik3.wav')
