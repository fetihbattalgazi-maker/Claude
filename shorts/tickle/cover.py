import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
def art(fr, d, cx, cy, sz):
    load_icon('brain', '1f9e0'); load_icon('lol', '1f923'); load_icon('point', '1f448')
    person(d, cx - sz * 0.15, cy + sz * 0.12, sz * 0.38, (34, 211, 238)); icon(fr, 'point', cx + sz * 0.12, cy + sz * 0.05, sz * 0.2)
    icon(fr, 'brain', cx + sz * 0.33, cy - sz * 0.2, sz * 0.24)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [("YOU CAN'T", WHITE), ('TICKLE', (244, 114, 182)), ('YOURSELF', (244, 114, 182))],
     [('lol', '1f923')], ('TRY IT RIGHT NOW', (250, 204, 21), DARK), sub=('BLAME YOUR BRAIN', WHITE), art=art)
