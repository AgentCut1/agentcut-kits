# New pieces for story v2: Elsie, Walter as a man, the tiger, the shelf of people, bear, wrist tag, front step. Exec'd after bk.py.
def h_bun(q, W, rb): _cap_ = h_puffs((0, .16, .30, .13)); _cap_(q, W, rb)
ELSIE = dict(sp=dict(h=1.54, g=.92, top='#8E3B4A', skirt=1, legs='#8E3B4A', shoe='#4A3A34', fem=1, collar='#EFE6D4', zip=1), pal=pal('#EFCDB4', '#E4E2E6', h_puffs((0, .14, .34, .15)), .80, '#4A6A8A', '#8AAAC6'), hd=(.90, .92, 1.02), hr=.92, post=lambda c: (glasses(c, .074), wrinkles(c)))
ELSIE8 = dict(sp=dict(h=1.18, g=.90, top='#8E3B4A', skirt=1, flare=1, legs='#8E3B4A', shoe='#4A3A34', collar='#EFE6D4'), pal=pal('#F4D9C2', '#7A4A32', h_puffs((-.27, .06, .19, .125), (.27, .06, .19, .125)), 1.04, '#4A6A8A', '#8AAAC6'), hd=(.94, .94, 1.0), hr=1.06)
WALTER = dict(WALT, sp=dict(WALT['sp'], h=1.60, g=.86, bulk=1.30, hem=.70))   # small man, overalls far too big
BRIDE = dict(sp=dict(h=1.66, g=.86, top='#F6F2EC', skirt=1, flare=1, legs='#F6F2EC', shoe='#FFFFFF', fem=1), pal=pal('#C58E6C', '#3A2228', h_puffs((0, .10, .36, .13)), .92), hd=(.86, .92, 1.06), hr=.88, post=lashes, geo=lambda M: veil_(M))
DRIVER = dict(sp=dict(h=1.76, g=1.08, top='#34406E', legs='#272E50', shoe='#1E1F2C', bulk=1.06, extra=suit), pal=pal('#8A5A44', '#2A2024', h_short, .82), hd=(.88, .92, 1.06), hr=.86, geo=lambda M: cap_geo(M, '#34406E'))
BAGMAN = dict(sp=dict(h=1.74, g=.98, top='#3F8F6E', legs='#5A4A44', shoe='#3A3848', zip=1), pal=pal('#EBC4A4', '#8A4A2C', h_curls, .84), hd=(.86, .92, 1.06), hr=.86)
CIRCUS = dict(sp=dict(h=1.70, g=1.02, top='#B8323E', legs='#2A2A34', shoe='#1E1F2C', bulk=1.08, extra=lapel), pal=pal('#E9C2A2', '#E4E2E6', h_tufts, .78), hd=(.88, .94, 1.06), hr=.88, post=lambda c: (stache(c, '#E4E2E6', 1.35), wrinkles(c)))
def veil_(M):
    b = B(); n = 15; A = np.linspace(-.15 * math.pi, 1.15 * math.pi, n); V_ = [(r * math.cos(a), .06 + r * math.sin(a) * .9, z) for r, z in ((.30, .26), (.40, .0), (.50, -.62), (.56, -1.15)) for a in A]
    b.add(V_, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(3) for i in range(n - 1)], H_('#FBF8F4')); o = b.obj('veil', C.PM); o.data.transform(M)
def lace(M, u=1.0, s=1.0, undone=0, col='#F2EEE6'):   # THE knot, seen from the front: twice round, one loop left over
    M = M @ SC(s); L = lambda p, w=.020: (lambda b: (tube(b, [Vector(q) for q in p], w, H_(col), 9), put_(b, 'lace', M)))(B())
    if undone: L([(-.02, 0, 0), (-.12, -.01, -.02), (-.20, -.01, -.10), (-.17, -.01, -.17)]); L([(.02, 0, 0), (.10, -.01, .01), (.19, -.01, -.07), (.25, -.01, -.15)]); return
    a = np.linspace(-.2, math.pi * 2 + .2, 34); L([(-.03 + .145 * u * (1 - math.cos(q)) * -.72, -.01, .085 * math.sin(q) * u + .02) for q in a])       # the one loop
    [L([(-.055, 0, z), (0, -.045, z + .004), (.055, 0, z)], .024) for z in (-.022, .026)]                                                             # twice round
    L([(.03, -.01, 0), (.12, -.015, .015), (.20, -.01, -.06)]); L([(.02, -.01, -.01), (.07, -.015, -.07), (.10, -.01, -.15)])
def shoes(M, s=1.0, col='#E9E5E2', knot=1):   # two shoes next to each other, very straight, seen from the toes
    for i in (-1, 1):
        N = M @ A_(i * .115 * s, 0, 0) @ SC(s); b = B(); P.limb(b, [Vector((0, .17, .13)), Vector((0, .13, .07)), Vector((0, .0, .055)), Vector((0, -.13, .045))], [.068, .070, .068, .056], 16); o = P.fuse(b, 'sho', C.PM, col, .006, 4); o.data.transform(N); b = B(); box(b, (-.068, -.185, -.002), (.068, .215, .022), H_('#3A3A48'), .018); put_(b, 'sol', N); ov(N @ A_(0, 0, .16) @ RX(-60), .050, .058, '#3A3A48', -.02)
        knot and lace(N @ A_(.01, -.055, .128) @ RX(-28), 1, .38)
def bear(M, s=1.0, col='#B98A5A'):   # one-eyed teddy, about 25 cm at s=1
    M = M @ SC(s); q = B(); one = np.ones(3); ball(q, (0, 0, .085), .072, one, 22, (1, .82, 1.1)); ball(q, (0, -.005, .205), .066, one, 24, (1.08, .92, .95)); [ball(q, (i * .055, .005, .262), .025, one, 14, (1, .6, 1)) for i in (-1, 1)]; [P.limb(q, [Vector((i * .055, -.01, .125)), Vector((i * .112, -.022, .085))], [.026, .025], 12) for i in (-1, 1)]; [P.limb(q, [Vector((i * .040, -.01, .035)), Vector((i * .062, -.065, .012))], [.032, .030], 12) for i in (-1, 1)]
    o = P.fuse(q, 'bear', C.PM, col, .0045, 5); o.data.transform(M); q = B(); ball(q, (0, -.058, .190), .030, H_('#E6CBA0'), 16, (1.15, .7, .85)); put_(q, 'muz', M); ov(M @ A_(0, 0, .199), .011, .008, '#2A1E1A', -.082); line(M, [(0, -.082, .190), (0, -.081, .180)], .0022)
    ov(M @ A_(.026, 0, .220), .0095, .0095, '#1C171C', -.0635); ov(M @ A_(.023, 0, .2235), .003, .003, '#FFFFFF', -.0655); [line(M, [(-.026 - d * .010, -.0645, .2275), (-.026 + d * .010, -.0645, .2125)], .0026, '#5A3A28') for d in (-1, 1)]   # button eye, and a stitched cross where the other was
    line(M, [(.022, -.0625, .06), (.034, -.0600, .085), (.030, -.0605, .11)], .0024, '#7A5232')
def hw(v, n, size, M):   # handwriting that grows from its left end, so written letters stay put
    o = tx(v[:n], size, '#2A3E8A', M @ A_(-.153 * size * len(v), 0, 0), 'segoesc'); o.data.align_x = 'LEFT'
def wtag(M, s=1.0, by=None, rel=None, u=1.0, tied=0):   # the paper tag, readable
    M = M @ SC(s); bx(M, (-.30, 0, -.19), (.30, .008, .19), '#F0E2BE', .012); ov(M @ A_(-.262, 0, .150), .016, .016, '#8A6A4A', -.004); tied or line(M, [(-.262, -.008, .15), (-.33, -.008, .20), (-.40, -.008, .15), (-.43, -.008, .08)], .006, '#6A4A30'); tx('KEPT UNTIL CLAIMED', .040, '#A8323E', M @ A_(.02, -.003, .118), 'ariblk')
    for z, l, v in ((.020, 'Claimed by:', by), (-.105, 'Relation:', rel)):
        o = tx(l, .036, '#4A3420', M @ A_(-.165, -.003, z), 'timesbd'); line(M, [(-.045, -.005, z - .022), (.265, -.005, z - .022)], .0022, '#8A6A4A'); v and hw(v, max(1, int(math.ceil(len(v) * (1 if v is by and rel else u)))), .062, M @ A_(.11, -.004, z + .010))
def broom(M, s=1.0): M = M @ SC(s); cyl(M @ A_(0, 0, .30), .016, 1.15, '#C9A06A'); bx(M, (-.16, -.035, .24), (.16, .035, .31), '#A8323E', .02); b = B(); [tube(b, [(x * .8, y, .25), (x * 1.15, y * 1.2, .0)], .013, H_('#E2C27A' if i % 2 else '#D2AE62'), 6) for i, x in enumerate(np.linspace(-.18, .18, 13)) for y in (-.018, .018)]; put_(b, 'brs', M)
def clown(M):   # rubber clown mask on the back of a head (M = head matrix from who()['MM'])
    N = M @ RZ(180); b = B(); ball(b, (0, -.075, .02), .385, H_('#FBF3EA'), 30, (1.0, .90, 1.10)); put_(b, 'cln', N); b = B(); ball(b, (0, -.430, -.005), .070, H_('#D8323E'), 18); [ball(b, (i * (.36 + .03 * (j % 2)), -.04, .10 + .095 * j), .098, H_('#E0762E'), 14) for i in (-1, 1) for j in range(-1, 3)]; put_(b, 'cn2', N)
    for i in (-1, 1): ov(N @ A_(i * .115, 0, .095), .066, .084, '#4E8AD0', -.408); ov(N @ A_(i * .115, 0, .095), .046, .054, '#FFFFFF', -.412); ov(N @ A_(i * .115, 0, .090), .021, .024, '#1C171C', -.416); ov(N @ A_(i * .185, 0, -.095), .038, .028, '#F08A8A', -.375)
    b = B(); tube(b, [(x, -.392 + abs(x) * .30, -.195 + 2.0 * x * x) for x in np.linspace(-.155, .155, 13)], .026, H_('#D8323E'), 8); put_(b, 'cmo', N); line(N, [(x, -.418 + abs(x) * .30, -.195 + 2.0 * x * x) for x in np.linspace(-.135, .135, 13)], .007)
def tiger(M, t=0, mood='flat', s=1.0, sit=0, low=0, walk_=0, jaw=0):   # looks along -y; turn with RZ(90) for a side view
    M = M @ SC(s); q = B(); one = np.ones(3); dz = -.42 * low; V = Vector; g_ = lambda p, a=.16: a * math.sin(t * 5 + p) if walk_ else 0
    if sit: B0, B1, hd = V((0, .34, .34)), V((0, -.06, .74)), V((0, -.30, 1.10)); P.limb(q, [V((0, .42, .30)), V((0, .22, .50)), B1, V((0, -.16, .98))], [.27, .27, .24, .19], 20)
    else: hd = V((0, -.86, 1.02 + dz * 1.15)); P.limb(q, [V((0, .74, .80 + dz)), V((0, .40, .80 + dz)), V((0, -.05, .82 + dz)), V((0, -.42, .84 + dz)), V((0, -.70, .95 + dz))], [.235, .250, .250, .265, .205], 22)
    ball(q, hd, .270, one, 30, (1.06, .92, .98)); er = -.05 if low else 0; [ball(q, hd + V((i * (.185 - er), .03, .215 + er)), .080, one, 16, (1, .55, 1)) for i in (-1, 1)]
    for i in (-1, 1):
        if sit: P.limb(q, [V((i * .15, -.10, .66)), V((i * .15, -.16, .34)), V((i * .15, -.18, .07))], [.115, .090, .085], 14); ball(q, (i * .15, -.25, .06), .085, one, 14, (1, 1.2, .75)); ball(q, (i * .26, .30, .20), .20, one, 18, (.75, 1.15, 1)); ball(q, (i * .30, -.02, .06), .085, one, 14, (1, 1.4, .75))
        else:
            for y, p in ((-.42, 0 if i > 0 else 3.1), (.62, 3.1 if i > 0 else 0)): u = g_(p); P.limb(q, [V((i * .15, y, .70 + dz)), V((i * .16, y + .03 + .5 * u, .38 + dz * .5)), V((i * .16, y + u, .09))], [.140, .095, .085], 14); ball(q, (i * .16, y - .07 + u, .065 + .5 * max(0, g_(p + 1.6, .10))), .092, one, 14, (1, 1.25, .75))
    w = .12 * math.sin(t * 2.2); T0 = V((0, .60, .20)) if sit else V((0, .92, .84 + dz)); T = [T0, T0 + V((w, .25, -.18 if not sit else -.10)), T0 + V((2 * w, .48, -.26 if not sit else -.12)), T0 + V((2.5 * w, .66, -.08 if not low else -.28))]; P.limb(q, T, [.060, .052, .046, .042], 12); o = P.fuse(q, 'tgr', C.PM, '#E58A34', .013, 6); o.data.transform(M)
    b = B(); W_ = H_('#FBF1E2'); ball(b, hd + V((0, -.185, -.085)), .125, W_, 22, (1.25, .72, .82)); [ball(b, hd + V((i * .100, -.198, .085)), .062, W_, 14, (1, .55, .95)) for i in (-1, 1)]; [ball(b, hd + V((i * (.185 - er), -.012, .215 + er)), .045, H_('#F2C9A8'), 12, (1, .4, 1)) for i in (-1, 1)]; ball(b, B1 + V((0, -.17, .06)) if sit else V((0, -.62, .74 + dz)), .16, W_, 18, (.95, .75, 1.15)); put_(b, 'tw', M)
    b = B(); ball(b, T[3], .050, H_('#2A2024'), 12); S_ = H_('#2A2024')
    arc = lambda c, rx, rz, a0, a1, wd: tube(b, [c + V((rx * math.cos(a), .02 * math.sin(7 * a), rz * math.sin(a))) for a in np.linspace(a0, a1, 12)], [wd * (.25 + .75 * math.sin(math.pi * k / 11)) for k in range(12)], S_, 7)
    if sit: [arc(V((0, y, z)), r, r, a, b_, .020) for y, z, r in ((.40, .33, .275), (.25, .50, .272), (.06, .68, .262)) for a, b_ in ((-.3, 1.05), (2.09, 3.44))]
    else: [arc(V((0, y, .81 + dz)), .256, .256, a, b_, .021) for y in (.74, .56, .38, .20, .02, -.16, -.34) for a, b_ in ((-.55, 1.15), (1.99, 3.69))]
    for i in (-1, 1):
        [tube(b, [hd + V((i * .272, -.03 + .0 * k, .03 - .085 * k)), hd + V((i * .235, -.13, .035 - .085 * k)), hd + V((i * .165, -.195, .02 - .07 * k))], [.017, .015, .004], S_, 7) for k in (0, 1)]
        if not sit: [tube(b, [V((i * .255 + .0, y, z + dz * .5)), V((i * .20, y - .085, z - .01 + dz * .5)), V((i * .10, y - .10, z + dz * .5))], [.016, .015, .004], S_, 7) for y in (-.40, .62) for z in (.42, .54)]
    [tube(b, [hd + V((x, -.02, .262 - abs(x) * .35)), hd + V((x * .8, -.14, .222 - abs(x) * .3)), hd + V((x * .55, -.205, .155))], [.017, .015, .004], S_, 7) for x in (-.095, 0, .095)]; put_(b, 'ts', M); H = M @ Matrix.Translation(hd); wide = mood == 'scared'
    for i in (-1, 1):
        ov(H @ A_(i * .098, 0, .052), .048, .050 if wide else .036, '#F6D85A', -.244); ov(H @ A_(i * .098, 0, .050), .014 if wide else .020, .016 if wide else .026, '#1A1620', -.250); ov(H @ A_(i * .098 - .012, 0, .064), .007, .008, '#FFFFFF', -.255); line(H, [(i * .055, -.250, .078 if mood == 'angry' else .108), (i * .150, -.232, .112 if mood == 'angry' else .090)], .010)
        [line(H, [(i * .10, -.262, -.080 - .022 * k), (i * .30, -.215, -.065 - .040 * k)], .0035, '#FFFFFF') for k in (0, 1)]
    ov(H @ A_(0, 0, -.030), .040, .026, '#D8687A', -.288)
    if jaw > .05: ov(H @ A_(0, 0, -.135 - .03 * jaw), .088, .075 * jaw, '#7A2434', -.285); [line(H, [(i * .052, -.292, -.095), (i * .046, -.294, -.095 - .055 * jaw)], .016, '#FFFFFF') for i in (-1, 1)]
    else: line(H, [(-.070, -.272, -.105), (-.030, -.288, -.125), (0, -.290, -.075), (.030, -.288, -.125), (.070, -.272, -.105)], .008)
    return H
def bus_(M, on=1):   # red double-decker, wheels on z=0, 7.4 m long, side towards the camera
    b = B(); box(b, (-3.7, 0, .42), (3.7, 2.2, 4.1), H_('#C8242E'), .16); put_(b, 'bus', M); b = B(); [box(b, (x, -.03, z), (x + .92, .02, z + .86), H_('#FFF0B0' if on else '#8FA6BC'), .05) for z in (1.35, 2.85) for x in np.arange(-3.4, 3.0, 1.13)]; box(b, (-3.72, -.015, 2.36), (3.72, .02, 2.56), H_('#F2E6CC'), .01); put_(b, 'bw', M); tx('25 CROYDON', .24, '#FFFFFF', M @ A_(0, -.02, 2.46), 'ariblk') if 0 else tx('CROYDON', .17, '#3A2A2E', M @ A_(0, -.02, 2.46), 'ariblk'); b = B()
    [(tube(b, [(x, -.04, .46), (x, .20, .46)], .46, H_('#23232C'), 24), tube(b, [(x, -.07, .46), (x, .02, .46)], .20, H_('#C9C6CC'), 18)) for x in (-2.35, 2.35)]; put_(b, 'bwh', M); on and [ov(M @ A_(-3.5, 0, .95), .13, .13, '#FFF6C8', -.05)]
# ------------------------------------------------ sets
@S_
def shelfroom(sh, gap=1, dog_=0, dark=0):   # Lost and Found: people standing in rows, behind glass
    floor('#8E8672', toon('carpet', shadow=sh, tex=tex_wash(.2, 2.0), rim_amt=0), -7, 8); b = B(); box(b, (-10, 5.0, 0), (10, 5.2, 8), H_('#7E8A8E'), 0); b.obj('w', toon('plaster', shadow=sh, tex=tex_wash(.15, .7), rim_amt=0), False); b = B()
    for z in (.45, 2.75, 5.05): box(b, (-8, 3.0, z - .10), (8, 4.6, z), H_('#A5683A'), .02)
    [box(b, (x - .05, 3.0, 0), (x + .05, 4.6, 7.4), H_('#7E4A32'), .01) for x in (-6.6, -3.3, 3.3, 6.6)]; b.obj('sv', C.SET, False); i = 0; old = C.t
    for z in (.45, 2.75, 5.05):
        for x in np.arange(-6.1, 6.2, .82):
            i += 1
            if min(abs(x - q) for q in (-6.6, -3.3, 3.3, 6.6)) < .3 or (z < 1 and abs(x) < 1.7): continue
            mini(i, x, 3.5, 0, 'stand', 'flat', z=z)
    C.t = 0; [W(c, x, 3.45, 0, 'stand', 'flat', z=.45, blink=0) for c, x in ((DRIVER, -.95), (BRIDE, .95), (BAGMAN, 1.65), (extra(4, badge=False), -1.65))]; gap or W(extra(9, badge=False), 0, 3.45, 0, 'stand', 'flat', z=.45, blink=0); C.t = old
    dog_ and bis(A_(-.42, 3.15, .45), t=0, wag=0, old=dog_ - 1)
def glass(w=6.0, h=3.2, y=.9): [line(A_(0, y, 0), p, .014, '#FFFFFF') for p in ([(-1.0, .5), (-.2, 1.7)], [(-.75, .5), (.05, 1.7)], [(.9, 1.3), (1.3, 1.9)])]
@S_
def frontstep(sh, shop="COLE'S", lit=1):   # four in the morning, in front of Cole's: a door, a lamp and two stone steps
    floor('#5E6478', cobble(sh, '#454A60'), -7, 3.4); house(-14, -3.6, 3.6, 6.4, '#8A7A9A', sh, None, seed=11); house(3.6, 14, 3.6, 6.8, '#7E96A6', sh, None, seed=13); b = B(); box(b, (-3.6, 3.4, 0), (3.6, 3.7, 6.2), H_('#A8505A'), 0); b.obj('w', brickm(sh, '#7A3440'), False); t = B(); box(t, (-1.6, 2.55, 0), (1.6, 3.4, .20), H_('#C9C2B8'), .02); box(t, (-1.3, 2.95, .20), (1.3, 3.4, .40), H_('#D8D2C8'), .02); [K.lathe(t, [(.17, .40), (.17, .5), (.12, .56), (.11, 2.75), (.18, 2.85)], H_('#EFE6D4'), 20, (x, 3.15, 0)) for x in (-1.05, 1.05)]; box(t, (-1.45, 2.95, 2.85), (1.45, 3.4, 3.30), H_('#3A2440'), .02); t.obj('t', C.SET, False); tx(shop, .30 if len(shop) < 9 else .17, '#F2D27A', A_(0, 2.94, 3.07), 'timesbd'); quad(A_(0, 3.38, 1.6), 1.7, 2.4, '#D9A050' if lit else '#3A3450', 0); [bx(A_(s * .43, 3.34, 1.6), (-.41, 0, -1.18), (.41, .04, 1.18), '#7E3A42', .01) for s in (-1, 1)] if not lit else 0; lamppost(2.6, 2.4, 0) if 0 else None
LT.update(shelfroom='yeld', frontstep='rain')

# ------------------------------------------------ second batch
UMB = '#E2B32E'
for i_, L_ in {1: 0, 2: 0, 3: .05, 4: .08, 5: .14, 6: .22, 7: .32, 8: .42, 9: .48, 10: .55}.items(): Y_[i_].pop('post', None) if not L_ else Y_[i_].update(post=beard(L_))
_jan = jan
def jan(x=0, y=0, yaw=0, pose='stand', h=2.75, bear_=1, **k):   # the bear swings on his belt; h = height, for the moment he gets small again
    o = JANSP['h']; JANSP['h'] = h; b_ = k.get('bust')
    try: c = _jan(x, y, yaw, pose, **k)
    finally: JANSP['h'] = o
    bear_ and not b_ and bear(c['W'] @ Matrix.Translation(c['pel'] - Vector((0, 0, .95))) @ A_(-.19, -.13, .80) @ RY(6 * math.sin(C.t * 5)), .95); return c
_badgew = badgew
def badgew(M, s=1.0, back=0, n=99, name=0):   # the name is rubbed away
    if name: return _badgew(M, s, 0)
    M = M @ SC(s); bx(M, (-.17, 0, -.075), (.17, .02, .075), '#C99A45', .015); tx('NIGHT STAFF', .034, '#4A3420', M @ A_(0, -.004, .045), 'timesbd'); tx('1961', .036, '#4A3420', M @ A_(0, -.004, -.052), 'timesbd'); ov(M @ A_(0, 0, -.004), .105, .024, '#DDB568', -.003); [line(M, [(-.085 + .034 * i, -.006, -.014 + .004 * (i % 2)), (-.070 + .034 * i, -.006, .008)], .0014, '#B98F48') for i in range(6)]
def photo(M, s=1.0, back=0): M = M @ SC(s); bx(M, (-.10, 0, -.13), (.10, .006, .13), '#F4EEDF', .004); back or (quad(M @ A_(0, 0, .012), .165, .19, '#A89C88', -.003), quad(M @ A_(0, 0, -.045), .085, .075, '#5E5A58', -.005), ov(M @ A_(0, 0, .030), .030, .037, '#DCCFBC', -.007), quad(M @ A_(0, 0, .066), .066, .016, '#4A4644', -.009), [ov(M @ A_(i * .011, 0, .032), .003, .004, '#3A3432', -.010) for i in (-1, 1)], line(M, [(-.010, -.011, .017), (0, -.011, .013), (.010, -.011, .017)], .0018))
def blanket(M, w=.52, col='#8A5E9E', s=1.0): M = M @ SC(s); [bx(M @ A_(0, 0, .055 * i), (-w / 2, -.17, 0), (w / 2, .17, .05), col if i % 2 == 0 else '#F2EEE6', .02) for i in range(3)]
def bedtop(yr, mood='sleep', t=0, col='#8A5E9E', cov=1.02, x=0, dogb=0, **k):   # lying on the carpet, seen from above (set: plain, col=CAR)
    c = YOU(yr, x, 0, 0, dict(PO['stand'], hL=(-.18, -.14, 1.02), hR=(.18, -.14, 1.02)), mood, **k); b = B(); n = 15; X = np.linspace(-.52, .52, n); V_ = [(x + q * (1 + .06 * (j / 5)), -.40 - .04 * math.sin(q * 9), cov - .28 * j + .016 * math.sin(q * 11 + j)) for j in range(6) for q in X]; [b.add([V_[j * n + i] for i in (0,)] and [V_[j * n + i], V_[j * n + i + 1], V_[(j + 1) * n + i + 1], V_[(j + 1) * n + i]], [(0, 1, 2, 3)], H_(col if j % 2 else '#F2EEE6' if j == 0 else col)) for j in range(5) for i in range(n - 1)]; put_(b, 'blk', Matrix(), C.PM); return c
def bedcam(H=1.7, z=1.15): return cam(0, z, H, 5)
BEDS = dict(col=CAR, fl=None)
def cumb(M, c='#D8484E'): b = B(); tube(b, [(0, 0, 0), (0, 0, -.80)], .014, H_('#7A5A3A'), 7); tube(b, [(0, 0, 0), (.04, 0, .05), (.09, 0, .02), (.09, 0, -.03)], .015, H_('#7A5A3A'), 7); tube(b, [(0, 0, -.10), (0, 0, -.45), (0, 0, -.76)], [.025, .085, .015], H_(c), 12); put_(b, 'cub', M)
def eyes(x, z, s=1.0, bl=0, y=.75, col='#FFFFFF', nm=0): [(ov(A_(x + i * .10 * s, y, z), .075 * s, max(.006, .085 * s * (1 - bl)), '#2A2230'), ov(A_(x + i * .10 * s, y - .01, z), .062 * s, max(.004, .072 * s * (1 - bl)), col), bl < .7 and ov(A_(x + i * .10 * s + .01, y - .02, z), .030 * s, .036 * s, '#2A2230')) for i in (-1, 1)]
def fistout(M, s=1.0, col='#E9C8AE'):   # a fist coming through steel, straight at us
    M = M @ SC(s); b = B(); ball(b, (0, 0, 0), .20, H_(col), 24, (1.08, .9, .88)); [ball(b, (-.15 + .10 * i, -.13, .06), .066, H_(col), 14, (1, .9, 1.15)) for i in range(4)]; [ball(b, (-.15 + .10 * i, -.14, -.05), .056, H_(col), 14) for i in range(4)]; tube(b, [(-.17, -.10, -.13), (-.02, -.19, -.13), (.09, -.18, -.11)], [.062, .056, .046], H_(col), 12); tube(b, [(0, .08, 0), (0, .8, 0)], [.17, .20], H_('#4C6AA2'), 18); put_(b, 'fst', M); [line(M, [(-.17 + .10 * i, -.20, .075), (-.13 + .10 * i, -.20, .085)], .008, '#B8433E') for i in range(4)]
def vfist(x, z, u, y=4.55, s=1.5, seed=1):   # steel bends (u < .5), then grows a fist
    b = B(); k = ss(u, 0, .5); r = np.random.default_rng(seed); ball(b, (x, y + .28, z), .42 * k + .01, H_('#C3CBDB'), 26, (1.15, .55, 1.1)); g = ss(u, .22, .5); g > 0 and [ball(b, (x + dx, y + .10, z + dz), rr * g, H_('#D3DAE8'), 18, sq) for dx, dz, rr, sq in ((-.255, .10, .105, (.85, 1, 1.25)), (-.085, .13, .112, (.85, 1, 1.25)), (.085, .13, .112, (.85, 1, 1.25)), (.255, .10, .105, (.85, 1, 1.25)), (-.04, -.13, .15, (1.6, .8, .65)))]; u > .5 and [b.add([(x + .25 * math.cos(a - .22), y + .02, z + .25 * math.sin(a - .22)), (x + .25 * math.cos(a + .22), y + .02, z + .25 * math.sin(a + .22)), (x + .60 * math.cos(a), y - .16, z + .60 * math.sin(a))], [(0, 1, 2)], H_('#8E9AB4')) for a in np.linspace(0, 6.28, 9)[:-1] + r.uniform(-.1, .1, 8)]; put_(b, 'vfs%d' % seed, Matrix()); u <= .5 and cracks(A_(x, y + .06 - .02 * k, z), k, 9, .7, '#3E4A66', .014); u > .5 and fistout(A_(x, y - .42 * ss(u, .5, .75), z), s)
def bomb(M, s=1.0): M = M @ SC(s); b = B(); K.lathe(b, [(0, -1.0), (.20, -.92), (.36, -.55), (.38, .30), (.22, .85), (.12, .95)], H_('#5E6E4E'), 30); [box(b, (min(i * .1, i * .42), -.02, .62), (max(i * .1, i * .42), .02, 1.10), H_('#4A583E'), 0) for i in (-1, 1)]; put_(b, 'bmb', M @ RY(-90)); ov(M @ A_(.10, 0, 0), .17, .17, '#F2C23A', -.385); [b2.add([(.10 + .15 * math.cos(a + d), -.392, .15 * math.sin(a + d)) for d in (-.5, 0, .5)] + [(.10, -.392, 0)], [(0, 1, 2, 3)], H_('#2A2230')) or put_(b2, 'rad%d' % i, M, toon('vflat', flat=True, haze=False), False, False) for i, a in enumerate((math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6)) for b2 in (B(),)]; ov(M @ A_(.10, 0, 0), .035, .035, '#2A2230', -.396)
def pram(M, col='#3E6EC0', s=1.0): M = M @ SC(s); b = B(); P.etube(b, [Vector((0, 0, .46)), Vector((0, 0, .56)), Vector((0, 0, .84))], [.26, .38, .46], [.18, .24, .27], 22); ball(b, (.20, 0, .86), .30, H_(col), 20, (.95, .9, .9)); put_(b, 'prm', M, None if 0 else C.PM); b = B(); [tube(b, [(x + .15 * math.cos(a), -.24, .16 + .15 * math.sin(a)) for a in np.linspace(0, 6.28, 19)[:-1]], .018, H_('#2A2A34'), 7, True) for x in (-.27, .27)]; tube(b, [(-.42, 0, .84), (-.70, 0, 1.08)], .02, H_('#C9C6CC'), 7); [tube(b, [(-x, -.22, .16), (x * .7, -.18, .52)], .014, H_('#C9C6CC'), 6) for x in (-.27, .27)]; put_(b, 'prw', M)
def bootcase(M, s=1.0): M = M @ SC(s); bx(M, (-.34, -.28, 0), (.34, .28, .92), '#7E4A32', .02); bx(M, (-.36, -.30, .90), (.36, .30, .96), '#C9A54E', .01); boot(M @ A_(0, 0, .985) @ RZ(35), 1.35); [line(M @ A_(0, -.30, 0), p, .012, '#CFE6F2') for p in ([(-.33, .96), (-.33, 1.56), (.33, 1.56), (.33, .96)], [(-.33, 1.56), (-.24, 1.66), (.42, 1.66), (.33, 1.56)], [(.42, 1.66), (.42, 1.02), (.33, .96)], [(-.24, 1.10), (-.08, 1.40)], [(-.17, 1.08), (-.05, 1.30)])]
def grand(M, s=1.0): M = M @ SC(s); b = B(); b.add([(x, y, z) for z in (.70, 1.0) for x, y in ((-.75, -.45), (.75, -.45), (.75, .35), (.35, .75), (-.10, .95), (-.55, 1.35), (-.75, 1.25))], [tuple(range(7, 14)), tuple(range(6, -1, -1))] + [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], H_('#2A2430')); box(b, (-.75, -.66, .70), (.75, -.44, .80), H_('#2A2430'), .01); box(b, (-.70, -.64, .80), (.70, -.46, .825), H_('#F6F1E2'), 0); [box(b, (-.64 + .135 * i, -.56, .82), (-.58 + .135 * i, -.46, .845), H_('#1B1520'), 0) for i in range(10)]; [tube(b, [(x, y, 0), (x, y, .72)], .055, H_('#1B1520'), 10) for x, y in ((-.62, -.35), (.62, -.35), (-.45, .95))]; b.add([(-.75, -.30, 1.0), (.70, .10, 1.95), (.30, .60, 1.95), (-.10, .80, 1.85), (-.55, 1.30, 1.3), (-.75, 1.25, 1.0)], [tuple(range(6))], H_('#3A3242')); put_(b, 'grd', M)
def curtains(t, u, y=3.0, num=None):   # concrete opened like curtains, he stands in the gap with his back to us
    w = .10 + 1.5 * u; b = B(); [box(b, (min(s * w / 2, s * 7), y - .30, 0), (max(s * w / 2, s * 7), y, 4), H_('#9A9AA2'), 0) for s in (-1, 1)]; [box(b, (min(s * (w / 2 + .32 * k), s * (w / 2 + .32 * k + .16)), y - .42 + .04 * (k % 2), 0), (max(s * (w / 2 + .32 * k), s * (w / 2 + .32 * k + .16)), y - .28, 4), H_('#8A8A94' if k % 2 else '#A6A6AE'), .05) for s in (-1, 1) for k in range(1 + int(5 * u))]; put_(b, 'cur', Matrix(), C.SET, False); quad(A_(0, y + .25, 2.0), 3.6, 4.0, '#FFF2B8', 0)
def smalldoor(M, u=0): return olddoor(M, u, glow=1, w=.72, h=1.62)
def sbis(t, tail=0, old=0, x=-.42, **k): return bis(A_(x, 3.15, .45), 'flat', t=t if tail else 0, wag=tail, old=old, **k)   # sitting nicely on the bottom shelf
def gapme(yr, md='dead', yaw=0, pose='stand', **k): return YOU(yr, .06, 3.35, yaw, pose, md, z=.45, **k)
def undr(t, x=0, y=.3, tg=1, yr=2, mood='worry'):   # one under each arm
    c = jan(x, y, 0, dict(PO['stand'], hL=(-.26, -.20, 1.02), hR=(.26, -.20, 1.02), fist=.6), bear_=1); u = .03 * math.sin(t * 6); tg and tiger(A_(x + .74, y - .02, 1.02 + u) @ RZ(78), t, 'scared', .62); YOU(yr, x - .68, y - .02, -78, dict(PO['stand'], lean=1.25, hL=(-.2, -.55, 1.0 + u), hR=(.2, -.55, 1.0 - u), fL=(-.1, .35, .35), fR=(.1, .30, .25)), mood, z=.70 + u); return c
def heldj(t, z=.95, x=.18, yr=10, md='worry', **k): c = jan(-.45, .6, 12, dict(PO['stand'], hR=(.28, -.42, 1.40 + .25 * (z / .95)), fist=.1), **k); YOU(yr, x, -.05, 0, dict(PO['stand'], hL=(-.13, -.15, 1.68), hR=(.13, -.15, 1.68), fL=(-.10, .12 * math.sin(t * 10), .05), fR=(.10, -.12 * math.sin(t * 10), .05)), md, z=z); return c
PO['fly'] = dict(pel=(0, 0, -.35), lean=.50, fL=(-.12, -.80, .62), fR=(.12, -.72, .88), kp=(0, -.3, 1), fist=0, nod=-.25)   # hit in the stomach: folded in half, arms and legs still where he was
def jp(t, t0, back=0, x=.75, yr=10, md='stern', step=0):   # he punches it in the chest
    u = ss(t, t0 - .14, t0); r = ss(t, t0 + .3, t0 + .8); jan(x + back * ss(t, t0, t0 + .25) + step * ss(t, t0 + .1, t0 + .5), .2, -70, 'stand', tilt=.12 * u); YOU(yr, x - 1.05, 0, 78, dict(PO['stand'], hR=(.06, -.18 - .46 * u * (1 - .5 * r), 1.42), hL=(-.18, -.2, 1.25), fist=1, lean=.20 * u), md, z=.18 * u); burst(A_(x - .33, -.7, 1.70), t, t0, .6)
def jfly(t): v = 6.0; jan(-1.6 + v * t, .3, -80, dict(PO['fly'], hL=(-.2, -.72, 1.02), hR=(.2, -.72, 1.02)), z=.65); [(bx(A_(x, 0, 0), (0, -1.0, 0), (.16, 1.8, .4 if -1.6 + v * t > x else 3.4), YW, 0), -1.6 + v * t > x and bx(A_(x, 0, 0), (0, -1.0, 2.8), (.16, 1.8, 3.4), YW, 0), bits(t, 20, (x, -.6, 1.6), 3.4, t0=(x + 1.6) / v, seed=i, name='b%d' % i)) for i, x in enumerate((-.9, .4, 1.7))]
def jhit(t, t0=.35, yr=10): u = ss(t, t0 - .15, t0); q = max(0, t - t0); jan(-.75, .3, 70, dict(PO['stand'], hR=(.05, -.25 - .32 * u, 1.35), fist=1, lean=.12 * u)); YOU(yr, .45 + 7 * q, 0, -80, 'stand' if q <= 0 else dict(PO['fly'], hL=(-.2, -.72, 1.02), hR=(.2, -.72, 1.02)), 'stern' if q <= 0 else 'scream', z=.6 * min(1, q * 9)); burst(A_(.25, -.6, 1.4), t, t0, .6)
def yfly(t, yr=10, n=9, nums=None, kc=lambda i: YW if i < 6 else '#C98A6A'):   # he goes through wall after wall, backwards
    v = 7.0; YOU(yr, .2, 0, -80, dict(PO['fly'], hL=(-.2, -.72, 1.02 + hands(t, .1, 20)), hR=(.2, -.72, 1.02 - hands(t, .1, 20))), 'scream', z=.5)
    for i in range(n):
        x = 1.0 + 1.5 * i - v * t; o = x < .2
        if not -4 < x < 4: continue
        bx(A_(x, 0, 0), (0, -1.0, 0), (.16, 1.8, .35 if o else 3.4), kc(i), 0); o and bx(A_(x, 0, 0), (0, -1.0, 2.2), (.16, 1.8, 3.4), kc(i), 0); o and bits(t, 14, (x + .2, -.6, 1.3), 3.2, t0=(.8 + 1.5 * i) / v, seed=i, name='b%d' % i); nums and i < len(nums) and tx(str(nums[i]), .32, '#FFFFFF', A_(x + .08, -1.02, 2.6), 'ariblk')
# ---- the auction
def stage_(): bx(A_(0, 1.2, 0), (-3.2, 0, 0), (3.2, 2.6, .55), '#7E4A32', .02)
def crw(n=11, y=-.9, seed=0, md='flat', w=6.6, **k): crowd(n, y, w, 180, md, z=-.35, seed=seed, **k)
def show(t, md='grin', pose=None, **k): stage_(); W(COLER, .0, 1.75, 0, pose or dict(PO['stand'], hR=(.32, -.25, 1.45)), md, z=.55, **k)
def ringp(M, s=1.0): b = B(); M = M @ SC(s); tube(b, [(.07 * math.cos(q), 0, .07 * math.sin(q)) for q in np.linspace(0, 6.28, 25)[:-1]], .013, H_('#E2BE6A'), 9, True); diamond(b, 0, 0, .10, .045); put_(b, 'rng', M)
R = lambda md='grin', pose='stand', **k: cob(md, pose, rich=1, **k)
def gflick(t, t0, i, sx=1):
    q = t - t0; x = sx * (1.05 + max(0, -q) * 2.6) if q < 0 else sx * (1.05 + 6.5 * q); z = 0 if q < 0 else max(0, 1.6 * q * (1.2 - q) * 2); return guard(i, x, .1, -80 * sx, 'run' if q < 0 else dict(PO['sit'], hL=(-.25, -.5, 1.4), hR=(.25, -.5, 1.4)), 'angry' if q < 0 else 'scream', z=z) if -.6 < q < .8 else None
def fl(t, T, x=0):
    j = min(range(len(T)), key=lambda q: abs(T[q] - t)); u = max(0, 1 - abs(t - T[j]) / .16); sx = 1 if j % 2 == 0 else -1; YOU(10, x, 0, 60 * sx, dict(PO['stand'], hR=(.10, -.32 - .24 * u, 1.38), fist=.8) if sx > 0 else dict(PO['stand'], hL=(-.10, -.32 - .24 * u, 1.38), fist=.8), 'dead'); [gflick(t, q, i * 3 + 1, 1 if i % 2 == 0 else -1) for i, q in enumerate(T)]; [burst(A_((.62 if i % 2 == 0 else -.62), -.5, 1.4), t, q, .45) for i, q in enumerate(T)]
def fallv(t): c = YOU(10, 0, 0, 0, dict(PO['up2'], hL=(-.4, -.2, 1.7 + hands(t, .1, 18)), hR=(.4, -.2, 1.7 - hands(t, .1, 18))), 'dead', tilt=.1 * math.sin(t * 7)); speed(A_(0, -.5, 1.1), t, 26, .8, 2.4); return c
def outv(t, t0=.3, x=0, md='dead'):   # he comes out through the vault again
    vfist(-.0, 1.75, 1) if 0 else None; q = t - t0; b = B(); [b.add([(.95 * math.cos(a - .2), 5.0, 1.75 + .95 * math.sin(a - .2)), (.95 * math.cos(a + .2), 5.0, 1.75 + .95 * math.sin(a + .2)), (1.5 * math.cos(a), 4.7, 1.75 + 1.5 * math.sin(a))], [(0, 1, 2)], H_('#8E9AB4')) for a in np.linspace(0, 6.28, 12)[:-1]]; put_(b, 'pet', Matrix()); ov(A_(0, 4.98, 1.75), 1.0, 1.0, '#E8CC5E', -.01); q > 0 and YOU(10, x, max(1.0, 4.6 - 5.5 * q), 0, 'run' if q < .65 else 'stand', md, z=max(0, 1.0 - 2.4 * q)); bits(t, 26, (x, 4.2, 1.7), 4.0, ('#8E9AB4', '#A9B2C6', '#5E3E5E'), 5, .12, t0)
def shrinkj(t, a=.2, b=1.5, x=0, y=0, yaw=0, pose='stand', **k):
    u = ss(t, a, b); return jan(x, y, yaw, pose, h=2.75 - 1.15 * u, face=0 if u < .25 else .31 + .69 * ss(u, .25, .8), bear_=0, **k) if u < .97 else W(WALTER, x, y, yaw, pose, 'smile')
def pen(M, s=1.0): M = M @ SC(s); b = B(); tube(b, [(0, 0, 0), (.02, 0, .05), (.10, 0, .24)], [.004, .012, .012], H_('#2A3E8A'), 10); put_(b, 'pen', M)
def people(t, n=9, md='smile', y=.6, w=5.2, ps='stand', seed=20, x=0): [W(c, x + q, y - .25, 0, ps, md) for c, q in ((DRIVER, -.95), (BRIDE, .10), (BAGMAN, 1.05))]; crowd(n, y + .5, w, 0, md, ps, seed=seed)
