import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'otterL', cx - sz * 0.27, cy + sz * 0.1, sz * 0.5); icon(fr, 'otterR', cx + sz * 0.27, cy + sz * 0.1, sz * 0.5)
    icon(fr, 'heart', cx, cy - sz * 0.25, sz * 0.22)
make(OUT, [('SEA OTTERS', WHITE), ('HOLD HANDS', (244, 114, 182)), ('WHILE SLEEPING', WHITE)], [('otter', '1f9a6')], ('SO CUTE', YEL, DARK), sub=('FOR A GOOD REASON', WHITE), art=art)
