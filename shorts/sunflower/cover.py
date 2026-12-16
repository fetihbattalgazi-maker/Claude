import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from covergen import make
from engine import *
from footcover import art_from
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
make(OUT, [('ONE SIMPLE RULE', WHITE), ('TURN 137.5°', GOLD)], [], ('ASMR', GOLD, DARK), sub=('NATURE\'S SPIRAL', WHITE), art=art_from(os.path.join(OUT, 'art.jpg')))
