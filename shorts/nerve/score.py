import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.T[5] + 1.6,
     pops=[V.ev(1, 'brake') - 0.3, V.ev(2, 'ahr') - 0.3, V.ev(2, 'survival') - 0.2, V.ev(3, 'protects') - 0.2, V.ev(3, 'shuts') - 0.2,
           V.ev(3, 'regrow') - 0.2, V.ev(4, 'mount') - 0.2, V.ev(4, 'mice') - 0.4, V.ev(4, 'blocked') - 0.2, V.ev(4, 'spinal') - 0.3,
           V.ev(5, 'movement') - 0.2, V.ev(5, 'feeling') - 0.2, V.ev(6, 'drugs') - 0.2, V.ev(6, 'tested') - 0.2, V.ev(6, 'years') - 0.2,
           V.T[7], V.ev(7, 'follow') - 0.1],
     ticks=[(V.T[5] + 0.2, V.T[5] + 1.8, 14)], seed=55)
