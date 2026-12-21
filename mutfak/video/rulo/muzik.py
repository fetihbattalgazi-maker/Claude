"""'Fırından' Reels müziği: 100 BPM (1 vuruş = 0.6 sn), Fa majör, sıcak akustik düzenleme (fluidsynth + FluidR3 GM).
 0-8 vuruş   gitar arpeji (tepsi fırına girer, fırında bekler), 1. vuruşta glockenspiel
 8-16 vuruş  tepsi çıkar: piyano melodisi, yaylılar, bas, hafif davul (kick, el çırpma, shaker)
 16-22 vuruş kapanış: akor Fa, glockenspiel ışıltısı, zil, sönüm
Kullanım: python3 muzik.py out/muzik.wav   (gerekenler: fluidsynth, fluid-soundfont-gm, mido)
"""
import subprocess
import sys
from pathlib import Path

import mido

BPM, TPB = 100, 480
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
AKOR = {'F': (53, [65, 69, 72]), 'C': (48, [64, 67, 72]), 'Dm': (50, [62, 65, 69]), 'Bb': (46, [62, 65, 70])}
AKORLAR = [(0, 'F', 4), (4, 'Dm', 4), (8, 'Bb', 4), (12, 'C', 4), (16, 'F', 6.6)]
PROGRAM = {0: 24, 1: 0, 2: 32, 3: 9, 5: 48}      # gitar, piyano, bas, glockenspiel, yaylı; 9 davul
olaylar = []


def nota(b, k, n, v, d):
    olaylar.append((b, k, n, v, d))


for b0, ad, d in AKORLAR:
    kok, ust = AKOR[ad]
    g = [kok, ust[0] - 12, ust[1] - 12, ust[2] - 12, ust[1], ust[2] - 12, ust[0], ust[1] - 12]
    b, i = b0, 0
    while b < b0 + d - 1e-6:
        son = b0 >= 16
        nota(b, 0, g[i % 8], (62 if b < 8 else 72) - (8 if son else 0), 2.8 - (b - 16) if son else 0.9)
        b += 0.5
        i += 1
    for j, n in enumerate([kok] + [x - 12 for x in ust]):
        nota(b0 + j * 0.03, 0, n, 60, 2.0)
    if b0 >= 8:
        nota(b0, 2, kok - 12, 92, 0.9 if b0 < 16 else 5)
        if b0 < 16:
            nota(b0 + 2, 2, kok - 5, 78, 0.9)
        for n in ust:
            nota(b0, 5, n - 12, 52 if b0 < 16 else 70, d)

MELODI = [(8, 74, 1), (9, 77, 1), (10, 81, 2), (12, 79, 1), (13, 76, 1), (14, 72, 1), (15, 76, 1),
          (16, 77, 1.5), (17.5, 81, .5), (18, 84, 3.5)]
for b, n, d in MELODI:
    nota(b, 1, n, 82 if b < 16 else 90, d * 0.97)
for n in (65, 69, 72, 77):
    nota(16, 1, n, 84, 6)
for b, n in ((1, 89), (5, 93), (11, 96), (16, 101), (16.5, 96), (17, 93), (17.5, 89)):
    nota(b, 3, n, 68, 1.4)

for i in range(16, 32):                        # shaker
    nota(i * 0.5, 9, 82, 44 if i % 2 else 56, 0.2)
for b in range(8, 16):
    nota(b, 9, 36 if b % 2 == 0 else 39, 92 if b % 2 == 0 else 72, 0.3)
    if b % 2:
        nota(b + 0.5, 9, 36, 66, 0.3)
nota(15.5, 9, 39, 80, 0.3)
nota(15.75, 9, 39, 90, 0.3)
nota(16, 9, 49, 80, 4)
nota(16, 9, 36, 100, 0.5)


def midi_yaz(yol):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
    msj = [(0, 0, mido.Message('program_change', channel=k, program=p)) for k, p in PROGRAM.items()]
    for k, (rev, cho, vol) in {0: (40, 0, 100), 1: (55, 0, 108), 2: (20, 0, 100), 3: (70, 0, 80),
                               5: (80, 30, 95), 9: (30, 0, 100)}.items():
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
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(ham), '-t', '13.2',
                    '-af', 'equalizer=f=120:t=q:w=1:g=2,highshelf=f=9000:g=-2,afade=t=out:st=11.9:d=1.3', str(hedef)],
                   check=True)
    ham.unlink()
    print(hedef)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / 'out' / 'muzik.wav')
