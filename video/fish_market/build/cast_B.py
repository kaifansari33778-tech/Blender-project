"""cast_B.py - Artist B's sets and props for fish_market shots 5-15 and 30 (the perfume shop, the office, the street of rooms,
the complainers' cafe, the street seen from the workshop door).

Owns (B-only): the perfume shop (door side, low aisle, the shelf by the window), the office (over the partition, close), the street of
rooms (two shop doors at eye level and from a first-floor window; the far end from the workshop door at blue dusk), the cafe corner
(across the table, low, high from the window, the 2.4x panorama for the pan), the tester bottles and blotter strips, mist cones, the fly,
the pink shimmer, the sunbeam and the blind. People come ONLY from build/fish_cast.py (Artist A, READ ONLY): hero, assistants,
fishmonger, complainers; the three office colleagues are B's own (built with A's head/hair/arm helpers).

Method (crow_resentment cast_B): every drawing of a shot is painted once with depthlight Planes, finished with the shot-18 light pass
and ONE fixed grade per shot (black point <= .05, gamma clamped .45-2.6, measured on the shot's first job), then kept in build/cache_B/
as an opaque plate or trimmed RGBA sprites. Per frame a shot only places kept images. No grain anywhere."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_B"); os.makedirs(CACHE, exist_ok=True)
INK = (0.20, 0.15, 0.17)            # warm ink (crab lesson: lands near the reference line after the grade)


class Plane(D.Plane):
    """depthlight Plane whose default line colour is B's warm ink (never near-black)"""
    def ink(self, shape, w, col=INK, alpha=1.0, clip=None):
        return D.Plane.ink(self, shape, w, col, alpha, clip)
    def stroke(self, pts, w0, w1=None, col=INK, alpha=1.0, clip=None, taper=(0.25, 0.25), blur=0):
        return D.Plane.stroke(self, pts, w0, w1, col, alpha, clip, taper, blur)

def form(pl, shape, col, **kw):
    kw.setdefault("ink_col", INK)
    return D.form(pl, shape, col, **kw)
FONT_CAP = "ARLRDBD.TTF"


def CC():
    """Artist A's shared cast (read only): build/fish_cast.py."""
    import fish_cast
    return fish_cast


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
_SRC = [os.path.join(HERE, n) for n in ("cast_B.py", "fish_cast.py")] + [os.path.join(KIT, "depthlight.py")]
def _stamp():
    return "|".join("%d" % int(os.path.getmtime(f)) for f in _SRC if os.path.exists(f))

def _key(name, args):
    return name + "_" + hashlib.sha1(repr((name, sorted(args.items()), _stamp())).encode()).hexdigest()[:14]

def to_skia(rgba8):
    a = rgba8[..., 3:4].astype(np.float32) / 255
    pm = rgba8.copy(); pm[..., :3] = (rgba8[..., :3].astype(np.float32) * a + .5).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(pm), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return img.makeRasterImage() or img

_MEM = {}
def kept(name, fn, deps=(), **args):
    """fn() -> {name: uint8 RGBA array or (array, (x0, y0))}, painted once and kept on disk. deps: the shot file's functions the
    drawing depends on (their source is part of the key). Returns {name: (skia image, (x0, y0))}."""
    src = hashlib.sha1("".join(inspect.getsource(d) for d in deps).encode()).hexdigest()[:10] if deps else ""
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
    for (pl_, k) in L.get("keep", ()):              # A's crow fix: mix the painted colours back inside the crow after the grade
        a_ = np.clip(pl_.a, 0, 1)[..., None] * k
        img = img * (1 - a_) + grade_fixed(np.clip(pl_.straight(), 0, 1), prm) * a_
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

KEEP = {"hero": .78, "assist": .8, "kept": .8}   # plane tags whose painted colours survive the warm grade

def bake(builder, jobs, front=None, median=34.0, warm=.5, fixed=None):
    """render each job once and cut named sprites from it. jobs: [(kwargs, {name: 'full' | (plane tag, box or None)})].
    front: {tag: [tags kept in the plate that cover it]}. The grade is measured on the FIRST job and fixed for the rest."""
    out = {}; prm = fixed; front = front or {}
    for kw, ex in jobs:
        layers, Lp, occl, planes = builder(**kw)
        if "keep" not in Lp:      # painted colours mixed back where each kept character is SEEN (crow lesson): hoodie, uniforms, notebook
            kl = []
            for tag, kk_ in KEEP.items():
                if tag not in planes: continue
                cp = planes[tag]; vis = cp.a.copy(); after = False
                for (pl_, _) in layers:
                    if pl_ is cp: after = True; continue
                    if after: vis = vis * (1 - np.clip(pl_.a, 0, 1))
                class _K: pass
                kk = _K(); kk.a = vis; kk.straight = cp.straight
                kl.append((kk, kk_))
            if kl: Lp["keep"] = kl
        img, prm2 = finish(layers, Lp, prm, median=median, occl=occl, warm=warm)
        if prm is None: prm = prm2; print("bake grade prm", tuple(round(float(v), 3) for v in prm))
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


# ====================================================================== sphere sampling (heads, the owl's head) with roll and tilt

def shade_field(alb, n, L, core=.05, shade_mul=(.52, .5, .66), grad=.75, rim=None, rim_dir=None, rim_w=.16, ins=None,
                bounce=None, bounce_k=.3):
    """paint a per-pixel albedo on a sphere: soft gradient + one crisp core shadow + bounce + rim"""
    Lv = D.norm3(L)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-.7, 1.0, ndl)[..., None]
    lit = alb * (1 - grad * .32 + grad * .5 * s)
    hard = D.smoothstep(core - .025, core + .025, ndl)[..., None]
    sh = alb * np.array(shade_mul, np.float32) * (.85 + .25 * s)
    if bounce is not None:
        bb = np.clip(-(n[..., 0] * Lv[0] + n[..., 1] * Lv[1]) / (math.hypot(Lv[0], Lv[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
        sh = sh + (C3(bounce) - sh) * (bb[..., None] * bounce_k)
    out = sh * (1 - hard) + lit * hard
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        band = D.smoothstep(1 - rim_w * 1.6, 1.0, nl) * D.smoothstep(.15, .75, side)
        out = out + (C3(rim) - out) * band[..., None]
    return np.clip(out, 0, 1)


def _noise(shape, cells, seed, blur=1.0):
    r = np.random.default_rng(seed)
    a = cv2.resize(r.random(cells).astype(np.float32), (shape[1], shape[0]), interpolation=cv2.INTER_CUBIC)
    if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
    return (a - a.min()) / (a.max() - a.min() + 1e-6)


# ====================================================================== THE TAWNY OWL (Strix aluco), a real owl
# rufous-brown morph: warm brown with dark shaft streaks and fine bars, a buff facial disc ringed by a dark rim, big black
# eyes, pale 'brows' in a V, a small horn-yellow hooked beak, a row of pale spots along the scapulars, feathered feet.

def _c3(c): return np.array(D.C(c), np.float32)

def PAL():
    return CC().PAL

def vgrad(pl, stops, y0=0, y1=H, x0=-40, x1=W + 40, alpha=1.0):
    """a vertical gradient band (sky, wall wash)"""
    return pl.grad(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), stops, (0, y0), (0, y1), alpha=alpha)

def mottle(pl, box, col, k=.12, cells=(9, 6), seed=0, clip=None, blur=2.0, mode="multiply"):
    """low-frequency paint variation (never grain): keeps big snow / sky / wall areas under the flat gate"""
    x0, y0, x1, y1 = [int(v) for v in box]
    x0, y0, x1, y1 = max(-200, x0), max(-200, y0), min(W + 200, x1), min(H + 200, y1)
    n = _noise((y1 - y0, x1 - x0), cells, seed, blur)
    a = (n - .5) * 2
    m = Mask(np.clip(a, 0, 1) * k, x0, y0); m2 = Mask(np.clip(-a, 0, 1) * k, x0, y0)
    if mode == "multiply":
        pl.multiply(m, col, clip=clip); pl.add(m2, (1, 1, 1), alpha=.5, clip=clip)
    else:
        pl.add(m, col, clip=clip)
    return n


def wood_grain(pl, clipm, box, col="#5e4632", n=9, seed=0, vertical=True, alpha=.35):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        if vertical:
            x = x0 + (x1 - x0) * (i + rng.uniform(.2, .8)) / n
            pts = [(x + rng.uniform(-3, 3), y0 - 10), (x + rng.uniform(-6, 6), (y0 * 2 + y1) / 3), (x + rng.uniform(-6, 6), (y0 + y1 * 2) / 3), (x + rng.uniform(-3, 3), y1 + 10)]
        else:
            y = y0 + (y1 - y0) * (i + rng.uniform(.2, .8)) / n
            pts = [(x0 - 10, y + rng.uniform(-3, 3)), ((x0 * 2 + x1) / 3, y + rng.uniform(-6, 6)), ((x0 + x1 * 2) / 3, y + rng.uniform(-6, 6)), (x1 + 10, y + rng.uniform(-3, 3))]
        pl.stroke(pts, rng.uniform(2, 4.5), rng.uniform(1.5, 3), col, alpha=alpha * rng.uniform(.6, 1.2), clip=clipm, taper=(.1, .1))
    for _ in range(max(1, n // 4) if (x1 - x0 > 20 and y1 - y0 > 24) else 0):      # a knot
        kx, ky = rng.uniform(x0 + 8, x1 - 8), rng.uniform(y0 + 10, y1 - 10)
        pl.ink(ellipse(kx, ky, 6, 10 if vertical else 6), 2.5, col, alpha=alpha * 1.3, clip=clipm)



# ============================================================================================================================
# B's PROPS (generic, no text anywhere: labels blank, signs are silhouettes, screens blank glows)
# ============================================================================================================================
def box_(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def bottle(pl, x, y, h, col="#f3b6c2", L=(-.3, -.5, .7), kind=0, cap="#d8b46a", ink=5, rim=None, rim_dir=None, tilt=0.0, label=True):
    """a generic perfume bottle standing with its base centre at (x, y), height h: thick tinted glass with a liquid level,
    a gold collar and cap, a blank paper label, a highlight streak. kind 0 square, 1 round, 2 tall."""
    w = h * (.62, .78, .42)[kind % 3]
    bh = h * .7; by = y - bh
    if kind % 3 == 1: body = spline([(x - w / 2, y - 4), (x - w / 2 - 2, by + bh * .4), (x - w * .4, by + 4), (x + w * .4, by + 4), (x + w / 2 + 2, by + bh * .4), (x + w / 2, y - 4)], t=.7)
    else: body = poly([(x - w / 2, y), (x - w / 2, by + 6), (x - w / 2 + 6, by), (x + w / 2 - 6, by), (x + w / 2, by + 6), (x + w / 2, y)])
    m = form(pl, body, mix(col, "#ffffff", .25), light=L, shade=mix(col, "#5a3050", .45), core=-.2, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=w * .35, flat=.2)
    cm = m.full()
    pl.grad(box_(x - w / 2, by + bh * .3, x + w / 2, y), [(0, mix(col, "#ffffff", .1)), (1, mix(col, "#7a2a4a", .35))], (0, by + bh * .3), (0, y), alpha=.75, clip=cm)
    pl.stroke([(x - w * .3, by + bh * .12), (x - w * .32, y - bh * .12)], max(2, w * .09), max(1.5, w * .05), "#ffffff", alpha=.85, clip=cm, taper=(.3, .3))
    pl.stroke([(x + w * .34, by + bh * .2), (x + w * .34, y - bh * .3)], max(1.5, w * .04), 1, "#ffffff", alpha=.45, clip=cm, taper=(.3, .3))
    if label and w > 18:
        lb = box_(x - w * .26, by + bh * .38, x + w * .26, by + bh * .68)
        pl.flat(lb, "#fbf4ea", alpha=.92, clip=cm); pl.ink(lb, max(1, ink * .3), mix(col, "#2a1a20", .6), clip=cm)
    ch = h * .12; cw = w * .42
    collar = box_(x - cw / 2, by - ch * .5, x + cw / 2, by + 2)
    form(pl, collar, cap, light=L, shade="#7a5a28", core=.1, spec=(.5, 30), ink=ink * .7, R=6)
    cp = (spline([(x - cw * .6, by - ch * .45), (x - cw * .55, by - ch * 1.9), (x, by - ch * 2.3), (x + cw * .55, by - ch * 1.9), (x + cw * .6, by - ch * .45)], t=.8)
          if kind % 3 == 1 else box_(x - cw * .55, by - ch * 2.1, x + cw * .55, by - ch * .45))
    form(pl, cp, cap, light=L, shade="#6a4a20", core=.05, spec=(.6, 30), ink=ink * .7, R=cw * .4)
    return m

def blotter_fan(pl, x, y, n, length, ang0, ang1, L=(-.3, -.5, .7), ink=4, col="#fbf6ee"):
    """paper blotter strips fanned from a grip point (x, y): n narrow strips with pointed tips, faint pink dabs at the tips"""
    out = []
    for i in range(n):
        a = math.radians(ang0 + (ang1 - ang0) * i / max(1, n - 1))
        ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux; w = length * .075
        tip = (x + ux * length, y + uy * length)
        pts = [(x + vx * w * .5, y + vy * w * .5), (tip[0] + vx * w * .5 - ux * w, tip[1] + vy * w * .5 - uy * w), tip,
               (tip[0] - vx * w * .5 - ux * w, tip[1] - vy * w * .5 - uy * w), (x - vx * w * .5, y - vy * w * .5)]
        m = form(pl, poly(pts), col, light=L, shade="#cbbcb4", core=-.4, grad=.4, ink=ink, R=w * .4, flat=.5)
        pl.add(ellipse(tip[0] - ux * length * .18, tip[1] - uy * length * .18, w * .5, w * .9, rot=math.degrees(a) + 90), "#f4a8b8", alpha=.55, blur=3, clip=m.full())
        out.append(tip)
    return out

def mist(pl, x0, y0, x1, y1, w0, w1, col="#fff4f6", k=.55, puffs=7, seed=0):
    """a soft spray cone from a nozzle (x0, y0) to (x1, y1), widening w0 -> w1, with drifting puffs (never a white-out)"""
    rng = np.random.default_rng(seed)
    dx, dy = x1 - x0, y1 - y0; Ln = math.hypot(dx, dy) + 1e-6; ux, uy = dx / Ln, dy / Ln; vx, vy = -uy, ux
    cone = poly([(x0 + vx * w0, y0 + vy * w0), (x1 + vx * w1, y1 + vy * w1), (x1 - vx * w1, y1 - vy * w1), (x0 - vx * w0, y0 - vy * w0)])
    pl.add(cone, col, alpha=k * .55, blur=w1 * .35)
    for i in range(puffs):
        t = rng.uniform(.25, 1.05); s = rng.uniform(-.8, .8)
        cx, cy = x0 + dx * t + vx * s * w1 * t, y0 + dy * t + vy * s * w1 * t
        r = (w0 + (w1 - w0) * t) * rng.uniform(.35, .7)
        pl.add(ellipse(cx, cy, r, r * .8), col, alpha=k * rng.uniform(.35, .7), blur=r * .45)
    rng2 = np.random.default_rng(seed + 1)
    for i in range(int(Ln / 9)):      # fine droplets catching the light
        t = rng2.uniform(.1, 1); s = rng2.normal(0, .45)
        cx, cy = x0 + dx * t + vx * s * w1 * t, y0 + dy * t + vy * s * w1 * t
        pl.add(ellipse(cx, cy, 2.2, 2.2), "#ffffff", alpha=rng2.uniform(.3, .8) * k, blur=.6)

def glass_shelf(pl, x0, x1, y, L=(-.3, -.5, .7), gold="#d8b46a", glass="#bfe0e4", th=14, ink=5, bottles=None, seed=0, bh=(70, 120),
                cols=("#f3b6c2", "#f6d6a0", "#cfe6f0", "#e8c4e8", "#f4e0c8", "#bfe3d6")):
    """a glass shelf with a gold front edge carrying a row of generic bottles; their reflections in the glass"""
    rng = np.random.default_rng(seed)
    if bottles is None:
        bottles = []; x = x0 + 30
        while x < x1 - 30:
            h = rng.uniform(*bh); bottles.append((x, h, cols[int(rng.integers(len(cols)))], int(rng.integers(3)))); x += h * rng.uniform(.75, 1.05)
    for (bx, h, col, k) in bottles:
        pl.add(ellipse(bx, y + th + h * .2, h * .28, h * .22), col, alpha=.25, blur=h * .1)     # tinted light through the glass under each
        bottle(pl, bx, y, h, col=col, L=L, kind=k, ink=ink, label=h > 60)
    top = poly([(x0 - 10, y - 4), (x1 + 10, y - 4), (x1 + 10, y + 2), (x0 - 10, y + 2)])
    pl.flat(top, mix(glass, "#ffffff", .5), alpha=.6)
    edge = box_(x0 - 10, y + 1, x1 + 10, y + 1 + th)
    pl.grad(edge, [(0, mix(gold, "#fff6dc", .6)), (.45, gold), (1, mix(gold, "#5a3a18", .45))], (0, y), (0, y + th))
    pl.ink(edge, ink * .7, mix(gold, "#2a1808", .7))
    pl.add(box_(x0, y + th + 2, x1, y + th + 40), "#fff2dc", alpha=.25, blur=12)      # light spilling under the shelf
    return bottles

def mirror_pillar(pl, x0, x1, y0, y1, base="#e9d2d4", L=(-.3, -.5, .7), ink=8, seed=0, gold="#d8b46a", refl=("#f6c8cc", "#fff4e8", "#c8a0a8")):
    """a tall mirrored pillar: vertical bands of reflected pink and white light, a bright edge, gold trims top and bottom"""
    rng = np.random.default_rng(seed)
    body = box_(x0, y0, x1, y1)
    m = pl.grad(body, [(0, mix(base, "#8a5a66", .25)), (.25, base), (.6, mix(base, "#ffffff", .45)), (1, mix(base, "#7a4a58", .35))], (x0, 0), (x1, 0))
    cm = m.full(); w = x1 - x0
    for i in range(7):
        xx = x0 + w * rng.uniform(.05, .95); ww = w * rng.uniform(.03, .12)
        pl.add(box_(xx - ww, y0, xx + ww, y1), refl[i % 3], alpha=rng.uniform(.18, .45), blur=ww * .8, clip=cm)
    for i in range(int((y1 - y0) / 260) + 1):     # blurred reflections of shelf rows
        yy = y0 + 160 + i * 260 + rng.uniform(-30, 30)
        pl.add(box_(x0, yy, x1, yy + 18), "#fff0d0", alpha=.35, blur=6, clip=cm)
        pl.multiply(box_(x0, yy + 20, x1, yy + 70), (.9, .82, .86), alpha=.5, blur=12, clip=cm)
    pl.stroke([(x0 + w * .78, y0), (x0 + w * .78, y1)], max(3, w * .04), max(3, w * .04), "#ffffff", alpha=.7, clip=cm, taper=(0, 0), blur=2)
    for (ya, yb) in ((y0, y0 + 40), (y1 - 60, y1)):
        t = box_(x0 - 8, ya, x1 + 8, yb)
        pl.grad(t, [(0, mix(gold, "#fff6dc", .5)), (.5, gold), (1, mix(gold, "#4a3010", .45))], (0, ya), (0, yb)); pl.ink(t, ink * .6, mix(gold, "#2a1808", .7))
    pl.ink(body, ink)
    return m

def gloss_floor(pl, top, bot, base="#f2dcd6", far="#e8cfcc", L=(-.3, -.5, .7), tiles=True, vp=(540, 700), seed=0, refl=(), tile_col=None):
    """a glossy stone floor in perspective: big pale tiles with thin joints converging to vp, a soft mirror gradient, mottle, and
    vertical smears of what stands on it (refl = [(x, w, col, k)])"""
    m = pl.grad(box_(-60, top, W + 60, bot), [(0, far), (.5, mix(far, base, .6)), (1, base)], (0, top), (0, bot))
    cm = m.full()
    mottle(pl, (-60, top, W + 60, bot), (.86, .78, .78), k=.18, cells=(6, 5), seed=seed, clip=cm, blur=3)
    tc = tile_col or mix(base, "#6a4a50", .35)
    if tiles:
        for k in range(-9, 10):           # joints running to the vanishing point
            xb = vp[0] + k * 260
            pl.stroke([(vp[0] + (xb - vp[0]) * (top - vp[1]) / max(1, bot - vp[1]) * 1.0, top), (xb + (xb - vp[0]) * .6, bot + 60)], 2, 5, tc, alpha=.45, clip=cm, taper=(0, 0))
        y = top; step = 26
        while y < bot:
            pl.stroke([(-60, y), (W + 60, y)], 1.5 + (y - top) / 300, None, tc, alpha=.4, clip=cm, taper=(0, 0)); step *= 1.42; y += step
    for (x, w, col, k) in refl:
        pl.add(box_(x - w / 2, top, x + w / 2, bot), col, alpha=k, blur=w * .3, clip=cm)
    pl.add(box_(-60, top, W + 60, top + 60), "#ffffff", alpha=.25, blur=20, clip=cm)
    return m

def rain_glass(pl, box, sky=("#7f8fa0", "#a8b6c2", "#c4ced6"), seed=0, streaks=40, drops=160, clip=None, blur_out=None, dark=False):
    """a rain-streaked window: a grey sky gradient, blurred far buildings, running streaks with a bright head, beads; flat-gate safe"""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    m = pl.grad(box_(x0, y0, x1, y1), [(0, sky[0]), (.55, sky[1]), (1, sky[2])], (0, y0), (0, y1), clip=clip)
    cm = m.full() if clip is None else np.minimum(m.full(), clip)
    if blur_out is not None: blur_out(pl, cm)
    mottle(pl, box, (.8, .84, .9), k=.18, cells=(5, 7), seed=seed + 2, clip=cm, blur=3)
    for _ in range(streaks):
        x = rng.uniform(x0, x1); ya = rng.uniform(y0, y1 - 80); Ln = rng.uniform(60, 260)
        pts = [(x, ya)]; xx = x
        for k in range(4): xx += rng.uniform(-6, 6); pts.append((xx, ya + Ln * (k + 1) / 4))
        pl.stroke(pts, 1.4, 3.2, mix(sky[2], "#ffffff", .5), alpha=rng.uniform(.25, .55), clip=cm, taper=(.6, .05))
        pl.multiply(ellipse(pts[-1][0] + 2, pts[-1][1] + 3, 4, 5), (.6, .64, .7), alpha=.6, clip=cm)
        pl.add(ellipse(pts[-1][0] - 1, pts[-1][1] - 1, 3, 4), "#ffffff", alpha=.8, clip=cm)
    for _ in range(drops):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(1.6, 4.2)
        pl.multiply(ellipse(x + r * .3, y + r * .4, r, r * 1.1), (.62, .66, .72), alpha=.55, clip=cm)
        pl.add(ellipse(x - r * .3, y - r * .35, r * .45, r * .45), "#ffffff", alpha=.75, clip=cm)
    return cm

def mug(pl, x, y, h, col="#c9c4bc", L=(-.3, -.5, .7), ink=5, coffee=True, handle=1, rim=None, rim_dir=None):
    """a plain mug standing on (x, y): cylinder body, ellipse mouth (dark coffee), a side handle"""
    w = h * .82
    if handle:
        hx = x + handle * w * .5
        pl.stroke([(hx - handle * 4, y - h * .78), (hx + handle * h * .28, y - h * .72), (hx + handle * h * .3, y - h * .32), (hx - handle * 4, y - h * .26)], h * .13, h * .13, col, taper=(0, 0))
        pl.ink(spline([(hx - handle * 4, y - h * .84), (hx + handle * h * .36, y - h * .78), (hx + handle * h * .38, y - h * .26), (hx - handle * 4, y - h * .2),
                       (hx - handle * 4, y - h * .32), (hx + handle * h * .22, y - h * .36), (hx + handle * h * .2, y - h * .68), (hx - handle * 4, y - h * .72)], t=.6), ink * .8)
    body = spline([(x - w / 2, y - h), (x - w / 2, y - h * .1), (x - w * .4, y + h * .02), (x + w * .4, y + h * .02), (x + w / 2, y - h * .1), (x + w / 2, y - h)], t=.6)
    m = form(pl, body, col, light=L, shade=mix(col, "#3a3448", .45), core=.0, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=w * .4, flat=.3, spec=(.25, 30))
    mo = ellipse(x, y - h, w / 2, w * .14)
    pl.flat(mo, mix(col, "#ffffff", .3)); pl.flat(ellipse(x, y - h + 2, w * .44, w * .11), "#4a2e1e" if coffee else mix(col, "#3a3448", .5)); pl.ink(mo, ink * .8)
    return m

def napkin(pl, x, y, s, L=(-.3, -.5, .7), ink=4, col="#e4e2dc", seed=0):
    """a crumpled paper napkin: a lumpy ball of facets"""
    rng = np.random.default_rng(seed); pts = []
    for k in range(9):
        a = k / 9 * 6.283; r = s * rng.uniform(.65, 1.0); pts.append((x + math.cos(a) * r, y + math.sin(a) * r * .7))
    m = form(pl, spline(pts, t=.5), col, light=L, shade=mix(col, "#5a5668", .4), core=-.1, ink=ink, R=s * .5)
    for k in range(4):
        a = rng.uniform(0, 6.28); pl.stroke([(x, y), (x + math.cos(a) * s * .8, y + math.sin(a) * s * .55)], 2.5, 1, mix(col, "#5a5668", .55), alpha=.7, clip=m.full())

def round_table(pl, cx, cy, rx, ry, col="#9a8a78", L=(-.3, -.5, .7), ink=8, edge=26, rim=None, rim_dir=None, seed=0):
    """a small round cafe table (laminate top with a worn edge band), seen at eye level (ry small) or from above (ry ~ rx)"""
    top = ellipse(cx, cy, rx, ry)
    side = path_union_(ellipse(cx, cy + edge, rx, ry), box_(cx - rx, cy, cx + rx, cy + edge))
    form(pl, side, mix(col, "#2a2430", .45), light=L, shade=mix(col, "#14101a", .6), core=.3, ink=ink, R=edge)
    m = form(pl, top, col, light=L, shade=mix(col, "#3a3448", .3), core=-.6, grad=.5, rim=rim, rim_dir=rim_dir, rim_px=5, ink=ink, R=max(rx, ry) * .2, flat=.6)
    cm = m.full()
    mottle(pl, (cx - rx, cy - ry, cx + rx, cy + ry), (.82, .8, .82), k=.2, cells=(6, 4), seed=seed, clip=cm, blur=2)
    rng = np.random.default_rng(seed)
    for k in range(5):        # faint old rings and wipe marks
        x, y = cx + rng.uniform(-.6, .6) * rx, cy + rng.uniform(-.5, .5) * ry
        pl.ink(ellipse(x, y, rx * .09, ry * .09 * (rx / max(ry, 1)) ** 0 ), 2, mix(col, "#3a2a20", .4), alpha=.35, clip=cm)
    pl.add(ellipse(cx - rx * .3, cy - ry * .35, rx * .5, ry * .3), "#ffffff", alpha=.18, blur=ry * .3, clip=cm)
    return m

def path_union_(*ps): return D.path_union(*ps)

def chair_back(pl, x, y, w, h, col="#5a5f66", L=(-.3, -.5, .7), ink=7):
    """a bentwood cafe chair back (a curved top rail and two uprights), seen behind a seated figure"""
    pl.stroke([(x - w / 2, y + h), (x - w / 2 - 4, y + h * .3), (x - w * .35, y)], w * .07, w * .07, col, taper=(0, 0))
    pl.stroke([(x + w / 2, y + h), (x + w / 2 + 4, y + h * .3), (x + w * .35, y)], w * .07, w * .07, col, taper=(0, 0))
    form(pl, spline([(x - w * .55, y + h * .08), (x, y - h * .1), (x + w * .55, y + h * .08), (x + w * .55, y + h * .2), (x, y + h * .02), (x - w * .55, y + h * .2)], t=.7), col, light=L, ink=ink, R=10)

def awning(pl, x0, x1, y0, y1, c1, c2, n=7, L=(-.3, -.5, .7), ink=7, drop=40):
    """a striped shop awning seen from the front: slanted stripes then a scalloped valance"""
    m = pl.flat(box_(x0, y0, x1, y1), c1); cm = m.full(); sw = (x1 - x0) / n
    for i in range(n):
        if i % 2: pl.flat(poly([(x0 + i * sw, y0), (x0 + (i + 1) * sw, y0), (x0 + (i + 1) * sw + sw * .1, y1), (x0 + i * sw + sw * .1, y1)]), c2, clip=cm)
    pl.grad(box_(x0, y0, x1, y1), [(0, (1, 1, 1)), (1, (.55, .5, .6))], (0, y0), (0, y1), alpha=.0)
    pl.multiply(box_(x0, y0, x1, y1), (.8, .76, .86), alpha=.6, blur=0, clip=cm)
    pl.add(box_(x0, y1 - (y1 - y0) * .5, x1, y1), "#ffffff", alpha=.18, blur=10, clip=cm)
    pts = [(x0, y1)]
    for i in range(n * 2):
        xa = x0 + (i + .5) * sw / 2; pts += [(xa, y1 + drop), (x0 + (i + 1) * sw / 2, y1)]
    val = poly([(x0, y1 - 4)] + pts + [(x1, y1 - 4)])
    pl.flat(val, c1); vm = rast(val).full()
    for i in range(n * 2):
        if (i // 2) % 2: pl.flat(box_(x0 + i * sw / 2, y1 - 4, x0 + (i + 1) * sw / 2, y1 + drop), c2, clip=vm)
    pl.multiply(box_(x0, y1, x1, y1 + drop), (.72, .68, .8), alpha=.5, clip=vm)
    pl.ink(box_(x0, y0, x1, y1), ink); pl.ink(val, ink * .8)
    return m


# ============================================================================================================================
# B's SETS. Each paints into the planes it is given and returns anchors. Colours: PAL (fish_cast), never by eye per shot.
# ============================================================================================================================
def street_through(pl, clip, x0, y0, x1, y1, tod="day", seed=0):
    """the bright street seen through shop glass: sky, sunlit facades opposite (soft blocks with window rows), pavement"""
    P_ = PAL(); rng = np.random.default_rng(seed)
    sky = {"day": ("#fff3dc", "#ffe6c0"), "eve": ("#ffd9a8", "#ffb27a")}[tod]
    pl.grad(box_(x0, y0, x1, y1), [(0, sky[0]), (1, sky[1])], (0, y0), (0, y1), clip=clip)
    hz = y0 + (y1 - y0) * .62
    x = x0 - 40
    while x < x1:
        w = rng.uniform(120, 220); top = y0 + (y1 - y0) * rng.uniform(.12, .3)
        col = mix(["#f2d6c0", "#ead0b4", "#f4e0cc", "#e6c8b8"][int(rng.integers(4))], sky[1], .35)
        pl.flat(box_(x, top, x + w - 6, hz), col, clip=clip)
        for yy in np.arange(top + 30, hz - 40, 70):
            for xx in np.arange(x + 18, x + w - 30, 46):
                pl.flat(box_(xx, yy, xx + 22, yy + 34), mix(col, "#a08070", .35), alpha=.7, clip=clip)
        x += w
    pl.grad(box_(x0, hz, x1, y1), [(0, mix(sky[1], "#c8a890", .4)), (1, mix(sky[1], "#e0c0a8", .3))], (0, hz), (0, y1), clip=clip)
    pl.add(ellipse((x0 + x1) / 2, y0 + (y1 - y0) * .35, (x1 - x0) * .6, (y1 - y0) * .5), "#fffaf0", alpha=.55, blur=60, clip=clip)

def perfume_door_set(far, front, L, seed=5):
    """shot 5: inside the perfume shop facing the glass door. far: wall, door, shelves, glossy floor. front: the two mirrored pillars."""
    P_ = PAL(); wall = P_["perfume_wall"]; gold = P_["perfume_gold"]
    m = far.grad(box_(-40, -40, W + 40, 1130), [(0, mix(wall, "#9a5a6a", .45)), (.5, mix(wall, "#c8909a", .3)), (1, mix(wall, "#a87078", .35))], (0, 0), (0, 1130))
    wm = m.full()
    for x in range(-20, W + 40, 120):           # soft panel stripes
        far.multiply(box_(x, 120, x + 8, 1100), (.9, .82, .84), alpha=.6, blur=2, clip=wm)
        far.add(box_(x + 10, 120, x + 16, 1100), "#ffffff", alpha=.35, blur=2, clip=wm)
    mottle(far, (-40, 0, W + 40, 1130), (.92, .84, .86), k=.16, cells=(5, 7), seed=seed, clip=wm)
    corn = box_(-40, 70, W + 40, 120)
    far.grad(corn, [(0, mix(gold, "#fff6dc", .5)), (1, mix(gold, "#5a3a18", .4))], (0, 70), (0, 120)); far.ink(corn, 6, mix(gold, "#2a1808", .7))
    # the glass door: gold frame, the bright street, a bar handle
    dx0, dx1, dy0, dy1 = 330, 750, 170, 1110
    gm = rast(box_(dx0, dy0, dx1, dy1)).full()
    street_through(far, gm, dx0, dy0, dx1, dy1, "day", seed=seed + 1)
    far.add(box_(dx0, dy0, dx1, dy1), "#ffffff", alpha=.18, clip=gm)
    for (a, b) in ((dx0 + 60, dx0 + 110), (dx0 + 140, dx0 + 160), (dx1 - 120, dx1 - 70)):
        far.add(poly([(a, dy0), (b, dy0), (b - 90, dy1), (a - 90, dy1)]), "#ffffff", alpha=.22, blur=6, clip=gm)
    for (ra, rb) in (((dx0 - 26, dy0 - 26), (dx1 + 26, dy0)), ((dx0 - 26, dy0), (dx0, dy1)), ((dx1, dy0), (dx1 + 26, dy1)), ((dx0 + 196, dy0), (dx0 + 224, dy1))):
        bx = box_(ra[0], ra[1], rb[0], rb[1])
        form(far, bx, gold, light=L, shade=mix(gold, "#5a3a18", .45), core=.1, spec=(.35, 30), ink=6, R=8, flat=.4)
    for hx in (dx0 + 170, dx0 + 250):
        form(far, box_(hx - 7, 560, hx + 7, 760), gold, light=L, shade="#6a4a20", spec=(.6, 30), ink=4, R=5)
    # shelves either side of the door
    for side, (x0, x1) in enumerate(((150, 300), (780, 930))):
        bk = box_(x0 - 14, 250, x1 + 14, 1060)
        far.grad(bk, [(0, mix(wall, "#ffffff", .35)), (1, mix(wall, "#b88890", .3))], (0, 250), (0, 1060)); far.ink(bk, 6, mix(wall, "#4a2a30", .6))
        far.add(box_(x0, 260, x1, 1050), "#fff2dc", alpha=.25, blur=30, clip=rast(bk).full())
        for i, y in enumerate((420, 640, 860)):
            glass_shelf(far, x0, x1, y, L=L, gold=gold, ink=4, seed=seed * 10 + side * 3 + i, bh=(80, 120))
    # the glossy floor with the door's reflection
    gloss_floor(far, 1100, 1980, base=mix(wall, "#b88088", .25), far=mix(wall, "#a06a74", .3), L=L, vp=(540, 640), seed=seed + 3,
                refl=[(540, 380, "#fff6e4", .6), (225, 150, "#f8c8d0", .35), (855, 150, "#f8c8d0", .35), (60, 160, "#6a3a48", -.0), (1020, 160, "#6a3a48", 0)])
    for x in (60, 1020): far.multiply(box_(x - 90, 1100, x + 90, 1980), (.7, .58, .64), alpha=.7, blur=30)
    far.multiply(box_(-60, 1100, W + 60, 1130), (.7, .6, .64), alpha=.7, blur=6)
    # the two mirrored pillars (front)
    mirror_pillar(front, -30, 150, -40, 1980, base=mix(wall, "#8a5262", .35), L=L, seed=seed + 4, gold=gold)
    mirror_pillar(front, 930, 1110, -40, 1980, base=mix(wall, "#8a5262", .35), L=L, seed=seed + 5, gold=gold)
    return dict(door=((dx0 + dx1) / 2, (dy0 + dy1) / 2), floor=1100)


def ceiling_lights(pl, L, y0=0, y1=420, wall="#f4dcd6", seed=0, gold="#d8b46a"):
    """a glossy shop ceiling seen from below: a pale coffer grid in perspective, round recessed lights with hot cores and halos"""
    m = pl.grad(box_(-40, y0, W + 40, y1), [(0, mix(wall, "#fff8f0", .4)), (1, mix(wall, "#b88890", .3))], (0, y0), (0, y1)); cm = m.full()
    for k in range(-6, 7):
        pl.stroke([(540 + k * 70, y1 + 60), (540 + k * 260, y0 - 40)], 3, 7, mix(wall, "#8a5a66", .4), alpha=.5, clip=cm, taper=(0, 0))
    for y in (y0 + 60, y0 + 170, y0 + 300):
        pl.stroke([(-40, y), (W + 40, y)], 4, 4, mix(wall, "#8a5a66", .4), alpha=.45, clip=cm, taper=(0, 0))
    rng = np.random.default_rng(seed)
    for (x, y, r) in ((200, y0 + 110, 44), (540, y0 + 90, 52), (880, y0 + 120, 44), (360, y0 + 250, 34), (720, y0 + 250, 34)):
        pl.flat(ellipse(x, y, r * 1.25, r * .55), gold); pl.ink(ellipse(x, y, r * 1.25, r * .55), 4, mix(gold, "#2a1808", .7))
        pl.flat(ellipse(x, y, r, r * .42), "#fffaf0"); pl.add(ellipse(x, y + r * .4, r * 3, r * 1.6), "#fff2dc", alpha=.55, blur=r, clip=cm)
    return m

def perfume_aisle_set(far, front, L, seed=6):
    """shot 6: low in the aisle, looking up: the glossy ceiling with recessed lights, shelf walls of bottles left and right,
    a mirrored back wall glowing. front: the glossy counter edge along the bottom."""
    P_ = PAL(); wall = P_["perfume_wall"]; gold = P_["perfume_gold"]
    far.grad(box_(-40, -40, W + 40, H + 40), [(0, mix(wall, "#ffffff", .2)), (.5, mix(wall, "#b8848e", .3)), (1, mix(wall, "#8a5a66", .45))], (0, 0), (0, H))
    ceiling_lights(far, L, -20, 470, wall, seed, gold)
    for side in (0, 1):     # tall shelf walls leaning in (low camera)
        x0, x1 = (-40, 330) if side == 0 else (750, W + 40)
        sh = poly([(x0, 430), (x1, 470), (x1, 1500), (x0, 1500)]) if side == 0 else poly([(x0, 470), (x1, 430), (x1, 1500), (x0, 1500)])
        m = far.grad(sh, [(0, mix(wall, "#ffffff", .3)), (1, mix(wall, "#9a6a74", .35))], (0, 430), (0, 1500)); far.ink(sh, 6, mix(wall, "#4a2a30", .6))
        for i, y in enumerate((620, 860, 1100, 1340)):
            glass_shelf(far, x0 + 20, x1 - 20, y, L=L, gold=gold, ink=5, seed=seed * 10 + side * 5 + i, bh=(110, 170))
    back = box_(330, 470, 750, 1500)
    far.grad(back, [(0, "#fff6ec"), (.6, mix(wall, "#ffffff", .5)), (1, mix(wall, "#c89aa2", .3))], (0, 470), (0, 1500))
    far.add(ellipse(540, 760, 260, 300), "#fffaf0", alpha=.6, blur=60)
    # the glossy counter in front (low: we look along its top)
    ctr = box_(-40, 1500, W + 40, H + 40)
    m = front.grad(ctr, [(0, mix(wall, "#ffffff", .5)), (.06, mix(wall, "#c89aa2", .2)), (1, mix(wall, "#7a4a58", .45))], (0, 1500), (0, H)); cm = m.full()
    front.add(box_(-40, 1500, W + 40, 1520), "#ffffff", alpha=.7, blur=3, clip=cm)
    front.stroke([(-40, 1528), (W + 40, 1528)], 12, 12, gold, clip=cm, taper=(0, 0)); front.ink(box_(-40, 1500, W + 40, H + 40), 7)
    mottle(front, (-40, 1500, W + 40, H), (.86, .76, .8), k=.2, cells=(6, 4), seed=seed, clip=cm)
    return dict(floor=1500)

def wallpaper(pl, box, col, seed=0, step=90, alpha=.22, clip=None):
    """a quiet lattice wallpaper (diamonds of thin light lines, a dot at each crossing, a darker twin line): breaks a flat wall"""
    x0, y0, x1, y1 = box
    cm = rast(box_(x0, y0, x1, y1)).full() if clip is None else clip
    lt, dk = mix(col, "#ffffff", .45), mix(col, "#5a2a3a", .5)
    n = int((x1 - x0 + y1 - y0) / step) + 2
    for i in range(-n, n):
        bx = x0 + i * step
        pl.stroke([(bx, y0), (bx + (y1 - y0), y1)], 2.2, 2.2, lt, alpha=alpha, clip=cm, taper=(0, 0))
        pl.stroke([(bx + 4, y0), (bx + 4 + (y1 - y0), y1)], 1.6, 1.6, dk, alpha=alpha * .6, clip=cm, taper=(0, 0))
        pl.stroke([(bx, y0), (bx - (y1 - y0), y1)], 2.2, 2.2, lt, alpha=alpha, clip=cm, taper=(0, 0))
    for i in range(-n, n):
        for j in range(0, int((y1 - y0) / step) + 2):
            x = x0 + i * step + (j % 2) * step / 2; y = y0 + j * step / 2
            if x0 - 10 < x < x1 + 10: pl.flat(ellipse(x, y, 4, 4), lt, alpha=alpha * 1.6, clip=cm)

def perfume_window_set(far, front, L, tod="day", seed=7):
    """shot 7: the shelf by the shop window. far: the window (x 500-1080, y 140-1060) onto the street (day / evening light), a pink
    wall at the left with a gold-edged glass shelf of bottles beside him (right), the counter edge along y 1150. front: the counter."""
    P_ = PAL(); wall = P_["perfume_wall"]; gold = P_["perfume_gold"]
    far.grad(box_(-40, -40, W + 40, 1200), [(0, mix(wall, "#9a5a6a", .4)), (1, mix(wall, "#c89aa0", .25))], (0, 0), (0, 1200))
    mottle(far, (-40, 0, W + 40, 1200), (.9, .82, .86), k=.16, cells=(5, 7), seed=seed)
    wallpaper(far, (-40, -40, 440, 1150), wall, seed=seed)
    far.multiply(box_(-40, -40, 440, 1150), (.8, .72, .78), alpha=1.0, clip=rast(box_(-40, -40, 440, 1150)).full() * (np.linspace(1, 0, W)[None, :] ** 2))   # falloff into the corner
    wx0, wx1, wy0, wy1 = 440, 1120, 140, 1080
    gm = rast(box_(wx0, wy0, wx1, wy1)).full()
    street_through(far, gm, wx0, wy0, wx1, wy1, "eve" if tod == "eve" else "day", seed=seed + 1)
    if tod == "eve": far.add(box_(wx0, wy0, wx1, wy1), "#ff9a50", alpha=.25, clip=gm)
    for (a, b) in ((wx0 + 120, wx0 + 200), (wx0 + 330, wx0 + 360)):
        far.add(poly([(a, wy0), (b, wy0), (b - 140, wy1), (a - 140, wy1)]), "#ffffff", alpha=.2, blur=6, clip=gm)
    for bx in (box_(wx0 - 26, wy0 - 26, wx1 + 40, wy0), box_(wx0 - 26, wy0, wx0, wy1), box_(wx0 - 26, wy1, wx1 + 40, wy1 + 30), box_(780, wy0, 804, wy1)):
        form(far, bx, gold, light=L, shade=mix(gold, "#5a3a18", .45), core=.1, spec=(.35, 30), ink=6, R=8, flat=.4)
    for i, y in enumerate((440, 760)):      # glass shelves across the window (bottles silhouetted against the light)
        glass_shelf(far, wx0 + 10, wx1, y, L=L, gold=gold, ink=5, seed=seed * 10 + i, bh=(100, 150))
    ctr = box_(-40, 1150, W + 40, H + 40)
    m = front.grad(ctr, [(0, mix(wall, "#ffffff", .5)), (.05, mix(wall, "#c89aa2", .2)), (1, mix(wall, "#7a4a58", .45))], (0, 1150), (0, H)); cm = m.full()
    front.add(box_(-40, 1150, W + 40, 1168), "#ffffff", alpha=.7, blur=3, clip=cm)
    front.stroke([(-40, 1180), (W + 40, 1180)], 12, 12, gold, clip=cm, taper=(0, 0)); front.ink(ctr, 7)
    mottle(front, (-40, 1150, W + 40, H), (.86, .76, .8), k=.2, cells=(6, 4), seed=seed, clip=cm)
    for (x, h, col, k) in ((860, 150, "#f6d6a0", 1), (990, 120, "#cfe6f0", 0)):
        bottle(front, x, 1172, h, col=col, L=L, kind=k, ink=5)
    return dict(window=((wx0 + wx1) / 2, 400), counter=1150)


def office_windows(pl, x0, y0, x1, y1, seed=0, sky=("#dbeef0", "#eef8f6")):
    """a band of tall office windows with mullions onto a pale sky and soft far buildings"""
    rng = np.random.default_rng(seed)
    gm = pl.grad(box_(x0, y0, x1, y1), [(0, sky[0]), (1, sky[1])], (0, y0), (0, y1)).full()
    x = x0
    while x < x1:
        w = rng.uniform(140, 260); top = y0 + (y1 - y0) * rng.uniform(.25, .6)
        pl.flat(box_(x, top, x + w - 10, y1), mix("#b8ccd0", sky[1], rng.uniform(.3, .6)), clip=gm)
        x += w
    mottle(pl, (x0, y0, x1, y1), (.86, .9, .92), k=.14, cells=(6, 3), seed=seed, clip=gm)
    for xx in np.arange(x0, x1 + 1, 210):
        pl.flat(box_(xx - 10, y0, xx + 10, y1), "#e8eeee"); pl.ink(box_(xx - 10, y0, xx + 10, y1), 3, "#5a6a70")
    pl.add(box_(x0, y0, x1, y1), "#ffffff", alpha=.25, blur=20, clip=gm)
    return gm

def partition(pl, x0, y0, x1, y1, L, col="#8aa4a6", frame="#c8d0d0", ink=6, seed=0):
    """an office desk partition: a fabric panel (fine mottle) in an aluminium frame with a rounded top rail"""
    m = form(pl, box_(x0, y0, x1, y1), col, light=L, shade=mix(col, "#2a3a48", .4), core=-.4, grad=.5, ink=ink, R=30, flat=.7)
    cm = m.full()
    mottle(pl, (x0, y0, x1, y1), (.8, .86, .88), k=.22, cells=(12, 6), seed=seed, clip=cm, blur=1.5)
    tr = box_(x0 - 6, y0 - 16, x1 + 6, y0 + 6)
    form(pl, tr, frame, light=L, shade=mix(frame, "#3a4a58", .4), core=.1, spec=(.3, 30), ink=ink * .8, R=8)
    return m

def office_high_set(far, front, L, seed=8, desk_y=1000):
    """shot 8: high over the partition. far: the open office (windows, far desks and partitions, a plant), the far partition
    behind him at y 430-620 (colleague 3 rises over it). front: his desk seen from above (keyboard, mug, the notebook spot)."""
    P_ = PAL(); wall = P_["office_wall"]; desk = P_["office_desk"]
    far.grad(box_(-40, -40, W + 40, H + 40), [(0, mix(wall, "#ffffff", .25)), (1, mix(wall, "#5a7478", .3))], (0, 0), (0, H))
    office_windows(far, -40, -40, W + 40, 300, seed=seed)
    far.flat(box_(-40, 300, W + 40, 330), "#c8d0d0"); far.ink(box_(-40, 300, W + 40, 330), 4, "#4a5a60")
    for (x, w) in ((60, 300), (720, 360)):     # far desks and their partitions, soft
        partition(far, x, 330, x + w, 470, L, col=mix(wall, "#6a8a8c", .4), seed=seed + x)
        far.flat(box_(x + 40, 300, x + 120, 335), "#2a3236"); far.add(box_(x + 46, 304, x + 114, 330), "#bfe6f0", alpha=.8)
    # a plant at the far left
    for k in range(9):
        a = -150 + k * 15; Ln = 90 + (k % 3) * 25
        far.stroke([(150, 420), (150 + math.cos(math.radians(a)) * Ln * .5, 420 + math.sin(math.radians(a)) * Ln * .6), (150 + math.cos(math.radians(a)) * Ln, 420 + math.sin(math.radians(a)) * Ln)],
                   16, 4, mix("#5a8a5a", "#2a4a3a", (k % 2) * .4), taper=(0, .5))
    partition(far, -40, 470, W + 40, 680, L, col=P_.get("office_wall", "#a9c2c4"), seed=seed + 2)   # the far partition right behind him
    far.flat(box_(-40, 680, W + 40, H + 40), mix(wall, "#3a5058", .35))
    mottle(far, (-40, 680, W + 40, H), (.8, .84, .86), k=.18, cells=(8, 8), seed=seed + 3)
    # his desk from above, in front of him
    oy = desk_y - 1000
    dk = poly([(-40, 1020 + oy), (W + 40, 1000 + oy), (W + 40, H + 40), (-40, H + 40)])
    m = front.grad(dk, [(0, mix(desk, "#ffffff", .3)), (1, mix(desk, "#6a6050", .35))], (0, 1000 + oy), (0, H)); cm = m.full(); front.ink(dk, 8)
    mottle(front, (-40, 1000 + oy, W + 40, H), (.88, .84, .8), k=.18, cells=(7, 5), seed=seed + 4, clip=cm)
    rng_ = np.random.default_rng(seed + 40)
    for _ in range(16):      # laminate grain: long faint streaks across the desk (flat gate)
        y = rng_.uniform(1000 + oy, H); front.stroke([(-40, y), (W + 40, y + rng_.uniform(-20, 20))], rng_.uniform(2, 5), None, mix(desk, "#4a4030", .5), alpha=rng_.uniform(.08, .18), clip=cm, taper=(0, 0))
    front.multiply(box_(-40, 1000 + oy, W + 40, H + 40), (.78, .76, .74), alpha=1.0, clip=cm * np.clip((np.arange(H)[:, None] - (1300 + oy)) / 600.0, 0, 1) * np.ones((1, W)))
    front.add(box_(-40, 1000 + oy, W + 40, 1040 + oy), "#ffffff", alpha=.4, blur=8, clip=cm)
    kb = poly([(560, 1290 + oy), (980, 1270 + oy), (1000, 1400 + oy), (580, 1430 + oy)])
    form(front, kb, "#e8ecee", light=L, shade="#8a969e", core=-.3, ink=6, R=14, flat=.6)
    km = rast(kb).full()
    for r_ in range(4):
        for k in range(10):
            x = 600 + k * 38 + r_ * 4; y = 1295 + oy + r_ * 30 - k * 2
            front.flat(box_(x, y, x + 30, y + 22), "#fbfcfc", clip=km); front.ink(box_(x, y, x + 30, y + 22), 2, "#7a868e", clip=km)
    mug(front, 140, 1180 + oy * .35, 120, col="#e2e8e8", L=L, ink=6)
    for k in range(3):
        y = 1500 + oy * .6 + k * 26
        front.flat(poly([(80 + k * 6, y), (420, y - 10), (424, y + 14), (84 + k * 6, y + 24)]), "#f6f6f2"); front.ink(poly([(80 + k * 6, y), (420, y - 10), (424, y + 14), (84 + k * 6, y + 24)]), 2.5)
    if oy:     # the lower desk: a pen, sticky notes, a phone face down
        for (x, y, col, a) in ((760, 1760, "#f8e070", -8), (840, 1790, "#a8e0f0", 6)):
            q = rot_pts([(x - 50, y - 50), (x + 50, y - 50), (x + 50, y + 50), (x - 50, y + 50)], a, x, y)
            front.flat(poly(q), col); front.ink(poly(q), 3)
        pen = poly(rot_pts([(500, 1700), (760, 1700), (780, 1712), (760, 1724), (500, 1724)], -14, 640, 1712)); form(front, pen, "#2a5aa0", light=L, ink=4, R=8)
        ph = box_(140, 1660, 300, 1880); form(front, ph, "#2a2c34", light=L, ink=5, R=20, flat=.5)
    return dict(desk=1000 + oy)

def office_close_set(far, front, L, seed=9):
    """shot 9: close at eye level, the reverse: the bright windows behind his curls (soft, out of focus), partition tops, a desk lamp
    glow on the right. Everything here is far (the shot blurs it)."""
    P_ = PAL(); wall = P_["office_wall"]
    far.grad(box_(-40, -40, W + 40, H + 40), [(0, "#e8f4f2"), (.4, mix(wall, "#ffffff", .3)), (1, mix(wall, "#4a6468", .4))], (0, 0), (0, H))
    office_windows(far, -40, -40, W + 40, 880, seed=seed, sky=("#e6f4f4", "#f4fbf8"))
    far.flat(box_(-40, 880, W + 40, 930), "#c8d0d0")
    partition(far, -40, 1060, W + 40, 1500, L, col=mix(wall, "#6a8a8c", .3), seed=seed)
    far.flat(box_(-40, 1500, W + 40, H + 40), mix(wall, "#2a4048", .45))
    for (x, y) in ((180, 980), (880, 960)):      # far monitors (blank glows)
        far.flat(box_(x - 90, y - 60, x + 90, y + 60), "#2a3236"); far.add(box_(x - 82, y - 52, x + 82, y + 52), "#cfeef4", alpha=.85)
    far.add(ellipse(980, 1180, 200, 160), "#ffd8a0", alpha=.5, blur=60)
    return dict()


def dusk_sky(pl, y0, y1, top="#5f7fa8", low="#f0a87a", seed=0, sun=None, clouds=True):
    """a dusk sky: blue above, peach low, a few long lit cloud streaks"""
    pl.grad(box_(-40, y0, W + 40, y1), [(0, top), (.55, mix(top, low, .55)), (1, low)], (0, y0), (0, y1))
    if clouds:
        rng = np.random.default_rng(seed)
        for k in range(6):
            y = y0 + (y1 - y0) * rng.uniform(.15, .7); x = rng.uniform(-100, W); w = rng.uniform(220, 520)
            pl.add(ellipse(x, y, w, rng.uniform(10, 22)), mix(low, "#ffe0c0", .5), alpha=.45, blur=8)
            pl.multiply(ellipse(x + 20, y + 14, w * .9, 9), (.82, .78, .9), alpha=.5, blur=6)
    if sun is not None: pl.add(ellipse(sun[0], sun[1], 160, 120), "#fff0d0", alpha=.6, blur=70)

def facade(pl, quad, col, L, ink=7, seed=0, courses=True, dark=0.0):
    """a building face as a perspective quad (tl, tr, br, bl) with brick courses converging and mottle"""
    tl, tr, br, bl = quad
    m = form(pl, poly([tl, tr, br, bl]), col, light=L, shade=mix(col, "#2a2238", .5), core=-.6, grad=.4, ink=ink, R=40, flat=.8)
    cm = m.full()
    xs_ = [p_[0] for p_ in quad]; ys_ = [p_[1] for p_ in quad]
    mottle(pl, (min(xs_), min(ys_), max(xs_), max(ys_)), (.82, .78, .84), k=.2, cells=(6, 9), seed=seed, clip=cm)
    if courses:
        for k in range(1, 40):
            u = k / 40
            a = (tl[0] + (bl[0] - tl[0]) * u, tl[1] + (bl[1] - tl[1]) * u); b = (tr[0] + (br[0] - tr[0]) * u, tr[1] + (br[1] - tr[1]) * u)
            pl.stroke([a, b], 1.6, 1.6, mix(col, "#2a1a20", .5), alpha=.35, clip=cm, taper=(0, 0))
    if dark: pl.multiply(poly([tl, tr, br, bl]), (.6, .58, .7), alpha=dark, clip=cm)
    return m

def shop_door_persp(pl, quad, frame, glass_glow, L, ink=7, open_=0.0, inner=None):
    """a shop door seen in perspective on a side wall: a coloured frame, a glowing glass panel (the shop's colour inside)"""
    tl, tr, br, bl = quad
    m = form(pl, poly([tl, tr, br, bl]), frame, light=L, shade=mix(frame, "#14202a", .5), core=-.2, grad=.5, ink=ink, R=20, flat=.5)
    def lerp2(p, q, t): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    i_tl = lerp2(lerp2(tl, tr, .15), lerp2(bl, br, .15), .08); i_tr = lerp2(lerp2(tl, tr, .85), lerp2(bl, br, .85), .08)
    i_bl = lerp2(lerp2(tl, tr, .15), lerp2(bl, br, .15), .9); i_br = lerp2(lerp2(tl, tr, .85), lerp2(bl, br, .85), .9)
    g = poly([i_tl, i_tr, i_br, i_bl])
    pl.grad(g, [(0, mix(glass_glow, "#ffffff", .55)), (1, glass_glow)], i_tl, i_bl); pl.ink(g, ink * .7)
    gm = rast(g).full()
    if inner: inner(pl, gm)
    pl.add(poly([i_tl, lerp2(i_tl, i_tr, .3), lerp2(i_bl, i_br, .1), i_bl]), "#ffffff", alpha=.25, clip=gm)
    return m

def sign_shape(pl, cx, cy, s, kind, col, L, ink=6, board="#2a3440"):
    """a shop sign with NO words: a hanging board with a silhouette (fish | bottle) cut in gold"""
    bd = box_(cx - s, cy - s * .55, cx + s, cy + s * .55)
    form(pl, bd, board, light=L, shade=mix(board, "#000000", .4), core=.1, ink=ink, R=10, flat=.5)
    pl.stroke([(cx - s * .7, cy - s * .55), (cx - s * .7, cy - s * 1.1)], 4, 4, "#3a3a40", taper=(0, 0)); pl.stroke([(cx + s * .7, cy - s * .55), (cx + s * .7, cy - s * 1.1)], 4, 4, "#3a3a40", taper=(0, 0))
    if kind == "fish":
        f = spline([(cx - s * .55, cy), (cx - s * .1, cy - s * .3), (cx + s * .4, cy - s * .05), (cx + s * .62, cy - s * .3), (cx + s * .62, cy + s * .3), (cx + s * .4, cy + s * .05), (cx - s * .1, cy + s * .3)], t=.6)
    else:
        f = path_union_(box_(cx - s * .28, cy - s * .15, cx + s * .28, cy + s * .4), box_(cx - s * .1, cy - s * .38, cx + s * .1, cy - s * .12), ellipse(cx, cy - s * .42, s * .14, s * .08))
    form(pl, f, col, light=L, shade=mix(col, "#5a3a18", .45), core=.1, spec=(.4, 30), ink=ink * .5, R=s * .15)

def street_doors_set(far, front, L, seed=10):
    """shot 10: eye level on the pavement looking down the street at dusk; the fish market's aqua door and striped awning on the
    left wall (cut by the left edge, ice glow inside), the perfume shop's pink glass door on the right wall (warm glow inside),
    signs as silhouettes; the peach dusk low between them."""
    P_ = PAL(); vp = (540, 860)
    dusk_sky(far, -40, 900, top=mix(P_["street_sky"], "#3a4a78", .35), low=P_["street_dusk"], seed=seed, sun=(560, 820))
    rng = np.random.default_rng(seed)
    for side in (-1, 1):          # far facades down the street, small and hazed
        for k in range(5):
            d = .25 + k * .17; x_in = vp[0] + side * 60 * (1 + k * .3)
            facade(far, [(x_in + side * 0, vp[1] - 420 * d), (x_in + side * 170 * d, vp[1] - 460 * d), (x_in + side * 170 * d, vp[1] + 80 * d), (x_in, vp[1] + 70 * d)][::1] if side > 0 else
                   [(x_in - 170 * d, vp[1] - 460 * d), (x_in, vp[1] - 420 * d), (x_in, vp[1] + 70 * d), (x_in - 170 * d, vp[1] + 80 * d)],
                   mix(["#c89a8a", "#b89aa8", "#d0a890"][k % 3], P_["street_dusk"], .35), L, ink=3, seed=seed + k * 7 + side, courses=False)
    road = poly([(-40, 1050), (W + 40, 1050), (W + 40, H + 40), (-40, H + 40)])
    far.grad(poly([(-40, vp[1] + 40), (W + 40, vp[1] + 40), (W + 40, H + 40), (-40, H + 40)]), [(0, mix(P_["street_dusk"], "#8a7a80", .5)), (1, "#5a5260")], (0, vp[1]), (0, H))
    for k in range(-8, 9):          # pavement joints toward vp
        far.stroke([(vp[0] + k * 14, vp[1] + 40), (vp[0] + k * 220, H + 40)], 1.5, 5, "#3a3240", alpha=.4, taper=(0, 0))
    y = vp[1] + 50; st = 12
    while y < H:
        far.stroke([(-40, y), (W + 40, y)], 1 + (y - vp[1]) / 250, None, "#3a3240", alpha=.35, taper=(0, 0)); st *= 1.35; y += st
    mottle(far, (-40, vp[1], W + 40, H), (.84, .8, .86), k=.22, cells=(7, 6), seed=seed + 2)
    far.add(ellipse(540, 1100, 520, 160), P_["street_dusk"], alpha=.35, blur=60)
    # LEFT: the fish market wall, aqua door, striped awning, ice glow
    facade(front, [(-40, -40), (250, 120), (250, 1060), (-40, 1200)], "#c8b8a8", L, ink=7, seed=seed + 20)
    def ice_inside(pl, gm):
        pl.add(ellipse(140, 820, 160, 260), "#e8fbff", alpha=.7, blur=40, clip=gm)
        for k in range(6): pl.flat(ellipse(80 + k * 30, 900 + k * 8, 26, 8), "#cfe0e6", alpha=.7, clip=gm)
    shop_door_persp(front, [(-40, 420), (200, 490), (200, 1060), (-40, 1120)], P_["street_market_door"], "#9fe0e4", L, ink=7, inner=ice_inside)
    awning(front, -40, 240, 300, 380, P_["street_market_door"], "#f2f0ea", n=5, L=L, drop=36)
    sign_shape(front, 140, 220, 70, "fish", P_["perfume_gold"], L)
    # RIGHT: the perfume shop wall, pink door, warm glow
    facade(front, [(830, 120), (W + 40, -40), (W + 40, 1200), (830, 1060)], "#e8d0cc", L, ink=7, seed=seed + 30)
    def pink_inside(pl, gm):
        pl.add(ellipse(960, 760, 180, 300), "#fff0e8", alpha=.75, blur=40, clip=gm)
        for k in range(3): pl.stroke([(890, 640 + k * 150), (W + 40, 630 + k * 160)], 6, 6, P_["perfume_gold"], alpha=.7, clip=gm, taper=(0, 0))
    shop_door_persp(front, [(880, 490), (W + 40, 420), (W + 40, 1120), (880, 1060)], P_["street_perfume_door"], "#ffc8d0", L, ink=7, inner=pink_inside)
    sign_shape(front, 950, 230, 70, "bottle", P_["perfume_gold"], L, board="#5a2a3a")
    front.add(box_(-40, 1040, 300, 1300), "#9fe0e4", alpha=.0)
    return dict(vp=vp, ground=1060)


def slabs(pl, quad_fn, nx, ny, col, joint, seed=0, clip=None, var=.12):
    """paving slabs: quad_fn(u, v) -> screen point over the unit square; nx x ny slabs, each a slightly different tone"""
    rng = np.random.default_rng(seed)
    for i in range(nx):
        for j in range(ny):
            q = [quad_fn(i / nx, j / ny), quad_fn((i + 1) / nx, j / ny), quad_fn((i + 1) / nx, (j + 1) / ny), quad_fn(i / nx, (j + 1) / ny)]
            pl.flat(poly(q), mix(col, "#ffffff" if rng.random() < .5 else "#2a2030", rng.uniform(0, var)), clip=clip)
            pl.ink(poly(q), 3, joint, alpha=.6, clip=clip)

def street_high_set(far, front, L, seed=11):
    """shot 11: from a first-floor window, looking down on the pavement between the two shop fronts: the aqua door + awning on the
    left wall, the pink door on the right wall, the slabs between, the kerb and road along the bottom (below the caption band)."""
    P_ = PAL()
    far.flat(box_(-40, -40, W + 40, H + 40), "#7a6a74")
    def q(u, v):       # the pavement: x across (u), y down the frame (v): slight convergence toward the top (looking down-forward)
        y = -60 + v * 1360; sp = .78 + .22 * v
        return (540 + (u - .5) * 1300 * sp, y)
    pm = rast(poly([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])).full()
    slabs(far, q, 7, 11, mix("#b8a8a0", P_["street_dusk"], .25), "#4a3a44", seed=seed, clip=pm)
    mottle(far, (-40, 180, W + 40, 1300), (.84, .8, .86), k=.2, cells=(7, 8), seed=seed + 1, clip=pm)
    far.add(ellipse(540, 600, 520, 300), P_["street_dusk"], alpha=.3, blur=80, clip=pm)
    kerb = poly([q(0, 1), q(1, 1), (W + 60, 1300), (W + 60, 1340), (-60, 1340), (-60, 1300)])
    form(far, kerb, "#c8c0bc", light=L, shade="#6a6070", core=.2, ink=6, R=10, flat=.5)
    road = box_(-60, 1340, W + 60, H + 40)
    far.grad(road, [(0, "#4a4652"), (1, "#3a3644")], (0, 1340), (0, H)); mottle(far, (-60, 1340, W + 60, H), (.8, .8, .86), k=.25, cells=(8, 5), seed=seed + 2)
    for x in (120, 520, 920): far.flat(box_(x, 1700, x + 200, 1730), "#d8d4c8", alpha=.8)
    # the two shop walls at the sides, seen from above: their bases run down the frame edges; doors open onto the pavement
    for side in (-1, 1):
        x_out, x_in = (-60, 150) if side < 0 else (W + 60, 930)
        wq = [(x_out, -40), (x_in, -40), (x_in + side * 30, 1300), (x_out, 1300)]
        col = "#c8b8a8" if side < 0 else "#e8d0cc"
        facade(front, wq, col, L, ink=7, seed=seed + 40 + side, courses=True)
        dc = P_["street_market_door"] if side < 0 else P_["street_perfume_door"]
        glow = "#bff0f4" if side < 0 else "#ffd8de"
        dq = [(x_in - side * 4, 560), (x_in + side * 30, 560), (x_in + side * 34, 1120), (x_in - side * 4, 1120)]
        front.flat(poly(dq), dc); front.ink(poly(dq), 6)
        front.add(poly([(x_in, 580), (x_in + side * 260, 600), (x_in + side * 300, 1110), (x_in, 1100)]), glow, alpha=.35, blur=30)   # the shop's light on the slabs
        aw = [(x_in - side * 10, 230), (x_in + side * 170, 250), (x_in + side * 170, 420), (x_in - side * 10, 430)]
        a1, a2 = (dc, "#f2f0ea") if side < 0 else (dc, "#fbeef0")
        am = front.flat(poly(aw), a1).full()
        for k in range(5):
            if k % 2:
                y0 = 230 + k * 40; front.flat(poly([(x_in - side * 10, y0), (x_in + side * 170, y0 + 4), (x_in + side * 170, y0 + 40), (x_in - side * 10, y0 + 40)]), a2, clip=am)
        front.multiply(poly(aw), (.85, .8, .9), alpha=.5, clip=am); front.ink(poly(aw), 6)
        front.multiply(poly([(x_in + side * 170, 250), (x_in + side * 290, 270), (x_in + side * 290, 440), (x_in + side * 170, 420)]), (.6, .55, .66), alpha=.5, blur=12)
    return dict(ground=1120)

def street_ws_set(far, front, L, seed=30):
    """shot 30: from just inside the workshop door at blue dusk: the warm wooden door frame at the edges (front), the blue street,
    the cafe opposite with its rain-dark grey window (x 170-430, y 520-760) and three small grey figures, a street lamp, the fish
    market's aqua awning far up the street on the left, the workshop's gold spilling onto the pavement."""
    P_ = PAL()
    dusk_sky(far, -40, 700, top="#2a3a68", low="#6a7aa8", seed=seed, clouds=True)
    # the cafe facade opposite (left-centre) and its neighbours
    facade(far, [(-40, 260), (620, 300), (620, 980), (-40, 1000)], "#5a6478", L, ink=6, seed=seed + 1)
    facade(far, [(620, 330), (900, 350), (900, 960), (620, 980)], "#4a5068", L, ink=5, seed=seed + 2, dark=.2)
    facade(far, [(900, 400), (W + 40, 420), (W + 40, 950), (900, 960)], "#3e4460", L, ink=5, seed=seed + 4, dark=.3)
    for (x, y) in ((690, 420), (790, 430), (690, 640), (790, 650)):
        far.flat(box_(x, y, x + 60, y + 90), "#ffc878" if (x + y) % 3 else "#2a3048"); far.ink(box_(x, y, x + 60, y + 90), 4)
    # the aqua awning far up the street (left, small)
    awning(far, -40, 60, 640, 680, P_["street_market_door"], "#c8d8dc", n=3, L=L, drop=14)
    far.add(ellipse(20, 760, 80, 60), "#9fe0e4", alpha=.4, blur=20)
    # the cafe window: grey glass with rain, three small still figures at a table
    wx0, wy0, wx1, wy1 = 170, 520, 430, 760
    def inside(pl, gm):
        pl.grad(box_(wx0, wy0, wx1, wy1), [(0, "#8a96a4"), (1, "#5a6474")], (0, wy0), (0, wy1), clip=gm)
        pl.add(ellipse(300, 560, 120, 40), "#c8d4e0", alpha=.5, blur=12, clip=gm)        # a cold ceiling light
        for (x, y, r, col) in ((230, 650, 26, "#7a8088"), (300, 640, 27, "#6a7480"), (372, 652, 26, "#727a62")):
            pl.flat(ellipse(x, y + r * 2.2, r * 1.3, r * 1.6), col, clip=gm)
            pl.flat(ellipse(x, y, r, r), "#c8ccd0", clip=gm)
            pl.flat(ellipse(x, y - r * .5, r * 1.02, r * .6), "#4a4e58", clip=gm)
        pl.flat(ellipse(300, 715, 120, 16), "#6a6458", clip=gm)
    gl = rain_glass(far, (wx0, wy0, wx1, wy1), sky=("#7a8696", "#8a96a4", "#9aa6b4"), seed=seed, streaks=14, drops=50)
    inside(far, gl)
    far.ink(box_(wx0, wy0, wx1, wy1), 6); far.flat(box_(wx0 - 14, wy1, wx1 + 14, wy1 + 18), "#8a90a0"); far.ink(box_(wx0 - 14, wy1, wx1 + 14, wy1 + 18), 4)
    far.flat(box_(460, 560, 560, 900), "#3a4256"); far.ink(box_(460, 560, 560, 900), 5)            # the cafe's door, dark
    # street, kerb, pavement
    far.grad(box_(-40, 980, W + 40, H + 40), [(0, "#3a4462"), (1, "#2a3048")], (0, 980), (0, H))
    mottle(far, (-40, 980, W + 40, H), (.8, .82, .9), k=.22, cells=(8, 6), seed=seed + 3)
    far.stroke([(-40, 1080), (W + 40, 1060)], 14, 14, "#8a90a8", taper=(0, 0))
    def q(u, v): return (-40 + u * (W + 80), 1100 + v * 900)
    pm = rast(poly([q(0, 0), q(1, 0), q(1, 1), q(0, 1)])).full()
    slabs(far, lambda u, v: (540 + (u - .5) * (900 + 900 * v), 1100 + (v ** 1.3) * 900), 6, 6, "#4a5272", "#1e2236", seed=seed, clip=pm)
    # the street lamp (left of the cafe window) with its halo
    far.stroke([(640, 1080), (640, 380)], 14, 10, "#1e2230", taper=(0, 0)); far.stroke([(640, 390), (600, 360), (570, 370)], 8, 8, "#1e2230", taper=(0, 0))
    form(far, ellipse(565, 390, 26, 18), "#ffe6b0", light=L, ink=4, R=8)
    # the warm spill from the workshop door onto the pavement (a trapezoid widening toward the lens)
    far.add(poly([(560, 1080), (1000, 1080), (W + 200, H + 40), (260, H + 40)]), "#ffb050", alpha=.55, blur=40)
    # the door frame (front): warm wood at the right edge and along the top, the open door leaf at the right
    fr = [box_(-40, -40, W + 40, 120), box_(980, -40, W + 40, H + 40), box_(-40, -40, 40, H + 40)]
    for b in fr:
        m = form(front, b, "#9a6a40", light=(.5, -.3, .8), shade="#4a2a18", core=.2, grad=.6, ink=8, R=30, flat=.5)
        wood_grain(front, m.full(), (-40, -40, W + 40, H + 40), "#5a3a20", n=14, seed=seed, vertical=True)
    front.add(box_(940, 100, 1000, H), "#ffc070", alpha=.6, blur=10)
    return dict(window=((wx0 + wx1) / 2, (wy0 + wy1) / 2), lamp=(565, 390))


CAFE = dict(wall="#7f8a94", wall_dk="#4a525c", wains="#5f6a6e", floor="#5a5c62", frame="#c8ccd0", olive="#6e7352")

def cafe_wall(pl, L, x0, x1, win=None, top=-40, wains_y=980, bot=H + 40, seed=0, prints=True, sun=0.0):
    """the grey cafe wall: slate paint with mottle, a dark wainscot of tongue-and-groove boards, a rain window (win = box), framed
    prints with line-only pictures, a cold globe lamp. sun 0..1 warms the window (the beam state)."""
    P_ = PAL(); col = P_.get("cafe_grey", CAFE["wall"])
    m = pl.grad(box_(x0, top, x1, wains_y), [(0, mix(col, "#3a4250", .35)), (1, mix(col, "#a8b0b8", .15))], (0, top), (0, wains_y)); cm = m.full()
    mottle(pl, (x0, top, x1, wains_y), (.8, .84, .88), k=.2, cells=(max(2, int((x1 - x0) / 140)), 7), seed=seed, clip=cm)
    wm = pl.flat(box_(x0, wains_y, x1, bot), CAFE["wains"]).full()
    for x in np.arange(x0, x1, 46):
        pl.stroke([(x, wains_y), (x, bot)], 3, 3, mix(CAFE["wains"], "#1a1e24", .6), alpha=.7, clip=wm, taper=(0, 0))
        pl.stroke([(x + 4, wains_y), (x + 4, bot)], 2, 2, mix(CAFE["wains"], "#ffffff", .25), alpha=.5, clip=wm, taper=(0, 0))
    pl.multiply(box_(x0, wains_y, x1, bot), (.7, .72, .78), alpha=.0)
    rail = box_(x0, wains_y - 18, x1, wains_y + 10)
    form(pl, rail, mix(CAFE["wains"], "#ffffff", .2), light=L, ink=5, R=8, flat=.5)
    rng = np.random.default_rng(seed)
    if prints:
        for k in range(int((x1 - x0) / 520) + 1):
            px = x0 + 140 + k * 520 + rng.uniform(-40, 40); py = wains_y - 330
            if win and win[0] - 120 < px < win[2] + 120: continue
            fb = box_(px - 70, py - 90, px + 70, py + 90)
            form(pl, fb, "#3a3e46", light=L, ink=5, R=8, flat=.6)
            pl.flat(box_(px - 54, py - 74, px + 54, py + 74), "#b8bcb8")
            pl.stroke([(px - 40, py + 30), (px - 10, py - 10), (px + 14, py + 14), (px + 40, py - 30)], 4, 4, "#6a6e70", taper=(0, 0))
            pl.flat(ellipse(px + 24, py - 44, 12, 12), "#8a8e90")
    if win:
        wx0, wy0, wx1, wy1 = win
        sky = ("#8f9cac", "#a6b2be", "#bcc6ce") if sun < .5 else ("#f0c890", "#ffe0a8", "#fff0d0")
        gm = rain_glass(pl, win, sky=sky, seed=seed + 3, streaks=int((wx1 - wx0) * (wy1 - wy0) / 9000) * (1 if sun < .5 else 0) + 4,
                        drops=int((wx1 - wx0) * (wy1 - wy0) / 2200))
        rng2 = np.random.default_rng(seed + 9); x = wx0
        while x < wx1:     # the street outside, soft
            w = rng2.uniform(120, 220); tp = wy0 + (wy1 - wy0) * rng2.uniform(.2, .45)
            pl.multiply(box_(x, tp, x + w - 12, wy1), (.86, .88, .92) if sun < .5 else (.95, .9, .85), alpha=.8, clip=gm); x += w
        for xx in np.arange(wx0 + (wx1 - wx0) / 3, wx1 - 10, (wx1 - wx0) / 3):
            pl.flat(box_(xx - 9, wy0, xx + 9, wy1), CAFE["frame"]); pl.ink(box_(xx - 9, wy0, xx + 9, wy1), 3)
        fr = path_diff_(box_(wx0 - 24, wy0 - 24, wx1 + 24, wy1 + 30), box_(wx0, wy0, wx1, wy1))
        form(pl, fr, CAFE["frame"], light=L, shade="#6a7078", core=.1, ink=6, R=10, flat=.4)
        return gm
    return None

def path_diff_(a, b): return D.path_diff(a, b)

def cafe_table_eye_set(far, front, L, seed=12):
    """shot 12: across the small round table at eye level. far: the grey wall, the rain window behind the trio (upper left),
    a cold globe lamp. front: the table top (y 1080-1250) with empty mugs and crumpled napkins."""
    cafe_wall(far, L, -40, W + 40, win=(-40, 180, 720, 640), wains_y=1000, seed=seed)
    far.flat(ellipse(860, 120, 60, 60), "#d8dee4"); far.stroke([(860, -40), (860, 60)], 4, 4, "#2a2e34", taper=(0, 0))
    far.add(ellipse(860, 140, 200, 160), "#dfe8f0", alpha=.3, blur=60)
    round_table(front, 520, 1120, 640, 120, col=PAL().get("cafe_table", "#9a8a78"), L=L, edge=40, seed=seed)
    tm = rast(ellipse(520, 1120, 640, 120)).full()
    for (x, y, h, c) in ((200, 1120, 100, "#c4c8cc"), (390, 1090, 88, "#b8bcc0"), (800, 1150, 110, "#c8ccd0")):
        front.multiply(ellipse(x + 10, y + 6, h * .5, h * .12), (.6, .58, .64), alpha=.7, blur=6, clip=tm)
        mug(front, x, y, h, col=c, L=L, ink=5)
    napkin(front, 600, 1150, 40, L=L, seed=seed); napkin(front, 120, 1170, 34, L=L, seed=seed + 1)
    return dict(table=1120)

def cafe_table_low_set(far, front, L, seed=13):
    """shot 13: from table level; the rain window across the top behind the trio, the table edge and big near mugs along the bottom"""
    cafe_wall(far, L, -40, W + 40, win=(80, 60, 1000, 720), wains_y=1050, seed=seed)
    tp = poly([(-40, 1120), (W + 40, 1100), (W + 40, 1240), (-40, 1260)])
    m = front.grad(tp, [(0, mix(PAL().get("cafe_table", "#9a8a78"), "#ffffff", .1)), (1, PAL().get("cafe_table", "#9a8a78"))], (0, 1100), (0, 1260)); front.ink(tp, 7)
    mottle(front, (-40, 1100, W + 40, 1260), (.84, .82, .84), k=.2, cells=(8, 2), seed=seed, clip=m.full())
    ed = poly([(-40, 1260), (W + 40, 1240), (W + 40, H + 40), (-40, H + 40)])
    em = front.grad(ed, [(0, "#8a7a68"), (.1, "#6e6052"), (1, "#5a4e44")], (0, 1240), (0, H)).full(); front.ink(ed, 7)
    wood_grain(front, em, (-40, 1250, W + 40, H + 40), "#3e3228", n=24, seed=seed, vertical=False, alpha=.55)
    for x in (180, 520, 860):      # plank joints, lit on one side
        front.stroke([(x, 1250), (x - 4, H + 40)], 5, 5, "#2e2620", alpha=.7, clip=em, taper=(0, 0)); front.stroke([(x + 6, 1250), (x + 2, H + 40)], 3, 3, "#a89480", alpha=.45, clip=em, taper=(0, 0))
    for (x, y) in ((330, 1560), (720, 1760), (960, 1480)):
        front.multiply(ellipse(x, y, 26, 12), (.55, .48, .44), alpha=.8, blur=2, clip=em); front.stroke([(x - 70, y - 20), (x - 20, y - 16), (x + 30, y - 18), (x + 80, y - 24)], 2, 2, "#3e3228", alpha=.5, clip=em)
    front.multiply(box_(-40, 1250, W + 40, H + 40), (.7, .66, .64), alpha=1.0, clip=em * np.clip((np.arange(H)[:, None] - 1350) / 600.0, 0, 1) * np.ones((1, W)))
    for y in (1420, 1640, 1860): front.stroke([(-40, y), (W + 40, y - 8)], 5, 5, "#3a3028", alpha=.6, clip=em, taper=(0, 0))
    mottle(front, (-40, 1240, W + 40, H), (.8, .8, .84), k=.25, cells=(8, 6), seed=seed + 1, clip=em)
    front.multiply(box_(-40, 1240, W + 40, 1330), (.6, .56, .58), alpha=.6, blur=20, clip=em)
    for (x, y, h, c) in ((880, 1190, 150, "#c4c8cc"), (420, 1150, 95, "#b8bcc0")):
        mug(front, x, y, h, col=c, L=L, ink=6)
    napkin(front, 640, 1180, 46, L=L, seed=seed)
    return dict(table=1110)

def cafe_high_set(far, front, L, seed=14, sun=0.0):
    """shot 14: from up by the window looking down: grey floor tiles, the round table (centre 540, 820), the rain light, the sill
    edge along the top. The sunbeam state is painted by the shot (a warm shaft over this plate)."""
    far.flat(box_(-40, -40, W + 40, H + 40), CAFE["floor"])
    for i in range(-1, 7):        # large, low-contrast tiles (lead gate: the small checker was busy)
        for j in range(-1, 11):
            x, y = i * 200 - 60, j * 200 - 80
            if (i + j) % 2: far.flat(box_(x, y, x + 200, y + 200), mix(CAFE["floor"], "#8a8e96", .2))
            far.stroke([(x, y), (x + 200, y)], 2, 2, mix(CAFE["floor"], "#2a2c32", .4), alpha=.5, taper=(0, 0))
            far.stroke([(x, y), (x, y + 200)], 2, 2, mix(CAFE["floor"], "#2a2c32", .4), alpha=.5, taper=(0, 0))
    mottle(far, (-40, -40, W + 40, H + 40), (.8, .82, .86), k=.25, cells=(7, 10), seed=seed)
    far.multiply(box_(-40, -40, W + 40, H + 40), (.7, .72, .78), alpha=1.0, clip=np.clip(np.hypot((np.arange(W)[None, :] - 540) / 700.0, (np.arange(H)[:, None] - 1000) / 1100.0), 0, 1) ** 1.5)   # falloff
    round_table(far, 540, 1100, 430, 250, col=PAL().get("cafe_table", "#9a8a78"), L=L, edge=26, seed=seed)
    tm = rast(ellipse(540, 820, 360, 300)).full()
    for (x, y, h) in ((420, 760, 80), (660, 740, 76), (560, 940, 80)):
        far.multiply(ellipse(x + 8, y + 10, h * .45, h * .3), (.6, .58, .64), alpha=.7, blur=6, clip=tm)
        far.flat(ellipse(x, y, h * .42, h * .36), "#c4c8cc"); far.flat(ellipse(x, y, h * .32, h * .27), "#4a2e1e"); far.ink(ellipse(x, y, h * .42, h * .36), 4)
    napkin(far, 480, 880, 34, L=L, seed=seed)
    sill = box_(-40, -40, W + 40, 150)
    form(front, sill, "#b8bcc4", light=L, shade="#5a6068", core=.2, ink=7, R=20, flat=.5)
    front.add(box_(-40, 120, W + 40, 150), "#ffffff", alpha=.4, blur=4)
    return dict(table=(540, 820))
