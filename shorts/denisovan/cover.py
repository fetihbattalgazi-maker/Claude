import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, DARK
DEN = (45, 212, 191)
make(os.path.join(HERE, 'out'), [('A LOST HUMAN', WHITE), ('SPECIES', DEN), ('FOUND IN CHINA', (245, 180, 80))],
     [('skull', '1f480')], ('HIDDEN FOR DECADES', YEL, DARK), sub=('THE PROTEIN CLUE', DEN))
