import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
from footcover import art_from
sys.argv = ['x', 'info']; import video as V
fr = V.frame(V.PRE + 4.2); fr.crop((P(0), P(420), P(1080), P(1280))).save(os.path.join(OUT, 'race.jpg'), quality=95)
make(OUT, [('PICK YOUR', WHITE), ('COLOR', GOLD)], [], ('RACE', GOLD, DARK), sub=('8 MARBLES · 5 KNOCKOUTS · 1 WINNER', WHITE), art=art_from(os.path.join(OUT, 'race.jpg')))
