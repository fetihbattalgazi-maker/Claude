import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
def art(fr, d, cx, cy, sz):
    load_icon('baby', '1f476'); load_icon('lock', '1f512'); load_icon('brain', '1f9e0')
    icon(fr, 'baby', cx - sz * 0.22, cy, sz * 0.5)
    icon(fr, 'brain', cx + sz * 0.27, cy - sz * 0.05, sz * 0.42); icon(fr, 'lock', cx + sz * 0.27, cy + sz * 0.02, sz * 0.2)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('YOUR BABY BRAIN', WHITE), ('WAS', WHITE), ('RECORDING', (239, 68, 68))],
     [('baby', '1f476')], ('SO WHERE DID IT GO?', (250, 204, 21), DARK), sub=('YALE STUDY • SCIENCE', (192, 132, 252)), art=art)
