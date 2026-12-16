import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('ARTIFICIAL SUN', (255, 170, 60)), ('5.5 HOURS', WHITE)], [('sun', '2600'), ('magnet', '1f9f2')], ('NEW WORLD RECORD', GOLD, DARK), sub=('19,835 SECONDS OF PLASMA', WHITE))
