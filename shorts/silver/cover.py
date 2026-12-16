import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('SILVER WENT 4×', (205, 215, 230)), ('THEN CRASHED', RED)], [('up', '1f4c8'), ('down', '1f4c9')], ('$30 → $121 → $42', GOLD, DARK), sub=('WHAT HAPPENED?', WHITE))
