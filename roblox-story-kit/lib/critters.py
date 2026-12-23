"""Hamster Guv'nor cast + props. Import after kit. ham = Cockney mafia hamster (flat cap, gold chain, cheek pouches).
cat = grey tabby (big, seen through cage bars). hand = giant kid hand. ball = plastic hamster ball.
Face looks 'ham' and 'cat' live in face.html. Rigs are dicts with root/hips/neck so film.close() works."""
from kit import *
R = math.radians

fur = mat('hamfur', '#e39a45', .75, bump=.35, bscale=140); cream = mat('hamcream', '#fff0d8', .8, bump=.25, bscale=140)
pink = mat('hampink', '#f09aa6', .55); tweed = mat('tweed', '#4a4640', .9, bump=.6, bscale=220); tweedD = mat('tweedD', '#2c2a26', .9, bump=.4, bscale=220)
goldm = mat('hgold', '#ffc23a', .2, 1)


def hamster(name='ham'):
    r = empty(name); J = dict(root=r); J['hips'] = h = empty(name+'_hips', (0, 0, .78), r)
    rbox(name+'_body', (1.9, 1.62, 1.42), fur, (0, 0, 0), h, .55, seg=5)
    rbox(name+'_belly', (1.2, .34, 1.0), cream, (0, -.68, -.1), h, .3, seg=4)
    J['neck'] = n = empty(name+'_neck', (0, -.05, .5), h); J['headobj'], J['face'] = head(name+'Head', '#e39a45', n)
    for s, k in ((-1, 'R'), (1, 'L')):
        e = rbox(f'{name}_ear{k}', (.46, .2, .5), fur, (s*.56, .12, 1.36), n, .2, (0, R(s*-18), 0))
        rbox(f'{name}_earin{k}', (.28, .06, .3), pink, (0, -.09, -.02), e, .1)
        c = J['ck'+k] = empty(f'{name}_ck{k}', (s*.62, -.28, .38), n); rbox(f'{name}_cheek{k}', (.6, .66, .58), fur, (s*.06, 0, 0), c, .28, seg=5)
        a = J['sh'+k] = empty(f'{name}_sh{k}', (s*.98, -.42, .25), h); rbox(f'{name}_arm{k}', (.4, .4, .82), fur, (0, 0, -.3), a, .19)
        rbox(f'{name}_paw{k}', (.36, .38, .24), pink, (0, -.02, -.74), a, .11)
        J['ft'+k] = f = empty(f'{name}_ft{k}', (s*.52, -.22, .12), r); rbox(f'{name}_foot{k}', (.48, .62, .24), pink, (0, -.1, 0), f, .11)
    rbox(name+'_tail', (.22, .3, .2), pink, (0, .82, -.4), h, .09)
    # flat cap: crown + brim, a little to one side
    J['cap'] = cp = empty(name+'_cap', (0, .04, 1.3), n); cp.rotation_euler = (R(-6), R(-8), 0)
    c = cyl(name+'_capc', .86, .8, .3, tweed, (0, .05, .08), cp, seg=40); c.scale = (1, 1.04, 1)
    rbox(name+'_capbrim', (1.12, .62, .08), tweedD, (0, -.68, -.04), cp, .04, (R(-12), 0, 0)); cyl(name+'_capbtn', .1, .09, .06, tweedD, (0, 0, .25), cp)
    # gold chain + coin pendant
    tube(name+'_chain', [(math.cos(a)*.82, math.sin(a)*.72-.06, .04-.08*max(0, -math.sin(a))) for a in [i/14*2*math.pi for i in range(14)]], .055, goldm, n, True)
    cyl(name+'_coin', .2, .2, .06, goldm, (0, -.86, -.12), n, (R(80), 0, 0), 24, 0)
    return J


def hpose(J, t=0, lean=0, yaw=0, pitch=0, roll=0, armR=0, armL=0, sprR=0, sprL=0, cheek=0, squash=0, turn=None, breathe=1):
    """degrees. lean + = forward. pitch - = looks up. arm + raises forward, spr + spreads out. cheek 0..1 stuffs the pouches. squash + flattens"""
    b = math.sin(t*3.3)*.025*breathe; h = J['hips']; h.rotation_euler = (R(lean), R(roll*.3), 0); h.scale = (1+squash*.3+b, 1+squash*.2, 1-squash*.4-b)
    J['neck'].rotation_euler = (R(pitch), R(roll), R(yaw))
    for k, a, s in (('R', armR, sprR), ('L', armL, sprL)): J['sh'+k].rotation_euler = (R(a), R((1 if k == 'R' else -1)*s), 0)
    for k, sg in (('R', -1), ('L', 1)): c = J['ck'+k]; c.scale = [1+1.25*cheek]*3; c.location = (sg*(.62+.32*cheek), -.28-.12*cheek, .38-.06*cheek)


# ---- cat (grey tabby). Built at hamster scale x1, put it in with root.scale
cfur = mat('catfur', '#8a8d96', .8, bump=.4, bscale=90); cfurD = mat('catfurD', '#5a5c66', .8, bump=.4, bscale=90); cwhite = mat('catwhite', '#eef0f2', .8)


def cat(name='cat'):
    r = empty(name); J = dict(root=r); J['hips'] = h = empty(name+'_hips', (0, 0, 1.4), r)
    rbox(name+'_body', (1.7, 3.2, 1.5), cfur, (0, .9, 0), h, .55, seg=4)
    for i in range(3): rbox(f'{name}_str{i}', (1.74, .26, 1.0), cfurD, (0, .3+i*.7, .3), h, .1)
    J['neck'] = n = empty(name+'_neck', (0, -.75, .55), h); J['headobj'], J['face'] = head(name+'Head', '#8a8d96', n)
    for s in (-1, 1):
        cyl(f'{name}_ear{s}', .46, .02, .8, cfur, (s*.5, .1, 1.45), n, (R(-6), R(s*14), R(45)), 4, 0)
        cyl(f'{name}_earin{s}', .22, .02, .5, pink, (s*.5, -.04, 1.4), n, (R(-6), R(s*14), R(45)), 4, 0)
        rbox(f'{name}_tig{s}', (.16, .05, .5), cfurD, (s*.25, -.66, 1.18), n, .03)
    for s, k in ((-1, 'R'), (1, 'L')):
        a = J['sh'+k] = empty(f'{name}_sh{k}', (s*.55, -.45, -.1), h); rbox(f'{name}_leg{k}', (.5, .5, 1.3), cfur, (0, 0, -.55), a, .22)
        rbox(f'{name}_paw{k}', (.6, .7, .32), cwhite, (0, -.1, -1.18), a, .15)
    tube(name+'_tail', [(0, 2.4, .2), (.4, 3.2, .8), (.2, 3.6, 1.8), (-.3, 3.5, 2.4)], .2, cfur, h)
    return J


skin = mat('kidskin', '#f2c39d', .5, sss=.15); pj = mat('pj', '#3d6fd0', .85, bump=.4, bscale=40); pjS = mat('pjS', '#f6f2e8', .85)


def kidhand(name='hand'):
    """giant kid hand pointing down (-Z), palm facing -Y. Root = wrist"""
    r = empty(name); rbox(name+'_palm', (3.0, 1.1, 3.2), skin, (0, 0, -1.7), r, .5)
    for i, x in enumerate((-1.1, -.37, .37, 1.1)): rbox(f'{name}_f{i}', (.66, .78, 2.3-.25*abs(x)), skin, (x, -.05, -4.3+.15*abs(x)), r, .32)
    rbox(name+'_thumb', (.72, .8, 1.9), skin, (-1.75, -.35, -2.3), r, .34, (0, R(-28), 0))
    cyl(name+'_sleeve', 1.9, 1.8, 6, pj, (0, 0, 3), r); [cyl(f'{name}_band{i}', 1.92, 1.92, .4, pjS, (0, 0, 1+i*1.6), r) for i in range(3)]
    return r


clear = mat('ballplastic', '#8fd0ff', .04); b_ = bsdf(clear); b_.inputs['Transmission Weight'].default_value = .92; b_.inputs['IOR'].default_value = 1.2; b_.inputs['Alpha'].default_value = .55
clear.surface_render_method = 'BLENDED' if hasattr(clear, 'surface_render_method') else None; ringm = mat('ballring', '#2a8fe0', .35)


def ball(name='ball', rad=1.7):
    r = empty(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=rad); s = from_bm(name+'_shell', bm, clear, (0, 0, 0), r)
    tube(name+'_ring', [(math.cos(a)*rad*1.01, 0, math.sin(a)*rad*1.01) for a in [i/24*2*math.pi for i in range(24)]], .1, ringm, r, True)
    for k in range(6): a = k/6*2*math.pi; rbox(f'{name}_vent{k}', (.5, .06, .12), ringm, (math.cos(a)*rad*.7, -rad*.7, math.sin(a)*rad*.7), r, .03, (0, -a, 0))
    return r
