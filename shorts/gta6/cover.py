import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('GTA VI MADE', WHITE), ('$3.8 BILLION', (80, 230, 170))], [('pad', '1f3ae'), ('bag', '1f4b0')], ('IN 24 HOURS', GOLD, DARK), sub=('$44,000 EVERY SECOND', WHITE))
