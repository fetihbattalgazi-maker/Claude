"""Shared helpers for NASA-footage commentary shorts (chip, subscribe pill, standard 4-scene runner)."""
import math
from engine import *
from footage import PX, PY, PW, PH
def chip(d, s, t, t0, col=CYAN):
    p = back(prog(t, t0, 0.35))
    if p > 0: pill(d, s, PX + 40 + text_w(d, s, 30) / 2 + 10, PY + 50, 30, (8, 10, 28), col, p)
def bottom_pill(d, s, t, t0, col=WHITE, bg=(8, 10, 28), y_off=70, sz=40):
    p = back(prog(t, t0, 0.4))
    if p > 0: pill(d, s, 540, PY + PH - y_off, sz, bg, col, p)
def sub_pill(d, t, t_last, total):
    s = back(prog(t, t_last + 0.6, 0.4)) * (1 - prog(t, total - 0.35, 0.3))
    if s > 0: pill(d, 'SUBSCRIBE  +1 FACT A DAY', 540, 1325, 34, (255, 0, 0), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def bignum(d, s, t, t0, col=YEL, y=372, sz=92):
    p = prog(t, t0, 0.35)
    if p > 0: txt(d, s, 540, y, sz * back(p), col, stroke=6, shadow=True)
