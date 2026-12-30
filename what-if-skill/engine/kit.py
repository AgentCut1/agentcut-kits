# Set kit for the well scene: real geometry (every stone, shingle, leaf, blade is a mesh), Cycles materials.
# Blender axes: Z up, camera looks along +Y. All pieces are built around their own origin, front facing -Y.
import bpy, math, numpy as np
from mathutils import Matrix, Vector, noise

R = np.random.default_rng(7)
def seed(s):
    global R
    R = np.random.default_rng(s)
def hexc(h):
    h = h.lstrip('#'); c = np.array([int(h[i:i+2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def pick(cols, k=0.12):
    c = hexc(cols[R.integers(len(cols))]); return np.clip(c * (1 + R.uniform(-k, k)), 0, 1)

# ---------------------------------------------------------------- mesh builder
class B:
    def __init__(s): s.v = []; s.f = []; s.c = []; s.n = 0
    def add(s, V, F, col):
        V = np.asarray(V, float); s.v.append(V)
        for f in F: s.f.append([i + s.n for i in f]); s.c.append(col)
        s.n += len(V)
    def obj(s, name, mat, smooth=True, M=None):
        me = bpy.data.meshes.new(name); V = np.concatenate(s.v)
        me.from_pydata(V.tolist(), [], s.f); me.update()
        if smooth:   # consistent outward normals, or smooth shading goes black at the seams
            import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER')
        cnt = np.array([len(f) for f in s.f]); C = np.repeat(np.array(s.c), cnt, axis=0)
        a.data.foreach_set('color', np.hstack([C, np.ones((len(C), 1))]).astype(np.float32).ravel())
        if smooth: me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
        me.materials.append(mat); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
        if M is not None: o.matrix_world = M
        return o
def group(name, objs, M):
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e)
    for o in objs: o.parent = e
    e.matrix_world = M; return e
def at(x, y, z=0, rz=0, s=1): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Diagonal((s, s, s, 1))
def inst(o, M):
    if o.type == 'EMPTY':
        e = bpy.data.objects.new(o.name, None); bpy.context.scene.collection.objects.link(e)
        for c in o.children:
            k = bpy.data.objects.new(c.name, c.data); bpy.context.scene.collection.objects.link(k); k.parent = e; k.matrix_basis = c.matrix_basis.copy()
        e.matrix_world = M; return e
    k = bpy.data.objects.new(o.name, o.data); bpy.context.scene.collection.objects.link(k); k.matrix_world = M; return k

# ---------------------------------------------------------------- materials
_M = {}
def mat(name, rough=0.7, bump=0.3, nscale=18, nmix=0.35, stretch=(1, 1, 1), trans=0.0, col=None, spec=0.3, fine=0.0, metal=0):
    """Colour attribute (or flat colour) x two octaves of painted noise, with the same noise as bump."""
    if name in _M: return _M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    if col is None: src = N.new('ShaderNodeVertexColor'); src.layer_name = 'Col'; cs = src.outputs[0]
    else: src = N.new('ShaderNodeRGB'); src.outputs[0].default_value = (*hexc(col), 1); cs = src.outputs[0]
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = nscale; n1.inputs['Detail'].default_value = 8; n1.inputs['Roughness'].default_value = 0.62
    L.new(mp.outputs[0], n1.inputs['Vector'])
    r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = 0.3; r.inputs['From Max'].default_value = 0.7
    r.inputs['To Min'].default_value = 1 - nmix; r.inputs['To Max'].default_value = 1 + nmix * 0.7; L.new(n1.outputs[0], r.inputs['Value'])
    mx = N.new('ShaderNodeVectorMath'); mx.operation = 'SCALE'; L.new(cs, mx.inputs[0]); L.new(r.outputs[0], mx.inputs['Scale'])
    L.new(mx.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Metallic'].default_value = metal
    if bump:
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.02
        L.new(n1.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    if trans:
        t = N.new('ShaderNodeBsdfTranslucent'); L.new(mx.outputs[0], t.inputs['Color'])
        ms = N.new('ShaderNodeMixShader'); ms.inputs[0].default_value = trans; L.new(b.outputs[0], ms.inputs[1]); L.new(t.outputs[0], ms.inputs[2]); L.new(ms.outputs[0], out.inputs['Surface'])
    _M[name] = m; return m
STONE = lambda: mat('stone', 0.85, 0.12, 7, 0.17)
WOOD = lambda: mat('wood', 0.6, 0.5, 5, 0.45, (9, 9, 0.7))
WOODX = lambda: mat('woodx', 0.6, 0.5, 5, 0.45, (0.7, 9, 9))
PAINT = lambda: mat('paint', 0.45, 0.2, 5, 0.16, (8, 8, 0.7))
LEAF = lambda: mat('leaf', 0.5, 0, 3, 0.12, trans=0.3)
PETAL = lambda: mat('petal', 0.6, 0, 3, 0.06, trans=0.3)
PLAIN = lambda: mat('plain', 0.6, 0.05, 6, 0.08)
METAL = lambda: mat('metal', 0.35, 0.05, 8, 0.1, spec=0.6)

# ---------------------------------------------------------------- stones and slabs
def rrect(w, h, r, k=4):
    r = min(r, w / 2 * 0.98, h / 2 * 0.98); P = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(k + 1):
            a = math.radians(a0 + 90 * i / k); P.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return np.array(P)
def stone(b, P, u, v, w, h, d, col, r=0.05, jit=0.012, bev=0.03, lift=0.0, base=0.0):
    """one rounded slab centred (u,v) in the wall plane; P maps (u,v,n) arrays to 3D"""
    bev = min(bev, w * 0.17, h * 0.17); k = 4; n = 4 * (k + 1); rings = []; ph = R.uniform(0, 6.28, 3)
    ang = np.linspace(0, 2 * math.pi, n, endpoint=False)
    J = jit * (np.sin(ang * 2 + ph[0]) + 0.7 * np.sin(ang * 3 + ph[1]) + 0.5 * np.sin(ang * 5 + ph[2]))
    nrm = np.stack([np.cos(ang), np.sin(ang)], 1)
    for e, z in ((0, -0.02), (0, d - bev), (bev * 0.3, d - bev * 0.35), (bev, d - bev * 0.05), (bev * 2.2, d)):
        q = rrect(w - 2 * e, h - 2 * e, max(r - e, 0.006), k) + nrm * J[:, None]
        zz = base + z + (lift * (0.5 - q[:, 1] / h) if lift else 0)
        rings.append(P(u + q[:, 0], v + q[:, 1], np.broadcast_to(zz, n)))
    V = np.concatenate(rings); F = []
    for a in range(len(rings) - 1):
        for i in range(n):
            j = (i + 1) % n; F.append((a*n+i, a*n+j, (a+1)*n+j, (a+1)*n+i))
    F.append([4 * n + i for i in range(n)]); b.add(V, F, col)
def plane(M=None):
    def P(u, v, n):
        u, v, n = np.broadcast_arrays(np.asarray(u, float), v, n); return np.stack([u, -n, v], 1)
    return P
def flat(u, v, n):
    u, v, n = np.broadcast_arrays(np.asarray(u, float), v, n); return np.stack([u, v, n], 1)
def ring(rad):
    def P(u, v, n):
        u, v, n = np.broadcast_arrays(np.asarray(u, float), v, n); a = u / rad; q = rad + n; return np.stack([q * np.sin(a), -q * np.cos(a), v], 1)
    return P
SAND = ['#D6B684', '#C7A26E', '#DFC292', '#BC9764', '#CBAB78', '#E4CC9E', '#C09D6C', '#D0B07E']
def courses(b, P, u0, u1, v0, v1, rh=(0.19, 0.27), rw=(0.22, 0.5), d=0.036, gap=0.014, holes=(), lim=None, cols=SAND, r=0.062, jit=0.006, k=0.1, bev=0.022):
    v = v0
    while v < v1 - 0.03:
        h = min(R.uniform(*rh), v1 - v)
        if v1 - v - h < 0.06: h = v1 - v
        lo, hi = (u0, u1) if lim is None else lim(v + h * 0.5)
        segs = [(lo, hi)]
        for (a, c, e, g) in holes:   # u0,u1,v0,v1
            if v + h * 0.5 > e and v + h * 0.5 < g:
                segs = [s for (p, q) in segs for s in ((p, min(q, a)), (max(p, c), q)) if s[1] - s[0] > 0.04]
        for p, q in segs:
            u = p
            while u < q - 1e-4:
                w = R.uniform(*rw)
                if q - u - w < rw[0] * 0.6: w = q - u
                stone(b, P, u + w / 2, v + h / 2, max(w - gap, 0.02), h - gap, d * R.uniform(0.75, 1.3), pick(cols, k), r * R.uniform(0.7, 1.3), jit, bev)
                u += w
        v += h
def mortar(b, u0, u1, v0, v1, holes, lim=None, col='#A88358', dv=0.05):
    v = v0
    while v < v1 - 1e-4:
        w = min(v + dv, v1); m = (v + w) / 2; segs = [lim(m) if lim else (u0, u1)]
        for (a, c, e, g) in holes:
            if e < m < g: segs = [s for (p, q) in segs for s in ((p, min(q, a)), (max(p, c), q)) if s[1] - s[0] > 0.001]
        for p, q in segs: b.add([(p, 0.004, v), (q, 0.004, v), (q, 0.004, w), (p, 0.004, w)], [(0, 1, 2, 3)], hexc(col))
        v = w
def box(b, lo, hi, col, bev=0.008):
    lo = np.array(lo, float); hi = np.array(hi, float); c = (lo + hi) / 2; w = (hi - lo) / 2; bev = min(bev, *(w * 0.6))
    V = []; idx = {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                for ax in range(3):
                    s = np.array([sx, sy, sz]); e = w - bev; e[ax] = w[ax]; idx[(sx, sy, sz, ax)] = len(V); V.append(c + s * e)
    F = []
    for ax in range(3):
        o = [i for i in range(3) if i != ax]
        for s in (-1, 1):
            q = []
            for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                k = [0, 0, 0]; k[ax] = s; k[o[0]] = a; k[o[1]] = d; q.append(idx[(*k, ax)])
            F.append(q if (s > 0) == (ax != 1) else q[::-1])
    for ax in range(3):
        o = [i for i in range(3) if i != ax]
        for a in (-1, 1):
            for d in (-1, 1):
                k = [0, 0, 0]; k[o[0]] = a; k[o[1]] = d; k1 = list(k); k1[ax] = -1; k2 = list(k); k2[ax] = 1
                F.append([idx[(*k1, o[0])], idx[(*k2, o[0])], idx[(*k2, o[1])], idx[(*k1, o[1])]])
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1): F.append([idx[(sx, sy, sz, i)] for i in range(3)])
    b.add(V, F, col)
def tube(b, pts, rad, col, k=10, closed=False):
    p = [Vector(q) for q in pts]; n = len(p); V = []; F = []; up = Vector((0.13, 0.2, 1)).normalized()
    rad = rad if hasattr(rad, '__len__') else [rad] * n
    for i in range(n):
        t = (p[(i+1) % n] - p[i-1]) if closed else (p[min(i+1, n-1)] - p[max(i-1, 0)])
        t.normalize(); x = t.cross(up)
        if x.length < 1e-3: x = t.cross(Vector((1, 0, 0)))
        x.normalize(); y = t.cross(x)
        for j in range(k):
            a = 2 * math.pi * j / k; V.append(p[i] + (x * math.cos(a) + y * math.sin(a)) * rad[i])
    m = n if closed else n - 1
    for i in range(m):
        for j in range(k):
            a = i * k + j; c = i * k + (j + 1) % k; d = ((i + 1) % n) * k; F.append((a, c, d + (j + 1) % k, d + j))
    if not closed: F.append(list(range(k))[::-1]); F.append([(n-1) * k + j for j in range(k)])
    b.add(V, F, col)
def ball(b, c, r, col, k=16, sq=(1, 1, 1)):
    V = [(c[0], c[1], c[2] + r*sq[2])]; F = []; m = k // 2   # one point at each pole, so no stray ink there
    for i in range(1, m):
        t = math.pi * i / m
        for j in range(k):
            a = 2 * math.pi * j / k; V.append((c[0] + r*sq[0]*math.sin(t)*math.cos(a), c[1] + r*sq[1]*math.sin(t)*math.sin(a), c[2] + r*sq[2]*math.cos(t)))
    V.append((c[0], c[1], c[2] - r*sq[2])); e = len(V) - 1
    for j in range(k):
        q = (j + 1) % k; F.append((0, 1+j, 1+q)); F.append((e, e-k+q, e-k+j))
        for i in range(m - 2): F.append((1+i*k+j, 1+(i+1)*k+j, 1+(i+1)*k+q, 1+i*k+q))
    b.add(V, F, col)
def lathe(b, prof, col, k=40, c=(0, 0, 0)):
    V = [(c[0] + r * math.cos(2*math.pi*j/k), c[1] + r * math.sin(2*math.pi*j/k), c[2] + z) for r, z in prof for j in range(k)]; F = []
    for i in range(len(prof) - 1):
        r0, r1 = prof[i][0] < 1e-6, prof[i+1][0] < 1e-6
        if (r0 or r1) and abs(prof[i][1] - prof[i+1][1]) < 1e-6: n = (i + 1 if r0 else i) * k; F.append(tuple(range(n, n + k)) if r1 else tuple(range(n, n + k))[::-1]); continue   # flat cap: one face, no spokes in the line art
        for j in range(k):
            q = (j + 1) % k; F.append((i*k, (i+1)*k+q, (i+1)*k+j) if r0 else (i*k+j, i*k+q, (i+1)*k) if r1 else (i*k+j, i*k+q, (i+1)*k+q, (i+1)*k+j))
    b.add(V, F, col)

# ---------------------------------------------------------------- leaves, flowers
def basis(N_, spin=None):
    n = len(N_); a = R.normal(size=(n, 3)); X = np.cross(N_, a); X /= np.linalg.norm(X, axis=1)[:, None] + 1e-9; return X, np.cross(N_, X)
def leaves(b, P, N_, size, cols, k=0.2, asp=0.55, fold=0.18, spread=0.7):
    P = np.asarray(P, float); n = len(P); N_ = N_ + R.normal(scale=spread, size=(n, 3)); N_ /= np.linalg.norm(N_, axis=1)[:, None]
    X, Y = basis(N_); s = size * R.uniform(0.7, 1.3, n)[:, None]
    A = P; T = P + X * s; q = X * 0.45 * s; w = Y * asp * 0.5 * s; u = N_ * fold * s
    V = np.stack([A, P + q + w + u, T, P + q - w + u, P + q], 1).reshape(-1, 3)
    H = np.array([hexc(c) for c in cols])[R.integers(len(cols), size=n)] * R.uniform(1 - k, 1 + k, (n, 1)); H = np.clip(H, 0, 1)
    base = b.n; b.v.append(V); b.n += len(V)
    for i in range(n):
        o = base + i * 5; b.f.append([o, o + 4, o + 1]); b.f.append([o + 4, o + 2, o + 1]); b.f.append([o, o + 3, o + 4]); b.f.append([o + 4, o + 3, o + 2]); b.c += [H[i]] * 4
def flowers(b, P, N_, size, cols, ctr='#F2C230', petals=5, k=0.08, spread=0.35, cup=0.18):
    P = np.asarray(P, float); n = len(P); N_ = N_ + R.normal(scale=spread, size=(n, 3)); N_ /= np.linalg.norm(N_, axis=1)[:, None]; X, Y = basis(N_)
    for i in range(n):
        s = size * R.uniform(0.75, 1.25); c = pick(cols, k); V = []; F = []
        for j in range(petals):
            a = 2 * math.pi * j / petals; da = math.pi / petals * 0.92
            d = X[i] * math.cos(a) + Y[i] * math.sin(a); e1 = X[i] * math.cos(a-da) + Y[i] * math.sin(a-da); e2 = X[i] * math.cos(a+da) + Y[i] * math.sin(a+da); o = len(V)
            V += [P[i], P[i] + e1 * s * 0.62 + N_[i] * s * cup, P[i] + (d * 0.96 + e1 * 0.32) * s * 0.8 + N_[i] * s * cup * 1.3, P[i] + (d * 0.96 + e2 * 0.32) * s * 0.8 + N_[i] * s * cup * 1.3, P[i] + e2 * s * 0.62 + N_[i] * s * cup]; F.append([o, o+1, o+2, o+3, o+4])
        b.add(V, F, c)
        o = P[i] + N_[i] * s * 0.12; m = [o + (X[i] * math.cos(t) + Y[i] * math.sin(t)) * s * 0.2 for t in np.linspace(0, 6.28, 6, endpoint=False)]
        b.add(m, [list(range(6))], hexc(ctr))
def lumpy(n, rad, amp=0.16, sc=1.7, off=0.0, half=False, sq=(1, 1, 1)):
    P = R.normal(size=(n, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
    if half: P[:, 2] = np.where(P[:, 2] < -0.8, -P[:, 2], P[:, 2])
    k = np.array([noise.noise(Vector(p * sc) + Vector((off, off * 2, 0))) for p in P]); q = 1 + amp * k * 2
    return P * (q * rad)[:, None] * np.array(sq), P
GREENS = ['#3F9A28', '#54B436', '#35882A', '#6CC644', '#48A02E']
def hedge(rad=0.6, n=5200, cols=GREENS, size=0.07, sq=(1, 1, 0.92), name='hedge'):
    core = B(); ball(core, (0, 0, rad * 0.66), rad * 0.84, hexc('#0F3A10'), 20, sq); o1 = core.obj(name + 'c', PLAIN())
    b = B(); P, N_ = lumpy(n, rad, 0.1, 2.2, R.uniform(0, 50), True, sq); P = P * R.uniform(0.86, 1.02, (n, 1)); P[:, 2] += rad * 0.66
    leaves(b, P, N_, size, cols, 0.25); return group(name, [o1, b.obj(name + 'l', LEAF(), False)], Matrix())
def bush(rad=0.45, flower=('#9A7BD0', '#B79AE0', '#D8C6F0', '#7E5FC0'), nf=260, name='bush'):
    e = hedge(rad, 2200, ['#3C8E2A', '#57A83A', '#2F7524'], 0.075, (1.2, 0.9, 0.8), name); b = B()
    P, N_ = lumpy(nf, rad * 1.04, 0.1, 2.2, 3, True, (1.2, 0.9, 0.8)); P[:, 2] += rad * 0.78; flowers(b, P, N_, 0.045, list(flower), '#F6E58A'); o = b.obj(name + 'f', PETAL(), False); o.parent = e; return e
def cherry(name='cherry', s=1.0, blobs=None, n=900, warm=False):
    """blossom tree: bark trunk, brown twiggy cores, clusters of five-petal flowers with fresh leaves between"""
    t = B(); bark = hexc('#8A5A36')
    tube(t, [(0, 0, 0), (0.03, 0, 0.7), (-0.02, 0, 1.5), (0.05, 0, 2.2)], [0.19, 0.14, 0.12, 0.09], bark, 12)
    blobs = blobs or [(0, 0, 2.75, 1.0), (-0.95, 0.1, 2.3, 0.72), (0.95, 0.1, 2.35, 0.78), (-0.4, -0.1, 3.45, 0.66), (0.55, 0, 3.4, 0.62), (0.1, -0.5, 2.1, 0.62)]
    for x, y, z, r in blobs: tube(t, [(0, 0, 1.3), (x * 0.5, y * 0.5, (z + 1.4) / 2), (x, y, z)], [0.08, 0.06, 0.03], bark, 8)
    objs = [t.obj(name + 't', WOOD())]; c = B(); l = B(); f = B()
    for x, y, z, r in blobs:
        ball(c, (x, y, z), r * 0.84, hexc('#5A3B33'), 18); m = int(n * r * r)
        P, N_ = lumpy(m * 2, r, 0.12, 2.4, x * 7 + z); leaves(c, P * 0.95 + (x, y, z), N_, 0.13, ['#6E4A3C', '#8A5F4C', '#54382E'], 0.2, 0.35)
        P, N_ = lumpy(m, r * 1.02, 0.12, 2.4, x * 7 + z); leaves(l, P + (x, y, z), N_, 0.12, ['#9CC23C', '#B9D25A', '#7FAE34'], 0.15)
        P, N_ = lumpy(m * 2, r * 1.07, 0.14, 2.4, x * 7 + z)
        g = np.array([noise.noise(Vector(p * 3.1) + Vector((9, x, z))) for p in P / r]) > -0.18   # clusters, with the brown showing between
        flowers(f, P[g] + (x, y, z), N_[g], 0.105, ['#FBE6DA', '#F8CFC4', '#FFF4E4', '#F3B4AC', '#FFFBF0', '#FFF6E8'] , '#E8B84A')
    objs += [c.obj(name + 'c', LEAF(), False), l.obj(name + 'l', LEAF(), False), f.obj(name + 'f', PETAL(), False)]
    return group(name, objs, Matrix())
def green_tree(name='gtree'):
    t = B(); tube(t, [(0, 0, 0), (0.02, 0, 1.0), (0, 0, 2)], [0.14, 0.1, 0.07], hexc('#7A4E2C'), 10); objs = [t.obj(name + 't', WOOD())]; c = B(); l = B()
    for x, y, z, r in [(0, 0, 2.6, 0.95), (-0.7, 0, 2.2, 0.6), (0.7, 0, 2.2, 0.62), (0, -0.3, 3.4, 0.62), (-0.35, 0, 1.75, 0.45)]:
        ball(c, (x, y, z), r * 0.86, hexc('#1F4E14'), 16); P, N_ = lumpy(int(5200 * r * r), r, 0.13, 2.2, z); leaves(l, P + (x, y, z), N_, 0.085, ['#6CB82E', '#8CCE3E', '#4C9A24', '#A0DA4C'], 0.2)
    return group(name, objs + [c.obj(name + 'c', PLAIN()), l.obj(name + 'l', LEAF(), False)], Matrix())
def pine(name='pine', h=4.2, layers=9, n=4200):
    t = B(); tube(t, [(0, 0, 0), (0, 0, h * 0.9)], [0.11, 0.03], hexc('#7A4E2C'), 8); objs = [t.obj(name + 't', WOOD())]; b = B(); up = B()
    for i in range(layers):
        u = i / layers; z0 = h * (0.16 + 0.76 * u); r = h * 0.25 * (1 - u) ** 0.85 + 0.06; dz = h * 0.2 * (1 - 0.45 * u); k = 26
        a = np.linspace(0, 2 * math.pi, k, endpoint=False) + R.uniform(0, 6); V = [(0, 0, z0 + dz)]
        for j in range(k): q = r * (1.02 if j % 2 else 0.8); V.append((q * math.cos(a[j]), q * math.sin(a[j]), z0 - (0.05 if j % 2 else -0.03)))
        up.add(V, [(0, 1 + j, 1 + (j + 1) % k) for j in range(k)], pick(['#17502E', '#1B5A34'], 0.1))
        m = int(n * r / h); aa = R.uniform(0, 6.283, m); s = np.sqrt(R.uniform(0.02, 1, m)); L_ = 0.16 * h / 4.2
        d = np.stack([np.cos(aa), np.sin(aa), np.full(m, -dz / r * 0.9)], 1); d /= np.linalg.norm(d, axis=1)[:, None]
        p = np.stack([np.cos(aa) * r * s, np.sin(aa) * r * s, z0 + dz * (1 - s) + 0.01], 1); w = np.stack([-np.sin(aa), np.cos(aa), np.zeros(m)], 1) * 0.018 * h / 4.2; e = p + d * L_ * R.uniform(0.7, 1.3, (m, 1)) + np.stack([np.zeros(m), np.zeros(m), R.uniform(0, 0.05, m)], 1)
        for j in range(m): b.add([p[j] - w[j], p[j] + w[j], e[j]], [(0, 1, 2)], pick(['#1E6A3C', '#2A7F48', '#17573A', '#358C50'], 0.15))
    return group(name, objs + [up.obj(name + 'u', PLAIN(), False), b.obj(name + 'l', LEAF(), False)], Matrix())

# ---------------------------------------------------------------- ground cover
def grass_patch(name='gp', size=1.0, n=2600, h=0.055, cols=('#62B62A', '#78CC36', '#52A424', '#8AD844')):
    b = B(); x = R.uniform(-size/2, size/2, n); y = R.uniform(-size/2, size/2, n); a = R.uniform(0, 6.28, n); H = h * R.uniform(0.6, 1.35, n); le = R.uniform(0.1, 0.7, n) * H
    C = np.array([hexc(c) for c in cols])
    for i in range(n):
        dx, dy = math.cos(a[i]) * 0.006, math.sin(a[i]) * 0.006; lx, ly = -math.sin(a[i]) * le[i], math.cos(a[i]) * le[i]
        b.add([(x[i]-dx, y[i]-dy, 0), (x[i]+dx, y[i]+dy, 0), (x[i]+lx, y[i]+ly, H[i])], [(0, 1, 2)], C[i % len(C)] * R.uniform(0.8, 1.2))
    return b.obj(name, LEAF(), False)
def tuft(name='tuft', n=60, h=0.24, r=0.12, fl=5):
    b = B()
    for i in range(n):
        a = R.uniform(0, 6.28); q = r * math.sqrt(R.uniform()); x, y = q * math.cos(a), q * math.sin(a); H = h * R.uniform(0.5, 1.15); o = R.uniform(0.15, 0.6) * H; w = 0.0075; t = R.uniform(0, 3.14); dx, dy = w * math.cos(t), w * math.sin(t); ox, oy = o * math.cos(a), o * math.sin(a)
        b.add([(x-dx, y-dy, 0), (x+dx, y+dy, 0), (x+ox*0.4+dx*0.8, y+oy*0.4+dy*0.8, H*0.6), (x+ox*0.4-dx*0.8, y+oy*0.4-dy*0.8, H*0.6), (x+ox, y+oy, H)], [(0, 1, 2, 3), (3, 2, 4)], pick(['#4E9A22', '#6DB434', '#89C24A', '#3C801C'], 0.15))
    objs = [b.obj(name + 'g', LEAF(), False)]
    if fl:
        f = B(); P = np.stack([R.uniform(-r, r, fl) * 1.2, R.uniform(-r, r, fl) * 1.2, h * R.uniform(0.75, 1.2, fl)], 1)
        for p in P: tube(f, [(p[0] * 0.6, p[1] * 0.6, 0), tuple(p)], 0.003, hexc('#5E9A2C'), 4)
        flowers(f, P, np.tile([0.0, -0.5, 1.0], (fl, 1)), 0.03, ['#FFFFFF', '#FFF4C8', '#FBE08A'], '#F0A820', 7); objs.append(f.obj(name + 'f', PETAL(), False))
    return group(name, objs, Matrix())
def strawberry(name='sb', s=1.0, leaves_n=11, berries=3):
    b = B(); f = B(); bb = B()
    for i in range(leaves_n):
        a = 6.283 * i / leaves_n + R.uniform(-0.2, 0.2); q = R.uniform(0.09, 0.26); z = R.uniform(0.13, 0.3); c = np.array([q * math.cos(a), q * math.sin(a), z]); tube(f, [(0, 0, 0), (c[0] * 0.5, c[1] * 0.5, z * 0.8), tuple(c)], 0.005, hexc('#6FA63A'), 5)
        tilt = R.uniform(0.0, 0.35); col = pick(['#3EB636', '#52CC44', '#64D84E', '#34A430'], 0.12)
        for da in (-1.15, 0, 1.15):
            d = np.array([math.cos(a+da), math.sin(a+da), -tilt]); e = np.array([-math.sin(a+da), math.cos(a+da), 0]); L_ = 0.145 * R.uniform(0.85, 1.15); V = [c]; m = 9
            for j in range(m + 1):    # rounded leaflet with a toothed edge and a raised fold
                u = j / m; ang = math.pi * (u - 0.5) * 1.9; rr = L_ * (0.5 + 0.03 * (-1) ** j); V.append(c + d * (L_ * 0.5 + rr * math.cos(ang)) + e * rr * 0.92 * math.sin(ang) + np.array([0, 0, 0.022 * abs(math.sin(ang))]))
            b.add(V, [(0, j + 1, j + 2) for j in range(m)] , col * R.uniform(0.9, 1.12))
    for i in range(berries):
        a = R.uniform(0, 6.28); q = R.uniform(0.2, 0.36); x, y, z = q * math.cos(a), q * math.sin(a), R.uniform(0.035, 0.1); lathe(bb, [(0.0, 0.034), (0.022, 0.03), (0.032, 0.014), (0.028, -0.01), (0.014, -0.034), (0, -0.042)], hexc('#E0141C'), 14, (x, y, z))
    P = np.stack([R.uniform(-0.2, 0.2, 2), R.uniform(-0.2, 0.2, 2), R.uniform(0.28, 0.36, 2)], 1); flowers(f, P, np.tile([0, -0.4, 1.0], (2, 1)), 0.035, ['#FFFFFF'], '#F0B828')
    return group(name, [b.obj(name + 'l', LEAF(), False), f.obj(name + 's', PETAL(), False), bb.obj(name + 'b', mat('berry', 0.25, 0.3, 60, 0.12, spec=0.6))], Matrix())
def soil_bed(w, l, rows=1, name='bed', straw=900):
    """a ploughed bed: lumpy ridged height field with loose straw lying on it"""
    b = B(); nx, ny = int(w / 0.05), int(l / 0.05); V = []
    f = lambda x, y: 0.1 * (0.5 + 0.5 * math.cos(x / w * 2 * math.pi * rows * 1.0 + math.pi)) + 0.045 * noise.noise(Vector((x * 7, y * 7, 1))) + 0.02 * noise.noise(Vector((x * 22, y * 22, 4)))
    edge = lambda x, y: min(1, max(0, (0.5 - abs(x / w - 0.0)) * w / 0.18 + 0.5 * noise.noise(Vector((y * 3, 0, 0))))) * min(1, max(0, (0.5 - abs(y / l)) * l / 0.18 + 0.5 * noise.noise(Vector((x * 3, 5, 0)))))
    Z = lambda x, y: f(x, y) * edge(x, y) + 0.03 * edge(x, y) - 0.02
    for j in range(ny + 1):
        for i in range(nx + 1): x = w * (i / nx - 0.5); y = l * (j / ny - 0.5); V.append((x, y, Z(x, y)))
    b.add(V, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], hexc('#7E4420')); s = B()
    for i in range(int(straw * w * l / 3)):
        x, y = R.uniform(-w*0.46, w*0.46), R.uniform(-l*0.47, l*0.47); a = R.uniform(0, 3.14); L_ = R.uniform(0.04, 0.11); z = Z(x, y) + 0.008; tube(s, [(x, y, z), (x + L_ * 0.5 * math.cos(a), y + L_ * 0.5 * math.sin(a), z + 0.012), (x + L_ * math.cos(a), y + L_ * math.sin(a), Z(x + L_ * math.cos(a), y + L_ * math.sin(a)) + 0.006)], 0.0022, pick(['#C98A4A', '#E0B06A', '#A8622E'], 0.15), 4)
    g = group(name, [b.obj(name + 'd', mat('soil', 0.95, 1.0, 26, 0.5)), s.obj(name + 's', PLAIN())], Matrix()); g['zf'] = 0; g_z[name] = Z; return g
g_z = {}
def pebbles(name, P, smin=0.012, smax=0.035, cols=('#E8DCC4', '#CDBB9C', '#B7A07E', '#9C8466', '#F2EADA', '#8A735A')):
    b = B()
    for x, y in P:
        s = smin + (smax - smin) * R.uniform() ** 2.5; ball(b, (x, y, s * 0.25), s, pick(cols, 0.1), 8, (R.uniform(0.8, 1.3), R.uniform(0.7, 1.1), 0.55))
    return b.obj(name, mat('peb', 0.6, 0.1, 20, 0.15))

# ---------------------------------------------------------------- built pieces
TEAL = ['#16857A', '#1A8F83', '#13786E']
def shutter(b, x, z0, z1, w=0.42, y=-0.07, flip=False):
    n = 4
    for i in range(n): box(b, (x - w/2 + w*i/n + 0.003, y, z0), (x - w/2 + w*(i+1)/n - 0.003, y + 0.035, z1), pick(TEAL, 0.08), 0.006)
    for z in (z0 + 0.14 * (z1 - z0), z1 - 0.14 * (z1 - z0)): box(b, (x - w/2, y - 0.03, z - 0.045), (x + w/2, y, z + 0.045), pick(TEAL, 0.05), 0.008)
    a = z0 + 0.2 * (z1 - z0); c = z1 - 0.2 * (z1 - z0); s = -1 if flip else 1; k = 0.04
    V = [(x - s*w*0.42 - k, y - 0.028, a), (x - s*w*0.42 + k, y - 0.028, a), (x + s*w*0.42 + k, y - 0.028, c), (x + s*w*0.42 - k, y - 0.028, c)]; V += [(p[0], y, p[2]) for p in V]
    b.add(V, [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], pick(TEAL, 0.03))
    for z in (z0 + 0.14 * (z1 - z0), z1 - 0.14 * (z1 - z0)): box(b, (x + s*w*0.12, y - 0.045, z - 0.014), (x + s*w*0.5, y - 0.028, z + 0.014), hexc('#22302E'), 0.004)
def quoins(b, x, z0, z1, w=(0.2, 0.32), side=1, P=None, d=0.075, hh=(0.24, 0.3), cols=('#E9CF9C', '#E0C189', '#F0DBAE', '#D9B87E')):
    z = z0; i = 0
    while z < z1 - 0.05:
        h = min(R.uniform(*hh), z1 - z); q = w[i % 2]
        if z1 - z - h < 0.1: h = z1 - z
        stone(b, P or plane(), x + side * q / 2, z + h / 2, q - 0.01, h - 0.012, d, pick(cols, 0.07), 0.022, 0.003, 0.018); z += h; i += 1
def window(x, z0, w, h, sh=True, fbox=True, curtain=True, sw=0.42, name='win'):
    """stone surround, white frame with glazing bars, dark room with gathered curtains, shutters, flower box"""
    st = B(); wd = B(); pt = B(); gl = B(); cu = B(); z1 = z0 + h
    quoins(st, x - w/2, z0 - 0.02, z1, (0.13, 0.2), -1); quoins(st, x + w/2, z0 - 0.02, z1, (0.13, 0.2), 1)
    stone(st, plane(), x, z1 + 0.09, w + 0.42, 0.17, 0.085, pick(['#E9CF9C'], 0.05), 0.02, 0.003, 0.02); stone(st, plane(), x, z0 - 0.06, w + 0.36, 0.09, 0.13, pick(['#E4C893'], 0.05), 0.02, 0.002, 0.02)
    W = hexc('#F1EDE4'); f = 0.05; y0, y1 = 0.02, 0.07
    for a, c, e, g in ((x-w/2, x-w/2+f, z0, z1), (x+w/2-f, x+w/2, z0, z1), (x-w/2, x+w/2, z0, z0+f), (x-w/2, x+w/2, z1-f, z1), (x-0.035, x+0.035, z0, z1)): box(wd, (a, y0, e), (c, y1, g), W, 0.008)
    for i in (1, 2): z = z0 + h * i / 3; box(wd, (x-w/2+f, y0+0.012, z-0.014), (x+w/2-f, y1-0.01, z+0.014), W, 0.004)
    if curtain:   # two dark drapes tied back over a cream blind
        for s in (-1, 1):
            V = []; n = 28; m = 12
            for j in range(m + 1):
                v = j / m; z = z1 - v * h; ed = (0.02 + 0.44 * v ** 0.8) if v < 0.72 else 0.36 + (v - 0.72) * 0.15
                for i in range(n + 1): u = i / n; V.append((x + s * (ed * w + (0.5 * w - ed * w) * u), 0.15 + 0.022 * math.sin(u * 26) * (0.4 + 0.6 * v), z))
            cu.add(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)], hexc('#4A2E2C'))
        cu.add([(x-w/2, 0.24, z0), (x+w/2, 0.24, z0), (x+w/2, 0.24, z1), (x-w/2, 0.24, z1)], [(0, 1, 2, 3)], hexc('#D8C79A'))
    gl.add([(x-w/2, 0.05, z0), (x+w/2, 0.05, z0), (x+w/2, 0.05, z1), (x-w/2, 0.05, z1)], [(0, 1, 2, 3)], hexc('#FFFFFF'))
    room = B(); box(room, (x-w/2-0.02, 0.3, z0-0.02), (x+w/2+0.02, 0.34, z1+0.02), hexc('#2A2320'))
    for s in (-1, 1): room.add([(x+s*w/2, 0, z0), (x+s*w/2, 0.32, z0), (x+s*w/2, 0.32, z1), (x+s*w/2, 0, z1)], [(0, 1, 2, 3)], hexc('#8A7050'))
    if sh:
        for s in (-1, 1): shutter(pt, x + s * (w/2 + 0.17 + sw/2), z0 - 0.04, z1 + 0.05, sw, -0.12, s > 0)
    ob = [st.obj(name + 's', STONE()), wd.obj(name + 'f', PLAIN()), room.obj(name + 'r', PLAIN(), False)]
    if pt.n: ob.append(pt.obj(name + 'p', PAINT()))
    if cu.n: ob.append(cu.obj(name + 'c', mat('cloth', 0.9, 0.1, 30, 0.12, trans=0.2)))
    if fbox: ob += list(flower_box(w + 0.1, name=name + 'b', M=Matrix.Translation((x, -0.24, z0 - 0.2))))
    return ob
def flower_box(w, d=0.22, h=0.18, name='fb', M=None, n=330):
    b = B(); box(b, (-w/2, -d/2, -h/2), (w/2, d/2, h/2), hexc('#E0541C'), 0.014); box(b, (-w/2-0.012, -d/2-0.012, h/2-0.045), (w/2+0.012, d/2+0.012, h/2), hexc('#EC6226'), 0.01); l = B(); f = B(); m = int(n * w * 3.4)
    x = R.uniform(-w/2, w/2, m); H = 0.2 * (0.75 + 0.35 * np.sin(x * 11 + 1) ** 2); t = R.uniform(0, math.pi, m); q = np.sqrt(R.uniform(0.25, 1, m))
    P = np.stack([x, -np.cos(t) * q * d * 0.78, h/2 - 0.02 + np.sin(t) * q * H], 1); N_ = np.stack([np.zeros(m), -np.cos(t), np.sin(t) + 0.2], 1)
    leaves(l, P, N_, 0.075, ['#4FB436', '#66CC44', '#3C9A2A', '#82DA58'], 0.18, 0.95); g = R.uniform(size=m) < 0.17; flowers(f, P[g] * 1.0 + N_[g] * 0.035, N_[g], 0.034, ['#EC3A2A', '#F0563C', '#E02A24', '#F27A5C'], '#F6C23A')
    return [b.obj(name + 'b', PLAIN(), M=M), l.obj(name + 'l', LEAF(), False, M), f.obj(name + 'f', PETAL(), False, M)]
SHING = ['#A08468', '#B4967A', '#8C725A', '#C2A486', '#9A8272', '#AC8A68', '#877060']
def shingles(b, w, l, rh=0.155, rw=(0.13, 0.26), P=flat):
    n = int(l / rh)
    for i in range(n + 1):
        u = -w / 2 + (0 if i % 2 else -R.uniform(0, 0.1)); v = i * rh
        while u < w / 2:
            q = min(R.uniform(*rw), w / 2 - u)
            if q < 0.03: break
            stone(b, P, u + q / 2, v + rh * 0.62, q - 0.007, rh * 1.32, 0.022, pick(SHING, 0.12), 0.014, 0.002, 0.007, lift=0.03, base=R.uniform(0, 0.006)); u += q
def cottage(W=10.0, D=5.0, H=2.6, pitch=0.8, front=(), gable=(), door=None, chimney=-3.0, side=True, name='cot', shed=False):
    """front facade on y=0 facing -y, right gable on x=W/2 facing +x. Returns a group."""
    ob = []; b = B(); mort = B(); rise = D / 2 * pitch; over = 0.4
    hf = [(x - w/2, x + w/2, z, z + h) for x, z, w, h, *_ in front] + ([(door - 0.5, door + 0.5, 0, 2.15)] if door is not None else [])
    courses(b, plane(), -W/2 + 0.26, W/2 - 0.26, 0, H, holes=hf); mortar(mort, -W/2 + 0.01, W/2 - 0.01, 0, H, hf); ob.append(mort.obj(name + 'mo', PLAIN(), False))
    for x, z, w, h, *o in front: ob += window(x, z, w, h, name=name + 'w%d' % int(x * 10), **(o[0] if o else {}))
    quoins(b, -W/2, 0, H, (0.42, 0.28), 1); quoins(b, W/2, 0, H, (0.42, 0.28), -1); ob.append(b.obj(name + 'front', STONE()))
    if side:
        G = Matrix.Translation((W/2, D/2, 0)) @ Matrix.Rotation(math.pi/2, 4, 'Z'); g = B(); hg = [(x - w/2, x + w/2, z, z + h) for x, z, w, h, *_ in gable]
        lim = lambda v: (-D/2 + 0.26, D/2 - 0.26) if v < H else (-(D/2) * (1 - (v - H) / rise) - 0.02, (D/2) * (1 - (v - H) / rise) + 0.02)
        courses(g, plane(), 0, 0, 0, H + rise - 0.08, holes=hg + [(-0.17, 0.17, H + rise * 0.36, H + rise * 0.36 + 0.44)], lim=lim); quoins(g, -D/2, 0, H, (0.28, 0.42), 1); quoins(g, D/2, 0, H, (0.28, 0.42), -1)
        ob.append(g.obj(name + 'gab', STONE(), M=G)); mg = B(); mortar(mg, -D/2, D/2, 0, H + rise - 0.02, hg, lambda v: (-D/2, D/2) if v < H else (-(D/2) * (1 - (v - H) / rise), (D/2) * (1 - (v - H) / rise))); ob.append(mg.obj(name + 'gm', PLAIN(), False, G))
        for x, z, w, h, *o in gable:
            for q in window(x, z, w, h, name=name + 'g%d' % int(x * 10), **(o[0] if o else {})): q.matrix_world = G @ q.matrix_world; ob.append(q)
        o = B(); zc = H + rise * 0.36 + 0.22; E = lambda a, r1, r2, y: (r1 * math.cos(a), y, zc + r2 * math.sin(a))
        tube(o, [E(a, 0.17, 0.23, -0.04) for a in np.linspace(0, 6.283, 32, endpoint=False)], 0.045, hexc('#EFE0BE'), 8, True); tube(o, [E(a, 0.12, 0.18, -0.04) for a in np.linspace(0, 6.283, 32, endpoint=False)], 0.018, hexc('#F4F0E8'), 6, True)
        box(o, (-0.012, -0.05, zc-0.18), (0.012, -0.02, zc+0.18), hexc('#F4F0E8')); box(o, (-0.13, -0.05, zc-0.012), (0.13, -0.02, zc+0.012), hexc('#F4F0E8')); lathe_g = B(); lathe_g.add([E(a, 0.15, 0.21, 0.005) for a in np.linspace(0, 6.283, 24, endpoint=False)], [list(range(24))], hexc('#4A5568')); ob += [o.obj(name + 'ov', PLAIN(), M=G), lathe_g.obj(name + 'og', METAL(), False, G)]
    # roof: two shingled slopes on boards, dark verge boards, rafters, a pale round gutter
    sl = math.hypot(D/2, rise); ang = math.atan2(rise, D/2); L_ = sl + over
    for s in (0, 1):
        r = B(); shingles(r, W + 2 * over * 0.75, L_ + 0.05); T = Matrix.Translation((0, D/2, 0)) @ Matrix.Rotation(math.pi * s, 4, 'Z') @ Matrix.Translation((0, -D/2, H)) @ Matrix.Rotation(ang, 4, 'X') @ Matrix.Translation((0, -over, 0.09)); ob.append(r.obj(name + 'roof%d' % s, mat('slate', 0.8, 0.5, 14, 0.3), M=T))
        k = B(); WW = W/2 + over * 0.75; box(k, (-WW, 0, -0.03), (WW, L_, -0.005), hexc('#4E2C1A'))
        for e in (-1, 1): box(k, (e * WW - 0.03, -0.02, -0.17), (e * WW + 0.03, L_ + 0.02, 0.035), pick(['#7A3E1C', '#8A4A24'], 0.08), 0.01)
        for i in range(int(W / 0.6) + 1): x = -W/2 + i * 0.6; box(k, (x - 0.035, 0.02, -0.12), (x + 0.035, L_ - 0.4, -0.03), hexc('#6E3A1C'), 0.006)
        ob.append(k.obj(name + 'brd%d' % s, mat('woody', 0.6, 0.5, 5, 0.45, (9, 0.7, 9)), M=T)); c = B(); y = -0.05; tube(c, [(-WW, y, -0.05), (WW, y, -0.05)], 0.062, hexc('#EADFC6'), 14); ob.append(c.obj(name + 'gut%d' % s, PLAIN(), M=T))
    rc = B();
    for i in range(int((W + 0.6) / 0.3)): box(rc, (-W/2 - 0.3 + i * 0.3 + 0.004, D/2 - 0.11, H + rise + 0.1), (-W/2 - 0.3 + (i + 1) * 0.3 - 0.004, D/2 + 0.11, H + rise + 0.19), pick(SHING, 0.1), 0.02)
    ob.append(rc.obj(name + 'ridge', STONE()))
    if chimney is not None:
        z0 = H + rise * 0.55; z1 = H + rise + 0.75; q = B(); box(q, (chimney - 0.33, D/2 - 0.33, z0), (chimney + 0.33, D/2 + 0.33, z1), hexc('#8E6C42')); ob.append(q.obj(name + 'chm', PLAIN()))
        for k in range(4):
            c = B(); courses(c, plane(), -0.35, 0.35, z0, z1, (0.13, 0.2), (0.16, 0.3), 0.05); ob.append(c.obj(name + 'ch%d' % k, STONE(), M=Matrix.Translation((chimney, D/2, 0)) @ Matrix.Rotation(k * math.pi/2, 4, 'Z') @ Matrix.Translation((0, -0.33, 0))))
        c = B(); box(c, (chimney - 0.46, D/2 - 0.46, z1), (chimney + 0.46, D/2 + 0.46, z1 + 0.1), hexc('#D9BE8C'), 0.02); box(c, (chimney - 0.3, D/2 - 0.3, z1 + 0.1), (chimney + 0.3, D/2 + 0.3, z1 + 0.24), hexc('#4A3A30'), 0.02); ob.append(c.obj(name + 'cc', STONE()))
    if door is not None: ob += door_unit(door, name)
    return group(name, ob, Matrix())
def door_unit(x, name):
    s = B(); quoins(s, x - 0.5, 0, 2.12, (0.16, 0.25), -1); quoins(s, x + 0.5, 0, 2.12, (0.16, 0.25), 1); stone(s, plane(), x, 2.24, 1.5, 0.22, 0.09, pick(['#E9CF9C'], 0.04), 0.02, 0.003, 0.02); p = B()
    for i in range(6):
        a, c = x - 0.48 + i * 0.16, x - 0.48 + (i + 1) * 0.16
        if i in (2, 3): box(p, (a + 0.003, 0.03, 0.02), (c - 0.003, 0.08, 1.4), pick(TEAL, 0.07), 0.006); box(p, (a + 0.003, 0.03, 1.86), (c - 0.003, 0.08, 2.1), pick(TEAL, 0.07), 0.006)
        else: box(p, (a + 0.003, 0.03, 0.02), (c - 0.003, 0.08, 2.1), pick(TEAL, 0.07), 0.006)
    for z in (0.3, 1.28): box(p, (x - 0.46, 0.0, z - 0.06), (x + 0.46, 0.03, z + 0.06), pick(TEAL, 0.05), 0.008)
    f = B();
    for a, c, e, g in ((-0.19, -0.16, 1.38, 1.88), (0.16, 0.19, 1.38, 1.88), (-0.19, 0.19, 1.38, 1.41), (-0.19, 0.19, 1.85, 1.88), (-0.012, 0.012, 1.4, 1.86), (-0.17, 0.17, 1.62, 1.64)): box(p, (x + a, 0.0, e), (x + c, 0.07, g), hexc('#1A8F83'), 0.004)
    f.add([(x - 0.17, 0.05, 1.4), (x + 0.17, 0.05, 1.4), (x + 0.17, 0.05, 1.86), (x - 0.17, 0.05, 1.86)], [(0, 1, 2, 3)], hexc('#F6E6B0')); tube(f, [(x + 0.38, 0.03, 1.0), (x + 0.38, -0.05, 1.0), (x + 0.24, -0.05, 1.0)], 0.014, hexc('#D79A2C'), 8); box(f, (x + 0.355, 0.015, 0.9), (x + 0.405, 0.03, 1.1), hexc('#D79A2C'))
    return [s.obj(name + 'ds', STONE()), p.obj(name + 'dp', PAINT()), f.obj(name + 'df', PLAIN())]
def lamp(x, z, name='lamp'):
    b = B(); box(b, (x - 0.05, -0.1, z + 0.17), (x + 0.05, 0, z + 0.22), hexc('#3A4048')); lathe(b, [(0.035, 0), (0.075, 0.01), (0.085, 0.15), (0.09, 0.17), (0.0, 0.2)], hexc('#F4EEDC'), 20, (x, -0.13, z)); return b.obj(name, PLAIN())
def well(rad=0.72, H=0.72, name='well'):
    b = B(); courses(b, ring(rad), 0, 2 * math.pi * rad, 0, H, (0.17, 0.24), (0.2, 0.36), 0.05, 0.02, cols=['#CDAE7E', '#BE9A68', '#DBC090', '#B08C5E', '#C8A674', '#A88A60'], r=0.085, jit=0.009, bev=0.03); m = B(); lathe(m, [(rad + 0.012, 0), (rad + 0.012, H), (rad - 0.12, H), (rad - 0.12, 0.05), (0, 0.05)], hexc('#7A5C38'), 48); c = B(); n = 11
    for i in range(n):   # cap stones: thick wedge blocks
        a0 = 2*math.pi*i/n + 0.012; a1 = 2*math.pi*(i+1)/n - 0.012; r0, r1 = rad - 0.13, rad + 0.14; k = 6; V = []; F = []; A = np.linspace(a0, a1, k)
        prof = [(r0, H), (r1 - 0.015, H), (r1, H + 0.02), (r1, H + 0.11), (r1 - 0.025, H + 0.14), (r0 + 0.025, H + 0.14), (r0, H + 0.12)]; q = len(prof)
        for a in A: V += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
        for i2 in range(k - 1):
            for j in range(q): F.append((i2*q+j, i2*q+(j+1) % q, (i2+1)*q+(j+1) % q, (i2+1)*q+j))
        F += [list(range(q)), [(k-1)*q+j for j in range(q)][::-1]]; c.add(V, F, pick(['#E6CB98', '#DCBE88', '#EFD8AA'], 0.06))
    w = B(); lathe(w, [(rad - 0.12, 0.3), (0, 0.3)], hexc('#2A5A78'), 40); return group(name, [b.obj(name + 'b', STONE()), m.obj(name + 'm', PLAIN()), c.obj(name + 'c', STONE(), False), w.obj(name + 'w', METAL())], Matrix())
def frame(half=0.98, H=2.95, name='frame'):
    ox = [hexc(c) for c in ('#8A4E26', '#96582C', '#A36434')]; b = B()
    for s in (-1, 1): box(b, (s*half - 0.075, -0.075, 0.12), (s*half + 0.075, 0.075, H), ox[1 if s > 0 else 0], 0.012)
    x = B(); n = 8; w = 2 * half + 0.5
    for i in range(n): box(x, (-w/2 + w*i/n + 0.002, -0.1, H), (-w/2 + w*(i+1)/n - 0.002, 0.1, H + 0.17), ox[i % 3] * R.uniform(0.85, 1.12), 0.01)
    for s in (-1, 1): tube(b, [(s*(half - 0.02), 0, H - 0.52), (s*(half - 0.44), 0, H - 0.03)], 0.045, ox[1], 4)
    f = B();
    for s in (-1, 1): box(f, (s*half - 0.19, -0.17, 0), (s*half + 0.19, 0.17, 0.2), pick(['#D8BE92', '#C8AC7E'], 0.05), 0.012)
    p = B(); r = 0.185; zc = H - 0.33; k = 40; lat = [(0.05, -0.05), (r - 0.03, -0.05), (r, -0.045), (r, -0.028), (r - 0.03, 0), (r, 0.028), (r, 0.045), (r - 0.03, 0.05), (0.05, 0.05)]; V = [(q * math.cos(2*math.pi*j/k), z, zc + q * math.sin(2*math.pi*j/k)) for q, z in lat for j in range(k)]; p.add(V, [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(len(lat)-1) for j in range(k)], hexc('#5A5F66'))
    for i in range(6): a = i * math.pi/3 + 0.3; p.add([(0.125*math.cos(a) + 0.034*math.cos(t), -0.053, zc + 0.125*math.sin(a) + 0.034*math.sin(t)) for t in np.linspace(0, 6.283, 16, endpoint=False)], [list(range(16))], hexc('#1C1E22'))
    box(p, (-0.03, -0.075, zc - 0.02), (0.03, -0.055, H), hexc('#3C4046')); ball(p, (0, -0.075, zc), 0.035, hexc('#B89A5A'), 12); return group(name, [b.obj(name + 'v', WOOD()), x.obj(name + 'x', WOODX()), f.obj(name + 'f', STONE(), False), p.obj(name + 'p', METAL(), M=Matrix.Translation((-0.2, 0, 0)))], Matrix())
def shed(W=1.9, D=2.2, H=1.95, name='shed'):
    """gable end with the door on y=0"""
    b = B(); n = 11; rise = W/2 * 0.95
    for i in range(n):
        x0, x1 = -W/2 + W*i/n, -W/2 + W*(i+1)/n; xm = (x0+x1)/2; box(b, (x0+0.004, -0.02, 0), (x1-0.004, 0.02, H + rise * (1 - abs(xm)/(W/2)) - 0.03), pick(['#9A6636', '#AC7440', '#8A5A2E', '#B8804A'], 0.1), 0.008)
    for s in (-1, 1):
        for i in range(12): box(b, (s*W/2 - 0.02, D*i/12 + 0.004, 0), (s*W/2 + 0.02, D*(i+1)/12 - 0.004, H), pick(['#7A4320', '#8C5028', '#6A3818'], 0.1), 0.008)
        box(b, (s*(W/2 - 0.02) - 0.06, -0.07, 0), (s*(W/2 - 0.02) + 0.06, 0.04, H), hexc('#5E3014'), 0.012)
    for i in range(5): box(b, (-0.42 + 0.17*i + 0.003, -0.06, 0.05), (-0.42 + 0.17*(i+1) - 0.003, -0.02, 1.72), pick(['#6E3A1A', '#7E4622'], 0.08), 0.008)
    k = B()
    for z in (0.35, 1.4): box(k, (-0.42, -0.085, z - 0.06), (0.43, -0.055, z + 0.06), hexc('#5A2E14'), 0.008); box(k, (-0.44, -0.1, z - 0.018), (0.1, -0.084, z + 0.018), hexc('#26211E'), 0.004)
    box(k, (-0.5, -0.08, 1.72), (0.51, -0.02, 1.84), hexc('#5A2E14')); ob = [b.obj(name + 'b', WOOD()), k.obj(name + 'k', WOODX())]; sl = math.hypot(W/2, rise); a = math.atan2(rise, W/2)
    for s in (0, 1):
        r = B(); shingles(r, D + 0.6, sl + 0.3, 0.2, (0.18, 0.32)); T = Matrix.Translation((0, D/2, 0)) @ Matrix.Rotation(math.pi/2 + math.pi*s, 4, 'Z') @ Matrix.Translation((0, -W/2, H)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0, -0.3, 0.06)); ob.append(r.obj(name + 'r%d' % s, mat('slate', 0.8, 0.5, 14, 0.3), M=T)); q = B()
        for e in (-1, 1): box(q, (e*(D/2+0.28) - 0.03, -0.02, -0.13), (e*(D/2+0.28) + 0.03, sl + 0.3, 0.02), hexc('#7A421E'), 0.01)
        box(q, (-D/2 - 0.28, 0, -0.03), (D/2 + 0.28, sl + 0.3, -0.005), hexc('#4E2C1A')); ob.append(q.obj(name + 'q%d' % s, mat('woody', 0.6, 0.5, 5, 0.45, (9, 0.7, 9)), M=T))
    return group(name, ob, Matrix())
def low_wall(L_, H=0.95, name='lw'):
    b = B(); courses(b, plane(), -L_/2, L_/2, 0, H, (0.13, 0.19), (0.16, 0.32), 0.055, 0.016, cols=['#B08A5C', '#9C7850', '#C29C6A', '#8E6C48', '#CDAA78'], r=0.07, jit=0.012, bev=0.04); m = B(); box(m, (-L_/2, 0, 0), (L_/2, 0.26, H), hexc('#6A4E32')); c = B(); u = -L_/2
    while u < L_/2: w = min(R.uniform(0.4, 0.62), L_/2 - u); box(c, (u + 0.004, -0.09, H), (u + w - 0.004, 0.32, H + 0.075), pick(['#DCC08E', '#CFB07C'], 0.06), 0.016); u += w
    return group(name, [b.obj(name + 'b', STONE()), m.obj(name + 'm', PLAIN()), c.obj(name + 'c', STONE())], Matrix())
def pillar(H=1.75, w=0.44, name='pil'):
    ob = []; m = B(); box(m, (-w/2, -w/2, 0), (w/2, w/2, H), hexc('#7E6040')); ob.append(m.obj(name + 'm', PLAIN()))
    for k in range(4): c = B(); courses(c, plane(), -w/2 - 0.03, w/2 + 0.03, 0, H, (0.2, 0.28), (0.2, 0.34), 0.035, cols=['#DDC08C', '#CDAA74', '#E8D0A0', '#C49E68'], r=0.03, jit=0.004, bev=0.02); ob.append(c.obj(name + str(k), STONE(), M=Matrix.Rotation(k * math.pi/2, 4, 'Z') @ Matrix.Translation((0, -w/2, 0))))
    c = B(); q = w/2 + 0.11; box(c, (-q, -q, H), (q, q, H + 0.09), hexc('#E2C894'), 0.02); ball(c, (0, 0, H + 0.24), 0.165, hexc('#D9BB84'), 28); lathe(c, [(0.1, H + 0.09), (0.07, H + 0.12)], hexc('#D9BB84'), 20); ob.append(c.obj(name + 'c', STONE())); return group(name, ob, Matrix())
def gate(W=2.6, H=1.35, arch=0.32, name='gate'):
    b = B(); t = hexc('#177F74'); g = B()
    for s in (-1, 1):
        for x in (s * 0.03, s * (W/2 - 0.03)): tube(b, [(x, 0, 0.05), (x, 0, H + arch * (1 - (x/(W/2))**2))], 0.022, t, 8)
        for z in (0.1, 0.52, 0.62): tube(b, [(s*0.03, 0, z), (s*(W/2 - 0.03), 0, z)], 0.014, t, 6)
        n = 9
        for i in range(1, n): x = s * W/2 * i/n; top = H + arch * (1 - (x/(W/2))**2) + 0.13; tube(b, [(x, 0, 0.62), (x, 0, top)], 0.009, t, 6); lathe(g, [(0.016, 0), (0.02, 0.02), (0, 0.09)], hexc('#E0B23A'), 8, (x, 0, top - 0.01))
        for i in range(5): x = s * (W/2) * (i + 0.5) / 5; tube(b, [(x + 0.1*math.cos(a), 0, 0.31 + 0.17*math.sin(a)) for a in np.linspace(0, 6.283, 22, endpoint=False)], 0.009, t, 6, True)
    tube(b, [(x, 0, H + arch * (1 - (x/(W/2))**2)) for x in np.linspace(-W/2, W/2, 40)], 0.02, t, 8); return group(name, [b.obj(name + 'b', METAL()), g.obj(name + 'g', METAL())], Matrix())
def table(rad=0.42, H=0.7, name='table'):
    b = B(); t = hexc('#22B0A2'); lathe(b, [(0, H - 0.045), (rad - 0.004, H - 0.045), (rad, H - 0.041), (rad, H - 0.004), (rad - 0.004, H), (0, H)], t, 64); tube(b, [(0, 0, 0.12), (0, 0, H - 0.04)], 0.032, t, 14); r = B(); lathe(r, [(rad*0.86, H + 0.002), (rad*0.895, H + 0.002)], hexc('#9FE4DC'), 64)
    for i in range(3): a = i * 2.094 + 0.5; tube(b, [(0, 0, 0.2), (0.12*math.cos(a), 0.12*math.sin(a), 0.15), (0.3*math.cos(a), 0.3*math.sin(a), 0.015)], 0.018, t, 8)
    for i in range(4): a = i * math.pi/2 + 0.4; tube(b, [(0, 0, H - 0.22), (rad*0.5*math.cos(a), rad*0.5*math.sin(a), H - 0.04)], 0.012, t, 8)
    return group(name, [b.obj(name + 'b', METAL()), r.obj(name + 'r', METAL())], Matrix())
def chair(name='chair', H=0.44):
    b = B(); t = hexc('#157F74'); lathe(b, [(0, H - 0.02), (0.2, H - 0.02), (0.21, H), (0, H + 0.005)], t, 36)
    for a in (0.7, 2.44, 3.84, 5.58): tube(b, [(0.17*math.cos(a), 0.17*math.sin(a), H - 0.02), (0.23*math.cos(a), 0.23*math.sin(a), 0)], 0.013, t, 8)
    arch = [(-0.18, 0.12, H)] + [(-0.18*math.cos(u), 0.17, H + 0.3 + 0.2*math.sin(u)) for u in np.linspace(0, math.pi, 16)] + [(0.18, 0.12, H)]; tube(b, arch, 0.013, t, 8); tube(b, [(-0.09, 0.13, H)] + [(-0.09*math.cos(u), 0.165, H + 0.26 + 0.12*math.sin(u)) for u in np.linspace(0, math.pi, 12)] + [(0.09, 0.13, H)], 0.009, t, 8); tube(b, [(-0.18, 0.16, H + 0.18), (0.18, 0.16, H + 0.18)], 0.009, t, 6); return b.obj(name, METAL())
def patio(W, D, H=0.16, t=0.24, name='patio', curb=True):
    b = B(); nx, ny = round(W/t), round(D/t); w, d = W/nx, D/ny
    for i in range(nx):
        for j in range(ny): stone(b, flat, -W/2 + (i+0.5)*w, -D/2 + (j+0.5)*d, w - 0.008, d - 0.008, 0.012, pick(['#C8431E', '#D2512A', '#BC3C1A'] if (i + j) % 2 else ['#EBD9B4', '#E2CDA2', '#F2E4C6'], 0.06), 0.008, 0, 0.005, base=H)
    m = B(); box(m, (-W/2, -D/2, 0), (W/2, D/2, H + 0.004), hexc('#A98A62')); ob = [b.obj(name + 't', mat('tile', 0.38, 0.1, 9, 0.14, spec=0.5)), m.obj(name + 'm', PLAIN())]
    if curb:
        c = B()
        for a, l, M in ((0, W, 'x'), (1, D, 'l'), (2, D, 'r')):
            u = -l/2 - (0.12 if a == 0 else 0)
            while u < l/2 - 0.01:
                q = min(0.62, l/2 - u + (0.12 if a == 0 else 0))
                if a == 0: box(c, (u + 0.004, -D/2 - 0.2, -0.02), (u + q - 0.004, -D/2, H + 0.02), pick(['#E4CB98', '#D8BC86', '#EED8AA'], 0.05), 0.02)
                else: s = -1 if a == 1 else 1; x0 = s*W/2; box(c, (min(x0, x0 + s*0.2), u + 0.004, -0.02), (max(x0, x0 + s*0.2), u + q - 0.004, H + 0.02), pick(['#E4CB98', '#D8BC86', '#EED8AA'], 0.05), 0.02)
                u += 0.62
        ob.append(c.obj(name + 'c', STONE()))
    return group(name, ob, Matrix())
def flagstones(W, D, name='flag', rh=(0.3, 0.42), rw=(0.45, 0.95), cols=('#B8A284', '#A89072', '#C6B294', '#9C8468', '#D0BE9E')):
    b = B();
    def P(u, v, n): return flat(np.asarray(u), np.asarray(v), np.asarray(n))
    courses(b, P, -W/2, W/2, -D/2, D/2, rh, rw, 0.035, 0.028, cols=list(cols), r=0.05, jit=0.012, bev=0.018); m = B(); box(m, (-W/2, -D/2, -0.05), (W/2, D/2, 0.012), hexc('#6E5638')); return group(name, [b.obj(name + 'b', STONE()), m.obj(name + 'm', mat('soil', 0.95, 1.0, 26, 0.5))], Matrix())
def vine(P0, P1, w=0.5, n=1500, name='vine', nf=200):
    """climber on a wall in the xz plane at y=0 between two heights"""
    b = B(); f = B(); (x0, z0), (x1, z1) = P0, P1; u = R.uniform(0, 1, n); ww = w * (0.55 + 0.35 * np.sin(u * 13) ** 2); x = x0 + (x1 - x0) * u + R.normal(scale=0.28, size=n) * ww; z = z0 + (z1 - z0) * u; P = np.stack([x, -R.uniform(0.02, 0.2, n), z], 1); N_ = np.tile([0, -1.0, 0.3], (n, 1)); leaves(b, P, N_, 0.1, ['#3C9428', '#55AE36', '#2C7820', '#74C448'], 0.2, 0.75)
    g = R.integers(n, size=nf); flowers(f, P[g] - (0, 0.06, 0), N_[g], 0.036, ['#F4B8B4', '#F8D6D0', '#EE8E8C'], '#F6E08A'); t = B(); tube(t, [(x0 + 0.03 * math.sin(k * 1.7), -0.05, z0 + (z1 - z0) * k / 10) for k in range(11)], 0.022, hexc('#6A4426'), 6); return group(name, [b.obj(name + 'l', LEAF(), False), f.obj(name + 'f', PETAL(), False), t.obj(name + 't', WOOD())], Matrix())
def pot(name='pot', s=1.0, flower=('#9A7BD0', '#C8B2EA', '#7E5FC0')):
    b = B(); lathe(b, [(0, 0), (0.1, 0), (0.145, 0.2), (0.16, 0.2), (0.165, 0.25), (0.14, 0.25), (0.13, 0.21), (0, 0.21)], hexc('#C8602E'), 28); e = [b.obj(name + 'p', PLAIN())]
    if flower: l = B(); f = B(); P, N_ = lumpy(420, 0.2, 0.1, 3, 1, True); P[:, 2] += 0.32; leaves(l, P, N_, 0.07, GREENS, 0.2); g = R.uniform(size=420) < 0.32; flowers(f, P[g] * (1.04, 1.04, 1.02), N_[g], 0.035, list(flower), '#F6E58A'); e += [l.obj(name + 'l', LEAF(), False), f.obj(name + 'f', PETAL(), False)]
    return group(name, e, Matrix())
def watering_can(name='wcan'):
    b = B(); c = hexc('#1E8E4E'); lathe(b, [(0, 0), (0.12, 0), (0.12, 0.2), (0.1, 0.23), (0, 0.23)], c, 28); tube(b, [(0.1, 0, 0.06), (0.24, 0, 0.18), (0.3, 0, 0.27)], [0.025, 0.018, 0.016], c, 10); tube(b, [(0.3, 0, 0.27), (0.33, 0, 0.31)], [0.03, 0.055], hexc('#F2C81E'), 16); tube(b, [(-0.1*math.cos(a), 0, 0.22 + 0.12*math.sin(a)) for a in np.linspace(0, math.pi, 12)], 0.011, c, 8); return b.obj(name, METAL())
def mountains(peaks, name='mtn', n=150, seedv=3, y0=0, haze='#BFC6D2', hz=(0.8, 0.08)):
    """peaks: (x, y, height, radius). ridged height field, rock grey with snow on top, mist at the foot"""
    xs = [p[0] - p[3] for p in peaks] + [p[0] + p[3] for p in peaks]; ys = [p[1] - p[3]*0.7 for p in peaks] + [p[1] + p[3]*0.5 for p in peaks]; x0, x1, Y0, Y1 = min(xs), max(xs), min(ys), max(ys); nx = int(n * 2.4); ny = n; V = []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i/nx; y = Y0 + (Y1 - Y0) * j/ny; h = 0
            for (px, py, ph, pr) in peaks:
                a = math.atan2(y - py, x - px); d = math.hypot(x - px, (y - py) * 1.15) / pr; d *= 1 + 0.16 * math.sin(a * 5 + px) + 0.09 * math.sin(a * 11 + ph)
                h = max(h, ph * max(0, 1 - d) ** 1.18)
            s = 3.2 / max(p[3] for p in peaks); q = Vector((x * s, y * s, seedv)); r = (1 - abs(noise.noise(q * 1.3)) * 2) * 0.10 + (1 - abs(noise.noise(q * 3.1)) * 2) * 0.05 + noise.noise(q * 8) * 0.018; V.append((x, y, h * (0.9 + r) + 0.0))
    b = B(); b.add(V, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], hexc('#FFFFFF')); o = b.obj(name, mtn_mat(max(p[2] for p in peaks), haze, hz)); return o
def mtn_mat(H, haze, hz):
    m = bpy.data.materials.new('mtn'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); g = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], sp.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 26 / H; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = 0.68; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 0.35); L.new(g.outputs['Position'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; L.new(nz.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = H * 0.75; L.new(sp.outputs[2], ad.inputs[2]); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = H * 0.52; r.inputs['From Max'].default_value = H * 0.8; L.new(ad.outputs[0], r.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(r.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (*hexc('#9A968F'), 1); mx.inputs[7].default_value = (*hexc('#F4F1EA'), 1); L.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.8; bp.inputs['Distance'].default_value = H * 0.05; L.new(nz.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*hexc(haze), 1); em.inputs[1].default_value = 0.9; h = N.new('ShaderNodeMapRange'); h.inputs['From Min'].default_value = 0; h.inputs['From Max'].default_value = H * 0.5; h.inputs['To Min'].default_value = hz[0]; h.inputs['To Max'].default_value = hz[1]; h.interpolation_type = 'SMOOTHSTEP'; L.new(ad.outputs[0], h.inputs[0]); s = N.new('ShaderNodeMixShader'); L.new(h.outputs[0], s.inputs[0]); L.new(b.outputs[0], s.inputs[1]); L.new(em.outputs[0], s.inputs[2]); L.new(s.outputs[0], out.inputs['Surface']); return m
HAZE = [None]
def ground_mat(kind='lawn'):
    if kind in _M: return _M[kind]
    m = bpy.data.materials.new(kind); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); g = N.new('ShaderNodeNewGeometry'); a = N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 0.7 if kind == 'lawn' else 5; a.inputs['Detail'].default_value = 5; f = N.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 34 if kind == 'lawn' else 45; f.inputs['Detail'].default_value = 6; f.inputs['Roughness'].default_value = 0.75
    for n in (a, f): L.new(g.outputs['Position'], n.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); c = ('#4FA020', '#6ABC2C', '#88D03C') if kind == 'lawn' else ('#4E3E2C', '#7C6650', '#B8A48A'); e = r.color_ramp.elements; e[0].position = 0.3; e[0].color = (*hexc(c[0]), 1); e[1].position = 0.7; e[1].color = (*hexc(c[2]), 1); q = e.new(0.5); q.color = (*hexc(c[1]), 1)
    mm = N.new('ShaderNodeMix'); mm.inputs[0].default_value = 0.6; L.new(a.outputs[0], mm.inputs[2]); L.new(f.outputs[0], mm.inputs[3]); L.new(mm.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.95; b.inputs['Specular IOR Level'].default_value = 0.1; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.7; bp.inputs['Distance'].default_value = 0.03; L.new(f.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); 
    if HAZE[0] and kind == 'lawn':   # mist over the far hills
        col, y0, y1, mx_ = HAZE[0]; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], sp.inputs[0]); q = N.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value = y0; q.inputs['From Max'].default_value = y1; q.inputs['To Max'].default_value = mx_; L.new(sp.outputs[1], q.inputs[0]); em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*hexc(col), 1); s = N.new('ShaderNodeMixShader'); L.new(q.outputs[0], s.inputs[0]); L.new(b.outputs[0], s.inputs[1]); L.new(em.outputs[0], s.inputs[2]); L.new(s.outputs[0], out.inputs['Surface'])
    _M[kind] = m; return m
def hill(f, x0, x1, y0, y1, nx=140, ny=140, kind='lawn', name='ground'):
    V = [(x0 + (x1-x0)*i/nx, y0 + (y1-y0)*(j/ny)**1.7, 0) for j in range(ny+1) for i in range(nx+1)]; V = [(x, y, f(x, y)) for x, y, _ in V]; b = B(); b.add(V, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], hexc('#5CB024')); return b.obj(name, ground_mat(kind))
def blob_ground(poly, z=0.012, kind='gravel', name='grav'):
    b = B(); b.add([(x, y, z) for x, y in poly], [list(range(len(poly)))], hexc('#977A56')); return b.obj(name, ground_mat(kind))
def inpoly(P, poly):
    x, y = P[:, 0], P[:, 1]; c = np.zeros(len(P), bool); q = np.asarray(poly); j = len(q) - 1
    for i in range(len(q)):
        c ^= ((q[i, 1] > y) != (q[j, 1] > y)) & (x < (q[j, 0] - q[i, 0]) * (y - q[i, 1]) / (q[j, 1] - q[i, 1] + 1e-12) + q[i, 0]); j = i
    return c
def laundry(x0, x1, z=1.55, name='line'):
    b = B(); w = B()
    for x in (x0, (x0 + x1) / 2, x1): tube(w, [(x, 0, 0), (x, 0, z + 0.05)], 0.035, hexc('#8A5630'), 8)
    tube(b, [(x0 + (x1-x0)*i/20, 0, z - 0.05 * math.sin(math.pi*i/20)) for i in range(21)], 0.007, hexc('#E8E0D0'), 5); return b, w

# ---------------------------------------------------------------- scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear(); s = bpy.context.scene; s.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'HIP'; p.use_hiprt = True; p.get_devices()
    for d in p.devices: d.use = d.type == 'HIP'
    s.cycles.device = 'GPU'; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.view_settings.view_transform = 'Standard'; s.cycles.max_bounces = 6; s.cycles.transparent_max_bounces = 8; return s
def camera(F, camz, hx, hy, fd=None, fstop=8, near=0.05, over=1.0):
    """one-point camera looking along +y. F focal in px at 1280 wide; (hx,hy) = vanishing point in their 1280x720 frame"""
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); bpy.context.scene.collection.objects.link(o); o.location = (0, 0, camz); o.rotation_euler = (math.pi/2, 0, 0); c.sensor_width = 36; c.lens = F / 1280 * 36; c.shift_x = -(hx - 640) / 1280; c.shift_y = (hy - 360) / 1280; c.clip_end = 2000; c.clip_start = near
    if fd: c.dof.use_dof = True; c.dof.focus_distance = fd; c.dof.aperture_fstop = fstop
    bpy.context.scene.camera = o; return o
class Px:
    """pixel <-> world for the camera above"""
    def __init__(s, F, camz, hx, hy): s.F, s.cz, s.hx, s.hy = F, camz, hx, hy
    def g(s, px, py, z=0): Y = s.F * (s.cz - z) / (py - s.hy); return ((px - s.hx) * Y / s.F, Y)
    def d(s, px, Y): return (px - s.hx) * Y / s.F
def light(az, el, strength=4.2, amb=0.85, sky=('#3F74BC', '#8DB4E2'), ambcol='#C6D2E8', size=0.9, suncol='#FFE9BE'):
    """az: degrees the sun sits from behind the camera (0) toward screen right (+90)"""
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = strength; l.angle = math.radians(size); l.color = tuple(hexc(suncol)); o = bpy.data.objects.new('sun', l); bpy.context.scene.collection.objects.link(o); a, e = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes; L = nt.links; N.clear(); out = N.new('ShaderNodeOutputWorld'); A = N.new('ShaderNodeBackground'); A.inputs[0].default_value = (*hexc(ambcol), 1); A.inputs[1].default_value = amb; C = N.new('ShaderNodeBackground'); tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 0.0; r.color_ramp.elements[0].color = (*hexc(sky[1]), 1); r.color_ramp.elements[1].position = 0.3; r.color_ramp.elements[1].color = (*hexc(sky[0]), 1); L.new(sp.outputs[2], r.inputs[0]); L.new(r.outputs[0], C.inputs[0]); lp = N.new('ShaderNodeLightPath'); m = N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Camera Ray'], m.inputs[0]); L.new(A.outputs[0], m.inputs[1]); L.new(C.outputs[0], m.inputs[2]); L.new(m.outputs[0], out.inputs[0])
def font(n):   # Windows fonts; the built-in font where they are missing
    import os; p = f'C:/Windows/Fonts/{n}.ttf'; return bpy.data.fonts.load(p, check_existing=True) if os.path.exists(p) else bpy.data.fonts.load('<builtin>')
