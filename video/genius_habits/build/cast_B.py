"""cast_B.py - Artist B's cast and sets for genius_habits shots 14-27 and 42.

Owns: the tawny owl (any view, head turn / nod / roll, wings folded / half / open), the clone endings and the teal-hoodie
skeleton, the time card, the apartment block, the head-room, the mess heaps, the night bedroom pieces B needs.
The hero, the cat, the bedroom layout, the bulbs and the source tag come from build/genius_cast.py (Artist A, read only).

Method (crab_pulls, shots_C): every drawing of a shot is painted once with depthlight Planes, finished with the shot-18
light pass (source behind, glow, haze, rays, rim, bloom) and ONE fixed grade per shot (black point + gamma measured on the
shot's first job), then kept in build/cache_B/ as an opaque plate or trimmed RGBA sprites. Per frame a shot only places
kept images. No grain anywhere."""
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


def G():
    """Artist A's shared cast (read only)."""
    import genius_cast
    return genius_cast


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
_SRC = [os.path.join(HERE, n) for n in ("cast_B.py", "genius_cast.py")] + [os.path.join(KIT, "depthlight.py")]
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


# ====================================================================== THE TAWNY OWL (Strix aluco), a real owl
# rufous-brown morph: warm brown with dark shaft streaks and fine bars, a buff facial disc ringed by a dark rim, big black
# eyes, pale 'brows' in a V, a small horn-yellow hooked beak, a row of pale spots along the scapulars, feathered feet.
# The head has no neck: it sinks into the breast (the body's scalloped top edge is drawn OVER the lower head).
OWL = dict(base="#a0603a", dark="#3e2416", mid="#7e4628", buff="#d9b07c", pale="#f0dfbc", disc="#c8956a", rim="#4a2818",
           beak="#dcc48e", eye="#140c0c", talon="#3a302c", breast="#b77a4a")

def owl_head(p, hx, hy, r, yaw=90.0, pitch=0.0, roll=0.0, tilt=0.0, L=(.4, -.5, .6), rim="#cfe0ff", rim_dir=(-1, -.3, 0), ink=10,
             blink=0.0, seed=3, look=(0.0, 0.0)):
    """the owl's round head on a sphere. yaw 0 = face to the camera, 90 = right profile; tilt = the owl's head tilt about
    its own face axis (true owl behaviour, up to ~170); blink 0..1 closes the lids."""
    kw = dict(yaw=yaw, pitch=pitch, roll=roll, tilt=tilt)
    x0, y0, ins, lon, lat, n = sphere_grid(hx, hy, r, **kw)
    h_, w_ = ins.shape
    dl = np.sqrt((lon / 76.0) ** 2 + ((lat + 4) / np.where(lat < -4, 70.0, 58.0)) ** 2)
    dl = dl * (1 + .06 * np.cos(np.radians(lon) * 2) * (lat > 10))          # the two upper lobes of the disc
    disc = D.smoothstep(1.0, .95, dl)
    rimb = D.smoothstep(.84, .92, dl) * D.smoothstep(1.07, 1.0, dl)
    alb = np.broadcast_to(C3(OWL["base"]), (h_, w_, 3)).copy()
    nz = _noise((h_, w_), (7, 7), seed, 2)
    # crown: dark shaft streaks along the meridians, broken, and a buff mottle
    streak = D.smoothstep(.6, .85, np.sin(np.radians(lon) * 26 + nz * 5) * .5 + .5) * D.smoothstep(.25, .7, nz) * D.smoothstep(-30, 10, lat)
    mott = D.smoothstep(.55, .8, _noise((h_, w_), (14, 14), seed + 1, 1.5))
    alb = alb * (1 - .25 * mott[..., None]) + C3(OWL["buff"]) * (.25 * mott[..., None])
    alb = alb * (1 - .55 * streak[..., None]) + C3(OWL["dark"]) * (.55 * streak[..., None])
    # disc: buff with fine rays round each eye, darker toward the rim
    rays = np.zeros((h_, w_), np.float32)
    for sg in (-1, 1):
        ang = np.arctan2(lat - 4, lon - sg * 24)
        rays += D.smoothstep(.55, .8, np.sin(ang * 16) * .5 + .5) * D.smoothstep(46, 14, np.hypot(lon - sg * 24, lat - 4))
    rays = np.clip(rays, 0, 1)
    dcol = C3(OWL["disc"]) * (1 - .28 * rays)[..., None] + C3(OWL["rim"]) * (.28 * rays)[..., None]
    dcol = dcol * (1 - .25 * D.smoothstep(.5, .9, dl))[..., None]
    alb = alb * (1 - disc[..., None]) + dcol * disc[..., None]
    alb = alb * (1 - .9 * rimb[..., None]) + C3(OWL["rim"]) * (.9 * rimb[..., None])
    # pale 'brows' over each eye meeting in a V at the beak, and pale feathers under the beak
    browline = np.abs(lat - (18 - .2 * np.abs(lon)))
    brow = D.smoothstep(6, 2, browline) * D.smoothstep(46, 30, np.abs(lon)) * D.smoothstep(2, 8, np.abs(lon))
    brow = np.maximum(brow, D.smoothstep(6, 2.5, np.abs(lon)) * D.smoothstep(-16, -8, lat) * D.smoothstep(18, 12, lat))
    alb = alb * (1 - brow[..., None] * .9) + C3(OWL["pale"]) * (brow[..., None] * .9)
    out = shade_field(alb, n, L, core=-.08, shade_mul=(.55, .5, .64), grad=.6, rim=rim, rim_dir=rim_dir, rim_w=.12, bounce="#6a5060")
    m = Mask(ins, x0, y0)
    p.over_box(m, out, ins)
    hm = m.full()
    eyes = []
    for sg in (-1, 1):
        ex, ey, ez = on_ball(hx, hy, r, sg * 24, 4, **kw)
        if ez < .12: continue
        sq = max(.2, ez) ** .9
        rx, ry = r * .165 * sq, r * .175
        ang = roll + tilt * (1 if math.cos(math.radians(yaw)) >= 0 else -1)
        e = ellipse(ex, ey, rx, ry, ang)
        p.flat(ellipse(ex, ey, rx * 1.28, ry * 1.26, ang), OWL["dark"], alpha=.8, clip=hm)
        p.flat(e, OWL["eye"], clip=hm)
        em = rast(e).full() * hm
        lx, ly = look
        p.flat(ellipse(ex - rx * .3 + lx * rx * .2, ey - ry * .32 + ly * ry * .2, rx * .26, ry * .22, ang), "#ffffff", alpha=.95, clip=em)
        p.flat(ellipse(ex + rx * .26, ey + ry * .3, rx * .13, ry * .1, ang), "#bcd0ff", alpha=.6, clip=em)
        if blink > 0:
            lidc = mix(OWL["disc"], "#8a7a80", .3)
            for top in (1, -1):
                k = blink * (.55 if top > 0 else .48)
                pts = [(ex - rx * 1.4, ey - top * ry * 1.35), (ex + rx * 1.4, ey - top * ry * 1.35),
                       (ex + rx * 1.4, ey - top * ry * 1.25 + top * ry * 2.3 * k), (ex - rx * 1.4, ey - top * ry * 1.25 + top * ry * 2.3 * k)]
                p.flat(poly(rot_pts(pts, ang, ex, ey)), lidc, clip=em)
            if blink > .9:
                p.stroke(rot_pts([(ex - rx * 1.05, ey + ry * .1), (ex, ey + ry * .18), (ex + rx * 1.05, ey + ry * .1)], ang, ex, ey), max(2, r * .03), max(2, r * .03), INK, clip=hm)
        p.ink(e, max(2, ink * .35))
        eyes.append((ex, ey, rx, ry))
    # beak: a small hooked horn beak between the eyes, mostly in the feathers
    bx, by, bz = on_ball(hx, hy, r, 0, -12, **kw)
    tx, ty, _ = on_ball(hx, hy, r * 1.12, 0, -16, **kw)        # where the tip points (out of the face, down)
    dx, dy = tx - bx, ty - by; dn = math.hypot(dx, dy) + 1e-6
    if bz > -.05:
        bw = r * .075; ux, uy = dx / dn, dy / dn; nx, ny = -uy, ux
        hook = (bx + ux * r * .12 + 0 * nx, by + uy * r * .12 + r * .05)
        pts = [(bx + nx * bw, by + ny * bw - r * .04), (bx - nx * bw, by - ny * bw - r * .04), (bx - nx * bw * .6 + ux * r * .05, by - ny * bw * .6 + uy * r * .05 + r * .05),
               (hook[0], hook[1] + r * .06), (bx + nx * bw * .6 + ux * r * .05, by + ny * bw * .6 + uy * r * .05 + r * .05)]
        form(p, spline(pts, t=.55), OWL["beak"], light=L, shade="#806444", core=.1, spec=(.45, 14), rim=rim, rim_dir=rim_dir, rim_px=3,
             ink=max(2, ink * .4), R=bw)
    for k in (-1, 0, 1):          # bristles over the beak base
        a = on_ball(hx, hy, r, k * 5, -1, **kw); b = on_ball(hx, hy, r, k * 8, -10, **kw)
        if a[2] > .2: p.stroke([a[:2], b[:2]], max(2, r * .03), 1, OWL["pale"], alpha=.8, clip=hm, taper=(.2, .6))
    pth = mask_path(ins, x0, y0)
    if not pth.isEmpty(): p.ink(pth, ink, INK)
    return dict(eyes=eyes, mask=m)


def _scallops(p, clip, x0, x1, y, w, rows, dy, col, alpha=.55, seed=0, shift=.5):
    """rows of small U feather edges (contour feathers) in a band"""
    r_ = np.random.default_rng(seed)
    for j in range(rows):
        yy = y + j * dy; off = (j % 2) * shift * w
        for x in np.arange(x0 - w + off, x1 + w, w):
            jx = r_.uniform(-.15, .15) * w
            p.stroke([(x + jx - w * .48, yy - w * .1), (x + jx, yy + w * .32), (x + jx + w * .48, yy - w * .1)], max(1.5, w * .09), max(1.5, w * .07),
                     col, alpha=alpha, clip=clip, taper=(.3, .3))


def _streaks(p, clip, box, n, s, seed, col=None, bars=True):
    """breast/back plumage: dark shaft streaks with small cross bars (the tawny's 'crosses'), soft mottle"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box; dk = col or OWL["dark"]
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); L_ = r_.uniform(18, 34) * s
        p.stroke([(x, y), (x + r_.uniform(-2, 2) * s, y + L_)], 6 * s, 2 * s, dk, alpha=r_.uniform(.5, .8), clip=clip, taper=(.3, .55))
        if bars and r_.random() < .3:
            yb = y + L_ * r_.uniform(.25, .55); wb = r_.uniform(6, 11) * s
            p.stroke([(x - wb, yb - 2 * s), (x, yb + 1.5 * s), (x + wb, yb - 2 * s)], 2.8 * s, 2 * s, dk, alpha=.55, clip=clip, taper=(.3, .3))
    for _ in range(10):
        x, y, rr = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(24, 60) * s
        p.multiply(ellipse(x, y, rr, rr * .7), (.82, .74, .74), alpha=.35, blur=rr * .5, clip=clip)


def owl_feet(p, pts, s, L, rim, rim_dir, ink):
    """feathered toes gripping a ledge edge (dark curved talons over the edge)"""
    for (x, y) in pts:
        toe = spline([(x - 20 * s, y - 14 * s), (x + 18 * s, y - 16 * s), (x + 24 * s, y + 3 * s), (x - 22 * s, y + 5 * s)], t=.7)
        form(p, toe, OWL["buff"], light=L, shade="#8a6a50", core=.05, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink * .6, R=10 * s)
        for k in (-1, 0, 1):
            tx = x + k * 14 * s
            claw = spline([(tx - 5 * s, y + 1 * s), (tx + 5 * s, y + 1 * s), (tx + 4 * s, y + 16 * s), (tx - 3 * s, y + 22 * s)], t=.6)
            form(p, claw, OWL["talon"], light=L, shade="#120c0a", core=.1, spec=(.4, 10), ink=0, R=4 * s)


def _feather(p, base, tip, w, L, rim, rim_dir, ink, s, seed, bars=5, col=None):
    """one long flight feather from base to tip: rounded tip, dark bars across, buff edge, shaft"""
    bx, by = base; tx, ty = tip
    dx, dy = tx - bx, ty - by; Ln = math.hypot(dx, dy) + 1e-6; ux, uy = dx / Ln, dy / Ln; nx, ny = -uy, ux
    pts = [(bx + nx * w * .35, by + ny * w * .35), (bx + ux * Ln * .5 + nx * w * .55, by + uy * Ln * .5 + ny * w * .55),
           (tx - ux * w * .25 + nx * w * .4, ty - uy * w * .25 + ny * w * .4), (tx + ux * w * .2, ty + uy * w * .2),
           (tx - ux * w * .25 - nx * w * .4, ty - uy * w * .25 - ny * w * .4), (bx + ux * Ln * .5 - nx * w * .5, by + uy * Ln * .5 - ny * w * .5),
           (bx - nx * w * .35, by - ny * w * .35)]
    fm = form(p, spline(pts, t=.6), col or OWL["mid"], light=L, shade="#3a2014", core=-.05, grad=.6, rim=rim, rim_dir=rim_dir, rim_px=5,
              ink=ink * .55, R=w * .5).full()
    for k in range(1, bars + 1):
        t = k / (bars + 1.2); cx, cy = bx + dx * t, by + dy * t
        p.stroke([(cx + nx * w * .7, cy + ny * w * .7 - uy * 3), (cx + ux * w * .12, cy + uy * w * .12), (cx - nx * w * .7, cy - ny * w * .7 - uy * 3)],
                 w * .22, w * .22, OWL["dark"], alpha=.65, clip=fm, taper=(0, 0))
        p.stroke([(cx + nx * w * .7 + ux * w * .2, cy + ny * w * .7 + uy * w * .2), (cx - nx * w * .7 + ux * w * .2, cy - ny * w * .7 + uy * w * .2)],
                 w * .08, w * .08, OWL["buff"], alpha=.45, clip=fm, taper=(0, 0))
    p.stroke([(bx, by), (tx - ux * w * .3, ty - uy * w * .3)], max(1.5, w * .05), 1, "#2a180e", alpha=.6, clip=fm, taper=(.1, .5))
    return fm


def owl_wing_open(p, sh, sg, up, s, L, rim, rim_dir, ink, seed):
    """an owl's wing raised (landing, seen from behind): ONE broad rounded wing (the owl's short wide wing), the arm and coverts
    along the leading edge, the flight feathers as a single sheet with a scalloped trailing edge and dark bars running along it,
    only the 4 outer primaries parted as short 'fingers' at the tip. sg = -1 left, +1 right; up 0..1 (0 = almost folded).
    (Critic 2026-12-10: 14 separate fanned feathers read as a turkey's tail.)"""
    k = s / 420
    sx, sy = sh
    wrist = (sx + sg * (110 + 150 * up) * k, sy - (70 + 260 * up) * k)
    tip = (wrist[0] + sg * (60 + 120 * up) * k, wrist[1] - (40 + 50 * up) * k)
    base = (sx + sg * 25 * k, sy + (120 - 30 * up) * k)
    rd = (sg * .5, -.85, 0)
    # the trailing edge: from the tip round and down to the body, bulging outward-down
    ctrl = (lerp(tip[0], base[0], .45) + sg * (110 + 60 * up) * k, lerp(tip[1], base[1], .45) + (90 + 30 * up) * k)
    def bez(t):
        u = 1 - t
        return (u * u * tip[0] + 2 * u * t * ctrl[0] + t * t * base[0], u * u * tip[1] + 2 * u * t * ctrl[1] + t * t * base[1])
    trail = []
    nf = 11
    for i in range(nf * 2 + 1):
        t = i / (nf * 2); q = bez(t)
        q2 = bez(min(1, t + .01)); tx_, ty_ = q2[0] - q[0], q2[1] - q[1]; ln = math.hypot(tx_, ty_) + 1e-6
        nx_, ny_ = ty_ / ln * sg, -tx_ / ln * sg
        bump = (10 if i % 2 else -6) * k * (1.0 if t > .25 else 1.6)       # feather tips: a scalloped edge, the outer fingers deeper
        trail.append((q[0] - nx_ * bump, q[1] - ny_ * bump))
    lead = [(sx - sg * 5 * k, sy - 40 * k), (lerp(sx, wrist[0], .5), lerp(sy, wrist[1], .5) - 40 * k * (.5 + up)), (wrist[0], wrist[1] - 20 * k),
            (lerp(wrist[0], tip[0], .5), lerp(wrist[1], tip[1], .5) - 18 * k)]
    outline = lead + trail
    wm = form(p, spline(outline, t=.35), OWL["mid"], light=L, shade="#3a2014", core=-.05, grad=.65, rim=rim, rim_dir=rd, rim_px=7,
              ink=ink * .85, R=60 * k).full()
    # the 4 outer primaries: dark slots between the fingers at the tip
    for j in range(4):
        t = .04 + j * .07; q = bez(t)
        p.stroke([(lerp(wrist[0], q[0], .55), lerp(wrist[1], q[1], .55)), q], 4 * k, 2 * k, "#2a180e", alpha=.7, clip=wm, taper=(.1, .2))
    # flight feathers: shafts from the arm to the trailing edge, bars running along the edge
    for i in range(nf):
        t = (i + .5) / nf; q = bez(t)
        a_ = (lerp(sx, wrist[0], min(1, t * 1.6)), lerp(sy, wrist[1], min(1, t * 1.6)))
        p.stroke([a_, q], 2.5 * k, 1.5 * k, "#2a180e", alpha=.45, clip=wm, taper=(.1, .3))
    for j in range(4):
        f_ = .18 + j * .17
        bar = [(lerp(bez(t)[0], lerp(sx, wrist[0], min(1, t * 1.6)), f_), lerp(bez(t)[1], lerp(sy, wrist[1], min(1, t * 1.6)), f_)) for t in np.linspace(0, 1, 16)]
        p.stroke(bar, 12 * k, 12 * k, OWL["dark"], alpha=.5, clip=wm, taper=(0, 0))
        p.stroke([(x_ + 0, y_ + 9 * k) for x_, y_ in bar], 4 * k, 4 * k, OWL["buff"], alpha=.4, clip=wm, taper=(0, 0))
    # coverts: the arm of the wing over the feather roots
    cov = [(sx - sg * 10 * k, sy + 30 * k), (sx + sg * 20 * k, sy - 60 * k), (lerp(sx, wrist[0], .55), lerp(sy, wrist[1], .55) - 34 * k),
           (wrist[0] + sg * 10 * k, wrist[1] - 14 * k), (wrist[0] + sg * 10 * k, wrist[1] + 70 * k),
           (lerp(sx, wrist[0], .5) + sg * 30 * k, lerp(sy, wrist[1], .5) + 110 * k), (sx + sg * 30 * k, sy + 100 * k)]
    cm = form(p, spline(cov, t=.7), OWL["base"], light=L, shade="#4a2c1c", core=-.05, grad=.7, rim=rim, rim_dir=rd, rim_px=8, ink=ink * .7, R=50 * k).full()
    cm = cm * wm if cm.shape == wm.shape else cm
    xs = [q[0] for q in cov]; ys = [q[1] for q in cov]
    _scallops(p, cm, min(xs), max(xs), min(ys) + 30 * k, 26 * k, 7, 26 * k, OWL["dark"], alpha=.5, seed=seed)
    _scallops(p, cm, min(xs), max(xs), min(ys) + 38 * k, 26 * k, 7, 26 * k, OWL["buff"], alpha=.35, seed=seed + 1)
    for j in range(4):
        q = (lerp(sx + sg * 30 * k, wrist[0], .2 + .2 * j), lerp(sy - 40 * k, wrist[1] + 40 * k, .2 + .2 * j))
        p.flat(ellipse(q[0], q[1], 9 * k, 6 * k, -30 * sg), OWL["pale"], alpha=.95, clip=cm)


def owl(p, x, y, s, view="profile", face=1, head=None, wings="folded", L=(.4, -.5, .6), rim="#cfe0ff", rim_dir=None, ink=11,
        seed=3, feet=True):
    """the tawny owl standing on a ledge. (x, y) = the toes on the ledge, s = px per owl unit (owl about 1.0 tall).
    view: 'profile' (face +1 looks screen right), 'front34', 'rear34' (back to us, the head turned over the shoulder toward
    `face`). wings: 'folded' | 'half' | 'open' (rear34 only: the landing). head: dict(yaw, pitch, roll, tilt, nod, blink, look).
    Returns dict(head=(hx, hy, r), eyes=...)."""
    k = s / 420
    rd = rim_dir or (-face, -.35, 0)
    F = lambda pts: [(x + face * u * s, y + v * s) for u, v in pts]
    hd = dict(head or {})
    if view == "profile":
        hx_, hy_, r_ = x + face * .03 * s, y - .76 * s, .30 * s
        yaw0 = 90 * face
        body = F([(.12, -.62), (.27, -.50), (.31, -.30), (.24, -.10), (.08, .0), (-.10, -.02), (-.24, -.20), (-.29, -.45), (-.22, -.62)])
        wing = F([(-.21, -.62), (-.02, -.58), (.07, -.42), (.05, -.22), (-.06, -.05), (-.22, .10), (-.37, .22), (-.33, .09), (-.30, -.20), (-.27, -.50)])
        tail = F([(-.14, -.06), (-.31, .21), (-.24, .25), (-.05, .0)])
        top_l, top_r = (-.27, -.63), (.24, -.62)
    elif view == "front34":
        hx_, hy_, r_ = x + face * .02 * s, y - .76 * s, .31 * s
        yaw0 = 28 * face
        body = F([(.24, -.62), (.31, -.38), (.26, -.10), (.08, .02), (-.12, .02), (-.27, -.10), (-.31, -.38), (-.24, -.62)])
        wing = F([(-.26, -.58), (-.16, -.48), (-.17, -.18), (-.25, .06), (-.34, -.12), (-.33, -.42)])
        tail = F([(-.08, -.04), (.10, -.04), (.06, .13), (-.06, .13)])
        top_l, top_r = (-.28, -.62), (.28, -.62)
    else:   # rear34
        hx_, hy_, r_ = x + face * .01 * s, y - .76 * s, .30 * s
        yaw0 = 74 * face
        body = F([(.25, -.62), (.31, -.36), (.24, -.06), (.0, .03), (-.24, -.06), (-.31, -.36), (-.25, -.62)])
        # folded wings seen from behind: two broad shields over the whole back, overlapping in the middle, the tips
        # crossing over the tail (Critic: two narrow lozenges side by side read as feathered trousers)
        wing = F([(.29, -.57), (.08, -.60), (-.06, -.42), (-.10, -.12), (-.13, .15), (-.02, .13), (.17, .03), (.30, -.16), (.34, -.40)])
        wing2 = F([(-.29, -.57), (-.08, -.60), (.06, -.42), (.10, -.12), (.13, .15), (.02, .13), (-.17, .03), (-.30, -.16), (-.34, -.40)])
        tail = F([(-.07, -.04), (.09, -.04), (.08, .19), (-.06, .19)])
        top_l, top_r = (-.28, -.63), (.28, -.63)
    nod = hd.get("nod", 0.0)
    hx_ += face * nod * .04 * s; hy_ += nod * .06 * s
    yaw = hd.get("yaw", yaw0); pitch = hd.get("pitch", 0.0) + nod * 24; roll = hd.get("roll", 0.0); tilt = hd.get("tilt", 0.0)
    # 1. raised wings behind everything (landing, from behind)
    if isinstance(wings, (int, float)):            # an in-between of the landing: 0 = folded, 1 = open
        up = float(wings); wings = "open" if up > .02 else "folded"
    else:
        up = .8 if wings == "open" else .4
    if wings in ("open", "half") and view == "rear34":
        for sg in (-1, 1):
            owl_wing_open(p, (x + sg * .2 * s, y - .5 * s), sg, up, s, L, rim, rd, ink, seed + (3 if sg > 0 else 7))
    # 2. tail
    tm = form(p, spline(tail, t=.6), OWL["mid"], light=L, shade="#3a2014", core=-.05, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .75, R=20 * k).full()
    for j in range(4):
        t_ = (j + 1) / 5
        a_, b_ = tail[1], tail[2]; c_, d_ = tail[0], tail[-1]
        p.stroke([(lerp(c_[0], d_[0], t_), lerp(c_[1], d_[1], t_) ), (lerp(a_[0], b_[0], t_), lerp(a_[1], b_[1], t_))], 6 * k, 5 * k, OWL["dark"], alpha=.6, clip=tm)
    # 3. the head (a sphere: right at any yaw, nod, tilt) - drawn BEFORE the body: the breast covers its lower edge
    hd_out = owl_head(p, hx_, hy_, r_, yaw=yaw, pitch=pitch, roll=roll, tilt=tilt, L=L, rim=rim, rim_dir=rd, ink=ink,
                      blink=hd.get("blink", 0.0), seed=seed, look=hd.get("look", (0, 0)))
    # 4. body with a scalloped top edge across the lower head (no neck)
    tl, tr = (x + face * top_l[0] * s, y + top_l[1] * s), (x + face * top_r[0] * s, y + top_r[1] * s)
    if tl[0] > tr[0]: tl, tr = tr, tl
    sc = []
    nsc = 7
    for j in range(nsc + 1):
        t = j / nsc
        xx = lerp(tl[0], tr[0], t); yy = lerp(tl[1], tr[1], t) - math.sin(t * math.pi) * .05 * s + (nod * .02 * s)
        sc.append((xx, yy + (9 * k if j % 2 else -4 * k)))
    # body outline: the listed points without the top ones, then the scalloped top
    pts = [q for q in body if q[1] > y - .6 * s]
    pts = sorted(pts, key=lambda q: math.atan2(q[1] - (y - .3 * s), q[0] - x))
    bpath = spline(pts + sc[::-1] if False else sc + [q for q in body if q[1] > y - .58 * s][::1], t=.6)
    # build in a robust order: right end of the top -> down the right side -> bottom -> up the left side
    right = sorted([q for q in body if q[1] > y - .6 * s and q[0] >= x - .02 * s], key=lambda q: q[1])
    left = sorted([q for q in body if q[1] > y - .6 * s and q[0] < x - .02 * s], key=lambda q: -q[1])
    bpath = spline(sc + right + left, t=.6)
    bm = form(p, bpath, OWL["base"] if view == "rear34" else OWL["breast"], light=L, shade="#4a2a1c", core=-.02, grad=.75, bounce="#5a4a62",
              bounce_k=.35, rim=rim, rim_dir=rd, rim_px=10, ink=ink, ao=.35, ao_r=10, R=120 * k).full()
    bx0, by0 = min(q[0] for q in body), min(q[1] for q in sc); bx1, by1 = max(q[0] for q in body), y
    if view != "rear34":
        cxb = x + face * (.14 if view == "profile" else .02) * s
        p.flat(ellipse(cxb, y - .32 * s, .14 * s, .24 * s), OWL["buff"], alpha=.45, blur=14 * k, clip=bm)
        _scallops(p, bm, bx0, bx1, by0 + 14 * k, 30 * k, 2, 22 * k, OWL["dark"], alpha=.45, seed=seed)
        _streaks(p, bm, (bx0, by0 + 50 * k, bx1, by1 - 20 * k), 46, k, seed)
    else:
        _scallops(p, bm, bx0, bx1, by0 + 14 * k, 30 * k, 3, 22 * k, OWL["dark"], alpha=.45, seed=seed)
        _streaks(p, bm, (bx0, by0 + 40 * k, bx1, by1), 30, k, seed + 2)
    # 5. folded wings over the body
    if not (wings in ("open", "half") and view == "rear34"):
        for wg in [wing] + ([wing2] if view == "rear34" else []):
            wm = form(p, spline(wg, t=.7), OWL["mid"], light=L, shade="#3a2014", core=-.04, grad=.75, rim=rim, rim_dir=rd, rim_px=8,
                      ink=ink * .85, R=50 * k).full()
            wx0, wy0 = min(q[0] for q in wg), min(q[1] for q in wg); wx1, wy1 = max(q[0] for q in wg), max(q[1] for q in wg)
            hh = wy1 - wy0
            # coverts: scalloped rows in the upper half; pale scapular spots along the top; primaries barred on the lower part
            _scallops(p, wm, wx0, wx1, wy0 + hh * .14, 30 * k, 3, 26 * k, OWL["dark"], alpha=.4, seed=seed + 4)
            _scallops(p, wm, wx0, wx1, wy0 + hh * .14 + 6 * k, 30 * k, 3, 26 * k, OWL["buff"], alpha=.28, seed=seed + 5)
            for j in range(5):
                sx_ = lerp(wx0 + (wx1 - wx0) * .18, wx1 - (wx1 - wx0) * .16, j / 4); sy_ = wy0 + hh * (.1 + .03 * math.sin(j * 1.7))
                p.flat(ellipse(sx_, sy_, 9 * k, 6 * k, 15), OWL["pale"], alpha=.95, clip=wm)
                p.flat(ellipse(sx_ + 2 * k, sy_ + 5 * k, 8 * k, 3 * k, 15), OWL["dark"], alpha=.5, clip=wm)
            for j in range(7):              # primaries: diagonal bars, feather edges toward the tip
                t = j / 7; yy = wy0 + hh * (.52 + .46 * t)
                p.stroke([(wx0 - 5, yy - 18 * k), (wx1 + 5, yy + 14 * k)], 9 * k, 9 * k, OWL["dark"], alpha=.5, clip=wm, taper=(0, 0))
                p.stroke([(wx0 - 5, yy - 6 * k), (wx1 + 5, yy + 26 * k)], 3.5 * k, 3.5 * k, OWL["buff"], alpha=.4, clip=wm, taper=(0, 0))
            tipx = min(wg, key=lambda q: -q[1])
            for j in range(3):
                p.stroke([(lerp(wx0, wx1, .3 + .2 * j), wy0 + hh * .55), (tipx[0] + (j - 1) * 8 * k, tipx[1] - 10 * k)], 3 * k, 1.5 * k, "#2a180e", alpha=.55, clip=wm, taper=(.2, .4))
    # 6. feet on the ledge
    if feet:
        fp = {"profile": [(x + face * .10 * s, y), (x - face * .01 * s, y)], "front34": [(x - .1 * s, y), (x + .1 * s, y)]}.get(view,
              [(x - .1 * s, y + .01 * s), (x + .1 * s, y + .01 * s)])
        owl_feet(p, fp, k, L, rim, rd, ink)
    return dict(head=(hx_, hy_, r_), eyes=hd_out["eyes"])


# ====================================================================== the time card '1:07 AM' (screen-fixed)
def font(size, name=FONT_CAP):
    tf = skia.Typeface.MakeFromFile(os.path.join(r"C:\Windows\Fonts", name)) or skia.Typeface(name)
    return skia.Font(tf, size)

def time_card_sprite(text="1:07 AM", cx=830, cy=425):
    """a small dark rounded plate with a moon glyph and cream digits (the source-tag family), as a sprite"""
    f = font(54); wdt = f.measureText(text)
    pw, ph = wdt + 110, 84
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(0)
    x0, y0 = cx - pw / 2, cy - ph / 2
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0 + 6, pw, ph), 22, 22), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, pw, ph), 22, 22), skia.Paint(AntiAlias=True, Color=skia.Color4f(.13, .1, .16, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 + 2, y0 + 2, pw - 4, ph - 4), 20, 20),
                skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=skia.Color4f(1, .86, .6, .55)))
    # crescent moon
    mx, my = x0 + 44, cy
    c.drawCircle(mx, my, 19, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .9, .62, 1)))
    c.drawCircle(mx + 9, my - 6, 17, skia.Paint(AntiAlias=True, Color=skia.Color4f(.13, .1, .16, 1)))
    c.drawString(text, x0 + 78, cy + 19, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .95, .85, 1)))
    img = sf.makeImageSnapshot()
    bx0, by0, bx1, by1 = int(x0 - 24), int(y0 - 20), int(x0 + pw + 24), int(y0 + ph + 34)
    return (img.makeSubset(skia.IRect.MakeLTRB(bx0, by0, bx1, by1)).makeRasterImage(), (bx0, by0))
