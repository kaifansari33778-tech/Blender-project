import sys, json, glob, numpy as np, aio
from PIL import Image, ImageDraw, ImageFont
t0,t1=float(sys.argv[1]),float(sys.argv[2]); out=sys.argv[3]
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
seg=x[int(t0*sr):int(t1*sr)]
n=256; hop=16  # 1 ms hop
fr=np.lib.stride_tricks.sliding_window_view(np.pad(seg,(n//2,n//2)),n)[::hop]*np.hanning(n)
S=20*np.log10(np.abs(np.fft.rfft(fr,512,axis=1))+1e-6)
S=np.clip((S-S.max()+70)/70,0,1)
PX=float(sys.argv[4]) if len(sys.argv)>4 else 1.6
Wd=int(len(S)*PX); H=420
img=Image.fromarray((255*(1-S.T[::-1])).astype(np.uint8)).resize((Wd,H-120)).convert("RGB")
can=Image.new("RGB",(Wd,H+60),"white"); can.paste(img,(0,60)); d=ImageDraw.Draw(can)
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",15)
# envelope
e=np.sqrt(np.convolve(seg**2,np.ones(64)/64,"same"))[::16]; e=20*np.log10(e+1e-6); e=np.clip((e+60)/55,0,1)
pts=[(i*PX,H+55-e[i]*110) for i in range(len(e))]; d.line(pts,fill="blue")
for ms in range(0,int((t1-t0)*1000)+1,10):
    X=ms*PX; big=(round((t0*1000+ms))%100==0)
    d.line([(X,H+60-(14 if big else 5)),(X,H+60)],fill="black")
    if big: d.text((X+2,H+30),"%.1f"%(t0+ms/1000),fill="black",font=f)
try: W=json.load(open("final_words_snap.json")); key="t0"
except Exception: W=None
F=[json.load(open(p)) for p in sorted(glob.glob("fa_*.json"))]
D=json.load(open("merged.json"))["W"]
for w in D:
    est=[q["t"][str(w["i"])][0] for q in F if str(w["i"]) in q["t"]]
    m=float(np.median(est))
    if W: m=W[w["i"]-1]["t0"]
    if t0<=m<=t1:
        X=(m-t0)*1000*PX; d.line([(X,20),(X,H-60)],fill="red"); d.text((X+3,2+18*(w["i"]%2)),"%s %.3f"%(w["w"],m),fill="red",font=f)
        for q in est:
            Xq=(q-t0)*1000*PX; d.line([(Xq,H-60),(Xq,H-45)],fill=(0,150,0),width=2)
can.save(out)
