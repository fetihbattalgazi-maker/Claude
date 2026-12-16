import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'flower', cx - sz * 0.38, cy - sz * 0.05, sz * 0.36)
    cv.hbird(fr, cx + sz * 0.15, cy - sz * 0.12, sz * 0.5)
    icon(fr, 'heart', cx + sz * 0.05, cy + sz * 0.33, sz * 0.3)
make(OUT, [('ITS HEART', WHITE), ('BEATS 1,200', (244, 114, 182)), ('TIMES A MINUTE', WHITE)], [('heart', '2764')], ('YOURS: 70', CYAN, DARK), sub=('HUMMINGBIRD', WHITE), art=art)
