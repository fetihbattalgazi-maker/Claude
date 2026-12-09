import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    cv.bolt(d, cx - sz * 0.22, cy - sz * 0.42, sz * 0.85)
    txt(d, '>', cx + sz * 0.04, cy, sz * 0.2, WHITE, stroke=6, shadow=True)
    icon(fr, 'sun', cx + sz * 0.33, cy, sz * 0.34)
make(OUT, [('LIGHTNING IS', WHITE), ('HOTTER THAN', YEL), ('THE SUN', WHITE)], [('zap', '26a1')], ('30,000°C', RED, WHITE), sub=('5X HOTTER', WHITE), art=art)
