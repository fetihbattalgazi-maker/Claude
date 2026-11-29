import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('3 HEARTS', ROSE), ('& BLUE BLOOD', CYAN)],
     [('octo', '1f419'), ('heart', '1fac0')], ('THE OCTOPUS IS WEIRD', CYAN, DARK), sub=('ONE HEART STOPS WHEN IT SWIMS', WHITE))
