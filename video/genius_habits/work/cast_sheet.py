"""the genius_habits cast sheet (Artist A): hero views and faces, cat poses, bedroom times of day, bulb states, tag, clothes mountain"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2, skia
import genius_cast as G
from genius_cast import D, Plane, ellipse
TW, TH = 360, 640
tiles = []
def label(img, text):
    img = img.copy(); cv2.rectangle(img, (0, 0), (TW, 30), (24, 20, 26), -1)
    cv2.putText(img, text, (8, 21), cv2.FONT_HERSHEY_SIMPLEX, .55, (240, 230, 214), 1, cv2.LINE_AA); return img
def bgplane(col="#5e5270"):
    b = Plane(col); b.grad(D.poly([(0, 0), (1080, 0), (1080, 1920), (0, 1920)]), [(0, "#7a6880"), (1, "#3a3048")], (0, 0), (0, 1920)); return b
def hero_tile(name, yaw, pitch, spec, arms=(), r=210, hy=720, L=(-.45, -.55, .7), rd=(1, -.35, 0), tuft_flat=0):
    p = Plane(); p.ink_k = 1.3
    G.hero(p, 540, hy, r, yaw, pitch, spec, L, rd, arms=arms, tuft_flat=tuft_flat)
    D.silhouette_rim(p, (rd[0], rd[1]), "#ffd8a0", width=10, k=.6)
    img = D.compose([(bgplane(), {}), (p, {})])
    img = D.glow(img, 540 + rd[0] * 380, 520 + rd[1] * 300, 500, (1, .78, .5), k=.35)
    tiles.append(label(cv2.resize(D.to8(img), (TW, TH), interpolation=cv2.INTER_AREA), name))
def cat_tile(name, pose, vy, vp, kw, ppu=150, cy=1050, anchor=(0, 2.0, 0)):
    p = Plane(); p.ink_k = 1.2
    cam = G.cat_cam(vy, vp, 540, cy, ppu, anchor=anchor)
    G.Cat(pose, **kw).paint(p, cam, L=(-.45, -.55, .7), rd=(1, -.4, 0), ink=10)
    D.silhouette_rim(p, (1, -.4), "#ffd8a0", width=8, k=.6)
    img = D.compose([(bgplane("#4a5a6a"), {}), (p, {})])
    tiles.append(label(cv2.resize(D.to8(img), (TW, TH), interpolation=cv2.INTER_AREA), name))
S = G.HSPEC
hero_tile("hero front", 0, 0, S(mouth="smile"))
hero_tile("3/4 front, talking", 32, -6, S(mouth="talk", brows="raised"), arms=[dict(sh="near", hand=(840, 1080), bend=.25)])
hero_tile("profile (right)", 82, 0, S(mouth="open", brows="raised"), arms=[dict(sh="near", hand=(860, 1000), bend=-.2)])
hero_tile("low 3/4, smug", -28, -20, S(mouth="smirk", lid=.42, brows="smug"))
hero_tile("high 3/4, looking down", 24, 32, S(mouth="talk", look=(0, .8)))
hero_tile("3/4 rear (ear, pencil)", 140, 4, S())
hero_tile("asleep", 18, 8, S(eyes="closed", mouth="o"), tuft_flat=.6)
hero_tile("groggy half-lids", -20, -10, S(lid=.55, mouth="flat", look=(.3, .2)))
hero_tile("focus squint", 30, 10, S(eyes="squint", mouth="flat", brows="angry"))
hero_tile("blink / happy", 0, 0, S(eyes="happy", mouth="laugh"))
cat_tile("cat sit 3/4", "sit", 28, 8, {})
cat_tile("cat stare at lens", "sit_paw", 12, -6, dict(paw=(.55, 1.3, 1.9)))
cat_tile("cat half-lids (side-eye)", "loaf", 32, 10, dict(head_yaw=-25, eyes="half", look=(.9, 0)), ppu=160, cy=1100, anchor=(0, 1.2, 0))
cat_tile("cat chatter (profile)", "chatter", -85, 0, dict(head_pitch=-18, mouth="chatter", ears="forward"))
cat_tile("cat proud loaf, low", "loaf", 20, -25, dict(head_pitch=-14, eyes="half"), ppu=160, cy=1100, anchor=(0, 1.2, 0))
cat_tile("cat walk", "walk", 82, 6, dict(step=.25), ppu=120)
cat_tile("cat zoomie leap", "leap", 70, 4, dict(eyes="wide", pupils="huge"), ppu=110, anchor=(0, 3.0, 0))
cat_tile("cat frozen in doorway", "frozen", 40, 8, dict(eyes="wide"), ppu=120)
cat_tile("cat curled", "curl", 20, 45, dict(eyes="closed"), ppu=170, anchor=(0, .8, 0))
cat_tile("cat slow blink", "sit", 5, 4, dict(eyes="slit"))
cat_tile("cat peek (basket)", "peek", 0, 60, dict(look=(0, .6)), ppu=170, anchor=(0, 2.6, 0))
# bedroom times of day
R = G.Bedroom()
for tod, eye, tgt, nl in [("night_lamp", (2.2, 1.1, 2.2), (2.3, 1.1, 4.4), 0), ("morning", (3.7, 1.5, .6), (1.0, 1.0, 3.4), 1), ("overcast", (.7, 1.3, .9), (3.9, 1.0, 3.2), 2),
                          ("night_bulbs", (3.2, 1.4, 3.0), (0, 1.7, 2.1), 3), ("dusk", (3.4, 1.2, .5), (0, 1.3, 2.4), 4), ("blue_hour", (2.4, 1.3, 1.6), (2.3, 1.2, 4.4), 5)]:
    cam = G.Cam(eye, tgt, f=820)
    r = R.render(cam, tod, n_lit=nl, scale=2)
    img = r["img"]
    p = Plane(); glows = G.bulbs(p, cam, n_lit=nl, sock=(nl >= 2))
    img = D.compose([(p, {})], base=img)
    for (x, y, rb, k) in glows: img = D.glow(img, x, y, rb * 6, (1, .7, .35), k=.5 * k)
    img = G.grade_fixed(img, G.grade_params(img, 38))
    tiles.append(label(cv2.resize(D.to8(img), (TW, TH), interpolation=cv2.INTER_AREA), "bedroom: " + tod))
# bulbs close: states
for name, kw in [("bulbs 0 lit", dict(n_lit=0)), ("bulbs 2 + sock", dict(n_lit=2, sock=True)), ("bulb 5 charging .5", dict(n_lit=4, charge=.5)), ("bulbs 5 lit", dict(n_lit=5))]:
    cam = G.Cam((1.0, 1.55, 2.15), (0, 1.9, 2.15), f=1300)
    base = np.zeros((1920, 1080, 3), np.float32) + np.array(D.C("#3a2e3e"), np.float32)
    p = Plane(); glows = G.bulbs(p, cam, **kw)
    img = D.compose([(p, {})], base=base)
    for (x, y, rb, k) in glows: img = D.glow(img, x, y, rb * 5, (1, .72, .38), k=.55 * k)
    tiles.append(label(cv2.resize(D.to8(img), (TW, TH), interpolation=cv2.INTER_AREA), name))
# clothes mountain from the floor + the tag
cam = G.Cam((3.0, .15, 2.6), (3.53, 1.3, 4.03), f=780)
r = R.__class__(chair=True).render(cam, "overcast", scale=2)
p = Plane(); G.clothes_mountain(p, cam)
img = D.compose([(p, {})], base=r["img"])
sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.drawImage(G.to_skia(img), 0, 0); G.source_tag(c, "Lupyan & Swingley, 2012", 1.0)
img = np.frombuffer(sf.makeImageSnapshot().tobytes(), np.uint8).reshape(1920, 1080, 4)[..., [2, 1, 0]].astype(np.float32) / 255
tiles.append(label(cv2.resize(D.to8(img), (TW, TH), interpolation=cv2.INTER_AREA), "clothes mountain + source tag"))
cols = 7
rows = (len(tiles) + cols - 1) // cols
sheet = np.zeros((rows * TH, cols * TW, 3), np.uint8) + 20
for i, t in enumerate(tiles):
    sheet[(i // cols) * TH:(i // cols + 1) * TH, (i % cols) * TW:(i % cols + 1) * TW] = t
cv2.imwrite(sys.argv[1], cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("tiles", len(tiles))
