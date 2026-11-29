import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, CYAN, DARK
make(os.path.join(HERE, 'out'), [('3.8 MILLION', YEL), ('NEW CELLS', WHITE), ('EVERY SECOND', CYAN)],
     [('blood', '1fa78')], ('YOUR BODY, RIGHT NOW', CYAN, DARK), sub=('EXCEPT YOUR BRAIN...', (244, 114, 182)))
