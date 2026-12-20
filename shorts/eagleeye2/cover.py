import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
def art(fr, d, cx, cy, size):
    for j in range(3):
        for i in range(3):
            x, y = cx + (i - 1) * 230, cy - 150 + j * 200
            if (i, j) == (1, 1):
                V.atom(fr, d, x, y + 30, 0.7, r=44); V.paste(fr, V.CUP, x, y - 130, 1.35)
            else:
                V.paste(fr, V.SHADOW, x, y + 80, 1.35); V.paste(fr, V.CUP, x, y, 1.35)
make(os.path.join(HERE, 'out'), [('EAGLE EYE TEST #2', WHITE), ('FOLLOW THE GOLD', GOLD)], [], ('CAN YOU KEEP UP?', (230, 90, 255), WHITE), sub=('25 CUPS · 6 LEVELS', WHITE), art=art)
