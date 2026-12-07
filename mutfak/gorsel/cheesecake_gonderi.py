"""Mini cheesecake gönderisi: kullanıcının kendi fotoğrafları (IMG_3991 üstten, IMG_3990 açılı), örnek gönderi gibi
yazısız, sıcak ve doğal ışıklı, 1080x1350 (4:5). Ürüne dokunulmaz; sadece beyaz dengesi, pozlama, kontrast, renk ve kadraj.
Kullanım: python3 mutfak/gorsel/cheesecake_gonderi.py <IMG_3991.jpg> <IMG_3990.jpg>
Çıktı: mutfak/gorsel/cikti/Bi_Tepsi_Cheesecake_1.jpg, _2.jpg
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageFilter

OUT = Path(__file__).parent / 'cikti'
W, H = 1080, 1350


def kadraj(im, merkez_y=0.5, merkez_x=0.5, zoom=1.0):
    """4:5 kırp (isteğe bağlı hafif yakınlaştırma), 1080x1350'ye ölçekle."""
    w, h = im.size
    cw = min(w, h * 4 / 5) / zoom
    ch = cw * 5 / 4
    x0 = min(max(merkez_x * w - cw / 2, 0), w - cw)
    y0 = min(max(merkez_y * h - ch / 2, 0), h - ch)
    return im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.LANCZOS)


def renk(im, beyaz=(1.0, 1.0, 1.0), pozlama=1.0, kontrast=0.12, doygunluk=1.1, sicaklik=0.0):
    a = np.asarray(im).astype(np.float32) / 255
    a = a * np.array(beyaz, np.float32)                          # beyaz dengesi
    a = a * pozlama
    a[..., 0] *= 1 + sicaklik; a[..., 2] *= 1 - sicaklik           # hafif sıcaklık
    a = np.clip(a, 0, 1)
    a = a + kontrast * (a - a * a) * (2 * a - 1) * 2               # yumuşak S eğrisi
    gri = a @ np.array([0.299, 0.587, 0.114], np.float32)
    a = gri[..., None] + (a - gri[..., None]) * doygunluk
    out = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))
    return out.filter(ImageFilter.UnsharpMask(radius=2, percent=45, threshold=2))


def beyaz_dengesi(im, oran=0.85):
    """Gri-dünya yerine parlak bölgelere (tabaklar) göre: en parlak %8 piksellerin ortalamasını nötre çek; oran<1
    ışığın sıcaklığının bir kısmını korur (örnek gönderideki gibi sıcak kalsın)."""
    a = np.asarray(im).astype(np.float32)
    l = a.mean(-1)
    m = a[l > np.percentile(l, 92)].mean(0)
    g = m.mean() / m
    return tuple(1 + (g - 1) * oran)


def hazirla(yol, ad, **k):
    im = ImageOps.exif_transpose(Image.open(yol)).convert('RGB')
    im = kadraj(im, **k.pop('kadraj', {}))
    wb = beyaz_dengesi(im, k.pop('wb_oran', 0.85))
    sonuc = renk(im, beyaz=wb, **k)
    OUT.mkdir(exist_ok=True)
    sonuc.save(OUT / ad, quality=95, subsampling=0)
    print(ad, 'beyaz dengesi', np.round(wb, 3))


if __name__ == '__main__':
    ust, acili = sys.argv[1], sys.argv[2]
    hazirla(ust, 'Bi_Tepsi_Cheesecake_1.jpg', kadraj={'merkez_y': 0.5}, wb_oran=0.45, pozlama=1.12, kontrast=0.10,
            doygunluk=1.12, sicaklik=0.035)
    hazirla(acili, 'Bi_Tepsi_Cheesecake_2.jpg', kadraj={'merkez_y': 0.6, 'merkez_x': 0.55, 'zoom': 1.08}, wb_oran=0.5,
            pozlama=1.10, kontrast=0.10, doygunluk=1.10, sicaklik=0.035)
