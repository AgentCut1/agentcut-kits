# Second half of the film look: every Backrooms place, real food and props, Biscuit, hero details. Exec'd after miko.py
from mathutils.geometry import tessellate_polygon as _tess
import glob as _glob
room3.H_ = 3.1; CH = 3.1; KC = {'#F0D668': 0, '#C98A6A': 1, '#9A9AA2': 2, '#7E8CA0': 3}
# ---- wall paints
def _br(N, L, v, sc, w, h, mort, c1, c2, cm): t = nd(N, 'TexBrick'); t.inputs['Scale'].default_value = sc; t.inputs['Brick Width'].default_value = w; t.inputs['Row Height'].default_value = h; t.inputs['Mortar Size'].default_value = mort; t.inputs['Mortar Smooth'].default_value = 0; t.inputs['Bias'].default_value = -.2; [setattr(t.inputs[a], 'default_value', (*hexc(c), 1)) for a, c in (('Color1', c1), ('Color2', c2), ('Mortar', cm))]; L.new(v, t.inputs['Vector']); return t.outputs['Color']
def t_brick(N, L, _): v = _uv(N); c = _br(N, L, v, 1, .30, .11, .012, '#C4694A', '#A8503C', '#7A4A44'); c = _blot(N, L, c, v, 1.1, .60, tuple(hexc('#8A3E38')), .7); return _blot(N, L, c, v, 5, .70, tuple(hexc('#D88A62')), .7)
def t_conc(N, L, _): v = _uv(N); c = _br(N, L, v, 1, 2.4, 1.03, .014, '#A3A2AE', '#96959F', '#6A6876'); c = _blot(N, L, c, v, .9, .60, tuple(hexc('#7F7D8C')), .85); return _blot(N, L, c, v, 6, .72, tuple(hexc('#6E6C7C')), .8)
def t_steel(N, L, _): v = _uv(N); c = _br(N, L, v, 1, 1.5, 1.03, .018, '#8296B4', '#768AAA', '#46536E'); c = _blot(N, L, c, v, 1.2, .64, tuple(hexc('#5E7194')), .85); return _blot(N, L, c, v, 2.6, .70, tuple(hexc('#9A6A54')), .75)
def wm(k=0): return toon('wk%d' % k, shadow=LIGHT[C.lm][7], tex=(t_wall, t_brick, t_conc, t_steel)[k], rim_amt=0, haze=False)
def uvw(o):   # wallpaper sits on every wall in metres
    me = o.data; u = me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap'); d = []
    for p in me.polygons: hx = abs(p.normal.x) > max(abs(p.normal.y), .3); d += [c for i in p.vertices for v in (me.vertices[i].co,) for c in ((v.y if hx else v.x), v.z)]
    u.data.foreach_set('uv', d); return o
_bx0, _put0, _toon0 = bx, put_, toon
def bx(M, lo, hi, col, *a, **k):
    if col in KC: b = B(); box(b, lo, (hi[0], hi[1], min(hi[2], CH) if hi[2] > 3.05 else hi[2]), np.ones(3), 0); o = uvw(b.obj('slab', wm(KC[col]), False)); o.data.transform(M); return o
    return _bx0(M, lo, hi, col, *a, **k)
def put_(b, name, M, mat=None, smooth=True, line=True): o = _put0(b, name, M, mat, smooth, line); mat is not None and mat.name.startswith('wk') and uvw(o); return o
def toon(name='toon', *a, **k): return wm(int(name[3])) if name.startswith('hbr') else _toon0(name, *a, **k)
def wallpaper(sh, *a, **k): return wm(0)
def holewall(y, hole, col, x=9, h=3.1, thick=.18, mat=None, cx=0, ink_=1):
    k = KC.get(col, 0); h = min(h, CH); P_ = [(cx - x, 0)] + [(p[0] + cx, max(0, p[1])) for p in hole[:-1]] + [(cx + x, 0), (cx + x, h), (cx - x, h)]; V_ = [(p[0], y, p[1]) for p in P_]; b = B(); b.add(V_, [tuple(t) for t in _tess([[Vector((p[0], p[1], 0)) for p in P_]])], np.ones(3)); put_(b, 'hw', Matrix(), wm(k), False, False)
    e = B(); H = hole[:-1]; n = len(H); e.add([(p[0] + cx, y - .012, max(0, p[1])) for p in H] + [(p[0] * .97 + cx, y + thick, max(0, p[1] * .985)) for p in H], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], H_(('#A8804E', '#8A4A3C', '#74727E', '#56688A')[k])); put_(e, 'he', Matrix(), C.PM, False)
# ---- places
def rx(sh, lay='flat', kind=0, y=4.4, n=8, seed=4, dead=.12, dark=0, num=0, crack=0, ex='', gap=2.2, k0=0):
    """dark = 0 lights on, or the depth (m) where the lit part ends"""
    ext = (-9, 9, -6, 24); W3 = None; lamps = dead
    if lay == 'flat': W3 = [(-9, y, 9, y + .2), (-4.6, y - 2.2, -4.4, y), (4.5, y - 1.5, 6.3, y - 1.3)]; ext = (-9, 9, -6, y + .6)
    if lay == 'bare': W3 = [(-9, y, 9, y + .2)]; ext = (-9, 9, -6, y + .6)
    if lay == 'hall':
        W3 = [(-2.2, 33, 2.2, 33.2)]; ext = (-5.4, 5.4, -6, 33.6)
        for s, o in ((-1, 0), (1, 2.3)): W3 += [((-2.2, 2.0)[s > 0], a + .8, (-2.0, 2.2)[s > 0], min(33, a + 5.2)) for a in np.arange(-6 + o - 5.4 * (o > 0), 33, 5.4)] + [((-5.2, 5.0)[s > 0], -6, (-5.0, 5.2)[s > 0], 33)]
    if lay == 'holes': W3 = []; ext = (-9, 9, -6, 3.2 + n * gap)
    if dark: lamps = lambda a, b: b > dark
    old = HAZE[0]; HAZE[0] = ('#FFF0C4', C.D + 2.5, C.D + 3 + n * gap, .92) if lay == 'holes' and not dark else ('#120E20', C.D + dark - 1.5, C.D + dark + 5, .97) if dark else ('#7A5560', 7, 26, .55); f = lambda q, **k: _toon0('r_' + q, shadow=sh, rim_amt=0, **k)
    dk = C.lm == 'rbd'; MM_ = dict(wall=f('wall', tex=(t_wall, t_brick, t_conc, t_steel)[kind]), floor=f('floor', tex=t_floor), tile=f('tile', tex=t_ceil), skirt=f('sk', col=('#8A6530', '#6A4038', '#6E6C7A', '#46536E')[kind]), grid=f('grid', col='#B49C62'), lamp=_toon0('r_l', col='#FFFBE6', flat=True, haze=False), dead=f('dead', col='#5E5648' if dk else '#A9986A'), void=_toon0('r_v', col='#20182A', flat=True, haze=False), plastic=f('pl', col='#EADFBE'), black=_toon0('r_b', col='#2A2026', flat=True, haze=False), metal=f('mt', col='#B7AA88'))
    room3.build(bpy.context.scene, walls=W3, M=MM_, seed=seed, dead=lamps, ext=ext)
    for o in bpy.context.scene.collection.objects:
        nm = o.name.split('.')[0]
        if o.type == 'MESH' and nm in ('tile', 'grid', 'lamp', 'dead', 'void'): o.visible_shadow = False
        if o.type == 'MESH' and nm in ('black', 'void'): o.lineart.usage = 'EXCLUDE'
    if lay == 'holes':
        for i in range(n):
            k = kind if k0 == 0 else (0 if i < k0 else kind); P_ = holeshape(1.32, seed=i + seed)
            holewall(2.4 + i * gap, P_, list(KC)[k], x=9)
        b = B(); e = 2.6 + n * gap; quadw(b, [(-9, e, 0), (9, e, 0), (9, e, CH), (-9, e, CH)], '#FFF4C8' if not dark else '#120E20'); b.obj('end', _toon0('endg%d' % bool(dark), col='#FFF4C8' if not dark else '#120E20', flat=True, haze=False), False)
    HAZE[0] = old; b = B(); R_ = np.random.default_rng(seed + 90); yy = -7.0
    while yy < ext[3] + 3: d = R_.uniform(.9, 1.9); x = R_.uniform(-12, -8); [box(b, (x0_, yy, 3.9), (x0_ + w_, yy + d, 3.95), np.ones(3)) for x0_, w_ in zip(np.arange(x, 14, 4.6), R_.uniform(2.0, 4.0, 9))]; yy += d + R_.uniform(1.1, 2.1)
    o = b.obj('gobo', MM_['skirt']); o.visible_camera = False; o.lineart.usage = 'EXCLUDE'
    if num: tx(str(num), .62, ('#8A5E2A', '#FFE9C8', '#FFE27A', '#F2F6FF')[kind], A_(-1.75, y - .03, 2.05), 'ariblk')
    if crack: cracks(A_(0, y - .02, 1.4), crack, 10, 1.0, '#4A4A54', .016)
    for q in ex.split(): EX[q](y)
def _first(y):   # the first room: always the same three things in it, so you know where you are
    frame_(A_(1.55, y - .05, 1.75), 0, 1.25); chair(2.55, y - .75, 0); M_ = A_(-2.6, y - .55, 0); bx(M_, (-.45, 0, 0), (.45, .5, .85), '#8A5E3E', .02); [(bx(M_, (-.38, -.02, z), (.38, .0, z + .22), '#A5743E', .01), bx(M_, (-.06, -.045, z + .09), (.06, -.02, z + .12), '#E2BE6A', .005)) for z in (.08, .34, .60)]; lamp_(M_ @ A_(0, .25, .85), 0, .8)
def _hooks(y): hooks(y - .05).obj('hk', C.PM)
def _stuff(y):   # everything anybody ever lost, in piles
    sockpile(-2.9, y - 1.6, 1.5, 1.35, 260, 3); phones(2.7, y - 1.4, 1.5, 1.1, 170); [rp('vintage_suitcase', A_(x_, yy_, z_) @ RZ(a), 1.0, gain=2.4) for x_, yy_, z_, a in ((-.5, y - .8, 0, 8), (.25, y - 1.2, .0, -20), (-.1, y - .7, .56, 95))]; piano(A_(1.0, y - .75, 0)) if 0 else None
def _socks(y): sockpile(0, y - 1.9, 3.4, 2.7, 850)
def _phones(y): phones(0, y - 1.7, 3.0, 1.9, 620)
def _vault(y): vault(A_(0, y - .10, 1.60), 1.32); tx('100', .55, '#F2F6FF', A_(-2.55, y - .03, 2.45), 'ariblk')
def _prams(y): [pram(A_(x_, y_, 0) @ RZ(a), c, 1.05) for x_, y_, a, c in ((-2.6, y - 1.0, 10, '#8A5E9E'), (-1.7, y - .6, -14, '#4F9A74'), (1.9, y - .7, 8, '#D8484E'), (2.8, y - 1.1, -10, '#E2B32E'))]
def _bed(y): rp('old_bed_frame', A_(0, y - 1.3, 0) @ RZ(90), 1.0)
EX = dict(first=_first, hooks=_hooks, stuff=_stuff, socks=_socks, phones=_phones, vault=_vault, prams=_prams, bed=_bed)
SETS['rx'] = rx; C.EV |= set(SETS); LT['rx'] = 'rb'
FIRST = dict(lay='flat', y=3.4, ex='first', seed=7)
# ---- real props in flat paint
def postmap(im, n=4, gain=1.15, sat=1.2):
    def f(N, L, _):
        t = nd(N, 'TexImage', image=im); h = nd(N, 'SeparateColor', mode='HSV'); L.new(t.outputs[0], h.inputs[0]); v = math_(N, L, 'POWER', h.outputs[2], .5); v = math_(N, L, 'DIVIDE', math_(N, L, 'ADD', math_(N, L, 'FLOOR', math_(N, L, 'MULTIPLY', v, n)), .55), n); v = math_(N, L, 'MULTIPLY', math_(N, L, 'POWER', v, 2.0), gain * 1.3); s = math_(N, L, 'MULTIPLY', h.outputs[1], sat); c = nd(N, 'CombineColor', mode='HSV'); L.new(h.outputs[0], c.inputs[0]); L.new(s, c.inputs[1]); L.new(v, c.inputs[2]); return c.outputs[0]
    return f
_RP = {}
def rp(name, M, s=1.0, only=None, n=4, gain=1.15):
    try: L_ = _RP[name]; [o.name for o in L_]
    except (KeyError, ReferenceError):
        with bpy.data.libraries.load(f'{REAL}dl/ph/{name}/{name}.blend') as (a, d): d.objects = list(a.objects)
        L_ = _RP[name] = [o for o in d.objects if o and o.type == 'MESH']; bpy.context.scene.view_layers.update()
    out = []
    for o in L_:
        if only and not any(o.name.startswith(q) for q in only): continue
        T_ = Matrix.LocRotScale(o.location if not only else Vector(), o.rotation_euler, o.scale); mt = []
        for m in o.data.materials:
            im = next((q.image for q in m.node_tree.nodes if q.type == 'TEX_IMAGE' and q.image and 'diff' in q.image.name), None); bn = os.path.basename(im.filepath.replace('\\', '/')) if im else ''; p = next(iter(_glob.glob(f'{REAL}dl/ph/{name}/**/{bn}*', recursive=True) if bn else []), None) or next(iter(_glob.glob(f'{REAL}dl/ph/{name}/**/*diff*', recursive=True))); mt.append(toon('rp' + os.path.basename(p)[:40], shadow=LIGHT[C.lm][7], rim=LIGHT[C.lm][9], rim_amt=.4, haze=False, tex=postmap(bpy.data.images.load(p, check_existing=True), n, gain)))
        me = o.data.copy(); me.transform(M @ SC(s) @ T_); [me.materials.__setitem__(i, m) for i, m in enumerate(mt)]; q = bpy.data.objects.new('rp', me); bpy.context.scene.collection.objects.link(q); shell_(q, .0012); q.lineart.usage = 'OCCLUSION_ONLY'; out.append(q)
    return out
def broom(M, s=1.0): rp('wooden_broom', M, s * .95)
def apple(M, s=1.0): rp('food_apple_01', M, s)
def croissant(M, s=1.0): rp('croissant', M, s)
def burger(M, s=1.0, bite=0):   # domed bun, seeds, lettuce, cheese, meat. .12 m wide
    M = M @ SC(s * 1.1); b = B(); r = np.random.default_rng(3); a = np.linspace(0, 6.2832, 49)[:-1]; L_ = lambda pr, c, nm: (lambda q: (K.lathe(q, pr, H_(c), 40), put_(q, nm, M)))(B())
    L_([(0, 0), (.050, 0), (.058, .006), (.060, .016), (.056, .022), (0, .022)], '#D98E3E', 'bn0'); L_([(0, .022), (.058, .022), (.064, .028), (.064, .038), (.058, .044), (0, .044)], '#6E3A28', 'pat'); L_([(0, .060), (.058, .060), (.0635, .066), (.062, .078), (.052, .094), (.034, .106), (.014, .111), (0, .112)], '#E09A44', 'bn1')
    b.add([(0, 0, .056)] + [((.066 + .006 * math.sin(8 * q)) * math.cos(q), (.066 + .006 * math.sin(8 * q)) * math.sin(q), .054 + .006 * math.sin(11 * q)) for q in a] + [((.060 + .004 * math.sin(8 * q)) * math.cos(q), (.060 + .004 * math.sin(8 * q)) * math.sin(q), .060) for q in a], [(0, i + 1, (i + 1) % 48 + 1) for i in range(48)] + [(i + 1, (i + 1) % 48 + 1, (i + 1) % 48 + 49, i + 49) for i in range(48)], H_('#7DBB4A')); put_(b, 'let', M)
    b = B(); b.add([(0, 0, .0465)] + [p for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1)) for p in ((x * .060 - y * .03, y * .060 + x * -.03, .045), (x * .078, y * .078, .026), (x * .060 + y * .03, y * .060 + x * .03, .045))], [(0, i + 1, (i + 1) % 12 + 1) for i in range(12)], H_('#FFC936')); put_(b, 'chz', M, None, False)
    b = B(); [ball(b, (q * math.cos(w), q * math.sin(w), .1125 - 8.6 * q * q), .0036, H_('#FFF1C8'), 8, (1, .7, .5)) for q, w in zip(r.uniform(.006, .043, 26), r.uniform(0, 6.28, 26))]; put_(b, 'sed', M)
def sandwich(M, s=1.0): burger(M @ A_(0, 0, .02), s * 1.7)
# ---- Biscuit
def bis(M_, mood='flat', s=1.0, t=0, hat=0, col=None, wag=1, carry=0, old=0, sit=None, clip=None, head=0):
    """the golden retriever. still + no wag = sits nicely. head = look up (+) or down (-), degrees"""
    a, o = rig_('dog', REAL + 'cast/dog_r.blend'); sit = (wag == 0 and t == 0 and not clip) if sit is None else sit; lie = clip == 'lie'; clip = 'idle' if lie else clip or ('sit' if sit else 'idle'); ac = next(x for x in bpy.data.actions if x.name.startswith(clip)); a.animation_data_create(); a.animation_data.action = ac
    if ac.slots: a.animation_data.action_slot = ac.slots[0]
    f0, f1 = ac.frame_range; f = SITF + 4 * math.sin(t * 1.3) if clip == 'sit' else f0 + (t * 24) % max(1, f1 - f0); bpy.context.scene.frame_set(int(f), subframe=f % 1); a.animation_data.action = None if 0 else ac
    pose = {b.name: b.matrix_basis.copy() for b in a.pose.bones}; a.animation_data_clear(); [setattr(a.pose.bones[k], 'matrix_basis', v) for k, v in pose.items()]
    wag and [turn(a, q, 'Z', 16 * math.sin(t * 15 - i * .6)) for i, q in enumerate(('tail2', 'tail3', 'tail4'))]
    head and [turn(a, q, 'X', -head / 2) for q in ('neck1', 'head')]
    if lie: [turn(a, q + e, 'X', d) for e in 'LR' for q, d in (('frontUpr.', 25), ('frontLwr.', -108))]; [turn(a, n_, 'X', d) for e in 'LR' for n_, d in (('rearLeg.%s_01' % e, -62), ('rearLwr.' + e, 95), ('rearHorselink.' + e, -108))]; turn(a, 'neck1', 'X', 64); turn(a, 'head', 'X', -14); turn(a, 'tail2', 'X', -40)   # flat on the belly, chin on the paws
    P4 = ('#3A2220', '#B86A24', '#E9A548', '#FBE6BC') if not old else ('#4A3834', '#A8805A', '#D2B088', '#F6EEE2')
    N = M_ @ SC(s) @ RX(-9 if lie else 0); r = bake_(o, N, toon('dogc%d' % bool(old), shadow=LIGHT[C.lm][7], rim=LIGHT[C.lm][9], rim_amt=.55, haze=False, tex=paintmap(None, P4)), 'dog', True, sink=.05 if lie else 0); up = A_(0, 0, C.lift); D = lambda q: up @ N @ a.pose.bones[q].matrix @ a.data.bones[q].matrix_local.inverted()
    b = B(); J = D('neck1'); tube(b, [(-.01 + .088 * math.cos(q), -.335 - .035 * lie + .092 * (1 - .22 * lie) * math.sin(q), .505 - .025 * lie + .060 * math.sin(q)) for q in np.linspace(0, 6.2832, 29)[:-1]], .014, H_('#D8323E'), 8, True); put_(b, 'col', J); ov(J @ A_(-.01, -.448, .425), .030, .030, '#F2C23A', 0); ov(J @ A_(-.01, -.451, .425), .018, .018, '#C98A2A', 0)
    if carry: b = B(); sock(b, (.0, -.535, .515), 1.2, '#3E6EC0' if carry == 1 else SKC[carry], .5); put_(b, 'csk', D('head'))
    if hat: b = B(); sock(b, (0, -.42, .74), -.15, '#3E6EC0', 1.0); put_(b, 'hat', D('head'))
    return D('head') @ Vector((0, -.45, .62))
SITF = 45
# ---- hero details: folds in the hoodie, only from a distance where they read
def folds_(c):
    up = c['up']; g = c['g']; ink = c['ink']; L_ = [((-.16, 1.16), (-.105, 1.145), (-.07, 1.115)), ((.16, 1.12), (.11, 1.10), (.08, 1.065)), ((-.15, .93), (-.09, .945), (-.05, .93)), ((.15, .90), (.10, .915)), ((-.06, 1.33), (-.045, 1.30), (-.05, 1.26))]
    [P.stroke(ink, [up(x * g, -.132 * g - .013, z) for x, z in l_], .0042) for l_ in L_]
for i_, c_ in Y_.items(): old_ = c_['sp'].get('extra'); c_['sp']['extra'] = (lambda e: lambda c: (folds_(c), e and e(c)))(old_)
YK['pal'] = dict(YK['pal'], skin='#F6F4F8', hairfn=h_tuft, wild=0, mk=1); YK['hd'] = (1, 1, 1); YK['sp']['g'] = .74
_beard = beard
def beard_y(L): return _beard(L)
JANSP['h'] = 2.72
def chair(x, y, yaw=0, col='#8A5434'):   # an old school chair
    M = A_(x, y, 0) @ RZ(yaw); b = B(); c = H_(col); box(b, (-.21, -.20, .43), (.21, .22, .47), c, .015); [box(b, (min(i * .19, i * .15), yy, 0), (max(i * .19, i * .15), yy + .04, .43), c, .006) for i in (-1, 1) for yy in (-.18, .17)]; [box(b, (min(i * .19, i * .15), .18, .47), (max(i * .19, i * .15), .22, .98), c, .006) for i in (-1, 1)]; [box(b, (-.16, .185, z), (.16, .215, z + .09), c, .01) for z in (.62, .76, .90)]; [box(b, (-.17, yy + .01, .20), (.17, yy + .03, .23), c, .004) for yy in (-.18, .17)]; put_(b, 'chr', M)
def curtains(t, u, y=3.0, num=None):   # concrete pulled open like curtains
    w = .10 + 1.5 * u; [bx(Matrix(), (min(s * (w / 2 + .3), s * 9), y - .30, 0), (max(s * (w / 2 + .3), s * 9), y, CH), '#9A9AA2') for s in (-1, 1)]; n = 2 + int(5 * u); b = B()
    for s in (-1, 1):
        for k in range(n): x = s * (w / 2 + .10 + .22 * k); tube(b, [(x + s * .05 * math.sin(z * 2 + k), y - .36 + .05 * (k % 2), z) for z in np.linspace(0, CH, 9)], [.125 + .02 * math.sin(z * 3 + k) for z in np.linspace(0, CH, 9)], H_('#A9A8B4' if k % 2 else '#918F9C'), 12)
    put_(b, 'cur', Matrix()); quad(A_(0, y + .25, CH / 2), 3.6, CH, '#FFF2B8', 0); cracks(A_(0, y - .45, 1.4), 1 - u, 6, .5, '#4A4A54', .012) if u < .3 else 0
def dust(t, c=(0, -.1, .3), n=9, t0=0, w=1.0, col='#E9D9AE', s=1.0, seed=2, life=1.1):   # outlined cartoon puffs that swell and break up
    u = t - t0
    if not 0 <= u < life: return
    r = np.random.default_rng(seed); b = B(); g = ss(u, 0, .22); k = g * (1 - ss(u, life * .4, life))
    if k < (.05 if u < .3 else .45): return   # gone before the cloud shrinks to pebbles
    for i in range(n):
        a = i / max(1, n - 1) - .5; x = c[0] + 2 * w * a * (.45 + .75 * ss(u, 0, .6)); z = c[2] + .10 * s + r.uniform(0, .22) * s + .35 * u; y = c[1] + r.uniform(-.15, .15); R = s * k * r.uniform(.17, .29)
        for dx, dz, q in ((0, 0, 1), (.75, -.12, .72), (-.75, -.12, .70), (.30, .55, .62), (-.38, .48, .55)): ball(b, (x + R * dx, y, max(.02, z - .06) + R * dz), R * q, H_(col), 14)   # a bank of cloud, lumps on top only: the old lobes looked like teeth
    P.fuse(b, 'du', C.PM, col, .022, 3)
# ---- shorthands
A2 = lambda *fs: (lambda t: ([f(t) for f in fs], castall()))   # everything casts the long shadow
def T_(x, y=0, yaw=0, **k): return lambda t: tiger(A_(x, y, 0) @ RZ(yaw), t, **k)
def Bi(x, y=0, yaw=0, s=1.0, mv=0, **k): return lambda t: bis(A_(x + mv * t, y, 0) @ RZ(yaw), s=s, t=k.pop('t', None) if 't' in k and 0 else t, **k)
def Y(yr, x=0, y=0, yaw=0, pose='stand', mood='dead', **k): return lambda t: YOU(yr, x, y, yaw, pose, mood, **k)
def J_(x=0, y=0, yaw=0, pose='stand', **k): return lambda t: jan(x, y, yaw, pose, **k)
def P_(c, x=0, y=0, yaw=0, pose='stand', mood='flat', **k): return lambda t: W(c, x, y, yaw, pose, mood, **k)
# ---- film grammar: rooms, moving values, draw lists
def ev(v, t): return v(t) if callable(v) else v
_RAW = {'post', 'geo', 'hair', 'hat'}
def _k(k, t): return {a: (b if a in _RAW else ev(b, t)) for a, b in k.items()}
lin = lambda a, b, T, t0=0: (lambda t: a + (b - a) * min(1, max(0, (t - t0) / T)))      # steady move
ez = lambda a, b, t0, t1: (lambda t: a + (b - a) * ss(t, t0, t1))                       # soft move
wob = lambda a, r, f=6, p=0: (lambda t: a + r * math.sin(t * f + p))
def pz(a, b, t0, t1): return lambda t: mix(PO[a] if isinstance(a, str) else a, PO[b] if isinstance(b, str) else b, ss(t, t0, t1))   # pose change
def pd(base='stand', **k): return lambda t: dict(PO[base], **{a: tuple(ev(q, t) for q in b) if isinstance(b, tuple) else ev(b, t) for a, b in k.items()})
def P_(c, x=0, y=0, yaw=0, pose='stand', mood='flat', **k): return lambda t: W(c, ev(x, t), ev(y, t), ev(yaw, t), ev(pose, t), ev(mood, t), **_k(k, t))
def Y(yr, x=0, y=0, yaw=0, pose='stand', mood='dead', **k): return P_(Y_[yr], x, y, yaw, pose, mood, **k)
def T_(x, y=0, yaw=0, z=0, **k): return lambda t: tiger(A_(ev(x, t), ev(y, t), ev(z, t)) @ RZ(ev(yaw, t)), t, **{a: (b, 0) if a == 'head' and not isinstance(b, tuple) else b for a, b in _k(k, t).items()})
def Bi(x, y=0, yaw=0, s=1.0, z=0, **k): return lambda t: bis(A_(ev(x, t), ev(y, t), ev(z, t)) @ RZ(ev(yaw, t)), s=s, t=t, **_k(k, t))
def jrun(t): return dict(walk(t * .85, .62, .42), lean=.18, fist=.6)
def J_(x=0, y=0, yaw=0, pose='stand', **k): return lambda t: jan(ev(x, t), ev(y, t), ev(yaw, t), jrun(t) if pose == 'run' else ev(pose, t), **_k(k, t))
def O_(f, *a, **k): return lambda t: f(*[ev(q, t) for q in a], **_k(k, t))              # any prop, arguments may move
def R1(**k): return ('rx', dict(FIRST, **k), 'rb')
def R1d(**k): return ('rx', dict(FIRST, dark=2.2, **k), 'rbd')
def F(k=0, seed=4, **q): return ('rx', dict(lay='flat', kind=k, seed=seed, **q), 'rb')
def Fd(k=0, seed=4, **q): return ('rx', dict(dict(lay='flat', kind=k, seed=seed, dark=3), **q), 'rbd')
def HL(k=0, seed=4, **q): return ('rx', dict(lay='hall', kind=k, seed=seed, **q), 'rb')
def HD(d=6, k=0, seed=4, **q): return ('rx', dict(lay='hall', kind=k, seed=seed, dark=d, **q), 'rbd')
def HO(k=0, n=8, seed=4, gap=1.6, **q): return ('rx', dict(lay='holes', kind=k, n=n, seed=seed, gap=gap, **q), 'rb')
SHOP, STEP, GLASS, STORE, PL = ('cole_', {}, 'shop'), ('frontstep', {}, 'rain'), ('shelfroom', {}, 'yeld'), ('store', {}, 'night'), (lambda c='#D9BE7A', fl=None: ('plain', dict(col=c, fl=fl), 'home'))
TOP = ('plain', dict(col=CAR, fl=None), 'home')
def S(a, rm, cm, *fs, **o):
    rx_ = rm[0] == 'rx'; o.setdefault('aink', float(np.clip(3.3 - .5 * cm['H'], 1.7, 3.1))); L_ = o.pop('light', None) or rm[2]
    return sh(a, rm[0], cm, lambda t: ([f(t) for f in fs], rx_ and cm['H'] > .8 and castall()), sa=dict(rm[1]), light=L_, **o)
XCU, CU, MCU, MS, FS, WS, XWS = cam(0, 1.43, .62, 4), cam(0, 1.37, 1.02, 4), cam(0, 1.24, 1.4, 4.5), cam(0, 1.04, 1.8, 5), cam(0, .90, 2.25, 5.5), cam(0, 1.25, 2.9, 6), cam(0, 1.5, 3.5, 7)
JCU, JMS, JFS = cam(0, 2.34, 1.15, 5), cam(0, 1.75, 2.2, 5.5), cam(0, 1.45, 3.15, 6.5)
def cm(c, **k): return dict(c, **k)
_fo, _bh = fistout, bhand
def fistout(M, s=1.0, col='#F6F4F8'): return _fo(M, s, col)
def bhand(M, col='#F6F4F8', lumps=1): return _bh(M, col, lumps)
def palm(M, s=1.0, col='#F6F4F8', sleeve='#2F62C8', curl=0, L=1.0):   # open hand, palm to us, fingers up, arm down
    M = M @ SC(s); b = B(); ball(b, (0, 0, 0), .10, np.ones(3), 22, (1.0, .45, 1.05)); [P.limb(b, [Vector((x, 0, .06)), Vector((x * 1.25, -.05 * curl, .06 + l_ * (1 - .45 * curl))), Vector((x * 1.35, -.12 * curl, .06 + 2 * l_ * (1 - .85 * curl)))], [.030, .029, .024], 12) for x, l_ in ((-.072, .070), (-.025, .085), (.025, .083), (.070, .066))]; P.limb(b, [Vector((.07, 0, -.04)), Vector((.14, -.02, .01)), Vector((.165, -.04 - .05 * curl, .07))], [.036, .032, .025], 12); P.limb(b, [Vector((0, 0, -.06)), Vector((0, .01, -.22))], [.055, .050], 14); o = P.fuse(b, 'plm', C.PM, col, .0045, 4); o.data.transform(M)
    if sleeve: b = B(); tube(b, [(0, .01, -.17), (0, .01, -.21), (0, .04, -.21 - .7 * L)], [.082, .084, .115], H_(sleeve), 22); put_(b, 'slv', M)
def tagarm(t, by=None, rel=None, u=1.0, x=0, z=1.3, s=1.0, sl='#2F62C8', col='#F6F4F8', tag_=1):   # an arm lying in the picture with the paper tag on its wrist
    M = A_(x + .30 * s, 0, z + .20 * s) @ SC(s) @ RZ(0) @ RY(96 + 2 * math.sin(t * 2)); palm(M, 1.0, col, sl, .35); b = B(); tube(b, [(.062 * math.cos(q), .062 * math.sin(q), -.135) for q in np.linspace(0, 6.28, 21)[:-1]], .008, H_('#C9A878'), 7, True); put_(b, 'wst', M); T = A_(x + .10 * s, -.10, z - .12 * s) @ RY(3 * math.sin(t * 2.4)) @ SC(s * .98); e = T @ Vector((-.262, -.01, .150)); w = M @ Vector((.05, -.075, -.135)); tag_ and (wtag(T, 1, by, rel, u, tied=1), line(Matrix(), [tuple(e), tuple(e.lerp(w, .5) + Vector((0, -.01, .012 * s))), tuple(w)], .007 * s, '#6A4A30'))
def bunk(M): b = B(); [box(b, (x - .04, y - .04, 0), (x + .04, y + .04, 1.95), H_('#8A5430'), .01) for x in (-1.0, 1.0) for y in (0, .85)]; [box(b, (-1.0, 0, z), (1.0, .85, z + .10), H_('#8A5430'), .01) for z in (.32, 1.25)]; [box(b, (-.96, .03, z), (.96, .82, z + .16), H_('#F2EEE6'), .05) for z in (.42, 1.35)]; [box(b, (-.45, -.01, z), (.98, .84, z + .12), H_(c), .05) for z, c in ((.50, '#C9574E'), (1.43, '#3E6EC0'))]; [box(b, (-.90, .15, z), (-.52, .70, z + .13), H_('#FFFFFF'), .06) for z in (.56, 1.49)]; [box(b, (1.04, .20, z), (1.09, .65, z + .05), H_('#8A5430'), 0) for z in (.4, .75, 1.1, 1.45)]; put_(b, 'bnk', M)
def cereal(M, s=1.0): M = M @ SC(s); bx(M, (-.16, 0, 0), (.16, .08, .44), '#E2B32E', .01); bx(M, (-.14, -.006, .03), (.14, 0, .28), '#F6F1E2', .004); tx('TIE YOUR LACES!', .030, '#A8323E', M @ A_(0, -.008, .245), 'ariblk'); lace(M @ A_(0, -.02, .15), 1, .42, col='#3E6EC0'); [tx(q, .020, '#4A3420', M @ A_(0, -.008, z), 'arialbd') for q, z in (('1. twice round', .075), ('2. pull', .045))]; tx('LOOPS', .085, '#FFFFFF', M @ A_(0, -.008, .35), 'ariblk')
def umb(t, x, z, y=0, col='#E2B32E', R=.62): umbrella(A_(x, y, z), col, R)
def wall_in(t, x, t0, kind=0, y0=-1.0, y1=1.6): pass
def loafs(): pass

# ---- a beard with body: wraps the jaw from ear to ear, reads from every side
def beard(L=.1, col='#3A2A2E', g=0):
    def f(c):
        b = B(); S = c['S']; rb = .30; k = min(1.0, .62 + .8 * L)
        nd = min(.75, max(0, math.asin(max(-1, min(1, c['M'].to_3x3().normalized().col[1].z))))) * 1.25; hg = Matrix.Rotation(-nd, 3, 'X'); pv = Vector((0, -.16, -.24)); hang = lambda v: pv + hg @ (v - pv) + Vector((0, -.10 * min(1, nd * 3), 0)) if v.z < -.24 else v   # he looks down: the beard still hangs in front of his chest
        for i, a in enumerate(np.linspace(-math.radians(98), math.radians(98), 15)):
            q = math.cos(a * .92); e0 = math.radians(2 - 40 * max(0, q) ** .8); at = lambda e, r: Vector((rb * r * math.sin(a) * math.cos(e), -rb * r * math.cos(a) * math.cos(e), rb * r * math.sin(e))); h = max(0, q) ** .7; e1 = math.radians(-52 - 12 * h)
            sw = .012 * math.sin(C.t * 2.2 + i); zz = -rb * .92 - L * (.10 + .95 * h) - .035 * L * (i % 2); p1 = at(e1, 1.0)
            P.limb(b, [at(e0, .97), at((e0 + e1) / 2, 1.03), p1, hang(Vector((p1.x * .82 + sw * L, p1.y * .9 - .02, (p1.z + zz) / 2))), hang(Vector((p1.x * .45 + sw * L * 2, p1.y * .72 - .015, zz)))], [.030 * k, .056 * k, .072 * k, .062 * k, .018], 9)
        if L > .12: [P.limb(b, [Vector(S(0, -.050, .010)), Vector(S(i * .055, -.056, .014)), Vector(S(i * .115, -.092, .006))], [.017, .024, .011], 10) for i in (-1, 1)]
        o = P.fuse(b, 'brd', C.PM, col, .0105, 3); o.data.transform(c['M'])
    return f
for i_, L_ in {5: .16, 6: .22, 7: .30, 8: .40, 9: .48, 10: .56}.items(): Y_[i_].update(post=beard(L_))
# ---- one family of faces: everybody has the simple ink face, hair and clothes tell them apart
def simple_(c, skin='#F6F4F8'): c['pal'] = dict(c['pal'], skin=skin, mk=1); c['hd'] = (1, 1, 1); return c
for c_ in (ELSIE, ELSIE8, WALTER, WALT, COLE_, COLER, MIA, MIA8, BRIDE, DRIVER, BAGMAN, CIRCUS, CK, LADY): simple_(c_)
def jfly(t, v=3.0, X=(-.9, .5, 1.9)):   # it goes through three walls backwards
    x0 = -1.9 + v * t; jan(x0, .3, -80, dict(PO['fly'], hL=(-.2, -.72, 1.02 + hands(t, .1, 16)), hR=(.2, -.72, 1.02 - hands(t, .1, 16))), z=.48)
    for i, x in enumerate(X): o = x0 > x - .25; bx(A_(x, 0, 0), (0, -1.0, 0), (.16, 1.8, .4 if o else CH), YW, 0); o and bx(A_(x, 0, 0), (0, -1.0, 2.75), (.16, 1.8, CH), YW, 0); tb = (x - .25 + 1.9) / v; bits(t, 22, (x + .2, -.7, 1.6), 3.4, t0=tb, seed=i, name='b%d' % i); o and dust(t, (x + .2, -.9, .2), 6, tb, .6)
def pboots(t, sp=.17): [boot(A_(i * sp, 0, .02) @ RZ(-62), 1.25) for i in (-1, 1)]
CCU, RCU, ECU_ = cam(0, 1.46, 1.12, 4), cam(0, 1.52, 1.15, 4), cam(0, 1.30, 1.05, 4)   # close-ups on Cole, rich Cole, Elsie

def fistout(M, s=1.0, col='#F6F4F8', sl='#4C6AA2'):   # a fist straight at us
    M = M @ SC(s); b = B(); L_ = lambda p, r: P.limb(b, [Vector(q) for q in p], r, 14); ball(b, (0, .05, 0), .165, np.ones(3), 24, (1.10, .8, .95)); [L_([(-.165 + .108 * i, .02, .10), (-.17 + .110 * i, -.125, .075), (-.165 + .106 * i, -.135, -.045)], [.062, .064, .056]) for i in range(4)]; L_([(-.20, -.02, -.10), (-.10, -.15, -.125), (.03, -.175, -.10)], [.066, .060, .050]); o = P.fuse(b, 'fst', C.PM, col, .0085, 2); o.data.transform(M)
    [line(M, [(-.110 + .108 * i, -.180, z) for z in (.10, .05, -.01, -.055)], .009) for i in range(3)]; [line(M, [(-.19 + .108 * i, -.196, .085), (-.145 + .108 * i, -.196, .09)], .010, '#C8433E') for i in range(4)]; b = B(); tube(b, [(0, .16, 0), (0, .95, 0)], [.17, .21], H_(sl), 20); put_(b, 'fsl', M)
ECU_ = cam(0, 1.38, 1.12, 4)
def boot(M, s=1.0): M = M @ SC(s); b = B(); P.limb(b, [Vector((0, .06, .20)), Vector((0, .05, .10)), Vector((0, -.02, .05)), Vector((0, -.16, .045))], [.062, .064, .062, .046], 14); o = P.fuse(b, 'bt', C.PM, '#2E3450', .005, 3); o.data.transform(M); b = B(); box(b, (-.052, -.205, .000), (.052, .115, .016), H_('#1C2036'), .008); [tube(b, [(x, y, .004), (x * .95, y, -.026)], [.012, .007], H_('#8A90A6'), 7) for x in (-.034, 0, .034) for y in (-.175, -.115, .045, .095)]; [tube(b, [(-.045, y + .012, z - .012), (0, y, z), (.045, y + .012, z - .012)], .009, H_('#F2EEE6'), 7) for y, z in ((-.070, .112), (-.045, .126), (-.022, .146))]; tube(b, [(-.064, .02, .06), (-.066, -.07, .055)], .010, H_('#F2EEE6'), 7); put_(b, 'std', M)

_EX = {}
def mini(i, x, y, yaw=0, pose='stand', mood='flat', z=0, vox=.014, **kw):   # extras are the same stick people as everybody else
    if i not in _EX: _EX[i] = simple_(extra(i, badge=False)); _EX[i]['badge'] = 0; _EX[i]['pal'].pop('lash', None)
    kw.setdefault('tilt', .03 * math.sin(C.t * 2 + i)); return W(_EX[i], x, y, yaw, pose, mood, z=z, vox=max(vox, C.vox), **kw)
def topf(sh, seed=0):   # the carpet seen from straight above
    b = B(); b.add([(-6, 0, -6), (6, 0, -6), (6, 0, 8), (-6, 0, 8)], [(0, 1, 2, 3)], np.ones(3)); o = b.obj('w', toon('topc', shadow=sh, tex=t_floor, rim_amt=0, haze=False), False); o.data.transform(Matrix.Translation((0, .35, 0)))
SETS['topf'] = topf; C.EV.add('topf'); TOP = ('topf', {}, 'rb')
def lapb(M, col='#8A5E9E', s=1.0):   # blanket over the knees
    b = B(); one = np.ones(3); ball(b, (0, -.16, .50), .30, one, 26, (1.25, 1.05, .42)); [P.limb(b, [Vector((x, -.40 + .05 * abs(x), .52)), Vector((x * 1.12, -.50 + .05 * abs(x), .36)), Vector((x * 1.2, -.49, .17 + .03 * math.sin(x * 20)))], [.105, .100, .080], 12) for x in np.linspace(-.34, .34, 7)]; o = P.fuse(b, 'blk', C.PM, col, .014, 4); o.data.transform(M @ SC(s))
def bhand(M, col='#F6F4F8', lumps=1):   # a hand that has hit too many walls
    fistout(M, 1.0, '#F3D3D2', '#2F62C8'); [ov(M @ A_(x, -.20, z), r_, r_ * .8, '#D8505A', 0) for x, z, r_ in ((-.16, .07, .032), (-.05, .09, .038), (.06, .07, .034), (.165, .08, .030), (.02, -.02, .020), (-.11, -.01, .018))]; [line(M, [(.34 * math.cos(a), .30 * math.sin(a)), (.44 * math.cos(a), .40 * math.sin(a))], .016, '#FFF4B0') for a in np.linspace(.2, 2.94, 6) + .08 * math.sin(C.t * 14)]
_extra = extra
def extra(*a, **k): return simple_(_extra(*a, **k))   # nobody in the film has a painted face any more
# ---- part two props
def rbox(b, M, hx, hy, hz, col): b.add([M @ Vector((x * hx, y * hy, z * hz)) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], H_(col))
def rubble(t, t0=0, n=40, w=2.6, h=1.4, y=.5, seed=1, cols=('#D8CFB0', '#B7AA88', '#C98E56', '#9A8E7A', '#F0E6C8'), dur=.9, x0=0):   # the ceiling comes down and stays down
    r = np.random.default_rng(seed); b = B()
    for i in range(n):
        x = r.uniform(-w, w); zt = max(.08, h * (1 - abs(x) / w) ** .8 * r.uniform(.15, 1)); yy = y + r.uniform(-.35, .5); d = r.uniform(0, dur); q = t - t0 - d; s = r.uniform(.10, .30); a = r.uniform(-1, 1, 3)
        if q < 0: continue
        z = max(zt, 4.2 - 7 * q * q); sp = max(0, .75 - q) * 3; rbox(b, A_(x0 + x, yy, z) @ RY(60 * a[0] + 90 * sp) @ RX(40 * a[1]) @ RZ(90 * a[2]), s * r.uniform(.8, 1.5), s * .6, s * r.uniform(.25, .7), cols[i % len(cols)])
    b.n and put_(b, 'rub%d' % seed, Matrix(), None, False)
def jarm(M, s=1.0): M = M @ SC(s); b = B(); P.limb(b, [Vector((0, 0, 0)), Vector((.04, -.02, -.42)), Vector((0, -.06, -.80))], [.105, .090, .075], 14); o = P.fuse(b, 'jrm', C.PM, '#5E6470', .008, 3); o.data.transform(M); palm(M @ A_(0, -.06, -.92) @ RX(180), .95, '#D8D2C6', None, .35)
def jhead(M, s=1.0): M = M @ SC(s); b = B(); ball(b, (0, 0, 0), .24, H_('#DDD7D0'), 26, (.92, .88, 1.25)); put_(b, 'jhd', M); b = B(); K.lathe(b, [(0, .36), (.20, .34), (.245, .24), (.24, .14), (0, .14)], H_('#4A4E5A'), 26); ball(b, (0, -.22, .15), .16, H_('#3A3E4A'), 18, (1.1, .8, .14)); put_(b, 'jcp', M)
def helmet(MM): b = B(); K.lathe(b, [(0, .40), (.18, .37), (.30, .26), (.345, .10), (.40, .08), (.40, .055), (0, .055)], H_('#F2C23A'), 28); put_(b, 'hlm', MM @ A_(0, .01, .07))
def tally(M, n, s=1.0, col='#6A4422'): [line(M, [(((i % 5) * .05 + (i // 5 % 9) * .32) * s, -(i // 45) * .24 * s), (((i % 5) * .05 + (i // 5 % 9) * .32 + .01) * s, (-(i // 45) * .24 + .17) * s)] if i % 5 < 4 else [(((i // 5 % 9) * .32 - .04) * s, (-(i // 45) * .24 + .03) * s), (((i // 5 % 9) * .32 + .21) * s, (-(i // 45) * .24 + .14) * s)], .013 * s, col) for i in range(n)]

PO['floor'] = dict(hL=(-.20, -.44, .46), hR=(.20, -.44, .46), pel=(0, .10, -.74), fL=(-.15, -.50, .085), fR=(.15, -.50, .085), fist=.3, lean=.10)   # on the carpet, knees up
def cracks(M, u=1.0, n=9, r=1.0, col='#5A4A30', w=.012, seed=3):   # broken like a windscreen: straight jagged pieces, side cracks
    rr = np.random.default_rng(seed)
    for a in np.linspace(0, 6.28, n + 1)[:-1] + rr.uniform(-.22, .22, n):
        L_ = rr.uniform(.55, 1.1) * r; m = 6; q = [(0, 0)]; b_ = a
        for j in range(1, m): b_ = a + rr.uniform(-.38, .38); d = L_ / (m - 1); q.append((q[-1][0] + d * math.cos(b_), q[-1][1] + d * math.sin(b_)))
        k = u * (m - 1); q_ = q[:int(k) + 1]; f = k - int(k)
        if int(k) < m - 1: q_ = q_ + [(q[int(k)][0] + f * (q[int(k) + 1][0] - q[int(k)][0]), q[int(k)][1] + f * (q[int(k) + 1][1] - q[int(k)][1]))]
        if u < .03: continue
        [line(M, [q_[i], q_[i + 1]], w * (1.25 - .9 * i / m), col) for i in range(len(q_) - 1)]
        for j in (2, 3):
            s_ = rr.choice([-1, 1]); e = a + s_ * rr.uniform(.6, 1.0); g = rr.uniform(.12, .26) * r
            if k > j + .3: line(M, [q[j], (q[j][0] + g * math.cos(e), q[j][1] + g * math.sin(e))], w * .7, col)
def badgew(M, s=1.0, back=0, n=99, name=0):   # brass badge, the name rubbed away by a thumb
    if name: return _badgew(M, s, 0)
    M = M @ SC(s); bx(M, (-.17, 0, -.075), (.17, .02, .075), '#C99A45', .015); tx('NIGHT STAFF', .034, '#4A3420', M @ A_(0, -.004, .045), 'timesbd'); tx('1961', .036, '#4A3420', M @ A_(0, -.004, -.052), 'timesbd'); r = np.random.default_rng(5)
    for i in range(26): x = r.uniform(-.105, .02); z = r.uniform(-.021, .019); line(M, [(x, z), (x + r.uniform(.03, .085), z + r.uniform(-.006, .006))], r.uniform(.0012, .0034), ('#DDB568', '#E9CB8A', '#A87C34')[i % 3])
    [line(M, [(x, -.010), (x + .002, .010 * k)], .0022, '#7A5A2E') for x, k in ((-.090, 1), (-.071, .2), (.082, .6))]
def storex(sh, **k):   # a furniture shop after closing time: covered sofas, lamps, price tags
    for x, c, a in ((-3.0, '#C9574E', 14), (2.9, '#4F9A74', -14)): sofa(A_(x, 2.9, 0) @ RZ(a), c)
    lamp_(A_(-1.55, 3.6, 0), 0, 1.5); lamp_(A_(4.35, 3.4, 0), 0, 1.6); chair(1.35, 3.7, 20); chair(-4.5, 3.4, -20, '#A8743E'); b = B(); K.lathe(b, [(0, 0), (1.35, .012), (1.3, .02), (0, .02)], H_('#8E4A5E'), 40, (0, 1.4, 0)); b.obj('rug', C.SET, False)
    [(signb(A_(x, 4.14, z), q, w, .46, .26, '#D8484E')) for x, z, q, w in ((-1.9, 2.75, 'SALE', 1.0), (2.3, 2.75, 'SOFAS', 1.2))]
wrap_('store', storex)

def broomh(M, s=1.0): b = B(); tube(b, [(0, 0, .22), (0, .10, 1.45)], .020, H_('#B9783E'), 9); box(b, (-.17, -.045, .20), (.17, .045, .26), H_('#8A4A32'), .01); put_(b, 'brm', M @ SC(s)); b = B(); [tube(b, [(x, y, .21), (x * 1.18, y * 1.3, 0)], [.020, .014], H_('#E8C46A'), 6) for x in np.linspace(-.155, .155, 11) for y in (-.03, .03)]; put_(b, 'brs', M @ SC(s))
broom = broomh   # the scanned broom was a thin line from a distance

# ---- the Janitor, creepier (user 2026-12-28): long neck, long arms, thin fingers, a face pressed under stretched skin, small wrong twitches.
# all of it fades out as he shrinks back into Walter
_jsp = dict(JANSP); JSKIN = '#CDC8C6'
NOJ = [0]   # 1 while his head is off
def twitch(t, seed=0): k = int(t * 12) % 23; return (0, .13, .10, -.05)[k - 9] if 9 <= k < 13 else 0   # a snap of the head, four drawings, every two seconds
def nohead_(MM, cap=1):   # the head itself: long, hollow where the eyes should be. MM = head space, radius RB
    b = B(); ball(b, (0, 0, 0), RB, np.ones(3), 56); v = np.concatenate(b.v); x, y, z = v.T; f = y < 0
    for cx, cz, rx, rz, d in ((-.112, .035, .075, .070, .085), (.112, .035, .075, .070, .085), (0, -.150, .085, .030, .035)): y = y + f * d * np.exp(-((x - cx) / rx) ** 2 - ((z - cz) / rz) ** 2)
    y = y - f * .030 * np.exp(-(x / .035) ** 2 - ((z + .035) / .07) ** 2); x = x * (1 - .20 * np.clip(-z / RB, 0, 1)); b.v = [np.stack([x, y, z], 1)]
    o = P.fuse(b, 'jh', C.PM, JSKIN, .010, 2); o.data.transform(MM)
    if NOJ[0]: return
    for i in (-1, 1): ov(MM @ A_(i * .112, 0, .030) @ RY(i * 8), .078, .086, '#8F849A', -.236); ov(MM @ A_(i * .108, 0, .040) @ RY(i * 8), .058, .066, '#54495F', -.246)
    if cap: b = B(); K.lathe(b, [(0, .33), (.22, .32), (.315, .22), (.318, .10)], H_('#464B58'), 28); [b.add([(.30 * math.cos(a), .29 * math.sin(a), .11) for a in Q] + [(.33 * math.cos(a), .50 * math.sin(a), .07) for a in Q], [(i, i + 1, 13 + i, 12 + i) for i in range(11)], H_('#343844')) for Q in (np.linspace(math.pi * 1.12, math.pi * 1.88, 12),)]; o = b.obj('jcap', C.PM); o.data.transform(MM)
_human = P.human
def human_j(sp, pose, at, yaw=0, *a, **k):
    cr = min(1, max(0, (sp['h'] - 2.0) / .6)) * (k.get('name') == 'jan') * (not pose.get('face_', 0)) if k.get('name') == 'jan' else 0
    if cr <= 0: return _human(sp, pose, at, yaw, *a, **k)
    sp = dict(sp, h=sp['h'] * (1 - .055 * cr), al=1 + .42 * cr, fing=1 + 1.0 * cr, hnd=1.36 + .42 * cr, bulk=.94, skin=JSKIN, glove='#D9CFB8'); t = C.t; pose = dict(pose); base = pose['head']
    for h, i in (('hL', -1), ('hR', 1)):
        q = pose.get(h, (i * .2, -.06, .85))
        if q[2] < .95 and abs(q[1]) < .2: pose[h] = (q[0] * 1.02, q[1] - .02, q[2] - .32 * cr)   # arms hang to the knees
    pose['tilt'] = pose.get('tilt', 0) + twitch(t) * cr; pose['nod'] = pose.get('nod', 0) + .04 * cr
    def head(h):
        U = h['HM'].translation; up = A_(0, -.045 * cr, .085 * cr); h['HM'] = up @ h['HM']; T_1 = h['HM'].translation; L_ = pose.get('lean', 0); pl = Vector((0, 0, .95)) + Vector(pose.get('pel', (0, 0, 0))); c0 = pl + Matrix.Rotation(L_, 4, 'X') @ Vector((0, 0, .41)); c1 = Vector((T_1.x, T_1.y + .02, T_1.z + .03))
        if not NOJ[0]: b = B(); P.limb(b, [c0, c0.lerp(c1, .5) + Vector((0, .012, 0)), c1], [.060, .041, .046], 14); o = P.fuse(b, 'jnk', C.PM, JSKIN, .008, 2); o.data.transform(h['W'])
        base(h)
    pose['head'] = head; r = _human(sp, pose, at, yaw, *a, **k); r['MM'] = pose.get('_MM'); return r
P.human = human_j
jhead = lambda M, s=1.0: nohead_(M @ SC(s * 1.12) @ Matrix.Diagonal((.80, .88, 1.22, 1)))
JCU = cam(0, 2.43, 1.22, 5)
# ---- guards are stick people too; the vault stays broken once he has come through it
def guard(i, x, y=0, yaw=0, pose='stand', mood='angry', **k): c = dict(CAST['GUARD']); c['badge'] = 0; c['sp'] = dict(c['sp'], top='#2A2E3E', legs='#22242E'); c['geo'] = None; c['pal'] = pal('#F6F4F8', EXC[(i * 3) % 8][1], h_short, .74); c['post'] = shades; return W(simple_(c), x, y, yaw, pose, mood, **k)
_cole1 = SETS['cole_']
def cole2(sh, ring_=0, open_=0):
    _cole1(sh, ring_=ring_)
    if not open_: return
    r_ = np.random.default_rng(4)
    b = B(); n = 48; cz = 1.75; cr = lambda R, y, dz=0: [(R * math.cos(2 * math.pi * i / n), y, cz + dz + R * math.sin(2 * math.pi * i / n)) for i in range(n)]; add = lambda P_, c: b.add(P_, [list(range(len(P_)))], H_(c))
    add(cr(1.36, 4.36), '#B08E36'); add([(-1.30, 4.355, cz - .38), (-.42, 4.355, cz - .30), (.42, 4.355, cz - .30), (1.30, 4.355, cz - .38), (.95, 4.355, cz - .95), (.5, 4.355, cz - 1.24), (-.5, 4.355, cz - 1.24), (-.95, 4.355, cz - .95)], '#7A5C2A'); add([(-.42, 4.35, cz - .30), (.42, 4.35, cz - .30), (.42, 4.35, cz + .52), (-.42, 4.35, cz + .52)], '#5A4420'); add([(-.95, 4.355, cz + .96), (-.42, 4.355, cz + .52), (.42, 4.355, cz + .52), (.95, 4.355, cz + .96), (.5, 4.355, cz + 1.24), (-.5, 4.355, cz + 1.24)], '#94845A')   # the yellow hall behind it
    put_(b, 'vho', Matrix(), toon('vflat', flat=True, haze=False), False, False); b = B(); A = np.cumsum(r_.uniform(.25, 1.0, 15)); A = A / A[-1] * 2 * math.pi
    for i in range(15): a0, a1 = A[i - 1] if i else 0, A[i]; am = a0 + (a1 - a0) * r_.uniform(.25, .75); q = 1.36 - r_.uniform(.05, .52); b.add([(1.44 * math.cos(a0), 4.33, cz + 1.44 * math.sin(a0)), (1.44 * math.cos(am), 4.33, cz + 1.44 * math.sin(am)), (1.44 * math.cos(a1), 4.33, cz + 1.44 * math.sin(a1)), (q * math.cos(am), 4.22, cz + q * math.sin(am))], [(0, 1, 3), (1, 2, 3)], H_(('#7E88A2', '#97A1B8', '#6A748E')[i % 3]))
    b.obj('vrm', C.SET, False)
SETS['cole_'] = cole2
def rods(M, L_, w, col): b = B(); [tube(b, [p, q], [w, w], H_(col), 8) for l_ in L_ for p, q in zip([Vector((a[0], 0, a[1])) for a in l_], [Vector((a[0], 0, a[1])) for a in l_[1:]])]; put_(b, 'rod', M)   # straight glass and brass edges
_boot1 = bootcase
def bootcase(M, s=1.0):
    M = M @ SC(s); bx(M, (-.34, -.28, 0), (.34, .28, .92), '#7E4A32', .02); bx(M, (-.36, -.30, .90), (.36, .30, .96), '#C9A54E', .01); boot(M @ A_(0, 0, .985) @ RZ(35), 1.35); rods(M @ A_(0, -.30, 0), [[(-.33, .96), (-.33, 1.56), (.33, 1.56), (.33, .96)]], .010, '#BFDCEB'); rods(M @ A_(0, .1, 0), [[(-.24, .96), (-.24, 1.64), (.42, 1.64), (.42, .96)]], .007, '#BFDCEB'); rods(M @ A_(0, -.32, 0), [[(-.26, 1.22), (-.10, 1.50)], [(-.20, 1.18), (-.08, 1.39)]], .006, '#FFFFFF')
SY = 28   # both shoes turned the same way: still dead straight next to each other, but you see they are shoes
def shoes(M, s=1.0, col='#E9E5E2', knot=1):   # a real sneaker: rubber toe cap, thick sole, tongue, crossed laces, open collar
    ip = lambda y, Y_, V_: float(np.interp(y, Y_, V_)); wd = lambda y: ip(y, (-.195, -.185, -.16, -.11, -.04, .04, .12, .165, .185), (.012, .034, .056, .070, .068, .058, .058, .050, .016)); tp = lambda y: ip(y, (-.195, -.18, -.14, -.09, -.03, .03, .07, .12, .175, .185), (.030, .050, .068, .080, .112, .150, .160, .164, .182, .165))
    Yn = np.linspace(-.195, .185, 44); na = 21; an = np.linspace(0, math.pi, na)
    def loft(Y_, g=0, z0=.03, top=None):
        b = B(); P_ = [((wd(y) + g) * math.copysign(abs(math.cos(a)) ** .62, math.cos(a)), y, z0 + ((top or tp(y) + g) - z0) * math.sin(a) ** .62) for y in Y_ for a in an]; k = len(Y_); F = [(i * na + j, (i + 1) * na + j, (i + 1) * na + j + 1, i * na + j + 1) for i in range(k - 1) for j in range(na - 1)] + [tuple(range(na)), tuple((k - 1) * na + j for j in reversed(range(na)))]; return b, P_, F
    white = col.upper() in ('#E9E5E2', '#FFFFFF', '#F2EEE6'); trim = '#3A66BE' if white else '#C9A06A'
    for i in (-1, 1):
        N = M @ A_(i * .118 * s, 0, 0) @ RZ(SY) @ SC(s)
        for Y_, g, c, nm in ((Yn, 0, col, 'sho'), (np.linspace(-.1955, -.118, 14), .004, '#FBF8F2' if white else '#6A5040', 'cap'), (np.linspace(.140, .186, 8), .004, trim, 'heel')): b, P_, F = loft(Y_, g); b.add(P_, F, H_(c)); put_(b, nm, N)
        b = B(); n = 40; q = [2 * math.pi * k / n for k in range(n)]; R_1 = [(math.copysign(1, math.cos(a)) * (wd(-.005 - .190 * math.sin(a)) + .012) * abs(math.cos(a)) ** .35, -.005 - .205 * math.sin(a)) for a in q]
        for z0, z1, c, g in ((-.002, .012, '#3A3A48', 1), (.012, .040, '#FFFDF8' if white else '#D8C4A8', 1), (.022, .029, trim, 1.012)): P_ = [(x * g, y * g, z) for z in (z0, z1) for x, y in R_1]; b.add(P_, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [tuple(range(n, 2 * n)), tuple(reversed(range(n)))], H_(c))
        put_(b, 'sol', N)
        b = B(); T_ = [(-.030, .148), (-.034, .205), (-.022, .222), (.022, .222), (.034, .205), (.030, .148)]; P_ = [(x, .030 + .10 * (z - .148) + d, z) for d in (0, .014) for x, z in T_]; m = len(T_); b.add(P_, [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(k, k + m, (k + 1) % m + m, (k + 1) % m) for k in range(m)], H_('#F6F2EC' if white else '#7A5A48')); put_(b, 'ton', N)
        b = B(); p = [(.043 * math.cos(a), .105 + .062 * math.sin(a), tp(.105 + .062 * math.sin(a)) + .004) for a in q]; b.add(p, [tuple(range(n))], H_('#2A2632')); put_(b, 'opn', N)
        for y in (-.075, -.040, -.005):
            b = B(); [tube(b, [Vector((x * d, y + .030 * (x + .036) / .072, tp(y + .030 * (x + .036) / .072) + .008 - abs(x) * .22)) for x in np.linspace(-.036, .036, 7)], .0062, H_('#FFFFFF' if white else '#F2EEE6'), 7) for d in (-1, 1)]; put_(b, 'lc', N)
        knot and lace(M @ A_((i * .115 + .012) * s, -.07 * s, .150 * s) @ SC(s) @ RX(-28), 1, .38)
def car(M, door=0, col='#5E9A8E'):   # a round little saloon: one soft silhouette, glass that follows it
    A = [(-1.72, .42), (-1.74, .62), (-1.66, .80), (-1.30, .90), (-.98, .95), (-.62, 1.33), (-.30, 1.45), (.25, 1.46), (.62, 1.38), (1.02, 1.02), (1.42, .96), (1.68, .84), (1.75, .62), (1.70, .42), (1.50, .30), (0, .27), (-1.50, .30)]
    P_0 = [Vector((x, 0, z)) for x, z in A]; n = len(P_0); pr = []
    for i in range(n):
        p0, p1, p2, p3 = (P_0[(i + k) % n] for k in (-1, 0, 1, 2))
        for j in range(5): u = j / 5; pr.append(.5 * ((2 * p1) + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3))
    m = len(pr); ce = Vector((0, 0, .72)); b = B(); V = []; F = []; loops = ((0, .90), (.03, .955), (.10, .99), (.2, 1), (1.3, 1), (1.4, .99), (1.47, .955), (1.5, .90))
    for y, k in loops: V += [tuple(ce + Vector(((p.x - ce.x) * (1 - (1 - k) * .45), 0, (p.z - ce.z) * k)) + Vector((0, y + .10 * max(0, p.z - .95), 0))) for p in pr]
    for l in range(len(loops) - 1): F += [(l * m + i, l * m + (i + 1) % m, (l + 1) * m + (i + 1) % m, (l + 1) * m + i) for i in range(m)]
    F += [tuple(range(m - 1, -1, -1)), tuple(range((len(loops) - 1) * m, len(loops) * m))]; b.add(V, F, H_(col)); put_(b, 'car', M)
    def pl(pts, c, y): b = B(); b.add([(x, y + .10 * max(0, z - .95), z) for x, z in pts], [tuple(range(len(pts)))], H_(c)); put_(b, 'cg', M, None, False)
    pl([(-.86, .97), (-.58, 1.24), (-.32, 1.34), (-.06, 1.35), (-.06, .97)], '#BFD6E0', -.012); pl([(.04, .97), (.04, 1.35), (.30, 1.35), (.56, 1.27), (.84, .97)], '#BFD6E0', -.012)
    pl([(-.60, .99), (-.36, 1.29), (-.24, 1.29), (-.48, .99)], '#E8F3F6', -.018); pl([(.30, .99), (.46, 1.27), (.54, 1.24), (.40, .99)], '#E8F3F6', -.018)
    lk = '#3A3040'; [line(M, q, .010, lk) for q in ([(-.90, -.02, .92), (-.90, -.02, .45), (-.80, -.02, .36)], [(-.01, -.02, .94), (-.01, -.02, .36)], [(.86, -.02, .92), (.80, -.02, .62)])]; [bx(M, (x, -.045, .82), (x + .15, -.005, .855), '#E6E2E6', .014) for x in (-.24, .56)]
    [bx(M, (min(s * 1.42, s * 1.80), -.04, .40), (max(s * 1.42, s * 1.80), 1.54, .50), '#D9D5DC', .04) for s in (-1, 1)]; ov(M @ A_(-1.58, -.022, .70), .075, .085, '#FFF0B0', 0); ov(M @ A_(1.60, -.022, .70), .050, .085, '#E0483E', 0)
    for x in (-1.08, 1.08):
        ov(M @ A_(x, -.020, .36), .37, .37, '#2A2432', 0); b = B(); tube(b, [(x, -.07, .29), (x, .16, .29)], .29, H_('#34323E'), 28); put_(b, 'whe', M); b = B(); tube(b, [(x, -.095, .29), (x, .02, .29)], .165, H_('#D2CED6'), 24); put_(b, 'whe', M); ov(M @ A_(x, -.10, .29), .055, .055, '#8E8A98', 0)
    door and bx(M @ A_(-.90, -.02, 0) @ RZ(-65 * door), (0, -.05, .36), (.90, .02, .93), col, .05)
def bedtop(yr, mood='sleep', t=0, col='#8A5E9E', cov=1.02, x=0, dogb=0, **k):   # lying on the carpet under one soft blanket, seen from above
    c = YOU(yr, x, 0, 0, dict(PO['stand'], hL=(-.18, -.14, 1.02), hR=(.18, -.14, 1.02)), mood, **k); n, m = 41, 46; b = B(); br = 1 + .02 * math.sin(t * 2.4); V = []; ys = lambda q, z: -.27 - .17 * br * math.exp(-(q / .27) ** 2) - .012 * math.sin(q * 15 + z * 5) * min(1, abs(q) * 4)
    for j in range(m):
        z = cov - 1.75 * j / (m - 1); d = cov - z
        for i in range(n): q = -1 + 2 * i / (n - 1); X = q * (.50 + .025 * math.sin(d * 7 + (1 if q > 0 else 0)) + .03 * d); V.append((x + X, ys(X, z) + (.05 if abs(q) > .97 else 0), z + (.018 * math.sin(X * 11) - .03 * X * X) * max(0, 1 - d) - .035 * (abs(q) ** 6)))
    F = lambda a, e: [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(a, e) for i in range(n - 1)]; b.add(V, F(0, 5), H_('#F2EEE6')); f2 = F(5, m - 1); b.f += [list(f) for f in f2]; b.c += [H_('#F2EEE6' if j_ // (n - 1) + 5 in (11, 12, 14) else col) for j_ in range(len(f2))]; put_(b, 'blk', Matrix(), C.PM)
    line(Matrix(), [(p[0], p[1] - .012, p[2]) for p in V[5 * n + 1:6 * n - 1:2]], .005)
    for x0, z0, dx, L_ in ((-.30, .30, .05, .30), (.33, .36, -.05, .34), (-.17, .70, .03, .26), (.12, .22, -.02, .16), (.24, .85, .03, .3), (-.36, .8, -.02, .3)): line(Matrix(), [(x + x0 + dx * u, ys(x0 + dx * u, cov - z0 - L_ * u) - .014, cov - z0 - L_ * u) for u in np.linspace(0, 1, 7)], .0045)
    return c
