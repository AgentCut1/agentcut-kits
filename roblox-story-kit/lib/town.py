"""Set: TOWN at golden hour, reusable for every Oddblock town story (ep05 bricks, ep06 stone tag).
Layout (1 unit ~ a character is 5.4 tall): cobbled square centred on (0,0), fountain at origin, 4 rows of shop-houses facing the square
(north row y=+30, south y=-30, east x=+30, west x=-30, streets between), clock tower north (0,44) with a rule plaque on its base,
town wall + gate far west (x=-80), sun disk beyond the wall, crooked tower skyline all around.
API: house() grow() HOUSES, clock(h,m,s), sun_gap(g), gate(u), stone_mat, plaster(col), FH (floor height)."""
from kit import *
S = bpy.context.scene; R = math.radians; HIDE = .0001; rnd = random.Random(7); FH = 6.5
PH = D+'/ph/'


def texmat(name, folder, tint='#ffffff', scale=.15, rough=.8, bump=.5, k=1.):
    """Poly Haven texture on object coords, tinted (multiply)"""
    m = mat(name, tint, rough); nt = m.node_tree; L = nt.links.new; b = bsdf(m)
    tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale,)*3; L(tc.outputs['Object'], mp.inputs[0])
    im = N(nt, 'ShaderNodeTexImage', projection='BOX'); im.projection_blend = .3; im.image = bpy.data.images.load(PH+folder+'/diff.jpg'); L(mp.outputs[0], im.inputs[0])
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs[0].default_value = k; q = [i for i in mx.inputs if i.type == 'RGBA']
    q[0].default_value = lin(tint); L(im.outputs[0], q[1]); L(next(o for o in mx.outputs if o.type == 'RGBA'), b.inputs['Base Color'])
    if bump:
        bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05; L(im.outputs[0], bp.inputs['Height']); L(bp.outputs[0], b.inputs['Normal'])
    return m


_PL = {}


def plaster(col):
    if col not in _PL: _PL[col] = texmat('plaster'+col, 'clay_plaster', col, .12, .85, .25, .45)
    return _PL[col]


cob = texmat('cobble', 'cobblestone_square', '#e8c49a', .09, .8, .8, .8)
roofm = [texmat('roof'+c, 'clay_roof_tiles', c, .18, .7, .6, .8) for c in ('#ffffff', '#9fd0c8', '#c9b0ff', '#ffd08a')]
stone_mat = mat('stone', '#9a948a', .9, bump=1.2, bscale=14)
wood = mat('twood', '#6b3f24', .75, bump=.6, bscale=7); woodD = mat('twoodD', '#3a2216', .7, bump=.4); glass = mat('win', '#ffbf63', .3, emit=2.6)
iron = mat('iron', '#1d1a1e', .45, .8); trim = mat('trim', '#f3e6cf', .6)
glassD = mat('winD', '#2c3a4a', .06, coat=1, emit=.08); quoin = mat('quoin', '#d8cbb4', .8, bump=.8, bscale=20)
curt = [mat('curt'+c, c, .9, bump=.3, bscale=40) for c in ('#f2efe6', '#e8c4b8', '#c8d8e8', '#f0e0a0', '#d0b8e0')]
FLOWER = [mat('flw'+c, c, .6) for c in ('#e8384f', '#ffb02a', '#f5f0f0', '#c84ab0', '#4aa04a')]
AWN = [mat('awn'+c, c, .8, bump=.2) for c in ('#d9303a', '#1f8c86', '#e8a23a', '#5a5fc8', '#3f9a54')]
WALLC = ('#f2d7b0', '#f0c0a8', '#cfe0c8', '#f5e3a8', '#e6c2d6', '#bcd6e6', '#f2b38a', '#e9e0d0')

# ---- ground, square ring, fountain
rbox('ground', (700, 700, 1), cob, (0, 0, -.5), bev=0)
tube('kerb', [(math.cos(a)*17, math.sin(a)*17, .06) for a in [i/48*2*math.pi for i in range(48)]], .22, trim, None, True)
cyl('basin', 4.6, 4.6, 1.3, stone_mat, (0, 0, .65), seg=40); cyl('water', 4.15, 4.15, .1, mat('wat', '#3f9fd0', .05, emit=.15, coat=1), (0, 0, 1.15), seg=40)
cyl('col', .7, .55, 4, stone_mat, (0, 0, 2.6), seg=20); cyl('bowl', .4, 2, .9, stone_mat, (0, 0, 4.8), seg=30); cyl('tip', .35, .1, 1.4, stone_mat, (0, 0, 5.9), seg=16)


# ---- houses
def house(name, x, y, deg, floors, w=11, d=10, col=None, roof=0, lean=0., shop=True, seed=0, maxf=None):
    """a shop-house; front faces -Y before rotation (deg 0 faces -Y, 90 faces +X). Returns dict root/floors/roof/n/lean.
    floors are empties at the floor's bottom, so scaling z grows the house upward."""
    r_ = random.Random(seed); col = col or r_.choice(WALLC); pm = plaster(col); root = empty(name, (x, y, 0)); root.rotation_euler = (0, 0, R(deg)); F = []
    sh = r_.choice(AWN)
    for i in range(maxf or floors):
        dx = lean*i*i*.12+(r_.uniform(-.25, .25) if lean else 0); f = empty(f'{name}_f{i}', (dx, 0, i*FH), root)
        if lean: f.rotation_euler = (0, 0, R(r_.uniform(-2.5, 2.5)))
        rbox(f'{name}_b{i}', (w, d, FH), pm, (0, 0, FH/2), f, .08); rbox(f'{name}_l{i}', (w+.5, d+.5, .35), trim, (0, 0, .1), f, .06)
        if i == 0 and shop:
            rbox(f'{name}_door', (2.4, .4, 4.4), wood, (-w*.22, -d/2, 2.2), f, .08); rbox(f'{name}_shw', (w*.38, .3, 2.6), glass, (w*.2, -d/2, 2.6), f, .04)
            aw = rbox(f'{name}_awn', (w*.9, 2.2, .25), sh, (0, -d/2-1, 5.1), f, .05); aw.rotation_euler = (R(-16), 0, 0)
        else:
            for sx in (-.27, .27):
                x0, z0, y0 = w*sx, FH*.5, -d/2
                rbox(f'{name}_w{i}{sx}', (1.9, .3, 2.7), glassD, (x0, y0, z0), f, .02)  # dark reflective pane
                for cx in (-.62, .62): rbox('curt', (.62, .05, 2.5), curt[(seed+i) % len(curt)], (x0+cx, y0-.17, z0), f, .02)  # curtains behind the glass
                rbox('mulv', (.12, .12, 2.7), woodD, (x0, y0-.22, z0), f, .02); rbox('mulh', (1.9, .12, .12), woodD, (x0, y0-.22, z0+.3), f, .02)
                for fx_ in (-1.0, 1.0): rbox('fside', (.2, .45, 3.0), woodD, (x0+fx_, y0-.1, z0), f, .03)
                rbox('lintel', (2.7, .5, .4), trim, (x0, y0-.12, z0+1.65), f, .05); rbox('sill', (2.5, .65, .22), trim, (x0, y0-.22, z0-1.45), f, .04)
                for k in (-1, 1):
                    rbox('shut', (.9, .14, 2.8), sh, (x0+k*1.55, y0-.12, z0), f, .04)
                    for j in range(6): rbox('slat', (.82, .05, .06), woodD, (x0+k*1.55, y0-.2, z0-1.1+j*.45), f, 0)
                if r_.random() < .45:  # flower box
                    rbox('fbox', (2.1, .6, .5), woodD, (x0, y0-.55, z0-1.75), f, .05)
                    for j in range(7): cyl('flw', .17, .17, .25, FLOWER[r_.randrange(len(FLOWER))], (x0-.85+j*.28, y0-.55+r_.uniform(-.12, .12), z0-1.4+r_.uniform(0, .15)), f, seg=8, bev=.08)
            if r_.random() < .22:  # balcony in the middle
                rbox('balc', (2.6, 1.4, .25), trim, (0, -d/2-.7, .3), f, .05); rbox('balr', (2.6, .08, .08), iron, (0, -d/2-1.35, 1.55), f, 0)
                for j in range(9): rbox('balp', (.06, .06, 1.25), iron, (-1.25+j*.31, -d/2-1.35, .9), f, 0)
                rbox('bdoor', (1.5, .25, 3.4), glassD, (0, -d/2, 2.0), f, .03); rbox('bdf', (1.8, .3, 3.7), woodD, (0, -d/2+.05, 2.0), f, .04)
        for sx in (-1, 1):  # one window on each side wall, so oblique views are not blank card
            rbox('sw', (.3, 1.6, 2.4), glassD, (sx*w/2, 0, FH*.5), f, .02); rbox('swf', (.4, 2.0, .3), trim, (sx*(w/2+.1), 0, FH*.5-1.3), f, .04); rbox('swl', (.45, 2.1, .35), trim, (sx*(w/2+.1), 0, FH*.5+1.4), f, .04)
        for cx in (-1, 1):  # corner stones, alternating
            for j in range(3): rbox('quoin', (.9 if j % 2 else .6, .7, FH/3-.12), quoin, (cx*(w/2-.15+(.1 if j % 2 else 0)), -d/2-.05, FH/6+j*FH/3), f, .06)
        if i == 0 and shop:
            rbox(f'{name}_sign', (w*.5, .25, .9), AWN[(seed+2) % len(AWN)], (w*.15, -d/2-.35, 5.9), f, .06); rbox('signb', (w*.5+.3, .2, 1.1), woodD, (w*.15, -d/2-.15, 5.9), f, .06)
            cyl('lamp', .2, .28, .55, glass, (-w*.42, -d/2-.45, 4.6), f, seg=12, bev=.05); rbox('lampa', (.08, .5, .08), iron, (-w*.42, -d/2-.2, 4.95), f, 0)
    rf = empty(name+'_roof', (0, 0, floors*FH), root); p = cyl(name+'_rp', w*.74, .05, 4.6, roofm[roof % 4], (0, 0, 2.3), rf, (0, 0, R(45)), 4, 0); p.scale = (1, d/w, 1)
    cyl(name+'_ch', .6, .6, 3, woodD, (w*.25, d*.15, 3), rf, seg=8); rbox(name+'_corn', (w+.9, d+.9, .55), trim, (0, 0, .05), rf, .1); rbox(name+'_corn2', (w+.5, d+.5, .3), quoin, (0, 0, -.3), rf, .05)
    H = dict(root=root, floors=sorted([o for o in root.children if o.name.startswith(name+'_f')], key=lambda o: o.location.z), roof=rf, lean=lean, n=floors, w=w, d=d)
    grow(H, floors); return H


def grow(H, n):
    """show n floors (fractions grow the top floor upward); roof sits on top"""
    for i, f in enumerate(H['floors']):
        q = max(0, min(1, n-i)); f.scale = (1, 1, max(q, HIDE)) if q > 0 else (HIDE,)*3
    top = H['floors'][min(len(H['floors'])-1, max(0, math.ceil(n)-1))]; H['roof'].location = (top.location.x, 0, n*FH); H['n'] = n


HOUSES = []
for row, (ax, ay, deg) in enumerate(((0, 30, 0), (0, -30, 180), (30, 0, -90), (-30, 0, 90))):
    for k, off in enumerate((-27, -15, 15, 27)):
        x, y = (off, ay) if ax == 0 else (ax, off)
        HOUSES.append(house(f'h{row}{k}', x, y, deg, rnd.choice((2, 3, 3, 4)), rnd.uniform(10.5, 12), 10, roof=rnd.randrange(4), seed=row*10+k))

# ---- clock tower (north, behind the square's north street) + rule plaque on its base
ct = empty('ctower', (0, 44, 0)); rbox('ct_b', (9, 9, 40), plaster('#e9dcc6'), (0, 0, 20), ct, .1)
for z in (8, 20, 30.5): rbox('ct_l', (9.6, 9.6, .6), trim, (0, 0, z), ct, .08)
cyl('ct_sp', 7.2, .1, 11, roofm[1], (0, 0, 45.5), ct, (0, 0, R(45)), 4, 0)
card('ct_face', 7, 7, img_mat('clockf', D+'/tex/clock.png', .5, emit=.35, alpha=True), (0, -4.56, 35), ct)
cyl('ct_rim', 3.75, 3.75, .3, mat('brass', '#c99b45', .3, 1), (0, -4.42, 35), ct, (R(90), 0, 0), 48, 0)
HANDS = {}
for nm, ln, wd in (('h', 1.9, .32), ('m', 2.8, .22), ('s', 3.0, .08)):
    pv = empty('hand_'+nm, (0, -4.75-.05*len(HANDS), 35), ct); rbox('hd_'+nm, (wd, .08, ln), iron if nm != 's' else mat('red', '#c8202a', .5), (0, 0, ln*.4), pv, .02); HANDS[nm] = pv
plq = card('plaque', 6.4, 3.2, img_mat('plq', D+'/tex/rule_plaque.png', .8), (0, -4.62, 5.2), ct)


def clock(h, m=0, s=0):
    t = h % 12+m/60+s/3600; HANDS['h'].rotation_euler = (0, R(t*30), 0); HANDS['m'].rotation_euler = (0, R((m+s/60)*6), 0); HANDS['s'].rotation_euler = (0, R(s*6), 0)


clock(5, 40)

# ---- town wall + gate (west, x=-80) and the sun beyond it
WALLX, WALLZ = -80, 15
for y0, y1 in ((-160, -9), (9, 160)):
    rbox('twall', (5, y1-y0, WALLZ), stone_mat, (WALLX, (y0+y1)/2, WALLZ/2), bev=.1)
    for yy in range(int(y0)+2, int(y1), 5): rbox('cren', (5.4, 2.4, 2), stone_mat, (WALLX, yy, WALLZ+1), bev=.1)
for s in (-1, 1): rbox('gtw', (10, 8, WALLZ+9), stone_mat, (WALLX, s*13, (WALLZ+9)/2), bev=.15); cyl('gtr', 7, .1, 6, roofm[0], (WALLX, s*13, WALLZ+12), None, (0, 0, R(45)), 4, 0)
rbox('arch', (6, 18, 5), stone_mat, (WALLX, 0, WALLZ-1.5), bev=.15)
GATE = []
for s in (-1, 1):
    pv = empty('gate'+str(s), (WALLX+1, s*9, 0)); rbox('gd', (1, 9, WALLZ-4), wood, (0, -s*4.5, (WALLZ-4)/2), pv, .12)
    for z in (2.5, 6, 9.5): rbox('gb', (1.3, 9, .5), iron, (-.1, -s*4.5, z), pv, .04)
    GATE.append((pv, s))


def gate(u):
    """0 = closed, 1 = open (doors swing in toward the town)"""
    for pv, s in GATE: pv.rotation_euler = (0, 0, R(-s*100*ease(u)))


sunm = mat('sundisk', '#ffd27a', .5, emit=18); SUN = cyl('sun_disk', 9, 9, .2, sunm, (-320, 0, 60), None, (0, R(90), 0), 48, 0)


def sun_gap(g, eye=(0, 0, 5)):
    """g = gap between the sun's bottom and the wall top, in sun diameters, seen from eye"""
    k = (SUN.location.x-eye[0])/(WALLX-eye[0]); top = eye[2]+(WALLZ+2-eye[2])*k; SUN.location.z = top+9+g*18


sun_gap(2)

# ---- crooked tower skyline
def far_mat(i, base):
    m = mat(f'far{i}', base, .85); nt = m.node_tree; L = nt.links.new; b = bsdf(m); g = N(nt, 'ShaderNodeNewGeometry'); s = N(nt, 'ShaderNodeSeparateXYZ'); L(g.outputs['Position'], s.inputs[0])
    ad = N(nt, 'ShaderNodeMath', operation='ADD'); L(s.outputs[0], ad.inputs[0]); L(s.outputs[1], ad.inputs[1]); cb = N(nt, 'ShaderNodeCombineXYZ'); L(ad.outputs[0], cb.inputs[0]); L(s.outputs[2], cb.inputs[1])
    br = N(nt, 'ShaderNodeTexBrick', offset=0, squash=1); L(cb.outputs[0], br.inputs['Vector'])
    for k, v in (('Scale', .3), ('Mortar Size', .55), ('Mortar Smooth', 0), ('Brick Width', 1.6), ('Row Height', 2.2)): br.inputs[k].default_value = v
    for k, v in (('Color1', '#ffbf63'), ('Color2', '#2e3a48'), ('Mortar', '#000000')): br.inputs[k].default_value = lin(v)  # some windows lit, most dark glass
    mk = N(nt, 'ShaderNodeMath', operation='GREATER_THAN'); L(br.outputs['Fac'], mk.inputs[0]); mk.inputs[1].default_value = .5
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA'); q = [k for k in mx.inputs if k.type == 'RGBA']; L(mk.outputs[0], mx.inputs[0]); q[0].default_value = lin(base); L(br.outputs['Color'], q[1])
    L(next(o for o in mx.outputs if o.type == 'RGBA'), b.inputs['Base Color']); L(br.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0
    ie = N(nt, 'ShaderNodeMath', operation='SUBTRACT'); ie.inputs[0].default_value = 1; L(mk.outputs[0], ie.inputs[1]); em = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(ie.outputs[0], em.inputs[0]); em.inputs[1].default_value = .55; L(em.outputs[0], b.inputs['Emission Strength'])
    cd = N(nt, 'ShaderNodeCameraData'); mr = N(nt, 'ShaderNodeMapRange'); L(cd.outputs['View Distance'], mr.inputs[0]); mr.inputs[1].default_value = 40; mr.inputs[2].default_value = 240; mr.inputs[4].default_value = .75
    hz = N(nt, 'ShaderNodeEmission'); hz.inputs[0].default_value = lin('#f3b49a'); hz.inputs[1].default_value = 1; ms = N(nt, 'ShaderNodeMixShader'); out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    L(mr.outputs[0], ms.inputs[0]); L(b.outputs[0], ms.inputs[1]); L(hz.outputs[0], ms.inputs[2]); L(ms.outputs[0], out.inputs[0])
    return m


FAR = [far_mat(i, c) for i, c in enumerate(('#f6dcb8', '#f0c4ac', '#d6dde6', '#ecd0dc'))]
SKY_T = []
for i in range(95):
    a = rnd.uniform(0, 2*math.pi); r = rnd.uniform(52, 150)
    if abs(math.cos(a)) > .93 and math.cos(a) < 0 and r > 70: continue  # keep the sun's window over the west wall open
    x, y = math.cos(a)*r, math.sin(a)*r; n = rnd.randint(3, 6)+int(r > 90)*rnd.randint(0, 5)+(rnd.random() < .15)*8; w = rnd.uniform(9, 14); z = 0; ox = 0
    t = empty('sk', (x, y, 0)); t.rotation_euler = (0, 0, rnd.uniform(0, 6.28)); m = FAR[i % 4]
    for k in range(n):
        ox += rnd.uniform(-.8, .8); hh = rnd.uniform(5, 8); seg = rbox('sks', (w*rnd.uniform(.85, 1.05), w*rnd.uniform(.85, 1.05), hh), m, (ox, 0, z+hh/2), t, 0); seg.rotation_euler = (0, 0, R(rnd.uniform(-6, 6))); z += hh; ld = rbox('skl', (seg.dimensions.x+.6, seg.dimensions.y+.6, .4), trim, (ox, 0, z), t, 0); ld.rotation_euler = seg.rotation_euler  # ledge per floor block
    cyl('skr', w*.78, .1, 5, roofm[i % 4], (ox, 0, z+2.5), t, (0, 0, R(45)), 4, 0); SKY_T.append(t)

# ---- props round the square
for n, l, z, s in (('street_lamp_02', (12, -12, 0), 45, 2.2), ('street_lamp_02', (-12, 12, 0), 225, 2.2), ('street_lamp_02', (12, 12, 0), 135, 2.2), ('street_lamp_02', (-12, -12, 0), -45, 2.2),
                   ('wooden_barrels_01', (21, -22, 0), 20, 3), ('wooden_crate_01', (-22, 21, 0), 10, 3.4), ('wooden_crate_01', (-20.5, 22.5, 0), 40, 3.4), ('planter_box_01', (20, 21, 0), 0, 3),
                   ('painted_wooden_bench', (0, -14, 0), 0, 3.2), ('painted_wooden_bench', (14, 0, 0), 90, 3.2), ('island_tree_02', (-22, -22, 0), 0, 2.2), ('island_tree_02', (22, 22, 0), 90, 2)):
    ph_model(n, l, R(z), s)
bulb = mat('tbulb', '#ffd27a', .4, emit=9); wire = mat('twire', '#1a1420', .6)
for x0, y0, x1, y1 in ((-24, 25, 24, -25), (-24, -25, 24, 25), (-25, 0, 25, 0)):
    q = [(x0+(x1-x0)*u, y0+(y1-y0)*u, 15-3*math.sin(math.pi*u)) for u in [i/40 for i in range(41)]]; tube('twr', q, .04, wire)
    for k in q[1::2]: cyl('tb', .16, .08, .3, bulb, (k[0], k[1], k[2]-.2), seg=10)

# ---- sky + light: HDRI lights, the camera sees a painted golden-hour gradient with clouds
w = bpy.data.worlds.new('townw'); S.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); L = nt.links.new
env = N(nt, 'ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(PH+'cedar_bridge_sunset_2/cedar_bridge_sunset_2.hdr'); bgE = N(nt, 'ShaderNodeBackground'); bgE.inputs[1].default_value = 1.25; L(env.outputs[0], bgE.inputs[0])
tc = N(nt, 'ShaderNodeTexCoord'); sx = N(nt, 'ShaderNodeSeparateXYZ'); RAMP = N(nt, 'ShaderNodeValToRGB'); L(tc.outputs['Generated'], sx.inputs[0]); L(sx.outputs[2], RAMP.inputs[0]); e = RAMP.color_ramp.elements
e[0].position = .02; e[0].color = lin('#ffc98a'); e[1].position = .6; e[1].color = lin('#6f7fd0')
for p, c in ((.12, '#ffa98a'), (.3, '#d58fb8')): e.new(p).color = lin(c)
mpS = N(nt, 'ShaderNodeMapping'); mpS.inputs['Scale'].default_value = (2.2, 2.2, 7); nz = N(nt, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 6; cr = N(nt, 'ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .5; cr.color_ramp.elements[1].position = .74
mxS = N(nt, 'ShaderNodeMix', data_type='RGBA'); ci = [i for i in mxS.inputs if i.type == 'RGBA']; L(tc.outputs['Generated'], mpS.inputs[0]); L(mpS.outputs[0], nz.inputs['Vector']); L(nz.outputs[0], cr.inputs[0]); L(cr.outputs[0], mxS.inputs[0]); L(RAMP.outputs[0], ci[0]); ci[1].default_value = lin('#ffe0bf')
bgS = N(nt, 'ShaderNodeBackground'); L(next(o for o in mxS.outputs if o.type == 'RGBA'), bgS.inputs[0]); lp = N(nt, 'ShaderNodeLightPath'); ms = N(nt, 'ShaderNodeMixShader')
L(lp.outputs[0], ms.inputs[0]); L(bgE.outputs[0], ms.inputs[1]); L(bgS.outputs[0], ms.inputs[2]); L(ms.outputs[0], N(nt, 'ShaderNodeOutputWorld').inputs[0])
sd = bpy.data.lights.new('sun', 'SUN'); sd.energy = 5.5; sd.color = lin('#ffb46e')[:3]; sd.angle = R(2); SUNL = bpy.data.objects.new('sun', sd); COL.objects.link(SUNL)
SUNL.rotation_euler = (-Vector((-300, 40, 70))).to_track_quat('-Z', 'Y').to_euler()  # low sun from the west, long shadows across the square
