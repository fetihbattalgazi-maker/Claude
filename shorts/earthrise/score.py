import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(4, 'discovered') - 0.3, pops=[V.ev(1, 'photo'), V.ev(2, 'color'), V.ev(3, 'marble'), V.ev(4, 'discovered')], seed=755)
