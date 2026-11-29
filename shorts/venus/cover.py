import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
VEN = (226, 160, 80); VB = [(245, 205, 130), (196, 118, 58), (242, 192, 112), (186, 106, 52), (236, 184, 104)]
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('A DAY ON VENUS', WHITE), ('IS LONGER THAN', WHITE), ('ITS YEAR', YEL)],
     [], ('243 DAYS vs 225 DAYS', RED, WHITE), sub=('AND IT SPINS BACKWARDS', VEN),
     art=lambda fr, d, cx, cy, sz: planet(fr, cx, cy, sz * 0.42, VEN, VB, rot=0.3, glow=(255, 170, 60), glow_a=0.6))
