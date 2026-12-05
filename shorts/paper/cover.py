import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import importlib.util
spec = importlib.util.spec_from_file_location('cv', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video.py'))
sys.argv = ['x', 'info']; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
def art(fr, d, cx, cy, sz):
    icon(fr, 'earth', cx - sz * 0.3, cy + sz * 0.25, sz * 0.3); icon(fr, 'moon', cx + sz * 0.32, cy - sz * 0.25, sz * 0.26)
    d.line([(P(cx - sz * 0.3), P(cy + sz * 0.1)), (P(cx + sz * 0.22), P(cy - sz * 0.2))], fill=(241, 245, 249, 255), width=P(18))
    icon(fr, 'paper', cx - sz * 0.05, cy + sz * 0.05, sz * 0.2)
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('FOLD PAPER', WHITE), ('42 TIMES', (250, 204, 21)), ('= THE MOON', (250, 204, 21))],
     [('paper', '1f4c4')], ('CAN YOU BEAT 7?', (250, 204, 21), DARK), sub=('THE POWER OF DOUBLING', WHITE), art=art)
