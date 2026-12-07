import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    cv.dial(d, cx, cy, sz * 0.5, 19, RED, '19H')
make(OUT, [('A DAY WAS', WHITE), ('ONLY 19 HOURS', YEL), ('LONG', WHITE)], [('clock', '1f570')], ('BLAME THE MOON', CYAN, DARK), sub=('1 BILLION YEARS AGO', WHITE), art=art)
