"""Choreographer: per-frame voicing (150-900 Hz) and hiss (4-9 kHz) energy of the locked voice, dB, 60 per second -> lo60.npy, hi60.npy.
python bands.py            writes the npy files
python bands.py 5 8 10     prints the frames of those words (word start-4 .. end+2): lo, hi bars"""
import json, os, sys, wave, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
def load():
    w = wave.open(os.path.join(ROOT, 'narration.wav')); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels(); sw = w.getsampwidth()
    raw = np.frombuffer(w.readframes(n), dtype=np.uint8).reshape(-1, sw)
    pad = np.zeros((raw.shape[0], 4), dtype=np.uint8); pad[:, 1:1 + sw] = raw
    return pad.view('<i4').reshape(-1, ch).mean(1) / 2 ** 31, sr
def band(x, sr, lo, hi):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / sr); X[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(X, len(x))
    hop = sr // 60; nf = len(y) // hop
    e = np.sqrt((y[:nf * hop].reshape(nf, hop) ** 2).mean(1)); return 20 * np.log10(e + 1e-7)
if len(sys.argv) == 1:
    x, sr = load(); np.save(os.path.join(HERE, 'lo60.npy'), band(x, sr, 150, 900)); np.save(os.path.join(HERE, 'hi60.npy'), band(x, sr, 4000, 9000)); print('ok')
else:
    lo = np.load(os.path.join(HERE, 'lo60.npy')); hi = np.load(os.path.join(HERE, 'hi60.npy'))
    W = {w['i']: w for w in json.load(open(os.path.join(ROOT, 'words.json'), encoding='utf-8'))}
    SY = {s['i']: s for s in json.load(open(os.path.join(HERE, 'syllables.json')))}
    for a in sys.argv[1:]:
        i = int(a); w = W[i]; print(f"== {i} {w['w']} f0 {w['f0']} f1 {w['f1']}  onsets {SY[i]['onsets']} nuc {SY[i]['nuclei']} rel {SY[i]['rel']}")
        for f in range(w['f0'] - 4, w['f1'] + 2):
            l = lo[f]; h = hi[f]
            print(f"{f:5d} lo {l:6.1f} {'#' * max(0, int((l + 70) / 2)):35s} hi {h:6.1f} {'*' * max(0, int((h + 80) / 2))}")
