import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'earth', cx + sz * 0.38, cy - sz * 0.38, sz * 0.3)
    cv.tardi(d, cx - sz * 0.05, cy - sz * 0.05, sz * 0.95, 0.0)
make(OUT, [('THIS ANIMAL', WHITE), ('SURVIVED', (244, 114, 182)), ('OPEN SPACE', WHITE)], [('rocket', '1f680')], ('10 DAYS', YEL, DARK), sub=('NO SPACESUIT', WHITE), art=art)
