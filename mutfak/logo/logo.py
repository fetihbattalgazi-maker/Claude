"""Bi Tepsi logo üreteci (v2: oval bakır tepsi içinde el yazısı).

Logo: kulplu oval tepsi; dış kenar bakır, iç kenar zeytin, en içte noktalı dövme çizgisi.
İçinde Great Vibes ile "bi tepsi", altında Raleway ile "EV MUTFAĞI". İkisi de mürekkep sınırlarına göre ortalanır.
Yazılar HarfBuzz ile dizilip fontTools ile vektöre (path) çevrilir; SVG'ler font gerektirmez.

Kullanım: python3 mutfak/logo/logo.py   ->  mutfak/logo/svg/*.svg ve mutfak/sablon/logo_svg.js
PNG için ardından: node mutfak/logo/render.js
Fontlar (SIL Open Font License): Great Vibes (logo yazısı), Raleway (etiket), fonts/ klasöründe.
"""
import json
import math
import os

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'svg')

C = dict(bakir='#B5652F', bakir_acik='#D07A3E', zeytin='#6E7D3A', acik='#9AAB63', cicek='#DDE3C3',
         koyu='#3D4526', krem='#F7F3EA', beyaz='#FFFFFF')

# Renk temaları: dış kenar + kulplar, iç kenar, noktalı çizgi, yazı, alt satır
TEMA = {
    'acik':  dict(dis=C['bakir'], ic=C['zeytin'], nokta=C['zeytin'], yazi=C['koyu'], alt=C['bakir']),
    'koyu':  dict(dis=C['bakir_acik'], ic=C['acik'], nokta=C['acik'], yazi=C['krem'], alt=C['acik']),
    'zeytin': dict(dis=C['koyu'], ic=C['koyu'], nokta=C['koyu'], yazi=C['koyu'], alt=C['koyu']),  # açık zeytin zemin için
    'beyaz': dict(dis=C['beyaz'], ic=C['beyaz'], nokta=C['beyaz'], yazi=C['beyaz'], alt=C['beyaz']),
}

_FONT_FILES = dict(yazi='greatvibes.woff', etiket='rw800.woff')
FONTS = {k: TTFont(os.path.join(HERE, 'fonts', f)) for k, f in _FONT_FILES.items()}
_HB = {}


def _hbfont(key):
    if key not in _HB:
        tt = FONTS[key]
        # woff -> ham sfnt baytları (HarfBuzz woff okumaz)
        import io
        buf = io.BytesIO()
        tt.flavor = None
        tt.save(buf)
        _HB[key] = hb.Font(hb.Face(buf.getvalue()))
    return _HB[key]


def yazi_yolu(key, text, size, tracking=0.0):
    """Metni HarfBuzz ile dizer; path komutlarını ve mürekkep sınırlarını (xmin, xmax) döndürür (taban y=0)."""
    font = FONTS[key]
    upem = font['head'].unitsPerEm
    s = size / upem
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(_hbfont(key), buf, {'kern': True, 'liga': True})
    order = font.getGlyphOrder()
    gs = font.getGlyphSet()
    x = 0.0
    cmds = []
    bp = BoundsPen(gs)
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        pen = SVGPathPen(gs)
        gx, gy = x + pos.x_offset, pos.y_offset
        gs[name].draw(TransformPen(pen, (s, 0, 0, -s, gx * s, -gy * s)))
        gs[name].draw(TransformPen(bp, (s, 0, 0, -s, gx * s, -gy * s)))
        cmds.append(pen.getCommands())
        x += pos.x_advance + tracking * upem
    xmin, _, xmax, _ = bp.bounds
    return ' '.join(c for c in cmds if c), (xmin, xmax)


def metin(key, text, size, cx, y, fill, tracking=0.0):
    d, (xmin, xmax) = yazi_yolu(key, text, size, tracking)
    return f'<path fill="{fill}" transform="translate({cx - (xmin + xmax) / 2:.2f} {y:.2f})" d="{d}"/>'


def oval(tema, cx=300.0, cy=165.0):
    """600x330 alanda oval tepsi logosu (kulplar dahil)."""
    t = TEMA[tema]
    parca = [
        f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="130" fill="none" stroke="{t["dis"]}" stroke-width="10"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="236" ry="118" fill="none" stroke="{t["ic"]}" stroke-width="4"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="222" ry="106" fill="none" stroke="{t["nokta"]}" stroke-width="1.6" '
        f'stroke-dasharray="1.6 7" stroke-linecap="round"/>',
        f'<path d="M{cx-258} {cy-25} q-34 25 0 50 M{cx+258} {cy-25} q34 25 0 50" fill="none" '
        f'stroke="{t["dis"]}" stroke-width="12" stroke-linecap="round"/>',
        metin('yazi', 'bi tepsi', 124, cx, cy + 8, t['yazi']),
        metin('etiket', 'EV MUTFAĞI', 17, cx, cy + 76, t['alt'], tracking=0.42),
    ]
    return ''.join(parca)


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'{rect}{body}</svg>')


def logo(tema):
    return svg(600, 330, oval(tema))


def profil():
    """Instagram profil fotoğrafı 1080x1080. Instagram daireye kırptığı için tepsi merkezde, daireye sığıyor."""
    k = 1.68
    body = f'<g transform="translate(540 540) scale({k}) translate(-300 -165)">{oval("acik")}</g>'
    return svg(1080, 1080, body, bg=C['krem'])


def profil_koyu():
    k = 1.68
    body = f'<g transform="translate(540 540) scale({k}) translate(-300 -165)">{oval("koyu")}</g>'
    return svg(1080, 1080, body, bg=C['koyu'])


def sticker():
    """Yuvarlak kutu sticker'ı: krem daire, bakır ve zeytin halka, ortada logo, altta kıvrılan slogan."""
    W = 1000
    cx = cy = W / 2
    body = [f'<circle cx="{cx}" cy="{cy}" r="492" fill="{C["krem"]}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="478" fill="none" stroke="{C["bakir"]}" stroke-width="16"/>',
            f'<circle cx="{cx}" cy="{cy}" r="456" fill="none" stroke="{C["zeytin"]}" stroke-width="4"/>']
    k = 1.32
    body.append(f'<g transform="translate({cx} {cy - 40}) scale({k}) translate(-300 -165)">{oval("acik")}</g>')
    # alt yay: TEPSİ BOŞ DÖNMEZ (soldan sağa okunur, harfler içe bakar)
    font = FONTS['etiket']
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upem = font['head'].unitsPerEm
    size = 40
    s = size / upem
    track = 0.3 * upem
    text = 'TEPSİ BOŞ DÖNMEZ'
    adv = [gs[cmap[ord(ch)]].width + track for ch in text]
    adv[-1] -= track
    r = 410
    span = sum(adv) * s / r
    angle = math.pi / 2 + span / 2
    for ch, a in zip(text, adv):
        g = gs[cmap[ord(ch)]]
        step = a * s / r
        mid = angle - step / 2
        pen = SVGPathPen(gs)
        g.draw(TransformPen(pen, (s, 0, 0, -s, -g.width * s / 2, 0)))
        x, y = cx + r * math.cos(mid), cy + r * math.sin(mid)
        body.append(f'<path fill="{C["zeytin"]}" transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(mid) - 90:.2f})" d="{pen.getCommands()}"/>')
        angle -= step
    for side in (-1, 1):
        a = math.pi / 2 + side * (span / 2 + 0.09)
        body.append(f'<circle cx="{cx + (r - 14) * math.cos(a):.2f}" cy="{cy + (r - 14) * math.sin(a):.2f}" r="7" fill="{C["bakir"]}"/>')
    return svg(W, W, ''.join(body))


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.endswith('.svg'):
            os.remove(os.path.join(OUT, f))
    files = {
        'bitepsi_logo_acik.svg': logo('acik'),
        'bitepsi_logo_koyu.svg': svg(600, 330, oval('koyu'), bg=None),
        'bitepsi_logo_zeytin.svg': logo('zeytin'),
        'bitepsi_logo_beyaz.svg': logo('beyaz'),
        'bitepsi_profil.svg': profil(),
        'bitepsi_profil_koyu.svg': profil_koyu(),
        'bitepsi_sticker.svg': sticker(),
    }
    for name, content in files.items():
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(content)
    # Instagram şablonları için satır içi logolar (font gerektirmez)
    js = {t: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330">{oval(t)}</svg>' for t in TEMA}
    with open(os.path.join(HERE, '..', 'sablon', 'logo_svg.js'), 'w') as f:
        f.write('// logo.py tarafından üretilir, elle düzenlemeyin.\nwindow.LOGO = ' + json.dumps(js, ensure_ascii=False) + ';\n')
    print(len(files), 'SVG ->', OUT)


if __name__ == '__main__':
    main()
