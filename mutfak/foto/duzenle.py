"""Çörek fotoğrafı rötuşu (kredisiz): pozlama, gölge/parlak denge, hafif sıcaklık, S-kontrast, canlılık,
netlik (local contrast) ve çıkış keskinliği. Kırpma yok, çözünürlük korunur.
Kullanım: python3 duzenle.py orijinal_corek.jpg cikti.jpg"""
import sys
import numpy as np
from PIL import Image, ImageFilter

kaynak, hedef = sys.argv[1], sys.argv[2]
im = Image.open(kaynak).convert('RGB')
a = np.asarray(im).astype(np.float32) / 255.0

# sRGB -> doğrusal
lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
lin *= 2 ** 0.10                                   # pozlama +0.10 EV
lin *= np.array([1.035, 1.0, 0.955], np.float32)  # hafif sıcak beyaz dengesi (altın kızarıklık)
a = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.clip(lin, 0, None) ** (1 / 2.4) - 0.055)
a = np.clip(a, 0, 1)

# gölge kaldır, parlakları koru (tonal eğri)
y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
golge = np.clip(1 - y / 0.45, 0, 1) ** 2
a = a + golge[..., None] * 0.055 * (1 - a)
parlak = np.clip((y - 0.8) / 0.2, 0, 1)
a = a - parlak[..., None] * 0.04 * a

# S eğrisi (kontrast)
a = a + 0.20 * (a - 0.5) * (1 - np.abs(2 * a - 1)) * 1.0 * 2 * 0.5
a = np.clip(a, 0, 1)

# canlılık: düşük doygunluğu daha çok artır
mx, mn = a.max(-1), a.min(-1)
sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
g = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
guc = 0.22 * (1 - sat)[..., None]
a = np.clip(g + (a - g) * (1 + guc + 0.05), 0, 1)

img = Image.fromarray((a * 255 + 0.5).astype(np.uint8))
# netlik (geniş yarıçaplı local contrast) + ince keskinlik
img = img.filter(ImageFilter.UnsharpMask(radius=45, percent=22, threshold=0))
img = img.filter(ImageFilter.UnsharpMask(radius=1.3, percent=70, threshold=2))
img.save(hedef, quality=96, subsampling=0, optimize=True)
print(hedef, img.size)
