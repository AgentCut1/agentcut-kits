# Drawing kit.
# Everything is 3D: EEVEE toon shading (flat colour, one shadow band, cream rim on the lit side) + Line Art ink.
# Geometry builders come from kit.py (B, box, tube, ball, lathe); colours are per-face vertex colours ('Col').
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import kit as K
from kit import B, box, tube, ball, lathe, hexc

INK = '#24202A'

def eevee(res=(1920, 1080), spp=32):
    s = bpy.context.scene; s.render.engine = 'BLENDER_EEVEE'; s.render.resolution_x, s.render.resolution_y = res; s.render.resolution_percentage = 100
    s.eevee.taa_render_samples = spp; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.render.film_transparent = False
    s.render.image_settings.file_format = 'PNG'; return s

HAZE = [None]   # (colour, d0, d1, max): far things fade to the sky colour, like the painted depth

def toon(name='toon', shadow=(0.70, 0.69, 0.80), rim='#FFF1D2', rim_amt=0.35, band=0.7, col=None, flat=False, tex=None, haze=True, gloss=0.0):
    """flat cel: base * (shadow tint | 1) by one hard light band, + thin cream rim on the lit side, + distance haze.
    col=None -> vertex colour 'Col'. tex(N, L, base_socket) -> socket lets a material paint texture into the base colour.
    gloss>0 mixes in a mirror reflection (wet ground)."""
    if name in K._M: return K._M[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial')
    if col is None: src = N.new('ShaderNodeVertexColor'); src.layer_name = 'Col'; base = src.outputs[0]
    else: src = N.new('ShaderNodeRGB'); src.outputs[0].default_value = (*hexc(col), 1); base = src.outputs[0]
    if tex: base = tex(N, L, base)
    em = N.new('ShaderNodeEmission')
    if flat: fin_s = base
    else:
        d = N.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1)
        s2r = N.new('ShaderNodeShaderToRGB'); L.new(d.outputs[0], s2r.inputs[0])
        bw = N.new('ShaderNodeRGBToBW'); L.new(s2r.outputs[0], bw.inputs[0])
        lit = N.new('ShaderNodeMath'); lit.operation = 'GREATER_THAN'; lit.inputs[1].default_value = band; L.new(bw.outputs[0], lit.inputs[0])
        sh = N.new('ShaderNodeMix'); sh.data_type = 'RGBA'; sh.blend_type = 'MULTIPLY'; sh.inputs[0].default_value = 1.0; L.new(base, sh.inputs[6]); sh.inputs[7].default_value = (*shadow, 1)
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(lit.outputs[0], mx.inputs[0]); L.new(sh.outputs[2], mx.inputs[6]); L.new(base, mx.inputs[7])
        lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = 0.22
        rr = N.new('ShaderNodeMath'); rr.operation = 'GREATER_THAN'; rr.inputs[1].default_value = 0.62; L.new(lw.outputs['Facing'], rr.inputs[0])
        rl = N.new('ShaderNodeMath'); rl.operation = 'MULTIPLY'; L.new(rr.outputs[0], rl.inputs[0]); L.new(lit.outputs[0], rl.inputs[1])
        ra = N.new('ShaderNodeMath'); ra.operation = 'MULTIPLY'; ra.inputs[1].default_value = rim_amt; L.new(rl.outputs[0], ra.inputs[0])
        fin = N.new('ShaderNodeMix'); fin.data_type = 'RGBA'; L.new(ra.outputs[0], fin.inputs[0]); L.new(mx.outputs[2], fin.inputs[6]); fin.inputs[7].default_value = (*hexc(rim), 1)
        fin_s = fin.outputs[2]
    if haze and HAZE[0]:
        hc, d0, d1, hm = HAZE[0]; cd = N.new('ShaderNodeCameraData'); q = N.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value = d0; q.inputs['From Max'].default_value = d1; q.inputs['To Max'].default_value = hm
        L.new(cd.outputs['View Distance'], q.inputs[0]); hz = N.new('ShaderNodeMix'); hz.data_type = 'RGBA'; L.new(q.outputs[0], hz.inputs[0]); L.new(fin_s, hz.inputs[6]); hz.inputs[7].default_value = (*hexc(hc), 1); fin_s = hz.outputs[2]
    L.new(fin_s, em.inputs[0]); shader = em.outputs[0]
    if gloss:
        g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = 0.0; g.inputs[0].default_value = (1, 1, 1, 1)
        fr = N.new('ShaderNodeMixShader')
        if callable(gloss): L.new(gloss(N, L), fr.inputs[0])
        else: fr.inputs[0].default_value = gloss
        L.new(em.outputs[0], fr.inputs[1]); L.new(g.outputs[0], fr.inputs[2]); shader = fr.outputs[0]
    L.new(shader, out.inputs[0]); K._M[name] = m; return m

def ink(radius=0.0035, col=INK, crease=135, name='ink'):
    """Line Art over the whole scene (needs the scene camera set). Stroke radius is in world units, so near things get bolder lines."""
    bpy.ops.object.grease_pencil_add(type='LINEART_SCENE', location=(0, 0, 0))
    o = bpy.context.active_object; o.name = name
    md = next(m for m in o.modifiers if m.type == 'LINEART')
    for k, v in (('radius', radius), ('crease_threshold', math.radians(crease)), ('use_intersection', True), ('use_crease', True), ('use_contour', True), ('use_material', True), ('use_edge_mark', True), ('use_loose', False)):
        if hasattr(md, k): setattr(md, k, v)
    for ms in o.data.materials:
        if ms and ms.grease_pencil: ms.grease_pencil.color = (*hexc(col), 1)
    return o, md

def sky(top='#9FB2C6', bot='#D9DDDA', amb=0.45, ambcol='#C8D0DA'):
    """overcast: camera rays see a flat graded sky; surfaces get a dim ambient + one soft sun (toon needs a direction)."""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes; L = nt.links; N.clear()
    out = N.new('ShaderNodeOutputWorld'); bg = N.new('ShaderNodeBackground'); bg.inputs[1].default_value = 1.0
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0.48; e[0].color = (*hexc(bot), 1); e[1].position = 0.75; e[1].color = (*hexc(top), 1)
    L.new(sp.outputs[2], r.inputs[0]); L.new(r.outputs[0], bg.inputs[0])
    am = N.new('ShaderNodeBackground'); am.inputs[0].default_value = (*hexc(ambcol), 1); am.inputs[1].default_value = amb
    lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(am.outputs[0], mx.inputs[1]); L.new(bg.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])

def sun(az, el, energy=3.0):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.angle = math.radians(2)
    o = bpy.data.objects.new('sun', l); bpy.context.scene.collection.objects.link(o)
    a, e = math.radians(az), math.radians(el); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o

def elathe(b, prof, col, k=24, c=(0, 0, 0), sy=0.62):
    """lathe with an elliptical cross-section (torsos, heads)"""
    V = [(c[0] + r * math.cos(2*math.pi*j/k), c[1] + sy * r * math.sin(2*math.pi*j/k), c[2] + z) for r, z in prof for j in range(k)]; F = []
    for i in range(len(prof) - 1):
        for j in range(k):
            q = (j + 1) % k; F.append((i*k+j, i*k+q, (i+1)*k+q, (i+1)*k+j))
    F.append(list(range(k))[::-1]); n = len(prof) - 1; F.append([n * k + j for j in range(k)])
    b.add(V, F, col)

# ---------------------------------------------------------------- people
SKINS = ['#F2CDB0', '#E2B08C', '#C68E68', '#9C6A4A', '#6E4834', '#F6D9C2']
HAIRS = ['#2A221E', '#4A3226', '#7A5434', '#B08A56', '#1C1A1A', '#8A8278', '#5C2E1E']
TOPS = ['#2F4E7E', '#3C8A7A', '#6E8A3E', '#C89A3A', '#8A3E3E', '#3E6EA8', '#D8D2C2', '#4A4A58', '#A85E2E', '#5E7E9E', '#7A9A5A', '#E2C25A']
LEGS = ['#2C3448', '#3A3A3E', '#4E5A3A', '#1E2A44', '#6A5E4E', '#2E2E36']

def person_spec(rng, h=None):
    return dict(h=h or rng.uniform(1.62, 1.86), skin=SKINS[rng.integers(len(SKINS))], hair=HAIRS[rng.integers(len(HAIRS))], top=TOPS[rng.integers(len(TOPS))],
                legs=LEGS[rng.integers(len(LEGS))], shoe=['#E8E6E0', '#2A2A2E', '#6A4A34'][rng.integers(3)], long=rng.random() < 0.3, sleeve=rng.random() < 0.6, girth=rng.uniform(0.9, 1.15))

def person(b, sp, x, y, z=0.0, face=-1, arms=(0.12, -0.10), lean=0.0, umb=None, phone=False, look=0.0):
    """Crowd extra with realistic proportions (~7.5 heads), merged into builder b. face=-1: faces the camera (-y); +1: back to camera.
    arms = outward swing (rad) of left/right arm. umb = canopy colour (held in right hand). Returns head centre."""
    s = sp['h'] / 1.75; g = sp['girth']; f = face
    P = lambda dx, dy, dz: (x + dx * s, y + dy * s * f, z + dz * s)
    sk, top, lg = hexc(sp['skin']), hexc(sp['top']), hexc(sp['legs'])
    for side in (-1, 1):   # legs + shoes
        hx = 0.085 * side * g
        tube(b, [P(hx, 0, 0.93), P(hx * 0.9, 0.01, 0.50), P(hx * 0.85, 0, 0.09)], [0.075 * g, 0.056, 0.042], lg, 8)
        ball(b, P(hx * 0.85, -0.04, 0.035), 0.06 * s, hexc(sp['shoe']), 10, (0.75, 1.75, 0.6))
    tl = 0.80 if sp['long'] else 0.92   # torso (coat hangs lower)
    elathe(b, [(0.165 * g, tl), (0.15 * g, 1.02), (0.165 * g, 1.22), (0.18 * g, 1.34), (0.175 * g, 1.40), (0.14 * g, 1.445), (0.08, 1.475), (0.05, 1.49)], top, 22, P(0, 0, 0), 0.6)
    tube(b, [P(0, 0, 1.47), P(0, 0, 1.56)], 0.048, sk, 8)   # neck
    hc = P(lean, 0, 1.655); sq = (0.86, 0.95, 1.12)
    ball(b, hc, 0.108 * s, sk, 14, sq)
    # hair: cap over the top and the back of the head; the face side (front = -y*f... front is -y when f=-1) stays bare below the hairline
    hb = []; k = 16; m = 8; r = 0.116 * s; fr = -1.0   # front direction in world y
    for i in range(m + 1):
        for j in range(k):
            a = 2 * math.pi * j / k; dy = math.sin(a); front = max(0.0, dy * fr if f < 0 else 0.0) if False else max(0.0, -dy)   # -y side = face when f<0
            tmax = math.pi * (0.30 + 0.38 * (1 - front)) if f < 0 else math.pi * 0.66
            t = tmax * i / m
            hb.append((hc[0] + r*sq[0]*math.sin(t)*math.cos(a), hc[1] + r*sq[1]*math.sin(t)*math.sin(a), hc[2] + 0.01 * s + r*sq[2]*math.cos(t)))
    F = [(i*k+j, (i+1)*k+j, (i+1)*k+(j+1) % k, i*k+(j+1) % k) for i in range(m) for j in range(k)]
    b.add(hb, F, hexc(sp['hair']))
    if f < 0:   # simple face: eyes, brows, nose bump, mouth (front = -y)
        for side in (-1, 1):
            ball(b, (hc[0] + 0.034 * side * s, hc[1] - 0.094 * s, hc[2] + 0.008 * s), 0.0095 * s, hexc('#1A1618'), 6)
            tube(b, [(hc[0] + 0.018 * side * s, hc[1] - 0.095 * s, hc[2] + 0.036 * s), (hc[0] + 0.052 * side * s, hc[1] - 0.088 * s, hc[2] + 0.034 * s)], 0.005 * s, hexc(sp['hair']), 4)
        ball(b, (hc[0], hc[1] - 0.104 * s, hc[2] - 0.016 * s), 0.016 * s, sk, 6)
        tube(b, [(hc[0] - 0.02 * s, hc[1] - 0.093 * s, hc[2] - 0.05 * s), (hc[0] + 0.02 * s, hc[1] - 0.093 * s, hc[2] - 0.05 * s)], 0.004 * s, hexc('#6A3A34'), 4)
    for side, sw in ((-1, arms[0]), (1, arms[1])):   # arms
        sh = P(0.165 * side * g, 0, 1.405); slv = top if sp['sleeve'] else sk
        if side == 1 and (umb or phone):
            el = P(0.24 * side * g, -0.16, 1.18); wr = P(0.10 * side, -0.26, 1.30 if umb else 1.52)
        else:
            el = P((0.19 + 0.28 * math.sin(sw)) * side * g, 0.015, 1.405 - 0.28 * math.cos(sw)); wr = P((0.20 + 0.54 * math.sin(sw)) * side * g, -0.03, 1.405 - 0.54 * math.cos(sw))
        tube(b, [sh, el], [0.046 * g, 0.04], slv, 8); tube(b, [el, wr], [0.04, 0.032], slv if sp['long'] else sk, 8); ball(b, wr, 0.036 * s, sk, 8)
        if side == 1 and umb:
            top_ = (wr[0], wr[1], wr[2] + 0.86 * s); tube(b, [wr, top_], 0.009, hexc('#2A2A2E'), 5)
            prof = [(0.0, 0.02), (0.22, -0.04), (0.40, -0.14), (0.50, -0.27), (0.52, -0.31)]
            lathe(b, [(r * s, top_[2] - x0 + dz * s) for r, dz in prof for x0 in [0]], hexc(umb), 16, (top_[0], top_[1], 0))
        if side == 1 and phone:
            box(b, (wr[0] - 0.035 * s, wr[1] - 0.01, wr[2] + 0.02), (wr[0] + 0.035 * s, wr[1] + 0.01, wr[2] + 0.15 * s), hexc('#1E2026'), 0.005)
    return hc
