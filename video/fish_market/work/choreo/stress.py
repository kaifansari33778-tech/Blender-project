"""Choreographer: energy envelope of the locked voice, to find the stressed-syllable frame of trigger words."""
import json, numpy as np, wave, sys, os

def find_peaks(seg,prominence,distance):
    c=[i for i in range(1,len(seg)-1) if seg[i]>=seg[i-1] and seg[i]>seg[i+1]]
    keep=[]
    for i in c:
        # prominence: drop to the higher of the two surrounding minima before a higher peak
        l=i
        while l>0 and seg[l-1]<=seg[i]: l-=1
        r=i
        while r<len(seg)-1 and seg[r+1]<=seg[i]: r+=1
        base=max(seg[l:i+1].min(), seg[i:r+1].min())
        if seg[i]-base>=prominence: keep.append(i)
    keep.sort(key=lambda i:-seg[i]); out=[]
    for i in keep:
        if all(abs(i-j)>=distance for j in out): out.append(i)
    return np.array(sorted(out)),None
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
def envelope():
    w=wave.open(os.path.join(ROOT,'narration.wav')); sr=w.getframerate(); n=w.getnframes(); ch=w.getnchannels(); sw=w.getsampwidth()
    raw=np.frombuffer(w.readframes(n),dtype=np.uint8).reshape(-1,sw)
    pad=np.zeros((raw.shape[0],4),dtype=np.uint8); pad[:,1:1+sw]=raw if sw==3 else 0
    x=pad.view('<i4').reshape(-1,ch).mean(1)/2**31
    X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/sr); X[(fr<250)|(fr>3200)]=0; y=np.fft.irfft(X,len(x))
    win=int(sr*0.015); cs=np.cumsum(np.concatenate([[0],y*y])); e=np.sqrt(np.maximum(cs[win:]-cs[:-win],0)/win); e=np.concatenate([np.zeros(win//2),e])
    hop=sr//240; return e[::hop]          # 4 samples per video frame
if __name__=='__main__':
    env=envelope(); np.save(os.path.join(HERE,'env240.npy'),env)
    words=json.load(open(os.path.join(ROOT,'words.json'),encoding='utf-8'))
    db=20*np.log10(env+1e-6)
    out=[]
    for x in words:
        a,b=x['f0']*4,min(x['f1']*4+4,len(env))
        seg=env[a:b]
        pk,_=find_peaks(seg,prominence=seg.max()*0.12,distance=14)   # nuclei at least 3.5 frames apart
        if len(pk)==0: pk=np.array([int(seg.argmax())])
        nuclei=[]; onsets=[]
        prev=0
        for p in pk:
            lo=prev+int(np.argmin(seg[prev:p+1])) if p>prev else prev
            d=np.diff(seg[lo:p+1]); on=lo+(int(d.argmax()) if len(d) else 0)
            nuclei.append(round((a+p)/4,1)); onsets.append(round((a+on)/4,1)); prev=p
        out.append(dict(i=x['i'],w=x['w'],f0=x['f0'],f1=x['f1'],check=x['check'],onsets=onsets,nuclei=nuclei,
                        rel=[round(float(seg[p]/seg.max()),2) for p in pk]))
    json.dump(out,open(os.path.join(HERE,'syllables.json'),'w'),indent=0)
    for o in out: print(o['i'],o['w'],o['f0'],o['f1'],'on',o['onsets'],'nuc',o['nuclei'],o['rel'],'?' if o['check'] else '')
