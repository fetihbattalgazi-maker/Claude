import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(4, 'moon') - 0.6,
     pops=[V.ev(1, 'moon') - 0.3, V.ev(2, 'tenth') - 0.3, V.ev(3, 'ten') - 0.3, V.ev(3, 'twenty') - 0.3, V.ev(3, 'football') - 0.4,
           V.ev(4, 'thirty') - 0.3, V.ev(4, 'space') - 0.4, V.ev(5, 'catch') - 0.3, V.ev(5, 'thirteen') - 0.4],
     ticks=[(0.0, 2.2, 19), (V.ev(2, 'doubles') - 0.4, V.ev(2, 'doubles') + 1.2, 3), (V.ev(4, 'two') - 0.6, V.ev(4, 'two') + 1.6, 12)], seed=191, cta_at=V.CTA_AT)
