import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'fifty') - 0.3, pops=[V.ev(1, 'eclipse'), V.ev(2, 'far side'), V.ev(3, 'corona'), V.ev(4, 'seven')], seed=681)
