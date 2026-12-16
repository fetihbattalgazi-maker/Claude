import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from autoscore import make
make(V, mood='news', payoff=V.ev(4, 'one hundred') - 0.3, pops=[V.ev(2, 'grammy'), V.ev(2, 'one hundred'), V.ev(3, 'nineteen'), V.ev(4, 'single')], seed=318)
