import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(2, 'phytoplankton') - 0.3,
     pops=[V.ev(1, 'two') - 0.3, V.ev(1, 'two') + 0.1, V.ev(1, 'ocean') - 0.3, V.ev(1, 'made') - 0.3, V.ev(2, 'fish') - 0.3, V.ev(2, 'seaweed') - 0.3,
           V.ev(3, 'small') - 0.3, V.ev(3, 'drop') - 0.3, V.ev(4, 'sunlight') - 0.3, V.ev(4, 'plants') - 0.3, V.ev(6, 'prochlorococcus') - 0.3,
           V.ev(6, 'eighties') - 0.3, V.ev(6, 'abundant') - 0.3, V.ev(7, 'thank') - 0.3],
     ticks=[(V.ev(5, 'half') - 0.4, V.ev(5, 'half') + 0.6, 8)], seed=181, cta_at=V.CTA_AT)
