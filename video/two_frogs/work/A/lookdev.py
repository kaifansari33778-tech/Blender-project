"""v3b LOOK GATE: four lookdev frames in the house look -> video/two_frogs/lookdev/*.png
python3 work/A/lookdev.py [a b c d]
v3b (lead round 2): big overlapping chest-up framing, a soft gradient inside each form under sharp ink, contact darkening,
a sun-side rim, dense drawn set texture, golden-hour skies."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", ".."); BUILD = os.path.join(ROOT, "build")
sys.path.insert(0, BUILD)
import numpy as np, cv2, skia
import frogs_cast as F
from frogs_cast import D, Plane, ellipse, W, H
import shots_A as A
import doodle
OUT = os.path.join(ROOT, "lookdev"); os.makedirs(OUT, exist_ok=True)
KEY = (-.35, .5, .8)             # the key light in a staged frog's frame: front, above, from its right
RIM = "#ffc878"                  # golden-hour rim

def frog(kind, vy, vp, x, y, hp, face, pose="sit", head=(0, 0, 0), sac=0.0, rim_k=1.4, key=KEY, fill_k=.5, **kw):
    cam = A.staged_cam(kind, vy, vp, x, y, hp)
    fr = F.Frog(kind, pose, head=head, face=face, sac=sac, **kw)
    pl = Plane(); pl.frog = True
    info = fr.paint(pl, cam, ((0, 0, 0), np.eye(3), fr.P["scale"]), Lw=key, fill_k=fill_k, rim=RIM, rim_k=rim_k, glow=("#ffd8a0", .15))
    pl.info = info
    return pl

def contact_plane(x, y, rx, ry, k=.5):
    return F.cel_draw(lambda c: F.contact(c, x, y, rx, ry, k))

def save(name, img):
    out = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(os.path.join(OUT, name), out); print("ok", name)

def rot_plane(pl, ang, cx, cy):
    M = cv2.getRotationMatrix2D((float(cx), float(cy)), ang, 1.0)
    pl.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    pl.a = cv2.warpAffine(pl.a.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    return pl

def ell_mask(cx, cy, rx, ry):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    return np.clip((1.0 - d) * min(rx, ry) * .5 + .5, 0, 1)

def rim_crowd(geo, spots, vp=-4, clip=.985):
    """frogs leaning in over the NEAR rim (lower arc of the opening): upright in the sky disc, feet behind the lip"""
    cx, cy, rx, ry = geo["cx"], geo["cy"], geo["rx"], geo["ry"]
    em = ell_mask(cx, cy, rx * clip, ry * clip)
    out = []
    for k, ang, hp, face, sac, vy in spots:
        a = math.radians(ang)
        bx = cx + rx * math.cos(a); by = cy + ry * math.sin(a)
        pl = frog(k, vy, vp, bx, by - hp * 1.0, hp, face, sac=sac)
        M = cv2.getRotationMatrix2D((float(bx), float(by)), (ang - 90) * .3, 1.0)
        rot_plane(pl, (ang - 90) * .3, bx, by)
        for key in ("mouth", "head"):
            if key in pl.info: x_, y_ = pl.info[key]; pl.info[key] = (M[0, 0] * x_ + M[0, 1] * y_ + M[0, 2], M[1, 0] * x_ + M[1, 1] * y_ + M[1, 2])
        pl.info["eyes"] = [(M[0, 0] * x_ + M[0, 1] * y_ + M[0, 2], M[1, 0] * x_ + M[1, 1] * y_ + M[1, 2]) for x_, y_ in pl.info["eyes"]]
        pl.a = pl.a * em
        out.append(pl)
    return out

# ---------------------------------------------------------------- 2D face marks drawn over the frog (screen space, sharp)
def v_brows(c, info, k=1.0, col="#2a1d1f"):
    E = sorted(zip(info["eyes"], info["eye_r"]), key=lambda e: e[0][0]); r = max(e[1] for e in E)
    for (ex, ey), s in ((E[0][0], -1), (E[1][0], 1)):
        inner = (ex - s * r * .75, ey - r * .62); outer = (ex + s * r * .95, ey - r * 1.22)
        p = skia.Path(); p.moveTo(*outer); p.quadTo((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - r * .1, *inner)
        c.drawPath(p, F._stroke(col, max(6, r * .3 * k)))

def sad_brows(c, info, col="#2a1d1f"):
    E = sorted(zip(info["eyes"], info["eye_r"]), key=lambda e: e[0][0]); r = max(e[1] for e in E)
    for (ex, ey), s in ((E[0][0], -1), (E[1][0], 1)):
        inner = (ex - s * r * .7, ey - r * 1.3); outer = (ex + s * r * .9, ey - r * .85)
        p = skia.Path(); p.moveTo(*outer); p.quadTo((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - r * .15, *inner)
        c.drawPath(p, F._stroke(col, max(5, r * .26)))

def shout_mouth(c, x, y, w, h, corners=.22, ink="#2a1d1f", lw=7):
    """a clear shouting mouth: a top lip line arched with the corners DOWN, a deep rounded bowl, dark throat, a pink tongue"""
    L = (x - w / 2, y + h * corners); R = (x + w / 2, y + h * corners)
    m = skia.Path(); m.moveTo(*L)
    m.cubicTo(x - w * .22, y - h * .2, x + w * .22, y - h * .2, *R)            # the top lip: arched, corners low
    m.cubicTo(x + w * .4, y + h * .95, x + w * .2, y + h * 1.0, x, y + h * 1.0)
    m.cubicTo(x - w * .2, y + h * 1.0, x - w * .4, y + h * .95, *L); m.close()
    c.drawPath(m, F._fill("#5a1a26"))
    c.save(); c.clipPath(m, doAntiAlias=True)
    c.drawOval(skia.Rect.MakeLTRB(x - w * .32, y + h * .55, x + w * .3, y + h * 1.25), F._fill("#e66a7a"))
    c.drawOval(skia.Rect.MakeLTRB(x - w * .2, y + h * .62, x + w * .02, y + h * .78), F._fill("#f4a0aa"))
    c.drawPath(m, F._stroke("#2a0c14", lw * 2.2))                               # the throat darkens toward the lips
    c.restore()
    c.drawPath(m, F._stroke(ink, lw))
    for (px, py), s in ((L, -1), (R, 1)):                                        # lip line runs a little past each corner, down
        q = skia.Path(); q.moveTo(px, py); q.quadTo(px + s * w * .07, py + h * .02, px + s * w * .1, py + h * .14)
        c.drawPath(q, F._stroke(ink, lw * .8))

def lit_layer(rgb_a, light=(.5, -1.0), rim="#ffc878", ink_px=7, rim_px=5, grad=.24):
    rgb, a = rgb_a
    return F.figure_light(rgb, a, light=light, rim_col=rim, rim_px=rim_px, ink_px=ink_px, grad=grad)

# ---------------------------------------------------------------- (a) shot 1: the two frogs hopping through the forest
def forest_set(c, seed=1):
    F.CEL_LIGHT[0] = (.6, -.8)
    F.sky_cel(c, horizon=980, sun=(860, 700, 48), clouds=[(230, 220, .8), (780, 140, .55), (560, 430, .45)], **F.gold())
    F.sun_glow(c, 860, 700, 48)
    F.hills_cel(c, 840, "#b08aa0", amp=90, seed=seed + 2, step=260, w=4)
    F.treeline_cel(c, 920, col="#8a8a78", seed=seed + 3, lw=4.5, h=(90, 170))
    for x, w_, cl in ((170, 60, "#a88a7a"), (930, 70, "#a88a7a"), (640, 46, "#b0907a")):
        F.trunk_cel(c, x, 1010, -40, w_, col=cl, seed=int(x), lw=4.5)
    F.ground_cel(c, 1000, near="#5a8a34", far="#a0b060", patches=0, seed=seed)
    F.soil_marks(c, skia.Path().addRect(skia.Rect.MakeLTRB(0, 1000, W, H)), 0, 1010, W, H, "#7a9a44", n=160, seed=4, s=1.3)
    F.grass_band(c, 1012, s=.8, col="#6a9a40", seed=3, step=60)
    F.trunk_cel(c, 30, 1300, -60, 170, col="#7a5440", seed=7)
    F.trunk_cel(c, 1060, 1220, -60, 140, col="#7a5440", seed=9)
    F.canopy_cel(c, 990, -10, 2.1, "#3f7a34", seed=seed + 7); F.canopy_cel(c, 70, -40, 2.0, "#468036", seed=seed + 8)
    F.log_cel(c, 330, 1170, 800, 1135, r=56)
    for x, y, s_, cap in ((820, 1160, .9, "#d8483a"), (880, 1172, .6, "#e8a03c"), (180, 1230, .75, "#d8483a"), (230, 1250, .5, "#e8a03c")):
        F.mushroom_cel(c, x, y, s_, cap=cap)
    for i in range(14):
        F.tuft_cel(c, 80 + i * 70 + (i % 3) * 13, 1290 + (i * 97) % 380, 1.0 + (i % 4) * .15, "#5aa83e", seed=i + 2, n=5)
    F.pebbles(c, 900, 1330, 4, 1.4, seed=3); F.pebbles(c, 150, 1520, 3, 1.3, seed=4)

def forest_front(c):
    F.leaves_cel(c, -30, 1960, 1.6, -60, "#2f6a2c", n=6, seed=2)
    F.leaves_cel(c, 1110, 1980, 1.5, -125, "#3a7a30", n=6, seed=5)
    F.fern_cel(c, (-40, 1700), (300, 1500), w=110, col="#3f8a34", seed=2, lw=5.5)
    F.leaves_cel(c, 1100, 120, 1.2, 160, "#2f6a2c", n=4, seed=8)
    F.grass_band(c, 1905, s=1.8, col="#4f9a3a", seed=9, step=60)

def frame_a():
    bg = F.cel_draw(forest_set)
    f2 = frog("frog2", -40, 12, 620, 700, 420, F.FACE("bright", look=(1, .1), corners=.9, grin=.12), pose="leap")
    f1 = frog("frog1", -50, 12, 430, 1110, 430, F.FACE("calm", look=(1, .2), lid=.25), pose="lockin")
    print("f2", f2.info["head"], f2.info["hpx"], "f1", f1.info["head"], f1.info["hpx"])
    s1 = contact_plane(400, 1430, 310, 36, .5); s2 = contact_plane(640, 1150, 230, 22, .3)
    fr = F.cel_draw(forest_front)
    img = F.cel_layers([bg, s2, f2, s1, f1, fr])
    save("a_shot01_forest.png", img)

# ---------------------------------------------------------------- (b) shot 8: the crowd jeering at the rim, C1's sac out, C2 on C1's head
def frame_b():
    F.CEL_LIGHT[0] = (.6, -.8)
    LIP = 1210
    back = F.cel_draw(lambda c: F.rim_below_cel(c, lip_y=LIP, part="back", sun=(930, 330, 40), clouds=((200, 120, .6), (700, 220, .45))))
    def front_fn(c):
        F.rim_below_cel(c, lip_y=LIP, part="front")
        F.leaves_cel(c, -40, 1980, 1.7, -55, "#2f6a2c", n=6, seed=2); F.leaves_cel(c, 1120, 1990, 1.6, -128, "#3a7a30", n=6, seed=6)
        F.fern_cel(c, (1120, 1500), (820, 1330), w=110, col="#3f8a34", seed=4, lw=5.5)
    front = F.cel_draw(front_fn)
    def st(k, vy, x, hp, face, sac=0.0, dy=0, vp=-8):
        return frog(k, vy, vp, x, LIP + 30 - .78 * hp + dy, hp, face, sac=sac)
    laugh = lambda lx=0: F.FACE("shout", look=(lx, -.2), open=.45, corners=.95, lid=.35, tilt=10)
    c3 = st("c3", 18, 255, 380, F.FACE("blank", look=(.3, -.3), mouth="frown", corners=-.4, lid=.3), dy=-400)    # pity
    c4 = st("c4", -18, 835, 360, laugh(-.3), dy=-390)                                                        # jeering
    c5 = st("c5", 14, 130, 450, F.FACE("shout", look=(.2, -.2), open=.28, down=.3), dy=-20)                 # grumbling
    c6 = st("c6", -14, 950, 440, F.FACE("smile", look=(-.2, -.2), lid=.55, corners=.7, tilt=12, grin=.2), dy=-20)   # smug
    c1 = st("c1", 6, 545, 460, F.FACE("shout", look=(0, -.25), lid=.12, open=0), sac=.7, dy=30)
    hx, hy = c1.info["head"]
    c2 = frog("c2", -15, -6, hx + 8, hy - 170, 180, laugh(-.1))
    marks = F.cel_draw(lambda c: (shout_mouth(c, c1.info["mouth"][0], c1.info["mouth"][1] - c1.info["hpx"] * .03,
                                  c1.info["hpx"] * .78, c1.info["hpx"] * .4, corners=.45, lw=max(6, c1.info["hpx"] * .024)),
                                  sad_brows(c, c3.info)))
    print("c1", c1.info["head"], c1.info["hpx"], c1.info["mouth"])
    img = F.cel_layers([back, c3, c4, c5, c6, c1, marks, c2, front])
    save("b_shot08_rim_jeer.png", img)

# ---------------------------------------------------------------- (c) shot 17: frog 2 in the pit looking up, smiling; the crowd at the rim
def frame_c():
    F.CEL_LIGHT[0] = (.5, -1.0)
    geo = dict(cx=540, cy=330, rx=540, ry=215, floor_y=1480, sky=F.GOLD_SKY, sun=(830, 250, 40),
               clouds=[(300, 210, .5), (640, 330, .32)], puddle=(250, 1760, 150, 30))
    bg = F.cel_draw(lambda c: F.pit_up_cel(c, **geo))
    jeer = lambda o=.5, lx=0: F.FACE("shout", look=(lx, -1), open=o, corners=.95, lid=.3, tilt=10)
    spots = [("c3", 140, 150, F.FACE("blank", look=(0, -1), mouth="frown", corners=-.4, lid=.3), 0, 22),
             ("c4", 40, 140, jeer(.5), 0, -22),
             ("c5", 124, 165, F.FACE("shout", look=(0, -1), open=.3, down=.3), 0, 16),
             ("c6", 58, 160, F.FACE("smile", look=(0, -1), lid=.55, corners=.7, grin=.2), 0, -16),
             ("c2", 78, 150, jeer(.6), 0, -10),
             ("c1", 104, 200, F.FACE("shout", look=(0, -1), open=0, lid=.1), .7, 8)]
    crowd = rim_crowd(geo, spots)
    i1 = crowd[-1].info
    em = ell_mask(geo["cx"], geo["cy"], geo["rx"] * .985, geo["ry"] * .985)
    mk = F.cel_draw(lambda c: (shout_mouth(c, i1["mouth"][0], i1["mouth"][1] - i1["hpx"] * .03, i1["hpx"] * .78, i1["hpx"] * .4, corners=.45,
                                           lw=max(4, i1["hpx"] * .024)), sad_brows(c, crowd[0].info)))
    mk = (mk[0], mk[1] * em)
    crowd = crowd + [mk]
    lip = F.cel_draw(lambda c: F.pit_up_cel(c, part="lip", **{k: geo[k] for k in ("cx", "cy", "rx", "ry")}))
    hero = frog("frog2", -14, 8, 560, 1250, 640, F.FACE("bright", look=(-.1, .95), lid=.12, corners=.9, grin=.15))
    print("hero", hero.info["head"], hero.info["hpx"])
    def front(c):
        F.root_cel(c, [(-30, 700), (60, 860), (40, 1080), (110, 1300)], w=26, seed=3)
        F.root_cel(c, [(1110, 820), (1010, 990), (1040, 1200)], w=22, seed=5)
        F.pebbles(c, 120, 1820, 5, 1.8, col="#8a7e7a", seed=8); F.pebbles(c, 960, 1860, 4, 1.6, col="#8a7e7a", seed=9)
    fr = F.cel_draw(front)
    sh = contact_plane(570, 1790, 400, 50, .5)
    img = F.cel_layers([bg] + crowd + [lip, sh, hero, fr])
    save("c_shot17_pit_up.png", img)

# ---------------------------------------------------------------- (d) the moral: a person in their own pit, people jeering at the rim
def frame_d():
    from doodle import person, arm as darm, creases, belt, collar, buttons, flat_cap
    doodle.LIGHT[0] = (.5, -1.0); F.CEL_LIGHT[0] = (.5, -1.0)
    geo = dict(cx=540, cy=340, rx=540, ry=225, floor_y=1500, sky=F.GOLD_SKY, sun=(860, 230, 40), clouds=[(330, 200, .5)])
    bg = F.cel_draw(lambda c: F.pit_up_cel(c, **geo))
    op = skia.Path().addOval(skia.Rect.MakeLTRB(geo["cx"] - geo["rx"], geo["cy"] - geo["ry"], geo["cx"] + geo["rx"], geo["cy"] + geo["ry"]))
    crowd = [  # x, rim angle, scale, head spec, cloth (back to front)
        (110, 168, .78, dict(yaw=24, pitch=-8, eyes="half", brows="angry", mouth="smirk", hair="short", hair_col="black"), "#3f6fb0"),
        (970, 12, .76, dict(yaw=-24, pitch=-8, eyes="dot", brows="sad", mouth="frown", hair="bun", hair_col="grey"), "#7b6fc0"),
        (300, 140, .9, dict(yaw=12, pitch=-10, eyes="happy", brows="flat", mouth="open", hair="bun", hair_col="ginger"), "#b8323c"),
        (790, 42, .88, dict(yaw=-12, pitch=-10, eyes="happy", brows="flat", mouth="open", hair="fringe", hair_col="brown"), "#e9a03c"),
        (545, 96, .98, dict(yaw=0, pitch=-12, eyes="half", brows="angry", mouth="grin", hat=flat_cap), "#6b7a4c")]
    layers = []
    for i, (x, ang, sc, hd, cl) in enumerate(crowd):
        a = math.radians(ang); by = geo["cy"] + geo["ry"] * math.sin(a)
        def draw(c, x=x, by=by, sc=sc, hd=hd, cl=cl, ang=ang):
            c.save(); c.clipPath(op, doAntiAlias=True)
            person(c, x, by - 150 * sc, sc, rot=-(ang - 90) * .3, head=hd, body=dict(build="mid", robe=False, cloth=cl, clothing=[creases, collar("#e4dcc8")]),
                   arms=[dict(pts=darm(-1, (-120, 220), (-60, 110)), hand="fist"), dict(pts=darm(1, (130, 220), (70, 110)), hand="fist")])
            c.restore()
        layers.append(lit_layer(F.cel_draw(draw), ink_px=6, rim_px=4))
    lip = F.cel_draw(lambda c: F.pit_up_cel(c, part="lip", **{k: geo[k] for k in ("cx", "cy", "rx", "ry")}))
    def hero(c):
        person(c, 560, 1230, 2.15, head_rot=-3, head=dict(yaw=-12, pitch=-16, eyes="up", brows="flat", mouth="smile", hair="short", hair_col="brown"),
               body=dict(build="mid", robe=False, cloth="#4f8a6a", clothing=[creases, collar("#e4dcc8"), buttons(3, 150, 56)]),
               arms=[dict(pts=darm(-1, (-170, 330), (-150, 470)), hand="open"), dict(pts=darm(1, (170, 330), (150, 470)), hand="open")])
    me = lit_layer(F.cel_draw(hero), ink_px=10, rim_px=7, grad=.26)
    def front(c):
        F.root_cel(c, [(-30, 760), (70, 930), (40, 1160)], w=26, seed=3)
        F.root_cel(c, [(1110, 880), (1010, 1050), (1050, 1240)], w=22, seed=5)
    fr = F.cel_draw(front)
    img = F.cel_layers([bg] + layers + [lip, me, fr])
    save("d_moral_person_pit.png", img)

if __name__ == "__main__":
    which = sys.argv[1:] or ["a", "b", "c", "d"]
    for w in which: globals()["frame_" + w]()
