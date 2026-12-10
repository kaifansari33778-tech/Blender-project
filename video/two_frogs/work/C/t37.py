import sys,time; sys.path.insert(0,'.')
import numpy as np, cv2, frogs_cast as A
P=A.Pit(); t=time.time()
def aim(eye,Pt,sx,sy,f,up=(0,1,0)):
    tgt=np.array(Pt,float)
    for _ in range(60):
        cm=A.Cam(eye,tuple(tgt),f=f,up=up); x,y=cm.pt(Pt); dd=cm.depth(tgt)
        if abs(x-sx)<.1 and abs(y-sy)<.1: break
        tgt=tgt+cm.r*(x-sx)/f*dd-cm.u*(y-sy)/f*dd
    return cm
cm=aim((5,-44.5,0),P.rim_pt(180,1,1),540,330,float(sys.argv[1]) if len(sys.argv)>1 else 2000)
r=P.render(cm,10)
img=r["img"]; print(time.time()-t, img.shape, img.dtype, img.max())
pl=A.Plane(); pl.rgb[:]=img; pl.a[:]=1; P.lip(pl,cm,10,120,240,n=900)
out=np.clip(pl.rgb,0,1)**(1/2.2) if img.max()<=1.5 else pl.rgb
cv2.imwrite('../work/C/t37.png',cv2.cvtColor((np.clip(out,0,1)*255).astype(np.uint8)[::2,::2],cv2.COLOR_RGB2BGR))
