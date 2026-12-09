import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    t = 6.0; step = sz * 0.9 / (cv.NP - 1); top = cy - sz * 0.45
    for k in range(cv.NP):
        x = cx + sz * 0.42 * math.cos(2 * math.pi * cv.FREQ[k] * t); y = top + k * step
        d.line([(P(cx), P(y - 8)), (P(x), P(y))], fill=(230, 235, 255, 170), width=P(2))
        sp = cv.sphere(cv.COLS[k], int(P(sz * 0.075))); fr.paste(sp, (P(x) - sp.width // 2, P(y) - sp.height // 2), sp)
    d.rounded_rectangle([P(cx - 6), P(top - 20), P(cx + 6), P(top + sz * 0.9 + 20)], radius=P(6), fill=(200, 210, 240, 255))
make(OUT, [('15 PENDULUMS', WHITE), ('PERFECT SYNC', YEL), ('ASMR', (244, 114, 182))], [('bell', '1f514')], ('WAIT FOR IT', CYAN, DARK), sub=('SATISFYING PHYSICS', WHITE), art=art)
