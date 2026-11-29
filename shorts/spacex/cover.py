import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, CYAN, GREEN, DARK
make(os.path.join(HERE, 'out'), [('1,000,000', YEL), ('SATELLITES', WHITE), ('AS AI DATA CENTERS', CYAN)],
     [('sat', '1f6f0')], ('APPROVED BY THE FCC', GREEN, DARK), sub=('THE CLOUD... IN SPACE?', WHITE))
