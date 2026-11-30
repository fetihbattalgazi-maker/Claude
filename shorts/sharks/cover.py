import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
make(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'), [('SHARKS ARE', WHITE), ('OLDER THAN', WHITE), ('TREES', (74, 222, 128))],
     [('shark', '1f988'), ('tree', '1f333')], ('450 vs 390 MILLION YEARS', (56, 189, 248), DARK), sub=('AND OLDER THAN DINOSAURS', YEL))
