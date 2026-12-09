import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    R = sz * 0.48; d.ellipse([P(cx - R), P(cy - R), P(cx + R), P(cy + R)], outline=(240, 240, 255, 255), width=P(8))
    k0 = 900; sc = R / cv.R
    for j in range(60, 0, -3):
        x, y, r = cv.FR[k0 - j]; x = cx + (x - cv.CXY[0]) * sc; y = cy + (y - cv.CXY[1]) * sc; r *= sc
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=cv.hue(0.55 + j * 0.02) + (int(200 * (1 - j / 61)),), width=P(3))
    x, y, r = cv.FR[k0]; x = cx + (x - cv.CXY[0]) * sc; y = cy + (y - cv.CXY[1]) * sc; r *= sc
    d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=cv.hue(0.95) + (255,), outline=(255, 255, 255, 255), width=P(4))
make(OUT, [('EVERY BOUNCE', WHITE), ('IT GROWS', YEL), ('ASMR', (244, 114, 182))], [('bell', '1f514')], ('WILL IT FILL?', CYAN, DARK), sub=('WAIT FOR THE END', WHITE), art=art)
