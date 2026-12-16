import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
from footcover import art_from
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
make(OUT, [('THESE MARBLES', WHITE), ('PLAY A SONG', GOLD)], [], ('ASMR', GOLD, DARK), sub=('CAN YOU NAME IT?', WHITE), art=art_from(os.path.join(OUT, 'art.jpg')))
