# (YS = year sign, always inside the picture)
# Backrooms film kit: sets, cast and props on top of fk.py / sets.py. Exec'd by every film_X.py (same names as fr.py's globals).
import sets as _sets; _sets.wallmirror = lambda *a, **k: None   # film 1 had mirrors everywhere
W = who; H_ = hexc
_mini = mini
def mini(i, x, y, yaw=0, pose='stand', mood='flat', z=0, vox=.017, **kw):   # the extras of film 1 without their score badges
    h = P.human; P.human = lambda sp, *a, **k: h(dict(sp, badge=0), *a, **k)
    try: return _mini(i, x, y, yaw, pose, mood, z, vox, **kw)
    finally: P.human = h
def YS(n, t, *a):
    k = (C.D - 1.3) / C.D; s = .085 * C.H * k; signb(A_(C.CX - .60 * C.H * k, -1.3, C.CZ + .36 * C.H * k) @ SC(max(.05, pop(t, .05))), n, .20 * len(n) * s / .30 + .06 * C.H, s * 1.4, s)
YW, YW2, CAR = '#F0D668', '#D6B84E', '#B99E5E'
LIGHT.update(yel=('#D8C878', '#D8C878', .46, '#E0D6A8', -34, 52, 4.6, (.66, .60, .58), None, '#FFF4C0'),
 yeld=('#4A4428', '#4A4428', .30, '#8E8AA0', -30, 40, 3.6, (.44, .40, .56), None, '#FFE08A'),
 shop=('#2A2440', '#2A2440', .40, '#D8BCA0', -42, 44, 4.6, (.58, .48, .60), None, '#FFE2A8'))
def wallpaper(sh, col='#D2B248', v=.03): return toon('wp' + col, shadow=sh, tex=tex_brick(.34, 5, .012, col, v, 'wall', 0, .16, 0), rim_amt=0)
def holeshape(s=1.0, n=1, seed=0):   # outline of the hero: round head, hoodie, legs (x, z), feet at 0
    P_ = [(-.27, .0), (-.28, .55), (-.30, .80), (-.42, .86), (-.44, 1.10), (-.30, 1.34), (-.16, 1.42), (-.30, 1.60), (-.31, 1.80), (-.20, 1.98), (-.08, 2.10), (.05, 2.06), (.20, 2.0), (.31, 1.80), (.30, 1.60), (.16, 1.42), (.30, 1.34), (.44, 1.10), (.42, .86), (.30, .80), (.28, .55), (.27, 0)]
    r = np.random.default_rng(seed); o = []
    for a, b_ in zip(P_, P_[1:] + P_[:1]):
        for u in (0, .5): x, z = a[0] + (b_[0] - a[0]) * u, a[1] + (b_[1] - a[1]) * u; o.append(((x + r.uniform(-.035, .035)) * s, max(0, z + r.uniform(-.03, .03)) * s))
    return o
def holewall(y, hole, col, x=9, h=3.2, thick=.16, mat=None, cx=0, ink_=1):
    """wall at depth y with a hole of the given outline cut out (fan of quads from the outline to the frame), brick edge showing"""
    b = B(); n = len(hole); C_ = np.array(hole).mean(0); V_ = [(p[0] + cx, y, p[1]) for p in hole]; O = []
    for p in hole:
        d = np.array(p) - np.array([0, 1.05]); d = d / (np.linalg.norm(d) + 1e-6); k = min((x / abs(d[0])) if abs(d[0]) > 1e-4 else 1e9, ((h - 1.05) / d[1]) if d[1] > 1e-4 else ((1.05) / -d[1]) if d[1] < -1e-4 else 1e9); O.append((cx + d[0] * k, y, 1.05 + d[1] * k))
    F_ = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; K = []
    for i in range(n):   # where two neighbours end on different sides of the frame, one triangle closes the corner
        p, q = O[i], O[(i + 1) % n]; top = max(p[2], q[2]) > h - .001; bot = min(p[2], q[2]) < .001; sx = [np.sign(r[0] - cx) for r in (p, q) if abs(abs(r[0] - cx) - x) < .001]
        if len(sx) == 1 and (top or bot): K.append((cx + sx[0] * x, y, h if top else 0)); F_.append((n + i, n + (i + 1) % n, 2 * n + len(K) - 1))
    b.add(V_ + O + K, F_, H_(col)); put_(b, 'hw', Matrix(), mat or C.SET, False, False)
    e = B(); e.add([(p[0] + cx, y - .01, p[1]) for p in hole] + [((p[0] - C_[0]) * .93 + C_[0] + cx, y + thick, (p[1] - C_[1]) * .94 + C_[1]) for p in hole], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], H_('#8A6A4A')); put_(e, 'he', Matrix(), C.SET, False)
def lightpanel(b, x, y, z=3.16, w=.62, d=.34): box(b, (x - w, y - d, z), (x + w, y + d, z + .03), np.ones(3), 0)
def room_(sh, y=4.6, col=YW, stripe='#D2B248', x=9, h=3.2, lights=1, door=0, dark=0, side=1):
    floor(CAR, toon('carpet', shadow=sh, tex=tex_wash(.22, 3.0), rim_amt=0), -7, y + .2, x + 2); b = B(); box(b, (-x, y, 0), (x, y + .2, h), H_(col), 0); b.obj('w', wallpaper(sh, stripe), False); t = B(); box(t, (-x, y - .05, 0), (x, y, .16), H_('#E9DDB0'), 0); box(t, (-x, y - .05, h - .08), (x, y, h), H_('#E9DDB0'), 0); quadw(t, [(-x, -7, h), (x, -7, h), (x, y, h), (-x, y, h)], '#E6DDB8')
    if side:   # partitions left and right give the maze its depth
        s_ = B(); box(s_, (-4.4, 2.2, 0), (-4.1, y, h), H_(col), 0); box(s_, (3.6, 3.0, 0), (5.2, 3.25, h), H_(col), 0); s_.obj('sd', wallpaper(sh, stripe), False); box(t, (-4.45, 2.15, 0), (-4.05, 2.22, .16), H_('#E9DDB0'), 0); box(t, (3.55, 2.95, 0), (5.25, 3.0, .16), H_('#E9DDB0'), 0); o = B(); box(o, (6.0, y - .06, 0), (7.6, y - .02, 2.4), H_('#4A4024'), 0); o.obj('dk', C.SET, False)
    t.obj('t', C.SET, False)
    if lights: l = B(); [lightpanel(l, x_, y_, h - .05) for x_ in (-3.2, 0, 3.2) for y_ in ((1.0, 3.4) if y > 3.5 else (1.0,))]; l.obj('lp', G('lamp' + str(dark), '#FFFBE0' if not dark else '#7A745A'))
@S_
def back(sh, dark=0, stripe='#D2B248', col=YW, y=4.6, side=1): room_(sh, y=y, dark=dark, col=col, stripe=stripe, side=side)
@S_
def hall(sh, dark=0, n=9):   # long corridor straight away from the camera
    L_ = 34; floor(CAR, toon('carpet', shadow=sh, tex=tex_wash(.22, 3.0), rim_amt=0), -7, L_, 2.2); b, t, l = B(), B(), B()
    for s in (-1, 1): box(b, (min(s * 2.1, s * 2.3), -7, 0), (max(s * 2.1, s * 2.3), L_, 3.0), H_(YW), 0); [box(t, (min(s * 2.02, s * 2.1), y - .5, 0), (max(s * 2.02, s * 2.1), y + .5, 2.3), H_('#5A4E2C'), 0) for y in np.arange(5 + 2 * (s > 0), L_, 6)]; box(t, (min(s * 2.05, s * 2.1), -7, 0), (max(s * 2.05, s * 2.1), L_, .14), H_('#E9DDB0'), 0)
    box(b, (-2.3, L_, 0), (2.3, L_ + .2, 3), H_(YW), 0); quadw(t, [(-2.3, -7, 3), (2.3, -7, 3), (2.3, L_, 3), (-2.3, L_, 3)], '#E6DDB8'); [lightpanel(l, 0, y, 2.95, .55, .5) for i, y in enumerate(np.arange(2.5, L_, 3.4)) if not (dark and i >= dark - 1)]
    b.obj('w', wallpaper(sh), False); t.obj('t', C.SET, False); l.v and l.obj('lp', G('lamp', '#FFFBE0'))
WC = [(YW, '#D2B248'), ('#C98A6A', '#8A5040'), ('#9A9AA2', '#74747E'), ('#7E8CA0', '#5A6880')]
@S_
def holes(sh, n=8, kind=0, k0=0, end='#FFF6D0', gap=2.2):   # n walls one behind the other, each with the hero's outline
    floor(CAR if kind < 1 else '#8A8078', toon('carpet', shadow=sh, tex=tex_wash(.22, 3.0), rim_amt=0), -7, 8 + n * gap, 11); c, s = WC[kind]; m = wallpaper(sh, s) if kind == 0 else toon('hbr%d' % kind, shadow=sh, tex=tex_brick(.42, .16, .012, s, .10) if kind == 1 else tex_wash(.16, .7), rim_amt=0); l = B()
    for i in range(n): holewall(2.6 + i * gap, holeshape(1.12, seed=i), c, mat=m, x=9 + i * 1.4, h=3.2 + (0 if i else 0)); lightpanel(l, 0, 1.4 + i * gap, 3.12)
    l.obj('lp', G('lamp', '#FFFBE0')); b = B(); quadw(b, [(-16, 2.7 + n * gap, 0), (16, 2.7 + n * gap, 0), (16, 2.7 + n * gap, 5), (-16, 2.7 + n * gap, 5)], end); b.obj('end', G('endg', end), False); q = B(); quadw(q, [(-12, -7, 3.2), (12, -7, 3.2), (12, 2.6, 3.2), (-12, 2.6, 3.2)], '#E6DDB8'); q.obj('ceil', C.SET, False)
@S_
def brick_(sh, col='#C98A6A', m='#8A5040', y=3.0): floor('#8A7A6A', toon('carpet', shadow=sh, tex=tex_wash(.22, 3.0), rim_amt=0), -7, y); b = B(); box(b, (-9, y, 0), (9, y + .2, 4), H_(col), 0); b.obj('w', toon('bbr', shadow=sh, tex=tex_brick(.44, .17, .012, m, .12), rim_amt=0), False)
@S_
def conc(sh, crack=0, y=3.0, num=0, steel=0):
    floor('#7E7A78', toon('carpet', shadow=sh, tex=tex_wash(.22, 3.0), rim_amt=0), -7, y); b = B(); box(b, (-9, y, 0), (9, y + .2, 4), H_('#9A9AA2' if not steel else '#7E8CA0'), 0); b.obj('w', toon('cnc%d' % steel, shadow=sh, tex=tex_brick(2.4, 1.6, .014, '#74747E' if not steel else '#56647C', .05, 'wall', 0, .22), rim_amt=0), False)
    if num: tx(str(num), .62, '#D8C46A' if not steel else '#E8EEF6', A_(-1.55, y - .02, 2.15), 'ariblk')
    if crack: r = np.random.default_rng(3); [line(A_(0, y - .02, 1.4), [(0, 0)] + [(math.cos(a) * q + r.uniform(-.08, .08), math.sin(a) * q + r.uniform(-.08, .08)) for q in np.linspace(.2, r.uniform(.5, 1.1) * crack, 5)], .014, '#4A4A54') for a in np.linspace(0, 6.28, 10)[:-1]]
SKC = ['#D8484E', '#3E6EC0', '#E2B32E', '#4F9A74', '#8A5E9E', '#F2EEE6', '#E58CAA', '#E0903A', '#3A4468', '#7EC0C8']
def sock(b, p, a, c, s=1.0, c2='#F2EEE6'):   # small bent sock lying at p, angle a
    f = lambda x, z: (p[0] + s * (x * math.cos(a) - z * math.sin(a)), p[1] - .02, p[2] + s * (x * math.sin(a) + z * math.cos(a))); tube(b, [f(0, .20), f(0, .09), f(.01, .02), f(.06, -.02), f(.14, -.025)], [.050 * s, .046 * s, .050 * s, .046 * s, .034 * s], H_(c), 9); tube(b, [f(0, .205), f(0, .165)], .054 * s, H_(c2), 9)
def sockpile(cx=0, cy=2.0, w=3.4, h=3.0, n=900, seed=1):
    r = np.random.default_rng(seed); b = B(); g = B(); ball(g, (cx, cy + .5, 0), 1, H_('#6A5A6E'), 24, (w * .95, 1.2, h * .93)); g.obj('core', C.SET)
    for i in range(n): a = r.uniform(.05, math.pi - .05); q = r.uniform(0, 1) ** .55; x = cx + w * q * math.cos(a); z = h * q * math.sin(a); y = cy + .5 - 1.25 * math.sqrt(max(0, 1 - q * q)) + r.uniform(-.05, .05); sock(b, (x, y, max(.05, z)), r.uniform(0, 6.28), SKC[r.integers(10)], r.uniform(.8, 1.25), SKC[r.integers(10)])
    b.obj('socks', C.SET)
@S_
def socks(sh, n=800, w=3.6, h=3.1): room_(sh, y=4.6, side=0); sockpile(0, 2.2, w, h, n)
def hooks(y=2.92, xs=np.arange(-3.4, 3.5, .62), z=1.95, um=1):
    b = B(); box(b, (xs[0] - .3, y - .05, z - .05), (xs[-1] + .3, y, z + .05), H_('#8A5E3E'), .01); [tube(b, [(x, y - .04, z), (x, y - .14, z - .02), (x, y - .14, z + .05)], .014, H_('#C9A54E'), 7) for x in xs]
    if um: [(tube(b, [(x, y - .13, z - .02), (x, y - .13, z - .82)], .012, H_('#7A5A3A'), 6), tube(b, [(x, y - .13, z - .16), (x, y - .13, z - .42), (x, y - .13, z - .74)], [.020, .062, .016], H_(SKC[(i * 3) % 10]), 10)) for i, x in enumerate(xs) if i % um == 0]
    return b
@S_
def lost(sh, um=1, dark=0): room_(sh, y=3.0, side=0, dark=dark); hooks(2.95, um=um).obj('hk', C.SET); b = B(); r = np.random.default_rng(5); [box(b, (x, 2.3, 0), (x + .9, 2.9, .5 + .25 * (i % 2)), H_(c), .02) for i, (x, c) in enumerate(((-3.6, '#A5683A'), (-2.5, '#7E4A32'), (2.2, '#6E8A4E'), (3.2, '#A5683A')))]; b.obj('bxs', C.SET, False)
@S_
def shelves(sh):   # Lost and Found: rows of shelves
    room_(sh, y=4.6, side=0); b = B(); r = np.random.default_rng(8)
    for x0 in (-7.2, -3.9, 1.7, 5.0):
        for z in (.1, .95, 1.8, 2.6): box(b, (x0, 3.7, z - .05), (x0 + 2.4, 4.4, z), H_('#A5683A'), .01); [box(b, (x, 3.75, z), (x + .28, 4.1, z + r.uniform(.2, .55)), H_(SKC[r.integers(10)]) * .85, .03) for x in np.arange(x0 + .1, x0 + 2.1, .38) if r.random() < .8]
        for x in (x0, x0 + 2.36): box(b, (x, 3.68, 0), (x + .06, 4.42, 2.9), H_('#7E4A32'), 0)
    b.obj('sv', C.SET, False)
@S_
def store(sh):   # closed furniture shop, night
    floor('#6E5A66', wood(sh)); b = B(); box(b, (-9, 4.2, 0), (9, 4.4, 4), H_('#7E6A8E'), 0); b.obj('w', toon('plaster', shadow=sh, tex=tex_wash(.16, .7), rim_amt=0), False); t, w = B(), B(); [win(t, w, x, 1.0, 2.8, 4.2, .8, '#D8C8C8', '#2E3A66', None, 1) for x in (-4.6, 4.6)]; box(t, (-9, 4.12, 0), (9, 4.2, .3), H_('#4E3E5E'), 0); r = np.random.default_rng(3); [box(t, (x, 3.2, 0), (x + 1.0, 4.0, h_), H_(c), .03) for x, h_, c in ((-3.2, 1.2, '#8E6A5A'), (2.1, 1.7, '#7A6A8A'), (3.2, .9, '#8E6A5A'))]; t.obj('t', C.SET, False); w.obj('g', C.SET, False)
def olddoor(M, u=0, glow=1, w=.92, h=2.15, knob=1):   # the door that isn't on the plan; u = open 0..1 (hinge left)
    bx(M, (-w/2 - .12, .02, 0), (w/2 + .12, .10, h + .12), '#5A3E34', .01); quad(M @ A_(0, 0, h/2), w, h, '#F6E48A' if glow else '#3A3024', .01); D = M @ A_(-w/2, 0, 0) @ RZ(-100 * u); bx(D, (0, -.05, 0), (w, .0, h), '#9A5A3E', .01); [bx(D, (.14, -.065, z0), (w - .14, -.05, z1), '#874C34', .006) for z0, z1 in ((.18, .95), (1.12, 1.95))]
    if knob: b = B(); ball(b, (w - .09, -.09, 1.02), .038, H_('#E2BE6A'), 14); put_(b, 'kn', D)
    return D
def key(M, s=1.0, snap=0):   # old key, brass tag. shaft along +z down, bow at top
    M = M @ SC(s)
    b = B(); tube(b, [(.075 * math.cos(q), 0, .16 + .075 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 25)[:-1]], .017, H_('#C99A45'), 9, True); tube(b, [(0, 0, .09), (0, 0, -.02 if snap else -.20)], .017, H_('#C99A45'), 9); put_(b, 'ky', M); b = B()
    if snap: M2 = M @ A_(.10 * snap, 0, -.12 * snap) @ RY(50 * snap); tube(b, [(0, 0, -.03), (0, 0, -.20)], .017, H_('#C99A45'), 9)
    else: M2 = M
    box(b, (0, -.012, -.20), (.075, .012, -.16), H_('#C99A45'), 0); box(b, (0, -.012, -.13), (.055, .012, -.095), H_('#C99A45'), 0); put_(b, 'kb', M2); b = B(); tube(b, [(-.07, 0, .14), (-.13, 0, .06)], .005, H_('#8A5E3E'), 6); put_(b, 'str', M); ov(M @ A_(-.15, 0, .0), .055, .055, '#E2BE6A', -.004)
def ringkeys(M, s=1.0, t=0, n=7):
    M = M @ SC(s) @ RY(9 * math.sin(t * 7)); b = B(); tube(b, [(.11 * math.cos(q), 0, .11 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 25)[:-1]], .012, H_('#C9A54E'), 8, True)
    for i in range(n): a = -math.pi / 2 + (i - (n - 1) / 2) * .32 + .10 * math.sin(t * 9 + i); p = (.11 * math.cos(a), -.004 * i, .11 * math.sin(a)); q = (p[0] + .15 * math.cos(a), p[1], p[2] + .15 * math.sin(a)); tube(b, [p, q], .010, H_('#D8B45E' if i % 2 else '#B8BECE'), 6); ball(b, q, .022, H_('#D8B45E' if i % 2 else '#B8BECE'), 8, (1, .4, 1))
    put_(b, 'rk', M)
def diamond(b, x, y, z, r, c='#BFEAF6'): n = 8; V_ = [(x + r * math.cos(a), y + r * .6 * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]] + [(x + .6 * r * math.cos(a), y + .4 * r * math.sin(a), z + r * .38) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]] + [(x, y, z - r * .95)]; b.add(V_, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(i, (i + 1) % n, 2 * n) for i in range(n)] + [tuple(range(n, 2 * n))], H_(c))
def gems(cx, cy, w, h, n=120, seed=2, big=1.0, ring_=0, name='gm'):
    r = np.random.default_rng(seed); b = B()
    for i in range(n):
        q = r.uniform(0, 1) ** .5; a = r.uniform(.03, math.pi - .03); x = cx + w * q * math.cos(a); z = max(.05, h * q * math.sin(a)); y = cy - .5 * math.sqrt(max(0, 1 - q * q))
        if ring_ and i % ring_: tube(b, [(x + .05 * math.cos(u), y, z + .05 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 13)[:-1]], .013, H_('#E2BE6A'), 6, True)
        else: diamond(b, x, y, z, r.uniform(.05, .10) * big, ['#BFEAF6', '#E8FAFF', '#9ED6EC', '#F6D2E2'][r.integers(4)])
    put_(b, name, Matrix(), C.PM, False)
def sack(M, full=1.0, s=1.0):   # Cole's bag
    M = M @ SC(s); b = B(); K.lathe(b, [(0, 0), (.20, .01), (.27 * full, .14), (.26 * full, .28), (.12, .42), (.15, .50)], H_('#8A6A4A'), 24); put_(b, 'sk', M); b = B(); tube(b, [(.125 * math.cos(q), .125 * math.sin(q), .42) for q in np.linspace(0, 6.28, 17)[:-1]], .014, H_('#D8B45E'), 6, True); [diamond(b, x, -.03, .53, .05) for x in (-.07, .03, .09)] if full > .6 else 0; put_(b, 'st', M)
def bathtub(M, fill=1): M = M; b = B(); P.etube(b, [Vector((0, 0, .08)), Vector((0, 0, .16)), Vector((0, 0, .50))], [.50, .64, .76], [.24, .30, .36], 28); put_(b, 'tub', M); b = B(); tube(b, [(.77 * math.cos(q), .37 * math.sin(q), .51) for q in np.linspace(0, 6.28, 33)[:-1]], .035, H_('#F2EEE6'), 8, True); [ball(b, (sx * .42, sy * .18, .05), .06, H_('#C9A54E'), 10) for sx in (-1, 1) for sy in (-1, 1)]; put_(b, 'rim', M)
def tubgold(M):
    r = np.random.default_rng(4); b = B(); [tube(b, [(x + .05 * math.cos(u), y + .02 * math.sin(u), z + .05 * math.sin(u)) for u in np.linspace(0, 6.28, 11)[:-1]], .013, H_('#E2BE6A' if i % 5 else '#E8FAFF'), 6, True) for i in range(110) for x, y in [(r.uniform(-.64, .64), r.uniform(-.26, .26))] for z in [.50 + .16 * (1 - (x / .7) ** 2) * r.uniform(.5, 1)]]; put_(b, 'gld', M)
def sofa(M, col='#C9574E'): b = B(); box(b, (-.95, -.38, .14), (.95, .38, .46), H_(col), .06); box(b, (-.95, .20, .40), (.95, .46, .95), H_(col), .08); [box(b, (min(s * .80, s * 1.05), -.40, .14), (max(s * .80, s * 1.05), .44, .66), H_(col), .07) for s in (-1, 1)]; [box(b, (s * .85 - .04, -.3, 0), (s * .85 + .04, -.22, .15), H_('#5A3E34'), 0) for s in (-1, 1)]; put_(b, 'sofa', M)
def cake(M, cut=0): 
    for s in (-1, 1): N = M @ A_(s * .10 * cut, 0, 0); b = B(); n = 18; A = np.linspace(-math.pi / 2, math.pi / 2, n) if s > 0 else np.linspace(math.pi / 2, 3 * math.pi / 2, n); [b.add([(r_ * math.cos(a), r_ * .8 * math.sin(a), z0) for a in A] + [(r_ * math.cos(a), r_ * .8 * math.sin(a), z1) for a in A], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [tuple(range(n, 2 * n)), (0, n, 2 * n - 1, n - 1)], H_(c)) for r_, z0, z1, c in ((.22, 0, .15, '#E6B87A'), (.225, .15, .19, '#F2A8BC'))]; ball(b, (s * .09, 0, .21), .025, H_('#D8484E'), 10); put_(b, 'ck', N, C.PM, False)
def boot(M, s=1.0): M = M @ SC(s); b = B(); P.limb(b, [Vector((0, .06, .20)), Vector((0, .05, .10)), Vector((0, -.02, .05)), Vector((0, -.16, .045))], [.062, .064, .062, .046], 14); o = P.fuse(b, 'bt', C.PM, '#2E3450', .005, 3); o.data.transform(M); b = B(); [ball(b, (x, y, .0), .014, H_('#E9E5E2'), 8) for x in (-.03, .03) for y in (-.14, -.05, .06)]; [box(b, (-.035, -.10 + .035 * i, .108 - .002 * i), (.035, -.088 + .035 * i, .116), H_('#F2EEE6'), 0) for i in range(3)]; put_(b, 'std', M)
def bits(t, n=26, c=(0, .0, 1.3), sp=3.2, col=('#D9C46A', '#E9DDB0', '#8A6A4A'), seed=1, size=.07, t0=0, fwd=1.2, g=6.0, life=1.3, name='bt'):   # flying plaster / brick
    u = t - t0
    if not 0 <= u < life: return
    r = np.random.default_rng(seed); b = B()
    for i in range(n):
        a, e, v = r.uniform(0, 6.28), r.uniform(-.3, 1.2), sp * r.uniform(.4, 1.1); x, z, y = c[0] + math.cos(a) * math.cos(e) * v * u, c[2] + math.sin(e) * v * u - g / 2 * u * u, c[1] - r.uniform(.1, 1) * fwd * v * u * .4; k = size * r.uniform(.4, 1.3); q = r.uniform(0, 6.28) + 5 * u; V_ = [(x + k * math.cos(q + w_) * f_, y + dy, z + k * math.sin(q + w_) * f_) for dy in (0, k * .6) for w_, f_ in ((0, 1), (1.4, .8), (3.0, 1.1), (4.6, .7))]
        if z > -.05: b.add(V_, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], H_(col[i % len(col)]))
    b.v and put_(b, name, Matrix(), C.PM, False)
def dust(t, c=(0, -.1, .3), n=9, t0=0, w=1.0, col='#EFE6C2', s=1.0, seed=2, life=1.4):
    u = t - t0
    if not 0 <= u < life: return
    r = np.random.default_rng(seed); b = B(); k = ss(u, 0, .35) * (1 - ss(u, life * .55, life))
    if k < .03: return
    [ball(b, (c[0] + w * (i / (n - 1) - .5) * 2 * (.5 + .6 * ss(u, 0, .7)), c[1] + r.uniform(-.1, .1), c[2] + r.uniform(0, .25) * s + .25 * u), r.uniform(.05, .11) * s * k, H_(col), 14, (1.5, 1, .8)) for i in range(n)]; put_(b, 'du', Matrix(), C.PM, True, False)
def burst(M, t, t0=0, r=.9, col='#FFF4B0', n=12, life=.28):   # impact star
    u = t - t0
    if not 0 <= u < life: return
    k = r * (.5 + .7 * u / life); b = B(); b.add([((k if i % 2 else k * .55) * math.cos(a), 0, (k if i % 2 else k * .55) * math.sin(a)) for i, a in enumerate(np.linspace(0, 6.2832, 2 * n + 1)[:-1])], [list(range(2 * n))], H_(col)); put_(b, 'bst', M, toon('vflat', flat=True, haze=False), False, False)
def speed(M, t, n=16, r0=.75, r1=2.4, col='#FFFDF0', w=.012): r = np.random.default_rng(int(t * 12) % 5); [line(M, [(math.cos(a) * r0 * q, math.sin(a) * r0 * q * .7), (math.cos(a) * r1, math.sin(a) * r1 * .7)], w * r.uniform(.6, 1.6), col) for a in r.uniform(0, 6.28, n) for q in (r.uniform(.9, 1.5),)]
def cracks(M, u=1.0, n=9, r=1.0, col='#5A4A30', w=.012, seed=3): rr = np.random.default_rng(seed); [line(M, [(0, 0)] + [(math.cos(a + .25 * math.sin(3 * q + a)) * q * r * u, math.sin(a + .25 * math.sin(3 * q + a)) * q * r * u) for q in np.linspace(.2, rr.uniform(.6, 1.1), 5)], w, col) for a in np.linspace(0, 6.28, n + 1)[:-1] + rr.uniform(-.2, .2, n)]
def patch(M, u, s=1.0, col=YW, dark='#4A3A20', seed=0):   # hole in a wall drawn on its surface, u = 1 open .. 0 healed (closes like an eye)
    h = holeshape(s, seed=seed)
    if u > .02: b = B(); b.add([(x * u ** .5, 0, 1.05 * s + (z - 1.05 * s) * u) for x, z in h], [list(range(len(h)))], H_(dark)); put_(b, 'pt', M, toon('vflat', flat=True, haze=False), False, False); line(M, [(x * u ** .5, -.006, 1.05 * s + (z - 1.05 * s) * u) for x, z in h + h[:1]], .022, '#8A6A4A')
def tag(M, s=1.0, rows=(('BISCUIT', .036, .012), ('call Mia', .022, -.024))): M = M @ SC(s); ov(M, .105, .075, '#C99A45', .004); ov(M, .095, .066, '#E2BE6A'); [tx(a, z, '#4A3420', M @ A_(0, -.002, y), 'arialbd') for a, z, y in rows]
def badgew(M, s=1.0, back=0, n=99):   # Walter's brass badge
    M = M @ SC(s); bx(M, (-.17, 0, -.075), (.17, .02, .075), '#C99A45', .015)
    if not back: tx('WALTER', .062, '#4A3420', M @ A_(0, -.004, .018), 'timesbd'); tx('1961', .040, '#4A3420', M @ A_(0, -.004, -.040), 'timesbd')
    else: [line(M, [(-.15 + .0155 * (i % 20), -.004, .05 - .025 * (i // 20)), (-.15 + .0155 * (i % 20) + .002, -.004, .033 - .025 * (i // 20))], .0016, '#4A3420') for i in range(int(n))]
def signb(M, txt, w=1.5, h=.62, sz=.34, col='#C8242E'):   # thumbnail-style sign board
    bx(M, (-w/2 - .05, .01, -h/2 - .05), (w/2 + .05, .09, h/2 + .05), '#4A4E5C', .02); bx(M, (-w/2, -.01, -h/2), (w/2, .02, h/2), col, .01); tx(txt, sz, '#FFFFFF', M @ A_(0, -.016, 0), 'impact')
# ------------------------------------------------ cast
def beard(L=.1, col='#3A2A2E', g=0):
    """post hook: beard of length L (head units) hanging from the jaw"""
    def f(c):
        b = B(); S = c['S']; k = min(1.0, .55 + L)
        for x, z in ((-.235, -.045), (-.215, -.105), (-.175, -.160), (-.120, -.205), (-.06, -.232), (0, -.240), (.06, -.232), (.120, -.205), (.175, -.160), (.215, -.105), (.235, -.045)): p = S(x, z, -.012); q = 1 - abs(x) / .30; P.limb(b, [Vector(p), Vector((p[0] * 1.04, p[1] - .030, p[2] - .45 * L * (.45 + .75 * q))), Vector((p[0] * .86 + .015 * math.sin(C.t * 2 + x * 9), p[1] - .020, p[2] - L * (.42 + .80 * q ** .6) - .03 * L * (round(x * 50) % 2)))], [.050 * k, .066 * k * (.7 + .4 * q), .020], 10)
        if L > .12: [P.limb(b, [Vector(S(0, -.060, .010)), Vector(S(i * .055, -.066, .012)), Vector(S(i * .115, -.100, .006))], [.017, .024, .012], 10) for i in (-1, 1)]
        o = P.fuse(b, 'brd', C.PM, col, .0095, 3); o.data.transform(c['M'])
    return f
def h_wild(q, W, rb): mkhero_mop(q, W, rb); r = np.random.default_rng(9); [tube(q, [W(*(d * rb)), W(*(d * rb * 1.18 + np.array([0, 0, .02]))), W(*(d * rb * 1.36 + np.array([.03 * math.sin(j), .02, .01])))], [.05, .040, .008], np.ones(3), 8) for j in range(24) for d in [np.array([math.cos(j * 2.4) * math.sin(.3 + .05 * j), abs(math.sin(j * 2.4)) * math.sin(.3 + .05 * j) * .8 - .05, math.cos(.3 + .05 * j)])]]
from mkhero import mop as mkhero_mop
def tears_(c):   # rips and dirt on the hoodie
    up = c['up']; g = c['g']; [P.stroke(c['ink'], [up(x * g, -.128 * g - .012, z), up(x * g + .028, -.130 * g - .012, z - .020), up(x * g + .005, -.130 * g - .012, z - .036)], .0045) for x, z in ((-.09, 1.24), (.07, 1.12), (-.04, .98))]
def you(yr=0, **k):   # the hero by year: same skinny boy, hair and beard grow, the hoodie wears out
    c = dict(CAST['YOU']); c['badge'] = 0; sp = dict(c['sp'], h=1.62, top=['#2F62C8', '#3A66BE', '#4468B0', '#4C6AA2'][min(3, yr // 3)]); sp['g'] = .84; c['sp'] = sp; sp.pop('badge', None)
    if yr >= 3: sp['extra'] = tears_
    if yr >= 1: c['post'] = beard({1: .05, 2: .10, 3: .14, 4: .19, 5: .25, 6: .30, 7: .36, 8: .42, 9: .48, 10: .55}[min(10, yr)])
    if yr >= 4: c['pal'] = dict(c['pal'], hairfn=h_wild)
    c['nm'] = 'you'; return c
Y_ = {i: you(i) for i in range(11)}
YOU = lambda yr, x=0, y=0, yaw=0, pose='stand', mood='dead', **k: W(Y_[yr], x, y, yaw, pose, mood, **k)
COLE_ = dict(sp=dict(h=1.70, g=.92, top='#C9574E', bulk=1.06, legs='#3C4258', shoe='#F2EEE6', collar='#F2EEE6', zip=1, hem=.85), pal=pal('#EFCBAE', '#C98A3E', h_short, .92, '#3E6E4E', '#8EC09A'), hd=(.88, .92, 1.06), hr=.90)
COLER = dict(sp=dict(h=1.76, g=1.0, top='#F4F0EA', bulk=1.10, legs='#EDE6DA', shoe='#C9A54E', hem=.78, extra=suit), pal=pal('#EFCBAE', '#C98A3E', h_short, .90, '#3E6E4E', '#8EC09A'), hd=(.86, .92, 1.06), hr=.88)
JANSP = dict(h=2.75, g=.80, mu=1.0, top='#6E7480', bulk=1.0, legs='#6E7480', shoe='#2A2A32', hem=.80)
JANC = dict(sp=JANSP, pal=pal('#D8D2C6', '#D8D2C6', h_none, .9), hr=.70, hd=(.80, .90, 1.24))
WALT = dict(sp=dict(h=1.74, g=.92, top='#6E7480', bulk=1.02, legs='#6E7480', shoe='#2A2A32', hem=.82), pal=pal('#E6C6AC', '#D8D6D8', h_tufts, .78, '#4A6A8A', '#8AAAC6'), hd=(.86, .92, 1.10), hr=.88, post=lambda c: (stache(c, '#D8D6D8'), wrinkles(c)))
MIA8 = dict(sp=dict(h=1.24, g=.92, top='#E2B34A', skirt=1, flare=1, legs='#E2B34A', shoe='#F2EEE6'), pal=pal('#C08A66', '#3A2228', h_pony, 1.04, '#33424E', '#6E8A9A'), hd=(.94, .94, 1.0), hr=1.04)
MIA = dict(sp=dict(h=1.66, g=.88, top='#E2B34A', legs='#3E5A7E', shoe='#F2EEE6', fem=1, hem=.84), pal=pal('#C08A66', '#3A2228', h_pony, .94, '#33424E', '#6E8A9A'), hd=(.86, .92, 1.06), hr=.90, post=lashes)
LADY = dict(sp=dict(h=1.56, g=1.0, top='#8A5E9E', skirt=1, legs='#8A5E9E', shoe='#4A3A4E', fem=1, collar='#F2EEE6'), pal=pal('#EBC4A4', '#D8D6DC', h_puffs((0, .10, .34, .14)), .84, '#4A4A6A', '#8A8AAA'), hd=(.90, .92, 1.02), hr=.92, post=lambda c: (glasses(c), wrinkles(c)))
def jan(x=0, y=0, yaw=0, pose='stand', face=0, t=None, key_=1, cap=1, **k):
    """the Janitor: nine feet, grey overalls, a smooth head with no face. face 0..1 lets Walter's face come back"""
    p = dict(PO[pose]) if isinstance(pose, str) and PO.get(pose) else mix(PO[pose[0]], PO[pose[1]], pose[2]) if isinstance(pose, tuple) else pose; c0 = JANC; bust = k.pop('bust', False); s = JANSP['h'] / 1.75; look = k.pop('look', (0, 0)); mood = k.pop('mood', 'flat'); z = k.pop('z', 0); sp = dict(c0['sp'], ball=1, skin=c0['pal']['skin'], bust=bust, hv=max(.0042, C.vox * .62)); tt = C.t
    p = walk(tt * .7, 1.2, .30) if pose == 'walk' else dict(p); p.setdefault('fist', .3); p.update(k); hh = 1.0
    def ex(c): up = c['up']; g = c['g']; b = B(); [b.add([tuple(up(i * x_ * g, -y_ * g - .014, z_)) for x_, y_, z_ in ((.10, .098, 1.40), (.055, .108, 1.40), (.05, .128, 1.20), (.095, .118, 1.20))], [(0, 1, 2, 3)], H_('#565C68')) for i in (-1, 1)]; b.add([tuple(up(x_ * g, -.130 * g - .016, z_)) for x_, z_ in ((-.10, 1.22), (.10, 1.22), (.11, 1.0), (-.11, 1.0))], [(0, 1, 2, 3)], H_('#5E6470')); [ball(b, up(i * .075 * g, -.134 * g - .018, 1.20), .012, H_('#D8B45E'), 8) for i in (-1, 1)]; o = b.obj('ovr', C.PM, False); o.data.transform(c['W'])
    sp['extra'] = ex
    def hf(h):
        MM = h['W'] @ h['HM'] @ A_(0, 0, .10) @ SC(.72 * 1.0) @ Matrix.Diagonal((.80, .88, 1.22, 1)); 
        if face <= .05 and JANSP['h'] > 2.5 and 'nohead_' in globals(): h['pose']['_MM'] = MM; return nohead_(MM, cap)
        b = B(); ball(b, (0, 0, 0), RB, np.ones(3), 40); o = P.fuse(b, 'jh', C.PM, '#D8D2C6' if face < .5 else '#E6C6AC', .012, 6); o.data.transform(MM); [line(MM, [(x_, -.292 + abs(x_) * .5, z_), (x_ * 1.15, -.292 + abs(x_) * .6, z_ - .10)], .004, '#A8A296') for x_, z_ in ((-.10, .10), (.10, .10))] if face < .3 else 0
        if face > .3: u = face; [(ov(MM @ A_(i * .09, 0, .05), .030 * u, .038 * u, '#2A2230', -.285), ov(MM @ A_(i * .09 - .01, 0, .065), .010 * u, .012 * u, '#FFFFFF', -.290)) for i in (-1, 1)]; line(MM, [(-.05 * u, -.300, -.13), (0, -.302, -.125), (.05 * u, -.300, -.13)], .008); [line(MM, [(i * .05, -.285, .13), (i * .12, -.272, .115)], .008) for i in (-1, 1)]
        if cap: b = B(); K.lathe(b, [(0, .33), (.22, .32), (.315, .22), (.318, .10)], H_('#565C68'), 28); [b.add([(.30 * math.cos(a), .29 * math.sin(a), .11) for a in Q] + [(.33 * math.cos(a), .50 * math.sin(a), .07) for a in Q], [(i, i + 1, 13 + i, 12 + i) for i in range(11)], H_('#454A56')) for Q in (np.linspace(math.pi * 1.12, math.pi * 1.88, 12),)]; o = b.obj('jcap', C.PM); o.data.transform(MM)
        h['pose']['_MM'] = MM
    p['head'] = hf; ctx = P.human(sp, p, (x, y, z), yaw, C.vox * 1.25, 1.2, (C.PM, C.FL), name='jan'); ctx['MM'] = p.get('_MM'); ctx['hand'] = {i: ctx['W'] @ ctx['ha'][i] for i in (-1, 1)}; ctx['yaw'] = yaw
    if key_ and not bust: ringkeys(ctx['W'] @ Matrix.Translation(ctx['pel'] - Vector((0, 0, .95))) @ A_(.15, -.10, .93), 1.0, tt)
    return ctx
def bis(M, mood='flat', s=1.0, t=0, hat=0, col='#C98A4A', wag=1, carry=0, old=0):   # Biscuit: small scruffy dog
    dog(M, 'mutt', mood, s, t); N = M @ SC(s); b = B(); r = np.random.default_rng(6)
    for i in range(16): a = i * .42 - .3; tube(b, [(.10 * math.cos(a), -.05 + .02 * math.sin(i), .46 + .025 * math.sin(a)), (.13 * math.cos(a) + .01, -.07, .50 + .03 * math.sin(a * 2)), (.15 * math.cos(a) + .02, -.09, .50 + .04 * math.sin(i))], [.030, .020, .004], H_('#B87A3E' if not old else '#C9B09A'), 6)
    [tube(b, [(i * .035, -.118, .455), (i * .075, -.120, .452)], [.012, .006], H_('#E8E4E0'), 6) for i in (-1, 1) if old]; w_ = .06 * math.sin(t * 16) * wag; tube(b, [(0, .25, .27), (.04 + w_, .31, .38), (.02 + 2 * w_, .30, .50)], [.034, .032, .010], H_('#B87A3E'), 8); tube(b, [(.105 * math.cos(q), -.03 + .10 * math.sin(q), .265) for q in np.linspace(0, 6.28, 19)[:-1]], .015, H_('#D8484E'), 7, True); put_(b, 'scr', N); ov(N @ A_(0, 0, .232), .026, .026, '#E2BE6A', -.150)
    if hat: b = B(); sock(b, (0, -.03, .47), -.15, '#3E6EC0', 1.0); put_(b, 'hat', N)
    if carry: b = B(); sock(b, (.0, -.21, .27), 1.9, '#3E6EC0' if carry == 1 else SKC[carry], .85); put_(b, 'csk', N)
def pairsock(M, s=1.0, c='#3E6EC0'): b = B(); sock(b, (0, 0, 0), 0, c, s); put_(b, 'psk', M)
def tree_(): pass
@S_
def cole_(sh, ring_=0):   # Cole's shop: warm auction room, vault door behind the stage
    floor('#8E4A4E', wood(sh, .22, '#6E3438')); b, t = B(), B(); box(b, (-10, 5.2, 0), (10, 5.4, 5), H_('#5E3E5E'), 0); b.obj('w', toon('plaster', shadow=sh, tex=tex_brick(1.1, 4, .012, '#4A2E4A', .04, 'wall', 0, .12, 0), rim_amt=0), False); box(t, (-10, 5.1, 0), (10, 5.2, .9), H_('#7E4A32'), 0); [K.lathe(t, [(.34, 0), (.34, .3), (.24, .4), (.22, 4.6), (.4, 5)], H_('#D8B45E'), 24, (x, 4.7, 0)) for x in (-4.2, 4.2)]; t.obj('t', C.SET, False); vault(A_(0, 5.05, 1.75)); [bx(A_(x, 4.9, 3.75), (-1.0, 0, -.28), (1.0, .08, .28), '#3A2440', .02) for x in (-6.6, 6.6)]; tx("COLE'S", .62, '#F2D27A', A_(0, 4.9, 4.15), 'timesbd')
def vault(M, r=1.25):
    b = B(); K.lathe(b, [(0, .16), (r * .92, .16), (r, .10), (r, 0)], H_('#A9B2C6'), 40); K.lathe(b, [(r * 1.02, .05), (r * 1.18, .05), (r * 1.18, -.05)], H_('#6E7890'), 40); [ball(b, (r * 1.10 * math.cos(a), r * 1.10 * math.sin(a), .07), .045, H_('#D8DEE8'), 10) for a in np.linspace(0, 6.28, 17)[:-1]]; put_(b, 'vd', M @ RX(90)); b = B(); tube(b, [(.36 * math.cos(q), -.32, .36 * math.sin(q)) for q in np.linspace(0, 6.28, 25)[:-1]], .035, H_('#D8B45E'), 8, True); [tube(b, [(0, -.32, 0), (.46 * math.cos(a), -.32, .46 * math.sin(a))], .028, H_('#D8B45E'), 8) for a in np.linspace(0, 6.28, 6)[:-1]]; ball(b, (0, -.30, 0), .09, H_('#D8B45E'), 14); put_(b, 'whl', M)
@S_
def vaultin(sh, y=3.0):   # wall one hundred, from inside
    floor('#6E7484', toon('carpet', shadow=sh, tex=tex_wash(.2, 2.0), rim_amt=0), -7, y); b = B(); box(b, (-9, y, 0), (9, y + .2, 4.4), H_('#7E8CA0'), 0); b.obj('w', toon('cnc1', shadow=sh, tex=tex_brick(1.6, 1.1, .014, '#56647C', .05, 'wall', 0, .22), rim_amt=0), False); vault(A_(0, y - .08, 1.65), 1.35); tx('100', .55, '#E8EEF6', A_(-2.5, y - .02, 2.6), 'ariblk')
@S_
def carpark(sh, wet=0): floor('#7A7E8E', toon('asph', shadow=sh, tex=tex_wash(.2, 2.0), rim_amt=0)); house(-12, -4, 7.0, 6.2, '#8A7A9A', sh, None, seed=11); house(-4, 4.6, 6.8, 7.4, '#A8829A', sh, None, seed=12); house(4.6, 12, 7.0, 6.0, '#7E96A6', sh, None, seed=13); b = B(); [box(b, (x - .04, 0, .003), (x + .04, 3.4, .012), H_('#E6E2D2'), 0) for x in np.arange(-9, 9.1, 2.6)]; b.obj('ln', C.SET, False)
def car(M, door=0, col='#5E9A8E'): b = B(); box(b, (-1.7, 0, .30), (1.7, 1.5, .86), H_(col), .12); box(b, (-1.0, .1, .84), (.95, 1.4, 1.40), H_(col), .16); put_(b, 'car', M); [quad(M @ A_(x, 0, 1.12), w_, .36, '#BFD6E0', .085) for x, w_ in ((-.52, .72), (.42, .78))]; b = B(); [tube(b, [(x, -.03, .30), (x, .16, .30)], .29, H_('#2A2A34'), 20) for x in (-1.1, 1.05)]; [tube(b, [(x, -.05, .30), (x, .02, .30)], .14, H_('#C9C6CC'), 14) for x in (-1.1, 1.05)]; put_(b, 'whe', M); door and bx(M @ A_(-.92, 0, 0) @ RZ(-65 * door), (0, -.05, .36), (.92, .02, .88), col, .03)
def raind(t, n=60, w=3.2, h=3.0, y=-.8): r = np.random.default_rng(12); [line(A_(0, y, 0), [(x, ((z - t * 6.5) % h)), (x - .02, ((z - t * 6.5) % h) + .16)], .004, '#DCE8F4') for x, z in zip(r.uniform(-w, w, n), r.uniform(0, h, n))]
def guard(i, x, y=0, yaw=0, pose='stand', mood='angry', **k): c = dict(CAST['GUARD']); c['badge'] = 0; c['sp'] = dict(c['sp'], top='#2A2E3E', legs='#22242E'); c['geo'] = None; c['pal'] = pal(EXC[(i * 3) % 8][0], EXC[(i * 3) % 8][1], h_short, .74); c['post'] = shades; return W(c, x, y, yaw, pose, mood, **k)
def shades(c): [c['poly']('ink', c['el'](i * .10, .060, .078, .050), .024) for i in (-1, 1)]; c['st']('ink', [(-.03, .068), (.03, .068)], .008, .026)
def crowd(n=9, y=0, w=4.2, yaw=180, mood='flat', pose='stand', z=0, seed=0): [mini(i + seed, (i - (n - 1) / 2) * w / n + .08 * math.sin(i * 7), y + .22 * (i % 2), yaw, pose, mood, z=z) for i in range(n)]
KEEP_ = 1

def run_(t, y0=2.2, v=1.6, yr=10, x=0, mood='stern', **k): return YOU(yr, x, y0 - v * t, 0, 'run', mood, **k)
def smash(t, t0=.45, yr=10, kind=0, y=-.6, num=None, v=3.0, mood='stern', body=1, cx=0, pose='run'):
    """wall between us and him: cracks, then he comes through it towards the camera"""
    c, s_ = WC[kind]; m = wallpaper(C.shd, s_) if kind == 0 else toon('hbr%d' % kind, shadow=C.shd, tex=tex_brick(.42, .16, .012, s_, .10) if kind == 1 else tex_wash(.16, .7), rim_amt=0)
    if t < t0: b = B(); quadw(b, [(-6, y, 0), (6, y, 0), (6, y, 3.4), (-6, y, 3.4)], c); put_(b, 'fw', Matrix(), m, False, False); u = ss(t, t0 - .25, t0); u > 0 and cracks(A_(cx, y - .02, 1.3), u, col='#5A4A30' if kind < 2 else '#3E3E48')
    else: holewall(y, holeshape(1.15, seed=int(t0 * 97)), c, x=6, h=3.4, mat=m, cx=cx); body and YOU(yr, cx, max(-2.6, y + .75 - v * (t - t0)), 0, dict(PO['stand'], hR=(.10, -.62, 1.36), hL=(-.30, .04, 1.08), fR=(.12, -.22, .06), fL=(-.12, .24, .05), fist=1.0, lean=.14) if t - t0 < .7 and pose == 'run' else pose, mood); bits(t, 34, (cx, y - .2, 1.3), 4.0, (c, '#E9DDB0', '#8A6A4A') if kind == 0 else (c, s_), int(t0 * 50), .10, t0); dust(t, (cx, y - .35, .15), 9, t0, 1.3, '#EFE6C2' if kind == 0 else '#D8D4D0')
    if num: k = (C.D + y) / C.D; tx(str(num), .21 * C.H, '#FFFFFF' if kind else '#8A5E2A', A_(C.CX - .56 * C.H * k, y - .03, C.CZ + .26 * C.H * k), 'ariblk')
def side(t, t0=.4, yr=10, kind=0, hit='punch', x=.62, mood='dead', num=None, walk_=0, dx=0):
    """profile: he hits a wall that stands edge-on at x"""
    c, s_ = WC[kind]; u = ss(t, t0 - .16, t0); r_ = ss(t, t0 + .15, t0 + .5); o = t >= t0; bx(A_(x, 0, 0), (0, -1.3, 0), (.18, 1.6, .42 if o else 3.3), c, 0); o and bx(A_(x, 0, 0), (0, -1.3, 2.25), (.18, 1.6, 3.3), c, 0); o and [bx(A_(x, 0, 0), (0, a, .42), (.18, b_, 2.25), c, 0) for a, b_ in ((1.0, 1.6),)]
    h = dict(PO['stand'], hR=(.14 - .05 * u, -.10 - .50 * u * (1 - .4 * r_), 1.30), hL=(-.18, -.14, 1.22), fist=.9, lean=.06 + .12 * u) if hit == 'punch' else dict(PO['stand'], hR=(.12, -.34 - .22 * u, 1.36), fist=.75); ctx = YOU(yr, x - .72 + dx, 0, 90, h, mood); o and (bits(t, 30, (x + .2, -.6, 1.35), 3.6, (c, '#E9DDB0', '#8A6A4A') if kind == 0 else (c, s_), int(t0 * 31), .09, t0), burst(A_(x - .02, -1.35, 1.35), t, t0, .40), dust(t, (x + .4, -.7, .2), 7, t0, .7)); return ctx
def through(t, t0=.7, yr=10, y=3.0, kind=0, s_=1.0, v=None):   # seen from behind: he runs into the far wall and leaves his outline
    c = WC[kind][0]; q = min(1, t / t0); yy = -1.6 + (y + 1.4) * q
    if t < t0 + .12: YOU(yr, 0, yy, 180, 'run', 'stern')
    if t >= t0: M = A_(0, y - .03, 0); h = holeshape(1.1, seed=5); b = B(); b.add([(x, 0, z) for x, z in h], [list(range(len(h)))], H_('#FFF2B8')); put_(b, 'thr', M, toon('vflat', flat=True, haze=False), False, False); line(M, [(x, -.01, z) for x, z in h + h[:1]], .03, '#8A6A4A'); bits(t, 26, (0, y - .3, 1.3), 3.0, (c, '#E9DDB0'), 4, .09, t0); dust(t, (0, y - .4, .15), 8, t0, 1.0)
def lights_out(t, n=6, dt=.35): pass
def held(t, x=0, z=.9, yr=4, **k): return YOU(yr, x, -.32, 0, dict(PO['up2'], fL=(-.12, .12 + .10 * math.sin(t * 9), .02), fR=(.12, .12 - .10 * math.sin(t * 9), .02)), 'scream', z=z, **k)
def gfx(txt, x=0, z=2.2, sz=.5, y=-.5, t=9, t0=0, col='#FFFFFF'): t >= t0 and signb(A_(x, y, z) @ SC(max(.05, pop(t, t0))), txt, sz * (.62 * len(txt) + .5), sz * 1.45, sz)

# ------------------------------------------------ shot shorthands
CU, ECU, MS, FS, WS = cam(0, 1.42, .95, 4), cam(0, 1.46, .60, 3.5), cam(0, 1.12, 1.45, 5), cam(0, .98, 2.2, 6), cam(0, 1.5, 3.6, 8)
JCU, JMS = cam(0, 2.40, 1.25, 5), cam(0, 1.75, 2.5, 6)
def me(yr, mood='dead', pose='stand', x=0, y=0, yaw=0, **k): return lambda t: YOU(yr, x, y, yaw, pose, mood, **k)
def meb(yr, mood='dead', pose='stand', yaw=0, **k): return me(yr, mood, pose, yaw=yaw, bust=True, **k)
def co(mood='smile', pose='stand', x=0, y=0, yaw=0, rich=0, **k): return lambda t: W(COLER if rich else COLE_, x, y, yaw, pose, mood, **k)
def cob(mood='smile', pose='stand', yaw=0, rich=0, **k): return co(mood, pose, yaw=yaw, rich=rich, bust=True, **k)
def al(*fs): return lambda t: [f(t) for f in fs]
def hands(t, a=.03, f=9): return a * math.sin(t * f)
YK = you(0); YK['sp'] = dict(YK['sp'], h=1.10); YK['nm'] = 'yk'
CK = dict(COLE_, sp=dict(COLE_['sp'], h=1.18), hr=1.06)
def track(t, kind=0, yr=10, v=4.2, gap=1.7, x0=1.0, mood='dead', n=9, num=None, step=1, jn=0, **k):
    """tracking shot: he runs on the spot to the right, walls come at him edge-on and break one after the other"""
    c, s_ = WC[kind]; hk = [i for i in range(n) if -.10 < t - (x0 + i * gap) / v < .13]; hk and k.update({'hR' if hk[0] % 2 == 0 else 'hL': (.10 if hk[0] % 2 == 0 else -.10, -.64, 1.34), 'fist': 1.0}); YOU(yr, -.35, 0, 90, 'run', mood, **k)
    for i in range(-2, n):
        xw = x0 + i * gap - v * t; tb = (x0 + i * gap) / v
        if not -4.6 < xw < 4.6: continue
        o = xw < 0; M = A_(xw, 0, 0); bx(M, (0, -.9, 0), (.16, 1.8, .30 if o else 3.3), c, 0); o and bx(M, (0, -.9, 2.30), (.16, 1.8, 3.3), c, 0); o and bx(M, (0, .9, .3), (.16, 1.8, 2.3), c, 0)
        if o and i >= 0: bits(t, 18, (.15 - .5 * v * (t - tb), -.7, 1.3), 3.2, (c, '#E9DDB0', '#8A6A4A') if kind == 0 else (c, s_), 7 * i + 3, .085, tb); burst(A_(.05 - v * (t - tb), -1.0, 1.3), t, tb, .36, life=.09)
        if num is not None and i >= 0 and not o: tx(str(num + i * step), .30, '#FFFFFF', A_(xw + .08, -.95, 2.75), 'ariblk')
    for i in range(3): line(A_(0, -.6, 0), [(-.9 - .35 * i - (t * 9 % .5), .5 + .5 * i), (-1.7 - .35 * i - (t * 9 % .5), .5 + .5 * i)], .012, '#FFF8DC')
def heal(t, a=.2, b=.8, x=0, y=4.5, s=1.05, seed=0): patch(A_(x, y - .0, 0), 1 - ss(t, a, b), s, seed=seed)
def clock(M, h=6, m=0, s=1.0, red=0):
    M = M @ SC(s); ov(M, .34, .34, '#4A4E5C', .01); ov(M, .30, .30, '#F6F1E2' if not red else '#F2B0A8', 0); [line(M @ A_(0, -.006, 0), [(.25 * math.sin(a), .25 * math.cos(a)), (.28 * math.sin(a), .28 * math.cos(a))], .008) for a in np.linspace(0, 6.2832, 13)[:-1]]; H = (h % 12 + m / 60) / 12 * 6.2832; N = m / 60 * 6.2832; line(M @ A_(0, -.010, 0), [(0, 0), (.15 * math.sin(H), .15 * math.cos(H))], .016); line(M @ A_(0, -.012, 0), [(0, 0), (.23 * math.sin(N), .23 * math.cos(N))], .010, '#C8242E')
def phones(cx=0, cy=.6, w=1.8, h=1.2, n=260, seed=3):
    r = np.random.default_rng(seed); b, g = B(), B(); q0 = B(); ball(q0, (cx, cy + .4, 0), 1, H_('#2A2C3A'), 20, (w * .9, .8, h * .9)); put_(q0, 'phc', Matrix(), C.PM, False)
    for i in range(n):
        a = r.uniform(.03, 3.11); q = r.uniform(0, 1) ** .5; x, z = cx + w * q * math.cos(a), max(.08, h * q * math.sin(a)); y = cy - .5 * math.sqrt(max(0, 1 - q * q)); an = r.uniform(-1.2, 1.2); R_ = lambda u, v_: (x + u * math.cos(an) - v_ * math.sin(an), z + u * math.sin(an) + v_ * math.cos(an)); k = .13
        for bb, e, c, yy in ((b, 1, '#1B1D28', 0), (g, .82, '#7EC8E6' if i % 3 else '#F07A6E', -.012)): b_ = [R_(sx * .5 * k * e, sz * k * e) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; bb.add([(p[0], y + yy, p[1]) for p in b_], [(0, 1, 2, 3)], H_(c))
    put_(b, 'phb', Matrix(), C.PM, False); put_(g, 'phg', Matrix(), toon('vflat', flat=True, haze=False), False, False)
def bigphone(M, s=1.0, pct='1%', ring_=0): M = M @ SC(s); bx(M, (-.20, 0, -.38), (.20, .03, .38), '#1B1D28', .03); quad(M, .36, .70, '#23304A', -.004); bx(M @ A_(0, -.008, .12), (-.11, 0, -.055), (.11, .002, .055), '#F2EEE6', .002); bx(M @ A_(0, -.012, .12), (-.10, 0, -.045), (-.085, .002, .045), '#E23B3B', 0); tx(pct, .11, '#F07A6E', M @ A_(0, -.008, -.03), 'ariblk'); ring_ and tx('calling...', .055, '#DCE8F4', M @ A_(0, -.008, -.17), 'arialbd')
def marbles(t, n=120, seed=4, x0=.9, z0=1.5, w=1.8, t0=0):
    u = t - t0
    if u < 0: return
    r = np.random.default_rng(seed); b = B()
    for i in range(n): d = i / n * .7; q = max(0, u - d); vx, vy = r.uniform(-1, .25), r.uniform(-1.4, .3); fall = min(q, .55); z = max(.05, z0 - 5 * fall * fall) + (.22 * abs(math.sin(q * 9 + i)) * math.exp(-q * 2.2) if q > .55 else 0); x = x0 + vx * w * min(q, 1.3) ; q > 0 and ball(b, (x, -.1 + vy * min(q, 1.2) * .6, z), r.uniform(.035, .055), H_(SKC[i % 10]), 9)
    b.v and put_(b, 'mrb', Matrix(), C.PM)
def floormarbles(n=90, seed=5, w=1.9, y0=-1.0, y1=1.2): r = np.random.default_rng(seed); b = B(); [ball(b, (r.uniform(-w, w), r.uniform(y0, y1), .045), .045, H_(SKC[i % 10]), 9) for i in range(n)]; put_(b, 'fmb', Matrix(), C.PM)
def lamp_(M, tilt=0, s=1.0): M = M @ SC(s) @ RY(tilt); cyl(M, .13, .03, '#8A5E3E'); cyl(M, .02, .95, '#C9A54E'); b = B(); K.lathe(b, [(.10, 1.18), (.24, .84)], H_('#F2D27A'), 22); put_(b, 'lsh', M)
def frame_(M, tilt=0, s=1.0): M = M @ SC(s) @ RY(tilt); bx(M, (-.36, 0, -.27), (.36, .04, .27), '#8A5E3E', .02); quad(M, .60, .42, '#9ECBE0', -.004); quad(M @ A_(0, 0, -.12), .60, .18, '#7E9A52', -.006); ov(M @ A_(.15, 0, .08), .05, .05, '#F6E48A', -.008)
def sandwich(M, s=1.0): M = M @ SC(s); [bx(M, (-.16, -.10, z), (.16, .10, z + h_), c, .012) for z, h_, c in ((0, .05, '#E2B27A'), (.05, .02, '#7E9A52'), (.07, .025, '#E58CAA'), (.095, .05, '#E2B27A'))]; [ov(M @ A_(x, 0, z), .018, .013, '#5E9A6E', -.106) for x, z in ((-.09, .12), (.05, .03), (.10, .125))]
def shrimp(M, t, s=1.0):
    M = M @ SC(s); b = B(); cols = ['#4F9A74', '#3E95A0', '#D8484E', '#E0903A']
    for i in range(8): ball(b, (.20 - .075 * i, 0, .16 + .03 * math.sin(i * .5)), .085 - .003 * i, H_(cols[(i // 2) % 4]), 16, (.75, .8, 1))
    [tube(b, [(.10 - .07 * i, -.06, .10), (.12 - .07 * i, -.09, .01)], .012, H_('#E0903A'), 7) for i in range(6)]; [tube(b, [(.24, -.03 * i, .22), (.28, -.03 * i, .30)], .012, H_('#E0903A'), 7) for i in (-1, 1)]; [ball(b, (.285, -.035 * i, .315), .035, H_('#F2EEE6'), 12) for i in (-1, 1)]; ball(b, (.31, -.06, .315), .014, H_('#1B1D28'), 8); b_ = [ball(b, (-.42, 0, .15 + .05 * i), .05, H_('#D8484E'), 10, (1.3, .7, .5)) for i in (-1, 0, 1)]
    u = 1 if (t % .5) < .12 else 0; tube(b, [(.24, -.07, .14), (.32 + .10 * u, -.09, .20 - .05 * u), (.34 + .22 * u, -.09, .12)], .022, H_('#E0903A'), 8); ball(b, (.35 + .24 * u, -.09, .12), .045, H_('#D8484E'), 12); put_(b, 'shr', M); u and [ov(M @ A_(.68 + .07 * math.cos(j * 2.1), -.1, .13 + .08 * math.sin(j * 1.7)), .02 + .008 * (j % 3), .02 + .008 * (j % 3), '#EAF8FF', 0) for j in range(9)]
def piano(M): bx(M, (-.85, -.05, 0), (.85, .55, 1.15), '#2A2430', .04); bx(M, (-.85, -.40, .62), (.85, 0, .72), '#2A2430', .02); quad(M @ A_(0, 0, .74), 1.5, .07, '#F6F1E2', -.41); [bx(M, (-.72 + .16 * i, -.425, .73), (-.66 + .16 * i, -.40, .78), '#1B1520', 0) for i in range(10)]; [bx(M, (x - .05, -.38, 0), (x + .05, -.30, .62), '#2A2430', .01) for x in (-.76, .76)]
def pit(x=0, y=0, r=.75, u=1.0): u > .02 and (ov_f(x, y, r * 1.08 * u, '#8A6A4A', .006), ov_f(x, y, r * u, '#FFF0A8', .010))
def ov_f(x, y, r, c, z): b = B(); b.add([(x + r * math.cos(q), y + r * .75 * math.sin(q), z) for q in np.linspace(0, 6.2832, 41)[:-1]], [list(range(40))], H_(c)); put_(b, 'pit', Matrix(), toon('vflat', flat=True, haze=False), False, False)
def lfdoor(M, u=0): olddoor(M, u, glow=1, w=1.1, h=2.35); bx(M, (-.75, 0, 2.55), (.75, .06, 2.85), '#F2EEE6', .02); tx('LOST AND FOUND', .13, '#3A4468', M @ A_(0, -.01, 2.66), 'ariblk')
def paperbagc(M): pass
def rainw(t): raind(t)
def hatpeople(n, y, t, mood='flat', w=5.2, yaw=0, seed=20, **k): crowd(n, y, w, yaw, mood, seed=seed, **k)
def bhand(M, col='#F4D9C2', lumps=1):   # swollen fist close-up
    b = B(); ball(b, (0, 0, 0), .20, H_(col), 24, (1, .8, .9)); r = np.random.default_rng(2); [ball(b, (-.15 + .10 * i, -.10, .10 + .02 * math.sin(i * 2)), .075 + .02 * lumps * (i % 2), H_(col), 16) for i in range(4)]; lumps and [ball(b, (r.uniform(-.15, .15), -.13, r.uniform(-.10, .08)), .045, H_('#E89A94'), 12) for _ in range(6)]; ball(b, (.19, -.06, -.03), .07, H_(col), 14, (1, .8, 1.2)); tube(b, [(0, .05, -.12), (0, .12, -.55)], [.13, .16], H_('#2F62C8'), 18); put_(b, 'bh', M)
def bighand(M, s=1.0, col='#D8D2C6'):   # the Janitor's hand, fingers down/forward
    M = M @ SC(s); b = B(); ball(b, (0, 0, 0), .30, H_(col), 24, (1, .5, .9)); [tube(b, [(-.22 + .145 * i, -.02, -.14), (-.25 + .165 * i, -.12, -.40), (-.22 + .145 * i, -.20, -.58)], [.075, .070, .055], H_(col), 14) for i in range(4)]; tube(b, [(.26, -.02, .02), (.42, -.10, -.14), (.40, -.18, -.30)], [.08, .072, .058], H_(col), 14); tube(b, [(0, .06, .18), (0, .25, 1.4)], [.20, .26], H_('#6E7480'), 20); put_(b, 'jhd', M)
def fight(t, yr=10): pass
def vaultfly(t, t0=0, x0=0, z0=1.9, v=2.6): q = max(0, t - t0); vault(A_(x0, 3.6 - v * 1.9 * q, z0 + 1.0 * q) @ RY(120 * q), 1.25)
ST = json.load(open(ROOT + 'vo2/secs.json'))   # start time of every script part
def sect(a, b): start_at(ST[a] - .3); return ST[b] - .06
