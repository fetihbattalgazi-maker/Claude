"""'Fırından' Reels kurgusu (1080x1920, 30 fps, 13.2 sn): kullanıcının çektiği iki gerçek görüntü birleşir.
  0.0-4.8   giris.mov (tepsi fırına girer, 60 fps, %60 yavaş çekim) + "Tek kural: paylaşmak." / "Başında beklemeye gerek yok. Ama bekleyeceksin."
  4.5-9.6   cikis.mov (pişmiş tepsi fırından çıkar, yavaş çekimden normal hıza) + "Tepsi çıktı. Plan bozuldu."
            iki çekimin ortasındaki boş fırın kareleri eşleşir; 0.33 sn yumuşak geçiş
  9.6-13.2  bulanık pişmiş tepsi üstünde logo, slogan + "Yolda biraz eksilir.", SİPARİŞ İÇİN DM · @bitepsiden
Profesyonel görünüm: üstteki bulanık gri bant kırpılır, sıcak renk düzeltmesi, yavaş itme (push-in), vuruşa oturan kesimler.
Kullanım: node render_katmanlar.js && python3 muzik.py out/muzik.wav && python3 kurgu.py
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

D = Path(__file__).parent
OUT = D / 'out'
K = OUT / 'katman'
W, H, FPS, TOPLAM = 1080, 1920, 30, 13.2
L = {p.stem: Image.open(p).convert('RGBA') for p in K.glob('*.png')}

# üst gri bandı at, hafif yakınlaştır; sıcak, hafif kontrastlı renk düzeltmesi
DUZ = ('crop=972:1728:54:192,scale=1080:1920:flags=lanczos,'
       'eq=contrast=1.07:saturation=1.12:gamma=0.97,colorbalance=rs=.02:gs=.0:bs=-.03:rh=.03:bh=-.04,unsharp=5:5:.5')


# üstte kalan bulanık bant için sinematik koyu geçiş
_a = np.clip(1 - np.linspace(0, 1, H) / 0.2, 0, 1) ** 1.3 * 0.62
GRAD = Image.fromarray(np.dstack([np.full((H, W), 20, np.uint8)] * 3 + [(_a * 255).astype(np.uint8)[:, None].repeat(W, 1)]), 'RGBA')


def oku(dosya, bas, sure, hiz):
    """Kaynaktan [bas, bas+sure) aralığını hız çarpanıyla (1'den küçük = yavaş çekim) 30 fps kare listesi olarak okar."""
    vf = f'setpts=PTS/{hiz},fps={FPS},{DUZ}'
    ham = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(bas), '-t', str(sure), '-i', str(D / 'kaynak' / dosya),
                          '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    n = len(ham) // (W * H * 3)
    return [Image.frombytes('RGB', (W, H), ham[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]


def yumusak(p):
    p = min(max(p, 0), 1)
    return 1 - (1 - p) ** 3


def itme(im, t, sure, z0=1.0, z1=1.06):
    z = z0 + (z1 - z0) * min(max(t / sure, 0), 1)
    w, h = im.size
    cw, ch = w / z, h / z
    return im.resize((W, H), Image.BICUBIC, box=((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2))


def koy(taban, ad, y, alfa=1.0, kay=0):
    if alfa <= 0:
        return
    k = L[ad]
    if alfa < 1:
        k = k.copy()
        k.putalpha(k.getchannel('A').point(lambda v: int(v * alfa)))
    taban.alpha_composite(k, (0, round(y + kay)))


def pencere(t, a, b, gir=0.45, cik=0.4):
    """a-b saniyeleri arasında yumuşak girip çıkan opaklık."""
    if t < a or t > b:
        return 0.0
    return min(yumusak((t - a) / gir), yumusak((b - t) / cik))


def main():
    s1 = oku('giris.mov', 0, 2.9, 0.6)                                   # 4.8 sn
    s2 = oku('cikis.mov', 0.35, 2.1, 0.6) + oku('cikis.mov', 2.45, 1.52, 1.0)   # ~5.0 sn
    while len(s2) < round(5.1 * FPS):
        s2.append(s2[-1])
    son_kare = s2[-1]
    zemin = Image.blend(son_kare.filter(ImageFilter.GaussianBlur(28)), Image.new('RGB', (W, H), '#FBF8F2'), 0.58)
    S2_BAS, SON_BAS, GECIS = 4.5, 9.6, 0.33

    hedef = OUT / 'Bi_Tepsi_Reels_Firindan.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                           '-r', str(FPS), '-i', '-', '-i', str(OUT / 'muzik.wav'),
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1:LRA=9',
                           '-shortest', '-movflags', '+faststart', str(hedef)], stdin=subprocess.PIPE)
    for f in range(round(TOPLAM * FPS)):
        t = f / FPS
        if t < S2_BAS:                                                   # fırına giriş
            im = itme(s1[min(f, len(s1) - 1)], t, 4.8, 1.0, 1.07).convert('RGBA')
        elif t < SON_BAS:                                                # fırından çıkış
            ts = t - S2_BAS
            im2 = itme(s2[min(int(ts * FPS), len(s2) - 1)], ts, 5.1, 1.04, 1.0).convert('RGBA')
            if ts < GECIS:
                im1 = itme(s1[min(f, len(s1) - 1)], t, 4.8, 1.0, 1.07).convert('RGBA')
                im = Image.blend(im1, im2, yumusak(ts / GECIS))
            else:
                im = im2
        else:                                                            # kapanış kartı
            ts = t - SON_BAS
            im = itme(son_kare, 0, 1).convert('RGBA')
            a = yumusak(ts / 0.5)
            im = Image.blend(im, zemin.convert('RGBA'), a)
        if t < SON_BAS + 0.5:
            im.alpha_composite(GRAD) if t < SON_BAS else None
        # yazılar
        koy(im, 't1', 1390 + 18 * (1 - pencere(t, 0.6, 2.7)), pencere(t, 0.6, 2.7))
        koy(im, 't2', 470 + 18 * (1 - pencere(t, 2.6, 4.5, 0.4, 0.3)), pencere(t, 2.6, 4.5, 0.4, 0.3))
        koy(im, 't3', 1430 + 18 * (1 - pencere(t, 6.4, 9.3)), pencere(t, 6.4, 9.3))
        if t >= SON_BAS:
            p = yumusak((t - SON_BAS - 0.25) / 0.6)
            koy(im, 'ust', 380, p, 30 * (1 - p))
            q = yumusak((t - SON_BAS - 0.8) / 0.5)
            koy(im, 'alt', 1560, q, 24 * (1 - q))
        ff.stdin.write(im.convert('RGB').tobytes())
    ff.stdin.close()
    ff.wait()
    print(hedef)


if __name__ == '__main__':
    main()
