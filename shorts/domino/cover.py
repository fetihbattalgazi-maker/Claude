import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    im = cv.frame(20.0); w, h = im.size
    crop = im.crop((0, int(h * 0.27), w, int(h * 0.735)))
    tw = P(sz * 1.75); th = int(crop.height * tw / crop.width); crop = crop.resize((tw, th), Image.LANCZOS)
    m = Image.new('L', (tw, th), 0); ImageDraw.Draw(m).ellipse([P(8), P(8), tw - P(8), th - P(8)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(P(6)))
    fr.paste(crop, (P(cx) - tw // 2, P(cy + 70) - th // 2), m)
make(OUT, [(f'{cv.N} DOMINOES', WHITE), ('1 PUSH', YEL), ('ASMR', (244, 114, 182))], [('push', '1f449')], ('WAIT FOR IT', CYAN, DARK), sub=('SETUP + CHAIN REACTION', WHITE), art=art)
