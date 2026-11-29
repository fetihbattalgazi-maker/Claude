import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(5, 'oil') - 0.3,
     pops=[1.2, V.ev(1, 'hardest') - 0.2, V.ev(2, 'pipes') - 0.2, V.ev(2, 'cables') - 0.2, V.ev(2, 'window') - 0.2,
           V.ev(3, 'additives') - 0.2, V.ev(3, 'little') - 0.3, V.ev(4, 'virginia') - 0.2, V.ev(4, 'solvent') + 0.4,
           V.ev(4, 'aluminum') + 0.4, V.ev(4, 'alpha') + 0.4, V.ev(5, 'synthetic') - 0.2, V.ev(6, 'nature') - 0.3,
           V.ev(6, 'up') - 0.2, V.T[7], V.ev(7, 'follow') - 0.1],
     ticks=[(V.T[5], V.T[5] + V.D[5] * 0.45, 12), (V.ev(5, 'three') - 0.2, V.ev(5, 'three') + 1.0, 12)], seed=41)
