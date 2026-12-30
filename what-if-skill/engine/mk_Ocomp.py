# comp for the cold open shots: soft painted set, moving drawings, rain, push-in, hits
import cv2, numpy as np, sys, os; H = os.path.dirname(os.path.abspath(__file__)); from paint import paint
from mk_Acomp import over, zoom, zl
CFG = dict(O2=dict(dur=4.18, blur=1.0, z=(1, 1.12), c=(.36, .42), rain=1, bloom=1), O3=dict(dur=3.06, blur=.4, z=(1, 1.09), c=(.5, .5), rain=.7), O4=dict(dur=2.40, blur=.8, z=(1.04, 1.0), c=(.5, .6), rain=.8, hit=(1.32,), amp=20), O5=dict(dur=3.48, blur=3.2, z=(1, 1.07), c=(.55, .5), rain=.4, hit=(1.45,), amp=14), O6=dict(dur=7.12, blur=.8, z=(1, 1.14), c=(.48, .55), rain=.7, hit=(2.42, 5.86), amp=16, bloom=1), O7=dict(dur=1.92, blur=1.0, z=(1.0, 1.08), c=(.5, .4), rain=1, bloom=1, hit=(1.25,), amp=5), O8=dict(dur=2.18, blur=4, z=(1, 1.06), c=(.5, .6), rain=1, bloom=1), AM=dict(dur=1.1, blur=1.2, z=(1, 1.05), c=(.45, .4), rain=1, bloom=1), N1=dict(dur=.92, blur=4, z=(1, 1.10), c=(.5, .5), rain=1, bloom=1), N3=dict(dur=.9, blur=5, z=(1, 1.06), c=(.5, .5), rain=1, bloom=1), NP=dict(dur=1.7, blur=4, z=(1, 1.05), c=(.5, .5), rain=1, bloom=1), O9=dict(dur=2.74, blur=4, z=(1, 1.07), c=(.5, .45), rain=1, bloom=1))
TZ = (1.75, 640, 340); _b = {}; ss = lambda t, a, b: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - a) / (b - a))))
def rain(im, t, k, n, ln, wd, sp, op, seed):
    h, w = im.shape[:2]; r = np.random.default_rng(seed); L = np.zeros((h, w), np.float32); x = r.uniform(0, 1400, n); p = r.uniform(0, 1, n)
    for i in range(n): y = ((p[i] + t * sp) % 1) * 900 - 90; X = x[i] - y * .06; cv2.line(L, (int(X * k * 16), int(y * k * 16)), (int((X - ln * .06) * k * 16), int((y + ln) * k * 16)), float(op), max(1, round(wd * k)), cv2.LINE_AA, 4)
    return im + (np.array([1, .93, .88]) - im) * L[..., None]
def frame(sh, t):
    c = dict(CFG[sh.split('_')[0]]); full = sh; pre = 'may' if sh == 'AM' else 'act'; tight = '_' in sh; D = f'{H}/frames/{sh}/'; rd = lambda f: cv2.imread(D + f, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    sh = sh.split('_')[0]
    if full not in _b:
        b = paint((rd('bg.png')[..., :3] * 255).astype(np.uint8), sp=4, sr=12, mix=.6, ink=0).astype(np.float32) / 255; k = b.shape[1] / 1280
        if c.get('bloom'): br = b * np.clip((b.max(2) - .74) / .2, 0, 1)[..., None]; g = cv2.GaussianBlur(br, (0, 0), 9 * k) * .5 + cv2.GaussianBlur(br, (0, 0), 34 * k) * .75
        b = cv2.GaussianBlur(b, (0, 0), c['blur'] * k); _b[full] = b + g if c.get('bloom') else b
    b = _b[full]; h, w = b.shape[:2]; k = w / 1280; u = ss(t, 0, c['dur']); f = int(t * 12 + 1e-6); hit = max([0] + [np.exp(-(t - q) * 6) * (t >= q) for q in c.get('hit', ())]); A = c.get('amp', 0) * k * hit; dx, dy = A * np.sin(t * 83) * .6, A * np.cos(t * 71); z = c['z'][0] + (c['z'][1] - c['z'][0]) * u; cx, cy = c['c']; rn = c['rain']
    b = zoom(b, 1 + (z - 1) * .6 if z > 1 else z, cx, cy, dx * .5, dy * .5); b = rain(b, t, k, int(220 * rn), 16, .7, 1.0, .20, 1)
    if sh == 'O2': b = over(b, zl(rd(f"{'c2' if full == 'O2_t2' else 'cr'}_{f % (6 if full == 'O2_t2' else 12):03d}.png"), 1 + (z - 1) * .8, cx, cy, dx, dy)); b = rain(b, t, k, int(120 * rn), 30, 1.0, 1.35, .26, 2)
    if sh == 'O4' and t < 1.32:   # its shadow arrives before the word does
        q = min(1, max(0, (t - .2) / 1.1)); m = np.zeros((h, w), np.float32); cv2.ellipse(m, (int(.5 * w), int(.80 * h)), (int(w * (.10 + .19 * q)), int(h * (.022 + .045 * q))), 0, 0, 360, 1, -1); b = b * (1 - .62 * q ** .7 * cv2.GaussianBlur(m, (0, 0), (14 - 9 * q) * k))[..., None]
    if sh == 'NP':
        import mk_Acomp; im = mk_Acomp.frame(t + 1.7).astype(np.float32) / 255; b = cv2.GaussianBlur(cv2.resize(im[int(.02 * h):int(.62 * h), int(.02 * w):int(.62 * w)], (w, h)), (0, 0), 7 * k)
    if sh == 'O3':   # red read-line runs down the plate, clipped to it
        v = ss(t, .95, 2.5); py, px = np.mgrid[0:h, 0:w].astype(np.float32) / k; y = 95 + 470 * v; y = (y - TZ[2]) * TZ[0] + 360 if tight else y; zz = TZ[0] if tight else 1; L = np.exp(-((py - y) / 3) ** 2) + .35 * np.exp(-((py - y) / 26) ** 2) * (py < y); L = L * (np.abs(px - 640) < 372 * z * zz) * (.95 < t < 2.5); b = b * (1 - .5 * L[..., None]) + L[..., None] * np.array([.35, .30, 1.0]) * .8
    l = rd(f'{pre}_{f:03d}.png') if not (sh == 'O2' and tight) else np.zeros((h, w, 4), np.float32)
    if sh == 'NP':   # fill the phone with the stadium shot itself
        key = np.clip((np.minimum(l[..., 0], l[..., 2]) - l[..., 1] - .3) / .3, 0, 1) * l[..., 3]; ys, xs = np.where(key > .5); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); import mk_Acomp; im = mk_Acomp.frame(t + 1.7).astype(np.float32) / 255; hh, ww = im.shape[:2]; im = im[int(.10 * hh):int(.66 * hh), int(.04 * ww):int(.04 * ww) + int(.56 * hh * (x1 - x0) / (y1 - y0))]; im = cv2.resize(im, (x1 - x0 + 1, y1 - y0 + 1), interpolation=cv2.INTER_AREA); q = np.zeros_like(l[..., :3]); q[y0:y1 + 1, x0:x1 + 1] = im * 1.08; cv2.circle(q, (int(x0 + 34 * k), int(y0 + 24 * k)), int(6 * k), (.25, .25, 1.) if int(t * 2.5) % 2 == 0 else (.2, .2, .4), -1, cv2.LINE_AA); l[..., :3] = l[..., :3] * (1 - key[..., None]) + q * key[..., None]
    b = over(b, zl(l, z, cx, cy, dx, dy)); b = rain(b, t, k, int(60 * rn), 48, 1.3, 1.9, .30, 3); b = b * (1 + .25 * hit * (sh in ('O4', 'O6')))
    py, px = np.mgrid[0:h, 0:w].astype(np.float32) / k; v = 1 - .34 * np.clip(np.hypot((px - 640) / 760, (py - 340) / 470) - .55, 0, 1)[..., None]; b = np.clip(b * v, 0, 1); g = b.mean(2, keepdims=True); b = g + (b - g) * .86; b = np.clip(b, 0, 1) ** .95; b = b * .82 + .18 * (b * b * (3 - 2 * b)); return (np.clip(b, 0, 1) * 255).astype(np.uint8)
if __name__ == '__main__':
    im = [cv2.resize(frame(q.split(':')[0], float(q.split(':')[1])), (960, 540), interpolation=cv2.INTER_AREA) for q in sys.argv[2:]]; im += [im[0] * 0] * (len(im) % 2); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(im[i:i + 2]) for i in range(0, len(im), 2)]))
