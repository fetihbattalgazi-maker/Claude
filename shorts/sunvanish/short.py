"""Vertical 4K Short (2160x3840) cut from the long video: first 7 sentences (hook -> lights out -> Moon gone),
landscape scenes re-rendered clean (no small subs) in the middle, big title on top, big animated subs below,
cliffhanger card pointing to the full video. Audio = same segment of the long mix. python3 short.py preview t.. | render"""
import os, sys, random, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0]] + sys.argv[1:]
import video as V
from lw import *
import engine as E
VW, VH = 2160, 3840
END_SPEECH = V.T[7] + V.D[7] + 0.3
CARD = 3.0
TOTAL = END_SPEECH + CARD
V.SHORT = True
import lw; lw.HUD_DX[0] = 180
land = make_frame(V.SCENES, V.ST, [])
SUBS = E.build_subs([(V.T[i], V.T[i] + V.D[i] + 0.3, V.EN[i]) for i in range(1, 8)], lang='en')
_VB = [None]
def vbg():
    if _VB[0] is None:
        im = Image.new('RGB', (VW, VH)); d = ImageDraw.Draw(im)
        for y in range(0, VH, 8):
            f = y / VH; d.rectangle([0, y, VW, y + 8], fill=(int(8 + 10 * f), int(10 + 6 * f), int(30 + 10 * f)))
        rr = random.Random(7)
        for _ in range(500):
            x, y = rr.uniform(0, VW), rr.uniform(0, VH); s = rr.choice([1, 2, 2, 3]); b = rr.randint(60, 200)
            d.ellipse([x - s, y - s, x + s, y + s], fill=(b, b, min(255, b + 30)))
        _VB[0] = im
    return _VB[0].copy()
Y0 = 560   # design y of the landscape window top (height 810)
def frame(t):
    fr = vbg(); d = ImageDraw.Draw(fr, 'RGBA')
    lf = land(min(t, END_SPEECH + 0.5)).resize((2160, 1458), Image.BILINEAR, box=(P(160), 0, P(1760), P(1080)))
    d.rectangle([P(0), P(Y0 - 6), P(1080), P(Y0 + 735)], fill=(255, 150, 40, 110))
    fr.paste(lf, (0, P(Y0)))
    E.logo(fr, 'mark', 432, 150, 58, 0.95); E.logo(fr, 'word', 572, 152, 200, 0.95)
    E.txt(d, 'WHAT IF THE SUN', 540, 330, 92, WHITE, 1, stroke=6, shadow=True)
    E.txt(d, 'DISAPPEARED?', 540, 445, 110, YEL, 1, stroke=7, shadow=True)
    if t < END_SPEECH: E.draw_sub(d, SUBS, t, y=1560)
    c = prog(t, END_SPEECH, 0.4)
    if c > 0:
        d.rectangle([0, P(1380), P(1080), P(1920)], fill=(6, 8, 22, int(235 * c)))
        E.txt(d, 'WHAT HAPPENS NEXT?', 540, 1500, 80 * back(c), WHITE, stroke=6, shadow=True)
        E.pill(d, '▶ FULL VIDEO ON THE CHANNEL', 540, 1650, 54, (255, 0, 0), WHITE, back(prog(t, END_SPEECH + 0.4, 0.4)) * (1 + 0.04 * math.sin(t * 6)))
        E.txt(d, 'T+ 1 WEEK  •  T+ 1 YEAR  •  ROGUE PLANET', 540, 1780, 38, GRAY, prog(t, END_SPEECH + 0.8, 0.4), stroke=3)
    return fr
def enc(a, b, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                          '-threads', '1', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', path], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(frame(n / 30).tobytes())
    p.stdin.close(); p.wait()
if __name__ == '__main__':
    out = os.path.join(HERE, 'out'); mode = sys.argv[1]
    if mode == 'info': print(round(TOTAL, 2))
    elif mode == 'preview':
        for ts in sys.argv[2:]: frame(float(ts)).resize((540, 960), Image.LANCZOS).save(os.path.join(out, f'sprev_{ts}.jpg'), quality=88)
    else:
        from multiprocessing import Process
        F = int(TOTAL * 30); k = 4; st = (F + k - 1) // k; ps = []
        for i in range(k):
            p = Process(target=enc, args=(i * st, min(F, (i + 1) * st), os.path.join(out, f'schunk_{i}.mp4'))); p.start(); ps.append(p)
        for p in ps: p.join()
        with open(os.path.join(out, 'slist.txt'), 'w') as f:
            for i in range(k): f.write(f"file 'schunk_{i}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', os.path.join(out, 'slist.txt'), '-c', 'copy', os.path.join(out, 'short_video.mp4')], check=True)
        L = TOTAL
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(out, 'short_video.mp4'), '-ss', '0', '-t', f'{L:.2f}', '-i', os.path.join(out, 'audio.m4a'),
                        '-map', '0:v', '-map', '1:a', '-af', f'afade=t=out:st={L - 1.5:.2f}:d=1.5', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                        '-shortest', '-movflags', '+faststart', os.path.join(out, 'sun_disappeared_short_4k.mp4')], check=True)
        print('SHORT_OK', F)
