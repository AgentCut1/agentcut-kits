"""Unlucky 13 squad, adults. capt = the Captain (grey crew cut, moustache, navy and orange suit, `capthair`, `capf`). doc = the Doctor (black bun, round glasses, white coat, clipboard `board`, `dochair`, `docf`). sni = the Sniper (pink bob, goggles, olive jacket, paint rifle `gun`, `snihair`, `snif`)."""
from kit import *
from cast import gold, dark, white, hc
R = math.radians; rnd = random.Random(7); g = rnd.gauss; un = rnd.uniform


def scalp(n, keep, spec):
    """n clumps on the head surface where keep(p); spec(p) -> (dir, length, width, gravity, curl)"""
    out = []
    while len(out) < n:
        v = Vector([un(-1, 1) for _ in range(3)]); v /= max(map(abs, v)); p = sup(v)
        if keep(p): out.append((p, *spec(p)))
    return out


def jit(d, k): return Vector(d)+Vector([g(0, k) for _ in range(3)])


# ---- CAPTAIN: navy + orange, grey crew cut
navy = mat('navy', '#1d3358', .7, bump=.35, bscale=110); orange = mat('orange', '#f0791e', .5, coat=.2); steel = mat('steel', '#8f9db0', .35, .8)
capt = body('capt', '#dfa27c', navy, navy, dark, orange, 1.12); _, capf = head('captHead', '#dfa27c', capt['neck']); capt['s'] = 1.12; t = capt['hips']
rbox('cband', (2.06, 1.06, .5), orange, (0, 0, 1.42), t, .06); rbox('cbelt', (2.08, 1.08, .26), dark, (0, 0, .2), t, .06); rbox('cbk', (.46, .14, .3), steel, (0, -.53, .2), t, .05)
tube('cneck', [(math.cos(a)*.72, math.sin(a)*.5, 2.02) for a in [i/12*6.2832 for i in range(12)]], .15, orange, t, True)
for x, z, s in ((-.28, 1.46, .13), (0, 1.46, .13), (.28, 1.46, .13)): cyl('cst', s, s, .08, white, (x, -.56, z), t, (R(90), 0, 0), 5, 0)
for s, n in ((-1, 'R'), (1, 'L')):
    rbox('cpad'+n, (1.06, 1.08, .34), orange, (s*.03, 0, .28), capt['sh'+n], .14); rbox('cboot'+n, (1.0, 1.02, .18), orange, (0, 0, -1.2), capt['lg'+n], .06); rbox('cpch'+n, (.16, .5, .46), dark, (s*1.06, 0, .3), t, .05)
sp = scalp(620, lambda p: p.z > .42 or (p.z > (-.02 if p.y < .1 else -.42) and p.y > -.32), lambda p: (jit((p.x*.5, p.y*.5+(-.2 if p.y < -.3 else .1), 1 if p.z > .3 else .25), .16), un(.2, .34) if p.z > .4 else un(.12, .2), un(.05, .075), .4, g(0, .4)))
capthair = clumps('capthair', sp, hair_mat('capthair', '#6d727e', '#e6e9ef'), capt['neck'], hc)
cap('captcap', mat('captcapm', '#7d828e', .7), capt['neck'], hc, lambda c: c.z > .47 or (c.y > -.3 and c.z > -.35))
# ---- DOCTOR: white coat, black bun, 3D glasses
coat = mat('coat', '#f3f5f8', .75, bump=.25, bscale=90); scrub = mat('scrub', '#3fb0a6', .8, bump=.3, bscale=90); hb = hair_mat('dochair', '#0c0a12', '#4a3a5e', .3)
doc = body('doc', '#c98a62', coat, scrub, white); _, docf = head('docHead', '#c98a62', doc['neck']); t = doc['hips']
rbox('dtop', (.62, .1, 1.95), scrub, (0, -.49, 1.02), t, .04)
for s in (-1, 1):
    tube('dlap', [(s*.3, -.53, .1), (s*.34, -.56, 1.1), (s*.5, -.55, 1.6), (s*.62, -.42, 2.02)], .07, coat, t); rbox('dpkt', (.52, .08, .5), coat, (s*.64, -.53, .5), t, .04)
    rbox('dskirt', (.94, 1.1, .75), coat, (s*.53, .03, -.2), t, .06)
    tube('drim', [(s*.287+math.cos(a)*.215, -HD/2-.035, HH/2-.02+math.sin(a)*.2) for a in [i/20*6.2832 for i in range(20)]], .024, dark, doc['neck'], True)
    tube('dtemp', [(s*.5, -HD/2-.03, HH/2), (s*.7, -HD/2+.02, HH/2), (s*.79, 0, HH/2)], .022, dark, doc['neck'])
tube('dbrg', [(-.075, -HD/2-.04, HH/2), (0, -HD/2-.06, HH/2+.03), (.075, -HD/2-.04, HH/2)], .022, dark, doc['neck'])
tube('steth', [(-.5, -.5, 2.0), (-.42, -.62, 1.5), (0, -.66, 1.15), (.42, -.62, 1.5), (.5, -.5, 2.0)], .045, dark, t); cyl('sdisc', .13, .13, .08, steel, (0, -.68, 1.1), t, (R(90), 0, 0))
bun = Vector((0, .52, .62)); sp = scalp(620, lambda p: (p.z > .40 or p.y > -.3) and p.z > (-.2 if p.y < 0 else -.5), lambda p: (jit((bun-p)+Vector((0, 0, .25 if p.z > .4 else 0)), .05), un(.45, .7), un(.06, .09), -.15, g(0, .15)))
for i in range(130):
    a, b = un(0, 6.283), un(-1, 1); v = Vector((math.cos(a)*math.sqrt(1-b*b), math.sin(a)*math.sqrt(1-b*b), b)); sp.append((bun+Vector((0, .12, .26))+v*.3, jit(v.cross(Vector((.3, .2, 1))), .2), .4, .085, 0, 2.6))
sp += [(sup(Vector((s*1, un(-.5, .35), un(-.55, .95)))), jit((s*.12, .75, .42), .05), un(.45, .62), un(.07, .1), -.1, 0) for s in (-1, 1) for _ in range(90)]
for s in (-1, 1):
    for i in range(7): sp.append((sup(Vector((s*.86, -.72, .5-.05*i))), (s*.25, -.35, -1), un(.35, .5), .035, .2, s*.4))
dochair = clumps('dochair', sp, hb, doc['neck'], hc); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=.33); from_bm('dbun', bm, mat('dbunm', '#15111c', .5), hc, doc['neck']).location += bun+Vector((0, .12, .26))
cap('doccap', mat('doccapm', '#15111c', .5), doc['neck'], hc, lambda c: c.z > .44 or (c.y > -.28 and c.z > -.45))
board = empty('board', (0, -.35, -1.0), doc['elL']); rbox('bd', (1.1, .08, 1.45), mat('bdm', '#9a5b34', .7), (0, 0, 0), board, .04); rbox('pp', (.95, .05, 1.2), white, (0, -.05, -.06), board, .02); rbox('cl', (.4, .1, .16), steel, (0, -.06, .64), board, .04)
# ---- SNIPER: pink bob, goggles, olive jacket
olive = mat('olive', '#5e6b36', .8, bump=.4, bscale=100); oliveD = mat('oliveD', '#3c4522', .85, bump=.3); blk = mat('blk', '#23252b', .6); pink = mat('pink', '#ff4f9a', .35, coat=.6); lens = mat('lens', '#ffb83d', .08, .3, emit=.25, coat=1)
sni = body('sni', '#f5cfae', olive, blk, mat('snb', '#6b4630', .7), blk); _, snif = head('sniHead', '#f5cfae', sni['neck']); t = sni['hips']
rbox('stee', (.7, .1, 1.95), white, (0, -.49, 1.02), t, .04); rbox('shem', (2.07, 1.07, .22), oliveD, (0, 0, .14), t, .07); rbox('sstrap', (.22, 1.1, 2.3), dark, (0, 0, 1.0), t, .04, (0, R(38), 0))
for s, n in ((-1, 'R'), (1, 'L')): tube('szip', [(s*.36, -.54, .05), (s*.37, -.56, 1.2), (s*.55, -.5, 2.0)], .05, oliveD, t); rbox('scuff'+n, (.93, .97, .2), oliveD, (0, 0, -.5), sni['el'+n], .07); rbox('spat'+n, (.5, .08, .4), orange, (0, -.49, .0), sni['sh'+n], .04)
sp = scalp(560, lambda p: (p.z > .42 or p.y > -.34) and p.z > -.1, lambda p: (jit((p.x*.9, p.y*.9+(.5 if p.y < 0 and p.z > .4 else 0), -.1 if p.z > .5 else -1), .1), (un(.28, .4) if p.y < -.2 else un(.7, .9)) if p.z > .4 else un(.6, .85), un(.07, .105), 2.6 if p.z > .4 else .9, g(0, .25)))
for i in range(46): x = -.62+1.24*i/45; sp.append((sup(Vector((x/HW*2, -.8, .84))), (x*.2, -.5, -.75), .25+.2*abs(x)+un(0, .04), .07, 1.3, 0))
for s in (-1, 1):
    for i in range(16): sp.append((sup(Vector((s*.97, -.62+.05*i, .3))), jit((s*.22, -.05, -1), .05), un(.85, 1.0), .08, .1, -s*.5))
snihair = clumps('snihair', sp, hair_mat('snihair', '#a3184f', '#ff8cc0', .3), sni['neck'], hc); cap('snicap', mat('snicapm', '#b3245f', .5), sni['neck'], hc, lambda c: c.z > .46 or (c.y > -.3 and c.z > -.45))
for s in (-1, 1): cyl('gog', .25, .25, .16, blk, (s*.29, -.74, HH-.02), sni['neck'], (R(68), 0, 0), 24, .03); cyl('gln', .2, .2, .05, lens, (s*.29, -.82, HH+.01), sni['neck'], (R(68), 0, 0), 24, .01)
tube('gstr', [(math.cos(a)*.84, math.sin(a)*.78, HH*.93+.06*math.sin(a)) for a in [i/18*6.2832 for i in range(18)]], .06, blk, sni['neck'], True)
gun = empty('gun', (0, -.25, -.85), sni['elR']); gm = mat('gunw', '#eef0f4', .4, coat=.4)  # chunky paint rifle, barrel along the forearm (-Z)
rbox('gb', (.42, .6, 1.9), gm, (0, 0, -.3), gun, .1); cyl('gbr', .13, .13, 1.7, blk, (0, .05, -1.9), gun); cyl('gmz', .2, .2, .35, pink, (0, .05, -2.7), gun); rbox('gst', (.34, .75, .8), pink, (0, .08, .95), gun, .12); rbox('gmg', (.3, .7, .4), blk, (0, .5, -.2), gun, .06); cyl('gtk', .24, .24, .75, pink, (0, -.45, -.1), gun); cyl('gsc', .13, .13, .8, blk, (0, -.5, -.85), gun)
CAST3 = dict(cap=(capt, capf, capthair), doc=(doc, docf, dochair), sni=(sni, snif, snihair))
