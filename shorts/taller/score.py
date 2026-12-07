import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(2, 'shrink') - 0.4, pops=[V.ev(1, 'tonight'), V.ST[1] + 0.1, V.ev(2, 'gravity'), V.ST[2] + 0.1, V.ST[3] + 0.1, V.ev(4, 'measure')], seed=311)
