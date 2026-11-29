import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, CYAN, GREEN, DARK
make(os.path.join(HERE, 'out'), [('AI SOLVED A', WHITE), ('167-YEAR-OLD', YEL), ('MATH MYSTERY?', CYAN)],
     [('robot', '1f916')], ('$1,000,000 PROBLEM', GREEN, DARK), sub=('250,000 PAGES LONG', WHITE))
