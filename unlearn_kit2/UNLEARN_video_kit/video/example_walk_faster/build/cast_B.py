"""cast_B.py - Artist B's cast and sets for walk_faster shots 1-7, 33-36, 38-43.

Owns: the golden-hour street (one 3D layout, three times of day: gold, sunset, last), the jogger, the beagle (a real dog,
SDF-modelled and painted per camera), the coffee drops, the walkway mat on the paving, the freeze treatment, the waltz pair.
The planner, follower, Beanie Man, the crowd kit, the Hallway and the prediction layer come from build/walk_cast.py
(Artist A, read only).

Method (crab_pulls / genius_habits B): every drawing of a shot is painted once with depthlight Planes, finished with the
light pass (source behind, glow, haze, rays, rim, bloom) and ONE fixed grade per shot (black point <= .05, total gamma
.45-2.6, measured on the shot's first job), then kept in build/cache_B/. Per frame a shot only places kept images.
No grain anywhere."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_B"); os.makedirs(CACHE, exist_ok=True)
INK = (0.20, 0.15, 0.17)            # warm ink (crab lesson: lands near the reference line after the grade)
FONT_CAP = "ARLRDBD.TTF"


def G():
    """Artist A's shared cast (read only)."""
    import walk_cast
    return walk_cast


# ====================================================================== small helpers
def v3(*a): return np.array(a, np.float64)
def unit(v):
    v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_in(t): t = max(0.0, min(1.0, t)); return t ** 3
def lerp(a, b, t): return a + (b - a) * t
def C3(c): return np.array(D.C(c), np.float32)


def rot_pts(pts, ang, cx, cy):
    a = math.radians(ang); c_, s_ = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c_ - (y - cy) * s_, cy + (x - cx) * s_ + (y - cy) * c_) for x, y in pts]


def mask_path(a, x0=0, y0=0, thr=.5):
    m = (a > thr).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for c in cs:
        c = c.reshape(-1, 2)
        if len(c) < 3: continue
        c = cv2.approxPolyDP(c.reshape(-1, 1, 2).astype(np.float32), .6, True).reshape(-1, 2)
        if len(c) < 3: continue
        p.moveTo(float(c[0][0] + x0 + .5), float(c[0][1] + y0 + .5))
        for q in c[1:]: p.lineTo(float(q[0] + x0 + .5), float(q[1] + y0 + .5))
        p.close()
    return p


class Cam:
    """pinhole camera (crab_cast.Cam copy). world: x right, y up, z forward. screen y down."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0):
        self.e = v3(*eye); self.fwd = unit(v3(*target) - self.e)
        r = unit(np.cross(self.fwd, up)); u = np.cross(r, self.fwd)
        self.r, self.u, self.f, self.cx, self.cy = r, u, f, cx, cy
    def cam(self, P):
        d = np.asarray(P, float) - self.e
        return np.array([d @ self.r, d @ self.u, d @ self.fwd])
    def pt(self, P):
        c = self.cam(P); z = max(c[2], 1e-3)
        return (self.cx + self.f * c[0] / z, self.cy - self.f * c[1] / z)
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return self.f * r / max(self.depth(P), 1e-3)
    def light(self, Lw):
        L = unit(Lw); return (float(L @ self.r), float(-(L @ self.u)), float(-(L @ self.fwd)))
    def quad(self, pts):
        return poly([self.pt(P) for P in pts])
    def ray(self, px, py):
        return unit(self.fwd + (px - self.cx) / self.f * self.r - (py - self.cy) / self.f * self.u)


# ====================================================================== the kept-image cache (cast_C method)
_SRC = [os.path.join(HERE, n) for n in ("cast_B.py", "walk_cast.py")] + [os.path.join(KIT, "depthlight.py")]
def _stamp():
    return "|".join("%d" % int(os.path.getmtime(f)) for f in _SRC if os.path.exists(f))

_STAMP0 = None
_SRC_OF = {}
def _stamp0():
    global _STAMP0
    if _STAMP0 is None: _STAMP0 = _stamp()
    return _STAMP0

def _source(fn):
    """a function's source as it was when this process first asked: an edit to the shot file during a render must not start a second bake"""
    if fn not in _SRC_OF: _SRC_OF[fn] = inspect.getsource(fn)
    return _SRC_OF[fn]

def _key(name, args):
    return name + "_" + hashlib.sha1(repr((name, sorted(args.items()), _stamp0())).encode()).hexdigest()[:14]

def to_skia(rgba8):
    a = rgba8[..., 3:4].astype(np.float32) / 255
    pm = rgba8.copy(); pm[..., :3] = (rgba8[..., :3].astype(np.float32) * a + .5).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(pm), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return img.makeRasterImage() or img

_MEM = {}
def kept(name, fn, deps=(), **args):
    """fn() -> {name: uint8 RGBA array or (array, (x0, y0))}, painted once and kept on disk. deps: the shot file's functions the
    drawing depends on (their source is part of the key). Returns {name: (skia image, (x0, y0))}."""
    src = hashlib.sha1("".join(_source(d) for d in deps).encode()).hexdigest()[:10] if deps else ""
    k = _key(name, dict(args, _src=src))
    if k in _MEM: return _MEM[k]
    idx = os.path.join(CACHE, k + ".json")
    out = {}
    if os.path.exists(idx):
        try:
            meta = json.load(open(idx))
            for nm, (fn_, x0, y0) in meta.items():
                im = cv2.imread(os.path.join(CACHE, fn_), cv2.IMREAD_UNCHANGED)
                out[nm] = (to_skia(cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA)), (x0, y0))
            _MEM[k] = out; return out
        except Exception:
            out = {}
    res = fn(); meta = {}
    for nm, v in res.items():
        arr, (x0, y0) = (v if isinstance(v, tuple) else (v, (0, 0)))
        if arr.shape[2] == 3: arr = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
        f_ = "%s_%s.png" % (k, nm)
        tmp = os.path.join(CACHE, "tmp_%d_%s" % (os.getpid(), f_))
        cv2.imwrite(tmp, cv2.cvtColor(arr, cv2.COLOR_RGBA2BGRA)); os.replace(tmp, os.path.join(CACHE, f_))
        meta[nm] = (f_, int(x0), int(y0)); out[nm] = (to_skia(arr), (int(x0), int(y0)))
    tmp = idx + ".%d.tmp" % os.getpid(); json.dump(meta, open(tmp, "w")); os.replace(tmp, idx)
    _MEM[k] = out; return out


# ====================================================================== the finish: light pass + one fixed grade per shot
def Lstar(img):
    lum = D.lum(np.clip(img, 0, 1)); return np.where(lum > .008856, 116 * np.cbrt(lum) - 16, 903.3 * lum)

def grade_params(img, median=34.0):
    b = min(.05, float(np.percentile(img.max(axis=2), 1.0) * .9))     # black point held at .05: a raised one killed the ginger (Artist C)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        g = min(max(g, .45 / g_tot), 2.6 / g_tot)          # the TOTAL gamma stays in .45-2.6 (an over-bright frame once stacked to 15)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return (b, g_tot)

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(x, k=.6):
    """shadows pushed warm-neutral (the crab lesson: the curve alone leaves them blue-violet)"""
    if not k: return x
    L = D.lum(x)[..., None]; w = np.clip(1 - L / .45, 0, 1) ** 1.5 * k
    return np.clip(x + w * np.array([.05, .02, -.06], np.float32), 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(sun=(x,y), glow=[(x,y,r,col,k,falloff)], rays=dict(mask,k,length,tint,src), haze=[(y0,y1,col,k)],
    motes=dict(box,n,seed,col), bloom=(thr,k,tint), vig=k, sat)"""
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32)
        if occl is not None: m = m * (1 - np.clip(occl, 0, 1))
        img = D.rays(img, rs.get("src", L["sun"]), m, k=rs.get("k", .5), length=rs.get("length", .8), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 60)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(1.6, 3.2)
            mot.add(ellipse(x, y, rr, rr), mo.get("col", "#fff0d0"), alpha=r_.uniform(.35, .85), blur=1)
        img = img + mot.rgb * .7
    bl = L.get("bloom", (.8, .4, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return img

def finish(layers, L, prm=None, median=34.0, occl=None, warm=.5):
    """layers: [(Plane, compose opts)] back to front -> (float RGB, grade params)"""
    img = D.compose(layers)
    img = light_pass(img, L, occl)
    if prm is None: prm = grade_params(img, median)
    img = warm_darks(grade_fixed(img, prm), warm)
    for (m, k) in L.get("sat_masks", ()):          # restore saturation inside a character's outline (the cat's ginger)
        lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * (1 + k * m[..., None]), 0, 1)
    img = D.soften(img, .3, 1.0)
    return img, prm

def rgba8(img, a=None):
    rgb = D.to8(img)
    al = np.full(rgb.shape[:2], 255, np.uint8) if a is None else (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    return np.dstack([rgb, al])

def sprite_of(img, a, pad=4, feather=0.0):
    if feather: a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), feather)
    ys, xs = np.nonzero(a > .004)
    if not len(xs): return np.zeros((1, 1, 4), np.uint8), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgba8(img[y0:y1, x0:x1], a[y0:y1, x0:x1]), (x0, y0)

def patch_of(img, box, feather=10):
    x0, y0, x1, y1 = [int(v) for v in box]
    h, w = y1 - y0, x1 - x0
    a = np.ones((h, w), np.float32)
    if feather:
        rx = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / feather, 0, 1)
        ry = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / feather, 0, 1)
        a = np.minimum(rx[None, :], ry[:, None])
    return rgba8(img[y0:y1, x0:x1], a), (x0, y0)

def bake(builder, jobs, front=None, median=34.0, warm=.5):
    """render each job once and cut named sprites from it. jobs: [(kwargs, {name: 'full' | (plane tag, box or None)})].
    front: {tag: [tags kept in the plate that cover it]}. The grade is measured on the FIRST job and fixed for the rest."""
    out = {}; prm = None; front = front or {}
    for kw, ex in jobs:
        layers, Lp, occl, planes = builder(**kw)
        img, prm2 = finish(layers, Lp, prm, median=median, occl=occl, warm=warm)
        if prm is None: prm = prm2
        for name, spec in ex.items():
            if spec == "full": out[name] = rgba8(img); continue
            tag, box = spec
            a = planes[tag].a.copy()
            for t2 in front.get(tag, ()): a *= 1 - planes[t2].a
            if box is not None:
                bm = np.zeros_like(a); x0, y0, x1, y1 = box; bm[y0:y1, x0:x1] = 1
                a *= cv2.GaussianBlur(bm, (0, 0), 6)
            out[name] = sprite_of(img, a, pad=3)
    return out


# ---------------------------------------------------------------------- per-frame placing
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
def put(c, item, dx=0.0, dy=0.0, alpha=1.0):
    img, (x0, y0) = item
    if alpha >= .999: c.drawImage(img, x0 + dx, y0 + dy, LIN)
    elif alpha > .002: c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha))

def put_scaled(c, item, k, px, py, dx=0.0, dy=0.0, alpha=1.0):
    """a sprite scaled by k about the screen point (px, py) (pop-ins)"""
    if k <= .002: return
    c.save(); c.translate(px + dx, py + dy); c.scale(k, k); c.translate(-px, -py)
    put(c, item, alpha=alpha); c.restore()

def put_rot(c, item, ang, px, py, dx=0.0, dy=0.0):
    c.save(); c.translate(px + dx, py + dy); c.rotate(ang); c.translate(-px, -py)
    img, (x0, y0) = item; c.drawImage(img, x0, y0, LIN); c.restore()

def pop_k(lf, start, n=6):
    """0 -> 1.10 at 2/3 -> 1.0 over n frames"""
    t = (lf - start) / n
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    return 1.10 * (t / .6667) if t < .6667 else 1.10 - .10 * (t - .6667) / .3333




# ====================================================================== THE GOLDEN-HOUR STREET (one layout, three times of day)
# World (metres): x across the street, y up, z down the street toward the low sun. Our pavement x 0..4 (the shopfronts at
# x = 0, the buildings behind them at x < 0), the kerb at x = 4, the road x 4..11 (y -0.15), the far pavement x 11..14, the
# far facades at x = 14. Cam convention: looking +z, world +x is screen LEFT (so the road is on the left looking at the sun).
KERB, ROAD1, FAR_X = 4.0, 11.0, 14.0
ROAD_Y = -0.15
BLD_W = 7.0                                  # one building every 7 m along each side
Z_END = 330.0                                # the street ends here: only sky and a hazy skyline beyond

TOD = {
    "gold":   dict(sun=(1.0, .80, .52), sky_top="#7c86b8", sky_mid="#f0b070", sky_hor="#ffd59a", haze="#f4c48e",
                   amb=(.50, .52, .70), bounce=(1.0, .72, .45), shadow="#5a5a8e", glare=1.0, elev=6.5, sun_core="#fff4d6"),
    "sunset": dict(sun=(1.0, .62, .40), sky_top="#5c5894", sky_mid="#d8788a", sky_hor="#ffae6a", haze="#f29a7e",
                   amb=(.48, .44, .66), bounce=(1.0, .60, .42), shadow="#55488a", glare=1.05, elev=3.5, sun_core="#ffe6c0"),
    "last":   dict(sun=(1.0, .72, .44), sky_top="#6c74ac", sky_mid="#eea070", sky_hor="#ffc27a", haze="#f2b07e",
                   amb=(.48, .48, .68), bounce=(1.0, .66, .42), shadow="#58508c", glare=1.05, elev=5.0, sun_core="#fff0cc"),
}
# building palette along each side: (wall, trim, fascia, height); shop fascias are plain colour boards (no lettering)
_BLD_OURS = [("#c98f6a", "#f0dcc0", "#2f5a56", 11.0), ("#e6cfa6", "#fff2dc", "#8a2f2a", 9.5), ("#a85a48", "#ead2b8", "#2a3a5a", 12.5),
             ("#d8b48a", "#f6e6cc", "#3e5a2e", 10.0), ("#b87a5a", "#efd6bc", "#5a2e48", 13.0), ("#e2c49c", "#fff0d8", "#2e4a6a", 9.0),
             ("#9c5446", "#e8ceb4", "#6a4a1e", 11.5), ("#d4a07c", "#f4e0c6", "#24504a", 10.5)]
_BLD_FAR = [("#b8826a", "#ecd6bc", "#3a4a6a", 12.0), ("#ddc39c", "#fbecd2", "#6a2a2a", 10.0), ("#a46450", "#e6ccb2", "#2a4a3a", 13.5),
            ("#cfa882", "#f2e0c8", "#4a3a5a", 9.5), ("#c08a66", "#efd8be", "#2e3e5e", 11.0), ("#e4ccaa", "#fff2de", "#5a3a22", 12.0)]

def _bld(side, z):
    tab = _BLD_OURS if side == 0 else _BLD_FAR
    i = np.floor(z / BLD_W).astype(np.int64)
    return i, i % len(tab)

def _hgt(side, idx):
    tab = _BLD_OURS if side == 0 else _BLD_FAR
    return np.array([t[3] for t in tab], np.float32)[idx]

def _cols(side, idx, k):
    tab = _BLD_OURS if side == 0 else _BLD_FAR
    return np.array([C3(t[k]) for t in tab], np.float32)[idx]

def _h2(a, b):
    """hash of two int arrays -> 0..1"""
    x = (a.astype(np.int64) * 73856093) ^ (b.astype(np.int64) * 19349663)
    return ((x % 1000) + 1000) % 1000 / 1000.0

def sun_dir(tod):
    e = math.radians(TOD[tod]["elev"])
    return unit(v3(.05, math.tan(e), 1.0))

def cam_rays(cam):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
    d = cam.fwd[None, None, :] + ((xx - cam.cx) / cam.f)[..., None] * cam.r[None, None, :] - ((yy - cam.cy) / cam.f)[..., None] * cam.u[None, None, :]
    return d / np.linalg.norm(d, axis=2, keepdims=True)

def sun_px(cam, tod):
    """where the sun sits on screen for this camera (it is at infinity along sun_dir)"""
    S = sun_dir(tod); return cam.pt(cam.e + S * 1e4)

def street_set(cam, tod="gold", sun_at=None):
    """the street seen by cam, ray-cast per pixel. Returns (Plane with the opaque set, info dict: sky mask, depth, sun pixel).
    sun_at: a screen pixel for the sun disc and its glow (defaults to the true projection)."""
    T = TOD[tod]; S = sun_dir(tod); e = cam.e
    d = cam_rays(cam); dx, dy, dz = d[..., 0], d[..., 1], d[..., 2]
    INF = 1e9
    t_best = np.full((H, W), INF); kind = np.zeros((H, W), np.int8)     # 0 sky 1 pavement 2 road 3 our wall 4 far wall 5 far pavement
    with np.errstate(divide="ignore", invalid="ignore"):
        tg = np.where(dy < -1e-6, (0 - e[1]) / dy, INF)
        tr = np.where(dy < -1e-6, (ROAD_Y - e[1]) / dy, INF)
        tw0 = np.where(dx < -1e-6, (0 - e[0]) / dx, INF)
        tw1 = np.where(dx > 1e-6, (FAR_X - e[0]) / dx, INF)
    gx, gz = e[0] + tg * dx, e[2] + tg * dz
    ok = (tg > 0) & (((gx >= 0) & (gx <= KERB)) | ((gx >= ROAD1) & (gx <= FAR_X))) & (gz < Z_END * 3)
    t_best = np.where(ok, tg, t_best); kind = np.where(ok, np.where(gx >= ROAD1, 5, 1), kind)
    rx_, rz_ = e[0] + tr * dx, e[2] + tr * dz
    ok = (tr > 0) & (rx_ > KERB) & (rx_ < ROAD1) & (tr < t_best) & (rz_ < Z_END * 3)
    t_best = np.where(ok, tr, t_best); kind = np.where(ok, 2, kind)
    for side, tw, kd in ((0, tw0, 3), (1, tw1, 4)):
        wz, wy = e[2] + tw * dz, e[1] + tw * dy
        i, idx = _bld(side, np.clip(wz, -1e6, 1e6))
        hb = _hgt(side, idx) + (_h2(i, np.full_like(i, side + 3)) - .5) * 1.2
        ok = (tw > 0) & (wy >= ROAD_Y - .01) & (wy <= hb) & (wz < Z_END) & (tw < t_best)
        t_best = np.where(ok, tw, t_best); kind = np.where(ok, kd, kind)
    t = np.where(t_best < INF, t_best, 0)
    Px, Py, Pz = e[0] + t * dx, e[1] + t * dy, e[2] + t * dz
    rgb = np.zeros((H, W, 3), np.float32)
    sun = np.array(T["sun"], np.float32); amb = np.array(T["amb"], np.float32); bnc = np.array(T["bounce"], np.float32)
    # ---- ground (pavement slabs, road, far pavement)
    g = (kind == 1) | (kind == 5)
    if g.any():
        u, v = Pz / .62, Px / .92
        row = np.floor(v).astype(np.int64); uu = u + (row % 2) * .5; col_ = np.floor(uu).astype(np.int64)
        fu, fv = uu - np.floor(uu), v - np.floor(v)
        hsh = _h2(row, col_)
        alb = mix_arr(C3("#b9aa9a"), C3("#d2c2ae"), hsh)
        grout = np.clip(1 - np.minimum(np.minimum(fu, 1 - fu) * .62, np.minimum(fv, 1 - fv) * .92) / .018, 0, 1)
        alb = alb * (1 - .32 * grout[..., None])
        kerbstrip = (Px > KERB - .22) & (Px <= KERB) & (kind == 1)
        alb = np.where(kerbstrip[..., None], C3("#d9d2c8")[None, None, :] * (1 - .25 * ((np.floor(Pz / 1.0) % 2) == 0))[..., None], alb)
        rgb = np.where(g[..., None], alb, rgb)
    r_ = kind == 2
    if r_.any():
        n1 = _vnoise(Px * 1.3, Pz * .35, 7) * .5 + _vnoise(Px * 6, Pz * 2, 9) * .5
        alb = mix_arr(C3("#4e4a50"), C3("#6a6266"), n1)
        dash = (np.abs(Px - 7.5) < .07) & ((Pz % 6.0) < 3.0)
        edge = np.abs(Px - (KERB + .45)) < .05
        gutter = (Px < KERB + .14)
        alb = np.where(dash[..., None] | edge[..., None], C3("#e8e0cc")[None, None, :], alb)
        alb = np.where(gutter[..., None], alb * .62, alb)
        rgb = np.where(r_[..., None], alb, rgb)
    # ---- facades: shopfront at street level, upper floors with windows, a cornice at the top
    for side, kd in ((0, 3), (1, 4)):
        m = kind == kd
        if not m.any(): continue
        i, idx = _bld(side, Pz)
        wall = _cols(side, idx, 0); trim = _cols(side, idx, 1); fas = _cols(side, idx, 2)
        lz = Pz - i * BLD_W
        hb = _hgt(side, idx) + (_h2(i, np.full_like(i, side + 3)) - .5) * 1.2
        alb = wall.copy()
        brick = (_h2(np.floor(Py / .075).astype(np.int64), np.floor((Pz + (np.floor(Py / .075) % 2) * .11) / .22).astype(np.int64)) - .5) * .08
        alb = alb * (1 + brick[..., None])
        # upper windows: columns every 2.3 m, rows every 3 m above 4 m
        wc = (lz - .65) / 2.3; wr = (Py - 4.3) / 3.0
        fwc, fwr = wc - np.floor(wc), wr - np.floor(wr)
        win = (Py > 4.3) & (Py < hb - 1.2) & (fwc > .08) & (fwc < .56) & (fwr > .12) & (fwr < .72) & (lz > .4) & (lz < BLD_W - .4)
        frame = (Py > 4.1) & (Py < hb - 1.0) & (fwc > .03) & (fwc < .61) & (fwr > .06) & (fwr < .78) & (lz > .3) & (lz < BLD_W - .3) & ~win
        glass_up = mix_arr(C3("#3a3e58"), C3("#ffcf90"), np.clip(_h2(np.floor(wc).astype(np.int64) + i * 7, np.floor(wr).astype(np.int64)) * 1.4 - .55, 0, 1) * (1.0 if side == 1 else .6))
        alb = np.where(frame[..., None], trim, alb); alb = np.where(win[..., None], glass_up, alb)
        # cornice band
        cor = (Py > hb - .55) & (Py <= hb)
        alb = np.where(cor[..., None], trim * .92, alb)
        # shopfront: glass y .45-2.85 with mullions every 1.6 m, a fascia board 3.0-3.65, stall riser below the glass
        gls = (Py > .45) & (Py < 2.85) & (lz > .5) & (lz < BLD_W - .5)
        mul_ = gls & ((((lz - .5) / 1.6) % 1.0) < .045)
        door = (Py > 0) & (Py < 2.6) & (lz > BLD_W - 1.9) & (lz < BLD_W - .7)
        shop_g = mix_arr(C3("#2e2a36"), C3("#7a5a4e"), np.clip((Py - .45) / 2.4, 0, 1))
        alb = np.where(gls[..., None], shop_g, alb)
        alb = np.where(door[..., None], C3("#3a2c2a")[None, None, :] * 1.0, alb)
        alb = np.where(mul_[..., None], fas * .7, alb)
        fasc = (Py > 3.0) & (Py < 3.65) & (lz > .25) & (lz < BLD_W - .25)
        alb = np.where(fasc[..., None], fas, alb)
        riser = (Py <= .45) & (lz > .5) & (lz < BLD_W - .5)
        alb = np.where(riser[..., None], fas * .8, alb)
        # pilasters between shops
        pil = (lz < .25) | (lz > BLD_W - .25)
        alb = np.where((pil & (Py < 3.8))[..., None], trim * .85, alb)
        rgb = np.where(m[..., None], alb, rgb)
        if side == 0:
            shopglass = gls & m
        else:
            fshopglass = gls & m
    # ---- light: grazing sun, cool sky ambient, warm bounce off the sunny pavement, glare toward the sun, aerial haze
    N = np.zeros((H, W, 3), np.float32)
    N[..., 1] = ((kind == 1) | (kind == 2) | (kind == 5)).astype(np.float32)
    N[..., 0] = (kind == 3).astype(np.float32) - (kind == 4).astype(np.float32)
    ndl = np.clip(N[..., 0] * S[0] + N[..., 1] * S[1] + N[..., 2] * S[2], 0, 1)
    # shadow from the far facades onto the ground / our wall: march toward the sun to x = FAR_X
    with np.errstate(divide="ignore", invalid="ignore"):
        ts = (FAR_X - Px) / S[0]
    zs, ys = Pz + ts * S[2], Py + ts * S[1]
    i2, idx2 = _bld(1, zs)
    hb2 = _hgt(1, idx2) + (_h2(i2, np.full_like(i2, 4)) - .5) * 1.2
    shad = ((kind != 4) & (kind != 0) & (ys < hb2) & (zs < Z_END)).astype(np.float32)
    shad = cv2.GaussianBlur(shad, (0, 0), 2.0)
    vis = 1 - shad
    lit = amb[None, None, :] * .62 + sun[None, None, :] * (ndl * 4.2 * vis)[..., None]
    lit = lit + bnc[None, None, :] * (.22 * np.exp(-np.maximum(Py, 0) / 3.0) * ((kind == 3) | (kind == 4)))[..., None]
    lit = lit + bnc[None, None, :] * .10 * ((kind == 1) | (kind == 5))[..., None]
    out = rgb * lit
    # glare: the low sun's reflection streaks along the ground and the shop glass toward the sun
    R = d - 2 * (np.sum(d * N, axis=2, keepdims=True)) * N
    rs = np.clip(np.sum(R * S[None, None, :], axis=2), 0, 1)
    gl = (rs ** 90) * .75 + (rs ** 16) * .16
    gl = gl * vis * ((kind == 1) | (kind == 2) | (kind == 5)) * T["glare"]
    out = out + sun[None, None, :] * gl[..., None]
    # shop glass: a warm interior glow low in the window, the sky's reflection high
    sg = ((kind == 3) | (kind == 4)) & (Py > .45) & (Py < 2.85)
    refl = np.clip((Py - .9) / 2.0, 0, 1) * .35
    out = np.where(sg[..., None], out * (1 - refl[..., None]) + C3(T["sky_mid"]) * refl[..., None] * .8
                   + np.array((.20, .13, .06), np.float32) * np.exp(-((Py - .9) / .6) ** 2)[..., None], out)
    # aerial perspective toward the low sun
    hz = C3(T["haze"]); fog = 1 - np.exp(-t / 95.0)
    out = out * (1 - fog[..., None] * .85) + hz[None, None, :] * (fog[..., None] * .85)
    # ---- sky
    sp = sun_px(cam, tod) if sun_at is None else sun_at
    hor = cam.pt(cam.e + v3(0, 0, 1e5) + v3(0, 0, 0))[1]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    up = np.clip((hor - yy) / 900.0, 0, 1)[..., None]
    sky = ramp_arr(up[..., 0], [(0, C3(T["sky_hor"])), (.28, C3(T["sky_mid"])), (1.0, C3(T["sky_top"]))])
    dsun = np.hypot(xx - sp[0], yy - sp[1])
    sky = sky + (C3(T["sun_core"]) - sky) * np.exp(-(dsun / 420.0) ** 1.3)[..., None] * .8
    # a hazy far skyline at the end of the street
    skyl = _skyline(cam, xx, yy, hor)
    sky = np.where(skyl[..., None] > 0, sky * (1 - .18 * skyl[..., None]) + C3(T["haze"]) * .18 * skyl[..., None], sky)
    out = np.where((kind == 0)[..., None], sky, out)
    p = Plane(); p.rgb[:] = np.clip(out, 0, 1.4).astype(np.float32); p.a[:] = 1
    info = dict(kind=kind, t=t.astype(np.float32), sun=tuple(sp), hor=float(hor), P=(Px, Py, Pz), sky=(kind == 0).astype(np.float32),
                shopglass=((kind == 3) & (Py > .45) & (Py < 2.85)).astype(np.float32))
    return p, info

def _skyline(cam, xx, yy, hor):
    """far rooftops and a church spire at the end of the street, a soft band just above the horizon"""
    m = np.zeros((H, W), np.float32)
    # shapes in world at z ~ 600, x from -60 to 80
    rng = np.random.default_rng(11)
    for k in range(26):
        x0 = -70 + k * 6.0 + rng.uniform(-2, 2); w = rng.uniform(4, 9); h = rng.uniform(6, 20)
        a = cam.pt(v3(x0, 0, 600)); b = cam.pt(v3(x0 + w, h, 600))
        xl, xr = min(a[0], b[0]), max(a[0], b[0]); yt = min(a[1], b[1]); yb = max(a[1], b[1])
        m[(xx >= xl) & (xx <= xr) & (yy >= yt) & (yy <= yb + 2)] = 1
    return cv2.GaussianBlur(m, (0, 0), 2.5)

def mix_arr(a, b, t):
    t = np.asarray(t, np.float32)[..., None]
    return a[None, None, :] * (1 - t) + b[None, None, :] * t if np.ndim(t) == 3 else a * (1 - t) + b * t

def ramp_arr(t, stops):
    out = np.zeros(t.shape + (3,), np.float32) + stops[0][1]
    for (s0, c0), (s1, c1) in zip(stops, stops[1:]):
        k = np.clip((t - s0) / (s1 - s0 + 1e-9), 0, 1)[..., None]
        out = np.where((t >= s0)[..., None], c0 + (c1 - c0) * k, out)
    return out

def _vnoise(x, y, seed):
    """smooth value noise on world coordinates"""
    xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - xi, y - yi; fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    def h(a, b): return _h2(a + seed * 101, b - seed * 37)
    return (h(xi, yi) * (1 - fx) + h(xi + 1, yi) * fx) * (1 - fy) + (h(xi, yi + 1) * (1 - fx) + h(xi + 1, yi + 1) * fx) * fy


# ---------------------------------------------------------------------- street furniture (painted per camera, far to near)
LAMPS_Z = [6.0 + 16 * k for k in range(18)]
TREES_Z = [14.0 + 16 * k for k in range(17)]
BUS_Z = 27.0
AWNING_Z = (7.4, 13.6)
FAR_CARS = [(10.0, 18.0), (10.0, 33.0), (10.0, 52.0), (4.9, 70.0), (10.0, 95.0)]

def _hazed(col, depth, tod, k=95.0):
    f = (1 - math.exp(-depth / k)) * .85
    return tuple(np.array(D.C(col), np.float32) * (1 - f) + C3(TOD[tod]["haze"]) * f)

def _ink_w(depth, near=8.0):
    return float(max(1.6, min(near, 26.0 / max(depth, .5))))

def _box(p, cam, lo, hi, col, tod, L, ink=True, top=None, shade=.62):
    """an axis-aligned box: visible faces flat-lit (top lit by the sky, sides by the grazing sun), ink edges"""
    x0, y0, z0 = lo; x1, y1, z1 = hi
    V = [v3(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    if min(cam.depth(q) for q in V) < .25: return
    ctr = (v3(*lo) + v3(*hi)) / 2; dep = cam.depth(ctr)
    faces = [((0, 1, 3, 2), v3(-1, 0, 0)), ((4, 5, 7, 6), v3(1, 0, 0)), ((0, 1, 5, 4), v3(0, 0, -1)), ((2, 3, 7, 6), v3(0, 0, 1)),
             ((0, 2, 6, 4), v3(0, -1, 0)), ((1, 3, 7, 5), v3(0, 1, 0))]
    order = [0, 1, 4, 5, 2, 3]
    S = sun_dir(tod)
    for fi in order:
        idx, n = faces[fi]
        fc = sum(V[i] for i in idx) / 4
        if n @ (cam.e - fc) <= 0: continue
        k = .55 + .45 * max(0, n[1]) + 2.5 * max(0, float(n @ S))
        c0 = top if (n[1] > .5 and top is not None) else col
        cc = tuple(np.clip(np.array(_hazed(c0, dep, tod), np.float32) * (k if n[1] <= .5 else 1.0) * (shade if n[2] < -.5 else 1.0), 0, 1))
        shp = cam.quad([V[i] for i in (idx[0], idx[1], idx[3], idx[2])] if fi in (0, 1) else [V[i] for i in idx])
        p.flat(shp, cc)
        if ink: p.ink(shp, _ink_w(dep, 5), _hazed(INK, dep, tod), alpha=.85)

def _pole(p, cam, a, b, r, col, tod, L, rim=None):
    A, Bp = cam.pt(v3(*a)), cam.pt(v3(*b)); da, db = cam.depth(v3(*a)), cam.depth(v3(*b))
    if min(da, db) < .3: return
    ra, rb = cam.f * r / da, cam.f * r / db
    dx, dy = Bp[0] - A[0], Bp[1] - A[1]; n = math.hypot(dx, dy) + 1e-6; nx, ny = -dy / n, dx / n
    shp = poly([(A[0] + nx * ra, A[1] + ny * ra), (Bp[0] + nx * rb, Bp[1] + ny * rb), (Bp[0] - nx * rb, Bp[1] - ny * rb), (A[0] - nx * ra, A[1] - ny * ra)])
    dep = (da + db) / 2
    form(p, shp, _hazed(col, dep, tod), light=L, shade=_hazed(D.mul(col, (.5, .5, .62)), dep, tod), core=.0, grad=.7,
         rim=rim, rim_dir=(0, -1, 0) if rim else None, rim_px=3, ink=_ink_w(dep, 5), ink_col=_hazed(INK, dep, tod), R=max(2, (ra + rb) / 2))

def _blob(p, cam, centres, col, tod, L, rim, seed=0, ink=True):
    """a tree canopy: spheres projected, merged into one form, back-lit"""
    pts = [(cam.pt(v3(*c)), cam.rad(v3(*c), r), cam.depth(v3(*c))) for c, r in centres]
    if min(q[2] for q in pts) < .5: return
    shp = D.path_union(*[spline(ellipse(q[0][0], q[0][1], q[1], q[1] * .92, n=24)) for q in pts])
    dep = float(np.mean([q[2] for q in pts]))
    m = form(p, shp, _hazed(col, dep, tod), light=L, shade=_hazed(D.mul(col, (.45, .45, .6)), dep, tod), core=.15, grad=.7,
             rim=rim, rim_dir=(0, -1, -.2), rim_px=max(3, 40 / dep), ink=_ink_w(dep, 6) if ink else 0, ink_col=_hazed(INK, dep, tod), smooth=.35)
    mm = m.full(); rng = np.random.default_rng(seed)
    for q in pts:                                   # leaf clumps: a few soft darker scallops inside the crown
        for _ in range(4):
            ox, oy = rng.uniform(-.6, .6) * q[1], rng.uniform(-.3, .7) * q[1]
            p.multiply(ellipse(q[0][0] + ox, q[0][1] + oy, q[1] * .45, q[1] * .3), (.8, .8, .86), alpha=.3, blur=max(1, q[1] * .08), clip=mm)

def street_props(p, cam, tod, skip=(), only_far=None, want=()):
    """lamp posts and bollards on the kerb, street trees, the cafe awning, the bus stop, parked cars across the road.
    skip: names to leave out ('awning', 'bus', 'trees', 'lamps', 'cars'). only_far: draw only items deeper than this."""
    T = TOD[tod]; L = (0.0, -.35, -.55); rim = "#ffe2a8"
    items = []
    if "lamps" not in skip:
        for z in LAMPS_Z:
            items.append((cam.depth(v3(3.62, 2, z)), "lamp", z))
    if "trees" not in skip:
        for z in TREES_Z:
            items.append((cam.depth(v3(3.25, 3, z)), "tree", z))
    if "bus" not in skip: items.append((cam.depth(v3(3.1, 1.2, BUS_Z + 1.5)), "bus", BUS_Z))
    if "awning" not in skip: items.append((cam.depth(v3(.9, 2.9, sum(AWNING_Z) / 2)), "awning", 0))
    if "cars" in want:
        for (x, z) in FAR_CARS: items.append((cam.depth(v3(x, .8, z)), "car", (x, z)))
    items.sort(key=lambda q: -q[0])
    for dep, kind, z in items:
        if dep < .4 or (only_far is not None and dep < only_far): continue
        if kind == "lamp":
            _pole(p, cam, (3.62, 0, z), (3.62, 4.6, z), .07, "#2e3438", tod, L, rim=rim)
            _pole(p, cam, (3.62, 4.5, z), (3.1, 4.75, z), .04, "#2e3438", tod, L)
            hc = v3(3.08, 4.5, z); dh = cam.depth(hc)
            if dh > .4:
                q = cam.pt(hc); rr = cam.rad(hc, .2)
                form(p, ellipse(q[0], q[1], rr * 1.1, rr * .8), _hazed("#3a4046", dh, tod), light=L, shade=_hazed("#22262a", dh, tod), core=.1,
                     rim=rim, rim_dir=(0, -1, 0), rim_px=3, ink=_ink_w(dh, 5), ink_col=_hazed(INK, dh, tod))
                p.flat(ellipse(q[0], q[1] + rr * .7, rr * .7, rr * .25), _hazed("#f6e2b0", dh, tod))
            if "bollards" not in skip: _pole(p, cam, (3.68, 0, z + 1.7), (3.68, .85, z + 1.7), .09, "#363a40", tod, L, rim=rim)
        elif kind == "tree":
            _pole(p, cam, (3.25, 0, z), (3.25, 2.6, z), .11, "#5a4234", tod, L, rim=rim)
            _box(p, cam, (2.75, 0, z - .5), (3.75, .05, z + .5), "#4a3c30", tod, L, ink=False)
            rng = np.random.default_rng(int(z))
            cs = [((3.25 + rng.uniform(-.7, .7), 3.6 + rng.uniform(-.4, .9), z + rng.uniform(-.7, .7)), rng.uniform(.7, 1.1)) for _ in range(6)]
            _blob(p, cam, cs, "#7e8a4a", tod, L, "#ffd890", seed=int(z))
        elif kind == "bus":
            z0 = z
            _pole(p, cam, (2.65, 0, z0), (2.65, 2.55, z0), .05, "#3a4248", tod, L, rim=rim)
            _pole(p, cam, (2.65, 0, z0 + 3.2), (2.65, 2.55, z0 + 3.2), .05, "#3a4248", tod, L, rim=rim)
            _pole(p, cam, (3.55, 0, z0), (3.55, 2.55, z0), .05, "#3a4248", tod, L, rim=rim)
            _pole(p, cam, (3.55, 0, z0 + 3.2), (3.55, 2.55, z0 + 3.2), .05, "#3a4248", tod, L, rim=rim)
            _box(p, cam, (2.62, .2, z0), (2.68, 2.3, z0 + 3.2), "#9cb8c8", tod, L, ink=True)                 # back glass
            _box(p, cam, (2.5, 2.55, z0 - .1), (3.7, 2.68, z0 + 3.3), "#46525a", tod, L, top="#d8c8a8")
            _box(p, cam, (2.7, .42, z0 + .5), (3.05, .5, z0 + 2.7), "#7a5a3e", tod, L, top="#a07a54")
            _box(p, cam, (2.68, .7, z0 + 3.15), (3.5, 2.2, z0 + 3.25), "#e6d2a6", tod, L)                  # the blank ad panel
        elif kind == "awning":
            z0, z1 = AWNING_Z
            for k in range(8):                       # striped canvas: eight bands, cream / teal
                za, zb = z0 + (z1 - z0) * k / 8, z0 + (z1 - z0) * (k + 1) / 8
                q = [v3(0, 3.2, za), v3(0, 3.2, zb), v3(1.9, 2.6, zb), v3(1.9, 2.6, za)]
                if min(cam.depth(x) for x in q) < .3: continue
                dep = cam.depth(sum(q) / 4)
                cc = "#efe2c6" if k % 2 == 0 else "#2f6a64"
                p.flat(cam.quad(q), _hazed(D.mul(cc, (.82, .78, .8)), dep, tod))
                v = [v3(1.9, 2.6, za), v3(1.9, 2.6, zb), v3(1.9, 2.35, zb), v3(1.9, 2.35, za)]
                p.flat(cam.quad(v), _hazed(cc, dep, tod))
            for q in ([v3(0, 3.2, z0), v3(0, 3.2, z1), v3(1.9, 2.6, z1), v3(1.9, 2.6, z0)], [v3(1.9, 2.6, z0), v3(1.9, 2.6, z1), v3(1.9, 2.35, z1), v3(1.9, 2.35, z0)]):
                if min(cam.depth(x) for x in q) >= .3:
                    p.ink(cam.quad(q), _ink_w(cam.depth(sum(q) / 4), 6), _hazed(INK, cam.depth(sum(q) / 4), tod), alpha=.9)
            for zt in (8.6, 11.4):                   # cafe tables and chairs under it
                _pole(p, cam, (1.0, 0, zt), (1.0, .72, zt), .03, "#2e3236", tod, L)
                _box(p, cam, (.7, .72, zt - .3), (1.3, .76, zt + .3), "#c8b08a", tod, L, top="#e4cca4")
                _box(p, cam, (1.35, 0, zt - .2), (1.75, .45, zt + .2), "#3a4a4a", tod, L, top="#4a5a5a")
        elif kind == "car":
            x, zc = z
            col = ["#6a8aa0", "#b8483a", "#d8c8a8", "#3a4a5a", "#8a9a6a"][int(zc) % 5]
            _box(p, cam, (x - .9, .05, zc - 2.1), (x + .9, .95, zc + 2.1), col, tod, L, top=col)
            _box(p, cam, (x - .8, .95, zc - 1.2), (x + .8, 1.5, zc + 1.0), "#2e3442", tod, L, top=col)
            for zz in (zc - 1.4, zc + 1.4):
                _box(p, cam, (x - .95, -.15, zz - .35), (x + .95, .35, zz + .35), "#1e1e22", tod, L, ink=False)

def set_ink(p, info, k=1.0, tod="gold"):
    """the drawn line on the set: ink where the surface kind or the albedo changes, thin, fading with depth"""
    t = info["t"]; kind = info["kind"].astype(np.float32)
    lum_ = D.lum(np.clip(p.rgb, 0, 1))
    e1 = (np.abs(cv2.Sobel(kind, cv2.CV_32F, 1, 0, ksize=3)) + np.abs(cv2.Sobel(kind, cv2.CV_32F, 0, 1, ksize=3))) > .5
    gx, gy = cv2.Sobel(lum_, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(lum_, cv2.CV_32F, 0, 1, ksize=3)
    e2 = np.hypot(gx, gy) > .5
    e = (e1 | e2).astype(np.float32)
    e = cv2.GaussianBlur(e, (0, 0), .7)
    near = np.clip(18.0 / np.maximum(t, 1.0), .15, 1.0) * (info["kind"] > 0)
    a = np.clip(e * near * .55 * k, 0, 1)[..., None]
    p.rgb[:] = p.rgb * (1 - a) + np.array(_hazed(INK, 8.0, tod), np.float32) * a


# ====================================================================== THE BEAGLE (a real tricolour beagle, SDF model painted per camera)
# Dog local frame (design units, shoulder ~0.55): x to the dog's left, y up, z forward (the nose). scale 0.7 -> metres.
def _rotY(a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def _rotX(a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def _rotZ(a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])

def _sd_ell(q, c, r, R=None):
    d = q - c
    if R is not None: d = d @ R          # rows are points: d @ R == (R^T d^T)^T -> into the primitive's frame
    k0 = np.linalg.norm(d / r, axis=-1); k1 = np.linalg.norm(d / (r * r), axis=-1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-9)

def _sd_cap(q, a, b, ra, rb):
    pa = q - a; ba = b - a; h = np.clip((pa @ ba) / (ba @ ba), 0, 1)
    return np.linalg.norm(pa - h[..., None] * ba, axis=-1) - (ra + (rb - ra) * h)

def _smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)

DOG = dict(tan="#c8803e", tan_d="#9a5626", black="#2c2624", white="#f2ece2", ear="#9c5a2c", nose="#2a1e1c", eye="#2a1810",
           collar="#c8343a", tongue="#e07a80")

def beagle_parts(pose):
    """the primitive list for a pose. pose: phase 0..1 (trot), stride .0-.14, head_yaw/head_pitch (deg, about the neck),
    ear_lift 0..1, tail 0..1 (wag), mouth 0/1 (tongue out)"""
    ph = pose.get("phase", 0.0); st = pose.get("stride", .11)
    hy, hp = pose.get("head_yaw", 0.0), pose.get("head_pitch", 0.0)
    el = pose.get("ear_lift", 0.0); tw = pose.get("tail", 0.0)
    P = []                                   # (kind, params, part, k)
    P.append(("e", (v3(0, .56, -.03), v3(.19, .175, .36), None), "body", .0))
    P.append(("e", (v3(0, .535, .24), v3(.165, .195, .17), None), "chest", .06))
    P.append(("e", (v3(0, .575, -.30), v3(.175, .18, .17), None), "haunch", .06))
    P.append(("c", (v3(0, .60, .28), v3(0, .80, .45), .115, .095), "neck", .06))
    # legs: a diagonal trot (front-left with rear-right)
    def leg(side, front, off):
        s = math.sin(2 * math.pi * (ph + off)); lift = max(0.0, math.cos(2 * math.pi * (ph + off))) * .07
        sw = st * s; x = side * (.10 if front else .11)
        if front:
            sh, el_, pw = v3(x, .50, .24), v3(x, .27 + lift * .4, .25 + sw * .45), v3(x, .045 + lift, .27 + sw)
            P.append(("c", (sh, el_, .06, .05), "fleg", .03)); P.append(("c", (el_, pw, .048, .042), "fleg", .02))
            P.append(("e", (pw + v3(0, -.01, .03), v3(.05, .035, .065), None), "paw", .02))
        else:
            hip, kn, hk, pw = v3(x, .55, -.32), v3(x, .34, -.22 + sw * .35), v3(x, .16 + lift * .5, -.38 + sw * .8), v3(x, .04 + lift, -.33 + sw)
            P.append(("c", (hip, kn, .085, .06), "thigh", .04)); P.append(("c", (kn, hk, .055, .042), "rleg", .02))
            P.append(("c", (hk, pw, .042, .04), "rleg", .02)); P.append(("e", (pw + v3(0, -.01, .03), v3(.048, .034, .062), None), "paw", .02))
    leg(1, True, 0.0); leg(-1, True, .5); leg(1, False, .5); leg(-1, False, 0.0)
    # tail: up and a little forward, a wag about its root
    Rt = _rotZ(25 * math.sin(2 * math.pi * tw)); root = v3(0, .68, -.44)
    t1, t2 = root + Rt @ v3(0, .17, -.08), root + Rt @ v3(0, .33, -.04)
    P.append(("c", (root, t1, .04, .032), "tail", .03)); P.append(("c", (t1, t2, .032, .022), "tail", .01))
    # the head about the neck pivot
    piv = v3(0, .80, .45); Rh = _rotY(hy) @ _rotX(-hp)
    def H(q): return piv + Rh @ (q - piv)
    P.append(("e", (H(v3(0, .905, .50)), v3(.13, .12, .14), Rh), "skull", .05))
    P.append(("e", (H(v3(0, .845, .655)), v3(.074, .072, .115), Rh), "muzzle", .045))
    P.append(("e", (H(v3(0, .80, .625)), v3(.078, .055, .085), Rh), "jowl", .03))
    P.append(("e", (H(v3(0, .872, .765)), v3(.034, .028, .024), Rh), "nose", .012))
    for sd in (1, -1):
        Re = Rh @ _rotZ(sd * (8 + 30 * el)) @ _rotX(-6)
        P.append(("e", (H(v3(sd * .13, .815 + .03 * el, .50)), v3(.026, .135, .078), Re), "ear", .012))
        P.append(("e", (H(v3(sd * .064, .932, .608)), v3(.026, .022, .02), Rh), "eye", .0))
    if pose.get("mouth"):
        P.append(("e", (H(v3(0, .765, .64)), v3(.035, .012, .06), Rh @ _rotX(25)), "tongue", .01))
    return P, Rh, piv

def _dog_sdf(q, P, want_part=False):
    d = None; parts = []
    for kind, prm, part, k in P:
        if kind == "e": di = _sd_ell(q, prm[0], prm[1], prm[2])
        else: di = _sd_cap(q, prm[0], prm[1], prm[2], prm[3])
        if part in ("ear", "eye", "nose"): k = min(k, .012)
        d = di if d is None else _smin(d, di, k)
        if want_part: parts.append(di)
    return (d, np.stack(parts, -1)) if want_part else d

def beagle(p, cam, pos, heading, pose, L=(0, -.4, -.6), rim="#ffe0a0", rim_dir=(0, -1, 0), scale=.7, ink=7.0, ss=2, lead_to=None,
           look=None, fill=(1.0, .78, .55)):
    """paint the beagle into Plane p. pos: world point between its paws on the ground; heading: degrees (0 = facing +z).
    lead_to: a screen point the lead runs to (off-frame owner). Returns dict(head=(x, y), bbox)."""
    P, Rh, piv = beagle_parts(pose)
    Rw = _rotY(heading); pos = v3(*pos)
    def to_local(X): return ((X - pos) @ Rw) / scale        # world -> dog local
    ctr = pos + Rw @ v3(0, .55, .1) * scale; rad = .85 * scale
    cp = cam.pt(ctr); rp = cam.rad(ctr, rad)
    x0, y0, x1, y1 = int(cp[0] - rp), int(cp[1] - rp), int(cp[0] + rp), int(cp[1] + rp)
    bx0, by0, bx1, by1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if bx1 <= bx0 or by1 <= by0: return None
    hh, ww = (by1 - by0) * ss, (bx1 - bx0) * ss
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float64)
    px, py = bx0 + (xx + .5) / ss, by0 + (yy + .5) / ss
    dirs = cam.fwd[None, None, :] + ((px - cam.cx) / cam.f)[..., None] * cam.r - ((py - cam.cy) / cam.f)[..., None] * cam.u
    dirs /= np.linalg.norm(dirs, axis=-1, keepdims=True)
    # local rays
    o = to_local(cam.e); dl = (dirs @ Rw) / scale; dln = np.linalg.norm(dl, axis=-1, keepdims=True); dl = dl / dln
    c_l = v3(0, .55, .1); oc = o - c_l; b = dl @ oc; cc = oc @ oc - (.95) ** 2; disc = b * b - cc
    hit_s = disc > 0; sq = np.sqrt(np.maximum(disc, 0))
    t = np.where(hit_s, np.maximum(-b - sq, 0), 0); tmax = np.where(hit_s, -b + sq, 0)
    act = hit_s.copy(); done = np.zeros_like(act)
    flat_t = t.reshape(-1); flat_dl = dl.reshape(-1, 3); a_idx = np.nonzero(act.reshape(-1))[0]; tmx = tmax.reshape(-1)
    hit = np.zeros(flat_t.shape, bool)
    for it in range(70):
        if not len(a_idx): break
        q = o + flat_dl[a_idx] * flat_t[a_idx, None]
        d = _dog_sdf(q, P)
        flat_t[a_idx] += d * .9
        h_ = d < 6e-4; hit[a_idx[h_]] = True
        gone = flat_t[a_idx] > tmx[a_idx]
        a_idx = a_idx[~(h_ | gone)]
    hit = hit.reshape(hh, ww)
    if not hit.any(): return None
    hi = np.nonzero(hit.reshape(-1))[0]
    Q = o + flat_dl[hi] * flat_t[hi, None]
    e = 2e-3
    n = np.stack([_dog_sdf(Q + v3(e, 0, 0), P) - _dog_sdf(Q - v3(e, 0, 0), P), _dog_sdf(Q + v3(0, e, 0), P) - _dog_sdf(Q - v3(0, e, 0), P),
                  _dog_sdf(Q + v3(0, 0, e), P) - _dog_sdf(Q - v3(0, 0, e), P)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    _, parts = _dog_sdf(Q, P, True)
    pid = np.argmin(parts, axis=-1); names = [x[2] for x in P]
    # local head-frame coordinates for the head pattern
    Qh = (Q - piv) @ Rh + piv
    col = np.zeros((len(hi), 3), np.float32) + C3(DOG["white"])
    def setc(mask, c, soft=None):
        nonlocal col
        if soft is None: col = np.where(mask[:, None], C3(DOG[c]) if isinstance(c, str) and c in DOG else C3(c), col)
        else:
            cc_ = C3(DOG[c]) if c in DOG else C3(c); col = col + (cc_ - col) * np.clip(soft, 0, 1)[:, None] * mask[:, None]
    nm = np.array(names)[pid]
    y, z, x = Q[:, 1], Q[:, 2], Q[:, 0]
    trunk = np.isin(nm, ["body", "haunch", "chest", "thigh"])
    tan_band = np.clip((y - .47) / .04, 0, 1)                       # white belly below, tan above
    setc(trunk, "tan", tan_band)
    sad = np.clip((y - (.62 - .05 * np.clip((z + .1) / .4, 0, 1))) / .03, 0, 1) * np.clip((.22 - z) / .06, 0, 1)
    setc(trunk, "black", sad)
    chest_w = (nm == "chest") & (np.abs(x) < .11) & (y < .66) & (z > .25)
    setc(chest_w, "white")
    thigh_w = (nm == "thigh") & (y < .40)
    setc(thigh_w, "white")
    neck = nm == "neck"
    setc(neck, "tan")
    setc(neck & (z > .38) & (y < .73), "white", np.clip((.73 - y) / .04, 0, 1) * np.clip((z - .36) / .04, 0, 1))
    collar = neck & (np.abs((y - .60) * .7 + (z - .28) * .7 - .085) < .03)
    setc(collar, "collar")
    hz, hy_, hx = Qh[:, 2], Qh[:, 1], Qh[:, 0]
    sk = nm == "skull"
    setc(sk, "tan")
    blaze = sk & (np.abs(hx) < .028 + .03 * np.clip((hz - .55) / .1, 0, 1)) & (hz > .5)
    setc(blaze, "white")
    setc(np.isin(nm, ["muzzle", "jowl"]) & (hy_ > .86) & (np.abs(hx) > .05), "tan")
    setc(nm == "nose", "nose"); setc(nm == "eye", "eye"); setc(nm == "ear", "ear"); setc(nm == "tongue", "tongue")
    tl = nm == "tail"
    setc(tl, "black"); setc(tl & (y > .9), "white")
    setc(np.isin(nm, ["fleg", "rleg", "paw"]), "white")
    setc(np.isin(nm, ["rleg"]) & (y > .2), "tan", np.clip((y - .2) / .06, 0, 1) * .8)
    # shade (form() formulas, in screen space)
    nw = n @ Rw.T                                           # local -> world normals
    ns = np.stack([nw @ cam.r, -(nw @ cam.u), -(nw @ cam.fwd)], -1)
    Ld = D.norm3(L); ndl = ns @ Ld
    s = D.smoothstep(-.7, 1.0, ndl)[:, None]; grad = .6
    lit = col * (1 - grad * .32 + grad * .5 * s)
    shd = col * np.array((.74, .66, .74), np.float32) * (.88 + .2 * s) + np.array(fill, np.float32) * .06
    hard = D.smoothstep(.06, .1, ndl)[:, None]
    out = shd * (1 - hard) + lit * hard
    rd = D.norm3(rim_dir); nl = np.hypot(ns[:, 0], ns[:, 1]) + 1e-6
    side = np.clip((ns[:, 0] * rd[0] + ns[:, 1] * rd[1]) / nl, 0, 1)
    fres = np.clip(1 - ns[:, 2], 0, 1) ** 2.2
    rk = (D.smoothstep(.2, .8, side) * fres)[:, None] * .95
    out = out + (C3(rim) - out) * np.clip(rk, 0, 1)
    eyem = nm == "eye"
    spec = (D.smoothstep(.93, .97, ns @ D.norm3((-.3, -.6, .8))) * eyem)[:, None]
    out = out + spec * .9
    img = np.zeros((hh, ww, 3), np.float32); img.reshape(-1, 3)[hi] = out
    dep = np.zeros((hh, ww), np.float32); dep.reshape(-1)[hi] = flat_t[hi]
    a = hit.astype(np.float32)
    # ink: silhouette + depth breaks (ears, legs behind legs, head over chest)
    k_ = max(1, int(round(ink * ss * .5)))
    sil = (cv2.dilate(a, np.ones((3, 3), np.uint8), iterations=k_) - a) > .5
    dd = np.where(hit, dep, dep.max() + 1)
    brk = (cv2.dilate(dd, np.ones((3, 3), np.uint8)) - cv2.erode(dd, np.ones((3, 3), np.uint8))) > .06
    brk = brk & hit
    pidm = np.full((hh, ww), -1, np.int32); pidm.reshape(-1)[hi] = pid
    eb = ((cv2.dilate(pidm.astype(np.float32), np.ones((3, 3), np.uint8)) != pidm) & np.isin(pidm, [i for i, x in enumerate(names) if x in ("eye", "ear", "nose")])) & hit
    lines = cv2.dilate((brk | eb).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=max(0, k_ // 2)).astype(bool)
    ink_m = (sil | lines).astype(np.float32)
    inkc = np.array(INK, np.float32)
    img = img * (1 - ink_m[..., None]) + inkc * ink_m[..., None]
    a = np.maximum(a, sil.astype(np.float32))
    img = cv2.resize(img * a[..., None], (bx1 - bx0, by1 - by0), interpolation=cv2.INTER_AREA)
    a = cv2.resize(a, (bx1 - bx0, by1 - by0), interpolation=cv2.INTER_AREA)
    rgb = img / np.maximum(a[..., None], 1e-5)
    # the lead: from the collar ring up to the owner off-frame
    if lead_to is not None:
        ring = pos + Rw @ (v3(0, .66, .36) * scale); rp_ = cam.pt(ring)
        mid = ((rp_[0] + lead_to[0]) / 2 + 30, (rp_[1] + lead_to[1]) / 2 + 60)
        p.stroke([rp_, mid, lead_to], 6, 6, "#c8343a", taper=(0, 0)); p.stroke([rp_, mid, lead_to], 2, 2, INK, alpha=.4, taper=(0, 0))
    m = Mask(a, bx0, by0)
    p.over_box(m, rgb, a)
    hd = cam.pt(pos + Rw @ (H_(Rh, piv, v3(0, .9, .55)) * scale))
    return dict(head=hd, box=(bx0, by0, bx1, by1), mask=m)

def H_(Rh, piv, q): return piv + Rh @ (q - piv)


# ====================================================================== shared pieces for the shots
_PLATES = {}
def street_plate(cam, tod="gold", sun_at=None, skip=(), want=(), ink=1.0, expo=.62):
    """the street set + its furniture for one camera, memoised (a bake renders it once per process)"""
    k = (tuple(np.round(cam.e, 4)), tuple(np.round(cam.fwd, 4)), cam.f, cam.cx, cam.cy, tod, sun_at, tuple(skip), tuple(want), ink)
    if k not in _PLATES:
        p, info = street_set(cam, tod, sun_at)
        if ink: set_ink(p, info, ink, tod)
        street_props(p, cam, tod, skip=skip, want=want)
        sk = info["sky"][..., None]
        p.rgb[:] = p.rgb * (sk + (1 - sk) * expo)          # the set one stop under the sky: the back light reads, the grade stays gentle
        _PLATES[k] = (p, info)
    p, info = _PLATES[k]
    return p.copy(), info

def street_light(info, tod, sun=None, occl_rays=True, glow_k=1.0, ray_k=.45, haze_k=.16, extra=()):
    """the depthlight pass for a street shot: big warm glow at the sun, a white-hot core, rays out of the sky, haze on the horizon"""
    T = TOD[tod]; sx, sy = sun if sun is not None else info["sun"]
    hor = info["hor"]; scol = T["sun"]
    g = [(sx, sy, 800, scol, .3 * glow_k, 1.4), (sx, sy, 240, (1, .94, .8), .4 * glow_k, 2.0), (sx, sy, 80, (1, 1, .95), .75 * glow_k, 2.0)]
    return dict(sun=(sx, sy), glow=g + list(extra), rays=dict(mask=info["sky"], k=ray_k, length=.75, tint=scol),
                haze=[(min(hor, sy) - 240, max(hor, sy) + 160, T["haze"], haze_k)], bloom=(.85, .25, (1, .84, .62)), vig=.15,
                vig_col=(.12, .07, .08), sat=.98)

def rim_dir_to(sun, x, y):
    d = np.array([sun[0] - x, sun[1] - y], float); d /= np.linalg.norm(d) + 1e-9
    return (float(d[0]), float(d[1]), 0.0)

def backrim(p, sun, x, y, col="#ffd8a0", width=11, k=.7):
    rd = rim_dir_to(sun, x, y); D.silhouette_rim(p, (rd[0], rd[1]), col, width=width, k=k)

def headband(p, hx, hy, r, yaw, pitch, col="#f6f4ee", lat=40, w=.17, ink=8):
    """the jogger's white headband: a band round the ball at latitude lat, only its facing half"""
    Gm = G(); top, bot = [], []
    for lo in range(-180, 181, 6):
        a = Gm.on_ball(hx, hy, r * 1.02, lo, lat + w * 40, yaw, pitch); b = Gm.on_ball(hx, hy, r * 1.02, lo, lat - w * 40, yaw, pitch)
        if a[2] > -.05 or b[2] > -.05: top.append(a[:2]); bot.append(b[:2])
    if len(top) < 3: return
    shp = poly(top + bot[::-1])
    form(p, shp, col, light=(-.3, -.5, .78), shade="#b8b0b8", core=.05, grad=.5, ink=ink, R=r * .1)
    p.stroke(top[len(top) // 4: 3 * len(top) // 4], 3, 3, "#d8d2d8", alpha=.6, taper=(0, 0))

def sweat_drop(p, x, y, s, ang=0.0):
    pts = [(x, y - s), (x + s * .55, y + s * .2), (x, y + s * .62), (x - s * .55, y + s * .2)]
    shp = spline(pts, t=.8)
    form(p, shp, "#bfe6ff", light=(-.3, -.5, .78), shade="#5a9ac8", core=.1, grad=.6, ink=max(3, s * .12), R=s * .3)
    p.flat(ellipse(x - s * .18, y - s * .05, s * .12, s * .2), "#ffffff", alpha=.9)

JOG = dict(top="jacket", col="#2a9a98", sh="#0e4a50", cuff="#1e7a7a", cuff_sh="#0a3a3e", hair="short", hair_col="#3a2418",
           hair_sh="#140a06", w=.95, inner="#2a9a98")

def jog_hands(hx, hy, r, run):
    """the two pumping ball hands at run phase `run` (cycles, continuous): (left, right) screen points"""
    k = math.cos(2 * math.pi * run)
    return (hx - r * 1.12, hy + r * (2.8 - .6 * k)), (hx + r * 1.07, hy + r * (2.8 + .6 * k))

def jogger(p, hx, hy, r, yaw, pitch, spec, L, rd, run=0.0, look_lr=None, bottom=8.0, rim="#ffd8a0", ink=12, sweat=True, drop_off=0.0,
           head=True, body=True):
    """the jogger chest-up, running flat out: both ball hands pumping (run = phase in cycles, continuous: no drawing swaps), white
    headband, teal top, a big sweat drop. head / body False: only the other half (the head turns on its own clock)"""
    Gm = G(); k = math.cos(2 * math.pi * run); hl, hr_ = jog_hands(hx, hy, r, run)
    out = {}
    if body:
        arms = [dict(sh="left", hand=hl, bend=.1 + .35 * k, hr=r * .3), dict(sh="right", hand=hr_, bend=-.1 + .35 * k, hr=r * .3)]
        out = Gm.person(p, JOG, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink, rim=rim, bottom=bottom, arms=arms, head=False)
    if head:
        hyw = yaw if look_lr is None else look_lr
        Gm.head_full(p, JOG, hx, hy, r, hyw, pitch, spec, L, rd, ink=ink, rim=rim)
        headband(p, hx, hy, r, hyw, pitch, ink=ink * .7)
        if sweat:
            sx = hx - r * .9 * max(-1, min(1, hyw / 25.0))
            sweat_drop(p, sx + drop_off * 40, hy - r * .35 - drop_off * 30, r * .2)
    return out

def dog_ring(cam, pos, heading, scale):
    """the collar ring on screen (where the lead clips on)"""
    return cam.pt(v3(*pos) + _rotY(heading) @ (v3(0, .66, .36) * scale))

def lead(c, a, b, sag=50, w=6):
    """the red lead drawn live from the collar ring a to the hand b, so it never leaves the hand"""
    q = skia.Path(); q.moveTo(*a); q.quadTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag, *b)
    for ww, col in ((w + 4, 0xFF2A1612), (w, 0xFFB4302C)):
        c.drawPath(q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=ww, Color=col, StrokeCap=skia.Paint.kRound_Cap))

def coffee_drop(p, x, y, s, ang=0.0):
    """a flying coffee drop: brown teardrop with a hot highlight"""
    a = math.radians(ang); c_, s_ = math.cos(a), math.sin(a)
    R = lambda u, v: (x + u * c_ - v * s_, y + u * s_ + v * c_)
    shp = spline([R(0, -s * 1.1), R(s * .55, s * .15), R(0, s * .6), R(-s * .55, s * .15)], t=.8)
    form(p, shp, "#7a4a2a", light=(-.3, -.5, .78), shade="#3a1e10", core=.1, grad=.6, ink=max(3, s * .14), R=s * .3)
    p.flat(ellipse(*R(-s * .15, -s * .1), s * .12, s * .2), "#ffe8c8", alpha=.9)
