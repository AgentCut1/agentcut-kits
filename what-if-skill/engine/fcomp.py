# Film compositor: painted soft set + moving drawings + push-in, hits, rain, light, grade. python fcomp.py sheet <section> out.jpg [ids] | motion <section> out.jpg ids
import cv2, numpy as np, json, os, sys; H = os.path.dirname(os.path.abspath(__file__)); from paint import paint; from mk_Acomp import over, zoom, zl
from mk_Ocomp import rain
import warp
FR = H + '/frames/F'; ss = lambda t, a, b: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - a) / (b - a + 1e-9)))); _bg = {}; _act = {}
LOOK = dict(day=(.86, 1.0, (.42, .66, .92), .18), noon=(.88, 1.0, (.6, .72, .85), .12), cold=(.84, .98, (1, 1, .94), .08), home=(.88, 1.0, (.40, .66, .95), .16), dusk=(.88, 1.02, (.45, .50, .95), .14), night=(.88, 1.10, (.95, .75, .55), .10), rain=(.86, 1.05, (0, 0, 0), 0), warmn=(.88, 1.06, (.3, .5, .9), .10), yel=(1.04, 1.17, (.45, .90, 1.0), .13), yeld=(.95, 1.12, (.3, .6, .8), .06), rb=(1.06, 1.06, (.45, .80, 1.0), .12), rbd=(1.02, 1.08, (.75, .65, .3), .08), shop=(1.02, 1.10, (.35, .62, 1.0), .14))
_G = {}
def grid(h, w):
    if (h, w) not in _G: k = w / 1280; py, px = np.mgrid[0:h, 0:w].astype(np.float32) / k; _G[h, w] = (px, py, np.clip(np.hypot((px - 640) / 760, (py - 345) / 470) - .55, 0, 1)[..., None], np.clip(1 - np.hypot((px - 220) / 800, (py - 10) / 540), 0, 1)[..., None] ** 1.5)
    return _G[h, w]
def _mv(a, b):   # several workers may paint the same set at once: the first one wins
    import time
    for _ in range(40):
        try: os.replace(a, b); return
        except PermissionError:
            time.sleep(.1)
            if os.path.exists(b) and os.path.getsize(b) > 1000:
                try: os.remove(a)
                except OSError: pass
                return
def cel(b):   # older painted sets: squeezed into flat tones with violet shadows, so they sit next to the cel rooms
    b = cv2.pyrMeanShiftFiltering(cv2.resize(b, (1280, 720), interpolation=cv2.INTER_AREA), 5, 16); b = cv2.resize(b, (1920, 1080), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
    v = b.max(2, keepdims=True); g = np.clip(v, 0, 1) ** .72; n = 7; q = g * n; f = np.floor(q); r = q - f; r = np.clip((r - .5) * 9 + .5, 0, 1); q = (f + r) / n; b = b / (v + 1e-4) * (.06 + .97 * q); sh = np.clip(1 - q * 2.2, 0, 1); b = b * (1 - .45 * sh) + sh * .45 * np.array([.36, .16, .22], np.float32) * (.5 + q); y = b.mean(2, keepdims=True); return np.clip(y + (b - y) * 1.12, 0, 1) * 255
def bg(m):
    key = open(f"{FR}/{m['id']}/bg.txt").read(); bl = m['o'].get('blur'); bl = float(np.clip(1.5 / m['H'], .3, 2.2)) if bl is None else bl; k_ = (key, round(bl, 2))
    if k_ not in _bg:
        if len(_bg) > 3: _bg.pop(next(iter(_bg)))
        pf = f'{FR}/pt_{key}.png'
        if not os.path.exists(pf): cv2.imwrite(pf + f'.{os.getpid()}.png', cv2.imread(f'{FR}/bg_{key}.png')[..., :3] if m['light'][:2] == 'rb' else paint(cv2.imread(f'{FR}/bg_{key}.png')[..., :3], sp=3, sr=9, mix=.55, ink=0)); _mv(pf + f'.{os.getpid()}.png', pf)
        b = cv2.imread(pf); b = (b if m['light'][:2] == 'rb' else cel(b)).astype(np.float32) / 255; b = b * np.array([.74, .50, .44], np.float32) + np.clip((b[..., 2:] - .86) / .14, 0, 1) * (b[..., 2:] > b[..., :1] + .15) * np.array([.05, .30, .42], np.float32) if m['light'] == 'rain' else b; k = b.shape[1] / 1280
        if m['light'] in ('rain', 'warmn', 'night', 'yel', 'yeld', 'rb', 'rbd', 'shop'): br = b * np.clip((b.max(2) - .92) / .2, 0, 1)[..., None]; g = cv2.GaussianBlur(br, (0, 0), 9 * k) * .5 + cv2.GaussianBlur(br, (0, 0), 34 * k) * .75
        else: g = 0
        _bg[k_] = cv2.GaussianBlur(b, (0, 0), bl * k) + g if bl > .1 else b + g
    return _bg[k_]
def act(m, t):
    n = m['n']; f = int(t * 12 + 1e-6); f = f % n if m['o'].get('loop') else min(f, n - 1); p = f"{FR}/{m['id']}/act_{f:03d}.png"
    if not os.path.exists(p): c = sorted(q for q in os.listdir(f"{FR}/{m['id']}") if q.startswith('act_')); p = f"{FR}/{m['id']}/{c[0]}"
    if p not in _act: _act.clear(); _act[p] = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    if len(_act) and p != _al[0]:   # small silhouette for the glitch scan (pop.py), so it need not read the big drawings again
        _al[0] = p; q = f"{H}/out/al/{m['id']}_{f:03d}.png"; os.path.exists(q) or cv2.imwrite(q, cv2.resize((_act[p][..., 3] * 255).astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA))
    return _act[p]
_hp = {}; _al = ['']
def where(m, q):   # screen point of the blow
    i = m['id']
    if i not in _hp: p = f'{FR}/{i}/hp.json'; _hp[i] = json.load(open(p)) if os.path.exists(p) else []
    L = [xy for k, xy in _hp[i] if abs(float(k) - q) < .14]; x, y = L[0] if L else m['o'].get('hp', (.5, .46)); return min(.92, max(.08, x)), min(.85, max(.12, y))
def force(im, m, t):   # impact on the graded picture: impact frames, radial blur, speed lines, shock ring
    o = m['o']; h, w = im.shape[:2]; k = w / 1280
    for q in o.get('hit', ()):
        d = t - q; s = o.get('force', warp.power(o, q))
        if not -.001 <= d < .42 or s < .3: continue
        d = max(0., d); x, y = where(m, q); cx, cy = x * w, y * h; big = s >= 1
        if big and d < .079 and not any(0 < q - p < 1 for p in o['hit']):   # two drawn impact frames: ink on white, then white on ink. Never twice within a second
            g = im.astype(np.float32).mean(2) / 255; g = np.clip((g - .36) * 7 + .5, 0, 1); g = g if d < .039 else 1 - g; r = np.hypot(np.arange(w)[None] - cx, (np.arange(h)[:, None] - cy)); lo, hi = (np.array([40, 22, 30.]), np.array([225, 246, 255.])) if d < .039 else (np.array([28, 18, 26.]), np.array([70, 120, 255.])); im = (lo + (hi - lo) * g[..., None]).astype(np.uint8)
        elif d < (.20 if big else .12):   # the blur flies out from the blow
            u = (.050 if big else .025) * s * (1 - d / (.20 if big else .12)); acc = im.astype(np.float32)
            for j in range(1, 5): z = 1 + u * j; acc += cv2.warpAffine(im, np.float32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            im = (acc / 5).astype(np.uint8)
        if s >= .55:
            f = max(0, 1 - d / (.34 if big else .20)); r = np.random.default_rng(int(d * 25) // 2 + int(q * 100)); L = np.zeros((h, w), np.uint8); n = 46 if big else 26; R = np.hypot(w, h)
            for a in r.uniform(0, 6.283, n): a0 = R * r.uniform(.17, .30) * (1 + .8 * (1 - f)); e = r.uniform(.004, .016) * (1.5 if big else 1); c_, s_ = np.cos, np.sin; cv2.fillPoly(L, [np.int32([(cx + a0 * c_(a), cy + a0 * s_(a)), (cx + R * c_(a - e), cy + R * s_(a - e)), (cx + R * c_(a + e), cy + R * s_(a + e))])], 255, cv2.LINE_AA)
            if d < .32: v = d / .32; cv2.ellipse(L, (int(cx), int(cy)), (int((60 + 520 * v ** .6 * s) * k), int((42 + 330 * v ** .6 * s) * k)), 0, 0, 360, 255, max(1, int(22 * (1 - v) * s * k)), cv2.LINE_AA)
            A = (L.astype(np.float32) / 255 * f * .92)[..., None]; col = np.array([28, 18, 26.]) if big and d < .039 else np.array([226, 248, 255.]); im = (im * (1 - A) + col * A).astype(np.uint8)
    return im
def frame(m, t):
    b = bg(m); h, w = b.shape[:2]; k = w / 1280; px, py, vg, sun_ = grid(h, w); o = m['o']; L = m['light']; d = max(.2, m['dur']); u = t / d; u = u * u * (3 - 2 * u) if o.get('ease', 1) else u
    z0, z1 = o.get('push', (1.0, 1.06)); z = z0 + (z1 - z0) * u; cx, cy = o.get('at', (.5, .38)); z *= o.get('cutz', 1.16) if o.get('cut') and t >= o['cut'] else 1; hit = max([0] + [np.exp(-(t - q) * 5) * (t >= q) for q in o.get('hit', ())]); A = o.get('amp', 9) * 1.5 * k * hit + o.get('shake', 0) * k; dx, dy = A * np.sin(t * 83) * .6, A * np.cos(t * 71); px0, px1 = o.get('pan', (0, 0)); pn = (px0 + (px1 - px0) * u) * k; z += .02 * hit
    for q in o.get('hit', ()):
        s_ = warp.power(o, q)
        if t >= q and s_ >= .3 and t - q < .9: e_ = .13 * s_ * np.exp(-(t - q) * 4.5); wx, wy = where(m, q); cx, cy = cx + (wx - cx) * min(1, e_ * 9), cy + (wy - cy) * min(1, e_ * 9); z += e_
    zb = 1 + (z - 1) * .6 + abs(pn) * 1.2 / w; za = z + abs(pn) * 2.1 / w; b = zoom(b, zb, cx, cy, dx * .5 + pn * .55, dy * .5); rn = o.get('rain', .8 if L == 'rain' else 0)
    if rn: b = rain(b, t, k, int(220 * rn), 16, .7, 1.0, .20, 1)
    a = act(m, t); b = over(b, zl(a, za, cx, cy, dx + pn, dy))
    if rn: b = rain(b, t, k, int(110 * rn), 34, 1.1, 1.6, .28, 3)
    s, g, lc, la = LOOK[L]; b = b + sun_ * np.array(lc, np.float32) * la
    if o.get('red'): r = o['red'] if isinstance(o['red'], (int, float)) else 1; r = r * (.6 + .4 * hit if o.get('hit') else 1) * .5; b = b * (1 - r * np.array([.72, .70, .08], np.float32))
    for q in o.get('flash', ()):
        if 0 <= t - q < .5: b = b + (1 - b) * float(np.exp(-(t - q) * 11)) * .6
    if o.get('fadein'): b = b * ss(t, 0, o['fadein'])
    if o.get('fadeout'): b = b * (1 - ss(t, d - o['fadeout'], d))
    b = np.clip(b * (1 - o.get('vig', .26 if L not in ('rain', 'night') else .36) * vg), 0, 1); gy = b.mean(2, keepdims=True); b = np.clip(gy + (b - gy) * s, 0, 1) ** (1 / g); b = b * .80 + .20 * (b * b * (3 - 2 * b)); return force((np.clip(b, 0, 1) * 255).astype(np.uint8), m, t)
def load(sec): return json.load(open(f'{FR}/{sec}.json'))
def lab(f, s): cv2.putText(f, s, (8, 22), 0, .6, (0, 0, 0), 4); cv2.putText(f, s, (8, 22), 0, .6, (255, 255, 255), 1); return f
def one(a): m, t, W = a; cv2.setNumThreads(2); return lab(cv2.resize(frame(m, t), (W, W * 9 // 16), interpolation=cv2.INTER_AREA), f"{m['id'][:22]} {t:.1f}")
if __name__ == '__main__':
    from multiprocessing import Pool; md, sec, out = sys.argv[1:4]; M = [m for m in load(sec) if os.path.exists(f"{FR}/{m['id']}/bg.txt") and any(q.startswith('act_') for q in os.listdir(f"{FR}/{m['id']}")) and (len(sys.argv) < 5 or any(q in m['id'] for q in sys.argv[4:]))]; W = (640 if len(M) <= 24 else 480) if md == 'sheet' else 480; n = 3 if md == 'sheet' else 4
    J = []
    for m in M:
        if md == 'sheet': J.append((m, min(m['dur'] * .6, m['dur'] - .05), W))
        else: J += [(m, m['dur'] * (i + .5) / 4, W) for i in range(4)]
    with Pool(6) as p: im = p.map(one, J)
    im += [im[0] * 0] * (-len(im) % n)
    pg = 20 if md == 'sheet' and len(im) > 24 else len(im); n = 4 if pg == 20 else n; im += [im[0] * 0] * (-len(im) % n)
    for k, j in enumerate(range(0, len(im), pg)): q = im[j:j + pg]; cv2.imwrite(out if pg != 20 else out[:-4] + f'_{k}.jpg', np.vstack([np.hstack(q[i:i + n]) for i in range(0, len(q), n)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
