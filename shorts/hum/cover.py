import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
def art(fr, d, cx, cy, sz):
    load_icon('nose', '1f443'); load_icon('pinch', '1f90f'); load_icon('note', '1f3b5')
    icon(fr, 'nose', cx - sz * 0.1, cy, sz * 0.55); icon(fr, 'pinch', cx - sz * 0.1, cy - sz * 0.02, sz * 0.42)
    icon(fr, 'note', cx + sz * 0.33, cy - sz * 0.18, sz * 0.24)
    d.line([(P(cx + sz * 0.2), P(cy - sz * 0.32)), (P(cx + sz * 0.46), P(cy - sz * 0.05))], fill=(239, 68, 68, 255), width=P(12))
    d.line([(P(cx + sz * 0.46), P(cy - sz * 0.32)), (P(cx + sz * 0.2), P(cy - sz * 0.05))], fill=(239, 68, 68, 255), width=P(12))
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('PINCH YOUR NOSE', WHITE), ('AND TRY', WHITE), ('TO HUM', (250, 204, 21))],
     [('pinch', '1f90f')], ('YOU CAN\'T. HERE\'S WHY', (250, 204, 21), DARK), sub=('TRY IT RIGHT NOW', WHITE), art=art)
