"""shots_C_yard.py - Artist C: the farmyard shots 24-27 (the one bone, the bite), 35 (the bowl: the outgoing half of the match cut) and
49-51 (the moral's return to the yard), drawn with A's SHARED CAST (dog_cast: Farmyard, farmer, dog, hand, bowl, basin, bone, crate,
cloth, stack; CAST v1.1, read-only). Same method as shots_C: every drawing a finished picture (the Farmyard plate + painted figures, the
light pass with the Farmyard's own lamp glow, ONE fixed grade per shot), the dog's / scarf's painted colours mixed back in (keep-mix),
the per-channel black level of the reference drawing; kept in build/cache_C/. The run's mesh (Farmyard.render()['run']) is laid back
over a dog standing inside the run."""
import sys, os, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cutil_C as U
import dog_cast as DC
from cast_C import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
LF = (-.35, -.45, .82)           # the figures' key: a soft front fill (the lamp / sky behind gives the rim), as A's shots
NG = (.02, 1.3)                  # the fixed night grade (the median fit turned the night boards maroon: black .17, gamma .7)
HS = DC.HSPEC
LAMP_K = .8                     # the door lamp ON (night_moon has it off by default; the brief wants a small warm point behind)

def ystates(name, build, grid, ref, keep=.7, fixed=NG, v=2):
    return U.step_states(name, build, grid, deps=(build,), v=v, ref=ref, keep=keep, deep=True, fixed=fixed)

_YR = {}
def yard(cam, tod, **kw):
    """the Farmyard render for a named camera + light state, once per process"""
    k = (cam, tod, tuple(sorted(kw.items())))
    if k not in _YR: _YR[k] = DC.Farmyard().render(DC.Farmyard.cam(cam), tod, **kw)
    return _YR[k]

def bg_of(r):
    return C.plane_of(np.clip(r["img"], 0, 1).astype(np.float32))

def run_of(r):
    """the run alone (mesh, posts, gate, kennel), premultiplied, to lay over a figure inside it"""
    p = Plane(); rgb, a = r["run"]; p.rgb[:] = rgb; p.a[:] = a; return p

def Lof(r, k=1.0, vig=.24, extra=(), dark=False):
    L = {kk: (list(v) if isinstance(v, (list, tuple)) else v) for kk, v in r["L"].items()}
    L["glow"] = [tuple(g[:4]) + (g[4] * k,) + tuple(g[5:]) for g in L.get("glow", [])] + list(extra)
    L.setdefault("sun", tuple(r["lamp_xy"]))
    L.update(vig=.3 if dark else vig, vig_col=(.02, .03, .08), sat=1.0, warm=.06, cap=.97, bloom=(.8, .3, (1, .8, .55)))
    return L

def occl(*planes):
    a = np.zeros((H, W), np.float32)
    for p in planes: a = np.maximum(a, p.a)
    return np.clip(cv2.GaussianBlur(a, (0, 0), 6), 0, 1)

def rdir(x, y, src):
    v = np.array([src[0] - x, src[1] - y], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]))

def tag(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag": U.source_tag(c, st, f, ov["id"])

def on(st, aid, names, frame, f): return U.swapped(st, aid, names, frame, f)

def floor_detail(p, y0, seed=0, n=900, col="#c8a860", moon=(.35, .42, .7), k=1.0, y1=1980):
    """the night floor below y0 painted back in: a cool moon wash, mottled boards, loose straw (A's plate goes near-black there)"""
    fl = poly([(-40, y0), (1120, y0), (1120, y1), (-40, y1)]); fm = rast(fl).full()
    p.add(fl, moon, alpha=.22 * k, blur=80)
    C.mottle(p, fm, (-40, y0, 1120, y1), "#6a6a88", n=40, r=(50, 150), a=.3 * k, seed=seed)
    r_ = np.random.default_rng(seed)
    for _ in range(n):
        x, y = r_.uniform(-40, 1120), r_.uniform(y0, y1); a = r_.uniform(-.5, .5) + (math.pi if r_.uniform() < .5 else 0)
        ln = r_.uniform(30, 90) * (.6 + (y - y0) / max(1, y1 - y0))
        p.stroke([(x, y), (x + math.cos(a) * ln, y + math.sin(a) * ln * .35)], r_.uniform(2.5, 5), 1.5, mix(col, "#2a2030", r_.uniform(.3, .7)),
                 alpha=.8 * k, clip=fm, taper=(.1, .4))

def night_wash(p, box, col=(.30, .36, .62), a=.35, seed=0, n=40, mcol="#5a6490"):
    """a cool moon haze + soft mottle over a box the plate leaves flat dark"""
    x0, y0, x1, y1 = box; sh = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    p.add(sh, col, alpha=a, blur=120)
    C.mottle(p, rast(sh).full(), box, mcol, n=n, r=(60, 180), a=a, seed=seed)

def band_shadow(p, y0=1230, y1=1500, k=.55, col=(.32, .36, .55)):
    """the cool dark field under the caption band (red words need a dark or cool field)"""
    p.multiply(poly([(-40, y0), (1120, y0), (1120, y1), (-40, y1)]), col, alpha=k, blur=60)


# ================================================================================ 24: the one bone (EVENING_LOCK pushed in, night_moon)
def zoomed(r, z, cx, cy, blur=2.0):
    """A's plate pushed in by z about (cx, cy) - a chest-up shot in the same yard; the light rig moved with it"""
    M = np.float32([[z, 0, cx - z * cx + (W / 2 - cx)], [0, z, cy - z * cy + (H / 2 - cy) * 0]])
    img = cv2.warpAffine(np.clip(r["img"], 0, 1).astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    if blur: img = cv2.GaussianBlur(img, (0, 0), blur)
    tp = lambda x, y: (float(M[0, 0] * x + M[0, 2]), float(M[1, 1] * y + M[1, 2]))
    L = {}
    for k_, v in r["L"].items():
        if k_ in ("core", "glow"): L[k_] = [tp(g[0], g[1]) + (g[2] * z,) + tuple(g[3:]) for g in v]
        elif k_ == "haze": L[k_] = [tp(g[0], g[1]) + tuple(g[2:]) for g in v]
        else: L[k_] = v
    return dict(img=img, L=L, lamp_xy=tp(*r["lamp_xy"]))

MOON = (930, 160, 1100, (.55, .66, 1.0), .16)       # the cool key: moonlight from high right

def s24_build(pose="covered"):
    r = zoomed(yard("EVENING_LOCK", "night_moon", lamp=LAMP_K), 1.75, 720, 560); lamp = r["lamp_xy"]
    bg = bg_of(r); night_wash(bg, (-100, -100, 1180, 2020), a=.18, seed=240, n=30)
    dp = Plane(); pr = Plane(); fp = Plane()
    inspect = pose == "inspect"
    hx, hy, r_ = 600, 560, 205                       # chest-up: the head ~38 % of the width, the vest runs off the bottom
    bx, by, bw = 520, 1130, 360                      # the bowl with the one bone, big, lower-middle, above the caption band
    if pose == "covered":
        bx_, by_ = bx, by + 6
        def hold_basin(q, h): pass
        arms = [dict(sh="near", hand=(bx - 175, by - 30), hr=58, bend=-.25), dict(sh="far", hand=(bx + 185, by - 30), hr=58, bend=.2)]
        spec = HS(mouth="flat", eyes="open", look=(-.4, .8), lid=.25); brows = "soft"
    else:
        cx, cy = 600, 905                            # the plain lift: the basin raised to his chest, level, no flourish
        def hold_basin(q, h): DC.basin(q, cx, cy, 380, lift=0.0, tilt=0, L=LF, rd=(-.3, -1))
        arms = [dict(sh="far", hand=(cx + 195, cy - 30), hr=58, bend=.2, hand_under=hold_basin), dict(sh="near", hand=(cx - 195, cy - 30), hr=58, bend=-.2)]
        spec = HS(mouth="smile", mouth_w=.45, eyes="open", look=(-.4, .85), lid=.15); brows = "worried"
    DC.farmer(fp, hx, hy, r_, -14, 16, spec, LF, (.5, -1), scarf="torn", bottom=6.5, hunch=.3, brows=brows, arms=arms)
    # the dog at the left edge, looking up at the bowl
    DC.dog(dp, 120, 1010, 92, yaw=-35, pitch=8, L=LF, rd=(.6, -.8), body="fed15", pose="sit", ears="back" if inspect else "normal",
           eyes="half" if inspect else "open", pips="one" if inspect else "flat", look=(.8, .3), tail="ground")
    top = DC.crate(pr, bx, by + 70, 640, h=900, el=.12, L=LF, rd=(.5, -1))["top"]
    DC.cloth(pr, bx, top[1] - 4, 560, el=.12, L=LF, rd=(.5, -1))
    DC.contact(pr, bx, by + bw * .3, bw * .6, 20, alpha=.7, blur=10)
    DC.bowl(pr, bx, by, bw, el=.36, state="bone", L=LF, rd=(.5, -1))
    if pose == "covered": DC.basin(pr, bx, by + 6, bw * 1.1, lift=0.0, L=LF, rd=(.5, -1))
    for q in (fp, pr, dp):                           # moonlight is the key on everything; the lamp is a rim from behind-left
        q.add(ellipse(900, 300, 900, 1100), "#8ea4dc", alpha=.16, blur=160, clip=q.a)
    layers = [(bg, {}), (fp, {}), (dp, {}), (pr, {})]
    return layers, Lof(r, .35, extra=(MOON,)), occl(dp, fp, pr), np.maximum(dp.a, fp.a)

def _s24(): return ystates("z24", s24_build, {"covered": dict(), "lift": dict(pose="lift"), "inspect": dict(pose="inspect")}, "lift", v=3)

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
    r = yard("OTS_DOG_GATE", "night_moon", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); floor_detail(bg, 1100, 25); band_shadow(bg, k=.4)
    fp = Plane(); dp = Plane()
    hard = pose == "flat"
    hx, hy, r_ = 700, 560, 160
    def hold_bone(q, h): DC.bone(q, h[0] - 40, h[1] - 6, 210, -24, L=LF, rd=(.3, -1))
    DC.farmer(fp, hx, hy, r_, -24, 8, HS(mouth="smile", mouth_w=.8, eyes="open", look=(-.7, .6)), LF, rdir(hx, hy, lamp), scarf="torn",
              bottom=3.9, legs="kneel", ground=1290, hunch=.3, brows="soft",
              arms=[dict(sh="near", hand=(530, 820), hr=52, bend=-.2, hold=hold_bone), dict(sh="far", hand=(hx + 60, hy + 470), hr=52, bend=.2, front=False)])
    DC.dog(dp, 230, 1080, 135, yaw=-150, pitch=4, L=LF, rd=rdir(230, 1080, lamp), body="fed15", pose="sit", head_yaw=-90,
           ears="back" if hard else "normal", eyes="half" if hard else "open", pips="hard" if hard else "flat", look=(.6, -.3))
    layers = [(bg, dict(blur=1.6)), (fp, dict(blur=.6)), (dp, {})]
    return layers, Lof(r, .9), occl(fp, dp), np.maximum(dp.a, fp.a)

def _s25(): return ystates("z25", s25_build, {"base": dict(), "flat": dict(pose="flat")}, "base")

def shot25(c, f, st):
    S = _s25()
    with U.cam(c, st, drift=(-8, 0)):
        C.put(c, S["flat" if on(st, "dog", ("ears_flat",), 2625, f) else "base"])
    tag(c, st, f)


# ================================================================================ 26: the lip lifts (LIP_ECU)
def s26_build(lip=.25):
    r = yard("LIP_ECU", "night_moon", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); night_wash(bg, (520, -100, 1180, 2020), col=(.36, .42, .70), a=.55, seed=26, n=110, mcol="#7a84b0")
    for i in range(-14, 30):                                             # the run's wire mesh, moonlit, soft behind the bone
        x = 520 + i * 70
        bg.stroke([(x, -100), (x - 900, 2020)], 5, 5, "#8a94c0", alpha=.55)
        bg.stroke([(x - 900, -100), (x, 2020)], 5, 5, "#8a94c0", alpha=.55)
    hp = Plane(); dp = Plane()
    def hold_bone(q, h): DC.bone(q, h[0] - 30, h[1] + 40, 240, 70, L=LF, rd=(-.5, -1))
    DC.hand(hp, 1010, 640, 100, LF, (-.5, -1), sleeve_from=(1200, 900), hold=hold_bone)
    DC.dog(dp, 330, 640, 230, yaw=-90, pitch=0, L=LF, rd=rdir(330, 640, lamp), body="fed15", pose="stand", ears="back", eyes="whale",
           pips="hard", lip=lip, look=(.6, 0))
    layers = [(bg, dict(blur=6)), (hp, dict(blur=7)), (dp, {})]
    return layers, Lof(r, .8, dark=True), occl(dp), dp.a

def _s26(): return ystates("z26", s26_build, {"a": dict(lip=.3), "b": dict(lip=1.0)}, "b")

def shot26(c, f, st):
    S = _s26()
    with U.cam(c, st, drift=(10, 0)):
        C.put(c, S["b" if f >= 2712 else "a"])
    tag(c, st, f)


# ================================================================================ 27: the bite (OTS_FARMER_HIGH, the darkest frame)
def s27_build(pose="snap"):
    r = yard("OTS_FARMER_HIGH", "night_moon", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); bg.multiply(poly([(-40, -40), (1120, -40), (1120, 1980), (-40, 1980)]), (.7, .72, .85), alpha=.5)
    floor_detail(bg, 360, 27, n=2400, k=1.0); band_shadow(bg, 1150, 1700, .45)
    fp = Plane(); dp = Plane(); hp = Plane()
    snap = pose == "snap"
    hx, hy, r_ = 820, 250, 200
    sp = HS(eyes="wide" if snap else "open", lid=0 if snap else .3, mouth="o" if snap else "flat", look=(-.6, .8))
    if snap:
        dx, dy, ds = 450, 1010, 110
        probe = DC.dog(Plane(), dx, dy, ds, yaw=20, pitch=22, L=LF, rd=(.3, -1), pose="snap", mouth="bite", jaw=.8, ears="back", eyes="open",
                       pips="hard")
        mx, my = probe["mouth"][:2]
        def in_mouth(q): DC.ball(q, mx, my, 50, LF, (.3, -1))
        arms = [dict(sh="near", hand=(mx, my), hr=50, bend=.1)]
        DC.farmer(fp, hx, hy, r_, -78, 24, sp, LF, rdir(hx, hy, lamp), scarf="torn", bottom=3.0, hunch=.4, brows="stunned", arms=arms)
        DC.dog(dp, dx, dy, ds, yaw=20, pitch=22, L=LF, rd=rdir(dx, dy, lamp), body="fed15", pose="snap", mouth="bite", jaw=.8, ears="back",
               eyes="open", pips="hard", in_mouth=in_mouth)
        DC.bone(hp, 660, 1060, 210, 58, L=LF, rd=(.3, -1))                 # tumbling out of the hand
        layers = [(bg, dict(blur=1.0)), (hp, {}), (fp, {}), (dp, {})]
    else:
        kd = r["pts"].get("kennel_door", (200, 1000))
        DC.dog(dp, kd[0] + 20, kd[1] - 40, 60, yaw=10, pitch=40, L=LF, rd=rdir(kd[0], kd[1], lamp), body="fed15", pose="guard", ears="back",
               eyes="open", pips="hard", look=(.6, -.6))
        dp.multiply(ellipse(kd[0], kd[1] + 60, 260, 200), (.4, .42, .55), alpha=.4, blur=50)
        DC.bone(hp, 600, 1180, 210, 10, L=LF, rd=(.3, -1))
        arms = [dict(sh="near", hand=(hx - 150, hy + 330), hr=50, bend=-.5)]     # the hand pulled back to his chest
        DC.farmer(fp, hx, hy, r_, -78, 20, sp, LF, rdir(hx, hy, lamp), scarf="torn", bottom=3.0, hunch=.4, brows="worried", arms=arms)
        layers = [(bg, dict(blur=1.0)), (dp, {}), (hp, {}), (fp, {})]
    return layers, Lof(r, .7, dark=True), occl(fp, dp), np.maximum(dp.a, fp.a)

def _s27(): return ystates("z27", s27_build, {"snap": dict(), "back": dict(pose="back")}, "snap")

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
    r = yard("CRATE_SIDE", "night_moon", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); floor_detail(bg, 1150, 35, n=2200, k=1.3)
    for i, yy in enumerate(range(-60, 620, 85)):                            # moonlit sky: banded haze, lighter toward the hills, never one flat field
        bg.add(poly([(-60, yy), (1140, yy), (1140, yy + 85), (-60, yy + 85)]), (.22 + i * .02, .26 + i * .025, .46 + i * .03), alpha=.25 + i * .04, blur=30)
    for j in range(7):                                                      # thin moonlit cloud strokes across the top
        y_ = 60 + j * 70 + (j % 2) * 25; x_ = -100 + (j * 233) % 700
        bg.stroke([(x_, y_), (x_ + 380, y_ - 14), (x_ + 760, y_ + 6)], 26, 10, "#6c78a8", alpha=.45, blur=10)       # moonlit sky haze: the plate is flat black up there
    dp = Plane(); cp = Plane(); hp = Plane()
    DC.dog(dp, 720, 640, 95, yaw=25, pitch=4, L=LF, rd=rdir(720, 640, lamp), body="fed15", pose="sit", pips="up", eyes="open", look=(-.7, .5))
    run = run_of(r)
    DC.crate(cp, 440, 1010, 560, h=420, el=.14, L=LF, rd=(-1, -.3))
    DC.cloth(cp, 440, 990, 460, el=.14, L=LF, rd=(-1, -.3))
    by = 880 if pose == "up" else 950
    def hold_bowl(q, h): DC.bowl(q, 420, by, 320, el=.2, state="bone", L=LF, rd=(-1, -.3))
    DC.hand(hp, 590, by - 30, 62, LF, (-1, -.3), scarf="bandage", sleeve_from=(1200, by - 320), hold=hold_bowl)
    if pose == "down": DC.contact(cp, 420, by + 60, 170, 18, alpha=.6, blur=8)
    band_shadow(cp, 1300, 1700, .35)
    layers = [(bg, dict(blur=2.5)), (dp, dict(blur=6)), (run, dict(blur=2.0)), (cp, {}), (hp, {})]
    return layers, Lof(r, 1.0), occl(hp, cp), np.maximum(hp.a, dp.a)

def _s35(): return ystates("z35", s35_build, {"up": dict(), "down": dict(pose="down")}, "down")

def shot35(c, f, st):
    S = _s35()
    with U.cam(c, st, drift=(0, 0)):
        C.put(c, S["down" if on(st, "bowl", ("down",), 3682, f) else "up"])
    tag(c, st, f)


# ================================================================================ 49: the stack by the kennel (YARD_HIGH, dusk_cool)
def s49_build(pose="in"):
    r = yard("YARD_HIGH", "dusk_cool", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); floor_detail(bg, 1420, 49, n=1400, k=.9); band_shadow(bg, k=.35)
    dp = Plane(); sp = Plane(); hp = Plane()
    DC.dog(dp, 790, 760, 70, yaw=-25, pitch=35, L=LF, rd=rdir(790, 760, lamp), body="fed15", pose="sit", pips="up", eyes="open", look=(-.7, .4))
    run = run_of(r)
    x, y, w = 460, 1180, 300
    if pose == "in":
        h = w * .55
        c_ = DC.crate(sp, x, y - h - w * .5 * .28 / 2, w, h=h, el=.28, L=LF, rd=(.5, -1))
        DC.cloth(sp, x, c_["top"][1], w * .9, el=.28, L=LF, rd=(.5, -1))
        DC.bowl(sp, x, c_["top"][1] - 24, w * .6, el=.4, state="empty", L=LF, rd=(.5, -1))
        def hold_basin(q, h_): DC.basin(q, h_[0] - 110, h_[1] + 120, w * .7, L=LF, rd=(.5, -1))
        DC.hand(hp, 760, 420, 60, LF, (.5, -1), scarf="bandage", sleeve_from=(1200, 160), hold=hold_basin)
    else:
        DC.stack(sp, x, y, w, L=LF, rd=(.5, -1))
        DC.hand(hp, 860, 300, 60, LF, (.5, -1), scarf="bandage", sleeve_from=(1200, 120))
    layers = [(bg, {}), (dp, {}), (run, {}), (sp, {}), (hp, {})]
    return layers, Lof(r, .9), occl(dp, sp, hp), np.maximum(dp.a, hp.a)

def _s49(): return ystates("z49", s49_build, {"in": dict(), "on": dict(pose="on")}, "on")

def shot49(c, f, st):
    S = _s49()
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S["on" if on(st, "stack", ("basin_on_top",), 5152, f) else "in"])
    tag(c, st, f)


# ================================================================================ 50: the farmer on the step (STEP_LOW, dusk_cool)
def s50_build(pose="look"):
    r = yard("STEP_LOW", "dusk_cool", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); floor_detail(bg, 1250, 50, n=1600, k=1.1); band_shadow(bg, k=.35)
    fp = Plane()
    hx, hy, r_ = 600, 620, 150
    down = pose == "down"
    sp = HS(eyes="open", lid=.5 if not down else .62, mouth="flat", look=(-.8, .1) if not down else (.1, 1))
    DC.farmer(fp, hx, hy, r_, -24 if not down else -14, 4 if not down else 22, sp, LF, rdir(hx, hy, lamp), scarf="bandage", legs="sit",
              bottom=3.9, hunch=.35, brows="worried", ground=1700,
              arms=[dict(sh="left", hand=(560, 1060), hr=50, bend=.3, bandage=True), dict(sh="right", hand=(720, 1090), hr=50, bend=-.3)])
    layers = [(bg, dict(blur=1.6)), (fp, {})]
    return layers, Lof(r, 1.0), occl(fp), fp.a

def _s50(): return ystates("z50", s50_build, {"look": dict(), "down": dict(pose="down")}, "look")

def shot50(c, f, st):
    S = _s50()
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["down" if on(st, "farmer", ("look_bandage",), 5241, f) else "look"])
    tag(c, st, f)


# ================================================================================ 51: the dog by the untouched bone (BOWL_CLOSE, dusk_cool)
def s51_build(look="bone"):
    r = yard("BOWL_CLOSE", "dusk_cool", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); floor_detail(bg, 1150, 51, n=1800, k=1.3); night_wash(bg, (-100, 1150, 1180, 2020), a=.3, seed=510, n=50); band_shadow(bg, 1200, 1600, .45)
    dp = Plane(); pr = Plane()
    DC.dog(dp, 440, 760, 140, yaw=30, pitch=12, L=LF, rd=rdir(440, 760, lamp), body="fed15", pose="chin", pips="up", eyes="open",
           look=(.7, .7) if look == "bone" else (1, -.1))
    DC.contact(pr, 790, 1150, 190, 22, alpha=.7, blur=10)
    DC.bowl(pr, 790, 1040, 340, el=.36, state="bone", L=LF, rd=rdir(790, 1040, lamp))
    layers = [(bg, dict(blur=1.6)), (dp, {}), (pr, {})]
    return layers, Lof(r, .9), occl(dp, pr), dp.a

def _s51(): return ystates("z51", s51_build, {"bone": dict(), "step": dict(look="step")}, "bone")

def shot51(c, f, st):
    S = _s51()
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["step" if on(st, "dog", ("eyes_to_step",), 5364, f) else "bone"])
    tag(c, st, f)


SHOTS = {24: shot24, 25: shot25, 26: shot26, 27: shot27, 35: shot35, 49: shot49, 50: shot50, 51: shot51}
