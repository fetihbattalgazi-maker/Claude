import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    cv.saturn(fr, cx, cy - sz * 0.05, sz * 0.36, 0.0)
    d = ImageDraw.Draw(fr, 'RGBA'); cv.water(d, cy + sz * 0.08, 0.0, int(cx - sz * 0.6), int(cx + sz * 0.6), int(cy + sz * 0.5))
make(OUT, [('SATURN', (226, 196, 140)), ('WOULD FLOAT', CYAN), ('ON WATER', WHITE)], [('drop', '1f4a7')], ('0.69 g/cm³', YEL, DARK), sub=('LIGHTER THAN WATER', WHITE), art=art)
