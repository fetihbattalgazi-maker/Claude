"""Shared thumbnail generator: vertical Shorts cover (1080x1920) + 16:9 cover (1280x720).
make(out_dir, lines=[(text, color), ...], icons=[(name, code)], badge=(text, bg, fg), sub=(text, color))"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
from engine import P, txt, pill, icon

def make(out_dir, lines, icons, badge, sub=None, art=None):
    """art: optional fn(fr, d, cx, cy, size) that draws the hero image instead of the icon(s)."""
    for name, code in icons: E.load_icon(name, code)
    names = [n for n, _ in icons]
    # vertical
    fr = E.bg(); d = ImageDraw.Draw(fr, 'RGBA'); E.watermark(d, fr)
    y = 290
    for text, col in lines:
        sz = min(130, int(980 / max(1, E.text_w(d, text, 100)) * 100))
        txt(d, text, 540, y, sz, col, stroke=8, shadow=True); y += sz * 1.12
    if art: art(fr, d, 540, 900, 520)
    elif len(names) == 1: icon(fr, names[0], 540, 900, 520)
    else: icon(fr, names[0], 330, 900, 400); icon(fr, names[1], 760, 900, 400)
    if sub: txt(d, sub[0], 540, 1300, min(76, int(960 / max(1, E.text_w(d, sub[0], 76)) * 76)), sub[1], stroke=6, shadow=True)
    pill(d, badge[0], 540, 1480, min(60, int(900 / max(1, E.text_w(d, badge[0], 60)) * 60)), badge[1], badge[2])
    fr.resize((1080, 1920), Image.LANCZOS).save(os.path.join(out_dir, 'cover_shorts_1080x1920.png'))
    # horizontal
    W, H = 1280, 720
    big = E.bg().resize((W * E.S, int(W * E.S * 1920 / 1080)), Image.LANCZOS).crop((0, 600 * E.S, W * E.S, 600 * E.S + H * E.S))
    d = ImageDraw.Draw(big, 'RGBA')
    y = 140
    for text, col in lines:
        sz = min(96, int(640 / max(1, E.text_w(d, text, 100)) * 100))
        txt(d, text, 360, y, sz, col, stroke=6, shadow=True); y += sz * 1.15
    bsz = min(50, int(560 / max(1, E.text_w(d, badge[0], 50)) * 50))
    pill(d, badge[0], 360, min(y + 40, 600), bsz, badge[1], badge[2])
    if art: art(big, d, 1000, 360, 440)
    else: icon(big, names[0], 1000, 360, 440)
    big.resize((W, H), Image.LANCZOS).save(os.path.join(out_dir, 'cover_1280x720.png'))
    print('covers ok', out_dir)
