import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(2, 'koala') - 0.3,
     pops=[V.ev(1, 'crime') - 0.3, V.ev(1, 'scene') - 0.3, V.ev(3, 'microscope') - 0.3, V.ev(3, 'same') - 0.3, V.ev(4, 'hundred') - 0.3,
           V.ev(4, 'ancestor') - 0.3, V.ev(5, 'reason') - 0.3, V.ev(5, 'grip') - 0.1, V.ev(5, 'evolved') - 0.3],
     ticks=[(V.ST[3] + 0.4, V.ST[3] + 1.3, 6)], seed=201, cta_at=V.CTA_AT)
