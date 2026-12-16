"""Cover art from a real footage frame: rounded photo with a thin white border."""
import glob, os
from PIL import Image, ImageDraw
from engine import P, S
def art_from(path):
    src = Image.open(path).convert('RGB')
    def art(fr, d, cx, cy, size):
        w = size * 1.6 if fr.width == 1080 * S else min(size * 1.25, 2 * (1280 - cx) - 40)
        h = w * src.height / src.width
        if fr.width == 1080 * S: cy += 20
        im = src.resize((P(w), P(h)), Image.LANCZOS)
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=P(30), fill=255)
        d.rounded_rectangle([P(cx - w / 2 - 6), P(cy - h / 2 - 6), P(cx + w / 2 + 6), P(cy + h / 2 + 6)], radius=P(34), fill=(255, 255, 255, 70))
        fr.paste(im, (P(cx - w / 2), P(cy - h / 2)), m)
    return art
def frame_of(here, clip, idx=0, k=0):
    ds = sorted(d for d in glob.glob(os.path.join(here, 'frames', f'{clip}_{k}_*')) if not d.endswith('_bg'))
    fs = sorted(glob.glob(os.path.join(ds[0], '*.jpg'))); return fs[min(idx, len(fs) - 1)]
