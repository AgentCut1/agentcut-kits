# comp shot A at 24/25 fps from the 12 fps drawings: parallax push-in, stage light cones, bloom, rain in 3 depths, grade
import cv2, numpy as np, sys, os; H = os.path.dirname(os.path.abspath(__file__)); D = H + '/frames/A/'; from paint import paint
rd = lambda f: cv2.imread(D + f, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
def over(b, l): a = l[..., 3:]; return b * (1 - a) + l[..., :3] * a      # Blender PNGs are straight alpha
def zoom(im, z, cx, cy, dx=0, dy=0): h, w = im.shape[:2]; return cv2.warpAffine(im, np.float32([[z, 0, cx * w * (1 - z) + dx], [0, z, cy * h * (1 - z) + dy]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def zl(l, *a): p = l.copy(); p[..., :3] *= p[..., 3:]; p = zoom(p, *a); p[..., :3] /= np.maximum(p[..., 3:], 1e-4); return p
_bg = None
def frame(t, dur=5.7):
    global _bg
    if _bg is None: _bg = paint((rd('bg.png')[..., :3] * 255).astype(np.uint8), sp=4, sr=12, mix=.6, ink=0).astype(np.float32) / 255
    f = min(int(t * 12), 69); f = f if '--still' not in sys.argv else 6; h, w = _bg.shape[:2]; k = w / 1280; u = t / dur; u = u * u * (3 - 2 * u); py, px = np.mgrid[0:h, 0:w].astype(np.float32) / k
    b = _bg.copy(); lum = b.max(2); br = b * np.clip((lum - .74) / .2, 0, 1)[..., None]; bl = cv2.GaussianBlur(br, (0, 0), 9 * k) * .5 + cv2.GaussianBlur(br, (0, 0), 34 * k) * .75; b = cv2.GaussianBlur(b, (0, 0), .8 * k) + bl
    cone = np.zeros((h, w), np.float32)   # two warm stage beams + floodlight shafts
    for x0, y0, x1, x2, y1, s_ in ((250, 96, 285, 440, 452, .34), (560, 96, 280, 440, 452, .24)): q = np.zeros((h, w), np.float32); cv2.fillPoly(q, [np.int32([(x0 * k - 6, y0 * k), (x0 * k + 6, y0 * k), (x2 * k, y1 * k), (x1 * k, y1 * k)])], 1.); cone += cv2.GaussianBlur(q, (0, 0), 5 * k) * s_ * np.clip(1.15 - py / 620, 0, 1)
    b = b + cone[..., None] * np.array([.42, .62, .80]) * .62; b = zoom(b, 1.0 + .11 * u, .36, .5); rr = np.random.default_rng(5); 
    def rain(im, n, ln, wd, sp, op, seed):
        r = np.random.default_rng(seed); L = np.zeros((h, w), np.float32); x = r.uniform(0, 1400, n); p = r.uniform(0, 1, n); 
        for i in range(n): y = ((p[i] + t * sp) % 1) * 900 - 90; X = x[i] - y * .06; cv2.line(L, (int(X * k * 16), int(y * k * 16)), (int((X - ln * .06) * k * 16), int((y + ln) * k * 16)), float(op), max(1, round(wd * k)), cv2.LINE_AA, 4)
        return im + (np.array([1, .93, .88]) - im) * L[..., None]
    b = rain(b, 240, 16, .7, 1.0, .20, 1); m = zl(rd(f'may_{f:03d}.png'), 1.0 + .11 * u, .36, .5); b = over(b, m); b = b + zoom(cone, 1.0 + .11 * u, .36, .5)[..., None] * np.array([.42, .62, .80]) * .22; b = rain(b, 130, 30, 1.0, 1.35, .26, 2)
    b = over(b, zl(rd(f'fr_{f % 18:03d}.png'), 1.0 + .23 * u, .42, .9, 0, 6 * k * u)); b = rain(b, 46, 62, 1.5, 1.9, .34, 3)
    v = 1 - .34 * np.clip((np.hypot((px - 560) / 760, (py - 330) / 470) - .55), 0, 1)[..., None]; b = np.clip(b * v, 0, 1); b = b * .82 + .18 * (b * b * (3 - 2 * b)); return (np.clip(b, 0, 1) * 255).astype(np.uint8)
if __name__ == '__main__': cv2.imwrite(H + '/plates/A_still.png', frame(float(sys.argv[1])))
