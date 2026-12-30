# New animals, clutter and lamps. Exec'd after nk.py.
Skin = P.Skin
def camw_(): return Vector((-C.fwd.x, -C.fwd.y, 0)) if hasattr(C, 'fwd') else Vector((0, -1, 0))
def lick(b, p, d, L, r, col, side=Vector((1, 0, 0)), bend=.3, k=7):   # one curved pointed lock of fur
    p, d = Vector(p), Vector(d).normalized(); tube(b, [p - d * L * .15, p + d * L * .35 + side * L * bend * .15, p + d * L * .72 + side * L * bend * .5, p + d * L + side * L * bend], [r, r * .92, r * .5, r * .04], col, k)
def furstrokes(S, b, pts, L, w, col, s=1.0, dn=Vector((0, 0, -1)), seed=1):
    r = np.random.default_rng(seed)
    for p in pts: d = (dn + Vector((r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(-.2, .2)))).normalized(); l_ = L * r.uniform(.6, 1.3); S.ribbon(b, [p, p + d * l_ * .5 + Vector((.12 * l_, 0, 0)), p + d * l_], w * s, col, .004 * s, (.05, 1, .05))
def bis(M, mood='flat', s=1.0, t=0, hat=0, col='#C98A4A', wag=1, carry=0, old=0, sit=None):
    """Biscuit: small scruffy terrier. looks along -y, about 45 cm to the top of the head"""
    M = M @ SC(s); V = Vector; q = B(); one = np.ones(3); c1 = '#BE8246' if not old else '#B08A64'; sit = (wag == 0 and t == 0) if sit is None else sit; bob = .004 * math.sin(t * 7); hd = V((0, -.150, .395 + bob))
    if sit: P.limb(q, [V((0, .13, .085)), V((0, .085, .150)), V((0, -.02, .235)), V((0, -.085, .310))], [.095, .102, .085, .066], 18); [(ball(q, (i * .078, .085, .070), .066, one, 16, (.72, 1.25, .95)), ball(q, (i * .098, -.030, .022), .028, one, 12, (1, 1.7, .72)), P.limb(q, [V((i * .046, -.055, .215)), V((i * .050, -.092, .115)), V((i * .050, -.105, .030))], [.036, .025, .023], 12), ball(q, (i * .050, -.128, .021), .029, one, 12, (1, 1.35, .74))) for i in (-1, 1)]
    else: P.limb(q, [V((0, .185, .235)), V((0, .09, .235)), V((0, -.03, .225)), V((0, -.105, .270)), V((0, -.135, .330))], [.070, .080, .088, .080, .062], 18); [(P.limb(q, [V((i * .052, y, .200)), V((i * .056, y + (.028 if y > 0 else .0), .110)), V((i * .056, y + (.008 if y > 0 else -.008), .030))], [.045 if y > 0 else .036, .026, .022], 12), ball(q, (i * .056, y - .022, .021), .028, one, 12, (1, 1.35, .74))) for i in (-1, 1) for y in (-.075, .155)]
    ball(q, hd, .108, one, 26, (1.04, .96, .95)); P.limb(q, [hd + V((0, -.050, -.024)), hd + V((0, -.110, -.040)), hd + V((0, -.148, -.042))], [.066, .052, .040], 14)
    w = .10 * math.sin(t * 16) * wag; y0 = .205 if not sit else .175; z0 = .255 if not sit else .06; T = [V((0, y0, z0)), V((w * .4, y0 + .055, z0 + (.075 if wag or not sit else .0))), V((w, y0 + .060, z0 + (.150 if wag or not sit else -.015)))]; P.limb(q, T, [.028, .026, .012], 10); o = P.fuse(q, 'dgb', C.PM, c1, .0062, 4); o.data.transform(M)
    b = B(); L_ = H_('#DDA662' if not old else '#D2BCA0'); D_ = H_('#7E4E28' if not old else '#7A5E48'); G_ = H_('#F0E2C8' if not old else '#EDE8E2')
    for i in (-1, 1):   # floppy ears
        e = hd + V((i * .078, .012, .070)); P.limb(b, [e, e + V((i * .042, -.012, .022)), e + V((i * .072, -.030, -.030)), e + V((i * .066, -.040, -.080))], [.030, .036, .033, .010], 12)
    o = P.fuse(b, 'dge', C.PM, '#8A5630' if not old else '#8A6E58', .005, 3); o.data.transform(M); f = B(); r = np.random.default_rng(4)
    for j in range(15): a = -1.15 + 2.3 * j / 14; lick(f, hd + V((.070 * math.sin(a), -.040 + .02 * (j % 3), .082 * math.cos(a) + .010)), (math.sin(a) * .9 + .15, -.35, math.cos(a) * .8 + .15), .050 + .018 * (j % 3), .0165, L_ if j % 3 else H_(c1) * 1.05, V((.5, -.6, -.5)), .55)       # mop on the crown
    for i in (-1, 1):
        [lick(f, hd + V((i * (.020 + .013 * j), -.120 + .012 * j, -.050 - .004 * j)), (i * .55, -.25, -1), .046, .0125, G_, V((i, 0, 0)), .25) for j in range(4)]      # beard
        [lick(f, hd + V((i * .044, -.088, .044)), (i * (.2 + .5 * j), -.6, .35 - .5 * j), .036, .0095, L_, V((i, 0, -1)), .5) for j in range(3)]                              # brows
        [lick(f, hd + V((i * .098, -.010 - .02 * j, -.030 - .012 * j)), (i * .7, 0, -1), .044, .014, H_(c1), V((i, 0, 0)), .2) for j in range(3)]                             # cheeks
    [lick(f, (x, -.128 - .006 * (k % 2) if not sit else -.092 - .01 * (k % 2), .262 - .028 * k if not sit else .250 - .030 * k), (x * 6, -.5, -1), .050, .0155, L_ if (k + int(x * 100)) % 2 else H_(c1) * 1.05) for k in range(3) for x in (-.044, -.015, .015, .044)]
    not sit and [lick(f, (i * .072, y, .175), (i * .25, .1, -1), .048, .015, H_(c1) if k % 2 else L_) for i in (-1, 1) for k, y in enumerate(np.linspace(-.05, .16, 6))]; [lick(f, T[1].lerp(T[2], u) + V((0, .006, 0)), (.5 * d_, .5, -.5), .052, .012, L_) for u in (0, .35, .7) for d_ in (-1, 1)]; lick(f, T[2], (w * 3, .2, 1), .050, .014, L_)
    put_(f, 'dgf', M); S = Skin(o0 := next(x for x in bpy.data.objects if x.name.startswith('dgb') and x.data is not None and x.users_scene), camw_()) if 0 else None
    b = B(); tube(b, [(.082 * math.cos(a), (-.110 if not sit else -.075) + .078 * math.sin(a), .322 + .022 * math.sin(a) - (.0 if not sit else .012)) for a in np.linspace(0, 6.28, 25)[:-1]], .0135, H_('#C8323E'), 8, True); put_(b, 'dgc', M); ov(M @ A_(0, 0, .286), .023, .023, '#E2BE6A', -.205 if not sit else -.170); ov(M @ A_(-.006, 0, .292), .007, .006, '#FFF2C0', -.210 if not sit else -.175)
    H = M @ Matrix.Translation(hd); shut = mood in ('sleep',)
    for i in (-1, 1):
        x = i * .044
        if shut: line(H, [(x - .018, -.106, .012), (x, -.108, .004), (x + .018, -.106, .012)], .0040); continue
        ov(H @ A_(x, 0, .014), .0235, .0265, '#1E161A', -.1035); ov(H @ A_(x, 0, .009), .0185, .0190, '#5A3420', -.1055); ov(H @ A_(x, 0, .013), .0125, .0145, '#120E12', -.1075); ov(H @ A_(x - .007, 0, .022), .0068, .0074, '#FFFFFF', -.1095); ov(H @ A_(x + .007, 0, .005), .0032, .0032, '#FFFFFF', -.1095)
        mood in ('sad', 'worry') and line(H, [(x - i * .020, -.104, .052), (x + i * .016, -.100, .040)], .0045); mood == 'angry' and line(H, [(x - i * .018, -.112, .034), (x + i * .022, -.106, .050)], .0060)
    b = B(); ball(b, (0, -.186, -.022), .0225, H_('#241A1E'), 16, (1.25, .8, .88)); put_(b, 'dgn', H); ov(H @ A_(-.006, 0, -.014), .007, .004, '#8A7E86', -.2055)
    if mood == 'angry': ov(H @ A_(0, 0, -.066), .030, .014, '#4A1E26', -.180); [line(H, [(x, -.184, -.056), (x, -.184, -.066)], .0055, '#FFFFFF') for x in (-.018, .018)]
    else: line(H, [(-.030, -.168, -.058), (-.012, -.182, -.066), (0, -.186, -.050), (.012, -.182, -.066), (.030, -.168, -.058)], .0036); not sit and wag and ov(H @ A_(.002, 0, -.076), .0115, .0165, '#E87A8A', -.180)
    if hat: b = B(); sock(b, (0, -.13, .485), -.15, '#3E6EC0', 1.0); put_(b, 'hat', M)
    if carry: b = B(); sock(b, (.0, -.345, .335), 1.9, '#3E6EC0' if carry == 1 else SKC[carry], .85); put_(b, 'csk', M)
def tiger(M, t=0, mood='flat', s=1.0, sit=0, low=0, walk_=0, jaw=0):
    """looks along -y. RZ(-90) = faces left"""
    M = M @ SC(s); V = Vector; q = B(); one = np.ones(3); dz = -.40 * low; g_ = lambda p, a=.17: a * math.sin(t * 5 + p) if walk_ else 0; br = .006 * math.sin(t * 2.4)
    if sit: hd = V((0, -.26, 1.16 + br)); P.limb(q, [V((0, .42, .26)), V((0, .30, .42)), V((0, .08, .66)), V((0, -.08, .86)), V((0, -.17, 1.02))], [.24, .28, .265, .235, .185], 22)
    else: hd = V((0, -.92, 1.06 + dz * 1.2 + br)); P.limb(q, [V((0, .78, .80 + dz)), V((0, .52, .84 + dz)), V((0, .18, .77 + dz)), V((0, -.18, .79 + dz)), V((0, -.46, .88 + dz)), V((0, -.74, .98 + dz * 1.1))], [.17, .225, .215, .245, .255, .19], 24)
    ball(q, hd, .235, one, 30, (1.08, .92, .98)); P.limb(q, [hd + V((0, -.12, -.045)), hd + V((0, -.21, -.070)), hd + V((0, -.265, -.072))], [.150, .125, .092], 18); [ball(q, hd + V((i * .115, -.13, -.075)), .095, one, 16) for i in (-1, 1)]; er = .06 if low or mood == 'scared' else 0; [ball(q, hd + V((i * (.155 + er * .7), .035, .195 - er)), .066, one, 16, (1, .5, 1.0)) for i in (-1, 1)]
    for i in (-1, 1):
        if sit: P.limb(q, [V((i * .13, -.08, .74)), V((i * .15, -.16, .42)), V((i * .15, -.20, .10))], [.125, .088, .076], 16); ball(q, (i * .15, -.265, .060), .088, one, 16, (1, 1.35, .70)); ball(q, (i * .21, .24, .23), .205, one, 20, (.72, 1.25, 1.05)); ball(q, (i * .29, -.08, .058), .084, one, 14, (1, 1.55, .72))
        else:
            u = g_(0 if i > 0 else 3.1); ball(q, (i * .135, -.44 + .3 * u, .74 + dz), .165, one, 18, (.72, 1.0, 1.35)); P.limb(q, [V((i * .155, -.44 + .3 * u, .66 + dz)), V((i * .165, -.43 + .6 * u, .36 + dz * .5)), V((i * .165, -.46 + u, .10))], [.120, .084, .074], 16); ball(q, (i * .165, -.525 + u, .062), .088, one, 16, (1, 1.35, .70))
            u = g_(3.1 if i > 0 else 0); ball(q, (i * .135, .60 + .3 * u, .70 + dz), .185, one, 18, (.70, 1.15, 1.25)); P.limb(q, [V((i * .150, .56 + .4 * u, .60 + dz)), V((i * .160, .50 + .7 * u, .40 + dz * .5)), V((i * .160, .70 + u, .26 + dz * .3)), V((i * .160, .62 + u, .10))], [.130, .092, .066, .066], 16); ball(q, (i * .160, .545 + u, .062), .086, one, 16, (1, 1.35, .70))
    w = .12 * math.sin(t * 2.2); T0 = V((0, .60, .16)) if sit else V((0, .92, .82 + dz)); T = [T0, T0 + V((w, .22, -.16 if not sit else -.06)), T0 + V((2 * w, .44, -.24 if not sit else -.06)), T0 + V((2.6 * w, .62, -.10 if not low else -.28)), T0 + V((3 * w, .72, .06 if not low else -.30))]; P.limb(q, T, [.056, .048, .044, .042, .034], 12); o = P.fuse(q, 'tgr', C.PM, '#DE7F2A', .012, 5); me = o.data
    S = Skin(o, (M.inverted().to_3x3() @ camw_()).normalized()); K_ = H_('#241A1E'); CR = H_('#F7E9D2'); b = B(); f = B()
    def wrap(c, ax, R0, a0, a1, wd, up1=V((0, 0, 1)), jag=.0, col=K_, off=.0055):   # stripe that lies on the body: rays from outside towards the spine
        ax = ax.normalized(); e1 = (up1 - ax * up1.dot(ax)).normalized(); e2 = ax.cross(e1); pts = []
        for k in range(15): a = a0 + (a1 - a0) * k / 14; d = e1 * math.cos(a) + e2 * math.sin(a); c_ = c + ax * jag * math.sin(k * 1.25 + a0 * 5); h = S.t.ray_cast(c_ + d * R0, -d)[0]; h and pts.append((h + d * off, k / 14))
        if len(pts) < 5: return
        V_ = [v for p, u in pts for v in (p + ax * wd * (math.sin(math.pi * min(1, u * .88 + .12)) ** .8), p - ax * wd * (math.sin(math.pi * min(1, u * .88 + .12)) ** .8))]; b.add([tuple(v) for v in V_], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pts) - 1)], col)
    if not sit:
        for k, y in enumerate(np.linspace(-.40, .80, 10)):
            for i in (-1, 1): c = V((0, y, .82 + dz)); wrap(c, V((0, 1, .12 * (-1) ** k)), .7, i * .05, i * (1.55 + .45 * (k % 2)), .030 + .008 * (k % 2), jag=.018); k % 2 == 0 and wrap(c + V((0, .055, 0)), V((0, 1, 0)), .7, i * 1.25, i * 2.15, .016, jag=.01)
        for i in (-1, 1): [wrap(V((i * .16, y, z + dz * .6)), V((0, .1, 1)), .4, a - 1.0, a + 1.0, .017, V((i, 0, 0))) for y, zs in ((-.44, (.60, .48, .36, .25)), (.58, (.62, .50)), (.64, (.36, .26))) for z in zs for a in (0,)]
    else:
        for k, u in enumerate(np.linspace(.05, .92, 8)):
            c = V((0, .40 - .52 * u, .34 + .60 * u)); [wrap(c, V((0, -.55, .75)), .8, i * .5, i * (1.75 + .3 * (k % 2)), .026, V((0, 1, .6)), .015) for i in (-1, 1)]
        for i in (-1, 1): [wrap(V((i * .15, -.16, z)), V((0, 0, 1)), .35, -1.0, 1.0, .016, V((i, -.2, 0))) for z in (.62, .50, .38, .27)]
    [wrap(T[1].lerp(T[3], u), (T[3] - T[1]), .14, 0, 6.2, .020) for u in (.05, .3, .55, .8)]; put_(b, 'tst', M, C.PM, False)
    for i in (-1, 1):   # ruff, chest, ear fur, eye patches
        for j in range(9): a = -1.25 + .22 * j; lick(f, hd + V((i * (.180 + .02 * math.cos(a)), .015 + .01 * (j % 2), .20 * math.sin(a) - .02)), (i * (.9 - .1 * j * 0), .25, math.sin(a) * .7 - .55), .115 + .03 * (j % 2), .036, CR if j < 6 else H_('#E08A36'), V((0, 0, -1)), .25)
        ball(f, hd + V((i * .098, -.168, .102)), .046, CR, 14, (1.1, .5, .8)); [lick(f, hd + V((i * (.140 + er * .7 + .012 * j), -.010, .165 - er)), (i * .1 * j, -.35, 1), .062, .013, CR) for j in (-1, 0, 1)]
    cz = V((0, -.70, .84 + dz)) if not sit else V((0, -.235, .86)); [lick(f, cz + V((x, -.03 * (k % 2), -.075 * k)), (x * 2.5, -.35, -1), .15, .038, CR) for k in range(4) for x in (-.09, -.03, .03, .09)]; ball(f, hd + V((0, -.190, -.108)), .110, CR, 20, (1.18, .78, .70)); [ball(f, hd + V((i * .055, -.258, -.082)), .062, CR, 16, (1.05, .72, .78)) for i in (-1, 1)]; put_(f, 'twf', M); o.data.transform(M)
    H = M @ Matrix.Translation(hd); wide = mood == 'scared'; b = B(); F_ = lambda pts, w0: S0.ribbon(b, [V(p) for p in pts], w0, K_, .004, (.9, 1, .05))
    S0 = Skin(o, camw_()); fr = lambda x, z: (M @ Matrix.Translation(hd)) @ V((x, 0, z)); [S0.ribbon(b, [fr(x * (1 + .5 * u_), z0 + dz_ * u_) for u_ in (0, .5, 1)], w0 * s, K_, .006 * s, (.05, 1, .05)) for x, z0, dz_, w0 in ((0, .115, .10, .012), (-.040, .125, .085, .011), (.040, .125, .085, .011), (-.085, .150, .06, .010), (.085, .150, .06, .010))]
    [S0.ribbon(b, [fr(i * x0, z0), fr(i * (x0 + x1) / 2, (z0 + z1) / 2 + .01), fr(i * x1, z1)], .011 * s, K_, .006 * s, (.05, 1, .6)) for i in (-1, 1) for x0, z0, x1, z1 in ((.150, .035, .245, .060), (.155, -.010, .250, -.010), (.150, -.055, .235, -.085))]; put_(b, 'tsf', M @ M.inverted(), C.PM, False)
    for i in (-1, 1):
        x = i * .092; rz = .046 if wide else .032 if mood != 'angry' else .026; ov(H @ A_(x, 0, .040), .050, rz + .010, '#1E161A', -.226); ov(H @ A_(x, 0, .040), .041, rz, '#F2CC46', -.2285); ov(H @ A_(x, 0, .034), .034, rz * .6, '#D99A2A', -.2300); ov(H @ A_(x, 0, .039), .012 if wide else .017, .014 if wide else min(.024, rz * .85), '#120E12', -.2320); ov(H @ A_(x - .012, 0, .050), .008, .008, '#FFFFFF', -.2345); line(H, [(x - i * .055, -.236, .040 + rz * (.55 if mood == 'angry' else 1.1)), (x, -.238, .046 + rz * 1.05), (x + i * .056, -.222, .040 + rz * (1.5 if mood == 'angry' else .7))], .0085)
        [line(H, [(i * .075, -.312, -.082 - .018 * k), (i * .20, -.300, -.074 - .034 * k), (i * .33, -.262, -.090 - .048 * k)], .0030, '#FFFDF4') for k in (0, 1, 2)]; [ov(H @ A_(i * (.050 + .020 * k), 0, -.080 - .012 * (k % 2)), .0045, .0045, '#5A4038', -.306) for k in (0, 1, 2)]
    b = B(); b.add([tuple(V((x, -.322 + .012 * abs(x) / .04, z))) for x, z in ((-.040, -.030), (0, -.024), (.040, -.030), (.018, -.056), (0, -.062), (-.018, -.056))], [tuple(range(6))], H_('#D0606E')); put_(b, 'tno', H, C.PM, False)
    if jaw > .05: ov(H @ A_(0, 0, -.150 - .03 * jaw), .078, .070 * jaw, '#5E1A28', -.302); ov(H @ A_(0, 0, -.178 - .05 * jaw), .044, .026 * jaw, '#D8687A', -.305); [line(H, [(i * x, -.308, -.104), (i * x * .96, -.310, -.104 - l_ * jaw)], .011, '#FFFDF4') for i in (-1, 1) for x, l_ in ((.050, .062), (.022, .022))]
    else: line(H, [(-.082, -.292, -.118), (-.036, -.314, -.136), (0, -.322, -.110), (.036, -.314, -.136), (.082, -.292, -.118)], .0065); line(H, [(0, -.326, -.060), (0, -.324, -.110)], .0055)
    return H
# ------------------------------------------------ clutter and lamps for the sets
def wrap_(name, f):
    o = SETS[name]
    def g(sh, **k): o(sh, **k); f(sh, **k)
    SETS[name] = g
def ceiling(x0, x1, y0, y1, h, w=.6, seed=1, dark=0):   # suspended ceiling: tiles, some stained, some missing
    r = np.random.default_rng(seed); b, c = B(), B()
    for i, x in enumerate(np.arange(x0, x1, w)):
        for j, y in enumerate(np.arange(y0, y1, w)): u = r.random(); z = h - .012 + (.05 if u < .02 else 0); quadw(b, [(x, y, z), (x + w, y, z), (x + w, y + w, z), (x, y + w, z)], ['#E2D9B8', '#DCD2AE', '#E6DEC2', '#C9B684', '#4A4030'][0 if u > .5 else 1 if u > .25 else 2 if u > .09 else 3 if u > .03 else 4])
    [box(c, (x - .012, y0, h - .03), (x + .012, y1, h - .010), H_('#CFC6A6'), 0) for x in np.arange(x0, x1 + .01, w)]; [box(c, (x0, y - .012, h - .03), (x1, y + .012, h - .010), H_('#CFC6A6'), 0) for y in np.arange(y0, y1 + .01, w)]; b.obj('ctl', C.SET, False).lineart.usage = 'EXCLUDE'; c.obj('ctb', C.SET, False).lineart.usage = 'EXCLUDE'
def outlet(b, x, y, z=.38): box(b, (x - .045, y - .016, z - .06), (x + .045, y, z + .06), H_('#E8E0C8'), .006); [box(b, (x + d - .005, y - .019, z + e), (x + d + .005, y - .015, z + e + .022), H_('#3A342A'), 0) for d in (-.014, .014) for e in (-.035, .012)]
def vent(b, x, y, z, w=.5, h=.22): box(b, (x - w / 2, y - .03, z - h / 2), (x + w / 2, y, z + h / 2), H_('#CFC7AE'), .006); [box(b, (x - w / 2 + .03, y - .045, z - h / 2 + .03 + i * .034), (x + w / 2 - .03, y - .028, z - h / 2 + .045 + i * .034), H_('#7E765E'), 0) for i in range(int((h - .05) / .034))]
def paper_(b, x, y, a, c='#EDE4C8', w=.15, h=.21, z=.004): b.add([(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a), z + .010 * (k % 2)) for k, (u, v) in enumerate(((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)))], [(0, 1, 2, 3)], H_(c))
def pic(x, y, z, a=0, s=1.0, k=0):   # picture on the wall
    M = A_(x, y, z) @ RY(a) @ SC(s); bx(M, (-.36, -.05, -.27), (.36, 0, .27), ['#6E4428', '#4A3426', '#8A6A3A'][k % 3], .015); bx(M, (-.30, -.056, -.21), (.30, -.04, .21), '#EFE6CC', 0); quad(M @ A_(0, 0, .02), .50, .32, ['#8FB4C4', '#C9A878', '#9AAE8A'][k % 3], -.058); quad(M @ A_(0, 0, -.08), .50, .12, ['#6E8A52', '#8A5A3A', '#4E6E5A'][k % 3], -.060); ov(M @ A_(.12 - .1 * k, 0, .07), .035, .035, '#F6E6A0', -.062)
def litter(y=4.6, x=6, n=34, seed=3, gap=1.3):
    r = np.random.default_rng(seed); b = B()
    for i in range(n): q = r.uniform(-x, x); yy = r.uniform(-2.2, y - .2); (abs(q) > gap or yy > y - 1.0) and paper_(b, q, yy, r.uniform(0, 6), ['#EDE4C8', '#DCCB9C', '#F2EEE0', '#C9A87A'][i % 4], z=.005 + .002 * i)
    b.v and b.obj('ppr', C.SET, False)
def backx(sh, dark=0, y=4.6, side=1, **k):
    ceiling(-6, 6.01, -1.4, y, 3.2, seed=4); b = B(); [outlet(b, x, y - .0) for x in (-2.9, 1.7, 4.4)]; vent(b, -1.15, y, 2.72); vent(b, 5.0, y, 2.72); tube(b, [(2.75, y - .03, 3.15), (2.75, y - .03, 1.25)], .016, H_('#B8AE8C'), 8); box(b, (2.69, y - .06, 1.08), (2.81, y, 1.26), H_('#D8CFB0'), .008); tube(b, [(x, y - .035, 2.98 + .01 * math.sin(x * 3)) for x in np.linspace(-6, 6, 30)], .012, H_('#A89E78'), 7); b.obj('wx', C.SET); pic(-2.15, y - .01, 1.75, -3, 1.0, 0); pic(3.1, y - .01, 1.82, 0, .8, 1); litter(y)
wrap_('back', backx)
def hallx(sh, dark=0, n=9):
    ceiling(-2.1, 2.11, -1.4, 20, 3.0, .6, 5); b = B()
    for s in (-1, 1):
        [box(b, (min(s * 2.0, s * 2.09), y0 - .56 + o, 0), (max(s * 2.0, s * 2.09), y0 - .49 + o, 2.36), H_('#8A7440'), 0) for y0 in np.arange(5 + 2 * (s > 0), 30, 6) for o in (0, 1.05)]; [box(b, (min(s * 2.0, s * 2.09), y0 - .56, 2.30), (max(s * 2.0, s * 2.09), y0 + .56, 2.38), H_('#8A7440'), 0) for y0 in np.arange(5 + 2 * (s > 0), 30, 6)]; tube(b, [(s * 2.04, y, 2.82) for y in (-2, 10, 30)], .022, H_('#A89E78'), 8)
    b.obj('hx', C.SET); r = np.random.default_rng(8); b = B(); [paper_(b, s * r.uniform(1.1, 1.95), r.uniform(-.6, 18), r.uniform(0, 6), ['#EDE4C8', '#DCCB9C', '#C9A87A'][i % 3], z=.005 + .001 * i) for i in range(34) for s in ((-1) ** i,)]; b.obj('ppr', C.SET, False)
    for i, y in enumerate((3.1, 7.3, 11)): M = A_(2.08 * (-1) ** i, y, 1.75) @ RZ(90 * (-1) ** (i + 1)); bx(M, (-.36, -.05, -.27), (.36, 0, .27), '#6E4428', .015); quad(M, .56, .38, '#C9B88A', -.056); quad(M @ A_(0, 0, -.08), .56, .16, '#6E8A52', -.058)
    for i, y in enumerate(np.arange(2.5, 34, 3.4)): not (dark and i >= dark - 1) and i < 6 and C.LMP.append(('AREA', (0, y, 2.90), 34, '#FFF0C0', 1.0, .9))
wrap_('hall', hallx)
def concx(sh, crack=0, y=3.0, num=0, steel=0):
    b = B(); c = '#7E8CA0' if steel else '#8E8E96'; [tube(b, [(x, y - .012, z), (x, y + .02, z)], .028, H_('#5A5A64'), 12) for x in np.arange(-6, 6.1, 1.2) for z in (.55, 1.5, 2.55)]; tube(b, [(-7, y - .10, 3.35), (7, y - .10, 3.35)], .055, H_('#8A5A44'), 12); tube(b, [(-7, y - .10, 3.18), (7, y - .10, 3.18)], .030, H_('#6E7A84'), 10); [box(b, (x - .03, y - .17, 3.08), (x + .03, y, 3.44), H_('#5A5A64'), .005) for x in (-3.6, -.8, 2.2, 4.6)]; box(b, (-7, y - .06, 0), (7, y, .12), H_(c), 0)
    r = np.random.default_rng(6); [box(b, (x, yy, 0), (x + w, yy + w, w * .7), H_('#8A8A92' if i % 2 else '#74747E'), .01) for i in range(26) for x, yy, w in [(r.choice([-1, 1]) * r.uniform(1.5, 5), r.uniform(.3, y - .15), r.uniform(.03, .13))]]; b.obj('cx', C.SET); C.LMP.append(('SPOT', (-1.4, y - 2.0, 4.2), 420, '#FFE2A8', 95, None, (18, -22, 0)))
wrap_('conc', concx)
def brickx(sh, y=3.0, **k): concx(sh, y=y)
wrap_('brick_', brickx)
def shelfx(sh, dark=0, **k):
    b = B(); [box(b, (x - .55, 2.90, z - .17), (x + .55, 3.02, z - .11), np.ones(3), 0) for z in (2.75, 5.05, 7.5) for x in (-5, -2.45, 0, 2.45, 5)]; b.obj('ltb', G('lamp', '#FFFBE0')); [C.LMP.append(('AREA', (x, 2.80, z), 26 if not dark else 12, '#FFEFC8' if not dark else '#B8C8F0', 1.6, .3, (28, 0, 0))) for z in (2.55, 4.85) for x in (-4.4, 0, 4.4)]; b = B(); r = np.random.default_rng(2)
    for z in (.45, 2.75): [box(b, (x - .06, 2.985, z - .075), (x + .06, 3.0, z - .025), H_('#F0E2BE'), 0) for x in np.arange(-6.0, 6.1, .82)]   # a paper label under every place
    b.obj('lbl', C.SET, False); tx('LOST AND FOUND', .22, '#F2D27A', A_(0, 2.97, 2.655), 'ariblk') if 0 else None; litter(2.8, 6, 16)
wrap_('shelfroom', shelfx)
def stepx(sh, shop="COLE'S", lit=1):
    b = B(); [(tube(b, [(s * 1.95, 3.30, 1.9), (s * 1.95, 3.12, 1.98)], .025, H_('#2A2430'), 8), K.lathe(b, [(.05, 0), (.10, .05), (.12, .30), (.02, .38)], H_('#FFE6A8' if lit else '#C9C0A8'), 14, (s * 1.95, 3.05, 1.98))) for s in (-1, 1)]; [box(b, (s * 2.75 - .55, 3.30, 1.0), (s * 2.75 + .55, 3.40, 2.5), H_('#EADFCF'), .02) for s in (-1, 1)]; [box(b, (s * 2.75 - .46, 3.27, 1.09), (s * 2.75 + .46, 3.32, 2.41), H_('#2E3658' if not lit else '#E8B45E'), 0) for s in (-1, 1)]; [box(b, (s * 2.75 - .02, 3.24, 1.09), (s * 2.75 + .02, 3.30, 2.41), H_('#EADFCF'), 0) for s in (-1, 1)]; [box(b, (s * 2.75 - .46, 3.24, 1.73), (s * 2.75 + .46, 3.30, 1.77), H_('#EADFCF'), 0) for s in (-1, 1)]
    [K.lathe(b, [(.0, 0), (.16, 0), (.21, .34), (.23, .36)], H_('#A5583A'), 18, (s * 1.45, 2.35, 0)) for s in (-1, 1)]; [ball(b, (s * 1.45 + r_ * math.cos(a), 2.35 + r_ * math.sin(a), .50 + .1 * (k % 3)), .13, H_('#4E7A4A' if k % 2 else '#3E6640'), 12) for s in (-1, 1) for k, (a, r_) in enumerate(((0, .1), (1.3, .12), (2.6, .1), (3.9, .13), (5.2, .1), (0, 0)))]; tube(b, [(-3.35, 3.3, 0), (-3.35, 3.3, 6)], .05, H_('#4A4A5E'), 10); tube(b, [(4.2, 2.6, 0), (4.2, 2.6, 4.2), (4.0, 2.45, 4.5), (3.7, 2.3, 4.5)], .05, H_('#2A2E40'), 10); b.obj('stx', C.SET)
    if lit: C.LMP += [('AREA', (0, 3.2, 1.6), 95, '#FFC878', 1.5, 2.2, (-90, 0, 0)), ('SPOT', (3.7, 2.2, 4.4), 380, '#FFD9A0', 105, None, (0, 24, 0))] + [('POINT', (s * 1.95, 2.95, 2.15), 26, '#FFD08A') for s in (-1, 1)]
wrap_('frontstep', stepx)
def colex(sh, ring_=0):
    b = B(); [box(b, (min(x, x + s * w), 4.95, 0), (max(x, x + s * w), 5.12, 5), H_('#8E2A3A' if i % 2 else '#A83A48'), .05) for s, x0 in ((-1, -2.2), (1, 2.2)) for i in range(7) for x, w in [(x0 + s * i * .24, .22)]]; [tube(b, [(x, 4.55, 5), (x, 4.55, 3.9)], .012, H_('#C9A54E'), 7) for x in (-2.8, 2.8)]
    for x in (-2.8, 2.8): tube(b, [(x + .42 * math.cos(a), 4.55 + .3 * math.sin(a), 3.85) for a in np.linspace(0, 6.28, 25)[:-1]], .025, H_('#D8B45E'), 8, True); [K.lathe(b, [(.03, 0), (.05, .06), (.0, .14)], H_('#FFF2C0'), 10, (x + .42 * math.cos(a), 4.55 + .3 * math.sin(a), 3.88)) for a in np.linspace(0, 6.28, 9)[:-1]]
    b.obj('clx', C.SET); [C.LMP.append(('POINT', (x, 4.2, 3.7), 60, '#FFD08A')) for x in (-2.8, 2.8)]; C.LMP += [('SPOT', (-2.5, -1.5, 5.2), 700, '#FFE6BE', 60, None, (42, 0, -28)), ('SPOT', (2.5, -1.5, 5.2), 600, '#FFD8C8', 60, None, (42, 0, 28))]
wrap_('cole_', colex)
def vaultx(sh, y=3.0): concx(sh, y=y, steel=1); C.LMP.append(('SPOT', (1.6, y - 2.2, 4.0), 380, '#CFE0FF', 95, None, (18, 22, 0)))
wrap_('vaultin', vaultx)
for n_ in ('lost', 'socks', 'shelves'): wrap_(n_, lambda sh, **k: ceiling(-6, 6.01, -1.4, 4.6, 3.2, seed=4))
