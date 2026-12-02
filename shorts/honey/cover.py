import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('3,000-YEAR-OLD', WHITE), ('HONEY', (251, 191, 36)), ('STILL EDIBLE?!', GREEN)],
     [('honey', '1f36f')], ('FOUND IN EGYPTIAN TOMBS', (251, 191, 36), DARK), sub=('THE FOOD THAT NEVER SPOILS', WHITE))
