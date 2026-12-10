# zoom sheets: one row per word start, 0.25 s before to 0.45 s after, 1.2 px/ms; red = current t0, green = aligner/recogniser estimates
import sys, json, glob, numpy as np, aio
from PIL import Image, ImageDraw, ImageFont
x,sr=aio.read("../narration.wav",16000)
W=json.load(open("final_words_snap.json")); M=json.load(open("merged.json"))["W"]
F=[json.load(open(p)) for p in sorted(glob.glob("fa_*.json"))]
ids=[int(v) for v in sys.argv[2].split(",")]; out=sys.argv[1]
f=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",14); PX=1.2; rows=[]
for i in ids:
    w=W[i-1]; c=w["t0"]; t0=max(0.0,c-0.25); t1=t0+0.7
    seg=x[int(t0*sr):int(t1*sr)]; n=256; hop=16
    fr=np.lib.stride_tricks.sliding_window_view(np.pad(seg,(n//2,n//2)),n)[::hop][:len(seg)//hop]*np.hanning(n)
    S=20*np.log10(np.abs(np.fft.rfft(fr,512,axis=1))+1e-6); S=np.clip((S-S.max()+70)/70,0,1)
    Wd=int(len(S)*PX); H=160
    img=Image.fromarray((255*(1-S.T[::-1])).astype(np.uint8)).resize((Wd,H)).convert("RGB")
    can=Image.new("RGB",(Wd,H+90),"white"); can.paste(img,(0,20)); d=ImageDraw.Draw(can)
    e=np.sqrt(np.convolve(seg**2,np.ones(64)/64,"same"))[::16]; e=20*np.log10(e+1e-6); e=np.clip((e+60)/55,0,1)
    d.line([(k*PX,H+80-e[k]*60) for k in range(len(e))],fill="blue")
    # voicing: normalised autocorrelation peak (lag 2.5-12 ms), 30 ms window every 5 ms; orange line high = voiced
    vv=[]
    for k in range(0,len(seg)-480,80):
        fr_=seg[k:k+480]-seg[k:k+480].mean(); den=(fr_*fr_).sum()+1e-9
        ac=np.correlate(fr_,fr_,"full")[479:]; vv.append(max(0,ac[40:192].max()/den) if (fr_*fr_).mean()>1e-6 else 0)
    d.line([((k*5+15)*PX,H+80-v*60) for k,v in enumerate(vv)],fill=(230,120,0),width=2)
    for ms in range(0,700,10):
        X=ms*PX; big=(round(t0*1000+ms)%100==0); d.line([(X,H+90-(12 if big else 4)),(X,H+90)],fill="black")
        if big: d.text((X+2,H+66),"%.1f"%(t0+ms/1000),fill="black",font=f)
    for q in [ff["t"][str(i)][0] for ff in F if str(i) in ff["t"]]+[M[i-1]["t0"]]:
        X=(q-t0)*1000*PX; d.line([(X,H+5),(X,H+20)],fill=(0,150,0),width=2)
    for v in W:
        if t0<=v["t0"]<=t1:
            X=(v["t0"]-t0)*1000*PX; d.line([(X,15),(X,H+20)],fill="red" if v["i"]==i else (255,150,150)); d.text((X+3,0),"%d %s %.3f"%(v["i"],v["w"],v["t0"]),fill="red",font=f)
    rows.append(can)
Wm=max(r.width for r in rows); sheet=Image.new("RGB",(Wm,sum(r.height+6 for r in rows)),"grey"); y=0
for r in rows: sheet.paste(r,(0,y)); y+=r.height+6
sheet.save(out)
