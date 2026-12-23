"""Townsfolk kit: any number of original townspeople, plus petrify() (stone crawl shader) for statues and the turn-to-stone effect.
person(name, seed, **look) -> dict(j=joints, face=image node, hair=hair obj or None, objs=[meshes]).  hairdo styles: short, messy, bun, bob, long, bald.
Faces: a LOOK key in face.html (folk, mom, bro, mayor, granny ...). static_face(P, path) loads a fixed face png (lib/face_static.py makes them)."""
from kit import *
R = math.radians
SKINS = ('#f3c4a3', '#e8b48e', '#c98a62', '#8d5a3c', '#f6d2b8', '#b07650')
TOPS = ('#d9303a', '#2c6fb8', '#3f9a54', '#e8a23a', '#7a4fb0', '#1f8c86', '#c8486e', '#f2efe6', '#5a4a3a', '#e07a3a')
LEGS = ('#2c4270', '#3a2c24', '#4a4a52', '#6b5a44', '#1f2430', '#7a3a2a')
HAIRC = (('#2a1a10', '#6a3a1c'), ('#c8a060', '#f2dc9a'), ('#3a1630', '#b04a8a'), ('#0e1a2a', '#3a5a8a'), ('#6a1a14', '#c0402a'), ('#1a1210', '#3a2418'), ('#4a2a14', '#8a5a2c'), ('#8a5a1c', '#e0b050'), ('#5e1a0c', '#ff8a2b'), ('#9a9a9a', '#e6e6e6'), ('#14131d', '#3a3a4a'))


def hairdo(name, style, cols, parent, seed=0, n=None):
    if style == 'bald': return None
    r_ = random.Random(seed); un, g = r_.uniform, r_.gauss; sp = []; n = n or dict(short=420, messy=650, bun=520, bob=600, long=700, curly=1100, spiky=380, afro=1300, slick=520, ponytail=480, mohawk=260, buzz=0, wavy=750)[style]
    if n == 0: return cap(name+'cap', hair_mat(name+'bz', *cols), parent, (0, 0, HH/2-.02), lambda c: c.z > .3 or (c.y > -.28 and c.z > -.3))  # buzz cut: scalp shell only
    while len(sp) < n:
        v = Vector([un(-1, 1) for _ in range(3)]); v /= max(map(abs, v)); p = sup(v)
        if p.y < -HD*.34 and p.z < .44: continue  # keep the face clear
        if style == 'mohawk' and (abs(p.x) > .2 or p.z < .2): continue
        if p.z < (-.5 if style in ('long', 'bob') else -.2 if p.y > 0 else .05): continue
        up = p.z > .35
        if style == 'short': d = Vector((p.x*.9, p.y*.9+.3, .5 if up else -.6)); ln = un(.22, .34); gr = 1.4
        elif style == 'messy': d = Vector((p.x*1.2+.2, p.y*1.1, .6 if up else -.3))+Vector([g(0, .4) for _ in range(3)]); ln = un(.34, .52); gr = 1.6
        elif style == 'bun': d = Vector((p.x*.4, .9, .4 if up else -.3)); ln = un(.25, .4); gr = .8
        elif style == 'curly': d = Vector([g(0, 1) for _ in range(3)])+p*1.5; ln = un(.14, .24); gr = .4
        elif style == 'afro': d = p*1.0+Vector([g(0, .35) for _ in range(3)]); ln = un(.55, .8); gr = .15
        elif style == 'spiky': d = Vector((p.x*.7, p.y*.6, 1.3))+Vector([g(0, .25) for _ in range(3)]); ln = un(.4, .62); gr = .1
        elif style == 'slick': d = Vector((p.x*.3, 1, .15 if up else -.5)); ln = un(.45, .65); gr = .5
        elif style == 'ponytail': d = Vector((p.x*.3, .9, .2 if up else -.6)); ln = un(.3, .45); gr = .7
        elif style == 'mohawk': d = Vector((0, .25, 1.4))+Vector([g(0, .15) for _ in range(3)]); ln = un(.5, .8); gr = .05
        elif style == 'wavy': d = Vector((p.x*1.1, p.y*.7+.3, .1 if up else -1)); ln = un(.8, 1.3); gr = 1.6
        elif style == 'bob': d = Vector((p.x*1.1, p.y*.6+.2, -.1 if up else -1)); ln = un(.6, 1.0) if not up else un(.4, .6); gr = 2.2
        else: d = Vector((p.x*1.1, p.y*.7+.4, -.05 if up else -1)); ln = un(1.2, 1.9); gr = 1.2
        sp.append((p, d+Vector([g(0, .1) for _ in range(3)]), ln, un(.05, .09), gr, g(0, .4)))
    for i in range(0 if style in ('mohawk', 'slick', 'afro') else 70):  # fringe hides the hairline
        x = un(-.66, .66); p = sup(Vector((x/HW*2, -.86, .82))); sp.append((p, (x*.4+g(0, .2), -.7, -.3 if style in ('short', 'bun') else -.6), un(.28, .44), un(.04, .07), 1.8, g(0, .5)))
    hc = (0, 0, HH/2-.02); h = clumps(name, sp, hair_mat(name+'m', *cols), parent, hc)
    cap(name+'cap', mat(name+'capm', cols[0], .6), parent, hc, (lambda c: abs(c.x) < .3 and c.z > .2) if style == 'mohawk' else (lambda c: c.z > .45 or (c.y > -.28 and c.z > -.35)))
    if style == 'ponytail': tube(name+'pt', [(0, .75, 1.1), (0, 1.0, .7), (0, 1.1, .1), (0, 1.05, -.4)], .22, hair_mat(name+'ptm', *cols), parent, taper=.4)
    if style == 'bun': cyl(name+'bun', .45, .4, .55, hair_mat(name+'bm', *cols), (0, .35, 1.55), parent, (R(-35), 0, 0), 20)
    return h


def person(name, seed=0, skin=None, top=None, legs=None, shoe='#3a2a20', hair=None, hcol=None, scale=1, hat=None, coat=None, apron=None, glasses=False):
    """an original townsperson; every choice random from seed unless given"""
    r_ = random.Random(seed); skin = skin or r_.choice(SKINS); top = top or r_.choice(TOPS); legs = legs or r_.choice(LEGS)
    tm = mat(name+'_top', top, .8, bump=.4, bscale=90); lm = mat(name+'_leg', legs, .8, bump=.4, bscale=110); sm = mat(name+'_sh', shoe, .55)
    J = body(name, skin, tm, lm, sm, scale=scale); J['s'] = scale; _, face = head(name+'Head', skin, J['neck']); t = J['hips']
    rbox(name+'_belt', (2.06, 1.06, .2), mat(name+'_bt', '#2a1e18', .6), (0, 0, .14), t, .05)
    if coat: cm = mat(name+'_coat', coat, .75, bump=.5, bscale=60); rbox(name+'_coatb', (2.15, 1.12, 1.9), cm, (0, .02, .95), t, .1); rbox(name+'_coatt', (2.2, 1.18, 1.2), cm, (0, .02, -.45), t, .1)
    if apron: am = mat(name+'_apr', apron, .8); rbox(name+'_ap', (1.5, .1, 2.6), am, (0, -.53, .2), t, .04)
    style = hair or r_.choice(('short', 'messy', 'bun', 'bob', 'long', 'curly', 'afro', 'spiky', 'slick', 'ponytail', 'mohawk', 'buzz', 'wavy', 'bald'))
    hat = hat if (hat is not None or hair) else r_.choice((None,)*5+('beanie', 'cap', 'flat'))
    if hat in ('beanie', 'cap', 'flat') and not hair: style = r_.choice(('short', 'bob', 'long', 'buzz', 'ponytail', 'bald'))  # big hair would poke through a hat
    hcol = hcol or r_.choice(HAIRC)
    hr = hairdo(name+'_hair', style, hcol, J['neck'], seed)
    if hat == 'top':
        hm = mat(name+'_hat', '#1c1820', .4, coat=.3); cyl(name+'_hb', 1.15, 1.15, .1, hm, (0, 0, 1.42), J['neck'], seg=32); cyl(name+'_ht', .78, .82, 1.5, hm, (0, 0, 2.2), J['neck'], seg=32); cyl(name+'_hr', .83, .83, .25, mat(name+'_hrb', '#a01828', .5), (0, 0, 1.6), J['neck'], seg=32)
    if hat == 'beanie': bm_ = mat(name+'_bean', r_.choice(TOPS), .9, bump=.6, bscale=120); cyl(name+'_bn', .86, .7, .8, bm_, (0, .05, 1.5), J['neck'], seg=24, bev=.3); cyl(name+'_bnr', .9, .9, .28, bm_, (0, .05, 1.18), J['neck'], seg=24, bev=.1)
    if hat == 'cap': cm_ = mat(name+'_cap', r_.choice(TOPS), .7); cyl(name+'_cp', .84, .78, .45, cm_, (0, .05, 1.42), J['neck'], seg=24, bev=.2); rbox(name+'_cpb', (1.3, .9, .08), cm_, (0, -.95, 1.24), J['neck'], .04, (R(-8), 0, 0))
    if hat == 'flat': fm_ = mat(name+'_flat', r_.choice(('#4a3a2a', '#3a3a42', '#5a4a30')), .85, bump=.5, bscale=90); cyl(name+'_fl', .9, .82, .35, fm_, (0, -.1, 1.38), J['neck'], seg=24, bev=.15)
    glasses = glasses or (not hair and r_.random() < .15)
    if glasses: gm = mat(name+'_gl', '#1d1418', .3, .6); [tube(name+'_g', [(s*.42+.24*math.cos(a), -.72, .62+.2*math.sin(a)) for a in [i/14*6.283 for i in range(14)]], .03, gm, J['neck'], True) for s in (-1, 1)]
    objs = [o for o in bpy.data.objects if o.name.startswith(name)]
    return dict(j=J, face=face, hair=hr, objs=objs, name=name)


# ---- stone: every material of a person gets a copy that mixes to stone below a moving world height
STONE = dict(col='#a39d92', dark='#8a847a')  # close to town.stone_mat, so carved heads match statue bodies


def stone_bsdf(nt):
    """stone BSDF in node tree nt. If nt holds a face image (head material), its features are carved into the stone, so statues keep their expression."""
    L = nt.links.new; st = N(nt, 'ShaderNodeBsdfPrincipled'); tc = N(nt, 'ShaderNodeTexCoord'); nz = N(nt, 'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 8; L(tc.outputs['Object'], nz.inputs['Vector'])
    rp = N(nt, 'ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = lin(STONE['dark']); rp.color_ramp.elements[1].color = lin(STONE['col']); rp.color_ramp.elements[0].position = .35; rp.color_ramp.elements[1].position = .65; L(nz.outputs[0], rp.inputs[0]); st.inputs['Roughness'].default_value = .92
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .7; L(nz.outputs[0], bp.inputs['Height']); L(bp.outputs[0], st.inputs['Normal'])
    img = next((n for n in nt.nodes if n.type == 'TEX_IMAGE'), None)
    al = img and next((l.to_node for l in img.outputs[1].links if l.to_node.type == 'MATH'), None)
    if img is None or al is None: L(rp.outputs[0], st.inputs['Base Color']); return st
    bw = N(nt, 'ShaderNodeRGBToBW'); L(img.outputs[0], bw.inputs[0]); inv = N(nt, 'ShaderNodeMath', operation='SUBTRACT'); inv.inputs[0].default_value = 1; L(bw.outputs[0], inv.inputs[1])
    ft = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); L(inv.outputs[0], ft.inputs[0]); L(al.outputs[0], ft.inputs[1])  # 1 where the face has dark lines (eyes, brows, mouth)
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA'); ci = [i for i in mx.inputs if i.type == 'RGBA']; L(ft.outputs[0], mx.inputs[0]); L(rp.outputs[0], ci[0]); ci[1].default_value = lin('#2e2a26')
    L(next(o for o in mx.outputs if o.type == 'RGBA'), st.inputs['Base Color'])
    cb = N(nt, 'ShaderNodeBump'); cb.invert = True; cb.inputs['Strength'].default_value = .9; cb.inputs['Distance'].default_value = .05; L(ft.outputs[0], cb.inputs['Height']); L(bp.outputs[0], cb.inputs['Normal']); L(cb.outputs[0], st.inputs['Normal'])
    return st


def petrify(P, level=99, edge=.35):
    """turns P to stone below world z = level (set later with stone_level). Copies its materials, so others are not affected. The face stays, carved in stone."""
    lv = []
    for o in P['objs']:
        if o.type not in ('MESH', 'CURVE') or not o.data.materials: continue
        for i, m in enumerate(o.data.materials):
            if m is None: continue
            key = m.name+'_st'+P['name']; m2 = bpy.data.materials.get(key)
            if m2 is None:
                m2 = m.copy(); m2.name = key; nt = m2.node_tree; L = nt.links.new; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); src = out.inputs[0].links[0].from_socket
                st = stone_bsdf(nt); nz = next(n for n in nt.nodes if n.type == 'TEX_NOISE')
                g = N(nt, 'ShaderNodeNewGeometry'); sx = N(nt, 'ShaderNodeSeparateXYZ'); L(g.outputs['Position'], sx.inputs[0])
                v = N(nt, 'ShaderNodeValue', label='stone_level'); v.outputs[0].default_value = level
                ed = N(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); L(nz.outputs[0], ed.inputs[0]); ed.inputs[1].default_value = edge; L(v.outputs[0], ed.inputs[2])
                lt = N(nt, 'ShaderNodeMath', operation='LESS_THAN'); L(sx.outputs[2], lt.inputs[0]); L(ed.outputs[0], lt.inputs[1])
                ms = N(nt, 'ShaderNodeMixShader'); L(lt.outputs[0], ms.inputs[0]); L(src, ms.inputs[1]); L(st.outputs[0], ms.inputs[2]); L(ms.outputs[0], out.inputs[0])
            o.data.materials[i] = m2; lv.append(next(n for n in m2.node_tree.nodes if n.label == 'stone_level'))
    P['stone'] = lv; return P


def stone_all(P, m=None):
    """cheap statue: one shared stone material, except the head, which gets its own copy with the face carved in (expression stays)."""
    import town; m = m or town.stone_mat
    for o in P['objs']:
        if o.type not in ('MESH', 'CURVE') or not o.data.materials: continue
        face = next((x for x in o.data.materials if x and x.use_nodes and any(n.type == 'TEX_IMAGE' for n in x.node_tree.nodes)), None)
        if face:
            f2 = face.copy(); f2.name = face.name+'_stone'; nt = f2.node_tree; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); nt.links.new(stone_bsdf(nt).outputs[0], out.inputs[0])
            o.data.materials.clear(); o.data.materials.append(f2); P['face'] = next(n for n in nt.nodes if n.type == 'TEX_IMAGE')  # static_face() now sets the carved expression
        else: o.data.materials.clear(); o.data.materials.append(m)


def stone_level(P, z):
    """world height below which P is stone: -1 = flesh, 99 = all stone"""
    for n in P.get('stone', []): n.outputs[0].default_value = z


def static_face(P, png):
    im = bpy.data.images.load(png, check_existing=True)
    if P['face'].image != im: P['face'].image = im  # same image again would recompile the shader every frame (EEVEE leak, crash)
