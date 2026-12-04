import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(5, 'glass') - 0.3,
     pops=[V.ev(1, 'sideways') - 0.3, V.ev(2, 'hd') - 0.2, V.ev(3, 'earth') - 0.3, V.ev(3, 'marble') - 0.3, V.ev(4, 'jupiter') - 0.4,
           V.ev(4, 'thousand') - 0.3, V.ev(5, 'silicate') - 0.4, V.ev(6, 'sideways') - 0.3, V.ev(7, 'prettiest') - 0.3, V.ev(7, 'worst') - 0.3],
     ticks=[(V.ev(2, 'sixty') - 0.4, V.ev(2, 'sixty') + 1.0, 10), (V.ev(6, 'eight') - 0.3, V.ev(6, 'eight') + 0.9, 10)], seed=171, cta_at=V.CTA_AT)
