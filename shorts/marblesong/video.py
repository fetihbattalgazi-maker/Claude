"""LogicCoreLab ASMR short - Marble song: chrome marbles drop onto 8 tuned brass bars (C4..C5) and play Beethoven's
'Ode to Joy' (public domain), one marble per note, perfectly on the beat; the bar that is hit flashes and rings. Hook: 'these
marbles play a song - can you name it?', answer revealed at the end. No narration.  python3 video.py preview T.. | render"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
from sim import *
HERE = os.path.dirname(os.path.abspath(__file__))
BRASS = (222, 178, 96)
def sprite(px, base=(205, 210, 225)):
    n = px * 2; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2; Rr = px / 2
    d.ellipse([c - Rr + px * 0.1, c - Rr + px * 0.2, c + Rr + px * 0.1, c + Rr + px * 0.2], fill=(0, 0, 0, 80))
    for i in range(34, 0, -1):
        f = i / 34; rr = Rr * f; o = -Rr * 0.38 * (1 - f); sh = 0.32 + 0.68 * (1 - f) ** 0.8
        cc = tuple(min(255, int(base[k] * sh + 255 * max(0, (1 - f) - 0.8) * 3)) for k in range(3))
        d.ellipse([c + o - rr, c + o - rr, c + o + rr, c + o + rr], fill=cc + (255,))
    return im
BALL = sprite(P(2 * R))
BGI = None
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=(int(13 + 9 * f), int(12 + 7 * f), int(17 + 12 * f)))
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W // 8 * 0.0, H // 8 * 0.3, W // 8 * 1.0, H // 8 * 0.8], fill=(255, 220, 160, 30))
    g = g.filter(ImageFilter.GaussianBlur(30)).resize((W, H), Image.BILINEAR)
    bg = Image.alpha_composite(bg.convert('RGBA'), g)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(NB):   # bar posts + rail
        x, y = bar_pos(i)
        for s in (-1, 1): d.rectangle([P(x + s * BW * 0.32 - 3), P(y + BH / 2), P(x + s * BW * 0.32 + 3), P(y + BH / 2 + 34)], fill=(120, 120, 135, 255))
    d.line([(P(bar_pos(0)[0] - 70), P(bar_pos(0)[1] + 50 + 70 * 84 / 118)), (P(bar_pos(NB - 1)[0] + 70), P(bar_pos(NB - 1)[1] + 50 - 70 * 84 / 118))], fill=(90, 90, 105, 255), width=P(10))
    return Image.alpha_composite(bg, ov)
HITS = [[] for _ in range(NB)]
for th, i in EVENTS: HITS[i].append(th)
def last_hit(i, t):
    best = None
    for th in HITS[i]:
        if th <= t: best = th
        else: break
    return best
def frame(t):
    global BGI
    if BGI is None: BGI = make_bg()
    fr = BGI.copy(); d = ImageDraw.Draw(fr, 'RGBA')
    for i in range(NB):
        x, y = bar_pos(i); lh = last_hit(i, t); e = math.exp(-(t - lh) / 0.35) if lh is not None else 0.0
        wob = 3.0 * e * math.sin((t - lh) * 70) if lh is not None else 0.0
        if e > 0.02:
            gl = Image.new('RGBA', (P(260), P(160)), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
            gd.ellipse([P(30), P(40), P(230), P(120)], fill=BRASS + (int(150 * e),)); gl = gl.filter(ImageFilter.GaussianBlur(P(22)))
            fr.alpha_composite(gl, (P(x - 130), P(y - 80)))
        col = tuple(int(BRASS[k] + (255 - BRASS[k]) * e * 0.8) for k in range(3))
        d.rounded_rectangle([P(x - BW / 2), P(y - BH / 2 + wob), P(x + BW / 2), P(y + BH / 2 + wob)], radius=P(8), fill=col + (255,))
        d.rounded_rectangle([P(x - BW / 2 + 6), P(y - BH / 2 + 4 + wob), P(x + BW / 2 - 6), P(y - BH / 2 + 9 + wob)], radius=P(3), fill=(255, 245, 220, 150))
        txt(d, NOTES[i][0], x, y + 76, 30, (200, 200, 215), 0.55 + 0.45 * e)
    for m in MARBLES:
        p = mpos(m, t)
        if p and p[2] > 0:
            if p[2] < 1:
                b = BALL.copy(); b.putalpha(b.getchannel('A').point(lambda v: int(v * p[2]))); fr.alpha_composite(b, (P(p[0]) - b.width // 2, P(p[1]) - b.height // 2))
            else: fr.alpha_composite(BALL, (P(p[0]) - BALL.width // 2, P(p[1]) - BALL.height // 2))
    d = ImageDraw.Draw(fr, 'RGBA'); watermark(d, fr)
    txt(d, 'THESE MARBLES', 540, 240, 80, WHITE, stroke=5, shadow=True)
    txt(d, 'PLAY A SONG', 540, 325, 66, GOLD, stroke=5, shadow=True)
    a = 1 - prog(t, END_NOTE - 0.2, 0.3)
    if a > 0: txt(d, 'Can you name it?', 540, 1600, 54, WHITE, 0.9 * a, stroke=4)
    s = back(prog(t, END_NOTE + 0.1, 0.45))
    if s > 0:
        pill(d, 'ODE TO JOY', 540, 1580, 58, GOLD, DARK, s)
        txt(d, 'Beethoven, 1824', 540, 1670, 36, GRAY, min(1, s), stroke=3)
    return fr.convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'info': print(TOTAL, len(EVENTS), END_NOTE)
    else: cli(frame, TOTAL, HERE)
