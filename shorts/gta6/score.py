import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from autoscore import make
make(V, mood='news', payoff=V.ev(1, 'forty-four') - 0.3, pops=[V.ev(1, 'three point'), V.ev(2, 'avengers'), V.ev(3, 'ninety'), V.ev(4, 'crowned')], seed=611)
