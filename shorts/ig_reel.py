"""Make an Instagram Reels version of a finished short: re-render only the frames that differ in IG mode
(FOLLOW instead of SUBSCRIBE / YouTube end card), splice them onto the original, output 1080x1920.
Also writes a grid-safe cover (content inside the 4:5 profile crop). usage: python3 ig_reel.py <shortdir>"""
import os, sys, glob, subprocess, json
D = os.path.abspath(sys.argv[1]); NAME = os.path.basename(D); OUT = os.path.join(D, 'out'); IGD = os.path.join(OUT, 'ig')
os.makedirs(IGD, exist_ok=True)
cands = [f for f in glob.glob(os.path.join(OUT, '*_4k.mp4')) if os.path.basename(f) != 'video_4k.mp4']
SRC = max(cands, key=os.path.getmtime)
base = os.path.basename(SRC)[:-7]; DST = os.path.join(IGD, base + '_reel.mp4')
nb = int(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
     'stream=nb_read_packets', '-of', 'json', SRC], capture_output=True, text=True).stdout)['streams'][0]['nb_read_packets'])
n0 = nb; note = ''
try:
    sys.path.insert(0, D); sys.path.insert(0, os.path.dirname(D)); os.chdir(D)
    sys.argv = ['x', 'info']
    import engine
    import video as V
    from PIL import ImageChops, Image
    FPS = engine.FPS
    def fr(n, ig):
        engine.IG = ig; im = V.frame(n / FPS); engine.IG = False; return im
    def differs(n):
        a = fr(n, False).resize((270, 480)); b = fr(n, True).resize((270, 480))
        return ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox() is not None
    hit = next((n for n in range(nb - 1, max(0, nb - 150), -4) if differs(n)), None)
    if hit is not None:
        n = hit
        while n - 6 >= 0 and differs(n - 6): n -= 6
        lo = max(0, n - 6)
        while lo < n and not differs(lo): lo += 1
        n0 = lo
    if n0 < nb:
        tail = os.path.join(IGD, 'tail.mp4')
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS),
                              '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', tail], stdin=subprocess.PIPE)
        for n in range(n0, nb): p.stdin.write(fr(n, True).convert('RGB').resize((1080, 1920), Image.LANCZOS).tobytes())
        p.stdin.close(); p.wait()
        fc = (f'[0:v]trim=end_frame={n0},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1[a];'
              f'[1:v]setpts=PTS-STARTPTS,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-i', tail, '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
                        '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', DST], check=True)
        os.remove(tail)
except Exception as ex:
    note = f'FALLBACK ({type(ex).__name__}: {str(ex)[:80]})'; n0 = nb
if n0 >= nb:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-crf', '20',
                    '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', DST], check=True)
# grid-safe cover: whole vertical cover scaled into the centre 4:5 area, blurred copy behind
from PIL import Image, ImageFilter, ImageEnhance
cv = os.path.join(OUT, 'cover_shorts_1080x1920.png')
if os.path.exists(cv):
    c = Image.open(cv).convert('RGB')
    back = ImageEnhance.Brightness(c.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(40))).enhance(0.55)
    sm = c.resize((int(1080 * 1350 / 1920), 1350), Image.LANCZOS); back.paste(sm, ((1080 - sm.width) // 2, 285))
    back.save(os.path.join(IGD, base + '_reel_cover.jpg'), quality=92)
print(f'{NAME}: frames {nb}, ig from {n0} ({(nb - n0) / 30:.1f}s) {note}', flush=True)
