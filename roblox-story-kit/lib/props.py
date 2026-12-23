"""Props and impact FX: piano, thumb (arm with thumbs-up), cake + flame, broom, hat, coin (HEADS/TAILS), grape, roller + pole, line (yellow ten-feet line), pig / pig2 (angry pigeon, clean / pink paint), bolt (lightning), vend (vending machine), left (villain's boots). FX: burst() dust+chunks+piano keys, strike() lightning, splat paint. Hide a prop with scale .0001."""
from kit import *
from cast import gold, dark, white, plumD, redc
R = math.radians; T = D+'/tex/'; rp_ = random.Random(5); U = rp_.uniform
steelP = mat('steelP', '#aab4c2', .3, .9); pinkP = mat('pinkP', '#ff4f9a', .3, coat=.7); yel = mat('yel', '#ffcf2f', .55); ebony = mat('ebony', '#17131c', .18, coat=1); ivory = mat('ivory', '#fbf6e8', .25, coat=.5); brass = mat('brass', '#d9a441', .3, 1)
# ---- piano (upright, 4.4 wide, keys to -Y)
piano = empty('piano'); rbox('pbody', (4.4, 1.2, 3.4), ebony, (0, .35, 1.9), piano, .1); rbox('ptop', (4.7, 1.6, .2), ebony, (0, .25, 3.68), piano, .07); rbox('pbed', (4.3, 1.1, .3), ebony, (0, -.65, 1.55), piano, .06)
rbox('pkeys', (3.9, .8, .14), ivory, (0, -.72, 1.74), piano, .03); rbox('pstand', (1.7, .12, .8), mat('pwood', '#6b3a20', .5), (0, -.34, 2.75), piano, .04, (R(-12), 0, 0)); rbox('psheet', (1.2, .04, .7), white, (0, -.43, 2.8), piano, .01, (R(-12), 0, 0))
for i in range(27): rbox('pgap', (.02, .78, .02), dark, (-1.82+i*.14, -.73, 1.812), piano, 0)
for i in range(26):
    if i % 7 not in (2, 6): rbox('pblk', (.085, .46, .12), ebony, (-1.82+i*.14, -.6, 1.84), piano, .015)
for s in (-1, 1): rbox('pleg', (.3, .35, 1.5), ebony, (s*1.95, -1.0, .75), piano, .06); cyl('pcas', .14, .14, .2, brass, (s*1.95, -1.0, .1), piano, (0, R(90), 0)); rbox('parm', (.24, 1.2, .5), ebony, (s*2.1, -.65, 1.8), piano, .06)
for x in (-.3, 0, .3): rbox('pped', (.14, .4, .06), brass, (x, -.4, .35), piano, .02)
thumb = empty('thumb'); rbox('tsl', (.88, .92, 1.5), bpy.data.materials.get('coat') or white, (0, 0, .5), thumb, .12); sk = mat('tsk', '#c98a62', .45, sss=.1); rbox('tha', (.8, .84, .62), sk, (0, 0, 1.5), thumb, .16); rbox('tth', (.3, .34, .62), sk, (-.12, -.1, 2.0), thumb, .13)
# ---- birthday
cake = empty('cake'); cyl('cpl', .8, .8, .06, white, (0, 0, .03), cake); cyl('ck1', .62, .62, .5, mat('sponge', '#f6b6c8', .6, sss=.1), (0, 0, .31), cake, bev=.08); cyl('ck2', .64, .64, .14, white, (0, 0, .56), cake, bev=.05); flame = empty('flame', (0, 0, 1.2), cake)
for i in range(9): cyl('drip', .07, .05, U(.16, .34), white, (math.cos(i*.698)*.62, math.sin(i*.698)*.62, .45), cake, seg=12)
for i in range(7): cyl('chry', .075, .075, .13, redc, (math.cos(i*.898)*.45, math.sin(i*.898)*.45, .69), cake, seg=14, bev=.05)
cyl('cndl', .05, .05, .46, mat('cnd', '#5ec4e8', .5), (0, 0, .84), cake); cyl('flm', .075, .004, .26, mat('flm', '#ffb638', .5, emit=14), (0, 0, .03), flame, seg=16)
broom = empty('broom'); rbox('brh', (.45, 1.9, .34), redc, (0, 0, .62), broom, .08); rbox('brb', (.36, 1.8, .5), mat('brs', '#e8c46a', .9, bump=1, bscale=40), (0, 0, .25), broom, .05); cyl('brp', .09, .09, 8, mat('brpw', '#b57a45', .6), (3.4, 0, 2.75), broom, (0, R(57), 0))
hat = cyl('hat', .42, .02, .95, mat('hatm', '#4f7df0', .5), (0, -.05, HH+.42), None, bev=0)
for i, c in enumerate((yel, pinkP, yel)): tube('hb', [(math.cos(a)*(.43-.13*(i+.5)), math.sin(a)*(.43-.13*(i+.5)), -.475+.31*(i+.5)) for a in [k/14*6.2832 for k in range(14)]], .035, c, hat, True)
cyl('hpom', .11, .11, .2, yel, (0, 0, .5), hat, seg=14, bev=.08)
# ---- coin: HEADS faces -Y, TAILS faces +Y
coin = empty('coin'); cyl('cnb', .5, .5, .09, gold, (0, 0, 0), coin, (R(90), 0, 0), 64, .02)
card('cnh', .94, .94, img_mat('cnh', T+'coin_h.png', .3, alpha=True, emit=.12), (0, -.052, 0), coin); card('cnt', .94, .94, img_mat('cnt', T+'coin_t.png', .3, alpha=True, emit=.12), (0, .052, 0), coin, (0, 0, R(180)))
# ---- grape, paint roller, yellow line
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=.2); grape = from_bm('grape', bm, mat('grape', '#6b2fa8', .15, coat=1, sss=.3), (0, 0, .2)); tube('gstem', [(0, 0, .18), (.03, 0, .28), (.09, 0, .32)], .02, mat('stem', '#5a7a2c', .7), grape)
roller = empty('roller'); cyl('rlr', .2, .2, .9, yel, (0, 0, .2), roller, (R(90), 0, 0)); pole = cyl('pole', .06, .06, 1, steelP, seg=16, bev=0)
line = rbox('line10', (.55, 1, .02), yel, (0, 0, .015), bev=0); line.scale.y = 0


def stretch(o, a, b):
    """unit cylinder from a to b"""
    a, b = Vector(a), Vector(b); o.location = (a+b)/2; o.rotation_euler = (b-a).to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, (b-a).length)


# ---- pigeon, clean and painted
def pigeon(n, body_, neck_, wing):
    e = empty(n); ew = mat(n+'ew', '#ffffff', .2, coat=1); eb = mat(n+'eb', '#15101a', .1, coat=1); orng = mat(n+'o', '#f08a2a', .5)

    def ball(r, s, l, m, p=e, rot=(0, 0, 0)):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=r); o = from_bm(n+'b', bm, m, l, p, rot); o.scale = s; return o
    ball(.62, (.85, 1.2, .95), (0, .1, .95), body_, rot=(R(24), 0, 0)); rbox(n+'tail', (.5, .8, .12), wing, (0, 1.0, .72), e, .05, (R(-12), 0, 0)); hd = empty(n+'h', (0, -.5, 1.62), e); ball(.4, (.8, .8, 1.25), (0, .12, -.28), neck_, hd); ball(.4, (1, 1, .95), (0, 0, .1), body_, hd)
    for s in (-1, 1):
        ball(.5, (.28, 1.15, .75), (s*.52, .18, 1.0), wing, rot=(R(18), 0, 0)); ball(.17, (1, .55, 1), (s*.19, -.31, .18), ew, hd); ball(.085, (1, .6, 1), (s*.15, -.4, .16), eb, hd); rbox(n+'br', (.3, .1, .1), eb, (s*.2, -.39, .36), hd, .03, (0, R(s*-26), 0))
        tube(n+'lg', [(s*.2, .05, .5), (s*.2, .02, .05)], .05, orng, e)
        for k in (-.13, 0, .13): tube(n+'toe', [(s*.2, .02, .05), (s*.2+k, -.26, .04)], .04, orng, e)
    cyl(n+'bk', .12, .01, .34, orng, (0, -.5, .06), hd, (R(98), 0, 0), 16, 0); return e, hd


pig, pigH = pigeon('pig', mat('pgb', '#8d97ab', .7, bump=.3), mat('pgn', '#3f8f7c', .3, .4), mat('pgw', '#5f6880', .7, bump=.3)); pinkW = mat('pinkW', '#d92f7c', .4, coat=.5)
pig2, pig2H = pigeon('pig2', pinkP, pinkP, pinkW)
for i in range(9): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=U(.07, .15)); from_bm('drop', bm, pinkP, (U(-.45, .45), U(-.3, .6), U(.3, .6)), pig2).scale.z = 1.8
splat = []
for i in range(26): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=U(.05, .16)); splat.append((from_bm('spl', bm, pinkP), Vector((g_ := U(-1, 1), U(-1, .4), U(-.2, 1.1))).normalized()*U(3, 8)))
# ---- lightning
bz = []; x = 0
for i in range(12): bz.append((x if i else 0, 0, i*1.9)); x += (1 if i % 2 else -1)*U(.5, 1.3)
bolt = tube('bolt', bz, .15, mat('boltm', '#cfe6ff', .5, emit=30)); bolt.data.splines[0].order_u = 2; bolt.data.use_fill_caps = True; bl = bpy.data.lights.new('boltl', 'POINT'); bl.color = (.6, .78, 1); bl.shadow_soft_size = .6; blO = bpy.data.objects.new('boltl', bl); COL.objects.link(blO)
# ---- vending machine + the villain's boots
vend = empty('vend'); rbox('vbox', (2.7, 2.1, 4.5), mat('vred', '#c4161f', .35, coat=.5), (0, 0, 2.25), vend, .12); card('vfront', 2.5, 4.17, img_mat('vf', T+'vend.png', .25, emit=.55), (0, -1.056, 2.25), vend); left = empty('left')
for y in (-.6, .6):
    rbox('llg', (1.5, .9, .8), plumD, (-.6, y, .42), left, .1); rbox('lft', (.55, 1.0, 1.1), plumD, (-1.5, y, .58), left, .14, (0, 0, R(8*y))); rbox('ltr', (.16, .98, .88), gold, (-1.05, y, .43), left, .05)
# ---- one pool of dust, chunks and piano keys, reused by every impact
crk = card('crack', 7, 7, img_mat('crackm', T+'crack.png', .9, alpha=True), (0, 0, .012), rot=(R(-90), 0, 0)); dm = mat('dust', '#e8b899', 1); cm2 = mat('chunk', '#a98774', .9); puffs = []; chunks = []; keys = []
dm.surface_render_method = 'BLENDED'; dm.use_transparency_overlap = False; nt = dm.node_tree; lw = N(nt, 'ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; mr = N(nt, 'ShaderNodeMapRange'); nt.links.new(lw.outputs['Facing'], mr.inputs[0])  # soft-edged smoke
for k, v in ((1, .15), (2, .95), (3, .6), (4, 0)): mr.inputs[k].default_value = v
nt.links.new(mr.outputs[0], bsdf(dm).inputs['Alpha'])
for i in range(110):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
    for v in bm.verts: v.co *= 1+.22*noise.noise(v.co*1.6+Vector((i, 0, 0)))
    puffs.append((from_bm('puff', bm, dm), U(0, 6.283), U(2.2, 5.2), U(.2, 1.7), U(.3, .85), U(.4, 1)))
for i in range(34): chunks.append((rbox('ch', [U(.12, .42) for _ in 'xyz'], cm2, bev=.03, seg=1), U(0, 6.283), U(3, 9), U(5, 13), U(-9, 9)))
for i in range(22): chunks_ = keys.append((rbox('key', (.14, .8, .1) if i % 3 else (.1, .5, .12), ivory if i % 3 else ebony, bev=.02, seg=1), U(3.4, 6.0), U(3, 8), U(7, 14), U(-9, 9)))
HIDE = .0001


def burst(t, hits):
    """hits = [(time, x, y, size, n_puffs, n_chunks, n_keys, crack)]; the latest one before t plays"""
    h = max((q for q in hits if q[0] <= t), default=(1e9, 0, 0, 1, 0, 0, 0, 0)); a = t-h[0]; _, hx, hy, sz, np_, nc, nk, ck = h
    c = max((q for q in hits if q[0] <= t and q[7] and t-q[0] < 11), default=None); crk.scale = [c[7] if c else HIDE]*3; crk.location = (c[1], c[2], .012) if c else (0, 0, 0)
    for i, (o, an, r, z, s, sp) in enumerate(puffs):
        u = a/(.95*sp+.35); k = sz*s*1.25*math.sin(math.pi*u**.45) if 0 < u < 1 and i < np_ else 0; d = sz*(1.1+r*(1-math.exp(-4*max(a, 0)))); o.scale = [max(k, HIDE)]*3; o.location = (hx+math.cos(an)*d, hy+math.sin(an)*d, sz*(.25+z*(1-math.exp(-3*max(a, 0)))))
    for P_, n in ((chunks, nc), (keys, nk)):
        for i, (o, an, r, vz, sp) in enumerate(P_):
            tt = min(max(a, 0), vz/15); on = 0 < a < 9.9 and i < n; o.scale = [sz**.5 if on else HIDE]*3; o.location = (hx+math.cos(an)*(1+r*tt*1.2), hy+math.sin(an)*(1+r*tt*1.2), max(.12, vz*a-15*a*a) if on else 0); o.rotation_euler = (sp*tt, sp*.7*tt, sp*.4*tt)


def strike(t, hits):
    """lightning at [(time, x, y)]: three flickers"""
    q = [h for h in hits if h[0] <= t < h[0]+.3]; on = bool(q) and (t-q[0][0]) % .1 < .067; bolt.scale = blO.scale = [1 if on else HIDE]*3; bl.energy = 9000 if on else 0
    if q: bolt.location = (q[0][1], q[0][2], 0); blO.location = (q[0][1], q[0][2]-.6, 3); bolt.rotation_euler = (0, 0, (t-q[0][0])//.1*2.4)
FX = [crk, bolt, blO]+[p[0] for p in puffs]+[c[0] for c in chunks+keys]+[s[0] for s in splat]
PROPS = [piano, thumb, cake, flame, broom, hat, coin, grape, roller, pole, line, pig, pigH, pig2, pig2H, vend, left]
