"""Word times for the film. The pictures are timed from words.json.
python voice.py fake script.txt            no voice yet: even timing, 2.7 words a second
python voice.py real script.txt voice.mp3  your voice: finds when every word is said (needs openai-whisper)"""
import sys, os, re, json, subprocess, difflib, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); O = H + '/vo2'; nz = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def fit(script, heard):
    """give every script word the time of the same heard word; words that were misheard are spread between their neighbours"""
    t = [None] * len(script); a = [nz(w) for w in script]; b = [nz(w[2]) for w in heard]
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): t[i + k] = (heard[j + k][0], heard[j + k][1])
    ok = [i for i, q in enumerate(t) if q]
    if len(ok) < .7 * len(script): raise SystemExit(f'only {len(ok)} of {len(script)} words match: is this the right script for this voice?')
    end = heard[-1][1]; i = 0
    while i < len(t):
        if t[i]: i += 1; continue
        j = i
        while j < len(t) and not t[j]: j += 1
        a0 = t[i - 1][1] if i else 0; a1 = t[j][0] if j < len(t) else end; d = max(.02, a1 - a0) / (j - i)
        for k in range(i, j): t[k] = (a0 + d * (k - i), a0 + d * (k - i + 1))
        i = j
    return [[round(x, 3), round(y, 3), w] for (x, y), w in zip(t, script)]
if __name__ == '__main__':
    md = sys.argv[1]; W = open(sys.argv[2], encoding='utf8').read().split(); os.makedirs(O, exist_ok=True); W = [w for w in W if nz(w)]
    if md == 'fake':
        t = .15; out = []
        for w in W: out.append([round(t, 3), round(t + .3, 3), w]); t += .37 + (.35 if w[-1] in '.?!' else 0)
        end = t + .6; env = np.zeros(int(end * 25) + 25)
        if os.path.exists(O + '/voice.wav'): os.remove(O + '/voice.wav')
    else:
        import whisper
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sys.argv[3], '-ac', '1', '-ar', '48000', O + '/voice.wav'], check=True)
        r = whisper.load_model('base').transcribe(O + '/voice.wav', word_timestamps=True, fp16=False, initial_prompt=' '.join(W[:150]))
        out = fit(W, [[w['start'], w['end'], w['word'].strip()] for s in r['segments'] for w in s['words']])
        raw = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', O + '/voice.wav', '-f', 's16le', '-ac', '1', '-ar', '48000', '-'], capture_output=True, check=True).stdout, np.int16).astype(np.float32); n = len(raw) // 1920
        env = np.sqrt((raw[:n * 1920].reshape(n, -1) ** 2).mean(1)); env = np.clip(env / max(1, np.percentile(env, 95)), 0, 1); end = len(raw) / 48000
    json.dump(out, open(O + '/words.json', 'w')); json.dump([out[0][0], round(end, 3)], open(O + '/secs.json', 'w')); np.save(O + '/env25.npy', env)
    print(len(out), 'words,', round(end, 1), 'seconds')
