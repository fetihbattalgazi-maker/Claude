import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ST[2] + 0.1, pops=[V.ev(1, 'strawberries'), V.ev(2, 'one flower'), V.ev(2, 'ovary'), V.ev(2, 'seeds'), V.ev(3, 'bananas'), V.ev(3, 'grapes'), V.ev(3, 'tomatoes'), V.ev(3, 'avocados'), V.ev(4, 'outside'), V.ev(4, 'tiny')], seed=651)
