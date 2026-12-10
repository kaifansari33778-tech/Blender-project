import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import cv2, shots_C as S, cast_C as C
sid=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6]); kw=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}
res=getattr(S,"_s%s_build"%sid)(**kw); img,_=C.finish2(res[0],res[1],None,occl=res[2],sat_a=res[4] if len(res)>4 else None)
im=C.D.to8(img)[..., ::-1]; cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)),"crop.png"), im[y0:y1,x0:x1]); print("ok")
