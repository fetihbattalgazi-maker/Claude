"""Shared helpers for code-drawn news shorts: header block, subscribe pill, animated bars, falling particles."""
import math, random
from engine import *
import engine as _E
def sub_pill(d, t, t_last, total):
    s = back(prog(t, t_last + 0.6, 0.4)) * (1 - prog(t, total - 0.35, 0.3))
    if s > 0: pill(d, cta_word() + '  +1 FACT A DAY', 540, 1325, 34, (225, 48, 108) if _E.IG else (255, 0, 0), WHITE, s * (1 + 0.04 * math.sin(t * 7)))
def hbar(d, label, val_txt, x0, y, wmax, frac, col, t, t0, dur=1.0, h=70):
    """label above, rounded bar growing to frac*wmax, value text at the bar end"""
    u = eo(prog(t, t0, dur))
    if prog(t, t0 - 0.2, 0.3) <= 0: return
    txt(d, label, x0, y - h / 2 - 34, 36, WHITE, prog(t, t0 - 0.2, 0.3), anchor='lm', stroke=3)
    d.rounded_rectangle([P(x0), P(y - h / 2), P(x0 + wmax), P(y + h / 2)], radius=P(h / 2), fill=(255, 255, 255, 28))
    w = max(h, wmax * frac * u)
    d.rounded_rectangle([P(x0), P(y - h / 2), P(x0 + w), P(y + h / 2)], radius=P(h / 2), fill=col + (235,))
    if u > 0.05: txt(d, val_txt, x0 + w + 22 if frac < 0.75 else x0 + w - 22, y, 44, WHITE, u, anchor='lm' if frac < 0.75 else 'rm', stroke=4)
_rs = random.Random(11); FLAKES = [(_rs.uniform(0, 1080), _rs.uniform(0, 1920), _rs.uniform(2, 6), _rs.uniform(20, 60)) for _ in range(120)]
def snow(d, t, a=1.0, y0=380, y1=1420):
    for x, y, r, v in FLAKES:
        yy = y0 + (y + v * t * 2) % (y1 - y0); xx = x + 14 * math.sin(t + y)
        d.ellipse([P(xx - r), P(yy - r), P(xx + r), P(yy + r)], fill=(230, 245, 255, int(170 * a)))
def glow(fr, cx, cy, r, col, a=0.35):
    g = Image.new('RGBA', (P(2 * r) // 4, P(2 * r) // 4), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([g.width * 0.2, g.height * 0.2, g.width * 0.8, g.height * 0.8], fill=col + (int(255 * a),))
    g = g.filter(ImageFilter.GaussianBlur(g.width / 8)).resize((P(2 * r), P(2 * r)), Image.BILINEAR)
    fr.paste(g, (P(cx - r), P(cy - r)), g)
