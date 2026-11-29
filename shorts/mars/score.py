import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(4, 'magma') - 0.5,
     pops=[V.T[1] + 0.6, V.ev(2, 'exomars'), V.ev(2, 'hydrogen'), V.ev(2, 'alba') - 0.2, V.ev(3, 'season') - 0.2,
           V.ev(4, 'leaking') - 0.2, V.ev(5, 'water') - 0.3, V.ev(5, 'life') - 0.3, V.ev(6, 'proof') - 0.1, V.T[7] + 0.1, V.ev(7, 'follow') - 0.1]
          + [V.T[3] + 0.3 + k * 0.45 for k in range(4)] + [V.T[6] + 0.2 + k * 0.15 for k in range(8)], seed=6)
