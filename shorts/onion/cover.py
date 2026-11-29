import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, RED, DARK
make(os.path.join(HERE, 'out'), [('WHY ONIONS', WHITE), ('MAKE YOU CRY', (232, 190, 120))],
     [('onion', '1f9c5')], ("IT'S CHEMICAL WARFARE", RED, WHITE), sub=('+ HOW TO CRY LESS', YEL))
