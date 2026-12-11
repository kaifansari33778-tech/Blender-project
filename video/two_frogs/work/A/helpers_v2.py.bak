import sys, math, os
import numpy as np, cv2, skia

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = D.W, D.H
INK = (0.20, 0.15, 0.17)          # warm tinted ink: after the bucket tone curve it lands near the reference line (33,26,29)
PUPIL = D.INK
RIM = "#ffcf8a"


# ====================================================================== small helpers
def v3(*a): return np.array(a, np.float64)
def unit(v):
    v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def rotv(v, axis, deg):
    """rotate vector v about axis (Rodrigues)"""
    k = unit(axis); a = math.radians(deg); v = np.asarray(v, float)
    return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * (k @ v) * (1 - math.cos(a))

def hull(pts):
    pts = np.asarray(pts, np.float32)
    h = cv2.convexHull(pts.reshape(-1, 1, 2)).reshape(-1, 2)
    return poly([tuple(map(float, p)) for p in h])

def mask_path(a, x0=0, y0=0, thr=.5):
    """raster alpha -> skia path (outer contours + holes)"""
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

def full_mask(a):
    """a full-frame alpha as a Mask"""
    return Mask(a.astype(np.float32), 0, 0)

def form_m(pl, m, col, light=(-.5, -.6, .65), shade=None, core=.08, core_soft=1.2, grad=.55, bounce=None, bounce_k=.35,
           rim=None, rim_k=1.0, rim_dir=None, rim_px=10, spec=None, env=None, ink=12, ink_col=INK, ao=0.0, ao_r=18,
           ao_col=(.35, .28, .32), R=None, smooth=.22, normals=None, alpha=1.0):
    """depthlight.form() for a Mask (built per pixel). normals: optional (h,w,3) array in the mask's box."""
    if ao:
        o = cv2.GaussianBlur(m.a, (0, 0), ao_r * .5)
        pl.multiply(Mask(np.clip(o * 1.6, 0, 1) * ao, m.x0, m.y0), ao_col)
    n = normals if normals is not None else D.dome(m, R, smooth)
    L = D.norm3(light)
    ndl = n[..., 0] * L[0] + n[..., 1] * L[1] + n[..., 2] * L[2]
    base = np.array(D.C(col), np.float32)
    sh = np.array(D.C(shade) if shade is not None else D.mul(col, (.58, .52, .64)), np.float32)
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = base * (1 - grad * 0.32 + grad * 0.5 * s)
    if env is not None:
        e = D.ramp(np.clip(n[..., 1] * .5 + .5, 0, 1), [(0, env[0]), (.55, env[1]), (1, env[2])])
        lit = lit * .45 + e * .55
    if core is not None:
        hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
        shadow = sh * (0.85 + 0.25 * s)
        if bounce is not None:
            bb = np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
            shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
        out = shadow * (1 - hard) + lit * hard
    else:
        out = lit
    if spec is not None:
        k, p_ = spec if isinstance(spec, tuple) else (spec, 30)
        Hh = D.norm3(L + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-L[0], -L[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a * alpha)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def ink_mask(pl, m, w, col=INK, alpha=1.0):
    p = mask_path(m.a, m.x0, m.y0)
    if not p.isEmpty(): pl.ink(p, w, col, alpha=alpha)

def path_mask(path):
    return rast(path)

def shadow_on(pl, shape, alpha=.6, blur=8, col=(.45, .36, .42)):
    """soft contact / cast shadow multiplied onto what is already painted"""
    pl.multiply(shape, col, alpha=alpha, blur=blur)


# ====================================================================== camera
class Cam:
    """pinhole camera. world: x right, y up, z forward. screen y down."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        self.e = v3(*eye); self.fwd = unit(v3(*target) - self.e)
        r = unit(np.cross(self.fwd, up)); u = np.cross(r, self.fwd)
        if roll: r, u = rotv(r, self.fwd, roll), rotv(u, self.fwd, roll)
        self.r, self.u, self.f, self.cx, self.cy = r, u, f, cx, cy
    def cam(self, P):
        d = np.asarray(P, float) - self.e
        return np.array([d @ self.r, d @ self.u, d @ self.fwd])
    def pt(self, P):
        c = self.cam(P); z = max(c[2], 1e-3)
        return (float(self.cx + self.f * c[0] / z), float(self.cy - self.f * c[1] / z))
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return float(self.f * r / max(self.depth(P), 1e-3))
    def light(self, Lw):
        """world direction TO the light -> depthlight light (x right, y down, z toward the viewer)"""
        L = unit(Lw); return (float(L @ self.r), float(-(L @ self.u)), float(-(L @ self.fwd)))
    def sdir(self, P, Q):
        """screen direction from P to Q (both world)"""
        a, b = np.array(self.pt(P)), np.array(self.pt(Q)); d = b - a
        return tuple(d / (np.linalg.norm(d) + 1e-9))
    def facing(self, P, n):
        return float(unit(n) @ unit(self.e - np.asarray(P, float)))


# ====================================================================== the crab
def ik2(B, T, a, b, hint):
    B, T = np.asarray(B, float), np.asarray(T, float)
    d = T - B; L = np.linalg.norm(d); dirn = d / (L + 1e-9)
    L = min(max(L, abs(a - b) + 1e-4), a + b - 1e-4)
    T2 = B + dirn * L
    along = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - along * along))
    hv = np.asarray(hint, float); perp = unit(hv - (hv @ dirn) * dirn)
    return B + dirn * along + perp * h, T2

def tube_path(cam, A, B, ra, rb, n=20):
    pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B))
    sa, sb = cam.rad(A, ra), cam.rad(B, rb)
    pts = [pa + sa * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    pts += [pb + sb * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return hull(pts)

def ellipsoid_path(cam, C, axes, n=14):
    """axes: three world vectors (semi-axes)"""
    pts = []
    for th in np.linspace(0, math.pi, n):
        for ph in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            P = C + axes[0] * math.cos(th) + axes[1] * math.sin(th) * math.cos(ph) + axes[2] * math.sin(th) * math.sin(ph)
            pts.append(cam.pt(P))
    return hull(pts)



# ====================================================================== the house head on the ball

_FONTS = {}
def font(size, name="ARLRDBD.TTF"):
    k = (name, size)
    if k not in _FONTS:
        if name.lower().endswith((".ttf", ".otf")):        # a font file from the kit's font folder (the caption font)
            import doodle; tf = doodle.face(name)
        else:
            tf = skia.Typeface(name) or skia.Typeface("Segoe UI")
        _FONTS[k] = skia.Font(tf, size)
    return _FONTS[k]

CAPTION_FONT = "ARLRDBD.TTF"      # the caption font of the army build (doodle.CAPTION_FONT)
def speech_line(img, text, x, y, size=58, col=(1, 1, 1), edge=9, anchor="center", name=CAPTION_FONT):
    """the spoken line beside the speaker: heavy caps, solid dark edge, soft glow. Drawn on the finished frame (RGB float)."""
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    f = font(size, name)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        wdt = f.measureText(ln)
        xx = x - wdt / 2 if anchor == "center" else (x if anchor == "left" else x - wdt)
        yy = y + i * size * 1.08
        blob = skia.TextBlob(ln, f)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawTextBlob(blob, xx, yy + 6, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.06, .05, .07, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=edge * 2,
                       StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, xx, yy, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1))
        c.drawTextBlob(blob, xx, yy, p)
    a = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    al = a[..., 3:4]; rgb = a[..., :3]
    return rgb + img * (1 - al)



def Lstar(img):
    lab = cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    return lab[..., 0].astype(np.float32) * 100 / 255

def grade18(img, median=34.0, p5=3.0, keep_white=.985):
    """measured on lookdev shot 18: L p5 ~2.4, median ~32, p95 ~94. Black point first, then one gamma that puts the median
    at the target; pure highlights stay (sun, glints)."""
    L = Lstar(img)
    b = np.percentile(img.max(axis=2), 1.0) * .9
    x = np.clip((img - b) / (1 - b), 0, 1)
    for _ in range(3):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3))
        g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]
        y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
        if abs(np.median(Lstar(x)) - median) < 1.5: break
    return x


# ------------------------------------------------------------------ clouds (shot-18 recipe, better)
def _c3(c): return np.array(D.C(c) if hasattr(D, "C") else D.hex2rgb(c), np.float32)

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

# ============================================================================================================================
# ====================================================================== GENIUS CAST (Artist A)

import hashlib, inspect, glob, json

LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
INK_W = (0.22, 0.16, 0.17)           # warm ink for characters (crab lesson: never near-black after the grade)


def _deep_src(fn, seen=None):
    seen = set() if seen is None else seen
    if fn in seen: return ""
    seen.add(fn)
    try: src = inspect.getsource(fn)
    except Exception: return getattr(fn, "__name__", "")
    g = getattr(fn, "__globals__", {}); mod = getattr(fn, "__module__", None)
    names = list(fn.__code__.co_names)
    stack = list(fn.__code__.co_consts)
    while stack:
        k = stack.pop()
        if inspect.iscode(k): names += list(k.co_names); stack += list(k.co_consts)
    for n in names:
        o = g.get(n)
        if inspect.isfunction(o) and o.__module__ == mod: src += _deep_src(o, seen)
        elif inspect.isclass(o) and o.__module__ == mod and o not in seen:
            seen.add(o)
            try: src += inspect.getsource(o)
            except Exception: pass
    return src

def _filehash(*paths):
    h = hashlib.sha1()
    for f in paths:
        if os.path.exists(f): h.update(open(f, "rb").read())
    return h.hexdigest()[:10]

def to_skia(rgb, a=None):
    h, w = rgb.shape[:2]
    if a is None: a = np.ones((h, w), np.float32)
    pm = np.clip(rgb, 0, 1) * a[..., None]
    out = np.empty((h, w, 4), np.uint8)
    out[..., :3] = (pm[..., ::-1] * 255 + .5).astype(np.uint8)
    out[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    return im.makeRasterImage() if hasattr(im, "makeRasterImage") else im

class Keeper:
    """kept(name, fn, *extra): fn() -> rgb (H,W,3) or (rgb, alpha) [or a smaller array: (rgb, alpha, (x0, y0))];
    kept as a premultiplied skia image in memory and as PNG in `folder`, keyed on fn's source (deep, same module),
    genius_cast.py, depthlight.py and `extra`. Returns (image, (x0, y0))."""
    def __init__(self, folder, version="1"):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__) + version
    def kept(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        if key in self.mem: return self.mem[key]
        path = os.path.join(self.folder, "%s__%s.png" % (name, key)); meta = path[:-4] + ".json"
        item = None
        if os.path.exists(path):
            try:
                img = skia.Image.open(path); img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
                xy = tuple(json.load(open(meta))) if os.path.exists(meta) else (0, 0)
                item = (img, xy)
            except Exception: item = None
        if item is None:
            r = fn()
            if isinstance(r, tuple):
                rgb, a = r[0], r[1]; xy = tuple(int(v) for v in r[2]) if len(r) > 2 else (0, 0)
            else: rgb, a, xy = r, None, (0, 0)
            img = to_skia(rgb, a)
            for old in glob.glob(os.path.join(self.folder, "%s__*.png" % name)) + glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp.png" % os.getpid(); img.save(tmp, skia.kPNG); os.replace(tmp, path)
            json.dump(list(xy), open(meta, "w"))
            item = (img, xy)
        self.mem[key] = item
        return item
    def json(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        k2 = ("json", key)
        if k2 in self.mem: return self.mem[k2]
        path = os.path.join(self.folder, "%s__%s.json" % (name, key))
        if os.path.exists(path): v = json.load(open(path))
        else:
            v = fn()
            for old in glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp" % os.getpid(); json.dump(v, open(tmp, "w")); os.replace(tmp, path)
        self.mem[k2] = v; return v


def sprite_of(rgb, a, pad=4):
    """trim a full-frame picture to its alpha box -> (rgb, a, (x0, y0)) for Keeper.kept"""
    ys, xs = np.nonzero(a > .003)
    if not len(xs): return np.zeros((2, 2, 3), np.float32), np.zeros((2, 2), np.float32), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgb[y0:y1, x0:x1], a[y0:y1, x0:x1], (x0, y0)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    """draw a kept item at its offset (+dx, dy), optionally scaled / turned about a screen point"""
    img, (x0, y0) = item
    if alpha <= .002: return
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha) if alpha < .999 else None)
    c.restore()


# ====================================================================== the finish: the shot-18 light pass + one fixed grade
def grade_params(img, median=36.0):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [min(b, .05), float(min(max(g_tot, .75), 1.8))]     # never crush: a tone fit, not a re-light

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: pull the shadows warm (crab lesson: the fit alone leaves them blue-violet)"""
    l = D.lum(img)[..., None]; t = np.clip(1 - l / .35, 0, 1) * k
    return np.clip(img + t * np.array([.55, .25, -.15], np.float32) * .5, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(glow=[(x, y, r, col, k[, falloff])], core=[(x, y, r, col, k)] (masked by occl), rays=dict(src, mask, k, length, tint),
    haze=[(y0, y1, col, k)], motes=dict(box, n, seed, col), bloom=(thr, k, tint), vig=k, sat=s, pools=[(x, y, rx, ry, col, k)])"""
    occl = np.zeros((H, W), np.float32) if occl is None else np.clip(occl, 0, 1)
    for g in L.get("core", ()):
        x, y, r, col, k = g[:5]
        cg = D.glow(np.zeros_like(img), x, y, r, col, k=k, falloff=1.5)
        img = img + cg * (1 - .85 * occl[..., None])
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32) * (1 - occl)
        img = D.rays(img, rs["src"], m, k=rs.get("k", .45), length=rs.get("length", .7), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 50)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(1.6, 3.4)
            mot.add(ellipse(x, y, rr, rr), mo.get("col", "#fff0d0"), alpha=r_.uniform(.35, .85), blur=1)
        img = img + mot.rgb * mo.get("k", .7)
    bl = L.get("bloom", (.8, .35, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .16), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return np.clip(img, 0, 1)

def finish(img, L, prm, occl=None, chroma=.9):
    """light pass, the shot's FIXED grade prm (grade_params of its reference state), warm darks, less chroma, soften"""
    img = light_pass(img, L, occl)
    img = grade_fixed(img, prm)
    img = warm_darks(img)
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    return D.soften(img, .3, 1.0)


# ====================================================================== shading helpers
def form_alb(pl, m, alb, light=(-.5, -.6, .65), shade_mul=(.56, .5, .66), core=.08, core_soft=1.2, grad=.6, rim=None, rim_k=1.0,
             rim_dir=None, rim_px=10, ink=12, ink_col=INK_W, R=None, smooth=.22, normals=None, bounce=None, bounce_k=.3, spec=None):
    """form_m with a PER-PIXEL albedo (alb: (h, w, 3) in the mask's box): markings, stripes and patches shade with the form"""
    n = normals if normals is not None else D.dome(m, R, smooth)
    Lv = D.norm3(light)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = alb * (1 - grad * 0.32 + grad * 0.5 * s)
    hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
    shadow = alb * np.array(shade_mul, np.float32) * (0.85 + 0.25 * s)
    if bounce is not None:
        bb = np.clip(-(n[..., 0] * Lv[0] + n[..., 1] * Lv[1]) / (np.hypot(Lv[0], Lv[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
        shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
    out = shadow * (1 - hard) + lit * hard
    if spec is not None:
        k, p_ = spec
        Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def mask_of(shape, pad=8):
    return rast(shape, pad=pad)

def union_mask(shapes, pad=8):
    return rast(D.path_union(*shapes), pad=pad)

def alb_of(m, base):
    """an albedo canvas (Plane) for a mask: filled with base; paint markings on it, then form_alb(pl, m, alb_crop(m, plane))"""
    a = Plane(); a.rgb[:] = D.C(base); a.a[:] = 1; return a

def alb_crop(m, aplane):
    return m.crop_of(aplane.rgb)

def roll_plane(pl, ang, cx, cy):
    """turn a whole Plane's raster about (cx, cy) by ang degrees (clockwise on screen)"""
    if abs(ang) < .01: return pl
    M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0)
    q = Plane()
    q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    q.a = np.clip(cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)
    q.rgb = np.clip(q.rgb, 0, q.a[..., None]); q.ink_k = pl.ink_k; return q

def unroll_light(L, ang):
    a = math.radians(-ang); x, y = L[0] * math.cos(a) - L[1] * math.sin(a), L[0] * math.sin(a) + L[1] * math.cos(a)
    return (x, y, L[2])

def over(dst, src):
    """composite Plane src over Plane dst (premultiplied)"""
    a = src.a[..., None]
    dst.rgb[:] = src.rgb + dst.rgb * (1 - a); dst.a[:] = src.a + dst.a * (1 - src.a)
    return dst

def contact(pl, x, y, rx, ry, alpha=.75, blur=10, col=(.38, .28, .32)):
    """a soft contact shadow multiplied into what is already painted in this plane"""
    pl.multiply(ellipse(x, y, rx, ry), col, alpha=alpha, blur=blur)


# ====================================================================== THE HERO ('you')
