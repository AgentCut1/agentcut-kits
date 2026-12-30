# v3 (user 2026-12-28): hands that hold things, keys that go into locks, bodies that hang and lie properly, blows that land.
# Runs after miko2.py, before the section file; everything here replaces the older helper of the same name.
V_3 = Vector
def HND(M, S=2.8, fist=0, col='#F6F4F8', sleeve='#2F62C8', L=1.0, i=1, fan=False, thumb=None, dim=.0):   # the same drawn hand as on the bodies, close up. M: grip point at the origin, fingers +z, we look along +y, forearm goes down
    b = B(); ink = []; k = .058 * S; P.hand_(b, ink, V_3((0, 0, -k)), V_3((0, 0, 1)), V_3((0, -1, 0)), i, fist, dict(hnd=S), False, thumb or (i, 0, 0), fan); ink = ink[:3]; P.limb(b, [V_3((0, .0, -k - .02 * S)), V_3((0, .004, -k - .075 * S))], [.024 * S, .023 * S], 14)
    o = P.fuse(b, 'hnd', C.PM, col, max(.0045, .0021 * S), 3); o.data.transform(M); [line3(M, q, .0016 * S) for q in ink]
    if sleeve: b = B(); tube(b, [(0, .004, -k - .050 * S), (0, .006, -k - .066 * S), (0, .03, -k - (.08 + .28 * L) * S)], [.031 * S, .033 * S, .044 * S], H_(sleeve), 22); put_(b, 'slv', M)
def line3(M, pts, w, col='#241C28'): b = B(); tube(b, [tuple(p) for p in pts], w, H_(col), 6); put_(b, 'hik', M, toon('vflat', flat=True, haze=False), False, False)
def palm(M, s=1.0, col='#F6F4F8', sleeve='#2F62C8', curl=0, L=1.0): HND(M @ SC(s) @ A_(0, 0, .055), 2.75, curl if curl > .55 else curl * .9, col, sleeve, L)   # every old close-up hand
def grab(M, s=1.0, sl='#2F62C8', col='#F6F4F8', L=1.0, i=1): HND(M, 2.75 * s, 1, col, sl, L, i)      # a fist closed round whatever lies along x at the origin of M
def pin(p, a=0, s=1.0, sl='#2F62C8', col='#F6F4F8', i=1, L=1.0, y=0):   # thumb and first finger pinch the point p, the other three curled behind; a = direction they point, degrees, 0 = down, + = to the right
    M = A_(p[0], p[1] + y, p[2]) @ RY(180 - a) @ SC(s * 2.3); b = B(); l = lambda q, r: P.limb(b, [V_3((v[0] * i, v[1], v[2])) for v in q], r, 12)
    l([(-.012, .008, -.190), (-.012, .006, -.150), (-.014, .004, -.118)], [.026, .030, .036]); ball(b, (-.018 * i, .002, -.108), .037, np.ones(3), 18, (1.15, .85, 1.0))
    l([(-.020, -.004, -.095), (-.027, -.010, -.060), (-.018, -.012, -.028), (-.004, -.012, -.001)], [.0155, .0150, .0136, .0108]); l([(.018, -.010, -.118), (.032, -.018, -.074), (.022, -.018, -.034), (.005, -.015, -.002)], [.0180, .0165, .0146, .0112])
    for x, z in ((-.047, -.070), (-.064, -.084), (-.075, -.102)): l([(x + .012, .010, z - .030), (x, .0, z), (x + .004, -.022, z - .004), (x + .012, -.030, z - .026)], [.0145, .0148, .0145, .0130])
    o = P.fuse(b, 'pin', C.PM, col, .0050 * s, 2); o.data.transform(M)
    [line3(M, [(q[0] * i, q[1], q[2]) for q in w], .0021) for w in ([(-.052, -.034, -.078), (-.046, -.047, -.100)], [(-.066, -.030, -.094), (-.060, -.045, -.114)])]
    if sl: b = B(); tube(b, [(-.012 * i, .008, -.172), (-.012 * i, .008, -.188), (-.012 * i, .03, -.21 - .28 * L)], [.034, .037, .050], H_(sl), 20); put_(b, 'psl', M)
# ---- the key in the lock, seen from the side so the shaft is there
KCAM = lambda z=1.12, H=.80, x=0: cam(x - .24, z, H, 4, yaw=-42)
def lockplate(M, s=1.0): bx(M, (-.085 * s, -.022, -.15 * s), (.085 * s, .0, .15 * s), '#E2BE6A', .012); ov(M @ A_(0, 0, .035 * s), .026 * s, .026 * s, '#2A1A1A', -.026); quad(M @ A_(0, 0, -.012 * s), .022 * s, .075 * s, '#2A1A1A', -.026); [ov(M @ A_(0, 0, z * s), .011 * s, .011 * s, '#8A6A34', -.026) for z in (-.12, .12)]
def keyin(x=0, y=0, z=1.12, u=1, turn=0, s=.95, sl='#2F62C8', col='#F6F4F8', hand=1, plate=1, tagx=1, up=0):   # u 0..1 slides it in, turn 0..1 turns it. y = front of the door
    lk = A_(x, y, z); plate and lockplate(lk, s); M = lk @ A_(0, -.022 - .20 * s - .30 * s * (1 - u) + .145 * s * u, .02 * s) @ RY(90 * turn) @ RX(90) @ RZ(-90); key(M, s, tag=0)
    if hand: g = lk @ A_(0, -.022 - .20 * s - .30 * s * (1 - u) + .145 * s * u, .02 * s) @ RY(70 * turn) @ A_(.0, -.175 * s, -.01 * s) @ RZ(-42); grab(g @ RY(-28) @ RX(6), .84 * s, sl, col, 1.2)
# ---- bodies that hang or lie: rot turns the whole body
def frame(up, front):   # matrix: head goes to `up`, belly to `front`
    z = V_3(up).normalized(); f = V_3(front); f = (f - z * f.dot(z)).normalized(); y = -f; x = y.cross(z); return Matrix(((x.x, y.x, z.x, 0), (x.y, y.y, z.y, 0), (x.z, y.z, z.z, 0), (0, 0, 0, 1)))
def lay(who_, mid, up, front, pose=None, mood='sleep', **k):   # mid = where the hips are
    c = Y_[who_] if isinstance(who_, int) else who_; s = c['sp']['h'] / 1.75; m = V_3(mid) - V_3(up).normalized() * .95 * s; return W(c, m.x, m.y, 0, dict(PO['stand'], **(pose or {}), rot=frame(up, front)), mood, z=m.z, **k)
def loc(P_, x, y, yaw, h, z=0, hand=0):   # a point of the scene in the body space of somebody standing at x, y; hand = shorten so the closed hand, not the wrist, arrives there
    q = (RZ(-yaw) @ (V_3(P_) - V_3((x, y, z)))) / (h / 1.75)
    if hand: a = V_3((.15 * hand, 0, 1.37)); d = (q - a).normalized(); q = q - d * .050
    return tuple(q)
def armsout(w=.24, z=1.02, y=-.44): return dict(hL=(-w, y, z), hR=(w, y, z), eL=(-1, .3, -.6), eR=(1, .3, -.6), fist=.25)
LIMP = dict(hL=(-.10, -.20, .98), hR=(.30, .02, .98), fL=(-.09, -.34, .26), fR=(.09, -.26, .16), fist=.15, nod=-.22)
def carried(t, x=0, y=0, yr=1, mood='sleep', wk=1, **k):   # he lies across its arms, knees over one elbow, head over the other
    b = .016 * math.sin(t * 6) * wk; c = jan(x, y, 0, dict(walk(t * .8, 1.2, .3) if wk else PO['stand'], **armsout(.27, .93)), **k); lay(yr, (x + .02, y - .62, 1.54 + b), (.97, 0, .16), (-.15, -.55, .85), LIMP, mood); return c
def undr(t, x=0, y=.3, tg=1, yr=2, mood='worry'):   # one under each arm, heads to the front
    u = .03 * math.sin(t * 6); c = jan(x, y, 0, dict(PO['stand'], hL=(-.40, -.34, .98), hR=(.40, -.34, .98), eL=(-1, .5, 0), eR=(1, .5, 0), fist=.6), bear_=0)
    tg and tiger(A_(x + .84, y - .02, 1.02 + u) @ RZ(62), t, 'scared', .62); lay(yr, (x - .62, y - .10, 1.46 + u), (-.52, -.80, .10), (0, 0, -1), dict(hL=(-.16, -.42, 1.30), hR=(.16, -.46, 1.24), fL=(-.09, .10, .12), fR=(.09, -.06, .10), nod=-1.05, fist=.2), mood); return c
# ---- its hand on his skull
def claw(MM, s=1.0, col='#D9CFB8', arm=None):   # four long fingers draped over the crown and brow, thumb down one side; MM = head matrix
    R = .325 * s; pt = lambda th, az, k=1.0: V_3((R * k * math.sin(th) * math.sin(az), -R * k * math.sin(th) * math.cos(az) * 1.0, R * k * math.cos(th)))
    b = B(); ball(b, (0, .03, R * 1.06), .150 * s, H_(col), 22, (1.15, 1.0, .46)); put_(b, 'clp', MM)
    for q, (az, e) in enumerate(((-1.12, 1.62), (-.42, 1.30), (.30, 1.32), (.98, 1.60))): b = B(); tube(b, [tuple(pt(e * u, az, 1.0 + .20 * math.sin(3.14 * min(1, u * 1.05)) * .55 + .05)) for u in (.10, .26, .42, .58, .72, .86, 1.0)], [.058 * s, .046 * s, .050 * s, .040 * s, .044 * s, .034 * s, .018 * s], H_(col), 12); put_(b, 'clf%d' % q, MM)
    b = B(); tube(b, [tuple(pt(1.75 * u, 2.0, 1.1)) for u in (.15, .4, .65, .85, 1.0)], [.056 * s, .050 * s, .046 * s, .040 * s, .022 * s], H_(col), 12); put_(b, 'clt', MM)
def held(t, z=.62, x=.30, yr=10, md='worry', u=0, arms=1, **k):   # u: 0 = he holds its wrist, 1 = he hangs and reaches for his shoe
    sw = .05 * math.sin(t * 2.6); kick = .16 * (1 - u); a = dict(PO['stand'], hL=(-.15, -.10, 1.92), hR=(.15, -.10, 1.92), eL=(-1, -.2, .1), eR=(1, -.2, .1), fist=.9, fL=(-.10, kick * math.sin(t * 10), .04), fR=(.10, -kick * math.sin(t * 10), .04)); b = dict(PO['stand'], hL=(-.26, -.08, .82), hR=(.10, -.42, .66), fist=.5, fL=(-.10, 0, .04), fR=(.12, -.34, .52), lean=.22)
    c = YOU(yr, x + sw * .3, -.05, 0, mix(a, b, u) if u else a, md, z=z, tilt=sw); MM = c['MM']; h = MM @ V_3((0, .02, .47)); jx, jy, jw = -.62, .35, 24; H = JANSP['h'] * .945
    c2 = jan(jx, jy, jw, dict(PO['stand'], hR=loc(h, jx, jy, jw, H), eR=(.5, .2, 1), nohand=(1,), fist=.1, nod=.12), yawH=16, **k); claw(MM); return c2
def heldj(t, z=.95, x=.18, yr=10, md='worry', **k): return held(t, .62 * z / .95, .30, yr, md, **k)
# ---- blows
PO['fly'] = dict(pel=(0, .10, -.10), lean=.42, hL=(-.22, -.62, 1.22), hR=(.22, -.62, 1.16), fL=(-.13, -.52, .30), fR=(.13, -.40, .46), fist=0, nod=-.10)   # hit in the stomach: a bent bow, limbs trail behind
def jp(t, t0, back=0, x=.75, yr=10, md='stern', step=0):   # he winds up, steps in and hits it in the ribs; it folds round the fist
    w = ss(t, t0 - .34, t0 - .14); u = ss(t, t0 - .12, t0); r = ss(t, t0 + .3, t0 + .8); q = ss(t, t0, t0 + .10); bk_ = back * ss(t, t0 + .02, t0 + .32); jx = x + bk_ + step * ss(t, t0 + .1, t0 + .5)
    fold = dict(PO['stand'], lean=.26 * q * (1 - .6 * r), pel=(0, .20 * q, -.05 * q), nod=.35 * q, hL=(-.30, -.06 + .10 * q, .86 + .12 * q), hR=(.30, -.06 + .10 * q, .86 + .12 * q), fist=.1); g = ss(t, t0 + .03, t0 + .22) * (back > 1)   # a big one takes it off its feet
    jan(jx, .2, -74, mix(fold, dict(PO['fly'], hL=(-.2, -.70, 1.12), hR=(.2, -.70, 1.12)), g) if g else fold, bear_=0, tilt=.05 * u, z=.42 * g)
    hx = x - .80 - .16 * w + .24 * u; YOU(yr, hx, 0, 80, dict(PO['stand'], hR=(.08, -.16 + .30 * w * (1 - u) - .50 * u * (1 - .35 * r), 1.40 - .10 * w * (1 - u) + .06 * u), hL=(-.16, -.30 + .14 * u, 1.28), fist=1, lean=-.10 * w * (1 - u) + .24 * u, fL=(-.12, -.10 - .26 * u, .085), fR=(.12, .16 + .16 * u, .085 + .03 * u)), md, z=.10 * u); burst(A_(x - .24, -.75, 1.52), t, t0, .6)
def jfly(t, v=3.0, X=(-.9, .5, 1.9)):   # it goes through three walls backwards
    x0 = -1.9 + v * t; jan(x0, .3, -80, dict(PO['fly'], hL=(-.2, -.70, 1.12 + hands(t, .08, 16)), hR=(.2, -.70, 1.12 - hands(t, .08, 16))), z=.40, bear_=0)
    for i, x in enumerate(X): o = x0 > x - .25; bx(A_(x, 0, 0), (0, -1.0, 0), (.16, 1.8, .4 if o else CH), YW, 0); o and bx(A_(x, 0, 0), (0, -1.0, 2.75), (.16, 1.8, CH), YW, 0); tb = (x - .25 + 1.9) / v; bits(t, 26, (x + .2, -.7, 1.6), 3.8, t0=tb, seed=i, name='b%d' % i); burst(A_(x, -1.1, 1.6), t, tb, .45); o and dust(t, (x + .2, -.9, .2), 6, tb, .6)
def jhit(t, t0=.35, yr=10):   # its long arm swings right through him
    w = ss(t, t0 - .30, t0 - .12); u = ss(t, t0 - .11, t0); q = max(0, t - t0); c = jan(-.95, .3, 74, dict(PO['stand'], hR=(.10, .10 * w * (1 - u) - .62 * u, 1.02), hL=(-.24, .02, .80), fist=1, lean=-.10 * w * (1 - u) + .30 * u), bear_=0)
    YOU(yr, .42 + 7 * max(0, q - .05), 0, -80, 'stand' if q <= 0 else dict(PO['fly'], hL=(-.2, -.72, 1.12), hR=(.2, -.72, 1.12)), 'stern' if q <= 0 else 'scream', z=.45 * min(1, q * 7)); burst(A_(.22, -.7, 1.30), t, t0, .6)
def yfly(t, yr=10, n=9, nums=None, kc=lambda i: YW if i < 6 else '#C98A6A'):   # he goes through wall after wall, backwards
    v = 7.0; YOU(yr, .2, 0, -80, dict(PO['fly'], hL=(-.2, -.70, 1.14 + hands(t, .08, 20)), hR=(.2, -.70, 1.14 - hands(t, .08, 20))), 'scream', z=.42)
    for i in range(n):
        x = 1.0 + 1.5 * i - v * t; o = x < .2
        if not -4 < x < 4: continue
        tb = (.8 + 1.5 * i) / v; bx(A_(x, 0, 0), (0, -1.0, 0), (.16, 1.8, .35 if o else 3.4), kc(i), 0); o and bx(A_(x, 0, 0), (0, -1.0, 2.2), (.16, 1.8, 3.4), kc(i), 0); o and bits(t, 16, (x + .2, -.6, 1.3), 3.6, t0=tb, seed=i, name='b%d' % i); burst(A_(x, -1.1, 1.35), t, tb, .5); nums and i < len(nums) and tx(str(nums[i]), .32, '#FFFFFF', A_(x + .08, -1.02, 2.6), 'ariblk')
_dust0 = dust
def dust(t, c=(0, -.1, .3), n=9, t0=0, w=1.0, col='#E9D9AE', s=1.0, seed=2, life=1.1):   # puffs swell, then shrink all the way instead of vanishing
    u = t - t0
    if not 0 <= u < life: return
    r = np.random.default_rng(seed); b = B(); g = .35 + .65 * ss(u, 0, .22); k = g * (1 - ss(u, life * .35, life))
    if k < .06: return
    for i in range(n):
        a = i / max(1, n - 1) - .5; x = c[0] + 2 * w * a * (.45 + .75 * ss(u, 0, .6)); z = c[2] + .10 * s + r.uniform(0, .22) * s + .35 * u; y = c[1] + r.uniform(-.15, .15); R = s * k * r.uniform(.17, .29)
        for dx, dz, q in ((0, 0, 1), (.75, -.12, .72), (-.75, -.12, .70), (.30, .55, .62), (-.38, .48, .55)): ball(b, (x + R * dx, y, max(.02, z - .06) + R * dz), R * q, H_(col), 14)
    P.fuse(b, 'du', C.PM, col, .022, 3)
def bighand(M, s=1.0, col='#D9CFB8'):   # its hand close up, fingers down and forward: long, thin, knobbly
    M = M @ SC(s); b = B(); ball(b, (0, 0, .02), .24, H_(col), 24, (1, .55, 1.05)); [ball(b, (-.18 + .12 * i, -.04, -.12), .080, H_(col), 14) for i in range(4)]; put_(b, 'jhp', M)
    for i in range(4): x = -.18 + .12 * i; k = (.86, 1.0, .96, .78)[i]; b = B(); tube(b, [(x, -.03, -.10), (x * 1.14, -.12, -.10 - .15 * k), (x * 1.26, -.16, -.10 - .27 * k), (x * 1.28, -.19, -.10 - .42 * k), (x * 1.20, -.22, -.10 - .53 * k), (x * 1.10, -.26, -.10 - .66 * k)], [.066, .048, .058, .043, .050, .022], H_(col), 14); put_(b, 'jhf%d' % i, M)
    b = B(); tube(b, [(.17, -.02, .03), (.30, -.08, -.06), (.36, -.14, -.18), (.35, -.19, -.30), (.31, -.23, -.40)], [.074, .062, .064, .050, .024], H_(col), 14); put_(b, 'jht', M); b = B(); tube(b, [(0, .02, .20), (0, .06, .30), (0, .25, 1.5)], [.13, .185, .26], H_('#6E7480'), 20); put_(b, 'jhs', M)
# ---- shared little scenes
def KEYH_(c, md, z=0, **k):   # he dangles the key between finger and thumb in front of us
    def f(t):
        q = W(c, 0, 0, 0, dict(PO['stand'], hR=(.20, -.34, 1.36), fist=.85), md, z=z, **k); key(HM(q, 1, .0, -.01, -.12) @ RY(8 * math.sin(t * 5)), .85, tag=0)
    return f
def SHAKE(t0=.5, a=CK, b=YK, ma='smile', mb='smile', talk=False):   # two hands that really meet, then shake
    def f(t):
        g = V_3((0, .88, .88 + .035 * math.sin(max(0, t - t0 - .1) * 11) * (t > t0 + .1))); u, v = ss(t, .1, .5), ss(t, t0 - .4, t0)
        for c, x, yw, k, md, tk in ((a, -.42, 66, u, ma, talk), (b, .42, -66, v, mb, False)):
            e = loc(g + V_3((.024 if x < 0 else -.024, -.03 if x < 0 else .02, 0)), x, .9, yw, c['sp']['h'], hand=1); W(c, x, .9, yw, dict(PO['stand'], hR=tuple(p + (q - p) * k for p, q in zip((.2, -.08, .9), e)), fist=.75), md, talk=tk)
    return f
def ELU(x, y, yaw, md, c=None, z=1.22, **k):   # Elsie with the umbrella really in her fist
    def f(t): q = W(c or ELSIE, x, y, yaw, dict(PO['stand'], hR=(.27, -.26, z), fist=1), md, **_k(k, t)); h = q['hand'][1]; umb(t, h[0], h[2] + .14, h[1])
    return f
def GIVEU(t):   # he hands it over: his fist lets go when hers has it
    u = ss(t, .0, .45); v = ss(t, .55, .95); q = W(ELSIE, .5, .1, -30, dict(PO['stand'], hR=(.27, -.26, 1.18), fist=.4 + .6 * ss(t, .35, .5)), 'smile'); h = V_3(q['hand'][1]); g = h + V_3((-.16 * (1 - u), -.05 * (1 - u), -.0))
    e = loc(g, -.42, 0, 62, YH, hand=1); YOU(0, -.42, 0, 62, dict(PO['stand'], hR=tuple(p + (r_ - p) * (1 - v) for p, r_ in zip((.2, -.16, .95), e)), fist=1 - .8 * v), 'smile'); umb(t, g.x, g.z + .12, g.y)
YH = Y_[0]['sp']['h']

def key(M, s=1.0, snap=0, tag=1):   # old key: shaft down -z, bow on top
    M = M @ SC(s); b = B(); tube(b, [(.075 * math.cos(q), 0, .16 + .075 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 25)[:-1]], .017, H_('#C99A45'), 9, True); tube(b, [(0, 0, .09), (0, 0, .07), (0, 0, .05)], [.024, .026, .020], H_('#E2BE6A'), 10); tube(b, [(0, 0, .09), (0, 0, -.02 if snap else -.20)], .017, H_('#C99A45'), 9); put_(b, 'ky', M); b = B()
    if snap: M2 = M @ A_(.10 * snap, 0, -.12 * snap) @ RY(50 * snap); tube(b, [(0, 0, -.03), (0, 0, -.20)], .017, H_('#C99A45'), 9)
    else: M2 = M
    box(b, (0, -.012, -.20), (.075, .012, -.16), H_('#C99A45'), 0); box(b, (0, -.012, -.13), (.055, .012, -.095), H_('#C99A45'), 0); put_(b, 'kb', M2)
    if tag: b = B(); tube(b, [(-.07, 0, .14), (-.13, 0, .06)], .005, H_('#8A5E3E'), 6); put_(b, 'str', M); ov(M @ A_(-.15, 0, .0), .055, .055, '#E2BE6A', -.004)
_DN = {-1: (-.05, -.55, -.83), 1: (.05, -.55, -.83)}
PO['floor'] = dict(PO['floor'], hd=_DN, hL=(-.17, -.40, .50), hR=(.17, -.40, .50), fist=.2); PO['sit'] = dict(PO['sit'], hd=_DN, fist=.2)
JS, JC = '#6E7480', '#D9CFB8'   # its sleeve, its skin
def LACEH(t, u=1, c='#4A3A34', sl='#3A66BE', col='#F6F4F8', s=1.0, f=7):   # two hands really tying the right shoe: one pinches the loop, one the end
    w = .016 * math.sin(t * f); v = max(.05, u); shoes(A_(0, 0, .01), s, c, 0); lace(A_(.115 * s, -.07 * s, .15 * s) @ RX(-28), v, .40 * s); pin((.115 * s - .088 * s * max(.35, v) + w, -.12 * s, .160 * s + .010 * math.cos(t * f)), 60, .46 * s, sl, col); pin((.195 * s - w, -.12 * s, .128 * s + .010 * math.cos(t * f + 2)), -60, .46 * s, sl, col, i=-1)
def UNTIE(t, t0=.4, t1=1.0, c='#E9E5E2', sl='#3A66BE', dx=.26, dz=.16):   # one pull and the knot is gone: the end stays in his fingers
    u = ss(t, t0, t1); p = (.195 + dx * u, -.12, .128 + dz * u); shoes(A_(0, 0, .01), 1.0, c, 0); u < .92 and lace(A_(.115, -.07, .15) @ RX(-28), max(.12, 1 - u), .40)
    b = B(); tube(b, [(.13, -.085, .15), (.13 + (p[0] - .13) * .5, -.115, .15 + (p[2] - .15) * .5 - .03 * u), p], .008, H_('#F2EEE6'), 8); u > .3 and tube(b, [(.10, -.085, .15), (.06, -.11, .13), (.03 - .02 * u, -.12, .08)], .008, H_('#F2EEE6'), 8); put_(b, 'unt', Matrix()); pin(p, -62, .46, sl, i=-1)
def clawdrop(t, yr, t0=.35, md='worry', c=None, **k):   # its hand comes down out of the dark and closes on the skull
    q = YOU(yr, 0, 0, 0, 'stand', md, bust=True, blink=0, **k); u = ss(t, 0, t0); M = q['MM'] @ A_(0, 0, .95 * (1 - u)); claw(M); b = B(); tube(b, [(0, .05, .36), (.03, .08, .62), (.10, .16, 1.05), (.22, .3, 2.0)], [.085, .13, .165, .22], H_(JS), 18); put_(b, 'cla', M)
def pickup(t, yr=1, x=0, y=.4):   # bends down, both arms under him, lifts
    u = ss(t, .15, .95); jan(x, y, 0, mix(dict(PO['stand'], lean=.85, nod=-.2, hL=(-.27, -.60, .34), hR=(.27, -.60, .34), pel=(0, .16, -.10)), dict(PO['stand'], **armsout(.27, .93)), u), bear_=0); lay(yr, (x + .02, y - .62 - .14 * (1 - u), .34 + 1.20 * u), (.97, 0, .16 * u + .04), (-.15, -.55, .85), LIMP, 'sleep')
def carried2(c, mid, t, md='smile', s_up=(.80, -.10, .52), **k): return lay(c, mid, s_up, (-.25, -.75, .55), dict(LIMP, hL=(-.10, -.26, 1.1), hR=(.12, -.22, 1.2), fL=(-.09, -.42, .30), fR=(.09, -.38, .22)), md, **k)
def tburst(t, t0=.35, yr=2):   # the wall swells, cracks and goes; the tiger lands in front of us
    q = t - t0; smash(t, t0, yr, body=0)
    if q < 0: k = ss(t, 0, t0); cracks(A_(0, -.63, 1.15), .35 + .65 * k, 12, 1.25, '#5A4A30', .022); return
    bits(t, 54, (0, -1.0, 1.2), 6.2, ('#D9C46A', '#E9DDB0', '#8A6A4A', '#F0E6C8'), 11, .16, t0, name='bt2'); burst(A_(0, -1.3, 1.25), t, t0, 1.35); dust(t, (0, -1.1, .15), 11, t0 + .04, 2.1, '#EFE6C2', 1.35, 5)
    u = min(1, (q + .06) / .34); land = max(0, 1 - abs(q - .36) / .10); tiger(A_(0, .7 - 1.9 * u - .30 * min(1, max(0, q - .34)), .62 * math.sin(math.pi * min(1, u)) - .05 * land) @ RZ(-7) @ RX(-20 * math.cos(math.pi * u) * (u < 1)) @ SC(1.12), t, 'angry', walk_=1 if q > .5 else 0, jaw=.35 + .6 * ss(q, .15, .4))
def HANDS(a, b, g, ax=(0, 0, 0), bx_=(0, 0, 0), pa=None, pb=None, ma='flat', mb='flat', ha='hL', hb='hR', ja=0, **k):   # two people hold hands at g. a, b = cast entries, ax = (x, y, yaw)
    for c, (x, y, yw), p, m, h in ((a, ax, pa, ma, ha), (b, bx_, pb, mb, hb)):
        H = JANSP['h'] * .945 if c == 'J' else c['sp']['h']; e = loc(g, x, y, yw, H, hand=-1 if h == 'hL' else 1); q = dict(p or PO['stand'], **{h: e}, **{'fistL' if h == 'hL' else 'fistR': .8})
        jan(x, y, yw, q, bear_=0) if c == 'J' else W(c, x, y, yw, q, m)
def sweepb(c, i=1, j=-1, s=1.0):   # a broom that passes through both fists; i = upper hand
    a, b_ = V_3(c['hand'][i]), V_3(c['hand'][j]); d = (a - b_).normalized(); d = d if d.z > .35 else V_3((d.x, d.y, .35)).normalized(); o = b_ - d * (b_.z - .03) / d.z; broomh(Matrix.Translation(o) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(), s)
def KEYDOWN(t, t0=.3, t1=.6, sl='#F2EEE6'):   # he turns the key in a lock in the floor
    u = ss(t, t0, t1); b = B(); K.lathe(b, [(0, 0), (.19, 0), (.19, .018), (0, .018)], H_('#E2BE6A'), 30, (0, 0, 0)); put_(b, 'flp', Matrix()); ov(A_(0, -.10, .022) @ RX(-90), .02, .02, '#2A1A1A'); w = .07 * (1 - ss(t, 0, t0 * .8)); M = A_(0, 0, .13 + w) @ RZ(90 * u - 40); key(M, 1.15, tag=0); grab(A_(0, -.02, .345 + w) @ RY(-150 + 26 * u), .92, sl, L=1.4)
def PENH(x, z, y=-.16, sl='#8E3B4A'): pen(A_(x, y, z), .9); pin((x + .045, y - .01, z + .115), -28, .60, sl, i=-1, L=1.6)

_burst0 = burst
def burst(M, t, t0=0, r=.9, *a, **k):   # remembers where on screen the blow lands, so the picture can shake and flash from there
    p = M.translation; c = C.cam; d = p - Vector((c['x'] - C.fwd.x * c['d'], c['y'] - C.fwd.y * c['d'], c['z'] + c['up'])); z = max(.3, d.dot(C.fwd)); F_ = 720 * c['d'] / c['H']; x = d.dot(Vector((C.fwd.y, -C.fwd.x, 0)))
    if t < t0 + .5: C.HP[round(t0, 2)] = (round(.5 + F_ * x / z / 1280, 3), round(.5 - F_ * d.z / z / 720, 3))
    if abs(t - getattr(C, 'dt', -9)) < 1e-6 and t >= t0 and warp.big(*C.shot) is not None: t = t0 + (C.rt - warp.unwarp(t0, *C.shot)) * 1.7   # the star is a flash of real time, it must not hang there through the slow motion
    return _burst0(M, t, t0, r, *a, **k)
# ---- from the sheets, 28 Dec
def carried(t, x=0, y=0, yr=1, mood='sleep', wk=1, **k):
    b = .016 * math.sin(t * 6) * wk; c = jan(x, y, 0, dict(walk(t * .8, 1.2, .3) if wk else PO['stand'], **armsout(.27, .93)), **dict(dict(bear_=0, key_=0), **k)); lay(yr, (x + .02, y - .62, 1.54 + b), (.97, 0, .16), (-.15, -.55, .85), dict(LIMP, fL=(-.06, -.30, .24), fR=(.07, -.30, .20)), mood); return c
def JREACH(L=None, R=None, x=0, y=0, yaw=0, pose='stand', **k):   # its closed hands arrive exactly at two points of the scene
    H = JANSP['h'] * .945; p = dict(PO[pose] if isinstance(pose, str) else pose)
    if L: p.update(hL=loc(L, x, y, yaw, H, hand=-1), fistL=.9)
    if R: p.update(hR=loc(R, x, y, yaw, H, hand=1), fistR=.9)
    return jan(x, y, yaw, p, **k)
def FRAMEHOLD(t, a, x=-.72, y=1.02, yaw=128, **k):   # it holds the picture by its lower corner and its near side and turns it straight
    M = A_(.1, 1.7, 1.75) @ RY(a); JREACH(M @ V_3((.10, -.07, -.345)), M @ V_3((-.455, -.07, .06)), x, y, yaw, bear_=0, **k)
def SHOEOFF(t, yr=1):   # both hands on the shoes, one pull, and he is in his socks
    c = dict(Y_[yr]); c['sp'] = dict(c['sp'], shoe='#D8483C'); q = W(c, 0, .35, 0, 'sit', 'sleep'); u = ss(t, .35, .75); f = PO['sit']; w = .012 * math.sin(t * 26) * (t < .4); g = .35 + f['fL'][1]
    M = A_(w, g - .02 - .34 * u, .01 + .16 * u) @ RX(-14 * u); shoes(M, 1.0, knot=0); [grab(M @ A_(.118 * i, -.10, .10) @ RY(58 * i) @ RX(160), .62, JS, JC, 3.6, i) for i in (-1, 1)]
def wpunch(x, y, z=1.36, s=1.25): d = max(0, 1.45 - y); palm(A_(x + .30 * d, y, z - .62 * d) @ RX(-52), s, curl=1, sleeve='#3A66BE', L=1.4)   # his fist goes away from us, into the wall
def BEARGIVE(t):   # it bends down and holds the bear out on both hands
    u = ss(t, .1, .9); B0 = V_3((.24, -.12, 1.05 + .42 * u)); s_ = V_3((.67, .74, 0)) * .15; JREACH(B0 + s_ * -1 + V_3((0, 0, .02)), B0 + s_ + V_3((0, 0, .02)), -.55, .5, 48, dict(PO['stand'], lean=.2 + .22 * u, nod=.3 * u), bear_=0); bear(A_(*B0) @ RZ(30), 1.25)
def PATCHW(t):   # it wipes the hole in the wall shut, the hand goes with the shrinking hole
    u = ss(t, .3, 1.6); patch(A_(.45, 1.74, .22), 1 - .9 * u, 1.15); JREACH(None, (.45 + .10 * math.cos(t * 7), 1.60, 1.45 + .16 * (1 - u) * math.sin(t * 7)), -.45, 1.0, 128, 'stand')
# ---- its walk: long arms swing from the shoulder on an arc (the old hand path came too near the shoulder, so both elbows flared out every stride)
def swing(p, r=.527):
    ln = p.get('lean', 0); pl = p.get('pel', (0, 0, 0)); sy = pl[1] - .422 * math.sin(ln); sz = .95 + pl[2] + .422 * math.cos(ln); q = dict(p, eL=(-.25, 1, -.1), eR=(.25, 1, -.1))
    for h, i in (('hL', -1), ('hR', 1)): a = math.asin(max(-.8, min(.8, (p[h][1] + .04) / r))); q[h] = (.205 * i, sy + r * math.sin(a), sz - r * math.cos(a))
    return q
def jrun(t): return dict(swing(dict(walk(t * .85, .62, .42), lean=.18)), fist=.6)
_jan3 = jan
def jan(x=0, y=0, yaw=0, pose='stand', **k): return _jan3(x, y, yaw, swing(walk(C.t * .7, 1.2, .30)) if isinstance(pose, str) and pose == 'walk' else pose, **k)
for c_ in CAST.values(): c_['badge'] = 0   # no score badges
