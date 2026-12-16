import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='news', payoff=V.ev(3, 'less') - 0.3, pops=[V.ev(1, 'barely'), V.ev(2, 'twelve'), V.ev(3, 'less'), V.ev(4, 'ten')], seed=802)
