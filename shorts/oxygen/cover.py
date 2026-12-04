import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
def art(fr, d, cx, cy, sz):
    load_icon('lungs', '1fac1'); load_icon('wave', '1f30a')
    icon(fr, 'lungs', cx - sz * 0.3, cy, sz * 0.5); icon(fr, 'wave', cx + sz * 0.32, cy + sz * 0.08, sz * 0.36)
    txt(d, '=', cx + sz * 0.02, cy, sz * 0.16, WHITE, stroke=4)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('HALF YOUR', WHITE), ('BREATHS COME', WHITE), ('FROM THE OCEAN', (34, 211, 238))],
     [('wave', '1f30a')], ('NOT FROM TREES', (250, 204, 21), DARK), sub=('MEET PHYTOPLANKTON', (74, 222, 128)), art=art)
