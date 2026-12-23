"""Block-avatar film kit for headless Blender 5.x: materials, rounded boxes, strand-clump hair, character rig."""
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, noise
D = os.path.dirname(os.path.abspath(__file__))
COL = bpy.context.scene.collection


def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)


def N(nt, t, **k):
    n = nt.nodes.new(t)
    for a, v in k.items(): setattr(n, a, v)
    return n


def bsdf(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')


def mat(name, col, rough=.5, metal=0, emit=0, bump=0, bscale=60, sss=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = bsdf(m); c = lin(col)
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.3, .12, .08)
        b.inputs['Subsurface Scale'].default_value = .25
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    if bump:
        tc = N(nt, 'ShaderNodeTexCoord'); nz = N(nt, 'ShaderNodeTexNoise'); bp = N(nt, 'ShaderNodeBump')
        nz.inputs['Scale'].default_value = bscale; nz.inputs['Detail'].default_value = 4
        bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
        nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(nz.outputs[0], bp.inputs['Height'])
        nt.links.new(bp.outputs[0], b.inputs['Normal'])
    return m


def img_mat(name, path, rough=.5, emit=0, alpha=False):
    m = mat(name, '#ffffff', rough); nt = m.node_tree; b = bsdf(m)
    t = N(nt, 'ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs[0], b.inputs['Base Color'])
    if emit: nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if alpha: nt.links.new(t.outputs[1], b.inputs['Alpha'])
    return m


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); COL.objects.link(o); o.location = loc; o.parent = parent; return o


def obj(name, me, m=None, loc=(0, 0, 0), parent=None, rot=(0, 0, 0), smooth=True):
    o = bpy.data.objects.new(name, me); COL.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = parent
    if m: me.materials.append(m)
    if smooth: me.shade_smooth()
    return o


def from_bm(name, bm, *a, **k):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return obj(name, me, *a, **k)


def rbox(name, size, m, loc=(0, 0, 0), parent=None, bev=.06, rot=(0, 0, 0), seg=4):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x*size[0], v.co.y*size[1], v.co.z*size[2]))
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bev, min(size)*.49), segments=seg, profile=.5, affect='EDGES')
    return from_bm(name, bm, m, loc, parent, rot, bool(bev))


def cyl(name, r1, r2, h, m, loc=(0, 0, 0), parent=None, rot=(0, 0, 0), seg=32, bev=.02):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
    if bev and r2 > .05:
        bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle() > 1], offset=bev, segments=2, affect='EDGES')
    return from_bm(name, bm, m, loc, parent, rot)


def tube(name, pts, r, m, parent=None, cyclic=False, taper=1):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True
    s = cu.splines.new('NURBS'); s.points.add(len(pts)-1)
    for i, (p, q) in enumerate(zip(s.points, pts)): p.co = (*q, 1); p.radius = 1+(taper-1)*i/(len(pts)-1)
    s.use_cyclic_u = cyclic; s.use_endpoint_u = not cyclic; s.order_u = 3
    o = bpy.data.objects.new(name, cu); COL.objects.link(o); cu.materials.append(m); o.parent = parent; return o


def card(name, w, h, m, loc, parent=None, rot=(0, 0, 0)):
    """upright plane facing -Y with UVs"""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    return obj(name, me, m, loc, parent, rot, False)


# ---------- head + face ----------
HW, HD, HH = 1.5, 1.36, 1.36


def sup(v, p=4.2):
    k = (abs(v[0])**p+abs(v[1])**p+abs(v[2])**p)**(-1/p); return Vector((v[0]*k*HW/2, v[1]*k*HD/2, v[2]*k*HH/2))


def shell(cuts, grow=1):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    for v in bm.verts: v.co = sup(v.co)*grow
    return bm


def head(name, skin, parent):
    """returns (object, image node). The face PNG is projected flat on the front, mixed over skin by its alpha."""
    m = mat(name+'_skin', skin, .42, sss=.12); nt = m.node_tree; b = bsdf(m); L = nt.links.new
    tc = N(nt, 'ShaderNodeTexCoord'); sx = N(nt, 'ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sx.inputs[0])

    def ma(op, a, v, w=None):
        n = N(nt, 'ShaderNodeMath', operation=op); L(a, n.inputs[0]); n.inputs[1].default_value = v
        if w is not None: n.inputs[2].default_value = w
        return n.outputs[0]
    cx = N(nt, 'ShaderNodeCombineXYZ')
    L(ma('MULTIPLY_ADD', sx.outputs[0], 1/HW, .5), cx.inputs[0]); L(ma('MULTIPLY_ADD', sx.outputs[2], 1/HH, .5), cx.inputs[1])
    t = N(nt, 'ShaderNodeTexImage', extension='CLIP'); L(cx.outputs[0], t.inputs[0])
    al = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(t.outputs[1], al.inputs[0]); L(ma('LESS_THAN', sx.outputs[1], -HD*.28), al.inputs[1])
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA'); cin = [i for i in mx.inputs if i.type == 'RGBA']; L(al.outputs[0], mx.inputs[0])
    cin[0].default_value = lin(skin); L(t.outputs[0], cin[1]); L(next(o for o in mx.outputs if o.type == 'RGBA'), b.inputs['Base Color'])
    return from_bm(name, shell(18), m, (0, 0, HH/2-.02), parent), t


# ---------- hair: flattened tapered clumps, coloured root -> tip ----------
def hair_mat(name, root, tip, rough=.38):
    m = mat(name, root, rough); nt = m.node_tree; L = nt.links.new
    a = N(nt, 'ShaderNodeAttribute', attribute_name='h'); s = N(nt, 'ShaderNodeSeparateColor'); r = N(nt, 'ShaderNodeValToRGB'); ad = N(nt, 'ShaderNodeMath', operation='ADD')
    L(a.outputs[0], s.inputs[0]); L(s.outputs[0], ad.inputs[0]); L(s.outputs[1], ad.inputs[1]); L(ad.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].color = lin(root); e[0].position = .05; e[1].color = lin(tip); e[1].position = .95
    L(r.outputs[0], bsdf(m).inputs['Base Color']); return m


def clumps(name, specs, m, parent, loc):
    """specs: (root, dir, length, width, gravity, curl). Shape keys swayX, swayY, lift give follow-through."""
    V, F, A, T = [], [], [], []; K = 7
    for p, d, ln, w, gr, cu in specs:
        p = Vector(p); d = Vector(d).normalized(); out = Vector((p.x, p.y, p.z*.6)).normalized(); side = d.cross(out)
        side = side.normalized() if side.length > .05 else Vector((1, 0, 0)); rnd = random.uniform(0, .4); base = len(V)
        for i in range(K+1):
            u = i/K; up = side.cross(d).normalized(); r = w*(.75+.55*math.sin(u*math.pi*.8))*(1-u**2.2)+.002
            for j in range(5):
                a = j/5*2*math.pi; V.append(p+side*math.cos(a)*r+up*math.sin(a)*r*.42); A.append((u*.75, rnd)); T.append(u*u*ln)
            p = p+d*ln/K; d = (d+Vector((0, 0, -gr/K))+side*cu/K).normalized()
        for i in range(K):
            for j in range(5): F.append((base+i*5+j, base+i*5+(j+1) % 5, base+i*5+5+(j+1) % 5, base+i*5+5+j))
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); at = me.color_attributes.new('h', 'FLOAT_COLOR', 'POINT')
    for q, c in zip(at.data, A): q.color = (c[0], c[1], 0, 1)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = obj(name, me, m, loc, parent); o.shape_key_add(name='Basis')
    for k, dv in (('swayX', Vector((1, 0, 0))), ('swayY', Vector((0, 1, 0))), ('lift', Vector((0, .25, 1)))):
        s = o.shape_key_add(name=k); s.value = 0; s.slider_min = -2; s.slider_max = 2
        for i, t in enumerate(T): s.data[i].co = V[i]+dv*t
    return o


def cap(name, m, parent, loc, keep):
    """scalp shell so no skin shows between clumps; keep(face centre) -> bool"""
    bm = shell(20, 1.035); bmesh.ops.delete(bm, geom=[f for f in bm.faces if not keep(f.calc_center_median())], context='FACES')
    return from_bm(name, bm, m, loc, parent)


# ---------- body rig: root > hips > neck / shoulders > elbows, root > legs. Faces -Y, so their right is -X ----------
def body(name, skin, top, legs, shoe, glove=None, scale=1):
    r = empty(name); r.scale = [scale]*3; sk = mat(name+'_sk', skin, .45, sss=.1)
    J = dict(root=r); J['hips'] = empty(name+'_hips', (0, 0, 2.05), r); J['neck'] = empty(name+'_neck', (0, 0, 2.02), J['hips'])
    rbox(name+'_torso', (2, 1, 2), top, (0, 0, 1), J['hips'], .13)
    for s, n in ((-1, 'R'), (1, 'L')):
        a = J['sh'+n] = empty(f'{name}_sh{n}', (s*1.47, 0, 1.72), J['hips']); rbox(f'{name}_ua{n}', (.9, .94, 1.2), top, (0, 0, -.35), a, .13)
        e = J['el'+n] = empty(f'{name}_el{n}', (0, 0, -.85), a); rbox(f'{name}_fa{n}', (.88, .92, .95), top, (0, 0, -.28), e, .12)
        rbox(f'{name}_ha{n}', (.8, .84, .55), glove or sk, (0, 0, -.8), e, .16)
        l = J['lg'+n] = empty(f'{name}_lg{n}', (s*.5, 0, 2.0), r); rbox(f'{name}_l{n}', (.94, .96, 1.6), legs, (0, 0, -.75), l, .1)
        rbox(f'{name}_f{n}', (.98, 1.16, .52), shoe, (0, -.08, -1.74), l, .12)
    return J


def sheet(name, w, h, m, parent, loc, flare=.5, tatter=0, nx=24, nz=26):
    """cape hanging from loc; shape keys a/b rotate through a travelling wave"""
    P, F = [], []
    for k in range(nz+1):
        for i in range(nx+1):
            v = k/nz; cut = tatter*(abs((i*7 % 5)-2)/2)*(.5+.5*noise.noise(Vector((i*.4, 3.3, 0)))) if k == nz else 0
            P.append((i/nx-.5, v, h*(1-cut)))

    def sh(ph): return [Vector((u*w*(1+flare*v), .10+v*v*.55+v*.16*math.sin(u*11+ph+v*4)+v*.12*math.sin(v*7-ph), -v*hh)) for u, v, hh in P]
    for k in range(nz):
        for i in range(nx): q = k*(nx+1)+i; F.append((q, q+1, q+nx+2, q+nx+1))
    me = bpy.data.meshes.new(name); me.from_pydata(sh(0), [], F); o = obj(name, me, m, loc, parent); o.shape_key_add(name='Basis')
    for n, ph in (('a', 2.1), ('b', 4.2)):
        s = o.shape_key_add(name=n); s.value = 0
        for i, c in enumerate(sh(ph)): s.data[i].co = c
    o.modifiers.new('s', 'SOLIDIFY').thickness = .04; return o


def ph_model(n, loc, rotz=0, scale=1):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{D}/ph/{n}/{n}.gltf')
    e = empty(n+'_e', loc); e.rotation_euler = (0, 0, rotz); e.scale = [scale]*3
    for o in set(bpy.data.objects)-old-{e}:
        if not o.parent: o.parent = e
    return e


# ---------- animation helpers ----------
def ease(u): u = max(0, min(1, u)); return u*u*(3-2*u)


def kf(t, *keys):
    if t <= keys[0][0]: return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if t <= b: return x+(y-x)*ease((t-a)/(b-a))
    return keys[-1][1]


def spring(t, t0, amp, f=3.2, d=5): return 0 if t < t0 else amp*math.exp(-d*(t-t0))*math.sin(2*math.pi*f*(t-t0))
