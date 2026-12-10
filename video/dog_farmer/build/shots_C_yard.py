"""shots_C_yard.py - Artist C: the farmyard shots 24-27 (the one bone, the bite), 35 (the bowl: the outgoing half of the match cut) and
49-51 (the moral's return to the yard), drawn with C's STAND-INS (cast_C_yard.py) because A's Farmyard / farmer / dog had not landed
(dog_cast.CAST_READY False). Same method as shots_C: every drawing a finished picture with ONE grade per shot measured on the reference
drawing, the dog's / scarf's painted colours mixed back in (keep-mix), the per-channel black level; kept in build/cache_C/."""
import sys, os, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cast_C_yard as Y
import cutil_C as U
import dog_cast as DC
from cast_C import D, Plane, form, ellipse, spline, poly, rast, mix, Mask, K

W, H = 1080, 1920
LF = (-.25, -.35, .9)           # the soft cool front fill on figures at night (camera side)
RL, RM = Y.RIM_LAMP, Y.RIM_MOON

def HS(**kw):
    d = dict(eyes="open", lid=.12, brows="calm", mouth="flat", look=(0, 0)); d.update(kw); return d

NG = (.03, 1.0)          # the fixed night grade (the median fit turned the night boards maroon: black .17, gamma .7)

def ystates(name, build, grid, ref, median=30.0, keep=.6, fixed=None, v=1):
    return U.step_states(name, build, grid, deps=(build,), v=v, median=median, ref=ref, keep=keep, deep=True, fixed=fixed, extra=Y.FILE_HASH)

def occl(*planes):
    a = np.zeros((H, W), np.float32)
    for p in planes: a = np.maximum(a, p.a)
    return np.clip(cv2.GaussianBlur(a, (0, 0), 6), 0, 1)

def Lnight(lamp, moon=None, k=1.0, dark=False, extra=()):
    """the night light: the house lamp a small warm point behind (glow + core), the moon's cool wash from above, blue haze low"""
    g = [(lamp[0], lamp[1], 520, (1, .7, .35), .55 * k, 1.2), (lamp[0], lamp[1], 160, (1, .82, .5), .6 * k, 1.6)]
    if moon: g.append((moon[0], moon[1], 700, (.55, .65, 1.0), .35 * k, 1.1))
    return dict(sun=lamp, glow=g + list(extra), core=[(lamp[0], lamp[1], 40, (1, .95, .8), .8)], haze=[(900, 1500, "#3a4a7a", .12 * k)],
                bloom=(.78, .3, (1, .8, .55)), vig=.3 if dark else .22, vig_col=(.02, .03, .08), sat=1.0, warm=.06, cap=.97)

def Ldusk(lamp, k=1.0, extra=()):
    g = [(lamp[0], lamp[1], 620, (1, .68, .36), .55 * k, 1.15), (lamp[0], lamp[1], 180, (1, .85, .55), .55 * k, 1.6)]
    return dict(sun=lamp, glow=g + list(extra), core=[(lamp[0], lamp[1], 46, (1, .95, .8), .7)], haze=[(700, 1400, "#8a7aa8", .14 * k)],
                bloom=(.78, .32, (1, .8, .6)), vig=.22, vig_col=(.05, .04, .1), sat=1.0, warm=.06, cap=.975)

def tag(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag": U.source_tag(c, st, f, ov["id"])

def on(st, aid, names, frame, f): return U.swapped(st, aid, names, frame, f)


# ================================================================================ 24: the one bone (EVENING_LOCK, night_moon)
def yard_lock_bg(tod="night_moon"):
    """the locked evening set seen at eye level: sky with the moon over the run's roof, the house wall at the left with its lamp
    (behind the dog), the run's mesh at the right behind the farmer, the yard boards from y 900 down; straw near the kennel"""
    p = Plane(); Lb = (-.4, -.5, .75)
    Y.sky(p, (-40, -40, 1120, 760), tod, moon=(880, 190, 44) if tod == "night_moon" else None, seed=24)
    Y.far_trees(p, 700, "#121a32" if tod == "night_moon" else "#3a3460", seed=24, h=150)
    lamp = (190, 470)
    Y.house_wall(p, (-40, 330, 470, 930), seed=24, dark=.5, door=(250, 520, 430, 930))
    Y.kennel(p, (560, 470, 900, 900), Lb, (-.6, -.5, 0), rimc=RM, seed=24)
    pm = rast(poly([(470, 360), (1120, 360), (1120, 930), (470, 930)])).full() * (1 - rast(poly([(560, 470), (900, 470), (900, 900), (560, 900)])).full())
    Y.mesh(p, (470, 360, 1120, 930), 46, w=3, alpha=.7, clip=pm)
    for x in (470, 1000): Y.post(p, x, 340, 940, 26, Lb, (-.6, -.5, 0), rimc=RM)
    p.stroke([(470, 360), (1120, 360)], 14, 14, "#4a3e34", taper=(0, 0))
    Y.lamp(p, lamp[0], lamp[1], 44, Lb)
    bm = Y.boards(p, [(-40, 920), (1120, 920), (1120, 1980), (-40, 1980)], (540, 500), 12, seed=241, dark=.55)
    Y.straw(p, (520, 900, 1100, 1000), 90, seed=24, clip=bm, dark=.2)
    p.multiply(poly([(-40, 1180), (1120, 1180), (1120, 1980), (-40, 1980)]), (.35, .38, .55), alpha=.55, blur=60)     # the band: cool boards in shadow
    return p, lamp

def s24_build(pose="covered"):
    bg, lamp = yard_lock_bg()
    dp = Plane(); fp = Plane(); pr = Plane(); hp = Plane()
    # the dog, sitting mid-ground left, looking at the basin
    dx, dy, dr = 235, 690, 135
    rdd = C.rim_dir(dx, dy, lamp)
    Y.dog_body(dp, dx, dy, dr, 25, LF, rdd, rimc=RL, pose="sit_legs", low=1225)
    flat = pose == "inspect"
    Y.dog_head(dp, dx, dy, dr, 28, 14, LF, rdd, rimc=RL, eyes="hard" if flat else "open", ears="flat" if flat else "normal", look=(.6, .5))
    D.silhouette_rim(dp, (-.6, -.8), RL, width=10, k=.8)
    # the bowl with the bone, on the cloth, between them
    bx, by, bw = 485, 1110, 330
    Y.cloth(pr, bx, by + 40, 420, LF, C.rim_dir(bx, by, lamp), rimc=RL, folded=True)
    Y.chipped_bowl(pr, bx, by, bw, LF, C.rim_dir(bx, by, lamp), rimc=RL, content="bone")
    # the farmer kneeling front right
    hx, hy, r = 815, 590, 162
    rd = C.rim_dir(hx, hy, (900, 180))
    smile = pose != "covered"
    fo = Y.farmer(fp, hx, hy, r, -30, 6, HS(eyes="open", mouth="smile" if smile else "flat", look=(-.6, .5), brows="raised", mouth_w=1.0),
                  LF, rd, rimc=RM, kneel=4.25)
    D.silhouette_rim(fp, (.3, -1), RM, width=12, k=.7)
    if pose == "covered":
        Y.basin(hp, bx, by + 30, 340, LF, C.rim_dir(bx, by, lamp), rimc=RL, up=True)
        Y.farm_arm(hp, fo["sh_l"], (bx + 120, by - 50), LF, rd, r, rimc=RM, bend=.15)
        Y.farm_arm(hp, fo["sh_r"], (bx + 190, by + 10), LF, rd, r, rimc=RM, bend=.35)
    else:
        cx, cy = 760, 960
        Y.basin(hp, cx, cy + 40, 300, LF, rd, rimc=RM, up=True)
        Y.farm_arm(hp, fo["sh_l"], (cx - 150, cy + 10), LF, rd, r, rimc=RM, bend=.25)
        Y.farm_arm(hp, fo["sh_r"], (cx + 150, cy + 10), LF, rd, r, rimc=RM, bend=-.3)
    fg = Plane()            # soft straw and the near boards' litter in the foreground, under the band
    Y.straw(fg, (-80, 1560, 1160, 1960), 70, seed=240, s=2.6, dark=.45, alpha=.9)
    form(fg, ellipse(930, 1800, 190, 70), "#6a6e78", light=LF, shade="#20222a", core=.2, spec=(.4, 8), ink=8, R=40)     # the water dish
    fg.flat(ellipse(930, 1790, 160, 48), "#20283a")
    layers = [(bg, dict(blur=1.8)), (dp, dict(blur=.6)), (pr, {}), (fp, {}), (hp, {}), (fg, dict(blur=7))]
    L = Lnight(lamp, moon=(880, 190), k=.9)
    return layers, L, occl(dp, fp, hp), np.maximum(dp.a, np.maximum(fp.a, hp.a))

def _s24(): return ystates("y24", s24_build, {"covered": dict(), "lift": dict(pose="lift"), "inspect": dict(pose="inspect")}, "lift", fixed=NG)

def shot24(c, f, st):
    S = _s24()
    k = "covered"
    if on(st, "farmer", ("plain_lift",), 2490, f): k = "lift"
    if on(st, "dog", ("inspector",), 2530, f): k = "inspect"
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S[k])
    tag(c, st, f)


# ================================================================================ 25: the bone held out, over the dog's head (OTS_DOG_GATE)
def s25_build(pose="base"):
    p = Plane(); Lb = (-.3, -.5, .8)
    lamp = (770, 300)
    Y.sky(p, (-40, -40, 1120, 520), "night_moon", moon=(200, 150, 36), seed=25)
    Y.house_wall(p, (-40, 200, 1120, 900), seed=25, dark=.55, door=(860, 330, 1080, 900))
    Y.lamp(p, lamp[0], lamp[1], 40, Lb)
    bm = Y.boards(p, [(-40, 880), (1120, 880), (1120, 1980), (-40, 1980)], (540, 400), 12, seed=251, dark=.6)
    for x in (360, 1010): Y.post(p, x, 300, 1100, 34, Lb, (.4, -.6, 0), rimc=RL)       # the open gate's posts
    gm = rast(poly([(380, 330), (560, 360), (560, 1080), (380, 1090)])).full()
    Y.mesh(p, (380, 330, 560, 1090), 36, w=3, alpha=.8, clip=gm)                        # the gate swung open at the left
    Y.straw(p, (-40, 1000, 1120, 1300), 120, seed=25, clip=bm, dark=.35)
    fp = Plane(); hp = Plane(); dp = Plane()
    hx, hy, r = 700, 560, 160
    rd = C.rim_dir(hx, hy, lamp)
    hard = pose == "flat"
    fo = Y.farmer(fp, hx, hy, r, -24, 8, HS(eyes="open", mouth="smile", brows="raised", look=(-.7, .6), mouth_w=1.0), LF, rd, rimc=RL, kneel=4.1)
    D.silhouette_rim(fp, (.2, -1), RL, width=14, k=.8)
    bx, by = 520, 820
    Y.bone(hp, bx - 30, by + 10, 230, -20, LF, C.rim_dir(bx, by, lamp), rimc=RL)
    Y.farm_arm(hp, fo["sh_l"], (bx, by), LF, rd, r, rimc=RL, bend=.2)
    # the dog's head big in the lower-left foreground, three-quarter rear, looking at the bone
    dx, dy, dr = 230, 1080, 230
    rdd = C.rim_dir(dx, dy, lamp)
    Y.dog_body(dp, dx, dy, dr, -60, LF, rdd, rimc=RL, pose="chest", gloss=.8, front=False)
    Y.dog_head(dp, dx, dy, dr, 112, -6, LF, rdd, rimc=RL, eyes="hard" if hard else "open", ears="flat" if hard else "normal", look=(1, -.3))
    D.silhouette_rim(dp, (.6, -.8), RL, width=14, k=.9)
    layers = [(p, dict(blur=2.4)), (fp, dict(blur=.8)), (hp, dict(blur=.5)), (dp, {})]
    L = Lnight(lamp, moon=(200, 150), k=.9)
    return layers, L, occl(fp, dp, hp), np.maximum(dp.a, fp.a)

def _s25(): return ystates("y25", s25_build, {"base": dict(), "flat": dict(pose="flat")}, "base", fixed=NG)

def shot25(c, f, st):
    S = _s25()
    with U.cam(c, st, drift=(-8, 0)):
        C.put(c, S["flat" if on(st, "dog", ("ears_flat",), 2625, f) else "base"])
    tag(c, st, f)


# ================================================================================ 26: the lip lifts (LIP_ECU)
def s26_build(lip=.25):
    p = Plane(); lamp = (860, 300)
    sh = poly([(-40, -40), (1120, -40), (1120, 1980), (-40, 1980)])
    p.grad(sh, [(0, "#16203c"), (.45, "#2a3456"), (1, "#141828")], (0, 0), (0, 1920))
    p.add(ellipse(860, 300, 260, 200), "#ffb060", alpha=.35, blur=80)          # the lamp's blur far behind
    p.add(ellipse(300, 260, 300, 120), "#4a5a8a", alpha=.4, blur=90)
    hp = Plane(); dp = Plane()
    Y.bone(hp, 1010, 760, 260, 70, LF, (-.5, -.5, 0), rimc=RL)
    form(hp, ellipse(1050, 640, 110, 106), K.SKIN, light=LF, shade=K.SKIN_SH, core=.2, rim=RL, rim_dir=(0, -1, 0), rim_px=5, ink=10, R=100)
    hx, hy, r = 110, 660, 280
    rd = C.rim_dir(hx, hy, lamp)
    Y.dog_body(dp, hx - 60, hy + 40, r, 80, LF, rd, rimc=RL, pose="chest", collar=True, gloss=.8, front=False)
    Y.dog_head(dp, hx, hy, r, 84, 0, LF, rd, rimc=RL, eyes="open", ears="pinned" if lip > .5 else "flat", lip=lip, whale=.9 if lip > .5 else .3,
               look=(.6, 0), ink=13)
    D.silhouette_rim(dp, (.6, -.8), RL, width=16, k=.9)
    layers = [(p, {}), (hp, dict(blur=7)), (dp, {})]
    L = Lnight(lamp, k=.8, dark=True)
    return layers, L, occl(dp), dp.a

def _s26(): return ystates("y26", s26_build, {"a": dict(lip=.25), "b": dict(lip=1.0)}, "b", fixed=NG)

def shot26(c, f, st):
    S = _s26()
    with U.cam(c, st, drift=(10, 0)):
        C.put(c, S["b" if f >= 2712 else "a"])
    tag(c, st, f)


# ================================================================================ 27: the bite (OTS_FARMER_HIGH, darkest)
def s27_build(pose="snap"):
    p = Plane(); Lb = (-.2, -.6, .7)
    lamp = (1000, 40)
    # the run's straw floor seen from high; the kennel's dark mouth at the left; the open gate's mesh at the right
    sh = poly([(-40, -40), (1120, -40), (1120, 1980), (-40, 1980)])
    p.grad(sh, [(0, "#3a3426"), (1, "#16161e")], (0, 300), (0, 1920))
    sm = rast(sh).full()
    C.mottle(p, sm, (-40, -40, 1120, 1980), "#5a4a30", n=26, r=(80, 220), a=.3, seed=27)
    Y.straw(p, (-40, -40, 1120, 1980), 500, seed=27, clip=sm, dark=.4, s=1.3)
    p.multiply(poly([(-40, 1180), (1120, 1180), (1120, 1980), (-40, 1980)]), (.28, .3, .42), alpha=.65, blur=80)
    C.mottle(p, sm, (-40, -40, 1120, 1980), "#7a6a50", n=40, r=(60, 160), a=.35, seed=272)
    Y.straw(p, (-40, -40, 1120, 1200), 500, seed=273, clip=sm, dark=.45, s=1.3, alpha=.7)
    Y.straw(p, (-40, 1150, 1120, 1980), 1400, seed=271, clip=sm, dark=.5, s=1.5, alpha=.75)
    Y.kennel(p, (-260, 560, 330, 1260), Lb, (.5, -.6, 0), rimc=RM, seed=27)
    gm = rast(poly([(700, 700), (1120, 640), (1120, 1980), (760, 1980)])).full()
    Y.mesh(p, (700, 640, 1120, 1980), 52, w=4, alpha=.5, clip=gm)
    fp = Plane(); hp = Plane(); dp = Plane()
    hx, hy, r = 830, 200, 200
    rd = C.rim_dir(hx, hy, lamp)
    # his back and right shoulder from above: the knitted vest's back, the torn scarf strip over the shoulder, off the top-right
    bk = spline([(560, -60), (600, 330), (760, 470), (1000, 520), (1160, 520), (1160, -60)], t=.5)
    bm = form(fp, bk, Y.VEST, light=LF, shade="#24160e", core=.1, grad=.8, rim=RL, rim_dir=rd, rim_px=10, ink=12, R=200).full()
    K.knit(fp, bm, (540, -60, 1160, 560), "#2a1a10", step=22, a=.22)
    sc = spline([(640, 300), (720, 260), (800, 420), (760, 480), (690, 430)], t=.5)
    scm = form(fp, sc, Y.WHITE, light=LF, shade="#a89aa0", core=.1, ink=0, R=30).full()
    Y.check(fp, scm, (600, 220, 840, 520), 40, 20); fp.ink(sc, 9)
    snap = pose == "snap"
    sp = HS(eyes="wide" if snap else "open", lid=0 if snap else .3, brows="raised" if snap else "sad", mouth="o" if snap else "flat")
    Y.farmer_head(fp, hx, hy, r, -62, 34, sp, LF, rd, rimc=RL)
    if snap:
        dx, dy, dr = 430, 1030, 150
        rdd = C.rim_dir(dx, dy, lamp)
        nx, ny, _ = Y._bp(dx, dy, dr, 0, -20, 1.15, 30, -32)
        hand = (nx + 48, ny - 8)          # the ball hand inside the closed jaws: the muzzle is drawn over its lower half
        Y.dog_body(dp, dx, dy, dr, 20, LF, rdd, rimc=RL, pose="sit_legs", gloss=.7, low=1560)
        Y.farm_arm(hp, (700, 420), hand, LF, rd, r * .8, rimc=RL, bend=-.12, hr=60)
        Y.bone(hp, 700, 1020, 230, 62, LF, (.5, -.6, 0), rimc=RL)               # the bone tumbling out of the hand
        jp = Plane()
        Y.dog_head(jp, dx, dy, dr, 30, -32, LF, rdd, rimc=RL, eyes="hard", ears="pinned", look=(.3, -.7))
        for k in range(3):          # the teeth closing over the edge of the ball hand
            tx, ty = hand[0] - 34 + k * 4, hand[1] - 40 + k * 30
            form(jp, poly([(tx - 9, ty - 8), (tx + 14, ty), (tx - 9, ty + 9)]), "#fbf6ec", light=LF, shade="#c8bca8", core=.3, ink=3, R=4)
        layers = [(p, dict(blur=1.2)), (dp, {}), (hp, {}), (jp, {}), (fp, {})]
        dpa = np.maximum(dp.a, jp.a)
    else:
        Y.farm_arm(hp, (700, 420), (690, 640), LF, rd, r * .8, rimc=RL, bend=.5, hr=60)       # the hand pulled back to his chest
        dx, dy, dr = 150, 980, 110
        rdd = C.rim_dir(dx, dy, lamp)
        Y.dog_body(dp, dx, dy, dr, 30, LF, rdd, rimc=RM, pose="chest", gloss=.5, low=1200)
        Y.dog_head(dp, dx, dy, dr, 30, -10, LF, rdd, rimc=RM, eyes="hard", ears="pinned", look=(.6, -.4))
        dp.multiply(ellipse(dx, dy + 120, 260, 220), (.35, .35, .5), alpha=.4, blur=60)
        Y.bone(hp, 560, 1160, 230, 12, LF, (.5, -.6, 0), rimc=RL)
        layers = [(p, dict(blur=1.2)), (dp, {}), (hp, {}), (fp, {})]
        dpa = dp.a
    L = Lnight(lamp, k=.7, dark=True)
    return layers, L, occl(fp, dp, hp), np.maximum(dpa, fp.a)

def _s27(): return ystates("y27", s27_build, {"snap": dict(), "back": dict(pose="back")}, "snap", median=26, fixed=NG)

def shot27(c, f, st):
    S = _s27()
    k = "back" if on(st, "farmer", ("hand_back",), 2802, f) else "snap"
    with U.cam(c, st, drift=(0, 8)):
        sh = 0.0
        if k == "snap" and f < 2760: sh = 6 * math.sin(f * 2.1) * (2760 - f) / 12          # the snap's jolt
        C.put(c, S[k], dx=sh, dy=-sh * .5)
    tag(c, st, f)


# ================================================================================ 35: the bandaged hand sets the bowl down (CRATE_SIDE)
def s35_build(pose="up"):
    p = Plane(); Lb = (-.6, -.4, .7)
    lamp = (120, 400)
    sh = poly([(-40, -40), (1120, -40), (1120, 1000), (-40, 1000)])
    p.grad(sh, [(0, "#141a30"), (.6, "#1e2848"), (1, "#2a2a3a")], (0, 0), (0, 1000))
    Y.house_wall(p, (-40, 100, 300, 1000), seed=35, dark=.55)
    Y.lamp(p, lamp[0], lamp[1], 44, Lb)
    mm = rast(poly([(300, 100), (1120, 100), (1120, 1000), (300, 1000)])).full()
    dp = Plane()        # the dog soft behind the mesh
    rdd = C.rim_dir(700, 640, lamp)
    Y.dog_body(dp, 700, 640, 190, -20, LF, rdd, rimc=RL, pose="chest", gloss=.6)
    Y.dog_head(dp, 700, 640, 190, -24, 6, LF, rdd, rimc=RL, eyes="soft", look=(-.6, .5))
    mp = Plane()
    Y.mesh(mp, (300, 100, 1120, 1000), 60, w=4, alpha=.75, clip=mm)
    Y.post(mp, 300, 80, 1010, 30, Lb, (-1, 0, 0), rimc=RL)
    cp = Plane()
    Y.crate(cp, 470, 940, 800, 760, Lb, (-1, -.2, 0), rimc=RL, seed=35, top_d=40)
    Y.cloth(cp, 440, 930, 520, Lb, (-1, -.2, 0), rimc=RL)
    cp.multiply(poly([(-40, 1250), (1120, 1250), (1120, 1980), (-40, 1980)]), (.3, .3, .45), alpha=.55, blur=60)
    fg = Plane()
    floor = poly([(-40, 1700), (1120, 1700), (1120, 1980), (-40, 1980)])
    fg.grad(floor, [(0, "#2a2630"), (1, "#16141c")], (0, 1700), (0, 1980))
    hp = Plane()
    by = 840 if pose == "up" else 900
    rd = C.rim_dir(420, by, lamp)
    Y.chipped_bowl(hp, 420, by, 320, Lb, rd, rimc=RL, content="bone")
    Y.sleeve_in(hp, 1120, by - 260, 640, by - 20, 70, LF, rd, rimc=RL)
    Y.bandage(hp, 610, by - 10, 70, LF, rd, rimc=RL)
    if pose == "down":
        cp.multiply(ellipse(420, by + 130, 200, 30), (.4, .35, .4), alpha=.6, blur=10)
    layers = [(p, dict(blur=3)), (dp, dict(blur=7)), (mp, dict(blur=2.5)), (fg, {}), (cp, {}), (hp, {})]
    L = Lnight(lamp, k=1.0)
    return layers, L, occl(hp, cp), np.maximum(hp.a, dp.a)

def _s35(): return ystates("y35", s35_build, {"up": dict(), "down": dict(pose="down")}, "down", median=32, fixed=NG)

def shot35(c, f, st):
    S = _s35()
    with U.cam(c, st, drift=(0, 0)):
        C.put(c, S["down" if on(st, "bowl", ("down",), 3682, f) else "up"])
    tag(c, st, f)


# ================================================================================ 49: the stack by the kennel (YARD_HIGH side, dusk_cool)
def s49_build(pose="in"):
    p = Plane(); Lb = (-.3, -.6, .7)
    lamp = (1000, 120)
    bm = Y.boards(p, [(-40, -40), (1120, -40), (1120, 1980), (-40, 1980)], (540, -1400), 12, seed=49, dark=.3)
    Y.straw(p, (560, 200, 1120, 1500), 160, seed=49, clip=bm, dark=.15)
    dp = Plane()
    rdd = C.rim_dir(790, 760, lamp)
    Y.dog_body(dp, 790, 760, 165, -25, LF, rdd, rimc=RL, pose="chest", gloss=.8, low=1400)
    Y.dog_head(dp, 790, 760, 165, -28, 18, LF, rdd, rimc=RL, eyes="soft", look=(-.7, .4))
    mm = rast(poly([(610, -40), (1120, -40), (1120, 1500), (610, 1500)])).full()
    mp = Plane()
    Y.mesh(mp, (610, -40, 1120, 1500), 56, w=4, alpha=.75, clip=mm)
    Y.post(mp, 610, -40, 1500, 30, Lb, (.5, -.8, 0), rimc=RL)
    sp = Plane()
    Y.crate(sp, 440, 820, 420, 300, Lb, (.5, -.8, 0), rimc=RL, seed=49, top_d=120)
    Y.cloth(sp, 430, 860, 330, Lb, (.5, -.8, 0), rimc=RL)
    hp = Plane()
    if pose == "in":
        Y.basin(hp, 520, 560, 300, Lb, (.5, -.8, 0), rimc=RL, up=True)
        Y.sleeve_in(hp, 1120, 160, 720, 430, 66, LF, (.5, -.8, 0), rimc=RL)
        Y.bandage(hp, 700, 450, 66, LF, (.5, -.8, 0), rimc=RL)
    else:
        Y.basin(sp, 440, 800, 300, Lb, (.5, -.8, 0), rimc=RL, up=True)
        Y.sleeve_in(hp, 1120, 120, 860, 300, 66, LF, (.5, -.8, 0), rimc=RL)
        Y.bandage(hp, 845, 315, 66, LF, (.5, -.8, 0), rimc=RL)
    sp.multiply(ellipse(470, 1150, 280, 60), (.4, .35, .45), alpha=.6, blur=20)
    p.multiply(poly([(-40, 1200), (1120, 1200), (1120, 1980), (-40, 1980)]), (.4, .38, .55), alpha=.5, blur=60)
    layers = [(p, dict(blur=1.0)), (dp, {}), (mp, dict(blur=.8)), (sp, {}), (hp, {})]
    L = Ldusk(lamp, k=.9)
    return layers, L, occl(dp, sp, hp), np.maximum(dp.a, hp.a)

def _s49(): return ystates("y49", s49_build, {"in": dict(), "on": dict(pose="on")}, "on", median=40, fixed=NG)

def shot49(c, f, st):
    S = _s49()
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S["on" if on(st, "stack", ("basin_on_top",), 5152, f) else "in"])
    tag(c, st, f)


# ================================================================================ 50: the farmer on the step (STEP_LOW, dusk_cool)
def s50_build(pose="look"):
    p = Plane(); Lb = (-.3, -.5, .8)
    lamp = (640, 250)
    Y.sky(p, (-40, -40, 1120, 500), "dusk_cool", seed=50, stars=12)
    Y.house_wall(p, (-40, 120, 1120, 1300), seed=50, dark=.45, door=(380, 330, 900, 1300))
    Y.lamp(p, lamp[0], lamp[1], 46, Lb)
    step = poly([(-40, 1180), (1120, 1180), (1120, 1980), (-40, 1980)])
    form(p, step, "#7a6a5a", light=Lb, shade="#2a2026", core=None, grad=.6, ink=8, R=30)
    stm = rast(step).full()
    C.mottle(p, stm, (-40, 1180, 1120, 1980), "#3a2a20", n=30, r=(40, 140), a=.35, seed=50)
    r_ = np.random.default_rng(50)
    for k in range(9):          # the step's planks: seams and grain
        y = 1180 + k * 90
        p.stroke([(-40, y), (1120, y)], 5, 5, "#2a1a14", alpha=.8, clip=stm, taper=(0, 0))
        for _ in range(30):
            gx = r_.uniform(-40, 1120); gy = y + r_.uniform(10, 80); ln = r_.uniform(60, 220)
            p.stroke([(gx, gy), (gx + ln, gy + r_.uniform(-4, 4))], r_.uniform(1.5, 3.5), 1, "#3a2a1c", alpha=r_.uniform(.3, .6), clip=stm, taper=(.3, .3))
    Y.straw(p, (-40, 1500, 1120, 1980), 120, seed=501, clip=stm, dark=.3, s=1.6)
    p.multiply(poly([(-40, 1260), (1120, 1260), (1120, 1980), (-40, 1980)]), (.45, .42, .6), alpha=.5, blur=40)
    fp = Plane(); hp = Plane()
    hx, hy, r = 600, 620, 175
    rd = C.rim_dir(hx, hy, lamp)
    down = pose == "down"
    sp = HS(eyes="open", lid=.5 if not down else .6, brows="sad", mouth="flat", look=(-.8, .1) if not down else (.1, 1))
    fo = Y.farmer(fp, hx, hy, r, -24 if not down else -14, 4 if not down else 22, sp, LF, rd, rimc=RL, kneel=3.7, scarf="bandage", hunch=.3)
    D.silhouette_rim(fp, (0, -1), RL, width=16, k=.9)
    Y.farm_arm(hp, fo["sh_l"], (560, 1060), LF, rd, r, rimc=RL, bend=.3, hr=56)
    Y.farm_arm(hp, fo["sh_r"], (720, 1090), LF, rd, r, rimc=RL, bend=-.3, hr=56)
    Y.bandage(hp, 560, 1060, 58, LF, rd, rimc=RL)
    layers = [(p, dict(blur=2.0)), (fp, {}), (hp, {})]
    L = Ldusk(lamp, k=1.0)
    return layers, L, occl(fp, hp), np.maximum(fp.a, hp.a)

def _s50(): return ystates("y50", s50_build, {"look": dict(), "down": dict(pose="down")}, "look", median=36, fixed=NG)

def shot50(c, f, st):
    S = _s50()
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["down" if on(st, "farmer", ("look_bandage",), 5241, f) else "look"])
    tag(c, st, f)


# ================================================================================ 51: the dog by the untouched bone (BOWL_CLOSE, dusk_cool)
def s51_build(look="bone"):
    p = Plane(); Lb = (-.3, -.5, .8)
    lamp = (860, 260)
    sh = poly([(-40, -40), (1120, -40), (1120, 1980), (-40, 1980)])
    p.grad(sh, [(0, "#2a2848"), (.4, "#3a3456"), (1, "#14141e")], (0, 0), (0, 1920))
    Y.kennel(p, (-200, 60, 760, 700), Lb, (.6, -.6, 0), rimc=RL, seed=51, mouth=False)
    fl = poly([(-40, 880), (1120, 880), (1120, 1980), (-40, 1980)])
    p.grad(fl, [(0, "#4a4038"), (1, "#16161e")], (0, 880), (0, 1980))
    fm = rast(fl).full()
    Y.straw(p, (-40, 880, 1120, 1600), 260, seed=51, clip=fm, dark=.35, s=1.2)
    p.multiply(poly([(-40, 1250), (1120, 1250), (1120, 1980), (-40, 1980)]), (.3, .3, .45), alpha=.6, blur=60)
    C.mottle(p, fm, (-40, 880, 1120, 1980), "#6a5a48", n=30, r=(60, 160), a=.35, seed=512)
    Y.straw(p, (-40, 1150, 1120, 1980), 1100, seed=511, clip=fm, dark=.5, s=1.5, alpha=.75)
    dp = Plane(); pr = Plane()
    hx, hy, r = 440, 760, 280
    rd = C.rim_dir(hx, hy, lamp)
    Y.dog_body(dp, hx + 60, hy - 40, r * .8, -20, LF, rd, rimc=RL, pose="lie", gloss=.8, low=1200, front=False)
    Y.dog_head(dp, hx, hy, r, -26, 16, LF, rd, rimc=RL, eyes="soft", look=(.7, .7) if look == "bone" else (1, -.1))
    Y.paws(dp, [(hx - 330, 1010, hx - 200, 1110), (hx + 60, 1050, hx + 230, 1120)], r * .55, LF, rd, rimc=RL)     # the chin on the paws
    D.silhouette_rim(dp, (.6, -.8), RL, width=16, k=.9)
    Y.chipped_bowl(pr, 800, 1040, 380, LF, C.rim_dir(800, 1040, lamp), rimc=RL, content="bone")
    layers = [(p, dict(blur=2.0)), (dp, {}), (pr, {})]
    L = Ldusk(lamp, k=.9)
    return layers, L, occl(dp, pr), dp.a

def _s51(): return ystates("y51", s51_build, {"bone": dict(), "step": dict(look="step")}, "bone", median=34, fixed=NG)

def shot51(c, f, st):
    S = _s51()
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["step" if on(st, "dog", ("eyes_to_step",), 5364, f) else "bone"])
    tag(c, st, f)


SHOTS = {24: shot24, 25: shot25, 26: shot26, 27: shot27, 35: shot35, 49: shot49, 50: shot50, 51: shot51}
BUILDS = {24: (s24_build, ["covered", "lift", "inspect"]), 25: (s25_build, None), 26: (s26_build, None), 27: (s27_build, None),
          35: (s35_build, None), 49: (s49_build, None), 50: (s50_build, None), 51: (s51_build, None)}
