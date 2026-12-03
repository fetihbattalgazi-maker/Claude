import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
def art(fr, d, cx, cy, sz):
    load_icon('jelly', '1fabc'); load_icon('restart', '1f504'); load_icon('baby', '1f476')
    icon(fr, 'jelly', cx - sz * 0.12, cy, sz * 0.62)
    icon(fr, 'restart', cx + sz * 0.32, cy - sz * 0.2, sz * 0.24); icon(fr, 'baby', cx + sz * 0.32, cy + sz * 0.17, sz * 0.24)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('THIS JELLYFISH', WHITE), ('CHEATS', (244, 114, 182)), ('DEATH', (244, 114, 182))],
     [('jelly', '1fabc')], ('IT AGES BACKWARDS', (250, 204, 21), DARK), sub=('THE "IMMORTAL" JELLYFISH', (56, 189, 248)), art=art)
