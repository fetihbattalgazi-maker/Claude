import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
hits = [0.3 + 1.2 * k for k in range(int((V.ST[1] - 0.3) / 1.2) + 1)]
make(V, mood='news', payoff=V.ev(5, 'thousands') - 0.4,
     pops=hits + [V.ev(2, 'acceleration') - 0.2, V.ev(3, 'fifty') - 0.3, V.ev(3, 'milliseconds') - 0.3, V.ev(4, 'forms') - 0.3,
           V.ev(4, 'collapses') - 0.2, V.ev(5, 'light') - 0.2, V.ev(6, 'club') - 0.2, V.ev(6, 'bubble') - 0.2, V.ev(6, 'glass') - 0.3, V.T[7] + 0.2],
     ticks=[(V.ev(3, 'fifty') - 0.3, V.ev(3, 'fifty') + 0.2, 8)], seed=22, cta_at=V.CTA_AT)
