import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from covergen import make
from engine import *
spec = importlib.util.spec_from_file_location("cv", os.path.join(os.path.dirname(os.path.abspath(__file__)), "video.py"))
sys.argv = ["x", "info"]; cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
def art(fr, d, cx, cy, sz):
    icon(fr, 'eye', cx, cy - sz * 0.12, sz * 0.6)
    icon(fr, 'treeF', cx - sz * 0.33, cy + sz * 0.3, sz * 0.3); icon(fr, 'treeF', cx + sz * 0.33, cy + sz * 0.3, sz * 0.3)
make(OUT, [('YOUR EYES SEE', WHITE), ('UPSIDE DOWN', YEL), ('RIGHT NOW', WHITE)], [('eye', '1f441')], ('YOUR BRAIN LIES', RED, WHITE), sub=('HERE IS PROOF', WHITE), art=art)
