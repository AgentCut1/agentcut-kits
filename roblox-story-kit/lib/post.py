"""run in the episode folder: python ../lib/post.py <name> <frames folder> [WxH]. frames -> bloom, grade, vignette, tl.CAPS captions + mix.wav -> out/<name>.mp4. Missing end frames = black"""
import sys, os, math, subprocess, cv2, numpy as np; sys.path.insert(0, os.getcwd())
import tl
from PIL import Image, ImageDraw, ImageFont
Y, W_, P = (255, 214, 64), (255, 255, 255), (255, 74, 110); n = int(tl.DUR*tl.FPS); w, h = map(int, sys.argv[3].split('x')) if len(sys.argv) > 3 else (1080, 1920); k = w/1080; font = lambda s: ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', int(s*k))
yy, xx = np.mgrid[0:h, 0:w]; vig = (1-.26*np.clip(((xx/w-.5)**2*1.3+(yy/h-.5)**2*1.5)*2-.15, 0, 1))[..., None].astype(np.float32)
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(tl.FPS), '-i', '-', '-i', 'mix.wav', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', f'out/{sys.argv[1]}.mp4'], stdin=subprocess.PIPE)
for i in range(n):
    t = i/tl.FPS; a = cv2.imread(f'{sys.argv[2]}/{i:04d}.jpg') if t < tl.BLACK and os.path.exists(f'{sys.argv[2]}/{i:04d}.jpg') else None
    if a is None: ff.stdin.write(bytes(w*h*3)); continue
    a = cv2.resize(a[..., ::-1], (w, h), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255; b = cv2.resize(np.clip(a-.78, 0, 1), (w//4, h//4)); g = cv2.GaussianBlur(b, (0, 0), 7*k)+cv2.GaussianBlur(b, (0, 0), 24*k)*.9; a = 1-(1-a)*(1-np.clip(cv2.resize(g, (w, h)), 0, 1))
    a = a+.16*(a-.5)*(1-np.abs(2*a-1)); l = a.mean(2, keepdims=True); a = np.clip((l+(a-l)*1.08)*vig, 0, 1); fl = max([math.exp(-9*(t-q)) if t >= q else max(0, 1-(q-t)/.07) for q in getattr(tl, 'FLASH', ())]+[0]); a = a+fl*(1-a)
    if fl > .06: d_ = int(14*k*fl)+1; a = np.dstack([np.roll(a[..., 0], d_, 1), a[..., 1], np.roll(a[..., 2], -d_, 1)])
    im = Image.fromarray((a*255).astype(np.uint8))
    for c0, c1, n0, n1 in getattr(tl, 'COUNT', ()):
        if c0 <= t < c1: q = min(n1, int(n0+(n1-n0)*((t-c0)/(c1-c0-.5)))); ImageDraw.Draw(im).text((w/2, 250*k), f'TRY #{q}', font=font(120), anchor='mm', fill=(255, 60, 70), stroke_width=int(13*k), stroke_fill=(18, 8, 24))
    for s, e, ws in tl.CAPS:
        if s <= t < e:
            size = 104; F = font(size); gap = 34*k; hh = int(260*k); tot = lambda: sum(F.getlength(x[0]) for x in ws)+gap*(len(ws)-1)
            while tot() > w*.82: size -= 4; F = font(size)
            z = 1+.16*max(0, 1-(t-s)/.1); L = Image.new('RGBA', (w, hh)); d = ImageDraw.Draw(L); x = (w-tot())/2; on = max((j for j, q in enumerate(ws) if q[1] <= t+.02), default=0)
            for j, (tx, at, hot) in enumerate(ws): d.text((x, hh/2), tx, font=F, anchor='lm', fill=((P if hot else Y) if j == on else W_)+(255,), stroke_width=int(13*k), stroke_fill=(18, 8, 24, 255)); x += F.getlength(tx)+gap
            L = L.resize((int(w*z), int(hh*z)), Image.LANCZOS); im.paste(L, ((w-L.width)//2, int(1500*k)-L.height//2), L)
    ff.stdin.write(np.asarray(im).tobytes())
ff.stdin.close(); ff.wait()
