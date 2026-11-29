import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='tense', payoff=V.ev(6, 'denisovans') - 0.3,
     pops=[0.5, V.ev(1, 'fossil') - 0.2, V.ev(2, 'finger') - 0.3, V.ev(2, 'dna') - 0.3, V.ev(2, 'siberian') - 0.2, V.ev(3, 'few') - 0.2,
           V.ev(4, 'skull') - 0.3, V.ev(4, 'found') - 0.2, V.ev(5, 'single') - 0.2, V.ev(5, 'neanderthals') - 0.3, V.ev(5, 'modern') - 0.3,
           V.ev(5, 'collagen') - 0.2, V.ev(6, 'decades') - 0.3, V.T[7]],
     ticks=[(V.ev(4, 'eighteen') - 0.2, V.ev(4, 'eighteen') + 1.2, 18)], seed=52, cta_at=V.CTA_AT)
