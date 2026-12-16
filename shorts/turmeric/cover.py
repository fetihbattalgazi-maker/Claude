import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
make(os.path.join(HERE, 'out'), [('TURMERIC', (245, 158, 11)), ('FOR KNEE PAIN?', WHITE)], [('root', '1fada'), ('leg', '1f9b5')], ('BARELY HELPS', RED, WHITE), sub=('COCHRANE REVIEW · 2026', CYAN))
