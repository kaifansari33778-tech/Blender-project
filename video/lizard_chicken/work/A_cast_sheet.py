"""Artist A: the lizard_chicken cast sheet (tiles at 270x480 = phone size): python3 work/A_cast_sheet.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(os.path.dirname(HERE), "build"); sys.path.insert(0, B)
import numpy as np, cv2
import lizard_cast as LC
from depthlight import Plane, compose
D = LC.D; W, H = LC.W, LC.H
L = (-.35, -.5, .8); RD = (1, -.35)
def bg(top=(.62, .66, .7), bot=(.34, .36, .4)):
    t = np.linspace(0, 1, H)[:, None, None]; return (np.array(top) * (1 - t) + np.array(bot) * t).astype(np.float32) * np.ones((1, W, 3), np.float32)
def tile(fn, base=None, label=None):
    p = Plane(); fn(p); img = compose([(p, {})], base=bg() if base is None else base)
    img = LC.light_pass(img, dict(vig=.1, bloom=None), None) if base is None else img
    t = cv2.resize((np.clip(img, 0, 1) * 255).astype(np.uint8)[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA)
    if label: cv2.putText(t, label, (6, 470), cv2.FONT_HERSHEY_SIMPLEX, .42, (255, 255, 255), 1, cv2.LINE_AA)
    return t
RW = LC.RiverWorld()
def plate(cam, tod, **kw):
    r = RW.render(RW.cam(cam), tod, **kw); return LC.light_pass(r["img"], r["L"], r["occl"])
T = []
T.append(tile(lambda p: LC.lizard(p, 600, 700, 300, -35, 6, L, RD, pose="rock_sit", face="public", garland="fresh"), label="public 3/4"))
T.append(tile(lambda p: LC.lizard(p, 330, 700, 300, -88, 6, L, RD, pose="rock_sit", face="private", tongue=3), label="private, tongue 3"))
T.append(tile(lambda p: LC.lizard(p, 540, 640, 360, -4, 4, L, RD, pose="lens_turn", face="lens", garland="fresh2"), label="front: lens"))
T.append(tile(lambda p: LC.lizard(p, 470, 650, 330, 35, 4, L, RD, pose="rescue_pose", face="public", wet=1,
                                  holds=lambda q, a: LC.goldie(q, a["jaw_hold"][0] + 10, a["jaw_hold"][1] + 70, 200, -30, 0, L, RD, pose="hang", face="relief", wet=1)), label="RESCUE POSE"))
T.append(tile(lambda p: LC.lizard(p, 560, 700, 240, 150, 10, L, RD, pose="rock_sit", head_yaw=-80, face="public", garland="fresh"), label="R_CAM: back, head profile"))
T.append(tile(lambda p: LC.lizard(p, 420, 520, 330, 55, 0, L, RD, pose="loom", face="private"), label="loom (29)"))
T.append(tile(lambda p: LC.lizard(p, 300, 800, 230, -80, 12, L, RD, pose="crawl", face="private", garland="dead", belly=2), label="crawl, dead chain, belly 2"))
T.append(tile(lambda p: [LC._daisy(p, 160, 300 + i * 260, 90, st) for i, st in enumerate(("fresh", "wilting", "brown", "dead"))] and [LC._daisy(p, 600, 300, 90, "fresh2")], label="garland states"))
T.append(tile(lambda p: (LC.goldie(p, 300, 450, 330, -55, face="trust"), LC.goldie(p, 700, 1150, 300, -40, pose="hang", face="panic", wet=1)), label="GOLDIE dry / wet"))
T.append(tile(lambda p: (LC.hen("pearl", p, 300, 400, 240, 50, face="awed"), LC.hen("dot", p, 760, 420, 240, -60, face="calm"),
                         LC.hen("rusty", p, 300, 1000, 230, 60, pose="peck"), LC.hen("blackhen", p, 760, 1000, 240, -40),
                         LC.hen("speckled", p, 300, 1500, 240, 20), LC.hen("rooster", p, 760, 1500, 240, -60)), label="Pearl Dot Rusty black speckled rooster"))
T.append(tile(lambda p: LC.frog(p, 540, 960, 300), label="frog"))
T.append(tile(lambda p: (LC.rock(p, x=540, y=650, w=700, view="front", letters="fresh"), LC.rock(p, x=540, y=1500, w=700, view="back", pile=13, golden=True)), label="ROCK front HERO / back pile 13"))
T.append(tile(lambda p: (LC.pile(p, 270, 500, 1, w=420), LC.pile(p, 780, 500, 7, w=420), LC.pile(p, 540, 1200, 13, w=600, golden=True), LC.rock(p, "new", x=540, y=1800, w=500, view="back", new_pile=3)), label="pile 1, 7, 13+gold; new rock 3"))
T.append(tile(lambda p: (LC.feather_burst(p, 540, 600, .25, size=110), LC.blood(p, [(400, 1300, 110), (700, 1380, 70), (560, 1500, 50)])), label="burst + blood (29)"))
T.append(tile(lambda p: (LC.person(p, 380, 800, 80, role="you", pose="look_up"), LC.person(p, 700, 760, 86, role="protector", umbrella=True),
                         LC.lizard_shadow(p, None, [(560, 1300), (1060, 1300), (1060, 1800), (560, 1800)])), label="YOU, PROTECTOR, shadow"))
for n in (200, 80, 12):
    T.append(tile(lambda p, n=n: LC.flock(p, n, (60, 300, 1020, 1500), L, RD, s_far=50, s_near=190, pose="awed", look_at=(540, 200)), label="flock %d" % n))
for cam, tod, kw in (("WATERLINE", "golden", {}), ("RESCUE_LOW", "golden", {}), ("R_CAM", "night", dict(row=("brown", "gold", "pearl", "dot", "goldie", "red", "white", "black", "rusty", "gold", "brown", "speckle"))),
                     ("R_CAM", "dawn", dict(pile=1, row=("brown", "gold", "pearl", None, "goldie", "red", "white", "black", "rusty", "gold", "brown", "speckle"))),
                     ("NR_CAM", "night", dict(new_pile=1, row=tuple(["speckled", "brown", "gold", "white"] * 3))), ("NR_CAM_WIDE", "bluehour", dict(new_pile=2))):
    T.append(tile(lambda p: None, base=plate(cam, tod, **kw), label="%s %s" % (cam, tod)))
while len(T) % 8: T.append(np.zeros_like(T[0]))
rows = [np.hstack(T[i:i + 8]) for i in range(0, len(T), 8)]
out = os.path.join(os.path.dirname(HERE), "sheets", "cast_sheet.jpg")
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out)
