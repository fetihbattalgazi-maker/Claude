import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='tense', payoff=V.ev(4, 'worked') - 0.3, pops=[V.ev(1, 'purpose'), V.ev(2, 'twenty'), V.ev(3, 'last'), V.ev(4, 'thirty')], seed=766)
