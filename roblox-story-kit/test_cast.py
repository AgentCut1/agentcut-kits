"""self-check: line-up of every character and prop. blender -b -P test_cast.py"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H+'/lib')
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *; import cast; from cast import *; import roof; from squad import *; from props import *; import film; from film import *
E5 = H+'/ep01_bad_luck/faces/'
for n, p in ((hface, 'hero_0430'), (vface, 'vil_0560'), (capf, 'cap_0340'), (docf, 'doc_0055'), (snif, 'sni_0670')): n.image = bpy.data.images.load(E5+p+'.png')
r = S.render; r.engine = 'BLENDER_EEVEE'; S.eevee.taa_render_samples = 24; S.eevee.use_raytracing = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = -.15
for c, s, x in ((hero, 1, -6.6), (vil, 1.14, 6.6), (capt, 1.12, 3.3), (doc, 1, 0), (sni, 1, -3.3)): c['s'] = s; put(c, x, 0, 8); pose(c)
pose(sni, shR=40, elR=50)
for o in puffs+chunks+keys+splat: o[0].scale = [HIDE]*3
for o in (bolt, vend, left, crk, pole): o.scale = [HIDE]*3
out = os.environ['OUT']; r.resolution_x, r.resolution_y = 540, 960; hat.parent = hero['neck']
hid = [piano, thumb, cake, broom, coin, grape, roller, pig, pig2]
for o in hid: o.location.y = 30
L_ = dict(hero=hero, vil=vil, cap=capt, doc=doc, sni=sni); W = (sys.argv[sys.argv.index('--')+1].split(',') if '--' in sys.argv else L_)
for n in L_: put(L_[n], 0, 30)
for n in W:
    c = L_[n]; put(c, 0, 0, 0); close(c, 22, 4, 9.5, -1.6, fs=1); S.render.filepath = f'{out}/{n}.jpg'; bpy.ops.render.render(write_still=True); put(c, 0, 30)
