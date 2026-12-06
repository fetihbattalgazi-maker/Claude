import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    cv.glow_person(d, cx, cy + sz * 0.12, sz * 0.75, 0.5)
    icon(fr, 'eye', cx + sz * 0.36, cy - sz * 0.3, sz * 0.18)
    d.line([(P(cx + sz * 0.27), P(cy - sz * 0.39)), (P(cx + sz * 0.45), P(cy - sz * 0.21))], fill=RED + (255,), width=P(12))
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('YOUR BODY', WHITE), ('GLOWS', cv.GLOW), ('IN THE DARK', WHITE)],
     [('eye', '1f441')], ('CAUGHT ON CAMERA', YEL, DARK), sub=("YOU JUST CAN'T SEE IT", WHITE), art=art)
