"""The Backrooms as a real place. import room; room.build(sc)"""
import bpy,math,random,os
from mathutils import Vector as V
T=os.path.dirname(os.path.abspath(__file__))+'/../blender2/tex/'
class G:   # tiny node helper
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,t,ins={},**k):
        x=s.t.nodes.new('ShaderNode'+t); [setattr(x,a,b) for a,b in k.items()]
        for a,b in ins.items():
            if isinstance(b,bpy.types.NodeSocket): s.t.links.new(b,x.inputs[a])
            else: x.inputs[a].default_value=b
        return x
    def ma(s,op,a,b=0,c=0): return s.n('Math',{0:a,1:b,2:c},operation=op).outputs[0]
    def mix(s,f,a,b,bt='MIX'): return s.n('Mix',{0:f,6:a,7:b},data_type='RGBA',blend_type=bt).outputs[2]
    def noise(s,vec,sc,d=5,r=.55): return s.n('TexNoise',{'Vector':vec,'Scale':sc,'Detail':d,'Roughness':r}).outputs['Fac']
    def ramp(s,f,a,b): return s.n('MapRange',{0:f,1:a,2:b}).outputs[0]
    def set(s,k,v): (s.t.links.new(v,s.b.inputs[k]) if isinstance(v,bpy.types.NodeSocket) else setattr(s.b.inputs[k],'default_value',v))
    def bump(s,h,st=.4,d=.003,nm=None): x=s.n('Bump',{'Height':h,'Strength':st,'Distance':d}); nm and s.t.links.new(nm,x.inputs['Normal']); return x.outputs[0]
def wall():
    g=G('wallpaper'); uv=g.n('TexCoord').outputs['UV']; sx=g.n('SeparateXYZ',{0:uv}); x,z=sx.outputs[0],sx.outputs[1]   # uv in metres
    st=g.ma('PINGPONG',g.ma('MULTIPLY',x,1/.09),1); band=g.ramp(st,.42,.50); cu=g.ma('FRACT',g.ma('MULTIPLY',z,1/.13)); cx=g.ma('SUBTRACT',g.ma('FRACT',g.ma('MULTIPLY',x,1/.18)),.5); cz=g.ma('SUBTRACT',cu,.5)
    ar=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('ADD',cz,g.ma('MULTIPLY',g.ma('ABSOLUTE',cx),1.9)),.12)); chev=g.ma('MULTIPLY',g.ma('LESS_THAN',ar,.07),g.ma('LESS_THAN',g.ma('ABSOLUTE',cx),.20))   # the arrow pattern of the real photo
    n1=g.noise(uv,.7,6); n2=g.noise(uv,5,8,.65); base=g.mix(band,(.58,.44,.15,1),(.66,.52,.20,1)); base=g.mix(g.ma('MULTIPLY',chev,.75),base,(.40,.28,.075,1))
    damp=g.ramp(g.ma('ADD',g.ma('MULTIPLY',g.noise(uv,.9,7,.6),1.0),g.ma('MULTIPLY',z,-.10)),.50,.62); base=g.mix(g.ma('MULTIPLY',damp,.55),base,(.20,.125,.035,1)); edge=g.ma('SUBTRACT',1,g.ramp(g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('ADD',g.noise(uv,.9,7,.6),g.ma('MULTIPLY',z,-.10)),.505)),0,.010)); base=g.mix(g.ma('MULTIPLY',edge,.45),base,(.16,.085,.02,1))
    grime=g.ramp(g.ma('SUBTRACT',g.ma('ADD',.35,g.ma('MULTIPLY',n2,.35)),z),.0,.45); base=g.mix(g.ma('MULTIPLY',grime,.55),base,(.12,.08,.035,1)); base=g.mix(g.ma('MULTIPLY',g.ramp(n2,.35,.75),.28),base,(.30,.20,.06,1))
    seam=g.ramp(g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('FRACT',g.ma('MULTIPLY',x,1/.54)),.5)),.4955,.4985); base=g.mix(g.ma('MULTIPLY',seam,.6),base,(.14,.09,.03,1)); g.set('Base Color',base); g.set('Roughness',g.ma('SUBTRACT',.78,g.ma('MULTIPLY',damp,.30)))
    h=g.ma('ADD',g.ma('ADD',g.ma('MULTIPLY',chev,.25),g.ma('MULTIPLY',g.noise(uv,3.2,3),2.2)),g.ma('SUBTRACT',g.ma('MULTIPLY',g.noise(uv,260,2),.25),g.ma('MULTIPLY',seam,.8))); g.set('Normal',g.bump(h,.55,.004)); return g.m
def carpet():
    g=G('carpet'); o=g.n('TexCoord').outputs['Object']; w=g.ramp(g.noise(o,.55,6,.6),.50,.62); f=g.noise(o,190,3); c=g.mix(f,(.085,.055,.018,1),(.36,.25,.095,1)); c=g.mix(g.ma('MULTIPLY',g.ramp(g.noise(o,2.2,8,.7),.4,.75),.5),c,(.13,.085,.035,1)); c=g.mix(g.ma('MULTIPLY',w,.72),c,(.040,.026,.012,1)); g.set('Base Color',c); g.set('Roughness',g.ma('SUBTRACT',.97,g.ma('MULTIPLY',w,.66))); g.set('Sheen Weight',.3)
    h=g.ma('MULTIPLY',g.ma('ADD',g.noise(o,150,4),g.ma('MULTIPLY',g.noise(o,22,4),1.3)),g.ma('SUBTRACT',1,g.ma('MULTIPLY',w,.75))); g.set('Normal',g.bump(h,.9,.008)); return g.m
def tile():
    g=G('ceiling'); o=g.n('TexCoord').outputs['Object']; i=g.n('ObjectInfo').outputs['Random']; c=g.mix(i,(.62,.56,.38,1),(.74,.69,.52,1)); s=g.ramp(g.noise(o,1.1,7,.6),.56,.64); c=g.mix(g.ma('MULTIPLY',s,.7),c,(.24,.15,.05,1)); g.set('Base Color',c); g.set('Roughness',.95); v=g.n('TexVoronoi',{'Vector':o,'Scale':95}).outputs['Distance']; g.set('Normal',g.bump(g.ma('ADD',g.ramp(v,.0,.35),g.noise(o,60,3)),.6,.004)); return g.m
def plain(n,c,r=.5,m=0,b=0):
    g=G(n); g.set('Base Color',(*c,1)); g.set('Roughness',r); g.set('Metallic',m)
    if b: o=g.n('TexCoord').outputs['Object']; g.set('Normal',g.bump(g.noise(o,b,5),.3,.002)); g.set('Base Color',g.mix(g.ramp(g.noise(o,6,7,.65),.35,.75),(*c,1),(*[x*.45 for x in c],1)))
    return g.m
def emit(n,c,s): m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.8,.8,.8,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s; return m
class S_:
    def __init__(s,sc): s.sc=sc; s.b={}
    def quad(s,k,p,uv=None): v,f,u=s.b.setdefault(k,([],[],[])); i=len(v); v+=[tuple(x) for x in p]; f.append(tuple(range(i,i+len(p)))); u+=uv or [(0,0)]*len(p)
    def box(s,k,a,b):
        x0,y0,z0=a; x1,y1,z1=b
        for q in (((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)),((x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)),((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)),((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)),((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)),((x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0))):
            hx=abs(q[1][0]-q[0][0])>1e-6; s.quad(k,q,[((c[0] if hx else c[1]),c[2]) for c in q])
    def done(s,M,bev=()):
        for k,(v,f,u) in s.b.items():
            me=bpy.data.meshes.new(k); me.from_pydata(v,[],f); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',[c for x in u for c in x]); me.materials.append(M[k]); o=bpy.data.objects.new(k,me); s.sc.collection.objects.link(o)
            if k in bev: import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(me); bm.free(); w=o.modifiers.new('b','BEVEL'); w.width=.004; w.segments=2
H_=2.75
def build(sc,walls=None,M=None,seed=4,ext=(-9,9,-5,22),dead=.18,power=5.2):
    R=random.Random(seed); s=S_(sc); x0,x1,y0,y1=ext
    if walls is None: walls=[(-9,4.2,-1.3,4.4),(1.9,6.6,9,6.8),(-3.4,8.6,-3.2,15),(-9,11.2,-5.4,11.4),(2.6,6.8,2.8,12.2),(4.6,10.5,9,10.7),(-1.2,14.5,4.2,14.7),(-9,18,9,18.2),(-.2,9.2,.5,9.9),(-3.9,-5,-3.7,1.6),(5.6,-5,5.8,3.4)]
    for a,b,c,d in walls: s.box('wall',(a,b,0),(c,d,H_)); s.box('skirt',(a-.014,b-.014,0),(c+.014,d+.014,.095)); s.box('skirt',(a-.010,b-.010,H_-.05),(c+.010,d+.010,H_))
    s.quad('floor',((x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0))); w=.6
    for i in range(int((x1-x0)/w)):
        for j in range(int((y1-y0)/w)):
            a,b=x0+i*w,y0+j*w; lamp=(i%5==2) and (j%4==1); s.box('grid',(a-.012,b,H_-.006),(a+.012,b+w,H_+.02)); s.box('grid',(a,b-.012,H_-.006),(a+w,b+.012,H_+.02))
            if lamp:
                dd=dead(a,b) if callable(dead) else R.random()<dead; s.box('dead' if dd else 'lamp',(a+.03,b+.03,H_+.012),(a+w-.03,b+w-.03,H_+.02))
                if not dd and M is None: l=bpy.data.lights.new('l','AREA'); l.energy=power*6; l.size=.5; l.color=(1,.90,.62); o=bpy.data.objects.new('l',l); o.location=(a+.3,b+.3,H_-.02); sc.collection.objects.link(o)
            elif R.random()<.012: pass
            else: t=.004*R.random(); s.box('tile',(a+.012,b+.012,H_+.004+t),(a+w-.012,b+w-.012,H_+.02+t))
    s.quad('void',((x0,y0,H_+.7),(x1,y0,H_+.7),(x1,y1,H_+.7),(x0,y1,H_+.7)))
    for a,b,c,d in walls:   # sockets, vents
        for k in range(max(1,int((c-a)/2.6))): X=a+.8+2.6*k; X<c-.1 and (s.box('plastic',(X-.04,b-.012,.28),(X+.04,b,.40)),[s.box('black',(X+q-.004,b-.0135,.30+e),(X+q+.004,b-.011,.318+e)) for q in (-.012,.012) for e in (0,.05)])
        if c-a>3: X=a+(c-a)*.62; s.box('metal',(X-.28,b-.018,2.22),(X+.28,b,2.46)); [s.box('black',(X-.25,b-.020,2.245+.026*q),(X+.25,b-.017,2.257+.026*q)) for q in range(8)]
    if M: s.done(M,('grid','plastic','metal','skirt')); return M
    M=dict(wall=wall(),skirt=plain('skirt',(.42,.32,.13),.45,0,40),floor=carpet(),tile=tile(),grid=plain('grid',(.55,.50,.36),.4,0,30),lamp=emit('lamp',(1,.93,.74),5),dead=emit('dead',(1,.8,.5),.10),void=plain('void',(.02,.018,.012),1),plastic=plain('plastic',(.62,.56,.40),.35,0,50),black=plain('blk',(.02,.02,.018),.6),metal=plain('vent',(.45,.42,.32),.4,.3,60)); s.done(M,('grid','plastic','metal','skirt'))
    w_=bpy.data.worlds.new('w'); sc.world=w_; w_.use_nodes=True; w_.node_tree.nodes['Background'].inputs[0].default_value=(1,.85,.5,1); w_.node_tree.nodes['Background'].inputs[1].default_value=.03; return M
def cycles(sc,spp=96,w=1600,h=900):
    r=sc.render; r.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='HIP'; p.get_devices(); [setattr(d,'use',d.type!='CPU') for d in p.devices]; c=sc.cycles; c.device='GPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=6; c.sample_clamp_indirect=6; r.resolution_x,r.resolution_y=w,h; r.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
def camera(sc,p,t,lens=35,f=2.8,focus=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=focus or (V(t)-V(p)).length; sc.collection.objects.link(o); sc.camera=o; return o
