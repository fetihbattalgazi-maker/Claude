import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'kilogram') - 0.3, pops=[V.ev(1, 'creatine'), V.ev(2, 'either'), V.ev(3, 'kilogram'), V.ev(4, 'skip')], seed=801)
