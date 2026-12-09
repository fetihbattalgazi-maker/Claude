"""Domino spiral geometry + timing (shared by video.py and score.py)."""
import math
TH, WD, HT, GAP = 0.16, 0.55, 1.0, 0.62          # domino thickness, width, height, spacing (units)
def spiral(r0=8.6, r1=1.4, pitch=1.25):
    """Archimedean spiral outer->inner, points every GAP along arc length: (x, z, heading)"""
    pts = []; th = 0.0; b = pitch / (2 * math.pi)
    r = r0
    while r > r1:
        x, z = r * math.cos(th), r * math.sin(th)
        pts.append((x, z)); dth = GAP / math.hypot(r, b); th += dth; r = r0 - b * th
    out = []
    for i, (x, z) in enumerate(pts):
        j = min(len(pts) - 1, i + 1); k = max(0, i - 1)
        out.append((x, z, math.atan2(pts[j][1] - pts[k][1], pts[j][0] - pts[k][0])))
    return out
DOM = spiral(); N = len(DOM)
T_SETUP = 11.0; T_PUSH = 12.2; DT = 0.068; FALL = 0.30; THMAX = math.radians(66)
def place_t(i): return 0.3 + (T_SETUP - 0.3) * math.sqrt(i / N)
def fall_t(i): return T_PUSH + 0.35 + i * DT
T_LAST = fall_t(N - 1) + FALL
TOTAL = T_LAST + 2.6
