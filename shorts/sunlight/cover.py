import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'sun', cx, cy - sz * 0.15, sz * 0.5)
    base = cy + sz * 0.42
    d.rectangle([P(cx - sz * 0.7), P(base), P(cx + sz * 0.7), P(base + 20)], fill=(200, 160, 100, 255))
    cv.pyramid(d, cx - sz * 0.25, base, sz * 0.62); cv.pyramid(d, cx + sz * 0.28, base, sz * 0.42)
make(OUT, [('THIS SUNLIGHT', WHITE), ('IS OLDER THAN', YEL), ('THE PYRAMIDS', WHITE)], [('sun', '2600')], ('UP TO 170,000 YRS', YEL, DARK), sub=('NOT 8 MINUTES', WHITE), art=art)
