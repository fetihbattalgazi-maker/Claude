import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'down') - 0.4,
     pops=[V.ev(1, "doesn't") - 0.3, V.ev(1, 'brain') - 0.3, V.ev(1, 'reason') - 0.3, V.ev(2, 'predicts') - 0.3, V.ev(2, 'feel') - 0.3,
           V.ev(3, 'matches') - 0.3, V.ev(4, 'surprise') - 0.4, V.ev(4, 'tickle') - 0.4, V.ev(5, 'robot') - 0.4, V.ev(5, 'delay') - 0.4,
           V.ev(5, 'ticklish') - 0.2],
     ticks=[(V.ev(5, 'ticklish') - 0.5, V.ev(5, 'ticklish') + 0.3, 6)], seed=211, cta_at=V.CTA_AT)
