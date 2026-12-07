"""'Gözünü kırpma.' Reels kurgusu (1080x1920, 30 fps, ~9.3 sn).
Sahne 1 dolu tabak "Gözünü kırpma." -> göz kırpma (2 kare siyah) -> sahne 2 yarısı yenmiş "Kırptın!" -> göz kırpma
-> sahne 3 boş tabak "Tepsi bitti!!!" -> kare bulanıklaşır, beyaz logo + slogan + DM + @bitepsiden.
Sahneler müzikteki 110 BPM'lik 4 vuruşa oturur (muzik.py). Kareler Python'da çizilir, ffmpeg'e borulanır.
Kullanım: python3 mutfak/video/goz_kirpma/kurgu.py   (önce render_katmanlar.js ve muzik.py)
"""
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

D = Path(__file__).parent
OUT = D / 'out'
W, H, FPS = 1080, 1920, 30
BEAT = 60 / 110
SAHNE = 4 * BEAT
SON_T = 3 * SAHNE
TOPLAM = 9.3


def yukle(p):
    im = Image.open(p).convert('RGB')
    w, h = im.size
    cw = min(w, h * 9 / 16)
    ch = cw * 16 / 9
    x0, y0 = (w - cw) / 2, (h - ch) / 2
    return im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W * 2, H * 2), Image.LANCZOS)


SAHNELER = [yukle(D / 'kaynak' / f) for f in ('s1_dolu.png', 's2_isirik.png', 's3_bos.png')]
YAZI = [Image.open(OUT / 'katman' / f'y{i}.png').convert('RGBA') for i in (1, 2, 3)]
SON = Image.open(OUT / 'katman' / 'son.png').convert('RGBA')
YAZI_Y = 250


def kamera(im, z):
    """Ortadan yakınlaştırma (z>=1), 2x kaynaktan 1080x1920."""
    w, h = im.size
    cw, ch = w / z, h / z
    x0, y0 = (w - cw) / 2, (h - ch) * 0.55
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def bindir(taban, katman, y, olcek=1.0, alfa=1.0):
    if alfa <= 0:
        return taban
    k = katman
    if abs(olcek - 1) > 1e-3:
        k = k.resize((round(k.width * olcek), round(k.height * olcek)), Image.BICUBIC)
    if alfa < 1:
        a = k.getchannel('A').point(lambda v: int(v * alfa))
        k = k.copy(); k.putalpha(a)
    x = (W - k.width) // 2
    yy = round(y - (k.height - katman.height) / 2)
    taban.alpha_composite(k, (x, yy))
    return taban


def kare(t):
    i = min(int(t // SAHNE), 2)
    ts = t - i * SAHNE                       # sahne içi süre
    # göz kırpma: kesmeden sonraki ilk 2 kare siyah (ilk sahne hariç)
    if 0 < i and t < SON_T and ts < 2 / FPS:
        return Image.new('RGB', (W, H), 'black')
    z = 1.0 + 0.012 * t + (0.03 * max(0, 1 - ts / 0.25) if i else 0)  # sürekli itme + kesmede küçük darbe
    im = kamera(SAHNELER[i], z).convert('RGBA')
    if t < SON_T:
        p = min(ts / 0.18, 1)
        olcek = 1.18 - 0.18 * (1 - (1 - p) ** 3)
        return bindir(im, YAZI[i], YAZI_Y, olcek, min(ts / 0.1, 1)).convert('RGB')
    # kapanış
    tk = t - SON_T
    b = min(tk / 0.6, 1)
    im = im.convert('RGB').filter(ImageFilter.GaussianBlur(26 * b))
    im = Image.fromarray((np.asarray(im).astype(np.float32) * (1 - 0.35 * b)).astype(np.uint8)).convert('RGBA')
    im = bindir(im, YAZI[2], YAZI_Y, 1.0, max(0, 1 - tk / 0.3))
    a = min(max((tk - 0.25) / 0.5, 0), 1)
    im = bindir(im, SON, (H - SON.height) / 2 - 40, 1.04 - 0.04 * a, a)
    return im.convert('RGB')


def main():
    hedef = OUT / 'Bi_Tepsi_Reels_Goz_Kirpma.mp4'
    n = round(TOPLAM * FPS)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                           '-r', str(FPS), '-i', '-', '-i', str(OUT / 'muzik.wav'),
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k',
                           '-af', 'loudnorm=I=-14:TP=-1:LRA=9', '-shortest', '-movflags', '+faststart', str(hedef)],
                          stdin=subprocess.PIPE)
    for f in range(n):
        ff.stdin.write(kare(f / FPS).tobytes())
    ff.stdin.close()
    ff.wait()
    print(hedef)


if __name__ == '__main__':
    main()
