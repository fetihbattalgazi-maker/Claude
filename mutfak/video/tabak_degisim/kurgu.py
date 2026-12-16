"""'Ev yapımı pasta mı arıyorsun?' Reels kurgusu (1080x1920, 30 fps, 16 sn). Referans: servis tabağında ürünlerin
değiştiği reklam akışı, Bi Tepsi'ye uyarlandı. Sahneler müziğin vuruşlarına oturur, aralarda 0.3 sn yumuşak geçiş.
 0.0-2.4   boş tabak, kanca kartı: "Ev yapımı pasta mı arıyorsun?" (Marcellus, krem kart)
 2.4-7.2   her ürün 1.2 sn: her üründe kendi adı ve alt yazısı + ilerleme noktaları
 7.2-12.0  krem zeminde telefon: "Bi Tepsi siparişin bir mesaj uzağında", DM'de mesajlar 7.8 / 9.0 / 10.2'de düşer
 12.0-16.0 bulanık sahne üstünde logo, slogan, ürünler, SİPARİŞ İÇİN DM · @bitepsiden; konfeti yazının arkasında
Kullanım: node render_katmanlar.js && python3 muzik.py out/muzik.wav && python3 kurgu.py
"""
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = Path(__file__).parent
OUT = D / 'out'
K = OUT / 'katman'
W, H, FPS, TOPLAM = 1080, 1920, 30, 16.0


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


# zaman çizelgesi müziğe oturtuldu (100 BPM, vuruş 0.6 sn)
KANCA, URUN_B, DM_B, SON_B = 0.0, 2.4, 7.2, 12.0
URUN_SURE = 1.2
MESAJ = (7.8, 9.0, 10.2)
GECIS = 0.3


def sahne(no, t):
    if no == 0:                                   # kanca
        im = kamera(BOS, 1.0 + 0.012 * t)
        p = yumusak((t - 0.15) / 0.6)
        koy(im, 'kanca', 260 + 50 * (1 - p), olcek=0.94 + 0.06 * p, alfa=p)
        return im
    if 1 <= no <= 4:                              # ürünler
        i = no - 1
        ts = t - (URUN_B + i * URUN_SURE)
        im = kamera(URUN[i], 1.03 + 0.03 * max(0, 1 - ts / 0.4) ** 2 + 0.012 * ts)
        p = yumusak(ts / 0.45)                    # her üründe kendi yazısı
        koy(im, f'u{i + 1}', 270 + 40 * (1 - p), olcek=0.95 + 0.05 * p, alfa=p)
        koy(im, f'n{i + 1}', 560, alfa=yumusak((t - URUN_B) / 0.4))
        return im
    if no == 5:                                   # DM
        tk = t - DM_B
        g = np.linspace(0, 1, H)[:, None]
        zemin = (np.array([251, 248, 242]) * (1 - g) + np.array([221, 227, 195]) * g)[:, None, :].repeat(W, 1)
        im = Image.fromarray(zemin.astype(np.uint8)).convert('RGBA')
        koy(im, 'dmbaslik', 230 - 60 * (1 - yumusak(tk / 0.5)), alfa=yumusak(tk / 0.5))
        n = sum(t >= m for m in MESAJ)
        koy(im, f'tel{n}', 470 + 1500 * (1 - yumusak(tk / 0.6)))
        return im
    tk = t - SON_B                                # kapanış: konfeti yazının arkasında kalır
    im = SON_ZEMIN.convert('RGBA')
    konfeti(im, tk)
    p = yumusak(tk / 0.6)
    koy(im, 'son', (H - L['son'].height) / 2 - 20, olcek=0.9 + 0.1 * p, alfa=min(tk / 0.4, 1))
    return im


BASLA = [KANCA] + [URUN_B + i * URUN_SURE for i in range(4)] + [DM_B, SON_B]


def kare(t):
    no = max(i for i, b in enumerate(BASLA) if t >= b)
    im = sahne(no, t)
    if no > 0 and t - BASLA[no] < GECIS:          # önceki sahneden yumuşak geçiş
        a = yumusak((t - BASLA[no]) / GECIS)
        im = Image.blend(sahne(no - 1, t), im, a)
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
