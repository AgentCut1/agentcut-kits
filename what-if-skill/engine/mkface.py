# close-up people: morphing drawn head (cursed) + hoodie/jacket bust. Local space: head centre at 0, front = -y.
from mkscene import *
import mkhero; from mathutils.bvhtree import BVHTree
RB = .30; HERO = dict(skin='#F4D9C2', hair='#3A2A2E', wild=1, hairfn=None)
ring_ = lambda h: '#%02X%02X%02X' % tuple(int(int(h[i:i + 2], 16) * q) for i, q in ((1, .90), (3, .84), (5, .84)))
def warp(p, k):   # dough: jaw sags sideways, cheeks bulge, crown narrows
    x, y, z = p; u, v = min(k, 1.15), max(0, k - 1); lo = max(0, min(1, (.06 - z) / .32)); hi = max(0, (z - .08) / .24)
    z -= lo ** 1.6 * (.045 * u + .085 * v) * (1 + .55 * math.sin(x * 9 + .8)); x *= 1 + lo * (.07 * u + .13 * v) - hi * (.03 * u + .07 * v); x += .035 * v * lo + .02 * v * hi; y *= 1 + .05 * lo * k
    return (x, y, z)
def cursed(k3, t, T, F, M_, coll=None, detail=True, vox=.0095, lw=1.0, nm='cz', blink=0, look=(0, 0), hits=(), pal=HERO, mouth=0, brow=0, age=0, ms=None, post=None, geo=None):
    mk = pal.get('mk'); kn, ke, k = k3; ke = .80 + ke * .60; u, v = min(k, 1.1), max(0, k - 1); un, vn, ue, ve = max(0, min(kn, 1.1)), max(0, kn - 1), max(0, min(ke, 1.1)), max(0, ke - 1); b = B(); ball(b, (0, 0, 0), RB, np.ones(3), 52); b.v = [np.array([warp(p, k) for p in V_]) for V_ in b.v]
    if k > .02:
        for (x, z, r, a_) in ((-.17, -.13, .055, 1), (-.215, -.05, .04, .7), (.18, -.11, .062, 1), (.12, -.20, .05, .9), (-.08, -.235, .05, .8), (.225, -.02, .038, .6), (.02, -.27, .045, .7)):   # lumps
            r_ = r * (.55 * u + .55 * v) * a_; y = -math.sqrt(max(.002, RB*RB - x*x - z*z)) * .93; c = warp((x, y, z), k); r_ > .008 and ball(b, c, r_, np.ones(3), 16)
    EAR = []
    if mk: ke = kn = 0
    if ke > .03:
        for i in (-1, 1):   # ears drop
            d = .035 + .075 * ve; e0 = warp((i * .278, .02, .02), k); r_ = .066 * ue + .010 * ve; c1 = (e0[0] + i * (.042 * ue + .008 * ve), .012, e0[2] - .25 * d); c2 = (e0[0] + i * (.030 * ue + .016 * ve), .010, e0[2] - .045 * ue - 1.25 * d); ball(b, c1, r_, np.ones(3), 20, (.74, .46, 1.22)); P.limb(b, [c1, c2], [.040 * ue, .034 * ue + .012 * ve], 14); ball(b, c2, .037 * ue + .013 * ve, np.ones(3), 16, (.95, .6, 1.1)); EAR.append((i, c1, c2, r_))
    L_ = .055 * un + .085 * vn; W_ = .03 + .022 * un + .026 * vn   # nose stretches
    if kn > .02: P.limb(b, [(0, -.285, .035), (.004, -.312 - .02 * un, .0 - L_ * .35), (.012 * vn, -.318 - .035 * un - .02 * vn, -.02 - L_ * .8), (.016 * vn, -.31 - .03 * un - .015 * vn, -.03 - L_)], [.020, .024 + .006 * un, W_, W_ * .82], 16); [ball(b, (.012 * vn + i * W_ * .85, -.30 - .02 * un, -.028 - L_ * .9), W_ * .58, np.ones(3), 14) for i in (-1, 1)]
    if geo: geo(b, lambda p: warp(p, k))
    o = P.fuse(b, nm, T, pal['skin'] if detail else '#D8CDC0', vox, 9); vs = [v_.co.copy() for v_ in o.data.vertices]; bv = BVHTree.FromPolygons(vs, [p.vertices[:] for p in o.data.polygons]); o.data.transform(M_)
    def S_(x, z, off=.003):   # drop a point onto the face from the front
        h = bv.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))[0]; return (x, (h.y if h else -.2) - off, z)
    hq = B(); (pal.get('hairfn') or mkhero.mop)(hq, lambda x, y, z: warp((x, y, z), k), RB); ho = P.fuse(hq, nm + 'hair', T, pal['hair'] if detail else '#54474C', .0085 if detail else .015, 3); ho.data.transform(M_)
    layers = {q: B() for q in ('ink', 'white', 'iris', 'lid', 'blush', 'pore', 'tong')}; el = lambda cx, cz, rx, rz, n=30, sk=0: [(cx + rx * math.cos(q) + sk * math.sin(q), cz + rz * math.sin(q)) for q in np.linspace(0, 2 * math.pi, n + 1)[:-1]]
    def poly(q, pts, off, colr=None): layers[q].add([S_(x, z, off) for x, z in pts], [list(range(len(pts)))], np.ones(3) if colr is None else hexc(colr))
    st = lambda q, pts, w_, off=.003: P.stroke(layers[q], [S_(x, z, off) for x, z in pts], w_ * lw)
    for i in (-1, 1) if mk else ():   # eyes: black oval, heavy lid, short thick brow
        ex, ez = i * .092 + look[0], .018 + look[1] * .5; rx, rz = .030, .046; op = 1 - min(1, blink)
        if op < .15: st('ink', [(ex - .036, ez), (ex, ez - .012), (ex + .036, ez)], .0085)
        else:
            cut = ez + rz * (2 * op - 1); poly('ink', [(x, min(z, cut)) for x, z in el(ex, ez, rx, rz)], .004); op < .9 and st('ink', [(ex - rx * 1.5, cut + .002), (ex, cut + .004), (ex + rx * 1.5, cut + .002)], .0075, .006); op > .35 and poly('white', el(ex + rx * .25, min(ez + rz * .30, cut - .016), rx * .34, rz * .26, 14), .008)
        b_ = .098 + .012 * (op > .8) - .020 * max(0, brow); kn_ = .030 * brow; st('ink', [(ex - i * .040, b_ - kn_), (ex, b_ + .010), (ex + i * .040, b_ + kn_ * .7)], .0135, .005)
    for i in () if mk else (-1, 1):
        g_ = 1 + (.10 * u + .34 * v if i > 0 else -.06 * u - .30 * v); ex, ez = i * (.098 + (.012 * v if i < 0 else -.004 * v)) + look[0], .062 + (.016 * v if i > 0 else -.030 * v) + look[1] * .4; rx, rz = .046 * g_ * pal.get('es', 1), .056 * g_ * pal.get('es', 1); bl = min(1, blink + (.30 * v + .10 * u if i < 0 else 0)); op = 1 - bl
        if detail:
            poly('blush', el(ex, ez - .004, rx * 1.42, rz * 1.34), .0015, pal.get('ring') or ('#E3BFAE' if pal['skin'] == HERO['skin'] else ring_(pal['skin']))); 
        if op < .15: st('ink', [(ex - rx, ez), (ex, ez - rz * .28), (ex + rx, ez)], .0055)
        else:
            E = el(ex, ez, rx, rz); cut = ez + rz * (2 * op - 1) if bl > 0 else 9; E = [(x, min(z, cut)) for x, z in E]; poly('ink', E, .0035); ix, iz = ex + look[0] * .5, ez - .004 + look[1] * .5
            poly('iris', [(x, min(z, cut - .006)) for x, z in el(ex, ez - .003, rx * .80, rz * .84)], .0050, pal.get('iris', '#43406E')); poly('iris', [(x, min(z, cut - .006)) for x, z in el(ex, ez - rz * .36, rx * .60, rz * .40)], .0072, pal.get('iris2', '#6F6BA6')); poly('ink', [(x, min(z, cut - .004)) for x, z in el(ix, iz + .002, rx * .42, rz * .46)], .0095)
            if op > .62: poly('white', el(ex + rx * .30, min(ez + rz * .40, cut - rz * .30), rx * .22, rz * .21, 18), .0125); poly('white', el(ex - rx * .32, ez - rz * .44, rx * .10, rz * .10, 14), .0125)
            top = [(ex - rx * 1.16, min(ez + rz * .42, cut)), (ex - rx * .5, min(ez + rz * .98, cut + .002)), (ex + rx * .3, min(ez + rz * 1.05, cut + .003)), (ex + rx * 1.18, min(ez + rz * .5, cut))]; st('ink', top, .0062, .006)
            if detail: st('pore', [(ex - rx * .9, ez + rz * 1.42), (ex, ez + rz * 1.66), (ex + rx * .9, ez + rz * 1.44)], .0022); st('pore', [(ex - rx * .8, ez - rz * 1.38 - .008 * v), (ex, ez - rz * 1.58 - .012 * v), (ex + rx * .8, ez - rz * 1.36 - .008 * v)], .0024 + .001 * v)
        bz = min(ez + rz * 1.45 + .008, .176); wr = .5 + .5 * min(1, k); br = [(ex - i * rx * 1.05, bz + .026 * wr - .040 * brow - (.0 if i > 0 else .012 * v)), (ex, bz + .024 + (.020 * v if i > 0 else -.004 * v)), (ex + i * rx * (1.25 - (.38 * v if i > 0 else 0)), bz - .008 + (.002 * v if i > 0 else -.006 * v))]; st('ink', br, .0105 + .004 * v, .004); i > 0 and pal['wild'] and mkhero.wild(lambda pts, w: P.stroke(layers['ink'], [S_(ex + x, bz + .020 + z, o2 + .004) for x, z, o2 in pts], w * lw), 1.3, pal['wild'] - 1 if pal['wild'] > 1 else pal['wild'] if pal['wild'] != 2 else 0)
    if kn > 0.02:
        nz = -.03 - L_
        for i in (-1, 1): poly('ink', el(.014 * vn + i * W_ * .52, nz + W_ * -.10, W_ * .25, W_ * .15, 18), .011); st('ink', [(.012 * vn + i * W_ * 1.18, nz + W_ * .85), (.012 * vn + i * W_ * 1.62, nz + W_ * .25), (.012 * vn + i * W_ * 1.25, nz - W_ * .32)], .0040)
        poly('white', el(-W_ * .35, nz + W_ * .95, W_ * .24, W_ * .15, 16), .016)
    elif not mk: st('ink', [(-.008, -.008), (.006, -.018), (.012, -.010)], .0028)
    mz = -.105 if mk else max(-.095 - .088 * un - .078 * vn, -.212 - .035 * u - .10 * v); op = max([mouth] + [1 - abs(t - q - .16) / w_ for q, w_ in zip(hits, (.34, .34, .46))]); mx = .03 * u + .025 * v
    if ms and op <= .12 or ms == 'off':   # drawn mouth shapes for the film
        if ms == 'smile': st('ink', [(mx - .062, mz + .016), (mx - .02, mz - .008), (mx + .02, mz - .008), (mx + .062, mz + .016)], .0056)
        elif ms == 'grin': poly('ink', [(mx - .075, mz + .022), (mx, mz + .012), (mx + .075, mz + .022), (mx + .055, mz - .022), (mx, mz - .038), (mx - .055, mz - .022)], .020); poly('white', [(mx - .064, mz + .016), (mx, mz + .007), (mx + .064, mz + .016), (mx + .054, mz - .004), (mx, mz - .012), (mx - .054, mz - .004)], .024)
        elif ms == 'sad': st('ink', [(mx - .050, mz - .014), (mx - .015, mz + .008), (mx + .018, mz + .008), (mx + .052, mz - .014)], .0056)
        elif ms == 'flat': st('ink', [(mx - .045, mz), (mx, mz + .002), (mx + .045, mz)], .0052)
        elif ms == 'wob': st('ink', [(mx - .050, mz - .006), (mx - .025, mz + .008), (mx, mz - .006), (mx + .025, mz + .008), (mx + .050, mz - .006)], .0054)
        elif ms == 'o': poly('ink', el(mx, mz - .006, .020, .026), .020)
        elif ms == 'howl' and mk: q_ = [(mx + .066 * math.cos(a) * (1.12 - .22 * math.sin(a)), mz - .030 + .062 * math.sin(a)) for a in np.linspace(0, 6.2832, 25)[:-1]]; poly('ink', q_, .020); poly('white', [(mx - .042, mz + .024), (mx + .042, mz + .024), (mx + .036, mz + .010), (mx - .036, mz + .010)], .026); poly('tong', el(mx, mz - .068, .036, .016), .026, '#B8566A')
        elif ms == 'howl': poly('ink', [(mx - .085, mz + .030), (mx, mz + .018), (mx + .085, mz + .030), (mx + .068, mz - .034), (mx, mz - .062), (mx - .068, mz - .034)], .020); poly('white', [(mx - .072, mz + .024), (mx, mz + .013), (mx + .072, mz + .024), (mx + .062, mz + .006), (mx, mz - .004), (mx - .062, mz + .006)], .024); poly('tong', el(mx, mz - .040, .034, .014), .026, '#B8566A')
    elif op > .12: poly('ink', el(mx, mz - .012, .024 + .018 * u, .008 + (.014 + .020 * min(1, u)) * op), .020); poly('tong', el(mx, mz - .014 - (.004 + .010 * min(1, u)) * op, .015 + .006 * u, (.004 + .007 * min(1, u)) * op + .001), .024, '#B8566A')
    else: st('ink', [(mx - .048, mz - .012 * min(1, k)), (mx - .012, mz + .006), (mx + .020, mz + .001), (mx + .052, mz - .016 * min(1, k))], .0052)
    if detail and k < .1 and not mk:
        sk_ = np.array(hexc(pal['skin'])); tint = lambda m_: '#%02X%02X%02X' % tuple(int(255 * min(1, max(0, (q_ * m__ if q_ * m__ <= .0031308 / 1 else q_ * m__)) ** (1 / 2.2))) for q_, m__ in zip(sk_, m_))
        for i in (-1, 1): poly('blush', el(i * .178, -.050, .040, .022, 20), .0016, tint((.96, .66, .60))); [st('pore', [(i * (.160 + .016 * j) - .007, -.060), (i * (.160 + .016 * j) + .007, -.042)], .0018) for j in range(3)]
        poly('blush', [(-.002, .040), (.020, -.004), (.017, -.024), (-.012, -.022), (.004, -.006)], .0018, tint((.80, .62, .60))); st('pore', [(mx - .018, mz - .034), (mx, mz - .038), (mx + .018, mz - .034)], .0024); poly('white', el(-.004, .006, .006, .009, 12), .004)
    if ke > .4:
        for i, c1, c2, r_ in EAR:   # ear folds
            st('ink', [(c1[0] - i * r_ * .20, c1[2] + r_ * .62), (c1[0] + i * r_ * .22, c1[2] + r_ * .72), (c1[0] + i * r_ * .40, c1[2] + r_ * .10), (c1[0] + i * r_ * .22, c1[2] - r_ * .75), (c2[0] + i * r_ * .05, c2[2] + r_ * .30)], .0036); detail and st('pore', [(c1[0] + i * r_ * .02, c1[2] + r_ * .30), (c1[0] + i * r_ * .12, c1[2] - r_ * .15), (c1[0] - i * r_ * .10, c1[2] - r_ * .50)], .0032)
    if detail and k > .4:
        c = min(1, (k - .4) * 1.6)
        for x, z, l_ in ((-.17, -.165, .03), (.185, -.15, .034), (.12, -.245, .028), (-.075, -.275, .026)): p0 = warp((x, 0, z), k); st('pore', [(p0[0] - l_, p0[2] + .004), (p0[0], p0[2] - l_ * .45), (p0[0] + l_, p0[2] + .006)], .0030 * c)
        for j in range(3): st('pore', [(-.045 + .04 * j, .215 - .010 * j), (-.040 + .04 * j, .245)], .0022 * c)
        if v > .3: w0 = warp((.155, 0, -.045), k); poly('blush', el(w0[0], w0[2], .012, .012, 16), .004, '#A8655C'); st('ink', [(w0[0], w0[2] + .004), (w0[0] + .006, w0[2] + .020), (w0[0] + .015, w0[2] + .026)], .0016)
    if post: post(dict(S=S_, st=st, poly=poly, el=el, M=M_, k=k, bv=bv, mx=mx, mz=mz, layers=layers))
    for q, bb in layers.items():
        if not bb.v: continue
        m = dict(ink=F['ink'], white=F['white'], iris=toon('vflat', flat=True, haze=False), blush=toon('vflat', flat=True, haze=False), lid=T, tong=toon('vflat', flat=True, haze=False), pore=toon('pore', col='#9A6656', flat=True, haze=False))[q]; o2 = bb.obj(nm + q, m, False); o2.data.transform(M_); o2.lineart.usage = 'EXCLUDE'
def body(br=0, h=0, PM=None, FL=None, top='#2F62C8', skin='#F4D9C2', hood=1):
    zz = 1.0 + br - .02 * h; b = B(); P.etube(b, [Vector((0, .05, .30)), Vector((0, .05, .62)), Vector((0, .04, .88 + br)), Vector((0, .03, .985 + br)), Vector((0, .02, 1.05 + br)), Vector((0, .02, 1.09 + br))], [.36, .37, .385, .33, .19, .12], [.22, .23, .22, .18, .13, .11], 26)
    for i in (-1, 1): P.limb(b, [Vector((i * .26, .04, .96 + br)), Vector((i * .39, .03, .88 + br)), Vector((i * .47, .02, .66 + br)), Vector((i * .50, -.04, .40))], [.12, .125, .112, .10], 18)
    P.fuse(b, 'hoodie', PM, top, .016, 6)
    if hood: b = B(); tube(b, [(.185 * math.cos(q), .02 + .15 * math.sin(q), 1.075 + br + .055 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 28)[:-1]], [.052 + .03 * max(0, math.sin(q)) for q in np.linspace(0, 2 * math.pi, 28)[:-1]], np.ones(3), 14, True); P.fuse(b, 'hood', PM, top, .012, 5)
    b = B(); tube(b, [(0, .02, 1.02), (0, .0, 1.2)], .075, hexc(skin), 16); b.obj('neck', PM); s_ = B(); ik_ = B()
    for i in (-1, 1): hood and P.stroke(s_, [(i * .065, -.19, 1.03 + br), (i * .085, -.232, .93 + br), (i * .075, -.232, .80 + br)], .0125); P.stroke(ik_, [(i * .235, -.16, .955 + br), (i * .30, -.15, .86 + br), (i * .315, -.13, .74)], .0045)
    if s_.v: s_.obj('str', FL['white'], False).lineart.usage = 'EXCLUDE'; ik_.obj('fold', FL['ink'], False).lineart.usage = 'EXCLUDE'
