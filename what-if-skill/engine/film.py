"""One command for every step. SEC is the name of your film_<SEC>.py file.
python film.py check              what is installed, what is missing
python film.py list  SEC          every shot with its time (stops at the first words it cannot find)
python film.py sheet SEC [ids]    one still per shot on one page -> out/SEC.jpg
python film.py draw  SEC [ids]    every drawing of every shot (slow, picks up where it stopped)
python film.py motion SEC ids     4 moments of each shot -> out/SEC_motion.jpg
python film.py pops  SEC          things that pop in or out
python film.py movie SEC [music.mp3]  -> out/SEC.mp4"""
import sys, os, json, shutil, subprocess, glob; H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H); FPS = 25
def blender():
    c = [os.environ.get('BLENDER'), shutil.which('blender'), '/Applications/Blender.app/Contents/MacOS/Blender'] + sorted(glob.glob('C:/Program Files/Blender Foundation/Blender*/blender.exe'), reverse=True)
    return next((q for q in c if q and os.path.exists(q)), None)
def run(sec, mode, ids, n):
    b = blender()
    if not b: raise SystemExit('Blender is missing: python film.py check')
    os.makedirs('frames', exist_ok=True); todo = list(range(n))
    for go in range(3):   # a worker can crash when the graphics card runs out of memory: try those again, alone the last time
        P = []
        for i in todo:
            f = open(f'frames/{sec}_{i}.log', 'w'); p = subprocess.Popen([b, '-b', '--factory-startup', '-P', 'fr.py', '--', sec, mode, f'w={i}/{n}', *ids], stdout=f, stderr=subprocess.STDOUT); P.append((p, f))
            if go == 2: p.wait()
        for p, f in P: p.wait(); f.close()
        todo = [i for i in todo if 'F DONE' not in (t := open(f'frames/{sec}_{i}.log', errors='replace').read()) and not any(q in t for q in ('Traceback', 'NOT FOUND'))]
        if not todo: break
        print(f'{len(todo)} worker(s) crashed, trying again', flush=True)
    L = [l.rstrip() for i in range(n) for l in open(f'frames/{sec}_{i}.log', errors='replace')]; bad = [l for l in L if l.startswith(('Error', 'Traceback', 'ANCHOR', 'SystemExit', 'NameError', 'SyntaxError', 'KeyError', 'TypeError')) or 'NOT FOUND' in l]
    [print(l[:900]) for l in L if l.startswith('F ') and mode == 'list']; [print(l[:900]) for l in bad]
    if bad: raise SystemExit(f'{len(bad)} problem(s), see frames/{sec}_*.log')
    if sum(l == 'F DONE' for l in L) != n: raise SystemExit(f'the renderer stopped early, see frames/{sec}_*.log')
def shots(sec): return json.load(open(f'frames/F/{sec}.json'))
def check():
    ok = True
    def row(n, good, fix): nonlocal ok; ok &= bool(good); print(('OK      ' if good else 'MISSING ') + n + ('' if good else '  ->  ' + fix))
    b = blender(); v = subprocess.run([b, '--version'], capture_output=True, text=True).stdout.split('\n')[0] if b else ''
    row('Blender 5 (the engine draws with it) ' + v, b and int(v.split()[1].split('.')[0]) >= 5, 'free, blender.org. Set BLENDER to its path if it is somewhere unusual')
    row('ffmpeg', shutil.which('ffmpeg'), 'free, ffmpeg.org')
    for m, p in (('numpy', 'numpy'), ('cv2', 'opencv-python')):
        try: __import__(m); g = 1
        except ImportError: g = 0
        row('python ' + p, g, f'pip install {p}')
    import importlib.util as u; print(('OK      ' if u.find_spec('whisper') else 'LATER   ') + 'python openai-whisper  (only to time a real voice: pip install openai-whisper)')
    print('Tested on Windows 11 with Blender 5.2.' if os.name == 'nt' else 'Only tested on Windows 11. This computer is something else: try the example first.'); return ok
def picture(a):
    import cv2, fcomp; cv2.setNumThreads(2); im = fcomp.frame(*a); return (im if im.shape[1] == 1920 else cv2.resize(im, (1920, 1080), interpolation=cv2.INTER_CUBIC)).tobytes()
def movie(sec, music):
    import numpy as np, fcomp; M = shots(sec); end = M[-1]['t'] + M[-1]['dur']; T = [round(m['t'] * FPS) for m in M]; os.makedirs('out', exist_ok=True); v = 'vo2/voice.wav'; A = []; F = ''; L = []
    miss = [m['id'] for m in M if not os.path.exists(f"frames/F/{m['id']}/done")]
    if miss: raise SystemExit(f'{len(miss)} shots are not drawn yet: python film.py draw {sec}')
    snd = [('v', v, 0, 0)] if os.path.exists(v) else []; snd += [('m', music, 0, -20)] if music else []; lost = set()
    for m in M:
        for t, name, *g in m['o'].get('fx', ()):
            q = next(iter(glob.glob(f'sfx/{name}.*')), None); snd.append((name, q, m['t'] + fcomp.warp.unwarp(t, m['o'], m['dur']), g[0] if g else -8)) if q else lost.add(name)
    if lost: print('no sound file in sfx/ for:', ', '.join(sorted(lost)))
    for i, (n, p, t, g) in enumerate(snd): A += ['-i', p]; F += f'[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(t * 1000)}:all=1[a{i}];'; L.append(f'[a{i}]')
    a = ['-filter_complex', F + ''.join(L) + f'amix=inputs={len(L)}:normalize=0,alimiter=limit=0.9,apad[a]', '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '256k'] if snd else []
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', str(FPS), '-i', '-', *A, *a, *(['-shortest'] if snd else []), '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'out/{sec}.mp4'], stdin=subprocess.PIPE)
    J = [(M[k], max(0, f / FPS - M[k]['t'])) for f in range(round(end * FPS)) for k in [max(0, int(np.searchsorted(T, f, 'right')) - 1)]]
    from multiprocessing import Pool
    with Pool(min(6, max(1, (os.cpu_count() or 2) // 2))) as p:
        for i in range(0, len(J), 240):   # in batches, so a long film does not fill the memory
            for im in p.imap(picture, J[i:i + 240], 12): e.stdin.write(im)
            print(f'{min(i + 240, len(J))} of {len(J)} frames', flush=True)
    e.stdin.close(); assert e.wait() == 0; print(f'out/{sec}.mp4', round(end, 1), 's')
if __name__ == '__main__':
    if len(sys.argv) < 2 or (sys.argv[1] != 'check' and len(sys.argv) < 3): raise SystemExit(__doc__)
    md, a = sys.argv[1], sys.argv[2:]; n = min(4, max(1, (os.cpu_count() or 2) // 3)) if os.name == 'nt' else 1; os.makedirs('out/al', exist_ok=True)
    if md == 'check': sys.exit(0 if check() else 1)
    sec = a[0]; ids = a[1:]; py = lambda *q: subprocess.run([sys.executable, *q], check=True)
    if md == 'list': run(sec, 'list', [], 1)
    elif md == 'sheet': run(sec, 'still', ids, n); py('fcomp.py', 'sheet', sec, f'out/{sec}.jpg', *ids); print('look at', ', '.join(sorted(glob.glob(f'out/{sec}*.jpg'))))
    elif md == 'draw': run(sec, 'render', ids, n); print('drawn')
    elif md == 'motion': py('fcomp.py', 'motion', sec, f'out/{sec}_motion.jpg', *ids); print(f'look at out/{sec}_motion.jpg')
    elif md == 'pops': py('pop.py', sec)
    elif md == 'movie': movie(sec, ids[0] if ids else None)
    else: raise SystemExit(__doc__)
