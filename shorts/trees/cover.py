import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('MORE TREES', (74, 222, 128)), ('THAN STARS', (253, 230, 138)), ('IN OUR GALAXY', WHITE)],
     [('tree', '1f333'), ('galaxy', '1f30c')], ('3 TRILLION vs 400 BILLION', (74, 222, 128), DARK), sub=('WAIT, WHAT?!', YEL))
