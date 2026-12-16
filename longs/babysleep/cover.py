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
put(im, 'Baby Sleep', 70, 230, 112, (255, 250, 240), (255, 220, 160, 200))
put(im, 'Music', 70, 345, 112, (255, 222, 160), (255, 200, 120, 200))
put(im, '1 HOUR  ·  SOFT LULLABY', 74, 450, 40, (210, 220, 245), (120, 140, 255, 160))
im.convert('RGB').save(os.path.join(OUT, 'cover_1280x720.png'))
print('cover ok')
