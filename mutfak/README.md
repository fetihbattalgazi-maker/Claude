# Ev Mutfağı · Malatya (Instagram satış işi)

Evde üretilen pasta, kek, kurabiye ve ev yemeklerinin Instagram (DM + WhatsApp Business) üzerinden Malatya
merkezde (Yeşilyurt, Battalgazi) satışı. Sıfırdan başlangıç: Kasım 2026. Marka ismi henüz seçilmedi;
marka adı **Bi Tepsi** (slogan: "Tepsi boş dönmez", kullanıcı adı önerisi @bitepsi.malatya).

## Klasör
- `sablon/sablonlar.html`: Instagram şablonları (gönderi 1080×1350, story 1080×1920, öne çıkan kapakları).
- `sablon/render.js`: PNG çıktısı. `node mutfak/sablon/render.js "Seçilen İsim"` → `sablon/out/`.
- `sablon/isimler.html` + `render_isimler.js`: isim adayları karşılaştırma görseli.

## Renk paleti (v3, açık zeytin)
| Ad | Hex | Kullanım |
|---|---|---|
| Açık zeytin | `#9AAB63` | Ana renk, logo zemini |
| Koyu zeytin | `#3D4526` | Yazılar, koyu zeminler |
| Zeytin | `#6E7D3A` | "Yöresel" etiketi, ikincil vurgu |
| Zeytin çiçeği | `#DDE3C3` | Fotoğraf zemini, yumuşak vurgu |
| Krem | `#F7F3EA` | Açık zemin |
| Bakır | `#B5652F` | Fiyat rozeti, alt başlık |

Yazı tipleri (Google Fonts): Great Vibes (yalnızca logo), Marcellus (başlıklar), Raleway (metin, fiyatlar, notlar). Marcellus'ta ₺ yok ve sıfırı O harfine benzediği için fiyatlar Raleway ile yazılır.
Logo damgası: üstten görünen tepsi (dış halka, dövme bakır çizgisi, üç içli köfte).

## İsim: Bi Tepsi
Slogan: **Tepsi boş dönmez.** Görsel karşılaştırma: `sablon/out/00_isim_adaylari.png`.
Bi Tepsi (seçildi) · Bakır Tepsi · Dolu Tepsi · Tepsi Dolusu · Komşu Tepsisi · Sini · Kayısılı Tepsi · Annemin Tepsisi ·
Tepsiden. Seçilen: **Bi Tepsi**. Instagram kullanıcı adı ve
TÜRKPATENT kaydı ayrıca kontrol edilmeli.

## Logo (v2, seçilen: oval tepsi + el yazısı)
`logo/logo.py` → `logo/svg/` (vektör; yazılar HarfBuzz ile dizilip path'e çevrilir) ve `sablon/logo_svg.js`
(şablonlara gömülen logo). `node logo/render.js` → `logo/png/` (şeffaf).
- Kulplu oval bakır tepsi: dış kenar bakır, iç kenar zeytin, en içte noktalı dövme çizgisi.
- İçinde Great Vibes ile "bi tepsi", altında Raleway ile "EV MUTFAĞI"; ikisi de tepsinin tam ortasında.
- Sürümler: `logo_acik` (krem zemin), `logo_koyu` (koyu zeytin zemin), `logo_zeytin` (açık zeytin zemin, story),
  `logo_beyaz` (fotoğraf üstü filigran), `profil` (Instagram 1080×1080, açık ve koyu), `sticker` (yuvarlak kutu
  sticker'ı, "Tepsi boş dönmez").
- Fontlar `logo/fonts/` (Great Vibes, Raleway, Marcellus; SIL Open Font License).
- Denenen diğer konseptler `logo/konsept/` klasöründe.

## Fiyat menüsü (başlangıç önerisi, Kasım 2026)
Malatya pastanelerinde yaş pasta online 1.100–2.565 ₺ aralığında. Ev ürünü bu aralığın alt-orta bandından
başlıyor. Her ürünü satışa koymadan önce maliyetle doğrula:
**Fiyat ≈ (malzeme + ambalaj) × 2,5–3**, enerji ve emek bu katsayının içinde.

Pasta & tatlı: Yaş pasta 6–8 kişilik 1.150 ₺ · 10–12 kişilik 1.550 ₺ · tasarım pasta 1.900 ₺+ ·
kaymaklı kayısı tatlısı (12'li) 480 ₺ · San Sebastian (8 dilim) 950 ₺ · ıslak kek (tepsi) 420 ₺ ·
kayısılı/havuçlu kek 380 ₺ · Malatya kurabiyesi (kg) 650 ₺.

Ev yemekleri: Çiğ mantı (kg) 650 ₺ · yoğurtlu mantı (porsiyon) 240 ₺ · Malatya içli köftesi (20'li, çiğ) 900 ₺ ·
yaprak sarma (kg) 780 ₺ · analı kızlı (4 kişilik) 520 ₺ · su böreği (tepsi) 1.250 ₺ ·
tuzlu kurabiye/poğaça (kg) 520 ₺.

## Yasal ve hijyen (başlamadan önce)
Kaynaklar 2026 rakamlarında birbirini tutmuyor; vergi dairesi ve il tarım müdürlüğünden teyit edilmeli.
1. **MEB onaylı hijyen eğitimi belgesi** (Halk Eğitim Merkezi kursu).
2. **Esnaf muaflığı belgesi** (vergi dairesi / Dijital Vergi Dairesi): evde, kendi üretimin, iş yeri ve sanayi
   tipi makine yok, satış internetten. Yıllık hasılat sınırı kaynaklarda ~1,9 milyon ₺ olarak geçiyor; teyit et.
3. **Malatya İl Tarım ve Orman Müdürlüğü**: ev üretimi gıda için işletme kaydı gerekip gerekmediğini sor.
4. Etiket: ürün adı, üretim tarihi, son tüketim, alerjen (gluten, süt, yumurta, fındık/fıstık).

## İlk 2 hafta planı
- Gün 1–2: İsmi seç, Instagram işletme hesabı + WhatsApp Business aç, bio ve öne çıkanlar.
- Gün 3–5: 9 gönderilik ızgara: açılış duyurusu, 2 menü, 3 ürün tanıtımı, 1 "mutfaktan" video, 1 kayısı tatlısı
  Reels, 1 "nasıl sipariş verilir".
- Gün 6–7: Çevreye (komşu, iş yeri, okul velileri) tadım tepsisi; yorumları story'de paylaş.
- 2. hafta: Haftada 3 Reels + her gün story ("bugün fırında"), haftalık sipariş kontenjanı.

Bio önerisi: `🧁 Ev yapımı pasta · kek · ev yemekleri | 📍 Malatya (Yeşilyurt–Battalgazi) | Sipariş: DM / WhatsApp,
1 gün önceden`

Etiketler: #malatya #malatyapasta #malatyaevyemekleri #yeşilyurt #battalgazi #evyapımı #butikpasta #mantı
