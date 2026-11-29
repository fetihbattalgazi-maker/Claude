import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, RED, DARK
make(os.path.join(HERE, 'out'), [('PLASTIC', WHITE), ('INTO', WHITE), ('ENGINE OIL', (214, 160, 40))],
     [('oil', '1f6e2')], ('THE HARDEST PLASTIC TO RECYCLE', RED, WHITE), sub=('PVC → OIL IN 3 HOURS', YEL))
