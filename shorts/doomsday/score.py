import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='tense', payoff=V.ev(3, 'infinity') - 0.2,
     pops=[0.5, V.ev(1, 'sixty') - 0.2, V.ev(1, 'friday') - 0.2, V.ev(2, 'three') - 0.3, V.ev(2, 'researchers') - 0.2, V.ev(4, 'november') - 0.2,
           V.ev(4, 'birthday') - 0.3, V.ev(5, 'birth') - 0.3, V.ev(5, 'half') - 0.2, V.ev(6, 'eight') - 0.4, V.ev(6, 'slowing') - 0.3, V.T[7] + 0.3],
     ticks=[(0.1, 1.5, 12), (V.ev(6, 'eight') - 0.4, V.ev(6, 'eight') + 0.6, 10)], seed=13, cta_at=V.CTA_AT)
