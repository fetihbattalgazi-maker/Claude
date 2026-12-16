import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'beat') - 0.2, pops=[V.ev(1, 'farther'), V.ev(2, 'moon'), V.ev(3, 'fifty'), V.ev(4, 'splashed')], ticks=[(V.ev(2, 'four') - 0.4, V.ev(2, 'four') + 1.2, 16)], seed=691)
