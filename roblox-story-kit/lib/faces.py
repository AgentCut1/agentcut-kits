"""python faces.py <episode dir> : faces.json -> faces/<who>_####.png (plus art.html textures)"""
import sys, json, base64, os
from playwright.sync_api import sync_playwright
d = sys.argv[1]; D = json.load(open(f'{d}/faces.json')); here = os.path.dirname(os.path.abspath(__file__)); seen = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(); pg.goto(f'file:///{here}/face.html')
    for who, fr in D.items():
        for i, q in (enumerate(fr) if isinstance(fr, list) else ((int(a), b) for a, b in fr.items())):
            if q.get('dizzy', 0) > .5: q['spin'] = i*.25
            k = who+json.dumps(q, sort_keys=True)
            if k not in seen: seen[k] = base64.b64decode(pg.evaluate('([w,q])=>{draw(w,q);return c.toDataURL().split(",")[1]}', [who, q]))
            open(f'{d}/faces/{who}_{i:04d}.png', 'wb').write(seen[k])
    b.close()
print(len(seen), 'unique faces')
