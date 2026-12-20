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
# calendar: day 1 = 4 videos, then 2 per day
start = datetime.date(2026, 12, 21); cal = []; k = 0; day = 0
while k < len(rows):
    n = 4 if day == 0 else 2; times = ['13:00', '16:00', '19:00', '21:00'] if day == 0 else ['13:00', '20:00']
    for j in range(n):
        if k >= len(rows): break
        i, d, base, hook = rows[k]; cal.append((day + 1, (start + datetime.timedelta(days=day)).strftime('%d.%m.%Y'), times[j], i, base, hook)); k += 1
    day += 1
TR_MON = {'01': 'Ocak', '02': 'Şubat', '12': 'Aralık'}
with open(os.path.join(ROOT, '_ig', 'TAKVIM.md'), 'w') as f:
    f.write('# Instagram Reels paylaşım takvimi\n\nYapılış sırasıyla: en eski video en önce. İlk gün 4 video, sonra günde 2 video (Türkiye saati).\n'
            'Instagram\'da "Gelişmiş ayarlar → Bu gönderiyi planla" ile hepsini önceden planlayabilirsin.\n\n'
            '| Gün | Tarih | Saat | Sıra | Video | Konu |\n|---|---|---|---|---|---|\n')
    for g, dt, tm, i, base, hook in cal:
        dd, mm, yy = dt.split('.'); f.write(f'| {g} | {int(dd)} {TR_MON.get(mm, mm)} | {tm} | {i} | {base}_reel.mp4 | {hook} |\n')
print('texts', len(rows), 'days', day)
