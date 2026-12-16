"""shots_A.py - Artist A: lizard_chicken shots 1-3 (the hook: the surfacing, THE RESCUE POSE, the eye), 8, 12, 13 (R_CAM: the rock's
back), 10, 28 (ROCK_CLOSE: the tongue, the face gone), 19-21 (the identical rescues, the crowd shrinking), 29 (THE KILL, shown), 30 (the
golden feather lands on the pile) and 53-55 (the payoff on the new rock; the LAST FRAME: he turns to the lens).

Every shot = a few kept pictures (one per drawing state): the RiverWorld plate (lizard_cast, ONE 3D layout, named camera, light state)
+ figures painted from lizard_cast, the depthlight light pass and ONE fixed grade per shot (measured on its reference state, clamped),
each layer finished over the bg and cut to its own alpha, so moves are placed per frame. Drawings come from beats_full.json (latched
swaps, U.latched); eased channels are read per frame; the camera is the beats' own (scenelib.camera). grade.SHOT_LIZARD[shot] is None."""
import os, sys, math, json, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as LC
from lizard_cast import D, Plane, ellipse, spline, poly, mix, INK_W, W, H, LIN, PAL
import scenelib as SL
import shotutil as U

KP = LC.Keeper(os.path.join(HERE, "cache_A"), "A1", files=(os.path.abspath(__file__),))
RW = LC.RiverWorld()
LF = (-.3, -.45, .84)            # the figures' key: a soft warm front fill (the source behind gives the rim)
_layer_v = "1"

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}
def ch(st, aid, name, default=0.0):
    v = act(st, aid).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default
def lerp(a, b, t): return a + (b - a) * t
def clamp01(x): return max(0.0, min(1.0, x))
def blink(st, aid): return bool(act(st, aid).get("blink"))
def swap(st, aid, name, frame, f): return U.latched(st, aid, [name], frame, f)
def rd_to(a, b):
    d = np.array(b, float) - np.array(a, float); n = np.linalg.norm(d)
    return (float(d[0] / n), float(d[1] / n)) if n > 1e-6 else (1.0, -.3)

# ====================================================================== the RiverWorld plate, kept
def rw_plate(name, cam, tod, **kw):
    """the RiverWorld render for a named camera, kept: img, occl; meta: pts, L, sun, horizon, tint, rock anchors"""
    def mk():
        r = RW.render(RW.cam(cam), tod, **kw)
        return np.concatenate([r["img"], r["occl"][..., None], r["water_mask"][..., None]], axis=2)
    def mkm():
        r = RW.render(RW.cam(cam), tod, **kw)
        rk = r["rock"] or {}
        return dict(pts={k: list(map(float, v)) for k, v in r["pts"].items()},
                    L=json.loads(json.dumps(r["L"], default=lambda o: np.asarray(o).tolist() if hasattr(o, "shape") and o.size < 64 else None)),
                    sun=list(map(float, r["sun_xy"])), horizon=float(r["horizon"]), tint=list(r["tint"]),
                    rock={k: (list(map(float, v)) if isinstance(v, (tuple, list)) else v) for k, v in rk.items()})
    ex = (repr(sorted(kw.items())), cam, tod, U.consts_key(globals()))
    a = U.arr_cache(KP, "rw_" + name, mk, *ex)
    m = KP.json("rw_%s_meta" % name, mkm, *ex)
    L = dict(m["L"]); L.pop("rays", None)
    return dict(img=a[..., :3], occl=a[..., 3], water=a[..., 4], pts=m["pts"], L=L, sun=m["sun"], horizon=m["horizon"], tint=m["tint"], rock=m["rock"])

def rays_of(pl, k=.3, tint=(1, .82, .55)):
    sx, sy = pl["sun"]
    if not (-300 < sx < W + 300 and -300 < sy < H + 300): return None
    return dict(src=(sx, sy), mask=np.clip(1 - pl["occl"], 0, 1), k=k, length=.55, tint=tint)

def L_of(pl, rays=.3, rtint=(1, .82, .55), **extra):
    L = dict(pl["L"]); r = rays_of(pl, rays, rtint)
    if r and rays: L["rays"] = r
    L.update(extra); return L

# ====================================================================== the Shot (one fixed grade, kept layers)
def toe_curve(img, toe):
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .85
    out = out * (1 - n) + (out * .35 + y[..., None] * .65) * n
    return np.clip(out, 0, 1).astype(np.float32)

class Shot:
    """bg(): raw float rgb. layers: name -> fn(state) -> list of Planes. L: light-pass dict or fn. ref: {layer: state} the reference
    picture the ONE grade is measured on (clamped). keep: {layer: k} painted colours mixed back inside the layer's mask."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, chroma=.92, keep=None, toe=(.42, 4.0, .03)):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.chroma = n, bg, layers, L, ref, median, chroma
        self.keep = keep or {}; self.toe = toe
        self._bg = None; self._prm = None; self._occl = None
        self.src = LC._deep_src(bg) + "".join(LC._deep_src(f) for f in layers.values()) + (LC._deep_src(L) if callable(L) else repr(L))[:4000]
        self.src += U.consts_key(globals())
    def raw_bg(self):
        if self._bg is None: self._bg = U.arr_cache(KP, "bg%s" % self.n, self.bgfn, hashlib.sha1(self.src.encode()).hexdigest())
        return self._bg
    def occl(self):
        if self._occl is None:
            def mk():
                a = np.zeros((H, W), np.float32)
                for nm, stt in self.ref.items():
                    for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                return cv2.GaussianBlur(a, (0, 0), 6)
            self._occl = U.arr_cache(KP, "occl%s" % self.n, mk, hashlib.sha1(self.src.encode()).hexdigest(), repr(self.ref))
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return LC.grade_clamp(LC.grade_params(LC.light_pass(img, self.L_of(), self.occl()), self.median))
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return U.neutral_darks(toe_curve(LC.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma), self.toe), .22, .9)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm(), repr(self.toe))
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            if getattr(self.layers[nm], "raw", False):
                img = D.compose([(p, {}) for p in pls], base=np.zeros((H, W, 3), np.float32))
                return LC.sprite_of(np.clip(img / np.clip(a, 1e-3, None)[..., None], 0, 1), a)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            fin = LC.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            if nm in self.keep: fin = LC.keep_mix(fin, img, a, keep=self.keep[nm], prm=self.prm())
            fin = U.neutral_darks(toe_curve(fin, self.toe), .22, .9)
            return LC.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt),
                       repr(self.keep.get(nm)), repr(self.toe), _layer_v)

def lift_fig(pl, g=.55, lo=.1, hi=.2):
    """B's lift (shots_B.lift_fig): the figure's painted colours lifted by a gamma, the ink (below lo) left dark - the same grey-brown
    lizard with lit yellow spot rows in every artist's shots"""
    a = np.maximum(pl.a, 1e-4)[..., None]; st = np.clip(pl.rgb / a, 0, 1)
    y = st @ np.float32([.299, .587, .114]); w = np.clip((y - lo) / (hi - lo), 0, 1)[..., None]
    pl.rgb[:] = (st * (1 - w) + st ** g * w) * np.clip(pl.a, 0, 1)[..., None]; return pl
def liz_draw(p, *a, **kw):
    """LC.lizard drawn on its own plane, lifted to the shared grey-brown, then laid over p (the cast's defaults untouched)"""
    if kw.get("silhouette") is not None: return LC.lizard(p, *a, **kw)
    kw.setdefault("rim", "#fff0c8")                   # C's model: the cast colours, a bright warm rim, half the night tint (tinted())
    q = Plane(); an = LC.lizard(q, *a, **kw); lift_fig(q, LIZ_LIFT)
    p.rgb[:] = q.rgb + p.rgb * (1 - q.a[..., None]); p.a[:] = q.a + p.a * (1 - q.a)
    p.liz = True
    return an
LIZ_LIFT = .85

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    return LC.put(c, item, dx, dy, alpha, scale, about, rot)

def foot_shade(c, band, col=(.0, .0, .0)):
    """the cool shade low in the frame (y0 -> peak k at y1, easing back to k2 at the bottom): real darks above and under the caption band,
    over the set and the figures alike (multiply), never one flat field (the detail under it stays)"""
    if not band: return
    y0, y1, k, k2 = band
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, H + 60)],
                                        [skia.Color4f(1, 1, 1, 1).toColor(), skia.Color4f(1 - k + k * col[0], 1 - k + k * col[1], 1 - k + k * col[2], 1).toColor(),
                                         skia.Color4f(1 - k2 + k2 * col[0], 1 - k2 + k2 * col[1], 1 - k2 + k2 * col[2], 1).toColor()],
                                        [0.0, (y1 - y0) / float(H + 60 - y0), 1.0])
    c.drawRect(skia.Rect.MakeLTRB(-60, y0, W + 60, H + 60), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kMultiply))

def water_detail(img, y0, seed=0, lit=(.8, .85, .9), dk=(.02, .03, .05), n=700, k=1.0, mask=None):
    """drawn ripple strokes over the near water (two tones, longer and thicker toward the lens): breaks the dark water field"""
    img = np.asarray(img, np.float32).copy()
    yy = np.clip((np.arange(H, dtype=np.float32) - y0) / max(1.0, H - y0), 0, 1)[:, None, None]
    img += yy * np.array([.035, .05, .09], np.float32) * k          # the deep water keeps a cool body colour (a gradient, never flat black)
    p = Plane(); p.rgb[:] = img; p.a[:] = 1
    rr = np.random.default_rng(seed)
    for j in range(int(n * .35)):                                   # the long sky reflection lines, broad and lit, across the near water
        y = rr.uniform(y0, H + 20); t = clamp01((y - y0) / max(1, H - y0)); x = rr.uniform(-100, W + 100); ln = 120 + 260 * t
        p.stroke([(x - ln, y), (x, y - 2 - 3 * t), (x + ln, y + 1)], 3 + 7 * t, 1.5, lit, alpha=.1 * k, taper=(.6, .6))
    for j in range(n):
        y = rr.uniform(y0, H + 20); t = clamp01((y - y0) / max(1, H - y0))
        x = rr.uniform(-80, W + 80); ln = 30 + 170 * t * rr.uniform(.5, 1.2); th = 2 + 6 * t
        if mask is not None and mask[int(min(H - 1, y)), int(min(W - 1, max(0, x)))] < .5: continue
        light = j % 2 == 0
        p.stroke([(x - ln, y + th * .3), (x, y - th * .4), (x + ln * .8, y + th * .5)], th, th * .4, lit if light else dk,
                 alpha=(.16 if light else .3) * k, taper=(.5, .5))
    return p.rgb

SHADE_COL = {12: (.16, .3, .9)}
_RL = dict(liz=-95, hen=-95, jaw=-95, sheets=-95, hoist=-95)
LAYER_DY = {2: _RL, 19: _RL, 20: _RL, 21: _RL, 8: dict(liz=-40), 10: dict(dot=-130), 53: dict(hens=-90), 54: dict(hens=-130)}
FOOT_LIFT = {55: (1560, .14), 1: (1500, .15), 3: (1560, .15), 2: (1500, .15), 19: (1500, .15), 20: (1500, .15), 21: (1500, .13), 30: (1560, .16)}
def foot_lift(c, lift):
    """the frame's last rows (under the safe box) rise toward the shot's cool shade colour: a row gradient, so the black foot is never
    one flat field (the edge-row lift of the rules, done as one smooth ramp)"""
    if not lift: return
    y0, k = lift
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, H)],
                                        [skia.Color4f(0, 0, 0, 1).toColor(), skia.Color4f(k * .55, k * .7, k, 1).toColor()])
    c.drawRect(skia.Rect.MakeLTRB(-60, y0, W + 60, H + 60), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kPlus))
LENS = {8: (1.9, 500.0, 560.0)}
def own_lens(c, n):
    """a shot's own tighter lens over a shared camera's picture (8: R_CAM stays for B's 22-23)"""
    if n in LENS:
        k, cx, cy = LENS[n]; c.translate(540 - cx * k + (cx - 540) * 0, 760 - cy * k); c.scale(k, k)
def frame(c, st, S, items, bump=(0, 0), shade=None):
    """the finished bg under the beats' camera, then the kept items [(layer, state, {dx, dy, rot, about, scale})]"""
    st2 = st
    if bump != (0, 0): st2 = dict(st); st2["shake"] = bump
    with SL.camera(c, st2):
        own_lens(c, int(S.n))
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            if it is None: continue
            nm, stt = it[0], it[1]; kw = dict(it[2]) if len(it) > 2 else {}
            ldy = LAYER_DY.get(int(S.n), {}).get(nm)
            if ldy: kw["dy"] = kw.get("dy", 0) + ldy          # claws and feet lifted clear of the caption band (band test)
            put(c, S.layer(nm, stt), **kw)
        foot_shade(c, shade if shade is not None else SHADE.get(int(S.n)), SHADE_COL.get(int(S.n), (0, 0, 0)))
        foot_lift(c, FOOT_LIFT.get(int(S.n)))

def tinted(pls, tint):
    t = np.array(tint, np.float32)[None, None, :]
    for p in pls: p.rgb *= (1 - (1 - t) * .55) if getattr(p, "liz", False) and t.mean() < 1 else t
    return pls

def shade_low(y0, y1, k=.6, col=(.05, .08, .11), x0=None, x1=None):
    """a cool shade from y0 down to y1 and below (the field behind a red word: luma < 90, r - b <= 10), drawn as a set layer"""
    p = Plane(); yy = np.arange(H, dtype=np.float32)[:, None]
    a = np.clip((yy - y0) / max(1, y1 - y0), 0, 1) * k * np.ones((1, W), np.float32)
    p.a[:] = a; p.rgb[:] = a[..., None] * np.array(col, np.float32); return p

def under(dst_img, p):
    return D.compose([(p, {})], base=dst_img)

# ====================================================================== shared drawings
def hen_hang(q, a, kind, s, face, wet=1.0, pose="hang", yaw=-30, swing=0.0, L=LF, rd=(1, -.3), drop=0.0, dx=0.0, **kw):
    """a hen hanging from his jaws by her back feathers: her 'back' anchor on the jaw hold"""
    jx, jy = a["jaw_hold"]
    f = 1 if yaw >= 0 else -1; k = min(1.0, abs(math.sin(math.radians(yaw))))
    x = jx + f * .05 * k * s + swing * s * .15 + dx; y = jy + .3 * s - s * .04 + drop
    if kind == "goldie": return goldie_on(q, lambda t: LC.hen(kind, t, x, y, s, yaw, 0, L, rd, pose=pose, face=face, wet=min(wet, .3), **kw))
    return LC.hen(kind, q, x, y, s, yaw, 0, L, rd, pose=pose, face=face, wet=wet, **kw)
def goldie_on(p, fn):
    """Goldie as B draws her: bright golden-yellow (not mud-khaki) with the rounded laced ruff (barely wet: the wet ruff goes pointy)"""
    t = Plane(); an = fn(t); lift_fig(t, .75)
    hd = an.get("head") if isinstance(an, dict) else None
    if hd is not None and len(hd) >= 3:      # her ruff redrawn as soft round scallops with a thin black lace edge (zigzags read as teeth)
        hx, hy, hr = map(float, hd[:3])
        for row, (dy_, w_, n_, r_) in enumerate(((2.3, 1.25, 6, .42), (1.95, 1.2, 6, .4), (1.6, 1.1, 6, .38), (1.25, .9, 5, .36))):
            for j in range(n_):
                tt = (j - (n_ - 1) / 2) / max(1, (n_ - 1) / 2)
                cx_, cy_ = hx + tt * hr * w_, hy + hr * dy_ + abs(tt) ** 2 * hr * .18
                sc = ellipse(cx_, cy_, hr * r_, hr * r_ * .9)
                t.flat(sc, "#f2bf3a"); t.ink(sc, max(1.5, hr * .06), "#2a1a10")
                t.flat(ellipse(cx_ - hr * .06, cy_ - hr * .08, hr * r_ * .45, hr * r_ * .3), "#ffe08a", alpha=.8)
    k = np.array([1.12, 1.0, .62], np.float32); a = np.clip(t.a, 0, 1)[..., None]
    t.rgb[:] = np.minimum(t.rgb * k, a)
    p.rgb[:] = t.rgb + p.rgb * (1 - t.a[..., None]); p.a[:] = t.a + p.a * (1 - t.a)
    if getattr(p, "liz", False): pass
    return an

# ---------------------------------------------------------------- SHOT 1: WATERLINE: he surfaces with Goldie in his jaws; on 'pulled' the heave
P1 = dict(x=640.0, y=760.0, s=600.0, yaw=-62.0, pitch=0.0)   # three-quarter profile: the long monitor snout reads (lead review)
WATER_Y1 = 1040.0    # the lens ON the water: only his head and neck break the surface
def s1_bg(): return rw_plate("WL_golden", "WATERLINE", "golden")["img"]
def _cut_water(pls, y0):
    yy = np.arange(H, dtype=np.float32)[:, None]
    k = np.clip((y0 + 6 - yy) / 12.0, 0, 1)
    for p in pls: p.rgb *= k[..., None]; p.a *= k[:, 0][:, None] if False else k
    return pls
def s1_liz(stt):
    heave, = stt
    pl = rw_plate("WL_golden", "WATERLINE", "golden"); rd = rd_to((P1["x"], P1["y"]), pl["sun"])
    p = Plane(); dy = -150 if heave else 0
    liz_draw(p, P1["x"], P1["y"] + dy, P1["s"], P1["yaw"], P1["pitch"], LF, rd, pose="swim", face="public", wet=1.0)
    return tinted(_cut_water([p], WATER_Y1), (1.45, 1.4, 1.3))
def s1_hen(stt):
    heave, wing = stt
    pl = rw_plate("WL_golden", "WATERLINE", "golden"); rd = rd_to((P1["x"], P1["y"]), pl["sun"])
    tmp = Plane(); dy = -150 if heave else 0
    a = liz_draw(tmp, P1["x"], P1["y"] + dy, P1["s"], P1["yaw"], P1["pitch"], LF, rd, pose="swim", face="public", wet=1.0)
    p = Plane()
    if heave: hen_hang(p, a, "goldie", 420, "panic", 1.0, "hang", yaw=-25, rd=rd, beak=.4, drop=80, dx=-110)
    else: hen_hang(p, a, "goldie", 420, "panic", 1.0, "flap_up" if wing > 0 else "flap_down", yaw=-25, rd=rd, beak=.8, drop=80, dx=-110)
    jx, jy = a["jaw_hold"]           # her back feathers pinched in his jaws: a tuft from the jaw line down into her ruff
    for k_, ang in enumerate((100, 80, 118)):
        LC.feather(p, jx - 40 + k_ * 22, jy + 34, 70, ang, "goldie_ruff", LF, rd, curl=.2, lace=False)
    # a rim of warm light round her (the sun behind): she separates from his dark head at phone size
    rim = Plane(); m = cv2.dilate((p.a > .5).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 2.5); rim.a[:] = m * .95; rim.rgb[:] = rim.a[..., None] * np.array([1.0, .9, .62], np.float32)
    return _cut_water([rim, p], WATER_Y1 + (0 if heave else 30))
def s1_jaw(stt):
    """his upper jaw redrawn over her back feathers (the pinch reads as IN his jaws)"""
    heave, = stt
    pl = rw_plate("WL_golden", "WATERLINE", "golden"); rd = rd_to((P1["x"], P1["y"]), pl["sun"])
    p = Plane(); dy = -150 if heave else 0
    a = liz_draw(Plane(), P1["x"], P1["y"] + dy, P1["s"], P1["yaw"], P1["pitch"], LF, rd, pose="swim", face="public", wet=1.0)
    full = Plane()
    liz_draw(full, P1["x"], P1["y"] + dy, P1["s"], P1["yaw"], P1["pitch"], LF, rd, pose="swim", face="public", wet=1.0)
    jx, jy = a["jaw_hold"]; hx, hy = a["hinge"]; sx_, sy_ = a["snout"]
    m = rast_poly([(hx - 20, hy - 60), (sx_ + 20, sy_ - 60), (sx_ + 20, jy + 10), (hx - 20, jy + 10)])
    full.rgb *= m[..., None]; full.a *= m
    return tinted([full], (1.45, 1.4, 1.3))
def rast_poly(pts):
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)
def s1_splash(stt):
    kind, = stt
    pl = rw_plate("WL_golden", "WATERLINE", "golden")
    p = Plane(); cx = P1["x"] + 190; y0 = WATER_Y1     # the foam ring round his NECK (Goldie stays clear of it)
    rr = np.random.default_rng(3 + kind)
    big = 1.0 if kind == 0 else 1.6 if kind == 1 else .7
    # the foam ring round his neck at the waterline
    ring = ellipse(cx, y0, 210 * big, 34 * big)
    p.flat(D.path_diff(ring, ellipse(cx, y0 - 6, 150 * big, 20 * big)), "#eef4f0", alpha=.9)
    p.ink(ring, 3, "#4a6a6a", alpha=.6)
    for j in range(14 if kind < 2 else 6):        # droplets and crown spikes
        a = math.radians(-170 + j * 160 / 13.0)
        ln = rr.uniform(.5, 1.0) * 140 * big
        x1, y1 = cx + math.cos(a) * 200 * big, y0 + math.sin(a) * ln
        p.stroke([(cx + math.cos(a) * 150 * big, y0 - 4), (x1, y1)], 14 * big, 3, "#f4faf8", taper=(0, .7), alpha=.9)
        p.flat(ellipse(x1 + rr.uniform(-10, 10), y1 - rr.uniform(10, 40) * big, 9 * big, 11 * big), "#f4faf8", alpha=.9)
        p.ink(ellipse(x1 + rr.uniform(-10, 10), y1 - rr.uniform(10, 40) * big, 9 * big, 11 * big), 2, "#4a6a6a", alpha=.5)
    for j in range(3):   # ripple rings spreading
        p.ink(ellipse(cx, y0 + 20 + j * 26, 260 + j * 120, 40 + j * 16), 4, "#e0ecea", alpha=.5 - .12 * j)
    return [p]
S1 = Shot(1, s1_bg, dict(liz=s1_liz, hen=s1_hen, jaw=s1_jaw, splash=s1_splash), lambda: L_of(rw_plate("WL_golden", "WATERLINE", "golden")),
          dict(liz=(False,), hen=(False, 1), jaw=(False,), splash=(0,)), median=46, keep=dict(liz=.55, hen=.4, jaw=.55))
def shot1(c, f, st):
    heave = swap(st, "lizard", "heave_up", 41, f)
    wing = 1 if math.sin(ch(st, "goldie", "wing", math.sin(f * math.pi / 2)) * 1.0 + 1e-6) >= 0 and ch(st, "goldie", "wing", math.sin(f * math.pi / 2)) >= 0 else -1
    dy = ch(st, "lizard", "dy")
    spl = 0 if not heave else (1 if f < 62 else 2)
    items = [("liz", (heave,), dict(dy=dy)), ("hen", (heave, wing if not heave else 0), dict(dy=dy)),
             ("jaw", (heave,), dict(dy=dy)), ("splash", (spl,))]
    frame(c, st, S1, items)

# ---------------------------------------------------------------- RESCUE_LOW: THE RESCUE POSE (2, 19, 20, 21), the crowd
CROWD_REGION = (-30.0, 585.0, 1110.0, 880.0)
CROWD_S = (46.0, 120.0)
def rl_plate(tod): return rw_plate("RL_" + tod, "RESCUE_LOW", tod)
def rescue_liz(tod, garland="none", lift=0.0):
    pl = rl_plate(tod); R = dict(LC.RESCUE_POSE); rd = rd_to((R["x"], R["y"]), pl["sun"])
    R["y"] -= lift
    p = Plane(); a = liz_draw(p, L=LF, rd=rd, garland=garland, **R)
    return p, a, rd
def rl_liz(stt):
    tod, garland, lift = stt
    p, a, rd = rescue_liz(tod, garland, lift); return tinted([p], rl_plate(tod)["tint"])
def rl_hen(stt):
    tod, kind, s, face, swing = stt
    pl = rl_plate(tod); _, a, rd = rescue_liz(tod)
    p = Plane(); hen_hang(p, a, kind, s, face, 1.0, "hang", yaw=-25, swing=swing, rd=rd, beak=(.5 if face == "furious" else None))
    return tinted([p], pl["tint"])
def rl_jaw(stt):
    tod, garland = stt
    p, a, rd = rescue_liz(tod, garland)
    hx, hy = a["hinge"]; sx_, sy_ = a["snout"]; jx, jy = a["jaw_hold"]
    m = rast_poly([(hx - 30, min(hy, sy_) - 120), (sx_ + 30, min(hy, sy_) - 120), (sx_ + 30, jy + 6), (hx - 30, jy + 6)])
    p.rgb *= m[..., None]; p.a *= m
    return tinted([p], rl_plate(tod)["tint"])
def rl_crowd(stt):
    tod, n, pose, front = stt
    pl = rl_plate(tod); rd = rd_to((540, 520), pl["sun"])
    p = Plane()
    LC.flock(p, n, CROWD_REGION, LF, rd, seed=21, golden=False, pose=pose, s_far=CROWD_S[0], s_near=CROWD_S[1],
             look_at=((470, 720) if pose != "peck" else None))
    if front:       # the named hen at the front of the crowd (Pearl, wings half open / Dot looking at him)
        kind, x, y, s, face, ps = front
        LC.hen(kind, p, x, y, s, 30 if x < 470 else -30, 0, LF, rd, pose=ps, face=face, look=(.6 if x < 470 else -.6, .2))
    p.rgb[:] = cv2.GaussianBlur(p.rgb, (0, 0), 2.2); p.a[:] = cv2.GaussianBlur(p.a, (0, 0), 2.2)
    hz = np.array(D.C(LC.RIVER_SUN[tod]["haze"]), np.float32)
    p.rgb[:] = p.rgb * .8 + hz[None, None, :] * p.a[..., None] * .2
    return tinted([p], pl["tint"])
def rl_sheets(stt):
    tod, ph = stt
    _, a, rd = rescue_liz(tod)
    p = Plane(); t = ph / 6.0
    jx, jy = a["jaw_hold"]; cx_, cy_ = a["chest"]
    for (x0, y0, ln) in ((jx - 40, jy + 10, 120), (jx + 60, jy + 5, 90), (cx_ - 30, cy_ + 40, 150), (cx_ + 60, cy_ + 50, 110)):
        yt = y0 + ln * t
        p.stroke([(x0, yt), (x0 + 4, yt + 40), (x0 - 2, yt + 80)], 12, 3, "#e8f4f6", alpha=.75 * (1 - t * .6), taper=(.2, .8))
        p.flat(ellipse(x0 - 2, yt + 96 + 30 * t, 8, 11), "#e8f4f6", alpha=.85 * (1 - t * .5))
    return tinted([p], rl_plate(tod)["tint"])
def rl_hoist(stt):
    tod, w = stt
    pl = rl_plate(tod); rd = rd_to((470, 900), pl["sun"])
    p = Plane()
    for j, (x, k) in enumerate(((330, "speckle"), (470, "brown"), (600, "gold"), (720, "red"))):
        LC.hen(k, p, x + (6 if (w + j) % 2 else -6), 1150 + (j % 2) * 16, 150, (-50 if j < 2 else 50), 0, LF, rd, pose="stand", face="furious",
               look=(0, -.6), head_dy=.08)
    return tinted([p], pl["tint"])
def rl_bg(tod): return lambda: rl_plate(tod)["img"]
def rl_shot(n, tod, med, crowd_ref, hen_ref, garland="none", hoist=False):
    layers = dict(liz=rl_liz, hen=rl_hen, jaw=rl_jaw, crowd=rl_crowd, sheets=rl_sheets)
    if hoist: layers["hoist"] = rl_hoist
    bgf = {"golden": lambda: rl_plate("golden")["img"], "dawn_warm": lambda: rl_plate("dawn_warm")["img"], "dusk": lambda: rl_plate("dusk")["img"],
           "moon": lambda: water_detail(rl_plate("moon")["img"], 1000, 21, lit=(.7, .78, .95), k=1.5, mask=rl_plate("moon")["water"])}[tod]
    return Shot(n, bgf, layers, lambda: L_of(rl_plate(tod), .3 if tod != "moon" else .12, (1, .82, .55) if tod != "moon" else (.75, .85, 1)),
                dict(liz=(tod, garland, 0.0), hen=hen_ref, crowd=crowd_ref), median=med, keep=dict(liz=.55, hen=.4, jaw=.55, crowd=.3))
S2 = rl_shot(2, "golden", 46, ("golden", 200, "peck", None), ("golden", "goldie", 240, "relief", 0.0))
PEARL2 = ("pearl", 230, 880, 160, "awed", "flap_up")
def shot2(c, f, st):
    awed = swap(st, "crowd", "awed", 202, f)
    dy = ch(st, "lizard", "dy"); sw = round(ch(st, "goldie", "swing") * 2) / 2
    ph = int((f - 115) // 4) % 6
    face = "relief" if not blink(st, "goldie") else "sleep"
    items = [("crowd", ("golden", 200, "awed" if awed else "peck", PEARL2 if awed else None)),
             ("liz", ("golden", "none", 0.0), dict(dy=dy)), ("hen", ("golden", "goldie", 240, face, sw), dict(dy=dy)),
             ("jaw", ("golden", "none"), dict(dy=dy)), ("sheets", ("golden", ph), dict(dy=dy))]
    frame(c, st, S2, items)

S19 = rl_shot(19, "dawn_warm", 42, ("dawn_warm", 120, "cheer", ("dot", 220, 880, 150, "awed", "stand")), ("dawn_warm", "rusty", 290, "furious", 0.0), "wilting")
S20 = rl_shot(20, "dusk", 40, ("dusk", 80, "cheer", None), ("dusk", "blackhen", 290, "dazed", 0.0), "wilting")
S21 = rl_shot(21, "moon", 32, ("moon", 25, "cheer", None), ("moon", "speckled", 290, "calm", 0.0), "wilting", hoist=True)
def rescue_again(c, f, st, S, tod, kind, face, n, front=None, hoist_f=None, cheer_f=None):
    dy = ch(st, "lizard", "dy"); sw = round(ch(st, kind if act(st, kind) else "hen", "swing") * 2) / 2
    ph = int((f - st["f0"]) // 4) % 6
    hoist = hoist_f is not None and swap(st, "crowd", "hoist", hoist_f, f)
    lift = 0.0
    wob = 0
    if hoist: wob = (f // 4) % 2; lift = 10.0 + 3 * wob
    cheer = swap(st, "crowd", "cheer", cheer_f or st["f0"], f)
    items = [("crowd", (tod, n, "cheer" if cheer else "awed", front)), ("liz", (tod, "wilting", 0.0), dict(dy=dy - lift)),
             ("hen", (tod, kind, 290, face, sw), dict(dy=dy - lift)), ("jaw", (tod, "wilting"), dict(dy=dy - lift)), ("sheets", (tod, ph), dict(dy=dy - lift)),
             ("hoist", (tod, wob)) if hoist else None]
    frame(c, st, S, items)
def shot19(c, f, st): rescue_again(c, f, st, S19, "dawn_warm", "rusty", "furious", 120, ("dot", 220, 880, 150, "awed", "stand"), cheer_f=1779)
def shot20(c, f, st): rescue_again(c, f, st, S20, "dusk", "blackhen", "dazed", 80, cheer_f=1873)
def shot21(c, f, st): rescue_again(c, f, st, S21, "moon", "speckled", "calm", 25, hoist_f=2008, cheer_f=1954)

# ---------------------------------------------------------------- SHOT 3: EYE_CLOSE: the eye slides to the crowd, the mouth curls
P3 = dict(x=500.0, y=740.0, s=640.0, yaw=88.0, pitch=2.0)
def s3_plate(): return rw_plate("EC_golden", "EYE_CLOSE", "golden")
def s3_bg(): return s3_plate()["img"]
def s3_crowd(stt):
    pl = s3_plate(); rd = rd_to((540, 400), pl["sun"]); p = Plane()
    LC.flock(p, 60, (-40.0, 250.0, 1120.0, 560.0), LF, rd, seed=33, golden=False, pose="awed", s_far=70, s_near=150, look_at=(500, 740))
    p.rgb[:] = cv2.GaussianBlur(p.rgb, (0, 0), 5); p.a[:] = cv2.GaussianBlur(p.a, (0, 0), 5)
    return [p]
def s3_liz(stt):
    curl, = stt
    pl = s3_plate(); rd = rd_to((P3["x"], P3["y"]), pl["sun"]); p = Plane()
    liz_draw(p, P3["x"], P3["y"], P3["s"], P3["yaw"], P3["pitch"], LF, rd, pose="swim", face="scan", wet=.6,
              look=(-.75, .05), lid=(.42 if curl else .3), smile=(1.25 if curl else .45),
              holds=lambda q, a: hen_hang(q, a, "goldie", 260, "relief", .6, "hang", yaw=60, rd=rd))
    return [p]
S3 = Shot(3, s3_bg, dict(crowd=s3_crowd, liz=s3_liz), lambda: L_of(s3_plate()), dict(crowd=0, liz=(False,)), median=44, keep=dict(liz=.55))
def shot3(c, f, st):
    curl = swap(st, "lizard", "curl", 294, f)
    frame(c, st, S3, [("crowd", 0), ("liz", (curl,), dict(dy=ch(st, "lizard", "dy")))])

# ---------------------------------------------------------------- R_CAM: the rock's back (8, 12, 13)
ROW_FULL = ("brown", "gold", "pearl", "dot", "goldie", "red", "white", "black", "rusty", "gold", "brown", "speckle")
ROW_GAP = ("brown", "gold", None, "dot", "goldie", "red", "white", "black", "rusty", "gold", "brown", "speckle")      # Pearl is gone (12)
PR = dict(x=575.0, y=540.0, s=235.0, yaw=118.0, pitch=8.0, head_yaw=-38.0)
def r_plate(tod, pile, row, row_pose="look", moon_low=False):
    kw = dict(pile=pile, row=row, row_pose=row_pose)
    if moon_low: kw["sun"] = (-.05, .1, 1.0)
    return rw_plate("R_%s_%d_%s_%s_%d" % (tod, pile, hashlib.sha1(repr(row).encode()).hexdigest()[:6], row_pose, moon_low), "R_CAM", tod, **kw)
def r_liz(stt):
    tod, pose, face, garland, belly, pile, row, pose_r, moon_low, sil = stt
    pl = r_plate(tod, pile, row, pose_r, moon_low); rd = rd_to((PR["x"], PR["y"]), pl["sun"]); p = Plane()
    kw = dict(PR)
    if pose == "climb": kw.update(x=520.0, y=700.0, yaw=150.0, head_yaw=-50.0)
    if pose == "set_down": kw.update(x=650.0, y=760.0, head_yaw=-55.0)
    if sil:
        a = liz_draw(p, L=LF, rd=rd, pose=pose, face=face, garland=garland, belly=belly, silhouette=((.05, .055, .08), 1.0), **kw)
        sh = np.roll(np.roll(p.a, 7, 0), 3, 1)
        rim = np.clip(p.a - sh, 0, 1)
        rim = cv2.GaussianBlur(rim, (0, 0), 1.2)
        q = Plane(); q.a[:] = np.clip(rim * 1.6, 0, 1); q.rgb[:] = q.a[..., None] * np.array(D.C(PAL["moon_rim"]), np.float32)
        p2 = Plane(); p2.rgb[:] = p.rgb; p2.a[:] = p.a
        gy = np.clip((np.arange(H, dtype=np.float32) - 380) / 600.0, 0, 1)[:, None, None]
        p2.rgb[:] = p2.rgb + p2.a[..., None] * (1 - gy) * np.array([.05, .07, .13], np.float32)
        rrs = np.random.default_rng(13)
        ys, xs = np.nonzero(p.a[::24, ::24] > .9)
        for j in rrs.permutation(len(ys))[:90]:
            cx, cy = xs[j] * 24 + 12, ys[j] * 24 + 12
            p2.ink(ellipse(cx, cy, 11, 8), 2.5, "#3c4660", alpha=.8, clip=p.a)
        ex, ey, er = a.get("eye", (0, 0, 0))
        if er: p2.flat(ellipse(ex, ey, er * .45, er * .3), "#c8a040", alpha=.9)
        if garland != "none":     # the garland stays visible on the dark form: drawn with and without it, the difference laid on top
            g1 = Plane(); LC.lizard(g1, L=LF, rd=rd, pose=pose, face=face, garland=garland, belly=belly, **kw)
            g0 = Plane(); LC.lizard(g0, L=LF, rd=rd, pose=pose, face=face, garland="none", belly=belly, **kw)
            gm = np.clip(np.abs(g1.rgb - g0.rgb).max(2) * 6, 0, 1) * np.clip(g1.a, 0, 1)
            gm = cv2.GaussianBlur(cv2.dilate(gm, np.ones((3, 3), np.uint8)), (0, 0), .8)
            col = g1.rgb / np.maximum(g1.a, 1e-4)[..., None] * np.array([.75, .8, .95], np.float32)
            p2.rgb[:] = col * gm[..., None] + p2.rgb * (1 - gm[..., None]); p2.a[:] = np.maximum(p2.a, gm)
        return [p2, q]
    liz_draw(p, L=LF, rd=rd, pose=pose, face=face, garland=garland, belly=belly, **kw)
    return tinted([p], pl["tint"])
def sky_lift(img, tod, y1=640):
    """the night sky keeps its blue: a gradient from deep blue at the top to the plate at y1 (never flat black)"""
    if tod != "night": return img
    img = np.asarray(img, np.float32).copy()
    t = np.clip(1 - np.arange(H, dtype=np.float32) / y1, 0, 1)[:, None, None]
    return np.clip(img + t * np.array([.04, .06, .13], np.float32), 0, 1)
def r_fg(stt):
    """the cool shade over the river edge under the rock (the field behind a red caption word, and real darks above the band)"""
    k, = stt
    p = shade_low(1250, 1420, k, (.03, .05, .12))
    return [p]
def r_shot(n, tod, pile, row, row_pose, ref_liz, med, moon_low=False, fg=.5):
    bgf = lambda: sky_lift(water_detail(under(r_plate(tod, pile, row, row_pose, moon_low)["img"], r_fg((fg,))[0]), 1240, n, k=1.6), tod)
    return Shot(n, bgf, dict(liz=r_liz), lambda: L_of(r_plate(tod, pile, row, row_pose, moon_low), .12 if tod != "dawn" else .25,
                (.75, .85, 1) if tod != "dawn" else (1, .86, .7)), dict(liz=ref_liz), median=med, keep=dict(liz=.5))
REF8 = ("night", "rock_settle", "public", "fresh", 0, 0, ROW_FULL, "look", False, False)
S8 = r_shot(8, "night", 0, ROW_FULL, "look", REF8, 32)
def shot8(c, f, st):
    sit = swap(st, "lizard", "rock_sit", 778, f)
    stt = ("night", "rock_settle" if sit else "climb", "public", "fresh", 0, 0, ROW_FULL, "look", False, False)
    frame(c, st, S8, [("liz", stt, dict(dy=ch(st, "lizard", "dy") + (0 if sit else -80)))])   # the climbing hind claw clear of the band
REF12 = ("dawn", "rock_bask", "shut", "fresh", 1, 1, ROW_GAP, "look", False, False)
S12 = r_shot(12, "dawn", 1, ROW_GAP, "look", REF12, 38, fg=.72)
def shot12(c, f, st):
    frame(c, st, S12, [("liz", REF12, dict(dy=ch(st, "lizard", "dy")))])
REF13 = ("night", "rock_sit", "private", "wilting", 1, 1, ROW_GAP, "asleep", True, True)
S13 = r_shot(13, "night", 1, ROW_GAP, "asleep", REF13, 30, moon_low=True)
def shot13(c, f, st):
    low = swap(st, "lizard", "lower", 1303, f)
    stt = ("night", "set_down" if low else "rock_sit", "private", "wilting", 1, 1, ROW_GAP, "asleep", True, True)
    frame(c, st, S13, [("liz", stt, dict(dy=ch(st, "lizard", "dy")))])

# ---------------------------------------------------------------- ROCK_CLOSE (10, 28): the tongue; the public face simply gone
PC = dict(x=540.0, y=640.0, s=380.0, yaw=-42.0, pitch=6.0)
def rc_plate(): return rw_plate("RC_night", "ROCK_CLOSE", "night", rock=False)
def rc_bg():
    pl = rc_plate(); p = Plane()
    rd = rd_to((540, 1000), pl["sun"])
    LC.rock(p, "old", LF, rd, x=560, y=1700, w=1500, view="side", moss=True)
    tinted([p], pl["tint"])
    return under(pl["img"], p)
def rc_liz(stt):
    face, tongue, garland, belly, catch = stt
    pl = rc_plate(); rd = rd_to((PC["x"], PC["y"]), pl["sun"]); p = Plane()
    kw = dict(PC)
    if face == "private": kw.update(y=PC["y"] + 30, pitch=0.0)
    if tongue: kw.update(head_pitch=-24.0)          # the tongue aims down at Dot, not into the sky
    liz_draw(p, L=LF, rd=rd, pose="rock_sit", face=face, tongue=tongue, garland=garland, belly=belly, catch=catch, **kw)
    return tinted([p], pl["tint"])
def rc_dot(stt):
    face, = stt
    pl = rc_plate(); rd = rd_to((200, 1100), pl["sun"]); p = Plane()
    LC.hen("dot", p, 150, 1130, 330, 40, 0, LF, rd, pose="roost", face=face, head_dy=.05)
    return tinted([p], pl["tint"])
S10 = Shot(10, rc_bg, dict(liz=rc_liz, dot=rc_dot), lambda: L_of(rc_plate(), .12, (.75, .85, 1)), dict(liz=("public", 0, "fresh", 0, True), dot=("sleep",)),
           median=32, keep=dict(liz=.5, dot=.4))
def cur(st, aid, default=""):
    a = act(st, aid); d, db, bl = str(a.get("drawing") or ""), str(a.get("drawing_b") or ""), float(a.get("blend") or 0.0)
    return (db if (db and bl >= .5) else d) or default
def shot10(c, f, st):
    nm = cur(st, "lizard", "rock_close_public")
    priv = "private" in nm; snap = not priv
    dn = cur(st, "dot", "corner_asleep"); dot1 = "one_eye" in dn
    tg = 0
    if priv: tg = 1 if nm.endswith("tongue_out") else 3 if nm.endswith("fork") else 2
    stt = ("private", tg, "fresh", 0, False) if (priv and not snap) else ("public", 0, "fresh", 0, True)
    frame(c, st, S10, [("dot", ("one_eye" if dot1 else "sleep",)), ("liz", stt, dict(dy=ch(st, "lizard", "dy")))])
S28 = Shot(28, rc_bg, dict(liz=rc_liz), lambda: L_of(rc_plate(), .12, (.75, .85, 1)), dict(liz=("public", 0, "brown", 2, True)), median=30, keep=dict(liz=.5))
def shot28(c, f, st):
    priv = swap(st, "lizard", "private", 2722, f)
    stt = ("private", 0, "brown", 2, False) if priv else ("public", 0, "brown", 2, True)
    frame(c, st, S28, [("liz", stt, dict(dy=ch(st, "lizard", "dy")))])

# ---------------------------------------------------------------- SHOT 29: KILL_LOW: he looms; on 'ate' the jaws clamp on her. SHOWN.
def k_plate(): return rw_plate("K_moon", "KILL_LOW", "moon", rock=False)
ROCKTOP29 = 1040.0
def k_bg():
    pl = k_plate(); p = Plane(); rd = rd_to((540, 1000), pl["sun"])
    LC.rock(p, "old", LF, rd, x=520, y=1900, w=1700, view="side", moss=True)
    tinted([p], pl["tint"])
    return under(pl["img"], p)
BLOOD29 = [(470.0, 1120.0, 95.0), (760.0, 1160.0, 70.0), (300.0, 1180.0, 48.0)]
def k_liz(stt):
    kind, = stt
    pl = k_plate(); rd = rd_to((400, 600), pl["sun"]); p = Plane()
    if kind == "loom":
        liz_draw(p, 330, 560, 430, 52, 2, LF, rd, pose="loom", face="private", jaw=.85, belly=2, garland="brown")
    elif kind == "wide":
        liz_draw(p, 310, 520, 430, 52, 2, LF, rd, pose="loom", face="private", jaw=1.05, belly=2, garland="brown", head_pitch=8)
    else:
        def held(q, a):
            jx, jy = a["jaw_hold"]
            LC.goldie(q, jx + 30, jy + 20, 300, -40, 0, LF, rd, pose="flap_up", face="panic")
        liz_draw(p, 520, 800, 430, 40, 2, LF, rd, pose="strike", face="private", jaw=.22, belly=2, garland="brown", holds=held)
    return tinted([p], pl["tint"])
def k_hen(stt):
    pl = k_plate(); rd = rd_to((720, 900), pl["sun"]); p = Plane()
    goldie_on(p, lambda t: LC.goldie(t, 740, 900, 300, -45, 0, LF, rd, pose="stand", face="trust", look=(-.7, -.8)))
    return tinted([p], pl["tint"])
def k_burst(stt):
    t, = stt
    pl = k_plate(); rd = rd_to((600, 800), pl["sun"]); p = Plane()
    LC.feather_burst(p, 600, 860, t, LF, rd, gold=True, n=18, size=100, seed=29)
    return tinted([p], (.85, .88, 1.0))
def k_blood(stt):
    p = Plane(); LC.blood(p, BLOOD29, LF, seed=29); return tinted([p], (.8, .78, .85))
S29 = Shot(29, k_bg, dict(liz=k_liz, hen=k_hen, burst=k_burst, blood=k_blood), lambda: L_of(k_plate(), .1, (.75, .85, 1)),
           dict(liz=("loom",), hen=0), median=30, keep=dict(liz=.5, hen=.45, burst=.6, blood=.8))
def shot29(c, f, st):
    wide = swap(st, "lizard", "anticip", 2810, f); strike = swap(st, "lizard", "strike", 2814, f)
    t = ch(st, "burst", "burst.t", clamp01((f - 2814) / 46.0))
    tq = round(t * 24) / 24.0
    items = []
    if strike:
        items = [("blood", 0), ("liz", ("strike",)), ("burst", (tq,))]
    else:
        items = [("hen", 0), ("liz", ("wide",) if wide else ("loom",))]
    frame(c, st, S29, items)      # no bump (Choreographer, 2026-12-13)
_SF = {}
def _strike_frame(st):
    k = st.get("f0")
    if k not in _SF:
        f0, f1 = int(st.get("f0", 2798)), int(st.get("f1", 2861))
        _SF[k] = next((g for g in range(f0, f1) if U.latched(st, "lizard", ["strike"], 2814, g)), 2814)
    return _SF[k]

# ---------------------------------------------------------------- SHOT 30: PILE_CLOSE: her golden feather falls onto the pile
def pc_plate(): return rw_plate("PC_night", "PILE_CLOSE", "night", rock=False, props=False)
PILE30 = (540.0, 1150.0, 620.0)
FALL30 = [(470.0, 300.0), (600.0, 520.0), (480.0, 720.0), (560.0, 860.0)]
def pc_bg():
    pl = pc_plate(); p = Plane(); rd = rd_to((540, 900), pl["sun"])
    # the rock's base across the top of the insert (seen from above), and the dark wet hollow
    rk = spline([(-60, -40), (1140, -40), (1140, 420), (900, 520), (540, 560), (200, 520), (-60, 440)], t=.7)
    LC.form(p, rk, PAL["rock_grey"], light=LF, shade=PAL["rock_sh"], core=.12, rim=LC.RIM, rim_dir=rd, rim_px=4, ink=5, ink_col=INK_W, R=300)
    for j in range(5):
        p.stroke([(80 + j * 210, 470 - (j % 2) * 30), (160 + j * 210, 380)], 4, 2, PAL["rock_sh"], alpha=.6)
    rr0 = np.random.default_rng(31)
    for j in range(160):          # drawn strata, cracks and lichen on the rock's foot (never noise)
        x, y = rr0.uniform(-20, W + 20), rr0.uniform(0, 560)
        if j % 3: p.stroke([(x - 70, y), (x, y + rr0.uniform(-12, 12)), (x + 70, y + rr0.uniform(-10, 10))], 5, 2, "#5a5c62" if j % 2 else "#b4b6b8", alpha=.55)
        else: r_ = rr0.uniform(8, 20); p.flat(ellipse(x, y, r_ * 1.3, r_), "#9aa078", alpha=.7)
    hol = ellipse(540, 1120, 470, 240)
    p.flat(hol, "#4a3e34", alpha=.8, blur=14)
    sand = [(-60, 520), (W + 60, 520), (W + 60, H + 60), (-60, H + 60)]
    p.grad(sand, [(0, "#7a6e60"), (.5, "#5a5048"), (1, "#3a3640")], (0, 560), (0, H), alpha=.9)   # wet sand, lit by the moon above, cooler toward us
    p.grad(spline([(-60, 260), (1140, 260), (1140, 420), (900, 520), (540, 560), (200, 520), (-60, 440)], t=.7),
           [(0, "#6a6a76"), (1, "#2e2c36")], (0, 260), (0, 560), alpha=.75)       # the foot turns away from the moon: a real gradient
    for j in range(60):           # the rock's worn foot: long lit and dark strata where it meets the sand
        x, y = rr0.uniform(-40, W + 40), rr0.uniform(290, 540); ln = rr0.uniform(60, 160)
        p.stroke([(x - ln, y), (x, y + rr0.uniform(-8, 8)), (x + ln, y + rr0.uniform(-6, 6))], 6, 2, "#8a8c94" if j % 2 else "#34343c", alpha=.7)
    rr = np.random.default_rng(30)
    for j in range(900):          # wet sand: drawn ripples, pebbles and grains round the hollow (never noise)
        x, y = rr.uniform(-20, W + 20), rr.uniform(560, H + 20)
        if j % 9 == 0:
            r_ = rr.uniform(5, 11); p.flat(ellipse(x, y, r_ * 1.4, r_), "#8a8278" if j % 2 else "#5a544c"); p.ink(ellipse(x, y, r_ * 1.4, r_), 2, INK_W, alpha=.6)
        else:
            ln = rr.uniform(30, 90); p.stroke([(x - ln, y), (x, y - 5), (x + ln, y + 2)], 4, 2, "#a89878" if j % 2 else "#2a2018", alpha=.5)
    tinted([p], pl["tint"])
    return under(pl["img"], p)
def pc_pile(stt):
    h, golden = stt
    pl = pc_plate(); rd = rd_to((540, 900), pl["sun"]); p = Plane()
    LC.pile(p, PILE30[0], PILE30[1], h, LF, rd, golden=golden, w=PILE30[2], view="top")
    return tinted([p], [min(1, v * 1.8) for v in pl["tint"]])
def pc_feather(stt):
    t, = stt
    pl = pc_plate(); rd = rd_to((540, 600), pl["sun"]); p = Plane()
    top = LC._pile_items  # the landing point = the pile's top (stage 12 heap)
    q = Plane(); a = LC.pile(q, PILE30[0], PILE30[1], 12, LF, rd, w=PILE30[2], view="top")
    path = FALL30[:-1] + [a["top"]]
    P = np.asarray(path, float); n = len(P) - 1; u = min(.9999, t) * n; i = int(u); fr = u - i
    x = P[i][0] + (P[i + 1][0] - P[i][0]) * fr; y = P[i][1] + (P[i + 1][1] - P[i][1]) * fr
    ang = -14 + (1 - t) * 26 * math.sin(t * 9.0)
    LC.feather(p, x, y, PILE30[2] * .42 * 1.25, ang, "goldie_ruff", LF, rd, curl=.25, lace=True)
    return tinted([p], [min(1, v * 1.35) for v in pl["tint"]])
def pc_chin(stt):
    pl = pc_plate(); rd = rd_to((540, 300), pl["sun"]); p = Plane()
    liz_draw(p, 640, 150, 560, -40, 40, LF, rd, pose="rock_sit", face="private", garland="brown", belly=2, head_pitch=-25)   # his eye in the insert
    return tinted([p], pl["tint"])
S30 = Shot(30, lambda: np.clip(pc_bg() * 1.0 + np.array([.03, .035, .05], np.float32), 0, 1), dict(pile=pc_pile, feather=pc_feather, chin=pc_chin), lambda: L_of(pc_plate(), 0.0), dict(pile=(12, False), chin=0),
           median=32, keep=dict(pile=.6, feather=.7, chin=.5))
def shot30(c, f, st):
    land = swap(st, "rock", "pile13", 2890, f)
    lf = _land_frame(st)
    if land: items = [("pile", (13, True)), ("chin", 0)]
    else:
        t = clamp01((f - st["f0"]) / max(1.0, lf - st["f0"]))
        items = [("pile", (12, False)), ("feather", (round(t, 3),)), ("chin", 0)]
    frame(c, st, S30, items)
_LF30 = {}
def _land_frame(st):
    k = st.get("f0")
    if k not in _LF30:
        f0, f1 = int(st.get("f0", 2861)), int(st.get("f1", 2943))
        _LF30[k] = next((g for g in range(f0, f1) if U.latched(st, "rock", ["pile13"], 2890, g)), 2890)
    return _LF30[k]

# ---------------------------------------------------------------- 53-55: the new rock at blue hour (the payoff, the LAST FRAME)
NEWROW = (("speckled", 150, 1160, 250, 25), ("brown", 360, 1210, 270, -20), ("gold", 560, 1180, 260, 15), ("white", 760, 1215, 270, -25),
          ("speckle", 950, 1170, 250, 20), ("red", 260, 1010, 190, 30), ("black", 860, 1010, 190, -30))
def nw_plate(): return rw_plate("NW_blue", "NR_CAM_WIDE", "bluehour", new_pile=3)
def np_plate(): return rw_plate("NP_blue", "NR_CAM_PUSH", "bluehour", new_pile=3)
def nw_liz(stt):
    which, chin = stt
    pl = nw_plate() if which == "wide" else np_plate()
    top = pl["rock"].get("top", [540, 880])
    rd = rd_to(top, pl["sun"]); p = Plane()
    s = 230.0 if which == "wide" else 290.0
    liz_draw(p, top[0] - 20, top[1] - s * .95, s, -28, 6, LF, rd, pose=("chin_tuck" if chin else "rock_sit"), face="public", garland="fresh2",
              belly=1, head_pitch=(-14 if which == "push" else 0))
    return tinted([p], pl["tint"])
def nw_hens(stt):
    which, = stt
    pl = nw_plate() if which == "wide" else np_plate(); rd = rd_to((540, 1000), pl["sun"]); p = Plane()
    for (k, x, y, s, yw) in sorted(NEWROW, key=lambda r: r[2]):
        y, s = y - 20, s * .88
        if which == "push": y, s = y + 40, s * 1.08
        LC.hen(k, p, x, y, s, yw, 0, LF, rd, pose="stand", face="calm", look=(0, .15))
    # the cool shade on their chests and the sand (the field behind ROCK in 54)
    sh = shade_low(1180, 1330, .55, (.04, .06, .1))
    p.rgb[:] = p.rgb * (1 - sh.a[..., None] * .7)
    return tinted([p], pl["tint"])
S53 = Shot(53, lambda: water_detail(under(nw_plate()["img"], shade_low(1220, 1420, .5, (.04, .06, .1))), 1180, 53, k=1.6), dict(liz=nw_liz, hens=nw_hens),
           lambda: L_of(nw_plate(), .15, (.8, .88, 1)), dict(liz=("wide", False), hens=("wide",)), median=34, keep=dict(liz=.5, hens=.4))
def shot53(c, f, st):
    chin = swap(st, "lizard", "chin_high", 4994, f)
    frame(c, st, S53, [("liz", ("wide", chin), dict(dy=ch(st, "lizard", "dy"))), ("hens", ("wide",))])
def np_glint(stt):
    pl = np_plate(); rk = pl["rock"]; p = Plane()
    hx, hy = rk.get("hollow", [420, 1150]); rd = rd_to((hx, hy), pl["sun"])
    w_ = (rk["box"][2] - rk["box"][0]) / 2.1 * .9
    LC.pile(p, hx, hy + w_ * .02 * 0 + 10, 3, LF, rd, new=True, w=w_, glint=1.0)
    return tinted([p], [min(1, v * 1.3) for v in pl["tint"]])
S54 = Shot(54, lambda: water_detail(under(np_plate()["img"], shade_low(1200, 1380, .62, (.04, .06, .1))), 1180, 54, k=1.6), dict(liz=nw_liz, hens=nw_hens, glint=np_glint),
           lambda: L_of(np_plate(), .15, (.8, .88, 1)), dict(liz=("push", False), hens=("push",)), median=34, keep=dict(liz=.5, hens=.4))
def shot54(c, f, st):
    gl = swap(st, "rock", "glint", 5081, f) or swap(st, "newrock", "glint", 5081, f)
    frame(c, st, S54, [("glint", 0) if gl else None, ("liz", ("push", False), dict(dy=ch(st, "lizard", "dy"))), ("hens", ("push",))])

def lt_plate(): return rw_plate("LT_blue", "LENS_TURN", "bluehour", rock=False)
def lt_bg():
    pl = lt_plate(); p = Plane(); rd = rd_to((540, 1000), pl["sun"])
    LC.rock(p, "new", LF, rd, x=560, y=1980, w=1600, view="side")
    tinted([p], pl["tint"])
    return under(pl["img"], p)
TURN55 = dict(look_flock=(-64.0, (-.55, .05), "public"), eyes_to_lens=(-64.0, (.75, .05), "lens"), turn_1=(-50.0, (.6, .03), "lens"),
              turn_2=(-38.0, (.45, .02), "lens"), turn_3=(-30.0, (.32, 0), "lens"), turn_4=(-26.0, (.25, 0), "lens"), look_at_lens=(-24.0, (.22, 0), "lens"))
def lt_liz(stt):
    name, = stt
    yaw, look, face = TURN55[name]
    pl = lt_plate(); rd = rd_to((540, 640), pl["sun"]); p = Plane()
    hy = dict(turn_2=-8.0, turn_3=-14.0, turn_4=-18.0, look_at_lens=-20.0).get(name, 0.0)    # only three-quarter: the long snout stays (a monitor, not a frog)
    hp = dict(turn_1=-6.0, turn_2=-12.0, turn_3=-17.0, turn_4=-20.0, look_at_lens=-22.0).get(name, 0.0)
    if name == "look_at_lens": look = (.85, .2); face = "private"; hy = -6.0   # front-ish: both eyes, pupils on the lens, snout still long
    liz_draw(p, 600, 640, 500, yaw, 4, LF, rd, pose="lens_turn", face=face, look=look, garland="fresh2", belly=1, head_yaw=hy, head_pitch=hp,
              smile=(-.35 if name == "look_at_lens" else None), lid=(.24 if face == "lens" else .34 if name == "look_at_lens" else None))
    return tinted([p], pl["tint"])
S55 = Shot(55, lt_bg, dict(liz=lt_liz), lambda: L_of(lt_plate(), .12, (.8, .88, 1)), dict(liz=("look_flock",)), median=34, keep=dict(liz=.5))
def shot55(c, f, st):
    name = "look_flock"
    for nm, fr in (("eyes_to_lens", 5192), ("turn_1", 5195), ("turn_2", 5197), ("turn_3", 5199), ("turn_4", 5202), ("look_at_lens", 5206)):
        if swap(st, "lizard", nm, fr, f): name = nm
    frame(c, st, S55, [("liz", (name,), dict(dy=ch(st, "lizard", "dy")))])

# the low shade per shot (y0, y1 peak, k, k at the bottom): darks above and under the band
SHADE = {1: (1300, 1560, .82, .55), 2: (1250, 1560, .8, .5), 3: (1050, 1540, .9, .6), 12: (1230, 1380, .72, .4), 19: (1250, 1560, .8, .5), 20: (1250, 1560, .8, .5),
         21: (1250, 1560, .6, .4)}
SHOTS = {"1": shot1, "2": shot2, "3": shot3, "8": shot8, "10": shot10, "12": shot12, "13": shot13, "19": shot19, "20": shot20, "21": shot21,
         "28": shot28, "29": shot29, "30": shot30, "53": shot53, "54": shot54, "55": shot55}
SHOT_OBJ = {1: S1, 2: S2, 3: S3, 8: S8, 10: S10, 12: S12, 13: S13, 19: S19, 20: S20, 21: S21, 28: S28, 29: S29, 30: S30, 53: S53, 54: S54, 55: S55}
