import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'rock') - 0.4, pops=[V.ev(1, 'hands'), V.ev(2, 'holding'), V.ev(3, 'seaweed'), V.ev(3, 'pocket'), V.ev(4, 'smash'), V.ev(4, 'Send')], seed=433)
