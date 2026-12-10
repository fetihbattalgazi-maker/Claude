"""Shared harmonograph model (rotary-lateral, 3:2 slightly detuned, slow paper rotation). Used by video + score."""
import math
import numpy as np
TOTAL = 36.0          # video seconds
T0, T1 = 1.8, 31.2    # pen down / pen lifted (video seconds)
SIM = 190.0           # simulated time drawn between T0 and T1
FX, FY, ROT, PH, RR = 3.004, 2.0, 0.15, 0.6, 0.012
def sim_time(t):
    u = min(max((t - T0) / (T1 - T0), 0.0), 1.0)
    return SIM * u
def xy(s):
    s = np.asarray(s, float); e = np.exp
    x = np.sin(FX * s) * e(-.010 * s) * (1 - ROT) + ROT * np.sin(1.003 * s * FY + PH) * e(-.012 * s)
    y = np.sin(FY * s + math.pi / 2 + PH) * e(-.010 * s) * (1 - ROT) + ROT * np.cos(1.003 * s * FY + PH) * e(-.012 * s)
    r = RR * s
    return x * np.cos(r) - y * np.sin(r), x * np.sin(r) + y * np.cos(r)
DS = 0.002
S_ALL = np.arange(0, SIM + DS, DS)
X_ALL, Y_ALL = xy(S_ALL)
SPEED = np.hypot(np.gradient(X_ALL), np.gradient(Y_ALL)) / DS   # pen speed per sim unit
