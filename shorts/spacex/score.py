import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'permission') - 0.2,
     pops=[V.ev(1, 'data centers') - 0.2, V.ev(2, 'november') - 0.1, V.ev(2, 'starmind') - 0.2, V.ev(4, 'lasers') - 0.3,
           V.ev(5, 'hundred') - 0.2, V.ev(5, 'forty') - 0.2, V.ev(6, 'astronomers'), V.ev(6, 'amazon') - 0.2, V.ev(6, 'unproven') - 0.2,
           V.T[7], V.ev(7, 'follow') - 0.1],
     ticks=[(0.2, 3.0, 20), (V.T[3] + 0.3, V.T[3] + 1.3, 8), (V.T[3] + V.D[3] * 0.6, V.T[3] + V.D[3] * 0.6 + 1.0, 10)], seed=25)
