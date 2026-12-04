"""LogicCoreLab EN short - Why you can't hum with your nose pinched (airflow needed for phonation; /m/ exits via the nose).
Interactive hook ('try this right now'). 4K vertical. python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('pinch', '1f90f'), ('nose', '1f443'), ('note', '1f3b5'), ('share', '1f4f2'), ('zip', '1f910'), ('q', '2753'), ('wow', '1f62e')]:
    load_icon(name, code)

EN = {1: "Try this right now: pinch your nose shut and try to hum. You can't, can you?",
      2: "Most people get about one second of sound, and then... nothing.",
      3: "Here's why. When you hum, your mouth is closed, so the air has only one way out: your nose.",
      4: "To make sound, your vocal cords need air flowing past them, so they can vibrate.",
      5: "Pinch your nose, and the air gets trapped. Pressure builds up, the airflow stops, and so does the sound.",
      6: "Now keep pinching and open your mouth. Aaah. Works perfectly, because the air has a way out again.",
      7: "Send this to a friend and watch them try. Follow LogicCoreLab."}
SUB = dict(EN)
SUB[3] = "Here's why. When you hum, your mouth is closed,|so the air has only one way out: your nose."
SUB[5] = "Pinch your nose, and the air gets trapped. Pressure builds up,|the airflow stops, and so does the sound."
SUB[6] = "Now keep pinching and open your mouth. \"Aaah.\"|Works perfectly, because the air has a way out again."
SUB[7] = "Send this to a friend and watch them try.|Follow LogicCoreLab!"
SCN_S = [[1], [2], [3], [4], [5], [6], [7]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), end_pad=CTA_LEN + 0.2)
CTA_AT = T[7] + D[7] + 0.45
AIR = (125, 211, 252); SKIN = (240, 190, 150); SKIN2 = (205, 150, 115); CORD = (251, 113, 133)

# side-profile head (facing right). returns key points
def head(d, cx, cy, s, a=1.0, mouth_open=0.0):
    A = int(255 * a); k = s / 400
    d.ellipse([P(cx - 210 * k), P(cy - 260 * k), P(cx + 170 * k), P(cy + 120 * k)], fill=SKIN + (A,))
    d.rounded_rectangle([P(cx - 70 * k), P(cy + 60 * k), P(cx + 60 * k), P(cy + 330 * k)], radius=P(30 * k), fill=SKIN + (A,))
    d.polygon([(P(cx + 60 * k), P(cy - 20 * k)), (P(cx + 230 * k), P(cy + 10 * k)), (P(cx + 230 * k), P(cy + 150 * k)), (P(cx + 40 * k), P(cy + 180 * k))], fill=SKIN + (A,))
    d.polygon([(P(cx + 165 * k), P(cy - 70 * k)), (P(cx + 265 * k), P(cy + 20 * k)), (P(cx + 175 * k), P(cy + 35 * k))], fill=SKIN2 + (A,))
    d.ellipse([P(cx + 70 * k), P(cy - 120 * k), P(cx + 110 * k), P(cy - 80 * k)], fill=(30, 30, 40, A))
    my = cy + 95 * k; mo = 45 * k * mouth_open
    d.ellipse([P(cx + 160 * k), P(my - 6 * k - mo), P(cx + 232 * k), P(my + 6 * k + mo)], fill=(120, 40, 50, A))
    return {'nostril': (cx + 225 * k, cy + 30 * k), 'mouth': (cx + 232 * k, my), 'cords': (cx - 5 * k, cy + 230 * k), 'k': k}
def airway(d, kp, t, flow, mouth=False, a=1.0):
    """animated dots travelling from vocal cords up to nostril (or mouth)"""
    k = kp['k']; cx, cy = kp['cords']; nx, ny = kp['mouth'] if mouth else kp['nostril']
    path = [(cx, cy), (cx + 10 * k, cy - 150 * k), (cx + 120 * k, cy - 210 * k if not mouth else cy - 150 * k), (nx, ny)]
    for i in range(len(path) - 1):
        d.line([(P(path[i][0]), P(path[i][1])), (P(path[i + 1][0]), P(path[i + 1][1]))], fill=(150, 60, 70, int(160 * a)), width=P(26 * k))
    if flow <= 0: return
    for j in range(10):
        u = (t * 0.9 * flow + j / 10) % 1.0
        seg = min(2, int(u * 3)); f = u * 3 - seg
        x = path[seg][0] + (path[seg + 1][0] - path[seg][0]) * f; y = path[seg][1] + (path[seg + 1][1] - path[seg][1]) * f
        r = 9 * k * 2; d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=AIR + (int(230 * a * min(1, flow)),))
    for j in range(4):
        u = (t * 1.2 + j / 4) % 1.0; x = nx + 140 * k * u; y = ny + 20 * k * math.sin(j)
        r = 10 * k * 2 * (1 - u); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=AIR + (int(200 * a * flow * (1 - u)),))
def waves(d, x, y, t, amp, a=1.0, col=YEL):
    if amp <= 0: return
    for j in range(3):
        r = 40 + 45 * j + 20 * ((t * 3) % 1.0)
        d.arc([P(x - r), P(y - r), P(x + r), P(y + r)], -40, 40, fill=col + (int(255 * a * amp * (1 - j * 0.25)),), width=P(8))
def cords(d, x, y, sz, t, vib, a=1.0):
    A = int(255 * a); g = 6 + 10 * vib * abs(math.sin(t * 40))
    for sgn in (-1, 1):
        d.polygon([(P(x - sz), P(y + sgn * (g + 10))), (P(x + sz), P(y + sgn * (g + 10))), (P(x + sz * 0.9), P(y + sgn * (g + sz * 0.6))), (P(x - sz * 0.9), P(y + sgn * (g + sz * 0.6)))], fill=CORD + (A,))
    d.ellipse([P(x - sz * 1.2), P(y - sz * 0.9), P(x + sz * 1.2), P(y + sz * 0.9)], outline=(200, 120, 130, A), width=P(6))
def s1(fr, d, t):
    title(d, ['YOU CAN\'T DO THIS', 'TRY IT NOW'], t, sz=74, colors=[WHITE, YEL])
    icon(fr, 'nose', 540, 780, 300 * (1 + 0.03 * math.sin(t * 3)))
    s = back(prog(t, ev(1, 'pinch') - 0.3, 0.4))
    icon(fr, 'pinch', 540 + 160 * (1 - eo(prog(t, ev(1, 'pinch') - 0.3, 0.5))), 760, 220 * s)
    h = prog(t, ev(1, 'hum') - 0.3, 0.3)
    if h > 0:
        icon(fr, 'note', 820, 600 + 20 * math.sin(t * 5), 120 * back(h))
        d.line([(P(740), P(520)), (P(900), P(680))], fill=RED + (255,), width=P(14)) if prog(t, ev(1, "can't") - 0.3, 0.2) > 0 else None
        if prog(t, ev(1, "can't") - 0.3, 0.2) > 0: d.line([(P(900), P(520)), (P(740), P(680))], fill=RED + (255,), width=P(14))
    pill(d, 'PINCH YOUR NOSE + HUM', 540, 1120, 50, YEL, DARK, back(prog(t, ev(1, 'hum') - 0.2, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
def s2(fr, d, t):
    title(d, ['1 SECOND...', 'THEN SILENCE'], t, t0=ST[1] + 0.05, colors=[YEL, WHITE])
    a = prog(t, ST[1] + 0.1, 0.3); x0, x1, y = 120, 960, 860
    d.line([(P(x0), P(y)), (P(x1), P(y))], fill=(255, 255, 255, int(70 * a)), width=P(3))
    p = eo(prog(t, ST[1] + 0.2, 2.4)); xe = x0 + (x1 - x0) * p; cut = x0 + (x1 - x0) * 0.3
    pts = []
    for i in range(160):
        x = x0 + (x1 - x0) * i / 159
        if x > xe: break
        amp = 150 * (1 if x < cut else max(0, 1 - (x - cut) / 40)) * (0.6 + 0.4 * math.sin(i * 0.31))
        pts.append((P(x), P(y + amp * math.sin(i * 1.7))))
    if len(pts) > 1: d.line(pts, fill=YEL + (int(255 * a),), width=P(6))
    txt(d, '"MMMM—"', (x0 + cut) / 2, 650, 54, YEL, prog(t, ST[1] + 0.3, 0.3), stroke=4)
    s = back(prog(t, ev(2, 'nothing') - 0.3, 0.4)); txt(d, '...NOTHING', 700, 650, 54 * s, GRAY, stroke=4)
    icon(fr, 'wow', 540, 1150, 150 * back(prog(t, ev(2, 'nothing'), 0.4)))
def s3(fr, d, t):
    title(d, ['ONLY ONE', 'WAY OUT'], t, t0=ST[2] + 0.05, colors=[WHITE, AIR])
    kp = head(d, 470, 760, 420, back(prog(t, ST[2] + 0.1, 0.4)) if t < ST[2] + 0.5 else 1)
    airway(d, kp, t, prog(t, ev(3, 'air') - 0.3, 0.4))
    s = prog(t, ev(3, 'closed') - 0.3, 0.3)
    if s > 0:
        mx, my = kp['mouth']; d.line([(P(mx - 20), P(my - 40)), (P(mx + 40), P(my + 20))], fill=RED + (255,), width=P(10)); d.line([(P(mx + 40), P(my - 40)), (P(mx - 20), P(my + 20))], fill=RED + (255,), width=P(10))
        pill(d, 'MOUTH CLOSED', 760, 1080, 40, RED, DARK, back(s))
    pill(d, 'AIR EXITS THE NOSE', 540, 1200, 46, AIR, DARK, back(prog(t, ev(3, 'nose') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['VOCAL CORDS', 'NEED AIRFLOW'], t, t0=ST[3] + 0.05, colors=[CORD, AIR])
    fl = prog(t, ev(4, 'flowing') - 0.4, 0.4)
    cords(d, 540, 800, 170, t, fl, prog(t, ST[3] + 0.1, 0.3))
    for j in range(8):
        u = (t * 1.1 + j / 8) % 1.0; y = 1080 - 560 * u; x = 540 + 40 * math.sin(j * 2)
        d.ellipse([P(x - 12), P(y - 12), P(x + 12), P(y + 12)], fill=AIR + (int(230 * fl * (1 - abs(u - 0.5) * 1.4)),))
    waves(d, 760, 800, t, prog(t, ev(4, 'vibrate') - 0.3, 0.3))
    pill(d, 'AIR → VIBRATION → SOUND', 540, 1180, 44, YEL, DARK, back(prog(t, ev(4, 'vibrate') - 0.2, 0.4)))
def s5(fr, d, t):
    title(d, ['PINCH =', 'NO EXIT'], t, t0=ST[4] + 0.05, colors=[WHITE, RED])
    kp = head(d, 470, 760, 420)
    pt = ev(5, 'pinch') - 0.3; pr = prog(t, ev(5, 'pressure') - 0.3, 1.6); st = prog(t, ev(5, 'stops') - 0.3, 0.4)
    airway(d, kp, t, 1 - st)
    nx, ny = kp['nostril']
    icon(fr, 'pinch', nx + 60 * (1 - eo(prog(t, pt, 0.4))), ny - 10, 160 * back(prog(t, pt, 0.4)))
    if pr > 0:
        cx, cy = kp['cords']; r = 50 + 60 * eo(pr)
        d.ellipse([P(cx + 60 - r), P(cy - 150 - r), P(cx + 60 + r), P(cy - 150 + r)], fill=RED + (int(70 * pr),), outline=RED + (int(200 * pr),), width=P(5))
        txt(d, 'PRESSURE ↑', 790, 1060, 50 * back(pr), RED, stroke=4, shadow=True)
    w = 1 - prog(t, ev(5, 'sound') - 0.3, 0.3)
    waves(d, kp['cords'][0] - 90, kp['cords'][1] - 40, t, w * prog(t, ST[4] + 0.1, 0.3))
    pill(d, 'NO AIRFLOW = NO SOUND', 540, 1200, 46, RED, DARK, back(prog(t, ev(5, 'sound') - 0.3, 0.4)))
def s6(fr, d, t):
    title(d, ['OPEN YOUR', 'MOUTH'], t, t0=ST[5] + 0.05, colors=[WHITE, GREEN])
    mo = eo(prog(t, ev(6, 'open') - 0.3, 0.4))
    kp = head(d, 470, 760, 420, 1.0, mo)
    nx, ny = kp['nostril']; icon(fr, 'pinch', nx, ny - 10, 160)
    airway(d, kp, t, mo, mouth=True)
    s = prog(t, ev(6, 'aaah') - 0.4, 0.3)
    mx, my = kp['mouth']; waves(d, mx + 40, my, t, s, col=GREEN)
    txt(d, '"AAAH!"', 840, 1000, 80 * back(s), GREEN, stroke=6, shadow=True)
    pill(d, 'AIR HAS AN EXIT AGAIN', 540, 1200, 46, GREEN, DARK, back(prog(t, ev(6, 'way') - 0.3, 0.4)))
def s7(fr, d, t):
    s = back(prog(t, ST[6] + 0.1, 0.4)); icon(fr, 'share', 540, 720, 300 * s * (1 + 0.04 * math.sin(t * 4)))
    icon(fr, 'pinch', 800, 560, 130 * back(prog(t, ev(7, 'friend') - 0.3, 0.4)))
    txt(d, 'SEND THIS', 540, 980, 88 * back(prog(t, ev(7, 'send') - 0.3, 0.4)), YEL, stroke=6, shadow=True)
    txt(d, 'TO A FRIEND', 540, 1080, 70 * back(prog(t, ev(7, 'friend') - 0.3, 0.4)), WHITE, stroke=6, shadow=True)

frame = make_frame([s1, s2, s3, s4, s5, s6, s7], ST, fade_in={1, 2, 3, 4, 5, 6}, subs=subs_from(EN, SUB, T, D, lang='en'), cta_at=CTA_AT)
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST], 'cta', round(CTA_AT, 2))
    else: cli(frame, TOTAL, HERE)
