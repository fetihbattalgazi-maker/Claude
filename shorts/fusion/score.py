import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'nineteen') - 0.3, pops=[V.ev(1, 'five and'), V.ev(2, 'world record'), V.ev(3, 'magnetic'), V.ev(4, 'hardest')], seed=707)
