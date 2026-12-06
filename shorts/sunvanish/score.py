import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
import video as V
from autoscore import make
ev = V.ev
pops = [ev(1, 'vanished'), ev(1, 'eight'), ev(4, 'gravity'), ev(6, 'out'), ev(7, 'moon'), ev(9, 'stops'), ev(12, 'week'), ev(13, 'photosynthesis'),
        ev(14, 'collapse'), ev(15, 'seventy'), ev(16, 'blanket'), ev(18, 'microbes'), ev(19, 'survive'), ev(20, 'geothermal'), ev(21, 'nuclear'),
        ev(22, 'rogue'), ev(22, 'billions'), ev(23, 'good'), ev(24, 'giant'), V.SPEECH_END]
make(V, mood='space', payoff=ev(6, 'out') - 0.2, pops=pops, ticks=[(V.ST[2] + 0.4, V.ST[3] - 0.3, 16)], seed=241)
