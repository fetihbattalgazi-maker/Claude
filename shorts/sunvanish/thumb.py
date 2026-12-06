import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lw import *
fr = bg(); d = ImageDraw.Draw(fr, 'RGBA')
sl = bg(); sun(sl, 1420, 560, 380, 1.0, 0.0)
import numpy as np
xs = np.arange(W)[None, :].repeat(H, 0).astype(np.float32)
m = np.clip((P(1500) - xs) / P(220), 0, 1) * 255
fr.paste(sl, (0, 0), Image.fromarray(m.astype(np.uint8)))
import random as _r; rr = _r.Random(4)
for k in range(260):
    x = rr.uniform(1300, 1880); y = 560 + rr.gauss(0, 200); s_ = rr.uniform(2, 9) * (1 - (x - 1300) / 700)
    d.ellipse([P(x - s_), P(y - s_), P(x + s_), P(y + s_)], fill=(255, rr.randint(120, 200), 40, int(230 * (1 - (x - 1300) / 650))))
for k in range(40):
    a0 = k * 9; d.arc([P(1420 - 380), P(560 - 380), P(1420 + 380), P(560 + 380)], a0 - 90, a0 - 86, fill=(255, 255, 255, 140), width=P(4)) if -90 <= a0 - 90 <= 90 else None
glow(fr, 380, 640, 250, (90, 160, 255), 0.6, 1.8); disc(fr, 'earth', 380, 640, 250)
d.ellipse([P(130), P(390), P(630), P(890)], fill=(200, 230, 255, 110))
txt(d, 'WHAT IF THE SUN', 760, 150, 112, WHITE, stroke=9, shadow=True)
txt(d, 'VANISHED?', 760, 290, 150, YEL, stroke=10, shadow=True)
pill(d, 'YOU HAVE 8 MIN 20 SEC', 760, 960, 62, RED, WHITE)
logo(fr, 'mark', 1840, 70, 90)
out = os.path.join(HERE, 'out'); os.makedirs(out, exist_ok=True)
fr.resize((1920, 1080), Image.LANCZOS).save(os.path.join(out, 'thumbnail_1920x1080.png'))
fr.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, 'thumbnail_1280x720.jpg'), quality=92)
print('thumb ok')
