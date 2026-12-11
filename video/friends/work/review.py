# review sheets: the locked voice in 1.6 s strips (spectrogram 0-8 kHz + level), every word start from final_words_snap.json in red
import json, numpy as np, aio, sys
from PIL import Image, ImageDraw, ImageFont
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000); W=json.load(open("final_words_snap.json"))
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",14)
PX=0.75; L=1.6; H=200
def strip(t0):
    seg=x[int(t0*sr):int((t0+L)*sr)]; n=256; hop=16
    fr=np.lib.stride_tricks.sliding_window_view(np.pad(seg,(n//2,n//2)),n)[::hop]*np.hanning(n)
    S=20*np.log10(np.abs(np.fft.rfft(fr,512,axis=1))+1e-6); S=np.clip((S+10-S.max()+70)/70,0,1)
    img=Image.fromarray((255*(1-S.T[::-1])).astype(np.uint8)).resize((int(L*1000*PX),H)).convert("RGB")
    c=Image.new("RGB",(img.width,H+90),"white"); c.paste(img,(0,30)); d=ImageDraw.Draw(c)
    e=np.sqrt(np.convolve(seg**2,np.ones(64)/64,"same"))[::16]; e=np.clip((20*np.log10(e+1e-6)+60)/55,0,1)
    d.line([(i*PX,H+85-e[i]*50) for i in range(len(e))],fill="blue")
    for ms in range(0,int(L*1000)+1,20):
        X=ms*PX; big=(round(t0*1000+ms)%100==0); d.line([(X,H+90-(10 if big else 4)),(X,H+90)],fill="black")
        if big: d.text((X+2,H+60),"%.1f"%(t0+ms/1000),fill="black",font=f)
    for w in W:
        if t0<=w["t0"]<t0+L:
            X=(w["t0"]-t0)*1000*PX; d.line([(X,14),(X,H+30)],fill="red"); d.text((X+2,0+14*(w["i"]%2)),"%d %s"%(w["i"],w["w"]),fill="red",font=f)
    return c
a,b=float(sys.argv[1]),float(sys.argv[2]); out=sys.argv[3]
ts=np.arange(a,b,L); ims=[strip(t) for t in ts]
C=Image.new("RGB",(ims[0].width,sum(i.height for i in ims)),"white"); y=0
for i in ims: C.paste(i,(0,y)); y+=i.height
C.save(out)
