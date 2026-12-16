import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('ICE AS STRONG', (147, 210, 255)), ('AS CONCRETE', WHITE)], [('ice', '1f9ca'), ('brick', '1f9f1')], ('10X STRONGER ICE', YEL, DARK), sub=('BIOPYKRETE · 2026', CYAN))
