import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('ONLY 23 PEOPLE', YEL), ('SHARE A', WHITE), ('BIRTHDAY?!', WHITE)],
     [('cake', '1f382'), ('party', '1f389')], ('50% CHANCE', RED, WHITE), sub=('THE BIRTHDAY PARADOX', CYAN))
