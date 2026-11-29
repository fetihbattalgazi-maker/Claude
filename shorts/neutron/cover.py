import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('1 TEASPOON', WHITE), ('= 1 BILLION TONS', YEL)],
     [('spoon', '1f944')], ('NEUTRON STAR', CYAN, DARK), sub=('HEAVIER THAN ALL HUMANS', WHITE))
