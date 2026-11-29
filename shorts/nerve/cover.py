import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, GREEN, RED, DARK
make(os.path.join(HERE, 'out'), [('WHY NERVES', WHITE), ("DON'T HEAL", (167, 139, 250))],
     [('stop', '1f6d1')], ('SCIENTISTS FOUND THE BRAKE', RED, WHITE), sub=('MICE REGAINED MOVEMENT', GREEN))
