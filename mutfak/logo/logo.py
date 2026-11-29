"""Bi Tepsi logo üreteci.

Yazılar fontTools ile vektöre (path) çevrilir; SVG'ler font gerektirmez, matbaaya ve tabelaya doğrudan gider.
Kullanım: python3 mutfak/logo/logo.py   ->  mutfak/logo/svg/*.svg
PNG için ardından: node mutfak/logo/render.js
Fontlar (SIL Open Font License): Marcellus (başlık), Raleway (etiket), fonts/ klasöründe.
"""
import math
import os

from fontTools.pens.recordingPen import RecordingPen, DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'svg')

C = dict(yesil='#9AAB63', koyu='#3D4526', zeytin='#6E7D3A', adacayi='#DDE3C3',
         krem='#F7F3EA', bakir='#B5652F', bakir_acik='#D9895A', kek='#E6BE85')

FONTS = {k: TTFont(os.path.join(HERE, 'fonts', f)) for k, f in
         dict(baslik='marcellus.woff', italik='marcellus.woff', etiket='rw800.woff').items()}

# Marcellus'ta bu çiftler sıkı durmalı (font birimi, 2048 em).
KERN = {('T', 'e'): -70}


def _glyph(font, ch):
    return font.getBestCmap()[ord(ch)]


def text_paths(fontkey, text, size, x=0.0, y=0.0, tracking=0.0, tittle_color=None):
    """Metni (x, y) taban çizgisinden başlayarak path'lere çevirir.

    Döndürür: (svg parçaları listesi, toplam genişlik). tittle_color verilirse 'i' noktaları ayrı renk alır.
    """
    font = FONTS[fontkey]
    gs = font.getGlyphSet()
    upem = font['head'].unitsPerEm
    s = size / upem
    parts, main, accent = [], [], []
    pen_x = 0.0
    prev = None
    for ch in text:
        if prev and (prev, ch) in KERN and fontkey == 'baslik':
            pen_x += KERN[(prev, ch)]
        name = _glyph(font, ch)
        g = gs[name]
        tx = (x / s) + pen_x
        if tittle_color and ch == 'i':
            rec = DecomposingRecordingPen(gs)
            g.draw(rec)
            contours, cur = [], []
            for op in rec.value:
                cur.append(op)
                if op[0] in ('closePath', 'endPath'):
                    contours.append(cur)
                    cur = []
            for cont in contours:
                bp = BoundsPen(gs)
                sub = RecordingPen()
                sub.value = cont
                sub.replay(bp)
                target = accent if bp.bounds and bp.bounds[1] > font['OS/2'].sxHeight * 1.02 else main
                sp = SVGPathPen(gs)
                sub.replay(TransformPen(sp, (s, 0, 0, -s, tx * s, y)))
                target.append(sp.getCommands())
        else:
            sp = SVGPathPen(gs)
            g.draw(TransformPen(sp, (s, 0, 0, -s, tx * s, y)))
            main.append(sp.getCommands())
        pen_x += g.width + tracking * upem
        prev = ch
    width = (pen_x - tracking * upem) * s
    return main, accent, width


def text_svg(fontkey, text, size, x, y, fill, tracking=0.0, tittle_color=None, anchor='start'):
    main, accent, w = text_paths(fontkey, text, size, 0, 0, tracking, tittle_color)
    if anchor == 'middle':
        x -= w / 2
    out = f'<g transform="translate({x:.2f} {y:.2f})"><path fill="{fill}" d="{" ".join(main)}"/>'
    if accent:
        out += f'<path fill="{tittle_color}" d="{" ".join(accent)}"/>'
    return out + '</g>', w


MOTIF = os.environ.get('MOTIF', 'dilim')  # 'dilim' (kare trileçe), 'trilece' (yuvarlak desen) veya 'kofte'
_MID = 0


def tuy_deseni(x0, y0, x1, y1, k, rh=4.3, cw=7.4, amp=5.0):
    """Trileçe tüy deseni: yatay krema çizgileri, kürdanla sütun sütun bir aşağı bir yukarı çekilmiş."""
    rh, cw, amp = rh * k, cw * k, amp * k
    cx = (x0 + x1) / 2
    yollar = []
    y = y0 - amp
    while y < y1 + amp:
        pts = []
        n = 200
        for t in range(n + 1):
            x = x0 - cw + (x1 - x0 + 2 * cw) * t / n
            pos = (x - cx) / cw
            j = round(pos)
            u = min(1.0, abs(pos - j) * 2)
            sign = 1 if j % 2 == 0 else -1
            pts.append(f'{x:.2f} {y + sign * amp * (1 - u) ** 2.6:.2f}')
        yollar.append('M ' + ' L '.join(pts))
        y += rh
    return ' '.join(yollar)


def trilece_dilimi(cx, cy, k, color, accent):
    """Tepsi üstünde kare trileçe dilimi: karamel üst yüz + tüy deseni, altta pandispanya kalınlığı."""
    global _MID
    _MID += 1
    mid = f'dl{_MID}'
    w, h, kal, r = 36 * k, 28 * k, 9.5 * k, 2.4 * k
    x0, y0 = cx - w / 2, cy - (h + kal) / 2
    mono = accent == color
    desen = tuy_deseni(x0, y0, x0 + w, y0 + h, k)
    out = [f'<defs><clipPath id="{mid}c"><rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r:.2f}"/></clipPath>']
    if mono:
        out.append(f'<mask id="{mid}m"><rect x="{x0-2:.2f}" y="{y0-2:.2f}" width="{w+4:.2f}" height="{h+kal+4:.2f}" fill="#fff"/>'
                   f'<path d="{desen}" fill="none" stroke="#000" stroke-width="{1.0*k:.2f}" stroke-linecap="round"/>'
                   f'<rect x="{x0-2:.2f}" y="{y0+h-0.6*k:.2f}" width="{w+4:.2f}" height="{1.8*k:.2f}" fill="#000"/></mask>')
    out.append('</defs>')
    if mono:
        out.append(f'<g mask="url(#{mid}m)"><rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h+kal:.2f}" rx="{r:.2f}" fill="{color}"/></g>')
        return ''.join(out)
    # pandispanya (yan yüz), karamel üst yüz, krema deseni
    out.append(f'<rect x="{x0:.2f}" y="{y0+h-r:.2f}" width="{w:.2f}" height="{kal+r:.2f}" rx="{r:.2f}" fill="{C["kek"]}"/>')
    out.append(f'<rect x="{x0:.2f}" y="{y0+h-r:.2f}" width="{w:.2f}" height="{r+2.6*k:.2f}" fill="#FFFFFF"/>')  # krema katmanı
    out.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r:.2f}" fill="{accent}"/>')
    out.append(f'<path d="{desen}" fill="none" stroke="#FFFFFF" stroke-width="{0.85*k:.2f}" stroke-linecap="round" clip-path="url(#{mid}c)"/>')
    return ''.join(out)


def mark(cx, cy, r, color, bg=None, accent=None):
    """Amblem: üstten görünen bakır tepsi, dövme kenar ve içinde üç içli köfte. r = dış yarıçap."""
    k = r / 50.0
    accent = accent or color
    out = []
    if bg:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}"/>')
        k *= 0.78  # zemin dairesi varsa tepsi içeride dursun
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{44*k:.2f}" fill="none" stroke="{color}" stroke-width="{6*k:.2f}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{37.5*k:.2f}" fill="none" stroke="{color}" stroke-width="{1.6*k:.2f}"/>')
    # dövme bakır izleri: kenar bandında noktalar
    for i in range(28):
        a = 2 * math.pi * i / 28
        out.append(f'<circle cx="{cx + 33.2*k*math.cos(a):.2f}" cy="{cy + 33.2*k*math.sin(a):.2f}" r="{1.15*k:.2f}" fill="{color}"/>')
    if MOTIF == 'dilim':
        out.append(trilece_dilimi(cx, cy, k, color, accent))
    elif MOTIF == 'trilece':
        # trileçe deseni: karamel üstüne çekilmiş krema çizgileri, kürdanla sütun sütun ters yönde taranmış
        # (balık kılçığı / tüy deseni). Renkli sürümde çizgiler krem, tek renkli sürümde karamelden oyulur.
        global _MID
        _MID += 1
        mid = f'tr{_MID}'
        rr = 28 * k
        rh, cw, amp = 5.2 * k, 9.4 * k, 7.0 * k   # çizgi aralığı, kürdan aralığı, çekme derinliği
        barbs = []
        y0 = cy - rr - 2 * amp
        while y0 < cy + rr + amp:
            pts = []
            n = 240
            for t in range(n + 1):
                x = cx - rr - cw + (2 * rr + 2 * cw) * t / n
                pos = (x - cx) / cw            # kürdan çizgileri tam sayılarda
                j = round(pos)
                u = min(1.0, abs(pos - j) * 2)  # 0: kürdan üstü, 1: iki kürdanın ortası
                sign = 1 if j % 2 == 0 else -1  # bir aşağı, bir yukarı çekilmiş
                y = y0 + sign * amp * (1 - u) ** 2.6
                pts.append(f'{x:.2f} {y:.2f}')
            barbs.append('M ' + ' L '.join(pts))
            y0 += rh
        dpath = ' '.join(barbs)
        mono = accent == color
        line = '#000' if mono else C['krem']
        out.append(f'<defs><clipPath id="{mid}c"><circle cx="{cx}" cy="{cy}" r="{rr:.2f}"/></clipPath>')
        if mono:
            out.append(f'<mask id="{mid}m"><rect x="{cx-rr-2}" y="{cy-rr-2}" width="{2*rr+4}" height="{2*rr+4}" fill="#fff"/>'
                       f'<path d="{dpath}" fill="none" stroke="#000" stroke-width="{1.05*k:.2f}" stroke-linecap="round"/></mask>')
        out.append('</defs>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{rr:.2f}" fill="{accent}"' + (f' mask="url(#{mid}m)"' if mono else '') + '/>')
        if not mono:
            out.append(f'<path d="{dpath}" fill="none" stroke="{line}" stroke-width="{1.05*k:.2f}" stroke-linecap="round" clip-path="url(#{mid}c)"/>')
    else:
        # üç içli köfte: uçları sivri badem formu
        kofte = 'M -11.5 0 C -8 -9.6, 8 -9.6, 11.5 0 C 8 9.6, -8 9.6, -11.5 0 Z'
        for (dx, dy, rot) in ((0, -8.6, 0), (-12.6, 7.4, 0), (12.6, 7.4, 0)):
            out.append(f'<path d="{kofte}" fill="{accent}" transform="translate({cx + dx*k:.2f} {cy + dy*k:.2f}) rotate({rot}) scale({k:.3f})"/>')
    return ''.join(out)


def svg(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'{rect}{body}</svg>')


def yatay(theme):
    """Yatay logo: amblem + Bi Tepsi + alt satır."""
    t = dict(acik=(C['zeytin'], C['koyu'], C['bakir'], C['bakir'], C['bakir']),
             koyu=(C['adacayi'], C['krem'], C['adacayi'], C['bakir_acik'], C['bakir_acik']),
             beyaz=('#FFFFFF', '#FFFFFF', '#FFFFFF', '#FFFFFF', '#FFFFFF'))[theme]
    mcol, tcol, scol, tit, kofte = t
    H = 260
    body = mark(130, 130, 110, mcol, accent=kofte)
    word, ww = text_svg('baslik', 'Bi Tepsi', 150, 272, 150, tcol, tittle_color=tit)
    tag, tw = text_svg('etiket', 'EV MUTFAĞI · MALATYA', 30, 278, 212, scol, tracking=0.22)
    W = int(272 + max(ww, tw + 6) + 24)
    return svg(W, H, body + word + tag)


def dikey(theme):
    t = dict(acik=(C['zeytin'], C['koyu'], C['bakir'], C['bakir'], C['bakir'], None),
             koyu=(C['adacayi'], C['krem'], C['adacayi'], C['bakir_acik'], C['bakir_acik'], None))[theme]
    mcol, tcol, scol, tit, kofte, _ = t
    W, H = 900, 820
    body = mark(W / 2, 200, 180, mcol, accent=kofte)
    word, _ = text_svg('baslik', 'Bi Tepsi', 190, W / 2, 560, tcol, tittle_color=tit, anchor='middle')
    tag, _ = text_svg('etiket', 'EV MUTFAĞI · MALATYA', 34, W / 2, 640, scol, tracking=0.24, anchor='middle')
    slogan, _ = text_svg('italik', 'Tepsi boş dönmez.', 52, W / 2, 740, scol if theme == 'koyu' else C['koyu'], anchor='middle')
    return svg(W, H, body + word + tag + slogan)


def profil():
    """Instagram profil fotoğrafı 1080x1080. Instagram daireye kırptığı için her şey merkez dairede."""
    W = 1080
    body = mark(540, 400, 230, C['koyu'], accent=C['bakir'])
    word, _ = text_svg('baslik', 'Bi Tepsi', 170, 540, 790, C['koyu'], tittle_color=C['bakir'], anchor='middle')
    tag, _ = text_svg('etiket', 'MALATYA', 34, 540, 862, C['koyu'], tracking=0.4, anchor='middle')
    return svg(W, W, body + word + tag, bg=C['yesil'])


def amblem(theme):
    W = 512
    if theme == 'uygulama':
        return svg(W, W, mark(256, 256, 256, C['koyu'], bg=C['yesil'], accent=C['bakir']))
    col = dict(acik=C['zeytin'], koyu=C['adacayi'], beyaz='#FFFFFF')[theme]
    acc = dict(acik=C['bakir'], koyu=C['bakir_acik'], beyaz='#FFFFFF')[theme]
    return svg(W, W, mark(256, 256, 246, col, accent=acc))


def muhur():
    """Yuvarlak mühür / sticker: kenarda dönen yazı, ortada amblem."""
    W = 1000
    cx = cy = W / 2
    body = [f'<circle cx="{cx}" cy="{cy}" r="490" fill="{C["yesil"]}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="462" fill="none" stroke="{C["koyu"]}" stroke-width="4"/>',
            f'<circle cx="{cx}" cy="{cy}" r="318" fill="none" stroke="{C["koyu"]}" stroke-width="4"/>']
    # kenar yazısı: üst yay ve alt yay, ikisi de soldan sağa okunur
    font = FONTS['etiket']
    gs = font.getGlyphSet()
    upem = font['head'].unitsPerEm
    size, R = 54, 390
    s = size / upem
    track = 0.2 * upem

    def yay(text, ust):
        adv = [gs[_glyph(font, ch)].width + track for ch in text]
        adv[-1] -= track
        total = sum(adv) * s
        r = R if ust else R + size * 0.7   # alt yayda harfler üst yayla aynı bantta, içe doğru
        span = total / r
        angle = (-math.pi / 2 - span / 2) if ust else (math.pi / 2 + span / 2)
        for ch, a in zip(text, adv):
            g = gs[_glyph(font, ch)]
            step = a * s / r
            mid = angle + step / 2 if ust else angle - step / 2
            sp = SVGPathPen(gs)
            g.draw(TransformPen(sp, (s, 0, 0, -s, -g.width * s / 2, 0)))
            x, y = cx + r * math.cos(mid), cy + r * math.sin(mid)
            rot = math.degrees(mid) + 90 if ust else math.degrees(mid) - 90
            body.append(f'<path fill="{C["koyu"]}" transform="translate({x:.2f} {y:.2f}) rotate({rot:.2f})" d="{sp.getCommands()}"/>')
            angle = angle + step if ust else angle - step

    yay('Bİ TEPSİ · MALATYA', True)
    yay('TEPSİ BOŞ DÖNMEZ', False)
    for side in (-1, 1):  # iki yay arasında küçük ayraç noktaları
        body.append(f'<circle cx="{cx + side*(R+18):.2f}" cy="{cy}" r="9" fill="{C["bakir"]}"/>')
    body.append(mark(cx, cy - 62, 150, C['koyu'], accent=C['bakir']))
    word, _ = text_svg('baslik', 'Bi Tepsi', 88, cx, cy + 178, C['koyu'], tittle_color=C['bakir'], anchor='middle')
    body.append(word)
    return svg(W, W, ''.join(body))


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {
        'bitepsi_yatay_acik.svg': yatay('acik'),
        'bitepsi_yatay_koyu.svg': yatay('koyu'),
        'bitepsi_yatay_beyaz.svg': yatay('beyaz'),
        'bitepsi_dikey_acik.svg': dikey('acik'),
        'bitepsi_dikey_koyu.svg': dikey('koyu'),
        'bitepsi_profil.svg': profil(),
        'bitepsi_amblem_acik.svg': amblem('acik'),
        'bitepsi_amblem_koyu.svg': amblem('koyu'),
        'bitepsi_amblem_beyaz.svg': amblem('beyaz'),
        'bitepsi_amblem_uygulama.svg': amblem('uygulama'),
        'bitepsi_muhur.svg': muhur(),
    }
    for name, content in files.items():
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(content)
    print(len(files), 'SVG ->', OUT)


if __name__ == '__main__':
    main()
