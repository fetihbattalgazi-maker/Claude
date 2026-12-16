import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'triple') - 0.3, pops=[V.ev(2, 'ice'), V.ev(2, 'liquid'), V.ev(2, 'vapor'), V.ev(3, 'zero'), V.ev(4, 'ice')], ticks=[(V.ev(3, 'less') - 0.3, V.ev(3, 'less') + 1.1, 14)], seed=671)
