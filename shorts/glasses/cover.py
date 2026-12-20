import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
sys.argv = ['x', 'info']
import video as V
from covergen import make
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
def art(fr, d, cx, cy, size):
    board = V.frame(V.T_TAP - 0.05).crop((0, P(380), P(1080), P(1510)))
    w = int(P(size) * 1.38); h = int(board.height * w / board.width); board = board.resize((w, h), Image.LANCZOS)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([w * 0.04, h * 0.04, w * 0.96, h * 0.96], radius=w // 12, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(w // 40))
    fr.paste(board, (P(cx) - w // 2, P(cy) + P(80) - h // 2), m)
make(os.path.join(HERE, 'out'), [('WHICH GLASS', WHITE), ('FILLS FIRST?', CYAN)], [], ('ONLY LOGIC CAN SAVE YOU', GOLD, DARK), sub=None, art=art)
