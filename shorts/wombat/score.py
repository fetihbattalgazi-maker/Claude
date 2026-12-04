import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(5, 'squeeze') - 0.3,
     pops=[0.5, 0.75, 1.0, V.ev(1, 'animal') - 0.3, V.ev(1, 'figured') - 0.3, V.ev(2, 'wombat') - 0.3, V.ev(2, 'australia') - 0.3,
           V.ev(4, 'square') - 0.3, V.ev(4, 'no') - 0.3, V.ev(5, 'stiff') - 0.3, V.ev(5, 'corners') - 0.4, V.ev(6, 'rocks') - 0.1,
           V.ev(6, 'logs') - 0.1, V.ev(6, 'territory') - 0.3, V.ev(7, 'nobel') - 0.3],
     ticks=[(V.ev(3, 'eighty') - 0.4, V.ev(3, 'eighty') + 1.4, 12)], seed=143, cta_at=V.CTA_AT)
