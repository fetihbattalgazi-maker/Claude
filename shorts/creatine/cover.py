import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('MUSCLE', WHITE), ('WITHOUT THE GYM?', YEL)], [('pill', '1f48a'), ('muscle', '1f4aa')], ('NEW STUDY · 2026', YEL, DARK), sub=('CREATINE · 12 WEEKS', CYAN))
