"""'Ev yapımı pasta mı arıyorsun?' Reels müziği: 100 BPM, Fa majör, akustik düzenleme.
Sentez yerine gerçek enstrüman örnekleri (FluidR3 GM soundfont, fluidsynth) çalınır: naylon gitar, piyano,
akustik bas, hafif perküsyon (kick, el çırpma, shaker), glockenspiel/celesta vurguları ve kapanışta yaylılar.
Kurgu müziğe oturtuldu (1 ölçü = 2.4 sn, 1 vuruş = 0.6 sn):
  0.0-2.4   kanca: yalnız gitar; yazı girişlerinde glockenspiel, sonda piyano girişi
  2.4-7.2   ürünler: her ürün 2 vuruş (1.2 sn), akor her üründe değişir F C Dm Bb, davul girer
  7.2-12.0  DM: hafif ritim, mesajlar 7.8 / 9.0 / 10.2'de celesta ile düşer
  12.0-16.0 kapanış: zil, yaylılar, Bb C F ile final
Gerekenler: apt-get install fluidsynth fluid-soundfont-gm ; pip install mido
Kullanım: python3 muzik.py out/muzik.wav
"""
import subprocess
import sys
from pathlib import Path

import mido

BPM, TPB = 100, 480
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'

AKOR = {'F': (53, [65, 69, 72]), 'C': (48, [64, 67, 72]), 'Dm': (50, [62, 65, 69]), 'Bb': (46, [62, 65, 70]),
        'Am': (45, [64, 69, 72])}
# (başlangıç vuruşu, akor, süre)
AKORLAR = [(0, 'F', 4), (4, 'F', 2), (6, 'C', 2), (8, 'Dm', 2), (10, 'Bb', 2),
           (12, 'Bb', 2), (14, 'C', 2), (16, 'Am', 2), (18, 'Dm', 2),
           (20, 'Bb', 2), (22, 'C', 2), (24, 'F', 2.6)]

olaylar = []                                    # (vuruş, kanal, nota, hız, süre)


def nota(b, k, n, v, d):
    olaylar.append((b, k, n, v, d))


# kanallar: 0 gitar, 1 piyano, 2 bas, 3 glockenspiel, 4 celesta, 5 yaylı, 9 davul
PROGRAM = {0: 24, 1: 0, 2: 32, 3: 9, 4: 8, 5: 48}

# gitar: sekizlik arpej, ürün geçişlerinde ve kapanışta akor tıngırtısı
for b0, ad, d in AKORLAR:
    kok, ust = AKOR[ad]
    g = [kok, ust[0] - 12, ust[1] - 12, ust[2] - 12, ust[1], ust[2] - 12, ust[0], ust[1] - 12]
    adim, b = 0, b0
    while b < b0 + d - 1e-6:
        v = (72 if adim % 4 == 0 else 58) - (8 if b >= 24 else 0)
        nota(b, 0, g[adim % len(g)], v, 0.9 if b < 24 else 2.6 - (b - 24))
        b += 0.5
        adim += 1
    if 4 <= b0 < 12 or b0 >= 20:
        for i, n in enumerate([kok] + [x - 12 for x in ust]):
            nota(b0 + i * 0.025, 0, n, 64, 1.6)

# bas: kanca hariç kökler
for b0, ad, d in AKORLAR:
    if b0 < 4:
        continue
    kok = AKOR[ad][0] - 12
    if b0 >= 24:
        nota(b0, 2, kok, 92, 2.6)
        continue
    nota(b0, 2, kok, 92, 0.9)
    nota(b0 + 1, 2, kok + (7 if b0 < 12 else 12), 78, 0.45)
    nota(b0 + 1.5, 2, kok, 80, 0.45)

# piyano melodisi
MELODI = [(3.0, 69, .5), (3.5, 70, .5),
          (4, 72, .5), (4.5, 77, .5), (5, 81, 1), (6, 79, .5), (6.5, 76, .5), (7, 72, 1),
          (8, 74, .5), (8.5, 77, .5), (9, 81, .75), (9.75, 79, .25), (10, 77, .5), (10.5, 74, .5), (11, 77, .5),
          (11.5, 79, .5),
          (12, 77, 1), (13, 74, .5), (13.5, 77, .5), (14, 76, 1.5), (15.5, 79, .5), (16, 76, 1), (17, 72, .5),
          (17.5, 76, .5), (18, 77, 1), (19, 81, .5), (19.5, 79, .5),
          (20, 77, .5), (20.5, 74, .5), (21, 77, .5), (21.5, 79, .5), (22, 76, .5), (22.5, 79, .5), (23, 84, .5),
          (23.5, 79, .5)]
for b, n, d in MELODI:
    nota(b, 1, n, 84 if b < 12 else (70 if b < 20 else 88), d * 0.95)
for n in (65, 69, 72, 77):                     # final akoru
    nota(24, 1, n, 86, 2.6)

# glockenspiel: kanca yazıları ve kapanış logosu
for b, n in ((0.25, 89), (1.0, 93), (20.05, 89), (20.3, 93), (20.55, 96), (24.0, 101)):
    nota(b, 3, n, 70, 1.2)
# celesta: DM mesajları (7.8 / 9.0 / 10.2 sn = vuruş 13 / 15 / 17)
for b, ns in ((13, (84, 88)), (15, (91, 88)), (17, (84, 89))):
    for i, n in enumerate(ns):
        nota(b + i * 0.12, 4, n, 78, 0.6)

# yaylılar: DM'de alçak, kapanışta dolgun
for b0, ad, d in AKORLAR:
    if b0 >= 12:
        for n in AKOR[ad][1]:
            nota(b0, 5, n - 12, 42 if b0 < 20 else 70, d)

# davul (kanal 9): 36 kick, 39 el çırpma, 37 rim, 82 shaker, 49 zil, 54 tef
for i in range(8, 48):
    b = i * 0.5
    nota(b, 9, 82, 46 if i % 2 else 60, 0.2)
for b in range(4, 24):
    if b < 12:                                  # ürünler
        nota(b, 9, 36 if b % 2 == 0 else 39, 96 if b % 2 == 0 else 74, 0.3)
        if b % 2 == 1:
            nota(b + 0.5, 9, 36, 70, 0.3)
    elif b < 20:                                # DM: daha sakin
        nota(b, 9, 36 if b % 2 == 0 else 37, 78 if b % 2 == 0 else 60, 0.3)
    else:                                       # kapanışa yürüyüş
        nota(b, 9, 36, 90, 0.3)
        nota(b, 9, 54, 60, 0.3)
        nota(b + 0.5, 9, 39, 70 if b < 23 else 84, 0.3)
nota(23.75, 9, 39, 76, 0.3)
for b, v in ((4, 60), (20, 60), (24, 80)):
    nota(b, 9, 49, v, 3)
nota(24, 9, 36, 100, 0.5)


def midi_yaz(yol):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
    msj = [(0, 0, mido.Message('program_change', channel=k, program=p)) for k, p in PROGRAM.items()]
    for k, (rev, cho, vol) in {0: (40, 0, 100), 1: (50, 0, 108), 2: (20, 0, 100), 3: (70, 0, 80),
                               4: (70, 0, 90), 5: (80, 30, 95), 9: (30, 0, 100)}.items():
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
