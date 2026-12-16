"""Full-bleed 1280x720 thumbnail: the night scene itself with soft glowing type on the left."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'shorts')); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter
from engine import font
import video as V
OUT = os.path.join(HERE, 'out')
fr = V.frame(20.0).convert('RGBA')
im = fr.resize((1280, 720), Image.LANCZOS)
def put(img, s, x, y, sz, col, glow):
    f = font(sz / 2)  # engine font() takes design px (x2 scale)
    g = Image.new('RGBA', img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g); gd.text((x, y), s, font=f, fill=glow, anchor='lm')
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(img); d.text((x, y), s, font=f, fill=col, anchor='lm')
base = im.copy()
for name, l1, l2, l3 in [('cover_lullaby_1280x720.png', 'Baby Lullaby', 'Music Box', '1 HOUR  ·  BABY SLEEP  ·  BRAHMS  ·  TWINKLE'),
                         ('cover_adult_sleep_1280x720.png', 'Deep Sleep', 'Music', '1 HOUR  ·  CALM NIGHT  ·  RELAX  ·  MEDITATE')]:
    im = base.copy()
    put(im, l1, 70, 230, 112, (255, 250, 240), (255, 220, 160, 200))
    put(im, l2, 70, 345, 112, (255, 222, 160), (255, 200, 120, 200))
    put(im, l3, 74, 450, 34, (210, 220, 245), (120, 140, 255, 160))
    im.convert('RGB').save(os.path.join(OUT, name))
print('cover ok')
