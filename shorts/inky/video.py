"""Inky short: 4K house-style overlay on the Remotion 3D picture.
The picture (remotion/out/picture.mp4, 1080x1920, no text) is upscaled to 2160x3840 and gets the hook title at 0.0 s,
Turkish captions, the channel watermark and the end card (engine.cta) at CTA_AT.
  python video.py preview 0 12.5 61.5   |   python video.py render   |   python video.py mix"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from engine import *
HERE = os.path.dirname(os.path.abspath(__file__))  # engine's * import brings its own HERE
import engine as EN
from timeline import TR, SPOKEN, T, D, ST, TOTAL, CTA_AT, PIC_END

PIC = os.environ.get('INKY_PIC', os.path.join(HERE, 'remotion', 'out', 'picture.mp4'))
SUBS = subs_from(SPOKEN, TR, T, D)
HOOK = [('BİR AHTAPOT', WHITE), ('TANKINDAN KAÇTI', YEL)]
HOOK_END = 3.6

def frames(t0, n):
    """Yield n upscaled RGB picture frames starting at t0 (the last picture frame repeats past its end)."""
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0:.4f}', '-i', PIC, '-frames:v', str(n),
                          '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    last = None
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: last = Image.frombuffer('RGB', (W, H), b, 'raw', 'RGB', 0, 1).copy()
        yield last
    p.wait()

def overlay(fr, t):
    d = ImageDraw.Draw(fr, 'RGBA')
    if t < HOOK_END:  # hook: fully visible on frame 0, slides away before the 4 s mark
        a = 1 - prog(t, HOOK_END - 0.35, 0.35)
        for i, (s, c) in enumerate(HOOK): txt(d, s, 540, 300 + i * 96, 86, c, a, stroke=7, shadow=True)
    if t >= CTA_AT: cta(fr, t - CTA_AT); return fr
    watermark(d, fr); draw_sub(d, SUBS, t)
    return fr

def chunk(a, b, path):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium',
                          '-crf', '17', '-threads', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-g', '60', path], stdin=subprocess.PIPE)
    for k, fr in enumerate(frames(a / FPS, b - a)):
        p.stdin.write(overlay(fr, (a + k) / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    out = os.path.join(HERE, 'out'); os.makedirs(out, exist_ok=True); mode = sys.argv[1]
    if mode == 'preview':
        for ts in sys.argv[2:]:
            fr = next(frames(min(float(ts), PIC_END - 0.05), 1))
            overlay(fr, float(ts)).resize((540, 960), Image.LANCZOS).save(os.path.join(out, f'prev_{ts}.jpg'), quality=88)
    elif mode == 'render':
        from multiprocessing import Process
        F = int(TOTAL * FPS); wk = 2; step = (F + wk - 1) // wk; ps = []
        for i in range(wk):
            pr = Process(target=chunk, args=(i * step, min(F, (i + 1) * step), os.path.join(out, f'chunk_{i}.mp4'))); pr.start(); ps.append(pr)
        for pr in ps: pr.join()
        with open(os.path.join(out, 'list.txt'), 'w') as f:
            for i in range(wk): f.write(f"file 'chunk_{i}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', os.path.join(out, 'list.txt'), '-c', 'copy',
                        os.path.join(out, 'video_4k.mp4')], check=True)
        print('RENDER_OK', F, 'frames')
    elif mode == 'mix':
        EN.mix(HERE, T, TOTAL, 'inky_final.mp4', music_vol=0.5, fx_vol=0.6)
