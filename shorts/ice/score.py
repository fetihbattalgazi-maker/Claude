import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'ten') - 0.3, pops=[V.ev(1, 'concrete'), V.ev(2, 'protein'), V.ev(3, 'seventy'), V.ev(4, 'Arctic')], seed=803)
