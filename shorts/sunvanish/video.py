"""LogicCoreLab long video (16:9 4K, ~3 min): What If the Sun Disappeared Right Now?
Facts: light/gravity delay ~8 min 20 s (1 AU / c; GW170817 shows gravity moves at c); Earth orbital speed ~30 km/s;
~-18 C mean surface in ~1 week, ~-73 C in ~1 year (commonly cited estimates); ice lid keeps deep ocean liquid for a long time;
vent microbes use chemosynthesis; rogue planets: microlensing surveys suggest billions in the Milky Way; Sun ~5 Gyr to red giant.
Photos: NASA (public domain) - SDO, Blue Marble 2012, Moon, Ross Sea ice, Iceland, ISS sunrise, Enceladus vents illustration, forest.
python3 video.py info | preview t1 t2 ... | render"""
import json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lw import *
import engine as E
for name, code in [('fish', '1f41f'), ('eagle', '1f985'), ('deer', '1f98c'), ('wolf', '1f43a'), ('sprout', '1f331'), ('bulb', '1f4a1'),
                   ('atom', '269b'), ('volcano', '1f30b'), ('snow', '2744'), ('thermo', '1f321'), ('ship', '1f6a2'), ('pick', '26cf'),
                   ('microbe', '1f9a0'), ('fire', '1f525'), ('no', '274c'), ('ok', '2705'), ('q', '2753'), ('people', '1f468-200d-1f52c')]:
    load_icon(name, code)

EN = {int(k): v for k, v in json.load(open(os.path.join(HERE, 'script.json'))).items()}
SCN = [[1], [2], [3], [4, 5], [6, 7], [8], [9, 10], [11, 12], [13, 14], [15, 16], [17, 18], [19, 20, 21], [22], [23, 24], [25]]
T, D, ST, TOTAL, ev = E.make_timeline(EN, SCN, os.path.join(HERE, 'audio'), lead=0.4, gap=0.45, tail=0.8, end_pad=6.0)
SPEECH_END = T[25] + D[25] + 0.3
SHORT = False
def sc_t(k, t): return t - ST[k]
def clock(sec):
    m, s = divmod(int(sec), 60); return f'T+ 00:{m:02d}:{s:02d}'
ICEFX = lambda im: Image.blend(im, Image.new('RGB', im.size, (200, 230, 255)), 0.0)

# ---------------- scenes ----------------
def s0(fr, d, t):   # hook
    tv = ev(1, 'vanished') + 0.1; v = prog(t, tv, 0.35)
    ex, ey, er = 330, 520, 80; sx, sy, sr = 1300, 500, 300
    # light beam: after the Sun vanishes, the tail detaches and keeps travelling to Earth
    tail = sx - 50 + (ex + er - sx + 50) * clamp((t - tv) / (ST[1] - tv + 2.0)) if t > tv else sx - 50
    for k in range(70):
        x = ex + er + (sx - sr - ex - er) * ((k / 70 + t * 0.35) % 1.0)
        if x > tail: continue
        y = ey + (sy - ey) * (x - ex) / (sx - ex)
        d.ellipse([P(x - 4), P(y - 4), P(x + 4), P(y + 4)], fill=(255, 210, 90, 190))
    sun(fr, sx, sy, sr * (1 - eio(v)), 1.0, t)
    if 0 < v < 1: glow(fr, sx, sy, 380 * eo(v), (255, 255, 230), (1 - v) * 1.2, 2.0)
    if v >= 1:
        for k in range(36):
            a0 = k * 10 + t * 8
            d.arc([P(sx - sr), P(sy - sr), P(sx + sr), P(sy + sr)], a0, a0 + 5, fill=(255, 255, 255, 120), width=P(3))
        txt(d, '?', sx, sy, 160 * back(prog(t, tv + 0.3, 0.4)), WHITE, 0.9, stroke=6, shadow=True)
    glow(fr, ex, ey, er, (90, 160, 255), 0.6, 1.8); disc(fr, 'earth', ex, ey, er)
    if not SHORT: headline(d, 'WHAT IF THE SUN DISAPPEARED?', t, -1, y=110, sz=84, col=WHITE)
    s = back(prog(t, ev(1, 'eight') - 0.3, 0.45))
    txt(d, '8 MIN 20 SEC', 760, 860, 120 * s, YEL, stroke=7, shadow=True)
    pill(d, "YOU WOULDN'T NOTICE", 760, 720, 40, ORANGE, DARK, back(prog(t, ev(1, 'notice') - 0.3, 0.4)))
def s1(fr, d, t):   # light travel
    t0 = ST[1]; sx, sy, sr = 120, 480, 260; ex, ey, er = 1690, 480, 60
    sun(fr, sx, sy, sr, 1, t); glow(fr, ex, ey, er, (90, 160, 255), 0.5, 1.8); disc(fr, 'earth', ex, ey, er)
    u = clamp((t - t0 - 0.4) / (D[2] - 0.2))
    px = sx + sr + (ex - er - sx - sr) * u
    for k in range(18):
        x = px - k * 16
        if x > sx + sr: d.ellipse([P(x - 9 + k * 0.4), P(sy - 9 + k * 0.4), P(x + 9 - k * 0.4), P(sy + 9 - k * 0.4)], fill=(255, 230, 120, int(255 * (1 - k / 18))))
    glow(fr, px, sy, 18, (255, 230, 120), 0.8, 2.5)
    A = int(255 * prog(t, t0 + 0.3, 0.4)); y = 700
    d.line([(P(sx + sr), P(y)), (P(ex - er), P(y))], fill=WHITE + (A,), width=P(4))
    for x in (sx + sr, ex - er): d.line([(P(x), P(y - 20)), (P(x), P(y + 20))], fill=WHITE + (A,), width=P(4))
    txt(d, '150,000,000 KM', (sx + sr + ex - er) / 2, y + 60, 54 * back(prog(t, ev(2, 'hundred') - 0.3, 0.4)), WHITE, stroke=4, shadow=True)
    txt(d, 'LIGHT: 300,000 KM PER SECOND', (sx + sr + ex - er) / 2, y - 60, 34, CYAN, A / 255, stroke=3)
    hud(d, 'LIGHT TRAVEL TIME', clock(500 * u)[3:], prog(t, t0 + 0.2, 0.3))
    headline(d, 'SUNLIGHT IS 8 MINUTES OLD', t, t0 + 0.1, sz=72)
def s2(fr, d, t):   # nobody notices
    t0 = ST[2]; lt = t - t0
    glow(fr, 960, 520, 360, (80, 150, 255), 0.5, 1.6)
    disc(fr, 'earth', 960, 520, 360 + 25 * eio(clamp(lt / 7)))
    hud(d, 'SINCE THE SUN VANISHED', clock(lt / (ST[3] - t0) * 470), 1, ORANGE)
    headline(d, 'LIFE GOES ON... FOR NOW', t, t0 + 0.1, sz=72)
    s = back(prog(t, ev(3, 'bright') - 0.3, 0.4))
    pill(d, 'SKY STILL BRIGHT', 330, 520, 40, YEL, DARK, s); pill(d, 'NOBODY NOTICES', 1590, 520, 40, WHITE, DARK, back(prog(t, ev(3, 'nothing') - 0.3, 0.4)))
def s3(fr, d, t):   # gravity also delayed
    t0 = ST[3]; lt = t - t0
    cam = Cam((0, 900 - 120 * eio(clamp(lt / 10)), -1600), pitch=-0.52 + 0.06 * eio(clamp(lt / 10)), f=1100)
    t5e = T[5] + D[5]; w = clamp((t - (t0 + 0.6)) / (t5e - t0 - 0.6))
    wr = 30 + 640 * w; flat = clamp((wr - 600) / 60)
    grid3d(d, cam, dip=320 * (1 - flat), wave=(wr, 60 * (1 - flat)) if w > 0 else None, a=0.9)
    ang = 0.9 + lt * 0.18; R = 600
    th = np.linspace(0, 2 * math.pi, 120); pts = np.stack([R * np.cos(th), np.zeros_like(th) - 260 * (1 - flat) * np.exp(-(R / 260) ** 2), R * np.sin(th)], -1)
    x, y, z = cam.proj(pts); d.line([(P(x[i]), P(y[i])) for i in range(len(th))], fill=(255, 255, 255, 90), width=P(3))
    ep = np.array([R * math.cos(ang), 0, R * math.sin(ang)]); x, y, z = cam.proj(ep[None]); x, y = float(x[0]), float(y[0])
    sc = 1100 / float(z[0]); glow(fr, x, y, 80 * sc, (90, 160, 255), 0.6, 1.8); disc(fr, 'earth', x, y, 80 * sc)
    cx, cy, _ = cam.proj(np.array([[0, -320 * (1 - flat), 0]])); cx, cy = float(cx[0]), float(cy[0])
    for k in range(24):
        a0 = k * 15 + lt * 20; d.arc([P(cx - 70), P(cy - 30), P(cx + 70), P(cy + 30)], a0, a0 + 7, fill=(255, 200, 120, 200), width=P(3))
    txt(d, 'EMPTY POINT', cx, cy - 70, 32, ORANGE, prog(t, ev(5, 'empty') - 0.3, 0.3), stroke=3)
    hud(d, 'SINCE THE SUN VANISHED', clock(470 + 29 * clamp(lt / (ST[4] - t0))), 1, ORANGE)
    headline(d, 'GRAVITY ALSO MOVES AT LIGHT SPEED', t, t0 + 0.1, sz=64)
    pill(d, 'CHANGE IN GRAVITY → COMING AT SPEED OF LIGHT', 960, 265, 30, CYAN, DARK, back(prog(t, ev(4, 'changes') - 0.3, 0.4)))
def s4(fr, d, t):   # lights out
    t0 = ST[4]; off = prog(t, ev(6, 'out') - 0.1, 0.25)
    flash = (1 - off) if off > 0 else 0
    disc(fr, 'earth', 760, 575, 310)
    if off > 0: d.ellipse([P(760 - 312), P(575 - 312), P(760 + 312), P(575 + 312)], fill=(0, 0, 8, int(225 * off)))
    mo = 1 - prog(t, ev(7, 'disappears') - 0.1, 1.2)
    disc(fr, 'moon', 1500, 330, 110, mo)
    if mo < 1 and mo > 0: txt(d, 'MOON', 1500, 480, 34, GRAY, mo, stroke=3)
    if off > 0: d.rectangle([0, 0, W, H], fill=(0, 0, 0, int(110 * off)))
    if flash > 0: d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(160 * flash)))
    hud(d, 'SINCE THE SUN VANISHED', 'T+ 00:08:20', 1, RED)
    headline(d, 'LIGHTS OUT', t, ev(6, 'out') - 0.1, sz=90, col=RED)
    pill(d, 'MOONLIGHT = REFLECTED SUNLIGHT', 1390, 620, 32, WHITE, DARK, back(prog(t, ev(7, 'reflected') - 0.3, 0.4)))
def s5(fr, d, t):   # planets fade from the sky
    t0 = ST[5]; lt = t - t0
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, 120))
    starfield(d, lt + 10, speed=40, a=0.9)
    fade = 1 - prog(t, ev(8, 'fade') - 0.1, 1.5)
    for nm, x, y, r, col in [('VENUS', 520, 420, 22, (255, 250, 230)), ('MARS', 1000, 560, 16, (255, 110, 70)), ('JUPITER', 1420, 380, 20, (255, 225, 180))]:
        a = prog(t, t0 + 0.3, 0.4) * fade
        if a > 0:
            glow(fr, x, y, r, col, a, 3.0); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=col + (int(255 * a),))
            txt(d, nm, x, y + 55, 34, col, a, stroke=3)
    headline(d, 'ONLY THE STARS REMAIN', t, ev(8, 'only') - 0.3, sz=72)
    hud(d, 'SINCE THE SUN VANISHED', 'T+ 00:08:21', 1, RED)
def s6(fr, d, t):   # solar system falls apart
    t0 = ST[6]; lt = t - t0; tf = ev(9, 'stops')
    cam = Cam((0, 1150, -1150), pitch=-0.78, f=1250)
    pl = [(170, (180, 180, 180), 14), (250, (240, 200, 130), 20), (340, None, 24), (430, (230, 100, 60), 18), (640, (220, 180, 130), 46), (820, (230, 205, 150), 40)]
    for k, (R, col, rr) in enumerate(pl):
        th = np.linspace(0, 2 * math.pi, 100); x, y, z = cam.proj(np.stack([R * np.cos(th), 0 * th, R * np.sin(th)], -1))
        d.line([(P(x[i]), P(y[i])) for i in range(100)], fill=(255, 255, 255, int(60 * (1 - 0.6 * prog(t, tf, 1.0)))), width=P(2))
        w = 0.9 / (R / 340) ** 1.5; a0 = k * 1.7
        tt = min(t, tf) - t0; ang = a0 + w * tt; p = np.array([R * math.cos(ang), 0, R * math.sin(ang)])
        if t > tf:
            v = np.array([-math.sin(ang), 0, math.cos(ang)]) * R * w; p = p + v * (t - tf) * 0.3
        x, y, z = cam.proj(p[None]); x, y = float(x[0]), float(y[0]); s = 1250 / float(z[0])
        if col is None:
            glow(fr, x, y, 34 * s, (90, 160, 255), 0.7, 2.0); disc(fr, 'earth', x, y, 34 * s)
            if t > tf:
                txt(d, '30 KM/S', x, y - 70 * s, 34, CYAN, prog(t, tf + 0.3, 0.3), stroke=3)
        else:
            d.ellipse([P(x - rr * s), P(y - rr * s), P(x + rr * s), P(y + rr * s)], fill=col + (255,))
    cx, cy, _ = cam.proj(np.zeros((1, 3))); cx, cy = float(cx[0]), float(cy[0])
    for k in range(24):
        a0 = k * 15 + lt * 20; d.arc([P(cx - 60), P(cy - 30), P(cx + 60), P(cy + 30)], a0, a0 + 7, fill=(255, 200, 120, 160), width=P(3))
    t10 = T[10] - 0.2
    if t < t10: headline(d, 'EARTH FLIES OFF IN A STRAIGHT LINE', t, t0 + 0.1, sz=62)
    else: headline(d, 'THE SOLAR SYSTEM FALLS APART', t, t10, sz=70, col=ORANGE)
    pill(d, '≈ 2.6 MILLION KM EVERY DAY', 960, 960 - 70, 34, CYAN, DARK, back(prog(t, ev(9, 'thirty') + 0.4, 0.4)) * (1 - prog(t, t10, 0.3)))
def thermo(d, x, y, tc, a=1.0):
    """tc in C: maps +20..-80 to fill"""
    A = int(255 * a); h = 430; f = clamp((tc + 80) / 100)
    d.rounded_rectangle([P(x - 40), P(y - h), P(x + 40), P(y)], radius=P(40), fill=(25, 30, 55, A), outline=WHITE + (A,), width=P(4))
    d.ellipse([P(x - 70), P(y - 40), P(x + 70), P(y + 100)], fill=(25, 30, 55, A), outline=WHITE + (A,), width=P(4))
    col = (255, int(80 + 120 * (1 - f)), 60) if tc > 0 else (int(120 + 100 * f), 200, 255)
    d.rounded_rectangle([P(x - 22), P(y - 20 - (h - 60) * f), P(x + 22), P(y)], radius=P(22), fill=col + (A,))
    d.ellipse([P(x - 52), P(y - 22), P(x + 52), P(y + 82)], fill=col + (A,))
    txt(d, f'{tc:+.0f} °C', x, y - h - 60, 60, col, a, stroke=4, shadow=True)
def s7(fr, d, t):   # stored heat -> week 1
    t0 = ST[7]; lt = t - t0
    tw = ev(12, 'week') - 0.3; cool = eio(prog(t, tw, D[12] * 0.8))
    tc = 15 - 32 * cool
    glow(fr, 760, 575, 310, (90, 160, 255), 0.4 * (1 - cool), 1.6)
    disc(fr, 'earth', 760, 575, 310)
    if cool > 0: d.ellipse([P(760 - 311), P(575 - 311), P(760 + 311), P(575 + 311)], fill=(210, 235, 255, int(120 * cool)))
    hp = 1 - prog(t, tw, 1.0)
    for k in range(40):
        rr = random.Random(k); ang = rr.uniform(0, 6.283); ph = (lt * rr.uniform(0.15, 0.3) + rr.random()) % 1
        r_ = 340 + 200 * ph; x, y = 760 + r_ * math.cos(ang), 575 + r_ * math.sin(ang)
        d.ellipse([P(x - 6), P(y - 6), P(x + 6), P(y + 6)], fill=(255, 140, 60, int(200 * (1 - ph) * hp * prog(t, ev(11, 'stored') - 0.4, 0.4))))
    thermo(d, 1530, 850, tc, prog(t, t0 + 0.2, 0.4))
    hud(d, 'SINCE THE SUN VANISHED', 'T+ 1 DAY' if t < tw else ('T+ 1 WEEK' if cool > 0.6 else 'T+ 4 DAYS'), 1, ICE)
    if t < tw: headline(d, 'STORED HEAT BUYS A FEW DAYS', t, t0 + 0.1, sz=66)
    else: headline(d, 'ONE WEEK: BELOW −17 °C', t, tw, sz=72, col=ICE)
    pill(d, 'OCEANS HOLD THE MOST HEAT', 760, 920 - 40, 34, ORANGE, DARK, back(prog(t, ev(11, 'oceans') - 0.3, 0.4)) * (1 - prog(t, tw, 0.3)))
def s8(fr, d, t):   # plants & food chains
    t0 = ST[8]; lt = t - t0; t14 = T[14] - 0.2
    if t < t14 + 0.6:
        photo(fr, 'forest', (0, 0, DW, DH), lt, 1.05, 1.2, 9, pan=(0.1, 0), crop=(0.0, 0.0, 0.25, 1.0))
        dk = eio(prog(t, ev(13, 'weeks') - 0.6, 2.5))
        d.rectangle([0, 0, W, H], fill=(25, 18, 10, int(80 + 150 * dk)))
        headline(d, 'PHOTOSYNTHESIS STOPS', t, t0 + 0.1, sz=80, col=GREEN)
        pill(d, 'MOST PLANTS: WEEKS', 560, 520, 44, WHITE, DARK, back(prog(t, ev(13, 'weeks') - 0.3, 0.4)))
        pill(d, 'GIANT TREES: MAYBE YEARS', 1340, 650, 44, YEL, DARK, back(prog(t, ev(13, 'giant') - 0.3, 0.4)))
        hud(d, 'SINCE THE SUN VANISHED', 'T+ WEEKS', 1, GREEN)
    if t >= t14:
        a = prog(t, t14, 0.5); d.rectangle([0, 0, W, H], fill=DEEP + (int(255 * a),))
        headline(d, 'FOOD CHAINS COLLAPSE', t, t14 + 0.1, sz=80, col=RED)
        items = [('plankton', 260), ('fish', 650), ('deer', 1040), ('wolf', 1430)]
        for k, (nm, x) in enumerate(items):
            s = back(prog(t, t14 + 0.2 + k * 0.25, 0.4))
            if nm == 'plankton':
                if s > 0.05: disc(fr, 'plankton', x, 480, 120 * s, crop=(0.05, 0.2, 0.75, 0.9))
            else: icon(fr, nm, x, 480, 220 * s)
            if k < 3: txt(d, '→', x + 195, 480, 80 * s, WHITE, stroke=4)
            xs = back(prog(t, ev(14, 'collapse') + 0.2 + k * 0.45, 0.35))
            icon(fr, 'no', x, 480, 260 * xs)
        txt(d, 'PLANKTON', 260, 660, 36, CYAN, a, stroke=3)
        hud(d, 'SINCE THE SUN VANISHED', 'T+ MONTHS', a, RED)
def s9(fr, d, t):   # one year, freezing oceans
    t0 = ST[9]; lt = t - t0; t16 = T[16] - 0.2
    photo(fr, 'ice', (0, 0, DW, DH), lt, 1.0, 1.15, 12, pan=(0.1, 0.1), crop=(0.42, 0.56, 0.95, 0.97), tint=((10, 20, 50), 0.45))
    hud(d, 'SINCE THE SUN VANISHED', 'T+ 1 YEAR', 1, ICE)
    if t < t16:
        s = back(prog(t, ev(15, 'seventy') - 0.4, 0.5))
        txt(d, '−73 °C', 960, 520, 230 * s, ICE, stroke=10, shadow=True)
        headline(d, 'AFTER ONE YEAR', t, t0 + 0.1, sz=80)
        icon(fr, 'snow', 420, 520, 160 * s); icon(fr, 'snow', 1500, 520, 160 * s)
    else:
        a = prog(t, t16, 0.4)
        ocean(fr, d, t, a, ice_th=60 + 140 * eio(prog(t, t16 + 0.4, 3.0)), heat=0)
        headline(d, 'THE OCEANS FREEZE FROM THE TOP', t, t16, sz=66, col=ICE)
        pill(d, 'ICE = A BLANKET', 1530, 330, 46, YEL, DARK, back(prog(t, ev(16, 'blanket') - 0.3, 0.4)))
def ocean(fr, d, t, a, ice_th=200, heat=0.0, x0=160, x1=1220, y0=220, y1=900):
    A = int(255 * a)
    for k in range(40):
        y = y0 + (y1 - y0) * k / 40; c = (int(20 - 15 * k / 40), int(90 - 60 * k / 40), int(170 - 100 * k / 40))
        d.rectangle([P(x0), P(y), P(x1), P(y + (y1 - y0) / 40 + 1)], fill=c + (A,))
    d.rectangle([P(x0), P(y0), P(x1), P(y0 + ice_th)], fill=(215, 238, 255, A))
    for k in range(10):
        x = x0 + 40 + k * 105; d.line([(P(x), P(y0 + ice_th * 0.3)), (P(x + 40), P(y0 + ice_th * 0.8))], fill=(160, 200, 240, A), width=P(3))
    d.rectangle([P(x0), P(y1), P(x1), P(y1 + 40)], fill=(70, 50, 40, A))
    txt(d, 'ICE', x0 + 90, y0 + ice_th / 2, 40, (40, 80, 140), a, stroke=0)
    txt(d, 'LIQUID WATER', (x0 + x1) / 2, (y0 + ice_th + y1) / 2, 50, WHITE, a * prog(t, ST[9] + 0.8, 0.5), stroke=3)
    if heat > 0:
        for k in range(9):
            x = x0 + 70 + k * 120; ph = (t * 0.5 + k * 0.37) % 1.0; y = y1 - 20 - 260 * ph
            d.polygon([(P(x), P(y - 26)), (P(x - 16), P(y)), (P(x + 16), P(y))], fill=(255, 120, 40, int(230 * heat * (1 - ph))))
        txt(d, "HEAT FROM EARTH'S CORE", (x0 + x1) / 2, y1 + 20, 30, ORANGE, heat, stroke=3)
def s10(fr, d, t):  # liquid under ice, vents
    t0 = ST[10]; t18 = T[18] - 0.2
    photo(fr, 'ice', (0, 0, DW, DH), t - ST[9], 1.0, 1.15, 12, pan=(0.1, 0.1), crop=(0.42, 0.56, 0.95, 0.97), tint=((10, 20, 50), 0.7))
    ocean(fr, d, t, 1, ice_th=200, heat=prog(t, ev(17, 'core') - 0.8, 0.5))
    hud(d, 'SINCE THE SUN VANISHED', 'T+ YEARS', 1, ICE)
    if t < t18:
        headline(d, 'DEEP WATER STAYS LIQUID', t, t0 + 0.1, sz=70, col=CYAN)
        pill(d, 'FOR A VERY LONG TIME', 1560, 520, 40, WHITE, DARK, back(prog(t, ev(17, 'long') - 0.3, 0.4)))
    else:
        headline(d, 'LIFE AT THE VENTS', t, t18, sz=80, col=GREEN)
        a = back(prog(t, t18 + 0.2, 0.5))
        if a > 0.05:
            x0, y0 = 1270, 230; w, h = 600 * min(1, a), 560 * min(1, a)
            photo(fr, 'vents', (x0, y0, x0 + w, y0 + h), t - t18, 1.0, 1.1, 8, crop=(0.08, 0.38, 0.92, 0.6), radius=24, border=(120, 255, 200, 255))
            txt(d, 'HYDROTHERMAL VENTS (ILLUSTRATION)', x0 + 300, y0 + 600, 22, GRAY, min(1, a), stroke=2)
        for k in range(6):
            s = back(prog(t, ev(18, 'microbes') - 0.3 + k * 0.1, 0.4))
            icon(fr, 'microbe', 300 + k * 150 + 10 * math.sin(t * 3 + k), 800 + 12 * math.cos(t * 4 + k), 70 * s)
        pill(d, 'CHEMICAL ENERGY, NOT SUNLIGHT', 690, 690, 36, GREEN, DARK, back(prog(t, ev(18, 'chemical') - 0.3, 0.4)))
def s11(fr, d, t):  # humans
    t0 = ST[11]; lt = t - t0; t21 = T[21] - 0.2
    photo(fr, 'iceland', (0, 0, DW, DH), lt, 1.05, 1.25, 16, pan=(0.1, 0.05), tint=((5, 10, 30), 0.55))
    hud(d, 'SINCE THE SUN VANISHED', 'T+ YEARS', 1, ORANGE)
    headline(d, 'COULD HUMANS SURVIVE?', t, t0 + 0.1, sz=80)
    s20 = prog(t, T[20] - 0.2, 0.5)
    if s20 > 0:
        txt(d, 'ICELAND', 1380, 300, 46, WHITE, s20, stroke=4, shadow=True)
        for k in range(5):
            x = 760 + k * 120; base = 640
            for j in range(6):
                ph = (lt * 0.4 + j / 6 + k * 0.13) % 1.0; r = 18 + 50 * ph
                d.ellipse([P(x - r + 30 * ph), P(base - 260 * ph - r), P(x + r + 30 * ph), P(base - 260 * ph + r)], fill=(235, 240, 250, int(110 * (1 - ph) * s20)))
        icon(fr, 'volcano', 820, 700, 130 * back(s20))
        pill(d, 'GEOTHERMAL HEAT', 520, 820, 42, ORANGE, DARK, back(prog(t, ev(20, 'geothermal') - 0.3, 0.4)) * (1 - prog(t, t21, 0.3)))
        g = back(prog(t, ev(20, 'artificial') - 0.4, 0.4)) * (1 - prog(t, t21, 0.3))
        icon(fr, 'sprout', 1300, 760, 130 * g); icon(fr, 'bulb', 1430, 690, 110 * g)
        pill(d, 'FOOD UNDER LAMPS', 1370, 870, 38, YEL, DARK, g)
    if t >= t21:
        a = prog(t, t21, 0.4); d.rectangle([0, 0, W, H], fill=DEEP + (int(180 * a),))
        for k, (ic, lab, x) in enumerate([('pick', 'DEEP SHELTERS', 600), ('ship', 'NUCLEAR SUBMARINES', 1320)]):
            s = back(prog(t, t21 + 0.2 + k * 0.6, 0.4)); icon(fr, ic, x, 480, 230 * s)
            txt(d, lab, x, 670, 46 * s, WHITE, stroke=4, shadow=True)
        icon(fr, 'atom', 1480, 380, 100 * back(prog(t, ev(21, 'nuclear') - 0.2, 0.4)))
def s12(fr, d, t):  # rogue planet
    t0 = ST[12]; lt = t - t0
    starfield(d, lt, speed=500, a=1.0)
    x = 960 + 80 * math.sin(lt * 0.3); y = 500 + 30 * math.sin(lt * 0.5)
    disc(fr, 'earth', x, y, 220 - 40 * eio(clamp(lt / 12)))
    d.ellipse([P(x - 222), P(y - 222), P(x + 222), P(y + 222)], fill=(225, 240, 255, 150))
    d.ellipse([P(x - 222), P(y - 222), P(x + 222), P(y + 222)], outline=(200, 230, 255, 200), width=P(4))
    hud(d, 'SINCE THE SUN VANISHED', 'T+ MILLIONS OF YEARS', 1, ICE)
    headline(d, 'A FROZEN ROGUE PLANET', t, t0 + 0.1, sz=80, col=ICE)
    b = prog(t, ev(22, 'billions') - 0.4, 1.2)
    if b > 0:
        rr = random.Random(9)
        for k in range(int(140 * b)):
            px, py = rr.uniform(60, 1860), rr.uniform(220, 900); r = rr.uniform(3, 9)
            if abs(px - x) < 260 and abs(py - y) < 260: continue
            d.ellipse([P(px - r), P(py - r), P(px + r), P(py + r)], fill=(150, 170, 210, 220), outline=(220, 230, 255, 255), width=P(1))
        pill(d, 'BILLIONS IN OUR GALAXY?', 960, 860, 40, YEL, DARK, back(prog(t, ev(22, 'billions') - 0.2, 0.4)))
def s13(fr, d, t):  # good news / red giant
    t0 = ST[13]; t24 = T[24] - 0.2
    g = prog(t, ev(24, 'swell') - 0.4, 2.0)
    r = 260 * back(prog(t, t0 + 0.1, 0.6)) * (1 + 0.8 * eio(g))
    sun(fr, 960, 470, r, 1, t, red=eio(g))
    if t < t24:
        headline(d, 'GOOD NEWS: IT CAN’T HAPPEN', t, t0 + 0.1, sz=74, col=GREEN)
        s = back(prog(t, ev(23, 'physics') - 0.4, 0.4))
        if s > 0:
            d.rounded_rectangle([P(1250), P(600), P(1800), P(740)], radius=P(16), outline=RED + (int(255 * min(1, s)),), width=P(8))
            txt(d, 'IMPOSSIBLE', 1525, 670, 76 * s, RED, stroke=3)
    else:
        headline(d, '5 BILLION YEARS LEFT', t, t24, sz=80, col=YEL)
        a = prog(t, t24, 0.4); A = int(255 * a); y = 880
        d.line([(P(260), P(y)), (P(1660), P(y))], fill=WHITE + (A,), width=P(6))
        m = eio(prog(t, ev(24, 'five') - 0.3, 3.0)); mx = 260 + 1400 * m
        d.ellipse([P(mx - 18), P(y - 18), P(mx + 18), P(y + 18)], fill=YEL + (A,))
        txt(d, 'NOW', 260, y - 50, 34, WHITE, a, stroke=3); txt(d, '+5 BILLION YEARS', 1660, y - 50, 34, YEL, a, stroke=3, anchor='rm')
        txt(d, 'RED GIANT', 1500, 470, 56 * back(prog(t, ev(24, 'giant') - 0.3, 0.4)), (255, 90, 60), stroke=5, shadow=True)
def s14(fr, d, t):  # outro
    t0 = ST[14]; lt = t - t0
    photo(fr, 'issearth', (0, 0, DW, DH), lt, 1.0, 1.15, 14, pan=(0.05, 0), crop=(0.0, 0.25, 1.0, 0.85))
    if t < SPEECH_END:
        headline(d, 'THAT LIGHT LEFT THE SUN', t, t0 + 0.1, sz=70)
        headline(d, '~8 MINUTES AGO', t, ev(25, 'eight') - 0.3, y=265, sz=70, col=YEL)
    o = prog(t, SPEECH_END - 0.2, 0.5)
    if o > 0:
        d.rectangle([0, 0, W, H], fill=DEEP + (int(200 * o),))
        logo(fr, 'mark', 960, 380, 260 * back(prog(t, SPEECH_END, 0.5)))
        logo(fr, 'word', 960, 600, 700 * back(prog(t, SPEECH_END + 0.3, 0.5)))
        s = back(prog(t, SPEECH_END + 0.7, 0.45)) * (1 + 0.04 * math.sin(t * 6))
        pill(d, cta_word() + ' FOR MORE', 960, 760, 54, cta_col(), WHITE, s)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
frame = make_frame(SCENES, ST, build_subs(EN, T, D), no_sub_after=SPEECH_END)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 1) for x in ST])
    else: cli(frame, TOTAL, HERE)
