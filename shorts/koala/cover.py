import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    cv.print_(d, cx - sz * 0.25, cy, sz * 0.17, 5, 1, cv.INK); cv.print_(d, cx + sz * 0.25, cy, sz * 0.17, 5, 1, cv.INK)
    txt(d, '=', cx, cy, sz * 0.15, (250, 204, 21), stroke=5, shadow=True)
    icon(fr, 'koala', cx + sz * 0.38, cy + sz * 0.28, sz * 0.2)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('THIS ANIMAL HAS', WHITE), ('YOUR', (250, 204, 21)), ('FINGERPRINTS', (250, 204, 21))],
     [('koala', '1f428')], ('CRIME SCENE MIX-UP?', (250, 204, 21), DARK), sub=('HUMAN = KOALA?!', WHITE), art=art)
