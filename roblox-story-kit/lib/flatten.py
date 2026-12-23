"""Calmer intonation without regenerating: python flatten.py <ep> [k=0.7] [semitones=0]
Squeezes the pitch swing of <ep>/out/voice.wav toward its median (k=1 unchanged, 0 = monotone), optional shift,
PSOLA keeps every word's timing. Keeps the original as out/voice_raw.wav. Run with the shz venv (parselmouth)."""
import sys, os, shutil, subprocess, numpy as np, parselmouth
from parselmouth.praat import call
EP = sys.argv[1]; k = float(sys.argv[2]) if len(sys.argv) > 2 else .7; sh = float(sys.argv[3]) if len(sys.argv) > 3 else 0
raw = EP+'/out/voice_raw.wav'
if not os.path.exists(raw): shutil.copy(EP+'/out/voice.wav', raw)
snd = parselmouth.Sound(raw); man = call(snd, 'To Manipulation', .01, 65, 400); tier = call(man, 'Extract pitch tier')
n = call(tier, 'Get number of points'); P = [(call(tier, 'Get time from index', i), call(tier, 'Get value at index', i)) for i in range(1, n+1)]
med = float(np.median([f for _, f in P])); call(tier, 'Remove points between', 0, snd.duration)
for t, f in P: call(tier, 'Add point', t, med*2**(sh/12)*(f/med)**k)
call([tier, man], 'Replace pitch tier'); out = call(man, 'Get resynthesis (overlap-add)'); out.save(EP+'/out/voice.wav', 'WAV')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', EP+'/out/voice.wav', '-af', 'highpass=f=80,acompressor=threshold=-22dB:ratio=3:attack=4:release=90,loudnorm=I=-15:TP=-1.5', '-b:a', '192k', EP+'/out/voice.mp3'], check=True)
assert abs(out.duration-snd.duration) < .02, (out.duration, snd.duration)
print(f'{EP}: median {med:.0f} Hz, swing x{k}, shift {sh:+} st, {n} pitch points, {out.duration:.1f}s')
