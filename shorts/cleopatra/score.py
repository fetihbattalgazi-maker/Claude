import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(5, 'older') - 0.3,
     pops=[0.5, V.ev(1, 'pyramid') - 0.3, V.ev(2, 'finished') - 0.3, V.ev(2, 'giza') - 0.3, V.ev(3, 'cleopatra') - 0.3, V.ev(3, 'twenty') - 0.4,
           V.ev(4, 'moon') - 0.4, V.ev(4, 'two') - 0.4, V.ev(5, 'pyramids') - 0.4, V.ev(5, 'us') - 0.4, V.T[6] + 0.2],
     ticks=[(V.ST[1] + 0.1, V.ST[1] + 1.7, 9)], seed=69, cta_at=V.CTA_AT)
