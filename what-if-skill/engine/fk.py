# Film kit: cast, faces, poses, props and a free camera on top of mkscene / mkpeople / mkface.
# World: metres, z up, camera looks along +y unless turned. A shot draws everything that moves in draw(t); the set is built once.
from mkface import *
import json
ROOT = HERE + '/'
A_ = lambda x, y, z=0: Matrix.Translation((x, y, z))
RZ = lambda d: Matrix.Rotation(math.radians(d), 4, 'Z'); RX = lambda d: Matrix.Rotation(math.radians(d), 4, 'X'); RY = lambda d: Matrix.Rotation(math.radians(d), 4, 'Y')
SC = lambda s: Matrix.Scale(s, 4)
class C: pass
C.T = 0; C.t = 0; C.rad = .004   # film time, shot time
_env = np.load(ROOT + 'vo2/env25.npy') if os.path.exists(ROOT + 'vo2/env25.npy') else np.zeros(30000)
def voice(T=None): T = C.T if T is None else T; i = int(T * 25); return float(_env[min(len(_env) - 1, max(0, i))])
def mats(sh=(.62, .60, .78), rim='#FFF1D2', ra=.45):
    C.PM = toon('ppl', shadow=sh, rim=rim, rim_amt=ra, haze=False); C.SET = toon('set', shadow=sh, tex=tex_wash(.13, .8), rim_amt=.12); C.PL = toon('plain', shadow=sh, rim_amt=.1)
G = lambda n, col: toon('g' + col, col=col, flat=True, haze=False)
# ---------------------------------------------------------------- hair on the ball head (W maps head units -> warped head)
def _cap(q, W, rb, hi=1.62, fr0=1.0, side=.2, r=.030, k=1.04, up=.10):
    for u in np.linspace(0, 1, 13)[:-1]:
        for a in np.linspace(0, 2 * math.pi, 32)[:-1]: fr = max(0, -math.sin(a)); t = u * (hi + .45 * max(0, math.sin(a)) - fr0 * fr ** .5 - side * abs(math.cos(a)) ** 4); kb = 0 if fr > .01 else 1; k_ = k - .058 * kb; ball(q, W(k_ * rb * math.sin(t) * math.cos(a), k_ * rb * math.sin(t) * math.sin(a), (k_ + .01 + up * fr) * rb * math.cos(t)), r + .019 * kb, np.ones(3), 8)
def h_short(q, W, rb): _cap(q, W, rb)
def h_puffs(*P_):
    def f(q, W, rb):
        _cap(q, W, rb)
        for x, y, z, r in P_: [ball(q, W(x + .55 * r * math.cos(u), y, z + .55 * r * math.sin(u)), r * .62, np.ones(3), 14) for u in np.linspace(0, 2 * math.pi, 8)[:-1]]; ball(q, W(x, y, z), r * .8, np.ones(3), 14)
    return f
def h_curls(q, W, rb):
    _cap(q, W, rb, 1.5, .95); r = np.random.default_rng(5)
    for i in range(54): a = 2.399 * i; t = 1.25 * math.sqrt((i + .5) / 54); fr = max(0, -math.sin(a)); t *= 1 - .42 * fr; ball(q, W(1.10 * rb * math.sin(t) * math.cos(a), 1.08 * rb * math.sin(t) * math.sin(a), 1.12 * rb * math.cos(t) + .02), .052 + .010 * r.random(), np.ones(3), 10)
def h_pony(q, W, rb):   # Isla: smooth crown, side-swept fringe, big high ponytail
    _cap(q, W, rb, 1.66, 1.05)
    for i in range(7): x = -.16 + .05 * i; P.limb(q, [W(x * .6 + .06, -.10, .30), W(x, -.235, .235 - .02 * i), W(x - .045, -.27, .150 - .016 * i)], [.050, .045, .016], 10)
    P.limb(q, [W(.02, .10, .30), W(.16, .20, .42), W(.34, .20, .34), W(.42, .16, .08), W(.36, .12, -.22)], [.07, .11, .125, .10, .03], 16)
def h_tufts(q, W, rb):
    for i in (-1, 1):
        for j in range(7): a = (0 if i > 0 else math.pi) + i * (.05 + .17 * j); t = 1.15 + .13 * (j % 2); d = np.array([math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)]); c0 = d * rb; tube(q, [W(*(c0 - d * .02)), W(*(c0 + d * .045)), W(*(c0 + d * .085 + np.array([0, 0, .03])))], [.045, .036, .010], np.ones(3), 8)
def h_none(q, W, rb): ball(q, W(0, .1, .2), .05, np.ones(3), 6)
def h_mane(q, W, rb):   # Theo's lion mane
    h_curls(q, W, rb); r = np.random.default_rng(3)
    for j in range(46): a = 2 * math.pi * j / 23 + (.13 if j > 22 else 0); L = .20 + .06 * r.random() - (.05 if j > 22 else 0); y = .06 if j < 23 else -.02; d = np.array([math.cos(a), 0, math.sin(a)]); c0 = d * rb * .92 + np.array([0, y, 0]); tube(q, [W(*c0), W(*(c0 + d * L * .6 + np.array([0, .02, -.01]))), W(*(c0 + d * L + np.array([.02, .03, -.03])))], [.075, .058, .008], np.ones(3), 9)
def h_vance(q, W, rb):   # low bun and side-swept fringe under the cap
    _cap(q, W, rb, 1.95, 1.0, -.12); [ball(q, W(.0 + .07 * math.cos(u), .32, -.10 + .07 * math.sin(u)), .10, np.ones(3), 14) for u in np.linspace(0, 6.28, 6)[:-1]]
    for i in range(6): x = -.17 + .055 * i; P.limb(q, [W(x + .05, -.20, .24), W(x - .01, -.275, .175 - .010 * i), W(x - .07, -.27, .115 - .006 * i)], [.045, .040, .012], 10)
    for i in (-1, 1): P.limb(q, [W(i * .285, -.06, .12), W(i * .305, -.07, .0), W(i * .285, -.09, -.10)], [.045, .040, .010], 10)
def fem_(lip):
    def f(c):
        lashes(c); c['poly'](lip and 'tong', c['el'](c['mx'], c['mz'] - .004, .034, .011), .0021, '#C2566A')
        for i in (-1, 1): c['poly']('white', c['el'](i * .262, -.075, .011, .013), .012)
    return f
def wrap_geo(M, col):   # Okafor's headwrap
    b = B();
    for u in np.linspace(0, 1, 9)[:-1]:
        for a in np.linspace(0, 2 * math.pi, 26)[:-1]: fr = max(0, -math.sin(a)); t = u * (1.62 - .72 * fr ** .6); ball(b, (.345 * math.sin(t) * math.cos(a), .335 * math.sin(t) * math.sin(a), .345 * math.cos(t) + .02), .040, np.ones(3), 8)
    P.limb(b, [Vector((-.10, -.08, .33)), Vector((-.17, -.10, .45)), Vector((-.05, -.10, .52))], [.07, .075, .04], 14); P.limb(b, [Vector((.0, -.10, .34)), Vector((.12, -.12, .46)), Vector((.21, -.10, .42))], [.07, .07, .035], 14); ball(b, (.0, -.15, .345), .075, np.ones(3), 16)
    o = P.fuse(b, 'wrap', C.PM, col, .010, 3); o.data.transform(M)
def cap_geo(M, col='#2C3350', badge=1):   # Patrol cap
    b = B(); K.lathe(b, [(.0, .40), (.20, .395), (.36, .36), (.375, .32), (.31, .25), (.305, .16)], hexc(col), 34, (0, .01, 0)); o = b.obj('cap', C.PM); o.data.transform(M @ RX(-8)); b = B(); K.lathe(b, [(.312, .235), (.316, .165)], hexc('#C9A54E'), 34, (0, .01, 0)); o = b.obj('band', C.PM); o.data.transform(M @ RX(-8))
    b = B(); n = 16; V_ = [(.31 * math.cos(q), .01 + .31 * math.sin(q), .165) for q in np.linspace(math.pi * 1.08, math.pi * 1.92, n)] + [(.30 * math.cos(q), .01 + .47 * math.sin(q), .120) for q in np.linspace(math.pi * 1.08, math.pi * 1.92, n)]; V_ += [(x, y, z - .018) for x, y, z in V_]
    F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1) for i in range(n - 1)] + [(n + i, n + i + 1, 3 * n + i + 1, 3 * n + i) for i in range(n - 1)]; b.add(V_, F, hexc('#1B2036')); o = b.obj('brim', C.PM); o.data.transform(M @ RX(-8))
    if badge: b = B(); ball(b, (0, -.335, .30), .052, hexc('#E9EDF4'), 20, (1, .3, 1.15)); o = b.obj('cbd', C.PM); o.data.transform(M @ RX(-8))
def glasses(c, r=.082, col=None):
    for i in (-1, 1): c['st']('ink', [(i * .10 + r * math.cos(q), .058 + r * .92 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 26)], .0042, .022)
    c['st']('ink', [(-.024, .066), (0, .074), (.024, .066)], .0045, .022)
def stache(c, col='#D8D4CE', w=1.0):
    b = B()
    for i in (-1, 1): P.limb(b, [Vector(c['S'](0, -.055, .016)), Vector(c['S'](i * .05 * w, -.062, .016)), Vector(c['S'](i * .105 * w, -.085, .010))], [.022, .026, .008], 12)
    o = P.fuse(b, 'mst', C.PM, col, .0065, 2); o.data.transform(c['M'])
def lashes(c):
    for i in (-1, 1): [c['st']('ink', [(i * (.135 + .003 * j), .082 + .018 * j), (i * (.158 + .002 * j), .092 + .024 * j)], .0045, .006) for j in (0, 1)]
def stubble(c): [c['st']('pore', [(x, z), (x + .002, z - .010)], .0022) for x, z in ((-.11, -.13), (-.08, -.17), (-.04, -.205), (0, -.21), (.04, -.205), (.08, -.17), (.11, -.13), (-.06, -.14), (.06, -.14))]
def wrinkles(c):
    for i in (-1, 1): c['st']('pore', [(i * .15, .02), (i * .185, .03)], .0024); c['st']('pore', [(i * .15, .005), (i * .182, .0)], .0024); c['st']('pore', [(i * .07, -.035), (i * .10, -.085)], .0026)
def gap(c): c['poly']('ink', [(c['mx'] - .007, c['mz'] + .016), (c['mx'] + .007, c['mz'] + .016), (c['mx'] + .006, c['mz'] - .010), (c['mx'] - .006, c['mz'] - .010)], .0265)
# ---------------------------------------------------------------- cast. hr = head radius scale, hd = head diag, hz = lift
def pal(skin, hair, fn, es=.88, iris='#43302A', iris2='#8A6650', wild=0): return dict(skin=skin, hair=hair, hairfn=fn, wild=wild, es=es, iris=iris, iris2=iris2)
def bag(c):
    up = c['up']; b = B(); [ball(b, up(0, .17, z), r, np.ones(3), 18, (1.05, .72, 1)) for z, r in ((1.3, .115), (1.2, .135), (1.09, .135), (1.0, .12))]; c['done'](b, 'bag', '#D8893E', 5, .012); s = B()
    for i in (-1, 1): tube(s, [up(i * .085, .13, 1.38), up(i * .1, .0, 1.452), up(i * .1, -.1, 1.36), up(i * .11, -.115, 1.22), up(i * .13, .0, 1.07), up(i * .11, .13, 1.03)], .015, hexc('#9E5C28'), 7)
    o = s.obj('strap', C.PM); o.data.transform(c['W'])
def apron(col, straps=1):
    def f(c):
        up = c['up']; g = c['g']; b = B(); n = 9; V_ = []
        for z, w, y in ((1.34, .085, .115), (1.22, .10, .122), (1.10, .135, .128), (1.0, .16, .142), (.88, .175, .160), (.76, .18, .172)): V_ += [tuple(up(u * w * g, -(y * math.sqrt(max(0, 1 - (u * .62) ** 2))) * g - .012, z)) for u in np.linspace(-1, 1, n)]
        b.add(V_, [(r * n + i, r * n + i + 1, (r + 1) * n + i + 1, (r + 1) * n + i) for r in range(5) for i in range(n - 1)], hexc(col)); o = b.obj('apr', C.PM); o.data.transform(c['W'])
    return f
def waist(col):   # waistcoat front + tie
    def f(c):
        up = c['up']; g = c['g']; b = B()
        for s_ in (-1, 1): b.add([tuple(up(s_ * x * g, -y * g - .014, z)) for x, y, z in ((.105, .095, 1.38), (.045, .112, 1.33), (.004, .125, 1.16), (.004, .14, .93), (.13, .11, .93), (.135, .095, 1.15))], [tuple(range(6))], hexc(col))
        o = b.obj('wst', C.PM, False); o.data.transform(c['W'])
    return f
def suit(c):   # shirt triangle + tie
    up = c['up']; g = c['g']; b = B(); b.add([tuple(up(x, -y * g - .016, z)) for x, y, z in ((-.05, .07, 1.455), (.05, .07, 1.455), (.012, .125, 1.22), (-.012, .125, 1.22))], [(0, 1, 2, 3)], hexc('#F4F0E8')); b.add([tuple(up(x, -y * g - .022, z)) for x, y, z in ((-.014, .072, 1.45), (.014, .072, 1.45), (.018, .125, 1.24), (0, .13, 1.21), (-.018, .125, 1.24))], [(0, 1, 2, 3, 4)], hexc('#A33A48')); o = b.obj('sht', C.PM, False); o.data.transform(c['W'])
def lapel(c):
    up = c['up']; g = c['g']
    for i in (-1, 1): P.stroke(c['ink'], [up(i * .055, -.075 * g - .016, 1.45), up(i * .075, -.118 * g - .016, 1.34), up(i * .012, -.128 * g - .018, 1.20)], .0036)
    for z in (1.12, 1.02): ball(c['ink'], up(.03, -.132 * g - .016, z), .007, np.ones(3), 8)
HP_ = pal('#F4D9C2', '#3A2A2E', None, 1, '#43406E', '#6F6BA6', 1)
ADH = (.84, .92, 1.10)
CAST = dict(
 YOU=dict(sp=dict(h=1.52, g=.86, top='#2F62C8', hood=1, bulk=1.12, legs='#2D3A66', shoe='#E9E5E2', sole='#3A3A48', hem=.84), pal=HP_, badge=(49, 'red')),
 THEO=dict(sp=dict(h=1.56, g=.90, top='#D9A03A', bulk=1.06, legs='#5A4636', shoe='#7A3E34', collar='#F2EEE6', zip=1, hem=.86), pal=pal('#A06C4A', '#241C20', h_curls, .92, '#3A2620', '#7E5636'), hd=(.94, .94, 1.02), badge=(51, 'grn')),
 PIP=dict(sp=dict(h=1.14, g=.95, top='#E0685C', skirt=1, flare=1, legs='#E0685C', shoe='#F2EEE6', collar='#F6F0E6', hem=.8), pal=pal('#F4D9C2', '#3A2A2E', h_puffs((-.27, .06, .19, .125), (.27, .06, .19, .125)), 1.06, '#43406E', '#6F6BA6'), hd=(.96, .94, .98), hr=1.10),
 MUM=dict(sp=dict(h=1.66, g=.98, top='#5E9A8E', legs='#4A4E6A', shoe='#8A6A5A', fem=1, hem=.84, extra=apron('#F0E6D2')), pal=pal('#EFCBAE', '#4A332E', h_puffs((0, .10, .36, .13)), .88, '#4A3A5E', '#7E6E9A'), post=lashes, hd=ADH, hr=.86, badge=(62, 'grn')),
 OKAFOR=dict(sp=dict(h=1.66, g=1.24, top='#C9503E', legs='#4A3A4E', shoe='#3A2E34', fem=1, hem=.82, extra=apron('#F6EEDC')), pal=pal('#6E4636', '#2A2024', h_none, .84, '#2A1A16', '#6A4632'), hd=(.92, .94, 1.02), post=fem_(1), hr=.92, geo=lambda M: wrap_geo(M, '#E79A3A'), badge=(71, 'grn')),
 ISLA=dict(sp=dict(h=1.58, g=.84, top='#E58CAA', skirt=1, flare=1, legs='#C95F86', shoe='#F6F2EC', collar='#FFFFFF', fem=1, hem=.86), pal=pal('#F8DCC6', '#EBC766', h_pony, 1.0, '#3E6E8E', '#8EC0DA'), hd=(.88, .92, 1.04), post=lashes, badge=(99, 'grn')),
 VANCE=dict(sp=dict(h=1.76, g=.98, top='#ECEAF0', legs='#2C3350', shoe='#1E1F2C', collar='#2C3350', bulk=1.08, hem=.62, fem=1, extra=lapel), post=fem_(1), pal=pal('#C08A66', '#3A2228', h_vance, .88, '#33424E', '#6E8A9A'), hd=(.82, .92, 1.10), hr=.84, geo=lambda M: cap_geo(M), badge=(88, 'grn')),
 PHOTOG=dict(sp=dict(h=1.68, g=1.12, top='#EDE6DA', legs='#4A3E48', shoe='#2E262A', extra=waist('#7A4048')), pal=pal('#E9C2A2', '#C9C6C4', h_tufts, .74, '#4A4A4A', '#8A8A8A'), hd=(.90, .94, 1.08), hr=.88, post=lambda c: (glasses(c), stache(c), wrinkles(c)), badge=(74, 'grn')),
 MAYOR=dict(sp=dict(h=1.88, g=1.06, mu=1.06, top='#34406E', bulk=1.08, legs='#272E50', shoe='#1E1F2C', glove='#F4F1EC', hem=.8, extra=suit), pal=pal('#EBBE9E', '#D5D7DE', h_short, .76, '#3E5C78', '#7FA6C4'), hd=(.80, .92, 1.10), hr=.84, badge=(100, 'grn')),
 DAD=dict(sp=dict(h=1.80, g=1.0, top='#6E7A5A', legs='#4A4650', shoe='#3A3440', bulk=1.08, hem=.84, zip=1), pal=dict(HP_, es=.84), hd=(.86, .92, 1.08), hr=.86, post=stubble, badge=(48, 'red')),
 KID=dict(sp=dict(h=1.46, g=.95, top='#6E9A5E', legs='#4A5070', shoe='#3A3440', collar='#F2EEE6'), pal=pal('#E3B596', '#B5562E', h_short, .92, '#4A6A3E', '#86A66E'), badge=(82, 'grn')),
 GUARD=dict(sp=dict(h=1.84, g=1.12, mu=1.1, top='#3A4468', legs='#272E48', shoe='#1E1F2C', bulk=1.08), pal=pal('#B98262', '#2A2228', h_short, .74), hd=(.86, .92, 1.06), hr=.82, geo=lambda M: cap_geo(M), badge=(77, 'grn')))
EXC = [('#D9A98A', '#5A3E34'), ('#C58E6C', '#23202A'), ('#8A5A44', '#2A2024'), ('#EBC4A4', '#8A4A2C'), ('#6A4336', '#1E1A20'), ('#F2D2B6', '#C9A45A'), ('#B98262', '#352A2E'), ('#E0B79A', '#8A8480')]
EXT = ['#4C6FC0', '#3F8F6E', '#C9574E', '#D2B04A', '#7B6AB4', '#3E95A0', '#D0763E', '#8D8FA6', '#B0567E', '#6E8A4E']
EXH = [h_short, h_puffs((0, .02, .40, .15)), h_curls, h_short, h_puffs((-.27, .06, .20, .125), (.27, .06, .20, .125)), h_tufts, h_pony, h_short]
def extra(i, h=None, badge=False, kid=0):
    """extra number i of a varied population, same head style as the cast"""
    r = np.random.default_rng(100 + i); sk, hc = EXC[(i * 3) % 8]; fn = EXH[(i * 5 + 1) % 8]; fem = fn in (EXH[1], EXH[4], EXH[6]); sp = dict(h=h or (r.uniform(1.3, 1.5) if kid else r.uniform(1.6, 1.84)), g=r.uniform(.88, 1.0) if fem else r.uniform(.96, 1.16), top=EXT[(i * 7 + 2) % 10], legs=['#454A60', '#5A4A44', '#3C4258', '#6A6458'][i % 4], shoe=['#C9C6CC', '#3A3848', '#8A6A54'][i % 3], fem=fem, hem=.84, zip=i % 3 == 0, bulk=1.05, hood=i % 5 == 2)
    if fem and i % 2: sp.update(skirt=True, flare=True, legs=EXT[(i * 3 + 4) % 10])
    c = dict(sp=sp, pal=pal(sk, hc, fn, .84), hd=(.86 + .08 * (i % 2), .92, 1.06), hr=1.0 if kid else .85)
    if badge: c['badge'] = (int(r.integers(58, 97)), 'grn')
    if i % 7 == 3: c['post'] = glasses
    elif fem: c['post'] = lashes
    return c
# ---------------------------------------------------------------- poses (hands / feet in body space, scaled to height 1.75)
PO = dict(
 stand=dict(hL=(-.21, -.05, .86), hR=(.21, -.05, .86), fist=.5), cross=dict(hL=(.12, -.19, 1.2), hR=(-.12, -.21, 1.17), eL=(-1, -.2, -.6), eR=(1, -.2, -.6), fist=.6), hips=dict(hL=(-.17, -.10, .98), hR=(.17, -.10, .98), eL=(-1, .5, 0), eR=(1, .5, 0), fist=.7),
 point=dict(hL=(-.21, -.05, .86), hR=(.16, -.55, 1.36), fist=.9), pointup=dict(hL=(-.21, -.05, .86), hR=(.34, -.22, 1.72), fist=.8), phone=dict(hL=(-.20, -.05, .86), hR=(.10, -.30, 1.36), fist=.8), selfie=dict(hL=(-.20, -.05, .86), hR=(.22, -.42, 1.62), fist=.8),
 up2=dict(hL=(-.30, -.10, 1.86), hR=(.30, -.10, 1.86), eL=(-1, .1, -.2), eR=(1, .1, -.2)), cup=dict(hL=(-.10, -.26, 1.60), hR=(.10, -.26, 1.60), eL=(-1, .1, -.4), eR=(1, .1, -.4), fist=.2), face=dict(hL=(-.11, -.20, 1.60), hR=(.11, -.20, 1.60), eL=(-1, -.1, -.3), eR=(1, -.1, -.3), fist=0),
 hold=dict(hL=(-.09, -.32, 1.18), hR=(.09, -.32, 1.18), eL=(-1, .1, -.6), eR=(1, .1, -.6), fist=.7), holdR=dict(hL=(-.21, -.05, .86), hR=(.12, -.36, 1.26), fist=.8), give=dict(hL=(-.21, -.05, .86), hR=(.10, -.52, 1.20), fist=.6), behind=dict(hL=(-.08, .16, .98), hR=(.08, .16, .98), eL=(-1, .5, 0), eR=(1, .5, 0), fist=.8),
 chest=dict(hL=(-.21, -.05, .86), hR=(.04, -.18, 1.30), fist=.3), think=dict(hL=(.06, -.20, 1.12), hR=(.05, -.22, 1.46), eR=(1, -.2, -.8), fist=.7), shrug=dict(hL=(-.34, -.24, 1.20), hR=(.34, -.24, 1.20), eL=(-.6, .3, -1), eR=(.6, .3, -1), sway=0), droop=dict(hL=(-.19, -.06, .84), hR=(.19, -.06, .84), lean=.10, nod=.26, fist=.2),
 sit=dict(hL=(-.13, -.34, .64), hR=(.13, -.34, .64), pel=(0, 0, -.42), fL=(-.12, -.46, .085), fR=(.12, -.46, .085), fist=.4), hug=dict(hL=(-.10, -.40, 1.30), hR=(.10, -.40, 1.24), eL=(-1, 0, -.3), eR=(1, 0, -.3)), smile=dict(hL=(-.21, -.05, .86), hR=(.21, -.05, .86)), fix=dict(hL=(-.21, -.05, .86), hR=(.10, -.46, 1.62), fist=.75), kneel=dict(pel=(0, 0, -.42), fL=(-.12, -.40, .085), fR=(.12, .44, .12), hL=(-.12, -.34, .66), hR=(.14, -.44, .92)),
 run=None, walk=None)
# mood -> mouth shape, brow (+ = knitted, - = lifted), eye open bias
MD = dict(flat=('flat', 0, 0), smile=('smile', -.25, 0), grin=('grin', -.35, .0), happy=('grin', -.3, .95), sad=('sad', -.5, .12), worry=('wob', -.5, 0), shock=('o', -.9, -.1), angry=('flat', 1.0, .15), howl=('howl', -.3, .95), smug=('smile', .1, .35), dead=('flat', .2, .42), sleep=('flat', 0, 1), scream=('howl', -1, -.1), cry=('wob', -.6, .95), stern=('sad', .7, .12))
def merge(*D):
    o = {}
    for d in D: o.update(d or {})
    return o
LEGS0 = dict(pel=(0, 0, 0), fL=(-.10, 0, .085), fR=(.10, 0, .085))
def mix(a, b, u):
    o = dict(b)
    for k in set(a) | set(b):
        x, y = a.get(k), b.get(k)
        if k in LEGS0: x, y = x or LEGS0[k], y or LEGS0[k]   # no legs given means standing: the hips and feet travel instead of jumping
        if k in ('lean', 'nod', 'tilt'): x, y = x or 0, y or 0   # a missing bend means upright, so he straightens up again
        if isinstance(x, tuple) and isinstance(y, tuple): o[k] = tuple(np.array(x) * (1 - u) + np.array(y) * u)
        elif isinstance(x, (int, float)) and isinstance(y, (int, float)): o[k] = x * (1 - u) + y * u
        elif y is None: o[k] = x
    return o
_seed = {}
def runp(t, T=.50):
    """real running cycle (front = -y): heel kick, high knee, both feet off the ground twice a cycle, arms bent and pumping"""
    r = {}; K = [(0, -.34, .085), (.16, .04, .085), (.32, .42, .16), (.46, .56, .50), (.62, .22, .56), (.78, -.30, .42), (.90, -.50, .22), (1, -.34, .085)]
    for i, o in ((-1, 0), (1, .5)):
        p = (t / T + o) % 1; y = float(np.interp(p, [k[0] for k in K], [k[1] for k in K])); z = float(np.interp(p, [k[0] for k in K], [k[2] for k in K])); r['fL' if i < 0 else 'fR'] = (.09 * i, y, z)
        a = math.cos(2 * math.pi * (p - .45)); r['hL' if i < 0 else 'hR'] = (.20 * i - .07 * i * max(0, a), -.10 - .34 * a, 1.14 + .20 * a)   # hand is forward while its own leg is back
    r['pel'] = (0, -.04, -.07 + .11 * abs(math.sin(2 * math.pi * (t / T + .02)))); r['fist'] = .8; r['lean'] = .30; return r
def who(name, x=0, y=0, yaw=0, pose='stand', mood='flat', z=0, look=(0, 0), talk=False, curse=(0, 0, 0), badge=None, bag_=False, vox=None, bust=False, blink=None, head=1, nohat=False, post=None, geo=None, hair=None, palx=None, lw=1.0, hs_=1.0, spx=None, headx=None, gait=1.0, **kw):
    """place a character. pose = name or dict (or (a, b, u) blend). kw overrides pose keys (nod, tilt, yawH, hL...)"""
    c = CAST[name] if isinstance(name, str) else name; nm = name if isinstance(name, str) else 'ex%d' % (abs(hash(str(c['sp']))) % 999); t = C.t; sd = (sum(map(ord, nm)) * .37) % 5; sp = dict(c['sp'], ball=1, skin=c['pal']['skin']); sp.update(spx or {}); s = sp['h'] / 1.75
    if pose == 'run': p = runp(t * gait + sd)
    elif pose == 'walk': p = walk(t * gait + sd, .96, .31); p['fist'] = .7; p['lean'] = .05
    elif isinstance(pose, tuple): p = mix(PO[pose[0]] if isinstance(pose[0], str) else pose[0], PO[pose[1]] if isinstance(pose[1], str) else pose[1], pose[2])
    else: p = dict(PO[pose] if isinstance(pose, str) else pose)
    br = math.sin(t * 2.3 + sd); p.update(kw); pl = p.get('pel', (0, 0, 0)); p['pel'] = (pl[0], pl[1], pl[2] + .003 * br); p['tilt'] = p.get('tilt', 0) + .014 * math.sin(t * 1.3 + sd)
    m_, bw, op = MD[mood]; ph = (t + sd) % 2.6; bl = max(max(0, op) if op < .9 else 1, 1 - abs(ph - .3) / .09) if blink is None else blink; tk = 0
    ya = (yaw + 180) % 360 - 180   # side view: the head turns a little to the camera so the face stays readable
    if 62 < abs(ya) <= 118 and 'yawH' not in p and head: p['yawH'] = -math.copysign(min(36, abs(ya) - 52), ya)
    if talk: v = voice(); tk = (.25 + .85 * v) if v > .10 else 0; p['nod'] = p.get('nod', 0) - .05 * v
    hr = hs_ * c.get('hr', 1.0) * (1.13 if c.get('hr', 1) > .95 else 1.08) * .205 / RB; hd = Matrix.Diagonal((*c.get('hd', (.92, .94, 1.04)), 1)); cz = c.get('hz', .080 if c.get('hr', 1) > .95 else .042); pl_ = dict(c['pal'], **(palx or {})); vx = vox or C.vox
    if hair: pl_['hairfn'] = hair
    def hf(h):
        if not head: return
        MM = h['W'] @ h['HM'] @ A_(0, 0, cz) @ SC(hr) @ hd; cp, pp = c.get('post'), post; gg = geo
        if headx: MM = MM @ headx
        cursed(curse, t, C.PM, C.FL, MM, vox=max(.0085, vx * 1.05 / hr / s * .62), lw=1.15 * lw, blink=bl, look=look, pal=pl_, mouth=tk, brow=bw + p.get('brow', 0), ms=m_, post=(lambda q: (cp and cp(q), pp and pp(q))) if (cp or pp) else None, geo=gg, nm=nm)
        if c.get('geo') and not nohat: c['geo'](MM)
        h['pose']['_MM'] = MM
    p['head'] = hf; ex0 = sp.get('extra')
    def ex(q): ex0 and ex0(q); bag_ and bag(q)
    sp['extra'] = ex; sp['bust'] = bust; sp['hv'] = max(.0042, vx * .62)
    bd = c.get('badge') if badge is None else badge
    if bd: sp['badge'] = bd
    ctx = P.human(sp, p, (x, y, z), yaw, vx, 1.05 * lw, (C.PM, C.FL), name=nm); ctx['MM'] = p.get('_MM'); ctx['hand'] = {i: ctx['W'] @ ctx['grip'][i] for i in (-1, 1)}; ctx['headc'] = ctx['W'] @ (ctx['hd'] + Vector((0, 0, cz))); ctx['yaw'] = yaw; return ctx
def mini(i, x, y, yaw=0, pose='stand', mood='flat', z=0, vox=.017, **kw):   # cheap far extra (drawn small head)
    r = np.random.default_rng(300 + i); hs = ['short', 'bun', 'short', 'afro', 'fringe', 'short', 'spike', 'bun'][i % 8]; sp = dict(h=r.uniform(1.6, 1.84), g=r.uniform(.94, 1.1), hs=1.25, skin=P.SK[(i * 5) % 6], hair=(hs, P.HR[(i * 7) % 6]), top=EXT[(i * 3) % 10], legs=P.LG[(i * 2) % 5], bulk=1.06, zip=i % 3 == 0, hem=.86, badge=(int(r.integers(58, 97)), 'grn'), shoe=['#C9C6CC', '#3A3848', '#8A8794'][i % 3])
    p = walk(C.t + i * .37) if pose == 'walk' else dict(PO[pose] if isinstance(pose, str) else pose); p.update(kw); p['mood'] = mood; p['tilt'] = p.get('tilt', 0) + .03 * math.sin(C.t * 2 + i); return P.human(sp, p, (x, y, z), yaw, vox, 1.4, (C.PM, C.FL), name=f'm{i}')
# ---------------------------------------------------------------- props. M = world matrix of the prop (front = -y)
def put_(b, name, M, mat=None, smooth=True, line=True):
    o = b.obj(name, mat or C.PM, smooth); o.data.transform(M)
    if not line: o.lineart.usage = 'OCCLUSION_ONLY'
    return o
def hexv(c): return hexc(c) if isinstance(c, str) else c
def bx(M, lo, hi, col, bev=.006, mat=None, name='bx'): b = B(); box(b, lo, hi, hexv(col), bev); return put_(b, name, M, mat, False)
def cyl(M, r, h, col, n=24, mat=None, r2=None): b = B(); K.lathe(b, [(0, 0), (r, 0), (r2 or r, h), (0, h)], hexv(col), n); return put_(b, 'cy', M, mat)
def quad(M, w, h, col, y=0, mat=None, line=False):
    b = B(); b.add([(-w/2, y, -h/2), (w/2, y, -h/2), (w/2, y, h/2), (-w/2, y, h/2)], [(0, 1, 2, 3)], hexv(col)); return put_(b, 'q', M, mat or toon('vflat', flat=True, haze=False), False, line)
def tx(body, size, col, M, font='arialbd', y=-.004): o = text(body, size, col, M @ A_(0, y, 0), font); o.visible_shadow = False; return o
def ov(M, rx, rz, col, y=0, n=40, a0=0, a1=2 * math.pi): b = B(); b.add([(rx * math.cos(q), y, rz * math.sin(q)) for q in np.linspace(a0, a1, n + 1)[:-1]], [list(range(n))], hexv(col)); return put_(b, 'ov', M, toon('vflat', flat=True, haze=False), False, False)
def line(M, pts, w=.004, col=None): b = B(); P.stroke(b, [(p[0], p[1] if len(p) > 2 else 0, p[-1]) for p in pts], w); o = put_(b, 'ln', M, C.FL['ink'] if not col else G('l', col), False, False); o.lineart.usage = 'EXCLUDE'; return o
def pop(t, t0, a=.25): return 0 if t < t0 else 1 + a * math.exp(-(t - t0) * 7) * math.cos((t - t0) * 16)
def board(M, rows, w=.8, h=.48, col='#232738', post=0):
    """number board in the world: rows = [(text, size, colour, x, z)]"""
    bx(M, (-w/2, 0, -h/2), (w/2, .07, h/2), col, .02); bx(M, (-w/2 - .015, .012, -h/2 - .015), (w/2 + .015, .075, h/2 + .015), '#59657C', .02)
    for s_, sz, c_, x, z in rows:
        if sz > .002: tx(s_, sz, c_, M @ A_(x, -.006, z), 'ariblk')
    if post: cyl(M @ A_(0, .05, -h/2 - post), .035, post, '#4A5170', 14)
def lamppost(x, y, turn=0, tilt=0, hot=0, H=2.5, lens=None, beam=None, side=1):
    """scanner lamppost. turn = eye swing left/right (deg), tilt = look down (deg). lens: colour. returns lens world position"""
    PCc = hexc('#4A5170'); q = B(); tube(q, [(0, 0, 0), (0, 0, H)], .052, PCc, 14); K.lathe(q, [(.14, 0), (.14, .2), (.1, .3), (.075, .42), (.052, .8)], PCc, 20); arc = [(-side * .62 * (1 - math.cos(u)), 0, H + .34 * math.sin(u)) for u in np.linspace(0, math.pi * .62, 12)]; tube(q, arc, .042, PCc, 12); hx, hz = arc[-1][0] - side * .05, arc[-1][2] - .16; tube(q, [arc[-1], (hx, 0, hz)], .035, PCc, 10); put_(q, 'post', A_(x, y, 0))
    D = A_(x + hx, y, hz) @ RZ(turn) @ RX(-(58 - tilt)); return eye(D, lens or ('#FF4A55' if hot else '#63E0E6'))
def eye(D, lens='#63E0E6', s=1.0):   # scanner head: looks along local -z
    D = D @ SC(s); b = B(); ball(b, (0, 0, -.03), .165, hexc('#D3D7E2'), 28, (1.12, .95, .95)); box(b, (-.05, .10, .02), (.05, .2, .1), hexc('#9BA3BA'), .02); K.lathe(b, [(.12, -.10), (.118, -.17), (.112, -.20)], hexc('#262A3C'), 24); tube(b, [(.10 * math.cos(q), .10 * math.sin(q), -.205) for q in np.linspace(0, 2 * math.pi, 33)[:-1]], .016, hexc('#262A3C'), 8, True); put_(b, 'eye', D); b = B(); b.add([(.088 * math.cos(q), .088 * math.sin(q), -.215) for q in np.linspace(0, 2 * math.pi, 25)[:-1]], [list(range(24))], np.ones(3)); put_(b, 'lens', D, G('lens', lens), False, False); b = B(); b.add([(.022 * math.cos(q) - .028, .022 * math.sin(q) + .03, -.220) for q in np.linspace(0, 2 * math.pi, 13)[:-1]], [list(range(12))], np.ones(3)); put_(b, 'glint', D, C.FL['white'], False, False); return D @ Vector((0, 0, -.23))
def beam(p0, p1, r=.2, col='#FF3B48', a=.28):   # flat light cone from p0 to p1, facing the camera
    p0, p1 = Vector(p0), Vector(p1); v = p1 - p0; f = C.fwd; pr = v.cross(f).normalized(); b = B(); b.add([tuple(p0 + pr * .03), tuple(p0 - pr * .03), tuple(p1 - pr * r), tuple(p1 + pr * r)], [(0, 1, 2, 3)], np.ones(3)); put_(b, 'beam', Matrix(), alpha('b' + col, col, a), False, False).lineart.usage = 'EXCLUDE'
def phone(M, scr='#8FD0E6', s=1.0): M = M @ SC(s); bx(M, (-.04, -.006, -.08), (.04, .006, .08), '#1B1D28', .008); quad(M, .068, .138, scr, -.0075)
def mirror(M, r=.07, face=None):   # Theo's pocket mirror, round with a handle
    b = B(); tube(b, [(r * math.cos(q), 0, r * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 33)[:-1]], r * .16, hexc('#C99A45'), 10, True); put_(b, 'mr', M); ov(M, r, r, '#CFE6E8', -.002); ov(M @ RZ(180), r, r, '#A87C32', -.002); ov(M @ A_(-r * .25, 0, r * .25), r * .12, r * .34, '#F4FBFB', -.005); b = B(); tube(b, [(0, -.006, -r * .95), (0, -.006, -r * 2.2)], .010, hexc('#A87C32'), 10); put_(b, 'hdl', M)
def croissant(M, s=1.0):
    b = B()
    for i in range(9): u = (i - 4) / 4; r = .040 * (1 - .62 * abs(u) ** 1.6) + .006; ball(b, (.085 * math.sin(u * 1.35), 0, -.055 * (1 - math.cos(u * 1.35)) * 1.6 + .02), r, hexc('#D9963E' if i % 2 else '#E6AE58'), 16, (.72, .95, 1))
    put_(b, 'cro', M @ SC(s))
def paperbag(M, s=1.0, croi=True, open_=1):
    M = M @ SC(s); b = B(); n = 12; w, d, h = .075, .045, .19; ring_ = lambda z, k, j: [(k * w * (1 if abs(math.cos(q)) > .7 else abs(math.cos(q)) / .7) * np.sign(math.cos(q)), k * d * (1 if abs(math.sin(q)) > .7 else abs(math.sin(q)) / .7) * np.sign(math.sin(q)), z + j * (.010 if i % 2 else 0)) for i, q in enumerate(np.linspace(0, 2 * math.pi, 25)[:-1])]
    R_ = [ring_(0, .92, 0), ring_(.06, 1, 0), ring_(.13, .96, 0), ring_(h, 1.04, 1)]; m = 24; V_ = sum(R_, []); b.add(V_, [(r * m + i, r * m + (i + 1) % m, (r + 1) * m + (i + 1) % m, (r + 1) * m + i) for r in range(3) for i in range(m)] + [tuple(range(m))[::-1]], hexc('#C99B66')); o = put_(b, 'pbag', M, C.PM, False); line(M, [(-.03, -d - .004, .05), (-.02, -d - .004, .10), (-.034, -d - .004, .15)], .002); line(M, [(.03, -d - .004, .03), (.024, -d - .004, .09)], .002)
    if croi: croissant(M @ A_(0, 0, h + .012) @ RY(18), .82)
def paper(M, w=.21, h=.28, col='#F6F1E2', curl=.01):
    b = B(); n = 6; V_ = [((i / n - .5) * w, -curl * math.sin(math.pi * i / n) - curl * .6 * math.sin(2.2 * j / n), (j / n - .5) * h) for j in range(n + 1) for i in range(n + 1)]; b.add(V_, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], hexc(col)); return put_(b, 'pap', M, C.PM)
def doodle(M, kind, s=1.0, y=-.022, u=1.0, col=None):
    """Pip's crayon drawings on a sheet, u = how much is drawn (0..1)"""
    L = []; ci = lambda x, z, r, a0=0, a1=6.4, n=18: [(x + r * math.cos(q), z + r * math.sin(q)) for q in np.linspace(a0, a1, n)]; I = '#3A3444'; R = '#D8484E'; O = '#E0903A'; BL = '#3E6EC0'; YE = '#E2B32E'
    heart = lambda x, z, r: [(x + r * .95 * math.sin(q) ** 3, z + r * (.80 * math.cos(q) - .32 * math.cos(2 * q) - .12 * math.cos(3 * q) - .06 * math.cos(4 * q))) for q in np.linspace(0, 6.3, 26)]
    stick = lambda x, z, k=1: [([(x, z), (x, z - .06 * k)], I), ([(x - .03 * k, z - .015 * k), (x, z - .022 * k), (x + .03 * k, z - .012 * k)], I), ([(x - .02 * k, z - .10 * k), (x, z - .06 * k), (x + .02 * k, z - .10 * k)], I)]
    if kind == 'sneeze': L = [(ci(-.02, .03, .028), I), (ci(-.03, .035, .003), I), (ci(-.008, .035, .003), I), (ci(-.018, .017, .007), I)] + stick(-.02, 0, .9) + [([(.018, .03 + .5 * d), (.05, .03 + d * 1.6), (.085, .03 + d * 2.6)], BL) for d in (-.02, -.008, .006, .02)] + [(ci(.06 + .012 * i, .03 + .02 * math.sin(i * 2.4), .004), BL) for i in range(3)]
    if kind == 'heart': L = [(heart(0, .055, .055), R), (heart(0, .055, .040), R)] + stick(0, -.005, 1.1) + [(ci(.05, -.03, .012, .3, 3.4), O)]
    if kind == 'crown': L = [([(-.03, .0), (-.032, .055), (.032, .055), (.03, 0), (-.03, 0)], O), ([(-.034, .062), (-.036, .095), (-.016, .075), (0, .10), (.016, .075), (.036, .095), (.034, .062), (-.034, .062)], YE), (ci(-.012, .03, .004), I), (ci(.012, .03, .004), I)] + stick(0, -.002, 1.0)
    if kind == 'jaw': L = [([(-.03, .07), (.03, .07), (.045, .01), (.04, -.015), (-.04, -.015), (-.045, .01), (-.03, .07)], I), (ci(-.012, .045, .004), I), (ci(.012, .045, .004), I), ([(-.02, .005), (.02, .005)], R)] + stick(0, -.016, .8)
    if kind == 'puppy': L = [(ci(0, .04, .035), I), (ci(-.013, .045, .010), BL), (ci(.013, .045, .010), BL), ([(-.032, .06), (-.055, .03), (-.045, .0)], O), ([(.032, .06), (.055, .03), (.045, .0)], O)] + stick(0, .004, .9)
    if kind == 'sun': L = [(ci(0, .03, .03), YE)] + [([(.04 * math.cos(a), .03 + .04 * math.sin(a)), (.062 * math.cos(a), .03 + .062 * math.sin(a))], YE) for a in np.linspace(0, 6.28, 11)[:-1]]
    if kind == 'scrib': L = [([(.028 * math.cos(q * 1.9) + .008 * math.sin(q * 5), .04 + .03 * math.sin(q * 2.3) + .006 * math.cos(q * 4)) for q in np.linspace(0, 26, 90)], I)] + stick(0, .008, 1)
    n = len(L) * u
    for i, (p, c_) in enumerate(L):
        if i >= n: break
        m = len(p) if i + 1 <= n else max(2, int(len(p) * (n - i)))
        if m >= 2: line(M @ SC(s), [(x, y / s, z) for x, z in p[:m]], .0034, col or c_)
def envelope(M, s=1.0): M = M @ SC(s); bx(M, (-.11, -.006, -.07), (.11, .006, .07), '#C8424A', .004); line(M, [(-.105, -.009, .065), (0, -.009, -.012), (.105, -.009, .065)], .003); ov(M @ A_(0, 0, -.012), .020, .020, '#F2D27A', -.012)
def gavel(M, s=1.0): M = M @ SC(s); b = B(); tube(b, [(0, 0, 0), (0, 0, .30)], [.014, .011], hexc('#A5683A'), 12); tube(b, [(-.075, 0, .32), (-.055, 0, .32), (-.052, 0, .32), (.052, 0, .32), (.055, 0, .32), (.075, 0, .32)], [.052, .052, .042, .042, .052, .052], hexc('#7E4A2A'), 18); put_(b, 'gav', M)
def camera_box(M, flash=0):   # old bellows camera on a tripod
    b = B(); [tube(b, [(0, 0, 1.12), (.42 * math.cos(a), .36 * math.sin(a), 0)], .018, hexc('#7A5A3A'), 9) for a in (-.6, math.pi + .6, math.pi / 2)]; put_(b, 'tri', M); bx(M, (-.20, 0, 1.12), (.20, .22, 1.50), '#6E4632', .015); bx(M, (-.15, -.12, 1.17), (.15, 0, 1.45), '#3A2E34', .02); bx(M, (-.13, -.18, 1.19), (.13, -.12, 1.43), '#8A5E3E', .012); b = B(); K.lathe(b, [(0, 0), (.085, 0), (.085, .06), (.060, .06), (.060, .02), (0, .02)], hexc('#C9A54E'), 28); put_(b, 'lns', M @ A_(0, -.18, 1.31) @ RX(90)); ov(M @ A_(0, 0, 1.31), .058, .058, '#2E3A5A', -.205); ov(M @ A_(-.02, 0, 1.33), .014, .018, '#D8E6F6', -.208); b = B(); tube(b, [(.26, .1, 1.40), (.26, .1, 1.74)], .012, hexc('#59657C'), 8); put_(b, 'fl', M); b = B(); K.lathe(b, [(.02, 0), (.11, .05), (.12, .055)], hexc('#D3D7E2'), 24); put_(b, 'dish', M @ A_(.26, .06, 1.78) @ RX(90)); ov(M @ A_(.26, 0, 1.78), .06, .06, '#FFF6D0' if flash else '#B8BECE', .02)
def umbrella(M, col='#C9574E', R=.6): P.umbrella(M @ Vector((0, 0, 0)), (.05, -.08), col, C.PM, C.FL, R=R, name='um')
def glove(M, s=1.0, col='#F6F3EE'):
    q = B(); M = M @ SC(s); ball(q, (0, 0, 0), .05, np.ones(3), 20, (1, .42, 1.1)); [P.limb(q, [Vector((x, 0, .03)), Vector((x * 1.35, 0, .085)), Vector((x * 1.5, -.006, .085 + l))], [.0165, .0155, .0135], 12) for x, l in ((-.034, .035), (-.012, .05), (.012, .048), (.033, .03))]; P.limb(q, [Vector((.04, 0, -.01)), Vector((.075, 0, .02)), Vector((.088, -.004, .055))], [.018, .016, .013], 12); P.limb(q, [Vector((0, 0, -.03)), Vector((0, 0, -.10))], [.040, .046], 16); o = P.fuse(q, 'glv', C.PM, col, .0045, 3); o.data.transform(M); col == '#F6F3EE' and [line(M, [(x, -.024, .03), (x * 1.1, -.024, -.01)], .0022, '#8A8494') for x in (-.022, 0, .022)]; col == '#F6F3EE' and line(M, [(-.04, -.045, -.078), (0, -.048, -.084), (.04, -.045, -.078)], .0025, '#C9A54E')
def pigeon(M, mood='flat', wing=0, s=1.0):
    M = M @ SC(s); q = B(); ball(q, (0, 0, .13), .085, np.ones(3), 24, (.82, 1.35, .95)); P.limb(q, [Vector((0, -.06, .16)), Vector((0, -.095, .235)), Vector((0, -.10, .29))], [.062, .046, .050], 16); ball(q, (0, -.105, .300), .060, np.ones(3), 24, (.95, 1.0, .95)); P.limb(q, [Vector((0, .08, .13)), Vector((0, .20, .10))], [.05, .022], 12); o = P.fuse(q, 'pg', C.PM, '#8E9AB4', .006, 5); o.data.transform(M); q = B()
    for i in (-1, 1): ball(q, (i * (.075 + .10 * wing), .03, .14 + .10 * wing), .07, hexc('#6C7896'), 18, (.32 + wing, 1.35, .75))
    ball(q, (0, -.105, .215), .044, hexc('#5E9A8A'), 16, (1.05, .9, .6)); put_(q, 'wg', M); q = B(); K.lathe(q, [(.015, 0), (.010, .025), (0, .042)], hexc('#E2A04A'), 12); put_(q, 'bk', M @ A_(0, -.158, .285) @ RX(100)); [(ov(M @ A_(i * .027, 0, .316), .017, .018, '#FFB45A', -.163), ov(M @ A_(i * .025, 0, .316), .0085, .0095, '#1A1620', -.166)) for i in (-1, 1)]
    if mood == 'angry': [line(M, [(i * .008, -.168, .330), (i * .044, -.166, .344)], .003) for i in (-1, 1)]
    q = B(); [tube(q, [(i * .03, 0, .06), (i * .03, -.01, 0), (i * .03, -.05, .003)], .006, hexc('#D8745A'), 7) for i in (-1, 1)]; put_(q, 'lg', M)
def dog(M, kind='pug', mood='flat', s=1.0, t=0):
    M = M @ SC(s); fur, mask = ('#D9B48A', '#3E3236') if kind == 'pug' else ('#F2EDE4', '#F2EDE4') if kind == 'poodle' else ('#C98A4A', '#F2E6D2'); q = B(); ball(q, (0, .10, .20), .14, np.ones(3), 24, (.85, 1.25, .92)); [P.limb(q, [Vector((i * .075, y, .16)), Vector((i * .08, y - .01, .03))], [.045, .040], 12) for i in (-1, 1) for y in (0, .20)]; ball(q, (0, -.04, .37), .125, np.ones(3), 28, (1.02, .92, .92)); [ball(q, (.03 * math.cos(3 * j), .27 + .015 * j, .27 + .02 * j), .03, np.ones(3), 10) for j in range(3)]
    if kind == 'poodle': [ball(q, (.09 * math.cos(a), -.01 + .05 * math.sin(a), .48 + .02 * math.sin(a * 2)), .065, np.ones(3), 12) for a in np.linspace(0, 6.28, 9)[:-1]]; [ball(q, (i * .135, -.01, .34), .06, np.ones(3), 12, (.7, .8, 1.4)) for i in (-1, 1)]
    o = P.fuse(q, 'dg', C.PM, fur, .008, 5); o.data.transform(M); q = B(); ball(q, (0, -.125, .335), .070, hexc(mask), 20, (1.1, .75, .85)); [ball(q, (i * .105, -.05, .45 if kind != 'poodle' else .30), .045, hexc(mask if kind == 'pug' else fur), 14, (.8, .35, 1.1)) for i in (-1, 1)]; put_(q, 'msk', M)
    for i in (-1, 1):
        b = B(); ball(b, (i * .056, -.130, .395), .030, hexc('#1C171C'), 18, (1, .6, 1)); put_(b, 'ey', M, toon('vflat', flat=True, haze=False), True, True); ov(M @ A_(i * .056 - .008, 0, .405), .009, .010, '#FFFFFF', -.151)
        if mood == 'sad': line(M, [(i * .03, -.128, .447), (i * .075, -.112, .434)], .0045)
    b = B(); ball(b, (0, -.180, .358), .020, hexc('#1C171C'), 14, (1.3, .7, .9)); put_(b, 'ns', M, toon('vflat', flat=True, haze=False)); line(M, [(-.040, -.176, .305), (-.012, -.186, .316), (0, -.188, .330), (.012, -.186, .316), (.040, -.176, .305)] if mood == 'sad' else [(-.040, -.176, .322), (-.014, -.186, .308), (0, -.188, .325), (.014, -.186, .308), (.040, -.176, .322)], .0045)
def cat(M, s=1.0, t=0, crown=0):
    M = M @ SC(s); q = B(); ball(q, (0, .06, .16), .12, np.ones(3), 24, (.95, 1.0, 1.25)); ball(q, (0, 0, .36), .105, np.ones(3), 26, (1.12, .92, .92)); [q.add([(i * .035, .0, .43), (i * .108, .0, .42), (i * .092, .02, .52), (i * .06, .05, .44)], [(0, 1, 2), (1, 3, 2), (0, 2, 3), (0, 3, 1)], np.ones(3)) for i in (-1, 1)]; [ball(q, (i * .06, -.05, .035), .036, np.ones(3), 12, (1, 1.3, .8)) for i in (-1, 1)]; P.limb(q, [Vector((.09, .12, .06)), Vector((.21, .10, .05)), Vector((.25, .06, .16 + .03 * math.sin(t * 2)))], [.034, .030, .022], 12); o = P.fuse(q, 'ct', C.PM, '#4A4654', .007, 4); o.data.transform(M); q = B(); ball(q, (0, -.045, .20), .07, hexc('#EDE8E4'), 16, (.9, .7, 1.2)); ball(q, (0, -.075, .325), .042, hexc('#EDE8E4'), 16, (1.2, .7, .7)); put_(q, 'bib', M)
    for i in (-1, 1): ov(M @ A_(i * .046, 0, .375), .024, .017, '#E8C84A', -.100); ov(M @ A_(i * .046, 0, .375), .006, .016, '#1A1620', -.103); line(M, [(i * .018, -.105, .388), (i * .046, -.106, .396), (i * .075, -.098, .388)], .0045); [line(M, [(i * .04, -.112, .325 + d), (i * .13, -.09, .33 + 2 * d)], .0018) for d in (-.008, .006)]
    ov(M @ A_(0, 0, .345), .010, .007, '#D8788A', -.112)
def sheetmirror(M, w=1.0, h=2.2, cover=1.0, glow='#A9BEE6'):
    """the Last Mirror: tall gold frame; cover 1 = cloth down, 0 = bare"""
    b = B(); n = 48; O = []; I = []
    for i in range(n): q = 2 * math.pi * i / n; sx = abs(math.cos(q)) ** .5 * np.sign(math.cos(q)); sz = abs(math.sin(q)) ** .5 * np.sign(math.sin(q)); O.append((sx * (w/2 + .10), 0, h/2 + .12 + sz * (h/2 + .10))); I.append((sx * w/2, -.03, h/2 + .12 + sz * h/2))
    b.add(O, [list(range(n))], hexc('#C99A45')); b.add(O + [(x, .1, z) for x, y, z in O], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], hexc('#A87C32')); [ball(b, (x, -.02, z), .055, hexc('#E2BE6A'), 14) for x, z in ((0, h + .24), (-.16, h + .20), (.16, h + .20))]; put_(b, 'fr', M); b = B(); b.add(I, [list(range(n))], hexc(glow)); put_(b, 'gl', M, toon('vflat', flat=True, haze=False), False, False)
    if cover > .02:
        b = B(); m, k = 16, 40; V_ = []
        for r in range(m + 1):
            v = r / m
            for j in range(k + 1): u = j / k - .5; V_.append((u * (w + .34 + .22 * v), -.10 - .06 * math.sin(j * 1.25) * (.3 + v) - .10 * v, (h + .34) - v * (h + .30) * cover - .10 * (2 * u) ** 2 * (1 - v)))
        b.add(V_, [(r * (k + 1) + j, (r + 1) * (k + 1) + j, (r + 1) * (k + 1) + j + 1, r * (k + 1) + j + 1) for r in range(m) for j in range(k)], hexc('#C9C4D6')); put_(b, 'cl', M)
def glasst(M, s=1): M = M @ SC(s); b = B(); K.lathe(b, [(.035, 0), (.045, .13)], hexc('#BFE0EA'), 20); K.lathe(b, [(0, .002), (.036, .004), (.042, .09), (0, .09)], hexc('#E07A5A'), 20); put_(b, 'gls', M); b = B(); tube(b, [(0, 0, .02), (.012, 0, .15), (.05, -.01, .22)], .006, hexc('#F2EEE6'), 8); put_(b, 'str', M)
def splash(M, t, n=9, s=1.0, col='#CFE6F0'):
    if t < 0 or t > .9: return
    b = B()
    for i in range(n): a = math.pi * (.12 + .76 * i / (n - 1)); v = 1.5 * s * (1 + .25 * (i % 2)); x, z = math.cos(a) * v * t * .6, math.sin(a) * v * t - 3.2 * t * t; ball(b, (x, 0, z), .022 * s * (1 - t * .6), hexc(col), 10, (1, 1, 1.5))
    put_(b, 'spl', M)
def tears(c, u, w=.006):   # post hook helper: drops running down
    for i in (-1, 1): z = .0 - .16 * ((C.t * .7 + (.4 if i > 0 else 0)) % 1) * u; c['poly']('white', c['el'](i * .105, z, w, w * 1.6), .010); c['st']('pore', [(i * .105, .0), (i * .108, z)], .0016)
def scribface(c, u=1.0, seed=2, col=None):
    """the mayor's true face: a dark scribble over everything"""
    r = np.random.default_rng(seed + int(C.t * 6) % 3); n = int(150 * u)
    if n > 4: c['st']('ink', [(.135 * math.cos(q * 1.93) * r.uniform(.75, 1.05) + .02 * math.sin(q * 5), -.02 + .185 * math.sin(q * 2.31) * r.uniform(.8, 1.05)) for q in np.linspace(0, 60 * u, n)], .0075, .030)
def bagon(M, eyes=1, crown=0, s=1.0, badge=None, mood=0):   # paper bag worn on a head (M = head matrix from who()['MM'])
    M = M @ SC(s); b = B(); m = 28; w, d = .33, .31
    def rg(z, k, j=0): return [(k * w * min(1, abs(math.cos(q)) / .72) * np.sign(math.cos(q)), k * d * min(1, abs(math.sin(q)) / .72) * np.sign(math.sin(q)), z + (j * (.02 if i % 2 else 0))) for i, q in enumerate(np.linspace(0, 2 * math.pi, m + 1)[:-1])]
    V_ = rg(-.36, 1.02, 1) + rg(-.10, .99) + rg(.18, 1.01) + rg(.44, .97) + rg(.455, .90); b.add(V_, [(r * m + i, r * m + (i + 1) % m, (r + 1) * m + (i + 1) % m, (r + 1) * m + i) for r in range(4) for i in range(m)] + [[4 * m + i for i in range(m)]], hexc('#C99B66')); put_(b, 'hbag', M, C.PM, False)
    for i in (-1, 1): line(M, [(i * .24, -d - .012, .34), (i * .20, -d - .012, .12), (i * .25, -d - .012, -.14)], .0045)
    if eyes:
        for i in (-1, 1): ov(M @ A_(i * .115, 0, .06), .052, .060, '#2A2230', -d - .012); bk = (C.t + 1) % 2.7 < .12; bk or ov(M @ A_(i * .115 - .012, 0, .075), .016, .020, '#FFFFFF', -d - .016)
        if mood < 0: [line(M, [(i * .06, -d - .016, .165), (i * .17, -d - .016, .135)], .007) for i in (-1, 1)]
def tree(x, y, h, r, sd=1, cols=('#7E9A52', '#8CA85A', '#728E4C')):
    q = B(); rr = np.random.default_rng(sd); tube(q, [(x, y, 0), (x + .06, y, h * .5), (x - .04, y, h)], [.16, .11, .08], hexc('#7A5A4A'), 10); l = B()
    for i in range(20): u = rr.normal(size=3); u /= np.linalg.norm(u); k = r * rr.uniform(.3, .85); ball(l, (x + u[0] * k * 1.1, y + u[1] * k * .6, h + r * .35 + u[2] * k * .8), r * rr.uniform(.34, .5), np.ones(3), 16)
    q.obj('tr', C.SET); P.fuse(l, 'lf', toon('leaf', shadow=(.55, .60, .68), rim_amt=0), cols[1], .07, 2)

def HM(c, i=1, dx=0, dy=0, dz=0): return A_(*c['hand'][i]) @ RZ(c['yaw']) @ A_(dx, dy, dz)   # frame at a hand
def fly(t, t0, t1, a, b, up=0): u = ss(t, t0, t1); return tuple(a[i] + (b[i] - a[i]) * u + (up * 4 * u * (1 - u) if i == 2 else 0) for i in range(len(a)))
def chair(x, y, yaw=0, col='#7E4A32'): bx(A_(x, y, 0) @ RZ(yaw), (-.23, -.02, 0), (.23, .40, .44), col, .02); bx(A_(x, y, 0) @ RZ(yaw), (-.23, .36, .44), (.23, .42, .95), col, .02)
def lamps(xs, y, turn, hot=0, H=2.6, **k): return [lamppost(x, y, turn(x) if callable(turn) else turn, hot=hot, H=H, side=1 if x > 0 else -1, **k) for x in xs]
def limitline(M, w=2.0): bx(M, (-w/2, 0, -.012), (w/2, .02, .012), '#E2C25A', 0); tx('LIMIT 50', .10, '#E2C25A', M @ A_(w/2 - .28, 0, .08), 'ariblk')

def finger(M, col, sleeve='#D9A03A'):   # pointing hand for close-ups: tip at the origin, arm comes from the lower right
    q = B(); P.limb(q, [Vector((0, 0, 0)), Vector((.030, .01, -.022)), Vector((.062, .02, -.048))], [.0125, .015, .017], 14); ball(q, (.088, .03, -.085), .045, np.ones(3), 18, (1, .8, 1)); [P.limb(q, [Vector((.075 - .012 * k, -.002, -.075 - .017 * k)), Vector((.052 - .010 * k, -.012, -.088 - .017 * k)), Vector((.060 - .008 * k, .01, -.104 - .014 * k))], [.0135, .0135, .012], 10) for k in range(3)]; o = P.fuse(q, 'fin', C.PM, col, .0034, 2); o.data.transform(M); q = B(); P.limb(q, [Vector((.11, .04, -.12)), Vector((.17, .06, -.21)), Vector((.26, .08, -.36))], [.040, .050, .060], 16); o = P.fuse(q, 'fsl', C.PM, sleeve, .005, 3); o.data.transform(M)

def hd_(name, M, mood='flat', curse=(0, 0, 0), look=(0, 0), blink=0, talk=False, vox=None, palx=None, geo=None, post=None):   # a head alone (mirrors, photos): M = head centre, radius .30
    c = CAST[name] if isinstance(name, str) else name; m_, bw, op = MD[mood]; v = voice(); q = c.get('post'); cursed(curse, C.t, C.PM, C.FL, M @ Matrix.Diagonal((*c.get('hd', (.92, .94, 1.04)), 1)), vox=vox or max(.0085, C.vox * 1.4 / M.to_scale()[0]), blink=max(blink, op if op > 0 else 0), look=look, pal=dict(c['pal'], **(palx or {})), mouth=(.25 + .85 * v) if talk and v > .1 else 0, brow=bw, ms=m_, geo=geo, nm='hd', post=(lambda k: (q and q(k), post and post(k))) if q or post else None)
def coat_(M, u=1.0, col='#ECEAF0'):   # a white coat thrown over a head (M = head matrix)
    b = B(); n = 40; R_ = []
    for z, r in ((.50, .02), (.47, .16), (.40, .27), (.22, .37), (-.05, .43), (-.35, .50), (-.75, .62), (-1.15, .70)): R_.append([(r * (1.08 + .06 * math.sin(a * 7 + z * 3) * max(0, .35 - z)) * math.cos(a), r * (1.16 + .06 * math.sin(a * 7 + z * 3) * max(0, .35 - z)) * math.sin(a), .5 - (.5 - z) * u) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]])
    b.add(sum(R_, []), [(r * n + i, (r + 1) * n + i, (r + 1) * n + (i + 1) % n, r * n + (i + 1) % n) for r in range(len(R_) - 1) for i in range(n)] + [list(range(n))], hexc(col)); put_(b, 'coat', M, C.PM); [line(M, [(x, -.60, -.1 * u), (x * 1.25, -.76, -.55 * u), (x * 1.3, -.86, -.95 * u)], .007) for x in (-.18, .10, .26)]
def sqjaw(b, w):   # geo hook: superhero jaw
    box(b, (-.285, -.27, -.40), (.285, .12, -.12), np.ones(3), .05); ball(b, (0, -.25, -.36), .07, np.ones(3), 16, (1.6, .6, .8))
YV = dict(sp=dict(h=1.24, g=.95, top='#E2B34A', legs='#4A5070', shoe='#F2EEE6', collar='#F6F0E6'), pal=pal('#C08A66', '#3A2228', h_puffs((-.29, .06, .05, .12), (.29, .06, .05, .12)), 1.0, '#33424E', '#6E8A9A'), hd=(.94, .94, 1.02), hr=1.06, post=gap)

def pupears(M, u=1.0, nose=1):   # floppy brown ears + dog nose on a head (M = head matrix)
    for i in (-1, 1): b = B(); P.limb(b, [Vector((i * .17, .0, .25)), Vector((i * .31, -.05, .24)), Vector((i * .37, -.08, .08)), Vector((i * .36, -.10, -.02 - .12 * u))], [.05, .075, .088, .065], 16); o = P.fuse(b, 'pe', C.PM, '#9A6238', .010, 4); o.data.transform(M)
    if nose: b = B(); ball(b, (0, -.315, -.02), .034, hexc('#2A2024'), 16, (1.35, .7, .95)); put_(b, 'pn', M)
