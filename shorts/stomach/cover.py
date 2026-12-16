import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    cv.stomach(fr, cx, cy + sz * 0.05, sz / 760, 1.0, acid=0.6, mucus=1.0, cells=1.0, cell_t=1.0)
make(OUT, [('WHY YOUR', WHITE), ('STOMACH DOESN\'T', (190, 235, 60)), ('DIGEST ITSELF', WHITE)], [('tube', '1f9ea')], ('pH 1.5', (190, 235, 60), DARK), sub=('ACID THAT DISSOLVES METAL', WHITE), art=art)
