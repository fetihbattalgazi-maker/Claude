import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'trillion') - 0.2,
     pops=[0.5, V.ev(1, 'stars') - 0.2, V.ev(2, 'four') - 0.3, V.ev(2, 'satellite') - 0.3, V.ev(4, 'hundred') - 0.3, V.ev(4, 'stars') - 0.1,
           V.ev(5, 'four') - 0.3, V.ev(5, 'before') - 0.3, V.ev(5, 'cutting') - 0.3, V.T[6] + 0.2, V.ev(6, 'around') - 0.3],
     ticks=[(V.ev(3, 'three') - 0.3, V.ev(3, 'three') + 0.9, 14)], seed=30, cta_at=V.CTA_AT)
