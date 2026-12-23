"""mix(): every voice line levelled to the same loudness, music and SFX duck under it -> -14 LUFS wav + voice/bed stems + a per-line audibility table"""
import subprocess, os, numpy as np
# your sound effects folder: SFX_DIR env var, else ../sfx next to lib
SF = os.environ.get('SFX_DIR', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sfx')).rstrip('/\\')+'/'; SR = 48000


def load(p, sr=16000, af=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, *(['-af', af] if af else []), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)


def level(x, sr=16000):
    """dB of the parts that are actually sounding"""
    n = sr//20; e = np.array([np.mean(x[i:i+n]**2) for i in range(0, max(1, len(x)-n), n)])+1e-12; return 10*np.log10(e[e > e.max()*10**-2.2].mean())


def mix(segs, sfx, music, track, dur, out, target=-14, duck=12):
    """segs = tl.SEG; sfx = [(file under mixkit, start, dB, skip, length[, filter])]; music = [(track in, track out, start, dB[, filter])]. target = voice level, duck = ratio of the sidechain"""
    a, f = [], []; cache = {}; E = []
    for s in segs:
        v = cache.setdefault(s[0], load(f'vo/{s[0]}.mp3')); E.append((f'vo/{s[0]}.mp3', s[3], target-level(v[int(s[1]*16000):int(s[2]*16000)]), s[1], s[2]-s[1], '', 0))
    E += [(SF+s[0], s[1], s[2], s[3], s[4], ','+s[5] if len(s) > 5 else '', 1) for s in sfx]+[(track, m[2], m[3], m[0], m[1]-m[0], ','+m[4] if len(m) > 4 else '', 2) for m in music]
    for e in [e for e in E if not os.path.exists(e[0])]: print('missing, skipped:', e[0])
    E = [e for e in E if os.path.exists(e[0])]
    for i, (p, t, g, s, d, x, kind) in enumerate(E):
        a += ['-i', p]; lead = 'silenceremove=start_periods=1:start_threshold=-45dB,' if kind == 1 else ''; fo = .03 if kind == 0 else min(.15, d/3) if kind == 1 else .05
        f.append(f'[{i}]aformat=sample_rates={SR}:channel_layouts=stereo,{lead}atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.005,afade=t=out:st={max(0, d-fo)}:d={fo}{x},volume={g}dB,adelay={int(t*1000)}:all=1[e{i}]')
    # an empty bus (no music or no sfx files yet) becomes silence
    bus = lambda k, o, x: f.append(''.join(f'[e{i}]' for i, e in enumerate(E) if e[6] == k)+f"amix=inputs={sum(e[6] == k for e in E)}:normalize=0:duration=longest,{x}apad,atrim=0:{dur}[{o}]" if any(e[6] == k for e in E) else f"anullsrc=r={SR}:cl=stereo,atrim=0:{dur}[{o}]")
    bus(0, 'vo', 'highpass=f=85,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-24dB:ratio=4:attack=4:release=90:makeup=5dB,alimiter=limit=0.9:level=0,'); bus(1, 'fx', ''); bus(2, 'mu', '')
    # bass keeps pumping under the voice, only the band above 200 Hz moves away
    f += ['[vo]asplit=4[v][k1][k2][k3]', '[mu]acrossover=split=200[lo][hi]', '[lo][k3]sidechaincompress=threshold=0.03:ratio=2.5:attack=8:release=140[l]', f'[hi][k1]sidechaincompress=threshold=0.016:ratio={duck}:attack=8:release=160[h]', '[l][h]amix=inputs=2:normalize=0[m]', '[fx][k2]sidechaincompress=threshold=0.03:ratio=5:attack=4:release=120[x]', '[m][x]amix=inputs=2:normalize=0[bed]', '[v]asplit=2[v1][v2]', '[bed]asplit=2[b1][b2]',
          '[v1][b1]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]']
    open('mix_filter.txt', 'w').write(';\n'.join(f)); subprocess.run(['ffmpeg', '-v', 'error', '-y', *a, '-/filter_complex', 'mix_filter.txt', '-map', '[o]', out, '-map', '[v2]', 'stem_voice.wav', '-map', '[b2]', 'stem_bed.wav'], check=True)
    band = 'highpass=f=250,lowpass=f=5000'; v, b = load('stem_voice.wav', af=band), load('stem_bed.wav', af=band)
    for s in segs: i, j = int(s[3]*16000), int((s[3]+s[2]-s[1])*16000); d = level(v[i:j])-10*np.log10(np.mean(b[i:j]**2)+1e-12); print(f'{s[3]:5.1f}s voice {level(v[i:j]):6.1f} dB, over music+sfx {d:5.1f} dB {"" if d > 9 else "<-- LOW"}  {s[5][:40]}')
