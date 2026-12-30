# Film sets. Subjects stand around y = 0, the camera looks from -y. Every set fills x -9..9 at least.
from fk import *
SETS = {}
def S_(f): SETS[f.__name__] = f; return f
H_ = hexc
LIGHT = dict(   # sky top, sky bottom, ambient, ambient colour, sun az, el, energy, shadow tint, haze, rim
 day=('#8FA9C9', '#F1D9B4', .45, '#D6CCDA', -42, 34, 4.6, (.66, .60, .76), ('#DDC9B4', 9, 60, .7), '#FFF1D2'),
 noon=('#8DB4D2', '#DCE6DC', .50, '#D2DAE0', -30, 52, 4.6, (.66, .66, .80), ('#D2DDDC', 10, 60, .6), '#FFF6E0'),
 cold=('#9FB4BC', '#B4C6C8', .46, '#C8DADA', -40, 50, 4.6, (.64, .68, .80), None, '#FFFFFF'),
 home=('#E0C49A', '#E0C49A', .42, '#DCC8C0', -46, 38, 4.6, (.64, .56, .70), None, '#FFE9BE'),
 dusk=('#6E6A9E', '#E0A48E', .38, '#B4A4CC', -58, 24, 4.4, (.58, .50, .74), ('#A890B4', 9, 50, .6), '#FFD0A0'),
 night=('#1A2244', '#3A4A78', .32, '#8094CC', 38, 44, 3.9, (.48, .50, .76), ('#33426E', 10, 50, .6), '#D6E6FF'),
 rain=('#1E2440', '#4A567E', .36, '#8C9AD0', -30, 42, 4.6, (.55, .52, .74), ('#39456B', 12, 60, .72), '#FFE2B0'),
 warmn=('#2A2440', '#2A2440', .34, '#A894BC', -50, 30, 4.4, (.52, .46, .66), None, '#FFD9A0'))
def quadw(b, pts, col): b.add(pts, [tuple(range(len(pts)))], H_(col))
def floor(col, mat, y0=-6, y1=12, x=16): g = B(); quadw(g, [(-x, y0, 0), (x, y0, 0), (x, y1, 0), (-x, y1, 0)], col); g.obj('ground', mat, False)
def brickm(sh, col='#7A4A44'): return toon('brick' + col, shadow=sh, tex=tex_brick(.23, .075, .006, col, .13))
def cobble(sh, m='#5A4E54'): return toon('cobble' + m, shadow=sh, tex=tex_brick(.42, .3, .010, m, .09, 'floor', .035, .2), rim_amt=0)
def tiles(sh, w=.6, m='#8A7E8A', v=.05): return toon('tiles' + m, shadow=sh, tex=tex_brick(w, w, .008, m, v, 'floor', 0, .12, 0), rim_amt=0)
def wood(sh, w=.18, m='#5A3E34'): return toon('wood' + m, shadow=sh, tex=tex_brick(6, w, .006, m, .10, 'floor', .012, .2, ox=2.2), rim_amt=0)
def win(t, w, x, z0, z1, y, W=.45, fr='#EADFCF', gl='#6C83A8', lit=None, bars=2):
    box(t, (x - W - .09, y - .1, z0 - .11), (x + W + .09, y, z1 + .1), H_(fr), 0); box(w, (x - W, y - .12, z0), (x + W, y - .05, z1), H_(lit or gl), 0); box(t, (x - .03, y - .15, z0), (x + .03, y - .05, z1), H_(fr), 0)
    for q in range(1, bars + 1): zz = z0 + (z1 - z0) * q / (bars + 1); box(t, (x - W, y - .15, zz - .025), (x + W, y - .05, zz + .025), H_(fr), 0)
    if not lit: quadw(w, [(x - W * .8, y - .13, z0 + .12), (x - W * .35, y - .13, z0 + .12), (x + W * .5, y - .13, z1 - .12), (x + W * .05, y - .13, z1 - .12)], '#8EA6C6')
def awning(t, x0, x1, y, z, c1, c2, d=.8, n=None):
    n = n or max(5, int((x1 - x0) / .28)); w = (x1 - x0) / n
    for i in range(n): a, b_ = x0 + i * w, x0 + (i + 1) * w; c = c1 if i % 2 else c2; quadw(t, [(a, y, z), (b_, y, z), (b_, y - d, z - .34), (a, y - d, z - .34)], c); quadw(t, [(a, y - d, z - .34), (b_, y - d, z - .34), (b_, y - d, z - .50), ((a + b_) / 2, y - d, z - .56), (a, y - d, z - .50)], c)
def house(x0, x1, y, h, col, sh, lit=None, shop=None, roof='#7A5A5E', gable=0, br='#7A4A44', seed=0, wn='#EADFCF'):
    b, t, w = B(), B(), B(); box(b, (x0, y, 0), (x1, y + 4, h), H_(col), 0); box(t, (x0 - .08, y - .16, h - .12), (x1 + .08, y + .1, h + .14), H_(wn), 0); box(t, (x0, y - .08, 0), (x1, y, .35), H_('#A89C9C'), 0); n = max(2, int((x1 - x0) / 1.5)); r = np.random.default_rng(abs(seed * 977 + int(x0 * 10)))
    if gable: b.add([(x0, y - .02, h), (x1, y - .02, h), ((x0 + x1) / 2, y - .02, h + 1.8)], [(0, 1, 2)], H_(col)); b.add([(x0, y, h), ((x0 + x1) / 2, y, h + 1.8), ((x0 + x1) / 2, y + 4, h + 1.8), (x0, y + 4, h)], [(0, 1, 2, 3)], H_(roof))
    z = 3.3
    while z + 1.5 < h: 
        for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; win(t, w, x, z, z + 1.35, y, .36, wn, lit=(lit if lit and r.random() < .55 else None))
        box(t, (x0, y - .06, z - .42), (x1, y, z - .32), H_(wn), 0); z += 2.1
    if shop:   # (sign text, sign colour, awning colours, glass colour)
        s_, sc, aw, gl = shop; box(t, (x0 + .15, y - .12, .3), (x1 - .15, y, 2.45), H_('#5A4650' if not lit else '#3A3450'), 0); m = x1 - .75; box(w, (x0 + .3, y - .16, .75), (m - .55, y - .1, 2.25), H_(gl), 0); box(w, (m - .38, y - .16, .35), (m + .38, y - .1, 2.25), H_('#8A5E4A'), .01); box(w, (m - .26, y - .18, 1.1), (m + .26, y - .1, 2.1), H_(gl), 0); ball(t, (m - .28, y - .2, 1.15), .04, H_('#E2BE6A'), 10)
        if not lit: quadw(w, [(x0 + .5, y - .17, .8), (x0 + .9, y - .17, .8), (x0 + 1.5, y - .17, 2.2), (x0 + 1.1, y - .17, 2.2)], '#C4D4DC')
        box(t, (x0 + .1, y - .22, 2.55), (x1 - .1, y - .02, 3.0), H_(sc), .01); text(s_, .30, '#FFF6E2', A_((x0 + x1) / 2, y - .235, 2.775), 'ariblk')
        if aw: awning(t, x0 + .15, x1 - .15, y - .2, 2.55, *aw)
    b.obj('hb', brickm(sh, br), False); t.obj('ht', C.SET, False); w.obj('hw', C.SET, False)
def poster(x, z, y, s=1.0, M=None):   # the mayor on every wall
    M = M or A_(x, y, z) @ SC(s); bx(M, (-.42, 0, -.58), (.42, .04, .58), '#C9A54E', .01); quad(M, .76, 1.08, '#5E86B4', -.006); quad(M @ A_(0, 0, -.40), .76, .28, '#F4EEDF', -.010)
    b = B(); [ball(b, (0, -.008, z_), r, H_(c), 24, q) for z_, r, c, q in ((-.18, .24, '#34406E', (1.1, .02, .55)), (.08, .17, '#EBBE9E', (.80, .03, 1.08)))]; [ball(b, (.15 * math.cos(a) * .85, -.010, .12 + .17 * math.sin(a)), .05, H_('#D5D7DE'), 12, (1, .1, 1)) for a in np.linspace(.15, math.pi - .15, 9)]; put_(b, 'pf', M, toon('vflat', flat=True, haze=False), False)
    [ov(M @ A_(i * .055, 0, .09), .014, .020, '#24202A', -.02) for i in (-1, 1)]; line(M, [(-.05, -.02, .0), (0, -.02, -.02), (.05, -.02, .0)], .006); [line(M, [(i * .03, -.02, .13), (i * .08, -.02, .135)], .006) for i in (-1, 1)]; tx('100', .16, '#3A9A6A', M @ A_(0, 0, -.36), 'ariblk', -.02); tx('MAYOR ASHFORD', .062, '#3A3444', M @ A_(0, 0, -.485), 'arialbd', -.02)
def wallmirror(x, z, y, w=.35, h=.6):
    b = B(); tube(b, [(w * math.cos(u), 0, h * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 41)[:-1]], .045, H_('#C99A45'), 10, True); o = b.obj('wm', C.SET); o.data.transform(A_(x, y - .04, z))
    M = A_(x, y - .03, z); ov(M, w, h, '#BCD6DA'); ov(M @ A_(-w * .3, 0, h * .2) @ RY(25), w * .16, h * .5, '#DDECEC', -.004)
@S_
def street(sh, lit=None, wet=0, close=0, sun_=0, green=0):
    floor('#A39690', cobble(sh)); b = B(); box(b, (-16, 3.2, 0), (16, 7, .12), H_('#C2B6AC'), .02); b.obj('pave', cobble(sh, '#6E6268'), False)
    G_ = '#F2C878' if lit else '#7C98B4'; house(-15, -9.6, 6.0, 8.2, '#C08A6A', sh, lit, ('BADGES', '#5E7E9E', None, G_), seed=1); house(-9.6, -5.0, 6.2, 9.4, '#E0C48C', sh, lit, ('MIRRORS', '#8A5E9E', ('#F2EEE6', '#8A5E9E'), G_), br='#C0A070', seed=2); house(-5.0, -1.4, 6.0, 7.4, '#B4604C', sh, lit, ('HAIR', '#3E95A0', ('#F2EEE6', '#3E95A0'), G_), gable=1, seed=3)
    house(-1.4, 3.4, 6.1, 8.9, '#8FB0A6', sh, lit, ('BAKERY', '#C9574E', ('#F2EEE6', '#C9574E'), '#F2D8A0' if not close else '#6A7088'), br='#6E9088', seed=4); house(3.4, 7.6, 6.0, 7.8, '#D89A7A', sh, lit, ('PETS', '#6E8A4E', ('#F2EEE6', '#6E8A4E'), G_), gable=1, br='#B87A5E', seed=5); house(7.6, 15, 6.2, 9.2, '#A8829A', sh, lit, ('FACES', '#5A6A9A', None, G_), br='#8A667E', seed=6)
    for x in (): lamppost(x, 3.6, 20 if x < 0 else -20, lens='#7DE39A' if green else None, H=3.0, side=-1 if x < 0 else 1)
    wallmirror(-1.4, 1.7, 5.75, .3, .55); wallmirror(3.4, 1.7, 5.75, .3, .55)
@S_
def alley(sh, col='#8FB0A6', lit=None, po=1, mir=0):   # quiet wall behind medium shots
    floor('#A39690', cobble(sh)); house(-9, -2.6, 4.2, 6, '#E0C48C', sh, lit, br='#C0A070'); house(-2.6, 3.0, 4.0, 7, col, sh, lit, seed=8); house(3.0, 9, 4.2, 6, '#B4604C', sh, lit, seed=9)
    if po: poster(-1.6, 1.75, 3.86, .95)
    if mir: wallmirror(1.7, 1.55, 3.86, .4, .7)
@S_
def hedge(sh):
    floor('#8FA05E', toon('grass', shadow=sh, tex=tex_wash(.2, 2.4), rim_amt=0)); l = B(); r = np.random.default_rng(2)
    box(l, (-6, 1.5, 0), (6, 1.8, 1.9), np.ones(3), 0)
    for i in range(330): x, z = r.uniform(-6, 6), r.uniform(.1, 1.95); ball(l, (x, 1.5 + r.uniform(-.1, .1), z), r.uniform(.18, .27), np.ones(3), 10)
    P.fuse(l, 'hd', toon('leafh', shadow=(.55, .62, .66), rim_amt=0, tex=tex_brick(.09, .07, .010, '#5E7E3E', .16, 'wall', .10, .3)), '#7E9E4E', .06, 1); b, t, w = B(), B(), B(); box(b, (-14, 9, 0), (14, 12, 7), H_('#B4604C'), 0)
    for x in np.arange(-12, 13, 2.1): win(t, w, x, 3.4, 5.4, 9)
    b.obj('sb', brickm(sh), False); t.obj('st', C.SET, False); w.obj('sw', C.SET, False); tree(-3.6, 4, 2.6, 1.3, 3); tree(4.2, 5, 2.9, 1.5, 4)
@S_
def gate(sh, open_=0):   # school gate, seen from the street
    floor('#A39690', cobble(sh)); b, t, w, ir = B(), B(), B(), B(); Yb = 9; box(b, (-14, Yb, 0), (14, Yb + 5, 7.2), H_('#B4604C'), 0); box(t, (-14, Yb - .12, 3.7), (14, Yb, 3.9), H_('#E6D9C6'), 0); box(t, (-14, Yb - .2, 7.1), (14, Yb + .1, 7.4), H_('#E6D9C6'), 0)
    for x in np.arange(-12.6, 13, 2.0):
        if abs(x) > 1.6: win(t, w, x, 1.1, 3.1, Yb, .55); win(t, w, x, 4.4, 6.4, Yb, .55)
    box(t, (-1.1, Yb - .3, 0), (1.1, Yb, 3.1), H_('#EADFCF'), 0); box(w, (-.8, Yb - .34, 0), (.8, Yb - .2, 2.8), H_('#4C5B52'), 0); box(t, (-2.3, Yb - .25, 4.3), (2.3, Yb, 5.0), H_('#EADFCF'), .01); text('ASHFORD SCHOOL', .42, '#5B3E3A', A_(0, Yb - .27, 4.65))
    IR = H_('#363A50'); Yf = 2.6
    for x0, x1 in ((-14, -1.7), (1.7, 14)):
        box(b, (x0, Yf, 0), (x1, Yf + .3, .9), H_('#B4604C'), 0); box(t, (x0, Yf - .05, .9), (x1, Yf + .35, 1.0), H_('#DCCFC0'), .01)
        for x in np.arange(x0 + .08, x1, .19): box(ir, (x - .015, Yf + .13, 1.0), (x + .015, Yf + .16, 2.1), IR, 0)
        for z in (1.14, 1.95): box(ir, (x0, Yf + .12, z), (x1, Yf + .17, z + .045), IR, 0)
    for x in (-1.6, 1.6): box(b, (x - .28, Yf - .1, 0), (x + .28, Yf + .45, 2.5), H_('#B4604C'), 0); box(t, (x - .36, Yf - .18, 2.5), (x + .36, Yf + .53, 2.64), H_('#E6D9C6'), .01); ball(t, (x, Yf + .17, 2.84), .22, H_('#E6D9C6'), 30)
    b.obj('br', brickm(sh), False); t.obj('tr', C.SET, False); w.obj('wn', C.SET, False); ir.obj('iron', C.SET, False)
    if open_ is not None: gatedoors(open_)
def gatedoors(u):   # u = 0 shut .. 1 open
    IR = H_('#363A50')
    for s in (-1, 1):
        g = B(); L = 1.28
        for i in range(7): x = .09 + i * .19; h = 2.15 + .25 * (x / L); box(g, (x - .016, -.015, .1), (x + .016, .015, h), IR, 0); g.add([(x - .042, 0, h), (x, 0, h + .16), (x + .042, 0, h), (x, 0, h - .05)], [(0, 1, 2, 3)], IR)
        for z in (.12, 1.05, 1.9): box(g, (0, -.035, z), (L, .035, z + .055), IR, 0)
        put_(g, 'gd', A_(s * 1.30, 2.73, 0) @ (RZ(180) if s > 0 else Matrix()) @ RZ((-80 if s < 0 else 80) * u * -1 if s < 0 else -80 * u), C.PL, False)
    bx(A_(0, 2.62, 1.18), (-.12, 0, -.16), (.12, .06, .16), '#2A2D3E', .015) if u < .05 else None
    if u < .05: ov(A_(0, 2.60, 1.18), .05, .05, '#FF5058')
@S_
def studio(sh, col='#6E7E9E'):   # photo day: the school hall as a court
    floor('#A8744E', wood(sh)); b, t = B(), B(); box(b, (-9, 4.5, 0), (9, 4.7, 5), H_('#C9B08C'), 0); box(t, (-9, 4.4, 0), (9, 4.5, 1.1), H_('#7E4A32'), 0); box(t, (-9, 4.34, 1.1), (9, 4.5, 1.2), H_('#9A6240'), 0)
    for x in np.arange(-8.6, 9, 1.1): box(t, (x - .42, 4.36, .15), (x + .42, 4.42, .95), H_('#8E5638'), .01)
    b.obj('w', toon('plaster', shadow=sh, tex=tex_wash(.14, .7), rim_amt=0), False); t.obj('t', C.SET, False); b = B(); quadw(b, [(-1.5, 2.6, 3.4), (1.5, 2.6, 3.4), (1.5, 2.6, .5), (-1.5, 2.6, .5)], col); quadw(b, [(-1.5, 2.6, .5), (1.5, 2.6, .5), (1.6, .6, .012), (-1.6, .6, .012)], col); b.obj('drop', toon('drop', shadow=sh, tex=tex_wash(.35, 1.6), rim_amt=0), False); b = B(); tube(b, [(-1.7, 2.6, 3.45), (1.7, 2.6, 3.45)], .04, H_('#C9A54E'), 12); [tube(b, [(s * 1.7, 2.6, 0), (s * 1.7, 2.6, 3.45)], .03, H_('#59657C'), 10) for s in (-1, 1)]; b.obj('rod', C.SET); [poster(x, 2.4, 4.4, .8) for x in (-4.2, 4.2)]
@S_
def court(sh):   # reverse side: rows of chairs, the desk
    floor('#A8744E', wood(sh)); b, t, w = B(), B(), B(); box(b, (-9, 6, 0), (9, 6.2, 5), H_('#C9B08C'), 0); box(t, (-9, 5.9, 0), (9, 6, 1.1), H_('#7E4A32'), 0)
    for x in np.arange(-7, 8, 2.8): win(t, w, x, 1.6, 3.9, 6, .7, '#F0E6D4')
    b.obj('w', toon('plaster', shadow=sh, tex=tex_wash(.14, .7), rim_amt=0), False); t.obj('t', C.SET, False); w.obj('g', C.SET, False)
@S_
def kitchen(sh, day=0):
    floor('#C98E66', tiles(sh, .45, '#A06A4E', .08)); b, t, w = B(), B(), B(); box(b, (-7, 2.9, 0), (7, 3.1, 4), H_('#E6C68E'), 0); box(t, (-7, 2.84, 0), (7, 2.9, .9), H_('#D8E0D0'), 0); box(t, (-7, 2.80, .9), (7, 2.9, .96), H_('#8A6A5A'), 0)
    win(t, w, -1.7, 1.35, 2.55, 2.9, .62, '#F6EEDC', '#8EA6C6', None if day else None, 1); [quadw(t, [(x0, 2.72, 2.75), (x1, 2.72, 2.75), (x1 - d, 2.72, 1.25), (x0, 2.72, 1.25)], '#D8705E') for x0, x1, d in ((-2.55, -1.95, .15), (-1.45, -.85, -.0))]
    box(t, (1.0, 2.2, 0), (2.1, 2.85, .92), H_('#F2EEE6'), .02); box(t, (1.12, 2.16, .15), (1.98, 2.2, .72), H_('#59657C'), .02); [tube(t, [(1.25 + .2 * i, 2.15, .82), (1.25 + .2 * i, 2.19, .82)], .035, H_('#C9574E'), 10) for i in range(4)]; box(t, (2.1, 2.25, 0), (4.6, 2.85, .88), H_('#7E9E96'), .01); box(t, (2.05, 2.2, .88), (4.65, 2.88, .95), H_('#C9A57A'), .01); box(t, (1.05, 2.5, 1.85), (2.05, 2.88, 2.3), H_('#B8BECE'), .02); box(t, (2.4, 2.6, 1.75), (4.4, 2.88, 2.6), H_('#7E9E96'), .02); box(t, (3.38, 2.57, 1.8), (3.42, 2.6, 2.55), H_('#5E7E76'), 0)
    [ball(t, (2.6 + .35 * i, 2.5, 1.05), .09, H_(c), 14, (1, 1, 1.2)) for i, c in enumerate(('#C9574E', '#E2C25A', '#5E7E9E'))]; box(t, (.1, 2.84, 1.35), (.72, 2.9, 2.15), H_('#F6F0E2'), .005); b.obj('w', toon('wallp', shadow=sh, tex=tex_brick(.30, 4, .010, '#DDB87C', .03, 'wall', 0, .10, 0), rim_amt=0), False); t.obj('t', C.SET, False); w.obj('g', C.SET, False); doodle(A_(.30, 2.82, 1.9), 'heart', 1.5); doodle(A_(.52, 2.82, 1.65), 'sun', 1.4); doodle(A_(.30, 2.82, 1.5), 'puppy', 1.2)
def table(y=0, w=1.7, z=.74, col='#A5683A', d=.9): b = B(); box(b, (-w/2, y - d/2, z - .05), (w/2, y + d/2, z), H_(col), .015); [box(b, (x - .04, yy - .04, 0), (x + .04, yy + .04, z - .05), H_('#8A5430'), .005) for x in (-w/2 + .1, w/2 - .1) for yy in (y - d/2 + .1, y + d/2 - .1)]; return put_(b, 'tb', Matrix(), C.PL, False)
def crayons(M):
    for i, c in enumerate(('#D8484E', '#3E6EC0', '#E2B32E', '#4F9A74', '#8A5E9E')): b = B(); tube(b, [(0, 0, 0), (.075, 0, 0), (.09, 0, 0)], [.009, .009, .002], H_(c), 8); put_(b, 'cr', M @ A_(.05 * i, .03 * (i % 2), .01) @ RZ(35 + 40 * i))
@S_
def bridge(sh, lit=None):
    floor('#B4A698', cobble(sh), -6, 1.6); b, t = B(), B(); w = B(); quadw(w, [(-40, 2.2, -4), (40, 2.2, -4), (40, 34, -4), (-40, 34, -4)], '#6E9AB0' if not lit else '#3A4A78'); w.obj('river', toon('river', shadow=sh, tex=tex_brick(2.6, .5, .020, '#9CC4D0' if not lit else '#5A6EA8', .10, 'floor', .3, .2), rim_amt=0), False)
    box(b, (-16, 1.55, -1), (16, 1.95, .28), H_('#C2AE98'), .01); box(t, (-16, 1.5, 1.02), (16, 2.0, 1.16), H_('#DCCDB6'), .02)
    for x in np.arange(-15.8, 16, .42): K.lathe(b, [(.05, .28), (.10, .42), (.065, .62), (.10, .82), (.05, 1.02)], H_('#D2BEA6'), 10, (x, 1.75, 0))
    for x in (-8, -4, 0, 4, 8): box(b, (x - .22, 1.5, 0), (x + .22, 2.0, 1.3), H_('#C2AE98'), .02); ball(t, (x, 1.75, 1.45), .17, H_('#DCCDB6'), 20)
    b.obj('b', C.SET, False); t.obj('t', C.SET, False); r = np.random.default_rng(4); q, w2 = B(), B()
    for i, x in enumerate(np.arange(-30, 31, 2.7)): h = r.uniform(2.5, 6.5); col = ['#C08A6A', '#D8C08C', '#A8829A', '#8FB0A6', '#C9705A'][i % 5]; box(q, (x, 34, -4), (x + 2.6, 37, h), H_(col), 0); q.add([(x, 34, h), (x + 2.6, 34, h), (x + 1.3, 34, h + 1.7)], [(0, 1, 2)], H_('#8A5E56')); [box(w2, (x + .4 + .75 * k, 33.9, z), (x + .85 + .75 * k, 34, z + .8), H_('#F2D08A' if lit else '#5E7898'), 0) for k in range(3) for z in np.arange(-1.5, h - 1, 1.6)]
    cx = 5.5; box(q, (cx - 1.4, 32, -4), (cx + 1.4, 34, 11), H_('#D2B890'), 0); q.add([(cx - 1.7, 32, 11), (cx + 1.7, 32, 11), (cx, 32.5, 15)], [(0, 1, 2)], H_('#5E7E7A')); q.obj('town', C.SET, False); w2.obj('tw', C.SET, False); ov(A_(cx, 31.9, 9), 1.1, 1.1, '#FBF6EA'); line(A_(cx, 31.85, 9), [(0, 0, 0), (.45, 0, .55)], .09); line(A_(cx, 31.85, 9), [(0, 0, 0), (0, 0, .85)], .07)
@S_
def cityhall(sh, screen='11', door=0, port=1):
    floor('#B8C4C6', tiles(sh, .9, '#8CA0A6', .06)); b, t, w = B(), B(), B(); box(b, (-12, 6, 0), (12, 6.2, 6), H_('#B9CCCB'), 0); box(t, (-12, 5.9, 0), (12, 6, .3), H_('#8CA4A6'), 0); box(t, (-12, 5.9, 4.4), (12, 6, 4.6), H_('#D2A24C'), 0); b.obj('w', toon('hallw', shadow=sh, tex=tex_brick(1.2, .8, .008, '#9CB4B4', .03, 'wall', 0, .10), rim_amt=0), False)
    for i, x in enumerate(np.arange(-11, 11.5, 1.25)):
        if -2.2 < x < 2.2 and (port or door): continue
        for j, z in enumerate((1.2, 2.45, 3.6)): wallmirror(x + .3 * (j % 2), z, 5.9, .34 + .06 * ((i + j) % 3), .44)
    for x in (-6.6, 6.6): K.lathe(t, [(.42, 0), (.42, .3), (.32, .4), (.30, 5.2), (.45, 5.5)], H_('#D8E0DC'), 26, (x, 4.6, 0))
    t.obj('t', C.SET, False)
    if port: poster(-1.0, 2.75, 5.88, 1.7)
    bx(A_(1.25, 5.75, 3.55), (-.75, 0, -.42), (.75, .15, .42), '#232738', .02); tx('NOW SERVING', .13, '#9FD6DC', A_(1.25, 5.74, 3.82)); screen and tx(screen, .50, '#FFB84A', A_(1.25, 5.74, 3.45), 'ariblk')
    if door: bx(A_(1.25, 5.86, 0), (-.7, 0, 0), (.7, .1, 2.55), '#6E4A34', .01); quad(A_(1.25, 5.84, 1.55), 1.0, 1.5, '#7E98A0', 0); tx('MUSEUM', .17, '#E2C27A', A_(1.25, 5.83, 2.42))
def bench(y, x0=-3, x1=3, n=1): b = B(); box(b, (x0, y - .02, .42), (x1, y + .40, .50), H_('#A5683A'), .01); box(b, (x0, y + .36, .50), (x1, y + .42, .98), H_('#A5683A'), .01); [box(b, (x, y, 0), (x + .06, y + .4, .44), H_('#59657C'), 0) for x in np.arange(x0 + .1, x1, 1.2)]; put_(b, 'bn', Matrix(), C.PL, False)
@S_
def booth(sh):
    floor('#8FB3B0', tiles(sh, .3, '#6E9296', .05)); b = B(); box(b, (-4, 3.3, 0), (4, 3.4, 4), H_('#9FC0BC'), 0); b.obj('b', toon('tile', shadow=sh, tex=tex_brick(.21, .21, .007, '#5E7C82', .05, 'wall', 0, .16, 0), rim_amt=0), False)
    for x, z, w_, h_ in ((-1.9, 1.6, .36, .7), (-.9, 1.75, .3, .5), (.95, 1.75, .32, .5), (1.95, 1.6, .36, .7)): wallmirror(x, z, 3.24, w_, h_)
    b = B(); box(b, (-1, .6, 2.62), (1, .75, 2.70), np.ones(3), .01); b.obj('tube', G('tube', '#FFFFFF'))
@S_
def office(sh, port=1):   # Vance's back office at dusk
    floor('#7A5A56', wood(sh)); b, t, w = B(), B(), B(); box(b, (-7, 3.4, 0), (7, 3.6, 4), H_('#8E7E9E'), 0); box(t, (-7, 3.34, 0), (7, 3.4, .35), H_('#5E4E6E'), 0); win(t, w, 1.5, 1.1, 2.7, 3.4, .85, '#D8C8C8', '#E0A48E', '#F0B48E', 1); box(t, (-3.2, 2.9, 0), (-1.7, 3.38, 2.3), H_('#6E5A6A'), .01); [box(t, (-3.1, 2.86, .1 + .55 * i), (-1.8, 2.9, .57 + .55 * i), H_('#82707E'), .01) for i in range(4)]; [box(t, (-2.55, 2.82, .32 + .55 * i), (-2.35, 2.87, .36 + .55 * i), H_('#D2A24C'), 0) for i in range(4)]
    b.obj('w', toon('plaster', shadow=sh, tex=tex_wash(.16, .7), rim_amt=0), False); t.obj('t', C.SET, False); w.obj('g', C.SET, False); port and poster(-.55, 2.0, 3.36, .75)
    b = B(); box(b, (3.0, 2.4, 0), (5.2, 3.2, .78), H_('#7E4A32'), .01); [box(b, (3.2 + .4 * i, 2.5, .78), (3.5 + .4 * i, 2.9, .84 + .05 * i), H_('#F0E6D2'), 0) for i in range(4)]; b.obj('dk', C.SET, False)
@S_
def bedroom(sh, moon=0):
    floor('#9A7A6A', wood(sh)); b, t, w = B(), B(), B(); box(b, (-6, 2.8, 0), (6, 3.0, 4), H_('#8AA4B8' if not moon else '#5A6A9A'), 0); box(t, (-6, 2.74, 0), (6, 2.8, .3), H_('#E6E0D4'), 0); win(t, w, 1.6, 1.2, 2.6, 2.8, .7, '#F0E8DC', '#9EBCD2' if not moon else '#3A4A86', None, 1); b.obj('w', toon('wallb', shadow=sh, tex=tex_brick(.35, 4, .012, '#7A94A8' if not moon else '#4A5A8A', .02, 'wall', 0, .1, 0), rim_amt=0), False); t.obj('t', C.SET, False); w.obj('g', C.SET, False)
    [wallmirror(x, z, 2.74, .22, .30) for x, z in ((-2.6, 1.9), (-1.8, 2.2), (-3.3, 2.3))]
def bed(y=.6, x0=-1.2, x1=1.2, col='#C9705A'): b = B(); box(b, (x0, y, .0), (x1, y + 1.5, .45), H_('#8A5430'), .02); box(b, (x0 + .05, y + .02, .42), (x1 - .05, y + 1.45, .62), H_(col), .05); box(b, (x0, y + 1.45, 0), (x1, y + 1.55, 1.25), H_('#8A5430'), .03); put_(b, 'bd', Matrix(), C.PL, False)
@S_
def museum(sh, mir=1, cover=1.0):
    floor('#5E6488', tiles(sh, .8, '#454C74', .07)); b, t = B(), B(); box(b, (-8, 4.4, 0), (8, 4.6, 6), H_('#5E6690'), 0); [K.lathe(t, [(.34, 0), (.34, .3), (.24, .4), (.22, 4.6), (.4, 5)], H_('#8A92B8'), 24, (x, 3.7, 0)) for x in (-3.4, 3.4)]; box(t, (-1.6, 1.6, 0), (1.6, 3.2, .18), H_('#767EA8'), .01); b.obj('w', toon('plaster', shadow=sh, tex=tex_brick(1.4, .7, .010, '#4A5280', .05, 'wall', 0, .16), rim_amt=0), False); t.obj('t', C.SET, False)
    g = B(); quadw(g, [(-4.8, 4.3, 5.2), (-3.9, 4.3, 5.2), (-1.0, .2, .01), (-2.8, .2, .01)], '#8FA8E0'); mir and sheetmirror(A_(0, 2.3, .18), 1.2, 2.3, cover)
@S_
def stadium(sh, stage=1, z0=-.6):
    b, cr, l, m = B(), B(), B(), B(); rng = np.random.default_rng(5); cols = [H_(c) for c in ('#4A62A8', '#3F8078', '#B09A52', '#8C93B8', '#6A4A6E', '#3B4C84', '#A85A5E', '#5C6C94')]; um = [H_(c) for c in ('#C9B84C', '#C0565A', '#4C8C94')]; sk = [H_(c) * .80 for c in P.SK]; y0 = 9
    for r_ in range(14):
        y = y0 + r_ * 1.25; z = z0 + r_ * .78; box(b, (-40, y, z - 1.2), (40, y + 1.3, z), H_('#4A5788') * (1.0 if r_ % 2 else .88), 0)
        for x in np.arange(-24, 24, .92):
            if rng.random() < .14: continue
            x_ = x + rng.uniform(-.15, .15); ball(cr, (x_, y + .3, z + .42), .36, cols[rng.integers(8)], 8, (.85, .6, 1.25)); ball(cr, (x_, y + .25, z + 1.02), .19, sk[rng.integers(6)], 8)
            if rng.random() < .2: lathe(cr, [(.75, 0), (.62, .16), (.32, .3), (0, .36)], um[rng.integers(3)], 8, (x_ + .2, y + .2, z + 1.3))
    b.obj('stands', C.SET, False); cr.obj('mini', C.SET)
    for x in np.linspace(-15, 15, 4): box(m, (x - .2, y0 + 18, 0), (x + .2, y0 + 18.3, 17), H_('#2E365A'), 0); [ball(l, (x - 1.1 + i * .75, y0 + 17.8, 15.4 + j * .75), .3, np.ones(3), 10, (1, .3, 1)) for i in range(4) for j in range(2)]
    m.obj('mast', C.SET, False); l.obj('bulb', G('bulb', '#FFF6DA'))
    if stage: floor('#7A6276', toon('plank', shadow=sh, tex=tex_brick(14, .17, .008, '#2C2336', .10, 'floor', .012, .2, ox=3.5), rim_amt=0), -5, 4.4, 9); b = B(); box(b, (-9, 4.35, -.1), (9, 4.45, .05), H_('#C9A54E'), .005); b.obj('lip', C.SET, False)
@S_
def rows(sh):   # among the audience
    stadium.__wrapped__(sh, 0, -1.2) if hasattr(stadium, '__wrapped__') else stadium(sh, 0, -1.2)
@S_
def plain(sh, col='#C9B08C', fl='#A8744E', wash=.16):   # insert backdrop
    b = B(); box(b, (-8, 2.6, -3), (8, 2.7, 6), H_(col), 0); b.obj('w', toon('plain_' + col, shadow=sh, tex=tex_wash(wash, .9), rim_amt=0), False)
    if fl: floor(fl, wood(sh), -4, 2.6)
@S_
def desk(sh, col='#8E5A3A'):   # looking down on a table top: the 'wall' is wood
    b = B(); box(b, (-4, .12, -3), (4, .2, 4), H_(col), 0); b.obj('w', toon('dk' + col, shadow=sh, tex=tex_brick(5, .22, .005, '#5A3424', .10, 'wall', .02, .2), rim_amt=0), False)
@S_
def theatre(sh):   # operating room
    floor('#A8C4C0', tiles(sh, .5, '#8CACAC')); b, t = B(), B(); box(b, (-6, 3.2, 0), (6, 3.3, 4), H_('#A9CCC4'), 0); b.obj('w', toon('tile', shadow=sh, tex=tex_brick(.25, .25, .006, '#7EA6A2', .05, 'wall', 0, .1, 0), rim_amt=0), False); tube(t, [(.0, 1.6, 4), (.0, 1.4, 2.75)], .04, H_('#B8BECE'), 10); K.lathe(t, [(.0, .28), (.2, .26), (.52, .02), (.5, 0), (0, 0)], H_('#D3D7E2'), 30, (0, .9, 2.45)); box(t, (2, 2.6, 0), (3, 3.1, 1.6), H_('#D3D7E2'), .03); t.obj('t', C.SET); [ov(A_(-1.8, 3.15, 2.2), .42, .42, '#FBF6EA'), line(A_(-1.8, 3.13, 2.2), [(0, 0), (.22, .06)], .02), line(A_(-1.8, 3.13, 2.2), [(0, 0), (0, .33)], .014)]
@S_
def masks(sh, off=0):   # the Mask District: narrow grey street
    floor('#8E8A8E', cobble(sh, '#5A5660')); house(-11, -4.2, 4.6, 7, '#9A9298', sh, br='#7A7278', wn='#C4BEC0', seed=11); house(-4.2, .6, 5.0, 8, '#A89A8E', sh, br='#8A7C70', wn='#C4BEC0', seed=12); house(.6, 5.2, 4.8, 6.6, '#8A929A', sh, br='#6E767E', wn='#C4BEC0', seed=13); house(5.2, 12, 4.6, 7.8, '#A08E92', sh, br='#80707A', wn='#C4BEC0', seed=14)
    b = B(); tube(b, [(-6, 3, 3.6), (0, 3.2, 3.15), (6, 3, 3.6)], .015, H_('#4A4650'), 6); b.obj('rope', C.SET); [paperbag(A_(x, 3.1, 3.05 - (0 if abs(x) > 1 else .1) + .02 * x * x - .2) @ RX(180), 1.6, False) for x in np.arange(-4.5, 5, 1.1)]
