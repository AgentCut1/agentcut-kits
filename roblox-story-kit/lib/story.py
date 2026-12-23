"""Shared timeline tools: voice segments -> words, lip sync, blinks, captions. See ep01_bad_luck/tl.py for use."""
import json, math, re, subprocess

BASE = dict(open=1, px=0, py=0, ps=1, by=0, byR=0, byL=0, ba=0, lid=0, flat=0, low=0, mw=1, mo=0, ms=0, sk=0, mx=0, blush=0, sweat=0, teeth=0, happy=0, dizzy=0, tear=0)


def F(**k):
    k = dict(k)
    if 'by' in k: k.setdefault('byR', k['by']); k.setdefault('byL', k['by'])
    return {**BASE, **k}


EX = dict(
    neutral=F(ms=.1, mw=.7), smile=F(ms=.6, mw=.9, by=.15), happy=F(open=0, happy=1, ms=.9, mw=1, by=.35), grin=F(ms=.9, mo=.35, teeth=.8, mw=1.15, by=.2),
    scared=F(open=1.18, ps=.72, by=.55, ba=-20, ms=-.5, mw=.7), sad=F(flat=.18, ba=-16, by=.1, py=.55, ms=-.45, mw=.65), deadpan=F(flat=.5, low=.1, by=-.1, ba=3, mw=.8),
    smug=F(flat=.36, lid=-.2, low=.15, ba=14, by=-.35, ms=.55, sk=.35), shock=F(open=1.3, ps=.5, by=1, ba=-12, mo=.5, mw=.55), angry=F(flat=.22, lid=-.3, ba=24, by=-.5, ms=-.5, mw=.9),
    roar=F(flat=.1, lid=-.3, ba=26, by=-.3, mo=.8, mw=1.1, teeth=.35), hope=F(open=1.12, by=.6, ba=-10, ms=.75, mw=.85, py=-.1), soft=F(flat=.12, ba=-14, by=.3, ms=.1, mw=.6),
    dizzy=F(dizzy=1, mo=.25, mw=.6, ms=-.2, ba=-8), wet=F(open=1.1, tear=1, ba=-20, by=.4, ms=.5, mw=.8), up=F(open=1.25, py=-.95, ps=.7, by=1, ba=-8, mo=.22, mw=.42))


def e(name, **k):
    if 'by' in k: k.setdefault('byR', k['by']); k.setdefault('byL', k['by'])
    return {**EX[name], **k}


def lerp_keys(keys, t):
    """keys = [(time, params)], eased"""
    i = max((j for j, k in enumerate(keys) if k[0] <= t), default=0); a = keys[i]; b = keys[min(i+1, len(keys)-1)]
    if a is b or t <= a[0]: return dict(a[1])
    u = max(0, min(1, (t-a[0])/max(1e-6, b[0]-a[0]))); u = u*u*(3-2*u); return {k: a[1][k]*(1-u)+b[1][k]*u for k in BASE}


def hold(*ks, blend=.12):
    """[(t, face)] -> each face holds, then changes over `blend` s at its time"""
    out = []
    for i, (t, f) in enumerate(ks):
        if i: out.append((t, ks[i-1][1]))
        out.append((min(t+(blend if i else 0), ks[i+1][0]-.001 if i+1 < len(ks) else 1e9), f))
    for a, b in zip(out, out[1:]): assert a[0] <= b[0], (a[0], b[0])
    return out


def silences(path):
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=noise=-38dB:d=0.14', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return list(zip(map(float, re.findall(r'silence_start: ([\d.]+)', r)), map(float, re.findall(r'silence_end: ([\d.]+)', r))))


def words(seg, vo='vo/'):
    """seg = (file, in, out, at, speaker, text) -> [(word, start, end, speaker)] on the timeline, word edges snapped out of silence"""
    f, a, b, at, who, text = seg; W = [w for s in json.load(open(f'{vo}{f}.json', encoding='utf8'))['segments'] for w in s['words']]; S = silences(f'{vo}{f}.mp3'); out = []
    W = [w for w in W if a-.5 <= w['start'] < b-.05 and w['end'] > a+.04]; tk = text.split(); assert len(W) == len(tk), (text, [w['word'] for w in W])
    for w, x in zip(W, tk):
        s, n = max(a, w['start']), min(b, w['end'])
        for p, q in S:
            if p-.03 <= s < q < n: s = q
            if s < p < n <= q+.03: n = p
        out.append((x, at+s-a, at+max(n, s+.08)-a, who))
    return out


VOW = {'a': (.55, 1.0), 'e': (.34, 1.1), 'i': (.3, 1.1), 'o': (.5, .68), 'u': (.36, .58), 'y': (.25, 1.1)}


def lips(ws):
    """words -> mouth keys [(t, mo, mw, teeth)]"""
    K = []
    for x, s, n, _ in ws:
        ph = []
        for c in re.sub(r'[^a-z]', '', x.lower()):
            v = (*VOW[c], 0) if c in VOW else (0, .8, 0) if c in 'mbp' else (.14, 1, .45) if c in 'fvszct' else (.17, .6, 0) if c == 'w' else None
            if v and (not ph or ph[-1] != v): ph.append(v)
        ph = ph or [(.2, .8, 0)]; K.append((s-.04, 0, .8, 0)); d = (n-s)/len(ph)
        for i, v in enumerate(ph): K.append((s+d*(i+.4), *v))
        K.append((n+.05, 0, .8, 0))
    return sorted(K)


def mouth(K, t):
    if not K or t < K[0][0] or t > K[-1][0]: return None
    i = max(j for j, k in enumerate(K) if k[0] <= t); a = K[i]; b = K[min(i+1, len(K)-1)]
    if b[0]-a[0] > .3 and a[1] == b[1] == 0: return None
    u = 0 if b[0] <= a[0] else (t-a[0])/(b[0]-a[0]); return [a[j]*(1-u)+b[j]*u for j in (1, 2, 3)]


def face(keys, K, t, seed=0):
    f = lerp_keys(keys, t); m = mouth(K, t)
    if m: f.update(mo=m[0], mw=m[1]*(.75+.25*f['mw']), teeth=m[2])
    if f['teeth'] < .08: f['teeth'] = 0
    b = (t+seed*1.37) % 2.9  # blink
    if b < .16 and f['open'] > .6 and f['dizzy'] < .5: f['open'] *= abs(b-.08)/.08
    return {k: round(v, 3) for k, v in f.items()}


def captions(ws, hot=(), cuts=()):
    """group words into 1-3 word cards: [(start, end, [(text, lights up, hot)])]"""
    C = []; cur = []
    for i, w in enumerate(ws):
        if cur and (len(cur) == 3 or sum(len(x[0])+1 for x in cur)+len(w[0]) > 14 or w[1]-cur[-1][2] > .25 or w[3] != cur[-1][3] or cur[-1][0][-1] in '.,?!'): C.append(cur); cur = []
        cur.append(w)
    C.append(cur); out = []
    for i, c in enumerate(C):
        nx = C[i+1][0][1] if i+1 < len(C) else 1e9; out.append((c[0][1], min(nx, c[-1][2]+.35), [(x.upper(), s, re.sub(r'\W', '', x.lower()) in hot) for x, s, *_ in c]))
    return out
