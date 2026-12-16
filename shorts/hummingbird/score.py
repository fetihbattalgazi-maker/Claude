import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ST[1] + 0.6, pops=[V.ev(2, 'wings'), V.ev(3, 'half'), V.ev(4, 'sleep')], ticks=[(0.0, V.ST[1] - 0.1, 40), (V.ev(4, 'slowing'), V.TOTAL - 0.5, 8)], seed=641)
