import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from autoscore import make
make(V, mood='news', payoff=V.ev(4, 'one nil') - 0.3, pops=[V.ev(1, 'one hundred'), V.ev(2, 'breaking'), V.ev(3, 'highest'), V.ev(4, 'sixty-three')], seed=926)
