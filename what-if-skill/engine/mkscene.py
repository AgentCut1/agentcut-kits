# Layered renderer for the film look: static set once, moving layers per drawing (animated on twos). Layers are RGBA, optional true mirror pass for wet ground.
import sys, os, math, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, numpy as np, kit as K, mkkit as M
from mkkit import *
from mathutils import Matrix, Vector
import mkpeople as P
def node_uv(N, L, plane):
    g = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], sp.inputs[0]); c = N.new('ShaderNodeCombineXYZ')
    if plane == 'wall':
        a = N.new('ShaderNodeMath'); L.new(sp.outputs[0], a.inputs[0]); L.new(sp.outputs[1], a.inputs[1]); L.new(a.outputs[0], c.inputs[0]); L.new(sp.outputs[2], c.inputs[1])
    else: L.new(sp.outputs[0], c.inputs[0]); L.new(sp.outputs[1], c.inputs[1])
    return c.outputs[0], g
def tex_brick(w, h, mortar, mcol, var, plane='wall', warp=0.0, wash=0.25, off=.5, ox=0):
    def f(N, L, base):
        uv, g = node_uv(N, L, plane)
        if ox: v = N.new('ShaderNodeVectorMath'); v.inputs[1].default_value = (ox, 0, 0); L.new(uv, v.inputs[0]); uv = v.outputs[0]
        if warp:
            n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5; L.new(g.outputs['Position'], n.inputs['Vector']); v = N.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY_ADD'; v.inputs[1].default_value = (warp,) * 3; L.new(n.outputs['Color'], v.inputs[0]); L.new(uv, v.inputs[2]); uv = v.outputs[0]
        def sc(k): q = N.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.blend_type = 'MULTIPLY'; q.inputs[0].default_value = 1; L.new(base, q.inputs[6]); q.inputs[7].default_value = (k, k, k * 1.02, 1); return q.outputs[2]
        b = N.new('ShaderNodeTexBrick'); b.offset = off; L.new(uv, b.inputs['Vector']); b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = w; b.inputs['Row Height'].default_value = h; b.inputs['Mortar Size'].default_value = mortar; b.inputs['Mortar Smooth'].default_value = .3; b.inputs['Mortar'].default_value = (*hexc(mcol), 1); L.new(sc(1 - var), b.inputs['Color1']); L.new(sc(1 + var), b.inputs['Color2'])
        return wash_(N, L, b.outputs[0], g, wash)
    return f
def wash_(N, L, sock, g, amt, scl=.9):
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scl; n.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .35; r.inputs['From Max'].default_value = .65; r.inputs['To Min'].default_value = 1 - amt; r.inputs['To Max'].default_value = 1 + amt * .6; L.new(n.outputs[0], r.inputs[0]); o = N.new('ShaderNodeVectorMath'); o.operation = 'SCALE'; L.new(sock, o.inputs[0]); L.new(r.outputs[0], o.inputs['Scale']); return o.outputs[0]
def tex_wash(amt=.16, scl=.9): return lambda N, L, base: wash_(N, L, base, N.new('ShaderNodeNewGeometry'), amt, scl)
def alpha(name, col, a):
    if name in K._M: return K._M[name]
    mt = bpy.data.materials.new(name); mt.use_nodes = True; N = mt.node_tree.nodes; L = mt.node_tree.links; N.clear(); ou = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*hexc(col), 1); tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = a
    L.new(tr.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], ou.inputs[0]); mt.surface_render_method = 'BLENDED'; mt['alpha'] = 1; K._M[name] = mt; return mt
def text(body, size, col, M_, font='arialbd', coll=None, name='tx'):
    c = bpy.data.curves.new(name, 'FONT'); c.body = body; c.size = size; c.align_x = c.align_y = 'CENTER'; c.font = K.font(font); o = bpy.data.objects.new(name, c); (coll or bpy.context.scene.collection).objects.link(o); c.materials.append(toon('t' + col, col=col, flat=True, haze=False)); o.matrix_world = M_ @ Matrix.Rotation(math.pi/2, 4, 'X'); o.lineart.usage = 'EXCLUDE'; return o
class Shot:
    """layers: bg (once) + moving layers; .cam(F, cz, hx, hy)"""
    def __init__(s, name, F, CZ, HX, HY, pct=100, spp=16):
        bpy.ops.wm.read_factory_settings(use_empty=True); K._M.clear(); s.sc = eevee((1920, 1080), spp); s.sc.render.resolution_percentage = pct; s.n, s.F, s.CZ, s.HX, s.HY = name, F, CZ, HX, HY; s.camo = K.camera(F, CZ, HX, HY); s.sy = s.camo.data.shift_y; s.L = {}; s.out = f'{HERE}/frames/{name}'; os.makedirs(s.out, exist_ok=True); s.pre = {}
    X = lambda s, px, Y: (px - s.HX) * Y / s.F
    Z = lambda s, py, Y: s.CZ - (py - s.HY) * Y / s.F
    def mats(s): s.FL = dict(ink=toon('inkm', col=INK, flat=True), white=toon('whm', col='#F2EEEA', flat=True), grn=toon('grn', col='#7DE39A', flat=True, haze=False), red=toon('red', col='#FF5A5A', flat=True, haze=False), shade=alpha('shade', '#231E2C', .42)); return s.FL
    def layer(s, n, radius, col=INK):
        """collect every loose object into layer n and give it its own ink"""
        c = bpy.data.collections.new(n); s.sc.collection.children.link(c); s.grab(c); o, md = ink(radius, col, name='ink_' + n); md.source_type = 'COLLECTION'; md.source_collection = c; g = bpy.data.collections.new('g_' + n); s.sc.collection.children.link(g); s.sc.collection.objects.unlink(o); g.objects.link(o); s.L[n] = (c, g); return c
    def grab(s, c):
        for o in list(s.sc.collection.objects):
            if o.type in ('MESH', 'FONT'): s.sc.collection.objects.unlink(o); c.objects.link(o)
    def clear(s, n):
        for o in list(s.L[n][0].objects): d = o.data; bpy.data.objects.remove(o); (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.curves).remove(d)
    def only(s, names):
        lc = s.sc.view_layers[0].layer_collection.children
        for n, (c, g) in s.L.items(): lc[c.name].exclude = lc[g.name].exclude = n not in names
        for n, f in s.pre.items():
            if n in names: f()
    def render(s, names, fn, transp, mirror=False):
        s.only(names); s.sc.render.film_transparent = transp; s.sc.render.image_settings.color_mode = 'RGBA' if transp else 'RGB'; s.sc.render.image_settings.compression = 5
        if mirror: s.camo.location.z = -s.CZ; s.camo.data.shift_y = -s.sy
        s.sc.render.filepath = f'{s.out}/{fn}.png'; bpy.ops.render.render(write_still=True)
        if mirror: s.camo.location.z = s.CZ; s.camo.data.shift_y = s.sy
def aim(su, az, el, e, col=None):
    A_, E = math.radians(az), math.radians(el); d = Vector((math.sin(A_) * math.cos(E), -math.cos(A_) * math.cos(E), math.sin(E)))
    def f(): su.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); su.data.energy = e
    return f
ss = lambda t, a, b: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - a) / (b - a))))
def walk(t, T=.96, A=.31):
    """foot-locked walk cycle in local space (front = -y): ankles, hands, pelvis bob"""
    r = {}
    for i, o in ((-1, 0), (1, .5)):
        p = (t / T + o) % 1
        if p < .5: y, z = -A + 4 * A * p, 0
        else: u = (p - .5) * 2; e = u * u * (3 - 2 * u); y, z = A - 2 * A * e, .13 * math.sin(math.pi * u) * (1 - .35 * u)
        r[i] = (i * .07, y, .085 + z); r[-i, 'h'] = (-i * .2, -.04 + y * .62, .87 + .08 * abs(y) / A * .5)
    return dict(fL=r[-1], fR=r[1], hL=r[-1, 'h'], hR=r[1, 'h'], pel=(0, 0, -.022 + .022 * math.cos(4 * math.pi * t / T + math.pi)), lean=.05)
def run(S, a, fns):
    """jobs like may:0-40 ; bg handled by the shot"""
    for j in a:
        if ':' not in j: continue
        n, rg = j.split(':'); f = list(map(int, rg.split('-'))); fn, mir = fns[n]
        for f_ in range(f[0], f[-1] + 1):
            t0 = time.time(); S.only([n]); S.clear(n); fn(f_ / 12); S.grab(S.L[n][0]); t1 = time.time(); S.render([n], f'{n}_{f_:03d}', True)
            if mir: S.render([n], f'{n}m_{f_:03d}', True, True)
            print('F', n, f_, round(t1 - t0, 1), round(time.time() - t1, 1), flush=True)
