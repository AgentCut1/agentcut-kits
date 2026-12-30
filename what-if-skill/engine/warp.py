# Slow motion on the big blows: shot time -> drawing time. Freeze on contact, crawl, then catch up. Used by the renderer (fr.py), the picture (fcomp.py) and the sound (mk_mix.py)
def power(o, q):   # how hard this hit is, 0..1
    a = o.get('amp', 9); return 1.0 if o.get('flash') or a >= 14 else .6 if a >= 9 else .35 if a >= 6 else .15
def big(o, dur):   # the one hit in a shot that gets the slow motion
    H = list(o.get('hit', ())); L = [q for i, q in enumerate(H) if power(o, q) >= 1 and (i + 1 == len(H) or H[i + 1] - q > .8) and (i == 0 or q - H[i - 1] > .5) and q < dur - .2]; return L[0] if L and not o.get('nowarp') else None
FZ, SLOW, LEN, UP = .09, .34, .50, 1.7
def warp(t, o, dur):
    q = big(o, dur)
    if q is None or t <= q: return t
    d = t - q; k0 = .03; rest = dur - q
    if d < FZ: return q + k0 * d / FZ
    s = k0 + SLOW * (min(d, FZ + LEN) - FZ)
    if d <= FZ + LEN: return q + s
    lag = FZ + LEN - s; e = d - FZ - LEN; c = lag / (UP - 1); return q + s + (UP * e if e < c else UP * c + e - c)
def unwarp(t, o, dur):   # moment in the shot when the drawing time t is on screen
    a, b = t, t + 1
    for _ in range(24): m = (a + b) / 2; a, b = (m, b) if warp(m, o, dur) < t else (a, m)
    return a
if __name__ == '__main__':
    o = dict(hit=(.4,), amp=18); T = [i / 100 for i in range(250)]; w = [warp(t, o, 2.5) for t in T]; assert all(a <= b + 1e-9 for a, b in zip(w, w[1:])) and abs(w[-1] - T[-1]) < 1e-6 and abs(warp(unwarp(.6, o, 2.5), o, 2.5) - .6) < 1e-3 and max(t - x for t, x in zip(T, w)) > .3; print('ok lag', round(max(t - x for t, x in zip(T, w)), 2))
