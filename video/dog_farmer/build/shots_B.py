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
    jobs = [(kw, {name: "full"}) for name, kw in sp["states"]]
    ref = sp.get("ref")
    if ref:
        jobs.sort(key=lambda j: 0 if list(j[1])[0] == ref else 1)
    return B.bake("s%s%s" % (sid, "pv" if PREVIEW and not cast_ready() else ""), sp["build"], jobs, median=sp.get("median", 34.0),
                  fixed=sp.get("fixed"), toe=sp.get("toe", (.16, 1.2, .03)), deps=tuple(sp.get("deps", ())) + (farmer, dog), v=sp.get("v", 1))

def ladder_state(st, f, ladder, first):
    """ladder: [(actor, target drawing, default frame, state name)] in story order; the last whose swap frame <= f is on"""
    cur = first
    for actor, target, dflt, name in ladder:
        if f >= swap_frame(st, actor, target, dflt): cur = name
    return cur

def run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    live = sp.get("live")
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: B.put(c, S[name])
        if live: live(c, f, st)
    if sp.get("screen"): sp["screen"](c, f, st)

SHOTS = {}
def register(sid, build, states, pick=None, live=None, draw=None, drift=(0.0, -.35), **kw):
    SPEC[sid] = dict(build=build, states=states, live=live, **kw)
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

def _s20_build(look="bread"):
    back, front, fig = Plane(), Plane(), Plane(); fig.ink_k = 1.1
    def yard_dog(pl):
        # the plump dog lying by his empty bowl, far, face toward the door (A's figure)
        dog(pl, 245, 905, 95, -20, 8, (-.3, -.5, .7), None, body="fed15", collar="strip", pose="lying_chin", eyes="open")
        DC.bowl(pl, 320, 935, 40, (-.3, -.5, .7), state="empty") if cast_ready() else pl.flat(ellipse(320, 935, 34, 12), PAL["bowl_enamel"])
    an = B.Kitchen().render("TABLE_HIGH", back, front, K_L, yard_fn=yard_dog, seed=1)
    hx, hy, r = 640, 640, 150
    spec = dict(eyes="half", brows="worried", mouth="flat", look=(-.1, .1)) if look == "bread" else dict(eyes="open", brows="worried_up", mouth="small_o", look=(.55, -.45))
    pitch = 14 if look == "bread" else -10; yaw = 24 if look == "bread" else 34
    fa = farmer(fig, hx, hy, r, yaw, pitch, spec, K_L, K_RD, scarf="torn", bottom=4.6, pose="seated_table",
                arms=[dict(side="near", hand=(hx - 190, hy + 390), bend=.4), dict(side="far", hand=(hx + 170, hy + 420), bend=.4)])
    for hnd in (fa.get("hands") or [])[:1]:
        B.bread_heel(fig, hnd[0] + hnd[2] * .2, hnd[1] - hnd[2] * .6, hnd[2] * 1.2, K_L, ang=-25, rd=K_RD)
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

register(20, _s20_build, [("bread", dict(look="bread")), ("look", dict(look="tin"))], pick=_s20_pick, live=_s20_live,
         median=30, fixed=(.04, 1.15), drift=(0.0, -.3))


# ---------------------------------------------------------------------- 21: the money tin upside down, the coin, the one-eye peer
def _s21_build(pose="tip", part="all"):
    back, front, fig, tinp = Plane(), Plane(), Plane(), Plane(); fig.ink_k = 1.1
    an = B.Kitchen().render("TABLE_LOW", back, front, (-.5, -.4, .7), seed=2)
    L = (-.45, -.35, .75); rd = (-1, -.7, 0)      # the lamp behind him at the left of his head (screen left-up)
    hx, hy, r = 660, 720, 150
    if pose == "tip":
        spec = dict(eyes="open", brows="worried", mouth="flat", look=(-.4, -.6))
        tx, ty, tr = 520, 560, 150
        fa = farmer(fig, hx, hy, r, -26, -6, spec, L, rd, scarf="torn", bottom=4.4,
                    arms=[dict(side="near", hand=(tx - tr * .9, ty + 10), bend=.3), dict(side="far", hand=(tx + tr * .95, ty + 20), bend=.3)])
        B.money_tin(tinp, tx, ty, tr, L, rd, upside=True, tilt=-6, below=.55)
    else:
        spec = dict(eyes=("shut", "open"), brows="flat", mouth="flat", look=(0, 0), wink="near")
        tx, ty, tr = hx + 60, hy - 30, 120
        fa = farmer(fig, hx, hy, r, -18, 0, spec, L, rd, scarf="torn", bottom=4.4,
                    arms=[dict(side="near", hand=(tx - tr * .95, ty + 40), bend=.3), dict(side="far", hand=(tx + tr * .9, ty + 50), bend=.3)])
        B.money_tin(tinp, tx, ty, tr, L, rd, upside=False, tilt=78, show_inside=False)
    B.face_fill(fig, hx, hy, r, k=.22)
    lx, ly = an["lamp"]
    occl = np.clip(np.maximum(fig.a, tinp.a), 0, 1)
    Lp = B.lit(core=[(lx, ly, 110, (1, .85, .6), .9)], glows=[(lx, ly, 560, (1, .62, .28), .55), (lx, ly, 170, (1, .8, .5), .5)],
               haze=[(0, 900, "#ff9a50", .05)], bloom=(.78, .35, (1, .8, .55)), vig=.24)
    layers = [(back, dict(blur=1.8)), (fig, {}), (tinp, {}), (front, {})]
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


# ---------------------------------------------------------------------- 23: the larder corner, on one knee at the crock
def _s23_build(face="search"):
    back, front, fig, pr = Plane(), Plane(), Plane(), Plane(); fig.ink_k = 1.1
    L = (.45, -.55, .6); rd = (.8, -1, 0)
    an = B.Kitchen().render("LARDER_HIGH", back, front, L, seed=3)
    hx, hy, r = 560, 660, 150
    lift = .55 if face == "search" else .75
    B.crock(pr, 820, 1210, 330, L, rd, cover_lift=lift)
    spec = dict(eyes="open", brows="worried", mouth="flat", look=(.6, .35)) if face == "search" else dict(eyes="open", brows="soft", mouth="small_smile", look=(.6, .3))
    fa = farmer(fig, hx, hy, r, -30, 22, spec, L, rd, scarf="torn", bottom=4.4, pose="kneel_one",
                arms=[dict(side="near", hand=(780, 900 - lift * 40), bend=.4), dict(side="far", hand=(470, 1080), bend=.35)])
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


# ====================================================================== MEMORY SHOTS (29-31): a source drawing, the drain baked in steps
MEM_STEPS = 9
def memory_states(sid, src_build, src_kw, ref_fixed, median=34.0, toe=(.16, 1.2, .03), deps=()):
    """the source drawing finished with ITS shot's grade, then memory_pass at t = 0 .. 1 in MEM_STEPS steps, each kept"""
    def mk(t):
        def fn():
            layers, Lp, occl, planes, keep = src_build(**src_kw)
            img, prm = B.finish(layers, Lp, list(ref_fixed) if ref_fixed else None, median=median, occl=occl, toe=toe,
                                keep=[(planes[k], v) for k, v in keep if k in planes])
            return B.memory_pass(img, t), None
        return fn
    out = {}
    for i in range(MEM_STEPS):
        t = i / (MEM_STEPS - 1)
        out[i] = B.KEEP.kept("m%s_%d%s" % (sid, i, "pv" if PREVIEW and not cast_ready() else ""), mk(t), DC._deep_src(src_build) + "".join(DC._deep_src(d) for d in deps), repr(src_kw), repr(ref_fixed), t, repr(toe))
    return out

def memory_draw(c, S, t, dx=0.0, dy=0.0):
    """crossfade the two nearest drain steps (source-over at alpha: cheap)"""
    x = max(0.0, min(1.0, t)) * (MEM_STEPS - 1); i = int(math.floor(x)); u = x - i
    B.put(c, S[i], dx, dy)
    if u > .01 and i + 1 < MEM_STEPS: B.put(c, S[i + 1], dx, dy, alpha=u)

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
