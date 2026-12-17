"""shots_C.py - Artist C: walk_faster shots 8-18 (the gait lab, the study, the phone zombie at the PULL door), 32 (the stair top) and
37 (the pillar). The end card is the renderer default (scenelib.end_card).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_C), finished with the light pass and the shot's ONE
fixed grade (measured on its first state), and kept in build/cache_C/. Per frame a shot only places kept images inside the camera
(cam(): scenelib.camera with an over-scan so a pan never shows past the picture); the source tag is drawn screen-fixed outside it.
States come from st["actors"][id] ("drawing" -> "drawing_b" at blend >= .5, genius lesson) and fall back to the shot list's beat
frames. Order per shot: plate -> moving sprites -> near figures -> screen-fixed overlays."""
import sys, os, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask, Cam

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
TAG_TEXT, TAG_LINE2 = "Rasmussen et al., 2019", "JAMA Network Open"
TAG_IN = 787

# ---------------------------------------------------------------------------------------------- helpers
def cam(c, st, drift=(0.0, 0.0)):
    """scenelib.camera with over-scan: any pan_x / pan_y (and the extra drift in px over the shot) is covered by scaling up just enough
    that no edge of the picture can show (genius BLOCKER: the tilt that left a black band)."""
    import scenelib as L
    st2 = dict(st); camd = dict(st.get("camera") or {})
    sc = float(camd.get("scale", 1.0)); cx = float(camd.get("cx", W / 2)); cy = float(camd.get("cy", H / 2))
    px = float(camd.get("pan_x") or 0.0) + drift[0]; py = float(camd.get("pan_y") or 0.0) + drift[1]
    camd["pan_x"], camd["pan_y"] = px, py
    need = 1.0
    if px > 0: need = max(need, 1 + px / max(cx, 1))
    if px < 0: need = max(need, 1 + (-px) / max(W - cx, 1))
    if py > 0: need = max(need, 1 + py / max(cy, 1))
    if py < 0: need = max(need, 1 + (-py) / max(H - cy, 1))
    if len(drift) > 2: need = max(need, 1 + drift[2] / max(1.0, min(cx, W - cx)))       # a drift keeps ONE over-scan for the whole shot
    camd["scale"] = max(sc, need * (1 + .002 * min(1.0, (abs(px) + abs(py)) / 10.0)), 1.0)   # grows with the pan: a fixed 0.2 % popped on its first frame
    st2["camera"] = camd
    return L.camera(c, st2)

def actor(st, name):
    return (st.get("actors") or {}).get(name) or {}

def cur(st, name, default=None, part=""):
    """the drawing showing now (part 'head.' / 'eyes.' for sub-drawings): drawing_b once the blend passes .5, else drawing"""
    a = actor(st, name)
    d, db, b = a.get(part + "drawing"), a.get(part + "drawing_b"), float(a.get(part + "blend") or 0.0)
    if db and b >= .5: return str(db)
    return str(d) if d is not None else default

def bl(st, name, target, part=""):
    """how far the actor is toward drawing `target` (0..1+, the Choreographer's blend; 1 if it is already the drawing); None if
    neither drawing names it"""
    a = actor(st, name)
    d, db, b = str(a.get(part + "drawing")), str(a.get(part + "drawing_b")), float(a.get(part + "blend") or 0.0)
    if db == target and d != target: return b
    if d == target: return 1.0
    return None

def chan(st, name, ch, default=None):
    v = actor(st, name).get(ch)
    try: return default if v is None else float(v)
    except Exception: return default

def ablink(st, name, f, starts=()):
    a = actor(st, name)
    if st.get("beats"): return bool(a.get("blink"))
    return any(s_ <= f < s_ + 3 for s_ in starts)

_BEATS = None
def beats_file():
    global _BEATS
    if _BEATS is None:
        _BEATS = {}
        for p in (os.environ.get("WALK_BEATS"), os.path.join(ROOT, "beats_full.json")):
            if p and os.path.exists(p):
                try: _BEATS = json.load(open(p, encoding="utf-8")); break
                except Exception: pass
    return _BEATS

def swap_at(st, actor_id, name, default):
    """global frame of the swap to drawing `name`: from beats_full.json (the key that names it, the blend midpoint), else the shot
    list's beat frame, else default"""
    bf = beats_file()
    try:
        shots = bf.get("shots", bf) if isinstance(bf, dict) else {}
        ent = shots.get(str(st["id"])) if isinstance(shots, dict) else None
        if ent is None and isinstance(shots, list):
            ent = next((s for s in shots if str(s.get("id")) == str(st["id"])), None)
        if ent:
            acts = ent.get("actors", {})
            keys = (acts.get(actor_id) or {}).get("keys", []) if isinstance(acts, dict) else []
            for k in keys:
                if str(k.get("drawing_b") or k.get("drawing")) == name:
                    f = int(k.get("f")); f = f if f >= st["f0"] else f + st["f0"]
                    return f + int(k.get("blend_frames", 0)) // 2
    except Exception:
        pass
    for b in st["shot"].get("beats", []) or []:
        for s_ in b.get("set", []) or []:
            if s_.get("id") == actor_id and s_.get("drawing") == name:
                return int(b["frame"])
    return default

def ease_io(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def ease_out(t):
    t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3

def prog(f, start, n, fn=ease_io):
    return fn((f - start) / float(n))

def breath(f, amp=3.0, period=90.0, ph=0.0):
    return amp * math.sin(2 * math.pi * (f / period) + ph)

def blinking(st, name, f, starts, n=3):
    """the beats' blink for this actor, plus our own idle blinks (life in the holds)"""
    if actor(st, name).get("blink"): return True
    return any(s_ <= f < s_ + n for s_ in starts)

def drift_px(st, amp=24.0):
    """a slow lateral drift (>= 0.5 px a frame, genius idle lesson) for locked shots; over-scanned by cam()"""
    n = max(1, st["f1"] - st["f0"]); t = st["lf"] / n
    amp = max(amp, .62 * n)                 # never below 0.6 px a frame (A's measured rule: 0.3 px/f read as still)
    return (amp * (t - .5), 0.0, amp * .5)

def step_states(name, builder, grid, deps, v=1, median=40.0):
    """grid: {key: kwargs}; one finished picture per key, the grade measured on the FIRST key and fixed for the rest"""
    def make():
        out = {}; prm = None
        for k, kw in grid.items():
            ly, Lp, oc = builder(**kw)[:3]; img, p2 = C.finish(ly, Lp, prm, median=median, occl=oc)
            if prm is None: prm = p2
            out[k] = C.rgba8(img)
        return out
    return C.kept(name, make, deps=deps, v=v)

def sprite_states(name, builder, jobs, deps, v=1, median=40.0, grade_kw=None, still=()):
    """jobs: [(kwargs, {name: 'full' | 'bare' | plane_tag})]. ROOT RULE (Critic C1/C3/C4/C5, the old arm left on screen): every plane the
    builder returns is a MOVER unless its tag is in `still`. 'bare' = the picture with no mover in it (the plate under moving sprites);
    a plane_tag sprite is finished over the bare set ALONE, so it never carries another figure's pixels, and no pose stays in the plate.
    'full' = everything (only for pictures shown whole). The grade is measured on grade_kw (the full composite) or the first job."""
    def make():
        out = {}; prm = None
        if grade_kw is not None:
            ly, Lp, oc = builder(**grade_kw)[:3]; prm = C.finish(ly, Lp, None, median=median, occl=oc)[1]
        for kw, ex in jobs:
            ly, Lp, oc, planes = builder(**kw)
            if prm is None: prm = C.finish(ly, Lp, None, median=median, occl=oc)[1]
            movers = {id(q) for t, q in planes.items() if isinstance(q, Plane) and t not in still}
            for nm, spec in ex.items():
                spec, over = spec if isinstance(spec, tuple) else (spec, None)      # (tag, body): an arm whose soft shoulder melts into
                keep = None if spec in ("full", "bare") else {id(planes[spec])}      # `body` is finished over that body, not over the set
                if over: keep.add(id(planes[over]))
                l2 = ly if spec == "full" else [l for l in ly if id(l[0]) not in movers or (keep and id(l[0]) in keep)]
                img = C.finish(l2, Lp, prm, median=median, occl=oc)[0]
                out[nm] = C.rgba8(img) if keep is None else C.sprite_of(img, planes[spec].a, pad=3)
        return out
    return C.kept(name, make, deps=deps, v=v)

_SET = {}
def same_set(key, fn):
    """the painted background planes of the last set, reused while a shot's states are baked (only the figure changes)"""
    if key not in _SET: _SET.clear(); _SET[key] = fn()
    return _SET[key]

def step(f, T):
    """(first frame, frames) -> which drawing of an in-between run shows at f: 0 before it, T[1] after it"""
    return min(T[1], max(0, f - T[0]))

NSW = 13                                # drawings of a side-to-side sway
def sway_k(u): return int(round((.5 + .5 * u) * (NSW - 1)))
def sway_u(k): return -1 + 2.0 * k / (NSW - 1)

def lerp(a, b, t): return a + (b - a) * t
def lerp2(a, b, t): return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))

_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return _MEMO[k]

def tag(c, st, f):
    """the ONE source tag, screen-fixed, on from 787 (slides in 10 f there) to the cut at 1721; drawn on every frame of 9-18"""
    if f < TAG_IN or f >= 1721: return
    # ONE entry: slides in over 10 f from 787 (the beats' own slide at 796 would restart it: a double entry)
    p = prog(f, TAG_IN, 10) if str(st["id"]) == "9" else 1.0
    if p > 0: C.source_tag(c, TAG_TEXT, TAG_LINE2, p)

def floor_z(cam_, x, ys, z0=.2, z1=60.0):
    """the floor depth z (on the line x) that projects to screen y = ys"""
    for _ in range(60):
        zm = (z0 + z1) / 2
        if cam_.pt((x, 0, zm))[1] > ys: z0 = zm
        else: z1 = zm
    return (z0 + z1) / 2

def walk_legs(p, who, x, yf, r, hy, stride, yaw, L, rd, rim, ink=10, step=.3):
    """the study people's two legs for ANY walk phase (stride in cycles, None = standing), walking toward the lens: the planted foot
    slides back evenly, the free foot lifts and comes forward. Continuous: bake 24 phases, no pose swap. Soft floor shadow under it."""
    lc = C.LEG_COL.get(who, "#4a4a50")
    p.flat(ellipse(x + r * .1, yf + r * .06, r * 1.15, r * .2), "#1c1410", alpha=.42, blur=r * .12)
    feet = []
    for sg, q0 in ((-1, 0.0), (1, .5)):
        if stride is None: fwd, up = 0.0, 0.0
        else:
            q = (stride + q0) % 1.0
            if q < .56: fwd, up = 1 - 2 * q / .56, 0.0
            else: u = (q - .56) / .44; fwd, up = -1 + 2 * ease_io(u), math.sin(math.pi * u)
        feet.append((fwd, up, sg))
    for fwd, up, sg in sorted(feet):                    # the back foot first
        k = 1 + .1 * fwd; top = (x + sg * r * .42, hy + r * 2.9)
        foot = (x + sg * r * (.45 + .05 * fwd), yf - r * .3 + fwd * r * step - up * r * .2)
        knee = ((top[0] + foot[0]) / 2 + sg * r * .06 * up, (top[1] + foot[1]) / 2 - up * r * .05)
        form(p, D.taper_poly([top, knee, foot], r * .62 * k, r * .52 * k, taper=(0, 0)), lc, light=L, shade=mix(lc, "#000000", .55), core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .2)
        WC.shoe(p, foot[0], foot[1] + r * .3, r * .32 * k, 1 if yaw >= 0 else -1, {}, L, rd, ink * .7, rim=rim, front=.8)

LAB_L, LAB_RD, LAB_RIM = (.15, -.45, .85), (0, -1), "#fff2dc"


# ============================================================================================== SHOT 9
# over the researcher's shoulder down the empty walkway: walker 1 walks toward us alone; the stripes under her foot light on 'tested'
S9_CAM = dict(eye=(0.55, 1.5, -1.6), target=(-0.2, 1.22, 20.0), f=1150.0, cx=540.0, cy=760.0)
S9_X = -0.35                  # her lane (world x: + is screen left)
S9_Z = (9.2, 6.6)             # she walks from z 9.2 to 6.6 over the shot
S9_R0 = 100.0                 # head radius at the reference depth
def _s9_cam():
    return Cam(S9_CAM["eye"], S9_CAM["target"], f=S9_CAM["f"], cx=S9_CAM["cx"], cy=S9_CAM["cy"])

def _s9_ref():
    c_ = _s9_cam(); zr = (S9_Z[0] + S9_Z[1]) / 2
    fx, fy = c_.pt((S9_X, 0, zr)); return c_, zr, fx, fy

S9_BL = ()
S9_NL = 40                    # her step cycle: the beats' 4 x 10 frames, one drawing each
def _s9_build(lit=False, stride=0.0, blink=False):
    c_ = _s9_cam(); L, rd, rim = LAB_L, LAB_RD, LAB_RIM
    lab = C.Lab(c_, lit_stripes={(i, 1) for i in (11, 12, 13)} if lit else ())
    far, near = Plane(), Plane()
    lab.paint(far, near, L)
    C.bg_glow(far, C.lab_glows(lab, k=.3))
    _, zr, fx, fy = _s9_ref()
    fig = Plane()
    hy_ = fy - S9_R0 * 4.3; sw = math.cos(2 * math.pi * stride)            # one drawing per frame of the step cycle: legs and both arms
    walk_legs(fig, "walker1", fx, fy, S9_R0, hy_, stride, 16, L, rd, rim)
    C.walker1(fig, fx, hy_, S9_R0, 16, 4, dict(look=(.05, .1), eyes="closed" if blink else "open"), L, rd, rim, ink=10, bottom=3.15)
    for sg, u in ((-1, -sw), (1, sw)):
        C.arm(fig, (fx + sg * S9_R0, hy_ + S9_R0 * 1.45), (fx + sg * S9_R0 * (1.18 - .08 * u), hy_ + S9_R0 * (2.78 + .17 * u)), C.CARD_GREEN, L, rd, rim, S9_R0 * .3, ink=10, bend=sg * .2)
    D.silhouette_rim(fig, (0, -1), "#fff4e0", width=8, k=.7)
    fg = Plane()
    C.researcher(fg, 250, 1110, 215, 52, 6, dict(eyes="closed" if blink else "open", lid=.2, look=(.75, -.15), brows="calm", mouth="flat"), L, rd, rim, bottom=5.2)
    # the clipboard edge in his near ball hand, at the bottom right of his shoulder
    C.clipboard(fg, [(420, 1560), (640, 1530), (690, 1760), (450, 1800)], L, rd, rim, state="header")
    C.ball_hand(fg, 432, 1690, 52, L, rd, rim)
    D.silhouette_rim(fg, (.3, -1), "#fff4e0", width=12, k=.8)
    occl = np.clip(fig.a + fg.a, 0, 1)
    Lp = dict(glow=[(540, 700, 700, (1, .95, .86), .12, 1.6)], haze=[(250, 900, "#fff6e6", .06)], vig=.16, sat=.9)
    layers = [(far, dict(blur=1.6, haze=.12, haze_col="#f4efe4")), (near, dict(blur=.5)), (fig, dict(blur=.4)), (fg, dict(blur=1.0))]
    return layers, Lp, occl, dict(fig=fig, fg=fg)

def _s9_states():
    jobs = [(dict(), {"plate": "bare", "res": "fg"}), (dict(lit=True), {"plate_lit": "bare"}), (dict(blink=True), {"res_bl": "fg"})]
    for k in range(S9_NL): jobs.append((dict(stride=k / S9_NL), {"w%d" % k: "fig"})); jobs.append((dict(stride=k / S9_NL, blink=True), {"w%d_bl" % k: "fig"})) if k in S9_BL else None
    return sprite_states("s9", _s9_build, jobs, deps=(_s9_build, walk_legs, C.Lab.paint, C.researcher, C.walker1, C.clipboard), v=4, median=42)

def shot9(c, f, st):
    S = _s9_states(); lf = st["lf"]; n = st["f1"] - st["f0"]
    lit = bl(st, "mat", "stripes_lit")
    if lit is None: lit = prog(f, 828, 8)
    c_, zr, fx, fy = _s9_ref()
    with cam(c, st):
        C.put(c, S["plate"])
        if lit > 0: C.put(c, S["plate_lit"], alpha=min(1.0, lit))
        # her walk: the beats' cycle (contact / pass / contact / pass on 10 f) along the lane by 'travel', scaled by depth
        t = chan(st, "walker1", "travel", lf / float(n)); z = S9_Z[0] + (S9_Z[1] - S9_Z[0]) * t
        sx, sy = c_.pt((S9_X, 0, z)); s_ = c_.depth((S9_X, 0, zr)) / c_.depth((S9_X, 0, z))
        k = lf % S9_NL
        key = "w%d" % k + ("_bl" if k in S9_BL and blinking(st, "walker1", f, (st["f0"] + 42, st["f0"] + 102)) else "")
        bob = 0.0
        c.save(); c.translate(sx - fx, sy - fy + bob); C.put_scaled(c, S[key], s_, fx, fy); c.restore()
        # the researcher's near shoulder: breathing
        rb = blinking(st, "researcher", f, (st["f0"] + 70,))
        C.put(c, S["res_bl"] if rb else S["res"], dy=chan(st, "researcher", "dy", breath(f, 3.0, 96)) * 1.2)
    tag(c, st, f)

# ============================================================================================== SHOT 10
# low by the trolley: a tower of 904 folders out of the top of the frame; it sways and he steadies it
S10_CAM = dict(eye=(0.2, 0.75, -0.5), target=(-0.6, 2.05, 12.0), f=1000.0, cx=540.0, cy=1000.0)
S10_BASE = (700.0, 965.0)          # the tower's foot on the trolley top (screen)
S10_RAISE = (917, 12)               # the steadying arm comes up over these 12 frames (hand on the tower at 929, its furthest lean)
S10_PAN = 45.0                      # the tilt is held to this: the beats' 90 px forced a 15 % over-scan that pushed the 904 under the captions

def _s10_cam():
    return Cam(S10_CAM["eye"], S10_CAM["target"], f=S10_CAM["f"], cx=S10_CAM["cx"], cy=S10_CAM["cy"])

def _tower(p, L, rd, rim, seed=10):
    """the folder tower from low: slabs narrowing as they climb (perspective toward a vanishing point high above), jittered"""
    r_ = np.random.default_rng(seed)
    bx, by = S10_BASE; vy = -2600.0
    y = by; k = 0
    while y > -40:
        sc = (y - vy) / (by - vy)                # narrower and thinner higher up
        w = 300 * sc; h = 26 * sc
        x = bx + r_.uniform(-10, 10) * sc + (by - y) * .015
        C.folder(p, x, y - h / 2, w, h, C.FOLDER_COLS[r_.integers(len(C.FOLDER_COLS))], L, rd, rim, ink=max(2, 4 * sc),
                 tab=r_.uniform(.15, .8) if r_.random() < .3 else 0)
        y -= h * .93; k += 1
    return k

def _trolley(p, L, rd, rim):
    """a steel lab trolley: top tray, lower shelf with more folders, four castors, the '904' plate on the front"""
    bx, by = S10_BASE
    top = poly([(bx - 220, by), (bx + 220, by), (bx + 240, by + 40), (bx - 240, by + 40)])
    form(p, top, "#b8bcc0", light=L, shade="#5a5e66", core=.1, spec=(.4, 12), ink=6, R=10, env=("#ffffff", "#b8bcc4", "#5a5a60"))
    for sx in (-1, 1):
        p.stroke([(bx + sx * 225, by + 40), (bx + sx * 225, by + 300)], 14, 14, "#9aa0a8", taper=(0, 0)); p.stroke([(bx + sx * 225, by + 40), (bx + sx * 225, by + 300)], 3, 3, "#ffffff", alpha=.5, taper=(0, 0))
    sh = poly([(bx - 230, by + 230), (bx + 230, by + 230), (bx + 230, by + 250), (bx - 230, by + 250)])
    form(p, sh, "#a8acb4", light=L, shade="#4a4e56", core=.1, ink=5, R=6)
    r_ = np.random.default_rng(4)
    for i in range(7):
        C.folder(p, bx - 120 + i * 40, by + 160, 34, 130, C.FOLDER_COLS[i % 7], L, rd, rim, ink=3)
    for sx in (-1, 1):
        cx_, cy_ = bx + sx * 220, by + 320
        p.multiply(ellipse(cx_, cy_ + 22, 50, 12), (.5, .42, .4), alpha=.7, blur=6)
        form(p, ellipse(cx_, cy_, 26, 26), "#2a2828", light=L, shade="#0a0a0a", ink=4, R=8)
        p.flat(ellipse(cx_, cy_, 8, 8), "#9a9a9a")
    # the plate: cream enamel with '904' in black, cap 90 px
    pl_ = poly([(bx - 150, by + 52), (bx + 150, by + 52), (bx + 150, by + 168), (bx - 150, by + 168)])
    form(p, pl_, "#f2ead6", light=L, shade="#a09478", core=.1, ink=6, R=8)
    rgb, al = C.text_image(300, 116, lambda c: c.drawString("904", 150 - C.font(108, "Arial", True).measureText("904") / 2, 96,
                                                             C.font(108, "Arial", True), skia.Paint(AntiAlias=True, Color=skia.Color4f(.12, .1, .12, 1))))
    C.warp_onto(p, rgb, al, [(bx - 150, by + 52), (bx + 150, by + 52), (bx + 150, by + 168), (bx - 150, by + 168)])
    for sx in (-1, 1): form(p, ellipse(bx + sx * 135, by + 66, 6, 6), "#a8a8a8", light=L, shade="#4a4a4a", ink=2, R=3)

def _s10_build(up=0.0, blink=False):
    """up 0..1: the ONE arm on the tower side, from hanging to the hand on the tower (the other hand rests on his coat throughout)"""
    c_ = _s10_cam(); L, rd, rim = (.1, -.2, .95), (.4, -1), LAB_RIM
    def set_():
        lab = C.Lab(c_, doors=True)
        far, near, trol, tower = Plane(), Plane(), Plane(), Plane()
        lab.paint(far, near, L)
        C.bg_glow(far, C.lab_glows(lab, k=.35, dmax=20))
        far.rgb[:] = D.glow(far.rgb, 720, 120, 700, (1, .96, .86), k=.35, falloff=1.4)       # the ceiling panels behind the tower's top
        _trolley(trol, L, rd, rim); _tower(tower, L, rd, rim)
        D.silhouette_rim(tower, (0, -1), "#fff4e0", width=10, k=.8)
        return far, near, trol, tower
    far, near, trol, tower = same_set("s10", set_)
    res = Plane()
    hx, hy, r = 300, 650, 160
    late = up >= .5
    spec = dict(eyes="closed" if blink else ("open" if late else "wide"), brows="up" if late else "raised", mouth="grit" if late else "o",
                look=(lerp(.45, .6, up), lerp(-.8, -.9, up)), lid=.1 * up)
    C.researcher(res, hx, hy, r, 28, -16, spec, L, rd, rim, bottom=6.5)
    C.tube_arm(res, [(hx - r * .8, hy + r * 1.42), (hx - r * .9, hy + r * 2.6), (hx - r * .45, hy + r * 3.45)], C.COAT, L, rd, rim, r * .3)
    sh = (hx + r * .95, hy + r * 1.7)
    a = math.radians(lerp(84, -62, up)); ln = lerp(r * 2.1, r * 2.35, up)
    fold = math.sin(math.pi * up); ln *= 1 - .66 * fold         # the arm folds on the way up, so the hand passes his chest, not the 904
    hand = (sh[0] + math.cos(a) * ln * lerp(1, .72, up), sh[1] + math.sin(a) * ln)
    mid = lerp2(sh, hand, .5); b = r * lerp(.12, .3, up)
    C.tube_arm(res, [sh, (mid[0] + b - r * .1 * fold, mid[1] + b * .5 + r * .55 * fold), hand], C.COAT, L, rd, rim, r * .3)
    D.silhouette_rim(res, (.5, -1), "#fff4e0", width=12, k=.8)
    occl = np.clip(tower.a + res.a + trol.a, 0, 1)
    Lp = dict(glow=[], haze=[(0, 700, "#fff6e6", .05)], vig=.16, sat=.9)
    layers = [(far, dict(blur=2.0, haze=.1, haze_col="#f4efe4")), (near, dict(blur=1.2)), (trol, {}), (tower, {}), (res, {})]
    return layers, Lp, occl, dict(tower=tower, res=res, trol=trol)

def _s10_states():
    n = S10_RAISE[1]
    jobs = [(dict(up=0.0), {"bare": "bare", "tower": "tower", "u0": "res"}), (dict(up=0.0, blink=True), {"u0_bl": "res"})]
    for k in range(1, n + 1): jobs.append((dict(up=ease_io(k / n)), {"u%d" % k: "res"}))
    jobs.append((dict(up=1.0, blink=True), {"u%d_bl" % n: "res"}))
    return sprite_states("s10", _s10_build, jobs, deps=(_s10_build, _tower, _trolley, C.Lab.paint, C.researcher), v=3, median=40, still=("trol",))

def shot10(c, f, st):
    S = _s10_states(); n = S10_RAISE[1]
    sw = chan(st, "tower", "rot_add", None)
    if sw is None:
        sw = 0.0; st_f = 925
        if f >= st_f - 14:
            t = f - (st_f - 14)
            sw = 3.0 * ease_io(t / 20.0) if t < 20 else 3.0 * (1 - ease_out((t - 20) / 10.0))
    st2 = dict(st); cd = dict(st.get("camera") or {}); cd["pan_y"] = float(cd.get("pan_y") or 0.0) * S10_PAN / 90.0; st2["camera"] = cd
    with cam(c, st2):
        C.put(c, S["bare"])
        bx, by = S10_BASE
        C.put_scaled(c, S["tower"], 1.0, bx, by, rot=-sw)
        k = min(n, max(0, f - S10_RAISE[0]))
        key = "u%d" % k
        if k in (0, n) and blinking(st, "researcher", f, (st["f0"] + 30, st["f0"] + 95)): key += "_bl"
        C.put(c, S[key], dy=chan(st, "researcher", "dy", breath(f, 3.0, 90)) * 1.3)
    tag(c, st, f)

# ============================================================================================== SHOT 11
# 'all the same age': walker 1 alone on the empty walkway in a party hat, blowing out the '45' candles on the cake in her hands
S11_CAM = dict(eye=(0.0, 2.75, -3.0), target=(0.0, 0.6, 9.0), f=1050.0, cx=540.0, cy=900.0)
S11_HEAD = (540.0, 655.0, 165.0)          # the hat's pompom clears the source tag (bottom y 300)
S11_CAKE = 1118.0
S11_HEM = 4.1                              # the cardigan's hem, head radii below the head centre (hip height)

def _s11_cam():
    return Cam(S11_CAM["eye"], S11_CAM["target"], f=S11_CAM["f"], cx=S11_CAM["cx"], cy=S11_CAM["cy"])

def candle_digit(p, ch, x, base_y, h, L, rd, rim, col="#4aa8d8"):
    """a number candle: the digit as a thick stroked shape standing on the cake, wick on top"""
    w = h * .62
    def draw(c):
        f_ = C.font(int(h * 1.25), "Arial Rounded MT Bold", True)
        tw = f_.measureText(ch)
        c.drawString(ch, (w * 1.4 - tw) / 2, h * 1.12, f_, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, 1)))
    rgb, al = C.text_image(int(w * 1.4), int(h * 1.3), draw)
    sub = Plane()
    m = np.zeros((H, W), np.float32)
    x0, y0 = int(x - w * .7), int(base_y - h * 1.25)
    hh, ww = al.shape
    ys, xs = slice(max(0, y0), min(H, y0 + hh)), slice(max(0, x0), min(W, x0 + ww))
    m[ys, xs] = al[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
    K.form_m(p, Mask(m, 0, 0), col, light=L, shade=mix(col, "#10204a", .5), core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=5, spec=(.3, 14), ink=6, R=h * .08)
    for k in range(3):        # candy stripes
        yy = base_y - h * (.25 + .3 * k)
        p.stroke([(x - w, yy + 14), (x + w, yy - 14)], h * .06, h * .06, "#ffffff", alpha=.55, clip=m, taper=(0, 0))
    ys_, xs_ = np.nonzero(m > .5)
    top = (float(xs_[ys_.argmin()]), float(ys_.min())) if len(xs_) else (x, base_y - h)
    p.stroke([top, (top[0] + 2, top[1] - h * .14)], 5, 3, "#2a2020", taper=(0, .3))
    return (top[0] + 2, top[1] - h * .14)

def _cake(p, L, rd, rim, cx=540.0, cy=1060.0):
    """a round cake on a plate seen from above (35 deg): cream frosting with a pink piped border, sprinkles; returns the wick tips"""
    p.multiply(ellipse(cx + 10, cy + 70, 300, 90), (.5, .42, .42), alpha=.6, blur=14)
    form(p, ellipse(cx, cy + 40, 290, 96), "#f4f0ea", light=L, shade="#a8a098", core=.1, spec=(.3, 12), ink=7, R=20)     # plate
    side = poly([(cx - 230, cy - 30), (cx + 230, cy - 30), (cx + 230, cy + 40), (cx - 230, cy + 40)])
    body = D.path_union(side, ellipse(cx, cy + 40, 230, 72))
    form(p, body, "#f6d6c8", light=L, shade="#b07a6a", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=6, ink=8, R=30)
    for k in range(14):        # drips of pink frosting down the side
        x = cx - 210 + k * 32
        p.flat(spline([(x - 12, cy - 30), (x + 12, cy - 30), (x + 8, cy - 2 + (k % 3) * 8), (x, cy + 4 + (k % 3) * 8), (x - 8, cy - 2 + (k % 3) * 8)], t=.8), "#e8789a")
    form(p, ellipse(cx, cy - 30, 230, 72), "#fbeee4", light=L, shade="#c8a89a", core=.1, grad=.6, ink=8, R=40)          # top
    for k in range(22):        # piped border
        a = k / 22 * 6.283
        form(p, ellipse(cx + math.cos(a) * 214, cy - 30 + math.sin(a) * 64, 16, 11), "#e8789a", light=L, shade="#9a3a5a", ink=3, R=6)
    r_ = np.random.default_rng(11)
    for k in range(40):
        a = r_.uniform(0, 6.283); rr = r_.uniform(0, .8)
        x, y = cx + math.cos(a) * 190 * rr, cy - 30 + math.sin(a) * 52 * rr
        ang = r_.uniform(0, 3.14)
        p.stroke([(x - 6 * math.cos(ang), y - 3 * math.sin(ang)), (x + 6 * math.cos(ang), y + 3 * math.sin(ang))], 4, 4,
                 ("#4aa8d8", "#f2c23a", "#e8506a", "#7ac86a")[k % 4], taper=(0, 0))
    tips = [candle_digit(p, "4", cx - 74, cy - 12, 150, L, rd, rim, col="#4aa8d8"), candle_digit(p, "5", cx + 78, cy - 16, 150, L, rd, rim, col="#e8506a")]
    return tips

S11_PUFF, S11_BLOW, S11_OUT = (985, 9), 1000, (1017, 9)        # cheeks fill / the blow / cheeks empty into the smile
def _s11_build(face="grin", blink=False, ck=1.0):
    c_ = _s11_cam(); L, rd, rim = (.0, -.35, .9), (0, -1), "#fff2dc"
    lab = C.Lab(c_, doors=True)
    far, near = Plane(), Plane()
    lab.paint(far, near, L)
    C.bg_glow(far, C.lab_glows(lab, k=.3, dmax=24))
    fig = Plane()
    hx, hy, r = S11_HEAD
    spec = dict(grin=dict(eyes="happy", mouth="laugh", brows="up", marks=("blush",)),
                puff=dict(eyes="closed" if blink else "open", lid=.2, mouth="o", mouth_w=.7, brows="up", look=(0, .9), marks=("blush",)),
                blow=dict(eyes="closed", mouth="o", mouth_w=.55, brows="up", marks=("blush",)),
                happy=dict(eyes="happy", mouth="smile", mouth_w=1.2, brows="up", marks=("blush",)))[face]
    if blink and face in ("grin", "happy"): spec = dict(spec, eyes="closed")
    # the same clothes as in shot 9: a hip-length cardigan with a ribbed hem, navy trousers, the cast's shoes
    walk_legs(fig, "walker1", hx, 1800.0, r, hy, None, 20, L, rd, rim, ink=12)
    bm = C.walker1(fig, hx, hy, r, 0, 18, spec, L, rd, rim, bottom=S11_HEM, hat=True)["bm"]
    hem = hy + r * S11_HEM; band = r * .3; dk = mix(C.CARD_GREEN, "#000000", .5)
    for sg in (-1, 1):
        x0, x1 = hx + sg * r * .47, hx + sg * r * 1.5
        fig.flat(poly([(x0, hem - band), (x1, hem - band), (x1, hem + 20), (x0, hem + 20)]), mix(C.CARD_GREEN, "#000000", .18), clip=bm, alpha=.85)
        fig.stroke([(x0, hem - band), (x1, hem - band)], 5, 5, dk, clip=bm, taper=(0, 0))
        for k in range(1, 15):
            x = x0 + (x1 - x0) * k / 15; fig.stroke([(x, hem - band + 5), (x, hem - 5)], 4, 4, dk, alpha=.55, clip=bm, taper=(0, 0))
    if face in ("puff", "blow") and ck > .02:          # puffed cheeks: two round swells at the cheek sides, ck 0..1 full
        for sg in (-1, 1):
            x, y, z = K.on_ball(hx, hy, r, sg * 52, -24, 0, 18)
            form(fig, ellipse(x + sg * r * .04 * ck, y, r * .2 * (.5 + .5 * ck), r * .17 * (.5 + .5 * ck)), C.SKIN, light=L, shade=C.SKIN_SH, core=.25, grad=.7, ink=0, R=r * .12)
            fig.flat(ellipse(x + sg * r * .03, y + r * .02, r * .1, r * .055), "#e8a39a", alpha=.6, blur=r * .02)
    cake = Plane()
    tips = _cake(cake, L, rd, rim, cx=540, cy=S11_CAKE)
    # her ball hands holding the plate from the sides, the cardigan sleeves coming in from the body
    for sg in (-1, 1):
        C.arm(cake, (hx + sg * r * 1.15, hy + r * 2.1), (540 + sg * 300, S11_CAKE + 40), C.CARD_GREEN, L, rd, rim, r * .32, bend=sg * .25, under=fig.a)
    D.silhouette_rim(fig, (0, -1), "#fff4e0", width=10, k=.8)
    occl = np.clip(fig.a + cake.a, 0, 1)
    Lp = dict(glow=[], haze=[(200, 700, "#fff4e4", .06)], vig=.18, sat=.92)
    layers = [(far, dict(blur=1.8, haze=.12, haze_col="#f4efe4")), (near, dict(blur=1.0)), (fig, {}), (cake, {})]
    return layers, Lp, occl, dict(fig=fig, cake=cake, tips=tips)

def _s11_states():
    jobs = [(dict(face="grin"), {"plate": "bare", "grin": "fig", "cake": ("cake", "fig")}),
            (dict(face="grin", blink=True), {"grin_bl": "fig"}),
            (dict(face="blow"), {"blow": "fig"}),
            (dict(face="happy"), {"happy": "fig"}),
            (dict(face="happy", blink=True), {"happy_bl": "fig"})]
    n = S11_PUFF[1]
    for k in range(1, n + 1): jobs.append((dict(face="puff", ck=ease_io(k / n)), {"in%d" % k: "fig"}))
    n = S11_OUT[1]
    for k in range(1, n): jobs.append((dict(face="blow" if k < n - 3 else "happy", ck=1 - ease_io(k / n)), {"out%d" % k: "fig"}))
    return sprite_states("s11", _s11_build, jobs, deps=(_s11_build, _cake, candle_digit, C.walker1, C.party_hat, C.Lab.paint, walk_legs), v=8, median=42)

def _s11_tips():
    def mk():
        c_ = _s11_cam(); return _cake(Plane(), (.0, -.35, .9), (0, -1), "#fff2dc", cx=540, cy=S11_CAKE)
    return _memo("s11tips", mk)

def flame(c, x, y, s, f, bend=0.0, out=0.0, seed=0):
    """a candle flame drawn per frame: flicker, bend from the blow, shrink to nothing when out (with a glow)"""
    if out >= 1: return
    k = (1 - out) * (1 + .08 * math.sin(f * 1.7 + seed) + .05 * math.sin(f * 3.1 + seed * 2))
    hgt, wid = s * 1.0 * k, s * .42 * (1 - out * .5)
    tipx = x + bend * s * .9 + 2 * math.sin(f * .9 + seed)
    gl = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .8, .4, .45 * (1 - out))); gl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * .6))
    c.drawCircle(x + bend * s * .4, y - hgt * .45, s * .9, gl)
    path = skia.Path(); path.moveTo(x - wid, y - hgt * .15)
    path.cubicTo(x - wid, y - hgt * .6, tipx - wid * .2, y - hgt * .8, tipx, y - hgt)
    path.cubicTo(tipx + wid * .2, y - hgt * .8, x + wid, y - hgt * .6, x + wid, y - hgt * .15)
    path.cubicTo(x + wid, y + hgt * .08, x - wid, y + hgt * .08, x - wid, y - hgt * .15)
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .62, .18, 1)))
    c.save(); c.translate(x, y - hgt * .3); c.scale(.55, .6); c.translate(-x, -(y - hgt * .3))
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .95, .7, 1))); c.restore()

def smoke(c, x, y, t, seed=0):
    """a thin wisp rising and curling, t frames after the flame went out"""
    if t < 0 or t > 50: return
    a = max(0.0, 1 - t / 50.0) * .7
    path = skia.Path(); path.moveTo(x, y)
    for i in range(1, 12):
        yy = y - i * (6 + t * .5); xx = x + math.sin(i * .7 + t * .12 + seed) * (4 + i * 2.2)
        path.lineTo(xx, yy)
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.92, .9, .88, a), Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.5)); c.drawPath(path, p)

def shot11(c, f, st):
    S = _s11_states(); lf = st["lf"]
    d = cur(st, "walker1", None)
    if d is None:
        d = "hat_grin_alone" if f < 988 else ("hat_puff" if f < 1004 else "hat_blow")
    out_b = bl(st, "cake", "candles_out")
    if out_b is None: out_b = prog(f, 1004, 8)
    ki, ko = step(f, S11_PUFF), step(f, S11_OUT)
    held = ease_io(ki / S11_PUFF[1]) * (1 - ease_io(ko / S11_OUT[1]))          # breath held: she rises 3 px and stops bobbing, eased
    dy = breath(f, 2.5, 80) * (1 - held) - 3 * held
    with cam(c, st):
        C.put(c, S["plate"])
        if ko == S11_OUT[1]: key = "happy_bl" if blinking(st, "walker1", f, (1032,)) else "happy"
        elif ko: key = "out%d" % ko
        elif f >= S11_BLOW: key = "blow"
        elif ki: key = "in%d" % ki
        else: key = "grin_bl" if blinking(st, "walker1", f, (st["f0"] + 8,)) else "grin"
        C.put(c, S[key], dy=dy)
        C.put(c, S["cake"])
        fl = chan(st, "cake", "flicker", 0.0)
        smk = chan(st, "cake", "smoke", None)
        for i, (x, y) in enumerate(_s11_tips()):
            if out_b <= 0:
                bend = -.2 if "puff" in d else 0.0
                flame(c, x, y, 44 * (1 + fl), f, bend=bend, seed=i * 2)
            else:
                flame(c, x, y, 44, f, bend=-.9, out=out_b, seed=i * 2)
                t = (smk * 40 + 4) if smk is not None and smk > 0 else (f - 1006)
                if out_b >= 1: smoke(c, x, y - 4, t, seed=i)
    tag(c, st, f)

# ============================================================================================== SHOT 12
# profile across the mat: walker 1 streaks past behind him; on 'walkers' the gust: tie up, pages fan, hair straight up
S12_CAM = dict(eye=(2.35, 1.35, 10.0), target=(-2.7, 1.05, 10.3), f=880.0, cx=540.0, cy=560.0)
S12_HEAD = (790.0, 640.0, 160.0)
S12_RUN = (1120.0, -260.0)         # her screen x from -> to (right to left, behind him)
S12_FEET_Y = 1010.0
S12_RUN_R = 78.0

def _s12_cam():
    return Cam(S12_CAM["eye"], S12_CAM["target"], f=S12_CAM["f"], cx=S12_CAM["cx"], cy=S12_CAM["cy"])

S12_GUST = (1082, 8)               # hair and tie go up over these frames
def _s12_build(g=0.0, legs="walkA", blink=False):
    c_ = _s12_cam(); L, rd, rim = (.35, -.4, .85), (-.6, -1), LAB_RIM
    lab = C.Lab(c_, doors=True)
    far, near = Plane(), Plane()
    lab.paint(far, near, L)
    C.bg_glow(far, C.lab_glows(lab, k=.3, dmax=8))
    far.rgb[:] = D.glow(far.rgb, 300, 260, 600, (1, .95, .84), k=.25, falloff=1.6)
    run = Plane()
    rx = 540.0
    C.full_fig(run, "walker1", rx, S12_FEET_Y, S12_RUN_R, -55, dict(eyes="open", lid=.3, brows="angry", mouth="flat", look=(-.8, 0)), L, rd, rim, legs=legs,
               arms=[(-1.0, 1.45, -1.6 if legs == "walkA" else -.4, 2.5 if legs == "walkA" else 3.1, -.3), (1.0, 1.45, .3 if legs == "walkA" else 1.6, 3.1 if legs == "walkA" else 2.4, .3)])
    # lean into the run: shear the figure forward (to the left) about her feet
    M = np.float32([[1, .22, -.22 * S12_FEET_Y], [0, 1, 0]])
    run.rgb = cv2.warpAffine(run.rgb, M, (W, H), flags=cv2.INTER_LINEAR); run.a = np.clip(cv2.warpAffine(run.a, M, (W, H), flags=cv2.INTER_LINEAR), 0, 1)
    res = Plane()
    hx, hy, r = S12_HEAD
    blown = g > .4
    spec = dict(eyes="squint" if blown else ("closed" if blink else "open"), lid=.1, brows="up" if blown else "calm", mouth="o" if blown else "flat", look=(-.6, 0))
    out = C.researcher(res, hx, hy, r, -52, 2, spec, L, rd, rim, bottom=6.5, hair_up=g, tie_up=1.0 if blown else 0.0)
    # both ball hands hold the clipboard against his chest (seen edge-on in profile: a slab)
    cb = poly([(hx - r * .95, hy + r * 1.85), (hx - r * .7, hy + r * 1.8), (hx - r * .55, hy + r * 3.55), (hx - r * .8, hy + r * 3.6)])
    form(res, cb, "#a8784a", light=L, shade="#5a3a20", core=.1, ink=8, R=8)
    res.stroke([(hx - r * .9, hy + r * 1.95), (hx - r * .72, hy + r * 3.45)], 6, 6, "#f8f4ea", taper=(0, 0))
    C.tube_arm(res, [(hx + r * .42, hy + r * 1.62), (hx + r * .22, hy + r * 2.75), (hx - r * .78, hy + r * 2.75)], C.COAT, L, rd, rim, r * .3)      # from his near shoulder, under the tie's line
    if not blown:
        for k in range(3):      # the three pages still on the board (they fly on the gust)
            res.stroke([(hx - r * (1.0 - k * .03), hy + r * (2.0 + k * .05)), (hx - r * (.98 - k * .03), hy + r * (3.3 - k * .05))], 4, 4, "#fbf8ee", taper=(0, 0))
    D.silhouette_rim(res, (-.6, -1), "#fff4e0", width=12, k=.8)
    D.silhouette_rim(run, (0, -1), "#fff4e0", width=8, k=.7)
    occl = np.clip(res.a + run.a, 0, 1)
    Lp = dict(glow=[], haze=[(200, 900, "#fff6e6", .05)], vig=.16, sat=.9)
    layers = [(far, dict(blur=1.6, haze=.08, haze_col="#f4efe4")), (near, dict(blur=.8)), (run, dict(blur=.6)), (res, {})]
    return layers, Lp, occl, dict(res=res, run=run)

def _s12_states():
    jobs = [(dict(legs="walkA"), {"bare": "bare", "g0": "res", "runA": "run"}),
            (dict(legs="walkB"), {"runB": "run"}),
            (dict(legs="passing", blink=True), {"runC": "run", "calm_bl": "res"})]
    for k in range(1, S12_GUST[1] + 1): jobs.append((dict(g=ease_out(k / S12_GUST[1])), {"g%d" % k: "res"}))
    return sprite_states("s12", _s12_build, jobs, deps=(_s12_build, C.Lab.paint, C.researcher, C.full_fig), v=5, median=42)

def page(c, x, y, w, ang, flut, alpha=1.0):
    """a flying sheet of paper: cream, ruled, ink edge; flut (-1..1) squashes it (it turns in the air)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1.0, max(.18, abs(flut)))
    h = w * 1.3; r = skia.Rect(-w / 2, -h / 2, w / 2, h / 2)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(.2, .15, .1, .18 * alpha)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    c.drawRect(r.makeOffset(6, 10), sh)
    c.drawRect(r, skia.Paint(AntiAlias=True, Color=skia.Color4f(.98, .96, .9, alpha)))
    for k in range(5):
        yy = -h * .3 + k * h * .14
        c.drawLine(-w * .38, yy, w * .38, yy, skia.Paint(AntiAlias=True, Color=skia.Color4f(.55, .68, .8, .8 * alpha), StrokeWidth=3))
    c.drawRect(r, skia.Paint(AntiAlias=True, Color=skia.Color4f(.2, .15, .17, alpha), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    c.restore()

def speed_lines(c, x0, x1, y, n=6, seed=0, alpha=.8, h=300):
    """the streak trail behind the runner: warm-white tapered lines and a soft smear"""
    r_ = np.random.default_rng(seed)
    for k in range(n):
        yy = y - h * .1 - r_.uniform(0, h); ln = r_.uniform(.5, 1.0) * (x1 - x0)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .97, .9, alpha * r_.uniform(.5, .9)), StrokeWidth=r_.uniform(5, 10), StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(x0, yy, x0 + ln, yy, p)

def shot12(c, f, st):
    S = _s12_states(); lf = st["lf"]
    g_f = 1085 if st.get("beats") else 1083            # the blend midpoint of the beats' gust ramp (1082 -> 1088)
    dx = chan(st, "walker1", "dx", None)
    if dx is None: dx = 1400 - 2800 * min(1, max(0, (f - 1066) / 28.0)) if f >= 1066 else 1400
    with cam(c, st, drift=drift_px(st, 30)):
        C.put(c, S["bare"])
        x = 540 + dx
        if -700 < x < 1700:
            d = cur(st, "walker1", "fast_streak")
            spr = S["runC"] if d.endswith("_c") else (S["runB"] if d.endswith("_b") else S["runA"])
            speed_lines(c, x + 120, x + 560, S12_FEET_Y - 120, n=7, seed=(f // 2) % 5, h=330)
            for k in (2, 1):           # after-images
                C.put(c, spr, dx=x - 540 + k * 95, alpha=.2 / k)
            C.put(c, spr, dx=x - 540)
        k = step(f, S12_GUST); j = f - S12_GUST[0]
        key = "calm_bl" if k == 0 and blinking(st, "researcher", f, (st["f0"] + 14,)) else "g%d" % k
        C.put(c, S[key], dx=-9 * math.sin(j / 3.2) * math.exp(-j / 7.0) if j > 0 else 0.0,
              dy=chan(st, "researcher", "dy", breath(f, 2.5, 80)) * (1 - k / S12_GUST[1]))
        if f >= g_f:          # three pages fan off the board on the gust and flutter down
            hx, hy, r = S12_HEAD
            k = f - g_f
            for i, (vx, vy, sp, ph) in enumerate(((-24, -30, 11, 0), (-30, -20, -14, 1.3), (-18, -38, 8, 2.1))):
                tt = k / 60.0
                x = hx - r * .9 + vx * k * math.exp(-k / 22.0) - 120 * tt * tt
                y = hy + r * 2.6 + vy * k * math.exp(-k / 9.0) + 1.6 * max(0, k - 10) ** 1.25
                page(c, x, min(y, 1250), 120, sp * k * .6 + ph * 30, math.cos(k / 5.0 + ph))
    tag(c, st, f)

# ============================================================================================== SHOT 13
# high over the clipboard, his face beyond it: '+16' then 'IQ POINTS' written and circled, hair still straight up
S13_CAM = dict(eye=(0.0, 2.6, -1.0), target=(0.0, 0.0, 5.0), f=900.0, cx=540.0, cy=700.0)
S13_HEAD = (560.0, 595.0, 155.0)          # the hair tuft clears the source tag (bottom y ~295) on every frame of the push
S13_QUAD = [(255, 800), (825, 778), (885, 1238), (215, 1260)]
S13_REST = (836.0, 935.0)                 # the pen tip at rest: the hand is beside the board, clear of the lettering
S13_ELBOW = (942.0, 1205.0)               # the writing arm's elbow, right of the board (the upper arm goes behind the board)
S13_T = (1168, 1179, 1183, 1193, 1197, 1217)   # the beats within 1 f: '+16' on, off, 'IQ POINTS' on, off, circle on, off (4 f for each hop of the hand)
S13_GO = 10                               # frames the hand takes from rest to the paper and back
S13_W1 = [k / 6 for k in range(1, 7)]
S13_W2 = [k / 7 for k in range(1, 8)]
S13_CI = [k / 14 for k in range(1, 15)]

def _s13_cam():
    return Cam(S13_CAM["eye"], S13_CAM["target"], f=S13_CAM["f"], cx=S13_CAM["cx"], cy=S13_CAM["cy"])

def _s13_build(clip=("header", 0, 0, 0), blink=False, only="all", tip=S13_REST):
    """only: 'all' (the graded reference) | 'none' (bare plate) | 'res' | 'cb' | 'hand': each moving part baked alone, so no sprite
    carries another one's pixels"""
    c_ = _s13_cam(); L, rd, rim = (.1, -.5, .85), (0, -1), LAB_RIM
    res, cb, hand = Plane(), Plane(), Plane()
    def set_():
        far, near = Plane(), Plane(); lab = C.Lab(c_, doors=True)
        lab.paint(far, near, L)
        C.bg_glow(far, C.lab_glows(lab, k=.3, dmax=12))
        far.rgb[:] = D.glow(far.rgb, 560, 260, 600, (1, .95, .84), k=.3, falloff=1.5)
        return far, near
    far, near = same_set("s13", set_)
    hx, hy, r = S13_HEAD
    if only in ("all", "res"):
        C.researcher(res, hx, hy, r, 6, 26, dict(eyes="closed" if blink else "open", lid=.4, brows="calm", mouth="flat", look=(0, .55)), L, rd, rim,
                     bottom=6.5, hair_up=1.0, glasses_low=.15)
        C.arm(res, (hx - r * 1.05, hy + r * 1.75), (236, 1050), C.COAT, L, rd, rim, r * .3, bend=.2)      # goes behind the board
        ex, ey = S13_ELBOW; w = r * .3 * 1.25                 # the writing arm's upper half: shoulder -> elbow, behind the board
        up = D.path_union(D.taper_poly([(hx + r * .95, hy + r * 1.85), (ex - 40, ey - 190), (ex, ey)], w * 2, w * 2, taper=(0, 0)), ellipse(ex, ey, w, w))
        form(res, up, C.COAT, light=L, shade=mix(C.COAT, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=6, ink=12, R=w)
        D.silhouette_rim(res, (0, -1), "#fff4e0", width=12, k=.85)
    if only in ("all", "cb"):
        st_, w1, w2, ci = clip
        C.clipboard(cb, S13_QUAD, L, rd, rim, state=st_, w1=w1, w2=w2, circ=ci)
        C.ball_hand(cb, 232, 1050, r * .3, L, rd, rim)          # his left ball hand grips the board's edge in every state
    if only in ("all", "hand"):
        h = (tip[0] + 90, tip[1] + 72)
        C.pen(hand, tip, 40, 150, L, rd, rim)
        C.tube_arm(hand, [S13_ELBOW, lerp2(S13_ELBOW, h, .5), h], C.COAT, L, rd, rim, r * .3, join=False)
    occl = np.clip(res.a + cb.a + hand.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.16, sat=.92)
    layers = [(far, dict(blur=2.2, haze=.1, haze_col="#f4efe4")), (near, dict(blur=1.6)), (res, {}), (cb, {}), (hand, {})]
    return layers, Lp, occl, dict(res=res, cb=cb, hand=hand)

def _s13_states():
    jobs = [(dict(only="none"), {"plate": "full"}), (dict(only="res"), {"res": "res"}), (dict(only="res", blink=True), {"res_bl": "res"}),
            (dict(only="cb"), {"cb_h": "cb"})]
    for i, w in enumerate(S13_W1): jobs.append((dict(clip=("plus16", w, 0, 0), only="cb"), {"cb_a%d" % i: "cb"}))
    for i, w in enumerate(S13_W2): jobs.append((dict(clip=("plus16", 1, w, 0), only="cb"), {"cb_b%d" % i: "cb"}))
    for i, w in enumerate(S13_CI): jobs.append((dict(clip=("plus16_circled", 1, 1, w), only="cb"), {"cb_c%d" % i: "cb"}))
    jobs.append((dict(only="hand"), {"hand": "hand"}))
    for f in range(S13_T[0] - S13_GO + 1, S13_T[5] + S13_GO): jobs.append((dict(only="hand", tip=_s13_tip(f)), {"h%d" % f: "hand"}))
    return sprite_states("s13", _s13_build, jobs, deps=(_s13_build, _s13_tip, C.clipboard, C.researcher), v=7, median=42, grade_kw=dict(only="all"))

def _s13_prog(f):
    """(w1, w2, circle) at frame f, on the beats' frames"""
    a, b, c, d, e, g = S13_T; cl = lambda t: min(1.0, max(0.0, t))
    t = cl((f - e) / (g - e)); ci = .6 * t + .4 * ease_io(t)          # near-even speed: a cubic ease whipped the hand round
    return cl((f - a) / (b - a)), cl((f - c) / (d - c)), ci

def _s13_tip(f):
    """where the pen tip is at frame f: at rest -> eased to the paper -> follows the strokes, hopping between them -> eased back"""
    a, b, c, d, e, g = S13_T
    def P(mk, w):          # the first few % of a stroke have no pen point yet: use the first one that has
        def go():
            q = None; u = min(.985, max(.02, w))          # (a finished stroke has none either)
            while q is None: q = C.clip_pen_point(S13_QUAD, *mk(u)); u += .01
            return float(q[0]), float(q[1])
        return _memo(("s13p", mk(min(.985, max(.02, w)))), go)
    p1 = lambda w: P(lambda u: ("plus16", u, 0, 0), w)
    p2 = lambda w: P(lambda u: ("plus16", 1, u, 0), w)
    p3 = lambda w: P(lambda u: ("plus16_circled", 1, 1, u), w)
    w1, w2, ci = _s13_prog(f)
    if f <= a: return lerp2(S13_REST, p1(0), ease_io((f - a + S13_GO) / S13_GO))
    if f <= b: return p1(w1)
    if f < c: return lerp2(p1(1), p2(0), ease_io((f - b) / (c - b)))
    if f <= d: return p2(w2)
    if f < e: return lerp2(p2(1), p3(0), ease_io((f - d) / (e - d)))
    if f <= g: return p3(ci)
    return lerp2(p3(1), S13_REST, ease_io((f - g) / S13_GO))

def shot13(c, f, st):
    S = _s13_states()
    w1, w2, ci = _s13_prog(f)
    up = lambda t, A: min(len(A) - 1, max(0, int(math.ceil(t * len(A) - 1e-6)) - 1))
    key = "cb_c%d" % up(ci, S13_CI) if ci > 0 else ("cb_b%d" % up(w2, S13_W2) if w2 > 0 else ("cb_a%d" % up(w1, S13_W1) if w1 > 0 else "cb_h"))
    with cam(c, st):
        C.put(c, S["plate"])
        blk = blinking(st, "researcher", f, (st["f0"] + 20, st["f0"] + 104))
        C.put(c, S["res_bl"] if blk else S["res"], dy=chan(st, "researcher", "dy", breath(f, 2.0, 90)))
        C.put(c, S[key])
        C.put(c, S.get("h%d" % f) or S["hand"])          # ONE pen hand, its sleeve joined to the elbow on every frame
    tag(c, st, f)

# ============================================================================================== SHOT 14
# low from the mat's far end: the fast lane empty (a page settling), walker 2 strolling his lane with a wave, the researcher glances
S14_CAM = dict(eye=(0.25, 0.75, 21.6), target=(0.0, 1.38, 0.0), f=950.0, cx=540.0, cy=1085.0)
S14_W = (279.0, 1513.0, 190.0)       # walker 2 at his NEAREST (screen x, soles y, head radius): hair clears the tag, shoes pass below the captions
S14_D = (2.25, 1.78)                 # his distance from the lens, start -> end: he really comes toward us
S14_R = (825.0, 1495.0, 134.0)       # the researcher, standing beside the lane
S14_LEG = 5.15                       # head centre to soles, in head radii
S14_CYC = 48.0                       # frames per two steps (the beats' 4 x 12)
S14_NL, S14_NW = 48, 13              # drawings of the legs (one per frame of the cycle) / of each swinging arm
S14_EYES = (1281, 9)                 # 'SLOW-est': only his eyes slide to walker 2, over these frames

def _s14_cam():
    return Cam(S14_CAM["eye"], S14_CAM["target"], f=S14_CAM["f"], cx=S14_CAM["cx"], cy=S14_CAM["cy"])

def _s14_build(stride=0.0, wave=0.0, swing=0.0, look=0.0, blink=False, only="all"):
    """movers, each baked alone: res | legs | fig (body + head) | arm (the wave) | arm2 (the swinging arm)"""
    c_ = _s14_cam(); L, rd, rim = (-.1, -.4, .9), (0, -1), LAB_RIM
    def set_():
        lab = C.Lab(c_, doors=True); lab.MAT_Z1 = 21.4
        far, near = Plane(), Plane(); lab.paint(far, near, L)
        C.bg_glow(far, C.lab_glows(lab, k=.35, dmax=22)); return far, near
    far, near = same_set("s14", set_)
    res, legs, fig, arm_, arm2 = Plane(), Plane(), Plane(), Plane(), Plane()
    if only in ("all", "res"):
        rx, ry, rr = S14_R; hy = ry - rr * S14_LEG
        walk_legs(res, "researcher", rx, ry, rr, hy, None, -30, L, rd, rim)
        C.researcher(res, rx, hy, rr, -30, 4, dict(eyes="closed" if blink else "open", lid=.15, brows="calm", mouth="flat", look=(lerp(.7, -.85, look), .1 * look)),
                     L, rd, rim, ink=10, bottom=3.15, hair_up=1.0)
        for sh, hd, b in (((-.95, 1.5), (-.95, 2.95), -.12), ((.95, 1.5), (1.02, 2.95), .12)):
            C.arm(res, (rx + sh[0] * rr, hy + sh[1] * rr), (rx + hd[0] * rr, hy + hd[1] * rr), C.COAT, L, rd, rim, rr * .3, ink=10, bend=-b)
        D.silhouette_rim(res, (0, -1), "#fff4e0", width=9, k=.8)
    fx, fy, r = S14_W; hy = fy - r * S14_LEG
    if only in ("all", "legs"): walk_legs(legs, "walker2", fx, fy, r, hy, stride, 18, L, rd, rim)
    if only in ("all", "fig", "arm", "arm2"):
        C.walker2(fig, fx, hy, r, 18, 4, dict(eyes="closed" if blink else "open", lid=.08, look=(.15, .05), mouth="smile", mouth_w=1.15, brows="up", marks=("blush",)), L, rd, rim, ink=10, bottom=3.15)
        body = fig.a.copy(); D.silhouette_rim(fig, (0, -1), "#fff4e0", width=10, k=.8)
        # the wave: elbow down at his own side, the hand beside his own shoulder (well clear of the researcher)
        if only != "arm2": C.tube_arm(arm_, [(fx + r * .92, hy + r * 1.5), (fx + r * 1.22, hy + r * 2.25), (fx + r * (1.27 + .09 * wave), hy + r * (.95 + .03 * abs(wave)))],
                                      C.PLAID, L, rd, rim, r * .3, ink=10, under=body)
        if only != "arm": C.tube_arm(arm2, [(fx - r * .92, hy + r * 1.5), (fx - r * 1.06, hy + r * (2.2 + .02 * swing)), (fx - r * (.96 - .05 * swing), hy + r * (2.85 + .13 * swing))],
                                     C.PLAID, L, rd, rim, r * .3, ink=10, under=body)
    occl = np.clip(res.a + fig.a + arm_.a + legs.a, 0, 1)
    Lp = dict(glow=[], haze=[(300, 900, "#fff6e6", .06)], vig=.16, sat=.92)
    layers = [(far, dict(blur=1.8, haze=.12, haze_col="#f4efe4")), (near, dict(blur=.4)), (res, dict(blur=.4)), (legs, {}), (fig, {}), (arm2, {}), (arm_, {})]
    return layers, Lp, occl, dict(res=res, legs=legs, fig=fig, arm=arm_, arm2=arm2)

def _s14_states():
    jobs = [(dict(only="none"), {"bare": "bare"}), (dict(only="fig"), {"fig": "fig"}), (dict(only="fig", blink=True), {"fig_bl": "fig"}),
            (dict(only="res", blink=True), {"r_bl": "res"})]
    n = S14_EYES[1]
    for k in range(n + 1): jobs.append((dict(only="res", look=ease_io(k / n)), {"r%d" % k: "res"}))
    for k in range(S14_NL): jobs.append((dict(only="legs", stride=k / S14_NL), {"l%d" % k: "legs"}))
    for k in range(S14_NW):
        u = -1 + 2.0 * k / (S14_NW - 1)
        jobs += [(dict(only="arm", wave=u), {"a%d" % k: ("arm", "fig")}), (dict(only="arm2", swing=u), {"b%d" % k: ("arm2", "fig")})]
    return sprite_states("s14", _s14_build, jobs, deps=(_s14_build, walk_legs, C.Lab.paint, C.walker2, C.researcher), v=10, median=42, grade_kw=dict(only="all"))

def shot14(c, f, st):
    S = _s14_states(); lf = st["lf"]; n = st["f1"] - st["f0"]; c_ = _s14_cam(); fx, fy, r = S14_W
    with cam(c, st):
        C.put(c, S["bare"])
        # the researcher: he keeps his 3/4 stance, only his eyes slide to walker 2
        k = min(S14_EYES[1], max(0, f - S14_EYES[0]))
        rk = "r_bl" if blinking(st, "researcher", f, (st["f0"] + 24, 1330)) else "r%d" % k
        C.put(c, S[rk])
        # the page settling onto the mat in front of them (20 f from the cut)
        t = min(1.0, lf / 20.0)
        page(c, 700 + 60 * (1 - t), 1660 - 260 * (1 - ease_out(t)), 170, 70 + 30 * (1 - t) + 4 * math.sin(lf * .3) * (1 - t), .34 + .6 * (1 - t) * abs(math.cos(lf * .25)))
        # walker 2: scaled by his distance about the horizon; legs, arms and bob run on one continuous step phase
        d = lerp(S14_D[0], S14_D[1], lf / float(n - 1)); s_ = S14_D[1] / d
        hz = 1113.0; ph = lf / S14_CYC; k = int(round(ph * S14_NL)) % S14_NL
        bob = -r * .035 * math.cos(4 * math.pi * (ph - .02))
        arm = lambda u: int(round((.5 + .5 * u) * (S14_NW - 1)))
        c.save(); c.translate(540 - 540 * s_, hz - hz * s_); c.scale(s_, s_)
        C.put(c, S["l%d" % k])
        C.put(c, S["fig_bl" if blinking(st, "walker2", f, (st["f0"] + 38,)) else "fig"], dy=bob)
        C.put(c, S["b%d" % arm(-math.cos(2 * math.pi * ph))], dy=bob)
        C.put(c, S["a%d" % arm(math.sin(2 * math.pi * lf / 44.0))], dy=bob)
        c.restore()
    tag(c, st, f)


# ============================================================================================== THE EXIT CORRIDOR (15, 16, 18)
EXIT_ZF = 9.5                      # the end wall with the glass exit door
DOOR_X = (-0.8, -2.0)              # free (handle) edge -> hinge edge, world x (screen right of the lens)
DOOR_H = 2.25
WC = C.WC
ZL, ZRD, ZRIM = (-.25, -.45, .82), (.85, -.55), "#fff0d0"     # warm fill from the lens side; the rim from the daylit door

def exit_set(c_, far, near, L, open_t=0.0, door=True):
    """the exit corridor (EXIT palette, no mat) ending in the glass door; open_t 0..1 swings the leaf toward the lens (PULL)"""
    lab = C.Lab(c_, pal=C.EXIT, mat=False, window=False, doors=False, props=False)      # props hung on this short wall like stickers
    lab.ZF = EXIT_ZF
    lab.paint(far, near, L)
    # the door opening (the bright outside), the frame, then the leaf
    o = [c_.pt((x, y, EXIT_ZF))[:2] for x, y in ((DOOR_X[0] + .08, DOOR_H + .08), (DOOR_X[1] - .08, DOOR_H + .08), (DOOR_X[1] - .08, 0), (DOOR_X[0] + .08, 0))]
    op = poly(o)
    C.outside_view(far, op, ((o[0][0] + o[1][0]) / 2, o[0][1]), ((o[2][0] + o[3][0]) / 2, o[2][1]))
    q = [c_.pt((x, y, EXIT_ZF - .01))[:2] for x, y in ((DOOR_X[0] + .14, DOOR_H + .14), (DOOR_X[1] - .14, DOOR_H + .14), (DOOR_X[1] - .14, 0), (DOOR_X[0] + .14, 0))]
    out = None
    if door:
        th = math.radians(36 * open_t); wd = DOOR_X[0] - DOOR_X[1]
        fx, fz = DOOR_X[1] + wd * math.cos(th), EXIT_ZF - wd * math.sin(th)
        def P(x, y, z): return c_.pt((x, y, z))[:2]
        leaf = [P(fx, DOOR_H, fz), P(DOOR_X[1], DOOR_H, EXIT_ZF), P(DOOR_X[1], 0, EXIT_ZF), P(fx, 0, fz)]
        hx0 = DOOR_X[1] + wd * .9 * math.cos(th); hz0 = EXIT_ZF - wd * .9 * math.sin(th)
        h0, h1 = P(hx0, 1.25, hz0 - .04), P(hx0, .85, hz0 - .04)
        sw = float(max(10.0, abs(P(hx0, 1.0, hz0)[0] - P(hx0 + .03, 1.0, hz0)[0])))
        sg = [P(DOOR_X[1] + wd * u * math.cos(th), y, EXIT_ZF - wd * u * math.sin(th) - .02) for u, y in ((.82, 1.5), (.38, 1.5), (.38, 1.3), (.82, 1.3))]
        out = C.glass_door(near, leaf, L, ZRD, ZRIM, handle=((h0[0] + h1[0]) / 2, h0[1], h1[1], sw), sign=sg, frame_w=max(14, 30 * (1 - open_t * .5)))
        out["handle"] = ((h0[0] + h1[0]) / 2, (h0[1] + h1[1]) / 2)
    # the door frame (aluminium posts and head)
    for (a, b) in (((DOOR_X[0] + .14, DOOR_X[0]), None), ((DOOR_X[1] - .14, DOOR_X[1]), None)):
        x0, x1 = a
        fr = poly([c_.pt((x0, DOOR_H + .14, EXIT_ZF - .02))[:2], c_.pt((x1, DOOR_H + .14, EXIT_ZF - .02))[:2], c_.pt((x1, 0, EXIT_ZF - .02))[:2], c_.pt((x0, 0, EXIT_ZF - .02))[:2]])
        form(near, fr, C.ALU, light=L, shade=C.ALU_SH, core=.1, ink=7, R=8)
    hd = poly([c_.pt((DOOR_X[0] + .14, DOOR_H + .14, EXIT_ZF - .02))[:2], c_.pt((DOOR_X[1] - .14, DOOR_H + .14, EXIT_ZF - .02))[:2],
               c_.pt((DOOR_X[1] - .14, DOOR_H, EXIT_ZF - .02))[:2], c_.pt((DOOR_X[0] + .14, DOOR_H, EXIT_ZF - .02))[:2]])
    form(near, hd, C.ALU, light=L, shade=C.ALU_SH, core=.1, ink=7, R=8)
    # a green EXIT box over the door
    ex = [c_.pt((x, y, EXIT_ZF - .03))[:2] for x, y in ((-1.1, 2.75), (-1.7, 2.75), (-1.7, 2.5), (-1.1, 2.5))]
    form(near, poly(ex), "#3aa060", light=L, shade="#1a5a30", core=.1, ink=6, R=6)
    def draw(cv):
        f_ = C.font(110, "Arial", True); tw = f_.measureText("EXIT")
        cv.drawString("EXIT", 200 - tw / 2, 118, f_, skia.Paint(AntiAlias=True, Color=skia.Color4f(.95, 1, .95, 1)))
    rgb, al = C.text_image(400, 160, draw); C.warp_onto(near, rgb, al, [(ex[0][0] - 6, ex[0][1] + 4), (ex[1][0] + 6, ex[1][1] + 4), (ex[2][0] + 6, ex[2][1] - 4), (ex[3][0] - 6, ex[3][1] - 4)])
    glows = C.lab_glows(lab, k=.22, dmax=8)
    dc = c_.pt(((DOOR_X[0] + DOOR_X[1]) / 2, 1.2, EXIT_ZF))
    glows.append((dc[0], dc[1], 520, (1, .95, .8), .42, 1.3))
    return lab, out, glows, op

def zombie_tint(p, hx, hy, r, k=1.0, below=True):
    """the phone's cold light on the underside of his face (clipped to the head disc)"""
    m = rast(ellipse(hx, hy, r * .98, r * .98)).full()
    p.flat(ellipse(hx, hy + r * .55, r * .85, r * .6), "#8fd0ff", alpha=.38 * k, clip=m, blur=r * .25)

def phone_glow(c, x, y, rad, k):
    """the screen's glow, drawn per frame (screen blend) so the notification pulse can breathe"""
    if k <= 0: return
    pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
    pt.setShader(skia.GradientShader.MakeRadial((x, y), rad, [skia.Color4f(.55, .85, 1, .55 * k), skia.Color4f(.4, .7, 1, .18 * k), skia.Color4f(.4, .7, 1, 0)], [0, .45, 1]))
    c.drawCircle(x, y, rad, pt)

def zphone(s, ang=-18, glow=True, L=ZL):
    return lambda p, h: WC.phone(p, h[0] - 8, h[1] - s * .32, s, L, ZRD, ang=ang, glow=glow)


# ============================================================================================== SHOT 15
S15_CAM = dict(eye=(0.5, 2.45, 6.6), target=(-0.1, 1.0, 9.5), f=900.0, cx=540.0, cy=760.0)
S15_HEAD = (380.0, 880.0, 212.0)
S15_X = (320.0, 420.0)          # his head x over the walk (travel 0 -> 1)
def _s15_cam():
    return Cam(S15_CAM["eye"], S15_CAM["target"], f=S15_CAM["f"], cx=S15_CAM["cx"], cy=S15_CAM["cy"])

S15_STOP = (1417, 11)           # he stops and lifts the phone over these frames
S15_U = lambda f: math.sin(2 * math.pi * (f - 1364) / 28.0 - math.pi / 2)          # the shuffle's sway (the beats' 2 x 14 frames), continuous
def _s15_build(u=0.0, stop=0.0):
    """u -1..1: the shuffle's side-to-side lean; stop 0..1: upright, phone lifted, reading"""
    c_ = _s15_cam(); L = ZL
    def set_():
        far, near = Plane(), Plane(); C.bg_glow(far, exit_set(c_, far, near, L)[2]); return far, near
    far, near = same_set("s15", set_)
    zp = Plane()
    hx, hy, r = S15_HEAD
    u = u * (1 - stop); hdx = 5 * u
    spec = WC.SP(mouth="flat", lid=lerp(.5, .3, stop), look=(0, 1), brows="calm" if stop < .5 else "raised")
    hand = lerp2((hx + r * .95, hy + r * 2.05), (hx + r * 1.0, hy + r * 1.75), stop)
    WC.person(zp, "zombie", hx, hy, r, 24, lerp(22, 20, stop), spec, L, ZRD, rim=ZRIM, bottom=(1990 - hy) / r, lean=.04 * u, head_dx=hdx,
              arms=[dict(sh="far", hand=(hand[0] - r * .55, hand[1] + r * .1), bend=-.3, front=False),
                    dict(sh="near", hand=hand, bend=.45, hold_under=zphone(lerp(150, 165, stop), -12), before_head=False)])
    zombie_tint(zp, hx + hdx, hy, r, lerp(.7, 1.0, stop))
    D.silhouette_rim(zp, ZRD, ZRIM, width=14, k=.9)
    # the floor shadow (he is near; it falls toward the lens)
    occl = np.clip(zp.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.18, sat=.92)
    layers = [(far, dict(blur=2.4, haze=.12, haze_col="#f2efe2")), (near, dict(blur=1.6)), (zp, {})]
    return layers, Lp, occl, dict(z=zp)

def _s15_states():
    jobs = [(dict(), {"bare": "bare"})]
    for k in range(NSW): jobs.append((dict(u=sway_u(k)), {"u%d" % k: "z"}))
    n = S15_STOP[1]
    for k in range(1, n + 1): jobs.append((dict(u=S15_U(S15_STOP[0]), stop=ease_io(k / n)), {"s%d" % k: "z"}))
    return sprite_states("s15", _s15_build, jobs, deps=(_s15_build, exit_set, C.glass_door, C.outside_view, WC.person), v=3, median=38)

def shot15(c, f, st):
    S = _s15_states()
    tr = .8 * min(1.0, (f - st["f0"]) / 53.0) + .04 * ease_out((f - 1417) / 14.0)          # he settles out of the walk
    gl = chan(st, "zombie", "glow", 0.0)
    hx, hy, r = S15_HEAD
    x = S15_X[0] + (S15_X[1] - S15_X[0]) * tr
    s_ = 1.0 - .08 * tr                     # walking away from us toward the door: a touch smaller
    with cam(c, st):
        C.put(c, S["bare"])
        k = step(f, S15_STOP); sm = ease_io(k / S15_STOP[1])
        key = "s%d" % k if k else "u%d" % sway_k(S15_U(f))
        bob = (3 + 3 * math.cos(4 * math.pi * (f - 1364) / 28.0)) * (1 - sm) + breath(f, 1.5, 90) * sm
        c.save(); c.translate(x - hx, bob); C.put_scaled(c, S[key], s_, hx, 1990); c.restore()
        # the phone screen: always a little lit; the notification pulse (glow) flares it
        px = x + r * lerp(.95, 1.0, sm) * s_; py = 1990 - (1990 - (hy + r * lerp(2.05, 1.75, sm) - 48)) * s_ + bob
        phone_glow(c, px, py, 210 + 120 * gl, .35 + .65 * gl)
    tag(c, st, f)


# ============================================================================================== SHOT 16
S16_CAM = dict(eye=(0.35, 1.55, 6.9), target=(-0.75, 1.45, 9.5), f=950.0, cx=540.0, cy=760.0)
S16_HEAD = (470.0, 840.0, 225.0)
def _s16_cam():
    return Cam(S16_CAM["eye"], S16_CAM["target"], f=S16_CAM["f"], cx=S16_CAM["cx"], cy=S16_CAM["cy"])

S16_GO = (1478, 12)             # the thought leaves over these 12 frames (the beats' turn, 1480-1490, centred on 'MEM-ory')
def _s16_build(t=0.0, lid=0.0):
    """t 0..1: look_up -> forget_blank (eyes come down to nothing, the head levels, the ONE raised hand sinks a little)"""
    c_ = _s16_cam(); L = ZL
    def set_():
        far, near = Plane(), Plane(); glows = exit_set(c_, far, near, L)[2]; C.bg_glow(far, glows); return far, near
    far, near = same_set("s16", set_)
    zp = Plane(); hx, hy, r = S16_HEAD
    spec = WC.SP(mouth="flat", lid=max(lerp(.15, .2, t), lid), look=(.75 * (1 - t), -.75 * (1 - t)), brows="calm", eyes="closed" if lid > .85 else "open")
    hand = lerp2((820, 960), (805, 1000), t)
    WC.person(zp, "zombie", hx, hy, r, 22, -6 * (1 - t), spec, L, ZRD, rim=ZRIM, bottom=(1990 - hy) / r,
              arms=[dict(sh="far", hand=(hx - r * .2, hy + r * 3.6), bend=-.2, front=False, hold_under=zphone(150, 160, glow=True)),
                    dict(sh="near", hand=hand, bend=.55, before_head=False)])
    zombie_tint(zp, hx, hy, r, .35)
    D.silhouette_rim(zp, ZRD, ZRIM, width=14, k=.9)
    occl = np.clip(zp.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.18, sat=.92)
    layers = [(far, dict(blur=3.0, haze=.12, haze_col="#f2efe2")), (near, dict(blur=2.2)), (zp, {})]
    return layers, Lp, occl, dict(z=zp)

def _s16_states():
    n = S16_GO[1]
    jobs = [(dict(t=0.0), {"plate": "bare", "t0": "z"}), (dict(t=0.0, lid=1.0), {"up_bl": "z"})]
    for k in range(1, n + 1): jobs.append((dict(t=ease_io(k / n)), {"t%d" % k: "z"}))
    jobs += [(dict(t=1.0, lid=.6), {"half": "z"}), (dict(t=1.0, lid=1.0), {"shut": "z"})]
    return sprite_states("s16", _s16_build, jobs, deps=(_s16_build, exit_set, C.glass_door, WC.person), v=3, median=38)

def shot16(c, f, st):
    S = _s16_states(); n = S16_GO[1]
    k = min(n, max(0, f - S16_GO[0])); key = "t%d" % k
    lids = chan(st, "zombie", "lids", 0.0)
    if k == n and lids > .75: key = "shut"
    elif k == n and lids > .3: key = "half"
    if k == 0 and blinking(st, "zombie", f, (st["f0"] + 8,)): key = "up_bl"
    with cam(c, st, drift=drift_px(st, 28)):
        C.put(c, S["plate"])
        C.put(c, S[key], dy=chan(st, "zombie", "dy", breath(f, 2.0, 90)))
    tag(c, st, f)


# ============================================================================================== SHOT 17
S17_HEAD = (650.0, 740.0, 320.0)
S17_GLASS_X = 470.0
def _s17_build(fog=0.0):
    L, rd, rim = ZL, (-.9, -.4), ZRIM
    bg = Plane()
    # behind him (right of the glass): the dim corridor, very soft (a close lens)
    bg.grad(poly([(0, 0), (W, 0), (W, H), (0, H)]), [(0, C.EXIT["ceil"]), (.42, C.EXIT["wall"]), (.43, mix(C.EXIT["wain"], "#ffffff", .3)),
             (.45, C.EXIT["wain"]), (.8, C.EXIT["wain"]), (.81, C.EXIT["skirt"]), (.83, C.EXIT["floor"]), (1, C.EXIT["floor"])], (0, 0), (0, H))
    form(bg, poly([(860, 300), (1000, 300), (1000, 1500), (860, 1500)]), C.EXIT["door"] if "door" in C.EXIT else "#9a7a5a", light=L, shade="#4a3a2a", core=.1, ink=6, R=10)
    # the glass (left): outside daylight, the PULL sticker, glare
    gl = Plane()
    gq = poly([(0, 0), (S17_GLASS_X + 30, 0), (S17_GLASS_X - 10, H), (0, H)])
    C.outside_view(gl, gq, (200, 0), (200, H))
    gm = rast(gq).full()
    gl.flat(gq, "#bfe4ea", alpha=.14, clip=gm)
    for (u, w_) in ((40, 60), (150, 20), (300, 90)):
        gl.flat(poly([(u, 0), (u + w_, 0), (u + w_ - 260, H), (u - 260, H)]), "#ffffff", alpha=.16, clip=gm)
    fr = poly([(S17_GLASS_X + 30, 0), (S17_GLASS_X + 64, 0), (S17_GLASS_X + 24, H), (S17_GLASS_X - 10, H)])
    form(gl, fr, C.ALU, light=L, shade=C.ALU_SH, core=.1, ink=7, R=10)
    C.pull_sign(gl, [(190, 690), (430, 676), (426, 836), (186, 846)])
    # him: right profile pressed on the glass (face to screen left); drawn whole, then squashed against x = glass
    zp = Plane(); hx, hy, r = S17_HEAD
    spec = WC.SP(mouth="o", eyes="squint", brows="sad", mouth_w=1.3)
    # the hoodie's cords (1.05 r long in the shared garment) are short here: they end above the sleeve, never poke out under it
    stroke_ = zp.stroke
    def short_cords(pts, *a_, **k_):
        if len(pts) == 3 and abs(pts[0][1] - (hy + r * 1.12)) < 1 and abs(pts[2][1] - pts[0][1] - r * 1.05) < 1:
            x0, y0 = pts[0]; pts = [(x0 + (x - x0) * .3, y0 + (y - y0) * .3) for x, y in pts]
        return stroke_(pts, *a_, **k_)
    zp.stroke = short_cords
    WC.person(zp, "zombie", hx, hy, r, -62, 4, spec, L, rd, rim=rim, bottom=(1990 - hy) / r)
    del zp.stroke
    a = squash(zp, S17_GLASS_X + 6, hx, hy, r)
    # the pressed patch: flattened cheek on the glass, pink, with the glass's cold edge; the flat hand
    patch = spline([(S17_GLASS_X + 4, hy - r * .55), (S17_GLASS_X + 34, hy - r * .3), (S17_GLASS_X + 40, hy + r * .3), (S17_GLASS_X + 4, hy + r * .62)], t=.6)
    zp.flat(patch, "#f4d4d2", alpha=.9, clip=(zp.a > .5).astype(np.float32), blur=6)
    zp.stroke([(S17_GLASS_X + 6, hy - r * .9), (S17_GLASS_X + 6, hy + r * .85)], 9, 9, "#3a2a2a", taper=(.2, .2))
    # the squashed cheek: a flat white plane pressed on the pane with a bulge line behind it; the squeezed eye; the squished mouth
    zp.stroke([(S17_GLASS_X + 70, hy - r * .55), (S17_GLASS_X + 98, hy - r * .1), (S17_GLASS_X + 92, hy + r * .45)], 7, 5, "#8a7074", alpha=.8, taper=(.3, .3))
    zp.stroke([(S17_GLASS_X + 22, hy - r * .2), (S17_GLASS_X + 62, hy - r * .16)], 9, 7, INK, taper=(.2, .3))
    zp.stroke([(S17_GLASS_X + 26, hy - r * .08), (S17_GLASS_X + 58, hy - r * .12)], 6, 4, INK, alpha=.8, taper=(.2, .3))
    zp.flat(ellipse(S17_GLASS_X + 20, hy + r * .38, 16, 34), "#5a2a30")
    zp.ink(ellipse(S17_GLASS_X + 20, hy + r * .38, 16, 34), 5)
    zp.flat(ellipse(S17_GLASS_X + 40, hy + r * .3, 46, 40), "#e89a9a", alpha=.55, blur=10, clip=zp.a > .5)
    keep_ = (zp.rgb.copy(), zp.a.copy())
    C.tube_arm(zp, [(hx - r * .1, hy + r * 1.45), (hx - r * .12, hy + r * 1.95), (S17_GLASS_X + 40, 1180)], WC.LOOKS["zombie"]["col"], L, rd, rim, 60, ball=False)
    gx_ = int(S17_GLASS_X + 6); zp.rgb[:, :gx_] = keep_[0][:, :gx_]; zp.a[:, :gx_] = keep_[1][:, :gx_]       # the pane stops the sleeve
    hand = ellipse(S17_GLASS_X + 26, 1180, 34, 88)
    form(zp, hand, "#f6f2ee", light=L, shade="#b8aca8", core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=10, R=30)
    gl.flat(spline([(S17_GLASS_X - 4, hy - r * .8), (S17_GLASS_X - 30, hy - r * .2), (S17_GLASS_X - 26, hy + r * .5), (S17_GLASS_X - 4, hy + r * .8)], t=.6),
            "#ffffff", alpha=.35, blur=8, clip=gm)
    # breath fog on the glass in front of the mouth
    fg = Plane()
    if fog > 0:
        fg.flat(ellipse(S17_GLASS_X - 40, hy + r * .5, 120 * (1 + fog * .4), 70 * (1 + fog * .3)), "#ffffff", alpha=.45 * fog, blur=26, clip=gm)
    D.silhouette_rim(zp, rd, rim, width=14, k=.9)
    occl = np.clip(zp.a, 0, 1)
    Lp = dict(glow=[(200, 500, 700, (1, .95, .82), .35)], haze=[], vig=.2, sat=.92)
    layers = [(bg, dict(blur=7.0)), (gl, dict(blur=.8)), (zp, {}), (fg, {})]
    return layers, Lp, occl, dict(z=zp, fg=fg)

def squash(p, gx, hx, hy, r):
    """compress the head's left half against the glass line x = gx (features squeezed, a little taller there)"""
    xs, ys = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    span = hx - gx; src_span = r * .97
    k = np.clip((hx - xs) / max(1.0, span), 0, 1)              # 1 at the glass, 0 at the head centre
    mx = np.where(xs < hx, hx - (hx - xs) * (src_span / span), xs).astype(np.float32)
    yk = 1 + .3 * k ** 1.5 * (np.abs(ys - hy) < r * 2.2)
    my = (hy + (ys - hy) / yk).astype(np.float32)
    rgb = cv2.remap(p.rgb, mx, my, cv2.INTER_LINEAR, borderValue=(0, 0, 0))
    al = cv2.remap(p.a, mx, my, cv2.INTER_LINEAR, borderValue=0)
    al[xs < gx] = 0; rgb[xs < gx] = 0
    # only the head band is squashed; the body below keeps its own shape (blend back to the original under the chin)
    wb = np.clip((ys - (hy + r * 1.0)) / (r * .5), 0, 1)[..., None]
    p.rgb[:] = rgb * (1 - wb) + p.rgb * wb * (xs[..., None] >= gx)
    p.a[:] = al * (1 - wb[..., 0]) + p.a * wb[..., 0] * (xs >= gx)
    return p.a

def _s17_states():
    jobs = [(dict(fog=0.0), {"plate": "full", "z": "z"}), (dict(fog=1.0), {"fog": "fg"})]
    return sprite_states("s17", _s17_build, jobs, deps=(_s17_build, squash, C.outside_view, C.pull_sign, WC.person), v=4, median=40)

def shot17(c, f, st):
    S = _s17_states(); lf = st["lf"]
    fog = chan(st, "zombie", "fog", None)
    k = (.5 + .5 * math.sin(lf / 30.0 * 2 * math.pi)) if fog is None else min(1.0, max(0.0, .5 + fog / .3))
    with cam(c, st, drift=drift_px(st, 30)):
        C.put(c, S["plate"])
        C.put(c, S["fog"], alpha=.35 + .65 * k)
    tag(c, st, f)


# ============================================================================================== SHOT 18
S18_CAM = dict(eye=(0.3, 1.45, 7.4), target=(-0.4, 1.3, 9.5), f=930.0, cx=540.0, cy=760.0)
S18_HEAD = (390.0, 860.0, 212.0)
S18_RING = (390.0, 500.0, 180.0)
DOOR_MAX = .8                  # how far the leaf swings: the hand on its handle stays inside the frame
S18_REACH = (1655, 12)         # the hand goes to the handle (on it from 1667)
S18_WAKE = (1671, 8)           # the loading ring fills: the face wakes up, hand still on the handle
S18_OPEN = (1680, 14)          # the door swings once, hand on the handle; the angle only grows
def _s18_cam():
    return Cam(S18_CAM["eye"], S18_CAM["target"], f=S18_CAM["f"], cx=S18_CAM["cx"], cy=S18_CAM["cy"])

def _s18_build(pose="lean", t=0.0, reach=0.0, wake=0.0, blink=False):
    c_ = _s18_cam(); L = ZL
    def set_():
        far, near = Plane(), Plane()
        lab, door, glows, op = exit_set(c_, far, near, L, open_t=t * DOOR_MAX)
        if t > 0:          # daylight floods in through the opening as the door swings
            dc = c_.pt(((DOOR_X[0] + DOOR_X[1]) / 2, 1.0, EXIT_ZF))
            glows.append((dc[0], dc[1], 700, (1, .95, .8), .35 * t, 1.2))
        C.bg_glow(far, glows); return far, near, door["handle"]
    far, near, hd = same_set(("s18", t), set_)
    zp = Plane(); hx, hy, r = S18_HEAD
    if pose == "lean":
        spec = WC.SP(mouth="flat", lid=.4, look=(-.2, .1), brows="sad"); yaw, pitch, lean = 30, -4, -.06
    else:              # stare -> (reach) the hand to the handle -> (wake) the face -> (t) the pull
        late = wake >= .5
        spec = WC.SP(mouth="o" if late else "flat", lid=.2 * (1 - wake), eyes="wide" if late else "open",
                     look=(lerp(.85, .6, wake), lerp(-.35, 0, wake)), brows="raised" if late else "skeptic")
        yaw, pitch, lean = lerp(30, 36, wake), lerp(-4, 0, wake), .03 * wake - .08 * t
    rest = (hx + r * 1.12, hy + r * 2.95); grip = (hd[0] - 6, hd[1])
    out = (hx + r * 2.7, hy + r * 1.5)                 # the hand swings out round the shoulder (a straight path folded the arm to nothing)
    hand = lerp2(lerp2(rest, out, reach), lerp2(out, grip, reach), reach)
    arms = [dict(sh="far", hand=(hx - r * .3, hy + r * 3.6), bend=-.2, front=False, hold_under=zphone(150, 170)),
            dict(sh="near", hand=hand, bend=lerp(.06, .25, reach), before_head=False)]
    if blink: spec["eyes"] = "closed"
    WC.person(zp, "zombie", hx, hy, r, yaw, pitch, spec, L, ZRD, rim=ZRIM, bottom=(1990 - hy) / r, lean=lean, arms=arms)
    # the pink mark on the cheek that met the glass (the near cheek, screen right)
    cx_, cy_, cz = K.on_ball(hx, hy, r, 46, -16, yaw, pitch)
    m = rast(ellipse(hx, hy, r * .97, r * .97)).full()
    zp.flat(ellipse(cx_, cy_, r * .2, r * .13), "#f08a8a", alpha=.6, clip=m, blur=6)
    zp.flat(ellipse(cx_ - r * .03, cy_ - r * .02, r * .12, r * .07), "#ffb4b0", alpha=.5, clip=m, blur=4)
    zombie_tint(zp, hx, hy, r, .3)
    D.silhouette_rim(zp, ZRD, ZRIM, width=14, k=.9)
    occl = np.clip(zp.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.18, sat=.92)
    layers = [(far, dict(blur=2.6, haze=.12, haze_col="#f2efe2")), (near, dict(blur=1.8)), (zp, {})]
    return layers, Lp, occl, dict(z=zp, near=near)

def _s18_states():
    jobs = [(dict(pose="lean"), {"plate": "bare", "lean": "z"}), (dict(pose="lean", blink=True), {"lean_bl": "z"}),
            (dict(pose="stare"), {"r0": "z"}), (dict(pose="stare", blink=True), {"stare_bl": "z"})]
    n = S18_REACH[1]
    for k in range(1, n + 1): jobs.append((dict(pose="stare", reach=ease_io(k / n)), {"r%d" % k: "z"}))
    n = S18_WAKE[1]
    for k in range(1, n + 1): jobs.append((dict(pose="stare", reach=1.0, wake=ease_io(k / n)), {"w%d" % k: "z"}))
    n = S18_OPEN[1]
    for k in range(1, n + 1): jobs.append((dict(pose="stare", reach=1.0, wake=1.0, t=ease_io(k / n)), {"pull%d" % k: "full"}))
    return sprite_states("s18", _s18_build, jobs, deps=(_s18_build, exit_set, C.glass_door, WC.person), v=3, median=38, still=("near",))

def shot18(c, f, st):
    """one clock for the hand, the face and the door (they were three actors with their own swap frames: the door opened twice)"""
    S = _s18_states()
    d = cur(st, "zombie", None)
    if d is None: d = "stare_sign" if f >= 1589 else "lean_back_34R"
    ring = (st.get("overlays") or {}).get("loading_ring") or {}
    step = lambda T: min(T[1], max(0, f - T[0]))          # the clock
    dy = chan(st, "zombie", "dy", breath(f, 2.0, 90)) * (1 - ease_io(step(S18_REACH) / S18_REACH[1]))      # no bob while he holds the handle
    with cam(c, st, drift=(0.0, 0.0)):
        if step(S18_OPEN) > 0: C.put(c, S["pull%d" % step(S18_OPEN)])
        else:
            C.put(c, S["plate"])
            blk = blinking(st, "zombie", f, (1612,))
            if d == "lean_back_34R": key = "lean_bl" if blk else "lean"
            elif step(S18_WAKE) > 0: key = "w%d" % step(S18_WAKE)
            else: key = "stare_bl" if (blk and step(S18_REACH) == 0) else "r%d" % step(S18_REACH)
            C.put(c, S[key], dy=dy)
    # the loading ring over his head (screen-fixed, over the camera): in on the stare, spins, fills 6 f when he pulls, fades
    pull_f = 1670 if st.get("beats") else 1661
    a = float(ring.get("alpha", 1.0)) if ring.get("on") else (prog(f, 1588, 8) if f >= 1588 else 0.0)
    fill = prog(f, pull_f, 6) if f >= pull_f else 0.0
    if f >= pull_f + 10: a *= max(0.0, 1 - (f - pull_f - 10) / 8.0)
    if a > 0:
        x, y, w = S18_RING
        C.loading_ring(c, x, y + dy, w, f - 1588, fill=fill, alpha=a)
    tag(c, st, f)


# ============================================================================================== SHOT 32 (the stair top)
HP = WC.HALL_PAL
S32_CAM = dict(eye=(0.15, 0.42, -1.2), target=(0.0, -0.3, -6.0), f=720.0, cx=540.0, cy=760.0)
def _s32_cam():
    return Cam(S32_CAM["eye"], S32_CAM["target"], f=S32_CAM["f"], cx=S32_CAM["cx"], cy=S32_CAM["cy"])

def stairwell(c_, far, near, L):
    """the stair DOWN at the near end of A's hallway (HALL_PAL), painted for a low lens at its top: the sloped tiled walls with the
    teal dado and brass rails, the treads with yellow nosings, the landing below with the blue sign; the corridor floor near us
    (terrazzo, a yellow tactile strip at the edge) goes on `near` and hides everything below the top step."""
    def P(x, y, z): return c_.pt((x, y, z))[:2]
    def Q(pl, pts, col, a=1.0): pl.flat(poly([P(*q) for q in pts]), col, alpha=a)
    def sh(col, k): return mix(col, "#1c1418", k)
    Z0, Z1, N = -2.0, -5.6, 12
    def yb(z): return -0.6 * (Z0 - z)          # the step line height at z (0 at the top, -2.16 at the bottom)
    # the landing and its end wall (cool platform light from the left opening)
    Q(far, [(-1.6, -2.16, Z1), (1.6, -2.16, Z1), (1.6, -2.16, -7.2), (-1.6, -2.16, -7.2)], sh(HP["floor"], .25))
    Q(far, [(-1.6, -2.16, -7.2), (1.6, -2.16, -7.2), (1.6, 0.6, -7.2), (-1.6, 0.6, -7.2)], sh(HP["tile_hi"], .22))
    Q(far, [(-1.6, -2.16, -7.19), (1.6, -2.16, -7.19), (1.6, -0.96, -7.19), (-1.6, -0.96, -7.19)], sh(HP["tile_lo"], .25))
    Q(far, [(-1.6, -0.96, -7.18), (1.6, -0.96, -7.18), (1.6, -0.84, -7.18), (-1.6, -0.84, -7.18)], sh(HP["border"], .2))
    Q(far, [(-.55, -.2, -7.17), (.55, -.2, -7.17), (.55, .2, -7.17), (-.55, .2, -7.17)], HP["sign"])
    Q(far, [(-.3, -.04, -7.16), (.12, -.04, -7.16), (.12, .04, -7.16), (-.3, .04, -7.16)], "#f4f8ff")
    Q(far, [(.12, -.1, -7.16), (.3, 0, -7.16), (.12, .1, -7.16)], "#f4f8ff")
    Q(far, [(1.6, -2.16, Z1 - .2), (1.6, -2.16, -7.0), (1.6, 0.2, -7.0), (1.6, 0.2, Z1 - .2)], "#cfe6ee")      # the opening to the platform
    # the sloped side walls: dado, border, cream tiles with grout, the sloped ceiling
    for sx in (-1, 1):
        x = sx * 1.6
        for i in range(24):
            za, zb = Z0 - i * .15, Z0 - (i + 1) * .15
            if zb < Z1 - .2 and sx > 0: break
            if zb < -7.2: break
            ya, yb_ = (yb(za) if za > Z1 else -2.16), (yb(zb) if zb > Z1 else -2.16)
            k = .1 + .25 * (Z0 - za) / 5.0
            Q(far, [(x, ya, za), (x, ya + 1.2, za), (x, yb_ + 1.2, zb), (x, yb_, zb)], sh(HP["tile_lo"], k))
            Q(far, [(x, ya + 1.2, za), (x, ya + 1.32, za), (x, yb_ + 1.32, zb), (x, yb_ + 1.2, zb)], sh(HP["border"], k))
            Q(far, [(x, ya + 1.32, za), (x, ya + 2.6, za), (x, yb_ + 2.6, zb), (x, yb_ + 1.32, zb)], sh(HP["tile_hi"], k * .8))
        for t in np.arange(1.47, 2.6, .15):
            far.stroke([P(x, t, Z0), P(x, t - 2.16, Z1)], 1.5, 1.5, sh(HP["grout"], .1), alpha=.7, taper=(0, 0))
        for t in np.arange(.15, 1.2, .15):
            far.stroke([P(x, t, Z0), P(x, t - 2.16, Z1)], 1.5, 1.5, sh(HP["grout_lo"], .1), alpha=.6, taper=(0, 0))
        for zz in np.arange(Z0 - .3, Z1, .3):
            far.stroke([P(x, yb(zz), zz), P(x, yb(zz) + 1.2, zz)], 1.4, 1.4, sh(HP["grout_lo"], .1), alpha=.5, taper=(0, 0))
            far.stroke([P(x, yb(zz) + 1.32, zz), P(x, yb(zz) + 2.6, zz)], 1.4, 1.4, sh(HP["grout"], .1), alpha=.5, taper=(0, 0))
    Q(far, [(-1.6, 2.6, Z0), (1.6, 2.6, Z0), (1.6, 2.6 - 2.16, Z1), (-1.6, 2.6 - 2.16, Z1)], sh(HP["ceil"], .25))
    for zz in (-2.6, -4.0):
        Q(far, [(-.15, yb(zz) + 2.59, zz), (.15, yb(zz) + 2.59, zz), (.15, yb(zz - .9) + 2.59, zz - .9), (-.15, yb(zz - .9) + 2.59, zz - .9)], HP["light"])
    # the treads, far to near, each with its yellow nosing
    for j in range(N - 1, -1, -1):
        y = -j * .18; za, zb = Z0 - j * .3, Z0 - (j + 1) * .3
        k = .08 + .3 * j / N
        Q(far, [(-1.6, y - .18, zb), (1.6, y - .18, zb), (1.6, y, zb), (-1.6, y, zb)], sh(HP["step"], k + .25))       # the riser edge
        Q(far, [(-1.6, y, za), (1.6, y, za), (1.6, y, zb), (-1.6, y, zb)], sh(HP["step"], k))
        Q(far, [(-1.6, y, za), (1.6, y, za), (1.6, y, za - .05), (-1.6, y, za - .05)], HP["strip"])
    # brass rails on posts
    for sx in (-1, 1):
        x = sx * 1.48
        a, b = P(x, .95, Z0 + .1), P(x, .95 - 2.2, Z1 - .1)
        far.stroke([a, b], 16, 9, HP["rail"], taper=(0, 0)); far.stroke([a, b], 5, 3, "#ffe7a0", alpha=.7, taper=(0, 0))
        for zz in np.arange(Z0 - .3, Z1, .9):
            far.stroke([P(x, yb(zz), zz), P(x, yb(zz) + .95, zz)], 6, 6, sh(HP["rail"], .3), taper=(0, 0))
    # the corridor around the opening (the wall over the stair head, the side walls) and the near floor
    for sx in (-1, 1):
        Q(far, [(sx * 1.6, 0, Z0), (sx * 2.6, 0, Z0), (sx * 2.6, 3.0, Z0), (sx * 1.6, 3.0, Z0)], sh(HP["tile_hi"], .05))
        Q(far, [(sx * 1.6, 0, Z0), (sx * 2.6, 0, Z0), (sx * 2.6, 1.2, Z0), (sx * 1.6, 1.2, Z0)], HP["tile_lo"])
        Q(far, [(sx * 1.6, 1.2, Z0), (sx * 2.6, 1.2, Z0), (sx * 2.6, 1.32, Z0), (sx * 1.6, 1.32, Z0)], HP["border"])
    Q(far, [(-1.6, 2.6, Z0), (1.6, 2.6, Z0), (1.6, 3.0, Z0), (-1.6, 3.0, Z0)], sh(HP["tile_hi"], .05))
    zs = np.arange(Z0, -1.3, .15)
    for i, z in enumerate(zs):
        for jx, x in enumerate(np.arange(-2.6, 2.6, .65)):
            v = (i * 3 + jx) * 7 % 3
            Q(near, [(x, 0, z), (x + .65, 0, z), (x + .65, 0, min(z + .15, -1.3)), (x, 0, min(z + .15, -1.3))], mix(HP["floor"], "#ffffff" if v == 0 else HP["floor_dk"], .08 * v))
    for x in np.arange(-2.6, 2.7, .65):
        near.stroke([P(x, 0, Z0), P(x, 0, -1.31)], 2, 3, HP["floor_dk"], alpha=.6, taper=(0, 0))
    Q(near, [(-2.6, 0, Z0 + .1), (2.6, 0, Z0 + .1), (2.6, 0, Z0 + .22), (-2.6, 0, Z0 + .22)], mix(HP["strip"], "#6a5a3a", .15))
    for x in np.arange(-2.5, 2.6, .1):       # tactile dots
        for z in (Z0 + .14, Z0 + .19):
            q = P(x, 0, z); near.flat(ellipse(q[0], q[1], 5, 2.5), mix(HP["strip"], "#7a5a10", .35))
    Q(near, [(-2.6, 0, Z0), (2.6, 0, Z0), (2.6, 0, Z0 + .05), (-2.6, 0, Z0 + .05)], "#3a3030")
    # light: the warm corridor behind the lens, the cool platform glow down the stairs
    far.rgb[:] = D.glow(far.rgb, *P(1.4, -1.6, -6.3), 420, (.75, .9, 1.0), k=.35, falloff=1.4)
    far.rgb[:] = D.glow(far.rgb, *P(0, 2.4, -2.8), 380, (1, .95, .84), k=.25, falloff=1.6)

S32_Z = dict(x=520.0, y0=1000.0, y1=660.0, r0=130.0, r1=150.0)      # zombie head climbing: screen y and radius, travel 0 -> .9
S32_F = dict(x=270.0, y0=1080.0, y1=880.0, r0=110.0, r1=118.0)
S32_PL = (800.0, 1050.0, 160.0)
S32_STOP, S32_UP = (3199, 10), (3212, 10)           # the zombie stops and straightens / the follower's head comes up after the bump
S32_U = lambda f: math.sin(2 * math.pi * (f - 3107) / 24.0)          # the climbing sway (the beats' 2 x 12 frames), continuous
def _s32_build(only="all", zu=0.0, stop=0.0, fu=0.0, bump=0.0, up=0.0, blink=False, no_near=False):
    c_ = _s32_cam(); L, rd, rim = WC.FRONT_L, WC.FRONT_RD, WC.RIM
    def set_():
        far, near = Plane(), Plane(); stairwell(c_, far, near, L); return far, near
    far, near = same_set("s32", set_)
    zp, fp, pp = Plane(), Plane(), Plane()
    if only in ("all", "z"):
        x, y, r = S32_Z["x"], S32_Z["y1"], S32_Z["r1"]
        zu = zu * (1 - stop)
        sp = WC.SP(mouth="flat", lid=lerp(.45, .2, stop), look=(0, 1), brows="calm" if stop < .5 else "raised")
        WC.person(zp, "zombie", x, y, r, -20, lerp(26, 18, stop), sp, L, (-.6, -1), rim="#bfe4ff", bottom=(1990 - y) / r, lean=.04 * zu,
                  head_dx=5 * zu,
                  arms=[dict(sh="near", hand=(x - r * .5, y + r * 1.95), bend=-.4, hold_under=zphone(r * .9, 10), before_head=False)])
        zombie_tint(zp, x, y, r, 1.0)
        D.silhouette_rim(zp, (-.4, -1), "#cfe8ff", width=10, k=.9)
    if only in ("all", "f"):
        x, y, r = S32_F["x"], S32_F["y1"], S32_F["r1"]
        late = up >= .5
        sp = WC.SP(mouth="flat" if not bump else "o", lid=.5 * (1 - up), look=(.6 * up, lerp(.9, -.3, up)), brows="raised" if late else "calm",
                   eyes="closed" if blink else ("wide" if late else "open"))
        WC.person(fp, "follower", x, y, r, 25, lerp(24, -4, up), sp, L, (-.6, -1), rim=rim, bottom=(1990 - y) / r, lean=.04 * fu,
                  arms=[dict(sh="near", hand=(x + r * .45, y + r * 2.0), bend=.4, hold_under=zphone(r * .85, -8), before_head=False)])
        D.silhouette_rim(fp, (-.4, -1), "#ffe2b8", width=10, k=.8)
    if only in ("all", "p"):
        x, y, r = S32_PL
        sp = WC.SP(mouth="smirk", lid=.2, look=(-.8, .3))
        WC.person(pp, "planner", x, y, r, -66, 8, sp, L, rd, rim=rim, bottom=(1990 - y) / r,
                  arms=[dict(sh="left", hand=(x - r * 1.05, y + r * 2.6), bend=.3, hold_under=lambda p, h: WC.cup(p, h[0], h[1] - 10, r * 1.0, L, rd))])
        D.silhouette_rim(pp, rd, rim, width=12, k=.85)
    occl = np.clip(zp.a + fp.a + pp.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.2, sat=.92)
    layers = [(far, dict(blur=1.6, haze=.16, haze_col="#f2dcc0")), (fp, {}), (zp, {}), (near, dict(blur=.6)), (pp, {})]
    if no_near: layers = [l for l in layers if l[0] is not near]
    return layers, Lp, occl, dict(z=zp, f=fp, p=pp, near=near)

def _s32_states():
    jobs = [(dict(only="none"), {"plate": "bare", "near": "near"}), (dict(only="p"), {"p": "p"})]
    for k in range(NSW):
        jobs.append((dict(only="z", zu=sway_u(k), no_near=True), {"z%d" % k: "z"})); jobs.append((dict(only="f", fu=sway_u(k), no_near=True), {"f%d" % k: "f"}))
    n = S32_STOP[1]
    for k in range(1, n + 1): jobs.append((dict(only="z", zu=S32_U(S32_STOP[0]), stop=ease_io(k / n), no_near=True), {"zs%d" % k if k < n else "zS": "z"}))
    n = S32_UP[1]; fu = S32_U(3207)
    for k in range(n + 1): jobs.append((dict(only="f", fu=fu, bump=1, up=ease_io(k / n), no_near=True), {"fu%d" % k: "f"}))
    jobs.append((dict(only="f", fu=fu, bump=1, up=1.0, blink=True, no_near=True), {"fu_bl": "f"}))
    return sprite_states("s32", _s32_build, jobs, deps=(_s32_build, stairwell, WC.person), v=6, median=42, grade_kw=dict(only="all"), still=("near",))

def _s32_ghost():
    def mk():
        def full_a(item):
            img, (x0, y0) = item
            a = img.toarray()[..., 3].astype(np.float32) / 255.0
            full = np.zeros((H, W), np.float32)
            h_, w_ = a.shape; xa, ya = int(x0), int(y0)
            xb, yb = min(W, xa + w_), min(H, ya + h_)
            full[max(0, ya):yb, max(0, xa):xb] = a[max(0, -ya):yb - ya, max(0, -xa):xb - xa]
            return full
        S = _s32_states()
        full = full_a(S["zS"]) * (1 - np.clip(full_a(S["near"]) * 1.5, 0, 1))      # only the part above the top step
        return WC.ghost_image(full, WC.RED_L, fill=.25, key="s32_red2")
    return _memo("s32ghost", mk)

def stars(c, x, y, r, t, k):
    """three little dizzy stars circling over a head (t frames, k 0..1 fades them in)"""
    if k <= 0: return
    for i in range(3):
        a = t * .22 + i * 2 * math.pi / 3
        px, py = x + math.cos(a) * r, y + math.sin(a) * r * .35
        pa = skia.Path()
        for j in range(10):
            rr = 18 if j % 2 == 0 else 8; aa = -math.pi / 2 + j * math.pi / 5
            (pa.moveTo if j == 0 else pa.lineTo)(px + math.cos(aa) * rr, py + math.sin(aa) * rr)
        pa.close()
        c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .86, .3, k)))
        c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(.16, .1, .1, k), Style=skia.Paint.kStroke_Style, StrokeWidth=3))

def shot32(c, f, st):
    S = _s32_states(); lf = st["lf"]; n = st["f1"] - st["f0"]
    zt = chan(st, "zombie", "travel", min(1.0, lf / 92.0 * .9))
    ks = step(f, S32_STOP); sm = ease_io(ks / S32_STOP[1])
    zkey = "zS" if ks == S32_STOP[1] else ("zs%d" % ks if ks else "z%d" % sway_k(S32_U(f)))
    Z, F = S32_Z, S32_F
    zy = Z["y0"] + (Z["y1"] - Z["y0"]) * zt; zs = (Z["r0"] + (Z["r1"] - Z["r0"]) * zt) / Z["r1"]
    fy = F["y0"] + (F["y1"] - F["y0"]) * min(1.0, zt / .9); fs = (F["r0"] + (F["r1"] - F["r0"]) * min(1.0, zt / .9)) / F["r1"]
    fb = bl(st, "follower", "bump_squash") or 0.0
    fkey = "f%d" % sway_k(S32_U(min(f, 3207))) if fb < .5 else "fu%d" % step(f, S32_UP)
    if fkey == "fu%d" % S32_UP[1] and actor(st, "follower").get("blink"): fkey = "fu_bl"
    climb = -5 * abs(math.cos(math.pi * (f - 3107) / 12.0))           # the stair steps: one continuous bob
    lay = actor(st, "layer"); ol = chan(st, "layer", "outline", None); fl = chan(st, "layer", "flash", 0.0)
    if ol is None: ol = prog(f, 3148, 8) if f < 3211 else max(0.0, 1 - (f - 3211) / 12.0)
    with cam(c, st):
        C.put(c, S["plate"])
        # the follower (behind, lower), then the zombie climbing into his predicted red outline
        sq = min(1.0, fb)
        sx, sy = 1 + .1 * sq, 1 - .1 * sq
        c.save(); c.translate(F["x"] + 14 * sq, fy + climb * (1 - min(1.0, max(0.0, (f - 3199) / 8.0)))); c.scale(fs * sx, fs * sy); c.translate(-F["x"], -F["y1"])
        C.put(c, S[fkey]); c.restore()
        c.save(); c.translate(Z["x"], zy + climb * (1 - sm)); c.scale(zs, zs); c.translate(-Z["x"], -Z["y1"])
        C.put(c, S[zkey]); c.restore()
        # the screen glow on his face
        phone_glow(c, Z["x"] - Z["r1"] * .5 * zs, zy + Z["r1"] * 1.6 * zs, 200, .45)
        if ol > 0:
            WC.layer_red_outline(c, _s32_ghost(), alpha=ol, flash=fl)
        C.put(c, S["near"])
        pt = chan(st, "planner", "travel", lf / float(n))
        C.put(c, S["p"], dx=-40 * pt, dy=chan(st, "planner", "dy", breath(f, 2, 16)))
        sk = chan(st, "follower", "stars", 0.0)
        if fb >= .5: stars(c, F["x"] + 14, F["y1"] - F["r1"] * 1.15, F["r1"] * .9, lf, min(1.0, sk * 2 + .3))
        o = (st.get("overlays") or {}).get("bang2")
        bp = float(o.get("p", 1.0)) if (o and o.get("on")) else (prog(f, 3213, 6) if f >= 3213 else 0.0)
        if bp > 0: WC.bang(c, 300, 600, 110, bp)
    tag(c, st, f)



# ============================================================================================== SHOT 37 (the pillar)
S37_CAM = dict(eye=(0.75, 1.45, 32.6), target=(1.45, 1.3, 29.0), f=900.0, cx=540.0, cy=760.0)
S37_HEAD = (520.0, 830.0, 195.0)
def _s37_cam():
    return Cam(S37_CAM["eye"], S37_CAM["target"], f=S37_CAM["f"], cx=S37_CAM["cx"], cy=S37_CAM["cy"])

def pillar(c_, p, L, x0=1.38, x1=2.02, z0=30.18, z1=30.82, cool=True):
    """A's tiled pillar (HALL_PAL), as a box: the face toward the lens (z1) and its left side (x0); teal dado, border, cream tiles"""
    def P(x, y, z): return c_.pt((x, y, z))[:2]
    def face(pts3, col, k):
        p.flat(poly([P(*q) for q in pts3]), mix(col, "#1a2a34" if cool else "#2a1a18", k))
    bands = ((0, 1.2, HP["tile_lo"]), (1.2, 1.32, HP["border"]), (1.32, 3.0, HP["tile_hi"]))
    for (ya, yb, col) in bands:
        face([(x0, ya, z1), (x1, ya, z1), (x1, yb, z1), (x0, yb, z1)], col, .05)
        face([(x0, ya, z0), (x0, ya, z1), (x0, yb, z1), (x0, yb, z0)], col, .3)
    for y in list(np.arange(.15, 1.2, .15)) + list(np.arange(1.47, 3.0, .15)):
        g = HP["grout_lo"] if y < 1.2 else HP["grout"]
        p.stroke([P(x0, y, z1), P(x1, y, z1)], 2, 2, g, alpha=.7, taper=(0, 0))
        p.stroke([P(x0, y, z0), P(x0, y, z1)], 2, 2, mix(g, "#1a2a34", .3), alpha=.7, taper=(0, 0))
    for x in np.arange(x0 + .16, x1, .16):
        p.stroke([P(x, 0, z1), P(x, 3.0, z1)], 2, 2, HP["grout"], alpha=.5, taper=(0, 0))
    for z in np.arange(z0 + .16, z1, .16):
        p.stroke([P(x0, 0, z), P(x0, 3.0, z)], 2, 2, HP["grout"], alpha=.4, taper=(0, 0))
    p.ink(poly([P(x0, 0, z1), P(x1, 0, z1), P(x1, 3.0, z1), P(x0, 3.0, z1)]), 6)
    p.stroke([P(x0, 0, z1), P(x0, 3.0, z1)], 6, 6, "#fff6e0", alpha=.6, taper=(0, 0))       # the lit corner

S37_T = (3571, 20)                     # one clock: the eyes go first (8 f), the head follows from the 6th frame (14 f)
def _s37_build(e=0.0, h=0.0, lid=0.0, only="all"):
    """e 0..1: the eyes slide to the lens; h 0..1: the head turns after them"""
    c_ = _s37_cam(); L, rd, rim = WC.FRONT_L, (-.6, -1), "#d8ecff"
    def set_():
        far = Plane(); mid = Plane()
        far.rgb[:] = WC.Hallway().paint(c_, tod="cool", pillar=False); far.a[:] = 1
        far.rgb[:] = D.glow(far.rgb, 300, 780, 520, (.85, .95, 1.0), k=.3, falloff=1.4)
        pillar(c_, mid, L); return far, mid
    far, mid = same_set("s37", set_)
    pp = Plane(); hx, hy, r = S37_HEAD
    hy_, lk, mo = lerp(66, 22, h), (lerp(lerp(.8, -1, e), -.35, h), 0), "smirk" if h > .7 else "flat"
    sp = WC.SP(mouth=mo, lid=max(.15, lid), look=lk, smirk_side=-1, eyes="closed" if lid > .85 else "open")
    def cup_(p, h):
        # the sleeve's inner edge line starts just above the lid and read as black smoke: the jacket goes back over it, then the cup
        p.flat(poly([(317, 1204), (346, 1180), (372, 1174), (378, 1245), (312, 1245)]), tuple(float(v) for v in p.rgb[1205, 384]), blur=2.5)
        WC.cup(p, h[0], h[1] - 10, r * 1.0, L, rd)
    if only in ("all", "p"):
        WC.person(pp, "planner", hx, hy, r, 118, 2, sp, L, rd, rim=rim, bottom=(1990 - hy) / r, lean=.06, head_yaw=hy_,
                  arms=[dict(sh="left", hand=(hx - r * 1.05, hy + r * 2.75), bend=.3, hold_under=cup_)])
        D.silhouette_rim(pp, rd, rim, width=12, k=.85)
    occl = np.clip(pp.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.18, sat=.9)
    layers = [(far, dict(blur=4.5, haze=.16, haze_col="#f2dcc0")), (mid, dict(blur=1.0))]
    if only in ("all", "p"): layers.append((pp, {}))
    return layers, Lp, occl, dict(p=pp)

def _s37_states():
    jobs = [(dict(only="none"), {"plate": "bare"}), (dict(only="p", lid=1.0), {"away_bl": "p"})]
    for k in range(S37_T[1] + 1): jobs.append((dict(only="p", e=ease_io(k / 8.0), h=ease_io((k - 6) / 14.0)), {"k%d" % k: "p"}))
    for nm, ld in (("lens_q", .35), ("lens_h", .6), ("lens_s", 1.0)): jobs.append((dict(only="p", e=1.0, h=1.0, lid=ld), {nm: "p"}))
    return sprite_states("s37", _s37_build, jobs, deps=(_s37_build, pillar, WC.person, WC.Hallway.paint), v=6, median=42, grade_kw=dict(only="all"))

def shot37(c, f, st):
    S = _s37_states(); lf = st["lf"]
    lids = chan(st, "planner", "lids", 0.0); k = step(f, S37_T); key = "k%d" % k
    if k == S37_T[1] and lids > .2: key = "lens_q" if lids < .45 else ("lens_h" if lids < .75 else "lens_s")
    if k == 0 and blinking(st, "planner", f, (st["f0"] + 6,)): key = "away_bl"
    with cam(c, st, drift=drift_px(st, 26)):
        C.put(c, S["plate"])
        C.put(c, S[key], dy=chan(st, "planner", "dy", breath(f, 1.5, 90)))
    tag(c, st, f)


# ============================================================================================== SHOT 8 (the lab mat: our three)
S8_CAM = dict(eye=(0.4, 2.6, -1.4), target=(-0.1, 0.7, 7.0), f=900.0, cx=540.0, cy=700.0)
def _s8_cam():
    return Cam(S8_CAM["eye"], S8_CAM["target"], f=S8_CAM["f"], cx=S8_CAM["cx"], cy=S8_CAM["cy"])
S8_PL = (790.0, 930.0, 178.0)
S8_BE = (290.0, 950.0, 172.0)
S8_RE = (540.0, 640.0, 138.0)
def _s8_build(only="all", sip=0.0, blink=False):
    c_ = _s8_cam(); L, rd, rim = WC.FRONT_L, (.2, -1), "#fff0d6"
    far, near = Plane(), Plane()
    lab = C.Lab(c_)
    lab.paint(far, near, LAB_L)
    C.bg_glow(far, C.lab_glows(lab, k=.3, dmax=12))
    rp, bp, pp = Plane(), Plane(), Plane()
    if only in ("all", "r"):
        hx, hy, r = S8_RE
        C.researcher(rp, hx, hy, r, 4, 12, dict(eyes="closed" if blink else "open", lid=.25, brows="calm", mouth="flat", look=(.1, .3)), LAB_L, LAB_RD, LAB_RIM, bottom=6.5)
        q = [(hx - r * .95, hy + r * 1.45), (hx + r * .85, hy + r * 1.4), (hx + r * .95, hy + r * 2.75), (hx - r * 1.0, hy + r * 2.8)]
        C.clipboard(rp, q, LAB_L, LAB_RD, LAB_RIM, state="header")
        C.ball_hand(rp, q[3][0] + 10, q[3][1] - 40, r * .3, LAB_L, LAB_RD, LAB_RIM)
        C.ball_hand(rp, q[2][0] - 6, q[2][1] - 40, r * .3, LAB_L, LAB_RD, LAB_RIM)
        D.silhouette_rim(rp, LAB_RD, "#fff4e0", width=10, k=.8)
    if only in ("all", "b"):
        hx, hy, r = S8_BE
        sp = WC.SP(mouth="flat", brows="skeptic", lid=.1, look=(.7, -.1), eyes="closed" if blink else "open")
        WC.person(bp, "beanie", hx, hy, r, 34, 12, sp, L, rd, rim=rim, bottom=(1990 - hy) / r,
                  arms=[dict(sh="right", hand=(hx + r * .9, hy + r * 2.9), bend=-.2)])
        D.silhouette_rim(bp, rd, rim, width=12, k=.85)
    if only in ("all", "p"):
        hx, hy, r = S8_PL
        sp = WC.SP(mouth="flat" if sip < .5 else "o", lid=.25 if sip < .9 else .5, look=(-.7, 0), mouth_w=.6 if sip >= .5 else 1.0,
                   eyes="closed" if blink else "open")
        h0 = (hx - r * .55, hy + r * 2.55); h1 = (hx - r * .55, hy + r * .95)
        hand = (h0[0] + (h1[0] - h0[0]) * sip, h0[1] + (h1[1] - h0[1]) * sip)
        WC.person(pp, "planner", hx, hy, r, -32, 12, sp, L, rd, rim=rim, bottom=(1990 - hy) / r,
                  arms=[dict(sh="near", hand=hand, bend=.3 + .3 * sip, before_head=sip < .5,
                             hold_under=(lambda p, h, t=sip: WC.cup(p, h[0], h[1] - 10, r * .95, L, rd, tilt=-28 * t)))])
        D.silhouette_rim(pp, rd, rim, width=12, k=.85)
    occl = np.clip(rp.a + bp.a + pp.a, 0, 1)
    Lp = dict(glow=[], haze=[], vig=.16, sat=.92)
    layers = [(far, dict(blur=2.2, haze=.1, haze_col="#f4efe4")), (near, dict(blur=1.4))]
    for nm, pl in (("r", rp), ("b", bp), ("p", pp)):
        if only in ("all", nm): layers.append((pl, {}))
    return layers, Lp, occl, dict(r=rp, b=bp, p=pp)

S8_SIP = (683, 13)            # the cup comes up over these frames
def _s8_states():
    jobs = [(dict(only="none"), {"plate": "full"}),
            (dict(only="r"), {"r": "r"}), (dict(only="r", blink=True), {"r_bl": "r"}),
            (dict(only="b"), {"b": "b"}), (dict(only="b", blink=True), {"b_bl": "b"}),
            (dict(only="p", sip=1.0, blink=True), {"p%d_bl" % S8_SIP[1]: "p"}), (dict(only="p", sip=0.0, blink=True), {"p0_bl": "p"})]
    for k in range(S8_SIP[1] + 1): jobs.append((dict(only="p", sip=ease_io(k / S8_SIP[1])), {"p%d" % k: "p"}))
    return sprite_states("s8", _s8_build, jobs, deps=(_s8_build, C.Lab.paint, C.researcher, C.clipboard, WC.person), v=4, median=40, grade_kw=dict(only="all"))

def shot8(c, f, st):
    S = _s8_states(); lf = st["lf"]
    k = step(f, S8_SIP); pk = "p%d" % k
    if k in (0, S8_SIP[1]) and blinking(st, "planner", f, ()): pk += "_bl"
    with cam(c, st):
        C.put(c, S["plate"])
        C.put(c, S["r_bl"] if blinking(st, "researcher", f, ()) else S["r"], dy=chan(st, "researcher", "dy", breath(f, 2.5, 90)))
        C.put(c, S["b_bl"] if blinking(st, "beanie", f, ()) else S["b"], dy=chan(st, "beanie", "dy", breath(f, 2.5, 90, 1.0)))
        C.put(c, S[pk], dy=chan(st, "planner", "dy", breath(f, 2.5, 90, 2.0)))

SHOTS = {"9": shot9, "10": shot10, "11": shot11, "12": shot12, "13": shot13, "14": shot14,
         "15": shot15, "16": shot16, "17": shot17, "18": shot18, "32": shot32, "37": shot37, "8": shot8}
