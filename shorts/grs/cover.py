import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
from footcover import art_from, frame_of
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
make(OUT, [('WIDER THAN', YEL), ('THE EARTH', WHITE)], [], ('AND SHRINKING', YEL, DARK), sub=('JUPITER · GREAT RED SPOT', CYAN), art=art_from(frame_of(HERE, 'c1', 60)))
