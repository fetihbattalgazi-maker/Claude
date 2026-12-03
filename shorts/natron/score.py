import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='tense', payoff=V.ev(5, 'flamingos') - 0.3,
     pops=[V.ev(1, 'yet') - 0.3, V.ev(1, 'purpose') - 0.3, V.ev(2, 'natron') - 0.3, V.ev(2, 'alkaline') - 0.3, V.ev(2, 'hot') - 0.3,
           V.ev(3, 'minerals') - 0.3, V.ev(3, 'dry') - 0.3, V.ev(4, 'salt') - 0.3, V.ev(4, 'natron') - 0.3, V.ev(5, 'born') - 0.3,
           V.ev(6, 'legs') - 0.3, V.ev(6, 'predators') - 0.3, V.ev(6, 'deadliest') - 0.3],
     ticks=[(V.ST[2] + 0.1, V.ST[2] + 2.0, 8)], seed=105, cta_at=V.CTA_AT)
