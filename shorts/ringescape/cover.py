import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
from footcover import art_from
sys.argv = ['x', 'info']; import video as V
fr = V.frame(2.0); fr.crop((P(40), P(470), P(1040), P(1330))).save(os.path.join(OUT, 'rings.jpg'), quality=95)
make(OUT, [('CAN IT', WHITE), ('ESCAPE?', (255, 120, 230))], [], ('ASMR', GOLD, DARK), sub=('10 RINGS · 1 BALL · NO HELP', WHITE), art=art_from(os.path.join(OUT, 'rings.jpg')))
