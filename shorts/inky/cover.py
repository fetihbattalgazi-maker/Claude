"""Inky short covers: house layout (covergen) with a rounded crop of the 3D picture as the hero image."""
import os, sys, subprocess
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))  # engine's * import brings its own HERE

SHOT_T = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
def art(fr, d, cx, cy, size):
    pic = os.path.join(HERE, 'remotion', 'out', 'picture.mp4'); tmp = os.path.join(HERE, 'out', 'cover_src.png')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(SHOT_T), '-i', pic, '-frames:v', '1', tmp], check=True)
    im = Image.open(tmp).convert('RGB'); w = P(size * 1.55); h = P(size * 1.25)
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x0 = (im.width - w) // 2; y0 = int((im.height - h) * 0.55); im = im.crop((x0, y0, x0 + w, y0 + h))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=P(48), fill=255)
    fr.paste(im, (P(cx) - w // 2, P(cy) - h // 2), m)
    d.rounded_rectangle([P(cx) - w // 2, P(cy) - h // 2, P(cx) + w // 2, P(cy) + h // 2], radius=P(48), outline=CYAN + (255,), width=P(8))
make(os.path.join(HERE, 'out'), [('AHTAPOT', YEL), ('GİDERDEN KAÇTI', WHITE)], [('octo', '1f419'), ('wave', '1f30a')],
     ('15 CM DELİK', CYAN, DARK), sub=('KEMİĞİ YOK, HER YERDEN GEÇER', WHITE), art=art)
