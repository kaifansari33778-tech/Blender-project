import json, sys, numpy as np
lo = np.load('lo60.npy'); hi = np.load('hi60.npy')
W = {w['i']: w for w in json.load(open('../../words.json', encoding='utf-8'))}
ids = [int(a) for a in sys.argv[1:]]
for i in ids:
    w = W[i]; a, b = w['f0'], max(w['f1'], w['f0'] + 6); m = lo[a:b].max()
    est = next((f for f in range(a, b) if lo[f] >= m - 6 and hi[f] < lo[f] - 18), None)
    strip = ' '.join(f"{f}:{int(lo[f])}/{int(hi[f])}" for f in range(a - 2, min(b, a + 26)))
    print(f"{i:3d} {w['w']:12s} f0 {a} f1 {w['f1']} est {est}  | {strip}")
