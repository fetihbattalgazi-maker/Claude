"""LogicCoreLab EN short - Your eyes see the world upside down: the eye's lens projects an inverted image on the retina,
the brain interprets it upright; inverting-goggle experiments (Stratton 1896, Kohler 1950s) show adaptation within days.
FAST LOOP FORMAT, mini subscribe pill instead of end card.  python3 video.py info|preview|render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import *
import engine as _E
HERE = os.path.dirname(os.path.abspath(__file__))
for name, code in [('eye', '1f441'), ('brain', '1f9e0'), ('glasses', '1f97d'), ('tree', '1f333'), ('face', '1f9d1')]:
    load_icon(name, code)
_E._raw['treeF'] = _E._raw['tree'].transpose(Image.FLIP_TOP_BOTTOM)

EN = {1: "Your eyes see the whole world upside down.",
      2: "The lens in your eye bends the light, so the image lands on the back of your eye flipped.",
      3: "Your brain quietly turns it the right way up. When scientists made people wear glasses that flipped everything, their brains adapted within days, and the world started to look normal again.",
      4: "So right now, you're not trusting your eyes. You're trusting your brain. Because..."}
SUB = dict(EN)
SUB[3] = "Your brain quietly turns it the right way up.|When scientists made people wear glasses that flipped everything,|their brains adapted within days, and the world started to look normal again."
SUB[4] = "So right now, you're not trusting your eyes.|You're trusting your brain. Because..."
SCN_S = [[1], [2], [3], [4]]
T, D, ST, TOTAL, ev = make_timeline(EN, SCN_S, os.path.join(HERE, 'audio'), lead=0.1, tail=0.2, end_pad=0.2)
PINK = (244, 114, 182)

def sub_pill(fr, d, t):
    s = back(prog(t, T[4] + 0.6, 0.4)) * (1 - prog(t, TOTAL - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, cta_col(), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def flip_text(fr, s, cx, cy, sz, col, ang=180):
    """text drawn rotated (upside-down hook line)"""
    f = _E.font(sz); tmp = Image.new('RGBA', (10, 10)); bb = ImageDraw.Draw(tmp).textbbox((0, 0), s, font=f, stroke_width=P(5))
    w, h = bb[2] - bb[0] + P(20), bb[3] - bb[1] + P(20)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.text((w / 2, h / 2), s, font=f, fill=col + (255,), anchor='mm', stroke_width=P(5), stroke_fill=DARK + (255,))
    im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    fr.paste(im, (P(cx) - im.width // 2, P(cy) - im.height // 2), im)
def s1(fr, d, t):
    txt(d, 'YOUR EYES SEE', 540, 260, 86, WHITE, stroke=5, shadow=True)
    flip_text(fr, 'UPSIDE DOWN', 540, 360, 92, YEL, 180 + 4 * math.sin(t * 3))
    icon(fr, 'eye', 540, 760, 360 * (1 + 0.03 * math.sin(t * 4)))
    for k, x in enumerate([200, 880]):
        icon(fr, 'treeF', x, 1060 + 10 * math.sin(t * 3 + k), 200)
    pill(d, 'THE WHOLE WORLD', 540, 1250, 46, PINK, DARK, back(prog(t, ev(1, 'whole') - 0.3, 0.4)))
def s2(fr, d, t):
    title(d, ['YOUR LENS', 'FLIPS THE IMAGE'], t, t0=ST[1] + 0.02, colors=[WHITE, CYAN])
    a = prog(t, ST[1] + 0.05, 0.3)
    ex, ey, R = 720, 820, 230
    d.ellipse([P(ex - R), P(ey - R), P(ex + R), P(ey + R)], fill=(240, 240, 250, int(255 * a)), outline=(150, 160, 200, int(255 * a)), width=P(6))
    d.arc([P(ex - R + 10), P(ey - R + 10), P(ex + R - 10), P(ey + R - 10)], -70, 70, fill=PINK + (int(255 * a),), width=P(18))
    lx = ex - R + 20
    d.ellipse([P(lx - 22), P(ey - 80), P(lx + 22), P(ey + 80)], fill=CYAN + (int(230 * a),))
    icon(fr, 'tree', 150, ey, 220 * a)
    top, bot = (150, ey - 100), (150, ey + 100); rt = ex + R - 30
    u = eo(prog(t, ev(2, 'bends') - 0.3, 1.0))
    for (sx, sy), col, ty in [(top, YEL, ey + 95), (bot, GREEN, ey - 95)]:
        mx, my = lx, ey
        if u <= 0: continue
        p1 = min(1, u * 2); d.line([(P(sx), P(sy)), (P(sx + (mx - sx) * p1), P(sy + (my - sy) * p1))], fill=col + (255,), width=P(6))
        if u > 0.5:
            p2 = (u - 0.5) * 2; d.line([(P(mx), P(my)), (P(mx + (rt - mx) * p2), P(my + (ty - my) * p2))], fill=col + (255,), width=P(6))
    fl = back(prog(t, ev(2, 'flipped') - 0.6, 0.4))
    icon(fr, 'treeF', rt - 40, ey, 160 * fl)
    txt(d, 'LENS', lx, ey + 125, 36, CYAN, a, stroke=4)
    txt(d, 'RETINA', rt - 20, ey + R + 40, 36, PINK, a, stroke=4)
    pill(d, 'IMAGE LANDS FLIPPED', 540, 1250, 46, YEL, DARK, back(prog(t, ev(2, 'flipped') - 0.3, 0.4)))
def s3(fr, d, t):
    title(d, ['YOUR BRAIN', 'FLIPS IT BACK'], t, t0=ST[2] + 0.02, colors=[WHITE, PINK])
    a = back(prog(t, ST[2] + 0.05, 0.4))
    icon(fr, 'brain', 540, 620, 240 * a)
    r = eio(prog(t, ev(3, 'turns') - 0.2, 0.8))
    tr = 'tree' if r > 0.5 else 'treeF'
    sq = abs(math.cos(math.pi * r))
    if sq > 0.05:
        im = _E._raw[tr].resize((P(220), max(2, int(P(220) * sq))), Image.LANCZOS)
        fr.paste(im, (P(540) - im.width // 2, P(900) - im.height // 2), im)
    for k in range(2):
        a0 = (t * 200 + k * 180) % 360
        d.arc([P(400), P(760), P(680), P(1040)], a0, a0 + 100, fill=CYAN + (int(220 * min(1, r * 3)),), width=P(8))
    g = back(prog(t, ev(3, 'glasses') - 0.3, 0.4))
    if g > 0:
        person(d, 200, 1110, 200, (150, 160, 190)); icon(fr, 'glasses', 200, 1060, 110 * g)
        n = 1 + int(4 * prog(t, ev(3, 'adapted') - 0.3, 1.0))
        txt(d, f'DAY {n}', 880, 1080, 56 * g, YEL, stroke=5, shadow=True)
    pill(d, 'BRAINS ADAPTED IN DAYS', 540, 1260, 44, GREEN, DARK, back(prog(t, ev(3, 'adapted') - 0.3, 0.4)))
def s4(fr, d, t):
    title(d, ['TRUST YOUR', 'BRAIN, NOT EYES'], t, t0=ST[3] + 0.02, colors=[WHITE, YEL])
    icon(fr, 'eye', 300, 780, 200 * back(prog(t, ST[3] + 0.05, 0.4)))
    s = prog(t, ev(4, 'eyes') - 0.3, 0.3)
    if s > 0:
        d.line([(P(200), P(680)), (P(200 + 200 * s), P(880))], fill=RED + (255,), width=P(14))
        d.line([(P(400), P(680)), (P(400 - 200 * s), P(880))], fill=RED + (255,), width=P(14))
    b = back(prog(t, ev(4, 'brain') - 0.3, 0.4))
    icon(fr, 'brain', 790, 780, 260 * b * (1 + 0.04 * math.sin(t * 6)))
    if b > 0:
        d.line([(P(720), P(980)), (P(770), P(1030)), (P(870), P(930))], fill=GREEN + (255,), width=P(16), joint='curve')
    pill(d, 'YOUR BRAIN EDITS REALITY', 540, 1180, 42, PINK, DARK, back(prog(t, ev(4, 'brain') - 0.1, 0.4)))
    sub_pill(fr, d, t)

frame = make_frame([s1, s2, s3, s4], ST, fade_in={1, 2, 3}, subs=subs_from(EN, SUB, T, D, lang='en'))
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(round(TOTAL, 2), [round(x, 2) for x in ST])
    else: cli(frame, TOTAL, HERE)
