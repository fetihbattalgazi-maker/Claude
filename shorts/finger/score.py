import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ST[1], pops=[V.ev(1, 'fold'), V.ev(1, 'lift'), V.ST[1] + 0.1, V.ev(3, 'lock'), V.ev(3, 'stuck'), V.ev(4, 'thumb'), V.ev(4, 'index'), V.ev(4, 'pinky'), V.ev(4, 'again')], seed=231)
