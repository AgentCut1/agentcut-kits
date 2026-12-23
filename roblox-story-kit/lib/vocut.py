"""Best take per line, tight pauses -> <ep>/out/voice.mp3 + <ep>/vo/lines.json [(take, in, out, at, end, 'N', text)].
Run: python vocut.py <ep dir> [speed=1.1]
Needs <ep>/vo/vo_text.txt (one spoken line per row), takes t1.mp3 t2.mp3 ... with Whisper json (word_timestamps) beside them.
Optional <ep>/vo/gaps.json {"line text start": seconds after it}. Default gap 0.16 s."""
import sys, os, json, re, glob, difflib, subprocess
import numpy as np, librosa, soundfile as sf
from num2words import num2words
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from story import silences
EP = sys.argv[1]; SPEED = float(sys.argv[2]) if len(sys.argv) > 2 else 1.1; SR = 44100; V = EP+'/vo/'
LINES = [l.strip() for l in open(V+'vo_text.txt', encoding='utf8') if l.strip()]
GAPS = json.load(open(V+'gaps.json', encoding='utf8')) if os.path.exists(V+'gaps.json') else {}
TAKES = sorted(os.path.basename(p)[:-4] for p in glob.glob(V+'t[0-9].mp3'))


def spoken(tok):
    """whisper digits -> words the narrator said (times like 1159 -> eleven fifty nine)"""
    if re.fullmatch(r'\d{3,4}', tok) and int(tok[-2:]) < 60 and int(tok[:-2]) <= 12: h, m = int(tok[:-2]), int(tok[-2:]); return num2words(h)+(' '+num2words(m) if m else '')
    return num2words(int(tok)) if tok.isdigit() else tok


letters = lambda s: re.sub(r'[^a-z]', '', s.lower())


def align(take):
    W = [w for s in json.load(open(V+take+'.json', encoding='utf8'))['segments'] for w in s['words']]
    for i in range(len(W)-1):  # "4 000" -> 4000
        if W[i]['word'].strip().isdigit() and W[i+1]['word'].strip() == '000': W[i]['word'] += '000'; W[i+1]['word'] = ''
    hs, hi = '', []
    for i, w in enumerate(W):
        t = ' '.join(spoken(x) for x in re.findall(r"[A-Za-z']+|\d+", w['word'])); t = letters(t); hs += t; hi += [i]*len(t)
    rs, ri = '', []
    for k, l in enumerate(LINES): t = letters(re.sub(r'\[[^\]]*\]', '', l)); rs += t; ri += [k]*len(t)
    sm = difflib.SequenceMatcher(None, rs, hs, autojunk=False); span = {}
    for a, b, n in sm.get_matching_blocks():
        for j in range(n): k = ri[a+j]; wi = hi[b+j]; lo, up = span.get(k, (wi, wi)); span[k] = (min(lo, wi), max(up, wi))
    cover = {k: sum(1 for a, b, n in sm.get_matching_blocks() for j in range(n) if ri[a+j] == k)/max(1, ri.count(k)) for k in range(len(LINES))}
    return W, span, cover


def tight(y, sp, keep=.12):
    h = int(.01*SR); e = np.array([np.sqrt(np.mean(y[i:i+h]**2)) for i in range(0, len(y)-h, h)]); q = e < e.max()*.02; o = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        n = j-i; o.append(y[i*h:j*h] if not q[i] or n*.01 <= keep else np.concatenate([y[i*h:(i+int(keep*50))*h], y[(j-int(keep*50))*h:j*h]])); i = j
    y = np.concatenate(o+[y[len(q)*h:]]).astype(np.float32)
    return y if sp == 1 else np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=tempo={sp}:formant=preserved', '-f', 'f32le', '-'], input=y.tobytes(), capture_output=True).stdout, np.float32).copy()


AU = {t: librosa.load(V+t+'.mp3', sr=SR)[0] for t in TAKES}; SIL = {t: silences(V+t+'.mp3') for t in TAKES}; AL = {t: align(t) for t in TAKES}
out, spec, t = [], [], 0
for k, line in enumerate(LINES):
    cands = []
    for tk in TAKES:
        W, span, cover = AL[tk]
        if k not in span: continue
        i0, i1 = span[k]; a, b = W[i0]['start'], W[i1]['end']; nx = W[i1+1]['start'] if i1+1 < len(W) else len(AU[tk])/SR
        for p, q in SIL[tk]:
            if p-.05 <= a < q < b: a = q  # whisper starts words early over silence
        ends = [p for p, q in SIL[tk] if b-.45 < p <= max(nx, b)+.1]; b = min(ends[0], nx) if ends else nx
        a = max(0, a-.03); b += .05; y = AU[tk][int(a*SR):int(b*SR)]
        p0 = librosa.pyin(librosa.resample(y, orig_sr=SR, target_sr=16000), fmin=65, fmax=500, sr=16000)[0]; p0 = p0[~np.isnan(p0)]
        spread = np.ptp(np.percentile(12*np.log2(p0), [10, 90])) if len(p0) > 3 else 0; cands.append((spread+20*cover[k], tk, a, b, y))
    sc, tk, a, b, y = max(cands, key=lambda c: c[0]); y = tight(y, SPEED); n = int(.008*SR); y[:n] *= np.linspace(0, 1, n); y[-4*n:] *= np.linspace(1, 0, 4*n)
    r = librosa.feature.rms(y=y)[0]; y = y*(.11/np.sqrt(np.mean(r[r > r.max()*.15]**2)))
    gap = next((v for key, v in GAPS.items() if line.startswith(key)), .16)
    out += [y, np.zeros(int(gap*SR), np.float32)]; spec.append((tk, round(a, 3), round(b, 3), round(t, 3), round(t+len(y)/SR, 3), 'N', line)); t += len(y)/SR+gap
    print(f'{spec[-1][3]:6.2f} {tk} {len(y)/SR:5.2f}s {"/".join(f"{c[0]:.0f}" for c in cands)}  {line[:70]}')
os.makedirs(EP+'/out', exist_ok=True); sf.write(EP+'/out/voice.wav', np.clip(np.concatenate(out), -1, 1), SR); json.dump(spec, open(V+'lines.json', 'w'), indent=0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', EP+'/out/voice.wav', '-af', 'highpass=f=80,acompressor=threshold=-22dB:ratio=3:attack=4:release=90,loudnorm=I=-15:TP=-1.5', '-b:a', '192k', EP+'/out/voice.mp3'], check=True)
n = sum(len(re.sub(r'\[[^\]]*\]', '', l).split()) for l in LINES); print(f'{t:.1f}s, {n} words, {n/t*60:.0f} wpm')
