import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(5, 'whole') - 0.2,
     pops=[0.5, V.ev(2, 'billion') - 0.2, V.ev(3, 'ninety') - 0.2, V.ev(3, 'blood') - 0.2, V.ev(4, 'lining') - 0.2, V.ev(4, 'eat') - 0.4,
           V.ev(6, 'neurons') - 0.2, V.ev(6, 'life') - 0.3, V.T[7]],
     ticks=[(0.2, V.ST[1] - 0.3, 24), (V.T[2], V.T[2] + V.D[2] * 0.85, 16), (V.T[5] + 0.2, V.T[5] + V.D[5] * 0.85, 14)], seed=38, cta_at=V.CTA_AT)
