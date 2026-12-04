import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(5, 'trapped') - 0.3,
     pops=[V.ev(1, 'pinch') - 0.3, V.ev(1, 'hum') - 0.3, V.ev(1, "can't") - 0.3, V.ev(2, 'nothing') - 0.3, V.ev(3, 'closed') - 0.3,
           V.ev(3, 'nose') - 0.3, V.ev(4, 'vibrate') - 0.3, V.ev(5, 'pinch') - 0.3, V.ev(5, 'sound') - 0.3, V.ev(6, 'open') - 0.3,
           V.ev(6, 'aaah') - 0.4, V.ev(7, 'send') - 0.3, V.ev(7, 'friend') - 0.3],
     ticks=[(V.ev(5, 'pressure') - 0.3, V.ev(5, 'pressure') + 1.3, 10)], seed=161, cta_at=V.CTA_AT)
