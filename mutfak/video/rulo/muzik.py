"""'Fırından' Reels müziği, 2. sürüm: 125 BPM (1 vuruş = 0.48 sn), Do majör, neşeli akustik pop.
Gerçek enstrüman örnekleri (FluidR3 GM, fluidsynth): çelik telli gitar (tıngırtı), marimba, flüt, akustik bas,
rhodes pedi, glockenspiel, el çırpma, shaker, tef.
 0-10 vuruş   (0-4.8 sn)  fırına giriş: marimba arpeji + hafif shaker, glockenspiel girişi
 10-20 vuruş  (4.8-9.6)   tepsi çıkar: gitar tıngırtısı, bas, davul, flüt melodisi
 20-27.5 vuruş (9.6-13.2) kapanış: tek akor, çan ışıltısı, zil, sönüm
Kullanım: python3 muzik.py out/muzik.wav   (gerekenler: fluidsynth, fluid-soundfont-gm, mido)
"""
import subprocess
import sys
from pathlib import Path

import mido

BPM, TPB = 125, 480
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
# akor: (bas kökü, gitar tonları, üst sesler)
AKOR = {'C': (36, [48, 52, 55, 60, 64]), 'G': (43, [43, 47, 50, 55, 59]), 'Am': (45, [45, 52, 57, 60, 64]),
        'F': (41, [41, 48, 53, 57, 60])}
SIRA = [(0, 'C'), (2.5, 'G'), (5, 'Am'), (7.5, 'F'), (10, 'C'), (12.5, 'G'), (15, 'Am'), (17.5, 'F'), (20, 'C')]
PROGRAM = {0: 25, 1: 12, 2: 32, 3: 9, 4: 73, 5: 4}   # gitar, marimba, bas, glockenspiel, flüt, rhodes; 9 davul
olaylar = []


def nota(b, k, n, v, d):
    olaylar.append((b, k, n, v, d))


bitis = lambda i: SIRA[i + 1][0] if i + 1 < len(SIRA) else 27.5
for i, (b0, ad) in enumerate(SIRA):
    kok, gt = AKOR[ad]
    son = bitis(i)
    # marimba arpeji (her yerde), 8'likler
    b, j = b0, 0
    while b < son - 1e-6:
        nota(b, 1, gt[j % len(gt)] + 12, 64 if b < 10 else 72, 0.4)
        b += 0.5
        j += 1
    if b0 >= 10:                                  # gitar tıngırtısı (aşağı-yukarı), bas
        for sb in (b0, b0 + 1, b0 + 1.5, b0 + 2) if b0 < 20 else (b0,):
            if sb < son:
                for q, n in enumerate(gt[:4]):
                    nota(sb + q * 0.02, 0, n + 12, 70 if sb == b0 else 56, 0.6 if b0 < 20 else 6)
        nota(b0, 2, kok, 94, 0.9 if b0 < 20 else 6)
        if b0 < 20:
            nota(b0 + 1.5, 2, kok + 7, 76, 0.4)
    for n in gt[:3]:                               # rhodes pedi
        nota(b0, 5, n + 12, 38 if b0 < 10 else 54, son - b0)

MELODI = [(10, 79, .5), (10.5, 81, .5), (11, 84, 1), (12.5, 83, .5), (13, 79, 1), (14, 76, 1),
          (15, 81, .5), (15.5, 84, .5), (16, 88, 1.5), (17.5, 86, .5), (18, 84, 1), (19, 81, 1),
          (20, 84, 1.5), (21.5, 88, 1), (22.5, 91, 4)]
for b, n, d in MELODI:
    nota(b, 4, n, 84, d * 0.95)
for b, n in ((0.5, 96), (4, 100), (7, 96), (9.5, 103), (20, 103), (20.5, 100), (21, 96), (21.5, 91), (22, 96)):
    nota(b, 3, n, 66, 1.4)

for i in range(0, 55):                             # shaker 8'likler
    b = i * 0.5
    nota(b, 9, 82, 36 if b < 10 else (50 if i % 2 else 62), 0.2)
for b in range(10, 20):                            # kick + el çırpma + tef
    nota(b, 9, 36 if b % 2 == 0 else 39, 100 if b % 2 == 0 else 86, 0.3)
    if b % 2:
        nota(b + 0.5, 9, 36, 70, 0.3)
    nota(b + 0.5, 9, 54, 48, 0.2)
nota(19.5, 9, 39, 80, 0.3)
nota(19.75, 9, 39, 92, 0.3)
nota(20, 9, 49, 84, 4)
nota(20, 9, 36, 104, 0.5)


def midi_yaz(yol):
    mid = mido.MidiFile(ticks_per_beat=TPB)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(BPM)))
    msj = [(0, 0, mido.Message('program_change', channel=k, program=p)) for k, p in PROGRAM.items()]
    for k, (rev, cho, vol) in {0: (35, 0, 96), 1: (45, 0, 100), 2: (20, 0, 100), 3: (70, 0, 80),
                               4: (60, 0, 96), 5: (60, 20, 80), 9: (30, 0, 100)}.items():
        for cc, val in ((91, rev), (93, cho), (7, vol)):
            msj.append((0, 0, mido.Message('control_change', channel=k, control=cc, value=val)))
    for b, k, n, v, d in olaylar:
        msj.append((round(b * TPB), 1, mido.Message('note_on', channel=k, note=n, velocity=min(v, 127))))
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
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(ham), '-t', '13.2',
                    '-af', 'equalizer=f=120:t=q:w=1:g=2,highshelf=f=9000:g=-2,afade=t=out:st=11.9:d=1.3', str(hedef)],
                   check=True)
    ham.unlink()
    print(hedef)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / 'out' / 'muzik.wav')
