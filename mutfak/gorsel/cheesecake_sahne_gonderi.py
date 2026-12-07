"""Göz kırpma Reels'inin ilk sahnesinden (dolu tabak) 1080x1350 gönderi görseli: yazısız ve köşede küçük beyaz logolu.
Kullanım: python3 mutfak/gorsel/cheesecake_sahne_gonderi.py   (logolu sürüm için önce render_katmanlar.js: out/katman/logo.png)
"""
from pathlib import Path
from PIL import Image

D = Path(__file__).parent
KAYNAK = D.parent / 'video' / 'goz_kirpma' / 'kaynak' / 's1_dolu.png'
im = Image.open(KAYNAK).convert('RGB')
w, h = im.size
ch = round(w * 5 / 4)
y0 = h - ch - round(h * 0.03)          # tabak ve ışık çizgileri tam, üstte ahşap ve yeşil duvar
g = im.crop((0, y0, w, y0 + ch)).resize((1080, 1350), Image.LANCZOS)
(D / 'cikti').mkdir(exist_ok=True)
g.save(D / 'cikti' / 'Bi_Tepsi_Cheesecake_Tabak.jpg', quality=95, subsampling=0)
logo = D.parent / 'video' / 'goz_kirpma' / 'out' / 'katman' / 'logo.png'
if logo.exists():
    l = Image.open(logo).convert('RGBA')
    l = l.resize((300, round(l.height * 300 / l.width)), Image.LANCZOS)
    g = g.convert('RGBA'); g.alpha_composite(l, ((1080 - l.width) // 2, 60))
    g.convert('RGB').save(D / 'cikti' / 'Bi_Tepsi_Cheesecake_Tabak_Logolu.jpg', quality=95, subsampling=0)
    alt = logo.parent / 'alt.png'
    if alt.exists():
        # altta "SİPARİŞ İÇİN DM" + @bitepsiden (pek yakında afişindeki gibi); okunurluk için hafif alt gölge
        import numpy as np
        a = np.asarray(g).astype(np.float32)
        y = np.linspace(0, 1, 1350)[:, None, None]
        a[..., :3] *= 1 - 0.45 * np.clip((y - 0.72) / 0.28, 0, 1) ** 1.5
        g2 = Image.fromarray(a.astype(np.uint8), 'RGBA')
        k = Image.open(alt).convert('RGBA')
        g2.alpha_composite(k, ((1080 - k.width) // 2, 1350 - k.height - 40))
        g2.convert('RGB').save(D / 'cikti' / 'Bi_Tepsi_Cheesecake_Tabak_DM.jpg', quality=95, subsampling=0)
print('tamam')

# Story sürümü (1080x1920): aynı sahne tam dikey; logo ve hemen altında DM kutusu üstteki koyu boşlukta (ürünün üstüne binmez).
s = im.resize((1080, round(h * 1080 / w)), Image.LANCZOS)
s = s.crop((0, (s.height - 1920) // 2, 1080, (s.height - 1920) // 2 + 1920)).convert('RGBA')
if logo.exists():
    l = Image.open(logo).convert('RGBA')
    l = l.resize((380, round(l.height * 380 / l.width)), Image.LANCZOS)
    s.alpha_composite(l, ((1080 - l.width) // 2, 270))
    k = Image.open(logo.parent / 'alt.png').convert('RGBA')
    s.alpha_composite(k, ((1080 - k.width) // 2, 270 + l.height + 6))
    s.convert('RGB').save(D / 'cikti' / 'Bi_Tepsi_Cheesecake_Tabak_Story.jpg', quality=95, subsampling=0)
    print('story tamam')
