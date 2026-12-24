# Mix the video-16 cartoon: VO + music sections (TOI-style funk bed with stop-downs) + SFX on picture cues.
import subprocess, numpy as np, sys
SR = 48000
def load(p, ss=0, t=None):
    a = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', p, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
D = 127.6; N = int(D * SR)
out = np.zeros((N, 2), np.float32); mus = np.zeros((N, 2), np.float32)
db = lambda x: 10 ** (x / 20)
def put(buf, x, t, g=0.0):
    i = int(t * SR); j = min(N, i + len(x))
    if j > i: buf[i:j] += x[:j - i] * db(g)
import os
vo = load(os.environ.get('VO', 'voice.mp3')); put(out, vo, 0, 0)
M = os.environ.get('MUSIC', 'music/')  # your own licensed tracks
# music sections: [start, end, file, offset in file]
SEC = [(0, 42.35, 'DaDaDum.mp3', 0), (42.4, 86.5, 'Sly Sky.mp3', 0), (86.5, 100.9, 'No Rush.mp3', 8), (100.9, 114.4, 'DaDaDum.mp3', 50), (114.4, 126.45, 'Faszo.mp3', 0)]
for a, b, f, off in SEC:
    x = load(M + f, off, b - a + .05); n = len(x); fade = int(.03 * SR)
    env = np.ones(n, np.float32); env[:fade] = np.linspace(0, 1, fade); env[-int(.25 * SR):] = np.linspace(1, 0, int(.25 * SR))
    put(mus, x * env[:, None], a)
# stop-downs before punchlines: (start, end) music silent
STOP = [(18.55, 19.0), (19.35, 19.9), (40.95, 41.5), (58.85, 59.5), (70.0, 70.4), (79.8, 81.55), (104.85, 105.7), (111.4, 112.0)]
env = np.ones(N, np.float32); r = int(.04 * SR)
for a, b in STOP:
    i, j = int(a * SR), int(b * SR); env[i:j] = 0; env[i - r:i] = np.minimum(env[i - r:i], np.linspace(1, 0, r)); env[j:j + r] = np.minimum(env[j:j + r], np.linspace(0, 1, r))
mus *= env[:, None]
# music level: -12 dB under the voice (VO is ~-16 LUFS raw, music files ~-14)
out += mus * db(-15)
S = {k: load(f'sfx/{k}.wav') for k in ['ui_pop_wide', 'ui_pop_blip', 'ui_pop_soft', 'swish_flick', 'whoosh_fast_whip', 'knock_wood', 'mallet_glock', 'mallet_up4', 'cut_hit_punch', 'fit_pop_mouth_plop', 'logo_sting_soft_bloom', 'drip_plink']}
cue = lambda k, t, g=-6, lead=0: put(out, S[k], t - lead, g)
for t in [6.0, 25.1, 36.3, 42.5, 60.0, 90.4, 101.0, 114.5]: cue('ui_pop_wide', t, -8)
for t in [25.0, 36.2, 42.4, 59.9, 71.6, 90.3, 95.1, 96.6, 100.9, 114.4]: cue('whoosh_fast_whip', t, -14, .116)
for t in [9.45, 16.97, 107.6, 109.06]: cue('swish_flick', t, -6)
for t in [10.4, 17.99, 110.42]: cue('knock_wood', t, -4)
for t in [19.9, 111.95]: cue('mallet_glock', t, -10); cue('knock_wood', t + .12, -10)
cue('ui_pop_soft', 13.4, -8); cue('mallet_glock', 13.68, -8); cue('mallet_glock', 13.88, -11)
for t in [17.6, 39.5, 41.2, 42.6, 50.6, 52.9, 54.4, 55.6, 57.6, 62.6, 86.7, 90.5, 103.4, 106.5, 107.4, 107.75, 108.1, 108.4]: cue('ui_pop_soft', t, -10)
for i in range(8): cue('ui_pop_blip', 39.55 + i * .1, -14)
for i in range(6): cue('ui_pop_blip', 50.7 + i * .17, -14)
for i in range(4): cue('drip_plink', 62.85 + i * .25, -14)
cue('fit_pop_mouth_plop', 87.9, -6)
cue('cut_hit_punch', 105.6, -4); cue('cut_hit_punch', 108.5, -9)
cue('mallet_up4', 108.8 + .0, -8, .336)
for t in [36.6, 37.3, 38.0, 39.6, 40.0, 40.4]: cue('fit_pop_mouth_plop', t, -16)
cue('logo_sting_soft_bloom', 126.95, -10, .139)
pk = np.abs(out).max(); print('peak', pk)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'cartoon16_mix.wav'], input=out.tobytes(), check=True)
print('ok')
