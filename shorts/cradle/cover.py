"""Mature cover for the Newton's cradle ASMR short: a real frame (three balls lifted) + thin typography."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = ['x', 'info']
import video as V, cradle as C
from PIL import ImageDraw
# pick the moment in phase 3 where the left group is lifted highest
t0 = sum(d for _, d in C.PHASES[:2]); ts = np.arange(t0 + 1.0, t0 + 4.0, 0.01)
t = ts[int(np.argmax([-C.angles(x)[0] for x in ts]))]
im = V.frame(t); d = ImageDraw.Draw(im, 'RGBA'); P = V.P
d.rectangle([0, P(1400), im.width, P(1750)], fill=(0, 0, 0, 255))
im.paste(V.BG.crop((0, P(1400), im.width, P(1750))), (0, P(1400)))
d = ImageDraw.Draw(im, 'RGBA')
V.spaced(d, 540, 1520, 'ASMR', V.font(V.F_THIN, 150), (245, 246, 250, 255), 40)
V.spaced(d, 540, 1610, 'PURE METAL CLICKS  ·  NO TALKING', V.font(V.F_LIGHT, 34), (190, 196, 210, 255), 6)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
im.resize((1080, 1920)).save(os.path.join(HERE, 'out', 'cover_1080x1920.jpg'), quality=94)
print('cover t', t)
