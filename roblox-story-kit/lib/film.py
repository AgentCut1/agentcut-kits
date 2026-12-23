"""Film engine: pose(), run(), close() camera, wide() camera, light that follows the subject, bake, still/render loop. Import after cast/roof/props."""
import sys
from kit import *
R = math.radians; S = bpy.context.scene; HIDE = .0001
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); COL.objects.link(cam); S.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36; cam.data.dof.use_dof = True
JN = ('hips', 'neck', 'shR', 'shL', 'elR', 'elL', 'lgR', 'lgL'); BASEZ = 2.05; LEGZ = 2.0


def area(n, en, col, size):
    d = bpy.data.lights.new(n, 'AREA'); d.energy = en; d.color = lin(col)[:3]; d.size = size; o = bpy.data.objects.new(n, d); COL.objects.link(o); return o


key = area('key', 900, '#ffe9d2', 2.4); rim = area('rim', 500, '#7fb4ff', 2.5)
for o in list(bpy.data.objects):  # the follow lights replace the set's fixed area lights
    if o.type == 'LIGHT' and o.data.type == 'AREA' and o not in (key, rim): o.hide_render = True


def aim(o, p, q): o.location = p; o.rotation_euler = (Vector(q)-Vector(p)).to_track_quat('-Z', 'Y').to_euler()


def lit(pos, deg, side=1, k=900, r=500, h=7.2):
    """key light in front of + above a subject that faces `deg`, rim light behind"""
    p = Vector(pos); a = R(deg); f = Vector((math.sin(a), -math.cos(a), 0)); s = Vector((f.y, -f.x, 0))*side; q = p+Vector((0, 0, 4.5))
    aim(key, p+f*4+s*3.8+Vector((0, 0, h)), q); aim(rim, p-f*3-s*5+Vector((0, 0, 7)), q); key.data.energy = k; rim.data.energy = r


def rot(o, x=0, y=0, z=0): o.rotation_euler = (R(x), R(y), R(z))


def put(c, x, y, deg=0, z=0, s=None, tilt=0, spin=0):
    """stand a character: deg 0 faces -Y (camera), 90 faces +X, -90 faces -X"""
    r = c['root']; r.location = (x, y, z); rot(r, tilt, spin, deg); r.scale = [s or c.get('s', 1)]*3
    PUT[id(c)] = c


PUT = {}; TOUCH = set()  # every character ever put(); TOUCH = ids allowed to overlap this frame (hugs, a hand on a shoulder)
GAP = 2.3  # body boxes are 2.06 wide: closer than this they pass through each other


def declump(gap=None):
    """push standing characters apart so bodies never pass through each other. Runs inside wide()/close(); a shot that wants contact adds both to film.TOUCH."""
    gap = gap or GAP; cs = [c for c in PUT.values() if abs(c['root'].location.x) < 400 and abs(c['root'].location.y) < 400 and id(c) not in TOUCH]
    for _ in range(6):
        moved = False
        for i, a in enumerate(cs):
            for b in cs[i+1:]:
                pa, pb = a['root'].location, b['root'].location; d = Vector((pb.x-pa.x, pb.y-pa.y, 0)); g = gap*(a['root'].scale.x+b['root'].scale.x)/2
                if abs(pb.z-pa.z) > 3 or d.length >= g: continue
                n = d.normalized() if d.length > 1e-4 else Vector((1, 0, 0)); push = n*(g-d.length)/2; pa -= push; pb += push; moved = True
        if not moved: break
    TOUCH.clear()


def pose(c, hips=0, neck=0, shR=8, shL=8, elR=14, elL=14, lgR=0, lgL=0, dz=0, t=0):
    """degrees, a number = x only. + raises arms/legs/elbows FORWARD, hips + leans forward, neck - looks up. Arm spread: y (R +, L -). Arm inward: z (R +, L -). dz lowers the hips"""
    v = dict(hips=hips, neck=neck, shR=shR, shL=shL, elR=elR, elL=elL, lgR=lgR, lgL=lgL); br = math.sin(t*3.1)*.6
    for j, a in v.items(): sg = 1 if j in ('hips', 'neck') else -1; a = a if isinstance(a, (tuple, list)) else (a,); a = list(a)+[0]*(3-len(a)); a[0] += br if j == 'hips' else 0; rot(c[j], a[0]*sg, a[1], a[2])
    c['hips'].location = (0, 0, BASEZ+dz)
    for n, s in (('lgR', -1), ('lgL', 1)): c[n].location = (s*.5, 0, LEGZ+dz)


def run(c, ph, amp=42, arms=None, lean=10, **k):
    """ph = steps taken; arms overrides the swing with a fixed (shR, shL)"""
    s = math.sin(ph*math.pi); a = dict(shR=-s*amp*1.1, shL=s*amp*1.1, elR=70, elL=70) if arms is None else dict(shR=arms[0], shL=arms[1])
    pose(c, **{**dict(hips=(lean, 0, s*6), neck=(-lean*.6, 0, -s*4), lgR=s*amp, lgL=-s*amp, dz=-.04+.22*abs(math.cos(ph*math.pi))*(amp/42)), **a, **k})


def tumble(c, x, y, z, deg=0, tilt=0, h=2.9):
    """character spinning round its middle; tilt -90 = flat on its back, 90 = on its face"""
    put(c, x, y, deg, tilt=tilt); r = c['root']; r.location = Vector((x, y, z))-r.rotation_euler.to_matrix() @ Vector((0, 0, h*r.scale.x))


def hand(c, n='R', off=(0, 0, -.85)): bpy.context.view_layer.update(); return c['el'+n].matrix_world @ Vector(off)


def capes(t, cs, speed=4.4):
    for i, c in enumerate(cs):
        b = c.data.shape_keys.key_blocks; s3 = [max(0, math.cos(t*speed+i-j*2.094)) for j in range(3)]; q = sum(s3); b['a'].value = s3[1]/q; b['b'].value = s3[2]/q


def hair(o, x=0, y=0, l=0):
    k = o.data.shape_keys.key_blocks; k['swayX'].value = x; k['swayY'].value = y; k['lift'].value = l


def face_at(c): bpy.context.view_layer.update(); return c['neck'].matrix_world @ Vector((0, -HD*.45, HH/2))


def wide(p, q, lens=35, fs=.4, roll=0, focus=None):
    declump()
    d = Vector(q)-Vector(p); cam.location = p; cam.rotation_euler = (d.to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(R(roll), 3, 'Z')).to_euler()
    cam.data.lens = lens; cam.data.dof.focus_distance = (Vector(focus or q)-Vector(p)).length; cam.data.dof.aperture_fstop = fs


def close(c, az=20, el=0, dist=5.5, dz=-.2, lens=50, fs=.22, roll=0, side=0, light=1, k=900, r=500):
    """camera on a face: az = degrees round from straight in front (+ = towards their left), el = up, side = slide the aim sideways"""
    declump(); f = face_at(c); d = math.degrees(c['root'].rotation_euler.z); a = R(d+az); v = Vector((math.sin(a)*math.cos(R(el)), -math.cos(a)*math.cos(R(el)), math.sin(R(el)))); s = Vector((math.cos(a), math.sin(a), 0))*side
    wide(f+v*dist+s+Vector((0, 0, dz)), f+s+Vector((0, 0, dz)), lens, fs, roll, f+s); cam.data.dof.focus_distance = dist
    if light: lit(c['root'].location*1, d, light, k, r)


def shake(t, t0, amp=.28, d=5):
    if t >= t0: k = amp*math.exp(-d*(t-t0)); cam.location.y += k*math.sin(t*71); cam.location.z += k*math.sin(t*97+1); cam.rotation_euler.y += k*.03*math.sin(t*83)


def setup(frame, fps, cuts, faces_dir, faces, objs, keysets=()):
    """frame(t) poses everything. faces = {who: image node}. objs: animated objects. CLI: still t1,t2 [pct] | render f0 f1 [pct]"""
    A = sys.argv[sys.argv.index('--')+1:]; r = S.render; r.engine = 'BLENDER_EEVEE'; r.resolution_x, r.resolution_y = 1080, 1920; r.fps = fps; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
    ee = S.eevee; ee.use_shadows = True; ee.use_raytracing = True; ee.taa_render_samples = int(os.environ.get('SPP', 40)); S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = -.15; H = os.path.dirname(faces_dir); fi = {}

    def face(f):
        for who, node in faces.items():
            p = f'{faces_dir}/{who}_{f:04d}.png'
            if not os.path.exists(p): continue
            if who not in fi: fi[who] = node.image = bpy.data.images.load(p)
            else: fi[who].filepath = p; fi[who].reload()
    if A[0] == 'still':
        r.resolution_percentage = int(A[2]) if len(A) > 2 else 30; out = f"{H}/{os.environ.get('STILLS', 'stills')}"
        for t in A[1].split(','): f = round(float(t)*fps); frame(f/fps); face(f); r.filepath = f'{out}/{float(t):05.2f}.jpg'; bpy.ops.render.render(write_still=True)
        return
    f0, f1 = int(A[1]), int(A[2]); r.resolution_percentage = int(A[3]) if len(A) > 3 else 100; out = f"{H}/{os.environ.get('FR', 'frames')}"; todo = [f for f in range(f0, f1+1) if not os.path.exists(f'{out}/{f:04d}.jpg')]
    if not todo: return
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; K = [(o, p) for o in {*objs, cam, key, rim} for p in ('location', 'rotation_euler', 'scale')]; r.motion_blur_shutter = .4
    K += [(k, 'value') for o in keysets for k in o.data.shape_keys.key_blocks[1:]]+[(cam.data, 'lens'), (cam.data.dof, 'focus_distance'), (cam.data.dof, 'aperture_fstop'), (key.data, 'energy'), (rim.data, 'energy')]+[(o.data, 'energy') for o in objs if o.type == 'LIGHT']
    last = {}
    for f in range(todo[0]-1, todo[-1]+2):
        frame(f/fps)
        for o, p in K:
            if p == 'rotation_euler':  # no 360 jumps between frames, they smear the motion blur
                e = o.rotation_euler.copy()
                if o in last: e.make_compatible(last[o]); o.rotation_euler = e
                last[o] = e
            o.keyframe_insert(p, frame=f)
    cf = {math.ceil(c*fps-1e-6) for c in cuts}
    for f in todo: r.use_motion_blur = not ({f, f+1} & cf); S.frame_set(f); face(f); r.filepath = f'{out}/{f:04d}.jpg'; bpy.ops.render.render(write_still=True)
