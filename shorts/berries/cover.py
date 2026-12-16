import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'banana', cx - sz * 0.27, cy - sz * 0.05, sz * 0.5); icon(fr, 'ok', cx - sz * 0.27, cy + sz * 0.33, sz * 0.18)
    icon(fr, 'straw', cx + sz * 0.27, cy - sz * 0.05, sz * 0.46); icon(fr, 'no', cx + sz * 0.27, cy + sz * 0.33, sz * 0.18)
make(OUT, [('BANANAS ARE', (250, 220, 80)), ('BERRIES.', WHITE), ('STRAWBERRIES?', (239, 68, 68))], [('banana', '1f34c')], ('NOPE', RED, WHITE), sub=('BOTANY IS WEIRD', WHITE), art=art)
