import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(2, 'flipped') - 0.4, pops=[V.ev(1, 'upside'), V.ev(2, 'lens'), V.ST[2] + 0.1, V.ev(3, 'glasses'), V.ev(3, 'adapted'), V.ev(4, 'brain')], seed=411)
