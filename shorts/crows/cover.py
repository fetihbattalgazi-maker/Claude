import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    cv.human(fr, d, cx, cy + sz * 0.2, sz * 0.55, masked=1)
    for k in range(8):
        a = k * 0.785 + 0.3; r = sz * 0.42
        cv.crow(fr, cx + r * math.cos(a), cy + r * 0.8 * math.sin(a), sz * 0.17, right=math.cos(a) < 0)
make(OUT, [('CROWS', WHITE), ('NEVER FORGET', YEL), ('YOUR FACE', WHITE)], [('crow', '1f426-200d-2b1b')], ('FOR YEARS', RED, WHITE), sub=('REAL EXPERIMENT', WHITE), art=art)
