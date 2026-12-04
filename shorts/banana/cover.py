import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
def art(fr, d, cx, cy, sz):
    load_icon('banana', '1f34c'); load_icon('rad', '2622')
    icon(fr, 'banana', cx - sz * 0.08, cy + sz * 0.05, sz * 0.6); icon(fr, 'rad', cx + sz * 0.3, cy - sz * 0.22, sz * 0.26)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('BANANAS ARE', WHITE), ('RADIOACTIVE', (163, 230, 53))],
     [('banana', '1f34c')], ('AND SO ARE YOU', (250, 204, 21), DARK), sub=('SHOULD YOU WORRY?', WHITE), art=art)
