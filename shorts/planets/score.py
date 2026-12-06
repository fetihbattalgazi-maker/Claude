import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
names = ('mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune')
make(V, mood='space', payoff=V.ev(4, 'fit') - 0.3, pops=[V.ev(2, 'farthest'), V.ev(2, 'four')] + [V.ev(3, w) - 0.1 for w in names] + [V.ev(4, 'spare')], seed=233)
