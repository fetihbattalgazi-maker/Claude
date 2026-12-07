import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    foot = cy + sz * 0.45
    for x, h, col, ic in [(cx - sz * 0.27, sz * 0.75, CYAN, 'sun'), (cx + sz * 0.27, sz * 0.62, (167, 139, 250), 'moon')]:
        person(d, x, foot - h * 0.47, h, col); icon(fr, ic, x, foot - h - 30, sz * 0.15)
    y = foot - sz * 0.75 * 0.97
    for xx in range(int(cx - sz * 0.55), int(cx + sz * 0.55), 36): d.line([(P(xx), P(y)), (P(xx + 18), P(y))], fill=YEL + (230,), width=P(5))
make(OUT, [("YOU'RE TALLER", WHITE), ('RIGHT NOW', YEL), ('THAN TONIGHT', WHITE)], [('sun', '2600')], ('UP TO 2 CM', RED, WHITE), sub=('BLAME GRAVITY', WHITE), art=art)
