"""El emeği göz nuru Reels kurgusu (1080x1920, 30 fps, ~11.2 sn). Müzik: kullanıcının gönderdiği referans videonun müziği; kesimler
vuruşa (0.478 sn) oturur. Çekimler el göstermez (kaynak/*.mp4, Higgsfield MAGI-2).
  0-8 vuruş   EL · çekim · EMEĞİ · çekim · GÖZ · çekim · NURU · çekim
  8-17 vuruş  montaj: çilek, karamel, süt, limonlu kek
  17-23 vuruş tabakta cheesecake, logo, slogan, SİPARİŞ İÇİN DM · @bitepsiden
Kullanım: node render_katmanlar.js && python3 kurgu.py   (müzik: out/muzik.wav, referanstan kesilmiş)
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

D = Path(__file__).parent
OUT = D / 'out'
K = OUT / 'katman'
W, H, FPS = 1080, 1920, 30
L = {p.stem: Image.open(p).convert('RGBA') for p in K.glob('*.png')}

B = 0.4805                                        # müzik: ~125 BPM, 1 vuruş = 0.4805 sn
# (vuruş sayısı, kaynak, klipteki başlangıç sn); kaynak 'k1'.. kelime kartı, 'son' kapanış.
# Müzik kesintisiz tek parça (referanstan 9.99-21.22 sn), 23 vuruş: 8 giriş + 9 montaj + 6 kapanış
VURUS = [(1, 'k1', 0), (1, '3_firin', 1.0), (1, 'k2', 0), (1, '2_karamel', 1.6),
         (1, 'k3', 0), (1, 'y1', 1.2), (1, 'k4', 0), (1, 'y2', 1.5),
         (2, 'y3', 0.3), (2, '2_karamel', 0.2), (2, 'y1', 2.2), (3, 'y2', 0.4),
         (6, 'son', 0)]
PLAN, _t = [], 0.0
for _i, (_n, _ad, _kb) in enumerate(VURUS):
    _d = _n * B + (0.17 if _i == len(VURUS) - 1 else 0)     # son vuruşun kuyruğu
    PLAN.append((_t, _d, _ad, _kb))
    _t += _d
TOPLAM = round(_t, 3)

SON_FOTO = Image.open(D.parent / 'tabak_degisim' / 'kaynak' / '1_cheesecake.jpg').convert('RGB')
SON_FOTO = SON_FOTO.crop((0, round((SON_FOTO.height - SON_FOTO.width * 16 / 9) / 2), SON_FOTO.width,
                          round((SON_FOTO.height + SON_FOTO.width * 16 / 9) / 2))).resize((W * 2, H * 2), Image.LANCZOS)


# kapanışta yazının okunması için üstte krem perde (aşağı doğru kaybolur)
_g = np.clip(1 - np.linspace(0, 1, H) / 0.55, 0, 1)[:, None] ** 1.4 * 0.72
PERDE = Image.fromarray(np.dstack([np.full((H, W), c, np.uint8) for c in (251, 248, 242)]
                                  + [(_g * 255).astype(np.uint8).repeat(W, 1)]), 'RGBA')


def yumusak(p):
    p = min(max(p, 0), 1)
    return 1 - (1 - p) ** 3


def zoom(im, z):
    w, h = im.size
    cw, ch = w / z, h / z
    return im.resize((W, H), Image.BICUBIC, box=((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2))


def klip_kareleri(ad, bas, sure):
    """Klipten gereken aralığı 30 fps'e çevirip okur (yalnız o bölüm bellekte tutulur)."""
    n = round(sure * FPS) + 2
    ham = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(bas), '-i', str(D / 'kaynak' / f'{ad}.mp4'),
                          '-vf', f'fps={FPS},scale={W}:{H}', '-frames:v', str(n), '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    kareler = [Image.frombytes('RGB', (W, H), ham[i * W * H * 3:(i + 1) * W * H * 3])
               for i in range(len(ham) // (W * H * 3))]
    return kareler


def koy(taban, ad, y, alfa=1.0, olcek=1.0):
    k = L[ad]
    if abs(olcek - 1) > 1e-3:
        k = k.resize((round(k.width * olcek), round(k.height * olcek)), Image.BICUBIC)
    if alfa < 1:
        k = k.copy()
        k.putalpha(k.getchannel('A').point(lambda v: int(v * alfa)))
    taban.alpha_composite(k, (round((W - k.width) / 2), round(y - (k.height - L[ad].height) / 2)))


def main():
    hedef = OUT / 'Bi_Tepsi_Reels_El_Emegi.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                           '-r', str(FPS), '-i', '-', '-i', str(OUT / 'muzik.wav'),
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1:LRA=9',
                           '-shortest', '-movflags', '+faststart', str(hedef)], stdin=subprocess.PIPE)
    onceki = None
    for bas, sure, ad, kb in PLAN:
        kart = len(ad) == 2 and ad[0] == 'k'
        kareler = None if (kart or ad == 'son') else klip_kareleri(ad, kb, sure + 0.1)
        NF = round((bas + sure) * FPS) - round(bas * FPS)      # sürüklenme olmasın: kareler toplam süreye göre
        for f in range(NF):
            t = f / FPS
            if kart:                       # kelime kartı: hafif büyüyerek oturur
                im = Image.new('RGBA', (W, H), '#2F3620')
                koy(im, ad, 0, olcek=1.06 - 0.06 * yumusak(t / 0.25))
            elif ad == 'son':
                im = zoom(SON_FOTO, 1.0 + 0.04 * t / sure).convert('RGBA')
                im.alpha_composite(PERDE)
                p = yumusak((t - 0.2) / 0.6)
                koy(im, 'ust', 60 + 40 * (1 - p), alfa=p)
                q = yumusak((t - 0.7) / 0.5)
                koy(im, 'alt', 1640 + 30 * (1 - q), alfa=q)
                if t < 0.3 and onceki is not None:        # montajdan yumuşak geçiş
                    im = Image.blend(onceki.convert('RGBA'), im, yumusak(t / 0.3))
            else:                                         # çekim: hafif itme
                im = zoom(kareler[min(f, len(kareler) - 1)], 1.0 + 0.05 * t / sure)
            im = im.convert('RGB')
            ff.stdin.write(im.tobytes())
            onceki = im
    ff.stdin.close()
    ff.wait()
    print(hedef)


if __name__ == '__main__':
    main()
