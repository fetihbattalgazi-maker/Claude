import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'airglow') - 0.25, pops=[V.ev(1, 'glows'), V.ev(2, 'green'), V.ev(2, 'red'), V.ev(3, 'at night'), V.ev(4, 'red')], seed=711)
