import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(5, 'close') - 0.3,
     pops=[0.3, V.ev(1, "you're") - 0.3, V.ev(1, 'too') - 0.3, V.ev(2, 'fraction') - 0.3, V.ev(2, 'forty') - 0.3, V.ev(3, 'fifteen') - 0.3,
           V.ev(4, 'more') - 0.3, V.ev(5, 'steady') - 0.4, V.ev(5, 'build') - 0.3, V.ev(6, 'flight') - 0.5, V.ev(7, 'unit') - 0.4, V.ev(7, 'snack') - 0.3],
     ticks=[(V.ev(3, 'decay') - 0.4, V.ev(3, 'decay') + 1.6, 15), (V.ev(4, 'four') - 0.4, V.ev(4, 'four') + 1.6, 30)], seed=155, cta_at=V.CTA_AT)
