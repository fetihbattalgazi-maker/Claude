import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='curious', payoff=V.ev(3, 'mucus') - 0.4, pops=[V.ev(1, 'acid'), V.ev(1, 'dissolve'), V.ST[1] + 0.2, V.ev(3, 'lining'), V.ev(4, 'few'), V.ev(4, 'again')], ticks=[(V.ev(4, 'renewed'), V.TOTAL - 0.5, 10)], seed=634)
