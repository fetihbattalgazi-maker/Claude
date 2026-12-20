"""Build out/ig/<name>_instagram_text.md for every short (creation order) + shorts/_ig/TAKVIM.md posting calendar."""
import os, re, sys, glob, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from old_captions import C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
order = [l.split()[1] for l in open(sys.argv[1])]
FOLLOW_EN = 'Follow for a new science fact every day 🔔'; FOLLOW_TR = 'Her gün yeni bir bilim bilgisi için takip et 🔔'
def section(md, head):
    m = re.search(r'# ' + re.escape(head) + r'[^\n]*\n(.*?)(?=\n# |\Z)', md, re.S); return m.group(1).strip() if m else ''
def igify(txt, tr=False):
    out = []
    for l in txt.split('\n'):
        if '@LogicCoreLab' in l and ('Subscribe' in l or 'abone' in l.lower()): l = FOLLOW_TR if tr else FOLLOW_EN
        l = l.replace('#shorts', '#reels')
        out.append(l)
    return '\n'.join(out).strip()
rows = []
for i, d in enumerate(order, 1):
    D = os.path.join(ROOT, d); IGD = os.path.join(D, 'out', 'ig'); os.makedirs(IGD, exist_ok=True)
    src = max([f for f in glob.glob(os.path.join(D, 'out', '*_4k.mp4')) if not f.endswith('/video_4k.mp4')], key=os.path.getmtime)
    base = os.path.basename(src)[:-7]
    mds = glob.glob(os.path.join(D, 'out', '*youtube_text.md'))
    if d in C:
        en, tr, tags = C[d]
        EN = f'{en}\n\n{FOLLOW_EN}\n\n{tags} #reels'; TR = f'{tr}\n\n{FOLLOW_TR}\n\n{tags} #reels'
        hook = en.split('\n')[0]
    else:
        md = open(mds[0]).read()
        EN = igify(section(md, 'AÇIKLAMA (İngilizce')); TR = igify(section(md, 'AÇIKLAMANIN TÜRKÇE'), tr=True)
        hook = section(md, 'BAŞLIK').split('#')[0].strip()
    with open(os.path.join(IGD, base + '_instagram_text.md'), 'w') as f:
        f.write(f'# SIRA: {i} / {len(order)}\n\n# INSTAGRAM AÇIKLAMASI (İngilizce, yapıştır)\n\n{EN}\n\n# TÜRKÇE ÇEVİRİSİ\n\n{TR}\n')
    rows.append((i, d, base, hook))
# calendar (US Eastern time; Turkey = ET + 8 h, no DST change Dec-Jan): day 1 = 4 videos, then 2 per day
start = datetime.date(2026, 12, 21); cal = []; k = 0; day = 0
TR_MON = {1: 'Ocak', 2: 'Şubat', 12: 'Aralık'}
def fmt(dt): return f"{dt.day} {TR_MON[dt.month]} {dt:%H:%M}"
while k < len(rows):
    slots = [11, 14, 17, 20] if day == 0 else [12, 19]
    for h in slots:
        if k >= len(rows): break
        et = datetime.datetime.combine(start + datetime.timedelta(days=day), datetime.time(h)); trt = et + datetime.timedelta(hours=8)
        i, d, base, hook = rows[k]; cal.append((day + 1, fmt(et), fmt(trt), i, base, hook)); k += 1
    day += 1
with open(os.path.join(ROOT, '_ig', 'TAKVIM.md'), 'w') as f:
    f.write('# Instagram Reels paylaşım takvimi (ABD saatine göre)\n\n'
            'Yapılış sırasıyla, en eski video en önce. Saatler ABD Doğu (New York) saatine göre ayarlandı; '
            'Türkiye saati 8 saat ileride. İlk gün 4 video, sonra günde 2 video: New York 12:00 (öğle) ve 19:00 (akşam).\n'
            'Gece saatlerine denk gelenleri Instagram\'ın "Gelişmiş ayarlar → Bu gönderiyi planla" özelliğiyle önceden planla.\n\n'
            '| Gün | New York saati | Türkiye saati | Sıra | Video | Konu |\n|---|---|---|---|---|---|\n')
    for g, et, trt, i, base, hook in cal:
        f.write(f'| {g} | {et} | {trt} | {i} | {base}_reel.mp4 | {hook} |\n')
print('texts', len(rows), 'days', day)
