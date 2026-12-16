import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'seventy') - 0.4, pops=[V.ev(2, 'hydrogen'), V.ev(2, 'helium'), V.ev(3, 'ninety'), V.ev(4, 'rings')], ticks=[(V.ev(3, 'seven'), V.ev(3, 'seven') + 2.2, 16)], seed=601)
