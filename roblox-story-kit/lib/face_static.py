"""python face_static.py : renders fixed faces for crowds/statues into lib/tex/faces/<who>_<expr>.png"""
import os, json, base64, sys
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from story import e
os.makedirs(H+'/tex/faces', exist_ok=True)
JOBS = [(w, x) for w in (sys.argv[1:] or ('folk', 'folkw', 'folk2', 'folk3', 'folk4', 'folkw2', 'folkw3', 'mom', 'bro', 'mayor', 'hero')) for x in ('neutral', 'smile', 'happy', 'shock', 'scared', 'angry', 'grin', 'sad')]
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(); pg.goto(f'file:///{H}/face.html')
    for w, x in JOBS: open(f'{H}/tex/faces/{w}_{x}.png', 'wb').write(base64.b64decode(pg.evaluate('([w,q])=>{draw(w,q);return c.toDataURL().split(",")[1]}', [w, e(x)])))
    b.close()
print(len(JOBS), 'faces')
