import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(2, 'visible') - 0.4, pops=[V.ev(1, 'see'), V.ST[1] + 0.1, V.ev(2, 'cameras'), V.ev(3, 'thousand'), V.ev(4, 'brightest'), V.ev(4, 'so')], seed=235)
