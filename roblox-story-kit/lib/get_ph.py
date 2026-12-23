"""Download free CC0 Poly Haven assets: python get_ph.py <1k|2k> name[:hdri|model|tex] ..."""
import sys, os, json, urllib.request as u
def get(url):
    return u.urlopen(u.Request(url, headers={"User-Agent": "asset-fetch/1.0"}), timeout=60).read()
def save(url, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p): open(p, "wb").write(get(url))
res = sys.argv[1]
for a in sys.argv[2:]:
    n, k = a.split(":"); f = json.loads(get(f"https://api.polyhaven.com/files/{n}")); d = f"{os.path.dirname(os.path.abspath(__file__))}/ph/{n}"
    if k == "hdri": save(f["hdri"][res]["hdr"]["url"], f"{d}/{n}.hdr")
    elif k == "model":
        g = f["gltf"][res]["gltf"]; save(g["url"], f"{d}/{n}.gltf")
        for r, i in g["include"].items():
            assert ".." not in r; save(i["url"], f"{d}/{r}")
    else:
        for m, o in (("Diffuse", "diff"), ("nor_gl", "nor"), ("Rough", "rough")): save(f[m][res]["jpg"]["url"], f"{d}/{o}.jpg")
    print(n, "ok")
