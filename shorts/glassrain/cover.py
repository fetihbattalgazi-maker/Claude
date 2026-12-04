import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    cv.hdb(fr, cx, cy, sz * 0.36, 0.5)
    for k in range(14):
        x = cx - sz * 0.55 + (k * 0.618 % 1) * sz * 1.1; y = cy - sz * 0.35 + (k * 0.37 % 1) * sz * 0.75
        d.line([(P(x - 60), P(y - 4)), (P(x), P(y))], fill=(186, 230, 253, 230), width=P(5))
        d.polygon([(P(x), P(y - 7)), (P(x + 14), P(y)), (P(x), P(y + 7))], fill=(255, 255, 255, 255))
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('IT RAINS', WHITE), ('GLASS', (186, 230, 253)), ('SIDEWAYS', (186, 230, 253))],
     [('earth', '1f30d')], ('8,000 KM/H WINDS', (250, 204, 21), DARK), sub=('PLANET HD 189733 b', (96, 165, 250)), art=art)
