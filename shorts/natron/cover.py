import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    icon(fr, 'stone', cx - sz * 0.25, cy, sz * 0.5)
    icon(fr, 'flamingo', cx + sz * 0.25, cy, sz * 0.5)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('THE LAKE THAT', WHITE), ('TURNS ANIMALS', (240, 236, 225)), ('TO STONE', (200, 50, 40))],
     [('flamingo', '1f9a9')], ('BUT ONE BIRD NESTS HERE', (251, 113, 133), DARK), sub=('LAKE NATRON, TANZANIA', (240, 236, 225)), art=art)
