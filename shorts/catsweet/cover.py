import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'cat', cx - sz * 0.2, cy, sz * 0.6)
    icon(fr, 'cake', cx + sz * 0.33, cy - sz * 0.05, sz * 0.36); icon(fr, 'no', cx + sz * 0.33, cy - sz * 0.05, sz * 0.4, alpha=0.9)
make(OUT, [('YOUR CAT', WHITE), ("CAN'T TASTE", (244, 114, 182)), ('SWEET', WHITE)], [('cat', '1f431')], ('BROKEN GENE', RED, WHITE), sub=('SUGAR = NOTHING', WHITE), art=art)
