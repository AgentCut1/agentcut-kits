# look, exec'd after rich.py. Stick-figure people + real 3D models, all flat cel: 2 tones, sharp purple shadow, ink, rim.
from look import nd, math_, mix_, noise_, ramp_; from mkscene import alpha; from mkkit import HAZE
import importlib.util as _iu
_sp = _iu.spec_from_file_location('room3', HERE + '/real/room.py'); room3 = _iu.module_from_spec(_sp); _sp.loader.exec_module(room3)
REAL = HERE + '/real/'; P.drape = lambda q: None; C.EV = {'rb'}
LIGHT.update(rb=('#E8D48C', '#E8D48C', .42, '#D8CCE0', -38, 40, 5.0, (.50, .43, .66), None, '#FFF6D8'), rbd=('#2A2648', '#2A2648', .30, '#8C88C8', -46, 38, 3.8, (.36, .32, .58), None, '#7FE0E0')); LT.update(rb='rb')
# ---- hero: plain white ball, one small tuft, simple eyes (mkface reads pal['mk'])
def h_tuft(q, W, rb):
    for a, l_, x in ((-.5, .30, -.02), (.05, .40, .0), (.6, .28, .025)): d = np.array([math.sin(a), 0, math.cos(a)]); p0 = np.array([x, .0, rb * .96]); tube(q, [W(*(p0 + d * l_ * rb * u + np.array([.05 * u * u, 0, 0]))) for u in (0, .4, .75, 1)], [.022, .020, .013, .003], np.ones(3), 8)
_you0 = you
def you(yr=0, **k): c = _you0(yr, **k); c['pal'] = dict(c['pal'], skin='#F6F4F8', hairfn=h_tuft, wild=0, mk=1); c['sp']['g'] = .74; c['hd'] = (1, 1, 1); return c
Y_ = {i: you(i) for i in range(11)}
for i_, L_ in {1: 0, 2: 0, 3: 0, 4: 0, 5: .20, 6: .25, 7: .32, 8: .42, 9: .48, 10: .55}.items(): Y_[i_].pop('post', None) if not L_ else Y_[i_].update(post=beard(L_))
def YOU(yr, x=0, y=0, yaw=0, pose='stand', mood='dead', **k): return W(Y_[yr], x, y, yaw, pose, mood, **k)
# ---- flat cel for textured real models: the photo texture is sorted into a few paint colours
def paintmap(img, cols):
    def f(N, L, base_):
        t = nd(N, 'TexImage', image=bpy.data.images.load(img, check_existing=True)) if img else None; hs = nd(N, 'SeparateColor', mode='HSV'); L.new(t.outputs[0] if t else base_, hs.inputs[0]); s, v = hs.outputs[1], hs.outputs[2]; g = lambda a, b: math_(N, L, 'GREATER_THAN', a, b)
        dark, mid, base, pale = cols; c = mix_(N, L, g(s, .55), tuple(hexc(pale)), tuple(hexc(base))); c = mix_(N, L, math_(N, L, 'MULTIPLY', g(s, .55), g(.42, v)), c, tuple(hexc(mid))); return mix_(N, L, g(.085, v), c, tuple(hexc(dark)))
    return f
_RIG = {}; _TAIL = {}
_ya = math.radians(43); _JF = np.array([math.sin(_ya), -math.cos(_ya), 0]); _JS = np.array([math.cos(_ya), math.sin(_ya), 0]); _JC = np.array([.1766, -.898, 1.0128]) + .022 * _JS   # the tiger's head frame, same as real/jawrig.py
def rig_(name, path):   # append once per Blender file; factory reset clears it, so check it is still alive
    try: a, o = _RIG[name]; a.name, o.name; return a, o
    except (KeyError, ReferenceError): pass
    with bpy.data.libraries.load(path) as (s, d): d.actions = list(s.actions); d.objects = [n for n in s.objects if n not in ('c',)]
    L_ = [x for x in d.objects if x]; a = next(x for x in L_ if x.type == 'ARMATURE'); o = next(x for x in L_ if x.type == 'MESH'); h = bpy.data.collections.new('hid_' + name); C.sc_ = bpy.context.scene; h.objects.link(a); h.objects.link(o); o.hide_render = True; o.lineart.usage = 'EXCLUDE'; C.sc_.collection.children.link(h); _RIG[name] = (a, o); return a, o
def turn(a, n, ax, d): pb = a.pose.bones[n]; bpy.context.view_layer.update(); m = pb.matrix.copy(); l = m.translation.copy(); m = Matrix.Rotation(math.radians(d), 4, ax) @ m; m.translation = l; pb.matrix = m
def bake_(o, M, mat, nm, ground=False, maw=False, sink=0):   # posed copy as a loose mesh: ink and layers treat it like every drawn thing
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(M); C.lift = 0
    if ground:   # stand on the paws, the tail does not count; what is still under the floor lies on it
        tg = {g_.index for g_ in o.vertex_groups if g_.name.startswith('tail')}; n_ = len(me.vertices); q_ = np.empty(n_ * 3, np.float32); me.vertices.foreach_get('co', q_); q_ = q_.reshape(-1, 3); key = (o.name, n_)
        if key not in _TAIL: _TAIL[key] = np.array([sum(e.weight for e in v.groups if e.group in tg) < .3 for v in me.vertices])
        z0_ = (M @ Vector((0, 0, 0))).z; C.lift = z0_ - float(q_[_TAIL[key], 2].min()); q_[:, 2] += C.lift; lo_ = z0_ + .012; q_[:, 2] -= sink; k_ = (q_[:, 2] < lo_ + .10) & (~_TAIL[key] | (sink > 0)); C.lift -= sink; q_[k_, 2] = lo_ + .10 * np.exp((q_[k_, 2] - lo_ - .10) / .10); me.vertices.foreach_set('co', q_.ravel()); me.update()
    if maw:   # the skin web between the lips goes, the real mouth is built behind it
        import bmesh; bm = bmesh.new(); bm.from_mesh(me); la = bm.verts.layers.float['jawm']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if (lambda q: max(q) - min(q) > .30 or .22 < sum(q) / len(q) < .78)([v[la] for v in f.verts])], context='FACES'); bm.to_mesh(me); bm.free()
    me.materials.clear(); me.materials.append(mat); me.polygons.foreach_set('material_index', [0] * len(me.polygons)); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); q = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(q); q.lineart.usage = 'OCCLUSION_ONLY'   # line art scribbles on a face this detailed: outline = black shell instead
    k = me.copy(); w = .0021 * C.H * getattr(C, 'aink', 2.2); n = len(k.vertices); c = np.empty(n * 3, np.float32); k.vertices.foreach_get('co', c); nn = np.empty(n * 3, np.float32); k.vertex_normals.foreach_get('vector', nn); k.vertices.foreach_set('co', c + nn * w); k.flip_normals(); k.materials.clear(); m = toon('hull', col='#17111C', flat=True, haze=False); m.use_backface_culling = True; k.materials.append(m); h = bpy.data.objects.new('hull', k); bpy.context.scene.collection.objects.link(h); h.lineart.usage = 'EXCLUDE'; h.visible_shadow = False; return q
def shell_(o, w=.0026):   # thin black outline without line art
    o.lineart.usage = 'EXCLUDE'; k = o.data.copy(); n = len(k.vertices); c = np.empty(n * 3, np.float32); k.vertices.foreach_get('co', c); nn = np.empty(n * 3, np.float32); k.vertex_normals.foreach_get('vector', nn); k.vertices.foreach_set('co', c + nn * max(w, .0011 * C.H)); k.flip_normals(); k.materials.clear(); m = toon('hull', col='#17111C', flat=True, haze=False); m.use_backface_culling = True; k.materials.append(m); h = bpy.data.objects.new('hull', k); h.matrix_world = o.matrix_world; bpy.context.scene.collection.objects.link(h); h.lineart.usage = 'EXCLUDE'; h.visible_shadow = False; return o
def shadow_(ob, z=.006, a=None):   # the long hard shadow: the shape pressed flat on the floor along the light
    _, _, _, _, az, el = LIGHT[C.lm][:6]; A_r, E_r = math.radians(az), math.radians(el); d = -Vector((math.sin(A_r) * math.cos(E_r), -math.cos(A_r) * math.cos(E_r), math.sin(E_r))); me = ob.data.copy(); n = len(me.vertices); c = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', c); c = c.reshape(-1, 3); k = (c[:, 2] - z) / -d.z; c[:, 0] += d.x * k; c[:, 1] += d.y * k; c[:, 2] = z; me.vertices.foreach_set('co', c.ravel()); me.materials.clear(); m = alpha('lsh', '#33204A', .55); m.surface_render_method = 'DITHERED'; me.materials.append(m); me.polygons.foreach_set('material_index', [0] * len(me.polygons)); s = bpy.data.objects.new('lsh', me); bpy.context.scene.collection.objects.link(s); s.lineart.usage = 'EXCLUDE'; s.visible_shadow = False; return s
def castall(z=.006):   # one shadow for everything drawn so far in this drawing
    for o in [o for o in bpy.context.scene.collection.objects if o.type == 'MESH' and o.lineart.usage != 'EXCLUDE' and len(o.data.polygons) > 40]: shadow_(o, z)
LP = (40, -100, 10, -60, 100, -70); TL = (30, 40, 10, 0, 0); TL2 = (20, 20, 15, 10, 0)
def tiger(M_, t=0, mood='flat', s=1.0, sit=0, low=0, walk_=0, jaw=0, head=(0, 0), tail=1, lie=0):
    """the real tiger. looks along -y. head = (turn, nod) degrees"""
    a, o = rig_('tiger', REAL + 'cast/tiger_j.blend')
    for pb in a.pose.bones: pb.matrix_basis.identity()
    for n in ('neck1', 'neck2', 'head'): turn(a, n, 'Z', -14 + head[0] / 3)
    for n in ('neck2', 'head'): turn(a, n, 'X', head[1] / 2)
    br = math.sin(t * 2.4)
    if walk_:
        w = t * 5.2
        for s_, ph in (('A', 0), ('B', math.pi)):
            u, l_ = math.sin(w + ph), max(0, math.cos(w + ph)); turn(a, 'uf' + s_, 'X', -26 * u); turn(a, 'lf' + s_, 'X', 34 * l_); turn(a, 'pf' + s_, 'X', 22 * l_)
            u, l_ = math.sin(w + ph + 1.9), max(0, math.cos(w + ph + 1.9)); turn(a, 'th' + s_, 'X', -22 * u); turn(a, 'sk' + s_, 'X', 24 * l_); turn(a, 'mt' + s_, 'X', -22 * l_)
        turn(a, 'neck1', 'X', 4 * math.sin(2 * w))
    if low: a.pose.bones['hips'].location.y = 0; [(turn(a, 'uf' + q, 'X', 48 * low), turn(a, 'lf' + q, 'X', -88 * low), turn(a, 'pf' + q, 'X', 38 * low), turn(a, 'th' + q, 'X', -36 * low), turn(a, 'sk' + q, 'X', 66 * low), turn(a, 'mt' + q, 'X', -30 * low)) for q in 'AB']; turn(a, 'neck1', 'X', 20 * low)
    if lie:   # on the belly, front legs out like a sphinx
        for q in 'AB': turn(a, 'uf' + q, 'X', LP[0]); turn(a, 'lf' + q, 'X', LP[1]); turn(a, 'pf' + q, 'X', LP[2]); turn(a, 'th' + q, 'X', LP[3]); turn(a, 'sk' + q, 'X', LP[4]); turn(a, 'mt' + q, 'X', LP[5])
    if sit:   # rump down, front legs straight
        turn(a, 'hips', 'X', -38 * sit); [turn(a, n, 'X', q) for n, q in (('neck1', 14), ('neck2', 12), ('head', 10))]
        for q in 'AB': turn(a, 'uf' + q, 'X', 44 * sit); turn(a, 'lf' + q, 'X', -6 * sit); turn(a, 'th' + q, 'X', -62 * sit + 38); turn(a, 'sk' + q, 'X', 92 * sit); turn(a, 'mt' + q, 'X', -78 * sit); turn(a, 'pr' + q, 'X', 20 * sit)
    if sit or low or lie: q_ = TL if sit else TL2; [turn(a, f'tail{i}', 'X', q_[i]) for i in range(5)]
    for i in range(5): turn(a, f'tail{i}', 'Z', tail * (7 + 3 * i) * math.sin(t * 2.6 - i * .7)); i > 1 and turn(a, f'tail{i}', 'X', tail * 6 * math.sin(t * 1.9 - i * .8))
    turn(a, 'sp2', 'X', .5 * br); m = toon('tigc', shadow=LIGHT[C.lm][7], rim=LIGHT[C.lm][9], rim_amt=.55, haze=False, tex=paintmap(REAL + 'cast/tiger_col.png', ('#1E1620', '#A8481A', '#E8822A', '#FBF0DC'))); D = lambda n: M_ @ SC(s) @ a.pose.bones[n].matrix @ a.data.bones[n].matrix_local.inverted(); hx = (a.pose.bones['head'].matrix @ a.data.bones['head'].matrix_local.inverted()).to_3x3()
    if jaw > .03: turn(a, 'jaw', hx @ Vector(_JS), 54 * jaw)
    o_ = bake_(o, M_ @ SC(s), m, 'tgr', bool(low or sit or lie), jaw > .03, .13 * s * lie)
    if jaw > .03:
        up = Matrix.Translation((0, 0, C.lift)); at = lambda f, s_, z: tuple(_JC + _JF * f + _JS * s_ + np.array([0, 0, z])); W_ = (.99, .97, .90)
        b = B(); [tube(b, [at(.128, i * .038, -.122), at(.142, i * .040, -.162), at(.138, i * .036, -.212)], [.0165, .0135, .001], W_, 8) for i in (-1, 1)]; [tube(b, [at(.142, k * .0105, -.134), at(.144, k * .0105, -.151)], [.0055, .004], W_, 6) for k in range(-2, 3)]; [tube(b, [at(.03 + .03 * k, i * (.052 - .004 * k), -.130), at(.03 + .03 * k, i * (.052 - .004 * k), -.152)], [.011, .004], W_, 6) for k in range(3) for i in (-1, 1)]; shell_(b.obj('fang', toon('fang', shadow=LIGHT[C.lm][7], rim_amt=0, haze=False), M=up @ D('head')))
        b = B(); [tube(b, [at(.120, i * .030, -.160), at(.128, i * .031, -.128), at(.122, i * .029, -.098)], [.0135, .011, .001], W_, 8) for i in (-1, 1)]; [tube(b, [at(.03 + .03 * k, i * (.048 - .004 * k), -.156), at(.03 + .03 * k, i * (.048 - .004 * k), -.140)], [.010, .004], W_, 6) for k in range(3) for i in (-1, 1)]; tube(b, [at(-.03, 0, -.150), at(.03, 0, -.140), at(.08, 0, -.140), at(.112, 0, -.149)], [.030, .034, .030, .012], hexc('#E86A78'), 12); shell_(b.obj('fangl', toon('fang'), M=up @ D('jaw')))
        g = B(); H_, J_ = up @ D('head'), up @ D('jaw'); ring = []   # throat: a dark funnel from the lips back into the head
        for f, w_, z0, z1 in ((.120, .040, -.138, -.160), (.07, .054, -.128, -.162), (.02, .052, -.125, -.160), (-.04, .040, -.120, -.156), (-.08, .015, -.13, -.15)): A0 = [H_ @ Vector(at(f, w_ * math.cos(q), z0 + .012 * math.sin(q))) for q in np.linspace(math.pi, 0, 7)]; A1 = [J_ @ Vector(at(f, w_ * math.cos(q), z1 - .012 * math.sin(q))) for q in np.linspace(0, math.pi, 7)]; ring.append(A0 + A1)
        n = len(ring[0]); g.add([tuple(p) for R_ in ring for p in R_], [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(4) for j in range(n)], np.array(hexc('#4A0C14'))); g.obj('maw', toon('maw', flat=True, haze=False)).lineart.usage = 'EXCLUDE'
    if C.H < 3.2:
        up = Matrix.Translation((0, 0, C.lift)); fa, sa = math.radians(34.17), 0; F3, S3 = np.array([math.sin(fa), -math.cos(fa), 0]), np.array([math.cos(fa), math.sin(fa), 0]); C3 = np.array([.1766, -.898, 1.0128]); e_ = lambda f, s_, z: tuple(C3 + F3 * f + S3 * s_ + np.array([0, 0, z])); at = lambda f, s_, z: tuple(_JC + _JF * f + _JS * s_ + np.array([0, 0, z])); b = B(); k_ = max(.0011, .0008 * C.H)
        for i in (-1, 1): [tube(b, [at(.125 - .01 * j, i * .050, -.085 - .013 * j), at(.125 - .02 * j, i * .120, -.070 - .024 * j), at(.10 - .03 * j, i * (.215 - .012 * j), -.085 - .036 * j + .008 * math.sin(t * 5 + j))], [k_ * 1.4, k_, k_ * .3], (1, 1, 1), 5) for j in range(4)]
        b.obj('whisk', toon('fang', shadow=LIGHT[C.lm][7], rim_amt=0, haze=False), M=up @ D('head')).lineart.usage = 'EXCLUDE'
        if mood == 'angry': b = B(); [tube(b, [e_(.140, .064 + i * .034, .020), e_(.136, .064 + i * .066, .0405), e_(.116, .064 + i * .100, .050)], [.0055, .0075, .002], hexc('#17111C'), 8) for i in (-1, 1)]; b.obj('tbrow', toon('tbrow', flat=True, haze=False), M=up @ D('head')).lineart.usage = 'EXCLUDE'
    return o_
def dog(M_, t=0, clip='idle', s=1.0):
    a, o = rig_('dog', REAL + 'cast/dog_r.blend'); ac = next(x for x in bpy.data.actions if x.name.startswith(clip)); a.animation_data_create(); a.animation_data.action = ac; f0, f1 = ac.frame_range
    if hasattr(a.animation_data, 'action_slot') and ac.slots: a.animation_data.action_slot = ac.slots[0]
    f = f0 + (t * 24) % max(1, f1 - f0); bpy.context.scene.frame_set(int(f), subframe=f % 1)
    return bake_(o, M_ @ SC(s), toon('dogc', shadow=LIGHT[C.lm][7], rim=LIGHT[C.lm][9], rim_amt=.55, haze=False, tex=paintmap(None, ('#3A2220', '#B86A24', '#E9A548', '#FBE6BC'))), 'dog')
# ---- the real room, flat painted
def _uv(N): return nd(N, 'TexCoord').outputs['UV']
def _ob(N): return nd(N, 'TexCoord').outputs['Object']
def _blot(N, L, c, v, sc, a, dark, k=.8, off=0): n = noise_(N, L, v, sc, 5, .6); n = math_(N, L, 'ADD', n, off) if off else n; c = mix_(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'GREATER_THAN', n, a - .012), k), c, tuple(q * .72 for q in dark)); return mix_(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'GREATER_THAN', n, a), k), c, dark)   # stain with a darker dried edge
def t_wall(N, L, _):
    uv = _uv(N); x = nd(N, 'SeparateXYZ'); L.new(uv, x.inputs[0]); X, Z = x.outputs[0], x.outputs[1]; m = lambda *a: math_(N, L, *a); fr = lambda a, k: m('FRACT', m('MULTIPLY', a, k)); band = m('GREATER_THAN', fr(X, 1 / .36), .5); c = mix_(N, L, band, tuple(hexc('#D9B84E')), tuple(hexc('#E6C964')))
    cx = m('ABSOLUTE', m('SUBTRACT', fr(X, 1 / .18), .5)); cz = m('SUBTRACT', fr(Z, 1 / .21), .5); ch = m('MULTIPLY', m('LESS_THAN', m('ABSOLUTE', m('SUBTRACT', m('ADD', cz, m('MULTIPLY', cx, 1.3)), .15)), .055), m('LESS_THAN', cx, .26)); c = mix_(N, L, m('MULTIPLY', ch, .85), c, tuple(hexc('#B98F34')))
    seam = m('LESS_THAN', fr(X, 1 / 1.08), .010); c = mix_(N, L, seam, c, tuple(hexc('#8A6426'))); g = m('SUBTRACT', .16, m('MULTIPLY', Z, .17)); c = _blot(N, L, c, uv, 1.3, .60, tuple(hexc('#A97C30')), .85, g); return _blot(N, L, c, uv, .8, .675, tuple(hexc('#7D5A2C')), .8)
def t_floor(N, L, _): o = _ob(N); c = mix_(N, L, math_(N, L, 'GREATER_THAN', noise_(N, L, o, 3.2, 6, .7), .52), tuple(hexc('#A98247')), tuple(hexc('#B99253'))); c = mix_(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'GREATER_THAN', noise_(N, L, o, 46, 2), .66), .5), c, tuple(hexc('#83602F'))); return _blot(N, L, c, o, .55, .60, tuple(hexc('#6B4A34')), .85)
def t_ceil(N, L, _): o = _ob(N); c = mix_(N, L, math_(N, L, 'GREATER_THAN', noise_(N, L, o, 1.4, 3), .5), tuple(hexc('#D8C68E')), tuple(hexc('#E2D29C'))); c = mix_(N, L, math_(N, L, 'GREATER_THAN', noise_(N, L, o, 52, 1), .70), c, tuple(hexc('#B8A470'))); return _blot(N, L, c, o, .9, .63, tuple(hexc('#8E6A38')), .85)
def rb(sh, seed=4, dead=.18, walls=None, dark=0):
    f = lambda n, **k: toon('r_' + n, shadow=sh, rim_amt=0, haze=False, **k); lc = '#FFFBE6' if not dark else '#8F93C8'
    old = HAZE[0]; HAZE[0] = ('#7A5560', 7, 24, .55) if not dark else ('#15132A', 5, 18, .8); f = lambda n, **k: toon('r_' + n, shadow=sh, rim_amt=0, **k)
    MM_ = dict(wall=f('wall', tex=t_wall), floor=f('floor', tex=t_floor), tile=f('tile', tex=t_ceil), skirt=f('sk', col='#8A6530'), grid=f('grid', col='#B49C62'), lamp=toon('r_l', col=lc, flat=True, haze=False), dead=f('dead', col='#A9986A'), void=toon('r_v', col='#20182A', flat=True, haze=False), plastic=f('pl', col='#EADFBE'), black=toon('r_b', col='#2A2026', flat=True, haze=False), metal=f('mt', col='#B7AA88'))
    HAZE[0] = old; room3.build(bpy.context.scene, walls=walls, M=MM_, seed=seed, dead=1 if dark == 2 else dead)
    for o in bpy.context.scene.collection.objects:
        if o.type == 'MESH' and o.name.split('.')[0] in ('tile', 'grid', 'lamp', 'dead', 'void'): o.visible_shadow = False   # the light comes through the ceiling
        if o.type == 'MESH' and o.name.split('.')[0] in ('black', 'void'): o.lineart.usage = 'EXCLUDE'
    b = B(); R_ = np.random.default_rng(seed + 90); y = -7.0   # hidden slabs above the ceiling: they cut the light into the big slanted shapes
    while y < 26: d = R_.uniform(.9, 1.9); x = R_.uniform(-12, -8); [box(b, (x0_, y, 3.6), (x0_ + w_, y + d, 3.65), np.ones(3)) for x0_, w_ in zip(np.arange(x, 14, 4.6), R_.uniform(2.2, 4.4, 9))]; y += d + R_.uniform(1.0, 2.0)
    o = b.obj('gobo', MM_['skirt']); o.visible_camera = False; o.lineart.usage = 'EXCLUDE'
SETS['rb'] = rb
