"""shots_B.py - Artist B: dog_farmer shots 7-15 (the rescue in the rain, the step, the parcel), 20-23 (the kitchen, the money tin,
the yard set, the larder) and 28-34 (the night of the stare, the memory pictures, the thought bubble).

Every drawing state of a shot is painted ONCE with depthlight Planes (cast_B sets + Artist A's dog_cast people, dog, props and yard,
READ ONLY), finished with the shot-18 light pass and the shot's ONE fixed grade (+ toe, + keep_mix inside the dog / scarf / shirt),
kept in build/cache_B/ keyed on dog_cast.py + depthlight.py + cast_B.py + the shot's functions. Per frame a shot places the kept
picture of the state that is ON (a frame ladder from the beats' swap frames: a state that is on stays on until the next swap, fish
critic lesson), inside the camera with a slow drift, and draws live rain, rings, drops, motes, the coin and the thought dots.

Preview:  B_PREVIEW=1 python3 build/shots_B.py still <shot> [<global frame> ...]  -> build/work/B/s<shot>_<f>.png (no caption)"""
import sys, os, math, json, hashlib, contextlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, ease, ease_out, ease_in, lerp, C3, Mask, box_, PAL
import dog_cast as DC

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
PREVIEW = bool(os.environ.get("B_PREVIEW"))


def cast_ready():
    return bool(getattr(DC, "CAST_READY", False))

# ====================================================================== beats: the frame ladder
_BEATS = {}
def _beats():
    pth = os.environ.get("DOG_BEATS") or os.path.join(ROOT, "beats_full.json")
    try: mt = os.path.getmtime(pth)
    except OSError: return {}
    if _BEATS.get("mt") != mt:
        try:
            _BEATS["d"] = json.load(open(pth, encoding="utf-8")).get("shots", {}); _BEATS["mt"] = mt
        except Exception:
            return _BEATS.get("d", {})
    return _BEATS.get("d", {})

def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

def swap_frame(st, actor, target, default):
    """global frame where `target` comes on screen for an actor: a stepped key {'drawing': target}, or the .5 point of a drawing ->
    drawing_b = target blend ramp. Falls back to `default` (the shot list's beat frame)."""
    sh = _beats().get(str(st.get("id")))
    if not sh: return default
    keys = ((sh.get("actors") or {}).get(actor) or {}).get("keys") or []
    for i, k in enumerate(keys):
        d = k.get("drawing")
        if isinstance(d, list): d = d[0]
        if d == target and "drawing_b" not in k: return int(k["f"])
        if k.get("drawing_b") == target and d != target:
            b0 = float(k.get("blend", 0) or 0)
            for k2 in keys[i + 1:]:
                if "blend" in k2:
                    b1 = float(k2["blend"]); f0, f1 = int(k["f"]), int(k2["f"])
                    if b1 > b0 and b0 < .5 <= b1: return int(round(f0 + (f1 - f0) * (.5 - b0) / (b1 - b0)))
                    break
            if b0 >= .5: return int(k["f"])
    return default

def blink_frames(st, actor):
    """global frames where the beats put a blink on this actor (3 frames each)"""
    sh = _beats().get(str(st.get("id")))
    out = []
    if not sh: return out
    for b in ((sh.get("actors") or {}).get(actor) or {}).get("blinks") or []:
        f0 = int(b.get("f", 0)); out += list(range(f0, f0 + int(b.get("frames", 3))))
    return out

def is_blink(st, actor, f):
    a = act(st, actor)
    if a.get("blink"): return True
    return f in blink_frames(st, actor)


# ====================================================================== the camera with a living drift
DRIFT = {}
@contextlib.contextmanager
def cam(c, st, depth=1.0):
    import scenelib as L
    sid = str((st or {}).get("id")); v = DRIFT.get(sid)
    c.save()
    if v is not None and st.get("f0") is not None:
        n = max(1, int(st["f1"]) - int(st["f0"])); lf = float(st.get("lf", 0))
        u = lf - (n - 1) / 2.0
        dx, dy = v[0] * u * depth, v[1] * u * depth
        k = 1.0 + max(abs(v[0]) * n / W, abs(v[1]) * n / H) * depth + .004
        c.translate(W / 2 + dx, H / 2 + dy); c.scale(k, k); c.translate(-W / 2, -H / 2)
    try:
        with L.camera(c, st):
            yield
    finally:
        c.restore()

_MOTE = {}
def motes(c, f, box, n=14, seed=0, col=(1.0, .86, .6), size=(3, 7), speed=(.25, .7), alpha=.55, src=None):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(*size); sp = rng.uniform(*speed)
        ang = rng.uniform(-math.pi * .9, -math.pi * .1); ph = rng.uniform(0, 6.28); wob = rng.uniform(10, 30)
        x = px + math.cos(ang) * sp * f + wob * math.sin(f / 37.0 + ph)
        y = py + math.sin(ang) * sp * f * .6 + wob * .6 * math.cos(f / 53.0 + ph)
        w_, h_ = x1 - x0, y1 - y0
        x = x0 + (x - x0) % w_; y = y0 + (y - y0) % h_
        a = alpha * (.55 + .45 * math.sin(f / 23.0 + ph * 3))
        if src is not None: a *= max(.25, 1 - math.hypot(x - src[0], y - src[1]) / 900)
        a *= max(0.0, min(1.0, min(x - x0, x1 - x, y - y0, y1 - y) / 60.0))
        if a <= .01: continue
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .6))
        c.drawCircle(x, y, r, pt)


# ====================================================================== people and the dog: A's cast only (stand-ins in preview)
def standin_person(p, hx, hy, r, col, L, bottom=5.0):
    form(p, ellipse(hx, hy + r * (1 + bottom / 2), r * 1.35, r * bottom / 2 + r * .3), col, light=L, ink=10, R=r)
    form(p, ellipse(hx, hy, r, r), "#f4ece6", light=L, ink=10, R=r)
    for sx in (-.35, .35): p.flat(ellipse(hx + sx * r, hy - r * .05, r * .09, r * .14), "#1a1014")
    form(p, ellipse(hx, hy - r * .7, r * 1.05, r * .45), PAL["farmer_cap"], light=L, ink=8, R=r * .3)
    return dict(head=(hx, hy, r), hands=[(hx - r * 1.2, hy + r * 2.4, r * .28), (hx + r * 1.2, hy + r * 2.4, r * .28)])

def standin_dog(p, x, y, s, L):
    form(p, ellipse(x, y, s * .5, s * .42), PAL["dog_black"], light=L, ink=8, R=s * .3)
    form(p, ellipse(x + s * .05, y + s * .2, s * .22, s * .16), PAL["dog_tan"], light=L, ink=6, R=s * .1)
    for sx in (-.18, .18): p.flat(ellipse(x + sx * s, y - s * .06, s * .05, s * .06), PAL["dog_eye"])
    return dict(head=(x, y, s * .5))

def farmer(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw):
    if cast_ready():
        return DC.farmer(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    if not PREVIEW: raise RuntimeError("dog_cast.farmer: Artist A's cast is not ready (CAST_READY = False)")
    return standin_person(p, hx, hy, r, PAL["farmer_shirt"], L, kw.get("bottom", 5.0))

def dog(p, x, y, s, yaw, pitch, L, rd, **kw):
    if cast_ready():
        return DC.dog(p, x, y, s, yaw, pitch, L, rd, **kw) or {}
    if not PREVIEW: raise RuntimeError("dog_cast.dog: Artist A's cast is not ready (CAST_READY = False)")
    return standin_dog(p, x, y, s, L)


# ====================================================================== the engine: states baked once, a ladder per frame
SPEC = {}
def shot_states(sid):
    sp = SPEC[sid]
    jobs = sp.get("jobs") or [(kw, {name: "full"}) for name, kw in sp["states"]]
    ref = sp.get("ref")
    if ref:
        jobs.sort(key=lambda j: 0 if list(j[1])[0] == ref else 1)
    return B.bake("s%s%s" % (sid, "pv" if PREVIEW and not cast_ready() else ""), sp["build"], jobs, median=sp.get("median", 34.0),
                  fixed=sp.get("fixed"), toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", True), deps=tuple(sp.get("deps", ())) + (farmer, dog), v=sp.get("v", 1),
                  neutral=sp.get("neutral", 0.0))

def ladder_state(st, f, ladder, first):
    """ladder: [(actor, target drawing, default frame, state name)] in story order; the last whose swap frame <= f is on"""
    cur = first
    for actor, target, dflt, name in ladder:
        if f >= swap_frame(st, actor, target, dflt): cur = name
    return cur

def run(sid, c, f, st):
    with fast_blur(): _run(sid, c, f, st)

def _run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    for a_ in sp.get("blinks", ()):
        if is_blink(st, a_, f) and "%s_bl_%s" % (name, a_) in S: name = "%s_bl_%s" % (name, a_); break
    live = sp.get("live")
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: B.put(c, S[name])
        if live: live(c, f, st)
    if sp.get("screen"): sp["screen"](c, f, st)

SHOTS = {}
def register(sid, build, states, pick=None, live=None, draw=None, drift=(0.0, -.35), blinks=(), **kw):
    """blinks: actors whose beats blinks (3 f) get their own baked state per drawing state (builder kwarg blink=actor), MOT-05 / MIN-04"""
    states = list(states) + [("%s_bl_%s" % (n, a_), dict(k_, blink=a_)) for a_ in blinks for n, k_ in states]
    SPEC[sid] = dict(build=build, states=states, live=live, blinks=tuple(blinks), **kw)
    if pick: SPEC[sid]["pick"] = pick
    if draw: SPEC[sid]["draw"] = draw
    DRIFT[str(sid)] = drift
    def fn(c, f, st, sid=sid): run(sid, c, f, st)
    fn.__name__ = "shot%s" % sid
    SHOTS[sid] = fn
    return fn

def L3(x, y, z): return D.norm3((x, y, z))


# ============================================================================================================================
# THE KITCHEN (20, 21) and THE LARDER (23): cast_B.Kitchen
# ============================================================================================================================
K_L = (.55, -.45, .7)          # the oil lamp behind his left shoulder (screen right), fill from the front
K_RD = (1, -.6, 0)

def _s20_build(look="bread", blink=None):
    back, front, fig = Plane(), Plane(), Plane(); fig.ink_k = 1.1
    def yard_dog(pl):
        # the plump dog lying by his empty bowl, far, face toward the door (A's figure)
        dog(pl, 245, 905, 95, -20, 8, (-.3, -.5, .7), (0, -1, 0), body="fed15", collar="strip", pose="lie", eyes="open", ears="normal")
        DC.bowl(pl, 320, 935, 40, el=.3, state="empty", L=(-.3, -.5, .7), rd=(0, -1))
    an = B.Kitchen().render("TABLE_HIGH", back, front, K_L, yard_fn=yard_dog, seed=1)
    hx, hy, r = 640, 640, 150
    spec = DC.HSPEC(eyes="half", mouth="flat", look=(-.1, .3), lid=.45) if look == "bread" else DC.HSPEC(eyes="open", mouth="o", look=(.55, -.5), lid=.1)
    brows = "worried" if look == "bread" else "up"
    if blink == "farmer": spec = dict(spec, eyes="closed")
    pitch = 14 if look == "bread" else -10; yaw = 24 if look == "bread" else 34
    bread = lambda p_, h_: B.bread_heel(p_, h_[0] + r * .1, h_[1] - r * .3, r * .62, K_L, ang=-25, rd=K_RD)
    fa = farmer(fig, hx, hy, r, yaw, pitch, spec, K_L, K_RD, scarf="torn", bottom=4.6, brows=brows,
                arms=[dict(sh="near", hand=(hx - 170, hy + 330), bend=.45, hr=r * .3, hold=bread), dict(sh="far", hand=(hx + 180, hy + 430), bend=-.35, hr=r * .3)])
    eye_light(fig, [fa.get("eye_l"), fa.get("eye_r")], r * .15, k=.5)
    B.face_fill(fig, hx, hy, r, k=.22)
    lx, ly = an["lamp"]
    occl = np.clip(fig.a, 0, 1)
    Lp = B.lit(core=[(lx, ly, 120, (1, .85, .6), .9)], glows=[(lx, ly, 520, (1, .62, .28), .55), (lx, ly, 180, (1, .8, .5), .5)],
               haze=[(0, 800, "#ff9a50", .05)], motes=dict(box=(lx - 320, ly - 200, lx + 200, ly + 600), n=34, seed=20, col="#ffd8a0", k=.5),
               bloom=(.78, .35, (1, .8, .55)), vig=.24)
    layers = [(back, dict(blur=1.6)), (fig, {}), (front, {})]
    return layers, Lp, occl, dict(back=back, fig=fig, front=front), [("fig", .7)]

def _s20_pick(st, f):
    return ladder_state(st, f, [("farmer", "look_up_tin", 2054, "look")], "bread")

def _s20_live(c, f, st):
    motes(c, f, (560, 150, 1060, 900), n=10, seed=20, col=(1, .82, .55), src=(880, 360))

register(20, _s20_build, [("bread", dict(look="bread")), ("look", dict(look="tin"))], pick=_s20_pick, live=_s20_live, blinks=("farmer",),
         median=30, fixed=(.04, 1.15), drift=(0.0, -.3))


# ---------------------------------------------------------------------- 21: the money tin upside down, the coin, the one-eye peer
def _s21_build(pose="tip", part="all"):
    back, front, fig, tinp = Plane(), Plane(), Plane(), Plane(); fig.ink_k = 1.1
    an = B.Kitchen().render("TABLE_LOW", back, front, (-.5, -.4, .7), seed=2)
    low = np.zeros((H, W), np.float32); low[1440:] = 1; low = cv2.GaussianBlur(low, (0, 0), 20)
    for pl_, sd in ((back, 211), (front, 212)):      # the dark apron and floor under the band keep their paint (flat gate)
        B.tex(pl_, low * pl_.a, k=.45, seed=sd, octaves=((6, 3, .45), (18, 9, .35), (50, 26, .2)))
    B.grain_lines(front, front.a * low, (0, 1450, W, H), 14, "#1a120c", seed=213, alpha=.35)
    L = (-.45, -.35, .75); rd = (-1, -.7, 0)      # the lamp behind him at the left of his head (screen left-up)
    hx, hy, r = 760, 720, 150
    if pose == "tip":
        spec = DC.HSPEC(eyes="open", mouth="flat", look=(-.4, -.6), lid=.2)
        tx, ty, tr = 460, 650, 140
        fa = farmer(fig, hx, hy, r, -26, -6, spec, L, rd, scarf="torn", bottom=4.4, brows="worried",
                    arms=[dict(sh="near", hand=(tx - tr * .9, ty + 10), bend=.3, hr=r * .3), dict(sh="far", hand=(tx + tr * .95, ty + 20), bend=-.3, hr=r * .3)])
        eye_light(fig, [fa.get("eye_l"), fa.get("eye_r")], r * .15, k=.5)
        tm = B.money_tin(tinp, tx, ty, tr, L, rd, upside=True, tilt=-6, below=.55)
        # its upturned base darkened to the rim tone so the tin reads as one big dark circle, not a lit pan (sheet v1, optional 5)
        cxa, cya = tx + (tr * .8 / 2) * math.sin(math.radians(-6)), ty - (tr * .8 / 2) * math.cos(math.radians(-6))
        tinp.multiply(ellipse(cxa, cya, tr * .93, tr * .34 * .9, rot=-6), (.34, .38, .36), alpha=.9, blur=3, clip=tm.full())
    else:
        # deadpan: the far eye shut, the near eye hidden behind the tin's rim (A's faces have no per-eye wink)
        spec = DC.HSPEC(eyes="closed", mouth="flat", look=(0, 0))
        tr = 120
        probe = farmer(Plane(), hx, hy, r, -18, 0, spec, L, rd, scarf="torn", bottom=4.4)
        el, er = probe.get("eye_l"), probe.get("eye_r")
        near = min((e for e in (el, er) if e is not None), key=lambda e: e[0])
        tx, ty = near[0] - tr * .55, near[1] + 4
        fa = farmer(fig, hx, hy, r, -18, 0, spec, L, rd, scarf="torn", bottom=4.4, brows="flat",
                    arms=[dict(sh="near", hand=(tx - tr * .2, ty + tr * .75), bend=.3, hr=r * .3, before_head=False),
                          dict(sh="far", hand=(tx + tr * .2, ty + tr * .85), bend=-.3, hr=r * .3, before_head=False)])
        B.money_tin(tinp, tx, ty, tr, L, rd, upside=False, tilt=78, show_inside=False)
    B.face_fill(fig, hx, hy, r, k=.22)
    lx, ly = an["lamp"]
    occl = np.clip(np.maximum(fig.a, tinp.a), 0, 1)
    Lp = B.lit(core=[(lx, ly, 110, (1, .85, .6), .9)], glows=[(lx, ly, 560, (1, .62, .28), .55), (lx, ly, 170, (1, .8, .5), .5)],
               haze=[(0, 900, "#ff9a50", .05)], bloom=(.78, .35, (1, .8, .55)), vig=.24)
    layers = [(back, dict(blur=1.8)), (tinp, {}), (fig, {}), (front, {})] if pose == "tip" else [(back, dict(blur=1.8)), (fig, {}), (tinp, {}), (front, {})]
    if part == "plate": layers = [(back, dict(blur=1.8)), (front, {})]
    return layers, Lp, occl, dict(back=back, fig=fig, front=front, tin=tinp), [("fig", .7)]

def _s21_pick(st, f):
    return ladder_state(st, f, [("farmer", "tin_peer_one_eye", 2180, "peer")], "tip")

COIN = {}
def _coin_sprite(k):
    if k in COIN: return COIN[k]
    p = Plane(); fl = .12 + .88 * k
    B.coin(p, 60, 60, 34, (-.4, -.5, .7), flat=min(1.0, max(.12, fl * .4 + .08)), ink=3)
    COIN[k] = DC.to_skia(p.straight(), p.a)
    return COIN[k]

def _s21_draw(c, f, st, S, name):
    B.put(c, S[name])
    # the coin: falls from the tin's mouth at the drop frame, bounces, rolls a wide circle on the table top, settles flat
    f_drop = swap_frame(st, "coin", "drop_roll", 2146)
    if name == "tip" or f < f_drop + 80:
        t = f - f_drop
        if t < 0:
            return
        x0, y0 = 520, 640
        if t < 14:
            u = t / 14.0; x, y = x0 - 6 * u, y0 + (1150 - y0) * u * u; flat = .9; ang = t * 40
        else:
            u = min(1.0, (t - 14) / 30.0); e = ease_out(u)
            ang0 = math.pi * .5; a = ang0 + e * math.pi * 1.6
            R = 150 * (1 - .35 * e)
            x = 520 + 60 + math.cos(a) * R; y = 1150 + math.sin(a) * R * .22
            flat = .25 + .1 * math.sin(u * 20) * (1 - u)
            if u >= 1: flat = .3
            ang = 0
        img = _coin_sprite(round(min(1, flat), 1))
        c.save(); c.translate(x, y); c.rotate(ang if t < 14 else 0); c.scale(1, 1 if t < 14 else .8)
        c.drawImage(img, -60, -60, B.LIN); c.restore()

register(21, _s21_build, [("tip", dict(pose="tip")), ("peer", dict(pose="peer"))], pick=_s21_pick, draw=_s21_draw,
         median=30, fixed=(.04, 1.15), drift=(0.25, 0.0))


# ---------------------------------------------------------------------- 22: the waiting set; the dog expectant; the farmer in the doorway, empty-handed
S22_L = (.45, -.45, .75); S22_RD = (1, -.5, 0)          # the house lamp beside the door: behind the dog, to the farmer's side
def _s22_build(tilt=0, blink=None):
    pl = yard(eye=(-.2, .6, 2.6), target=(.3, .85, 6.0), f=1150.0, tod="night_moon", door=1.0, lamp=1.0); back = img_plane(pl["img"])
    wet_ground(back, 1180, seed=22, k=.35)
    sp, fp, dp = Plane(), Plane(), Plane(); dp.ink_k = 1.1
    # far: the farmer standing in the lit doorway, empty ball hands; a front-side fill from the lamp so he is never a silhouette
    hx, hy, r = 827, 676, 50
    if not tilt:
        arms = [dict(sh="left", hand=(hx - 72, hy + 250), bend=.1, hr=r * .32), dict(sh="right", hand=(hx + 74, hy + 252), bend=-.1, hr=r * .32)]
        spec = DC.HSPEC(eyes="open", mouth="flat", look=(-.6, .35), lid=.3)
    else:          # hands open, turned out a little from his sides: nothing
        arms = [dict(sh="left", hand=(hx - 125, hy + 205), bend=.3, hr=r * .32), dict(sh="right", hand=(hx + 127, hy + 207), bend=-.3, hr=r * .32)]
        spec = DC.HSPEC(eyes="open", mouth="frown", look=(-.6, .4), lid=.2)
    if blink == "farmer": spec = dict(spec, eyes="closed")
    fa = farmer(fp, hx, hy, r, 12, 4, spec, S22_L, S22_RD, scarf="torn", bottom=7.0, brows="worried", arms=arms)
    B.face_fill(fp, hx, hy, r, col="#ffd9a8", k=.35)
    eye_light(fp, [fa.get("eye_l"), fa.get("eye_r")], r * .2, k=.6)
    # mid: the set on the crate (blue-check cloth, the bowl under the tin basin), waiting, rimmed gold from the lamp
    DC.crate(sp, 760, 990, 400, el=.28, L=S22_L, rd=S22_RD)       # the set in front of him cuts him at the waist: chest-up
    DC.cloth(sp, 760, 990, 400, el=.28, L=S22_L, rd=S22_RD)
    DC.basin(sp, 770, 972, 210, L=S22_L, rd=S22_RD)
    contact_from(back, sp.a, dy=10, blur=12, k=.7)
    # front: the plump dog sitting up, three-quarter profile to the right, face toward the house
    an = dog(dp, 330, 660, 118, -58, 2, S22_L, S22_RD, body="fed15", collar="strip", pose="sit", ears="perk" if tilt else "forward",
             eyes="closed" if blink == "dog" else "open", lid=.05, look=(.7, -.15), pips="raised" if tilt else "up", mouth="closed", tail="mid",
             head_yaw=(-14 if tilt else 0), head_pitch=(-10 if tilt else -4))
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 26)
    contact_from(back, dp.a, dy=12, blur=16, k=.75)
    lx, ly = pl["lamp_xy"]
    Lp = merge_L(pl["L"], glow=[(lx, ly, 420, (1, .72, .4), .45), (hx, hy + 120, 260, (1, .78, .45), .35)], vig=.24)
    return ([(back, dict(blur=2.0)), (fp, dict(blur=.9)), (sp, dict(blur=.5)), (dp, {})], Lp, np.maximum(np.maximum(fp.a, sp.a), dp.a),
            dict(back=back, farmer=fp, set=sp, dog=dp), [("dog", .8), ("farmer", .7), ("set", .6)])

def _s22_pick(st, f):
    return ladder_state(st, f, [("farmer", "doorway_hands_open", 2293, "b")], "a")

def _s22_live(c, f, st):
    motes(c, f, (640, 420, 1060, 1000), n=10, seed=22, col=(1, .85, .55))

register(22, _s22_build, [("a", dict(tilt=0)), ("b", dict(tilt=1))], pick=_s22_pick, live=_s22_live, median=30, drift=(.2, 0.0),
         blinks=("dog", "farmer"), deep=.02, neutral=1.0)


# ---------------------------------------------------------------------- 23: the larder corner, on one knee at the crock
def _s23_build(face="search"):
    back, front, fig, pr = Plane(), Plane(), Plane(), Plane(); fig.ink_k = 1.1
    L = (.45, -.55, .6); rd = (.8, -1, 0)
    an = B.Kitchen().render("LARDER_HIGH", back, front, L, seed=3)
    hx, hy, r = 560, 660, 150
    lift = .55 if face == "search" else .75
    B.crock(pr, 820, 1210, 330, L, rd, cover_lift=lift)
    spec = DC.HSPEC(eyes="open", mouth="flat", look=(.6, .35), lid=.25) if face == "search" else DC.HSPEC(eyes="open", mouth="smile", look=(.6, .3), lid=.2)
    fa = farmer(fig, hx, hy, r, 28, 22, spec, L, rd, scarf="torn", bottom=3.9, legs="kneel", ground=1330,
                brows="worried" if face == "search" else "soft",
                arms=[dict(sh="right", hand=(780, 900 - lift * 40), bend=-.4, hr=r * .3), dict(sh="left", hand=(470, 1080), bend=.35, hr=r * .3)])
    eye_light(fig, [fa.get("eye_l"), fa.get("eye_r")], r * .15, k=.5)
    B.face_fill(fig, hx, hy, r, col="#ffd8b0", k=.25)
    occl = np.clip(fig.a, 0, 1)
    mx, my = an["moon"]
    rays = dict(src=(mx, my), mask=(np.arange(H)[:, None] < 700) * np.ones((1, W), np.float32) * 0 + rast(poly([(820, 250), (880, 256), (880, 470), (820, 462)])).full(),
                k=.5, length=.9, tint=(.7, .8, 1.0))
    Lp = B.lit(glows=[(mx, my, 300, (.7, .8, 1.0), .5), (1100, 1650, 600, (1, .6, .3), .35)], rays=rays,
               haze=[(200, 1200, "#8aa0d0", .06)], motes=dict(box=(500, 300, 900, 1300), n=30, seed=23, col="#c8d8ff", k=.5),
               bloom=(.78, .3, (.8, .88, 1.0)), vig=.26)
    layers = [(back, dict(blur=1.4)), (pr, {}), (fig, {}), (front, dict(blur=3))]
    return layers, Lp, occl, dict(back=back, fig=fig, front=front, pr=pr), [("fig", .7)]

def _s23_pick(st, f):
    return ladder_state(st, f, [("farmer", "larder_hope_smile", 2388, "hope")], "search")

def _s23_live(c, f, st):
    motes(c, f, (500, 300, 900, 1300), n=12, seed=23, col=(.8, .86, 1.0), src=(850, 340))

register(23, _s23_build, [("search", dict(face="search")), ("hope", dict(face="hope"))], pick=_s23_pick, live=_s23_live,
         median=28, fixed=(.04, 1.1), toe=(.24, 1.7, .03), drift=(-0.2, -0.2))


# ============================================================================================================================
# shared place helpers (A's RainRoad and Farmyard, read only)
# ============================================================================================================================
def img_plane(img):
    p = Plane(); p.rgb[:] = np.clip(img, 0, 1)[..., :3]; p.a[:] = 1; return p

def road(name=None, eye=None, target=None, f=None, cy=960.0):
    R = DC.RainRoad()
    cam_ = R.cam(name, cy=cy) if eye is None else R.cam_at(eye, target, f=f, cy=cy)
    return R.render(cam_)

_GB = cv2.GaussianBlur
def _fast_gb(src, ksize, sigmaX, *a, **k):
    """a very wide Gaussian (a lamp wash seen from 1 m: sigma 600 px) done at a reduced size: the same soft result, minutes faster"""
    s_ = float(sigmaX)
    if ksize in ((0, 0), None) and s_ > 48 and not a and not k and src.ndim in (2, 3) and min(src.shape[:2]) > 16:
        q = max(2, int(s_ // 16)); h_, w_ = src.shape[:2]
        sm = cv2.resize(src, (max(1, w_ // q), max(1, h_ // q)), interpolation=cv2.INTER_AREA)
        sm = _GB(sm, (0, 0), s_ / q)
        return cv2.resize(sm, (w_, h_), interpolation=cv2.INTER_LINEAR).astype(src.dtype)
    return _GB(src, ksize, sigmaX, *a, **k)

@contextlib.contextmanager
def fast_blur():
    cv2.GaussianBlur = _fast_gb
    try: yield
    finally: cv2.GaussianBlur = _GB

def yard(name=None, tod="night_moon", eye=None, target=None, f=None, cy=960.0, **kw):
    Y = DC.Farmyard()
    cam_ = Y.cam(name, cy=cy) if eye is None else Y.cam_at(eye, target, f=f, cy=cy)
    with fast_blur():
        return Y.render(cam_, tod, **kw)

def merge_L(base, **extra):
    """the place's own light dict + mine"""
    L = dict(core=list(base.get("core", [])), glow=list(base.get("glow", [])), haze=list(base.get("haze", [])))
    for k, v in extra.items():
        if k in ("core", "glow", "haze"): L[k] += list(v)
        else: L[k] = v
    L.setdefault("bloom", (.8, .3, (1, .86, .66))); L.setdefault("vig", .18); L.setdefault("vig_col", (.06, .07, .1))
    return L

def eye_light(p, pts, r, col="#ffffff", k=.9):
    """a catchlight in each eye (crow lesson: an eye must read inside the black)"""
    for e in pts:
        if e is None: continue
        p.flat(ellipse(e[0] - r * .25, e[1] - r * .3, r * .22, r * .22), col, alpha=k)

def contact_from(back, a, dy=14, sx=1.0, blur=10, k=.7, col=(.2, .2, .26), y_min=None):
    """a contact shadow taken from the figure's own alpha (crow C lesson): a tight dark core and a wide soft pool, shifted down"""
    a = np.clip(a, 0, 1).astype(np.float32)
    if y_min is not None: a = a * (np.arange(H)[:, None] >= y_min)
    M = np.float32([[sx, 0, (1 - sx) * W / 2], [0, 1, dy]])
    sh = cv2.warpAffine(a, M, (W, H))
    core = cv2.GaussianBlur(sh, (0, 0), blur * .35); pool = cv2.GaussianBlur(sh, (0, 0), blur * 2.5)
    m = np.clip(core * .7 + pool * .6, 0, 1) * k
    back.rgb[:] = back.rgb * (1 - m[..., None] + m[..., None] * np.float32(col))

def reflect_into(back, p, y0=None, k=.38, blur=5, tint=(.62, .7, .86), ripple=6, seed=0):
    """the figure's reflection in wet asphalt / a puddle: flipped about its lowest line y0, blurred, cooled, rippled, painted into back"""
    a = np.clip(p.a, 0, 1)
    ys = np.nonzero(a.max(axis=1) > .5)[0]
    if not len(ys): return
    y0 = int(ys.max()) - 6 if y0 is None else int(y0)
    rgb = p.straight(); h = H
    yy = np.arange(h, dtype=np.float32)
    src_y = 2 * y0 - yy                      # row y reflects row 2*y0 - y
    rng = np.random.default_rng(seed)
    wob = cv2.resize(rng.uniform(-1, 1, (24, 6)).astype(np.float32), (W, h), interpolation=cv2.INTER_CUBIC) * ripple
    mx = (np.arange(W, dtype=np.float32)[None, :] + wob).astype(np.float32)
    my = np.repeat(src_y[:, None], W, axis=1).astype(np.float32)
    r_ = cv2.remap(rgb, mx, my, cv2.INTER_LINEAR, borderValue=0); a_ = cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderValue=0)
    a_ = a_ * (yy[:, None] > y0) * np.exp(-np.maximum(0, yy[:, None] - y0) / 380.0)
    r_ = cv2.GaussianBlur(r_, (0, 0), blur); a_ = cv2.GaussianBlur(a_, (0, 0), blur) * k
    r_ = r_ * np.float32(tint)
    back.rgb[:] = back.rgb * (1 - a_[..., None]) + r_ * a_[..., None]

def puddle(back, x, y, rx, ry, sky=(.55, .6, .7), k=.6, seed=0):
    """a puddle holding the pale sky: a lighter cool ellipse with a darker rim and soft edge"""
    rng = np.random.default_rng(seed)
    pts = [(x + math.cos(t) * rx * rng.uniform(.7, 1.1), y + math.sin(t) * ry * rng.uniform(.7, 1.1)) for t in np.linspace(0, 6.283, 10)[:-1]]
    shp = spline(pts, t=.8)
    back.add(shp, sky, alpha=k * .3, blur=4)
    back.multiply(shp, (.7, .72, .8), alpha=.25, blur=2)
    back.add(ellipse(x - rx * .25, y - ry * .15, rx * .45, ry * .2), (.85, .88, .95), alpha=k * .25, blur=8)

def wet_ground(back, y0, seed=0, k=.4, streaks=(), sheen=(.8, .86, 1.0), y1=H):
    """the wet asphalt / sodden verge below y0: broad paint variation (patches cross the flat gate's bins), soft vertical sheen streaks
    under the lights (x, width, alpha) and a few darker water-filled cracks. Never grain."""
    m = np.zeros((H, W), np.float32); m[y0:y1] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)
    B.tex(back, m, k=k, seed=seed, octaves=((9, 5, .45), (26, 14, .35), (70, 40, .2)), tint=(.96, 1.0, 1.06))
    rng = np.random.default_rng(seed)
    for (x, w, a) in streaks:
        pts = [(x + rng.uniform(-w * .3, w * .3), y0 + (y1 - y0) * t) for t in np.linspace(0, 1, 6)]
        for i in range(len(pts) - 1):
            (xa, ya), (xb, yb) = pts[i], pts[i + 1]
            back.add(poly([(xa - w / 2, ya), (xa + w / 2, ya), (xb + w / 2, yb), (xb - w / 2, yb)]), sheen, alpha=a * rng.uniform(.6, 1), blur=w * .6)
    for _ in range(7):
        x = rng.uniform(40, W - 40); y = rng.uniform(y0 + 40, y1 - 20); L_ = rng.uniform(120, 340); ang = rng.uniform(-.4, .4)
        pts = [(x + L_ * t * math.cos(ang) + rng.uniform(-8, 8), y + L_ * t * math.sin(ang) + rng.uniform(-6, 6)) for t in np.linspace(0, 1, 5)]
        wd = rng.uniform(2, 4); back.stroke(pts, wd, wd * .6, "#10131c", alpha=.35)

def grass_front(y0, seed=0, col="#1f3a26", tip="#4e7a4a", n=70, lean=.15, wet=True):
    """a foreground bank of tall wet verge grass rising from the frame bottom to about y0: a dark mass with a ragged top, then single
    blades over it, lighter at the tips (rim from the road light). Returns a Plane."""
    g = Plane(); g.ink_k = .8; rng = np.random.default_rng(seed)
    top = [(-40, H + 40)] + [(x, y0 + 90 + rng.uniform(-50, 50)) for x in np.linspace(-40, W + 40, 14)] + [(W + 40, H + 40)]
    g.flat(poly(top), col); g.grad(poly(top), [(0, mix(col, tip, .35)), (1, col)], (W / 2, y0), (W / 2, y0 + 400), alpha=.7); B.tex(g, g.a, k=.3, seed=seed)
    for i in range(n):
        x = rng.uniform(-30, W + 30); hgt = rng.uniform(.45, 1.0) * (H - y0); b = x + rng.uniform(-1, 1) * hgt * lean
        pts = [(x, H + 20), (x + (b - x) * .4, H - hgt * .5), (b, H - hgt)]
        w0 = rng.uniform(10, 22)
        g.stroke(pts, w0, 1.5, mix(col, tip, rng.uniform(0, .5)))
        g.stroke(pts[1:], w0 * .25, 1, tip, alpha=.6)
        if wet and rng.random() < .3: g.flat(ellipse(b, H - hgt + 6, 4, 5), "#cfe0ff", alpha=.8)
    return g

def boards(back, y0, y1=H + 40, vp=(540, -1100), n=9, col="#6a4c34", seam="#22160f", seed=0, wet=0.0, x_span=(-500, 1580)):
    """painted step / deck boards seen from above: planks converging on a vanishing point above the frame, each plank its own tone,
    grain strokes along it, a cross joint or two, nail heads; wet adds a cool sheen down the middle of the planks"""
    rng = np.random.default_rng(seed)
    xs = np.linspace(x_span[0], x_span[1], n + 1)
    def at(x_b, y):   # the board line through (x_b, y1) toward vp, at height y
        t = (y - y1) / (vp[1] - y1); return x_b + (vp[0] - x_b) * t
    for i in range(n):
        xa, xb = xs[i], xs[i + 1]
        q = [(at(xa, y0), y0), (at(xb, y0), y0), (xb, y1), (xa, y1)]
        c_ = mix(col, "#3a2a20", rng.uniform(0, .45)); c_ = mix(c_, "#8a6a4a", rng.uniform(0, .25))
        back.flat(poly(q), c_)
        m = rast(poly(q)).full()
        B.tex(back, m, k=.22, seed=seed + i, octaves=((4, 1, .5), (16, 3, .3), (50, 8, .2)))
        for g in range(7):        # grain along the plank
            u = rng.uniform(.1, .9); ya = rng.uniform(y0, y1 - 200); yb = min(y1, ya + rng.uniform(200, 700))
            pa = (at(xa + (xb - xa) * u, ya), ya); pb = (at(xa + (xb - xa) * u, yb), yb)
            back.stroke([pa, ((pa[0] + pb[0]) / 2 + rng.uniform(-6, 6), (ya + yb) / 2), pb], 2.5, 1.0, mix(c_, seam, .5), alpha=.35, clip=m)
        for _ in range(rng.integers(0, 2)):   # a cross joint
            yj = rng.uniform(y0 + 100, y1 - 100)
            back.stroke([(at(xa, yj), yj), (at(xb, yj), yj + rng.uniform(-4, 4))], 4, 4, seam, alpha=.8)
        for yn in (rng.uniform(y0, y1), rng.uniform(y0, y1)):
            back.flat(ellipse(at(xa + (xb - xa) * .5, yn), yn, 4, 3), "#1a1410", alpha=.7)
        if wet:
            mid = [(at((xa + xb) / 2, y), y) for y in np.linspace(y0, y1, 5)]
            back.stroke(mid, (xb - xa) * .22, (xb - xa) * .1, "#a8b8d8", alpha=.12 * wet, blur=10, clip=m)
    for i in range(n + 1):        # the dark gaps between planks
        back.stroke([(at(xs[i], y0), y0), (xs[i], y1)], 3.0, 9.0, seam, alpha=.9)

def rim_from(p, rd, col, width=10, k=.8):
    D.silhouette_rim(p, rd[:2], col, width=width, k=k)

RAIN_LIVE = dict(alpha=.9)
def road_live(spots=(), drops_at=(), box=None, alpha=1.0, splash_box=(0, 1450, 1080, 1920)):
    def live(c, f, st):
        if splash_box: B.splashes(c, f, splash_box, n=26, seed=int(st.get("id", 0)))
        if spots: B.rings(c, f, spots, period=42, alpha=.7, seed=int(st.get("id", 0)))
        if drops_at: B.drops(c, f, drops_at, seed=3)
        B.rain(c, f, alpha=alpha, box=box)
    return live

R_COOL = (.78, .86, 1.0)


# ---------------------------------------------------------------------- 7: the same close as 2, now on the road
S7_L = (.25, -.55, .75); S7_RD = (.2, -1, 0)
def _s7_build(eye="half"):
    pl = road("ROAD_LOW")
    back = img_plane(pl["img"]); dp = Plane(); dp.ink_k = 1.1
    # (critic CHAR-01) the cast's thin_wet body side-on: pointed muzzle, ribs, thin legs; the head sunk low over the paws
    an = dog(dp, 560, 660, 180, -75, 10, S7_L, S7_RD, body="thin_wet", collar="none", pose="lie", ears="plastered",
             eyes="half" if eye == "half" else "open", lid=.55 if eye == "half" else .3, pips="up", mouth="closed", tail="tucked", head_pitch=28)
    B.wet_sheen(dp, S7_L, k=.45, seed=7)
    for (px_, py_, rx_, ry_) in ((200, 1500, 230, 50), (800, 1600, 260, 60), (430, 1760, 300, 70)):
        puddle(back, px_, py_, rx_, ry_, seed=px_)
    reflect_into(back, dp, k=.4)
    contact_from(back, dp.a, dy=10, blur=12, k=.75, y_min=900)
    if eye == "open": eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 30)
    occl = np.maximum(dp.a, 0)
    Lp = merge_L(pl["L"], glow=[(pl["pts"]["brk"][0], pl["pts"]["brk"][1], 420, (.95, .92, .86), .3)], vig=.22)
    return [(back, dict(blur=2.2)), (dp, {})], Lp, occl, dict(back=back, dog=dp), [("dog", .8)]

def _s7_pick(st, f):
    return ladder_state(st, f, [("dog", "thin_wet_head_eye_open", 746, "open")], "half")

register(7, _s7_build, [("half", dict(eye="half")), ("open", dict(eye="open"))], pick=_s7_pick,
         live=road_live(spots=[(200, 1500, 90), (820, 1580, 120), (420, 1720, 140), (960, 1820, 110)]), median=32, drift=(0.0, -.25))


# ---------------------------------------------------------------------- 8: extreme close from above, one half-shut eye
S8_L = (.3, -.6, .7); S8_RD = (.3, -1, 0)
def _s8_build():
    pl = road("ROAD_HIGH_ECU"); back = img_plane(pl["img"])
    back.multiply(box_(-20, 1150, W + 20, H + 20), (.55, .58, .68), alpha=.8, blur=60)       # dark wet asphalt in the band (red DYING)
    wet_ground(back, 1050, seed=8, k=.55, streaks=[(760, 90, .12), (300, 60, .08)])
    for (px_, py_, rx_, ry_) in ((260, 330, 220, 70), (840, 260, 200, 60)):
        puddle(back, px_, py_, rx_, ry_, sky=(.75, .78, .85), k=.8, seed=px_)
    dp = Plane(); dp.ink_k = 1.2
    an = dog(dp, 500, 500, 240, -60, 30, S8_L, S8_RD, body="thin_wet", collar="none", pose="lie", ears="plastered", eyes="half", lid=.55,
             pips="up", mouth="closed", tail="tucked", head_pitch=30)
    B.wet_sheen(dp, S8_L, k=.55, seed=8)
    r_ = np.random.default_rng(8)
    for _ in range(40):          # rain beads sitting on the black fur
        ys, xs = np.nonzero(dp.a[::8, ::8] > .9)
        if not len(xs): break
        i = r_.integers(len(xs)); x_, y_ = xs[i] * 8, ys[i] * 8; rr = r_.uniform(5, 11)
        dp.flat(ellipse(x_, y_, rr, rr * 1.1), "#9aa8c0", alpha=.55); dp.flat(ellipse(x_ - rr * .3, y_ - rr * .35, rr * .3, rr * .3), "#ffffff", alpha=.9)
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 34, k=.6)
    contact_from(back, dp.a, dy=8, blur=14, k=.8)
    Lp = merge_L(pl["L"], glow=[(540, 80, 520, (.85, .9, 1.0), .22)], vig=.3)
    return [(back, dict(blur=2.5)), (dp, {})], Lp, dp.a, dict(back=back, dog=dp), [("dog", .8)]

register(8, _s8_build, [("a", {})], live=road_live(spots=[(260, 330, 120), (840, 260, 100)], drops_at=[(860, 610)], splash_box=None, alpha=.55),
         median=28, drift=(0.0, .2))


# ---------------------------------------------------------------------- 9: top-down over the verge, curled on his side
S9_L = (.2, -.7, .7); S9_RD = (0, -1, 0)
def _s9_build(shiver=0):
    pl = road("VERGE_TOP"); back = img_plane(pl["img"])
    # the asphalt's white edge line running diagonally (no text, no markings), worn
    edge = poly([(-40, 1180), (1120, 760), (1120, 790), (-40, 1212)])
    back.flat(edge, "#c8ccd0", alpha=.55); B.tex(back, rast(edge).full(), k=.35, seed=9)
    puddle(back, 700, 1180, 220, 90, sky=(.7, .74, .82), k=.8, seed=19)
    dp = Plane(); dp.ink_k = 1.1
    an = dog(dp, 620, 680, 150, -90, 55, S9_L, S9_RD, body="thin_wet", collar="none", pose="side", at="chest", ears="plastered", eyes="half",
             lid=.5, pips="up", tail="tucked", shiver=shiver, roll=-60)
    B.wet_sheen(dp, S9_L, k=.5, seed=9 + shiver)
    contact_from(back, dp.a, dy=12, blur=12, k=.75)
    Lp = merge_L(pl["L"], vig=.24)
    return [(back, dict(blur=1.6)), (dp, {})], Lp, dp.a, dict(back=back, dog=dp), [("dog", .8)]

def _s9_pick(st, f):
    f0 = swap_frame(st, "dog", "thin_wet_side_top_a", 940)
    if f < 940 and f < f0: return "a"
    return "b" if ((f - 940) // 4) % 2 else "a"

register(9, _s9_build, [("a", dict(shiver=0)), ("b", dict(shiver=1))], pick=_s9_pick,
         live=road_live(spots=[(700, 1180, 120), (640, 1230, 80)], splash_box=(0, 300, 1080, 1700), alpha=.45), median=30, drift=(0.0, -.2))


# ---------------------------------------------------------------------- 10: over the farmer's shoulder, the dog on the verge ahead
S10_L = (-.35, -.5, .75); S10_RD = (-1, -.4, 0)
def _s10_build(turn=0):
    pl = road("ROAD_OTS"); back = img_plane(pl["img"]); dp, fp = Plane(), Plane(); fp.ink_k = 1.15
    an = dog(dp, 380, 900, 48, 20, 20, S10_L, S10_RD, body="thin_wet", collar="none", pose="chin", ears="plastered", eyes="half", lid=.4, pips="up")
    contact_from(back, dp.a, dy=6, blur=6, k=.7)
    yaw = -84 if turn == 0 else -55
    hx, hy, r = 820, 760, 240
    wet_ground(back, 1150, seed=10, k=.5, streaks=[(520, 70, .1), (200, 50, .07)])
    spec = DC.HSPEC(eyes="open", mouth="flat" if turn == 0 else "frown", look=(-.6, .25), lid=.2)
    fa = farmer(fp, hx, hy, r, yaw, 8, spec, S10_L, S10_RD, scarf="whole", bottom=5.2, wet=1.0, brows="worried", hunch=.15)
    B.face_fill(fp, hx, hy, r, k=.22)
    eye_light(fp, [fa.get("eye_l"), fa.get("eye_r")], r * .18, k=.5)
    drops_ = []
    Lp = merge_L(pl["L"], vig=.2)
    return [(back, dict(blur=1.8)), (dp, dict(blur=.8)), (fp, {})], Lp, np.maximum(dp.a, fp.a), dict(back=back, dog=dp, farmer=fp), [("dog", .8), ("farmer", .7)]

def _s10_pick(st, f):
    return ladder_state(st, f, [("farmer", "ots_profile_worried", 1041, "b")], "a")

register(10, _s10_build, [("a", dict(turn=0)), ("b", dict(turn=1))], pick=_s10_pick,
         live=road_live(spots=[(300, 1550, 110), (640, 1700, 130)], drops_at=[(760, 470)]), median=32, drift=(-.25, 0.0), deep=.015)


# ---------------------------------------------------------------------- 11: low at the verge, lifting the dog wrapped in the scarf
S11_L = (-.3, -.5, .8); S11_RD = (.4, -1, 0)
HB = {}      # (shot, state) -> full-frame alpha of the hands / bundle / meat only: the caption-band test (lead PAT, sheet v1)

def _s11_parts(fp, wet=1.0):
    hx, hy, r = 640, 600, 190
    fa = farmer(fp, hx, hy, r, 22, 14, DC.HSPEC(eyes="open", mouth="flat", look=(-.5, .6), lid=.3), S11_L, S11_RD, scarf="wrap_dog",
                bottom=5.6, wet=wet, brows="worried", hunch=.2,
                arms=[dict(sh="near", hand=(370, 1130), bend=.35, hr=r * .3, front=False), dict(sh="far", hand=(820, 1130), bend=-.3, hr=r * .3, front=False)])
    hb = Plane()       # the bundle and the hands lifted so their lowest point clears the caption band at the largest drift scale
    DC.scarf_bundle(hb, 590, 960, 290, 215, S11_L, S11_RD, wet=wet, ang=-12, opening=(480, 845, 130, 115))
    dq = Plane()
    an = dog(dq, 475, 830, 85, -22, 6, S11_L, S11_RD, body="thin_wet", collar="none", pose="sit", ears="plastered", eyes="half", lid=.45, pips="up")
    clipm = rast(ellipse(480, 845, 160, 155)).full()
    dq.rgb *= clipm[..., None]; dq.a *= clipm
    DC.over(hb, dq)
    for x_ in (370, 820): DC.ball(hb, x_, 1130, r * .3, S11_L, S11_RD)
    HB[(11, "a")] = hb.a.copy()
    DC.over(fp, hb)
    B.face_fill(fp, hx, hy, r, k=.22)
    eye_light(fp, [fa.get("eye_l"), fa.get("eye_r")], r * .16, k=.5)
    eye_light(fp, [an.get("eye_l"), an.get("eye_r")], 10, k=.6)
    return fa, an

def _s11_build():
    pl = road("VERGE_LOW"); back = img_plane(pl["img"]); fp = Plane(); fp.ink_k = 1.1
    fa, an = _s11_parts(fp)
    B.wet_sheen(fp, S11_L, k=.3, seed=11)
    gr = grass_front(1280, seed=11)
    Lp = merge_L(pl["L"], glow=[(560, 300, 500, (.95, .93, .88), .3)], vig=.22)
    return [(back, dict(blur=3.0)), (fp, {}), (gr, dict(blur=1.2))], Lp, np.maximum(fp.a, gr.a), dict(back=back, farmer=fp, grass=gr), [("farmer", .75)]

register(11, _s11_build, [("a", {})], live=road_live(spots=[(160, 1700, 110), (900, 1800, 130)], drops_at=[(660, 420)]), median=34, drift=(0.0, -.3), deep=.025)


# ---------------------------------------------------------------------- 12: the profile track home, the lit window far ahead
S12_L = (.6, -.3, .7); S12_RD = (1, -.2, 0)
def _s12_build(step=0):
    pl = road(eye=(-3.0, 1.0, 4.0), target=(10.0, 1.2, 40.0), f=900.0); back = img_plane(pl["img"]); fp = Plane(); fp.ink_k = 1.1
    wet_ground(back, 1250, seed=12, k=.45, streaks=[(860, 70, .1)])
    win = pl["pts"]["window"]
    bob = -8 if step else 6; hx, hy, r = 470, 600 + bob, 215
    hold = [dict(sh="far", hand=(820, 1060 + bob), bend=-.3, hr=r * .3, front=False), dict(sh="near", hand=(640, 1120 + bob), bend=.3, hr=r * .3, front=False)]
    fa = farmer(fp, hx, hy, r, 78, 2, DC.HSPEC(eyes="open", mouth="flat", look=(.6, 0), lid=.25), S12_L, S12_RD, scarf="wrap_dog", bottom=6.8,
                wet=1.0, brows="hard", lean=.14, arms=hold)
    hb = Plane()
    DC.scarf_bundle(hb, 720, 945 + bob, 290, 235, S12_L, S12_RD, wet=1.0, ang=8, opening=(680, 830 + bob, 125, 115))
    dq = Plane()
    an = dog(dq, 680, 818 + bob, 88, -30, 4, S12_L, S12_RD, body="thin_wet", collar="none", pose="sit", ears="plastered", eyes="open", lid=.25, pips="flat")
    clipm = rast(ellipse(680, 830 + bob, 160, 150)).full(); dq.rgb *= clipm[..., None]; dq.a *= clipm
    eye_light(dq, [an.get("eye_l"), an.get("eye_r")], 9, k=.7)
    DC.over(hb, dq)
    for d_ in hold: DC.ball(hb, d_["hand"][0], d_["hand"][1], r * .3, S12_L, S12_RD)
    HB[(12, "b" if step else "a")] = hb.a.copy()
    DC.over(fp, hb)
    B.face_fill(fp, hx, hy, r, k=.18)
    eye_light(fp, [fa.get("eye_l"), fa.get("eye_r")], r * .15, k=.5)
    gr = grass_front(1270, seed=12, n=140)          # the wet verge grass passing close in front: cuts him at the waist
    Lp = merge_L(pl["L"], glow=[(win[0], win[1], 260, (1, .7, .35), .45), (win[0], win[1], 60, (1, .85, .6), .7)], vig=.2)
    return [(back, dict(blur=2.4)), (fp, {}), (gr, dict(blur=4.0))], Lp, np.maximum(fp.a, gr.a), dict(back=back, farmer=fp, grass=gr), [("farmer", .75)]

def _s12_pick(st, f):
    return "b" if ((f - 1192) // 12) % 2 else "a"

register(12, _s12_build, [("a", dict(step=0)), ("b", dict(step=1))], pick=_s12_pick,
         live=road_live(splash_box=(0, 1500, 1080, 1920)), median=32, drift=(.6, 0.0), deep=.005, neutral=1.0)


# ---------------------------------------------------------------------- 13: high at the doorstep, the first bowl of bread by lamplight
S13_L = (-.2, -.7, .6); S13_RD = (0, -1, 0)
def _s13_build(eat=0, blink=None):
    back = Plane(); back.flat(box_(-10, -10, W + 10, H + 10), "#141820")
    # beyond the step's edge: the dark wet yard far below, a little mud texture and the lamp's spill on it
    back.grad(box_(-10, -10, W + 10, 400), [(0, "#0e1220"), (1, "#242a36")], (540, 0), (540, 400))
    B.tex(back, rast(box_(-10, -10, W + 10, 400)).full(), k=.35, seed=131)
    back.add(ellipse(560, 330, 420, 90), (1, .7, .4), alpha=.25, blur=40)
    boards(back, 380, vp=(540, -1300), n=8, seed=13, wet=.6)
    back.flat(box_(-10, 372, W + 10, 392), "#3a2a20"); back.stroke([(-10, 392), (W + 10, 390)], 4, 4, "#1a120c")     # the step's edge
    B.light_paint(back, back.a, 520, 820, 760, "#ffb070", k=.55)                              # the lamp's warm pool on the boards
    dp, bp, hp = Plane(), Plane(), Plane(); dp.ink_k = 1.1
    # the head turned three-quarter to us at the bowl rim (sheet v1: every shot has a face): one eye and the snout show, ears down
    an = dog(dp, 430, 690, 205, -60, 30, S13_L, S13_RD, body="thin_wet", collar="none", pose="lie", ears="plastered",
             eyes="closed" if blink == "dog" else "open", lid=.28 if not eat else .36, look=(.5, .45), pips="up",
             mouth="closed" if not eat else "eat", head_pitch=24 if not eat else 34, tail="tucked")
    B.wet_sheen(dp, S13_L, k=.4, seed=13)
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 30, k=.9)
    contact_from(back, dp.a, dy=12, blur=14, k=.75)
    DC.bowl(bp, 730, 1000, 300, el=.45, state="bread", L=S13_L, rd=S13_RD)
    contact_from(back, bp.a, dy=10, blur=10, k=.75)
    # the farmer: his right hand from the right edge resting on the rim; his knee in patched trousers and the wet scarf soft at the edge
    kn = spline([(1180, 1060), (1010, 1130), (950, 1350), (970, 1640), (1180, 1760)], t=.7)
    form(hp, kn, DC.FARM["trousers"], light=S13_L, shade="#24221e", core=.05, ink=10, R=120, rim=DC.RIM, rim_dir=(-.6, -1), rim_px=10)
    B.tex(hp, rast(kn).full(), k=.25, seed=133)
    hp.stroke([(1030, 1180), (1000, 1380), (1015, 1600)], 5, 2, "#1c1a16", alpha=.7, clip=rast(kn).full())     # the trouser crease
    DC.scarf_shoulder(hp, 1150, 860, 150, -60, S13_L, S13_RD, state="whole", wet=1.0)
    DC.sleeve(hp, (1180, 770), (900, 945), S13_L, S13_RD, 44, bend=-.12, roll=.55)
    Lp = B.lit(glows=[(540, 60, 620, (1, .7, .35), .45), (560, 880, 520, (1, .72, .42), .25)], haze=[(0, 420, "#ffb070", .05)],
               bloom=(.8, .3, (1, .86, .66)), vig=.24)
    return ([(back, dict(blur=1.2)), (dp, {}), (bp, {}), (hp, dict(blur=2.4))], Lp, np.maximum(dp.a, bp.a),
            dict(back=back, dog=dp, bowl=bp, hand=hp), [("dog", .8), ("hand", .6)])

def _s13_pick(st, f):
    return ladder_state(st, f, [("dog", "thin_wet_eat_lying", 1279, "eat")], "a")

def _s13_live(c, f, st):
    B.rain(c, f, box=(0, 0, 1080, 420), alpha=.9, lit=(540, 120, 500, (1, .75, .4)))     # the rain curtain off the eave, lit gold
    B.drops(c, f, [(120, 400), (380, 410), (700, 405), (960, 398)], period=36, fall=180, col=(1, .9, .7))

register(13, _s13_build, [("a", dict(eat=0)), ("eat", dict(eat=1))], pick=_s13_pick, live=_s13_live, median=30, drift=(0.0, .25),
         blinks=("dog",))


# ---------------------------------------------------------------------- 14: under the eave, tying the torn strip as a collar
S14_L = (-.1, -.6, .75); S14_RD = (0, -1, 0)
def _s14_build(after=0):
    pl = yard(eye=(.7, .75, 3.55), target=(1.15, 1.9, 6.0), f=1100.0, tod="rain_night", door=.5); back = img_plane(pl["img"])
    fp, dp, kp = Plane(), Plane(), Plane(); fp.ink_k = 1.1; dp.ink_k = 1.15
    hx, hy, r = 730, 520, 150
    if not after:      # leaning down, elbows low by his knee, the forearms up to the knot under the dog's chin, OVER the dog
        spec = DC.HSPEC(eyes="open", mouth="smile", look=(-.5, .6), lid=.35); brows = "soft"
        arms = []
    else:              # the kind smile, hands away to his knee
        spec = DC.HSPEC(eyes="happy", mouth="smile", lid=.2); brows = "soft"
        arms = [dict(sh="near", hand=(800, 1600), bend=.25, hr=r * .3), dict(sh="far", hand=(960, 1640), bend=-.2, hr=r * .3)]
    # the dog first (he is behind the farmer's hands, in front of his body)
    an = dog(dp, 350, 800, 215, -30, -6, S14_L, S14_RD, body="thin_wet", collar="strip", pose="sit", ears="perk" if after else "plastered",
             eyes="open", lid=.1, look=(.55, -.7), pips="raised", head_pitch=-16, tail="mid")
    B.wet_sheen(dp, S14_L, k=.3, seed=14)
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 30)
    fa = farmer(fp, hx, hy, r, -28, 26 if not after else 18, spec, S14_L, S14_RD, scarf="torn", bottom=6.0, wet=.8, brows=brows,
                lean=.12, hunch=.35, arms=arms)
    B.face_fill(fp, hx, hy, r, k=.24)
    eye_light(fp, [fa.get("eye_l"), fa.get("eye_r")], r * .15, k=.5)
    if not after:      # his hands at the two sides of the dog's neck, knotting the strip (y ~1000-1100, above the band); arms behind the dog
        hq = Plane(); yk = 1040
        row = np.nonzero(an["mask"][yk] > .5)[0]
        xl, xr = (int(row.min()), int(row.max())) if len(row) else (180, 560)
        for (sh_, el, hd) in ((fa["left"], (600, 1000), (xl + 10, yk + 30)), (fa["right"], (800, 1060), (xr - 10, yk))):
            DC.sleeve(fp, sh_, el, S14_L, S14_RD, 2, bend=.05, roll=None, cuff=False)        # the upper arm down his front to the elbow
            DC.sleeve(fp, el, hd, S14_L, S14_RD, r * .3, bend=.05, roll=.08)                  # the bare forearm in under the dog's chin
            DC.ball(hq, hd[0], hd[1], r * .3, S14_L, S14_RD)
        DC.over(dp, hq)
    # his knee, near and soft at the lower right: it cuts his body so he is chest-up, not a tube
    # (sheet v1) only the edge of it, entering from the right frame edge (< 15 % of the width), with a lamp rim and a trouser crease
    kn = spline([(1200, 1200), (1010, 1250), (935, 1430), (945, 1700), (1030, 1960), (1200, 1960)], t=.7)
    form(kp, kn, DC.FARM["trousers"], light=S14_L, shade="#24221e", core=.05, ink=10, R=120, rim=DC.RIM, rim_dir=(-1, -.6), rim_px=10)
    B.tex(kp, rast(kn).full(), k=.25, seed=141)
    kp.stroke([(1000, 1290), (975, 1460), (990, 1680)], 5, 2, "#1c1a16", alpha=.7, clip=rast(kn).full())
    Lp = merge_L(pl["L"], glow=[(600, 250, 420, (1, .7, .35), .45)], vig=.22)
    layers = [(back, dict(blur=2.6)), (fp, {}), (dp, {}), (kp, dict(blur=3.0))]
    return layers, Lp, np.maximum(np.maximum(fp.a, dp.a), kp.a), dict(back=back, farmer=fp, dog=dp, knee=kp), [("dog", .8), ("farmer", .7)]

def _s14_pick(st, f):
    return ladder_state(st, f, [("dog", "thin_collar_ears_lift", 1381, "b")], "a")

def _s14_live(c, f, st):
    B.rain(c, f, box=(0, 0, 1080, 430), alpha=.8, lit=(600, 250, 460, (1, .75, .4)))

register(14, _s14_build, [("a", dict(after=0)), ("b", dict(after=1))], pick=_s14_pick, live=_s14_live, median=32, drift=(0.0, -.25))


# ---------------------------------------------------------------------- 15: the parcel opening on his knee; the dog's face at the mesh
S15_L = (-.4, -.6, .7); S15_RD = (-.6, -1, 0)
def parcel(p, x, y, w, L, rd=None, open_=1.0):
    """a plain brown paper parcel (no print) opened on a knee: the square of paper with its four flaps folded back (each flap's paler
    underside up, creased), the raw red meat strip lying on it"""
    h = w * .55; rng = np.random.default_rng(15)
    c = [(x - w * .30, y - h * .34), (x + w * .32, y - h * .30), (x + w * .30, y + h * .36), (x - w * .32, y + h * .32)]
    flaps = []
    for i in range(4):
        a_, b_ = c[i], c[(i + 1) % 4]; mx, my = (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2
        nx, ny = mx - x, my - y; nl = math.hypot(nx, ny); nx, ny = nx / nl, ny / nl
        tip = (mx + nx * w * .26 + rng.uniform(-12, 12), my + ny * h * .45 + rng.uniform(-8, 8))
        flaps.append([a_, tip, b_])
    for fl in flaps:      # the folded-back flaps: the paper's paler underside, a crease line along the fold
        form(p, poly(fl), "#d8b384", light=L, shade="#9a7650", core=-.2, grad=.6, ink=6, R=w * .1, rim=DC.RIM if rd else None, rim_dir=rd)
        p.stroke([fl[0], ((fl[0][0] + fl[1][0]) / 2 + 6, (fl[0][1] + fl[1][1]) / 2), fl[1]], 2, 1, "#8a6644", alpha=.5)
    m = form(p, poly(c), "#c08c58", light=L, shade="#7a5634", core=-.25, grad=.5, ink=7, R=w * .12, rim=DC.RIM if rd else None, rim_dir=rd)
    for i in range(5):    # creases in the paper
        a_ = rng.uniform(0, math.pi)
        p.stroke([(x + math.cos(a_) * w * .26, y + math.sin(a_) * h * .3), (x - math.cos(a_) * w * .2, y - math.sin(a_) * h * .25)], 2.5, 1.0, "#7a5634", alpha=.35, clip=m.full())
    p.multiply(ellipse(x, y + h * .05, w * .22, h * .22), (.8, .64, .52), alpha=.5, blur=14, clip=m.full())     # the meat's damp patch
    DC.meat_strip(p, x, y, w * .62, ang=-14, L=L, rd=rd)
    return m

def _s15_build(ears=0, blink=None):
    pl = yard(eye=(1.6, 1.45, 4.9), target=(.6, .55, 2.2), f=1000.0, tod="day_gold"); back = img_plane(pl["img"])
    boards(back, 760, vp=(540, -900), n=7, seed=15, col="#7a5a3a")
    B.light_paint(back, back.a, 300, 900, 700, "#ffc080", k=.35)
    dp, mp, kn = Plane(), Plane(), Plane(); dp.ink_k = 1.05
    # (critic CONT-01) the chin lifted so the strip collar tied in 14 shows at the neck, drawn IN FRONT of the mesh
    an = dog(dp, 540, 430, 150, 10, -4, S15_L, S15_RD, body="recovering", collar="strip", pose="sit", ears="perk" if ears else "normal",
             eyes="closed" if blink == "dog" else ("wide" if ears else "open"), look=(0, .6), pips="raised" if ears else "flat",
             mouth="pant" if ears else "closed", tail="up", head_pitch=-18)
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 26)
    # (CONT-01) the cast puts the strip behind the lifted chin, so the band shows here: drawn round the neck just under
    # the chin, the same red-check strip as shot 14, ~32 px deep, the knot and two frayed ends on his left
    chy = int((an.get("chin") or (540, 500))[1]) + 14
    row = np.nonzero(an["mask"][min(chy + 16, H - 1)] > .5)[0]
    if len(row):
        nl, nr = row[0] + 6, row[-1] - 6
        if nr - nl > 340: nl, nr = 540 - 170, 540 + 170
        mid = (nl + nr) / 2
        pts = [(nl + (nr - nl) * t, chy + 8 + 22 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 24)]
        band = D.taper_poly(pts, 38, 38, taper=(.05, .05), n=60)
        DC.cloth_form(dp, band, S15_L, S15_RD, (mid, chy + 20), 20, 15, ink=5, R=12)
        kx, ky = nl + (nr - nl) * .8, chy + 4 + 22 * math.sin(math.pi * .8) + 4
        DC.cloth_form(dp, ellipse(kx, ky, 17, 14), S15_L, S15_RD, (kx, ky), 30, 10, ink=5, R=8)
        for sg in (-1, 1):
            e = D.taper_poly([(kx, ky), (kx + sg * 14, ky + 22), (kx + sg * 18, ky + 36)], 11, 7, taper=(0, .2))
            DC.cloth_form(dp, e, S15_L, S15_RD, (kx, ky), 10, 10, ink=4, R=4)
        an["collar"] = (mid, chy + 20)
    DC.mesh_screen(mp, box_(-20, 150, W + 20, 760), cell=46, ang=0.0, w=3.0, alpha=.8)
    cx_, cy_ = an.get("collar") or (540, 600)          # the collar reads in front of the mesh: the wires fade off across the neck band
    hole = 1 - cv2.GaussianBlur(rast(ellipse(cx_, cy_, 130, 45)).full(), (0, 0), 8) * .85
    mp.rgb *= hole[..., None]; mp.a *= hole
    # his two thighs coming at the lens from the frame bottom, the knees under the parcel; patched work trousers
    tr, trs = DC.FARM["trousers"], "#26241f"
    for (base, knee, w0, w1, sd) in (((60, 2050), (330, 1090), 640, 400, 151), ((1020, 2050), (760, 1080), 640, 400, 152)):
        th = D.path_union(D.taper_poly([base, knee], w0 / 2, w1 / 2, taper=(0, 0)), ellipse(knee[0], knee[1], w1 * .52, w1 * .42))
        form(kn, th, tr, light=S15_L, shade=trs, core=.08, grad=.65, ink=10, R=w1 * .4, rim=DC.RIM, rim_dir=S15_RD)
        B.tex(kn, rast(th).full(), k=.28, seed=sd)
        for k_ in range(3):   # cloth folds across the thigh
            t_ = .35 + k_ * .18; fx, fy = base[0] + (knee[0] - base[0]) * t_, base[1] + (knee[1] - base[1]) * t_
            kn.stroke([(fx - w0 * .3, fy + 10), (fx, fy - 8), (fx + w0 * .28, fy + 14)], 4, 1.5, trs, alpha=.45, clip=rast(th).full())
    parcel(kn, 545, 950, 460, S15_L, S15_RD)
    for (sh_, hd) in (((20, 1330), (285, 975)), ((1060, 1330), (810, 965))):     # (MIN-03) short arms, the sleeve to the wrist
        DC.sleeve(kn, sh_, hd, S15_L, S15_RD, 48, bend=.15, roll=None)
    Lp = merge_L(pl["L"], vig=.18)
    return [(back, dict(blur=2.2)), (dp, dict(blur=.8)), (mp, dict(blur=2.0)), (kn, {})], Lp, np.maximum(dp.a, kn.a), dict(back=back, dog=dp, knee=kn), [("dog", .8)]

def _s15_pick(st, f):
    return ladder_state(st, f, [("dog", "mesh_face_ears_up", 1523, "b")], "a")

def _s15_live(c, f, st):
    motes(c, f, (100, 200, 1000, 900), n=14, seed=15, col=(1, .9, .6))

register(15, _s15_build, [("a", dict(ears=0)), ("b", dict(ears=1))], pick=_s15_pick, live=_s15_live, median=40, drift=(0.0, .3),
         blinks=("dog",))


# ====================================================================== MEMORY SHOTS (29-31): a source drawing, the drain baked in steps
MEM_STEPS = 9
def memory_states(sid, src_build, src_kw, ref_fixed, median=34.0, toe=(.16, 1.2, .03), deps=(), deep=True, neutral=0.0):
    """the source drawing finished with ITS shot's grade, then memory_pass at t = 0 .. 1 in MEM_STEPS steps, each kept"""
    def mk(t):
        def fn():
            layers, Lp, occl, planes, keep = src_build(**src_kw)
            img, prm = B.finish(layers, Lp, list(ref_fixed) if ref_fixed else None, median=median, occl=occl, toe=toe,
                                keep=[(planes[k], v) for k, v in keep if k in planes])
            img = B.deep_black(img, deep)          # the same per-shot black level as the source shot's bake (fish GRADE-01)
            out = B.neutral_darks(B.memory_pass(img, t), neutral, knee=.25)
            return (B.deep_black(out, .015) if neutral else out), None      # (GRADE-01) neutral floor, then the black point set again
        return fn
    out = {}
    for i in range(MEM_STEPS):
        t = i / (MEM_STEPS - 1)
        out[i] = B.KEEP.kept("m%s_%d%s" % (sid, i, "pv" if PREVIEW and not cast_ready() else ""), mk(t), DC._deep_src(src_build) + "".join(DC._deep_src(d) for d in deps), repr(src_kw), repr(ref_fixed), t, repr(toe), repr(deep), neutral)
    return out

def memory_draw(c, S, t, dx=0.0, dy=0.0):
    """crossfade the two nearest drain steps (source-over at alpha: cheap)"""
    x = max(0.0, min(1.0, t)) * (MEM_STEPS - 1); i = int(math.floor(x)); u = x - i
    B.put(c, S[i], dx, dy)
    if u > .01 and i + 1 < MEM_STEPS: B.put(c, S[i + 1], dx, dy, alpha=u)

# ============================================================================================================================
# THE NIGHT STARE (28), THE MEMORIES (29-31), THE THOUGHT (32-34)
# ============================================================================================================================
def mesh_front(box, cell=60, alpha=.55, ang=0.0, w=3.0):
    mp = Plane(); DC.mesh_screen(mp, box, cell=cell, ang=ang, w=w, alpha=alpha); return mp

def straw_floor(back, y0, seed=0, n=260, col="#c8a060", dark="#2a2018", k=.5, y1=H, top_down=False):
    """straw on the run floor in the dark: a warm-dark base already in `back`, single straws laid in loose drifts, lighter near the lamp"""
    rng = np.random.default_rng(seed)
    m = np.zeros((H, W), np.float32); m[y0:y1] = 1
    B.tex(back, cv2.GaussianBlur(m, (0, 0), 20), k=.35, seed=seed, octaves=((8, 5, .5), (22, 14, .3), (60, 36, .2)))
    for _ in range(n):
        y = rng.uniform(y0, y1); x = rng.uniform(-20, W + 20)
        ln = rng.uniform(40, 120) * (1.0 if top_down else .6 + .8 * (y - y0) / max(1, y1 - y0))
        a_ = rng.uniform(0, math.pi) if top_down else rng.normal(0, .35)
        pts = [(x - math.cos(a_) * ln / 2, y - math.sin(a_) * ln / 2 * (1 if top_down else .3)), (x + math.cos(a_) * ln / 2, y + math.sin(a_) * ln / 2 * (1 if top_down else .3))]
        grow = 1.0 if top_down else .7 + 1.3 * (y - y0) / max(1, y1 - y0)
        back.stroke(pts, rng.uniform(2.5, 5) * grow, 1.5, mix(col, dark, rng.uniform(.1, .7)), alpha=rng.uniform(.45, .9) * k)
    if not top_down:      # a cool moon sheen and a few clumps of shadow so the dark floor keeps its form
        back.add(ellipse(W * .6, y0 + (y1 - y0) * .55, W * .5, (y1 - y0) * .25), (.55, .62, .85), alpha=.18, blur=60)
        for _ in range(6):
            cx_, cy_ = rng.uniform(0, W), rng.uniform(y0, y1)
            back.multiply(ellipse(cx_, cy_, rng.uniform(80, 200), rng.uniform(30, 70)), (.6, .58, .62), alpha=.5, blur=30)

# ---------------------------------------------------------------------- 28: through the mesh at night, the hard stare; the bandaged hand leaving
S28_L = (-.5, -.5, .7); S28_RD = (-1, -.6, 0)       # the house lamp up-left behind; the moon fill from the front
def _s28_build(look=0, part="all"):
    pl = yard("DOG_MESH", tod="night_moon"); back = img_plane(pl["img"])
    back.multiply(box_(-20, 980, W + 20, H + 20), (.6, .62, .72), alpha=.7, blur=50)
    straw_floor(back, 1000, seed=28, n=520, k=1.0)
    dp, hp = Plane(), Plane(); dp.ink_k = 1.1
    DC.bone(back, 800, 1170, 280, ang=-8, L=S28_L, rd=S28_RD)         # on the straw by his paws, untouched
    an = dog(dp, 480, 630, 180, 35, 4, S28_L, S28_RD, body="fed15", collar="strip", pose="lie", ears="plastered", eyes="open",
             lid=.18, look=((-.05, .05) if not look else (.45, .8)), pips="hard", mouth="closed", tail="down")
    B.face_fill(dp, 480, 640, 185, col="#cfd8ff", k=.12)
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 34, k=.8)
    contact_from(back, dp.a, dy=12, blur=18, k=.8, y_min=900)
    mp = mesh_front(box_(-20, 100, W + 20, 1300), cell=84, alpha=.45)
    DC.hand(hp, 900, 300, 62, S28_L, S28_RD, scarf="bandage", sleeve_from=(1220, 40))
    Lp = merge_L(pl["L"], glow=[(140, 260, 560, (1, .7, .38), .4), (480, 700, 420, (.7, .78, 1.0), .18)], vig=.3)
    layers = [(back, dict(blur=2.0)), (dp, {}), (mp, dict(blur=2.5))]
    if part == "hand": layers = layers + [(hp, dict(blur=1.5))]
    return layers, Lp, np.maximum(dp.a, hp.a), dict(back=back, dog=dp, hand=hp), [("dog", .8), ("hand", .7)]

def _s28_draw(c, f, st, S, name):
    B.put(c, S[name])
    f0 = int(st.get("f0", 2897)); u = max(0.0, min(1.0, (f - f0) / 50.0))
    if u < 1: B.put(c, S["hand"], 260 * ease_in(u), -300 * ease_in(u))      # the bandaged hand drawing up and out at the top right

def _s28_pick(st, f):
    return ladder_state(st, f, [("dog", "stare_eyes_to_bone", 2959, "b")], "a")

register(28, _s28_build, [("a", dict(look=0)), ("b", dict(look=1))], pick=_s28_pick, draw=_s28_draw, median=26, drift=(0.0, -.2),
         jobs=[(dict(look=0), {"a": "full"}), (dict(look=1), {"b": "full"}), (dict(look=0, part="hand"), {"hand": ("hand", None, ())})])


# ---------------------------------------------------------------------- 29-31: the memories, draining to grey (fact sheet row 5)
S31_L = (-.2, -.6, .75); S31_RD = (0, -1, 0)
def _s31_build():
    pl = yard("POV_EVENING", tod="dusk_amber"); back = img_plane(pl["img"]); fp = Plane(); fp.ink_k = 1.1
    hx, hy, r = 560, 590, 190
    strip = lambda p_, h_: DC.meat_strip(p_, h_[0] - r * .1, h_[1] - r * .25, r * 1.5, ang=-25, L=S31_L, rd=S31_RD)
    fa = farmer(fp, hx, hy, r, 14, -16, DC.HSPEC(eyes="happy", mouth="smile", look=(0, -.2)), S31_L, S31_RD, scarf="torn", bottom=7.6,
                brows="soft", lean=.08, hunch=.1,
                arms=[dict(sh="near", hand=(590, 1040), bend=.25, hr=r * .42, hold=strip), dict(sh="far", hand=(880, 1120), bend=-.2, hr=r * .3, front=False)])
    hb = Plane()        # the band test: the same hands and strip, measured only
    DC.ball(hb, 590, 1040, r * .42, S31_L, S31_RD); DC.ball(hb, 880, 1120, r * .3, S31_L, S31_RD); strip(hb, (590, 1040))
    HB[(31, "a")] = hb.a.copy()
    B.face_fill(fp, hx, hy, r, k=.25)
    eye_light(fp, [fa.get("eye_l"), fa.get("eye_r")], r * .14, k=.4)
    gr = grass_front(1230, seed=31, col="#5a3c1c", tip="#e0a858", n=90, wet=False)       # straw at the dog's eye line, soft
    Lp = merge_L(pl["L"], glow=[(pl["lamp_xy"][0], pl["lamp_xy"][1], 520, (1, .7, .35), .5)], vig=.2)
    return [(back, dict(blur=3.0)), (fp, {}), (gr, dict(blur=3.5))], Lp, np.maximum(fp.a, gr.a), dict(back=back, farmer=fp, straw=gr), [("farmer", .75)]

MEM = {}
def register_memory(sid, src_build, src_kw, dflt, src_sid=None, dur=40, drift=(0.0, -.2), median=34.0, toe=(.16, 1.2, .03), deep=True, neutral=0.0):
    DRIFT[str(sid)] = drift
    def fn(c, f, st):
        with fast_blur(): _fn(c, f, st)
    def _fn(c, f, st):
        if sid not in MEM:
            sp = SPEC.get(src_sid, {})
            MEM[sid] = memory_states(sid, src_build, src_kw, sp.get("fixed"), median=sp.get("median", median), toe=sp.get("toe", toe),
                                     deep=sp.get("deep", deep), neutral=sp.get("neutral", neutral))
        f0 = swap_frame(st, "memory", "drain", dflt)
        with cam(c, st): memory_draw(c, MEM[sid], (f - f0) / float(dur))
    fn.__name__ = "shot%s" % sid
    SHOTS[sid] = fn

register_memory(29, _s11_build, {}, 3020, src_sid=11)
register_memory(30, _s13_build, dict(eat=1), 3114, src_sid=13, drift=(0.0, .2))
register_memory(31, _s31_build, {}, 3275, median=34.0, drift=(0.0, -.25), deep=.02, neutral=1.0)


# ---------------------------------------------------------------------- 32: low at the open gate, chin on paws, the untouched bone
S32_L = (.5, -.5, .7); S32_RD = (1, -.6, 0)
def _s32_build(up=0):
    pl = yard("RUN_LOW_NIGHT", tod="night_moon"); back = img_plane(pl["img"])
    back.multiply(box_(-20, 1250, W + 20, H + 20), (.6, .62, .72), alpha=.6, blur=40)
    straw_floor(back, 1060, seed=32, n=520, k=1.0)
    dp, bp = Plane(), Plane(); dp.ink_k = 1.1
    an = dog(dp, 520, 790, 205, -35, 6, S32_L, S32_RD, body="fed15", collar="strip", pose="chin", ears="normal",
             eyes="up" if up else "half", lid=.38 if not up else .3, look=(.1, -.9) if up else (0, .2), pips="flat", mouth="closed", tail="down")
    B.face_fill(dp, 520, 790, 210, col="#cfd8ff", k=.1)
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 28, k=.7)
    DC.bowl(bp, 790, 1150, 330, el=.3, state="bone", L=S32_L, rd=S32_RD)
    contact_from(back, np.maximum(dp.a, bp.a), dy=10, blur=16, k=.8, y_min=850)
    Lp = merge_L(pl["L"], glow=[(pl["lamp_xy"][0], pl["lamp_xy"][1], 500, (1, .7, .38), .4)], vig=.28)
    return [(back, dict(blur=2.4)), (dp, {}), (bp, {})], Lp, np.maximum(dp.a, bp.a), dict(back=back, dog=dp, bowl=bp), [("dog", .8)]

def _s32_pick(st, f):
    return ladder_state(st, f, [("dog", "lying_eyes_up_night", 3368, "b")], "a")

register(32, _s32_build, [("a", dict(up=0)), ("b", dict(up=1))], pick=_s32_pick, median=26, drift=(0.0, -.15))


# ---------------------------------------------------------------------- 33: straight down on his head, eyes rolled up; the first dot
S33_L = (-.4, -.6, .7); S33_RD = (-.7, -1, 0)
def _s33_build(part="all"):
    back = Plane(); back.flat(box_(-10, -10, W + 10, H + 10), "#2a2420")
    back.grad(box_(-10, -10, W + 10, H + 10), [(0, "#5a4430"), (.6, "#2a2420"), (1, "#16141a")], (200, 0), (900, H), alpha=.9)
    straw_floor(back, 0, seed=33, n=420, top_down=True, k=.7)
    dp, tp = Plane(), Plane(); dp.ink_k = 1.1
    an = dog(dp, 540, 880, 290, 0, 70, S33_L, S33_RD, body="fed15", collar="strip", pose="chin", ears="normal", eyes="up", head_pitch=-35,
             lid=.25, pips="flat")
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 34, k=.8)
    contact_from(back, dp.a, dy=14, blur=22, k=.8)
    B.thought_dot(tp, 560, 360, 34)
    Lp = B.lit(glows=[(120, 120, 760, (1, .7, .38), .45)], haze=[(0, 600, "#ff9a50", .04)], bloom=(.8, .3, (1, .86, .66)), vig=.3) \
        if hasattr(B, "lit") else merge_L({}, vig=.3)
    layers = [(back, dict(blur=1.5)), (dp, {})]
    if part == "dot": layers = layers + [(tp, {})]
    return layers, Lp, dp.a, dict(back=back, dog=dp, dot=tp), [("dog", .8)]

def _s33_draw(c, f, st, S, name):
    B.put(c, S["a"])
    f0 = swap_frame(st, "thought", "dot1", 3436)
    if f >= f0:
        u = min(1.0, (f - f0) / 8.0); sc = .2 + .8 * ease_out(u) + .08 * math.sin(min(1.0, u) * math.pi)
        B.put(c, S["dot"], 0, -(f - f0) * .6, scale=sc, about=(560, 360))

register(33, _s33_build, [("a", {})], draw=_s33_draw, median=26, drift=(0.0, .15),
         jobs=[(dict(), {"a": "full"}), (dict(part="dot"), {"dot": ("dot", None, ())})])


# ---------------------------------------------------------------------- 34: the cold dog, the warm bubble with the steak of evening 3
S34_L = (-.45, -.5, .7); S34_RD = (-1, -.5, 0)
def steak_picture(cx, cy, s):
    """the warm memory of evening 3 inside the bubble, drawn with A's props: the blue-check cloth, the steak steaming in the bowl, the
    lifted tin basin above, lit gold. Returns (rgb, a) full frame."""
    p = Plane()
    p.grad(box_(cx - s * 1.4, cy - s, cx + s * 1.4, cy + s), [(0, "#a85a30"), (.55, "#e8a050"), (1, "#7a4028")], (cx, cy - s), (cx, cy + s))
    p.add(ellipse(cx, cy - s * .2, s * .9, s * .7), (1, .85, .5), alpha=.35, blur=s * .3)
    Lg = (-.2, -.7, .7)
    DC.cloth(p, cx, cy + s * .35, s * 1.9, el=.3, L=Lg, rd=(0, -1))
    DC.bowl(p, cx, cy + s * .25, s * 1.1, el=.35, state="steak", L=Lg, rd=(0, -1), steam=.8, f=10)
    DC.basin(p, cx + s * .05, cy + s * .2, s * 1.15, lift=1.0, tilt=-10, L=Lg, rd=(0, -1))
    return p.straight(), p.a

def _s34_build(part="all"):
    pl = yard("BUBBLE_MED", tod="night_moon"); back = img_plane(pl["img"])
    back.multiply(box_(-20, 1240, W + 20, 1500), (.45, .5, .66), alpha=.8, blur=40)     # dark cool straw under the red MEAT
    straw_floor(back, 1000, seed=34, col="#9aa0b8", k=.9, n=520)
    dp, bp, tp, bb = Plane(), Plane(), Plane(), Plane(); dp.ink_k = 1.1
    an = dog(dp, 420, 880, 125, 35, 4, S34_L, S34_RD, body="fed15", collar="strip", pose="chin", ears="normal", eyes="up", look=(.6, -.8),
             lid=.2, pips="raised", mouth="closed", tail="down")
    eye_light(dp, [an.get("eye_l"), an.get("eye_r")], 20, k=.8)
    B.face_fill(dp, 420, 880, 130, col="#cfd8ff", k=.1)
    DC.bowl(bp, 340, 1140, 300, el=.3, state="bone", L=S34_L, rd=S34_RD)
    contact_from(back, np.maximum(dp.a, bp.a), dy=10, blur=14, k=.8, y_min=850)
    for (x_, y_, r_) in ((500, 730, 14), (545, 680, 20), (590, 625, 26)):
        B.thought_dot(tp, x_, y_, r_)
    B.thought_bubble(bb, 580, 420, 330, 210, picture=steak_picture(580, 430, 150))
    Lp = merge_L(pl["L"], glow=[(pl["lamp_xy"][0], pl["lamp_xy"][1], 520, (1, .7, .38), .35), (580, 420, 420, (1, .85, .55), .3)], vig=.28)
    layers = [(back, dict(blur=2.2)), (dp, {}), (bp, {}), (tp, {})]
    if part == "bubble": layers = layers + [(bb, {})]
    return layers, Lp, np.maximum(dp.a, bp.a), dict(back=back, dog=dp, bowl=bp, bubble=bb), [("dog", .8)]

def _s34_draw(c, f, st, S, name):
    B.put(c, S["a"])
    f0 = swap_frame(st, "thought", "bubble_steak", 3532)
    if f >= f0:
        u = min(1.0, (f - f0) / 10.0); sc = .3 + .7 * ease_out(u) + .06 * math.sin(u * math.pi)
        B.put(c, S["bubble"], 0, -.3 * (f - f0), alpha=min(1.0, u * 2), scale=sc, about=(580, 560))

register(34, _s34_build, [("a", {})], draw=_s34_draw, median=26, drift=(0.0, -.12),
         jobs=[(dict(), {"a": "full"}), (dict(part="bubble"), {"bubble": ("bubble", None, ())})])


# ====================================================================== preview CLI
def still(sid, frames):
    import timeline as T
    tl = T.Timeline()
    sf = skia.Surface(W, H)
    for fr in frames:
        st = tl.state(fr)
        c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        SHOTS[int(sid)](c, fr, st)
        out = os.path.join(HERE, "work", "B", "s%s_%d.png" % (sid, fr))
        sf.makeImageSnapshot().save(out, skia.kPNG)
        print(out)

# shots not drawn yet keep the Director's stub card (never exported: render.py refuses a placeholder in a part)
from placeholder import shots_for as _stub
for _k, _v in _stub("B").items():
    if int(_k) not in SHOTS: SHOTS[int(_k)] = _v

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "still":
        still(sys.argv[2], [int(x) for x in sys.argv[3:]])
