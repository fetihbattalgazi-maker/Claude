import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
make(V, mood='space', payoff=V.ev(2, 'nineteen') - 0.4, pops=[V.ev(1, 'twenty'), V.ev(2, 'dinosaurs'), V.ev(2, 'billion'), V.ev(3, 'Moon'), V.ev(3, 'drifts'), V.ev(4, 'thousandths')], ticks=[(V.ev(2, 'nineteen') - 0.5, V.ev(2, 'nineteen') + 0.3, 5)], seed=333)
