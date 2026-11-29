import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.T[5],
     pops=[V.ev(1, 'with help'), V.ev(2, 'pattern') - 0.2, V.ev(3, 'prize') - 0.2, V.ev(4, 'november') - 0.1,
           V.ev(4, 'claude') - 0.3, V.ev(7, 'checks') - 0.2, V.ev(7, 'humans') - 0.2, V.ev(7, 'follow') - 0.1],
     ticks=[(0.2, 1.8, 16), (V.ev(2, 'prime') - 0.6, V.ev(2, 'prime') + 1.0, 14), (V.ev(3, 'million') - 0.3, V.ev(3, 'million') + 0.7, 10),
            (V.T[5], V.T[5] + 1.8, 7), (V.T[6], V.T[6] + V.D[6] * 0.9, 18)])
