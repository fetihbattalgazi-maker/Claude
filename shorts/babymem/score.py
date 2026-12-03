import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='warm', payoff=V.ev(3, 'lit') - 0.3,
     pops=[V.ev(1, 'brain') - 0.3, V.ev(1, 'whole') - 0.3, V.ev(2, 'yale') - 0.3, V.ev(2, 'babies') - 0.4, V.ev(2, 'pictures') - 0.3,
           V.ev(3, 'hippocampus') - 0.3, V.ev(3, 'recognize') - 0.3, V.ev(4, 'older') - 0.3, V.ev(5, 'question') - 0.3, V.ev(5, 'went') - 0.3,
           V.ev(6, 'locked') - 0.3, V.ev(6, 'reach') - 0.3, V.ev(7, 'lost') - 0.3],
     ticks=[(V.ev(2, 'twenty') - 0.3, V.ev(2, 'twenty') + 0.7, 8)], seed=126, cta_at=V.CTA_AT)
