import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
from footcover import art_from
sys.argv = ['x', 'info']; import video as V
fr = V.frame(24.5); fr.crop((P(0), P(1000), P(1080), P(1470))).save(os.path.join(OUT, 'scale.jpg'), quality=95)
make(OUT, [('1 TRILLION', WHITE), ('SECONDS = ?', (255, 80, 110))], [], ('SHOCK', GOLD, DARK), sub=('MILLION vs BILLION vs TRILLION', WHITE), art=art_from(os.path.join(OUT, 'scale.jpg')))
