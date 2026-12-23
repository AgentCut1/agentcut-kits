"""Hamster Guv'nor sets. Import after kit.
CAGE at origin: tray top z=1.0, inside x -7.6..7.6, y -5.1..5.1, bars to z=10, roof gap x -2..2 (hand comes in there).
Props: BOWL (-3.2,1.2) seed top z=1.75, WHEEL centre (4.6,2.2,4.1), BED (bedding mound) centre (-5.2,-2.0).
ROOM: floor z=0, back wall y=34, side wall x=-40, window with moon. SOFA set at x=120: carpet z=0, sofa underside z=4.6, coin/chip/crumbs under it."""
from kit import *
R = math.radians; random.seed(7)


def world(col='#1b2a55', s=.55):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = lin(col); b.inputs[1].default_value = s


world('#4a64b8', 1.3)
# ---- room (night, blue)
wood = mat('floorwood', '#8a5a3a', .55, bump=.3, bscale=8); wall = mat('wallblue', '#3d4f8f', .9); wall2 = mat('wallblue2', '#33447d', .9)
rbox('floor', (160, 120, 1), wood, (0, 0, -.5), bev=0); rbox('backwall', (160, 1, 60), wall, (0, 34, 30), bev=0); rbox('sidewall', (1, 120, 60), wall2, (-40, 0, 30), bev=0)
rbox('skirt', (160, 1.4, 1.6), mat('skirt', '#e8e2f0', .6), (0, 33.2, .8), bev=.1)
frame = mat('winframe', '#e8e6f2', .5); glass = mat('night', '#0d1838', .3, emit=.6); moon = mat('moon', '#fff6d8', .4, emit=6)
rbox('win', (22, .6, 26), glass, (-6, 33.6, 26), bev=0)
for x in (-17, -6, 5): rbox('wfv', (.9, 1, 27), frame, (x, 33.2, 26), bev=.1)
for z in (13, 26, 39): rbox('wfh', (23, 1, .9), frame, (-6, 33.2, z), bev=.1)
cyl('moon', 2.6, 2.6, .2, moon, (-11, 33.3, 34), rot=(R(90), 0, 0), seg=6, bev=0)
for i in range(14): cyl('star', .18, .18, .1, moon, (random.uniform(-16, 4), 33.3, random.uniform(15, 38)), rot=(R(90), 0, 0), seg=4, bev=0)
cur = mat('curtain', '#6a3a8f', .9, bump=.3)
for x in (-19.5, 7.5): rbox('curt', (4, 1.4, 34), cur, (x, 32.4, 24), bev=.6)
rbox('bedside', (14, 10, 10), mat('nightstand', '#6b4a8a', .6), (24, 28, 5), bev=.4); lampm = mat('lampshade', '#ffd27a', .6, emit=2.5)
cyl('lampbase', 1, 1.4, 5, mat('lampb', '#e8e2f0', .5), (24, 28, 12.5)); cyl('lampshade', 2.2, 3.4, 4, lampm, (24, 28, 16.5))
lamp = bpy.data.lights.new('lamp', 'POINT'); lamp.energy = 30000; lamp.color = lin('#ffc27a')[:3]; lamp.shadow_soft_size = 3; lo = bpy.data.objects.new('lamp', lamp); COL.objects.link(lo); lo.location = (24, 24, 16)
moonL = bpy.data.lights.new('moonL', 'SUN'); moonL.energy = 3.5; moonL.color = lin('#9fb6ff')[:3]; ml = bpy.data.objects.new('moonL', moonL); COL.objects.link(ml); ml.rotation_euler = (R(50), R(-20), R(200))
# ---- cage
tray = mat('tray', '#7a3fd0', .45, coat=.3); bars = mat('bars', '#d8dce6', .25, 1); bed = mat('bedding', '#f3e6c8', .95, bump=.6, bscale=30)
rbox('tray', (16.4, 11.2, 1.0), tray, (0, 0, .5), bev=.3); rbox('bedfloor', (15.6, 10.4, .1), bed, (0, 0, 1.02), bev=0)


def bar_row(name, n, step, start, axis, other, h=9, z0=1.4):
    """n vertical bars, step apart along axis from start; `other` = fixed coordinate on the other axis"""
    o = cyl(name, .055, .055, h, bars, (0, 0, 0), seg=8, bev=0); o.location = (start, other, z0+h/2) if axis == 'x' else (other, start, z0+h/2)
    a = o.modifiers.new('a', 'ARRAY'); a.count = n; a.use_relative_offset = False; a.use_constant_offset = True; a.constant_offset_displace = (step, 0, 0) if axis == 'x' else (0, step, 0)
    return o


for y in (-5.4, 5.4): bar_row('bf', 41, .4, -8, 'x', y)
for x in (-8.0, 8.0): bar_row('bs', 28, .4, -5.4, 'y', x)
for z in (1.6, 10.4):
    for y in (-5.4, 5.4): cyl('rimx', .09, .09, 16, bars, (0, y, z), rot=(0, R(90), 0), seg=8, bev=0)
    for x in (-8, 8): cyl('rimy', .09, .09, 10.8, bars, (x, 0, z), rot=(R(90), 0, 0), seg=8, bev=0)
for x0, n in ((-8, 15), (2.4, 15)):
    o = cyl('roof', .055, .055, 10.8, bars, (x0, 0, 10.4), rot=(R(90), 0, 0), seg=8, bev=0); a = o.modifiers.new('a', 'ARRAY'); a.count = n; a.use_relative_offset = False; a.use_constant_offset = True; a.constant_offset_displace = (.4, 0, 0)
door = empty('door', (-2, 0, 10.4)); door.rotation_euler = (0, R(-110), 0)
for i in range(11): cyl('dbar', .055, .055, 10.8, bars, (.2+i*.36, 0, 0), door, (R(90), 0, 0), seg=8, bev=0)
# bowl with seeds
cer = mat('bowl', '#e0384a', .3, coat=.5); seedD = mat('seedD', '#2a2626', .5); seedL = mat('seedL', '#efe6d0', .6)
BOWL = Vector((-3.2, 1.2, 1.0)); cyl('bowl', 1.9, 1.5, 1.0, cer, BOWL+Vector((0, 0, .5)), seg=40)
for i in range(70):
    a = random.uniform(0, 6.28); d = 1.6*math.sqrt(random.random()); z = 1.5+.25*(1-d/1.6)+random.uniform(0, .1)
    rbox('seed', (.16, .34, .08), random.choice((seedD, seedD, seedL)), BOWL+Vector((math.cos(a)*d, math.sin(a)*d, z-1.0+.06)), rot=(R(random.uniform(-30, 30)), R(random.uniform(-30, 30)), a), bev=.04, seg=2)
# wheel
wm = mat('wheel', '#33c2a6', .4, coat=.3); WHEEL = Vector((4.6, 2.2, 4.1)); wheel = empty('wheel', WHEEL)
for y in (-.9, .9): tube('wring', [(math.cos(a)*2.9, y, math.sin(a)*2.9) for a in [i/28*2*math.pi for i in range(28)]], .13, wm, wheel, True)
for k in range(32): a = k/32*2*math.pi; cyl('rung', .06, .06, 1.8, bars, (math.cos(a)*2.9, 0, math.sin(a)*2.9), wheel, (R(90), 0, 0), seg=6, bev=0)
for s in (-1, 1): cyl('spoke', .1, .1, 5.8, wm, (0, .95, 0), wheel, (0, R(s*45), 0), seg=8)
cyl('hub', .35, .35, .3, wm, (0, 1.05, 0), wheel, (R(90), 0, 0)); rbox('wstand', (.4, .4, 4.2), wm, WHEEL+Vector((0, 1.3, -1.9)), bev=.1); rbox('wfoot', (3.4, 1.4, .3), wm, WHEEL+Vector((0, 1.3, -3.95)), bev=.1)
# bedding mound (hamster dives in here)
BED = Vector((-5.2, -2.2, 1.0)); BEDP = []
for i in range(150):
    a = random.uniform(0, 6.28); d = 2.6*math.sqrt(random.random()); h = 1.7*(1-(d/2.6)**2)
    BEDP.append(rbox('shred', (random.uniform(.3, .7), random.uniform(.2, .5), random.uniform(.12, .25)), bed, BED+Vector((math.cos(a)*d, math.sin(a)*d, random.uniform(.05, max(.1, h)))), rot=(R(random.uniform(0, 60)), R(random.uniform(0, 60)), a), bev=.06, seg=2))
# hand-held snacks (parent to a paw or place by hand)
nutm = mat('peanut', '#d9a866', .7, bump=.5, bscale=60); carm = mat('carrot', '#ff7a1a', .6); leaf = mat('leaf', '#3fb04a', .6)


def peanut(name): e = empty(name); rbox(name+'a', (.34, .5, .34), nutm, (0, -.18, 0), e, .16, seg=3); rbox(name+'b', (.3, .44, .3), nutm, (0, .22, 0), e, .14, seg=3); return e
def seed(name): e = empty(name); rbox(name+'s', (.18, .4, .1), seedD, (0, 0, 0), e, .05, seg=2); return e
def carrot(name): e = empty(name); cyl(name+'c', .2, .04, .8, carm, (0, 0, 0), e, seg=10); cyl(name+'l', .1, .02, .4, leaf, (0, 0, .55), e, seg=6); return e


# ---- under the sofa (x=120)
carpet = mat('carpet', '#2c8a8a', .95, bump=.6, bscale=40); sofa = mat('sofa', '#7a2a3a', .8, bump=.3); sofaD = mat('sofaD', '#3a141e', .9)
SOFA = Vector((120, 0, 0)); rbox('carpet', (80, 60, .2), carpet, SOFA+Vector((0, 0, .1)), bev=0)
rbox('sofabase', (40, 16, 1.2), sofaD, SOFA+Vector((0, 4, 5.2)), bev=.2); rbox('sofabody', (42, 18, 9), sofa, SOFA+Vector((0, 4, 10.3)), bev=1.2)
rbox('sofaskirt', (42, .6, 1.4), sofa, SOFA+Vector((0, -5, 5.0)), bev=.2)
for x in (-18, 18):
    for y in (-3, 11): cyl('sofaleg', .7, .5, 4.6, mat('sofaleg', '#2a1a10', .5), SOFA+Vector((x, y, 2.3)), seg=12)
coinm = mat('coin', '#ffcf4a', .25, 1); chipm = mat('chip', '#ffd45a', .5, bump=.4, bscale=30); crumb = mat('crumb', '#d9a050', .8)
for i in range(4): cyl('coinstack', .9, .9, .22, coinm, SOFA+Vector((-1.5, 3, .32+i*.24)), seg=32)
chip = rbox('chip', (2.6, 1.8, .14), chipm, SOFA+Vector((1.6, 3.4, .5)), bev=.07, rot=(R(8), R(-6), R(20)))
for i in range(40): rbox('crumb', [random.uniform(.12, .35)]*3, crumb, SOFA+Vector((random.uniform(-9, 9), random.uniform(-2, 10), .3)), bev=.05, seg=2, rot=(0, 0, random.uniform(0, 3)))
rbox('sock', (3.2, 1.4, .5), mat('sock', '#f0f0f0', .9, bump=.5), SOFA+Vector((-6, 6, .45)), bev=.24, rot=(0, 0, R(30)))
for i in range(3): rbox('sockstripe', (.3, 1.45, .52), mat('sockr', '#e83a4a', .9), SOFA+Vector((-6, 6, .45))+Vector((math.cos(R(30))*(i-1)*.7, math.sin(R(30))*(i-1)*.7, 0)), bev=.1, rot=(0, 0, R(30)))
dl = bpy.data.lights.new('sofadim', 'POINT'); dl.energy = 6000; dl.shadow_soft_size = 6; dl.color = lin('#8aa0ff')[:3]; do = bpy.data.objects.new('sofadim', dl); COL.objects.link(do); do.location = SOFA+Vector((0, -14, 3))
