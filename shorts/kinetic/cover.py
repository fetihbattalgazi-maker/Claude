import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
from footcover import art_from
sys.argv = ['x', 'info']; import video as V
fr = V.frame(19.0); fr.crop((P(0), P(640), P(1080), P(1560))).save(os.path.join(OUT, 'spheres.jpg'), quality=95)
make(OUT, [('225 SPHERES', WHITE), ('ONE MIND', (190, 205, 230))], [], ('ASMR', GOLD, DARK), sub=('WAIT FOR SHAPE 6', WHITE), art=art_from(os.path.join(OUT, 'spheres.jpg')))
