import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('BAD BUNNY\'S', (255, 90, 170)), ('2026 IN NUMBERS', WHITE)], [('mic', '1f3a4'), ('cup', '1f3c6')], ('111,000 YEARS OF MUSIC', GOLD, DARK), sub=('IN ONE YEAR', WHITE))
