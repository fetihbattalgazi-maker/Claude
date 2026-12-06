import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    k = sz / 600
    hy = cy + sz * 0.05; cv.hand(d, cx, hy, glow={'ring': RED}, sc=1.3 * k)
    x, y = cv.fpos('ring', cx, hy, 1.3 * k); icon(fr, 'no', x, y - sz * 0.1, sz * 0.18)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [("YOUR HAND CAN'T", WHITE), ('DO THIS', YEL)],
     [('no', '274c')], ('TRY IT NOW', YEL, DARK), sub=('RING FINGER TRICK', WHITE), art=art)
