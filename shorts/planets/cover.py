import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    sc = sz / 840; top = cy - sz * 0.5; bot = cy + sz * 0.45; y = bot
    icon(fr, 'moon', cx, top - sz * 0.05, sz * 0.14); icon(fr, 'earth', cx, bot + sz * 0.09, sz * 0.18)
    for k, (nm, dk, base, bands) in enumerate(cv.PL):
        r = dk * cv.K / 2 * (bot - top) / (cv.GAP_BOT - cv.GAP_TOP) * 1.0; cyy = y - r; y -= 2 * r
        if nm == 'SATURN': cv.ring(ImageDraw.Draw(fr, 'RGBA'), cx, cyy, r, 1, False)
        if r * S >= 3: planet(fr, cx, cyy, r, base, bands, rot=0.4 * k)
        if nm == 'SATURN': cv.ring(ImageDraw.Draw(fr, 'RGBA'), cx, cyy, r, 1, True)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('ALL PLANETS FIT', WHITE), ('IN THIS GAP', YEL)],
     [('earth', '1f30d')], ('TO SCALE', CYAN, DARK), sub=('EARTH → MOON', WHITE), art=art)
