import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('1 LIGHT-DAY', YEL), ('AWAY', WHITE)],
     [('dish', '1f4e1'), ('earth', '1f30d')], ('VOYAGER 1 JUST DID IT', YEL, DARK), sub=('LAUNCHED IN 1977', WHITE))
