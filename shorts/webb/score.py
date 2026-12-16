import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'thirteen') - 0.3, pops=[V.ev(1, 'galaxy'), V.ev(2, 'grain'), V.ev(3, 'thirteen'), V.ev(4, 'infrared')], seed=733)
