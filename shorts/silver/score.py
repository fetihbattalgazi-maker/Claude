import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from autoscore import make
make(V, mood='tense', payoff=V.ev(3, 'crashed') - 0.2, pops=[V.ev(1, 'record'), V.ev(2, 'best'), V.ev(3, 'sixty-five'), V.ev(4, 'two-thirds')], seed=472)
