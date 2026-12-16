import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='tense', payoff=V.ev(2, 'millions') - 0.2, pops=[V.ev(1, 'flash'), V.ev(2, 'all at once'), V.ev(4, 'radio'), V.ev(4, 'gps')], ticks=[(V.ST[2] + 0.2, V.ST[3] - 0.3, 18)], seed=701)
