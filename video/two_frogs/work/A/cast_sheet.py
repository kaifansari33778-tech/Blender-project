"""the cast sheet of frogs_cast.py -> sheets/cast_A.jpg"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "..", "build")
sys.path.insert(0, B)
import numpy as np, cv2
import frogs_cast as F
from frogs_cast import D, Plane, Cam
CELL = 300
def frog_cell(kind, pose="sit", vy=25, vp=8, face="calm", sac=0, sac_empty=False, label="", head=(0, 0, 0), paddle=0, **fk):
    fr = F.Frog(kind, pose, head=head, face=F.FACE(face, **fk), sac=sac, sac_empty=sac_empty, paddle=paddle)
    sc = F.SPECIES[kind]["scale"]
    anc = np.array((0, 1.3, .2)) * sc
    if pose == "lifted": anc = np.array((0, .6, .2)) * sc
    ppu = 300 / (6.2 * sc)
    cam = F.frog_cam(vy, vp, 540, 960, ppu, anchor=anc)
    bg = np.zeros((H, W, 3), np.float32) + np.array(D.C("#d9c7a2"), np.float32)
    pl, info = F.frog_plane(fr, cam, Lw=(.35, .7, .6) if abs(vy) < 100 else (.6, .7, .2), fill_k=.6)
    img = D.compose([(pl, {})], base=bg)
    c = img[960 - 150:960 + 150, 540 - 150:540 + 150].copy()
    return c, label
W, H = 1080, 1920
t = time.time()
rows = []
r1 = [frog_cell("frog2", vy=v, vp=p, face="hopeful", label=l) for v, p, l in
      [(30, 6, "frog2 3/4 L"), (0, 4, "front"), (-30, 6, "3/4 R"), (85, 2, "profile L"), (-85, 2, "profile R"), (20, -35, "from below"), (25, 70, "top-down")]]
r2 = [frog_cell("frog2", vy=20, vp=6, face=f, label=f) for f in ["calm", "smile", "watch", "lockin", "closed", "bright"]] + \
     [frog_cell("frog2", pose="lockin", vy=30, vp=8, face="lockin", label="pose lockin")]
r3 = [frog_cell("frog1", vy=30, vp=6, face="calm", label="frog1 3/4"), frog_cell("frog1", vy=-30, vp=6, face="dazed", label="frog1 dazed"),
      frog_cell("frog1", pose="flat", vy=25, vp=20, face="dazed", label="frog1 flat"), frog_cell("frog1", vy=0, vp=-30, face="sleepy", label="frog1 below"),
      frog_cell("frog2", pose="leap", vy=80, vp=6, face="lockin", label="frog2 leap"), frog_cell("frog2", pose="splat", vy=10, vp=70, face="gasp", label="frog2 splat"),
      frog_cell("frog2", pose="flat", vy=30, vp=25, face="smile", label="frog2 flat")]
r4 = [frog_cell("c1", pose="lounge", vy=25, vp=6, face="bored", label="C1 bored"), frog_cell("c1", pose="lounge", vy=25, vp=6, face="speak", sac=.55, label="C1 speak sac"),
      frog_cell("c1", pose="lounge", vy=25, vp=6, face="furious", sac=1.0, label="C1 balloon"), frog_cell("c1", pose="lounge", vy=25, vp=6, face="unmoved", sac_empty=True, label="C1 empty bag"),
      frog_cell("c2", vy=25, vp=6, face="eager", label="C2 eager"), frog_cell("c2", vy=25, vp=6, face="shout", sac=.7, label="C2 shout"),
      frog_cell("c2", vy=25, vp=6, face="deflated", label="C2 deflated")]
r5 = [frog_cell("c3", vy=-25, vp=6, face="pity", head=(0, 0, 20), label="C3 pity tilt"), frog_cell("c3", vy=25, vp=6, face="shout", sac=.55, label="C3 shout"),
      frog_cell("c4", vy=25, vp=6, face="shout", sac=.55, label="C4 shout"), frog_cell("c4", vy=25, vp=6, face="scream", sac=1.0, label="C4 balloon r1"),
      frog_cell("c4", pose="lifted", vy=25, vp=-10, face="straining", sac=1.9, label="C4 lifted r2"), frog_cell("c4", vy=25, vp=6, face="cheer", sac=1.0, label="C4 cheer"),
      frog_cell("c3", vy=25, vp=6, face="cheer", sac=.55, label="C3 cheer")]
r6 = [frog_cell("c5", vy=25, vp=6, face="weary", label="C5 weary"), frog_cell("c5", vy=25, vp=6, face="exhale", sac=.3, label="C5 exhale"),
      frog_cell("c5", vy=25, vp=6, face="shout", lid=1.0, sac=.55, label="C5 shout"), frog_cell("c6", vy=25, vp=6, face="gasp", label="C6 gasp"),
      frog_cell("c6", vy=25, vp=6, face="shout", lid=1.0, sac=.55, label="C6 shout shut"), frog_cell("c6", vy=60, vp=6, face="curious", label="C6 tail"),
      frog_cell("c2", vy=25, vp=6, face="cheer", sac=.7, label="C2 cheer")]
print("frogs", time.time() - t)
pit = F.Pit(); pv = []
for cam, l in [(Cam((3, -44.5, 4), (-.5, 0, -1.5), f=1500, cy=1300), "pit: floor up (4)"),
               (Cam((9.5, 1.5, 0), (-10, -1, 0), f=1700), "across at rim height (7)"),
               (Cam((0, 14, 0), (-2, -30, .01), f=700), "high over centre (24)"),
               (Cam((6, -30, 0), (-10, -22, 0), f=900), "face-on wall (6)")]:
    r = pit.render(cam, 12); pl = Plane(); pl.rgb[:] = r["img"]; pl.a[:] = 1
    gl = []
    if "floor" in l:
        info = pit.opening(pl, cam, 12)
        if info: gl = [(info["sun"][0], info["sun"][1], 520, D.C(F.sky_pal(12)["near"]), .45, 1.6)]
    pit.lip(pl, cam, 12)
    img = F.light_pass(pl.rgb, dict(glow=gl, vig=.12))
    pv.append((cv2.resize(img, (338, 600)), l))
print("pit", time.time() - t)
def lab(img, s):
    im = (np.clip(img, 0, 1)[..., ::-1] * 255).astype(np.uint8).copy()
    cv2.putText(im, s, (6, im.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, .55, (20, 20, 20), 3, cv2.LINE_AA)
    cv2.putText(im, s, (6, im.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, .55, (250, 250, 250), 1, cv2.LINE_AA)
    return im
rows = [np.concatenate([lab(c, l) for c, l in r], 1) for r in (r1, r2, r3, r4, r5, r6)]
top = np.concatenate(rows, 0)
pr = np.concatenate([lab(c, l) for c, l in pv], 1)
pr = np.pad(pr, ((0, 0), (0, top.shape[1] - pr.shape[1]), (0, 0)), constant_values=30)
sheet = np.concatenate([top, pr], 0)
out = os.path.join(HERE, "..", "..", "sheets", "cast_A.jpg")
cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out, sheet.shape, time.time() - t)
