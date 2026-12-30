# the hero's own head: white-ish drawn boy with ONE wild eyebrow (the story's running joke). Options: shape, colour, ears, hair.
from mkscene import *; import mkpeople as P
from mathutils.bvhtree import BVHTree
OPT = dict(
 A=dict(col='#F6F3F3', sc=(1, 1, 1), egg=0, ears=0, hair=None),
 B=dict(col='#F7E9DA', sc=(.90, .94, 1.08), egg=.12, ears=1, hair=None),
 C=dict(col='#F4D9C2', sc=(.92, .94, 1.04), egg=.08, ears=1, hair='mop', hc='#3A2A2E'),
 D=dict(col='#F7E9DA', sc=(1.0, .95, .98), egg=-.16, ears=1, hair='tufts', hc='#B5562E'))
def wild(st, k, a=1.0):   # his rebel eyebrow hairs: st(points (x, z, lift), width); k = size
    for u, dx, dz in ((-.024, -.010, .013), (-.012, -.007, .015), (.012, .012, .015), (.022, .018, .012)): st([((u) * k, .004 * k, .002), ((u + dx * .5) * k, (.004 + dz * .6) * k, .004), ((u + dx) * k, (.004 + dz) * k, .006)], .0066 * k)
    up_, dn = ((0, .003), (.001, .024), (.008, .042), (.020, .050)), ((-.016, .002), (.002, .009), (.020, .008), (.036, .001)); st([((p[0] * a + q[0] * (1 - a)) * k, (p[1] * a + q[1] * (1 - a)) * k, .002 + .003 * i) for i, (p, q) in enumerate(zip(up_, dn))], .0078 * k)   # the one hair that matters
def mop(q, W, rb):
    k = rb / .205; r = np.random.default_rng(7)
    for u in np.linspace(0, 1, 12)[:-1]:
        for a in np.linspace(0, 2 * math.pi, 30)[:-1]:
            front = max(0, -math.sin(a)); lim = 1.62 + .42 * max(0, math.sin(a)) - 1.04 * front ** .5 - .30 * abs(math.cos(a)) ** 4; t = u * lim; kb = 0 if front > .01 else 1; e_ = 1.02 - .055 * kb; ball(q, W(e_ * rb * math.sin(t) * math.cos(a), e_ * rb * math.sin(t) * math.sin(a), e_ * rb * math.cos(t)), (.022 + .013 * kb) * k, np.ones(3), 8)
    for j in range(17): a = 2 * math.pi * j / 17 + .1; t = .35 + .5 * r.random(); d = np.array([math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)]); w = (d + np.array([.25, -.1, .25]) * r.random()) * k; c0 = np.array(W(*(d * rb))); tube(q, [tuple(c0), tuple(c0 + w * .035), tuple(c0 + w * .062 + np.array([.012, 0, -.004]) * k)], [.028 * k, .019 * k, .004 * k], np.ones(3), 8)
def head(opt='C'):
    o_ = OPT[opt]
    def f(h):
        p = h['pose']; T, F = h['T'], h['F']; rb = .205; cz = .09; M_ = h['W'] @ h['HM']; sx, sy, sz = o_['sc']; e = o_['egg']
        def W(x, y, z): k = 1 - e * z / rb; return (x * sx * k, y * sy * k, cz + z * sz)     # egg > 0: narrow top; < 0: narrow chin
        b = B(); ball(b, (0, 0, 0), rb, np.ones(3), 48); b.v = [np.array([W(*q) for q in np.asarray(V_).reshape(-1, 3)]) for V_ in b.v]
        if o_['ears']:
            for i in (-1, 1): c = W(i * .205, .01, -.015); ball(b, (c[0] + i * .016, c[1], c[2]), .046, np.ones(3), 18, (.62, .42, 1.12))
        o = P.fuse(b, 'hh', T, o_['col'], .0065, 7); vs = [v.co.copy() for v in o.data.vertices]; bv = BVHTree.FromPolygons(vs, [q.vertices[:] for q in o.data.polygons]); o.data.transform(M_)
        def S_(x, z, off=.002): r = bv.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))[0]; return (x, (r.y if r else 0) - off, z)
        ik_, wh = B(), B(); gx, gz = p.get('look', (0, 0)); bl = p.get('blink', 0); br = p.get('brow', 0); el = lambda x, z, rx, rz, off, n=22: [S_(x + rx * math.cos(q), z + rz * math.sin(q), off) for q in np.linspace(0, 2 * math.pi, n + 1)[:-1]]
        for i in (-1, 1):
            ex, ez = i * .064 + gx, .092 + gz
            if bl > .55: P.stroke(ik_, [S_(ex - .024, ez), S_(ex, ez - .008), S_(ex + .024, ez)], .0042)
            else: ry = .036 * (1 - .75 * bl); ik_.add(el(ex, ez, .0205, ry, .0022), [list(range(22))], np.ones(3)); wh.add(el(ex - .006, ez + ry * .38, .0068, .0095 * (1 - .6 * bl), .0045, 14), [list(range(14))], np.ones(3)); wh.add(el(ex + .006, ez - ry * .42, .0032, .0042 * (1 - .6 * bl), .0045, 10), [list(range(10))], np.ones(3))
            bz = ez + .060 + .012 * max(0, br); a, m, c = (ex - i * .028, bz - .014 * min(0, br)), (ex, bz + .007 + .004 * br), (ex + i * .034, bz + .010 * min(0, br) - .002)
            P.stroke(ik_, [S_(*a), S_(*m), S_(*c)], .0056 if i < 0 else .0125)
            if i > 0: wild(lambda pts, w: P.stroke(ik_, [S_(ex + x, bz + z, o2) for x, z, o2 in pts], w), 1)
            if o_['ears']: x0 = i * (.205 * sx + .020); P.stroke(ik_, [S_(x0 - i * .004, cz + .014), S_(x0 + i * .012, cz - .004), S_(x0 - i * .002, cz - .036)], .0030)
        if o_['ears']: P.stroke(ik_, [S_(-.007, .052), S_(.006, .044), S_(.010, .053)], .0034)
        mz = .016 + gz * .5; c_ = p.get('mth', 0) * .010; P.stroke(ik_, [S_(-.024 + gx, mz + c_ * .9), S_(gx, mz - c_ * .2), S_(.026 + gx, mz + c_ * .9 + .003)], .0044)
        for q, m in ((ik_, F['ink']), (wh, F['white'])):
            if q.v: o = q.obj('hf', m, False); o.data.transform(M_); o.lineart.usage = 'EXCLUDE'
        if o_['hair']:
            r = np.random.default_rng(7); q = B()
            if o_['hair'] == 'mop': mop(q, W, rb)
            else:
                for i in (-1, 1):    # two side tufts and a short back, bald crown
                    for j in range(6): a = (0 if i > 0 else math.pi) + i * (.15 + .16 * j); t = 1.05 + .1 * (j % 2); d = np.array([math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)]); c0 = np.array(W(*(d * rb))); w = d * np.array([1.2, 1, .4]) + np.array([0, 0, .5 if j % 2 else -.1]); tube(q, [tuple(c0 - d * .01), tuple(c0 + w * .035), tuple(c0 + w * .072)], [.030, .020, .003], np.ones(3), 8)
            o = P.fuse(q, 'hhair', T, o_['hc'], .0065, 3); o.data.transform(M_)
    return f
