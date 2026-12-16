import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
from footcover import art_from, frame_of
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
make(OUT, [('A 54-MINUTE', YEL), ('SOLAR ECLIPSE', WHITE)], [], ('FROM BEHIND THE MOON', YEL, DARK), sub=('ARTEMIS II · 2026', CYAN), art=art_from(frame_of(HERE, 'c1', 30)))
