import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'thirty') - 0.4, pops=[V.ev(1, 'five'), V.ev(2, 'surface'), V.ev(3, 'explodes'), V.ev(3, 'thunder'), V.ST[3] + 0.1], ticks=[(V.ev(4, 'flashes'), V.TOTAL - 0.5, 20)], seed=422)
