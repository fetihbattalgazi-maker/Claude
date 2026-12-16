"""'Ev yapımı tatlı mı arıyorsun?' Reels kurgusu (1080x1920, 30 fps, 10 sn). Referans: servis tabağında ürünlerin
hızla değiştiği reklam akışı, Bi Tepsi'ye uyarlandı.
 0.0-2.0  boş tabak, kanca: "Ev yapımı tatlı" (soldan kayar) + "mı arıyorsun?" (sağdan kayar)
 2.0-4.0  her vuruşta (0.5 sn) bir ürün: cheesecake, çilekli pasta, trileçe, limonlu kek; "Her gün taze" + ilerleme noktaları
 4.0-6.5  krem zeminde telefon: Instagram DM'de sipariş, mesajlar 4.6 / 5.3 / 5.9'da düşer; "Komşundan hemen sipariş ver"
 6.5-10   bulanık sahne üstünde logo, slogan, ürünler, SİPARİŞ İÇİN DM · @bitepsiden + konfeti
Kullanım: node mutfak/video/tabak_degisim/render_katmanlar.js && python3 mutfak/video/tabak_degisim/muzik.py
          mutfak/video/tabak_degisim/out/muzik.wav && python3 mutfak/video/tabak_degisim/kurgu.py
"""
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = Path(__file__).parent
OUT = D / 'out'
K = OUT / 'katman'
W, H, FPS, TOPLAM = 1080, 1920, 30, 10.0


def yukle(ad):
    im = Image.open(D / 'kaynak' / ad).convert('RGB')
    w, h = im.size
    ch = w * 16 / 9
    y0 = (h - ch) / 2
    return im.crop((0, round(y0), w, round(y0 + ch))).resize((W * 2, H * 2), Image.LANCZOS)


BOS = yukle('0_bos.jpg')
URUN = [yukle(f) for f in ('1_cheesecake.jpg', '2_cilekli_pasta.jpg', '3_trilece.jpg', '4_limonlu_kek.jpg')]
L = {p.stem: Image.open(p).convert('RGBA') for p in K.glob('*.png')}
SON_ZEMIN = Image.open(D / 'kaynak' / '0_bos.jpg').convert('RGB')
SON_ZEMIN = SON_ZEMIN.crop((0, round((SON_ZEMIN.height - SON_ZEMIN.width * 16 / 9) / 2), SON_ZEMIN.width,
                            round((SON_ZEMIN.height + SON_ZEMIN.width * 16 / 9) / 2))).resize((W, H), Image.LANCZOS)
SON_ZEMIN = Image.blend(SON_ZEMIN.filter(ImageFilter.GaussianBlur(30)), Image.new('RGB', (W, H), '#FBF8F2'), 0.55)


def kamera(im, z, ay=0.5):
    w, h = im.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) * ay
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch)).convert('RGBA')


def yumusak(p):
    p = min(max(p, 0), 1)
    return 1 - (1 - p) ** 3


def koy(taban, ad, y, x=0, olcek=1.0, alfa=1.0):
    if alfa <= 0:
        return
    k = L[ad]
    if abs(olcek - 1) > 1e-3:
        k = k.resize((max(1, round(k.width * olcek)), max(1, round(k.height * olcek))), Image.BICUBIC)
    if alfa < 1:
        k = k.copy()
        k.putalpha(k.getchannel('A').point(lambda v: int(v * alfa)))
    taban.alpha_composite(k, (round((W - k.width) / 2 + x), round(y - (k.height - L[ad].height) / 2)), )


# konfeti: marka renkleri, üstten patlayıp düşer
rng = np.random.default_rng(7)
RENK = ['#B5652F', '#6E7D3A', '#E6B27F', '#F2CF3A', '#9E1F3C', '#2F3620', '#DDE3C3']
KONF = [dict(x=rng.uniform(0, W), y=rng.uniform(-500, 200), vx=rng.uniform(-120, 120), vy=rng.uniform(250, 650),
             w=rng.uniform(12, 22), h=rng.uniform(6, 11), a=rng.uniform(0, 6.3), da=rng.uniform(-9, 9),
             fz=rng.uniform(1.5, 3.5), c=RENK[i % len(RENK)]) for i in range(150)]


def konfeti(im, tk):
    d = ImageDraw.Draw(im)
    for p in KONF:
        y = p['y'] + p['vy'] * tk + 140 * tk * tk
        if y > H + 40 or y < -40:
            continue
        x = p['x'] + p['vx'] * tk + 30 * math.sin(p['fz'] * tk + p['a'])
        a = p['a'] + p['da'] * tk
        sx = abs(math.cos(a * 1.3))  # dönerken incelme
        hw, hh = p['w'] / 2 * max(sx, 0.15), p['h'] / 2
        ca, sa = math.cos(a), math.sin(a)
        pts = [(x + ux * ca - uy * sa, y + ux * sa + uy * ca) for ux, uy in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))]
        d.polygon(pts, fill=p['c'])


def kare(t):
    if t < 2.0:                                   # kanca
        im = kamera(BOS, 1.0 + 0.02 * t)
        koy(im, 'kanca1', 300, x=-1200 * (1 - yumusak((t - 0.1) / 0.35)))
        koy(im, 'kanca2', 440, x=1200 * (1 - yumusak((t - 0.4) / 0.35)))
        return im
    if t < 4.0:                                   # ürün değişimi
        i = min(int((t - 2.0) / 0.5), 3)
        ts = t - 2.0 - i * 0.5
        im = kamera(URUN[i], 1.04 + 0.05 * max(0, 1 - ts / 0.15) + 0.02 * (t - 2.0))
        p = yumusak((t - 2.0) / 0.25)
        koy(im, 'taze', 300, olcek=0.8 + 0.2 * p, alfa=p)
        koy(im, f'n{i + 1}', 470, alfa=p)
        return im
    if t < 6.5:                                   # DM
        tk = t - 4.0
        im = Image.new('RGBA', (W, H), '#F3EDE1')
        g = np.linspace(0, 1, H)[:, None]
        zemin = (np.array([251, 248, 242]) * (1 - g) + np.array([221, 227, 195]) * g)[:, None, :].repeat(W, 1)
        im = Image.fromarray(zemin.astype(np.uint8)).convert('RGBA')
        koy(im, 'dmbaslik', 230 - 60 * (1 - yumusak(tk / 0.3)), alfa=yumusak(tk / 0.3))
        n = sum(tk >= m - 4.0 for m in (4.6, 5.3, 5.9))
        koy(im, f'tel{n}', 470 + 1500 * (1 - yumusak(tk / 0.4)))
        return im
    tk = t - 6.5                                  # kapanış
    im = SON_ZEMIN.convert('RGBA')
    p = yumusak(tk / 0.4)
    koy(im, 'son', (H - L['son'].height) / 2 - 40, olcek=0.88 + 0.12 * p, alfa=min(tk / 0.25, 1))
    konfeti(im, tk)
    return im


def main():
    hedef = OUT / 'Bi_Tepsi_Reels_Tabak_Degisim.mp4'
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                           '-r', str(FPS), '-i', '-', '-i', str(OUT / 'muzik.wav'),
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1:LRA=9',
                           '-shortest', '-movflags', '+faststart', str(hedef)], stdin=subprocess.PIPE)
    for f in range(round(TOPLAM * FPS)):
        ff.stdin.write(kare(f / FPS).convert('RGB').tobytes())
    ff.stdin.close()
    ff.wait()
    print(hedef)


if __name__ == '__main__':
    main()
