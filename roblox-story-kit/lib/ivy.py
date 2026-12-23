"""Ivy, adult: long black hair with teal tips, emerald top, cream open jacket (`ivy`, `ivyf`, `ivyhair`). Props: apron + crown2 (cook Fortune), fist (giant fist), fries + fry. FORT = Fortune's lord clothes, hide them for the cook."""
from kit import *
from cast import gold, dark, white, hc, vil, crown, plum, crim
import cast
R = math.radians; rnd = random.Random(21); un = rnd.uniform; g = rnd.gauss
em = mat('emer', '#0f8f68', .6, bump=.3, bscale=100); cream = mat('cream', '#f2e3cb', .75, bump=.4, bscale=90); blkj = mat('blkj', '#1f212b', .7, bump=.3); skI = mat('skI', '#f3c4a3', .45, sss=.1)
ivy = body('ivy', '#f3c4a3', cream, blkj, mat('ivs', '#e9e4da', .5)); _, ivyf = head('ivyHead', '#f3c4a3', ivy['neck']); ivy['s'] = .95; t = ivy['hips']
rbox('itop', (1.12, .12, 1.5), em, (0, -.49, .8), t, .05); rbox('ineck', (.8, .1, .42), skI, (0, -.485, 1.78), t, .04); tube('ilace', [(-.3, -.56, 1.95), (0, -.6, 1.5), (.3, -.56, 1.95)], .022, gold, t); cyl('ipend', .08, .08, .05, gold, (0, -.61, 1.45), t, (R(90), 0, 0), 20)
rbox('ibelt', (2.06, 1.06, .2), dark, (0, 0, .12), t, .05)
for s, n in ((-1, 'R'), (1, 'L')): tube('ilap', [(s*.5, -.54, .1), (s*.54, -.56, 1.2), (s*.62, -.48, 2.02)], .07, cream, t); rbox('icuff'+n, (.94, .98, .22), em, (0, 0, -.5), ivy['el'+n], .07); rbox('iboot'+n, (1.0, 1.02, .5), mat('ibt'+n, '#6b3a24', .6), (0, 0, -1.25), ivy['lg'+n], .08)
sp = []
while len(sp) < 760:
    v = Vector([un(-1, 1) for _ in range(3)]); v /= max(map(abs, v)); p = sup(v)
    if p.y < -.3 and p.z < .46 or p.z < -.45: continue
    up = p.z > .4; d = Vector((p.x*1.1, p.y*.7+(.7 if up else .15), -.05 if up else -1))+Vector([g(0, .1) for _ in range(3)])
    sp.append((p, d, (un(.5, .7) if p.y < -.2 else un(1.2, 1.7)) if up else un(1.3, 2.1), un(.07, .11), 2.4 if up else .6, g(0, .35)))
for i in range(54): x = -.64+1.28*i/53; sp.append((sup(Vector((x/HW*2, -.8, .86))), (x*1.1+(.25 if x > -.15 else -.3), -.5, -.6), .34+.35*abs(x)+un(0, .05), .07, 1.2, .2))
for s in (-1, 1):
    for i in range(26): sp.append((sup(Vector((s*.97, -.66+.03*i, .4-.01*i))), (s*.16+g(0, .04), -.1, -1), un(1.3, 1.9), .085, .1, -s*.25))
ivyhair = clumps('ivyhair', sp, hair_mat('ivyhair', '#11101a', '#1fb7a6', .3), ivy['neck'], hc); _e = ivyhair.data.materials[0].node_tree.nodes; _r = next(n for n in _e if n.type == 'VALTORGB').color_ramp.elements; _r[0].position = .5; _r[1].position = 1.0; cap('ivycap', mat('ivycapm', '#14131d', .5), ivy['neck'], hc, lambda c: c.z > .45 or (c.y > -.28 and c.z > -.5))
FORT = [o for o in bpy.data.objects if o.name.split('.')[0] in ('collar', 'ctrim', 'vcape', 'gem', 'chain', 'padR', 'padL', 'spk', 'lapel', 'vest', 'btn')]+[crown]
apron = empty('apron', (0, 0, 0), vil['hips']); rbox('ap1', (1.5, .12, 1.5), white, (0, -.52, 1.0), apron, .05); rbox('ap2', (1.9, .12, 1.3), white, (0, -.54, -.2), apron, .05); tube('ap3', [(-.6, -.5, 1.7), (-.5, -.1, 2.1), (.5, -.1, 2.1), (.6, -.5, 1.7)], .05, white, apron); rbox('ap4', (.5, .06, .4), crim, (0, -.6, .9), apron, .04)
crown2 = empty('crown2'); tube('c2b', [(math.cos(a)*.84, math.sin(a)*.77, 0) for a in [i/16*6.2832 for i in range(16)]], .09, gold, crown2, True); cyl('c2g', .15, .15, .13, cast.gem, (0, -.79, .06), crown2, (R(90), 0, 0), 6, 0)
for s in (-1, 1): tube('c2h', [(s*.5, -.62, .02), (s*.72, -.78, .36), (s*.66, -.72, .72), (s*.5, -.58, .98)], .11, gold, crown2, taper=.08)
fist = empty('fist'); skF = mat('skF', '#f0c2ab', .5, sss=.1); rbox('fs1', (6, 6, 4.4), skF, (0, 0, 2.4), fist, .9); rbox('fs2', (7.2, 7.2, 1.4), gold, (0, 0, 5.2), fist, .3); rbox('fs3', (6.6, 6.6, 34), plum, (0, 0, 22), fist, .6)
for i in range(4): rbox('fk', (1.36, 1.2, 2.6), skF, (-2.2+i*1.47, -3.0, 1.7), fist, .45)
fries = empty('fries'); rbox('fr1', (.75, .42, .75), mat('frr', '#e0202c', .45), (0, 0, 0), fries, .05); fy = mat('fry', '#ffcf4a', .6, sss=.2)
for i in range(13): rbox('fr2', (.1, .1, un(.5, .8)), fy, (-.28+i % 7*.095, -.08+.16*(i//7), .45), fries, .02, (R(un(-9, 9)), R(un(-12, 12)), 0))
fry = empty('fryo'); rbox('fr3', (.12, .12, .8), fy, (0, 0, 0), fry, .02)
PROP2 = [apron, crown2, fist, fries, fry]
