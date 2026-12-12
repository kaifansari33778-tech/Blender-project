"""lookdev_king2.py - look gate ROUND 2 for one_year_king (Artist A).
    python3 lookdev_king2.py cast      -> lookdev/cast_additions.png (Year Glass, timekeeper, K1 baker, portraits, hanky)
    python3 lookdev_king2.py frames    -> lookdev/frame_b2.png, frame_d2.png, jungle_plate2.png, sets_sheet_v2.png
Frames a and c (approved in round 1) are re-used from lookdev/frame_a.png and frame_c.png."""
import os, sys, math
import numpy as np
import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cast_king as K
import sets_king as S
import lookdev_king as L1
from lookdev_king import cached, fig_at, light_from, layer, to_png, label, panel, HEAD_M, LOOK

SCR = "/tmp/claude-0/s/731341091777/scratchpad/ck"


# ============================================================================================ cast additions sheet
def cast_additions():
    K.set_light(-.55, -.83, None)
    W_, H_ = 2160, 3560
    surf = skia.Surface(W_, H_); c = surf.getCanvas(); c.clear(K.C("#d9c6b0"))
    label(c, "ONE YEAR KING - CAST ADDITIONS (round 2)", W_ / 2, 76, 54, align="c")
    # ---- row 1: the Year Glass, sand levels and the flip
    y0 = 150
    label(c, "THE YEAR GLASS - man-height, bronze frame, four turned posts, pale gold sand; level = sand left on top", 40, y0, 32)
    lv = [(1.0, 0, "R0: flipped, full"), (.72, 0, "level .72"), (.42, 0, "level .42"), (.14, 0, "level .14"), (0.0, 0, "R1/PAY: last grain"),
          (.86, 68, "flip: tilt 68")]
    for i, (lev, tilt, t) in enumerate(lv):
        x = 190 + i * 356
        K.draw_glass(c, x, y0 + 640, .66, level=lev, tilt=tilt, bottom=(.14 if tilt else None))
        label(c, t, x, y0 + 700, 26, align="c")
    # ---- row 2: the timekeeper: full figure beside the glass (keep, flip a, flip b) and his three faces + the phone test
    y1 = y0 + 800
    label(c, "THE TIMEKEEPER - very old, long white beard, half-lidded, grey tabard with a gold hourglass. Deadpan until the payoff.", 40, y1, 32)
    s_ = .62
    for i, (pose, ex, tilt, lev, t) in enumerate((("keep", "deadpan", 0, .55, "keep (deadpan)"), ("flip_a", "deadpan", 40, .14, "flip, drawing 1"),
                                                   ("flip_b", "deadpan", 0, .86, "flip, drawing 2"))):
        x = 110 + i * 470
        gx = x + 228 + (60 if tilt else 0)
        hy = y1 + 210
        feet = hy + 590 * s_
        K.draw_glass(c, gx, feet + 6, s_ * 1.0, level=lev, tilt=tilt, bottom=(.86 if tilt else None))
        K.draw(c, "timekeeper", x, hy, s_, pose=pose, expression=ex, yaw=22, full=True)
        label(c, t, x + 110, feet + 70, 26, align="c")
    for i, (ex, t) in enumerate((("deadpan", "deadpan"), ("tiny_smile", "tiny smile (PAYOFF)"), ("squint", "squint"))):
        x = 1460 + (i % 2) * 340; y = y1 + 40 + (i // 2) * 420
        if i == 2:
            x = 1460
        panel(c, x, y, 310, 360, lambda cc, ex=ex, x=x, y=y: K.draw(cc, "timekeeper", x + 155, y + 170, .95, pose="keep", expression=ex, yaw=10), t)
    # phone test: the same two faces at the size they have in the locked throne camera (head radius ~42 px) and at 1/3
    px_, py_ = 1800, y1 + 460
    def phone(cc):
        for j, ex in enumerate(("deadpan", "tiny_smile")):
            K.draw(cc, "timekeeper", px_ + 85 + j * 150, py_ + 80, .42, pose="keep", expression=ex, yaw=10)
            K.draw(cc, "timekeeper", px_ + 120 + j * 80, py_ + 230, .16, pose="keep", expression=ex, yaw=10)
    panel(c, px_, py_, 320, 300, phone, "phone test: 42 px / 16 px")
    # ---- row 3: K1 the baker (the fat king before the crown)
    y2 = y1 + 1010
    label(c, "K1 THE BAKER - the fat king (same face, tufts, build) before the crown: rolled sleeves, flour apron, flour on his cheek", 40, y2, 32)
    for i, (ex, cr, t) in enumerate((("jolly", None, "kneading (frame 0)"), ("frozen", "party", "the crown lands: frozen, eyes up"),
                                     ("feast", "party", "...and the king he becomes"))):
        x = 30 + i * 520
        nm = "baker" if i < 2 else "king_fat"
        panel(c, x, y2 + 30, 490, 600, lambda cc, ex=ex, cr=cr, x=x, nm=nm: K.draw(cc, nm, x + 245, y2 + 300, .95, pose=("knead" if nm == "baker" else "feast"),
                                                                                   expression=ex, yaw=12, **({"crown": cr} if nm == "baker" else {})), t)
    K.draw(c, "baker", 1840, y2 + 170, .7, pose="idle", expression="jolly", yaw=-16, full=True)
    label(c, "full figure", 1840, y2 + 660, 26, align="c")
    # ---- row 4: farewell portraits + the hanky
    y3 = y2 + 760
    label(c, "FAREWELL PORTRAITS (G2): every king painted mid-sob, and the empty frame at the end of the gallery", 40, y3, 32)
    for i, (who, ex, yaw) in enumerate((("king_skinny", "crying", 8), ("king_beard", "crying", -6), ("king_young", "crying", 10))):
        K.draw_portrait(c, 40 + i * 400, y3 + 70, 360, 470, who=who, expression=ex, yaw=yaw)
    K.draw_portrait(c, 1240, y3 + 70, 360, 470, empty=True)
    label(c, "empty frame", 1420, y3 + 600, 26, align="c")
    X = K.Ctx(1.0)
    K.draw_hanky(c, X, 1760, y3 + 160, 1.4, n=1)
    K.draw_hanky(c, X, 1980, y3 + 190, 1.1, n=5)
    label(c, "hanky / the boatman's stack", 1880, y3 + 260, 26, align="c")
    K.draw(c, "boatman", 1800, y3 + 340, .5, pose="offer", expression="curious", yaw=18, full=True)
    label(c, "boatman offers the hanky", 1860, y3 + 690, 26, align="c")
    surf.makeImageSnapshot().save(os.path.join(LOOK, "cast_additions.png"), skia.kPNG)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "cast"
    if what == "cast":
        cast_additions()


# ============================================================================================ frame b2: THE LOCKED THRONE CAMERA
import throne_king as TK


def throne_plate_cached():
    pl = cached("throne_plate_v4", lambda: TK.throne_plate(ss=2))
    pl.cam = TK.cam()
    return pl


def frame_b2(king="young_king", pose="throne", expr="calm", yaw=8, level=.62, tk_pose="keep", tk_expr="deadpan"):
    pl = throne_plate_cached()
    TK.banners(pl)
    TK.throne_back(pl)
    TK.figure_light(pl)
    x, y, s = TK.king_place(pl)
    layer(pl, lambda c: K.draw(c, king, x, y, s, pose=pose, expression=expr, yaw=yaw, full=True))
    TK.throne_front(pl)
    TK.draw_year_glass(pl, level)
    tx, ty, ts = TK.tk_place(pl)
    TK.contact_shadow(pl, tx, ty + 590 * ts, ts, 120)
    layer(pl, lambda c: K.draw(c, "timekeeper", tx, ty, ts, pose=tk_pose, expression=tk_expr, yaw=-18, full=True, mirror=True))
    print("king head r", round(100 * s), "px at", round(x), round(y), "| tk head r", round(100 * ts), flush=True)
    return pl


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "b":
    to_png(frame_b2(), os.path.join(LOOK, "frame_b2.png"))


# ============================================================================================ frame d2: the built island at sunrise
CAM_D = dict(pos=(-2.0, 3.6, -124.0), yaw=6, pitch=2.0, f=1100)


def cam_d():
    return S.Cam(CAM_D["pos"], yaw=CAM_D["yaw"], pitch=CAM_D["pitch"], f=CAM_D["f"])


def dress_built(pl, cam, SK, isl, people=True):
    """the village he built: timber-and-stone cottages with warm windows, gardens and fences, the palace on the hill, palms,
    chimney smoke, the jetty and the people waving on it and along the beach"""
    houses = [(-14, -70, 0), (-4, -66, 15), (8, -71, -10), (18, -67, 8), (30, -72, -18), (40, -66, 12), (-24, -66, 20), (24, -60, 0),
              (-10, -58, -8), (4, -56, 10), (-32, -60, 6), (34, -58, -6)]
    items = []
    for (x, z, yw) in houses:
        items.append((cam.dist((x, 0, z)), "house", x, z, yw))
    for (x, z) in ((-14, -79), (46, -76), (34, -78), (52, -70), (-30, -77), (-40, -72), (28, -80), (-6, -80)):
        items.append((cam.dist((x, 0, z)), "palm", x, z, 0))
    items.sort(key=lambda q: -q[0])
    smokes = []
    def village(c):
        hx, hz = -28.0, 34.0; hy = isl.hat(hx, hz)
        for tx in (-10, 10):
            ty_ = isl.hat(hx + tx, hz - 5) - 1.5
            p = cam.project((hx + tx, ty_, hz - 5)); tp = cam.project((hx + tx, ty_ + 17, hz - 5)); s_ = cam.scale_at((hx + tx, hy, hz), 1.0)
            tw = 2.2 * s_
            body = S.poly([(p[0] - tw, p[1]), (p[0] + tw, p[1]), (tp[0] + tw, tp[1]), (tp[0] - tw, tp[1])])
            S.cel_shape(c, body, "#f4ead8", "#c8a8b8", light=(.4, -.9), amt=tw * .5, ink=3)
            for wy in (.35, .65):
                q = cam.project((hx + tx, ty_ + 17 * wy, hz - 5))
                c.drawRect(skia.Rect.MakeXYWH(q[0] - tw * .25, q[1] - tw * .5, tw * .5, tw * .8), S.P_fill("#ffd27a"))
                c.drawRect(skia.Rect.MakeXYWH(q[0] - tw * .25, q[1] - tw * .5, tw * .5, tw * .8), S.P_ink(2))
            cone = S.poly([(tp[0] - tw * 1.3, tp[1]), (tp[0] + tw * 1.3, tp[1]), (tp[0], tp[1] - 3.2 * tw)])
            S.cel_shape(c, cone, "#4a6aa8", "#2a3e70", light=(.4, -.9), amt=tw * .5, ink=3)
            fl = S.poly([(tp[0], tp[1] - 3.2 * tw), (tp[0], tp[1] - 4.6 * tw), (tp[0] + 1.8 * tw, tp[1] - 4.2 * tw), (tp[0], tp[1] - 3.8 * tw)])
            c.drawPath(fl, S.P_fill("#f3c13c")); c.drawPath(fl, S.P_ink(2.5))
        S.house(c, cam, hx, min(isl.hat(hx - 7, hz - 5), isl.hat(hx + 7, hz - 5)) - .8, hz, w=14, d=10, hgt=9, yaw=-12, wall="#f6eedc",
                roof="#4a6aa8", chimney=False, sun=SK["sun"], detail=True, amb_k=.95)
        for d, kind, x, z, yw in items:
            y = isl.hat(x, z)
            if kind == "house":
                S.garden(c, cam, x, y - .2, z - 6.2, w=7.5, d=4.8, yaw=yw, seed=int(abs(x)))
                r = S.house(c, cam, x, y - .6, z, w=5, d=6, hgt=3.4, yaw=yw, roof=["#4a6aa8", "#5d7087", "#c8503a"][int(abs(x)) % 3],
                            wall=["#f6eedc", "#f2e2c4", "#efe6dc"][int(abs(z)) % 3], sun=SK["sun"], detail=True, amb_k=.95)
                if r and int(abs(x)) % 2 == 0:
                    smokes.append(r)
            else:
                S.tree(c, cam, x, y - .2, z, hgt=8, r=2.6, col="#5a9a4a", sh="#2f6a3a", kind="palm")
        for i, (sx, sy, ss_) in enumerate(smokes):
            S.smoke(c, sx, sy, ss_, seed=i)
    layer(pl, village, depth=60)
    def jetty(c):
        for z in np.arange(-100, -78, .9):
            a = cam.project((10.0, .9, z)); b = cam.project((13.0, .9, z)); a2 = cam.project((10.0, .9, z + .8)); b2 = cam.project((13.0, .9, z + .8))
            p = S.poly([a[:2], b[:2], b2[:2], a2[:2]])
            c.drawPath(p, S.P_fill("#c89a62")); c.drawPath(p, S.P_ink(2))
        for z in (-100, -94, -88, -82):
            for x in (10.0, 13.0):
                a = cam.project((x, 1.0, z)); b = cam.project((x, -1.5, z)); w = cam.scale_at((x, 0, z), .3)
                p = S.poly([(a[0] - w, a[1]), (a[0] + w, a[1]), (b[0] + w, b[1]), (b[0] - w, b[1])])
                c.drawPath(p, S.P_fill("#7a5440")); c.drawPath(p, S.P_ink(2))
    layer(pl, jetty, depth=cam.dist((11, 0, -100)) - 1)
    if not people:
        return
    crowd = [("crowd_a", 3.0, -81, "wave", "cheer", -30), ("worker", 5.4, -80.2, "cheer", "cheer", -20), ("farmer", 7.6, -81.5, "wave", "smile", -25),
             ("crowd_d", 11.0, -98.5, "cheer", "cheer", -15), ("crowd_e", 12.2, -95.0, "wave", "cheer", -25), ("builder", 11.4, -91.0, "wave", "cheer", -35),
             ("crowd_b", 17.6, -81.2, "wave", "smile", -30), ("mason", 22.0, -79.6, "cheer", "cheer", -30), ("crowd_c", 24.0, -80.8, "wave", "smile", -20),
             ("servant", 1.0, -80.0, "wave", "cheer", -10)]
    crowd.sort(key=lambda q: -cam.dist((q[1], 0, q[2])))
    for nm, x, z, pose, ex, yw in crowd:
        gy = .9 if (10 <= x <= 13 and z < -79) else max(isl.hat(x, z), .2)
        cheat = 1.6
        P = (x, gy + 5.9 * HEAD_M * cheat, z)
        fx, fy, s = fig_at(cam, P, cheat)
        layer(pl, lambda c, fx=fx, fy=fy, s=s, nm=nm, pose=pose, ex=ex, yw=yw: K.draw(c, nm, fx, fy, s, pose=pose, expression=ex, yaw=yw, full=True),
              depth=cam.dist((x, gy, z)) - .5)


def boat_scene(pl, cam, bpos, byaw=78, king_pose="wave", king_ex="warm", cheat=1.3):
    layer(pl, lambda c: S.boat(c, cam, bpos, yaw=byaw, L=4.8, B=1.7, layer="back"))
    def Wb(u, v, h):
        ca, sa = math.cos(math.radians(byaw)), math.sin(math.radians(byaw))
        return (bpos[0] + v * ca + u * sa, bpos[1] + h, bpos[2] - v * sa + u * ca)
    st = Wb(-1.45, 0, .4)
    bx, by, bs = fig_at(cam, (st[0], st[1] + 5.9 * HEAD_M * cheat, st[2]), cheat)
    layer(pl, lambda c: K.draw(c, "boatman", bx, by, bs, pose="oar", expression="kind", yaw=30, full=True))
    kp = Wb(1.15, 0, .45)
    kx, ky, ks = fig_at(cam, (kp[0], kp[1] + 5.9 * HEAD_M * cheat, kp[2]), cheat)
    layer(pl, lambda c: K.draw(c, "young_king", kx, ky, ks, pose=king_pose, expression=king_ex, yaw=34, full=True))
    layer(pl, lambda c: S.boat(c, cam, bpos, yaw=byaw, L=4.8, B=1.7, layer="front"))
    return ks


def frame_d2():
    cam = cam_d()
    pl, SK, isl = cached("island_built_v2", lambda: S.island_plate(cam, "built"))
    pl.cam = cam
    K.set_light(.25, -1.0, "#fff0c8")                  # the sun is behind the island: key from above, a warm rim
    dress_built(pl, cam, SK, isl)
    ks = boat_scene(pl, cam, (-.9, 0.0, -118.6))
    print("young king head r", round(100 * ks), flush=True)
    return pl


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "d":
    to_png(frame_d2(), os.path.join(LOOK, "frame_d2.png"))


# ============================================================================================ the jungle (wild island) at dusk
import jungle_king as JK


def jungle2():
    cm = JK.cam()
    pl = cached("jungle_dusk_v2", lambda: JK.jungle_plate(cm))
    pl.cam = cm
    JK.dress_jungle(pl)
    return pl


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "jungle":
    to_png(jungle2(), os.path.join(LOOK, "jungle_plate2.png"))


def sets_sheet_v2():
    files = [("frame_a.png", "a. party king feasting (approved r1)"), ("frame_b2.png", "b. LOCKED THRONE CAMERA: dawn, the Year Glass"),
             ("frame_c.png", "c. the harbour at dawn (approved r1)"), ("frame_d2.png", "d. the built island at sunrise"),
             ("jungle_plate2.png", "e. the wild island at dusk, from the boat")]
    n = len(files)
    W_, H_ = 1080 * n + 40 * (n + 1), 1920 + 200
    surf = skia.Surface(W_, H_); c = surf.getCanvas(); c.clear(K.C("#d9c6b0"))
    label(c, "ONE YEAR KING - SETS LOOK GATE v2 (frames at 1080x1920)", W_ / 2, 78, 58, align="c")
    for i, (f, t) in enumerate(files):
        img = cv2.imread(os.path.join(LOOK, f))[..., ::-1]
        rgba = np.concatenate([img, np.full(img.shape[:2] + (1,), 255, np.uint8)], 2)
        x = 40 + i * (1080 + 40)
        c.drawImage(skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType), x, 140)
        c.drawRect(skia.Rect.MakeXYWH(x, 140, 1080, 1920), S.P_ink(6))
        label(c, t, x + 10, 140 + 1920 + 46, 34)
    surf.makeImageSnapshot().save(os.path.join(LOOK, "sets_sheet_v2.png"), skia.kPNG)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sheet":
    sets_sheet_v2()
