"""EP1. blender -b -P scene.py -- still t1,t2 [pct] | render f0 f1 [pct]. One function per shot, in the order of tl.CUTS; each starts from a clean stage."""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H+'/../lib']
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *; from cast import *; import roof; from squad import *; from props import *; from film import *; import film, tl
from tl import CUTS, FPS, HIT1, HIT2
he, vi, ca, do, sn = hero, vil, capt, doc, sni; ALL = [he, vi, ca, do, sn]; HAIR = [hhair, vhair, capthair, dochair, snihair]; hat.parent = he['neck']
HITS = [(HIT1, 2.1, 0, 1, 90, 20, 22, .9), (16.85, 5, 0, .75, 60, 14, 0, .6), (21.85, 1.4, 0, .5, 30, 0, 0, 0), (HIT2, 3.1, 0, 1, 110, 34, 0, 1), (47.6, -.9, 0, .4, 60, 0, 0, 0)]; BOLTS = [(5.95, -5.3, 2.5), (18.4, 5.3, -2.9)]
for o in bpy.data.objects:
    if o.name.startswith('ring'): o.hide_render = True
sin, cos = math.sin, math.cos
lin_ = lambda t, a, b, x, y: x+(y-x)*max(0, min(1, (t-a)/(b-a)))
L3 = lambda a, b, k: tuple(x+(y-x)*k for x, y in zip(a, b))


def reset(t):
    for i, c in enumerate(ALL): put(c, i*5, 70); pose(c, t=t+i)
    for i, h in enumerate(HAIR): hair(h, .05*sin(t*2.3+i), .04*sin(t*1.7+i))
    for o in PROPS+[s[0] for s in splat]: o.scale = [HIDE]*3
    capes(t, [hcape, vcape]); burst(t, HITS); strike(t, BOLTS); board.scale = [HIDE]*3; gun.scale = [HIDE]*3; flame.scale = [1]*3; pigH.scale = pig2H.scale = [1]*3
    emb.scale = [1 if t >= 9.5 else HIDE]*3; emb.location.y = -.512
    if t >= 12: painted(-3.4, 3.4)


def painted(a, b): line.location = (-1.5, (a+b)/2, .015); line.scale = (1, max(b-a, .001), 1)
def show(o, x, y, z=0, s=1, r=(0, 0, 0)): o.location = (x, y, z); o.scale = [s]*3; rot(o, *r)
def home(**k): put(he, -5, 0, 90); pose(he, **k)


def coin_at(p, spin, back=False, s=1):
    """coin at p with HEADS (or TAILS) towards the camera, turned by spin degrees"""
    q = (Vector(cam.location)-Vector(p)).to_track_quat('-Y', 'Z') @ Matrix.Rotation(R(spin+(180 if back else 0)), 3, 'X').to_quaternion()
    if back: q = q @ Matrix.Rotation(R(180), 3, 'Y').to_quaternion() @ Matrix.Rotation(R(180), 3, 'Z').to_quaternion() @ Matrix.Rotation(R(180), 3, 'Z').to_quaternion()
    coin.location = p; coin.rotation_euler = q.to_euler(); coin.scale = [s]*3


# ---- 1 piano
def patients(t, up): put(he, -2, 0, 8); pose(he, neck=(up, 0, -8), t=t); put(do, 2.1, 0, -8); board.scale = [1]*3; pose(do, neck=(14, 0, 10), shL=(24, 0, -34), elL=66, shR=(40, 0, 34), elR=68+6*sin(t*16), t=t)
def s01(t): patients(t, kf(t, (.5, -4), (.85, -38))); show(piano, 2.1, 0, lin_(t, 0, 1.15, 12.2, 8.6), 1, (9*sin(t*2), 8-10*t, 0)); wide((.1, -8.2, .75), (.15, 0, lin_(t, 0, 1.15, 6.6, 6.1)), 22, 1.5); lit((0, 0, 0), 0, k=1500, r=700)
def s02(t): patients(t, -38); pose(do, neck=(kf(t, (1.2, 10), (1.45, -3)), 5, kf(t, (1.2, 10), (1.45, 0))), shL=(14, 0, -30), elL=60, shR=20, elR=60, t=t); d = lin_(t, 1.3, 2.1, 0, 1); close(do, lin_(t, 1.15, 2.1, 16, 8), -2, 5.9, -.25, k=900-760*d, r=500-200*d)
def wreck(t): show(piano, 2.1, 0, max(0, spring(t, HIT1, .4, 3, 6)), 1, (spring(t, HIT1, 5, 2.6, 5), 5+spring(t, HIT1, 5, 2.2, 5), -4))
def s03(t):
    f = HIT1-t; patients(t, kf(t, (2.35, -34), (2.7, 4))); wide((.5, -10, 2.7), (.5, 0, 3.3), 23, 1.2); lit((0, 0, 0), 0, k=1500, r=700); shake(t, HIT1)
    if f > 0: show(piano, 2.1, 0, 46*f+60*f*f, 1, (6, 4, 0))
    else: put(do, 0, 70); wreck(t); b = kf(t, (HIT1, 0), (HIT1+.1, 1), (HIT1+.7, 0)); hair(hhair, -1.0*b, 0, .5*b); pose(he, neck=(kf(t, (2.35, -34), (2.6, 0)), 0, kf(t, (2.7, 0), (2.95, 30))), hips=(0, -5*b, 0), t=t)
def s04(t):
    put(he, -2, 0, 8); pose(he, neck=(0, 0, kf(t, (3.35, 30), (3.5, 0))), t=t); hair(hhair, spring(t, 3.45, .3)); wreck(t); up = kf(t, (3.85, 0), (3.98, 1.1), (4.08, 1)); show(thumb, .95, 1.2, 1.5+2.5*up, 1 if up > 0 else HIDE, (0, -6+spring(t, 3.95, 9), 0))
    wide((lin_(t, 3.35, 4.8, -.75, -.6), -10.0, 4.3), (-.62, 0, 4.0), 36, .5, 0, face_at(he)); lit((-1, 0, 0), 0, k=1100)
# ---- 2 bad luck
def s05(t): z = kf(t, (5.0, 0), (5.2, 1)); home(shR=12, shL=12, t=t); n = kf(t, (5.95, 0), (6.05, 1), (6.6, 0)); hair(hhair, -.7*n); close(he, 5, 0, lin_(t, 4.8, 6.85, 8.0, 7.4), -.55, 36, .4, side=.55)
def shuffle(t, t0, d=.32): return ease((t-t0)/d), abs(sin((t-t0)/d*math.pi*2))*(t0 < t < t0+d)
def s06(t):
    a, l1 = shuffle(t, 7.42); b, l2 = shuffle(t, 7.95); put(he, 0, 0, 0); pose(he, neck=(0, 0, kf(t, (7.25, 0), (7.4, -18), (7.7, -18), (7.9, 18), (8.2, 16), (8.35, 0))), t=t)
    put(ca, -2.75-1.9*a, .3, 25, .12*l1); pose(ca, hips=(0, -10*l1, 0), shR=(8, 14*l1, 0), shL=(8+60*l1, -20*l1, 0), neck=(0, 0, 30-10*a), lgR=(0, 22*l1, 0), lgL=(0, -14*l1, 0), t=t)
    put(sn, 2.75+1.9*b, .3, -25, .12*l2); pose(sn, hips=(0, 10*l2, 0), shL=(8, -14*l2, 0), shR=(8+60*l2, 20*l2, 0), neck=(0, 0, -30+10*b), lgL=(0, -22*l2, 0), lgR=(0, 14*l2, 0), t=t)
    wide((0, -11.2, 4.6), (0, 0, 3.75), lin_(t, 6.85, 8.55, 28, 30), .8, 0, (0, -.6, 4.6)); lit((0, 0, 0), 0, k=1500, r=700)
# ---- 3 number and rule
def s07(t):
    k = kf(t, (9.46, 0), (9.6, 1)); home(neck=(kf(t, (9.62, 0), (9.76, 26)), 0, 0), hips=spring(t, 9.6, -9, 3, 6), t=t); hair(hhair, 0, spring(t, 9.6, .35)); emb.location.y = -.512-3*(1-k); s = 1+spring(t, 9.6, .35, 4, 7); emb.scale = [s if t >= 9.46 else HIDE]*3
    wide((1.6, -.9, 4.5), (-5, 0, 4.05), 46, .3, 0, (-4.4, 0, 3.8)); lit((-5, 0, 0), 90)
def s08(t):
    home(neck=(6, 0, kf(t, (10, 22), (11, -12))), t=t); y = lin_(t, 10, 11.0, -4.4, -1.9); painted(-5, y); m = t < 11.0; p = kf(t, (11.08, 0), (11.26, 1), (11.36, .93)); j = kf(t, (11.3, 0), (11.4, 1), (11.5, 0), (11.6, 1), (11.75, 0))
    put(ca, 1.1, y+.5, -90, .06*abs(sin(t*18))*m); pose(ca, hips=(8-4*p, 0, 0), neck=(6-8*p, 0, 0), shR=(48, 0, 26), elR=30, shL=(10+78*p+7*j, 0, -6*p), elL=20-16*p, lgR=(0, 12*sin(t*18)*m, 0), lgL=(0, 12*sin(t*18)*m, 0), t=t)
    show(roller, -1.5, y, 0); stretch(pole, (-1.4, y, .25), hand(ca, 'R')); pole.scale.z *= 1.25; wide((-10.2, -3.4, 6.3), (-.2, -1.5, 2.5), 36, .6, 0, (1, -1.4, 5)); lit((1.1, -1, 0), -90, -1, k=1300)
# ---- 4 cake
def cakex(t): return kf(t, (13.62, .9), (14.0, -.5), (14.15, -.6), (14.5, -1.9), (14.62, -1.95), (14.95, -3.2))
def party(): hat.scale = [1]*3; hat.location = (-.1, -.05, HH+.42); hat.rotation_euler = (0, R(-8), 0)
def s09(t): party(); home(neck=(-3, 5*sin(t*4), 0), hips=(0, 0, 3*sin(t*4)), shR=(34, 0, 25), shL=(34, 0, -25), elR=82, elL=82, t=t); hat.scale = [1+spring(t, 12.4, .25)]*3; close(he, -16, 3, lin_(t, 12.35, 13.6, 7.6, 7.1), -.75)
def s10(t): party(); home(neck=14, t=t); x = cakex(t); show(cake, x, 0); show(broom, x+.95, 0, .04*sin(t*20)); rot(broom, 0, 0, 3*sin(t*9)); rot(cake, 0, 5*sin(t*14)*(t < 14.95), 0); flame.scale = (1, 1, 1+.2*sin(t*31)); wide((x*.6-.9, -5.6, 1.8), (x*.75-.35, 0, 1.0), 34, .5, 0, (x, -.5, .6)); lit((-2, 0, -2.4), 0, k=900)
def s11(t): party(); d = kf(t, (15.25, 0), (15.55, 1)); home(neck=(16+12*d, 0, 0), hips=5*d, shR=(34-26*d, 0, 20-20*d), shL=(34-26*d, 0, -20+20*d), elR=82-66*d, elL=82-66*d, t=t); show(cake, -3.2, 0); flame.scale = [max(HIDE, (1-d)*(1+.15*sin(t*40)))]*3; wide((1.2, -2.0, 1.9), (-4.6, 0, 2.75), 33, .4, 0, (-4.4, 0, 4.2)); lit((-5, 0, 0), 90, h=3.2, k=800)
# ---- 5 Lord Fortune
def s12(t):
    z = kf(t, (15.75, 15), (16.45, 10.5)) if t < 16.45 else max(0, 10.5*(1-((t-16.45)/.4)**1.6)) if t < 16.85 else 0; c = kf(t, (16.8, 0), (16.87, 1), (17.1, .85), (17.35, .15)); air = t < 16.85
    put(vi, 5, 0, -90, z); pose(vi, hips=20*c-(6 if air else 0), neck=(-14*c+(10 if air else 0), 0, 0), dz=-.55*c, lgR=38*c+(10 if air else 0), lgL=-38*c-(14 if air else 0), shR=(20-30*c, 24+30*c, 0), shL=(20+20*c, -24-10*c, 0), elR=20, elL=30*c+10, t=t); vcape.data.shape_keys.key_blocks['a'].value = 1.2 if air else .4; hair(vhair, 0, 0, .6 if air else spring(t, 16.85, -.5))
    wide((-1.6, -2.6, 1.1), (5, 0, max(3.4, min(z+2.8, 8.2))), 26, 1); shake(t, 16.85, .2); lit((5, 0, 0), -90, k=1300, r=800)
def s13(t): n = kf(t, (18.4, 0), (18.5, 1), (19.1, 0)); put(vi, 5, 0, -90); pose(vi, hips=(-4, 0, 4*sin(t*1.6)), neck=(-2, kf(t, (17.35, -6), (18.2, 5)), kf(t, (18.5, 0), (18.65, 14), (18.95, 14), (19.1, 0))), shR=(34, 0, 18), elR=96, shL=(34, 0, -18), elL=96, t=t); hair(vhair, -.5*n); close(vi, 6, -5, lin_(t, 17.35, 19.35, 9.2, 8.4), -.9, 36, .4, side=.75, r=800)
# ---- 6 the squad fails
def s14(t): x = lin_(t, 19.35, 20.75, -4, 2.2); put(ca, x, 0, 90); w = kf(t, (19.7, 0), (20.3, 1)); run(ca, t*5.6, 44, shR=(-40-40*w, 20, 0), elR=100); close(ca, 24, -7, lin_(t, 19.35, 20.75, 9, 7.6), -1.3, 34, .5); shake(t, 19.35, .05, .1)
def s15(t): k = lin_(t, 20.72, 20.98, 0, 1); s = lin_(t, 21.02, 21.25, 0, 1); q = kf(t, (20.95, 0), (20.99, 1)); put(ca, 1.75-1.3*(1-k)+2.6*s*s, 0, 90, .95*(1-k)+.06); pose(ca, lgR=10*(1-k)+16*s, lgL=-30, t=t); show(grape, 2.62+1.6*s*s, -.62, .3*(1-.7*q)); grape.scale = (1.5*(1+.6*q), 1.5*(1+.6*q), 1.5*(1-.7*q)); grape.rotation_euler.z = -1; wide((2.5, -3.9, .8), (2.45, 0, .6), 34, .4, 0, (2.6, -.9, .3)); lit((2.6, 0, -3), 0, k=900)
def down(t, s=0): tumble(ca, 1.4, 0, .62+max(0, spring(t, 21.85, .3, 3, 7)), 90, -90); pose(ca, shR=(6, 62, 0), shL=(6, -62, 0), elR=4, elL=4, lgR=(0, 14, 0), lgL=(0, -14, 0), neck=(0, 5*sin(t*5), 0))
def s16(t):
    u = lin_(t, 21.2, 21.85, 0, 1); put(vi, 5.5, 0, -90); pose(vi, hips=-3, neck=(kf(t, (21.2, -14), (21.5, -20), (21.85, 16)), 0, 0), shR=(34, 0, 18), elR=96, shL=(34, 0, -18), elL=96, t=t); wide((3.2, -10, 2.9), (3.1, 0, 3.2), 25, 1); lit((3, 0, 0), 0, k=1400, r=700)
    if u < 1: tumble(ca, 2.6-1.2*u, 0, 3.2+10.5*u*(1-u)-2.58*u, 90, -450*u); pose(ca, shR=(150, 0, 0), shL=(120, 0, 0), elR=20, elL=30, lgR=50, lgL=-20)
    else: down(t); shake(t, 21.85, .14)
def s17(t): k = spring(t, 22.6, 16, 2.4, 6); put(sn, -4, 3.5, 60); gun.scale = [1]*3; pose(sn, hips=(6-k, 0, 14), neck=(6-k*.5, -8, -14), shR=(66+k*1.4, 0, 10), elR=14, shL=(60+k, 0, -40), elL=20, t=t); hair(snihair, 0, spring(t, 22.6, .3)); close(sn, -30, -3, 7.6, -.75, 40, .5, side=-.35)
def s18(t):
    h = t >= 22.98; p, pd = (pig2, pig2H) if h else (pig, pigH); y = kf(t, (22.8, 0), (22.88, 35), (22.98, 35)) if not h else kf(t, (22.98, 35), (23.2, 35), (23.42, 0)); show(p, -2, 10.6, 2.24, 1+(spring(t, 22.98, .25, 4, 7) if h else 0), (0, spring(t, 22.98, 14, 3, 6), 0)); v = 3*sin(t*60)*(t > 23.42); rot(pd, 0, v, y+v)
    a = t-22.98
    if 0 < a < .7:
        for o, d in splat: o.location = Vector((-2, 10.2, 3.5))+d*a+Vector((0, 0, -9*a*a)); o.scale = [1]*3
    wide((-2, lin_(t, 22.8, 23.75, 4.9, 5.6), 3.8), (-2, 10.6, 3.35), 40, .5, 0, (-2, 10.2, 3.6)); lit((-2, 10.6, -1.9), 0, k=700)
# ---- 7 the coin
def s19(t):
    put(vi, 5, 0, -90); f = kf(t, (24.8, 0), (24.9, -1), (24.98, 1), (25.3, .2)); pose(vi, hips=(3, 0, 0), neck=(kf(t, (24.0, 0), (24.6, 5), (24.95, 0), (25.1, -16)), kf(t, (23.75, -5), (24.5, 5)), 0), shR=(44+10*f, 0, 24), elR=88+14*f, shL=10, t=t); h = hand(vi, 'R'); a = t-24.97
    close(vi, -16, -4, lin_(t, 23.75, 25.35, 7.4, 6.6), -.7, 42, .5); coin_at(h+Vector((-.2, 0, .55+(9*a-4*a*a if a > 0 else 0))), a*1500 if a > 0 else 20*sin(t*3), s=.75)
def palm(t, t0, tails):
    """macro: the coin drops into his hand"""
    put(vi, 5 if not tails else 3.0, 0, -90); pose(vi, hips=3, neck=14, shR=(44, 0, 24), elR=58+spring(t, t0, -10, 3, 6), t=t); h = hand(vi, 'R')+Vector((0, 0, .72)); z = lin_(t, t0-1.2, t0+.5, 0, 1)
    wide(h+Vector((-3.5, -.9, 1.5+.1*z)), h+Vector((.1, 0, .12)), 48+8*z, .25, 0, h); f = max(0, t0-t); coin_at(h+Vector((-.15, 0, 2.0*f+4*f*f)), f*(900 if not tails else 1300), tails, .95+spring(t, t0, .12, 4, 8)); lit((3.4, 0, 0), -90, k=800)
def s20(t): palm(t, 26.2, False)
def s21(t): put(vi, 5, 0, -90); pose(vi, hips=6, neck=(-2+5*abs(sin((t-27.3)*14))*(t > 27.3), -6, 0), t=t); close(vi, 2, -5, lin_(t, 26.9, 27.85, 5.4, 4.6), .0, 50, roll=3)
# ---- 8 crossing the line
def s22(t): down(t); tumble(sn, .9, -3.4, .56, 60, -90); pose(sn, shR=(6, 50, 0), shL=(6, -70, 0), lgR=(0, 12, 0), lgL=(0, -8, 0)); hop = abs(sin(t*9))*.12; show(pig2, 1.1, -3.3, 1.08+hop, .95, (0, 0, 20)); rot(pig2H, 14*max(0, sin(t*9)), 0, 0); k = (t-27.85)/1.35; wide((-3.8+1.2*k, -8.6, 5.8), (.4+.3*k, -1.8, .9), 34, 1); lit((.5, -2, -2.5), -10, k=1400, r=600)
def stroll(c, x0, x, d, **k): run(c, abs(x-x0)/1.75, 26, **{**dict(lean=4, elR=20, elL=20), **k})
def s23(t): x = lin_(t, 29.2, 30.3, -3.9, -.9); put(he, x, 0, 90); stroll(he, -5.9, x, 1); wide((-.9, -4.9, .8), (-1.5, 0, .95), 30, .5, 0, (-1.4, -.6, .4)); lit((-1.5, 0, -2.6), 0, k=900)
# ---- 9-12 nose to nose
def s24(t): p = kf(t, (31.3, 0), (31.5, 1), (31.6, .92)); put(he, .5, 0, 90); pose(he, t=t); put(vi, 5, 0, -66); pose(vi, hips=(kf(t, (30.3, 4), (31.0, 14)), 0, 0), neck=(-8, kf(t, (30.3, -7), (31.4, 6)), 0), shR=(14+72*p, 0, 6*p), elR=60-56*p, shL=(12, -10, 0), elL=50, t=t); close(vi, 17, -2, lin_(t, 30.3, 32.55, 7.6, 6.8), -.5, 44, .3)
def s25(t): w = 1.2*sin(t*43); put(he, .5, 0, 90); pose(he, hips=(-8, 0, w*.4), neck=(3, w*.6, 7*sin((t-32.7)*9)*(33.0 < t < 33.5)), shR=(58+w, 0, 20), shL=(58-w, 0, -20), elR=74, elL=74, t=t); close(he, -14, 2, lin_(t, 32.55, 34.2, 6.0, 5.4), -.85)
def grab(t, g=1, d=62): x = .5+.18*g; put(he, x, 0, d, .12*g); pose(he, hips=(9*g, 0, 0), neck=(-12*g, 0, 0), shR=(14, 10, 0), shL=(14, -10, 0), lgR=-6*g, lgL=-10*g, t=t)
def s26(t):
    x = lin_(t, 34.2, 35.08, 5, 3.0); g = kf(t, (35.12, 0), (35.24, 1)); grab(t, g); put(vi, x, 0, -60)
    if t < 35.08: stroll(vi, 3.0, x, -1, shR=10+70*ease((t-34.9)/.2))
    else: pose(vi, hips=8+4*g, neck=-6, shR=(84, 0, -14), elR=2-6*g, shL=(-10, -8, 0), elL=30, t=t)
    wide((lin_(t, 34.2, 36, 1.7, 1.9), -10, 4.2), (lin_(t, 34.2, 35.1, 2.2, 1.9), 0, 4.0), 33, .8, 0, (1.5, -.5, 4.5)); lit((1.8, 0, 0), 0, k=1200, r=700)
def hold_(t, d=-60, **k): put(vi, 3.0, 0, d); pose(vi, **{**dict(hips=12, neck=-6, shR=(84, 0, -14), elR=-4, shL=(-10, -8, 0), elL=30, t=t), **k})
def s27(t): grab(t); hold_(t); he['neck'].rotation_euler.x += R(kf(t, (36.4, 0), (36.6, 12), (36.9, 12), (37.3, 4))); he['neck'].rotation_euler.z = R(-16); close(he, -50, 3, lin_(t, 36, 38.55, 5.9, 5.1), -.85, 50, k=800, r=700)
# ---- 13 tails
def s28(t): grab(t); f = kf(t, (38.8, 0), (38.9, -1), (38.98, 1), (39.2, .4)); hold_(t, neck=(kf(t, (38.7, 0), (38.95, 6), (39.1, -16)), 0, -8), shL=(46+10*f, 0, -20), elL=80+14*f); h = hand(vi, 'L'); a = t-38.97; close(vi, 48, -4, 7.0, -.55, 42, .5, side=.35); coin_at(h+Vector((.5, 0, .5+(9*a-4*a*a if a > 0 else 0))), a*1500 if a > 0 else 0, s=.75)
def s29(t): k = lin_(t, 39.2, 40.1, 0, 1); grab(t); hold_(t, neck=-22); p = (1.75, -2.6, 6.3+1.3*k*(1-k)*2-.2*k); wide((1.75, -7.4, 5.3), (1.75, 0, 6.5), 40, .25, -4+6*k, p); coin_at(p, 180*k*3.2, s=1); lit((1.8, -2, 1), 0, k=900)
def s30(t): palm(t, 40.38, True)
def s31(t): j = .8*sin(t*47); put(vi, 3.0, 0, -55); d = kf(t, (40.95, 1), (41.15, 0)); pose(vi, hips=(-4, 0, 0), neck=(16*d, j*.5, j), shR=(40, 0, 10), elR=60, shL=(30+j, -6, 0), elL=70, t=t); put(he, .5, 0, 90); close(vi, 14, 0, lin_(t, 40.85, 42.35, 6.2, 5.3), -.2)
# ---- 15 look up
def s32(t): p = kf(t, (42.62, 0), (42.84, 1.06), (42.95, 1), (43.5, 1), (43.8, 0)); z = kf(t, (43.4, 0), (43.56, 1)); put(he, .5, 0, 90); pose(he, hips=(0, 0, -4*p), neck=(kf(t, (43.3, 0), (43.44, -5), (43.56, 6), (43.8, 2)), kf(t, (43.95-.6, 0), (43.6, 6)), 0), shL=(8+156*p, 0, 0), elL=14-6*p, t=t); hair(hhair, 0, spring(t, 43.5, .3)); close(he, -12+6*z, -2, 7.6-2.4*z, -.45-.4*z, 50, roll=-3*z, side=.4*(1-z))
def s33(t): k = lin_(t, 43.98, 44.45, 0, 1); put(he, .5, 0, 90); pose(he, t=t); put(vi, 3.0, 0, -90); pose(vi, hips=-10, neck=(kf(t, (43.98, -10), (44.12, -46)), 0, 0), shR=(40+60*k, 14, 0), shL=(40+60*k, -14, 0), elR=70, elL=70, t=t); wide((.9, -1.5, 11.6-.9*k), (2.75, 0, 4.9), 34, .4, 0, face_at(vi)); lit((3, 0, 0), -90, k=1200-950*k, r=600)
def fallen(t): a = max(0, t-HIT2); show(vend, 3.1, 0, abs(spring(t, HIT2, .35, 2.6, 5))+.02, 1, (spring(t, HIT2, 5, 2.6, 4), 3+spring(t, HIT2, 4, 2.1, 4), -8)); show(left, 3.0, -.75, 0, 1, (0, spring(t, HIT2, 14, 3, 4), 82))
def s34(t):
    f = HIT2-t; b = kf(t, (HIT2, 0), (HIT2+.1, 1), (HIT2+.75, 0)); put(he, .2, 0, 50-25*kf(t, (44.95, 0), (45.2, 1))); pose(he, neck=0, t=t); hair(hhair, 1.0*b, 0, .5*b); wide((.5, -10, 3.6), (1.7, 0, 3.6), 25, 1.2, 0, (1, -.5, 4)); lit((1.5, 0, 0), 0, k=1500, r=700); shake(t, HIT2, .34)
    if f > 0: show(vend, 3.1, 0, 46*f+60*f*f, 1, (9, 3, -14)); put(vi, 3.0, 0, -90); pose(vi, hips=-10, neck=-46, shR=100, shL=100, elR=70, elL=70)
    else: fallen(t)
# ---- 16 ten feet
WIDE = dict(shR=(74, 0, -52), shL=(74, 0, 52), elR=12, elL=12)
def s35(t):
    fallen(t); put(he, -5, 1.15, -90); pose(he, neck=(0, 0, kf(t, (46.0, 0), (46.3, -14))), hips=(0, 3*sin(t*6), 0), t=t); k = lin_(t, 45.5, 47.25, 0, 1)
    for c, y, d, ph in ((ca, -1.1, 0, 0), (sn, -3.3, 1.3, .4), (do, 3.6, 2.2, .7)): put(c, 8.6+d-8*k, y, -90); run(c, t*5+ph, 42, **WIDE)
    wide((-11.6, -.5, 4.9), (-4, .1, 4.25), 35, .5, 0, face_at(he)); lit((-5, 1, 0), -90, k=1100)
def s36(t):
    s = lin_(t, 47.25, 47.62, 0, 1); b = kf(t, (47.5, 0), (47.62, 1), (48.0, .2), (48.2, 0))
    for c, y, d, ph in ((ca, 0, 0, 0), (sn, -3.3, .12, .4), (do, 3.3, .05, .7)):
        x = 2.6-3.1*s-.35*ease((t-47.62)/.2)+d; put(c, x, y, -90)
        if s < .8: run(c, t*5+ph, 42, **WIDE)
        else: pose(c, hips=-14*b, neck=10*b, lgR=26*b, lgL=12*b, dz=-.12*b, shR=(60*b+8, 0, -40*b), shL=(60*b+8, 0, 40*b), t=t+ph)
    wide((-9.2, -.3, 1.15), (-.8, 0, 1.75), 32, 1, 0, (-.9, 0, .8)); lit((-.8, 0, -1.2), -90, k=1400)
def s37(t): o = kf(t, (48.6, 1), (49.0, 0)); home(shR=(8+46*o, 0, -34*o), shL=(8+46*o, 0, 34*o), elR=16, elL=16, neck=(kf(t, (48.6, 0), (49.0, 12)), 0, 0), hips=6*(1-o), t=t); close(he, 8, 1, lin_(t, 48.4, 49.25, 7.0, 7.4), -.6, 44)
# ---- 17 he steps over it
def s38(t): k = kf(t, (49.55, 0), (49.85, 1), (50.2, 1)); d = kf(t, (49.85, 0), (50.2, 1)); put(ca, -.55-1.0*d, 0, -90); up = k*(1-d); pose(ca, lgL=34*up+14*d*0, lgR=-16*d, hips=3, t=t); put(sn, .4, -3, -90); put(do, .4, 3, -90); wide((-4.4, -4.6, .9), (-1.3, -.2, 1.0), 32, .5, 0, (-1.6, -.6, .5)); lit((-1.5, 0, -2.6), -50, k=1100)
def hug(t, h, up=0, hd=62, cd=-92, nz=-34):
    """h = 0..1 Thirteen hugs back"""
    put(he, -5, 0, hd); pose(he, hips=(2, 0, 0), neck=(4-50*up, -7*(1-up), nz), shR=(14+24*h, 0, 16*h), shL=(14+62*h, 0, -10*h), elR=14+20*h, elL=14+26*h, t=t); a = kf(t, (50.6, 0), (50.95, 1)); put(ca, -3.4+1.6*(1-a), 1.0, cd); pose(ca, hips=(5, 0, 0), neck=(2-50*up, -7*(1-up), 0), shR=(74-12*a, 0, -42*(1-a)+20), shL=(74-42*a, 0, 42*(1-a)-30), elR=14+30*a, elL=14+30*a, t=t)
def s39(t): hug(t, kf(t, (51.5, 0), (51.95, 1))); hair(hhair, 0, spring(t, 50.95, .4)); he['root'].location.x += spring(t, 50.93, -.2, 2.5, 6); close(he, -60, 4, lin_(t, 50.6, 52.2, 6.6, 5.5), -.2, 50, k=800, r=700)
def s40(t): hug(t, 1, 0, 90, -122, 0); close(ca, -10, 3, lin_(t, 52.2, 53.5, 6.6, 5.9), -.35, 48, light=0); lit((-3.5, .6, 0), -122, -1, k=900, r=700)
def s41(t): k = lin_(t, 53.5, 54.5, 0, 1); hug(t, 1, kf(t, (53.55, 0), (53.8, 1))); z = 15-6.3*k*k; wide((-4.6, -.9, z), (-4.25, .25, 4.6), 34, .8, 8*k, (-4.3, 0, 5.2)); lit((-4.2, 0, 0), 0, k=1300-900*k, r=600)


SHOTS = [globals()[f's{i:02d}'] for i in range(1, 42)]; assert len(SHOTS) == len(CUTS), (len(SHOTS), len(CUTS))
def frame(t): reset(t); SHOTS[max(i for i, c in enumerate(CUTS) if c <= max(t, 0)+1e-6)](t)


setup(frame, FPS, CUTS+[HIT1, HIT2], H+'/faces', dict(hero=hface, vil=vface, cap=capf, doc=docf, sni=snif), [o for c in ALL for o in c.values() if hasattr(o, 'location')]+FX+PROPS+[board, gun, emb], HAIR+[hcape, vcape])
