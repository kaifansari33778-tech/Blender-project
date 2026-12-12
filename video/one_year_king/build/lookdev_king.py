"""lookdev_king.py - the LOOK GATE frames and sheets for one_year_king (Artist A).
    python3 lookdev_king.py frames   -> lookdev/frame_a..d.png and lookdev/sets_sheet.png
    python3 lookdev_king.py cast     -> lookdev/cast_sheet.png
    python3 lookdev_king.py jungle   -> lookdev/jungle_plate.png (the wild island, same camera as frame d)
Plates are cached in build/cache_lookdev/ (delete to re-render)."""
import os, sys, math, pickle
import numpy as np
import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cast_king as K
import sets_king as S

ROOT = os.path.dirname(HERE)
LOOK = os.path.join(ROOT, "lookdev")
CACHE = os.path.join(HERE, "cache_lookdev")
os.makedirs(LOOK, exist_ok=True); os.makedirs(CACHE, exist_ok=True)
FONT = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "assets", "fonts", "ariblk.ttf")
HEAD_M = .246            # head radius in metres at scale 1 (a figure is about 1.7 m)


def cached(key, fn):
    p = os.path.join(CACHE, key + ".pkl")
    if os.path.exists(p):
        with open(p, "rb") as f:
            return pickle.load(f)
    pl = fn()
    with open(p, "wb") as f:
        pickle.dump(pl, f)
    return pl


def fig_at(cam, P, cheat=1.0):
    """screen head centre and cast scale for a head at world point P"""
    x, y, z = cam.project(P)
    return x, y, HEAD_M * cheat * cam.f / z / 100.0


def light_from(cam, sun, rim=None):
    d = np.asarray(sun, float)
    K.set_light(float(d @ cam.right), float(-(d @ cam.up)), rim)


def layer(pl, fn, depth=None, bias=0.0):
    pl.overlay(fn, depth=depth, bias=bias)


def to_png(pl, path):
    img = (np.clip(pl.rgb, 0, 1) * 255).astype(np.uint8)
    cv2.imwrite(path, img[..., ::-1])


# ============================================================================================ frame a: the party king feasting
def frame_a():
    cam = S.Cam((-2.35, 1.6, -0.6), yaw=10, pitch=4, f=1150)
    pl = cached("hall_gold_a", lambda: S.hall(cam, "gold", table=True))
    pl.cam = cam
    S.hall_dressing(pl)
    S.feast_items(pl, z_from=4.2)
    # a servant far down the hall with a roast, a second king passed out over the table further on (the running gag)
    light_from(cam, S.TIMES["gold"]["sun"], rim="#ffd9a0")
    for (name, P, pose, ex, yaw, full) in (("servant", (2.6, 1.58, 9.0), "tray", "neutral", -25, True),):
        x, y, s = fig_at(cam, P, 1.15)
        layer(pl, lambda c, x=x, y=y, s=s: K.draw(c, name, x, y, s, pose=pose, expression=ex, yaw=yaw, full=full),
              depth=cam.dist(P) - .5)
    # the near end of the table: cloth hem with folds and gold trim (over the plate's plain box)
    x0, x1, z0, z1, ty = S.HALL["table"]
    def cloth(c):
        pr = cam.project
        a, b = pr((x0 - .06, ty + .06, z0 - .06)), pr((x1 + .06, ty + .06, z0 - .06))
        a2, b2 = pr((x0 - .06, .3, z0 - .06)), pr((x1 + .06, .3, z0 - .06))
        n = 9
        hem = [(a2[0] + (b2[0] - a2[0]) * i / n, a2[1] + (b2[1] - a2[1]) * i / n + (18 if i % 2 else 0)) for i in range(n + 1)]
        face = S.poly([a[:2], b[:2]] + hem[::-1])
        S.grad_fill(c, face, (a[0], a[1]), (a2[0], a2[1] + 40), ["#f4ece0", "#c8b4c4"])
        for i in range(1, n):
            p0 = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n + 30); p1 = hem[i]
            c.drawLine(p0[0], p0[1], p1[0], p1[1] - 6, S.P_ink(3.2, "#a898b0"))
        band = S.poly([a[:2], b[:2], (b[0], b[1] + 26), (a[0], a[1] + 26)])
        c.drawPath(band, S.P_fill("#e2a83a")); c.drawPath(band, S.P_ink(4))
        c.drawPath(face, S.P_ink(5.5))
    layer(pl, cloth)
    # the fat king: chest-up, big, grinning, drumstick and goblet; he sits at the table's corner
    light_from(cam, S.TIMES["gold"]["sun"], rim="#ffd9a0")
    layer(pl, lambda c: K.draw(c, "king_fat", 395, 720, 1.82, pose="feast", expression="feast", yaw=22))
    # the feast in front of him (bottom, under the caption band)
    def near_food(c):
        X = K.Ctx(1.6)
        c.save(); c.translate(0, 0)
        plate = S.poly([(470, 1700), (1060, 1640), (1100, 1800), (520, 1880)])
        tab = S.poly([(-20, 1560), (1100, 1470), (1100, 1920), (-20, 1920)])
        S.grad_fill(c, tab, (0, 1500), (0, 1920), ["#f6efe4", "#d8c8d0"])
        for i in range(8):
            c.drawLine(-20 + i * 150, 1600 - i * 12, 40 + i * 150, 1920, S.P_ink(3, "#c4b4c4"))
        c.drawPath(tab, S.P_ink(7))
        c.restore()
        K.cel(c, X, K.oval(760, 1760, 300, 70), "#e8eef4", "#9aa4bc", amt=26, gloss=.8)
        chick = K.smooth([(560, 1750), (580, 1610), (720, 1560), (900, 1590), (970, 1700), (940, 1760)], k=.17)
        K.cel(c, X, chick, "#c8742c", "#7e3a1a", amt=50, gloss=1.2,
              deco=lambda cc: [K.taper(cc, [(640 + i * 70, 1600), (660 + i * 70, 1720)], 5, K.C("#9a4a1e")) for i in range(4)])
        for sx in (585, 950):
            K.cel(c, X, K.union(K.rrect(sx - 12, 1700, sx + 12, 1760, 8), K.oval(sx, 1690, 20, 20)), "#f6efe0", "#cfc3b8", amt=8)
        for j in range(12):
            gx = 140 + (j % 4) * 46 + (j // 4) * 22; gy = 1700 - (j // 4) * 42
            K.cel(c, X, K.oval(gx, gy, 30, 30), "#8a4aaa", "#4a1e6a", amt=12, gloss=.9)
        K.cel(c, X, K.smooth([(150, 1600), (190, 1560), (240, 1580)], False) if False else K.oval(220, 1560, 22, 10, -30), "#6aa84a", "#2e6a3a", amt=6)
    layer(pl, near_food)
    return pl


# ============================================================================================ frame b: the young king, the throne at dawn
def frame_b():
    cam = S.Cam((0.7, 1.9, 26.0), yaw=-.8, pitch=4.0, f=1120)
    pl = cached("hall_dawn_b", lambda: S.hall(cam, "dawn", table=False))
    pl.cam = cam
    S.hall_dressing(pl)
    light_from(cam, S.TIMES["dawn"]["sun"], rim="#ffe2b8")
    tz = S.HALL["L"] - 1.6
    cheat = 1.6
    head_y = 1.05 + 5.9 * HEAD_M * cheat
    x, y, s = fig_at(cam, (0, head_y, tz - .05), cheat)
    layer(pl, lambda c: K.draw(c, "young_king", x, y, s, pose="throne", expression="calm", yaw=8, full=True))
    # the throne's arms come back over his sides (he sits IN it)
    def arms(c):
        for sx in (-1, 1):
            a = cam.project((sx * 1.22, 2.35, tz - .7)); b = cam.project((sx * 1.22, 1.05, tz - .7))
            w = cam.scale_at((0, 2, tz), .45)
            p = S.poly([(a[0] - w / 2, a[1]), (a[0] + w / 2, a[1]), (b[0] + w / 2, b[1]), (b[0] - w / 2, b[1])])
            S.cel_shape(c, p, "#e0a836", "#9a6420", amt=w * .3, ink=3.2)
            k = cam.project((sx * 1.22, 2.42, tz - .7))
            q = skia.Path(); q.addCircle(k[0], k[1], w * .55)
            S.cel_shape(c, q, "#f3c13c", "#b8661c", amt=w * .25, ink=3.2, gloss=1)
    layer(pl, arms)
    return pl


# ============================================================================================ frame c: the harbour at dawn
QUAY = dict(x0=-14.0, x1=-1.0, top=1.4)


def harbour_plate(cam):
    SK = dict(S.SKIES["dawn"])
    SK["sun"] = S.norm((.42, .075, 1.0))
    isl = S.Island("wild", at=(330.0, 1250.0))
    boxes = [(10, (QUAY["x0"], -4, -20), (QUAY["x1"], QUAY["top"], 90), "#cbb49a"),
             (11, (QUAY["x1"], -4, 7.0), (QUAY["x1"] + 1.1, .75, 11.5), "#b89c84"),
             (12, (QUAY["x1"], -4, 7.0), (QUAY["x1"] + .55, 1.08, 11.5), "#c0a88c")]
    cyls = [(20 + i, -1.6, z, .2, 0, 1.85, "#5e5a68") for i, z in enumerate((4.0, 24.0, 34.0))]
    cyls += [(30 + i, x, z, .22, -2, 2.4, "#7a5440") for i, (x, z) in enumerate(((3.6, 8.5), (3.6, 13.5), (6.0, 30), (8.5, 30)))]
    cyls += [(40, -7.5, 62, 2.2, 0, 16.0, "#f2ece4")]

    def seams(tr, col):
        P = tr.point(); y, z, x = P[..., 1], P[..., 2], P[..., 0]
        m = (tr.ID == 10) | (tr.ID == 11) | (tr.ID == 12)
        course = np.floor(y / .42)
        joint = np.abs(((z + course * .55) / 1.2) - np.round((z + course * .55) / 1.2)) * 1.2
        rowl = np.abs(y / .42 - np.round(y / .42)) * .42
        topj = (np.abs(x / 1.3 - np.round(x / 1.3)) * 1.3 < .03) | (np.abs(z / 1.3 - np.round(z / 1.3)) * 1.3 < .03)
        top = np.abs(tr.N[..., 1]) > .5
        dk = m & (((rowl < .022) | (joint < .022)) & ~top | (top & topj))
        col[dk] = col[dk] * .7
        lh = tr.ID == 40
        band = lh & ((np.floor(y / 2.2) % 2) == 1)
        col[band] = col[band] * np.array([1.0, .45, .42], np.float32)
        wet = m & (y < .5) & ~top
        col[wet] = col[wet] * np.array([.72, .78, .8], np.float32)
    clouds = [(170, 380, 420, 96, 11), (860, 250, 360, 80, 12), (560, 620, 300, 62, 13), (950, 700, 220, 48, 14)]
    pl = S.outdoor(cam, SK, islands=[isl], boxes=boxes, cyls=cyls, ss=2, clouds=clouds, sun_r=74, albedo=seams)
    return pl, SK


def frame_c():
    cam = S.Cam((-3.4, 3.05, -1.0), yaw=11, pitch=-4.0, f=1120)
    pl, SK = cached("harbour_c", lambda: harbour_plate(cam))
    pl.cam = cam
    light_from(cam, SK["sun"], rim="#ffe0b0")
    # lighthouse lamp room and cap
    def lh(c):
        a = cam.project((-7.5, 16.0, 62)); s_ = cam.scale_at((-7.5, 16, 62), 1.0)
        room = S.poly([(a[0] - 1.3 * s_, a[1]), (a[0] + 1.3 * s_, a[1]), (a[0] + 1.3 * s_, a[1] - 1.8 * s_), (a[0] - 1.3 * s_, a[1] - 1.8 * s_)])
        c.drawPath(room, S.P_fill("#ffe8a8")); c.drawPath(room, S.P_ink(3))
        cap = S.poly([(a[0] - 1.8 * s_, a[1] - 1.8 * s_), (a[0] + 1.8 * s_, a[1] - 1.8 * s_), (a[0], a[1] - 3.4 * s_)])
        S.cel_shape(c, cap, "#c0403a", "#7a2228", amt=s_ * .5, ink=3)
    layer(pl, lh, depth=cam.dist((-7.5, 16, 62)) - 3)
    # ropes from the bollards to the boat; the boat, the boatman standing at the stern with his oar
    bpos = (1.25, 0.0, 10.6)
    def boat_back(c):
        info = S.boat(c, cam, bpos, yaw=4, L=5.4, B=1.8, layer="back")
        pl.binfo = info
    layer(pl, boat_back, depth=cam.dist(bpos) - 2.5)
    st = (1.2, .45, 10.6 - 1.6)
    bx, by, bs = fig_at(cam, (st[0], st[1] + 5.9 * HEAD_M * 1.3, st[2]), 1.3)
    layer(pl, lambda c: K.draw(c, "boatman", bx, by, bs, pose="oar", expression="kind", yaw=-28, full=True), depth=cam.dist(st) - 1.0)
    def boat_front(c):
        S.boat(c, cam, bpos, yaw=4, L=5.4, B=1.8, layer="front")
        a = cam.project((-1.6, 1.8, 4.0)); b = cam.project((0.1, .9, 9.6))
        c.drawPath(S.smooth([a[:2], ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 16), b[:2]], False), S.P_ink(6))
        c.drawPath(S.smooth([a[:2], ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 16), b[:2]], False), S.P_ink(3, "#d8b880"))
    layer(pl, boat_front, depth=cam.dist(bpos) - 2.8)
    # onlookers further along the quay (small, true scale)
    for i, (P, nm, ex, yw) in enumerate((((-4.2, 1.4 + 5.9 * HEAD_M, 17.0), "crowd_b", "sad", 20), ((-5.4, 1.4 + 5.9 * HEAD_M, 18.2), "crowd_c", "neutral", 25),
                                         ((-3.4, 1.4 + 5.9 * HEAD_M * .8, 19.0), "crowd_d", "surprised", 10))):
        x, y, s = fig_at(cam, P, 1.0 if nm != "crowd_d" else .8)
        layer(pl, lambda c, x=x, y=y, s=s, nm=nm, ex=ex, yw=yw: K.draw(c, nm, x, y, s, pose="calm" if nm != "crowd_d" else "idle",
                                                                        expression=ex, yaw=yw, full=True), depth=cam.dist(P) - .3)
    def props(c):
        for (x, z, kind) in ((-3.0, 15.5, "barrel"), (-3.7, 16.3, "barrel"), (-2.2, 13.0, "coil"), (-4.2, 14.2, "crate")):
            p = cam.project((x, QUAY["top"], z)); s_ = cam.scale_at((x, QUAY["top"], z), 1.0); lw = max(3, s_ * .03)
            if kind == "barrel":
                w, h = .36 * s_, .95 * s_
                body = S.smooth([(p[0] - w, p[1]), (p[0] - w * 1.12, p[1] - h * .5), (p[0] - w, p[1] - h), (p[0] + w, p[1] - h),
                                 (p[0] + w * 1.12, p[1] - h * .5), (p[0] + w, p[1])], k=.12)
                S.cel_shape(c, body, "#a8744a", "#5e3a2a", light=(K.LIGHT[0], K.LIGHT[1]), amt=w * .5, ink=lw)
                for t in (.18, .82):
                    c.drawLine(p[0] - w * 1.08, p[1] - h * t, p[0] + w * 1.08, p[1] - h * t, S.P_ink(lw * 1.6, "#4e4a58"))
                top = skia.Path(); top.addOval(skia.Rect.MakeXYWH(p[0] - w, p[1] - h - w * .3, 2 * w, w * .6))
                S.cel_shape(c, top, "#c08a5a", "#7a4a2a", amt=3, ink=lw)
            elif kind == "coil":
                for k_ in range(3):
                    o = skia.Path(); o.addOval(skia.Rect.MakeXYWH(p[0] - .5 * s_ + k_ * .06 * s_, p[1] - .2 * s_ - k_ * .08 * s_, (1 - k_ * .12) * s_, .32 * s_))
                    c.drawPath(o, S.P_ink(.12 * s_ + lw * 2)); c.drawPath(o, S.P_ink(.12 * s_, "#d8b880"))
            else:
                w, h = .5 * s_, .7 * s_
                fr = S.poly([(p[0] - w, p[1]), (p[0] + w, p[1]), (p[0] + w, p[1] - h), (p[0] - w, p[1] - h)])
                S.cel_shape(c, fr, "#c89a62", "#80583a", light=(K.LIGHT[0], K.LIGHT[1]), amt=w * .3, ink=lw)
                c.drawLine(p[0] - w, p[1] - h, p[0] + w, p[1], S.P_ink(lw * .8)); c.drawLine(p[0] - w, p[1], p[0] + w, p[1] - h, S.P_ink(lw * .8))
    layer(pl, props)
    # the crying king, led by a guard toward the boat (chest-up, big, overlapping)
    layer(pl, lambda c: K.draw(c, "guard", 205, 915, .8, pose="lead", expression="worried", yaw=30, look=(1, .2)))
    layer(pl, lambda c: K.draw(c, "king_beard", 395, 790, 1.28, pose="beg", expression="crying", yaw=24))
    return pl


# ============================================================================================ frame d: the built island at sunrise
def island_plate(cam, state):
    SK = dict(S.SKIES["sunrise" if state == "built" else "gloom"]); SK["sun"] = S.norm((.85, .3, -.3))
    isl = S.Island(state)
    clouds = [(200, 260, 400, 96, 21), (840, 150, 320, 80, 22), (700, 470, 260, 58, 23)]
    pl = S.outdoor(cam, SK, islands=[isl], ss=2, clouds=clouds, sun_r=0)
    return pl, SK, isl


CAM_D = dict(pos=(-2.0, 3.6, -124.0), yaw=6, pitch=2.0, f=1100)


def frame_d(state="built"):
    cam = S.Cam(CAM_D["pos"], yaw=CAM_D["yaw"], pitch=CAM_D["pitch"], f=CAM_D["f"])
    pl, SK, isl = cached("island_%s_d" % state, lambda: island_plate(cam, state))
    pl.cam = cam
    light_from(cam, SK["sun"], rim=None)
    if state == "built":
        # the palace he built on the hill, the village by the beach, trees, the jetty, the people waiting
        houses = [(-14, -70, 0), (-4, -66, 15), (8, -71, -10), (18, -67, 8), (30, -72, -18), (40, -66, 12), (-24, -66, 20), (24, -60, 0),
                  (-10, -58, -8), (4, -56, 10)]
        items = []
        for (x, z, yw) in houses:
            items.append((cam.dist((x, 0, z)), "house", x, z, yw))
        for (x, z) in ((-14, -79), (46, -76), (34, -78), (52, -70)):
            items.append((cam.dist((x, 0, z)), "palm", x, z, 0))
        items.sort(key=lambda q: -q[0])
        smokes = []
        def village(c):
            # the new palace on the big hill
            hx, hz = -28.0, 34.0; hy = isl.hat(hx, hz)
            for tx in (-10, 10):
                ty_ = isl.hat(hx + tx, hz - 5) - 1.5
                p = cam.project((hx + tx, ty_, hz - 5)); tp = cam.project((hx + tx, ty_ + 17, hz - 5)); s_ = cam.scale_at((hx + tx, hy, hz), 1.0)
                tw = 2.2 * s_
                body = S.poly([(p[0] - tw, p[1]), (p[0] + tw, p[1]), (tp[0] + tw, tp[1]), (tp[0] - tw, tp[1])])
                S.cel_shape(c, body, "#f4ead8", "#b8a8b8", amt=tw * .5, ink=3)
                cone = S.poly([(tp[0] - tw * 1.3, tp[1]), (tp[0] + tw * 1.3, tp[1]), (tp[0], tp[1] - 3.2 * tw)])
                S.cel_shape(c, cone, "#3a6ab0", "#22407a", amt=tw * .5, ink=3)
                fl = S.poly([(tp[0], tp[1] - 3.2 * tw), (tp[0], tp[1] - 4.6 * tw), (tp[0] + 1.8 * tw, tp[1] - 4.2 * tw), (tp[0], tp[1] - 3.8 * tw)])
                c.drawPath(fl, S.P_fill("#f3c13c")); c.drawPath(fl, S.P_ink(2.5))
            S.house(c, cam, hx, min(isl.hat(hx - 7, hz - 5), isl.hat(hx + 7, hz - 5)) - .8, hz, w=14, d=10, hgt=9, yaw=-12, wall="#f6eedc",
                    roof="#3a6ab0", chimney=False, sun=SK["sun"])
            for d, kind, x, z, yw in items:
                y = isl.hat(x, z)
                if kind == "house":
                    r = S.house(c, cam, x, y - .6, z, w=5, d=6, hgt=3.4, yaw=yw, roof=["#c8503a", "#d0703a", "#b8423a"][int(abs(x)) % 3],
                                wall=["#f6eedc", "#f2e2c4", "#efe6dc"][int(abs(z)) % 3], sun=SK["sun"])
                    if r and int(abs(x)) % 3 == 0:
                        smokes.append(r)
                else:
                    S.tree(c, cam, x, y - .2, z, hgt=7, r=2.4, col="#6aa84a", sh="#2f6a3a", kind="palm")
            for i, (sx, sy, ss_) in enumerate(smokes):
                S.smoke(c, sx, sy, ss_, seed=i)
        layer(pl, village, depth=60)
        # the jetty from the beach into the water
        def jetty(c):
            for z in np.arange(-96, -78, .9):
                a = cam.project((10.0, .9, z)); b = cam.project((13.0, .9, z)); a2 = cam.project((10.0, .9, z + .8)); b2 = cam.project((13.0, .9, z + .8))
                p = S.poly([a[:2], b[:2], b2[:2], a2[:2]])
                c.drawPath(p, S.P_fill("#c89a62")); c.drawPath(p, S.P_ink(2))
            for z in (-96, -90, -84):
                for x in (10.0, 13.0):
                    a = cam.project((x, 1.0, z)); b = cam.project((x, -1.5, z)); w = cam.scale_at((x, 0, z), .3)
                    p = S.poly([(a[0] - w, a[1]), (a[0] + w, a[1]), (b[0] + w, b[1]), (b[0] - w, b[1])])
                    c.drawPath(p, S.P_fill("#7a5440")); c.drawPath(p, S.P_ink(2))
        layer(pl, jetty, depth=cam.dist((11, 0, -96)) - 1)
        # people waiting on the beach: true scale, cheated 1.6x so arms and faces read
        crowd = [("crowd_a", 3.0, -81, "wave", "cheer", -30), ("worker", 5.4, -80.2, "cheer", "cheer", -20), ("farmer", 7.6, -81.5, "hoe", "smile", -25),
                 ("crowd_d", 9.6, -80.6, "cheer", "cheer", -15), ("builder", 15.6, -80.0, "hammer", "cheer", -35), ("crowd_b", 17.6, -81.2, "wave", "smile", -30),
                 ("crowd_e", 19.6, -80.4, "wave", "cheer", -25), ("mason", 22.0, -79.6, "cheer", "cheer", -30), ("crowd_c", 24.0, -80.8, "calm", "smile", -20),
                 ("servant", 1.0, -80.0, "wave", "cheer", -10)]
        crowd.sort(key=lambda q: -cam.dist((q[1], 0, q[2])))
        for nm, x, z, pose, ex, yw in crowd:
            gy = max(isl.hat(x, z), .2)
            cheat = 1.6
            P = (x, gy + 5.9 * HEAD_M * cheat, z)
            fx, fy, s = fig_at(cam, P, cheat)
            layer(pl, lambda c, fx=fx, fy=fy, s=s, nm=nm, pose=pose, ex=ex, yw=yw: K.draw(c, nm, fx, fy, s, pose=pose, expression=ex, yaw=yw, full=True),
                  depth=cam.dist((x, gy, z)) - .5)
    else:
        jungle_dressing(pl, cam, isl)
        return pl
    # the boat, side-on, crossing toward the jetty: the boatman rowing at the stern, the young king standing at the bow
    bpos = (-1.25, 0.0, -117.4)
    layer(pl, lambda c: S.boat(c, cam, bpos, yaw=78, L=4.8, B=1.7, layer="back"))
    light_from(cam, SK["sun"], rim="#fff0c8")
    cheat = 1.3
    def Wb(u, v, h):
        ca, sa = math.cos(math.radians(78)), math.sin(math.radians(78))
        return (bpos[0] + v * ca + u * sa, bpos[1] + h, bpos[2] - v * sa + u * ca)
    st = Wb(-1.45, 0, .4)
    bx, by, bs = fig_at(cam, (st[0], st[1] + 5.9 * HEAD_M * cheat, st[2]), cheat)
    layer(pl, lambda c: K.draw(c, "boatman", bx, by, bs, pose="oar", expression="kind", yaw=30, full=True, mirror=False))
    kp = Wb(1.15, 0, .45)
    kx, ky, ks = fig_at(cam, (kp[0], kp[1] + 5.9 * HEAD_M * cheat, kp[2]), cheat)
    layer(pl, lambda c: K.draw(c, "young_king", kx, ky, ks, pose="wave", expression="warm", yaw=34, full=True))
    layer(pl, lambda c: S.boat(c, cam, bpos, yaw=78, L=4.8, B=1.7, layer="front"))
    return pl


def jungle_dressing(pl, cam, isl, seed=3):
    """the wild island: twisted bare trunks and roots at the tree line, hanging vines, dark leaves framing the corners.
    Dark and tangled, never gory: no bones, no skulls."""
    rnd = np.random.default_rng(seed)
    def roots(c):
        for i in range(16):
            x = rnd.uniform(-60, 60); z = -84 + rnd.uniform(-3, 3)
            y = isl.hat(x, z, ground=True)
            b = cam.project((x, y - .5, z)); s_ = cam.scale_at((x, y, z), 1.0)
            if b[2] < 1:
                continue
            h = rnd.uniform(6, 11)
            pts = [(b[0], b[1])]
            for k in range(1, 6):
                pts.append((b[0] + rnd.uniform(-1.2, 1.2) * s_ + math.sin(k * 1.7 + i) * s_ * .8, b[1] - h * s_ * k / 5))
            w = max(3, s_ * .55)
            c.drawPath(S.smooth(pts, False), S.P_ink(w + 5)); c.drawPath(S.smooth(pts, False), S.P_ink(w, "#4a3a3a"))
            for sd in (-1, 1):
                r = [(b[0], b[1] - s_ * .6), (b[0] + sd * s_ * 1.4, b[1] - s_ * .2), (b[0] + sd * s_ * 2.4, b[1] + s_ * .3)]
                c.drawPath(S.smooth(r, False), S.P_ink(w * .7 + 4)); c.drawPath(S.smooth(r, False), S.P_ink(w * .7, "#4a3a3a"))
        for i in range(26):
            x = rnd.uniform(-70, 70); z = -76 + rnd.uniform(-4, 8)
            y = isl.hat(x, z, ground=False)
            a = cam.project((x, y, z)); s_ = cam.scale_at((x, y, z), 1.0)
            if a[2] < 1:
                continue
            L = rnd.uniform(4, 9) * s_
            pts = [(a[0], a[1]), (a[0] + s_ * .6, a[1] + L * .35), (a[0] - s_ * .5, a[1] + L * .7), (a[0] + s_ * .3, a[1] + L)]
            c.drawPath(S.smooth(pts, False), S.P_ink(max(2.5, s_ * .25) + 3)); c.drawPath(S.smooth(pts, False), S.P_ink(max(1.5, s_ * .25), "#2e5a3a"))
    pl.overlay(roots, depth=22)
    def leaves(c):
        for (x, y, ang, L, col) in ((-40, 1500, -20, 520, "#1e4434"), (-60, 1720, 10, 600, "#24503a"), (1120, 1560, 200, 560, "#1e4434"),
                                   (1130, 1780, 170, 520, "#2a5a3c"), (-30, 1880, -40, 460, "#2a5a3c"), (1100, 1920, 215, 420, "#24503a")):
            a = math.radians(ang); ex, ey = x + math.cos(a) * L, y + math.sin(a) * L
            nx, ny = -math.sin(a) * L * .22, math.cos(a) * L * .22
            mx, my = (x + ex) / 2, (y + ey) / 2
            leaf = S.smooth([(x, y), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)], k=.2)
            S.cel_shape(c, leaf, col, "#12281e", light=(.6, -.8), amt=L * .06, ink=6)
            c.drawLine(x, y, ex, ey, S.P_ink(3, "#3e7a4a"))
    pass


def label(c, txt, x, y, size=34, col="#2a1d1f", align="l"):
    font = skia.Font(skia.Typeface.MakeFromFile(FONT), size)
    w = font.measureText(txt)
    xx = x - (w / 2 if align == "c" else 0)
    c.drawString(txt, xx, y, font, skia.Paint(AntiAlias=True, Color=K.C(col)))


def sets_sheet(frames):
    W_, H_ = 1080 * 4 + 40 * 5, 1920 + 200
    surf = skia.Surface(W_, H_); c = surf.getCanvas(); c.clear(K.C("#d9c6b0"))
    label(c, "ONE YEAR KING - SETS LOOK GATE (frames at 1080x1920)", W_ / 2, 78, 58, align="c")
    names = ["a. party king feasting - the hall at golden hour", "b. the quiet young king, the throne at dawn",
             "c. the harbour at dawn: crying king led to the boat", "d. the built island at sunrise: he arrives"]
    for i, pl in enumerate(frames):
        x = 40 + i * (1080 + 40)
        c.drawImage(pl.image(), x, 140)
        c.drawRect(skia.Rect.MakeXYWH(x, 140, 1080, 1920), S.P_ink(6))
        label(c, names[i], x + 10, 140 + 1920 + 46, 34)
    out = surf.makeImageSnapshot()
    out.save(os.path.join(LOOK, "sets_sheet.png"), skia.kPNG)


def main_frames(which="abcd"):
    fns = dict(a=frame_a, b=frame_b, c=frame_c, d=frame_d)
    out = []
    for k in which:
        pl = fns[k]()
        to_png(pl, os.path.join(LOOK, "frame_%s.png" % k))
        out.append(pl)
        print("frame", k, "done", flush=True)
    if which == "abcd":
        sets_sheet(out)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "frames"
    if what == "frames":
        main_frames(sys.argv[2] if len(sys.argv) > 2 else "abcd")
    elif what == "jungle":
        pl = frame_d("wild")
        to_png(pl, os.path.join(LOOK, "jungle_plate.png"))


# ============================================================================================ the cast sheet
def panel(c, x, y, w, h, fn, title, bg="#ecdcc6"):
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 22, 22)
    c.drawRRect(r, S.P_fill(bg))
    c.save(); c.clipRRect(r, doAntiAlias=True); fn(c); c.restore()
    c.drawRRect(r, S.P_ink(5))
    label(c, title, x + w / 2, y + h + 40, 26, align="c")


def cast_sheet():
    K.set_light(-.55, -.83, None)
    W_, H_ = 2160, 4170
    surf = skia.Surface(W_, H_); c = surf.getCanvas(); c.clear(K.C("#d9c6b0"))
    label(c, "ONE YEAR KING - THE CAST (cel finish, ball heads, ball hands)", W_ / 2, 76, 54, align="c")
    y0 = 120
    # row 1: the four party kings, chest-up, each in his signature state
    kings = [("king_fat", "feast", "feast", 18, "KING 1 (fat) - feasting grin"),
             ("king_skinny", "drink", "drunk", -14, "KING 2 (skinny) - drunk"),
             ("king_beard", "fret", "worried", 16, "KING 3 (bearded) - worried side-eye"),
             ("king_young", "toast", "smug", -18, "KING 4 (young, smug) - smug")]
    for i, (nm, pose, ex, yaw, t) in enumerate(kings):
        x = 30 + i * 530
        panel(c, x, y0, 500, 700, lambda cc, nm=nm, pose=pose, ex=ex, yaw=yaw, x=x: K.draw(cc, nm, x + 250, y0 + 330, 1.18, pose=pose, expression=ex, yaw=yaw), t)
    y1 = y0 + 700 + 80
    label(c, "...and every one of them on his last day:", 40, y1 + 6, 34, "#5a3a3a")
    y1 += 30
    ends = [("king_fat", "fret", "crying", 10, "crying"), ("king_skinny", "beg", "beg", -8, "begging"),
            ("king_beard", "dragged", "crying", 6, "dragged, crying"), ("king_young", "beg", "beg", 12, "begging")]
    for i, (nm, pose, ex, yaw, t) in enumerate(ends):
        x = 30 + i * 530
        panel(c, x, y1, 500, 420, lambda cc, nm=nm, pose=pose, ex=ex, yaw=yaw, x=x: K.draw(cc, nm, x + 250, y1 + 250, 1.0, pose=pose, expression=ex, yaw=yaw), t)
    # row 3: the quiet young king
    y2 = y1 + 420 + 90
    K.draw(c, "young_king", 250, y2 + 150, .98, pose="calm", expression="calm", yaw=20, full=True)
    label(c, "THE QUIET YOUNG KING", 520 + 820, y2 + 650, 32, align="c")
    yk = [("calm", "calm", "calm"), ("think", "thoughtful", "thoughtful"), ("open", "warm", "warm smile"), ("calm", "determined", "determined")]
    for i, (pose, ex, t) in enumerate(yk):
        x = 520 + i * 410
        panel(c, x, y2 + 20, 385, 520, lambda cc, pose=pose, ex=ex, x=x: K.draw(cc, "young_king", x + 192, y2 + 250, 1.05, pose=pose, expression=ex, yaw=[14, -16, 6, -10][yk.index((pose, ex, t))]), t)
    label(c, "slim, kind eyes, a simple circlet, plain blue-grey cloak", 520 + 820, y2 + 705, 32, "#5a3a3a", align="c")
    # row 4: the boatman (+ faces), servant, guard
    y3 = y2 + 880
    K.draw(c, "boatman", 230, y3 + 300, .9, pose="oar", expression="kind", yaw=-18, full=True)
    label(c, "THE BOATMAN (old, hooded, kind)", 300, y3 + 990, 28, align="c")
    for i, (ex, t, yaw) in enumerate((("kind", "kind", 10), ("curious", "asks 'why?'", -14), ("smile", "smiles", 4))):
        x = 520 + i * 330
        panel(c, x, y3 + 20, 305, 420, lambda cc, ex=ex, x=x, yaw=yaw: K.draw(cc, "boatman", x + 152, y3 + 230, .98, pose="calm", expression=ex, yaw=yaw, prop=False), t)
    K.draw(c, "servant", 1620, y3 + 180, .85, pose="tray", expression="neutral", yaw=-14, full=True)
    label(c, "SERVANT", 1640, y3 + 820, 28, align="c")
    K.draw(c, "guard", 1980, y3 + 180, .85, pose="lead", expression="neutral", yaw=16, full=True, mirror=True)
    label(c, "GUARD (no weapon)", 1960, y3 + 820, 28, align="c")
    # row 5: builders, farmers, workers, the shore crowd
    y4 = y3 + 1010
    row = [("builder", "hammer", "work", 16, "BUILDER"), ("farmer", "hoe", "smile", -12, "FARMER"), ("worker", "basket", "cheer", 14, "WORKER"),
           ("mason", "plank", "work", -10, "WORKER (planks)"), ("crowd_a", "wave", "cheer", 12, "CROWD"), ("crowd_b", "calm", "smile", -14, "CROWD"),
           ("crowd_c", "idle", "neutral", 10, "CROWD"), ("crowd_d", "cheer", "cheer", -8, "CROWD"), ("crowd_e", "point", "surprised", 14, "CROWD")]
    for i, (nm, pose, ex, yaw, t) in enumerate(row):
        x = 120 + i * 238
        K.draw(c, nm, x, y4 + 130, .6, pose=pose, expression=ex, yaw=yaw, full=True)
        label(c, t, x, y4 + 590, 26, align="c")
    surf.makeImageSnapshot().save(os.path.join(LOOK, "cast_sheet.png"), skia.kPNG)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "cast":
    cast_sheet()
