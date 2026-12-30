# Drawn-looking people for the film look: posed skeleton -> each garment is ONE fused smooth volume (voxel remesh), faces/folds are tapered ink strokes.
# Local space: x = right, front = -y, z up, feet at 0. yaw 0 faces the camera, +90 faces screen right.
import bpy, math, numpy as np
from mathutils import Vector, Matrix
from kit import B, box, tube, ball, hexc
V = Vector; CY = [0]   # camera yaw in degrees (film kit turns the camera)
def fuse(b, name, mat, col, vox=.012, it=5, coll=None):
    """builder -> remeshed + smoothed object with flat colour (col = hex or f(co)->hex for colour blocks)"""
    o = b.obj(name, mat); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; q = o.modifiers.new('s', 'SMOOTH'); q.factor = .5; q.iterations = it
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); old = o.data; o.modifiers.clear(); o.data = me; bpy.data.meshes.remove(old)
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); n = len(me.loops)
    if callable(col): C = np.concatenate([np.tile([*hexc(col(p.center)), 1], (len(p.vertices), 1)) for p in me.polygons])
    else: C = np.tile([*hexc(col), 1], (n, 1))
    a.data.foreach_set('color', C.astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.materials.clear(); me.materials.append(mat)
    if coll: [c.objects.unlink(o) for c in list(o.users_collection)]; coll.objects.link(o)
    return o
def etube(b, pts, rx, ry, k=18):
    """elliptical tube along a spine; the wide axis stays on local x"""
    n = len(pts); P = []
    for i in range(n):
        t = (pts[min(i+1, n-1)] - pts[max(i-1, 0)]).normalized(); y = t.cross(V((1, 0, 0))).normalized()
        for j in range(k): a = 2*math.pi*j/k; P.append(pts[i] + V((1, 0, 0)) * math.cos(a) * rx[i] + y * math.sin(a) * ry[i])
    Fc = [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(n-1) for j in range(k)] + [list(range(k))[::-1], [(n-1)*k+j for j in range(k)]]
    b.add(P, Fc, np.ones(3))
def limb(b, pts, rad, k=14, sub=5):
    p = [V(q) for q in pts]; q = [2*p[0]-p[1]] + p + [2*p[-1]-p[-2]]; R_ = [rad[0]] + list(rad) + [rad[-1]]; o = []; w = []
    cr = lambda a, b_, c, d, t: .5 * ((2*b_) + (c-a)*t + (2*a-5*b_+4*c-d)*t*t + (3*b_-a-3*c+d)*t**3)
    for i in range(1, len(q)-2):
        for j in range(sub): t = j/sub; o.append(cr(q[i-1], q[i], q[i+1], q[i+2], t)); w.append(cr(R_[i-1], R_[i], R_[i+1], R_[i+2], t))
    tube(b, o + [p[-1]], w + [rad[-1]], np.ones(3), k)
def ik(a, c, l1, l2, pole):
    d = c - a; L = min(d.length, (l1 + l2) * .999); u = d.normalized(); x = (l1*l1 - l2*l2 + L*L) / (2*L); h = math.sqrt(max(0, l1*l1 - x*x)); p = V(pole); p = (p - u * p.dot(u)).normalized(); return a + u * x + p * h, a + u * L
def stroke(b, pts, w, k=5):
    """ink stroke: smooth, tapered at both ends"""
    p = [V(q) for q in pts]; out = []
    if len(p) == 2: out = [p[0].lerp(p[1], i/6) for i in range(7)]
    else:
        q = [2*p[0]-p[1]] + p + [2*p[-1]-p[-2]]
        for i in range(1, len(q)-2):
            for j in range(6): t = j/6; out.append(.5 * ((2*q[i]) + (q[i+1]-q[i-1])*t + (2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t + (3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
        out.append(p[-1])
    n = len(out) - 1; tube(b, out, [max(.0006, w * math.sin(math.pi * (.06 + .88*i/n)) ** .6) for i in range(n+1)], np.ones(3), k)
HP = [(.012, -.128), (.036, -.122), (.056, -.1), (.07, -.066), (.079, -.02), (.083, .03), (.08, .075), (.062, .108), (.034, .124), (.006, .129)]   # head profile (radius, z)
def hr(z): return float(np.interp(z, [q[1] for q in HP], [q[0] for q in HP]))

from mathutils.bvhtree import BVHTree
class Skin:   # lets a line lie ON a finished surface, seen from the camera
    def __init__(k, o, cam): me = o.data; k.c = cam.normalized(); k.t = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [p.vertices[:] for p in me.polygons])
    def at(k, p, off=.004): h = k.t.ray_cast(p + k.c * 1.2, -k.c)[0]; return h + k.c * off if h else None
    def path(k, pts, n=9, off=.004):
        q = [2 * pts[0] - pts[1]] + list(pts) + [2 * pts[-1] - pts[-2]]; o = []
        for i in range(1, len(q) - 2):
            for j in range(n): t = j / n; o.append(k.at(.5 * ((2 * q[i]) + (q[i+1] - q[i-1]) * t + (2 * q[i-1] - 5 * q[i] + 4 * q[i+1] - q[i+2]) * t * t + (3 * q[i] - q[i-1] - 3 * q[i+1] + q[i+2]) * t ** 3), off))
        o.append(k.at(pts[-1], off)); return [p for p in o if p]
    def ribbon(k, b, pts, w, col, off=.004, taper=(.05, 1, .05), up_=None):   # flat painted shape, tapered, w = half width
        P_ = k.path(pts, off=off)
        if len(P_) < 4: return
        V_ = []; n = len(P_)
        for i, p in enumerate(P_):
            d = (P_[min(i + 1, n - 1)] - P_[max(i - 1, 0)]); s = d.cross(k.c); s = s.normalized() if s.length > 1e-6 else V((1, 0, 0)); u = i / (n - 1); a = (taper[0] + (taper[1] - taper[0]) * min(1, u * 2.6)) if u < .39 else (taper[1] + (taper[2] - taper[1]) * (u - .39) / .61); V_ += [p + s * w * a, p - s * w * a]
        V_ = [(k.at(v, off) if (k.at(v, off) and (k.at(v, off) - v).length < .05) else v) for v in V_]; b.add([tuple(v) for v in V_], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], col)
def drape(q):
    """folds, seams, ribbed cuffs, pockets and laces, laid on the cloth in three layers: painted shadow, light edge, thin ink"""
    W, cam, g, T, sp, lw = q['W'], q['cam'], q['g'], q['T'], q['sp'], q['lw']; s = W.to_scale()[0]; camw = (W.to_3x3() @ cam).normalized(); sd, hl, ik_ = B(), B(), B(); up_ = V((0, 0, 1)); rt = up_.cross(-camw).normalized() * -1; w_ = lambda p: W @ p; far = q['vox'] > .0145
    dark = lambda c, k=.66: np.array(hexc(c if isinstance(c, str) else '#8888AA')) * np.array([k, k * .96, k * 1.08]); lite = lambda c: np.minimum(1, np.array(hexc(c if isinstance(c, str) else '#8888AA')) * 1.28 + .03); r_ = np.random.default_rng(sum(map(ord, q['name'])))
    def limbf(S, a, b_, rad, us, col, span=(-.95, .35), bow=.35, w=.011, ink_=1, flip=1):   # curved folds across a limb between a and b
        d = (b_ - a); L = d.length; d = d.normalized(); n = d.cross(camw); n = (n.normalized() if n.length > .1 else rt) * flip
        for j, u in enumerate(us):
            c = a + d * L * u; k = 1 if j % 2 == 0 else -1; x0, x1 = (span if k > 0 else (-span[0], -span[1])); p = [c + n * rad * x0 - d * rad * bow * .2, c + n * rad * (x0 + x1) * .5 + d * rad * bow * .9, c + n * rad * x1 + d * rad * bow * .5]; S.ribbon(sd, p, w * s, dark(col), .0035 * s, (.25, 1, .02)); far or S.ribbon(hl, [v - d * w * 1.5 * s for v in p], w * .42 * s, lite(col), .0038 * s, (.05, 1, .02)); ink_ and S.ribbon(ik_, [v + d * w * .55 * s for v in p[:2]] + [p[1].lerp(p[2], .5) + d * w * .55 * s], .0022 * s * lw, INK_, .0046 * s, (1, .8, .1))
    INK_ = np.array(hexc('#24202A')); top = sp['top']; legs = sp['legs']
    if q['TPO']:
        S = Skin(q['TPO'], camw); up = q['up']; hem = q['hem']; sw = q['sw']; bu = q['bul']; TX = lambda x, z: w_(up(0, 0, z)) + rt * x * s; hw = .165 * g * bu
        for i in (-1, 1):   # armpit pull, waist creases, shoulder seam
            for j, (x0, z0, x1, z1, w) in enumerate(((.125, 1.300, .050, 1.262, .011), (.128, 1.262, .062, 1.205, .013), (.120, 1.205, .070, 1.130, .009), (.135, 1.055, .062, 1.035, .011), (.142, 1.005, .078, .975, .012))):
                if z1 < hem + .05: continue
                x0, x1 = x0 * g * bu * 1.08, x1 * g * bu; p = [TX(i * x0, z0), TX(i * (x0 * .45 + x1 * .55), (z0 + z1) / 2 - .012), TX(i * x1, z1)]; S.ribbon(sd, p, w * s, dark(top), .0035 * s, (1, .75, .02)); far or S.ribbon(hl, [v + up_ * w * 1.35 * s for v in p], w * .36 * s, lite(top), .0038 * s, (.5, 1, .02)); S.ribbon(ik_, p[:2] + [p[1].lerp(p[2], .45)], .0021 * s * lw, INK_, .0046 * s, (1, .8, .1))
            S.ribbon(ik_, [TX(i * sw * .86, 1.415), TX(i * sw * .80, 1.36), TX(i * sw * .74, 1.285)], .0016 * s * lw, INK_, .0046 * s, (.6, 1, .5))
        if not sp.get('bust') and not sp.get('flare'):   # ribbed hem
            S.ribbon(sd, [TX(x * hw * 1.2, hem + .030 - .006 * (1 - abs(x))) for x in np.linspace(-1, 1, 7)], .024 * s, dark(top, .80), .003 * s, (1, 1, 1)); S.ribbon(ik_, [TX(x * hw * 1.2, hem + .056 - .008 * (1 - abs(x))) for x in np.linspace(-1, 1, 7)], .0017 * s * lw, INK_, .0046 * s, (1, 1, 1))
            far or [S.ribbon(ik_, [TX(x, hem + .046), TX(x, hem + .012)], .0011 * s, INK_, .0046 * s, (.6, 1, .4)) for x in np.linspace(-hw, hw, 15)]
        if sp.get('hood'):   # kangaroo pocket: painted edge and stitches
            z1 = 1.085; pk = [(-.085, z1), (.085, z1), (.128, .985), (.122, hem + .06), (-.122, hem + .06), (-.128, .985), (-.085, z1)]; [S.ribbon(sd, [TX(a[0] * g, a[1]), TX((a[0] + b_[0]) / 2 * g, (a[1] + b_[1]) / 2), TX(b_[0] * g, b_[1])], .0065 * s, dark(top, .74), .0036 * s, (1, 1, 1)) for a, b_ in (pk[1:3], pk[5:7])]; far or [S.ribbon(hl, [TX(x * g, z1 - .012), TX((x + .008) * g, z1 - .012)], .0014 * s, lite(top), .005 * s, (1, 1, 1)) for x in np.linspace(-.08, .072, 11)]
        if q['SL'] >= 1:
            for i in (-1, 1):
                a, e, h = w_(q['sh'][i]), w_(q['el'][i]), w_(q['ha'][i]); r = (q['ar'][1] + .016 * bu) * s; limbf(S, a, e, r, (.38, .70, .90), top, w=.010, flip=i); limbf(S, e, h, r * .9, (.10, .34, .62), top, w=.009, flip=-i); d = (h - e).normalized(); n = d.cross(camw); n = n.normalized() if n.length > .1 else rt; c = h - d * .050 * s; rr = (q['ar'][3] + .016) * s
                S.ribbon(sd, [c - n * rr * 1.1, c + d * .006 * s, c + n * rr * 1.1], .020 * s, dark(top, .80), .003 * s, (1, 1, 1)); S.ribbon(ik_, [c - n * rr * 1.1 - d * .022 * s, c - d * .015 * s, c + n * rr * 1.1 - d * .022 * s], .0017 * s * lw, INK_, .0046 * s, (1, 1, 1)); far or [S.ribbon(ik_, [c + n * rr * x - d * .010 * s, c + n * rr * x + d * .018 * s], .0010 * s, INK_, .0046 * s, (.6, 1, .4)) for x in (-.6, -.2, .2, .6)]
    if q['LGO'] and not q['skirt'] and q['LL'] >= .9:
        S = Skin(q['LGO'], camw); pw = w_(q['pel'])
        for i in (-1, 1):
            h, k, a = w_(q['hip'][i]), w_(q['kn'][i]), w_(q['an'][i]); r = .062 * g * s; [(lambda p: (S.ribbon(sd, p, .010 * s, dark(legs), .0035 * s, (1, .8, .02)), S.ribbon(ik_, p, .0019 * s * lw, INK_, .0046 * s, (1, .7, .05))))([pw + rt * i * .012 * s - up_ * .115 * s, pw + rt * i * (.05 + .02 * j) * s - up_ * (.105 + .035 * j) * s, pw + rt * i * (.092 + .01 * j) * s - up_ * (.085 + .075 * j) * s]) for j in (0, 1)]
            limbf(S, h, k, r, (.62, .84, .97), legs, w=.010, flip=i); limbf(S, k, a, r * .82, (.08, .30, .70, .84, .95), legs, w=.010, span=(-.95, .55), flip=-i); d = (a - h).normalized(); S.ribbon(ik_, [w_(q['pel'] + V((i * .115 * g, -.03, .02))), w_(q['pel'] + V((i * .085 * g, -.08, -.015))), w_(q['pel'] + V((i * .070 * g, -.09, -.06)))], .0017 * s * lw, INK_, .0046 * s, (1, 1, .4))
    if q['LGO'] and q['skirt']:
        S = Skin(q['LGO'], camw); pw = w_(q['pel']); [(S.ribbon(sd, [pw + rt * x * .55 * s - up_ * .02 * s, pw + rt * x * .85 * s - up_ * .2 * s, pw + rt * x * 1.05 * s - up_ * .44 * s], .010 * s, dark(legs), .0035 * s, (.05, .7, 1)), S.ribbon(ik_, [pw + rt * x * .85 * s - up_ * .16 * s, pw + rt * x * .96 * s - up_ * .3 * s, pw + rt * x * 1.05 * s - up_ * .43 * s], .0018 * s, INK_, .0046 * s, (.05, 1, 1))) for x in np.array([-.15, -.08, -.015, .06, .13]) * g]
    if not sp.get('bust') and not far:   # laces, toe cap, stripe on the sole
        for i in (-1, 1):
            a = q['an'][i]; dd = V((math.sin(math.radians(12 * i)), -math.cos(math.radians(12 * i)), 0)); sd2 = V((dd.y, -dd.x, 0)); z0 = a.z - .085; [tube(ik_, [w_(V((a.x, a.y, z0 + .083 - .010 * j)) + dd * (.022 + .024 * j) + sd2 * x) for x in (-.024, 0, .024)], .0032 * s, INK_, 5) for j in range(3)]
    for b, nm in ((sd, 'fsd'), (hl, 'fhl'), (ik_, 'fik')):
        if b.v: o = b.obj(q['name'] + nm, T, False); o.lineart.usage = 'EXCLUDE'; q['objs'].append(o)

def hand_(hb, ink, p, d, cam, i, fist, sp, off=False, thumb=None, fan=False):
    """a drawn hand: solid palm, four round fingers side by side, thumb. fist > .55 closes the fingers round whatever passes through the returned grip point.
    The finger row lies flat to the camera, so the hand always reads"""
    S = sp.get('hnd', 1.36); lg_ = sp.get('fing', 1); c = cam - d * cam.dot(d); n = c.normalized() if c.length > .12 else d.cross(V((1, 0, 0))).normalized(); sd = d.cross(n).normalized(); pr = V(thumb) if thumb else V((-i * .75, -.45, .5)); sd = sd if sd.dot(pr) >= 0 else -sd; g_ = p + d * .058 * S
    if off: return g_
    P_ = lambda a, b, c_: p + d * a * S + sd * b * S + n * c_ * S; o1 = np.ones(3); cl = fist > .55; r = [.0138 * S, .0134 * S, .0118 * S]
    if lg_ > 1.25 and not cl:   # the Janitor: narrow palm, long thin fingers that never touch, a knob at every knuckle
        f = max(0, fist); w = min(1, (lg_ - 1) / .9); limb(hb, [P_(-.03, 0, 0), P_(.014, 0, 0), P_(.046, 0, 0)], [.020 * S, .026 * S, .029 * S], 14); [ball(hb, P_(.046, b, 0), .0165 * S, o1, 12) for b in (-.027, .027)]
        for q in range(4):
            b = (1.5 - q) * .0205; L = (.100, .118, .110, .086)[q] * (.55 + .5 * w); a = (1.5 - q) * .17; k = lambda u, h: P_(.050 + L * u * math.cos(a), b + L * u * math.sin(a), h); h1, h2 = .012 + .02 * f, .018 + .055 * f; u2 = 1 - .30 * f
            limb(hb, [P_(.040, b * .9, 0), k(.24, .006), k(.46, h1), k(.74, (h1 + h2) / 2 + .003), k(u2, h2)], [.0112 * S, .0088 * S, .0108 * S, .0082 * S, .0058 * S], 10)
        limb(hb, [P_(.0, .020, .004), P_(.030, .046, .012), P_(.066, .062, .022 + .02 * f), P_(.098, .058, .026 + .03 * f)], [.0120 * S, .0104 * S, .0096 * S, .0060 * S], 10); return g_
    limb(hb, [P_(-.022, 0, 0), P_(.012, 0, 0)], [.026 * S * .9, .030 * S], 14); ball(hb, P_(.034, -.001, -.002), .036 * S, o1, 18, (1, 1, 1))
    [ball(hb, P_(.040, b, -.003), .024 * S, o1, 12) for b in (-.022, .022)]
    for q in range(4):
        b = (1.5 - q) * .0232; L_ = (.060, .068, .064, .050)[q]
        if cl:   # fingers folded over the front, knuckles out
            e = .072 + (.004, .008, .006, 0)[q]; limb(hb, [P_(.040, b, .002), P_(e, b * 1.04, .012), P_(e - .012, b * 1.04, .036), P_(.026, b * .98, .040)], [r[0], r[0], r[0] * .98, r[1] * .95], 10)
            if q: ink.append([P_(e + .004, b + .0118, .024), P_(e - .014, b + .0118, .0505), P_(.030, b + .0116, .0535)])
        else:
            f = max(0, fist); sp_ = 1.32 if fan else 1.0; t_ = (1.5 - q) * (.24 if fan else .05); L = L_ * lg_ * (1 - .22 * f); D = lambda k: (.054 + L * k, b * sp_ + t_ * L * k); k1, k2 = D(.5), D(1); limb(hb, [P_(.040, b, 0), P_(.056, b * sp_, .002), P_(k1[0], k1[1], .004 + .022 * f), P_(k2[0] - .02 * f, k2[1], .006 + .042 * f)], [r[0], r[0], r[1], r[2]], 10)
            if q and not fan: ink.append([P_(.060, b + .0116, .013 + .004 * f), P_(.054 + L * .5, b + .0116 + t_ * L * .5, .014 + .020 * f)])
    if cl: limb(hb, [P_(.008, .026, .010), P_(.026, .040, .030), P_(.052, .030, .050), P_(.058, .008, .054)], [r[0] * 1.05, r[0] * 1.12, r[0] * 1.05, r[1]], 10); ink.append([P_(.040, .020, .066), P_(.050, .000, .069), P_(.062, -.006, .062)])
    else: lt = (1 + .35 * (lg_ - 1)); limb(hb, [P_(.004, .022, .004), P_(.026, .044, .010), P_(.026 + .028 * lt, .044 + (.022 if fan else .008) * lt, .014 + .012 * max(0, fist))], [r[0] * 1.1, r[0] * 1.08, r[1]], 10)
    return g_
def human(sp, pose, at, yaw=0, vox=.012, lw=1.0, mats=None, coll=None, xcoll=None, name='p'):
    """sp: h, skin, hair (style, colour), top (colour or f), sleeve 0..1 (1 = wrist), legs, legl 0..1, shoe, girth, muscle, extra...
    pose: lean (rad), hL/hR hand targets, fL/fR ankle targets, pel (offset), yawH head turn, tilt, mood"""
    T, F = mats; g = sp.get('g', 1.0); mu = sp.get('mu', 1.0); s = sp.get('h', 1.75) / 1.75; ln = pose.get('lean', 0); pel = V((0, 0, .95)) + V(pose.get('pel', (0, 0, 0)))
    R = Matrix.Rotation(ln, 4, 'X'); up = lambda x, y, z: pel + (R @ V((x, y, z - .95)))
    rot = pose.get('rot') or Matrix(); W = Matrix.Translation(V(at)) @ Matrix.Rotation(math.radians(yaw), 4, 'Z') @ rot @ Matrix.Scale(s, 4); objs = []
    def done(b, nm, col, it=5, v=None):
        if not b.v: return
        o = fuse(b, name + nm, T, col, v or vox, it, coll); o.data.transform(W); o.data.update(); objs.append(o); return o
    inkb = B(); wh = B(); cam = rot.to_3x3().inverted() @ Matrix.Rotation(math.radians(CY[0] - yaw), 3, 'Z') @ V((0, -1, 0))   # toward the camera, in local space
    sw = .163 * (.55 + .45 * g) * (1 + .3 * (mu - 1)); st_ = pose.get('sway', 0); sh = {i: up(i * sw, 0, 1.372 + i * st_ * .5) for i in (-1, 1)}; hip = {i: pel + V((i * .074 * g, 0, -.03 - i * st_ * .4)) for i in (-1, 1)}
    an = {-1: V(pose.get('fL', (-.10, 0, .085))), 1: V(pose.get('fR', (.10, 0, .085)))}; ha = {-1: V(pose.get('hL', (-.2, -.06, .85))), 1: V(pose.get('hR', (.2, -.06, .85)))}
    kn, el = {}, {}
    for i in (-1, 1):
        kn[i], an[i] = ik(hip[i], an[i], .43, .425, pose.get('kp', (i * .15, -1, 0))); el[i], ha[i] = ik(sh[i], ha[i], .285 * sp.get('al', 1), .265 * sp.get('al', 1), pose.get('eL' if i < 0 else 'eR', (i * .8, .6, -.4)))
    for i in pose.get('noarm', ()): el[i] = sh[i] + V((i * .030, 0, -.050)); ha[i] = sh[i] + V((i * .042, 0, -.088))   # only a stump of sleeve
    for i in (-1, 1):   # sitting: a hand that would sink into the thigh rests on top of it
        if kn[i].z > hip[i].z - .22 and kn[i].y < hip[i].y - .2 and hip[i].y > ha[i].y > kn[i].y - .10 and abs(ha[i].x - kn[i].x) < .13:
            z_ = hip[i].z + (kn[i].z - hip[i].z) * min(1, max(0, (ha[i].y - hip[i].y) / (kn[i].y - hip[i].y)))
            if ha[i].z < z_ + .085: el[i], ha[i] = ik(sh[i], V((ha[i].x, ha[i].y - .02, z_ + .095)), .285 * sp.get('al', 1), .265 * sp.get('al', 1), pose.get('eL' if i < 0 else 'eR', (i * .8, .6, -.4)))
    ph = pose.get('fy', 0)
    # legs / trousers
    lg = B(); sk = B(); LL = sp.get('legl', 1.0); wd = sp.get('wide', 1.0); skirt = sp.get('skirt')
    for i in (-1, 1):
        r = [.078 * g * mu**.5, .056 * mu**.5, .043]; a0 = hip[i] + V((0, 0, .03)); kk = kn[i]; calf = kk.lerp(an[i], .3) - (V((0, -1, 0)) * .012)
        if skirt or LL < 1: 
            c0_ = kk if (skirt or LL <= .5) else kk.lerp(an[i], (LL - .5) * 2 - .04); u0 = (LL - .5) * 2 if LL > .5 and not skirt else 0
            limb(sk, [c0_, c0_.lerp(an[i], .35) + V((0, .01, 0)), an[i]], [r[1] * (.86 - .1 * u0), .049 * mu**.6, .031])
        if skirt:   # the cloth follows the thigh, so a running or sitting leg never floats free of the skirt
            d_ = kk - a0
            if math.hypot(d_.x, d_.y) > .13 and not sp.get('bust'): bpy.app.driver_namespace['redraw'] = 1; limb(lg, [a0, a0.lerp(kk, .5), a0.lerp(kk, .92)], [.085 * g, .088 * g, .084 * g])
            continue
        e = 1.03; pr = [r[0] * e, r[0] * .93 * e, r[1] * 1.08 * wd, .058 * wd, .05 * wd]; pts = [a0, a0.lerp(kk, .5), kk, kk.lerp(an[i], .4), an[i] + V((0, 0, .015))]
        if LL < 1: cut = kk.lerp(an[i], max(0, (LL - .5) * 2)) if LL > .5 else a0.lerp(kk, LL * 2); pts = [a0, a0.lerp(cut, .5), cut]; pr = [r[0] * e, r[0] * .96 * wd, r[1] * 1.3 * wd]
        limb(lg, pts, pr)
        if LL >= 1: ball(lg, kk, pr[2] * .97, np.ones(3), 14, (1, 1, 1.5))   # a straight leg pinched to nothing at the knee
    if not skirt: etube(lg, [pel + V((0, 0, -.09)), pel + V((0, 0, -.02)), pel + V((0, 0, .1))], [.115 * g, .135 * g, .12 * g], [.085 * g, .1 * g, .085 * g])
    else: etube(lg, [pel + V((0, 0, .1)), pel + V((0, 0, -.05)), pel + V((0, 0, -.42))], [.11 * g, .165 * g, .2 * g], [.070 * g, .115, .15])
    if sp.get('bust'): lg = B()
    LGO = done(lg, 'leg', sp['legs'])
    # torso garment + sleeves
    tp = B(); hem = sp.get('hem', .9); th_ = max(math.hypot(kn[i].x - hip[i].x, kn[i].y - hip[i].y) for i in (-1, 1)) / .43; th_ = max([th_] + [1.0 for i in (-1, 1) if kn[i].z > hip[i].z - .12]); hem = hem if skirt else max(hem, hem + (.985 - hem) * min(1, max(0, th_ - .45) / .4))   # sitting or flying: the hoodie rides up, it never hangs between the legs
    SL = sp.get('sleeve', 1.0); fat = sp.get('fat', 1.0); bul = sp.get('bulk', 1.0)
    zs = [hem, max(.96, hem + .03), 1.07, 1.21, 1.32, 1.385, 1.43, 1.465, 1.49]; rx = [.178*fat, .168*fat, .15*fat, .16*mu**.6, .168*mu**.7, .152*mu**.6, .112*mu**.4, .072, .058]; ry = [.132*fat, .124*fat, .108*fat, .115*mu**.6, .112*mu**.6, .096, .078, .062, .054]
    if sp.get('flare'): rx[0] *= 1.25; ry[0] *= 1.3
    etube(tp, [up(0, 0, z) for z in zs], [q * g * bul for q in rx], [q * g * bul for q in ry])
    ar = [.054 * mu, .047 * mu**1.1, .04 * mu, .03 * mu**.6]; arm = B(); 
    for i in (-1, 1):
        pts = [sh[i], sh[i].lerp(el[i], .45), el[i], el[i].lerp(ha[i], .3), ha[i]]; limb(arm, [up(i * sw * .6, 0, 1.385)] + pts, [ar[0] * .8, ar[0] * 1.02, ar[1] * (1.12 if mu > 1.1 else 1), ar[2] * .95, ar[2] * (1.12 if mu > 1.1 else 1), ar[3] * .92])
        if SL > 0:
            c = .01 * bul + .004
            if SL >= 1: sp_ = pts; rr = [ar[0] + c, ar[1] + c + .002, ar[2] + c + .003, ar[2] + c, ar[3] + c * 1.2]
            else: e_ = sh[i].lerp(el[i], SL); sp_ = [sh[i], sh[i].lerp(e_, .5), e_]; rr = [ar[0] + c, ar[1] + c + .006, ar[1] + c + .012]
            limb(tp, [up(i * sw * .5, 0, 1.392)] + sp_, [ar[0] * .85] + rr)
    fy_ = lambda z: -float(np.interp(z, zs, ry)) * g * bul - .012
    if SL > 0 and not sp.get('hood'):
        cb = B(); tube(cb, [up(.064 * math.cos(a), .056 * math.sin(a) - .004, 1.478 + .014 * math.sin(a)) for a in np.linspace(0, 2*math.pi, 20)[:-1]], .0135 if not sp.get('zip') else .02, np.ones(3), 8, True); done(cb, 'col', sp.get('collar', sp['top'] if not callable(sp['top']) else sp['top'](V((0, 0, 1.6)))), 1, min(vox, .008))
    if sp.get('hood'):
        cb = B(); tube(cb, [up(.098 * math.cos(a), .085 * math.sin(a) + .02, 1.452 + .034 * math.sin(a)) for a in np.linspace(0, 2*math.pi, 24)[:-1]], [.03 + .02 * max(0, math.sin(a)) for a in np.linspace(0, 2*math.pi, 24)[:-1]], np.ones(3), 10, True); ball(cb, up(0, .115, 1.41), .085, np.ones(3), 14, (1.15, .6, 1.0)); done(cb, 'hood', sp['top'], 4, min(vox, .009))
        for i in (-1, 1): stroke(wh, [up(i * .035, fy_(1.41) - .012, 1.41), up(i * .043, fy_(1.34) - .012, 1.35), up(i * .037, fy_(1.27) - .010, 1.265)], .0065)
        stroke(inkb, [up(-.105 * g, fy_(1.08) + .022, 1.08), up(-.085 * g, fy_(1.08) + .006, 1.085), up(.085 * g, fy_(1.08) + .006, 1.085), up(.105 * g, fy_(1.08) + .022, 1.08)], .003 * lw)
        for i in (-1, 1): stroke(inkb, [up(i * .1 * g, fy_(1.07) + .018, 1.075), up(i * .13 * g, fy_(.98) + .035, .97)], .003 * lw)
    if sp.get('badge'):
        num, bc = sp['badge']; bx0 = up(.0 if not sp.get('zip') else .07, fy_(1.27) - .012, 1.27); bb = B(); box(bb, bx0 - V((.047, .008, .03)), bx0 + V((.047, .008, .03)), hexc('#1B1D28'), .006); o = bb.obj(name + 'bdg', T, False); o.data.transform(W); objs.append(o)
        c_ = bpy.data.curves.new('n', 'FONT'); c_.body = str(num); c_.size = .058; c_.align_x = c_.align_y = 'CENTER'; c_.font = __import__('kit').font('arialbd'); o = bpy.data.objects.new('n', c_); bpy.context.scene.collection.objects.link(o); c_.materials.append(F[bc]); o.matrix_world = W @ Matrix.Translation(bx0 - V((0, .0095, 0))) @ Matrix.Rotation(math.pi/2, 4, 'X'); o.lineart.usage = 'EXCLUDE'; objs.append(o)
    if sp.get('zip'): stroke(inkb, [up(0, fy_(z), z) for z in np.linspace(1.44, hem + .01, 7)], .0032 * lw)
    TPO = done(tp, 'top', sp['top'], sp.get('smooth', 5))
    # skin: neck, arms, hands with fingers, head
    nk = up(0, -.005, 1.52); hd = V((0, -.03, 1.645)); hd = up(*hd) + V((0, 0, 0)); 
    tube(sk, [up(0, .01, 1.42), nk, hd + V((0, .012, -.07))], [.056 * mu**.5, .046 * mu**.6, .046 * mu**.5], np.ones(3), 12)
    if SL <= 0: [ball(sk, up(i * sw * .5, 0, 1.40), .075 * mu**.5, np.ones(3), 12, (1.3, .8, .75)) for i in (-1, 1)]
    done(arm, 'arm', sp['skin']); hb = B()
    grip = {}; hink = []
    for i in (-1, 1): grip[i] = hand_(hb, hink, ha[i], V(pose['hd'][i]).normalized() if i in pose.get('hd', {}) else (ha[i] - el[i]).normalized(), cam, i, 0 if i == pose.get('openh') else pose.get('fistL' if i < 0 else 'fistR', pose.get('fist', 0)), sp, i in pose.get('nohand', ()) or i in pose.get('noarm', ()), pose.get('thumb', {}).get(i), i == pose.get('openh') or pose.get('open'))
    if vox < .0145: [stroke(inkb, q, .0030 * lw) for q in hink]
    hands = done(hb, 'hand', sp.get('glove') or sp['skin'], 3, sp.get('hv', .0058 if vox < .01 else .010)); done(sk, 'skin', sp['skin'])
    HM = Matrix.Translation(hd) @ Matrix.Rotation(math.radians(pose.get('yawH', 0)), 4, 'Z') @ Matrix.Rotation(pose.get('nod', 0) + ln * pose.get('hk', .5), 4, 'X') @ Matrix.Rotation(pose.get('tilt', 0), 4, 'Y'); hs = sp.get('hs', 1.0 if sp.get('ball') else 1.13); HM = HM @ Matrix.Scale(hs, 4)
    def headdone(b, nm, col, it, v):
        if not b.v: return
        o = fuse(b, name + nm, T, col, v, it, coll); o.data.transform(W @ HM); objs.append(o); return o
    inkH = B(); whH = B(); irH = B()
    if sp.get('ball') and pose.get('head'): pose['head'](dict(HM=HM, W=W, T=T, F=F, coll=coll, objs=objs, name=name, pose=pose))
    elif sp.get('ball'):   # our hero: smooth white ball head
        rb = .2; h_ = B(); ball(h_, (0, 0, .09), rb, np.ones(3), 40); o = h_.obj(name + 'head', T); C = np.tile([*hexc('#F4F1F2'), 1], (len(o.data.loops), 1)); o.data.color_attributes['Col'].data.foreach_set('color', C.astype(np.float32).ravel()); o.data.transform(W @ HM); objs.append(o)
        if coll: [c.objects.unlink(o) for c in list(o.users_collection)]; coll.objects.link(o)
        S = lambda x, z, off=.002: (x, -math.sqrt(max(1e-6, rb*rb - x*x - (z-.09)**2)) - off, z)
        for i in (-1, 1): 
            ey = []; n_ = 18
            for q in range(n_): a = 2*math.pi*q/n_; ey.append(S(i * .062 + .017 * math.cos(a), .09 + .03 * math.sin(a), .0025))
            inkH.add(ey, [list(range(n_))], np.ones(3)); whH.add([(p_[0] - .004, p_[1] - .003, .102 + (p_[2] - .09) * .28) if False else S(i * .062 - .005 + .0055 * math.cos(2*math.pi*q/n_), .103 + .008 * math.sin(2*math.pi*q/n_), .005) for q, p_ in enumerate(ey)], [list(range(n_))], np.ones(3))
            stroke(inkH, [S(i * .035, .137), S(i * .062, .148 + .006 * i), S(i * .092, .137)], .0045)
        stroke(inkH, [S(-.02, .022), S(0, .026), S(.022, .021)], .0036)
    else:
        h_ = B(); k = 26; pr = [(r * (1.0 if z > -.03 else (1.06 if sp.get('jaw') else .96)), z) for r, z in HP]
        P_ = [(r * math.cos(2*math.pi*j/k) * .93, r * math.sin(2*math.pi*j/k) * (1.12 if math.sin(2*math.pi*j/k) > 0 else 1.04) + (.008 if z > .02 else -.006 * (z < -.06)), z) for r, z in pr for j in range(k)]
        h_.add(P_, [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(len(pr)-1) for j in range(k)] + [list(range(k))[::-1], [(len(pr)-1)*k+j for j in range(k)]], np.ones(3))
        tube(h_, [(0, -.080, .022), (0, -.094, -.012), (0, -.102, -.03), (0, -.084, -.04)], [.007, .0095, .0125, .008], np.ones(3), 9)   # nose
        for i in (-1, 1): ball(h_, (i * .079, .008, -.008), .021, np.ones(3), 12, (.42, .8, 1.25))
        headdone(h_, 'head', sp['skin'], 3, min(vox, .0055))
        S = lambda x, z, off=.0015: (x * 1.0, -math.sqrt(max(1e-6, (hr(z) * .985)**2 - (x/.93)**2)) * (1.05 if z > -.045 else 1.13) - off - .0025, z); mood = pose.get('mood', 'flat')
        for i in (-1, 1):
            ex = i * .033
            if mood == 'howl': stroke(inkH, [S(ex - .017, .004), S(ex - .006, .016), S(ex + .006, .016), S(ex + .017, .004)], .0036)
            elif mood == 'closed': stroke(inkH, [S(ex - .015, .008), S(ex, .003), S(ex + .015, .008)], .0026)
            else:
                stroke(inkH, [S(ex - i * .015, .009), S(ex, .017), S(ex + i * .018, .010)], .003); n_ = 12   # lid + iris
                whH.add([S(ex + .0145 * math.cos(2*math.pi*q/n_), .009 + .0068 * math.sin(2*math.pi*q/n_), .0008) for q in range(n_)], [list(range(n_))], np.ones(3))
                irH.add([S(ex + pose.get('gx', 0) + .0056 * math.cos(2*math.pi*q/n_), .0095 + .0072 * math.sin(2*math.pi*q/n_), .0022) for q in range(n_)], [list(range(n_))], np.ones(3))
            bz = .036 + (.004 if mood == 'shock' else 0); br = {'angry': -.009, 'sad': .009}.get(mood, 0); stroke(inkH, [S(ex - i * .017, bz + br), S(ex, bz + .005), S(ex + i * .021, bz - .001 - br * .3)], .0042 if not sp.get('fem') else .0028)
        stroke(inkH, [(.004, -.103, -.008), (.012, -.108, -.027), (.002, -.108, -.036)], .0016)   # nose line on the shadow side
        if mood == 'howl':   # big open laugh with a teeth band
            top = [(-.036, -.050), (-.018, -.054), (0, -.055), (.018, -.054), (.036, -.050)]; o_ = pose.get('gape', 1); bot = [(.031, -.050 - .022 * o_), (.016, -.054 - .032 * o_), (0, -.055 - .035 * o_), (-.016, -.054 - .032 * o_), (-.031, -.050 - .022 * o_)]
            inkH.add([S(x, z, .003) for x, z in top + bot], [list(range(10))], np.ones(3)); whH.add([S(x * .88, z - .001, .0048) for x, z in top] + [S(x * .84, z - .010, .0048) for x, z in top[::-1]], [list(range(10))], np.ones(3))
        elif mood in ('laugh', 'shock'):
            n_ = 14; w_, h1 = (.026, .017) if mood == 'laugh' else (.013, .017); inkH.add([S(w_ * math.cos(2*math.pi*q/n_), -.068 + (h1 * math.sin(2*math.pi*q/n_) if math.sin(2*math.pi*q/n_) < 0 or mood == 'shock' else .004 * math.sin(2*math.pi*q/n_)), .003) for q in range(n_)], [list(range(n_))], np.ones(3))
            if mood == 'laugh': whH.add([S(-.02, -.066, .0045), S(.02, -.066, .0045), S(.017, -.072, .0045), S(-.017, -.072, .0045)], [(0, 1, 2, 3)], np.ones(3))
        else: c = {'smile': -.005, 'sad': .004, 'angry': .003}.get(mood, 0); stroke(inkH, [S(-.019, -.067), S(0, -.067 + c), S(.021, -.066)], .0024); stroke(inkH, [S(-.007, -.083), S(.007, -.083)], .0013)
        # hair
        st, hcx = sp['hair']; q = B(); sc = lambda t, a, r=1.0: (hr(.129 * math.cos(t)) * r * math.cos(a), hr(.129 * math.cos(t)) * r * 1.1 * math.sin(a) + .008, .129 * math.cos(t) * (1 + (r - 1) * .8))
        r_ = np.random.default_rng(abs(hash(name)) % 9999 if False else sum(map(ord, name)))
        if st != 'bald':
            f0, bk = {'short': (.27, .6), 'bob': (.42, .95), 'afro': (.36, .72), 'cap': (.38, .62), 'bun': (.34, .7), 'long': (.36, 1.0), 'spike': (.33, .64), 'fringe': (.43, .72)}[st]
            nt_, na_, rb_, kb_ = (17, 30, .0135, 8) if vox < .012 else (9, 18, .0185, 6)
            for ti in range(nt_):
                for ai in range(na_):
                    a = 2*math.pi*ai/na_; fr_ = max(0, -math.sin(a)) ** .7; side = max(0, 1 - abs(abs(math.cos(a)) - .93) / .1) * (math.sin(a) < 0); jag = .035 * math.sin(a * 9 + len(name)) * fr_; tm = math.pi * ((f0 + jag) * fr_ + bk * (1 - fr_) + .1 * side); t_ = tm * (ti + .5) / nt_
                    if t_ < math.pi * .98 and not (st == 'cap' and .129 * math.cos(t_) > .035): ball(q, sc(t_, a, 1.03 if st != 'afro' else 1.2), rb_ if st != 'afro' else .032, np.ones(3), kb_)
            if st in ('bob', 'long'):
                for i in range(16): a = math.pi * (-.08 + 1.16 * i / 15); x_, y_ = .086 * math.cos(a), .098 * math.sin(a) + .006; zb = -.115 if st == 'bob' else -.24; tube(q, [(x_ * .92, y_ * .92, .082), (x_ * 1.06, y_ * 1.05, .03), (x_ * 1.1, y_ * 1.08, -.05), (x_ * 1.02, y_ * 1.05, zb)], [.020, .021, .021, .008], np.ones(3), 8)
            if st == 'bun': ball(q, (0, .1, .1), .045, np.ones(3), 14)
            if st in ('spike', 'fringe', 'short'):
                for i in range({'spike': 26, 'fringe': 9, 'short': 0}[st]):
                    if st == 'spike': a = r_.uniform(0, 2*math.pi); t_ = r_.uniform(.02, .3) * math.pi; c0 = V(sc(t_, a)); d_ = (c0.normalized() + V((.55, -.12, .25))).normalized(); tube(q, [c0, c0 + d_ * .035, c0 + d_ * r_.uniform(.055, .085) + V((.012, 0, -.006))], [.017, .012, .002], np.ones(3), 7)
                    else: x_ = -.068 + .0165 * i; tube(q, [(x_ * .7, -.06, .105), (x_, -.093 + abs(x_) * .35, .07), (x_ * 1.12 + .006, -.09 + abs(x_) * .5, .03 + .008 * (i % 3))], [.016, .013, .003], np.ones(3), 7)
            headdone(q, 'hair', hcx, 14 if st in ('short', 'bob', 'bun', 'long', 'cap', 'afro') else 4, min(vox, .007))
            shn = B()
            if st not in ('cap', 'spike'):
                for a0_, a1_, t0_ in ((-2.5, -1.75, .17), (-1.35, -1.0, .2)):
                    stroke(shn, [V(sc(math.pi * t0_ * (1 + .12 * math.sin(3 * a_)), a_, 1.16 if st != 'afro' else 1.45)) for a_ in np.linspace(a0_, a1_, 6)], .0042)
                o = shn.obj(name + 'shn', T, False); c1 = np.array(hexc(hcx)) * 1.5 + .035; o.data.color_attributes['Col'].data.foreach_set('color', np.tile([*c1, 1], (len(o.data.loops), 1)).astype(np.float32).ravel()); o.data.transform(W @ HM); o.lineart.usage = 'EXCLUDE'; objs.append(o)
            if st == 'cap':
                c_ = B(); n_ = 28; m_ = 9
                P_ = [(.1 * math.sin(math.pi/2*q/m_) ** .8 * math.cos(2*math.pi*j/n_) * .97, .1 * math.sin(math.pi/2*q/m_) ** .8 * 1.13 * math.sin(2*math.pi*j/n_) + .008, .05 + .098 * math.cos(math.pi/2*q/m_) + (.012 if q < m_ else 0)) for q in range(m_ + 1) for j in range(n_)]
                c_.add(P_, [(q*n_+j, (q+1)*n_+j, (q+1)*n_+(j+1) % n_, q*n_+(j+1) % n_) for q in range(m_) for j in range(n_)] + [[m_*n_+j for j in range(n_)][::-1]], np.ones(3))
                headdone(c_, 'cap', sp.get('capc', '#8C95A2'), 2, min(vox, .0065)); c_ = B(); tube(c_, [(0, -.07, .064), (0, -.115, .058), (0, -.158, .046)], [.066, .06, .036], np.ones(3), 16)
                for v_ in c_.v: v_[:, 2] = .056 + (v_[:, 2] - .056) * .12 - np.maximum(0, -v_[:, 1] - .1) * .25 - np.abs(v_[:, 0]) * .12
                headdone(c_, 'brim', sp.get('brimc', sp.get('capc', '#8C95A2')), 1, min(vox, .0045))
        if sp.get('beard'): 
            q = B(); [ball(q, (hr(z) * .96 * math.cos(a), hr(z) * 1.06 * math.sin(a) - .004, z), .0165, np.ones(3), 8) for z in (-.118, -.1, -.08, -.062) for a in np.linspace(-math.pi, 0, 15) if not (z > -.075 and abs(math.cos(a)) < .5)]; headdone(q, 'beard', hcx, 3, min(vox, .0065))
    # shoes
    so = B(); sl = B()
    for i in (-1, 1):
        fy = math.radians(pose.get('toe', 12) * i); d = V((math.sin(fy), -math.cos(fy), 0)); a = an[i]; z0 = a.z - .085; heel = pose.get('heel', {}).get(i, 0)
        tube(so, [a + V((0, 0, .012)), a - V((0, 0, .03)) - d * .012, V((a.x, a.y, z0 + .042 + heel)) - d * .03], [.045, .046, .038], np.ones(3), 10); tube(so, [V((a.x, a.y, z0 + .04 + heel)) - d * .035, V((a.x, a.y, z0 + .042 + heel * .5)) + d * .06, V((a.x, a.y, z0 + .034)) + d * .125, V((a.x, a.y, z0 + .03)) + d * .165], [.037, .042, .038, .022], np.ones(3), 12)
        k0_ = len(sl.v); tube(sl, [V((a.x, a.y, z0 + .012 + heel)) - d * .06, V((a.x, a.y, z0 + .012 + heel * .5)) + d * .05, V((a.x, a.y, z0 + .012)) + d * .18], [.035, .043, .028], np.ones(3), 10)
        for q in sl.v[k0_:]: q[:, 2] = np.clip(q[:, 2], z0 + .001, z0 + .022 + heel)   # flat under this foot, wherever the foot is
    if not pose.get('rot'):
        for q in so.v: q[:, 2] = np.maximum(q[:, 2], .012)
    if sp.get('bust'): so, sl = B(), B()
    if F.get('shade') and sp.get('ground', 1) and not sp.get('bust'):   # soft contact shadow
        for i in (-1, 1):
            q = B(); c0 = W @ V((an[i].x, an[i].y - .05, 0)); q.add([(c0.x + .2 * math.cos(a) + .05, c0.y + .17 * math.sin(a), at[2] + .004 + .0004 * i) for a in np.linspace(0, 2*math.pi, 25)[:-1]], [list(range(24))], np.ones(3)); o = q.obj(name + 'sh', F['shade'], False); o.lineart.usage = 'EXCLUDE'; objs.append(o)
    done(so, 'shoe', sp.get('shoe', '#E6E2DC'), 3, min(vox, .009))
    if sl.v: o = sl.obj(name + 'sole', T); C = np.tile([*hexc(sp.get('sole', '#2B2A33')), 1], (len(o.data.loops), 1)); o.data.color_attributes['Col'].data.foreach_set('color', C.astype(np.float32).ravel()); o.data.transform(W); objs.append(o)
    if coll: [c.objects.unlink(o) for c in list(o.users_collection)]; coll.objects.link(o)
    # drawn folds: short tapered strokes on the camera side of joints
    fw = .0032 * lw; on = lambda p, r: p + cam * (r + .004)
    if 0:
        for i in (-1, 1): r = ar[2] + .02 * bul; e_ = el[i]; ax = (sh[i] - e_).normalized(); bx_ = (ha[i] - e_).normalized(); inn = (ax + bx_); inn = inn.normalized() if inn.length > .1 else V((-i, 0, 0)); stroke(inkb, [on(e_ + inn * .03 + ax * .012, r * .8), on(e_ + ax * .02, r)], fw); stroke(inkb, [on(e_ + inn * .028 + bx_ * .014, r * .8), on(e_ + bx_ * .024 - inn * .006, r)], fw * .8)
        for i in (-1, 1): a = sh[i]; stroke(inkb, [on(up(i * sw * .82, 0, 1.36), .098 * g), on(up(i * sw * .72, 0, 1.31), .112 * g)], fw)
    if 0:
        for i in (-1, 1): stroke(inkb, [on(kn[i] + V((-.03 * i, 0, .012)), .05), on(kn[i] + V((.012 * i, 0, -.004)), .062)], fw * .8); stroke(inkb, [on(an[i] + V((-.03, 0, .05)), .04), on(an[i] + V((.02, 0, .06)), .055)], fw * .8)
    drape(dict(TPO=TPO, LGO=LGO, sp=sp, W=W, cam=cam, up=up, sh=sh, el=el, ha=ha, kn=kn, an=an, hip=hip, pel=pel, g=g, sw=sw, hem=hem, ar=ar, bul=bul, SL=SL, LL=LL, skirt=skirt, T=T, inkb=inkb, name=name, objs=objs, lw=lw, wd=wd, vox=vox))
    c_ = pel + V((0, 0, -.12)); 0 and [stroke(inkb, [on(c_, .1 * g), on(c_ + V((i * .05, 0, .03)), .1 * g)], fw) for i in (-1, 1) if not skirt]
    ctx = dict(up=up, on=on, sh=sh, el=el, ha=ha, grip=grip, hd=hd, W=W, HM=HM, cam=cam, ink=inkb, objs=objs, done=done, pel=pel, g=g)
    if sp.get('extra'): sp['extra'](ctx)
    for b, m, M_ in ((inkb, F['ink'], W), (inkH, F['ink'], W @ HM), (whH, F['white'], W @ HM), (irH, F['ink'], W @ HM), (wh, F['white'], W)):
        if b.v: o = b.obj(name + 'dr', m, False); o.data.transform(M_); o.lineart.usage = 'EXCLUDE'; objs.append(o)
    return ctx

def umbrella(at, tilt, col, T, F, R=.58, coll=None, name='u', yaw=0.0):
    """scalloped 8-panel canopy; at = hand position (world), tilt = (x, y) lean"""
    b = B(); ik_ = B(); n = 8; m = 6; sub = 6; k = n * sub; H = .3; P = []
    for i in range(m + 1):
        r = R * i / m
        for j in range(k): a = 2*math.pi*(j/k) + yaw; e = abs(((j % sub) / sub) - .5) * 2; pin = 1 - (1 - e*e) * .085 * (i / m); P.append((r * pin * math.cos(a), r * pin * math.sin(a), -H * (i/m)**1.9 + (1 - e*e) * .018 * (i/m)))
    b.add(P, [(i*k+j, (i+1)*k+j, (i+1)*k+(j+1) % k, i*k+(j+1) % k) for i in range(m) for j in range(k)], hexc(col)); p = B(); tube(p, [(0, 0, -.98), (0, 0, .05)], .009, hexc('#3A3A48'), 7)
    for j in range(n): a = 2*math.pi*j/n + yaw; stroke(ik_, [(R*q*math.cos(a), R*q*math.sin(a), -H*q**1.9 + .004) for q in (.02, .35, .7, .99)], .0045)
    M_ = Matrix.Translation(V(at)) @ Matrix.Rotation(tilt[0], 4, 'Y') @ Matrix.Rotation(tilt[1], 4, 'X') @ Matrix.Translation((0, 0, .8))
    for q, mt, ex in ((b, T, 0), (p, T, 0), (ik_, F['ink'], 1)):
        o = q.obj(name, mt, not ex); o.data.transform(M_)
        if ex: o.lineart.usage = 'EXCLUDE'
        elif coll: [c.objects.unlink(o) for c in list(o.users_collection)]; coll.objects.link(o)

POSES = [dict(hL=(.12, -.17, 1.2), hR=(-.12, -.19, 1.17), eL=(-1, -.2, -.6), eR=(1, -.2, -.6), fist=.6),   # arms crossed
         dict(hL=(-.2, -.05, .87), hR=(.21, -.04, .88)), dict(hL=(-.05, -.17, 1.3), hR=(.22, -.03, .87), fist=.5), dict(hL=(-.17, -.1, .98), hR=(.17, -.1, .98), eL=(-1, .5, 0), eR=(1, .5, 0), fist=.6),
         dict(hL=(-.05, -.2, 1.17), hR=(.05, -.2, 1.15), fist=.6), dict(hL=(-.21, -.03, .86), hR=(.03, -.16, 1.42), fist=.4)]
UP = dict(hL=(-.2, -.03, .86), hR=(.11, -.2, 1.22), fist=1)
SK = ['#D9A98A', '#C58E6C', '#8A5A44', '#E0B79A', '#6A4336', '#B98262']; TP = ['#3B62B4', '#3F8F62', '#4A5278', '#2C8C93', '#C9BE6A', '#3B62B4', '#5B6478', '#4C9C6A', '#2F6F9A', '#8D8FA6']
LG = ['#5B6078', '#454A60', '#4B5570', '#6B6A7C', '#3C4258']; HR = ['#2A2632', '#352A2E', '#5A3E34', '#23202A', '#7A5A42', '#6E6A72']
def crowd(T, F, X, Z, rng, px0=-30, px1=1310, n=27, Yn=(9.5, 10.5), umb=9, skip=()):
    """back rows of watchers in front of the wall"""
    st = ['short', 'bob', 'short', 'cap', 'afro', 'bun', 'short', 'fringe', 'long', 'cap']; us = set(np.linspace(0, n - 1, umb).astype(int))
    for i in range(n):
        px = px0 + (px1 - px0) * i / (n - 1) + rng.uniform(-9, 9); Y = Yn[i % 2] + rng.uniform(-.15, .15); hs = st[(i * 7) % 10]; fem = hs in ('bob', 'bun', 'long'); po = dict(UP if i in us else POSES[(i * 5) % 6]); po.update(sway=rng.uniform(-.05, .05), yawH=rng.uniform(-28, 28), mood=['flat', 'smile', 'closed', 'flat', 'shock'][(i * 3) % 5], tilt=rng.uniform(-.06, .06))
        sp = dict(h=rng.uniform(1.6, 1.84), g=rng.uniform(.88, .98) if fem else rng.uniform(.96, 1.08), skin=SK[(i * 5) % 6], hair=(hs, HR[(i * 7) % 6]), top=TP[(i * 3) % 10], legs=LG[(i * 2) % 5], sleeve=1.0, fem=fem, shoe=['#C9C6CC', '#3A3848', '#8A8794'][i % 3], bulk=1.06, zip=i % 3 == 0, badge=(int(rng.integers(58, 97)), 'grn'), hem=.86, wide=1.08, capc=['#8C95A2', '#6D8B7A'][i % 2])
        if fem and i % 2: sp.update(skirt=True, legs=TP[(i * 3 + 4) % 10], flare=True)
        x = X(px, Y); yaw = rng.uniform(-22, 22) + (640 - px) * .02; c = human(sp, po, (x, Y, 0), yaw, .017, 1.5, (T, F), name=f'c{i}')
        if i in us: h_ = c['W'] @ c['ha'][1]; umbrella(h_, (rng.uniform(-.12, .12), rng.uniform(-.05, .12)), ['#C9BC4E', '#C4595C', '#C9BC4E', '#C4595C', '#CFC04F'][i % 5], T, F, R=.6, name=f'u{i}', yaw=rng.uniform(0, .7))
