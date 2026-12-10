"""G12 test sheet: A's crow (crow_cast.Crow, read only) perched and in its LOCK-ON, painted in the cafe light at the holder's framing,
beside the holder in shot 48 before and after the snap. Writes video/crow_resentment/sheets/G12_test.jpg"""
import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, skia
import crow_cast as CC, cast_C as C, shots_C2 as S2
from cast_C import Plane, D
import doodle
L, rd, rimc = S2.S48_L, S2.S48_RD, S2.S48_RIM
bg, bulbs = S2._s48_place()
Lp = dict(sun=(640, 260), glow=C.bulb_glows(bulbs, 70, .3) + [(700, 420, 560, (1, .74, .5), .38, 1.3)], haze=[(0, 1000, "#ffb880", .07)],
          bloom=(.8, .35, (1, .8, .6)), vig=.18)
# the holder (shot 48 drawings, grade fitted on the relaxed one, as in the shot)
ly, Lh, oc = S2._s48_build(lock=0); h0, prm = C.finish(ly, Lh, None, median=40.0, occl=oc); prm = (min(prm[0], .05), min(max(prm[1], .45), 2.6))
h0, _ = C.finish(ly, Lh, prm, median=40.0, occl=oc)
ly, Lh, oc = S2._s48_build(lock=1); h1, _ = C.finish(ly, Lh, prm, median=40.0, occl=oc)
# A's crow in the same light and framing: three-quarter front-left body, head locked on the door at the upper left
def crow_pic(**kw):
    p = Plane(); cam = CC.crow_cam(32, 2, 640, 800, 150, anchor=(0, 3.4, 0))
    CC.Crow(cond="sleek", **kw).paint(p, cam, L, rd, ink=12, rim=CC.RIM_GOLD)
    D.silhouette_rim(p, (0, -1), rimc, width=12, k=.75)
    img, _ = C.finish([(bg, dict(blur=3.0)), (p, {})], Lp, prm, median=40.0, occl=p.a)
    return img
c0 = crow_pic(pose="perch", head_yaw=-25)
c1 = crow_pic(pose="lockon", head_yaw=78, head_roll=-14, head_pitch=-4, crest=1.0, brow="glare")
panels = [(c0, "A's CROW, before"), (c1, "A's CROW LOCK-ON"), (h0, "HOLDER 48, before"), (h1, "HOLDER 48 LOCK-ON (f4657)")]
out = []
for img, lab in panels:
    a = cv2.resize(D.to8(img), (540, 960), interpolation=cv2.INTER_AREA)
    a[644:646] = (255, 0, 0); a[719:721] = (255, 0, 0)
    cv2.putText(a, lab, (16, 940), cv2.FONT_HERSHEY_DUPLEX, .8, (0, 0, 0), 5, cv2.LINE_AA)
    cv2.putText(a, lab, (16, 940), cv2.FONT_HERSHEY_DUPLEX, .8, (255, 255, 255), 1, cv2.LINE_AA)
    out.append(a)
sheet = np.hstack(out)
cv2.imwrite("/home/user/Blender-project/video/crow_resentment/sheets/G12_test.jpg", cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
print("ok")
