# Backgrounds: same sets, but ray-traced light and painted materials. Characters: folds, fabric, hair strands, seams.
import bpy, math, numpy as np, os; from mathutils import Vector
import kit as K, mkkit, mkpeople as P
from kit import hexc
TX = os.path.dirname(os.path.abspath(__file__)) + '/tex/'
def nd(N, t, **k): n = N.new('ShaderNode' + t); [setattr(n, a, b) for a, b in k.items()]; return n
def math_(N, L, op, a, b=None, c=None, clamp=False):
    n = nd(N, 'Math', operation=op, use_clamp=clamp)
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]
def mix_(N, L, f, a, b, mode='MIX'):
    n = nd(N, 'Mix', data_type='RGBA', blend_type=mode)
    for i, v in ((0, f), (6, a), (7, b)):
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        elif isinstance(v, tuple): n.inputs[i].default_value = (*v[:3], 1)
        else: L.new(v, n.inputs[i])
    return n.outputs[2]
def noise_(N, L, vec, scale, detail=4, rough=.5): n = nd(N, 'TexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; L.new(vec, n.inputs['Vector']); return n.outputs[0]
def ramp_(N, L, v, a, b, lo=0, hi=1): n = nd(N, 'MapRange'); [setattr(n.inputs[q], 'default_value', x) for q, x in (('From Min', a), ('From Max', b), ('To Min', lo), ('To Max', hi))]; L.new(v, n.inputs[0]); return n.outputs[0]
def img_(N, L, uv, f, sx, sy, ox=0, oy=0, interp='Cubic'):
    v = nd(N, 'VectorMath', operation='MULTIPLY_ADD'); v.inputs[1].default_value = (1 / sx, 1 / sy, 0); v.inputs[2].default_value = (ox, oy, 0); L.new(uv, v.inputs[0]); t = nd(N, 'TexImage', interpolation=interp, extension='MIRROR' if f == 'floor.png' else 'REPEAT'); t.image = bpy.data.images.load(TX + f, check_existing=True); t.image.colorspace_settings.name = 'Non-Color'; L.new(v.outputs[0], t.inputs[0]); s = nd(N, 'SeparateColor'); L.new(t.outputs[0], s.inputs[0]); return s.outputs
def uvw(N, L, floor=0):
    g = nd(N, 'NewGeometry'); s = nd(N, 'SeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); c = nd(N, 'CombineXYZ')
    if floor: L.new(s.outputs[0], c.inputs[0]); L.new(s.outputs[1], c.inputs[1])
    else: L.new(math_(N, L, 'ADD', s.outputs[0], s.outputs[1]), c.inputs[0]); L.new(s.outputs[2], c.inputs[1])
    return c.outputs[0], g, s
def base_of(m):   # the colour socket that fed the cel shader
    for n in m.node_tree.nodes:
        if n.type == 'MIX' and n.blend_type == 'MULTIPLY' and n.inputs[7].is_linked is False and n.inputs[6].is_linked and any(l.to_node.type == 'MIX' for l in n.outputs[2].links): b = n.inputs[6].links[0].from_socket
    try: return b
    except UnboundLocalError: return None
def pbr(m, nm):
    """cel material -> lit, dirty, textured one (a copy; the characters keep theirs)"""
    m = m.copy(); nt = m.node_tree; N, L = nt.nodes, nt.links; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); b = base_of(m)
    if b is None:   # flat things: lamps glow, signs stay
        e = next((n for n in N if n.type == 'EMISSION'), None)
        if e and nm.startswith('g'): e.inputs[1].default_value = 5.0 if ('FFFB' in nm or 'lamp' in nm) else 1.6
        return m
    fl = nm in ('carpet', 'asph') or any(q in nm for q in ('cobble', 'wood', 'tiles', 'ground')); wall = nm.startswith(('wp', 'cnc', 'bbr', 'hbr', 'plaster', 'brick', 'plv')); uv, g, sx = uvw(N, L, fl); pos = g.outputs['Position']; rough = .85; spec = .25; bump = None; bs = .25; d = .02
    n1, n2, n3 = noise_(N, L, pos, 1.3, 6, .6), noise_(N, L, pos, 9, 6, .65), noise_(N, L, pos, 60, 3, .6)
    if nm.startswith('wp') or nm.startswith('plv'):
        o = img_(N, L, uv, 'orn.png', .62, .62)[0]; b = mix_(N, L, math_(N, L, 'MULTIPLY', o, ramp_(N, L, n1, .3, .7, .30, .62)), b, mix_(N, L, 1, b, (.60, .50, .30) if nm.startswith('wp') else (.55, .45, .60), 'MULTIPLY')); bump = math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', o, .35), math_(N, L, 'MULTIPLY', n3, .5)); d = .006; rough = .62
    if wall:
        r, gg, bb = img_(N, L, uv, 'wall.png', 12, 3.3, .31)[:3]; b = mix_(N, L, math_(N, L, 'SUBTRACT', 1, r), b, mix_(N, L, 1, b, (.36, .22, .10), 'MULTIPLY')); b = mix_(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1, gg), .55), b, (.10, .06, .035)); b = mix_(N, L, 1, b, mix_(N, L, ramp_(N, L, n2, .35, .7), (.80, .78, .76), (1.10, 1.10, 1.08)), 'MULTIPLY')
        if nm.startswith('wp'): b = mix_(N, L, bb, b, mix_(N, L, n2, (.42, .36, .27), (.66, .60, .48))); bump = math_(N, L, 'SUBTRACT', bump, math_(N, L, 'MULTIPLY', bb, 1.6))
        if nm.startswith(('cnc', 'hbr2', 'hbr3')):   # pores, stains, form marks
            v = nd(N, 'TexVoronoi'); v.inputs['Scale'].default_value = 14; L.new(pos, v.inputs['Vector']); pit = ramp_(N, L, v.outputs['Distance'], .05, .13); b = mix_(N, L, math_(N, L, 'SUBTRACT', 1, pit), b, mix_(N, L, 1, b, (.45, .45, .5), 'MULTIPLY')); b = mix_(N, L, 1, b, mix_(N, L, ramp_(N, L, n1, .35, .65), (.68, .68, .74), (1.12, 1.10, 1.05)), 'MULTIPLY'); bump = math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', n2, 1.2), pit); d = .02
        if nm in ('cnc1', 'hbr3'): rough = .38; spec = .6; b = mix_(N, L, ramp_(N, L, n1, .56, .72, 0, .55), b, (.30, .13, .05))   # steel, rust
        if nm.startswith(('bbr', 'hbr1', 'brick')): bw = nd(N, 'RGBToBW'); L.new(b, bw.inputs[0]); bump = math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', bw.outputs[0], 3), n2); d = .03
    elif fl:
        r, gg, bb = img_(N, L, uv, 'floor.png', 7, 7, .37, .21)[:3]; b = mix_(N, L, 1, b, mix_(N, L, gg, (.48, .44, .40), (1.30, 1.26, 1.18)), 'MULTIPLY') if nm == 'carpet' else b; b = mix_(N, L, math_(N, L, 'SUBTRACT', 1, r), b, mix_(N, L, 1, b, (.28, .20, .13), 'MULTIPLY')); b = mix_(N, L, math_(N, L, 'MULTIPLY', bb, .55), b, mix_(N, L, 1, b, (.42, .38, .36), 'MULTIPLY')); rough = ramp_(N, L, bb, 0, 1, .92, .22 if nm != 'carpet' else .42); bump = math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', gg, 1.0), math_(N, L, 'MULTIPLY', n2, .8)); d = .012 if nm == 'carpet' else .02
    else: b = mix_(N, L, 1, b, mix_(N, L, ramp_(N, L, n2, .3, .72), (.70, .68, .68), (1.14, 1.12, 1.08)), 'MULTIPLY'); bump = math_(N, L, 'ADD', n2, math_(N, L, 'MULTIPLY', n3, .4)); d = .008; rough = .6
    ao = nd(N, 'AmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = .55; dirt = math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1, ramp_(N, L, ao.outputs['AO'], .25, .95)), ramp_(N, L, n2, .25, .7, .35, 1)); b = mix_(N, L, math_(N, L, 'MULTIPLY', dirt, .75), b, mix_(N, L, 1, b, (.30, .20, .16), 'MULTIPLY'))
    p = nd(N, 'BsdfPrincipled'); L.new(b, p.inputs['Base Color']); p.inputs['Specular IOR Level'].default_value = spec
    if isinstance(rough, float): p.inputs['Roughness'].default_value = rough
    else: L.new(rough, p.inputs['Roughness'])
    if bump: q = nd(N, 'Bump'); q.inputs['Strength'].default_value = .8; q.inputs['Distance'].default_value = d; L.new(bump, q.inputs['Height']); L.new(q.outputs[0], p.inputs['Normal'])
    L.new(p.outputs[0], out.inputs[0]); return m
AMB = dict(yel=(.16, '#FFE7B0'), yeld=(.13, '#8E9AC8'), shop=(.10, '#C9A0C0'), night=(.10, '#7E8AC8'), rain=(.26, '#93A2D0'), warmn=(.12, '#A090B0'), home=(.5, '#FFE9D0'), dusk=(.42, '#C8B0D0'), day=(.75, '#CFE2FF'), cold=(.55, '#DCE6F0'))
SUN = dict(day=4.2, home=2.4, dusk=2.6, cold=2.4, rain=.35, night=.35, warmn=.5)
def lamp(kind, loc, e, col, size=1.0, sy=None, rot=(0, 0, 0)):
    l = bpy.data.lights.new('rl', kind); l.energy = e; l.color = hexc(col)[:3]; o = bpy.data.objects.new('rl', l); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = [math.radians(q) for q in rot]
    if kind == 'AREA': l.shape = 'RECTANGLE'; l.size = size; l.size_y = sy or size
    if kind == 'SPOT': l.spot_size = math.radians(size); l.spot_blend = .7; l.shadow_soft_size = .12
    return o
def cyc(sc, on, n=72):
    if on:
        p = bpy.context.preferences; p.addons.get('cycles') or bpy.ops.preferences.addon_enable(module='cycles'); q = p.addons['cycles'].preferences; q.compute_device_type = 'HIP'; q.get_devices(); [setattr(d, 'use', d.type == 'HIP') for d in q.devices]; sc.render.engine = 'CYCLES'; sc.cycles.device = 'GPU'; sc.cycles.samples = n; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 6; sc.cycles.sample_clamp_indirect = 4; sc.view_settings.view_transform = 'Standard'
    else: sc.render.engine = 'BLENDER_EEVEE'
def relight(S, mood, cam_, lamps=()):
    """bg only: swap every material for its painted twin and put real lamps where the set has them"""
    done = {}; seen = []
    for o in S.L['bg'][0].objects:
        if o.type != 'MESH': continue
        for i, m in enumerate(o.data.materials):
            if m is None: continue
            if m.name not in done: done[m.name] = pbr(m, m.name)
            o.data.materials[i] = done[m.name]
    amb, ac = AMB.get(mood, (.4, '#FFFFFF')); w = S.sc.world.node_tree; bgs = [n for n in w.nodes if n.type == 'BACKGROUND']; am = next(n for n in bgs if not n.inputs[0].is_linked); am.inputs[0].default_value = (*hexc(ac)[:3], 1); am.inputs[1].default_value = amb
    for o in list(bpy.data.objects):
        if o.type == 'LIGHT' and o.data.type == 'SUN': o['_e'] = o.data.energy; o.data.energy = SUN.get(mood, 0); o.data.angle = math.radians(6)
    for a in lamps: seen.append(lamp(*a))
    if mood in ('yel', 'yeld', 'shop'): seen.append(lamp('AREA', (cam_['x'] - 2.2, cam_['y'] - cam_['d'] * .8, 2.5), dict(yel=46, yeld=20, shop=60)[mood], dict(yel='#FFF0C8', yeld='#A8B4E0', shop='#FFD8A8')[mood], 2.5, rot=(62, 0, -22)))
    return seen
def unlight(S, seen):
    for o in seen: bpy.data.objects.remove(o)
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and '_e' in o: o.data.energy = o['_e']; o.data.angle = math.radians(2)
# ------------------------------------------------ characters
_fuse = P.fuse
def fuse(b, name, mat, col, vox=.012, it=5, coll=None):   # remembers where every point sat on the body, and what it is made of
    o = _fuse(b, name, mat, col, vox, it, coll); me = o.data; n = len(me.vertices); co = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); a = me.attributes.new('lc', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', co)
    kd = 1.0 if name.endswith(('top', 'leg', 'hood', 'col')) else 2.0 if name.endswith(('hair', 'brd', 'mst')) else 3.0 if name in ('tgr', 'bear') or 'dog' in name or name.startswith('dg') else 4.0 if name.endswith('shoe') or name in ('sho', 'bt') else 0.0
    a = me.attributes.new('kd', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(n, kd, np.float32)); return o
P.fuse = fuse
def cel(name='ppl', shadow=(.62, .60, .78), rim='#FFF1D2', rim_amt=.5):
    """characters: 3 tones with a painted edge, cloth folds, hair strands, soft dark in the creases, rim light"""
    if name in K._M: return K._M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); out = nd(N, 'OutputMaterial'); vc = nd(N, 'VertexColor', layer_name='Col'); base = vc.outputs[0]
    lc = nd(N, 'Attribute', attribute_name='lc').outputs['Vector']; kd = nd(N, 'Attribute', attribute_name='kd').outputs['Fac']; is_ = lambda v: math_(N, L, 'COMPARE', kd, v, .3); cl, ha, fu, sho = is_(1), is_(2), is_(3), is_(4)
    st = lambda s, k: (lambda v: (setattr(v.inputs[1], 'default_value', s), L.new(lc, v.inputs[0]), v.outputs[0])[-1])(nd(N, 'VectorMath', operation='MULTIPLY'))
    wv = noise_(N, L, st((3.4, 3.4, 1.5), 0), 1.5, 1, .3); fold = wv; strand = noise_(N, L, st((46, 46, 7), 0), 1.0, 3, .55); fur = noise_(N, L, st((38, 38, 16), 0), 1.0, 4, .6); weave = noise_(N, L, lc, 210, 1)
    hgt = math_(N, L, 'ADD', math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', fold, cl), 1.0), math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', strand, ha), .9)), math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', fur, fu), .22)); bp = nd(N, 'Bump'); bp.inputs['Strength'].default_value = .6; bp.inputs['Distance'].default_value = .05; L.new(hgt, bp.inputs['Height'])
    df = nd(N, 'BsdfDiffuse'); df.inputs[0].default_value = (1, 1, 1, 1); L.new(bp.outputs[0], df.inputs['Normal']); s2 = nd(N, 'ShaderToRGB'); L.new(df.outputs[0], s2.inputs[0]); bw = nd(N, 'RGBToBW'); L.new(s2.outputs[0], bw.inputs[0]); br = noise_(N, L, lc, 26, 3); v = math_(N, L, 'ADD', bw.outputs[0], math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', br, .5), .22))
    t1, t2 = ramp_(N, L, v, .62, .72), ramp_(N, L, v, 1.02, 1.16); deep = ramp_(N, L, v, .36, .46)
    vcol = mix_(N, L, 1, base, mix_(N, L, ramp_(N, L, noise_(N, L, lc, 7, 4), .3, .7), (.90, .89, .92), (1.07, 1.06, 1.04)), 'MULTIPLY'); vcol = mix_(N, L, math_(N, L, 'MULTIPLY', cl, .5), vcol, mix_(N, L, 1, vcol, mix_(N, L, weave, (.86, .86, .88), (1.11, 1.11, 1.10)), 'MULTIPLY')); vcol = mix_(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'ADD', ha, fu, clamp=True), ramp_(N, L, math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', strand, ha), math_(N, L, 'MULTIPLY', fur, fu)), .54, .60, 0, .55)), vcol, mix_(N, L, 1, vcol, (1.75, 1.62, 1.5), 'MULTIPLY'))
    sh = mix_(N, L, 1, vcol, tuple(shadow), 'MULTIPLY'); sd = mix_(N, L, 1, vcol, tuple(q * q * .92 for q in shadow), 'MULTIPLY'); hi = mix_(N, L, .16, vcol, (1, .95, .84)); c = mix_(N, L, deep, sd, sh); c = mix_(N, L, t1, c, vcol); c = mix_(N, L, math_(N, L, 'MULTIPLY', t2, .85), c, hi)
    ao = nd(N, 'AmbientOcclusion', samples=6); ao.inputs['Distance'].default_value = .16; c = mix_(N, L, ramp_(N, L, ao.outputs['AO'], .30, .85, .55, 0), c, mix_(N, L, 1, c, (.42, .34, .46), 'MULTIPLY'))
    lw = nd(N, 'LayerWeight'); lw.inputs[0].default_value = .22; rm = math_(N, L, 'MULTIPLY', math_(N, L, 'GREATER_THAN', lw.outputs['Facing'], .62), math_(N, L, 'MULTIPLY', t1, rim_amt)); c = mix_(N, L, rm, c, tuple(hexc(rim)[:3])); em = nd(N, 'Emission'); L.new(c, em.inputs[0]); L.new(em.outputs[0], out.inputs[0]); K._M[name] = m; return m
