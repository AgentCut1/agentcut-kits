# python pop.py SEC (after film.py movie, which writes out/al): finds things that pop in or out: a blob that is there in one drawing and was nowhere near in the one before (or the reverse). Prints the worst shots, writes out/pop.txt
import cv2, numpy as np, json, os, sys; from multiprocessing import Pool
K = np.ones((13, 13), np.uint8)
def al(p): return (cv2.imread(p, 0) > 128).astype(np.uint8)
def blobs(a, b):   # biggest piece of b that does not come near a
    n, L, S, _ = cv2.connectedComponentsWithStats(b, connectivity=8); A = cv2.dilate(a, K); best = (0, 0, 0)
    for i in range(1, n):
        x, y, w, h, s = S[i]
        if s < 160 or x <= 1 or y <= 1 or x + w >= 479 or y + h >= 269: continue
        if not (A[L == i]).any(): best = max(best, (int(s), int(x + w // 2), int(y + h // 2)))
    return best
def one(m):
    d = 'out/al'; F = [q for q in (f"{m['id']}_{k:03d}.png" for k in range(m['n'])) if os.path.exists(f'{d}/{q}')]; o = m['o']; H = o.get('hit', ()); out = []; pr = None
    if len(F) < 3: return []
    for q in F:
        k = int(q[-7:-4]); a = al(f'{d}/{q}')
        if pr is not None and k:
            for tag, (s, x, y) in (('in', blobs(pr, a)), ('out', blobs(a, pr))):
                if s and not any(-.1 < k / 12 - h < .55 for h in H): out.append((s, m['id'], tag, round(k / 12, 2), x * 4, y * 4))
            j = int(np.abs(a.astype(int) - pr).sum())
            if j > 26000 and not any(-.1 < k / 12 - h < .3 for h in H): out.append((j // 10, m['id'], 'jump', round(k / 12, 2), 0, 0))
        pr = a
    return out
if __name__ == '__main__':
    M = [m for s in sys.argv[1:] for m in json.load(open(f'frames/F/{s}.json'))]
    with Pool(6) as p: R = sorted((r for q in p.imap_unordered(one, M, 4) for r in q), reverse=True)
    best = {}
    for r in R: best.setdefault(r[1], []).append(r)
    open('out/pop.txt', 'w').write('\n'.join(f"{k} " + ' '.join(f'{t}@{q}({x},{y})={s}' for s, _, t, q, x, y in v[:4]) for k, v in best.items())); print(len(M), 'shots,', len(best), 'with a pop'); print(open('out/pop.txt').read()[:5000])
