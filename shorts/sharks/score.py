import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'ninety') - 0.2,
     pops=[0.5, V.ev(1, 'trees') - 0.1, V.ev(2, 'first') - 0.2, V.ev(3, 'trees') - 0.2, V.ev(4, 'dinosaurs') - 0.3, V.ev(4, 'flowers') - 0.3,
           V.ev(4, 'us') - 0.3, V.ev(5, 'four') - 0.2, V.ev(5, 'dinosaurs') - 0.1, V.ev(6, 'ocean') - 0.2, V.ev(6, 'overfishing') - 0.3, V.T[7] + 0.2],
     ticks=[(V.ev(2, 'four') - 0.3, V.ev(2, 'four') + 0.9, 12), (V.ev(6, 'dropped') - 0.3, V.ev(6, 'dropped') + 1.3, 10)], seed=45, cta_at=V.CTA_AT)
