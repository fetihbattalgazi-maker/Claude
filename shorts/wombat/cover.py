import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    cv.wombat(d, cx - sz * 0.15, cy + sz * 0.05, sz * 0.62, 0)
    for k, (dx, dy) in enumerate([(0.3, 0.22), (0.42, 0.22), (0.36, 0.1)]): cv.cube(d, cx + sz * dx, cy + sz * dy, sz * 0.1)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('THIS ANIMAL', WHITE), ('POOPS', (180, 140, 90)), ('CUBES', (180, 140, 90))],
     [('trophy', '1f3c6')], ('SCIENCE EXPLAINS HOW', (250, 204, 21), DARK), sub=('80–100 CUBES A NIGHT', WHITE), art=art)
