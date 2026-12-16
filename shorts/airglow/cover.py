import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
from footcover import art_from, frame_of
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
make(OUT, [('EARTH GLOWS', WHITE), ('IN THE DARK', GREEN)], [], ('AIRGLOW', GREEN, DARK), sub=('SEEN FROM SPACE', WHITE), art=art_from(frame_of(HERE, 'c1', 30)))
