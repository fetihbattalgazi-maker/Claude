import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'mobbed') - 0.4, pops=[V.ev(1, 'face'), V.ev(2, 'mask'), V.ev(2, 'go'), V.ev(3, 'scolded'), V.ev(3, 'Even'), V.ev(4, 'hate'), V.ev(4, 'nice')], seed=322)
