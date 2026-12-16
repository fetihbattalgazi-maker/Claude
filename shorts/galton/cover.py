import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
from footcover import art_from
make(OUT, [('400 BALLS', WHITE), ('ONE BELL CURVE', GOLD)], [], ('ASMR', GOLD, DARK), sub=('GALTON BOARD · PURE CHANCE', WHITE), art=art_from(os.path.join(OUT, 'board.jpg')))
