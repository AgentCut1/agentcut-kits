"""Town effects, reusable: magic bricks (ep05), dust anywhere (any height), stone shell burst (ep06), gold ghost replays (ep05), crane + wrecking ball.
All are pools of objects posed from time t, so a shot can jump anywhere on the timeline.
brick_fx(t, drops)  drops = [(t0, x, y, z, rotz)]: a glowing brick pops in 3 above, slams down, glow fades, then stays.
dust_fx(t, hits)    hits = [(t0, x, y, z, size)]: soft puffs (the latest 3 hits play at once).
shell_fx(t, t0, x, y, h): grey stone chips fly off a body of height h.
ghostify(P): a person turns into a translucent gold memory.  crane_fx(t, x, y, swing, drop): crane + wrecking ball."""
from kit import *
R = math.radians; HIDE = .0001; rnd = random.Random(11); U = rnd.uniform

# ---- magic bricks
bm_ = mat('mbrick', '#b5563f', .8, bump=.8, bscale=10); nt = bm_.node_tree; b = bsdf(bm_); b.inputs['Emission Color'].default_value = lin('#ffae3a')
GA = N(nt, 'ShaderNodeAttribute', attribute_type='OBJECT', attribute_name='glow'); nt.links.new(GA.outputs['Fac'], b.inputs['Emission Strength'])  # one shared shader, glow per object
BRICKS = []
for i in range(420):
    o = rbox('mbr', (1.7, .85, .75), bm_, bev=.06, seg=2); o['glow'] = 0.; BRICKS.append(o)


def brick_fx(t, drops):
    for i, o in enumerate(BRICKS):
        if i >= len(drops) or t < drops[i][0]: o.scale = [HIDE]*3; continue
        t0, x, y, z, rz = drops[i]; a = t-t0; f = min(1, a/.28); zz = z+3*(1-f*f)+ .12*math.exp(-9*max(0, a-.28))*math.sin(30*max(0, a-.28))
        o.location = (x, y, zz+.37); o.rotation_euler = (0, 0, R(rz)+(1-f)*.6); o.scale = [min(1, a/.06)]*3; o['glow'] = 14*math.exp(-3*a)


# ---- dust (soft edged, any height)
dm = mat('tdust', '#f0d2b0', 1); dm.surface_render_method = 'BLENDED'; dm.use_transparency_overlap = False; nt = dm.node_tree; lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; mr = N(nt, 'ShaderNodeMapRange'); nt.links.new(lw.outputs['Facing'], mr.inputs[0])
for k, v in ((1, .15), (2, .95), (3, .55), (4, 0)): mr.inputs[k].default_value = v
nt.links.new(mr.outputs[0], bsdf(dm).inputs['Alpha']); PUFF = []
for i in range(90):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
    for v in bm.verts: v.co *= 1+.22*noise.noise(v.co*1.6+Vector((i, 3, 0)))
    PUFF.append((from_bm('tpuff', bm, dm), U(0, 6.283), U(1.5, 4), U(.1, 1.4), U(.35, .9), U(.5, 1)))


def dust_fx(t, hits):
    act = sorted([h for h in hits if 0 <= t-h[0] < 2.2], key=lambda h: -h[0])[:3]
    for i, (o, an, r, z, s, sp) in enumerate(PUFF):
        if not act: o.scale = [HIDE]*3; continue
        h = act[i % len(act)]; a = t-h[0]; _, hx, hy, hz, sz = h; u = a/(1.1*sp+.3); k = sz*s*math.sin(math.pi*u**.45) if 0 < u < 1 else 0; d = sz*(.6+r*(1-math.exp(-4*a)))
        o.scale = [max(k, HIDE)]*3; o.location = (hx+math.cos(an)*d, hy+math.sin(an)*d, hz+sz*(.2+z*(1-math.exp(-3*a))))


# ---- stone shell burst
chip = mat('chip', '#a29d93', .92, bump=1, bscale=12); CHIPS = [(rbox('chip', [U(.12, .5) for _ in 'xyz'], chip, bev=.03, seg=1), U(0, 6.283), U(2, 7), U(2, 9), U(-9, 9), U(0, 1)) for i in range(70)]


def shell_fx(t, t0, x, y, h=5.4, s=1):
    a = t-t0
    for o, an, r, vz, sp, zz in CHIPS:
        on = 0 <= a < 3; tt = max(a, 0); z0 = zz*h; o.scale = [s if on else HIDE]*3
        o.location = (x+math.cos(an)*(.9+r*tt), y+math.sin(an)*(.9+r*tt), max(.1, z0+vz*tt-12*tt*tt)); o.rotation_euler = (sp*tt, sp*.7*tt, sp*.4*tt)


# ---- gold ghost memories
def ghostify(P, col='#ffc65a', alpha=.45, emit=1.1):
    for o in P['objs']:
        if o.type not in ('MESH', 'CURVE') or not o.data.materials: continue
        for i, m in enumerate(o.data.materials):
            if m is None: continue
            key = m.name+'_gh'; g = bpy.data.materials.get(key)
            if g is None:
                g = m.copy(); g.name = key; g.surface_render_method = 'BLENDED'; g.use_transparency_overlap = False; b = bsdf(g)
                b.inputs['Emission Color'].default_value = lin(col); b.inputs['Emission Strength'].default_value = emit; b.inputs['Alpha'].default_value = alpha
            o.data.materials[i] = g


# ---- crane with wrecking ball
crm = mat('crane', '#e8b02a', .5, .3); cbl = mat('cball', '#2a2628', .35, .9); CR = empty('crane'); MAST = []
for k in range(9):
    z = k*4
    for a, b2 in ((-1, -1), (1, -1), (1, 1), (-1, 1)): MAST.append(rbox('cm', (.3, .3, 4), crm, (a*1.2, b2*1.2, z+2), CR, .04))
    for a in (-1, 1): rbox('cx', (2.6, .2, .2), crm, (0, a*1.2, z+.2), CR, .03); rbox('cy', (.2, 2.6, .2), crm, (a*1.2, 0, z+.2), CR, .03)
JIB = empty('jib', (0, 0, 37), CR); rbox('jb', (24, 1.6, 1.6), crm, (9, 0, 0), JIB, .1); rbox('cw', (4, 3, 3), mat('cwt', '#5a5a5a', .7), (-4, 0, -1), JIB, .1); rbox('cab', (3, 3, 2.6), crm, (1.5, -2, -2), JIB, .2)
PEND = empty('pend', (19, 0, 0), JIB); CHAIN = rbox('chn', (.18, .18, 1), mat('ciron', '#1d1a1e', .45, .8), (0, 0, -.5), PEND, 0); BALL = cyl('ball', 2.2, 2.2, 4.2, cbl, (0, 0, -1), PEND, seg=24, bev=.8)


def crane_fx(x, y, yaw=0, swing=0, drop=20, swing_axis=0):
    """crane at (x,y); yaw turns the jib (deg), drop = chain length, swing = pendulum angle (deg)"""
    CR.location = (x, y, 0); JIB.rotation_euler = (0, 0, R(yaw)); PEND.rotation_euler = (R(swing)*math.sin(R(swing_axis)), R(swing)*math.cos(R(swing_axis)), 0)
    CHAIN.scale = (1, 1, drop); BALL.location = (0, 0, -drop-1.2)
