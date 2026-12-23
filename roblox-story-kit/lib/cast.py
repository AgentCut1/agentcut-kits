"""Unlucky 13 leads. Import after kit. hero = Thirteen (orange hair, teal hoodie, 13 badge `emb`, red cape `hcape`, hair `hhair`, face node `hface`). vil = Lord Fortune (purple quiff, horned gold circlet, crimson cape `vcape`, hair `vhair`, face node `vface`). Shared materials: gold dark white teal redc plum crim."""
from kit import *
random.seed(13); R = math.radians
# ---- materials
gold = mat('gold', '#ffbe3d', .22, 1); dark = mat('dark', '#241a2e', .6, bump=.2); white = mat('white', '#f4ecdf', .6)
teal = mat('teal', '#1f9c96', .8, bump=.5, bscale=90); tealD = mat('tealD', '#136a6c', .85, bump=.5, bscale=90)
jean = mat('jean', '#2c4270', .8, bump=.5, bscale=120); sneak = mat('sneak', '#f2efe6', .5); redc = mat('redc', '#d9303a', .7, bump=.3)
plum = mat('plum', '#3a1246', .42, bump=.15, coat=.3); plumD = mat('plumD', '#1d0c28', .5); crim = mat('crim', '#8e0a2c', .5)
gem = mat('gem', '#e0107a', .1, emit=.5, coat=1); hc = (0, 0, HH/2-.02)
# ---- HERO
hero = body('hero', '#f0b98c', teal, jean, sneak); h, hface = head('heroHead', '#f0b98c', hero['neck'])
t = hero['hips']; rbox('hem', (2.06, 1.06, .24), tealD, (0, 0, .14), t, .07); rbox('pocket', (1.25, .12, .62), tealD, (0, -.5, .62), t, .05)
emb = card('emb', .92, .92, img_mat('emb', D+'/tex/emblem.png', .6, alpha=True), (0, -.512, 1.38), t)
for s, n in ((-1, 'R'), (1, 'L')):
    rbox('cuff'+n, (.94, .98, .2), tealD, (0, 0, -.56), hero['el'+n], .07); rbox('sole'+n, (1.02, 1.2, .16), redc, (0, -.08, -1.93), hero['lg'+n], .05)
    tube('str'+n, [(s*.22, -.5, 2.0), (s*.25, -.6, 1.95), (s*.24, -.57, 1.6)], .035, white, t)
tube('hood', [(math.cos(a)*.82, math.sin(a)*.56+.1, 2.03+.12*math.sin(a)) for a in [i/12*2*math.pi for i in range(12)]], .17, teal, t, True)
hcape = sheet('hcape', 1.7, 2.9, redc, t, (0, .52, 1.95), .55, .22)
sp = []
while len(sp) < 1250:
    v = Vector([random.uniform(-1, 1) for _ in range(3)]); v /= max(map(abs, v)); p = sup(v); side = abs(p.x) > HW*.43
    if p.y < -HD*.36 and p.z < .40: continue
    if p.z < (-.05 if side and p.y < -.1 else -.38 if p.y > 0 else -.1): continue
    d = Vector((p.x*1.2+.25, p.y*1.1-(.4 if p.y < -.2 else 0), p.z*.5-.1)).normalized()*.9
    d += Vector([random.gauss(0, .38) for _ in range(3)])+Vector((0, 0, .38 if p.z > .3 else -.25))
    sp.append((p, d, random.uniform(.36, .54), random.uniform(.034, .062), random.uniform(1.3, 2.4), random.gauss(.2, .8)))
for i in range(150):  # fringe row hides the hairline
    x = random.uniform(-.66, .66); p = sup(Vector((x/HW*2, -.86, .80))); sp.append((p, (x*.35+random.gauss(.12, .25), -.75, -.15+random.random()*.5), random.uniform(.34, .52)+.12*abs(x), random.uniform(.036, .062), 2.6, random.gauss(.1, .6)))
hhair = clumps('hhair', sp, hair_mat('hhair', '#5e1a0c', '#ff8a2b'), hero['neck'], hc)
cap('hcap', mat('hcapm', '#7a2810', .7), hero['neck'], hc, lambda c: c.z > .5 or (c.y > -.28 and c.z > -.3))
# ---- VILLAIN
vil = body('vil', '#e8b9a4', plum, plumD, plumD, crim, 1.14); vh, vface = head('vilHead', '#f0c2ab', vil['neck']); vil['s'] = 1.14; t = vil['hips']
rbox('vest', (1.0, .14, 1.9), crim, (0, -.48, 1.02), t, .05); rbox('belt', (2.08, 1.08, .24), plumD, (0, 0, .2), t, .06); rbox('buckle', (.5, .16, .36), gold, (0, -.52, .2), t, .07)
for i in range(3): cyl('btn', .07, .07, .06, gold, (0, -.57, .65+i*.36), t, (R(90), 0, 0))
for s, n in ((-1, 'R'), (1, 'L')):
    tube('lapel', [(s*.52, -.53, .35), (s*.55, -.55, 1.2), (s*.72, -.5, 2.0)], .05, gold, t)
    rbox('pad'+n, (1.16, 1.2, .42), gold, (s*.05, 0, .32), vil['sh'+n], .16)
    for k in (-.32, 0, .32): cyl('spk', .13, .0, .5, gold, (s*.32, k, .68), vil['sh'+n], (0, R(s*24), 0), 20)
    rbox('gcuff'+n, (.98, 1.02, .2), gold, (0, 0, -.5), vil['el'+n], .07); rbox('bt'+n, (1.0, 1.02, .16), gold, (0, 0, -1.1), vil['lg'+n], .06)
cyl('gem', .17, .17, .1, gem, (0, -.58, 1.78), t, (R(90), 0, 0), 6, 0); tube('chain', [(-.6, -.45, 2.0), (-.2, -.6, 1.82), (.2, -.6, 1.82), (.6, -.45, 2.0)], .04, gold, t)
cv = []; cn = 28
for k in range(5):
    for i in range(cn+1):
        a = R(-38+256*i/cn); hgt = 1.05*(.45+.55*abs(math.cos(a))**.6)*k/4; cv.append((math.cos(a)*(.98+hgt*.32), math.sin(a)*(.6+hgt*.35)+.08, 1.9+hgt))
me = bpy.data.meshes.new('collar'); me.from_pydata(cv, [], [(k*(cn+1)+i, k*(cn+1)+i+1, (k+1)*(cn+1)+i+1, (k+1)*(cn+1)+i) for k in range(4) for i in range(cn)]); co = obj('collar', me, crim, (0, 0, 0), t)
md = co.modifiers.new('s', 'SOLIDIFY'); md.thickness = .09; tube('ctrim', cv[-cn-1:], .045, gold, t)
vcape = sheet('vcape', 2.2, 3.7, crim, t, (0, .56, 1.98), .5); sp = []
while len(sp) < 620:
    v = Vector([random.uniform(-1, 1) for _ in range(3)]); v /= max(map(abs, v)); p = sup(v)
    if p.y < -HD*.36 and p.z < .46: continue
    if p.z < .35 and (p.y < -.12 or p.z < -.5): continue
    top = p.z > .35; d = Vector((p.x*.5, 1.0, .75 if top and p.y < .1 else -.15))+Vector([random.gauss(0, .13) for _ in range(3)])
    sp.append((p, d, random.uniform(.6, 1.0) if top else random.uniform(.45, .8), random.uniform(.07, .115), random.uniform(.5, 1.1), random.gauss(0, .3)))
for i in range(130):  # swept-up quiff rising over the circlet
    x = random.uniform(-.6, .6); p = sup(Vector((x/HW*2, random.uniform(-.9, -.2), 1))); sp.append((p, (x*.5+random.gauss(0, .1), random.uniform(-.25, .15), 1.0), random.uniform(.7, 1.15)*(1-.35*abs(x)), random.uniform(.08, .12), -.2+random.random()*.3, random.gauss(0, .35)))
vhair = clumps('vhair', sp, hair_mat('vhair', '#120818', '#6a3b9c', .28), vil['neck'], hc)
cap('vcap', mat('vcapm', '#180b20', .5), vil['neck'], hc, lambda c: c.z > .44-.35*max(0, .16-abs(c.x)) or (c.y > -.28 and c.z > -.45))
crown = empty('crown', (0, 0, 1.08), vil['neck'])
tube('cband', [(math.cos(a)*.84, math.sin(a)*.77, 0) for a in [i/16*2*math.pi for i in range(16)]], .075, gold, crown, True)
for s in (-1, 1): tube('horn', [(s*.5, -.62, .02), (s*.72, -.78, .36), (s*.66, -.72, .72), (s*.5, -.58, .98)], .1, gold, crown, taper=.08)
cyl('cgem', .14, .14, .12, gem, (0, -.79, .06), crown, (R(90), 0, 0), 6, 0)
