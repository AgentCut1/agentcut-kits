"""Set: city rooftop at sunset (Lucky Noodles sign, water tank, string lights, plants, skyline) and its HDRI + sun light. 30 x 22 units: keep cameras inside y -10..10, x -14..14."""
from kit import *
from cast import gold, dark, white, plumD
S = bpy.context.scene; R = math.radians; random.seed(13)
# ---- SET: rooftop at sunset
fl = mat('floor', '#c9a58f', .85); nt = fl.node_tree; P = D+'/ph/concrete_floor_worn_001/'; tc = N(nt, 'ShaderNodeTexCoord'); mp = N(nt, 'ShaderNodeMapping')
mp.inputs['Scale'].default_value = (.16,)*3; nt.links.new(tc.outputs['Object'], mp.inputs[0])
im = N(nt, 'ShaderNodeTexImage'); im.image = bpy.data.images.load(P+'diff.jpg'); nt.links.new(mp.outputs[0], im.inputs[0])
mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs[0].default_value = 1; q = [k for k in mx.inputs if k.type == 'RGBA']
nt.links.new(im.outputs[0], q[0]); q[1].default_value = (1.7, 1.15, 1.2, 1); nt.links.new(next(o for o in mx.outputs if o.type == 'RGBA'), bsdf(fl).inputs['Base Color'])
rbox('floor', (30, 22, 1), fl, (0, 0, -.5), bev=0); brick = mat('brick', '#b5563f', .85, bump=.6, bscale=8); cop = mat('cop', '#e9d3b8', .7)
for x, y, a, b in ((0, 10.6, 30, .6), (0, -10.6, 30, .6), (14.7, 0, .6, 22), (-14.7, 0, .6, 22)):
    rbox('wall', (a, b, 2), brick, (x, y, 1), bev=.03); rbox('cope', (a+.3, b+.3, .28), cop, (x, y, 2.1), bev=.06)
ln = mat('line', '#ffcf3f', .6)
for x in (-5, 5): tube('ring', [(x+math.cos(a)*2.3, math.sin(a)*2.3, .01) for a in [i/24*2*math.pi for i in range(24)]], .05, ln, None, True)
for n, l, z, s in (('exterior_aircon_unit', (12.4, 4.5, 0), -90, 3), ('exterior_aircon_unit', (12.4, -4.6, 0), -90, 3), ('potted_plant_01', (-12.8, 3.4, 0), 40, 3.2), ('potted_plant_01', (-12.8, -4.2, 0), 10, 3.2),
                   ('plastic_crate_01', (11.2, 7.6, 0), 20, 3.6), ('plastic_crate_01', (-11.5, 7, 0), 70, 3.6), ('street_lamp_01', (-13, 7.6, 0), 0, 1.6), ('street_lamp_01', (13, -7.6, 0), 180, 1.6)): ph_model(n, l, R(z), s)
card('sign', 9, 3.15, img_mat('sign', D+'/tex/sign.png', .5, emit=1.6), (-14.2, 0, 6.1), rot=(0, 0, R(90))); rbox('signb', (.4, 9.4, 3.5), dark, (-14.5, 0, 6.1))
for y in (-3.6, 3.6): rbox('post', (.3, .3, 5), dark, (-14.6, y, 2.5))
wood = mat('wood', '#8c4f30', .8, bump=.8, bscale=6); cyl('tank', 2.5, 2.5, 4.2, wood, (19, 2.5, 8), seg=40); cyl('roof', 2.9, .1, 2, mat('roof', '#3d6f78', .6), (19, 2.5, 11.1), seg=40)
for a in range(3): tube('hoop', [(19+math.cos(i/16*6.283)*2.52, 2.5+math.sin(i/16*6.283)*2.52, 6.6+a*1.3) for i in range(16)], .07, dark, None, True)
for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)): rbox('tl', (.3, .3, 8), dark, (19+a*1.7, 2.5+b*1.7, 3))
bulb = mat('bulb', '#ffd27a', .4, emit=9); wire = mat('wire', '#1a1420', .6)
for x0, y0, x1, y1 in ((-14, 10, 14, 7), (-14, -10, 14, -8), (-14, 4, -14, -10), (14, 8, 14, -9)):
    q = [(x0+(x1-x0)*u, y0+(y1-y0)*u, 7.6-1.5*math.sin(math.pi*((u*3) % 1))) for u in [i/30 for i in range(31)]]; tube('wr', q, .03, wire)
    for k in q[1::2]: cyl('b', .13, .07, .26, bulb, (k[0], k[1], k[2]-.16), seg=12)


def city_mat(i, base, haze):
    """window grid from world position; fades to haze with distance"""
    m = mat(f'city{i}', base, .8); nt = m.node_tree; L = nt.links.new; b = bsdf(m); g = N(nt, 'ShaderNodeNewGeometry'); s = N(nt, 'ShaderNodeSeparateXYZ'); L(g.outputs['Position'], s.inputs[0])
    ad = N(nt, 'ShaderNodeMath', operation='ADD'); L(s.outputs[0], ad.inputs[0]); L(s.outputs[1], ad.inputs[1]); cb = N(nt, 'ShaderNodeCombineXYZ'); L(ad.outputs[0], cb.inputs[0]); L(s.outputs[2], cb.inputs[1])
    br = N(nt, 'ShaderNodeTexBrick', offset=0, squash=1); L(cb.outputs[0], br.inputs['Vector'])
    for k, v in (('Scale', 1), ('Mortar Size', .32), ('Mortar Smooth', 0), ('Brick Width', 1.5), ('Row Height', 1.7), ('Bias', -.15)): br.inputs[k].default_value = v
    for k, v in (('Color1', '#ffc46b'), ('Color2', '#3b3350'), ('Mortar', '#000000')): br.inputs[k].default_value = lin(v)
    L(br.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .9
    cd = N(nt, 'ShaderNodeCameraData'); mr = N(nt, 'ShaderNodeMapRange'); L(cd.outputs['View Distance'], mr.inputs[0]); mr.inputs[1].default_value = 25; mr.inputs[2].default_value = 150
    em = N(nt, 'ShaderNodeEmission'); em.inputs[0].default_value = lin(haze); ms = N(nt, 'ShaderNodeMixShader'); out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    L(mr.outputs[0], ms.inputs[0]); L(b.outputs[0], ms.inputs[1]); L(em.outputs[0], ms.inputs[2]); L(ms.outputs[0], out.inputs[0]); return m


cms = [city_mat(i, c, '#ff9a78') for i, c in enumerate(('#5a3f78', '#7a4670', '#3f4a80', '#94566a'))]
for i in range(190):
    a = random.uniform(0, 2*math.pi); r = random.uniform(34, 135); hgt = random.uniform(8, 20)+r*.13+(random.random() < .12)*18
    rbox('bld', (random.uniform(6, 13), random.uniform(6, 13), hgt+40), cms[i % 4], (math.cos(a)*r, math.sin(a)*r, hgt/2-24), bev=0)
# ---- light: HDRI lights the scene, the camera sees a painted sunset gradient
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); L = nt.links.new
env = N(nt, 'ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(D+'/ph/cedar_bridge_sunset_2/cedar_bridge_sunset_2.hdr'); bg1 = N(nt, 'ShaderNodeBackground'); bg1.inputs[1].default_value = .75; L(env.outputs[0], bg1.inputs[0])
tc = N(nt, 'ShaderNodeTexCoord'); sx = N(nt, 'ShaderNodeSeparateXYZ'); rp = N(nt, 'ShaderNodeValToRGB'); L(tc.outputs['Generated'], sx.inputs[0]); L(sx.outputs[2], rp.inputs[0]); e = rp.color_ramp.elements
e[0].position = .02; e[0].color = lin('#ffb27a'); e[1].position = .62; e[1].color = lin('#5a59b8')
for p, c in ((.14, '#ff8f86'), (.32, '#c86fa8')): e.new(p).color = lin(c)
bg2 = N(nt, 'ShaderNodeBackground'); L(rp.outputs[0], bg2.inputs[0]); lp = N(nt, 'ShaderNodeLightPath'); ms = N(nt, 'ShaderNodeMixShader')
L(lp.outputs[0], ms.inputs[0]); L(bg1.outputs[0], ms.inputs[1]); L(bg2.outputs[0], ms.inputs[2]); L(ms.outputs[0], N(nt, 'ShaderNodeOutputWorld').inputs[0])


def light(n, k, loc, to, en, col, size=2):
    d = bpy.data.lights.new(n, k); d.energy = en; d.color = lin(col)[:3]; o = bpy.data.objects.new(n, d); COL.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if k == 'AREA': d.size = size
    else: d.angle = R(2)
    return o


light('sun', 'SUN', (4, 12, 8), (0, 0, 0), 4.2, '#ffb070'); light('kh', 'AREA', (-1.0, -3.8, 7.2), (-5, 0, 4.5), 900, '#ffe9d2', 2.4); kv = light('kv', 'AREA', (1.0, -3.6, 7.2), (5, 0, 5), 900, '#ffe6d4', 2.4)
light('rh', 'AREA', (-8, 5, 7), (-5, 0, 4.4), 500, '#7fb4ff', 2.5); light('rv', 'AREA', (8.5, -4, 6), (5, 0, 5), 420, '#ff4fb0', 2); light('uv', 'AREA', (2.5, 1.5, 1), (5, 0, 4.6), 60, '#c050ff', 2)
