import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    cv.pyramid(d, cx - sz * 0.33, cy + sz * 0.3, sz * 0.55, sz * 0.4)
    load_icon('crown', '1f451'); load_icon('rocket', '1f680')
    icon(fr, 'crown', cx + sz * 0.02, cy + sz * 0.1, sz * 0.32); icon(fr, 'rocket', cx + sz * 0.36, cy + sz * 0.05, sz * 0.32)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('CLEOPATRA WAS', (250, 204, 21)), ('CLOSER TO', WHITE), ('THE MOON LANDING', (147, 197, 253))],
     [('crown', '1f451')], ('2,500 vs 2,000 YEARS', (234, 196, 120), DARK), sub=('THAN TO THE PYRAMIDS', (234, 196, 120)), art=art)
