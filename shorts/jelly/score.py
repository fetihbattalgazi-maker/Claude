import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(4, 'baby') - 0.3,
     pops=[V.ev(1, 'death') - 0.3, V.ev(1, 'impossible') - 0.2, V.ev(2, 'smaller') - 0.3, V.ev(2, 'fingernail') - 0.3,
           V.ev(3, 'starving') - 0.3, V.ev(3, 'hurt') - 0.3, V.ev(3, 'old') - 0.3, V.ev(3, 'instead') - 0.3, V.ev(4, 'polyp') - 0.2,
           V.ev(5, 'lab') - 0.3, V.ev(6, 'immortal') - 0.3, V.ev(6, 'eaten') - 0.3, V.ev(6, 'problem') - 0.3, V.ev(7, 'restart') - 0.3],
     ticks=[(V.ev(5, 'ten') - 0.3, V.ev(5, 'ten') + 1.3, 10)], seed=117, cta_at=V.CTA_AT)
