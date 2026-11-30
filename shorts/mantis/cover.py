import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
import engine as E
from PIL import ImageOps
E.load_icon('shrimp', '1f990'); E._raw['shrimp'] = ImageOps.mirror(E._raw['shrimp'])
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('THIS SHRIMP', WHITE), ('PUNCHES LIKE', WHITE), ('A BULLET', YEL)],
     [], ('BOILS THE WATER', (96, 200, 255), DARK), sub=('THOUSANDS OF DEGREES', (255, 120, 90)),
     art=lambda fr, d, cx, cy, sz: (icon(fr, 'shrimp', cx, cy, sz), E.load_icon('boom', '1f4a5'), icon(fr, 'boom', cx + sz * 0.42, cy - sz * 0.15, sz * 0.45)))
