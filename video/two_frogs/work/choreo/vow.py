import json,sys,numpy as np,os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
W={w['i']:w for w in json.load(open(os.path.join(ROOT,'words.json')))}
lo=np.load(os.path.join(HERE,'lo60.npy')); hi=np.load(os.path.join(HERE,'hi60.npy'))
SY={s['i']:s for s in json.load(open(os.path.join(HERE,'syllables.json')))}
def auto(i):
    w=W[i]; a,b=w['f0'],w['f1']; m=lo[a:b].max()
    for f in range(a,b):
        if lo[f]>=m-9 and hi[f]<lo[f]-6: return f
    return a
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):
        w=W[i]; a,b=w['f0'],w['f1']
        print(f"== {i} {w['w']} f{a}-{b} auto {auto(i)} nuc {[float(x) for x in SY[i]['nuclei']]} rel {SY[i]['rel']}")
        print('  '+' '.join(f"{f%1000:>3}" for f in range(a-3,b+1)))
        print('lo'+' '.join(f"{int(lo[f]):>3}" for f in range(a-3,b+1)))
        print('hi'+' '.join(f"{int(hi[f]):>3}" for f in range(a-3,b+1)))
