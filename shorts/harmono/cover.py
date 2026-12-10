"""Mature cover for the harmonograph ASMR short: the finished drawing + thin typography."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import video as V, curve as C
from PIL import Image, ImageDraw
im = V.canvas_at(C.T1)
for _ in range(1): V.draw_ink(im, 0, V.idx(C.T1))      # second pass = richer ink on the cover
V.spaced_a(im, 540, 250, 'HARMONOGRAPH', V.font(V.F_THIN, 78), (240, 234, 222), 255, 14)
V.spaced_a(im, 540, 335, 'TWO PENDULUMS  ·  ONE PEN', V.font(V.F_LIGHT, 34), (200, 190, 170), 255, 8)
V.spaced_a(im, 540, 1590, 'ASMR', V.font(V.F_THIN, 150), (245, 238, 224), 255, 40)
V.spaced_a(im, 540, 1680, 'PEN ON PAPER  ·  NO TALKING', V.font(V.F_LIGHT, 34), (200, 190, 170), 255, 6)
im.resize((1080, 1920), Image.LANCZOS).save(os.path.join(HERE, 'out', 'cover_1080x1920.jpg'), quality=94)
print('cover ok')
