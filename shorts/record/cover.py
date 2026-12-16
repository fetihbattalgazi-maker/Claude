import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
from footcover import art_from, frame_of
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
make(OUT, [('FARTHEST HUMANS', YEL), ('IN HISTORY', WHITE)], [], ('406,771 KM', YEL, DARK), sub=('ARTEMIS II BEAT APOLLO 13', CYAN), art=art_from(frame_of(HERE, 'c3', 40)))
