import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('BIGGEST WORLD CUP', WHITE), ('EVER', GOLD)], [('cup', '1f3c6'), ('ball', '26bd')], ('IN NUMBERS', GOLD, DARK), sub=('104 MATCHES · 308 GOALS · 6.8M FANS', WHITE))
