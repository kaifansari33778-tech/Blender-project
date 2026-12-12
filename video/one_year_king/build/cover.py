"""cover.py - the 9:16 cover of one_year_king (Artist A): python3 build/cover.py  ->  ../cover.png (1080x1920) and ../cover_preview_270x480.png

The young king front right, BIG and chest-up, smiling at the viewer, holding the Year Glass (full: his year has just begun); behind him and
bigger, the island he built - village, terraces, the palace on the hill - under the golden sunrise. Title "BUILD YOUR ISLAND" low
(ISLAND in yellow), never over his face; the bottom-left corner left clear for the view count.
"""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import numpy as np
import cv2
import skia
import cast_king as K
import sets_king as S
import lookdev_king2 as L2
import scenelib as SL

ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, "cache_A")
OUT = os.path.join(ROOT, "cover.png")
PREVIEW = os.path.join(ROOT, "cover_preview_270x480.png")
CAM = dict(pos=(-1.0, 5.2, -110.0), yaw=4, pitch=4.0, f=1150)
KING = dict(x=770, y=1060, s=1.75)


def cam():
    return S.Cam(CAM["pos"], yaw=CAM["yaw"], pitch=CAM["pitch"], f=CAM["f"])


def island():
    p = os.path.join(CACHE, "cover_island_v1.pkl")
    if os.path.exists(p):
        with open(p, "rb") as fh:
            pl, SK, isl = pickle.load(fh)
    else:
        pl, SK, isl = S.island_plate(cam(), "built")
        with open(p, "wb") as fh:
            pickle.dump((pl, SK, isl), fh)
    pl.cam = cam()
    return pl, SK, isl


def cover():
    pl, SK, isl = island()
    K.set_light(.3, -1.0, "#fff0c8")                    # the sun is behind the island: key from above, a warm rim
    L2.dress_built(pl, pl.cam, SK, isl, people=True)
    x, y, s = KING["x"], KING["y"], KING["s"]
    hand = (-150, 150)                                   # his ball hand raised by his shoulder, palm up under the glass
    pose = dict(arms=[(-1, hand, 1, "front", None, {}), (1, (96, 470), -1, "front", None, {})])
    def king(c):
        K.set_light(.3, -1.0, "#ffe6b0")
        K.draw(c, "young_king", x, y, s, pose=pose, expression="smile", mouth="grin", yaw=-12, pitch=-4, look=(0, 0))
        gx, gy = x + hand[0] * s - 4, y + hand[1] * s - 14
        K.draw_glass(c, gx, gy, .36, level=.97, step=False)
        q = skia.Path(); q.addCircle(gx, gy + 18, 27 * s)                    # his ball hand in front of the glass's foot
        K.cel(c, K.Ctx(s), q, K.SKIN, K.SKIN_SH, amt=12, gloss=.8)
    pl.overlay(king)
    img = (np.clip(pl.rgb, 0, 1) * 255).astype(np.uint8)
    rgba = np.concatenate([img, np.full(img.shape[:2] + (1,), 255, np.uint8)], 2)
    sf = skia.Surface(1080, 1920); c = sf.getCanvas()
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType), 0, 0)
    # the title: heavy white capitals, dark edge, ISLAND in yellow; low, left of his face, no strip behind it
    SL.letters_fit(c, "BUILD YOUR", 470, 1420, 140, fill="#ffffff", edge="#2a1d1f", x0=60, x1=900)
    SL.letters_fit(c, "ISLAND", 470, 1585, 190, fill="#ffd23c", edge="#2a1d1f", x0=60, x1=900)
    out = sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
    cv2.imwrite(OUT, out[..., ::-1])
    cv2.imwrite(PREVIEW, cv2.resize(out[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA))
    print("wrote", OUT, PREVIEW)


if __name__ == "__main__":
    cover()
