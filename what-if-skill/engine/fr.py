# Film renderer. blender -P fr.py -- <section> [list|still|render] [ids...]
# section files (film_XX.py) call sh(anchor words, set, cam(...), draw, options). Shot start = the moment the anchor words are spoken.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sets import *; import re, hashlib, look, warp
FR = HERE + '/frames/F'; W_ = json.load(open(ROOT + 'vo2/words.json')); nz = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()); WN = [nz(w[2]) for w in W_]; SHOTS = []; _c = [0]
def cam(x=0, z=1.2, H=2.0, d=4.5, y=0, yaw=0, up=0): return dict(x=x, z=z, H=H, d=d, y=y, yaw=yaw, up=up)
def start_at(t): _c[0] = next(i for i, w in enumerate(W_) if w[0] >= t - .01)
def sh(anchor, set_, cm, draw, dt=-.06, sa=None, **o):
    """anchor = words from the narration, found after the previous shot's anchor. '+1.2 text' = 1.2 s after that anchor"""
    if isinstance(anchor, str) and anchor[0] == '@': t0 = float(anchor[1:]); tag = f'{SEC}{int(t0):04d}_at'; _c[0] = next(i for i, w in enumerate(W_) if w[0] >= t0 - .01)
    elif isinstance(anchor, (int, float)): t0 = SHOTS[-1]['t'] + anchor; tag = SHOTS[-1]['id'] + 'x'
    else:
        a = [nz(w) for w in anchor.split() if nz(w)]; i = next((i for i in range(_c[0], len(WN) - len(a) + 1) if WN[i:i + len(a)] == a), None)
        if i is None: raise SystemExit(f'ANCHOR NOT FOUND: {anchor} | after: ' + ' '.join(w[2] for w in W_[_c[0]:_c[0] + 30]))
        _c[0] = i + 1; t0 = W_[i][0] + dt; tag = f"{SEC}{int(t0):04d}_" + '_'.join(a[:3])
    while any(s['id'] == tag for s in SHOTS): tag += 'x'
    SHOTS.append(dict(id=tag, t=round(t0 * 25) / 25, set=set_, sa=sa or {}, cam=cm, draw=draw, o=o, num=isinstance(anchor, (int, float)))); return SHOTS[-1]
def close(end):   # durations; a run of action shots that does not fit is squeezed, a very long shot gets a punch-in cut
    N_ = len(SHOTS); T_ = [s['t'] for s in SHOTS] + [end]; i = 0
    while i < N_:
        j = i + 1
        while j < N_ and SHOTS[j].get('num'): j += 1
        if j - i > 1 and T_[j] - T_[j - 1] < LAST:   # wanted: every shot its own length, the last one LAST seconds
            want = T_[j - 1] - T_[i] + LAST; have = T_[j] - T_[i]; k = have / want; LACK.append((T_[i], T_[j], round(want - have, 2)))
            for q in range(i + 1, j): SHOTS[q]['t'] = round((T_[i] + (T_[q] - T_[i]) * k) * 25) / 25
        i = j
    for i, s in enumerate(SHOTS):
        s['dur'] = round((SHOTS[i + 1]['t'] if i + 1 < N_ else end) - s['t'], 3)
        if s['dur'] > 3.2 and 'cut' not in s['o']: s['o']['cut'] = round(s['dur'] * .5, 2)
SETV = dict(shelfroom=100, store=100); LOOKV = 6; LAST = .85; LACK = []
def stage(s, spp=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); K._M.clear(); S = Shot.__new__(Shot); S.sc = eevee((1920, 1080), spp); c = s['cam']; F = 720 * c['d'] / c['H']; S.n = s['id']; S.L = {}; S.pre = {}; S.out = f"{FR}/{s['id']}"; os.makedirs(S.out, exist_ok=True); S.CZ = c['z'] + c['up']
    o = K.camera(F, c['z'] + c['up'], 640, 360 - c['up'] * F / c['d']); th = math.radians(c['yaw']); C.fwd = Vector((-math.sin(th), math.cos(th), 0)); o.location = (c['x'] - C.fwd.x * c['d'], c['y'] - C.fwd.y * c['d'], c['z'] + c['up']); o.rotation_euler = (math.pi / 2, 0, th); P.CY[0] = c['yaw']; S.camo = o; S.sy = o.data.shift_y
    m = s['o'].get('light') or LT.get(s['set'], 'day'); top, bot, amb, ac, az, el, en, shd, hz, rim = LIGHT[m]; M.HAZE[0] = hz; sky(top, bot, amb, ac); sun(az, el, en); FL = S.mats(); C.FL = FL; C.lm = m; mats(shd, rim, .5); C.vox = s['o'].get('vox') or float(np.clip(.0050 + .0017 * c['H'], .0062, .016)); C.H = c['H']; C.CZ = c['z'] + c['up']; C.D = c['d']; C.CX = c['x']; s['light'] = m
    C.shd = shd; C.LMP = []; SETS[s['set']](shd, **s['sa']); px = s['o'].get('ink', 1.0); S.layer('bg', 1.35 * px * (c['d'] + s['o'].get('bgd', 4)) / F, {'night': '#171B34', 'rain': '#1D2138', 'warmn': '#1D1A2C', 'yel': '#4A3A22', 'yeld': '#241E1A', 'shop': '#2A1A2A'}.get(m, '#43394A')); S.layer('act', 2.0 * px * c['d'] / F * s['o'].get('aink', 1)); return S
LT = dict(back='yel', hall='yel', holes='yel', brick_='yel', conc='yel', socks='yel', lost='yel', shelves='yel', store='night', cole_='shop', vaultin='yel', carpark='rain', cityhall='cold', booth='cold', theatre='cold', kitchen='home', studio='home', court='home', office='dusk', bedroom='dusk', museum='night', stadium='rain', rows='rain', masks='dusk')
def drawings(s): n = int(math.ceil(s['dur'] * 12)) + 1; return min(n, s['o'].get('loop') or n)
def draw_(S, s, f):
    C.rt = next((q + .004 for q in s['o'].get('hit', ()) if 0 <= q - f / 12 < .045), f / 12); C.shot = (s['o'], s['dur']); C.dt = C.t = warp.warp(C.rt, s['o'], s['dur']) * s['o'].get('slow', 1); C.T = s['t'] + f / 12; C.dur = s['dur']; C.cam = s['cam']; C.HP = getattr(C, 'HP', {}) if f else {}; S.only(['act']); S.clear('act'); s['draw'](C.t); S.grab(S.L['act'][0])
    if C.HP: json.dump(list(C.HP.items()), open(f"{FR}/{s['id']}/hp.json", 'w'))   # where on screen each blow lands
def meta(s): return dict(id=s['id'], t=s['t'], dur=s['dur'], n=drawings(s), H=s['cam']['H'], light=s['o'].get('light') or LT.get(s['set'], 'day'), set=s['set'], o={k: v for k, v in s['o'].items() if k not in ('light', 'vox')})
def bgkey(s): return hashlib.md5(json.dumps([LOOKV + SETV.get(s['set'], 0), s['set'], s['sa'], s['cam'], s['o'].get('light'), s['o'].get('ink')], sort_keys=True).encode()).hexdigest()[:10]
try: import msvcrt
except ImportError: msvcrt = None   # not Windows: one worker at a time, see film.py
_lk = open(HERE + '/gpu.lock', 'a+')
def one_gpu(S, *a):   # several workers build meshes, only one renders on the GPU at a time
    if not msvcrt: return S.render(*a)
    while 1:
        try: _lk.seek(0); msvcrt.locking(_lk.fileno(), msvcrt.LK_NBLCK, 1); break
        except OSError: time.sleep(.02)
    try: S.render(*a)
    finally: _lk.seek(0); msvcrt.locking(_lk.fileno(), msvcrt.LK_UNLCK, 1)
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; part = next((q for q in a if q.startswith('w=')), 'w=0/1'); a = [q for q in a if q != part]; wi, wn = map(int, part[2:].split('/')); SEC = a[0]; ns = dict(globals()); exec(compile(open(f'{HERE}/bk.py', encoding='utf8').read(), 'bk.py', 'exec'), ns); exec(compile(open(f'{HERE}/nk.py', encoding='utf8').read(), 'nk.py', 'exec'), ns); exec(compile(open(f'{HERE}/rich.py', encoding='utf8').read(), 'rich.py', 'exec'), ns); exec(compile(open(f'{HERE}/miko.py', encoding='utf8').read(), 'miko.py', 'exec'), ns); exec(compile(open(f'{HERE}/miko2.py', encoding='utf8').read(), 'miko2.py', 'exec'), ns); exec(compile(open(f'{HERE}/v3.py', encoding='utf8').read(), 'v3.py', 'exec'), ns); exec(compile(open(f'{HERE}/film_{SEC}.py', encoding='utf8').read(), f'film_{SEC}.py', 'exec'), ns); close(ns['END']); os.makedirs(FR, exist_ok=True); wi == 0 and json.dump([meta(s) for s in SHOTS], open(f'{FR}/{SEC}.json', 'w')); d = [s['dur'] for s in SHOTS]
    print('F LIST', SEC, len(SHOTS), 'shots, mean', round(np.mean(d), 2), 'median', round(np.median(d), 2), 'max', max(d), 'drawings', sum(drawings(s) for s in SHOTS), flush=True); md = a[1] if len(a) > 1 else 'list'
    if md == 'list': [print('F LACK', *q, flush=True) for q in LACK]; [print('F ', s['id'], s['t'], s['dur'], flush=True) for s in SHOTS]
    else:
        pick_ = [s for s in SHOTS if not [q for q in a[2:] if q != '-f'] or any(q in s['id'] for q in a[2:])][wi::wn]
        for s in pick_:
            t0 = time.time(); key = bgkey(s); out = f"{FR}/{s['id']}"; src = hashlib.md5((str(s['draw'].__code__.co_code) + str(s['draw'].__code__.co_consts)).encode()).hexdigest()
            try:
                if md == 'render' and '-f' not in a and os.path.exists(out + '/done') and open(out + '/done').read() == f'r3 {key} {drawings(s)}': continue
                if md == 'dry': S = stage(s); bpy.app.driver_namespace.pop('redraw', 0); [draw_(S, s, q) for q in {0, drawings(s) // 4, drawings(s) // 2, drawings(s) * 3 // 4, drawings(s) - 1}]; bpy.app.driver_namespace.get('redraw') and print('F RUNS', s['id'], flush=True); continue
                S = stage(s); cb = f'{FR}/bg_{key}.png'
                if not os.path.exists(cb) and s['set'] in getattr(C, 'EV', ()): one_gpu(S, ['bg'], 'bg', False); os.replace(out + '/bg.png', cb)
                if not os.path.exists(cb): ls = look.relight(S, s['light'], s['cam'], C.LMP); look.cyc(S.sc, 1); one_gpu(S, ['bg'], 'bg', False); look.cyc(S.sc, 0); look.unlight(S, ls); os.replace(out + '/bg.png', cb)
                open(out + '/bg.txt', 'w').write(key); t1 = time.time()
                if md == 'time':
                    import mkscene; tt = time.time(); [draw_(S, s, f) for f in range(3)]; tb = time.time(); [S.render(['act'], 'act_tt', True) for _ in range(3)]; print('F TIME', s['id'], 'build', round((tb - tt) / 3, 2), 'render', round((time.time() - tb) / 3, 2), flush=True); os.remove(out + '/act_tt.png'); fs = 1
                elif md == 'still': f = int(min(s['dur'] * .6, s['dur'] - .05) * 12); f = min(f, drawings(s) - 1); draw_(S, s, f); one_gpu(S, ['act'], f'act_{f:03d}', True); fs = 1
                else:
                    fs = drawings(s)
                    for f in range(fs): draw_(S, s, f); one_gpu(S, ['act'], f'act_{f:03d}', True)
                    open(out + '/done', 'w').write(f'r3 {key} {fs}')
                print('F', s['id'], 'bg', round(t1 - t0, 1), 'act', fs, round((time.time() - t1) / fs, 2), flush=True)
            except Exception as e: import traceback; print('Error', s['id'], repr(e), traceback.format_exc().replace('\n', ' | ')[-700:], flush=True)
    print('F DONE', flush=True)
