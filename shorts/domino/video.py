"""LogicCoreLab ASMR/setup short - Domino spiral: dominoes are placed one by one (setup), one push, chain reaction.
3D boxes projected with a simple perspective camera, painter's algorithm.  python3 video.py preview|render"""
import math, os, sys, colorsys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
import scene as SC
HERE = os.path.dirname(os.path.abspath(__file__))
load_icon('push', '1f449')
TOTAL = SC.TOTAL; N = SC.N
CAM = (0.0, 17.5, -10.5); TGT = (0.0, 0.0, 0.3); FOC = 1020; CX, CY = 540, 880
def sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def nrm(a):
    l = math.sqrt(a[0] ** 2 + a[1] ** 2 + a[2] ** 2); return (a[0] / l, a[1] / l, a[2] / l)
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
FW = nrm(sub(TGT, CAM)); RT = nrm(cross((0, 1, 0), FW)); UP = cross(FW, RT)
def proj(p):
    v = sub(p, CAM); z = dot(v, FW); return CX + FOC * dot(v, RT) / z, CY - FOC * dot(v, UP) / z, z
LIGHT = nrm((-0.4, 1.0, -0.6))
def hue(i):
    r, g, b = colorsys.hsv_to_rgb((0.97 - i / N * 0.85) % 1.0, 0.62, 1.0); return (r, g, b)
COL = [hue(i) for i in range(N)]
FACES = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (2, 6, 7, 3), (1, 5, 6, 2), (0, 3, 7, 4)]
def box(i, theta, lift):
    x, z, ph = SC.DOM[i]; f = (math.cos(ph), 0, math.sin(ph)); s = (-math.sin(ph), 0, math.cos(ph))
    vs = []
    for a in (-SC.TH / 2, SC.TH / 2):
        for b in (-SC.WD / 2, SC.WD / 2):
            for c in (0.0, SC.HT):
                ar = (a - SC.TH / 2) * math.cos(theta) + c * math.sin(theta) + SC.TH / 2
                cr = -(a - SC.TH / 2) * math.sin(theta) + c * math.cos(theta) + lift
                vs.append((x + f[0] * ar + s[0] * b, cr, z + f[2] * ar + s[2] * b))
    # reorder to cube indexing: 0..3 bottom ring, 4..7 top ring
    m = {}
    for k, (ai, bi, ci) in enumerate([(i0, i1, i2) for i0 in (0, 1) for i1 in (0, 1) for i2 in (0, 1)]): m[(ai, bi, ci)] = vs[k]
    return [m[(0, 0, 0)], m[(1, 0, 0)], m[(1, 1, 0)], m[(0, 1, 0)], m[(0, 0, 1)], m[(1, 0, 1)], m[(1, 1, 1)], m[(0, 1, 1)]]
def state(i, t):
    """(visible, theta, lift)"""
    pt = SC.place_t(i)
    if t < pt: return False, 0, 0
    lift = 2.2 * (1 - eo(min(1, (t - pt) / 0.18)))
    ft = SC.fall_t(i)
    if t < ft: return True, 0, lift
    u = min(1, (t - ft) / SC.FALL); tmax = math.radians(88) if i == N - 1 else SC.THMAX
    return True, tmax * (u ** 1.6), 0
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(14 + 10 * f), int(12 + 8 * f), int(30 + 16 * f)))
    d = ImageDraw.Draw(bg, 'RGBA')
    # wooden-table disc
    pts = [proj((10.2 * math.cos(a / 60 * 6.283), 0, 10.2 * math.sin(a / 60 * 6.283) + 0.6)) for a in range(61)]
    d.polygon([(P(x), P(y)) for x, y, _ in pts], fill=(48, 38, 70, 255))
    for k in range(1, 9):
        rr = 10.2 * k / 9
        q = [proj((rr * math.cos(a / 60 * 6.283), 0, rr * math.sin(a / 60 * 6.283) + 0.6)) for a in range(61)]
        d.line([(P(x), P(y)) for x, y, _ in q], fill=(255, 255, 255, 10), width=P(2))
    d.line([(P(x), P(y)) for x, y, _ in pts], fill=(140, 120, 255, 120), width=P(5))
    return bg
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy(); d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    fade = 1 - prog(t, TOTAL - 0.7, 0.6)
    polys = []
    for i in range(N):
        vis, th, lift = state(i, t)
        if not vis: continue
        V = box(i, th, lift); PV = [proj(v) for v in V]
        c = COL[i]
        for fc in FACES:
            a, b, cc = V[fc[0]], V[fc[1]], V[fc[2]]
            n = nrm(cross(sub(b, a), sub(cc, a)))
            cen = tuple(sum(V[k][j] for k in fc) / 4 for j in range(3))
            if dot(n, sub(CAM, cen)) <= 0: n = (-n[0], -n[1], -n[2])
            pts2 = [(PV[k][0], PV[k][1]) for k in fc]
            area = sum(pts2[k][0] * pts2[(k + 1) % 4][1] - pts2[(k + 1) % 4][0] * pts2[k][1] for k in range(4))
            lum = 0.42 + 0.58 * max(0, dot(n, LIGHT))
            top = fc == (4, 7, 6, 5) or fc == (0, 1, 2, 3)
            col = tuple(int(255 * min(1, c[j] * lum + (0.12 if top else 0))) for j in range(3))
            depth = sum(PV[k][2] for k in fc) / 4
            polys.append((depth, pts2, col))
    polys.sort(key=lambda p: -p[0])
    for _, pts2, col in polys:
        d.polygon([(P(x), P(y)) for x, y in pts2], fill=col + (int(255 * fade),), outline=(20, 16, 40, int(160 * fade)))
    # push finger
    pu = prog(t, SC.T_PUSH - 0.6, 0.5) * (1 - prog(t, SC.T_PUSH + 0.8, 0.4))
    if pu > 0:
        x, z, ph = SC.DOM[0]; px, py, _ = proj((x - math.cos(ph) * 0.9, 0.8, z - math.sin(ph) * 0.9))
        jab = 30 * math.sin(min(1, prog(t, SC.T_PUSH, 0.3)) * math.pi)
        icon(fr, 'push', px - 60 + jab, py, 150, pu)
    # texts
    placed = sum(1 for i in range(N) if t >= SC.place_t(i)); fallen = sum(1 for i in range(N) if t >= SC.fall_t(i) + SC.FALL * 0.6)
    if t < SC.T_PUSH:
        txt(d, f'SETTING UP {N}', 540, 250, 84, WHITE, stroke=5, shadow=True)
        txt(d, 'DOMINOES', 540, 345, 84, YEL, stroke=5, shadow=True)
        txt(d, f'PLACED  {placed}/{N}', 540, 1470, 60, WHITE, stroke=5, shadow=True); f = placed / N
    else:
        txt(d, 'ONE PUSH...', 540, 250, 84, WHITE, stroke=5, shadow=True)
        txt(d, 'CHAIN REACTION', 540, 345, 84, YEL, stroke=5, shadow=True)
        txt(d, f'FALLEN  {fallen}/{N}', 540, 1470, 60, WHITE, fade, stroke=5, shadow=True); f = fallen / N
    d.rounded_rectangle([P(240), P(1530), P(840), P(1552)], radius=P(11), fill=(255, 255, 255, int(40 * fade)))
    d.rounded_rectangle([P(240), P(1530), P(240 + 600 * f + 1), P(1552)], radius=P(11), fill=YEL + (int(230 * fade),))
    if SC.T_SETUP - 0.1 < t < SC.T_PUSH: pill(d, 'WAIT FOR IT...', 540, 1370, 50, CYAN, DARK, back(prog(t, SC.T_SETUP, 0.3)))
    if t > SC.T_LAST: pill(d, f'{N} DOWN. 1 PUSH.', 540, 1370, 50, GREEN, DARK, back(prog(t, SC.T_LAST, 0.35)) * fade)
    return fr
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), N)
    else: cli(frame, TOTAL, HERE)
