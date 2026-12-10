"""cast_B.py - Artist B's cast and sets for crow_resentment shots 13-30 (the waiting).

Owns (B-only props and places): the milk bottle, the doorstep door ajar, falling and piled leaves, snowfall layers, snow caps
and drifts, the wooden seed feeder, the hard mock-epic backlight burst, the eaves + nest box from below, the dusk sky, the
night yard from across the lane, the grey-dawn post, painted 2D yard backdrops for close shots (colours from crow_cast.PAL).
The crow, the boy, the jay, the sparrows, the flock, the snail, the stone and the yard layout come from build/crow_cast.py
(Artist A, READ ONLY).

Method (genius_habits cast_B / crab shots_C): every drawing of a shot is painted once with depthlight Planes, finished with
the shot-18 light pass (source behind, glow, haze, rays, rim, bloom) and ONE fixed grade per shot (black point <= .05 +
gamma measured on the shot's first job), then kept in build/cache_B/ as an opaque plate or trimmed RGBA sprites. Per frame
a shot only places kept images. No grain anywhere."""
import sys, os, math, json, hashlib, inspect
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
    """Artist A's shared cast (read only): build/crow_cast.py."""
    import crow_cast
    return crow_cast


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
_SRC = [os.path.join(HERE, n) for n in ("cast_B.py", "crow_cast.py")] + [os.path.join(KIT, "depthlight.py")]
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
        img = img * (1 - a_) + np.clip(pl_.straight(), 0, 1) * a_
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
        if "keep" not in Lp and "crow" in planes:      # only where the crow is SEEN: never through snow or props painted over it
            cp = planes["crow"]; vis = cp.a.copy(); after = False
            for (pl_, _) in layers:
                if pl_ is cp: after = True; continue
                if after: vis = vis * (1 - np.clip(pl_.a, 0, 1))
            class _K: pass
            kk = _K(); kk.a = vis; kk.straight = cp.straight
            Lp["keep"] = [(kk, .75)]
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


# ====================================================================== sphere sampling (heads, the owl's head) with roll and tilt
def sphere_grid(hx, hy, r, yaw=0.0, pitch=0.0, roll=0.0, scale=1.0, pad=4, tilt=0.0):
    """per-pixel sphere at (hx, hy). yaw + turns the face toward screen RIGHT, pitch + tips it DOWN, roll + turns the picture
    clockwise on screen, tilt + turns the head about its OWN face axis (the owl's head tilt; clockwise as the face sees it).
    Returns (x0, y0, inside, lon, lat, n (screen normals, y down))."""
    R = r * scale
    x0, y0 = int(math.floor(hx - R - pad)), int(math.floor(hy - R - pad))
    x1, y1 = int(math.ceil(hx + R + pad)), int(math.ceil(hy + R + pad))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    u = (xx + .5 - hx) / R; v = (yy + .5 - hy) / R
    rr = u * u + v * v
    ins = np.clip((1 - np.sqrt(rr)) * R + .5, 0, 1)
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    ro = math.radians(-roll)
    ur, vr = u * math.cos(ro) - v * math.sin(ro), u * math.sin(ro) + v * math.cos(ro)
    X, Y, Z = ur, -vr, z
    p, a = math.radians(pitch), math.radians(yaw)
    Yp = Y * math.cos(p) + Z * math.sin(p)
    Zp = -Y * math.sin(p) + Z * math.cos(p)
    Xh = X * math.cos(a) - Zp * math.sin(a)
    Zh = X * math.sin(a) + Zp * math.cos(a)
    if tilt:
        t = math.radians(tilt)
        Xh, Yp = Xh * math.cos(t) - Yp * math.sin(t), Xh * math.sin(t) + Yp * math.cos(t)
    lon = np.degrees(np.arctan2(Xh, Zh)); lat = np.degrees(np.arcsin(np.clip(Yp, -1, 1)))
    n = np.dstack([u, v, z]).astype(np.float32)
    return x0, y0, ins.astype(np.float32), lon.astype(np.float32), lat.astype(np.float32), n

def on_ball(hx, hy, r, lon, lat, yaw=0.0, pitch=0.0, roll=0.0, tilt=0.0):
    la, lo = math.radians(lat), math.radians(lon)
    X, Y, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
    if tilt:
        t = -math.radians(tilt)
        X, Y = X * math.cos(t) - Y * math.sin(t), X * math.sin(t) + Y * math.cos(t)
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    u, v = Xc, -Yc
    ro = math.radians(roll)
    u2, v2 = u * math.cos(ro) - v * math.sin(ro), u * math.sin(ro) + v * math.cos(ro)
    return hx + u2 * r, hy + v2 * r, Zc2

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

def cloud2(pl, cx, cy, w, h, sun, base="#a87088", lit="#ffd6a2", shade="#7e5a78", rim="#fff0cc", seed=0, n=16,
           soft=5.0, alpha=1.0, rim_k=1.0, flat_base=True):
    """a cloud bank shaded as ONE form (shot-18 recipe): union of lumps -> soft height field (distance, blurred) ->
    normals; diffuse toward the sun as a soft gradient over a firmer core, a back-light rim on the edge facing the sun,
    muted toward the base colour, soft feathered edge, flat feathered base, no ink. sun = (x, y) on screen."""
    rng = np.random.default_rng(seed)
    x0, x1 = int(max(0, cx - w / 2 - h)), int(min(W, cx + w / 2 + h))
    y0, y1 = int(max(0, cy - h * 1.6)), int(min(H, cy + h * .5))
    if x1 - x0 < 8 or y1 - y0 < 8: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for i in range(n):
        u = rng.random()
        r = h * (.3 + .6 * math.sin(u * math.pi)) * rng.uniform(.6, 1.1)
        x = cx - w / 2 + w * (.04 + .92 * u); y = cy - r * rng.uniform(.15, .45)
        m = np.maximum(m, (((xx - x) / (r * 1.25)) ** 2 + ((yy - y) / (r * .8)) ** 2 < 1).astype(np.float32))
    m8 = (m > .5).astype(np.uint8)
    dist = cv2.distanceTransform(m8, cv2.DIST_L2, 5).astype(np.float32)
    hgt = np.sqrt(np.clip(dist / (h * .55), 0, 1))
    hgt = cv2.GaussianBlur(hgt, (0, 0), max(2, h * .12))
    gy, gx = np.gradient(hgt)
    k = h * .5
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(gx)
    nn = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nn, ny / nn, nz / nn
    sx, sy = sun[0] - cx, sun[1] - (cy - h * .3); sl = math.hypot(sx, sy) + 1e-6; sx, sy = sx / sl, sy / sl
    ndl = nx * sx * .9 + ny * sy * .9 + nz * .25
    t = D.smoothstep(-.1, .55, ndl) * .75 + D.smoothstep(.08, .16, ndl) * .25
    # the side toward the sun also gets lighter overall (the bank's own gradient)
    side = np.clip(((xx - cx) * sx + (yy - cy) * sy) / (w * .5 + 1) * .5 + .5, 0, 1)
    t = np.clip(t * .8 + side * .3, 0, 1)
    cb, cl, cs, cr = _c3(base), _c3(lit), _c3(shade), _c3(rim)
    col = cs * (1 - t[..., None]) + cl * t[..., None]
    col = col * .72 + cb * .28
    a = cv2.GaussianBlur(m, (0, 0), soft)
    edge = np.clip(a * (1 - cv2.GaussianBlur(m, (0, 0), soft * .5) ** 4) * 2.5, 0, 1)    # thin band at the silhouette
    face = np.clip(-(gx * sx + gy * sy) * h * .8, 0, 1)                                     # ...on the sun side
    if flat_base:
        fb = D.smoothstep(cy + h * .3, cy - h * .1, yy); a = a * fb
        edge = edge * D.smoothstep(cy + h * .05, cy - h * .25, yy)
    col = col + cr * (edge * face * .55 * rim_k)[..., None]
    a = a * alpha
    pl.rgb[y0:y1, x0:x1] = col * a[..., None] + pl.rgb[y0:y1, x0:x1] * (1 - a[..., None])
    pl.a[y0:y1, x0:x1] = a + pl.a[y0:y1, x0:x1] * (1 - a)


def cloud_sky(pl, sun, bands, seed=0, tint=1.0):
    """a sky of layered banks like shot 18: bands = [(cy, h, count, base, lit, shade)] far (high, small) to near."""
    rng = np.random.default_rng(seed)
    for bi, (cy, h, count, base, lit, shade) in enumerate(bands):
        for k in range(count):
            w = rng.uniform(4, 9) * h
            cx = rng.uniform(-60, W + 60)
            if abs(cx - sun[0]) < h * 1.2 and abs(cy - sun[1]) < h * 2: cx += h * 3     # keep the sun disc clear
            cloud2(pl, cx, cy + rng.uniform(-h * .4, h * .4), w, h * rng.uniform(.75, 1.2), sun, base, lit, shade,
                   seed=seed * 100 + bi * 10 + k, n=int(10 + w / h * 2))



# ====================================================================== B's painted yard pieces (colours from crow_cast.PAL)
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

def B_ellipse(*a, **k): return ellipse(*a, **k)

def snow_field(pl, top, L=(.3, -.6, .5), lit="#eef2f6", shade="#a9bccb", far="#c9d4de", seed=0, drifts=7, sparkle=True,
               glow_col=None, x0=-60, x1=W + 60, bottom=H + 60, warm=None):
    """a snow-covered ground from y=top (horizon side) to the bottom: soft drifts (each one form with a blue shadow side),
    a far-to-near gradient, mottle, a few sparkles. Returns the mask."""
    rng = np.random.default_rng(seed)
    shp = poly([(x0, top), (x1, top), (x1, bottom), (x0, bottom)])
    m = pl.grad(shp, [(0, far), (.35, mix(far, lit, .6)), (1, lit)], (0, top), (0, bottom))
    clipm = m.full()
    for i in range(drifts):          # rolling snow: a soft blue trough behind each ridge, a soft lit ridge, a thin crisp crest line
        u = (i + rng.uniform(.2, .8)) / drifts
        y = top + (bottom - top) * (u ** 1.4) * .95 + 20
        sc = .4 + u * 1.3
        cx = rng.uniform(x0 + 80, x1 - 80); w = rng.uniform(300, 620) * sc; h = rng.uniform(26, 50) * sc
        crest = [(cx - w, y + h * .5), (cx - w * .45, y - h * .2), (cx, y - h * .45), (cx + w * .5, y - h * .1), (cx + w, y + h * .6)]
        pl.multiply(B_ellipse(cx + w * .1, y - h * 1.1, w * .95, h * 1.2), mix(shade, (1, 1, 1), .15), alpha=.55, blur=h * .9, clip=clipm)
        pl.add(B_ellipse(cx, y + h * .4, w * .85, h * .9), lit, alpha=.6, blur=h * .7, clip=clipm)
        pl.stroke(crest, max(2, h * .1), max(1, h * .05), "#ffffff", alpha=.55, clip=clipm, taper=(.4, .4), blur=1)
    mottle(pl, (x0, top, x1, bottom), mix(shade, (1, 1, 1), .3), k=.22, cells=(7, 9), seed=seed + 3, clip=clipm, blur=3)
    if warm is not None:   # a warm pool from a practical (window / backlight) lying on the snow
        wx, wy, wr, wc, wk = warm
        pl.add(ellipse(wx, wy, wr, wr * .35), wc, alpha=wk, blur=wr * .3, clip=clipm)
    if sparkle:
        for _ in range(int((bottom - top) * (x1 - x0) / 9000)):
            x, y = rng.uniform(x0, x1), rng.uniform(top + 30, bottom)
            r = rng.uniform(1.2, 2.6) * (.5 + (y - top) / (bottom - top))
            pl.add(ellipse(x, y, r, r), "#ffffff", alpha=rng.uniform(.4, .9), clip=clipm)
    return m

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

def post(pl, cx, top, w, bottom, L=(.3, -.6, .5), col=None, shade=None, rim=None, rim_dir=None, snow=0.0, ink=11, seed=0,
         frost=0.0, cap=True):
    """the crow's fence post seen front-on: weathered wood, a bevelled cap, grain, snow on the cap (snow = height px)."""
    P_ = PAL(); col = col or P_["fence_wood"]; shade = shade or mix(col, "#2a2240", .55)
    body = poly([(cx - w / 2, top + w * .12), (cx + w / 2, top + w * .12), (cx + w / 2 + 2, bottom), (cx - w / 2 - 2, bottom)])
    m = form(pl, body, col, light=L, shade=shade, core=.15, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=7, ink=ink, R=w * .35, flat=.3)
    clipm = m.full()
    wood_grain(pl, clipm, (cx - w / 2, top, cx + w / 2, bottom), mix(col, "#20140e", .55), n=max(5, int(w / 16)), seed=seed)
    if cap:
        cp = poly([(cx - w / 2 - 8, top + w * .14), (cx - w * .3, top - w * .02), (cx + w * .3, top - w * .02), (cx + w / 2 + 8, top + w * .14), (cx + w / 2 + 8, top + w * .24), (cx - w / 2 - 8, top + w * .24)])
        form(pl, cp, mix(col, "#ffffff", .08), light=L, shade=shade, core=.1, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink * .8, R=12)
    if snow > 0:
        sw = w / 2 + 14
        sp = spline([(cx - sw, top + w * .16), (cx - sw * .85, top - snow * .55), (cx - sw * .2, top - snow), (cx + sw * .5, top - snow * .9),
                     (cx + sw * .95, top - snow * .3), (cx + sw + 6, top + w * .18), (cx + sw * .3, top + w * .26), (cx - sw * .5, top + w * .24)], t=.85)
        form(pl, sp, "#f2f5f8", light=L, shade=PAL()["snow_shadow"], core=-.05, grad=.5, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink * .7, R=snow * .6 + 6)
    if frost > 0:
        rng = np.random.default_rng(seed + 9)
        for _ in range(int(40 * frost)):
            x, y = rng.uniform(cx - w / 2, cx + w / 2), rng.uniform(top, bottom)
            pl.add(ellipse(x, y, rng.uniform(1.5, 3.5), rng.uniform(1.5, 3.5)), "#e8f2ff", alpha=.7, clip=clipm)
    return m

def rail(pl, y, x0, x1, th, L=(.3, -.6, .5), col=None, shade=None, rim=None, rim_dir=None, snow=0.0, ink=10, seed=0, tilt=0.0):
    """a horizontal fence rail (a long plank seen side-on) with snow lying along its top"""
    P_ = PAL(); col = col or P_["fence_wood"]; shade = shade or mix(col, "#2a2240", .55)
    dy = (x1 - x0) * math.tan(math.radians(tilt))
    body = poly([(x0, y), (x1, y + dy), (x1, y + dy + th), (x0, y + th)])
    m = form(pl, body, col, light=L, shade=shade, core=.1, grad=.6, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=th * .4, flat=.3)
    wood_grain(pl, m.full(), (x0, y, x1, y + dy + th), mix(col, "#20140e", .55), n=4, seed=seed, vertical=False)
    if snow > 0:
        rng = np.random.default_rng(seed + 1); pts = []
        n = max(6, int((x1 - x0) / 90))
        for i in range(n + 1):
            u = i / n; x = x0 + (x1 - x0) * u
            pts.append((x, y + dy * u - snow * rng.uniform(.55, 1.0)))
        top = pts + [(x1, y + dy + th * .25), (x0, y + th * .25)]
        form(pl, spline(top, t=.7), "#f2f5f8", light=L, shade=P_["snow_shadow"], core=-.05, rim=rim, rim_dir=rim_dir, rim_px=5, ink=ink * .6, R=snow * .5 + 4)
    return m

def bare_branches(pl, root, ang, length, width, depth=5, col="#3a2a26", seed=0, spread=28, clip=None, alpha=1.0, snow=0.0):
    """an oak's bare branches: a recursive taper, gnarled (bends), thinning to twigs; optional snow on the tops."""
    rng = np.random.default_rng(seed)
    def br(x, y, a, Ln, w, d):
        if d == 0 or w < 1.2: return
        pts = [(x, y)]; cx, cy, ca = x, y, a
        for k in range(3):
            ca += rng.uniform(-18, 18); seg = Ln / 3
            cx += math.cos(math.radians(ca)) * seg; cy += math.sin(math.radians(ca)) * seg; pts.append((cx, cy))
        pl.stroke(pts, w, w * .62, col, alpha=alpha, clip=clip, taper=(0, .15))
        if snow and w > 4:
            pl.stroke([(px, py - w * .45) for px, py in pts], w * .45 * snow, w * .2 * snow, "#eef2f6", alpha=.85 * alpha, clip=clip, taper=(.3, .3))
        nb = 2 if d > 2 else 3
        for j in range(nb):
            t = rng.uniform(.45, 1.0); ii = min(len(pts) - 1, int(t * (len(pts) - 1)) + 0)
            bx, by = pts[ii]
            br(bx, by, ca + rng.uniform(-spread, spread) + (spread * .8 if j % 2 else -spread * .8), Ln * rng.uniform(.55, .75), w * .6, d - 1)
    br(root[0], root[1], ang, length, width, depth)

def moon(pl, x, y, r, col="#f4f1e2", shade="#c9cfdc"):
    m = form(pl, ellipse(x, y, r, r), col, light=(-.4, -.4, .8), shade=shade, core=-.6, grad=.3, ink=0)
    rng = np.random.default_rng(3); cm = m.full()
    for _ in range(6):
        a, d = rng.uniform(0, 6.28), rng.uniform(0, r * .7)
        pl.multiply(ellipse(x + math.cos(a) * d, y + math.sin(a) * d, r * rng.uniform(.1, .22), r * rng.uniform(.1, .2)), (.86, .87, .92), alpha=.8, blur=2, clip=cm)
    return m

def stars(pl, box, n=60, seed=0, col="#eef2ff"):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        r = rng.uniform(1.0, 2.6)
        pl.add(ellipse(rng.uniform(x0, x1), rng.uniform(y0, y1), r, r), col, alpha=rng.uniform(.3, .9), blur=.6)

def window_lit(pl, x, y, w, h, L=(.3, -.6, .5), lit=1.0, frame="#efe6d4", inner="#ffb85c", curtain="#f1e4c8", deep="#c86a2a",
               bars=True, ink=9, sill=True, snow=0.0, room=None, open_=0.0):
    """a house window: frame, four panes, warm room light behind (lamp glow, a curtain on each side), sill with snow.
    lit 0..1 (0 = dark night pane). room(pl, clip) may paint what is inside. Returns the glass mask."""
    fr = poly([(x - w / 2 - 18, y - h / 2 - 18), (x + w / 2 + 18, y - h / 2 - 18), (x + w / 2 + 18, y + h / 2 + 18), (x - w / 2 - 18, y + h / 2 + 18)])
    form(pl, fr, frame, light=L, shade=mix(frame, "#3a3050", .45), core=.2, ink=ink, R=10)
    gl = poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)])
    dark = "#1e2236"
    glass_top = mix(dark, mix(inner, "#fff0c8", .35), lit); glass_bot = mix(dark, deep, lit)
    m = pl.grad(gl, [(0, glass_top), (.55, mix(glass_top, glass_bot, .5)), (1, glass_bot)], (x, y - h / 2), (x, y + h / 2))
    gm = m.full()
    if room is not None: room(pl, gm)
    if lit > 0:
        pl.add(ellipse(x + w * .18, y - h * .12, w * .45, h * .4), "#fff2cc", alpha=.55 * lit, blur=w * .15, clip=gm)    # the lamp
        for sg in (-1, 1):   # curtains gathered at the sides
            cpts = [(x + sg * w / 2, y - h / 2), (x + sg * w * .3, y - h / 2), (x + sg * w * .36, y - h * .1), (x + sg * w * .28, y + h / 2), (x + sg * w / 2, y + h / 2)]
            form(pl, spline(cpts, t=.6), mix(curtain, dark, .25 * (1 - lit)), light=(-sg * .5, -.3, .6), shade=mix(curtain, deep, .5), core=.2, ink=ink * .5, R=w * .08, clip=gm)
            for k in range(3):
                xx = x + sg * w * (.34 + k * .05)
                pl.stroke([(xx, y - h / 2), (xx + sg * 4, y), (xx - sg * 2, y + h / 2)], 3, 3, mix(curtain, deep, .6), alpha=.5, clip=gm, taper=(0, 0))
    if open_ > 0:   # the near half swung outward: draw it as a lit-edge panel to the right
        ow = w / 2 * (1 - open_ * .55)
        op = poly([(x + w / 2, y - h / 2 - 10), (x + w / 2 + ow, y - h / 2 - 30 * open_), (x + w / 2 + ow, y + h / 2 + 30 * open_), (x + w / 2, y + h / 2 + 10)])
        form(pl, op, frame, light=L, shade=mix(frame, "#3a3050", .45), core=.2, ink=ink, R=10)
        ig = poly([(x + w / 2 + 14, y - h / 2 + 8), (x + w / 2 + ow - 12, y - h / 2 - 30 * open_ + 18), (x + w / 2 + ow - 12, y + h / 2 + 30 * open_ - 18), (x + w / 2 + 14, y + h / 2 - 8)])
        pl.grad(ig, [(0, "#a8bccc"), (1, "#5a6c84")], (x + w / 2, y - h / 2), (x + w / 2 + ow, y + h / 2))
    if bars:
        bw = max(6, w * .045)
        pl.flat(poly([(x - bw / 2, y - h / 2), (x + bw / 2, y - h / 2), (x + bw / 2, y + h / 2), (x - bw / 2, y + h / 2)]), frame, clip=gm)
        pl.flat(poly([(x - w / 2, y - bw / 2), (x + w / 2, y - bw / 2), (x + w / 2, y + bw / 2), (x - w / 2, y + bw / 2)]), frame, clip=gm)
        pl.ink(gl, ink * .7)
    if sill:
        sl = poly([(x - w / 2 - 34, y + h / 2 + 14), (x + w / 2 + 34, y + h / 2 + 14), (x + w / 2 + 40, y + h / 2 + 40), (x - w / 2 - 40, y + h / 2 + 40)])
        form(pl, sl, frame, light=L, shade=mix(frame, "#3a3050", .45), core=.2, ink=ink, R=8)
        if snow:
            sp = spline([(x - w / 2 - 38, y + h / 2 + 18), (x - w / 2 - 20, y + h / 2 + 14 - snow), (x, y + h / 2 + 12 - snow * .9), (x + w / 2 + 20, y + h / 2 + 14 - snow),
                         (x + w / 2 + 38, y + h / 2 + 18)], closed=True, t=.8)
            form(pl, sp, "#f2f5f8", light=L, shade="#a9bccb", core=-.1, ink=ink * .6, R=snow)
    return gm

def door(pl, x, y, w, h, L=(.3, -.6, .5), col=None, ajar=0.0, inner="#ffc070", handle_down=0.0, ink=10, rim=None, rim_dir=None):
    """the GREEN door (panelled, brass knob/handle, frame). ajar 0..1 opens a warm crack on the LEFT edge (hinges right)."""
    P_ = PAL(); col = col or P_["door_green"]; brass = P_["brass"]
    frame = poly([(x - w / 2 - 26, y - h / 2 - 26), (x + w / 2 + 26, y - h / 2 - 26), (x + w / 2 + 26, y + h / 2), (x - w / 2 - 26, y + h / 2)])
    form(pl, frame, "#efe6d4", light=L, shade="#9a8c86", core=.2, ink=ink, R=10)
    hole = poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)])
    pl.grad(hole, [(0, mix(inner, "#fff2d0", .4)), (1, mix(inner, "#7a3a1a", .45))], (x, y - h / 2), (x, y + h / 2))
    crack = ajar * w * .32
    lx = x - w / 2 + crack
    leaf = poly([(lx, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (lx, y + h / 2)])
    m = form(pl, leaf, col, light=L, shade=mix(col, "#14102a", .55), core=.18, grad=.6, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=24, flat=.4)
    cm = m.full(); lw = x + w / 2 - lx
    for (u0, v0, u1, v1) in ((.14, .07, .86, .44), (.14, .52, .86, .93)):
        pp = poly([(lx + lw * u0, y - h / 2 + h * v0), (lx + lw * u1, y - h / 2 + h * v0), (lx + lw * u1, y - h / 2 + h * v1), (lx + lw * u0, y - h / 2 + h * v1)])
        pl.multiply(pp, (.72, .74, .8), alpha=.8, clip=cm)
        pl.ink(pp, ink * .45, mix(col, "#0a0812", .6), clip=cm)
        pl.stroke([(lx + lw * u0 + 6, y - h / 2 + h * v0 + 6), (lx + lw * u1 - 6, y - h / 2 + h * v0 + 6)], 4, 4, mix(col, "#ffffff", .35), alpha=.7, clip=cm, taper=(0, 0))
    # brass lever handle on the opening side, pivot at kx, ky; handle_down 0..1 turns it 40 deg down
    kx, ky = lx + lw * .12, y + h * .04
    pl.flat(ellipse(kx, ky, w * .05, w * .075), mix(brass, "#3a2a10", .4)); pl.ink(ellipse(kx, ky, w * .05, w * .075), ink * .4)
    a = math.radians(-4 + 40 * handle_down); hl = w * .2
    hp = [(kx, ky), (kx + math.cos(a) * hl, ky + math.sin(a) * hl)]
    pl.stroke(hp, w * .05, w * .04, brass, taper=(0, .1))
    pl.stroke(hp, w * .018, w * .012, "#fff0b8", alpha=.8, taper=(.1, .3))
    form(pl, ellipse(kx, ky, w * .034, w * .034), brass, light=L, shade="#6a4a18", spec=(.5, 40), ink=ink * .4, R=6)
    if crack > 2:     # warm light spilling out of the crack
        pl.add(poly([(x - w / 2, y - h / 2), (lx, y - h / 2), (lx, y + h / 2), (x - w / 2, y + h / 2)]), "#fff0c0", alpha=.5)
    return m

def milk_bottle(pl, x, y, h, L=(.3, -.6, .5), rim=None, rim_dir=None, ink=7):
    """an EMPTY glass milk bottle standing on (x, y) = its base centre: pale blue-grey glass, a milky film at the bottom,
    a thick lip, two vertical highlights, the warm light through it."""
    w = h * .38; nk = w * .42
    pts = [(x - w / 2, y), (x - w / 2, y - h * .45), (x - nk / 2 - w * .02, y - h * .78), (x - nk / 2, y - h * .9), (x - nk / 2 - 3, y - h),
           (x + nk / 2 + 3, y - h), (x + nk / 2, y - h * .9), (x + nk / 2 + w * .02, y - h * .78), (x + w / 2, y - h * .45), (x + w / 2, y)]
    shp = spline(pts, t=.55)
    pl.multiply(ellipse(x + w * .3, y + 2, w * .9, h * .07), (.45, .42, .5), alpha=.8, blur=6)
    m = form(pl, shp, "#d8e2ea", light=L, shade="#8796ac", core=-.3, grad=.5, rim=rim, rim_dir=rim_dir, rim_px=5, ink=0, R=w * .4, alpha=.82)
    cm = m.full()
    pl.flat(ellipse(x, y - h * .05, w * .5, h * .06), "#f4f4f0", alpha=.85, clip=cm)     # the milk film left at the bottom
    pl.add(poly([(x - w * .32, y - h * .08), (x - w * .22, y - h * .08), (x - w * .2, y - h * .5), (x - w * .3, y - h * .5)]), "#ffffff", alpha=.75, clip=cm)
    pl.add(poly([(x + w * .22, y - h * .1), (x + w * .28, y - h * .1), (x + w * .29, y - h * .4), (x + w * .23, y - h * .4)]), "#ffffff", alpha=.45, clip=cm)
    form(pl, ellipse(x, y - h, nk / 2 + 5, h * .035), "#e8eef2", light=L, shade="#9aa8bc", ink=ink * .7, R=4)
    pl.ink(shp, ink, mix(INK, "#5a6a8a", .3))
    return m

def leaf(pl, x, y, s, ang, col="#c0602a", vein="#6a2a12", L=(.3, -.6, .5), rim=None, rim_dir=None, kind=0, ink=4, curl=0.0):
    """a leaf, s = length px, ang deg: kind 0 an oak leaf (three round lobes a side, a stem), kind 1 a pointed almond leaf with a
    stem; curl 0..1 narrows it (seen turning). Rust / gold / brown."""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    wk = 1 - .6 * curl
    if kind == 0:
        top = [(-.42, 0), (-.34, -.12), (-.22, -.2), (-.14, -.12), (-.02, -.26), (.08, -.15), (.2, -.27), (.32, -.12), (.46, -.05), (.5, 0)]
        pts = [R(u * s, v * s * wk) for u, v in top] + [R(u * s, -v * s * wk * .92) for u, v in top[::-1][1:-1]]
        shp = spline(pts, t=.9)
    else:
        pts = [R(-.42 * s, 0), R(-.2 * s, -.2 * s * wk), R(.15 * s, -.17 * s * wk), R(.5 * s, 0), R(.15 * s, .17 * s * wk), R(-.2 * s, .2 * s * wk)]
        shp = spline(pts, t=.85)
    m = form(pl, shp, col, light=L, shade=mix(col, "#3a1a30", .5), core=.0, grad=.6, rim=rim, rim_dir=rim_dir, rim_px=max(2, s * .06), ink=ink, R=s * .1)
    pl.stroke([R(-.56 * s, 0), R(.4 * s, 0)], max(1.5, s * .045), 1.0, vein, alpha=.85)
    for k in (-.2, .05):    # two side veins
        pl.stroke([R(k * s, 0), R((k + .14) * s, -.12 * s * wk)], max(1.0, s * .025), .8, vein, alpha=.5, clip=m.full())
        pl.stroke([R(k * s, 0), R((k + .14) * s, .12 * s * wk)], max(1.0, s * .025), .8, vein, alpha=.5, clip=m.full())
    return m

def leaf_litter(pl, box, col0="#9a6a32", n=260, seed=0, L=(.3, -.6, .5), size=(20, 40), persp=None):
    """dense leaf litter on a lawn: soft colour clusters (not individual pills) plus a few readable leaves on top"""
    x0, y0, x1, y1 = box; rng = np.random.default_rng(seed)
    for _ in range(n):
        y = rng.uniform(y0, y1); k = 1.0 if persp is None else .35 + 1.3 * (y - y0) / (y1 - y0)
        x = rng.uniform(x0, x1)
        pl.flat(ellipse(x, y, rng.uniform(10, 26) * k, rng.uniform(4, 9) * k, rng.uniform(-20, 20)), LEAF_COLS[rng.integers(6)], alpha=rng.uniform(.35, .7), blur=1.5)
    for _ in range(n // 6):
        y = rng.uniform(y0, y1); k = 1.0 if persp is None else .35 + 1.3 * (y - y0) / (y1 - y0)
        leaf(pl, rng.uniform(x0, x1), y, rng.uniform(*size) * k, rng.uniform(0, 360), col=LEAF_COLS[rng.integers(6)], L=L, kind=int(rng.random() < .5),
             ink=max(1.2, 2.2 * k), curl=rng.uniform(.2, .6))

LEAF_COLS = ["#c0602a", "#d8902e", "#a8402a", "#8a5a2a", "#e0a63a", "#b5502a"]

def leaf_pile(pl, cx, cy, w, h, n=40, seed=0, L=(.3, -.6, .5), rim=None, rim_dir=None, size=(22, 40), ink=3):
    rng = np.random.default_rng(seed)
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi); r = math.sqrt(rng.random())
        x, y = cx + math.cos(a) * r * w / 2, cy + math.sin(a) * r * h / 2
        leaf(pl, x, y, rng.uniform(*size), rng.uniform(0, 360), col=LEAF_COLS[rng.integers(len(LEAF_COLS))], L=L, rim=rim, rim_dir=rim_dir,
             kind=int(rng.random() < .5), ink=ink, curl=rng.uniform(0, .45))

def snow_cap(pl, cx, base_y, w, h, tilt=0.0, L=(.3, -.6, .5), rim=None, rim_dir=None, ink=7, seed=0):
    """a snow cap sitting on a round head: base width w, height h above base_y, tilted by `tilt` deg about its base centre;
    a lumpy rounded top, a blue shadow side, a few crystals."""
    rng = np.random.default_rng(seed)
    hh = max(h, 6)
    pts = [(-w / 2, 4), (-w * .48, -hh * .35), (-w * .3, -hh * .8), (-w * .02, -hh), (w * .28, -hh * .86), (w * .46, -hh * .4), (w / 2, 4), (w * .2, hh * .16), (-w * .25, hh * .14)]
    if h > 50:   # a tall cap: narrower top, a lean
        pts = [(-w / 2, 4), (-w * .44, -hh * .3), (-w * .3, -hh * .65), (-w * .12, -hh * .95), (w * .1, -hh), (w * .3, -hh * .7), (w * .44, -hh * .3), (w / 2, 4), (w * .2, hh * .12), (-w * .25, hh * .1)]
    t = math.radians(tilt); c_, s_ = math.cos(t), math.sin(t)
    P2 = [(cx + u * c_ - v * s_, base_y + u * s_ + v * c_) for u, v in pts]
    m = form(pl, spline(P2, t=.85), "#f4f7fa", light=L, shade="#a9bccb", core=-.1, grad=.55, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=min(w, hh) * .45)
    cm = m.full()
    for _ in range(int(w * h / 500) + 3):
        u, v = rng.uniform(-w * .4, w * .4), rng.uniform(-hh * .9, 0)
        pl.add(ellipse(cx + u * c_ - v * s_, base_y + u * s_ + v * c_, 1.8, 1.8), "#ffffff", alpha=.9, clip=cm)
    return m

def feeder(pl, x, y, s, L=(.3, -.6, .5), rim=None, rim_dir=None, ink=8, seeds=True, snow=0.0, hook=True):
    """a small wooden seed feeder hanging from a hook at (x, y): a pitched roof, a seed tray with a lip, two posts, seeds."""
    wood = "#b07a48"; dark = "#6a4428"
    if hook:
        pl.stroke([(x, y - s * .35), (x, y - s * .05)], s * .025, s * .025, "#5a5a62", taper=(0, 0))
        pl.ink(spline([(x - s * .05, y - s * .34), (x, y - s * .4), (x + s * .05, y - s * .34)], closed=False), s * .02, "#5a5a62")
    roof_t = y; roof = poly([(x, roof_t), (x + s * .62, roof_t + s * .32), (x + s * .54, roof_t + s * .38), (x, roof_t + s * .1), (x - s * .54, roof_t + s * .38), (x - s * .62, roof_t + s * .32)])
    for sg in (-1, 1):
        pl.flat(poly([(x + sg * s * .4, roof_t + s * .3), (x + sg * s * .36, roof_t + s * .3), (x + sg * s * .36, roof_t + s * .82), (x + sg * s * .4, roof_t + s * .82)]), dark)
        pl.ink(poly([(x + sg * s * .4, roof_t + s * .3), (x + sg * s * .36, roof_t + s * .3), (x + sg * s * .36, roof_t + s * .82), (x + sg * s * .4, roof_t + s * .82)]), ink * .4)
    back = poly([(x - s * .38, roof_t + s * .3), (x + s * .38, roof_t + s * .3), (x + s * .38, roof_t + s * .78), (x - s * .38, roof_t + s * .78)])
    pl.multiply(back, (.55, .5, .55), alpha=0)   # (open sides: nothing behind)
    if seeds:   # the heap of seeds in the tray
        hp = spline([(x - s * .44, roof_t + s * .84), (x - s * .3, roof_t + s * .7), (x, roof_t + s * .64), (x + s * .3, roof_t + s * .7), (x + s * .44, roof_t + s * .84)], closed=True, t=.8)
        m = form(pl, hp, "#c8a05a", light=L, shade="#6a5030", core=.0, ink=ink * .5, R=s * .08)
        rng = np.random.default_rng(int(x + y)); cm = m.full()
        for _ in range(int(s * .9)):
            sx, sy = rng.uniform(x - s * .42, x + s * .42), rng.uniform(roof_t + s * .64, roof_t + s * .84)
            pl.flat(ellipse(sx, sy, s * .018, s * .011, rng.uniform(0, 180)), ["#2a2420", "#f0e0b8", "#8a6a3a"][rng.integers(3)], clip=cm)
    tray = poly([(x - s * .5, roof_t + s * .8), (x + s * .5, roof_t + s * .8), (x + s * .46, roof_t + s * .94), (x - s * .46, roof_t + s * .94)])
    tm = form(pl, tray, wood, light=L, shade=dark, core=.15, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=8)
    wood_grain(pl, tm.full(), (x - s * .5, roof_t + s * .8, x + s * .5, roof_t + s * .94), dark, n=3, seed=2, vertical=False)
    rm = form(pl, roof, mix(wood, "#7a3a2a", .35), light=L, shade=mix(dark, "#2a1a30", .4), core=.15, grad=.6, rim=rim, rim_dir=rim_dir, rim_px=5, ink=ink, R=10)
    if snow:
        sp = spline([(x - s * .6, roof_t + s * .3), (x - s * .3, roof_t + s * .14 - snow * .6), (x, roof_t - snow * .8), (x + s * .3, roof_t + s * .14 - snow * .6), (x + s * .6, roof_t + s * .3), (x, roof_t + s * .1)], t=.8)
        form(pl, sp, "#f4f7fa", light=L, shade="#a9bccb", core=-.1, ink=ink * .6, R=snow)
    return rm

def flakes(c, f, n=80, seed=0, size=(2.0, 5.0), speed=(1.6, 3.2), drift=.6, alpha=.85, box=(0, 0, W, H), col=(1, 1, 1), blur=.6, wind=0.0):
    """falling snow drawn live per frame (a layer: far = small/slow, near = big/fast/soft)."""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    pt = skia.Paint(AntiAlias=True)
    if blur: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(*size); sp = rng.uniform(*speed)
        ph = rng.uniform(0, 6.28); wob = rng.uniform(6, 22)
        y = y0 + (py - y0 + sp * f) % (y1 - y0)
        x = x0 + (px - x0 + wind * sp * f + wob * math.sin(f / 31.0 * (1 + drift * .3) + ph)) % (x1 - x0)
        pt.setColor(skia.Color4f(col[0], col[1], col[2], alpha * rng.uniform(.55, 1.0)))
        c.drawCircle(x, y, r, pt)


def weeds(pl, box, n=30, seed=0, col="#6a5a3a", L=(.3, -.6, .5), h=(40, 110), snow=True):
    """dead grass stalks and seed heads poking through the snow (detail for empty snow foregrounds)"""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); k = .5 + (y - y0) / max(1, y1 - y0)
        hh = rng.uniform(*h) * k; lean = rng.uniform(-.4, .4)
        pts = [(x, y), (x + lean * hh * .3, y - hh * .5), (x + lean * hh, y - hh)]
        pl.stroke(pts, 4 * k, 1.2 * k, col, alpha=.9, taper=(0, .8))
        if rng.random() < .4:
            pl.flat(ellipse(pts[-1][0], pts[-1][1], 4 * k, 9 * k, lean * 40), mix(col, "#2a2018", .4))
        if snow:
            pl.add(ellipse(x, y - 2, 10 * k, 4 * k), "#ffffff", alpha=.6, blur=2)
