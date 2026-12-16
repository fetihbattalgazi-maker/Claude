import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(2, 'missing') - 0.3, pops=[0.15, V.ev(2, 'gene'), V.ev(3, 'tigers'), V.ev(4, 'switched')], seed=661)
