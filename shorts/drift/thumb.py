"""YouTube thumbnail for DRIFT: real Webb image, thin elegant type (no emoji, no cartoon)."""
import os, sys
sys.argv = ['x', 'info']
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import video as V
from PIL import Image, ImageDraw
im = V.shot_frame(2, 0.55)
blk = Image.new('RGB', im.size, (0, 0, 0)); im = Image.composite(blk, im, V.vignette())
g = Image.new('L', (V.W, 1)); g.putdata([int(200 * max(0, 1 - x / (V.W * 0.62)) ** 1.2) for x in range(V.W)]); g = g.resize(im.size)
im = Image.composite(blk, im, g); d = ImageDraw.Draw(im, 'RGBA')
V.spaced(d, (260, 1000), 'DRIFT', V.font(V.F_THIN, 420), (255, 255, 255, 255), 70)
V.spaced(d, (270, 1180), 'REAL IMAGES OF DEEP SPACE', V.font(V.F_LIGHT, 92), (255, 255, 255, 240), 14)
d.line([(270, 1290), (520, 1290)], fill=(255, 255, 255, 200), width=5)
V.spaced(d, (270, 1420), '4 MINUTES  ·  NO TALKING  ·  AMBIENT', V.font(V.F_THIN, 78), (230, 235, 245, 235), 10)
lg = Image.open(os.path.join(os.path.dirname(HERE), 'assets', 'logo.png')).convert('RGBA'); s = 420 / lg.width
lg = lg.resize((420, int(lg.height * s)), Image.LANCZOS); im.paste(lg, (270, 1640), lg)
im.resize((1920, 1080), Image.LANCZOS).save(os.path.join(HERE, 'out', 'thumbnail_1920x1080.png'))
im.resize((1280, 720), Image.LANCZOS).save(os.path.join(HERE, 'out', 'thumbnail_1280x720.jpg'), quality=92)
print('thumb ok')
