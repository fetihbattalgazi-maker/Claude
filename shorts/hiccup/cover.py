import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    cv.torso(d, cx - sz * 0.22, cy + sz * 0.3, sz * 0.42, 0)
    cv.tadpole(d, cx + sz * 0.27, cy + sz * 0.2, sz * 0.32, 0.3)
    txt(d, 'HIC!', cx + sz * 0.25, cy - sz * 0.05, sz * 0.18, (250, 204, 21), stroke=5, shadow=True)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('YOUR HICCUPS', WHITE), ('ARE 370 MILLION', (52, 211, 153)), ('YEARS OLD?', (52, 211, 153))],
     [('frog', '1f438')], ('BLAME THE TADPOLES', (250, 204, 21), DARK), sub=('AN ANCIENT REFLEX', WHITE), art=art)
