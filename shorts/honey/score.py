import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(5, 'forever') - 0.3,
     pops=[0.5, V.ev(1, 'egyptian') - 0.3, V.ev(1, 'edible') - 0.3, V.ev(2, 'water') - 0.3, V.ev(2, 'sucked') - 0.3, V.ev(3, 'acidic') - 0.1,
           V.ev(3, 'orange') - 0.3, V.ev(4, 'enzyme') - 0.2, V.ev(4, 'hydrogen') - 0.3, V.ev(4, 'aid') - 0.4, V.ev(5, 'lid') - 0.3, V.ev(5, 'water') - 0.3,
           V.ev(6, 'outlive') - 0.4],
     ticks=[(V.ev(3, 'acidic') - 0.3, V.ev(3, 'acidic') + 0.5, 8)], seed=61, cta_at=V.CTA_AT)
