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

def on(st, aid, names, frame, f): return U.latched(st, aid, names, frame, f)   # held from the landing frame on (MOT-01)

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

def grain(p, box, seed=0, n=160, dark="#3a2418", light="#d8b080"):
    """wood grain over a big painted crate face, clipped to what is painted there (one flat slat fails the gate)"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(seed)
    cl = np.zeros((H, W), np.float32); cl[max(0, y0):y1, max(0, x0):x1] = p.a[max(0, y0):y1, max(0, x0):x1]
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); ln = r_.uniform(80, 260); dy = r_.uniform(-6, 6)
        p.stroke([(x, y), (x + ln * .5, y + dy), (x + ln, y + dy * .3)], r_.uniform(2, 4.5), 1, dark if r_.uniform() < .65 else light,
                 alpha=r_.uniform(.25, .55), clip=cl, taper=(.2, .4))
    p.multiply(ellipse((x0 + x1) / 2, y1, (x1 - x0) * .7, (y1 - y0) * .55), "#2a2030", alpha=.45, blur=120, clip=cl)

def sky_bands(bg, y1=620, n_cl=7, step=85):
    """moonlit sky: banded haze, lighter toward the hills, thin cloud strokes - never one flat field (a mottle there reads as blobs)"""
    for i, yy in enumerate(range(-60, y1, step)):                            # moonlit sky: banded haze, lighter toward the hills, never one flat field
        j_ = i * step / 85
        bg.add(poly([(-60, yy), (1140, yy), (1140, yy + step), (-60, yy + step)]), (.22 + j_ * .02, .26 + j_ * .025, .46 + j_ * .03), alpha=.25 + j_ * .04, blur=step * .35)
    for j in range(n_cl):                                                      # thin moonlit cloud strokes across the top
        y_ = 60 + j * 70 + (j % 2) * 25; x_ = -100 + (j * 233) % 700
        bg.stroke([(x_, y_), (x_ + 380, y_ - 14), (x_ + 760, y_ + 6)], 26, 10, "#6c78a8", alpha=.45, blur=10)       # moonlit sky haze: the plate is flat black up there

def rim_light(p, d=(.6, -.8), col="#cfe0ff", w=7, a=.9):
    """a hard rim on a figure's edge facing the light: its alpha minus itself shifted toward the light"""
    sh = np.float32([[1, 0, -d[0] * w], [0, 1, -d[1] * w]])
    e = np.clip(p.a - cv2.warpAffine(p.a, sh, (W, H)), 0, 1)
    e = cv2.GaussianBlur(e, (0, 0), 1.2)
    p.rgb[:] = p.rgb + (np.array(C.D.C(col) if hasattr(C.D, "C") else (.8, .88, 1.0), np.float32) * e[..., None] * a) * p.a[..., None]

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

def push(layers, r, z, cx, cy, k=.9, masks=()):
    """push a finished yard drawing in: every plane, the plate's light rig and the masks moved by the same zoom as zoomed()"""
    M = np.float32([[z, 0, W / 2 - z * cx], [0, z, cy - z * cy]])
    out = []
    for p_, kw in layers:
        q = Plane(); q.rgb = cv2.warpAffine(p_.rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if p_.a.min() > .99 else cv2.BORDER_CONSTANT)
        q.a = cv2.warpAffine(p_.a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if p_.a.min() > .99 else cv2.BORDER_CONSTANT)
        out.append((q, kw))
    rz = zoomed(r, z, cx, cy, blur=0)
    return out, Lof(rz, k), [cv2.warpAffine(m, M, (W, H)) for m in masks]

MOON = (930, 160, 1100, (.55, .66, 1.0), .16)       # the cool key: moonlight from high right

def s24_build(pose="covered"):
    r = zoomed(yard("EVENING_LOCK", "night_moon", lamp=LAMP_K), 1.75, 720, 560); lamp = r["lamp_xy"]
    bg = bg_of(r); night_wash(bg, (-100, -100, 1180, 2020), a=.18, seed=240, n=30)
    dp = Plane(); pr = Plane(); fp = Plane()
    inspect = pose == "inspect"
    hx, hy, r_ = 600, 560, 205                       # chest-up: the head ~38 % of the width, the vest runs off the bottom
    bx, by, bw = 520, 1030, 360                      # the bowl with the one bone, big, lower-middle, above the caption band (the push ends at 1.07)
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
    grain(pr, (int(bx - 330), int(top[1] + 60), int(bx + 330), 1940), seed=241)
    band_shadow(pr, 1180, 1520, .6)                  # the crate front under the caption goes cool and dark: the red BONE needs a dark field
    DC.cloth(pr, bx, top[1] - 4, 560, el=.12, L=LF, rd=(.5, -1))
    DC.contact(pr, bx, by + bw * .3, bw * .6, 20, alpha=.7, blur=10)
    DC.bowl(pr, bx, by, bw, el=.36, state="bone", L=LF, rd=(.5, -1))
    if pose == "covered": DC.basin(pr, bx, by + 6, bw * 1.1, lift=0.0, L=LF, rd=(.5, -1))
    for q in (fp, pr, dp):                           # moonlight is the key on everything; the lamp is a rim from behind-left
        q.add(ellipse(900, 300, 900, 1100), "#8ea4dc", alpha=.16, blur=160, clip=q.a)
    layers = [(bg, {}), (fp, {}), (dp, {}), (pr, {})]
    return layers, Lof(r, .35, extra=(MOON,)), occl(dp, fp, pr), np.maximum(dp.a, fp.a)

def _s24(): return ystates("z24", s24_build, {"covered": dict(), "lift": dict(pose="lift"), "inspect": dict(pose="inspect")}, "lift", v=4)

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
BONE27 = [(2748 + 2 * k, (600 + (330 - 600) * (k / 9), 1060 + (1660 - 1060) * (k / 9) ** 2, 58 - 70 * (k / 9))) for k in range(10)] + \
         [(2768, (318, 1618, -16)), (2770, (330, 1660, 10))]          # the bone falls from the bitten hand (t^2, 2748 -> 2766), one small bounce, rests in the straw
def bone27(f):
    k = 0
    for i, (g, _) in enumerate(BONE27):
        if f >= g: k = i
    return k

def s27_build(pose="snap", bone=None):
    r = yard("OTS_FARMER_HIGH", "night_moon", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); bg.multiply(poly([(-40, -40), (1120, -40), (1120, 1980), (-40, 1980)]), (.7, .72, .85), alpha=.5)
    floor_detail(bg, 360, 27, n=2400, k=1.0); band_shadow(bg, 1150, 1700, .45)
    fp = Plane(); dp = Plane(); hp = Plane()
    snap = pose == "snap"
    hx, hy, r_ = 770, 560, 220                       # chest-up; cap top ~ y 296, still >= 210 at the shot's 1.13 push about cy 860
    sp = HS(eyes="wide" if snap else "open", lid=0 if snap else .3, mouth="o" if snap else "flat", look=(-.7, .7))
    sky_bands(bg, 420, 6, step=40)
    if snap:
        gx, gy, ds = 560, 1000, 200                  # the bite point near frame centre; the dog big from the lower left
        dx, dy = gx + .59 * ds - 235 / 200 * ds, gy - .59 * ds - 74 / 200 * ds
        kw = dict(yaw=-40, pitch=10, L=LF, pose="snap", mouth="bite", jaw=.55, ears="back", eyes="open", pips="hard")
        arms = [dict(sh="near", hand=(gx + 30, gy - 10), hr=64, bend=.15), dict(sh="far", hand=(hx + 190, hy + 640), hr=60, bend=.3, front=False)]
        DC.farmer(fp, hx, hy, r_, -40, 18, sp, LF, rdir(hx, hy, lamp), scarf="torn", bottom=3.9, legs="kneel", ground=1880, hunch=.35, brows="stunned", arms=arms)
        DC.dog(dp, dx, dy, ds, rd=rdir(dx, dy, lamp), body="fed15", **kw)
        DC.ball(hp, gx, gy, 66, LF, (.3, -1))        # his hand caught between the jaws, over the dark of the mouth
        hp.multiply(ellipse(gx - 10, gy - 44, 70, 22), (.25, .2, .25), alpha=.6, blur=6)   # the upper teeth's shadow on it
        bx_, by_, ba_ = BONE27[bone if bone is not None else len(BONE27) - 1][1]
        DC.bone(hp, bx_, by_, 200, ba_, L=LF, rd=(.3, -1))                 # on its keyed fall from the hand (MOT-02)
        layers = [(bg, dict(blur=1.5)), (fp, {}), (dp, {}), (hp, {})]
    else:
        DC.dog(dp, 250, 1120, 150, yaw=-40, pitch=10, L=LF, rd=rdir(250, 1080, lamp), body="fed15", pose="guard", ears="back",
               eyes="open", pips="hard", look=(.7, -.4))
        dp.multiply(ellipse(250, 1180, 300, 260), (.4, .42, .55), alpha=.35, blur=60)
        DC.bone(hp, 330, 1660, 200, 10, L=LF, rd=(.3, -1))
        arms = [dict(sh="near", hand=(hx - 120, hy + 420), hr=64, bend=-.5), dict(sh="far", hand=(hx + 190, hy + 640), hr=60, bend=.3, front=False)]
        DC.farmer(fp, hx, hy, r_, -40, 14, sp, LF, rdir(hx, hy, lamp), scarf="torn", bottom=3.9, legs="kneel", ground=1880, hunch=.4, brows="worried", arms=arms)
        layers = [(bg, dict(blur=1.5)), (dp, {}), (hp, {}), (fp, {})]
    return layers, Lof(r, .7, dark=True), occl(fp, dp), np.maximum(dp.a, fp.a)

def _s27():
    g = {"snap%d" % k: dict(bone=k) for k in range(len(BONE27))}; g["back"] = dict(pose="back")
    return ystates("z27", s27_build, g, "snap0", v=5)

def shot27(c, f, st):
    S = _s27()
    k = "back" if on(st, "farmer", ("hand_back",), 2802, f) else "snap%d" % bone27(f)
    with U.cam(c, st, drift=(0, 8)):
        sh = 0.0
        if k != "back" and f < 2760: sh = 6 * math.sin(f * 2.1) * (2760 - f) / 12          # the snap's jolt
        C.put(c, S[k], dx=sh, dy=-sh * .5)
    tag(c, st, f)


# ================================================================================ 35: the bandaged hand sets the bowl down (CRATE_SIDE)
def s35_build(pose="up"):
    r = yard("CRATE_SIDE", "night_moon", lamp=LAMP_K); lamp = r["lamp_xy"]
    bg = bg_of(r); floor_detail(bg, 1150, 35, n=2200, k=1.3)
    sky_bands(bg, 620)
    dp = Plane(); cp = Plane(); hp = Plane()
    DC.dog(dp, 600, 580, 125, yaw=25, pitch=4, L=LF, rd=rdir(600, 580, lamp), body="fed15", pose="sit", pips="up", eyes="open", look=(-.7, .5))
    rim_light(dp, (.6, -.8), w=8, a=.9)                                  # moon rim: he reads behind the crate, eyes up on the bowl
    run = run_of(r)
    DC.crate(cp, 440, 1010, 560, h=420, el=.14, L=LF, rd=(-1, -.3))
    DC.cloth(cp, 440, 990, 460, el=.14, L=LF, rd=(-1, -.3))
    by = 880 if pose == "up" else 950
    def hold_bowl(q, h): DC.bowl(q, 420, by, 320, el=.2, state="bone", L=LF, rd=(-1, -.3))
    DC.hand(hp, 590, by - 30, 62, LF, (-1, -.3), scarf="bandage", sleeve_from=(1200, by - 320), hold=hold_bowl)
    if pose == "down": DC.contact(cp, 420, by + 60, 170, 18, alpha=.6, blur=8)
    band_shadow(cp, 1300, 1700, .35)
    layers = [(bg, dict(blur=2.5)), (run, dict(blur=2.0)), (dp, dict(blur=1.2)), (cp, {}), (hp, {})]
    return layers, Lof(r, 1.0), occl(hp, cp), np.maximum(hp.a, dp.a)

def _s35(): return ystates("z35", s35_build, {"up": dict(), "down": dict(pose="down")}, "down", v=3)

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
    layers, L, (oc, km) = push(layers, r, 1.25, 620, 860, .9, (occl(dp, sp, hp), np.maximum(dp.a, hp.a)))   # pushed in: a bigger dog, less floor
    return layers, L, oc, km

def _s49(): return ystates("z49", s49_build, {"in": dict(), "on": dict(pose="on")}, "on", v=3)

def shot49(c, f, st):
    S = _s49()
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S["on" if on(st, "stack", ("basin_on_top",), 5152, f) else "in"])
    tag(c, st, f)


# ================================================================================ 50: the farmer on the step (STEP_LOW, dusk_cool)
def s50_build(pose="look"):
    r = zoomed(yard("STEP_LOW", "dusk_cool", lamp=LAMP_K), 1.6, 600, 640); lamp = r["lamp_xy"]
    bg = bg_of(r)
    fp = Plane()
    hx, hy, r_ = 560, 600, 215                       # chest-up on the step: the head ~40 % of the width, the vest runs off the bottom
    down = pose == "down"
    sp = HS(eyes="open", lid=.5 if not down else .62, mouth="flat", look=(-.8, .1) if not down else (-.3, 1))
    DC.farmer(fp, hx, hy, r_, -24 if not down else -14, 4 if not down else 24, sp, LF, rdir(hx, hy, lamp), scarf="bandage",
              bottom=6.8, hunch=.35, brows="worried",
              arms=[dict(sh="left", hand=(470, 1060), hr=78, bend=.3, bandage=True), dict(sh="right", hand=(690, 1110), hr=74, bend=-.3)])
    fp.multiply(ellipse(hx, 1980, 520, 560), (.25, .24, .34), alpha=.5, blur=160, clip=fp.a)   # his lap falls into the step's shadow
    for k_ in range(6):                                                  # the knit carries on down into the shadow
        y_ = 1660 + k_ * 50; fp.stroke([(hx - 220, y_ + (k_ % 2) * 14), (hx + 10, y_ + 30), (hx + 230, y_ - 6)], 9, 4, "#4a3424", alpha=.45, clip=fp.a, blur=4)
    for k_ in range(9):                                              # the vest's knit folds where he slumps
        y_ = 1350 + k_ * 62; fp.stroke([(hx - 230 + (k_ % 3) * 30, y_), (hx, y_ + 26), (hx + 230 - (k_ % 2) * 40, y_ - 8)], 10, 4, "#2a1c14", alpha=.25, clip=fp.a, blur=6)
    rim_light(fp, (.3, -1), col="#ffd8a8", w=6, a=.5)               # the door lamp behind him: a thin warm rim only
    layers = [(bg, dict(blur=2.5)), (fp, {})]
    return layers, Lof(r, .7), occl(fp), fp.a

def _s50(): return ystates("z50", s50_build, {"look": dict(), "down": dict(pose="down")}, "look", v=5)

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
    layers, L, (oc, km) = push(layers, r, 1.2, 600, 880, .9, (occl(dp, pr), dp.a))                           # pushed in: a bigger dog, less floor
    return layers, L, oc, km

def _s51(): return ystates("z51", s51_build, {"bone": dict(), "step": dict(look="step")}, "bone", v=3)

def shot51(c, f, st):
    S = _s51()
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["step" if on(st, "dog", ("eyes_to_step",), 5364, f) else "bone"])
    tag(c, st, f)


SHOTS = {24: shot24, 25: shot25, 26: shot26, 27: shot27, 35: shot35, 49: shot49, 50: shot50, 51: shot51}
