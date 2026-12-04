import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
hics = [h for h in V.hic_times(0.4, V.ST[1])] + [V.ev(2, "that's") + 0.45] + V.hic_times(V.ST[4] + 0.4, V.ST[5], 1.1)
make(V, mood='curious', payoff=V.ev(3, 'tadpoles') - 0.4,
     pops=hics + [V.ev(1, 'million') - 0.3, V.ev(2, 'diaphragm') - 0.3, V.ev(2, 'snap') - 0.2, V.ev(3, 'theory') - 0.3,
                  V.ev(4, 'close') - 0.3, V.ev(4, 'lungs') - 0.3, V.ev(5, 'same') - 0.3, V.ev(5, 'brainstem') - 0.4, V.ev(6, 'reflex') - 0.3,
                  V.ev(7, 'hi') - 0.3, V.ev(7, 'tadpole') - 0.4],
     ticks=[], seed=137, cta_at=V.CTA_AT)
