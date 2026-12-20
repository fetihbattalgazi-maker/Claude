"""LogicCoreLab shorts engine: 4K vertical (2160x3840) frame renderer with brand look,
animated Turkish subtitles and parallel chunked encoding. Design coordinates are 1080x1920."""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2; W, H = 1080 * S, 1920 * S; FPS = 30
FONT = os.path.join(HERE, 'assets', 'Montserrat-ExtraBold.ttf')
BG1 = (9, 13, 34); BG2 = (24, 30, 72)
CYAN = (34, 211, 238); YEL = (250, 204, 21); ROSE = (214, 40, 80); GOLD = (245, 184, 64)
WHITE = (255, 255, 255); RED = (239, 68, 68); GREEN = (74, 222, 128); DARK = (18, 16, 40); GRAY = (148, 156, 180)
PEOPLE = [(56, 189, 248), (250, 204, 21), (244, 114, 182), (74, 222, 128), (167, 139, 250), (251, 146, 60)]

_fc = {}
def font(sz):
    k = max(2, int(sz * S))
    if k not in _fc: _fc[k] = ImageFont.truetype(FONT, k)
    return _fc[k]
def P(v): return int(round(v * S))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, t0, dur): return clamp((t - t0) / dur) if dur > 0 else float(t >= t0)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 3 * x * x - 2 * x * x * x
def back(x):
    x = clamp(x)
    if x <= 0: return 0.0
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def pulse(t, f=1.4): return 0.65 + 0.35 * math.sin(2 * math.pi * f * t)

# ---------- icons (Twemoji, CC-BY 4.0) ----------
_raw, _ic = {}, {}
def load_icon(name, code): _raw[name] = Image.open(os.path.join(HERE, 'assets', f'{code}.png')).convert('RGBA')
def icon(fr, name, cx, cy, size, alpha=1.0):
    px = int(size * S)
    if px < 4 or alpha <= 0: return
    key = (name, px)
    if key not in _ic:
        if len(_ic) > 400: _ic.clear()
        _ic[key] = _raw[name].resize((px, px), Image.LANCZOS)
    im = _ic[key]; m = im.getchannel('A')
    if alpha < 1: m = m.point(lambda v: int(v * alpha))
    fr.paste(im, (P(cx) - px // 2, P(cy) - px // 2), m)

# ---------- background ----------
def make_bg():
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(0, H, 4):
        f = y / H; d.rectangle([0, y, W, y + 4], fill=tuple(int(BG1[k] * (1 - f) + BG2[k] * f) for k in range(3)))
    g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([W // 8 * 0.05, H // 8 * 0.28, W // 8 * 0.95, H // 8 * 0.68], fill=(70, 100, 255, 70))
    g = g.filter(ImageFilter.GaussianBlur(25)).resize((W, H), Image.BILINEAR)
    bg = Image.alpha_composite(bg.convert('RGBA'), g)
    d = ImageDraw.Draw(bg, 'RGBA'); st = P(60)
    for x in range(0, W, st): d.line([(x, 0), (x, H)], fill=(130, 170, 255, 16), width=2)
    for y in range(0, H, st): d.line([(0, y), (W, y)], fill=(130, 170, 255, 16), width=2)
    return bg.convert('RGB')
BG = None
def bg():
    global BG
    if BG is None: BG = make_bg()
    return BG.copy()

# ---------- drawing helpers ----------
def txt(d, s, cx, cy, sz, fill, alpha=1.0, stroke=0, sfill=DARK, anchor='mm', shadow=False):
    if sz < 2 or alpha <= 0.01: return
    f = font(sz); a = int(255 * clamp(alpha))
    if shadow:
        d.text((P(cx) + P(5), P(cy) + P(6)), s, font=f, fill=(0, 0, 0, int(a * 0.55)), anchor=anchor,
               stroke_width=P(stroke), stroke_fill=(0, 0, 0, int(a * 0.55)))
    d.text((P(cx), P(cy)), s, font=f, fill=fill + (a,), anchor=anchor,
           stroke_width=P(stroke) if stroke else 0, stroke_fill=sfill + (a,))
def text_w(d, s, sz):
    bb = d.textbbox((0, 0), s, font=font(sz)); return (bb[2] - bb[0]) / S
def pill(d, s, cx, cy, sz, bgc, fg, scale=1.0, alpha=1.0):
    if scale <= 0.02 or alpha <= 0: return
    f = font(sz * scale); bb = d.textbbox((0, 0), s, font=f, anchor='mm'); tw = (bb[2] - bb[0]) / S; th = (bb[3] - bb[1]) / S
    px = 26 * scale; py = 16 * scale; A = int(255 * alpha)
    d.rounded_rectangle([P(cx - tw / 2 - px), P(cy - th / 2 - py), P(cx + tw / 2 + px), P(cy + th / 2 + py)],
                        radius=P(th / 2 + py), fill=bgc + (A,))
    txt(d, s, cx, cy, sz * scale, fg, alpha)
def title(d, lines, t, t0=-1.0, cy=280, sz=82, colors=None, alpha=1.0):
    """Default t0=-1: the opening hook title is fully visible on frame 0 (PLAYBOOK rule 1)."""
    p = prog(t, t0, 0.45)
    if p <= 0: return
    s = back(p)
    for i, l in enumerate(lines):
        txt(d, l, 540, cy + i * sz * 1.12, sz * s, (colors[i] if colors else WHITE), alpha * min(1, p * 3), stroke=5, shadow=True)
_logo_raw, _logo_c = {}, {}
def logo(fr, part, cx, cy, width, alpha=1.0):
    """Channel logo (shorts/assets/logo_*.png, transparent). part: 'mark' | 'word' | ''."""
    if width < 4 or alpha <= 0: return
    if part not in _logo_raw:
        _logo_raw[part] = Image.open(os.path.join(HERE, 'assets', f'logo_{part}.png' if part else 'logo.png')).convert('RGBA')
    im0 = _logo_raw[part]; w = int(width * S); h = max(2, int(im0.height * w / im0.width)); key = (part, w)
    if key not in _logo_c:
        if len(_logo_c) > 200: _logo_c.clear()
        _logo_c[key] = im0.resize((w, h), Image.LANCZOS)
    im = _logo_c[key]; m = im.getchannel('A')
    if alpha < 1: m = m.point(lambda v: int(v * alpha))
    fr.paste(im, (P(cx) - w // 2, P(cy) - h // 2), m)
def watermark(d, fr=None):
    if fr is None:
        txt(d, 'LOGICCORELAB', 540, 140, 34, CYAN, 0.8)
        d.rounded_rectangle([P(470), P(168), P(610), P(173)], radius=P(2), fill=CYAN + (150,)); return
    logo(fr, 'mark', 432, 145, 58, 0.95); logo(fr, 'word', 572, 147, 200, 0.95)
def person(d, cx, cy, size, color, alpha=1.0, outline=None):
    A = int(255 * alpha); r = size * 0.22
    d.ellipse([P(cx - r), P(cy - size * 0.47), P(cx + r), P(cy - size * 0.47 + 2 * r)], fill=color + (A,))
    d.pieslice([P(cx - size * 0.38), P(cy - 0.02 * size), P(cx + size * 0.38), P(cy + size * 0.74)], 180, 360, fill=color + (A,))
    if outline:
        d.ellipse([P(cx - size * 0.62), P(cy - size * 0.62), P(cx + size * 0.62), P(cy + size * 0.5)], outline=outline + (A,), width=P(5))
def outro(fr, d, t, t_logic, t_brand, tagline='LOGIC > INTUITION'):
    p = prog(t, 0.3, 0.5)
    if p > 0:
        for j in range(12):
            a = math.radians(j * 30 + t * 25); r1, r2 = 230, 300 + 20 * math.sin(t * 4 + j)
            d.line([(P(540 + r1 * math.cos(a)), P(700 + r1 * math.sin(a))), (P(540 + r2 * math.cos(a)), P(700 + r2 * math.sin(a)))],
                   fill=YEL + (int(170 * p),), width=P(10))
    logo(fr, 'mark', 540, 700, 300 * back(prog(t, 0.05, 0.5)))
    s = back(prog(t, t_logic, 0.45)); txt(d, tagline, 540, 1010, 76 * s, WHITE, stroke=5, shadow=True)
    s = back(prog(t, t_brand, 0.45)); logo(fr, 'word', 540, 1125, 600 * s)
    s = back(prog(t, t_brand + 0.3, 0.45)) * (1 + 0.04 * math.sin(t * 6)); pill(d, 'FOLLOW FOR MORE', 540, 1262, 46, YEL, DARK, s)

# ---------- subtitles ----------
def up_tr(s): return s.replace('i', 'İ').replace('ı', 'I').upper()
def groups(text, maxc=13, maxw=3):
    out, cur = [], []
    for x in text.split():
        if cur and (len(' '.join(cur + [x])) > maxc or len(cur) >= maxw): out.append(' '.join(cur)); cur = []
        cur.append(x)
    if cur: out.append(' '.join(cur))
    return out
def build_subs(items, lang='tr'):
    """items: list of (start, end, text). lang='tr' uses Turkish casing (i->İ), 'en' plain upper()."""
    subs, ci = [], 0
    up = up_tr if lang == 'tr' else str.upper
    for a, b, tx in items:
        gs = groups(up(tx), 13 if lang == 'tr' else 15); tot = sum(len(g) for g in gs); tt = a
        for g in gs:
            L = (b - a) * len(g) / tot; subs.append((tt, tt + L, g, ci)); ci += 1; tt += L
    return subs
def draw_sub(d, subs, t, y=1440, base=104):
    for (a, b, g, ci) in subs:
        if a <= t < b:
            age = t - a
            sc = 0.6 + 0.52 * age / 0.11 if age < 0.11 else (1.12 - 0.12 * (age - 0.11) / 0.09 if age < 0.2 else 1.0)
            al = min(1.0, 0.4 + age / 0.08); col = YEL if ci % 2 else WHITE
            w = text_w(d, g, base)
            fit = min(1.0, 980 / w) if w > 0 else 1.0
            sz = base * fit * sc
            txt(d, g, 540, y, sz, col, al, stroke=10 * fit, sfill=(0, 0, 0), shadow=True)
            return

# ---------- encoding ----------
def encode_chunk(frame_fn, a, b, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium',
                          '-crf', '17', '-threads', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-g', '60', path], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(frame_fn(n / FPS).tobytes())
    p.stdin.close(); p.wait()

# ---------- planets (drawn, not images) ----------
_pl = {}
def planet(fr, cx, cy, r, base, bands, rot=0.0, alpha=1.0, glow=None, glow_a=0.0):
    R = int(r * S)
    if R < 3 or alpha <= 0: return
    size = 2 * R
    if glow and glow_a > 0:
        d = ImageDraw.Draw(fr, 'RGBA')
        for k in range(8, 0, -1):
            e = k * 9; a = int(glow_a * alpha * (46 - k * 5))
            if a > 0: d.ellipse([P(cx - r - e), P(cy - r - e), P(cx + r + e), P(cy + r + e)], fill=glow + (a,))
    layer = Image.new('RGBA', (size, size), base + (255,)); ld = ImageDraw.Draw(layer, 'RGBA')
    nb = len(bands); hgt = size * 0.075
    for k, col in enumerate(bands):
        y = size * (0.08 + 0.84 * k / max(1, nb - 1)); stp = max(2, size // 48)
        top = [(xx, y + math.sin(xx / size * 6.283 * 1.3 + rot + k * 1.7) * hgt * 0.7) for xx in range(0, size + stp, stp)]
        ld.polygon(top + [(xx, yy + hgt) for xx, yy in reversed(top)], fill=col + (150,))
    if R not in _pl:
        sh = Image.new('L', (size, size), 0); ImageDraw.Draw(sh).ellipse([int(size * 0.3), int(size * 0.22), int(size * 1.4), int(size * 1.32)], fill=185)
        sh = sh.filter(ImageFilter.GaussianBlur(size * 0.07))
        hl = Image.new('L', (size, size), 0); ImageDraw.Draw(hl).ellipse([int(size * 0.14), int(size * 0.1), int(size * 0.5), int(size * 0.42)], fill=80)
        hl = hl.filter(ImageFilter.GaussianBlur(size * 0.09))
        circ = Image.new('L', (size, size), 0); ImageDraw.Draw(circ).ellipse([0, 0, size - 1, size - 1], fill=255)
        _pl[R] = (sh, hl, circ)
    sh, hl, circ = _pl[R]
    layer = Image.composite(Image.new('RGBA', (size, size), (6, 6, 24, 255)), layer, sh)
    layer = Image.composite(Image.new('RGBA', (size, size), (255, 255, 255, 255)), layer, hl)
    layer.putalpha(circ if alpha >= 1 else circ.point(lambda v: int(v * alpha)))
    fr.paste(layer, (P(cx) - R, P(cy) - R), layer)

# ---------- timeline + CLI shared by every short ----------
def make_timeline(EN, scenes, audio_dir, lead=0.3, gap=0.3, tail=0.45, gaps=None, end_pad=1.4):
    gaps = gaps or {}
    def adur(i):
        return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                              os.path.join(audio_dir, f'e{i:02d}.mp3')]))
    D = {i: adur(i) for i in EN}; T = {}; st = []; t = 0.0
    for k, sents in enumerate(scenes):
        st.append(t); tt = t + lead
        for j, i in enumerate(sents):
            if j: tt += gaps.get(i, gap)
            T[i] = tt; tt += D[i]
        t = tt + tail + (end_pad if k == len(scenes) - 1 else 0)
    def ev(i, word, occ=0):
        s_ = EN[i].lower(); pos = -1
        for _ in range(occ + 1): pos = s_.find(word.lower(), pos + 1)
        return T[i] + D[i] * clamp(pos / len(s_)) * 0.97 + 0.05
    return T, D, st, t, ev
def subs_from(EN, TR, T, D, lang='tr'):
    items = []
    for i in EN:
        end = T[i] + D[i] + 0.3; parts = TR[i].split('|')
        tot = sum(len(p) for p in parts); a = T[i]
        for p_ in parts:
            b = a + (end - T[i]) * len(p_) / tot; items.append((a, b, p_)); a = b
    return build_subs(items, lang)
# ---------- end card v2: channel logo + YouTube logo, Like + Subscribe (owner's request 2026-11-29) ----------
# YouTube icon drawn to its brand spec (#FF0000 rounded rectangle, white play triangle, unmodified) next to the
# channel logo. Buttons: YouTube dark-theme Like pill (#272727, Material Symbols, Roboto) and the red Subscribe pill.
CTA_LEN = 3.4
CTA_TAPS = [1.55, 2.25]
YT_RED = (255, 0, 0); YT_PILL = (39, 39, 39); YT_TEXT = (241, 241, 241)
CTA_LIKE = (540, 1170); CTA_SUBB = (540, 1380)
_ui, _rob = {}, {}
def _ui_icon(name, filled, px):
    key = (name, filled, px)
    if key not in _ui:
        im = Image.open(os.path.join(HERE, 'assets', 'ui', f"{name}{'_fill1' if filled else ''}_24px.png")).convert('RGBA')
        _ui[key] = im.resize((px, px), Image.LANCZOS)
    return _ui[key]
def _roboto(sz):
    k = max(2, int(sz * S))
    if k not in _rob:
        f = ImageFont.truetype(os.path.join(HERE, 'assets', 'ui', 'Roboto.ttf'), k)
        try: f.set_variation_by_name('Medium')
        except Exception: pass
        _rob[k] = f
    return _rob[k]
_cta_loaded = [False]
def yt_icon(d, cx, cy, w, alpha=1.0):
    """YouTube play-button icon (brand colours, proportions ~1.43:1)."""
    if w < 4 or alpha <= 0: return
    h = w / 1.43; A = int(255 * alpha)
    d.rounded_rectangle([P(cx - w / 2), P(cy - h / 2), P(cx + w / 2), P(cy + h / 2)], radius=P(h * 0.3), fill=YT_RED + (A,))
    tw, th = w * 0.27, h * 0.42
    d.polygon([(P(cx - tw * 0.42), P(cy - th / 2)), (P(cx - tw * 0.42), P(cy + th / 2)), (P(cx + tw * 0.58), P(cy))], fill=(255, 255, 255, A))
def _burst(d, cx, cy, u, cols, n=14, r0=90, r1=230):
    if not 0 < u < 1: return
    for j in range(n):
        a = j / n * 6.283 + 0.3; r = r0 + (r1 - r0) * eo(u); rr = 14 * (1 - u) + 3
        c = cols[j % len(cols)]
        d.ellipse([P(cx + r * math.cos(a) - rr), P(cy + r * math.sin(a) - rr), P(cx + r * math.cos(a) + rr), P(cy + r * math.sin(a) + rr)], fill=c + (int(255 * (1 - u)),))
def _ring(d, cx, cy, u, col, r0, r1, wd=6):
    if not 0 < u < 1: return
    r = r0 + (r1 - r0) * eo(u)
    d.ellipse([P(cx - r), P(cy - r), P(cx + r), P(cy + r)], outline=col + (int(220 * (1 - u)),), width=P(wd))
def _pill_btn(fr, d, cx, cy, w, h, bgc, fgc, label, ic=None, filled=False, ic_rot=0.0, shine=None):
    d.rounded_rectangle([P(cx - w / 2), P(cy - h / 2), P(cx + w / 2), P(cy + h / 2)], radius=P(h / 2), fill=bgc + (255,))
    if shine is not None and 0 < shine < 1:
        lay = Image.new('L', (P(w), P(h)), 0); ld = ImageDraw.Draw(lay)
        x = -0.3 * w + 1.6 * w * shine
        ld.polygon([(P(x), 0), (P(x + 70), 0), (P(x + 10), P(h)), (P(x - 60), P(h))], fill=110)
        m = Image.new('L', (P(w), P(h)), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, P(w) - 1, P(h) - 1], radius=P(h / 2), fill=255)
        from PIL import ImageChops
        lay = ImageChops.multiply(lay, m); fr.paste((255, 255, 255), (P(cx - w / 2), P(cy - h / 2)), lay)
    f = _roboto(h * 0.36); tw = d.textlength(label, font=f) / S
    isz = int(h * 0.48 * S); gap = h * 0.14
    total = tw + ((isz / S) + gap if ic else 0); x0 = cx - total / 2
    if ic:
        im = _ui_icon(ic, filled, max(4, isz))
        if abs(ic_rot) > 0.3: im = im.rotate(ic_rot, resample=Image.BICUBIC)
        fr.paste(im, (P(x0), P(cy) - im.height // 2), im); x0 += isz / S + gap
    d.text((P(x0), P(cy)), label, font=f, fill=fgc + (255,), anchor='lm')
CTA_CARD = (540, 1080, 1000, 240)   # centre x, centre y, width, height of the subscribe bar
def _tinted(name, filled, px, col):
    im = _ui_icon(name, filled, px); out = Image.new('RGBA', im.size, col + (255,)); out.putalpha(im.getchannel('A')); return out
def _sub_card(lt):
    """The white subscribe bar (avatar, channel name, SUBSCRIBE button, bell) as an RGBA image at render scale."""
    cw, ch = CTA_CARD[2], CTA_CARD[3]; im = Image.new('RGBA', (P(cw) + P(40), P(ch) + P(40)), (0, 0, 0, 0))
    o = 20; d = ImageDraw.Draw(im, 'RGBA'); X = lambda v: P(v + o)
    d.rounded_rectangle([X(0), X(0), X(cw), X(ch)], radius=P(36), fill=(255, 255, 255, 255))
    a = back(prog(lt, 0.55, 0.4)); r = 88 * a
    if r > 2:
        d.ellipse([X(130 - r), X(ch / 2 - r), X(130 + r), X(ch / 2 + r)], fill=(14, 22, 48, 255), outline=(0, 200, 255, 255), width=P(5))
        lg = _logo_get('mark', int(128 * a * S))
        if lg: im.alpha_composite(lg, (X(130) - lg.width // 2, X(ch / 2) - lg.height // 2))
    name = 'LogicCoreLab'; n = int(len(name) * prog(lt, 0.6, 0.45))
    if n: d.text((X(245), X(98)), name[:n], font=font(46), fill=(15, 15, 15, 255), anchor='lm')
    sa = prog(lt, 0.95, 0.3)
    if sa > 0: d.text((X(247), X(158)), 'SCIENCE • SPACE • TECH', font=font(24), fill=(220, 30, 30, int(255 * sa)), anchor='lm')
    tap, tb = CTA_TAPS; on = lt >= tap + 0.03
    press = 1 - 0.08 * math.sin(math.pi * clamp((lt - tap + 0.05) / 0.16)) if lt >= tap - 0.05 else 1
    bx, by, bw, bh = 790, ch / 2, 225 * press, 92 * press
    bs = back(prog(lt, 0.75, 0.35)); bw *= bs; bh *= bs
    if bs > 0.02:
        col = (229, 229, 229) if on else (229, 0, 0)
        d.rounded_rectangle([X(bx - bw / 2), X(by - bh / 2), X(bx + bw / 2), X(by + bh / 2)], radius=P(14), fill=col + (255,))
        if not on:
            sh = prog(lt, 1.05, 0.45)
            if 0 < sh < 1:
                lay = Image.new('L', im.size, 0); ld = ImageDraw.Draw(lay); x = bx - bw / 2 - 60 + (bw + 120) * sh
                ld.polygon([(X(x), X(by - bh / 2)), (X(x + 45), X(by - bh / 2)), (X(x + 5), X(by + bh / 2)), (X(x - 40), X(by + bh / 2))], fill=120)
                m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([X(bx - bw / 2), X(by - bh / 2), X(bx + bw / 2), X(by + bh / 2)], radius=P(14), fill=255)
                from PIL import ImageChops
                im.paste((255, 255, 255, 255), (0, 0), ImageChops.multiply(lay, m))
        f = font((25 if on else 31) * bs * press)
        d.text((X(bx), X(by)), 'SUBSCRIBED' if on else 'SUBSCRIBE', font=f, fill=((96, 96, 96) if on else (255, 255, 255)) + (255,), anchor='mm')
    ba = prog(lt, 0.9, 0.3)
    if ba > 0:
        rung = lt >= tb + 0.03
        ang = 22 * math.sin((lt - tb) * 30) * max(0, 1 - (lt - tb) / 0.9) if rung else 0
        bpx = int(70 * S); bell = _tinted('notifications', rung, bpx, (40, 40, 40) if rung else (150, 150, 150))
        if abs(ang) > 0.3: bell = bell.rotate(ang, resample=Image.BICUBIC)
        if ba < 1: bell.putalpha(bell.getchannel('A').point(lambda v: int(v * ba)))
        im.alpha_composite(bell, (X(948) - bell.width // 2, X(ch / 2) - bell.height // 2))
    return im
def _logo_get(part, w):
    if w < 4: return None
    if part not in _logo_raw:
        _logo_raw[part] = Image.open(os.path.join(HERE, 'assets', f'logo_{part}.png' if part else 'logo.png')).convert('RGBA')
    im0 = _logo_raw[part]; return im0.resize((w, max(2, int(im0.height * w / im0.width))), Image.LANCZOS)
def _cursor(d, x, y, sc=1.0, alpha=1.0):
    pts = [(0, 0), (0, 64), (15, 50), (27, 76), (39, 71), (27, 46), (47, 46)]
    A = int(255 * alpha); k = 1.5 * sc
    poly = [(P(x + px * k), P(y + py * k)) for px, py in pts]
    d.polygon(poly, fill=(255, 255, 255, A), outline=(10, 10, 10, A), width=P(4))
_STAGE = [None]
_br = random.Random(5); _BOKEH = [(_br.uniform(40, 1040), _br.uniform(0, 1920), _br.uniform(6, 22), _br.uniform(0.6, 1.6), _br.uniform(0, 6.28)) for _ in range(26)]
def _cta_stage():
    """End-card backdrop: the channel's navy grid background with a cyan glow behind the bar and a red one behind the YouTube icon."""
    if _STAGE[0] is None:
        st = bg().convert('RGBA'); g = Image.new('RGBA', (W // 8, H // 8), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.ellipse([W // 8 * 0.0, H // 8 * 0.47, W // 8 * 1.0, H // 8 * 0.68], fill=(0, 190, 255, 95))
        gd.ellipse([W // 8 * 0.3, H // 8 * 0.32, W // 8 * 0.7, H // 8 * 0.47], fill=(255, 40, 40, 70))
        g = g.filter(ImageFilter.GaussianBlur(22)).resize((W, H), Image.BILINEAR)
        _STAGE[0] = Image.alpha_composite(st, g).convert('RGB')
    return _STAGE[0]
def cta(fr, lt):
    """End card v3: YouTube-style subscribe bar (owner's reference), cursor clicks SUBSCRIBE then the bell."""
    d = ImageDraw.Draw(fr, 'RGBA')
    r = 2300 * eio(prog(lt, 0, 0.45))
    if r > 1:
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse([P(540 - r), P(960 - r), P(540 + r), P(960 + r)], fill=255)
        fr.paste(_cta_stage(), (0, 0), m)
        d.ellipse([P(540 - r), P(960 - r), P(540 + r), P(960 + r)], outline=(0, 200, 255, int(200 * (1 - prog(lt, 0.3, 0.2)))), width=P(10))
    for k, (bx0, by0, br, sp, ph) in enumerate(_BOKEH):
        yy = (by0 - lt * sp * 60) % 1920; a = 0.5 + 0.5 * math.sin(lt * 2 + ph)
        col = (0, 200, 255) if k % 3 else (255, 70, 70)
        d.ellipse([P(bx0 - br), P(yy - br), P(bx0 + br), P(yy + br)], fill=col + (int(60 * a * prog(lt, 0.2, 0.4)),))
    # YouTube icon drops in above the bar
    u = prog(lt, 0.12, 0.5)
    if u > 0:
        yt_icon(d, 540, 760 - 420 * (1 - back(u)) + 6 * math.sin(lt * 3), 230)
        txt(d, "DON'T MISS THE NEXT ONE", 540, 900, 42, WHITE, prog(lt, 0.5, 0.3), stroke=4, shadow=True)
    # the bar flies in tilted and settles
    cx, cy, cw, ch = CTA_CARD; e = prog(lt, 0.25, 0.6)
    if e > 0:
        card = _sub_card(lt)
        z = 0.6 + 0.4 * back(e); ang = -14 * (1 - back(e)); y = cy + 520 * (1 - eo(e)) + 5 * math.sin(lt * 2.4) * prog(lt, 2.4, 0.3)
        tap, tb = CTA_TAPS; z *= 1 + 0.03 * math.sin(math.pi * clamp((lt - tap - 0.05) / 0.3)) if lt > tap else 1
        if abs(z - 1) > 0.002: card = card.resize((max(2, int(card.width * z)), max(2, int(card.height * z))), Image.BICUBIC)
        if abs(ang) > 0.2: card = card.rotate(ang, resample=Image.BICUBIC, expand=True)
        sh = Image.new('RGBA', card.size, (0, 0, 0, 0)); sh.putalpha(card.getchannel('A').point(lambda v: v // 3))
        from PIL import ImageFilter
        sh = sh.filter(ImageFilter.GaussianBlur(P(14)))
        fr.paste(sh, (P(cx) - card.width // 2, P(y + 18) - card.height // 2), sh)
        fr.paste(card, (P(cx) - card.width // 2, P(y) - card.height // 2), card)
        gx = lambda lx_: cx - cw / 2 + lx_
        _ring(d, gx(790), cy, prog(lt, tap, 0.5), (229, 0, 0), 80, 360, 7)
        _burst(d, gx(790), cy, prog(lt, tap + 0.03, 0.7), [(229, 0, 0), (255, 255, 255), (255, 214, 0), (0, 200, 255)], n=22, r0=140, r1=400)
        _ring(d, gx(948), cy, prog(lt, tb, 0.45), (255, 214, 0), 40, 200, 6)
        # cursor: enters, clicks SUBSCRIBE, then the bell
        seq = [(980, 1750), (gx(805), cy + 5), (gx(955), cy + 10)]; times = [0.95, tap, tb]
        if lt > 0.95:
            k = max(i for i in range(len(times)) if times[i] <= lt)
            if k < len(seq) - 1:
                uu = eio(clamp((lt - times[k]) / (times[k + 1] - times[k]) * 1.4)); (xa, ya), (xb, yb) = seq[k], seq[k + 1]
                hx, hy = xa + (xb - xa) * uu, ya + (yb - ya) * uu - 70 * math.sin(math.pi * uu)
            else: hx, hy = seq[-1]
            press = 0.85 if any(0 <= lt - tp < 0.12 for tp in CTA_TAPS) else 1.0
            _cursor(ImageDraw.Draw(fr, 'RGBA'), hx, hy, press, prog(lt, 0.95, 0.2) * (1 - prog(lt, CTA_LEN - 0.5, 0.3)))
# ---------- Instagram Reels variant (IG=True): FOLLOW instead of SUBSCRIBE, no YouTube UI ----------
IG = os.environ.get('LCL_IG') == '1'
def cta_word(): return 'FOLLOW' if IG else 'SUBSCRIBE'
def cta_col(): return (225, 48, 108) if IG else (255, 0, 0)
IG_PINK = (225, 48, 108); IG_ORANGE = (247, 119, 55); IG_PURPLE = (131, 58, 180)
def _grad_pill(fr, cx, cy, w, h, cols, alpha=1.0):
    gw, gh = P(w), P(h)
    if gw < 4 or gh < 4: return
    xs = np.linspace(0, 1, gw)[None, :, None]
    c = np.array(cols, float); seg = np.clip(xs * (len(cols) - 1), 0, len(cols) - 1 - 1e-6); i = seg.astype(int); f = seg - i
    rgb = (c[i[..., 0]] * (1 - f) + c[i[..., 0] + 1] * f)[0]
    im = Image.fromarray(np.repeat(rgb[None, :, :], gh, 0).astype(np.uint8), 'RGB').convert('RGBA')
    m = Image.new('L', (gw, gh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, gw - 1, gh - 1], radius=gh // 2, fill=int(255 * alpha))
    fr.paste(im, (P(cx) - gw // 2, P(cy) - gh // 2), m)
def cta_ig(fr, lt):
    """End card for Instagram Reels: channel logo + FOLLOW button that the cursor taps (no platform logos)."""
    d = ImageDraw.Draw(fr, 'RGBA')
    r = 2300 * eio(prog(lt, 0, 0.45))
    if r > 1:
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse([P(540 - r), P(960 - r), P(540 + r), P(960 + r)], fill=255)
        fr.paste(bg(), (0, 0), m)
        d.ellipse([P(540 - r), P(960 - r), P(540 + r), P(960 + r)], outline=IG_PINK + (int(200 * (1 - prog(lt, 0.3, 0.2))),), width=P(10))
    u = prog(lt, 0.12, 0.5)
    if u > 0:
        y = 700 - 380 * (1 - back(u)) + 6 * math.sin(lt * 3)
        logo(fr, 'mark', 540, y, 250); logo(fr, 'word', 540, y + 180, 460)
        txt(d, 'NEW FACT EVERY DAY', 540, 1000, 50, WHITE, prog(lt, 0.5, 0.3), stroke=4, shadow=True)
    tap = CTA_TAPS[0]; e = back(prog(lt, 0.45, 0.5))
    if e > 0:
        on = lt >= tap; z = e * (1 + 0.06 * math.sin(math.pi * clamp((lt - tap) / 0.3)) if on else e)
        w, h = 560 * z, 130 * z
        if on: d.rounded_rectangle([P(540 - w / 2), P(1200 - h / 2), P(540 + w / 2), P(1200 + h / 2)], radius=P(h / 2), fill=(60, 64, 80, 255))
        else: _grad_pill(fr, 540, 1200, w, h, [IG_PURPLE, IG_PINK, IG_ORANGE])
        txt(ImageDraw.Draw(fr, 'RGBA'), 'FOLLOWING' if on else 'FOLLOW', 540, 1200, 60 * z, WHITE, 1)
        d = ImageDraw.Draw(fr, 'RGBA')
        _ring(d, 540, 1200, prog(lt, tap, 0.5), IG_PINK, 80, 380, 7)
        _burst(d, 540, 1200, prog(lt, tap + 0.03, 0.7), [IG_PINK, (255, 255, 255), IG_ORANGE, IG_PURPLE], n=22, r0=150, r1=420)
        seq = [(980, 1750), (600, 1215)]
        if lt > 0.95:
            uu = eio(clamp((lt - 0.95) / (tap - 0.95) * 1.3)); (xa, ya), (xb, yb) = seq
            hx, hy = xa + (xb - xa) * uu, ya + (yb - ya) * uu - 70 * math.sin(math.pi * uu)
            press = 0.85 if 0 <= lt - tap < 0.12 else 1.0
            _cursor(d, hx, hy, press, prog(lt, 0.95, 0.2) * (1 - prog(lt, CTA_LEN - 0.5, 0.3)))
def make_frame(scene_fns, starts, fade_in, subs, no_wm=(), trf=0.35, cta_at=None):
    def scene_abs(k, t):
        fr = bg(); d = ImageDraw.Draw(fr, 'RGBA'); r = scene_fns[k](fr, d, t)
        fr = r if isinstance(r, Image.Image) else fr
        if k not in no_wm: watermark(ImageDraw.Draw(fr, 'RGBA'), fr)
        return fr
    def frame(t):
        k = max(i for i in range(len(starts)) if starts[i] <= t + 1e-9)
        fr = scene_abs(k, t); lt = t - starts[k]
        if k in fade_in and lt < trf: fr = Image.blend(scene_abs(k - 1, starts[k] - 0.001), fr, eio(lt / trf))
        if cta_at is not None and t >= cta_at: (cta_ig if IG else cta)(fr, t - cta_at)
        else: draw_sub(ImageDraw.Draw(fr, 'RGBA'), subs, t)
        return fr
    return frame
def cli(frame, total, here, workers=2):
    from multiprocessing import Process
    out = os.path.join(here, 'out'); os.makedirs(out, exist_ok=True); mode = sys.argv[1]
    if mode == 'preview':
        for ts in sys.argv[2:]: frame(float(ts)).resize((540, 960), Image.LANCZOS).save(os.path.join(out, f'prev_{ts}.jpg'), quality=88)
    elif mode == 'render':
        F = int(total * FPS); step = (F + workers - 1) // workers; ps = []
        for i in range(workers):
            p = Process(target=encode_chunk, args=(frame, i * step, min(F, (i + 1) * step), os.path.join(out, f'chunk_{i}.mp4'))); p.start(); ps.append(p)
        for p in ps: p.join()
        with open(os.path.join(out, 'list.txt'), 'w') as f:
            for i in range(workers): f.write(f"file 'chunk_{i}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', os.path.join(out, 'list.txt'), '-c', 'copy',
                        os.path.join(out, 'video_4k.mp4')], check=True)
        print('RENDER_OK', F, 'frames')
def mix(here, T, total, final_name, music_vol=0.5, fx_vol=0.55):
    O = os.path.join(here, 'out'); A = os.path.join(here, 'audio'); ids = sorted(T); inp, fc = [], []
    for i in ids: inp += ['-i', os.path.join(A, f'e{i:02d}.mp3')]
    inp += ['-i', os.path.join(O, 'music.wav'), '-i', os.path.join(O, 'fx.wav')]; n = len(ids)
    for k, i in enumerate(ids):
        ms = int(T[i] * 1000); fc.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[n{k}]")
    fc.append(''.join(f'[n{k}]' for k in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{total:.2f},asplit=2[vo][sc]")
    fc.append(f"[{n}:a]volume={music_vol},apad,atrim=0:{total:.2f}[m]")
    fc.append("[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md]")
    fc.append(f"[{n + 1}:a]volume={fx_vol},apad,atrim=0:{total:.2f}[fx]")
    fc.append(f"[vo][md][fx]amix=inputs=3:normalize=0,atrim=0:{total:.2f},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', ';'.join(fc), '-map', '[a]', '-c:a', 'aac', '-b:a', '192k',
                    '-ar', '48000', os.path.join(O, 'audio.m4a')], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(O, 'video_4k.mp4'), '-i', os.path.join(O, 'audio.m4a'),
                    '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', os.path.join(O, final_name)], check=True)
    print('FINAL OK', final_name)
