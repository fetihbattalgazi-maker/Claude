import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('dv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; dv = importlib.util.module_from_spec(spec); spec.loader.exec_module(dv)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('SCIENTISTS SAID', WHITE), ('THE WORLD ENDS', (220, 38, 38)), ('ON THIS DAY', WHITE)],
     [], ('THE DATE ALREADY PASSED', YEL, DARK), sub=('THE 1960 DOOMSDAY EQUATION', WHITE),
     art=lambda fr, d, cx, cy, sz: dv.calendar(d, cx, cy, sz / 430))
