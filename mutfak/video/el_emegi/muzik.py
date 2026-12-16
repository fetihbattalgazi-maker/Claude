"""'El emeği göz nuru' Reels müziği: 100 BPM, Re minörden Fa majöre, akustik düzenleme (fluidsynth + FluidR3 GM).
Kurguya oturur (1 vuruş = 0.6 sn):
  0-4.8 sn   giriş: kelime kartlarında (EL, EMEĞİ, GÖZ, NURU) timpani + piyano + yaylı vuruşu, aralardaki
             çekimlerde gitar
  4.8-12 sn  mutfak montajı: her çekim 2 vuruş, akorlar Dm Bb F C Bb C, davul ve bas
  12-16 sn   kapanış: zil, yaylılar, Bb C F ile final
Gerekenler: apt-get install fluidsynth fluid-soundfont-gm ; pip install mido
Kullanım: python3 muzik.py out/muzik.wav
"""
import subprocess
import sys
from pathlib import Path

import mido

BPM, TPB = 100, 480
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'

AKOR = {'F': (53, [65, 69, 72]), 'C': (48, [64, 67, 72]), 'Dm': (50, [62, 65, 69]), 'Bb': (46, [62, 65, 70])}
GIRIS = ['Dm', 'Bb', 'F', 'C']                  # her kelime kartında bir akor (vuruş 0, 2, 4, 6)
AKORLAR = [(8, 'Dm', 2), (10, 'Bb', 2), (12, 'F', 2), (14, 'C', 2), (16, 'Bb', 2), (18, 'C', 2),
           (20, 'Bb', 2), (22, 'C', 2), (24, 'F', 2.6)]

olaylar = []


def nota(b, k, n, v, d):
    olaylar.append((b, k, n, v, d))


# kanallar: 0 gitar, 1 piyano, 2 bas, 3 glockenspiel, 4 timpani, 5 yaylı, 9 davul
PROGRAM = {0: 24, 1: 0, 2: 32, 3: 9, 4: 47, 5: 48}

# giriş: kartlarda vuruş, çekimlerde gitar arpeji
for i, ad in enumerate(GIRIS):
    b0 = i * 2
    kok, ust = AKOR[ad]
    nota(b0, 4, kok - 12 if kok - 12 >= 38 else kok, 110, 1.0)
    nota(b0, 2, kok - 12, 96, 1.0)
    for n in [kok] + ust:
        nota(b0, 1, n, 92, 1.0)
        nota(b0, 5, n, 72, 1.6)
    nota(b0, 9, 36, 104, 0.3)
    for j, n in enumerate([kok, ust[0], ust[1], ust[2]]):
        nota(b0 + 1 + j * 0.25, 0, n, 66, 0.5)
nota(7.5, 9, 39, 80, 0.3)
nota(7.75, 9, 39, 90, 0.3)

# montaj ve kapanış: gitar sekizlik arpej + tıngırtı
for b0, ad, d in AKORLAR:
    kok, ust = AKOR[ad]
    g = [kok, ust[0] - 12, ust[1] - 12, ust[2] - 12, ust[1], ust[2] - 12, ust[0], ust[1] - 12]
    adim, b = 0, b0
    while b < b0 + d - 1e-6:
        nota(b, 0, g[adim % 8], (72 if adim % 4 == 0 else 58) - (8 if b >= 24 else 0), 0.9 if b < 24 else 2.6 - (b - 24))
        b += 0.5
        adim += 1
    for i, n in enumerate([kok] + [x - 12 for x in ust]):
        nota(b0 + i * 0.025, 0, n, 64, 1.6)
    if b0 >= 24:
        nota(b0, 2, kok - 12, 92, 2.6)
    else:
        nota(b0, 2, kok - 12, 92, 0.9)
        nota(b0 + 1, 2, kok - 5, 78, 0.45)
        nota(b0 + 1.5, 2, kok - 12, 80, 0.45)
    for n in ust:
        nota(b0, 5, n - 12, 50 if b0 < 20 else 70, d)

MELODI = [(8, 74, .5), (8.5, 77, .5), (9, 81, 1), (10, 79, .5), (10.5, 77, .5), (11, 74, 1),
          (12, 72, .5), (12.5, 77, .5), (13, 81, .75), (13.75, 79, .25), (14, 79, .5), (14.5, 76, .5), (15, 72, 1),
          (16, 74, .5), (16.5, 77, .5), (17, 79, 1), (18, 76, .5), (18.5, 79, .5), (19, 84, 1),
          (20, 77, .5), (20.5, 74, .5), (21, 77, .5), (21.5, 79, .5), (22, 76, .5), (22.5, 79, .5), (23, 84, .5),
          (23.5, 79, .5)]
for b, n, d in MELODI:
    nota(b, 1, n, 80 if b < 20 else 88, d * 0.95)
for n in (65, 69, 72, 77):
    nota(24, 1, n, 86, 2.6)
for b, n in ((20.05, 89), (20.3, 93), (20.55, 96), (24.0, 101)):
    nota(b, 3, n, 70, 1.2)

# davul: 36 kick, 39 el çırpma, 82 shaker, 54 tef, 49 zil
for i in range(16, 48):
    nota(i * 0.5, 9, 82, 46 if i % 2 else 60, 0.2)
for b in range(8, 24):
    nota(b, 9, 36 if b % 2 == 0 else 39, 96 if b % 2 == 0 else 76, 0.3)
    if b % 2 == 1:
        nota(b + 0.5, 9, 36, 70, 0.3)
    if b >= 20:
        nota(b, 9, 54, 60, 0.3)
nota(23.75, 9, 39, 76, 0.3)
for b, v in ((8, 70), (20, 60), (24, 80)):
    nota(b, 9, 49, v, 3)
nota(24, 9, 36, 100, 0.5)


def midi_yaz(yol):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
    msj = [(0, 0, mido.Message('program_change', channel=k, program=p)) for k, p in PROGRAM.items()]
    for k, (rev, cho, vol) in {0: (40, 0, 100), 1: (50, 0, 108), 2: (20, 0, 100), 3: (70, 0, 80),
                               4: (60, 0, 110), 5: (80, 30, 95), 9: (30, 0, 100)}.items():
        for cc, val in ((91, rev), (93, cho), (7, vol)):
            msj.append((0, 0, mido.Message('control_change', channel=k, control=cc, value=val)))
    for b, k, n, v, d in olaylar:
        msj.append((round(b * TPB), 1, mido.Message('note_on', channel=k, note=n, velocity=v)))
        msj.append((round((b + d) * TPB), 0, mido.Message('note_off', channel=k, note=n, velocity=0)))
    msj.sort(key=lambda m: (m[0], m[1]))
    simdi = 0
    for t, _, m in msj:
        tr.append(m.copy(time=t - simdi))
        simdi = t
    mid.save(yol)


def main(hedef):
    hedef = Path(hedef)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    mid = hedef.with_suffix('.mid')
    midi_yaz(mid)
    ham = hedef.with_name(hedef.stem + '_ham.wav')
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.6', '-r', '44100', '-F', str(ham), SF2, str(mid)],
                   check=True, stdout=subprocess.DEVNULL)
    # 16 sn'ye kes, bas biraz sıcak, tiz yumuşak, sonda sönüm
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(ham), '-t', '16',
                    '-af', 'equalizer=f=120:t=q:w=1:g=2,highshelf=f=9000:g=-2,afade=t=out:st=14.8:d=1.2',
                    str(hedef)], check=True)
    ham.unlink()
    print(hedef)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / 'out' / 'muzik.wav')
