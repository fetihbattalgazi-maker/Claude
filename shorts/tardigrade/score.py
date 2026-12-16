import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(3, 'alive') - 0.4, pops=[V.ev(1, 'tiny'), V.ev(3, 'eggs'), V.ev(3, 'hatched'), V.ev(4, 'dry'), V.ev(4, 'curl'), V.ev(4, 'shut')], ticks=[(V.ev(2, 'vacuum') - 0.3, V.ev(2, 'vacuum') + 1.5, 10)], seed=623)
