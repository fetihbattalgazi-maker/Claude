import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'propanethial') - 0.2,
     pops=[0.6, V.ev(1, 'warfare') - 0.2, V.ev(2, 'mix') - 0.2, V.ev(3, 'enzyme') - 0.2, V.ev(3, 'sulfur') - 0.1, V.ev(3, 'second') - 0.2,
           V.ev(4, 'eyes') - 0.4, V.ev(4, 'nerves') - 0.2, V.ev(4, 'tear') - 0.2, V.ev(5, 'fighting') - 0.2, V.ev(6, 'tip') - 0.2,
           V.ev(6, 'sharp') - 0.2, V.ev(6, 'less') - 0.3, V.T[7]],
     ticks=[(V.ev(2, 'cut') - 0.2, V.ev(2, 'cut') + 1.2, 10)], seed=71, cta_at=V.CTA_AT)
