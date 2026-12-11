"""shots_B.py - Artist B: friends shots 5-6 (the bill, G2), 9-11 (the good days with Theo planted at the edge), 12-18 (the winter, played
quiet: the job, the box, the steps, the shelter, the ONE message), 19-23 (the neutral replies, icons only, and G4 the split) and 42 (the
birthday reverse).

Every drawing state of a shot is painted ONCE: B's sets from cast_B (QWorld layouts seen through the shot's lens: Shelter, Office,
OfficeDoor, Stairwell, GamerFlat, Mirror, Gym, Dance, Cafe, Bistro, MaxFlat, Steps) and the people and props from A's friends_cast (READ
ONLY), finished with the light pass and the shot's ONE fixed grade (+ toe, black level, neutral darks, keep_mix inside the figures), kept
in build/cache_B/ keyed on friends_cast.py + depthlight.py + cast_B.py + the shot's own functions + this module's constants. Per frame a
shot places the kept picture of the state that is ON (a LATCHED ladder: no dissolve between drawings, ever), inside the camera with a slow
drift, and draws live snow and blinks.

Timing: every gag / swap lands 0-3 f BEFORE the stressed vowel (VOWEL below). The beats' swap frame is used when it falls in that window,
otherwise the vowel rule overrides it (each override is listed in OVERRIDES at import).

Preview:  B_PREVIEW=1 python3 build/shots_B.py still <shot> [<global frame> ...]  -> build/work/B/s<shot>_<f>.png (no caption)"""
import sys, os, math, json, contextlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, ease, ease_out, ease_in, lerp, C3, Mask, box_, PAL
import friends_cast as FC
import shotutil as U

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
PREVIEW = bool(os.environ.get("B_PREVIEW"))

def cast_ready():
    """A's cast is used once CAST_READY; B_USECAST=1 tries A's work-in-progress figures in a preview (never in a render)"""
    return bool(getattr(FC, "CAST_READY", False)) or (PREVIEW and bool(os.environ.get("B_USECAST")))


# ====================================================================== beats: the frame ladder
_BEATS = {}
def _beats():
    pth = os.environ.get("FRIENDS_BEATS") or os.path.join(ROOT, "beats_full.json")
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
    """global frame where `target` comes on screen for an actor in the beats: a stepped key {'drawing': target}, or the .5 point of a
    drawing -> drawing_b = target blend ramp. Falls back to `default`."""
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
                    if b1 > b0 and b0 < .5 <= b1: return int(f0 + math.ceil((f1 - f0) * (.5 - b0) / (b1 - b0) - 1e-9))
                    break
            if b0 >= .5: return int(k["f"])
    return default

# the stressed vowel of each gag word (word onset + its onset consonants, words.json): a gag lands 0-3 f BEFORE it
VOWEL = {6: 563, 9: 859, 10: 931, 11: 996, 12: 1127, 13: 1228, 14: 1347, 15: 1379, 17: 1527, 18: 1594, 19: 1754, 20: 1801, 21: 1897,
         22: 1970, 23: 2063, 42: 4053}
OVERRIDES = []
def gag_frame(st, actor, target, sid=None):
    """the swap frame: the beats' if it lands 0-3 f before the vowel, else vowel - 1 (logged)"""
    sid = int(sid if sid is not None else st.get("id")); v = VOWEL[sid]
    f = swap_frame(st, actor, target, v - 1)
    if not (v - 3 <= f <= v):
        key = (sid, actor, target)
        if key not in [o[:3] for o in OVERRIDES]: OVERRIDES.append((sid, actor, target, f, v - 1))
        f = v - 1
    return f

def blink_frames(st, actor):
    sh = _beats().get(str(st.get("id")))
    out = []
    if not sh: return out
    for b in ((sh.get("actors") or {}).get(actor) or {}).get("blinks") or []:
        f0 = int(b.get("f", 0)); out += list(range(f0, f0 + int(b.get("frames", 3))))
    return out

def is_blink(st, actor, f, default=()):
    if act(st, actor).get("blink"): return True
    bf = blink_frames(st, actor)
    if not bf and not _beats().get(str(st.get("id"))):
        bf = [g for s0 in default for g in range(s0, s0 + 3)]
    return f in bf

_EASE = {"linear": lambda t: t, "in_out_cubic": lambda t: 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2, "step": lambda t: 0.0 if t < 1 else 1.0}
def light_val(st, chan, f, default=0.0):
    sh = _beats().get(str(st.get("id"))) or {}
    ks = [k for k in sh.get("light") or [] if chan in k]
    if not ks: return default
    if f <= ks[0]["f"]: return float(ks[0][chan])
    for a, b in zip(ks, ks[1:]):
        if a["f"] <= f < b["f"]:
            t = (f - a["f"]) / float(max(1, b["f"] - a["f"]))
            return float(a[chan]) + (float(b[chan]) - float(a[chan])) * _EASE.get(b.get("ease", "linear"), _EASE["linear"])(t)
    return float(ks[-1][chan])


def chan(st, actor, name, f, default=0.0):
    """an eased layer channel of an actor's keys in the beats (e.g. max 'thumb.tap', bubble 'rise'), 0-1"""
    sh = _beats().get(str(st.get("id"))) or {}
    ks = [k for k in ((sh.get("actors") or {}).get(actor) or {}).get("keys") or [] if name in k]
    if not ks: return default
    if f <= ks[0]["f"]: return float(ks[0][name])
    for a, b in zip(ks, ks[1:]):
        if a["f"] <= f < b["f"]:
            t = (f - a["f"]) / float(max(1, b["f"] - a["f"]))
            return float(a[name]) + (float(b[name]) - float(a[name])) * _EASE.get(b.get("ease", "linear"), _EASE["linear"])(t)
    return float(ks[-1][name])

_EASE.update(out_cubic=lambda t: 1 - (1 - t) ** 3, in_cubic=lambda t: t ** 3)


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

def cam_scale_max(sid, st):
    """the largest scale the shot's camera reaches (push end) times the drift's over-scan: for the band test"""
    cm = (st.get("shot") or {}).get("camera") or {}
    return max(float(cm.get("zoom_from", 1.0)), float(cm.get("zoom_to", 1.0)))


# ====================================================================== the engine: states baked once, a ladder per frame
SPEC = {}
_KEYS = []; _NOLOG = [0]
def _log(kind, *g):
    if not _NOLOG[0]: _KEYS.append((kind,) + tuple(float(v) for v in g))

def _log_fig(an, hr_k=1.0):
    if not an: return
    hx, hy, r = an["head"]; _log("disc", hx, hy, r)
    for h_ in an.get("hands") or []: _log("disc", h_[0], h_[1], h_[2] * hr_k)

def keys_plane():
    q = Plane()
    for k in _KEYS:
        if k[0] == "disc": q.flat(ellipse(k[1], k[2], k[3], k[3]), "#ffffff")
        elif k[0] == "box": q.flat(box_(k[1], k[2], k[3], k[4]), "#ffffff")
    return q

def _with_keys(build):
    def wrapped(**kw):
        del _KEYS[:]
        layers, Lp, occl, planes, keep = build(**kw)
        planes = dict(planes); planes["keys"] = keys_plane()
        return layers, Lp, occl, planes, keep
    wrapped.__wrapped__ = build
    return wrapped

def shot_consts(sid):
    g = globals(); pre = "S%s_" % sid
    return U.consts_key({k: v for k, v in g.items() if k.startswith(pre)})

def shot_states(sid):
    sp = SPEC[sid]
    jobs = sp.get("jobs") or [(kw, {name: "full"}) for name, kw in sp["states"]]
    jobs = [(kw, dict(ex, **{"k_" + k_: ("keys", None, ()) for k_ in ex if not k_.startswith("k_")})) for kw, ex in jobs]
    tag = "" if getattr(FC, "CAST_READY", False) else ("wip" if cast_ready() else "pv")
    return B.bake("s%s%s" % (sid, tag), _with_keys(sp["build"]), jobs, median=sp.get("median", 34.0), fixed=sp.get("fixed"),
                  toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", .03), deps=tuple(sp.get("deps", ())) + (sp["build"],) + FIG_FNS,
                  v=(sp.get("v", 1), shot_consts(sid)), neutral=sp.get("neutral", 1.0), deep_each=sp.get("deep_each", False))

def run(sid, c, f, st):
    with fast_blur(): _run(sid, c, f, st)

def _run(sid, c, f, st):
    sp = SPEC[sid]; S = shot_states(sid)
    name = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
    if sp.get("cam_lock"): st = dict(st, camera=dict(scale=float(sp["cam_lock"]), cx=540, cy=960))
    with cam(c, st):
        if "draw" in sp: sp["draw"](c, f, st, S, name)
        else: B.put(c, S[name])
        if sp.get("live"): sp["live"](c, f, st)
    if sp.get("screen"): sp["screen"](c, f, st)

SHOTS = {}
def register(sid, build, states, pick=None, live=None, draw=None, screen=None, drift=(0.0, -.3), **kw):
    SPEC[sid] = dict(build=build, states=list(states), live=live, screen=screen, **kw)
    if pick: SPEC[sid]["pick"] = pick
    if draw: SPEC[sid]["draw"] = draw
    DRIFT[str(sid)] = drift
    def fn(c, f, st, sid=sid): run(sid, c, f, st)
    fn.__name__ = "shot%s" % sid
    SHOTS[sid] = fn
    return fn

_GB = cv2.GaussianBlur
def _fast_gb(src, ksize, sigmaX, *a, **k):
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

def seq(c, S, steps, f):
    """a latched ladder of drawings: steps [(from frame, state)], the last whose frame <= f is drawn (never a dissolve)"""
    cur = steps[0][1]
    for f0, nm in steps:
        if f >= f0: cur = nm
    B.put(c, S[cur]); return cur


# ====================================================================== people: A's cast only (stand-ins only in a preview before CAST_READY)
_STATE = {}
def shot_state(sid):
    if not _STATE:
        d = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
        for s_ in d["shots"]: _STATE[str(s_.get("id"))] = s_.get("state") or {}
    return _STATE.get(str(sid), {})

def _need(name):
    if not PREVIEW: raise RuntimeError("friends_cast.%s: Artist A's cast is not ready (CAST_READY = False)" % name)

def _standin(p, hx, hy, r, L, col="#e0614f", bottom=6.5):
    form(p, ellipse(hx, hy + r * (1 + bottom / 2), r * 1.3, r * bottom / 2 + r * .3), col, light=L, ink=10, R=r)
    form(p, ellipse(hx, hy, r, r), "#f6f1ea", light=L, ink=10, R=r)
    for sx in (-.34, .34): p.flat(ellipse(hx + sx * r, hy - r * .02, r * .08, r * .13), "#1a1014")
    return dict(head=(hx, hy, r), hands=[], mask=p.a.copy())

def MAXF(p, hx, hy, r, yaw, pitch, spec, L, rd, sid, **kw):
    """Max from A's cast with the shot's continuity look (shot list state.look), never improvised"""
    kw.setdefault("look", shot_state(sid).get("look", "warm"))
    if cast_ready(): an = FC.max_hero(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else: _need("max_hero"); an = _standin(p, hx, hy, r, L, PAL["max_coral"], kw.get("bottom") or 6.5)
    _log_fig(an); return an

def THEOF(p, hx, hy, r, yaw, pitch, spec, L, rd, sid, **kw):
    if cast_ready(): an = FC.theo(p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else: _need("theo"); an = _standin(p, hx, hy, r, L, PAL["theo_green"], kw.get("bottom") or 6.5)
    _log_fig(an); return an

def SIXF(kind, p, hx, hy, r, yaw, pitch, spec, L, rd, sid, **kw):
    if cast_ready(): an = FC.friend(kind, p, hx, hy, r, yaw, pitch, spec, L, rd, **kw) or {}
    else:
        _need("friend"); col = dict(gym="#9a9ca0", selfie="#c4b0de", suit="#26324e", boba="#d8c8a8", gamer="#6a4aa0", beats="#c8ccd4")[kind]
        an = _standin(p, hx, hy, r, L, col, kw.get("bottom") or 6.5)
    _log_fig(an); return an

FIG_FNS = (MAXF, THEOF, SIXF, _standin)

def spec(**kw): return FC.HSPEC(**kw)

def lap(p, hx, hy, r, yaw, L, rd, col=None, knee_y=4.75, foot_y=6.6, spread=.62, hip_y=3.55, shoes=True, feet_k=1.0, ink=13):
    """a seated lap seen from the front and a little above (my own drawing, the knees toward the lens): two fat foreshortened thighs
    from under the jacket hem to round knees, short shins down to the trainers. Drawn BEFORE the torso (max_hero back_fn)."""
    col = col or PAL["max_jeans"]; sh = mix(col, "#0c0a14", .45)
    s = math.sin(math.radians(yaw)); out = []
    for k_ in (-1, 1):
        x0 = hx + k_ * r * .45 - s * r * .2; kx = hx + k_ * r * spread + s * r * .25; ky = hy + r * knee_y
        th = D.path_union(D.taper_poly([(x0, hy + r * hip_y), (kx, ky - r * .2)], r * 1.05, r * 1.0, taper=(0, 0)), ellipse(kx, ky - r * .12, r * .52, r * .46))
        m = form(p, th, col, light=L, shade=sh, core=.1, grad=.8, rim=FC.RIM, rim_dir=rd, rim_px=6, ink=ink, R=r * .45, bounce="#8a96b0", bounce_k=.25)
        p.add(ellipse(kx - r * .1, ky - r * .25, r * .28, r * .18), "#ffffff", alpha=.14, blur=r * .1, clip=m.full())
        fy = hy + r * foot_y
        sn = D.taper_poly([(kx, ky + r * .1), (kx + k_ * r * .05, fy - r * .3)], r * .78, r * .62, taper=(0, 0))
        form(p, sn, mix(col, "#05040a", .2), light=L, shade=sh, core=.1, grad=.6, rim=FC.RIM, rim_dir=rd, rim_px=4, ink=ink, R=r * .3)
        if shoes: FC.shoe(p, kx + k_ * r * .05, fy, r * .95 * feet_k, kind="trainer", L=L, rd=rd, ink=ink, front=True)
        out.append((kx, ky))
    return out

def LENS(S, head, d):
    return S.frame(head, d.get("xy", (540, 700)), d.get("r", 140), d.get("yaw", 0.0), d.get("pitch", 0.0), d.get("f", 1300.0), roll=d.get("roll", 0.0))

def contact_from(back, a, dy=14, sx=1.0, blur=10, k=.7, col=(.2, .2, .26), y_min=None):
    """a contact shadow from the figure's own alpha: a tight dark core and a wide soft pool, shifted down"""
    a = np.clip(a, 0, 1).astype(np.float32)
    if y_min is not None: a = a * (np.arange(H)[:, None] >= y_min)
    M = np.float32([[sx, 0, (1 - sx) * W / 2], [0, 1, dy]])
    sh = cv2.warpAffine(a, M, (W, H))
    core = cv2.GaussianBlur(sh, (0, 0), blur * .35); pool = cv2.GaussianBlur(sh, (0, 0), blur * 2.5)
    m = np.clip(core * .7 + pool * .6, 0, 1) * k
    back.rgb[:] = back.rgb * (1 - m[..., None] + m[..., None] * np.float32(col))

def finish_planes(back, figs, Lp, front=None, back_blur=0.0, keep_k=.8):
    """layers + occluder + keep list for B.bake builders"""
    layers = [(back, dict(blur=back_blur))] + [(q, {}) for q in figs] + ([(front, dict(blur=6.0))] if front is not None else [])
    occl = np.zeros((H, W), np.float32)
    for q in figs: occl = np.maximum(occl, q.a)
    planes = dict(back=back, **{"fig%d" % i: q for i, q in enumerate(figs)})
    if front is not None: planes["front"] = front
    keep = [("fig%d" % i, keep_k) for i in range(len(figs))]
    return layers, Lp, occl, planes, keep

_SETMEMO = {}
def set_render(S, cam_, tod, focus=None, k=1.0, **opt):
    """render a cast_B set through a lens -> back Plane (depth of field on), front Plane, Lp, the result dict (memoised per process:
    the states of a shot share one set render; copies are handed out)"""
    import copy
    key = (type(S).__name__, repr(np.round(np.asarray(cam_.e), 5)), repr(np.round(np.asarray(cam_.fwd), 5)), float(cam_.f),
           float(cam_.cx), float(cam_.cy), tod, repr(sorted(opt.items())))
    if key not in _SETMEMO:
        if len(_SETMEMO) > 6: _SETMEMO.clear()
        _SETMEMO[key] = S.render(cam_, tod, **opt)
    r0 = _SETMEMO[key]
    r = dict(r0); r["back"] = copy.deepcopy(r0["back"]); r["front"] = copy.deepcopy(r0["front"]); r["Lp"] = copy.deepcopy(r0["Lp"])
    back = r["back"]
    if focus: B.dof(back, r["zbuf"], focus, k=k)
    return back, r["front"], r["Lp"], r



# ============================================================================================================================
# 16 SHELTER_HIGH: high through falling snow past the shelter roof's front edge: Max alone on the bench, hood up, the phone in both
# hands, its cold glow the only light on his face; the duffel beside him; the street empty
# ============================================================================================================================
SH = B.Shelter()
S16_HEAD = (-.42, 1.03, 2.74)
S16_LENS = dict(xy=(520, 690), r=150, yaw=14, pitch=-30, f=2000.0)
S16_L = (.25, -.35, .9); S16_RD = (.5, -1, 0)
def phone_glow_face(fig, hx, hy, r, k=.42, below=True):
    """the phone's cold glow on a face from below: a cool add on the lower half of the head, inside the figure"""
    m = Plane(); m.flat(ellipse(hx, hy, r * .98, r * .98), "#ffffff")
    fig.add(ellipse(hx, hy + r * .75, r * 1.0, r * .75), PAL["phone_glow"], alpha=k, blur=r * .3, clip=m.a * fig.a)

def bench_phone_arms(hx, hy, r, yaw, glow=1.0, face="down", tap=False):
    """both ball hands at chest height round the phone (from the front we see its back); tap: the near hand's ball lifts and pokes"""
    s = 1 if yaw >= 0 else -1
    px, py = hx + s * r * .05, hy + r * 2.45
    ph = lambda p, h: FC.phone(p, px, py, r * .42, ang=-8 * s, L=S16_L, rd=S16_RD, face=face, glow=glow)
    near = dict(sh="near", hand=(px + s * r * .42, py + r * .18 - (r * .25 if tap else 0)), hr=r * .3, bend=.3 * s, hand_under=None)
    far = dict(sh="far", hand=(px - s * r * .4, py + r * .22), hr=r * .3, bend=-.3 * s, hold=ph)
    return [far, near], (px, py)

def _s16_build(blink=None):
    lens = LENS(SH, S16_HEAD, S16_LENS)
    hx, hy = S16_LENS["xy"]; r = S16_LENS["r"]
    pw = lens.e + (np.array(S16_HEAD) - lens.e) * 1.0 + np.array([0, -.3, -.12])
    back, front, Lp, res = set_render(SH, lens, "night", focus=lens.depth(S16_HEAD), k=.8, extra_lights=[((-.42, .95, 2.55), PAL["phone_glow"], .9, .3)])
    fig = Plane(); fig.ink_k = 1.1
    # the duffel on the bench beside him (his right, screen right), then Max
    dx, dy = SH.pt(lens, (.25, .62, 2.74)); ds = lens.rad((.25, .62, 2.74), .2)
    FC.duffel(fig, dx, dy, ds, L=S16_L, rd=S16_RD)
    arms, (px, py) = bench_phone_arms(hx, hy, r, 14)
    sp = spec(eyes="closed" if blink else "half", look=(0, .7), mouth="flat", brows="sad", lid=.45)
    an = MAXF(fig, hx, hy, r, 14, -12, sp, S16_L, S16_RD, 16, hood=True, arms=arms, bottom=4.3, snow=.5)
    lap(fig, hx, hy, r, 14, S16_L, S16_RD, hip_y=3.55, knee_y=4.55, spread=.68, foot_y=6.1)
    phone_glow_face(fig, hx, hy, r)
    Lp["glow"].append((px, py - r * .2, r * 1.2, (.66, .78, 1.0), .35))
    _log("box", px - r * .3, py - r * .5, px + r * .3, py + r * .5)
    return finish_planes(back, [fig], Lp, front)

SNOW16 = None
def _s16_live(c, f, st):
    global SNOW16
    if SNOW16 is None: SNOW16 = B.snow_items("s16", alpha=.9)
    B.draw_snow(c, SNOW16, f, speed=(1.6, 2.6, 4.0), alpha=(.55, .7, .5))

register(16, _s16_build, [("a", {})], live=_s16_live, median=26, drift=(0.0, .25))


# ============================================================================================================================ CLI
def still(sid, frames, out_dir=None):
    import timeline as T
    tl = T.Timeline()
    sf = skia.Surface(W, H)
    out_dir = out_dir or os.path.join(HERE, "work", "B"); os.makedirs(out_dir, exist_ok=True)
    for fr in frames:
        st = tl.state(fr)
        c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        SHOTS[int(sid)](c, fr, st)
        out = os.path.join(out_dir, "s%s_%d.png" % (sid, fr))
        sf.makeImageSnapshot().save(out, skia.kPNG)
        print(out)

def _install_stubs():
    from placeholder import shots_for as _stub
    for _k, _v in _stub("B").items():
        if int(_k) not in SHOTS: SHOTS[int(_k)] = _v

_install_stubs()
if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "still":
        still(sys.argv[2], [int(x) for x in sys.argv[3:]])
    if OVERRIDES: print("timing overrides (sid, actor, target, beats f, used f):", OVERRIDES)
