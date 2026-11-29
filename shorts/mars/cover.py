import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import YEL, WHITE, DARK
make(os.path.join(HERE, 'out'), [('MARS IS', WHITE), ('NOT DEAD?', (255, 120, 80))],
     [('volcano', '1f30b')], ('VOLCANIC GAS DETECTED', (170, 255, 140), DARK), sub=('MAGMA UNDERGROUND?', YEL))
