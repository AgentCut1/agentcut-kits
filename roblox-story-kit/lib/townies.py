"""Town story cast (no names, ever): mom (grey bun, patched coat), bro (younger brother, messy orange hair like the hero), mayor (top hat, plum coat).
The hero "I" is Thirteen from cast.py with cape and badge hidden. Import after kit + cast. Faces: static_face(P, FACES+'mom_sad.png') etc."""
from kit import *
from folk import *
import cast
FACES = D+'/tex/faces/'
for o in (cast.hcape, cast.emb): o.scale = [.0001]*3
cast.hface.image = bpy.data.images.load(FACES+'hero_neutral.png', check_existing=True)
mom = person('mom', 1, skin='#f0c8a8', top='#8a7a6a', legs='#4a4a52', hair='bun', hcol=('#8a8a8a', '#d8d8d8'), coat='#6a5a7a', scale=.92); static_face(mom, FACES+'mom_smile.png')
bro = person('bro', 2, skin='#f0b98c', top='#2c6fb8', legs='#2c4270', hair='messy', hcol=('#5e1a0c', '#ff8a2b'), scale=.95); static_face(bro, FACES+'bro_grin.png')
mayor = person('mayor', 3, skin='#e8b48e', top='#4a2a5a', legs='#1f2430', hair='short', hcol=('#3a2a20', '#6a5040'), hat='top', coat='#3a1c4a', scale=1.12); static_face(mayor, FACES+'mayor_grin.png')


def crowd(n, seed=100, stone=False):
    """n random townsfolk; stone=True makes cheap statues"""
    out = []
    for i in range(n):
        p = person(f'tf{seed+i}', seed+i); p['look'] = ('folk', 'folkw', 'folk2', 'folkw2', 'folk3', 'folkw3', 'folk4')[(seed+i) % 7]; static_face(p, FACES+p['look']+'_smile.png')  # p['look'] picks the face set: FACES+p['look']+'_grin.png'
        if stone: stone_all(p)
        out.append(p)
    return out
