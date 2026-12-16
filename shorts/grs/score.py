import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'by 2017') - 0.3, pops=[V.ev(1, 'wider'), V.ev(2, 'Great'), V.ev(3, 'forty'), V.ev(4, 'taller')], seed=712)
