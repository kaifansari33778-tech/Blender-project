"""cast_B.py - Artist B's cast and sets for two_frogs shots 12-21 and 25-29 (the pit floor and wall, the escape).

Every frog is Artist A's frogs_cast.Frog (imported READ ONLY; B only poses it, views it and lights it), so the frogs match
across the video. B owns the pit floor, mud, the wall close-ups, the wet print and drip, the sun crossing, the oak leaf of 16
(C has none yet) and the slit pupils of 25 (a subclass that only adds a 'slit' face key).
Method (crab_pulls / genius_habits B): every drawing of a shot is painted once with depthlight Planes, finished with the
shot-18 light pass and ONE fixed grade per shot (measured on the shot's first job), kept in build/cache_B/. Per frame a shot
only places kept images. No grain anywhere."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_B"); os.makedirs(CACHE, exist_ok=True)
INK = (0.20, 0.15, 0.17)            # warm ink (crab lesson: lands near the reference line after the grade)
FONT_CAP = "ARLRDBD.TTF"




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
_SRC = [os.path.join(HERE, n) for n in ("cast_B.py", "frogs_cast.py")] + [os.path.join(KIT, "depthlight.py")]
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
    img0 = D.compose(layers)
    img = light_pass(img0, L, occl)
    pm = L.get("protect")
    if pm is not None:
        # hero frogs stay OPAQUE: the sun glow, rays, haze and bloom are atmosphere BEHIND them; on the frog keep only the
        # paint (its own rim light is in the paint) through the same vignette and tone
        plain = D.tone(D.vignette(img0, k=L.get("vig", .18), col=L.get("vig_col", (.12, .07, .12))), black=.03, contrast=1.05, sat=L.get("sat", .97))
        p = np.clip(pm, 0, 1)[..., None] * L.get("protect_k", .9)
        img = img * (1 - p) + plain * p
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

# ====================================================================== Artist A's frogs (read only) + B's small subclass
def A():
    import frogs_cast
    return frogs_cast

_FROGB = None
def FrogB():
    """A's Frog with one extra face key: 'slit' 0..1 narrows the horizontal pupil (25, the lock-in). Built from A's own
    _eyes source at import time, so any change A makes to the eyes comes through."""
    global _FROGB
    if _FROGB is not None: return _FROGB
    Am = A()
    try:
        src = inspect.getsource(Am.Frog._eyes)
    except OSError:          # frogs_cast.py was edited after this process imported it: reload, then read the new source
        import importlib, linecache; linecache.checkcache(); Am = importlib.reload(Am)
        src = inspect.getsource(Am.Frog._eyes)
    src = __import__("textwrap").dedent(src)
    old = 'if Pp["pupil"] == "h": pa, pb = ns / .5, nu / .2'
    if old in src:
        src = src.replace(old, 'if Pp["pupil"] == "h": pa, pb = ns / .5, nu / (.2 * (1 - .8 * f.get("slit", 0.0)))')
        g = dict(Am.__dict__); ns_ = {}
        exec(src, g, ns_)
        _FROGB = type("FrogB", (Am.Frog,), {"_eyes": ns_["_eyes"]})
    else:
        _FROGB = Am.Frog
    return _FROGB


def back_light(cam, up=.55, side=-.45, back=1.0):
    """world direction TO a low sun BEHIND the subject (the west rim): along the view, up, and to screen left (side < 0)"""
    return tuple(unit(cam.fwd * back + cam.u * up + cam.r * side))


CEL = [True]          # two_frogs v3: every frog in the cel house look
def frog(pl, kind, pose="sit", face="calm", at=(540, 960), ppu=120.0, yaw=0.0, pitch=0.0, anchor=(0, 1.4, .3), roll=0.0,
         head=(0, 0, 0), sac=0.0, sac_empty=False, joints=None, mud=0.0, M=None, up=.55, side=-.45, back=1.0, fill=(0, .25, 1.0),
         fill_k=.75, rim=None, rim_k=1.0, glow=None, tint=None, sat=1.0, ink=None, seed=0, **face_kw):
    """paint one of A's frogs into Plane pl. yaw: 0 = its face to us, +90 = profile facing screen LEFT, -90 = facing RIGHT;
    pitch + = seen from above. The model point `anchor` lands on screen `at` at ppu px per unit. Returns (info, cam, frog)."""
    Am = A()
    fr = FrogB()(kind, pose=pose, head=head, face=Am.FACE(face, **face_kw), sac=sac, sac_empty=sac_empty, joints=joints, mud=mud, seed=seed)
    sc = float(fr.P.get("scale", 1.0))
    if M is None: M = ((0, 0, 0), np.eye(3), sc)
    else: M = (M[0], M[1], M[2] * sc)
    anc = np.asarray(M[0], float) + np.asarray(M[1], float) @ (np.asarray(anchor, float) * M[2])
    cam = Am.frog_cam(yaw, pitch, at[0], at[1], ppu, anchor=tuple(anc), roll=roll)
    if CEL[0]:        # v3 house look (A's lookdev): the key light camera-relative from front, above and screen left; gold rim, no tint
        Lw = tuple(unit(cam.r * -.35 + cam.u * .5 - cam.fwd * .8))
        fill_k = .5; rim = rim if rim not in (None, "#ffd27a", "#ffd890", "#ffe0a0", "#fff0b0", "#ffb070", "#fff0c0") else "#ffc878"
        rim_k = max(rim_k, 1.4); glow = ("#ffd8a0", .15); tint = tint if (tint and tint[1] > .6) else None; sat = 1.0
    else:
        Lw = back_light(cam, up, side, back)
    info = fr.paint(pl, cam, M, Lw=Lw, fill=fill, fill_k=fill_k, rim=rim, rim_k=rim_k, glow=glow, tint=tint, sat=sat, ink=ink)
    if info is not None: info["M"] = M
    return info, cam, fr


def sink(pl, fr, cam, M, h, line="#2e2a26", sheen="#f2d6a0", ring=1.0):
    """cut a painted frog below the mud surface at model height h (frog frame units): what is under the mud goes, the cut gets
    a dark wet mud lip and a thin sky sheen. Works from any camera (the cut follows the body's own surface)."""
    R = fr.render(cam, M)
    if R is None: return
    hit = R["hit"]; ly = R["loc"][..., 1]
    above = (hit & (ly >= h)).astype(np.uint8)
    rw = max(3, int(getattr(fr, "hpx", 60) * .07))
    near = cv2.dilate(above, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rw + 1, 2 * rw + 1)))
    below = (hit & (ly < h)).astype(np.uint8)
    below = cv2.dilate(below, np.ones((5, 5), np.uint8)) * (1 - above) | (1 - near)
    keep = 1 - cv2.GaussianBlur(np.clip(below, 0, 1).astype(np.float32), (0, 0), 1.0)
    full = np.ones((H, W), np.float32)
    x0, y0 = R["x0"], R["y0"]; h_, w_ = keep.shape
    fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x0 + w_), min(H, y0 + h_)
    full[fy0:fy1, fx0:fx1] = keep[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0]
    before = pl.a.copy()
    pl.a *= full; pl.rgb *= full[..., None]
    # the mud lip: a band just above the cut, inside what is left
    cutm = np.clip(before - pl.a, 0, 1)
    lip = cv2.GaussianBlur(cv2.dilate(cutm, np.ones((9, 9), np.uint8)), (0, 0), 2) * pl.a
    pl.rgb = pl.rgb * (1 - lip[..., None] * .75 * ring) + np.array(D.C(line), np.float32) * (lip * .75 * ring)[..., None] * pl.a[..., None]
    up = np.roll(lip, -6, axis=0) * pl.a * (1 - lip)
    pl.rgb = pl.rgb + (np.array(D.C(sheen), np.float32) * pl.a[..., None] - pl.rgb) * (up * .35 * ring)[..., None]
    return full


def alpha_box(pl, thr=.05):
    ys, xs = np.nonzero(pl.a > thr)
    if not len(xs): return None
    return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


# ====================================================================== textures
def fbm(h, w, seed=0, cells=(6, 12, 24, 48), amps=(1, .55, .3, .16)):
    r = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); tot = 0
    for c, a in zip(cells, amps):
        cw = max(2, int(c * w / 1080)); ch = max(2, int(c * h / 1080))
        g = r.random((ch, cw)).astype(np.float32)
        acc += cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC) * a; tot += a
    acc /= tot
    return (acc - acc.min()) / (acc.max() - acc.min() + 1e-6)

def rampc(t, stops):
    return D.ramp(np.clip(t, 0, 1).astype(np.float32), stops)

def paint_arr(pl, rgb, a):
    """composite a full-frame straight rgb with alpha a into Plane pl"""
    a = np.clip(a, 0, 1).astype(np.float32)[..., None]
    pl.rgb[:] = rgb * a + pl.rgb * (1 - a); pl.a[:] = a[..., 0] + pl.a * (1 - a[..., 0])

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


# ====================================================================== the pit, painted per shot
# Palette (shared with the shot list's moods): wall = wet ochre and umber earth in strata, darker and cooler with depth,
# roots and pebbles; floor = blue-grey/umber mud with puddles that mirror the gold sky; rim = moss and grass lips against
# a low gold sky (sun in the WEST = screen left in the low shots).
WALL = [(0, "#c49660"), (.3, "#9a7650"), (.7, "#6e6050"), (1, "#56605e")]
WALL_WARM = [(0, "#d6a060"), (.3, "#a8743e"), (.65, "#6a4c34"), (1, "#3a3430")]
MUD = [(0, "#98a0a0"), (.45, "#6c767c"), (1, "#545c64")]


def sky(pl, shape_a, top="#f6d48a", mid="#f4b860", low="#e89a58", y0=0, y1=600, clouds=True, seed=1, sun=None):
    """the sky in the pit's opening: gold gradient, soft clouds lit from the low sun (sun=(x, y) for their lit side)"""
    t = (YY - y0) / max(1, (y1 - y0))
    rgb = rampc(t, [(0, top), (.6, mid), (1, low)])
    paint_arr(pl, rgb, shape_a)
    if clouds:
        r = np.random.default_rng(seed); cp = Plane()
        for i in range(6):
            cx = r.uniform(-100, 1180); cy = y0 + (y1 - y0) * r.uniform(.15, .75); w_ = r.uniform(260, 520)
            D.cloud(cp, cx, cy, w_, w_ * .28, "#f2c890", "#fff0c8", "#d89a78", seed=seed * 10 + i, light=(0, 1, .5), soft=5, alpha=.55)
        a = cp.a * shape_a; pl.rgb[:] = cp.straight() * a[..., None] + pl.rgb * (1 - a[..., None])


def earth(pl, a_mask, v, x_u=None, stops=WALL, seed=3, strata=9, roots=10, stones=60, wet=.5, moss_top=0.0, scale=1.0, dark_k=1.0):
    """the pit's wall: v (full-frame array 0 at the rim .. 1 at the foot) sets the colour ramp and the strata; x_u (0..1 across)
    places roots and stones. a_mask: where the wall is."""
    h, w = H, W
    n1 = fbm(h, w, seed, (8, 18, 40, 90)); n2 = fbm(h, w, seed + 7, (3, 6, 12, 30))
    vv = np.clip(v, 0, 1)
    rgb = rampc(vv + (n2 - .5) * .18, stops)
    # strata: bands of slightly different earth along v, warped
    sv = vv * strata + (n2 - .5) * .9
    band = np.sin(sv * math.pi * 2) * .5 + .5
    rgb = rgb * (1 + (band[..., None] - .5) * .16 * dark_k)
    # mottling and grit
    rgb = rgb * (.86 + .28 * n1[..., None])
    # wet streaks running down (vertical in x_u)
    if x_u is not None and wet:
        streak = fbm(h, w, seed + 11, (60, 120, 200, 300))
        sk = cv2.resize(streak[:1, :], (w, h)) if False else np.sin(x_u * 70 + n2 * 4) * .5 + .5
        rgb = rgb * (1 - .12 * wet * D.smoothstep(.75, 1, sk)[..., None]) + .05 * wet * D.smoothstep(.93, 1, sk)[..., None]
    # moss along the top
    if moss_top:
        m = D.smoothstep(moss_top, 0, vv + (n1 - .5) * .08)
        rgb = rgb * (1 - m[..., None]) + rampc(n1, [(0, "#3e5a2a"), (1, "#6e8a3a")]) * m[..., None]
    paint_arr(pl, rgb, a_mask)
    r = np.random.default_rng(seed)
    # stones: small lit pebbles in the strata
    if x_u is not None:
        ys, xs = np.nonzero((a_mask > .5)[::8, ::8]); ys = ys * 8; xs = xs * 8
        if len(xs):
            for i in r.choice(len(xs), min(stones, len(xs)), replace=False):
                x, y = float(xs[i]), float(ys[i]); dv = float(vv[int(y), int(x)])
                rr = r.uniform(5, 15) * scale * (1.4 - .8 * dv)
                base = rgb[int(y), int(x)]
                col = tuple(np.clip(base * r.uniform(.75, 1.15) + np.array([.03, .03, .02]), 0, 1))
                form(pl, ellipse(x, y, rr * 1.3, rr * .8, r.uniform(-30, 30)), col, light=(-.4, -.7, .6), ink=max(1.0, rr * .12),
                     ink_col=tuple(np.clip(base * .35, 0, 1)), ao=.7, ao_r=rr * .6, grad=.5, core=.1)
    return rgb


def roots(pl, pts_list, w=8, col="#5a3e2a", seed=0, light_col="#c89a60"):
    """hanging roots: tapered strokes with a lit edge, each from a point on the wall downward and wandering"""
    r = np.random.default_rng(seed)
    for (x, y, ln) in pts_list:
        pts = [(x, y)]; ang = math.pi / 2 + r.uniform(-.4, .4)
        for k in range(5):
            ang += r.uniform(-.35, .35); x += math.cos(ang) * ln / 5; y += math.sin(ang) * ln / 5; pts.append((x, y))
        ww = w * r.uniform(.6, 1.3)
        pl.stroke(pts, ww, ww * .15, col=(.17, .12, .1), taper=(.05, .8))
        pl.stroke([(p[0] - ww * .2, p[1]) for p in pts], ww * .55, ww * .08, col=mix(col, light_col, .4), taper=(.05, .8))
        if r.random() < .6:     # a side rootlet
            j = r.integers(1, 4); bx, by = pts[j]; a2 = ang + r.choice([-1, 1]) * r.uniform(.6, 1.1)
            q = [(bx, by), (bx + math.cos(a2) * ln * .25, by + math.sin(a2) * ln * .25 + 10), (bx + math.cos(a2) * ln * .4, by + math.sin(a2) * ln * .4 + 30)]
            pl.stroke(q, ww * .45, 1, col=(.2, .14, .11), taper=(.05, .8))


def grass_lip(pl, ys_fn, x0=-40, x1=1120, n=260, h=(18, 60), seed=0, col="#25301e", rimc="#ffd890", sun_x=None, lean=0.0, k=1.0):
    """back-lit grass and moss tufts standing on the rim line y = ys_fn(x): dark blades with a gold rim on the sun side"""
    r = np.random.default_rng(seed)
    for i in range(n):
        x = r.uniform(x0, x1); y = ys_fn(x) + r.uniform(-4, 6); hh = r.uniform(*h) * k
        a = math.radians(-90 + r.uniform(-28, 28) + lean)
        tip = (x + math.cos(a) * hh, y + math.sin(a) * hh); mid = (x + math.cos(a) * hh * .5 + r.uniform(-4, 4), y + math.sin(a) * hh * .5)
        wd = r.uniform(3, 7) * k
        pl.stroke([(x, y + 4), mid, tip], wd, .6, col=col, taper=(.0, .9))
        if sun_x is not None:
            d = 1.0 if x > sun_x else -1.0
            pl.stroke([(x - d * wd * .25, y + 2), (mid[0] - d * wd * .25, mid[1]), tip], wd * .4, .4, col=mix(col, rimc, .75), alpha=.8, taper=(.1, .9))


def mud(pl, a_mask, horizon, seed=5, stops=MUD, sky_cols=("#ffe2a4", "#e2a86a"), puddles=(), persp=1.0, wet=1.0, top_down=False):
    """the mud floor below `horizon`: blue-grey/umber, darker near, wet sheen mirroring the sky toward the horizon, ripples,
    pebbles, a few dead leaves; puddles = [(cx, cy, rx, ry)] mirror the gold sky."""
    n1 = fbm(H, W, seed, (6, 14, 30, 70)); n2 = fbm(H, W, seed + 3, (2, 4, 9, 20))
    if top_down:
        t = n2 * .6 + .2
    else:
        t = np.clip((YY - horizon) / max(1, H - horizon), 0, 1) ** .7
    rgb = rampc(t + (n2 - .5) * .25, stops) * (.85 + .3 * n1[..., None])
    # sheen: brighter, warmer toward the horizon (the sky in the wet surface)
    if not top_down:
        sh = np.exp(-((YY - horizon) / 160) ** 2) * wet
        rgb = rgb + (np.array(D.C(sky_cols[1]), np.float32) - rgb) * (sh * .45)[..., None]
    # wet patches mirroring the gold sky, broken ripples
    wetp = D.smoothstep(.55, .75, fbm(H, W, seed + 8, (3, 7, 14, 30)))
    rgb = rgb + (np.array(D.C(sky_cols[1]), np.float32) - rgb) * (wetp * .28 * wet)[..., None]
    rip = np.sin((YY * (1.0 if top_down else (1 + 2.2 * (1 - t))) * .055 + n2 * 18)) * .5 + .5
    rgb = rgb + (D.smoothstep(.95, 1, rip) * D.smoothstep(.45, .7, n1) * .07 * wet)[..., None]
    paint_arr(pl, rgb, a_mask)
    if not top_down and horizon < H - 200:
        # the near mud has form: a cool damp sheen in long low swells, twigs and root ends half sunk, sunk stones
        rd = np.random.default_rng(seed + 31)
        for i in range(5):
            y = rd.uniform(max(horizon + 300, H * .7), H - 40); x = rd.uniform(0, W)
            pl.add(ellipse(x, y, rd.uniform(220, 420), rd.uniform(26, 50)), "#a8c0d0", alpha=.26, blur=30, clip=a_mask)
            pl.multiply(ellipse(x + 30, y + 60, rd.uniform(220, 380), rd.uniform(30, 50)), (.82, .8, .8), alpha=.8, blur=36)
        for i in range(6):
            y = rd.uniform(max(horizon + 260, H * .66), H - 30); x = rd.uniform(-40, W + 40); ln = rd.uniform(120, 260); a_ = rd.uniform(-.4, .4)
            pts = [(x + math.cos(a_) * ln * t, y + math.sin(a_) * ln * t + 14 * math.sin(t * 4 + i)) for t in np.linspace(0, 1, 5)]
            pl.stroke(pts, rd.uniform(8, 14), 3, col="#3e3228", taper=(0, .8))
            pl.stroke([(px, py - 4) for px, py in pts[:4]], 2.5, 1, col="#e8b070", alpha=.45, taper=(0, .8))
        pebbles(pl, (0, max(horizon + 200, int(H * .68)), W, H - 20), 14, seed=seed + 9, size=(10, 26))
        # bounce: the low sun off the wet floor behind the camera lifts the near mud (cool, so the pit stays a pit)
        pl.add(ellipse(W * .5, H + 60, W * .85, 420), "#9aaab8", alpha=.3, blur=150, clip=a_mask)
    rp = np.random.default_rng(seed + 77)
    for (cx, cy, rx, ry) in puddles:
        # a wet hollow: a soft darker, cooler dip in the mud (no outline) with thin broken streaks of the sky across it
        pl.multiply(ellipse(cx, cy, rx * 1.1, ry * 1.2), (.8, .84, .9), alpha=.8, blur=max(6, ry * .5))
        for i in range(int(4 + rx / 40)):
            yy = cy + rp.uniform(-.7, .7) * ry; half = rx * math.sqrt(max(0, 1 - ((yy - cy) / ry) ** 2))
            x0 = cx + rp.uniform(-1, .4) * half; ln = rp.uniform(.15, .45) * half * 2
            pl.stroke([(x0, yy), (x0 + ln * .5, yy + rp.uniform(-1, 1)), (x0 + ln, yy)], max(1.5, ry * .06), 1,
                      col=sky_cols[0] if rp.random() < .5 else sky_cols[1], alpha=rp.uniform(.18, .32), taper=(.4, .4))


def pebbles(pl, box, n, seed=0, size=(6, 18), cols=("#8a8478", "#5e5c58"), light=(-.4, -.7, .6), yscale=.6):
    r = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        k = (y - y0) / max(1, (y1 - y0)); rr = r.uniform(*size) * (.6 + .8 * k)
        form(pl, ellipse(x, y, rr, rr * yscale, r.uniform(-20, 20)), mix(cols[0], cols[1], r.random()), light=light,
             ink=max(1.5, rr * .14), ink_col=(.17, .13, .12), ao=.6, ao_r=rr * .7, grad=.6, spec=(.25, 30))


def dead_leaf(pl, x, y, s, ang, col="#a8743a", vein="#6a4420", light=(-.4, -.6, .6), curl=0.0, ink=3):
    """a small oak leaf lying on the mud (lobed outline, midrib, two veins)"""
    pts = []
    for i in range(28):
        t = i / 28 * 2 * math.pi
        rr = 1 + .18 * math.cos(t * 7) ** 2 * (abs(math.sin(t)) > .2)
        px, py = math.cos(t) * .42 * rr, math.sin(t) * 1.0
        pts.append((px, py))
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P_ = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s * (1 - curl * .3)) for px, py in pts]
    form(pl, P_, col, light=light, ink=ink, ink_col=(.2, .13, .08), grad=.5, core=.15, ao=.5, ao_r=s * .3)
    tip = (x - sa * s * -1.0, y + ca * s * -1.0); base = (x + sa * s * -1.0 * -1.2, y - ca * s * -1.0 * -1.2)
    pl.stroke([(x + sa * s * .95, y - ca * s * .95), (x, y), (x - sa * s * 1.25, y + ca * s * 1.25)], max(1.5, s * .05), max(1, s * .03), col=vein, taper=(.1, .1))


def wet_print(pl, cx, cy, s, ang=0.0, alpha=.85, seed=0):
    """the wet frog-shaped print on the wall (G11): a dark starfish of soaked earth with a shiny edge and runs below"""
    r = np.random.default_rng(seed)
    shapes = [ellipse(cx, cy, s * .55, s * .42, ang)]
    for (dx, dy, ln, a) in ((-.5, -.25, 1.0, -140), (.5, -.25, 1.0, -40), (-.45, .3, 1.25, 150), (.45, .3, 1.25, 30)):
        a = math.radians(a + ang); bx, by = cx + dx * s * .6, cy + dy * s * .6
        ex, ey = bx + math.cos(a) * s * ln * .75, by + math.sin(a) * s * ln * .75
        shapes.append(D.taper_poly([(bx, by), ((bx + ex) / 2, (by + ey) / 2), (ex, ey)], s * .2, s * .08, (0, .1)))
        for k in range(4):   # toe dabs
            ta = a + math.radians(-36 + 24 * k)
            shapes.append(ellipse(ex + math.cos(ta) * s * .16, ey + math.sin(ta) * s * .16, s * .055, s * .055))
    shapes.append(ellipse(cx, cy - s * .5, s * .38, s * .3, ang))      # the head
    shp = D.path_union(*shapes)
    # soaked earth: a soft darker-mud STAIN in the splat shape (wide blurred edge, no rim, no body), a faint wet sheen
    pl.multiply(shp, (.74, .68, .64), alpha=alpha, blur=max(8, s * .06))
    pl.multiply(ellipse(cx, cy - s * .1, s * .5, s * .5), (.92, .88, .85), alpha=alpha, blur=s * .2)
    pl.add(ellipse(cx - s * .15, cy - s * .2, s * .35, s * .12, -25), "#fff0c8", alpha=.16 * alpha, blur=12)
    for k in range(5):      # runs below
        x = cx + r.uniform(-.5, .5) * s; y = cy + s * r.uniform(.2, .6); ln = r.uniform(.4, 1.1) * s
        pl.multiply(D.taper_poly([(x, y), (x + r.uniform(-4, 4), y + ln * .5), (x, y + ln)], s * .06, s * .025, (0, .5)), (.86, .8, .76), alpha=alpha * .7, blur=3)


def sigh_bubble(c, x, y, r, a=1.0):
    """a mud bubble (screen-drawn, live): dark rim, a sky highlight"""
    if r <= .5: return
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.42, .42, .40, .85 * a)); c.drawCircle(x, y, r, p)
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, r * .12), Color=skia.Color4f(.18, .15, .14, a)); c.drawCircle(x, y, r, p)
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .92, .7, .8 * a)); c.drawCircle(x - r * .35, y - r * .4, r * .22, p)


def fg_mounds(pl, items, col="#4e4a44", rimc="#f0c080", light=(-.4, -.7, .5), seed=0):
    """near mud clods and lumps (blurred in compose as the lens foreground): items [(cx, cy, rx, ry)]"""
    r = np.random.default_rng(seed)
    for (cx, cy, rx, ry) in items:
        pts = [(cx + math.cos(t) * rx * (1 + .12 * r.standard_normal()), cy + math.sin(t) * ry * (1 + .1 * r.standard_normal()))
               for t in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
        form(pl, pts, col, light=light, rim=rimc, rim_k=.8, rim_dir=(-.5, -1, 0), rim_px=14, ink=0, grad=.7, bounce="#6a7a8a")
