import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'hundred') - 0.4, pops=[V.ev(1, 'face'), V.ev(2, 'last'), V.ev(4, 'pyramids'), V.ev(4, 'pyramids') + 0.7], ticks=[(0.2, V.ev(1, 'ago'), 12), (V.ev(3, 'took') - 0.5, V.ev(3, 'surface'), 24)], seed=612)
