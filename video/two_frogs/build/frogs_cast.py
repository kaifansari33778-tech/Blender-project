"""frogs_cast.py - the shared cast and set of 'two_frogs' (UNLEARN). Artist A owns it; Artists B and C import it READ-ONLY
(ask A for changes). Look: the depthlight look of crab_pulls / genius_habits (warm ink, soft form + one core shadow, the source
BEHIND, rim, glow, haze, one fixed grade baked per shot). The helper block (Cam, form_m, form_alb, Keeper, put, light_pass,
grade_fixed, cloud2 ...) is COPIED from video/genius_habits/build/genius_cast.py.

API IN BRIEF
  Frogs are REAL frogs: a 3D model ray-cast per pixel through any Cam (crouched on four legs, folded back legs, webbed toes with
  round pads, a tympanum behind each eye, a vocal sac, no hands), with cartoon faces (gold eyes with horizontal pupils and real
  3D lids, brows, mouth). Redraw for each camera; never tilt or warp a finished sprite.

  fr = Frog(kind, pose="sit", head=(yaw, pitch, roll), face=FACE("shout", look=(0, -.8)), sac=.55, sac_empty=False,
            joints={"L": dict(knee=(..)), "armR": dict(wr=(..))}, paddle=0..1, mud=0..1, seed=0)
      kind   'frog2' (hero: leaf green, orange webbed toes, brown mask stripe over the tympanum), 'frog1' (olive-grey, heavy lids),
             'c1' bullfrog, 'c2' red-eyed tree frog, 'c3' glass frog, 'c4' dart frog, 'c5' toad (eyes shut), 'c6' froglet (tail stump)
      pose   'sit' (crouch, front up), 'flat' (belly flat, legs splayed: dazed), 'lounge' (C1 belly-flat, legs tucked), 'lockin'
             (low coiled crouch), 'leap' (stretched, hind legs straight back), 'splat' (spread-eagled: on a wall / belly up via M),
             'lifted' (dangling under a balloon sac; paddle 0..1 swaps the leg phase)
      head   degrees: yaw + turns the face to ITS left, pitch + = chin down, roll
      face   FACE(name, **overrides): names in FACES (calm hopeful bright smile warm dazed sleepy blank curious down wide gasp shout
             scream furious straining bored speak eager pity pity_blink weary exhale unmoved hope_look deflated cheer cheer_wide
             watch calm_up lockin closed); keys lid (None = species), tilt (lid tilt, + angry), brow, brow_dy, mouth
             ('line' 'smile' 'frown' 'wavy' 'open' 'o'), open 0..1, corners -1..1, look (x, y) (-1..1, y + = up), blink=True
      sac    0 none, .55 shout, 1.0 balloon (= head size), 1.9 bigger than the body; sac_empty=True: C1's limp bag
  pl, info = frog_plane(fr, cam, M=place(origin, heading, pitch, roll, scale), Lw=sun_dir(sun), fill=(0, .25, 1), fill_k=.75,
                        rim="#ffd890", rim_k=1, glow=(colour, k), tint=(colour, k), sat=1)
      paints one frog on a fresh Plane (species scale applied); info: box, hpx (head radius px), eyes, head, mouth, sac (x, y, r)
  fr.paint(pl, cam, M, ...)  the same onto an existing Plane (M scale is NOT multiplied by the species scale there)
  frog_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 1.4, .3))  a camera on a frog at the origin: yaw 0 = its face,
      +90 its left side (profile facing screen LEFT), -90 profile facing RIGHT; pitch + from above, - from below. NEVER |yaw| > 120.
  place(origin, heading, pitch, roll, scale)  M for a frog in the world (heading 0 = facing +z; pitch + = nose down)

  THE PIT (one layout, world units = frog units): PIT_R = 10, PIT_D = 46; the rim circle at y 0, the mud at y -46.
      WEST = world -x = the sun's side; the crowd sits on the WEST rim (CROWD_ORDER c3 c5 c1(+c2) c4 c6, left to right seen from
      the pit; crowd_phi(i) gives the rim angle; 180 = due west).
  pit = Pit();  r = pit.render(cam, sun=12, h=H, w=W, oy=0)   per-pixel ray cast: r["img"] (h, w, 3 float, unlit by the light pass),
      masks sky / forest / ground / wall / floor, depth, P (world points), pal (the sky palette of that sun height)
  pit.lip(pl, cam, sun)          the rim's moss lip, grass blades and back-lit tips along the circle
  pit.rim_pt(phi, r_off, y), pit.rim_curve(cam, ...), pit.crowd_spot(phi, r_off, lean, scale, turn) -> M facing the centre
  sun_dir(sun_deg) world vector to the sun (west); sky_pal(sun) the sky colours by the story clock (gold at 14, red at <= 4)

  BAKING (optional, used by shots_A): Shot(keeper, n, bg_fn, layers, L, ref, median) + frame(c, st, S, items) as in genius_habits,
      with finish(): the light pass + ONE fixed grade per shot (black point <= .05, gamma .45-2.6) + the frogs' saturation restored
      inside their outlines (sat_mask).
No grain anywhere."""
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
INK_W = (0.165, 0.114, 0.122)        # the house ink #2a1d1f: warm dark, on every shape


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

# ============================================================================================================================
# ====================================================================== THE FROGS (Artist A)
# ============================================================================================================================
# A frog is a real 3D model (ellipsoids, leg tubes, toe chains, a webbing plane), RAY-CAST per pixel through any Cam (exact
# hits, a z-buffer, true normals), the trunk's normals blended so head and body read as one soft form, then painted in the
# depthlight recipe (soft gradient, one core shadow, cool bounce, warm rim, front fill, wet gloss) with the face (gold eyes with
# horizontal pupils and real 3D lids, tympanum, brows, mouth) and a warm ink line. Frog frame: x = the frog's LEFT, y up,
# z = where its face points. Units: the head is about 2.5 wide; a sitting frog is about 2.7 tall and 4.5 long.

def _rot(yaw=0.0, pitch=0.0, roll=0.0):
    """frog-frame rotation: yaw about y (+ turns the face to ITS left), pitch about x (+ = nose DOWN), roll about z"""
    a, p, r = math.radians(yaw), math.radians(pitch), math.radians(roll)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    return Ry @ Rx @ Rz

def _perp(u):
    a = np.array([0, 1.0, 0]) if abs(u[1]) < .9 else np.array([1.0, 0, 0])
    v = unit(np.cross(u, a)); w = np.cross(u, v); return v, w

def E(c, ax, grp, part, R=None):
    """an ellipsoid primitive: centre c, semi-axes ax (3 numbers along R's columns, default frog axes)"""
    R = np.eye(3) if R is None else np.asarray(R, float)
    return dict(c=np.array(c, float), A=R * np.array(ax, float)[None, :], grp=grp, part=part)

def tube(A, B, ra, rb, grp, part, n=3):
    """a tapered limb segment A->B as overlapping ellipsoids + round ends"""
    A, B = np.array(A, float), np.array(B, float); d = B - A; L = np.linalg.norm(d) + 1e-9; u = d / L; v, w = _perp(u)
    out = []
    for k in range(n):
        t = (k + .5) / n; r = ra + (rb - ra) * t
        out.append(dict(c=A + d * t, A=np.stack([u * (L / n * .5 * 1.55 + r * .25), v * r, w * r], 1), grp=grp, part=part))
    out.append(E(A, (ra, ra, ra), grp, part)); out.append(E(B, (rb, rb, rb), grp, part))
    return out

# ---------------------------------------------------------------- species (the cast's colours and build)
SPECIES = {
  # hero: leaf green, cream throat/belly, gold eyes, brown mask stripe over the tympanum, ORANGE webbed toes; lean and springy
  "frog2": dict(back="#58c040", back_sh="#1f5a3a", mark="#3f8a2c", belly="#f2e6c2", belly_sh="#a89a8a", toe="#ff8f2e", toe_sh="#b04a26",
                iris="#f4b62c", iris_dk="#a8640e", pupil="h", mask="#5a3018", lid=.22, brow=6, build=(1.0, .96, 1.04), head=(1.0, 1.0, 1.0),
                eye=1.0, tymp=1.0, leg=1.0, pad=1.0, spots=7, scale=1.0, gloss=.32, rim="#ffd890"),
  # frog 1: dusty olive-grey, blue-grey belly, grey toes, rounder and softer, heavy lids, brows down at the outer ends
  "frog1": dict(back="#98a070", back_sh="#3c4450", mark="#6e7458", belly="#b9c2c8", belly_sh="#7a7c8c", toe="#a3a29a", toe_sh="#5e5c62",
                iris="#e6cc84", iris_dk="#b08a44", pupil="h", lid=.3, pup_h=.3, brow=-10, build=(1.08, 1.02, 1.0), head=(1.02, 1.04, 1.0),
                eye=.96, tymp=.95, leg=1.02, pad=.9, spots=5, scale=1.0, gloss=.2, rim="#ffd890"),
  # C1 Top Comment: American bullfrog: biggest, olive-brown, heavy jowls, huge tympanum, half lids
  "c1": dict(back="#8c8a2a", back_sh="#4a4022", mark="#5e5a2c", belly="#ece0b2", belly_sh="#9a8c7a", toe="#8c8a4a", toe_sh="#4a4230",
             iris="#d2a03c", iris_dk="#7a5418", pupil="h", lid=.5, brow=0, build=(1.15, 1.0, 1.0), head=(1.12, 1.0, 1.0), jowl=1.25,
             eye=.92, tymp=1.75, leg=1.1, pad=.8, spots=9, scale=1.55, gloss=.22, rim="#ffd890"),
  # C2 Reply Guy: red-eyed tree frog: small, bright green, red eyes (vertical pupils), big sticky toe pads, blue flanks
  "c2": dict(back="#55c246", back_sh="#1e5a40", mark="#3e9a38", belly="#f0e8b8", belly_sh="#a09880", toe="#c8c84a", toe_sh="#6a7030",
             iris="#e8321e", iris_dk="#8a1410", pupil="v", flank="#3a6ad0", lid=.0, brow=8, build=(.9, .95, .95), head=(1.0, 1.0, 1.0),
             eye=1.25, tymp=.6, leg=.8, pad=1.7, spots=0, scale=.6, gloss=.3, rim="#ffd890"),
  # C3 Concern Troll: glass frog: pale translucent lime, big soft face, silver eyes
  "c3": dict(back="#cfe6a0", back_sh="#6a8a70", mark="#b8d888", belly="#ecf4dc", belly_sh="#a8b8a8", toe="#d8eab8", toe_sh="#8aa088",
             iris="#e8e2c8", iris_dk="#8a8a7a", pupil="h", lid=.15, brow=-14, build=(.95, .95, .95), head=(1.12, 1.08, 1.05),
             eye=1.12, tymp=.6, leg=.85, pad=1.3, spots=14, scale=1.0, gloss=.35, trans=.55, rim="#fff0b0"),
  # C4 ALL CAPS: poison dart frog: the smallest, blue with black spots, dark eyes
  "c4": dict(back="#3a78dc", back_sh="#162a64", mark="#0e1222", belly="#2e5cc0", belly_sh="#14244c", toe="#2a4a9a", toe_sh="#101a3a",
             iris="#3a3046", iris_dk="#100c16", pupil="h", lid=.0, brow=18, build=(.95, .95, .95), head=(1.05, 1.0, 1.0),
             eye=1.05, tymp=.6, leg=.85, pad=1.1, spots=16, big_spots=True, scale=.5, gloss=.4, rim="#ffd890"),
  # C5 The Doomer: old grey warty toad, heavy brow ridges, eyes shut
  "c5": dict(back="#a8745c", back_sh="#5a3438", mark="#8a5a48", belly="#d4ccba", belly_sh="#8a8078", toe="#9a9284", toe_sh="#5a5250",
             iris="#c8903a", iris_dk="#6a4418", pupil="h", lid=1.0, brow=-4, build=(1.15, .95, .95), head=(1.05, .95, .95),
             eye=.85, tymp=.8, leg=1.0, pad=.6, spots=0, warts=60, ridge=True, scale=1.2, gloss=.12, rim="#ffd890"),
  # C6 The Latecomer: froglet, sandy tan, big head, thin legs, a short tail stump
  "c6": dict(back="#e8a03c", back_sh="#8a4a2a", mark="#c88030", belly="#f0e2c0", belly_sh="#9a8a78", toe="#c8a87a", toe_sh="#6a5444",
             iris="#e0b040", iris_dk="#7a5a18", pupil="h", lid=.0, brow=4, build=(.85, .9, .85), head=(1.2, 1.15, 1.1),
             eye=1.2, tymp=.7, leg=.65, pad=.9, spots=4, tail=True, scale=.6, gloss=.28, rim="#ffd890"),
}

# ---------------------------------------------------------------- faces: lids, brows, mouth
FACES = {
    #            lid   tilt  brow  bdy    mouth     open corners  look         lower
    "calm":     (None, 0,    None, 0,     "line",   0,   .25,   (0, 0)),
    "hopeful":  (.12,  -6,   -12,  .06,   "smile",  0,   .6,    (0, .5)),
    "bright":   (.05,  -4,   -16,  .08,   "smile",  0,   .75,   (0, .6)),
    "smile":    (.25,  -4,   -8,   .04,   "smile",  0,   .9,    (0, 0)),
    "warm":     (.38,  -6,   -10,  .02,   "smile",  0,   .85,   (0, 0)),
    "dazed":    (.5,   8,    -14,  0,     "wavy",   0,   -.1,   (.3, .2)),
    "sleepy":   (.62,  4,    -6,   0,     "line",   0,   .2,    (0, -.2)),
    "blank":    (.1,   0,    0,    .06,   "line",   0,   0,     (0, 0)),
    "curious":  (.0,   0,    -8,   .08,   "o",      .25, 0,     (0, -.6)),
    "down":     (.1,   0,    -4,   .04,   "line",   0,   0,     (0, -1)),
    "wide":     (.0,   0,    -18,  .14,   "o",      .3,  0,     (0, -.8)),
    "gasp":     (.0,   0,    -20,  .14,   "o",      .55, 0,     (0, -.4)),
    "shout":    (.15,  18,   22,   -.02,  "open",   .75, -.3,   (0, -.7)),
    "scream":   (.0,   14,   26,   -.04,  "open",   1.0, -.5,   (0, -.7)),
    "furious":  (.22,  22,   30,   -.06,  "open",   .85, -.6,   (0, -.7)),
    "straining":(.55,  18,   26,   -.04,  "open",   .7,  -.4,   (0, -.5)),
    "bored":    (.52,  0,    0,    0,     "line",   0,   -.1,   (0, -.6)),
    "speak":    (.52,  2,    2,    0,     "open",   .35, -.1,   (0, -.6)),
    "eager":    (.0,   -4,   -10,  .1,    "smile",  .3,  .6,    (0, -.6)),
    "pity":     (.3,   -16,  -26,  .1,    "frown",  0,   -.45,  (0, -.7)),
    "pity_blink":(1.0, -16,  -26,  .1,    "frown",  0,   -.45,  (0, -.7)),
    "weary":    (1.0,  -6,   -14,  -.02,  "frown",  0,   -.6,   (0, 0)),
    "exhale":   (1.0,  -6,   -16,  -.02,  "o",      .3,  -.5,   (0, 0)),
    "unmoved":  (.55,  0,    0,    0,     "line",   0,   -.15,  (0, -.6)),
    "hope_look":(.0,   -6,   -14,  .1,    "smile",  .2,  .5,    (0, -1)),
    "deflated": (.35,  -10,  -18,  .02,   "frown",  0,   -.6,   (0, -1)),
    "cheer":    (.0,   -14,  -30,  .14,   "open",   .75, .9,    (0, -.7)),
    "cheer_wide":(.0,  -14,  -30,  .14,   "open",   1.0, .9,    (0, -.7)),
    "watch":    (.0,   -6,   -16,  .1,    "smile",  0,   .45,   (0, .9)),
    "calm_up":  (.18,  -4,   -8,   .04,   "smile",  0,   .4,    (0, .9)),
    "lockin":   (.42,  20,   26,   -.06,  "line",   0,   -.1,   (0, .3)),
    "closed":   (1.0,  0,    -6,   0,     "smile",  0,   .4,    (0, 0)),
}
def FACE(name="calm", **kw):
    """a face spec: FACE('shout', look=(0, -1), lid=.3). lid None = the species' own resting lid; blink=True shuts the eyes"""
    lid, tilt, brow, bdy, mouth, op, cor, look = FACES[name]
    f = dict(lid=lid, tilt=tilt, brow=brow, brow_dy=bdy, mouth=mouth, open=op, corners=cor, look=look, blink=False, name=name)
    f.update(kw); return f

# ---------------------------------------------------------------- poses: the body and the leg joints (per side, s = +1 the frog's left)
def _pose(pose, s, P):
    """returns dict(body=[...ellipsoid specs], pivot=head pivot, legs: hip/knee/ankle/foot/fdir, arm: sh/el/wr/hdir)"""
    bw, bh, bl = P["build"]
    if pose in ("sit", "lookup", "lean"):
        body = [((0, 1.22, -.3), (1.12 * bw, .95 * bh, 1.38 * bl), -22), ((0, .92, -1.35), (1.08 * bw, .84 * bh, .95), -8),
                ((0, 1.15, .55), (.98 * bw, .85 * bh, .8), -25)]
        piv = (0, 1.62, .62)
        leg = dict(hip=(s * .78, .95, -1.45), knee=(s * 1.62, .72, -.15), ankle=(s * 1.25, .3, -1.72), foot=(s * 1.72, .1, -.62),
                   fdir=(s * .45, 0, 1.0), spread=1.0)
        arm = dict(sh=(s * .72, 1.18, .72), el=(s * 1.0, .72, .86), wr=(s * .86, .16, 1.28), hdir=(s * .35, 0, 1.0))
    elif pose == "flat":        # belly flat, legs splayed (dazed after the fall)
        body = [((0, .72, -.35), (1.28 * bw, .66 * bh, 1.45 * bl), -3), ((0, .6, -1.4), (1.15 * bw, .6 * bh, .95), 0),
                ((0, .72, .55), (1.05 * bw, .62 * bh, .8), -4)]
        piv = (0, 1.05, .72)
        leg = dict(hip=(s * .85, .62, -1.45), knee=(s * 2.15, .38, -1.05), ankle=(s * 2.55, .2, -2.35), foot=(s * 3.05, .08, -3.15),
                   fdir=(s * .55, 0, -1.0), spread=1.15)
        arm = dict(sh=(s * .8, .72, .72), el=(s * 1.5, .4, 1.0), wr=(s * 1.95, .12, 1.55), hdir=(s * .8, 0, .6))
    elif pose == "lounge":      # C1: belly flat on the rim, legs tucked, hands under the chin
        body = [((0, .8, -.4), (1.22 * bw, .74 * bh, 1.42 * bl), -6), ((0, .66, -1.4), (1.12 * bw, .66 * bh, .95), 0),
                ((0, .8, .55), (1.02 * bw, .7 * bh, .8), -8)]
        piv = (0, 1.12, .72)
        leg = dict(hip=(s * .8, .7, -1.45), knee=(s * 1.55, .48, -.35), ankle=(s * 1.3, .22, -1.75), foot=(s * 1.75, .08, -.85),
                   fdir=(s * .5, 0, 1.0), spread=.9)
        arm = dict(sh=(s * .75, .78, .75), el=(s * 1.15, .38, .75), wr=(s * .62, .12, 1.42), hdir=(s * .1, 0, 1.0))
    elif pose == "lifted":      # hanging under a balloon sac: legs dangling and paddling
        body = [((0, 1.22, -.3), (1.05 * bw, .95 * bh, 1.3 * bl), -48), ((0, .7, -1.05), (1.0 * bw, .84 * bh, .9), -40),
                ((0, 1.25, .5), (.95 * bw, .85 * bh, .8), -50)]
        piv = (0, 1.72, .55)
        ph = P.get("_paddle", 0.0); k = 1 if s > 0 else -1; sw = math.sin(ph * math.pi + (0 if s > 0 else math.pi))
        leg = dict(hip=(s * .7, .55, -1.2), knee=(s * 1.15, -.35 + .25 * sw, -1.0 + .3 * sw), ankle=(s * 1.0, -1.25 + .2 * sw, -1.35 - .2 * sw),
                   foot=(s * 1.15, -1.95 + .15 * sw, -1.0), fdir=(s * .3, -.8, .5), spread=1.2)
        arm = dict(sh=(s * .7, 1.05, .62), el=(s * 1.05, .45, .85 - .25 * sw), wr=(s * .95, -.15, 1.1 + .2 * sw), hdir=(s * .3, -.7, .6))
    elif pose == "leap":        # stretched out in the air, hind legs straight back
        body = [((0, 1.4, -.3), (1.0 * bw, .85 * bh, 1.55 * bl), 0), ((0, 1.35, -1.55), (.95 * bw, .78 * bh, .9), 0),
                ((0, 1.42, .6), (.95 * bw, .8 * bh, .8), 0)]
        piv = (0, 1.62, .9)
        leg = dict(hip=(s * .7, 1.3, -1.75), knee=(s * 1.05, 1.15, -3.2), ankle=(s * .95, 1.05, -4.55), foot=(s * 1.05, 1.0, -5.3),
                   fdir=(s * .25, 0, -1.0), spread=1.2)
        arm = dict(sh=(s * .72, 1.2, .8), el=(s * 1.0, .8, 1.25), wr=(s * .95, .62, 2.0), hdir=(s * .25, -.2, 1.0))
    elif pose == "splat":       # spread-eagled (on a wall / belly up): every leg out in the body plane
        body = [((0, .62, -.3), (1.3 * bw, .55 * bh, 1.5 * bl), 0), ((0, .55, -1.45), (1.18 * bw, .5 * bh, .95), 0),
                ((0, .62, .6), (1.05 * bw, .52 * bh, .8), 0)]
        piv = (0, .95, .95)
        leg = dict(hip=(s * .85, .55, -1.5), knee=(s * 2.2, .45, -2.0), ankle=(s * 2.35, .3, -3.25), foot=(s * 2.95, .2, -3.95),
                   fdir=(s * .5, 0, -1.0), spread=1.25)
        arm = dict(sh=(s * .82, .6, .7), el=(s * 1.75, .45, 1.05), wr=(s * 2.25, .3, 1.75), hdir=(s * .7, 0, .8))
    elif pose == "lockin":      # low crouch, coiled, ready to spring
        body = [((0, .98, -.35), (1.16 * bw, .86 * bh, 1.4 * bl), -12), ((0, .78, -1.38), (1.1 * bw, .78 * bh, .95), -4),
                ((0, .95, .52), (1.0 * bw, .78 * bh, .8), -14)]
        piv = (0, 1.3, .7)
        leg = dict(hip=(s * .8, .8, -1.45), knee=(s * 1.75, .62, -.25), ankle=(s * 1.3, .24, -1.8), foot=(s * 1.85, .08, -.72),
                   fdir=(s * .5, 0, 1.0), spread=1.05)
        arm = dict(sh=(s * .74, .95, .72), el=(s * 1.12, .5, .82), wr=(s * .92, .12, 1.32), hdir=(s * .35, 0, 1.0))
    else:
        raise ValueError(pose)
    return body, piv, leg, arm

# ---------------------------------------------------------------- the model
class Frog:
    """Frog(kind, pose='sit', head=(yaw, pitch, roll), face=FACE(...), sac=0..2.2 (0 none, .55 shout, 1 balloon = head size,
    1.9 bigger than the body), sac_empty=False (C1's limp bag), joints={...} (override any leg joint: e.g. {'L': dict(knee=(..)),
    'armR': dict(wr=(..))}), paddle=0..1 (lifted pose), mud=0..1 (sunk: the mud plane at that fraction of the body height), seed.
    kind: 'frog2', 'frog1', 'c1'..'c6' or a SPECIES-like dict."""
    def __init__(self, kind="frog2", pose="sit", head=(0, 0, 0), face=None, sac=0.0, sac_empty=False, joints=None, paddle=0.0,
                 mud=0.0, seed=0, ink=None):
        self.P = dict(SPECIES[kind]) if isinstance(kind, str) else dict(kind)
        self.kind = kind if isinstance(kind, str) else "custom"
        self.P["_paddle"] = paddle
        self.pose, self.head, self.sac, self.sac_empty, self.joints, self.mud, self.seed = pose, head, sac, sac_empty, joints or {}, mud, seed
        self.face = face or FACE("calm")
        self.build()

    def build(self):
        P = self.P; hw, hh, hl = P["head"]
        prims = []
        body, piv, _, _ = _pose(self.pose, 1, P)
        for c, ax, tilt in body:
            prims.append(E(c, ax, "trunk", "body", _rot(0, tilt, 0)))
        if P.get("tail"):
            prims.append(E((0, .62, -2.2), (.28, .24, .62), "trunk", "tail", _rot(0, 18, 0)))
        # the head, built about its pivot then turned (yaw, pitch, roll) and placed at the pose's pivot
        HR = _rot(*self.head); self.HR = HR; self.piv = np.array(piv, float)
        B0 = np.array((0, 1.5, .6))                     # the head was modelled with its pivot here
        def hp(p): return self.piv + HR @ (np.array(p, float) - B0)
        def hE(c, ax, part, R=None, grp="trunk"):
            R0 = np.eye(3) if R is None else R
            return dict(c=hp(c), A=HR @ R0 * np.array(ax, float)[None, :], grp=grp, part=part)
        self.hp = hp
        jw = P.get("jowl", 1.0)
        self.head_ell = [((0, 1.9, 1.02), (1.22 * hw, .64 * hh, 1.05 * hl)), ((0, 1.8, 1.7), (.86 * hw, .5 * hh, .62 * hl)),
                         ((0, 1.5, 1.0), (1.12 * hw * jw, .52 * hh * (1 + (jw - 1) * .6), .98 * hl))]
        prims += [hE(self.head_ell[0][0], self.head_ell[0][1], "head"), hE(self.head_ell[1][0], self.head_ell[1][1], "head"),
                  hE(self.head_ell[2][0], self.head_ell[2][1], "jaw")]
        er = .45 * P["eye"]; self.er = er
        self.eyes = []
        for s in (1, -1):
            ec = (s * .68 * hw, 2.32 + (er - .45) * .5, 1.22 * hl)
            prims.append(hE(ec, (er, er, er), "eye", grp="eye"))
            self.eyes.append((s, hp(ec)))
            # the lid skin around the eye's base (a ring that hides the eye's lower half in the head)
            prims.append(hE((s * .62 * hw, 2.12, 1.12 * hl), (er * .95, er * .62, er * 1.02), "head"))
            if P.get("ridge"):     # the toad's heavy brow ridge and the parotoid gland behind the eye
                prims.append(hE((s * .66 * hw, 2.55, 1.15 * hl), (er * 1.05, er * .32, er * .9), "head", _rot(0, 0, -s * 8)))
                prims.append(hE((s * .82 * hw, 2.12, .25), (.38, .3, .62), "head", _rot(s * 12, 0, 0)))
        # the vocal sac under the chin
        self.sac_r = 0.0
        if self.sac_empty:
            prims.append(hE((0, 1.08, 1.45), (.78 * hw, .45, .5), "sac", grp="sac"))
            self.sac_c = hp((0, 1.08, 1.45)); self.sac_r = .6
        elif self.sac > .05:
            r = hw * (.35 + .62 * self.sac); self.sac_r = r
            c = (0, 1.38 - r * .82, 1.5 + r * .32)
            prims.append(hE(c, (r * 1.02, r, r * .96), "sac", grp="sac")); self.sac_c = hp(c)
        # face anchors (head-local -> frog frame)
        self.tymp = [(s, hp(self.surf((0, 1.98, .42 * hl), (s, .05, -.12), .01)), HR @ unit(np.array((s * 1.0, .12, -.3)))) for s in (1, -1)]
        self.nose = [hp(self.surf((s * .2 * hw, 1.85, 1.7 * hl), (s * .3, .75, .6), .0)) for s in (1, -1)]
        self.mouth_y = 1.6; self.mouth_zc = 1.08 * hl; self.HW = hw; self.HL = hl
        # legs
        lp = P["leg"]
        self.feet = []
        for s, nm in ((1, "L"), (-1, "R")):
            _, _, leg, arm = _pose(self.pose, s, P)
            leg = dict(leg); leg.update(self.joints.get(nm, {})); arm = dict(arm); arm.update(self.joints.get("arm" + nm, {}))
            g = "leg" + nm
            prims += tube(leg["hip"], leg["knee"], .5 * lp, .36 * lp, g, "thigh")
            prims += tube(leg["knee"], leg["ankle"], .34 * lp, .22 * lp, g, "shin")
            prims += tube(leg["ankle"], leg["foot"], .2 * lp, .15 * lp, g, "foot")
            fd = unit(np.array(leg["fdir"], float)); self._toes(prims, g, np.array(leg["foot"], float), fd, 5, .95 * lp * (1.0 + .15 * (self.kind == "c2")),
                                                                 leg.get("spread", 1.0), web=True)
            ga = "arm" + nm
            prims += tube(arm["sh"], arm["el"], .3 * lp, .24 * lp, ga, "arm")
            prims += tube(arm["el"], arm["wr"], .23 * lp, .17 * lp, ga, "arm")
            hd = unit(np.array(arm["hdir"], float)); self._toes(prims, ga, np.array(arm["wr"], float), hd, 4, .55 * lp, 1.0, web=False)
        self.prims = prims

    def surf(self, o, v, out=.015):
        """the head's outer surface (modelled coords) from inside point o along direction v"""
        o = np.array(o, float); v = unit(np.array(v, float)); tm = 0.0
        for c, ax in self.head_ell:
            c = np.array(c, float); ax = np.array(ax, float)
            oo = (o - c) / ax; vv = v / ax
            a = vv @ vv; b = 2 * oo @ vv; cc = oo @ oo - 1
            disc = b * b - 4 * a * cc
            if disc > 0:
                t = (-b + math.sqrt(disc)) / (2 * a)
                if t > tm and cc < 0: tm = t
        return o + v * (tm + out)

    def _toes(self, prims, g, F, fd, n, ln, spread, web):
        P = self.P; pad = .11 * P["pad"]; tips = []
        up = np.array([0, 1.0, 0]) if abs(fd[1]) < .9 else np.array([1.0, 0, 0])
        side = unit(np.cross(up, fd)); upn = unit(np.cross(fd, side))
        angs = np.linspace(-48, 48, n) * spread if n == 5 else np.linspace(-55, 55, n) * spread
        lens = [.62, .85, 1.0, .9, .7] if n == 5 else [.7, 1.0, 1.0, .75]
        for a, lk in zip(angs, lens):
            d = unit(fd * math.cos(math.radians(a)) + side * math.sin(math.radians(a)))
            tip = F + d * ln * lk - upn * .03
            prims += tube(F + d * .1, tip, .085 * (ln / .95) ** .3 * P["leg"], .06 * P["leg"], g, "toe", n=2)
            prims.append(E(tip + d * pad * .4, (pad, pad * .8, pad), g, "pad"))
            tips.append(tip)
        if web: self.feet.append((g, F, tips, upn))

    # ---------------------------------------------------------------- the ray-cast
    def render(self, cam, M=None, ss=1.0):
        """ray-cast the model through cam. M = (origin, R 3x3 or heading deg, scale) places the frog frame in the world.
        Returns a dict of per-pixel buffers in a screen box (x0, y0): zb, pid, n (world), loc (frog frame), grp names, etc."""
        if M is None: M = ((0, 0, 0), 0.0, 1.0)
        O = np.array(M[0], float); Rm = M[1]; sc = float(M[2])
        Rw = _rot(Rm, 0, 0) if np.isscalar(Rm) else np.asarray(Rm, float)
        self.O, self.Rw, self.sc = O, Rw, sc
        def Wp(p): return O + Rw @ (np.asarray(p, float) * sc)
        self.Wp = Wp
        prims = []
        for pr in self.prims:
            prims.append(dict(pr, cw=Wp(pr["c"]), Aw=Rw @ pr["A"] * sc))
        # webbing planes
        webs = []
        for g, F, tips, upn in self.feet:
            pts = [F]
            for i, t in enumerate(tips):
                pts.append(t)
                if i < len(tips) - 1:
                    m = (t + tips[i + 1]) / 2; pts.append(F + (m - F) * .68)
            webs.append((g, [Wp(p) for p in pts], Rw @ upn))
        # screen box
        boxes = []
        for pr in prims:
            if cam.depth(pr["cw"]) < .05: pr["box"] = None; continue
            r = float(np.max(np.linalg.norm(pr["Aw"], axis=0)))
            x, y = cam.pt(pr["cw"]); rp = cam.rad(pr["cw"], r) * 1.15 + 3
            pr["box"] = (x - rp, y - rp, x + rp, y + rp); boxes.append(pr["box"])
        if not boxes: return None
        X0 = int(max(-40, math.floor(min(b[0] for b in boxes)))); Y0 = int(max(-40, math.floor(min(b[1] for b in boxes))))
        X1 = int(min(W + 40, math.ceil(max(b[2] for b in boxes)))); Y1 = int(min(H + 40, math.ceil(max(b[3] for b in boxes))))
        if X1 - X0 < 4 or Y1 - Y0 < 4: return None
        h, w = Y1 - Y0, X1 - X0
        yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float64) + .5
        d = (cam.fwd[None, None, :] + ((xx - cam.cx) / cam.f)[..., None] * cam.r[None, None, :] - ((yy - cam.cy) / cam.f)[..., None] * cam.u[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = cam.e
        zb = np.full((h, w), np.inf); pid = np.full((h, w), -1, np.int32); N = np.zeros((h, w, 3))
        for i, pr in enumerate(prims):
            if pr["box"] is None: continue
            bx0, by0, bx1, by1 = pr["box"]
            sx0, sy0 = max(0, int(bx0) - X0), max(0, int(by0) - Y0); sx1, sy1 = min(w, int(bx1) + 2 - X0), min(h, int(by1) + 2 - Y0)
            if sx1 <= sx0 or sy1 <= sy0: continue
            Ai = np.linalg.inv(pr["Aw"])
            o = Ai @ (e - pr["cw"]); dd = d[sy0:sy1, sx0:sx1] @ Ai.T
            a = np.einsum("ijk,ijk->ij", dd, dd); b = 2 * dd @ o; c = o @ o - 1
            if c < 0: continue
            disc = b * b - 4 * a * c; ok = disc > 0
            t = np.where(ok, (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a), np.inf)
            sub = zb[sy0:sy1, sx0:sx1]; win = ok & (t > 0) & (t < sub)
            if not win.any(): continue
            sub[win] = t[win]; pid[sy0:sy1, sx0:sx1][win] = i
            q = o[None, :] + dd[win] * t[win][:, None]
            nn = q @ Ai          # A^-T q
            nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12
            N[sy0:sy1, sx0:sx1][win] = nn
        # webbing: ray-plane hits inside the projected fan
        WEB0 = len(prims)
        for wi, (g, pts, nrm) in enumerate(webs):
            sp = [cam.pt(p) for p in pts]
            m = rast(spline([sp[0]] + sp[1:] + [sp[0]], closed=True, t=.25), pad=2)
            n0 = unit(nrm); P0 = pts[0]
            den = d @ n0; t = ((P0 - e) @ n0) / np.where(np.abs(den) < 1e-6, 1e-6, den)
            mm = np.zeros((h, w), np.float32)
            x0m, y0m = m.x0 - X0, m.y0 - Y0
            a0x, a0y = max(0, x0m), max(0, y0m); a1x, a1y = min(w, x0m + m.a.shape[1]), min(h, y0m + m.a.shape[0])
            if a1x > a0x and a1y > a0y: mm[a0y:a1y, a0x:a1x] = m.a[a0y - y0m:a1y - y0m, a0x - x0m:a1x - x0m]
            win = (mm > .5) & (t > 0) & (t < zb - .002 * sc)
            zb[win] = t[win]; pid[win] = WEB0 + wi
            nf = n0 if (n0 @ (e - P0)) > 0 else -n0
            N[win] = nf
        self.prims_w = prims; self.webs = webs
        groups = [pr["grp"] for pr in prims] + [g for g, _, _ in webs]
        parts = [pr["part"] for pr in prims] + ["web"] * len(webs)
        hit = pid >= 0
        P = e[None, None, :] + d * np.where(hit, zb, 0)[..., None]
        loc = ((P - O) @ Rw) / sc           # frog frame
        return dict(x0=X0, y0=Y0, w=w, h=h, zb=zb, pid=pid, n=N, P=P, loc=loc, d=d, groups=groups, parts=parts, hit=hit, cam=cam)

    # ---------------------------------------------------------------- paint
    def paint(self, pl, cam, M=None, Lw=(-.6, .45, -.65), fill=(0, .25, 1.0), fill_k=.75, rim=None, rim_k=1.0, ink=None,
              glow=None, mud_col=None, detail=1.0, sat=1.0, tint=None):
        """paint the frog onto Plane pl through cam. Lw: world direction TO the key light (the sun, usually behind: back light);
        fill: camera-space direction of the warm front fill (x right, y down, z to the viewer), fill_k its strength;
        rim: rim colour (default the species' rim), glow: (colour, k) light through thin skin and sacs (back-lit);
        tint: optional (colour, k) multiplied over everything (light colour of the scene).
        Returns an info dict (screen points: eyes, head, mouth, sac, the alpha box)."""
        R = self.render(cam, M)
        if R is None: return None
        Pp = self.P; x0, y0, h, w = R["x0"], R["y0"], R["h"], R["w"]
        pid, hit, N = R["pid"], R["hit"], R["n"]
        groups, parts = R["groups"], R["parts"]
        gid = np.full(pid.shape, "", object)
        grp_of = np.array(groups + [""], object)[np.where(hit, pid, len(groups))]
        part_of = np.array(parts + [""], object)[np.where(hit, pid, len(parts))]
        trunk = (grp_of == "trunk"); eye = (grp_of == "eye"); sac = (grp_of == "sac")
        # head size on screen sets blur radii and ink
        hpx = cam.rad(self.Wp(self.hp((0, 1.9, 1.0))), 1.22 * self.HW * self.sc)
        self.hpx = hpx
        inkw = ink if ink is not None else float(np.clip(hpx * .065, 4.5, 11.0))          # house ink: thick and even (6-9 px on a hero)
        # ---- blend the trunk into one soft form (closing + normalised blur of the normals)
        Nc = np.stack([N @ cam.r, -(N @ cam.u), -(N @ cam.fwd)], -1).astype(np.float32)     # camera space: x right, y down, z to viewer
        def smooth_group(msk, sig, close=0):
            m = msk.astype(np.float32)
            if close > 1:
                k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * close + 1, 2 * close + 1))
                mc = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
            else: mc = m
            wsum = cv2.GaussianBlur(m, (0, 0), sig) + 1e-6
            out = np.stack([cv2.GaussianBlur(Nc[..., i] * m, (0, 0), sig) / wsum for i in range(3)], -1)
            out /= np.linalg.norm(out, axis=2, keepdims=True) + 1e-6
            return mc > .5, out
        tclose, tN = smooth_group(trunk, max(1.5, hpx * .09), int(hpx * .07))
        newpix = tclose & ~hit
        # pixels filled by the closing take the trunk's look; legs in front keep theirs
        Nn = Nc.copy(); Nn[trunk] = tN[trunk]; Nn[newpix] = tN[newpix]
        grp_of = np.where(newpix, "trunk", grp_of); part_of = np.where(newpix, "body", part_of)
        for g in set(groups):
            if g.startswith("leg") or g.startswith("arm"):
                gm = (grp_of == g)
                if gm.any():
                    _, gN = smooth_group(gm, max(1.0, hpx * .025))
                    Nn[gm] = gN[gm]
        if sac.any():
            _, sN = smooth_group(sac, max(1.0, hpx * .02)); Nn[sac] = sN[sac]
        alpha = (hit | newpix).astype(np.float32)
        # fill the local coords of new pixels from their neighbours
        loc = R["loc"].copy()
        if newpix.any():
            m = hit & (grp_of == "trunk"); wsum = cv2.GaussianBlur(m.astype(np.float32), (0, 0), max(2, hpx * .08)) + 1e-6
            for i in range(3):
                v = cv2.GaussianBlur((loc[..., i] * m).astype(np.float32), (0, 0), max(2, hpx * .08)) / wsum
                loc[..., i] = np.where(newpix, v, loc[..., i])
        # ---- albedo
        alb = self._albedo(loc, grp_of, part_of, Nn, R, cam, hpx)
        # ---- shade
        L = np.array(cam.light(Lw), np.float32)
        nx, ny, nz = Nn[..., 0], Nn[..., 1], Nn[..., 2]
        ndl = nx * L[0] + ny * L[1] + nz * L[2]
        s = D.smoothstep(-.7, 1.0, ndl)[..., None]
        grad = .55                                                  # v3b: a soft gradient inside the form (light to shade), under sharp ink
        lit = alb * (1 - grad * .32 + grad * .5 * s)
        hard = D.smoothstep(.06 - .03, .06 + .03, ndl)[..., None]          # ONE core shadow, a clean shape
        shm = np.array((.74, .67, .74), np.float32)
        shadow = alb * shm * (.86 + .22 * D.smoothstep(-1.0, .1, ndl)[..., None])      # the shade side deepens away from the terminator
        F = D.norm3(fill); ff = np.clip(nx * F[0] + ny * F[1] + nz * F[2], 0, 1)[..., None]
        shadow = shadow + alb * np.array(D.C("#ffd9b0"), np.float32) * ff * fill_k * .22
        lit = lit + alb * np.array(D.C("#ffd9b0"), np.float32) * ff * fill_k * .06
        out = shadow * (1 - hard) + lit * hard
        # contact / occlusion: the body darkens where a limb presses on it, and under the jaw
        limb_m = (np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm")).astype(np.float32)
        if limb_m.any():
            occ = cv2.GaussianBlur(limb_m, (0, 0), max(2.0, hpx * .07)) * (1 - limb_m) * (grp_of == "trunk")
            out = out * (1 - np.clip(occ * .55, 0, .35))[..., None] * np.array([1, .97, 1.0], np.float32) ** occ[..., None]
        # bounce from below (moss / mud): cool-green on the undersides
        bb = np.clip(ny, 0, 1)[..., None] * (1 - hard) * .0
        out = out + (np.array(D.C("#7a9a7a"), np.float32) * alb - out * .2) * bb
        # translucency (glass frog skin, sacs): the back light through thin skin
        gcol, gk = glow if glow is not None else (Pp.get("rim", "#ffd890"), .0)
        trans = Pp.get("trans", 0.0)
        back = np.clip(-(nx * L[0] + ny * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * 0 + np.clip(-L[2], 0, 1)
        if trans:
            t_ = (trans * (.35 + .65 * (1 - np.abs(nz)) ** 1.5))[..., None] * (trunk | (grp_of == "trunk"))[..., None]
            out = out + (np.array(D.C(gcol), np.float32) * .9 - out) * np.clip(t_ * (.4 + .6 * back)[..., None], 0, .75)
        if sac.any():
            st = ((.25 + .75 * (1 - np.abs(nz)) ** 1.2) * (.45 + .55 * back))[..., None] * sac[..., None] * (.55 + .5 * max(gk, .3))
            out = out + (np.array(D.C(gcol), np.float32) - out) * np.clip(st, 0, .8) * .35
        # wet gloss: a soft spec from the fill side + a hot one from the key
        for Ld, k, pw in ((L, Pp.get("gloss", .25) * .5, 30),):          # cel: one small wet highlight from the key
            Hh = D.norm3(np.array(Ld, np.float32) + np.array([0, 0, 1.0], np.float32))
            sp = np.clip(nx * Hh[0] + ny * Hh[1] + nz * Hh[2], 0, 1) ** pw
            sp = cv2.GaussianBlur((sp > .76).astype(np.float32), (0, 0), .8) * (~eye) * (~sac)          # cel: a crisp-edged highlight shape (the sac has its own)
            sp = sp * np.where(np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm"), 0.0, 1.0)
            out = out + (1 - out) * sp[..., None] * min(1.0, k * 3.2) * detail
        # rim (screen direction toward the light), measured from the silhouette
        rimc = np.array(D.C(rim or Pp.get("rim", RIM)), np.float32)
        rd = np.array([L[0], L[1]], np.float32); rdn = rd / (np.linalg.norm(rd) + 1e-6)
        nl = np.hypot(nx, ny) + 1e-6
        side = np.clip((nx * rdn[0] + ny * rdn[1]) / nl, 0, 1)
        dist = cv2.distanceTransform((alpha > .5).astype(np.uint8), cv2.DIST_L2, 5)
        rpx = max(2.5, hpx * .035)
        band = cv2.GaussianBlur((dist - inkw * .5 < rpx).astype(np.float32), (0, 0), .8)      # the rim: a clean line of light
        rimk = (D.smoothstep(.1, .7, side) * band * rim_k * (.55 + .45 * np.clip(-L[2] + .3, 0, 1)))[..., None]
        out = out + (rimc - out) * np.clip(rimk, 0, 1)
        # ---- the eyes (iris, horizontal pupil, 3D lids)
        out = self._eyes(out, R, Nn, eye, cam, hpx, inkw)
        if tint is not None:
            out = out * (1 - tint[1]) + out * np.array(D.C(tint[0]), np.float32) * tint[1]
        if sat != 1.0:
            l_ = D.lum(out)[..., None]; out = l_ + (out - l_) * sat
        out = np.clip(out, 0, .985)
        # cel: fill pin-holes in the silhouette (seams between limbs and body) so the ink does not ring them as dots
        hk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        holes = (cv2.morphologyEx((alpha > .5).astype(np.uint8), cv2.MORPH_CLOSE, hk) > 0) & (alpha <= .5)
        if holes.any():
            wv = cv2.GaussianBlur((alpha > .5).astype(np.float32), (0, 0), 2.0) + 1e-6
            fillc = np.stack([cv2.GaussianBlur((out[..., i] * (alpha > .5)).astype(np.float32), (0, 0), 2.0) / wv for i in range(3)], -1)
            out = np.where(holes[..., None], fillc, out); alpha = np.where(holes, 1.0, alpha).astype(np.float32)
        # ---- composite: soft edge, then the overlays and the ink
        a = alpha.copy()
        a = cv2.GaussianBlur(a, (0, 0), .6) * (a > 0) + (a > 0) * 0
        a = np.clip(cv2.GaussianBlur(alpha, (0, 0), .55), 0, 1)
        m = Mask(a, x0, y0)
        pl.over_box(m, out.astype(np.float32), a)
        info = dict(box=(x0, y0, x0 + w, y0 + h), hpx=hpx, ink=inkw, mask=m)
        self._overlays(pl, R, cam, hpx, inkw, alpha, info)
        # internal edges: a depth jump between groups
        zb = np.where(hit, R["zb"], np.nan)
        zf = np.nan_to_num(zb, nan=1e9)
        dz = np.maximum(np.abs(np.diff(zf, axis=1, append=zf[:, -1:])), np.abs(np.diff(zf, axis=0, append=zf[-1:, :])))
        zr = np.nanmedian(zb) if np.isfinite(zb).any() else 1.0
        gchg = np.zeros_like(hit)
        gi = np.array([hash(g) % 100000 for g in groups] + [-1])[np.where(hit, pid, len(groups))]
        gchg[:, :-1] |= gi[:, :-1] != gi[:, 1:]; gchg[:-1, :] |= gi[:-1, :] != gi[1:, :]
        edge = (dz > zr * .018) & hit & gchg & (grp_of != "eye")
        # cel: a clean inner line where a limb crosses the body (from a smoothed limb mask, so it is solid, not dotted)
        limb = (np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm")).astype(np.float32)
        if limb.any():
            ls = cv2.GaussianBlur(limb, (0, 0), max(1.2, inkw * .3)) > .5
            ring = cv2.dilate(ls.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))).astype(bool) & ~ls
            edge = edge | (ring & (grp_of == "trunk") & (alpha > .5))
        if edge.any():
            k = max(1, int(round(inkw * .38)))
            em = cv2.dilate(edge.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))).astype(np.float32)
            em = cv2.GaussianBlur(em, (0, 0), .7) * (alpha > 0)
            mm = Mask(em, x0, y0)
            pl.over_box(mm, np.broadcast_to(np.array(INK_W, np.float32), em.shape + (3,)), em * .9)
        # eye outlines
        if eye.any():
            ink_mask(pl, Mask(eye.astype(np.float32), x0, y0), inkw * .55, INK_W)
        # the silhouette
        ink_mask(pl, Mask(alpha, x0, y0), inkw, INK_W)
        return info

    def _albedo(self, loc, grp_of, part_of, Nn, R, cam, hpx):
        Pp = self.P; h, w = grp_of.shape
        back = np.array(D.C(Pp["back"]), np.float32); belly = np.array(D.C(Pp["belly"]), np.float32)
        mark = np.array(D.C(Pp["mark"]), np.float32); toe = np.array(D.C(Pp["toe"]), np.float32)
        out = np.zeros((h, w, 3), np.float32) + back
        x, y, z = loc[..., 0], loc[..., 1], loc[..., 2]
        # head-local coordinates (undo the head turn) for the jaw line and the mask stripe
        B0 = np.array((0, 1.5, .6))
        hl_ = (loc - self.piv[None, None, :]) @ self.HR + B0[None, None, :]
        hx, hy, hz = hl_[..., 0], hl_[..., 1], hl_[..., 2]
        trunk = grp_of == "trunk"; legs = np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm")
        # belly + throat: the underside of the body and the head below the lip line
        Rb = self.Rw
        # world-normal -> frog-frame normal (for "underside")
        Nw = np.stack([Nn[..., 0], Nn[..., 1], Nn[..., 2]], -1)
        nw = Nw[..., 0:1] * cam.r - Nw[..., 1:2] * cam.u - Nw[..., 2:3] * cam.fwd
        nl = nw @ Rb
        under = D.smoothstep(-.4, -.46, nl[..., 1])                      # cel: a clean belly edge, not a blend
        throat = D.smoothstep(self.mouth_y - .06, self.mouth_y - .1, hy) * D.smoothstep(.55, .65, hz)
        bel = np.clip(np.maximum(under, throat), 0, 1) * trunk
        out = out * (1 - bel[..., None]) + belly * bel[..., None]
        # flank colour (tree frog: blue flanks)
        if Pp.get("flank"):
            fl = D.smoothstep(.55, .95, np.abs(nl[..., 0])) * D.smoothstep(1.4, .6, y) * trunk * (1 - bel) * (z < .6)
            out = out * (1 - fl[..., None]) + np.array(D.C(Pp["flank"]), np.float32) * fl[..., None]
        # spots on the back (3D positions on the body)
        rng = np.random.default_rng(7 + self.seed)
        nsp = Pp.get("spots", 0)
        if nsp:
            sm = np.zeros((h, w), np.float32)
            for i in range(nsp):
                c = np.array([rng.uniform(-1.0, 1.0), rng.uniform(1.0, 2.0), rng.uniform(-1.9, .6)])
                r = rng.uniform(.18, .32) * (1.25 if Pp.get("big_spots") else 1.0)
                dd = np.sqrt((x - c[0]) ** 2 + ((y - c[1]) * .5) ** 2 + (z - c[2]) ** 2)
                sm = np.maximum(sm, D.smoothstep(r, r * .93, dd))          # cel: crisp spot shapes
            if Pp.get("big_spots"):     # dart frog: spots on the head too
                for i in range(6):
                    c = np.array([rng.uniform(-1.0, 1.0), rng.uniform(1.9, 2.3), rng.uniform(.4, 1.8)])
                    dd = np.sqrt((hx - c[0]) ** 2 + ((hy - c[1]) * .6) ** 2 + (hz - c[2]) ** 2)
                    sm = np.maximum(sm, D.smoothstep(.2, .186, dd))
            sm = sm * trunk * (1 - bel * .8)
            out = out * (1 - sm[..., None] * .85) + mark * sm[..., None] * .85
        # leg cross-bands
        if Pp.get("spots", 0) and not Pp.get("big_spots"):
            for pr_i in range(1):
                pass
        lgm = legs & ~np.isin(part_of, ["toe", "pad", "web"])
        if lgm.any():
            bands = (np.sin((x * 1.7 + z * 2.6) * 2.2) > .55) * lgm * (nl[..., 1] > -.1) * (self.kind == "frog2")
            bands = cv2.GaussianBlur(bands.astype(np.float32), (0, 0), .7)
            out = out * (1 - bands[..., None] * .55) + mark * bands[..., None] * .55
            und = D.smoothstep(-.3, -.36, nl[..., 1]) * lgm
            out = out * (1 - und[..., None] * .8) + belly * und[..., None] * .8
        # toes, pads and webbing
        tm = np.isin(part_of, ["toe", "pad", "web"]) | (np.isin(part_of, ["foot"]) & (self.kind == "frog2"))
        tcol = toe
        out = np.where(tm[..., None], tcol, out)
        out = np.where((part_of == "web")[..., None], tcol * np.array([.9, .82, .8], np.float32), out)
        out = np.where((part_of == "pad")[..., None], np.clip(tcol * 1.12 + .04, 0, .97), out)
        # the mask stripe (frog 2): from behind the eye over the tympanum, dark brown
        if Pp.get("mask"):
            for s in (1, -1):
                a = np.array([s * .7 * self.HW, 2.15, 1.25]); b = np.array([s * 1.18 * self.HW, 1.86, -.05])
                ab = b - a; t = np.clip(((hx - a[0]) * ab[0] + (hy - a[1]) * ab[1] + (hz - a[2]) * ab[2]) / (ab @ ab), 0, 1)
                dd = np.sqrt((hx - a[0] - ab[0] * t) ** 2 + (hy - a[1] - ab[1] * t) ** 2 + (hz - a[2] - ab[2] * t) ** 2)
                st = D.smoothstep(.3, .2, dd) * trunk * (1 - bel)
                out = out * (1 - st[..., None]) + np.array(D.C(Pp["mask"]), np.float32) * st[..., None]
        # a pale lip line along the jaw (the upper lip edge)
        lip = D.smoothstep(.07, .0, np.abs(hy - (self.mouth_y + .05))) * D.smoothstep(.5, 1.0, hz) * trunk * .0
        # glass frog: lighter, with a hint of the inside showing (the moss glows through)
        if Pp.get("trans"):
            out = out * .92 + .06
        # toad warts: darker freckles with a pale top
        if Pp.get("warts"):
            wm = np.zeros((h, w), np.float32)
            for i in range(Pp["warts"]):
                c = np.array([rng.uniform(-1.3, 1.3), rng.uniform(.9, 2.5), rng.uniform(-2.0, 1.5)])
                dd = np.sqrt((x - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2)
                wm = np.maximum(wm, D.smoothstep(.17, .1, dd))
            wm *= trunk * (1 - bel)
            out = out * (1 - wm[..., None] * .5) + np.array(D.C("#5a5244"), np.float32) * wm[..., None] * .5
            self._warts = wm
        else: self._warts = None
        # mud on the lower body
        if self.mud > 0:
            mu = D.smoothstep(.35 + self.mud * 1.6, .1 + self.mud * 1.6, y)
            out = out * (1 - mu[..., None] * .75) + np.array(D.C("#4a3a2a"), np.float32) * mu[..., None] * .75
        sac = grp_of == "sac"
        if sac.any():
            sc_ = np.clip(belly * 1.04 + .03, 0, .96)
            out = np.where(sac[..., None], sc_, out)
        return out

    def _eyes(self, out, R, Nn, eye, cam, hpx, inkw):
        if not eye.any(): return out
        Pp = self.P; f = self.face
        lid = f["lid"] if f["lid"] is not None else Pp["lid"]
        if f.get("blink"): lid = 1.0
        if Pp.get("lid", 0) >= 1.0 and f["lid"] is None: lid = 1.0
        N = R["n"]; pid = R["pid"]
        iris = np.array(D.C(Pp["iris"]), np.float32); irisd = np.array(D.C(Pp["iris_dk"]), np.float32)
        skin = np.array(D.C(Pp["back"]), np.float32)
        Lc = D.norm3((-.3, -.5, .8))
        for s, ec in self.eyes:
            ecw = self.Wp(ec)
            # this eye's pixels: nearest eye centre
            P = R["P"]
            de = np.linalg.norm(P - ecw[None, None, :], axis=2)
            mine = eye & (de < self.er * self.sc * 1.2)
            if not mine.any(): continue
            n = N[mine]                                 # world normals
            HRw = self.Rw @ self.HR
            fwd = unit(HRw @ np.array([s * .55, .12, 1.0]))      # rest gaze: out and forward
            look = f.get("look", (0, 0))
            g = unit(fwd + HRw @ np.array([-s * 0 + look[0] * .8, look[1] * .75, 0]))
            up = HRw @ np.array([0, 1.0, 0])
            up = unit(up - (up @ g) * g)
            side = np.cross(g, up)
            # lid tilt: inner end down for + (angry). inner = toward the frog's centre line
            tilt = math.radians(f.get("tilt", 0)) * (1 if s > 0 else -1)
            upt = unit(up * math.cos(tilt) + side * math.sin(tilt))
            ng = n @ g; nu = n @ up; ns = n @ side; nut = n @ upt
            ir = D.smoothstep(.08, .16, ng)                      # the big gold iris
            col = irisd[None, :] * (1 - ir[:, None]) + iris[None, :] * ir[:, None]
            # darker ring toward the iris edge, a lighter flare below the pupil, fine dark veins
            ring = D.smoothstep(.5, .2, ng)
            col = col * (1 - .35 * ring[:, None])
            col = col + (np.array([1, .95, .7], np.float32) - col) * (D.smoothstep(-.1, -.45, nu) * ir * .18)[:, None]
            # pupil: horizontal (or vertical for the tree frog) dark lozenge
            if Pp["pupil"] == "h": pa, pb = ns / .5, nu / Pp.get("pup_h", .2)
            else: pa, pb = ns / .2, nu / .5
            pup = D.smoothstep(1.05, .9, np.sqrt(pa ** 2 + pb ** 2)) * D.smoothstep(.2, .4, ng)
            col = col * (1 - pup[:, None]) + np.array([.05, .04, .05], np.float32) * pup[:, None]
            # wet highlight (camera space)
            nc = np.stack([n @ cam.r, -(n @ cam.u), -(n @ cam.fwd)], -1)
            hl = np.clip(nc @ Lc, 0, 1) ** 60
            hl2 = np.clip(nc @ D.norm3((.35, .25, .9)), 0, 1) ** 140
            col = col + (1 - col) * (D.smoothstep(.45, .5, hl) * .97 + D.smoothstep(.55, .6, hl2) * .7)[:, None]
            # lids: the upper lid closes down (plane through the eye at height 1 - 2*lid along the tilted up), the lower lid a little
            lidcut = 1 - 2 * lid
            ul = D.smoothstep(lidcut - .012, lidcut + .012, nut) if lid > 0 else np.zeros_like(nut)
            ll = D.smoothstep(-.665, -.68, nu)
            lc = np.clip(skin * (.62 + .3 * np.clip(nc[:, 1] * -1 + .4, 0, 1))[:, None], 0, 1) if False else skin[None, :] * (.85 + .2 * np.clip(-nc[:, 1:2], 0, 1))
            k = np.clip(ul + ll, 0, 1)
            col = col * (1 - k[:, None]) + lc * k[:, None]
            # the lid line
            ln = np.exp(-((nut - lidcut) / .05) ** 2) * (lid > 0) * (lid < .98)
            ln = np.maximum(ln, np.exp(-((nu + .67) / .045) ** 2) * .7)
            if lid >= .98: ln = np.maximum(ln, np.exp(-((ns) / .06) ** 2) * 0 + np.exp(-((nut + .05) / .07) ** 2) * (np.abs(ns) < .9))
            col = col * (1 - ln[:, None] * .85) + np.array(INK_W, np.float32) * ln[:, None] * .85
            out[mine] = col
        return out

    def _overlays(self, pl, R, cam, hpx, inkw, alpha, info):
        """tympanum, nostrils, brows, mouth: 3D curves projected, kept only where the surface faces us and is not hidden"""
        Pp = self.P; f = self.face; zb = R["zb"]; x0, y0 = R["x0"], R["y0"]; h, w = zb.shape
        HRw = self.Rw @ self.HR
        def vis(pw, nw=None, tol=.04):
            if nw is not None and (unit(nw) @ unit(cam.e - pw)) < .05: return False
            sx, sy = cam.pt(pw); ix, iy = int(sx) - x0, int(sy) - y0
            if not (0 <= ix < w and 0 <= iy < h): return False
            dd = cam.depth(pw) / max(1e-6, (cam.fwd @ unit(pw - cam.e)))
            z = zb[max(0, iy - 1):iy + 2, max(0, ix - 1):ix + 2]
            return bool(np.isfinite(z).any() and dd <= np.nanmin(np.where(np.isfinite(z), z, np.nan)) + tol * self.sc * 3)
        alph_full = Mask(alpha, x0, y0).full()
        # tympanum: a round drum behind the eye (frog 2: under the brown mask, ringed and clear)
        for s, c, nrm in self.tymp:
            cw = self.Wp(c); nw = self.Rw @ nrm
            if not vis(cw, nw, .08): continue
            r = .27 * Pp["tymp"]
            u1, u2 = _perp(unit(nrm))
            pts = [cam.pt(self.Wp(c + (u1 * math.cos(t) + u2 * math.sin(t)) * r)) for t in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
            shp = poly(pts)
            base = D.mix(Pp.get("mask") or Pp["back"], "#ffffff", .12)
            pl.flat(shp, D.mix(base, Pp["back_sh"], .25), clip=alph_full)
            ctr = cam.pt(cw); rr = np.mean([math.hypot(p[0] - ctr[0], p[1] - ctr[1]) for p in pts])
            pl.add(ellipse(ctr[0] - rr * .3, ctr[1] - rr * .3, rr * .22, rr * .14, -30), "#ffffff", alpha=.5, blur=1.0, clip=alph_full)
            pl.ink(shp, max(1.5, inkw * .45), INK_W, clip=alph_full)
            pl.ink(poly([cam.pt(self.Wp(c + (u1 * math.cos(t) + u2 * math.sin(t)) * r * .55)) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)]),
                   max(1.0, inkw * .18), INK_W, alpha=.45, clip=alph_full)
        # nostrils
        for p in self.nose:
            pw = self.Wp(p)
            if vis(pw, HRw @ np.array([0, .6, .8])):
                x, y = cam.pt(pw); rr = max(1.2, hpx * .035)
                pl.flat(ellipse(x, y, rr * 1.2, rr * .8), INK_W, alpha=.8)
        # brows: a thick stroke on the eye bulge's top
        if f.get("brow") is not None and hpx > 18:
            for s, ec in self.eyes:
                er = self.er
                ang = f.get("brow", 0) + Pp.get("brow", 0) * .5
                dy = f.get("brow_dy", 0)
                inner = ec + np.array([-s * er * .75, er * (1.05 + dy) - math.sin(math.radians(ang)) * er * .42, -er * .1])
                mid = ec + np.array([-s * er * .05, er * (1.22 + dy), -er * .05])
                outer = ec + np.array([s * er * .72, er * (1.0 + dy) + math.sin(math.radians(ang)) * er * .32, -er * .25])
                hp = self.hp
                # ec is already a frog-frame point (placed): turn the offsets with the head
                def place(q): return ec + self.HR @ (q - ec)
                pts = [place(inner), place(mid), place(outer)]
                pw = [self.Wp(q) for q in pts]
                nb = HRw @ np.array([0, 1, .35])
                if (unit(nb) @ unit(cam.e - pw[1])) < -.25: continue
                sp = [cam.pt(q) for q in pw]
                bw = max(2.5, cam.rad(pw[1], er * self.sc * .22))
                pl.stroke(sp, bw * 1.1, bw * .7, D.mix(Pp["back_sh"], INK_W, .6), alpha=.95, taper=(.15, .35))
        # the mouth: a curve around the front of the head at the lip line
        self._mouth(pl, cam, hpx, inkw, vis, alph_full, info)
        # sac: a wet sheen and a few stretch lines
        if self.sac_r > 0 and hpx > 14:
            cw = self.Wp(self.sac_c); x, y = cam.pt(cw); rr = cam.rad(cw, self.sac_r * self.sc)
            info["sac"] = (x, y, rr)
            if self.sac_empty:
                for k in range(3):
                    pl.stroke([(x - rr * .5, y - rr * .1 + k * rr * .25), (x, y + rr * .05 + k * rr * .28), (x + rr * .5, y - rr * .1 + k * rr * .25)],
                              max(1.5, inkw * .3), max(1, inkw * .15), INK_W, alpha=.5)
            else:
                pl.add(ellipse(x - rr * .4, y - rr * .45, rr * .2, rr * .1, -30), "#ffffff", alpha=.9, blur=1.0)          # cel: one crisp wet highlight
                for a0 in (-.6, .1, .7):
                    pl.stroke([(x + math.cos(a0 + 1.6) * rr * .9, y + math.sin(a0 + 1.6) * rr * .9), (x + math.cos(a0 + 1.6) * rr * .45, y + math.sin(a0 + 1.6) * rr * .55)],
                              max(1.2, rr * .025), 1, D.mix(Pp["belly_sh"], "#c08070", .3), alpha=.35, taper=(.3, .3))
        info["eyes"] = [cam.pt(self.Wp(ec)) for s, ec in self.eyes]
        info["eye_r"] = [cam.rad(self.Wp(ec), self.er * self.sc) for s, ec in self.eyes]
        info["head"] = cam.pt(self.Wp(self.hp((0, 1.9, 1.1))))

    def _mouth(self, pl, cam, hpx, inkw, vis, clipm, info):
        f = self.face; HR = self.HR; hp = self.hp
        mouth = f.get("mouth", "line"); op = f.get("open", 0.0); cor = f.get("corners", 0.0)
        # the lip curve in head-local coords: an ellipse just outside the head at the lip height
        hw, hl = self.HW, self.HL
        jw = self.P.get("jowl", 1.0)
        top, bot, vis_ok = [], [], []
        n = 41
        for i in range(n):
            u = -1 + 2 * i / (n - 1)
            ph = u * math.radians(112)
            yv = self.mouth_y + cor * .2 * abs(u) ** 2.2
            if mouth == "smile": yv += .08 * abs(u) ** 2 - .02
            if mouth == "frown": yv -= .1 * abs(u) ** 2
            if mouth == "wavy": yv += .035 * math.sin(u * 9)
            if mouth == "open" and cor > .5: yv += (cor - .5) * 1.5 * abs(u) ** 1.6      # a cheer: the open mouth is a big grin, corners high
            if mouth == "open" and f.get("down", 0): yv -= f["down"] * abs(u) ** 1.5          # a shout: the corners dragged DOWN
            if mouth == "open" and f.get("up", 0): yv += f["up"] * abs(u) ** 1.5              # a beaming open smile: corners pulled UP
            if mouth == "smile" and f.get("grin", 0): yv += f["grin"] * min(1.0, (u / .5) ** 2)   # a content smile across the front
            nrm = np.array([math.sin(ph), 0, math.cos(ph)])
            p_top = self.surf((0, yv, self.mouth_zc), nrm, .012)
            drop = op * .95 * (1 - abs(u) ** 2.2) * (1.0 if mouth == "open" else .7)
            if mouth == "o": drop = op * .9 * max(0, 1 - (u / .45) ** 2)
            p_bot = p_top + np.array([0, -drop, -drop * .25])
            pw_t = self.Wp(hp(p_top)); pw_b = self.Wp(hp(p_bot)); nw = self.Rw @ HR @ nrm
            ok = vis(pw_t, nw, .06)
            top.append(cam.pt(pw_t)); bot.append(cam.pt(pw_b)); vis_ok.append(ok)
        vis_ok = np.array(vis_ok)
        if vis_ok.sum() < 3: return
        idx = np.nonzero(vis_ok)[0]; i0, i1 = idx[0], idx[-1]
        T = top[i0:i1 + 1]; Bm = bot[i0:i1 + 1]
        info["mouth"] = T[len(T) // 2]
        if op > .02 and mouth in ("open", "o"):
            if mouth == "o":
                sel = [k for k in range(len(T)) if abs((i0 + k) / (n - 1) * 2 - 1) < .5]
                if len(sel) < 3: sel = list(range(len(T)))
                T2 = [T[k] for k in sel]; B2 = [Bm[k] for k in sel]
            else: T2, B2 = T, Bm
            shp = spline(T2 + B2[::-1], closed=True, t=.6)
            pl.flat(shp, "#4a1418")
            # the tongue and the inside shading
            mx = np.mean([p[0] for p in B2]); my = np.mean([p[1] for p in B2]); wmo = abs(B2[-1][0] - B2[0][0]) + 1
            hmo = max(2.0, np.mean([abs(B2[k][1] - T2[k][1]) for k in range(len(T2))]))
            mm = rast(shp).full()
            pl.flat(ellipse(mx, my - hmo * .2, wmo * .3, hmo * .45), "#e0707a", clip=mm)
            pl.multiply(ellipse(mx, my - hmo * .95, wmo * .6, hmo * .4), (.4, .3, .35), alpha=.6, blur=max(1, hmo * .2), clip=mm)
            pl.ink(shp, max(2.0, inkw * .6), INK_W)
        else:
            pl.stroke(T, max(2.0, inkw * (.62 + f.get("grin", 0) * 2)), max(1.5, inkw * .45), INK_W, taper=(.12, .12))
            if mouth in ("smile",) and len(T) > 6:
                for e_ in (T[0], T[-1]):
                    pass

# ---------------------------------------------------------------- placing and viewing
def frog_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 1.4, .3), f=2600.0, roll=0.0):
    """a camera that sees a frog standing at the origin (frog frame = world) from view_yaw (0 = in front of its face,
    +90 = at ITS left side: profile facing screen LEFT, -90: facing screen RIGHT) and view_pitch (+ from above, - from below),
    the anchor point at screen (cx, cy), px_per_unit pixels per unit there."""
    a, p = math.radians(view_yaw), math.radians(view_pitch)
    d = f / px_per_unit
    A = np.array(anchor, float)
    eye = A + d * np.array([math.sin(a) * math.cos(p), math.sin(p), math.cos(a) * math.cos(p)])
    up = (0, 1, 0) if abs(view_pitch) < 89 else (0, 0, -1 if view_pitch > 0 else 1)
    return Cam(tuple(eye), tuple(A), up=up, f=f, cx=cx, cy=cy, roll=roll)

def place(origin, heading=0.0, pitch=0.0, roll=0.0, scale=1.0):
    """M for Frog.paint: the frog frame at a world origin, turned heading degrees about y (0 = facing world +z), pitched
    (+ = nose down, about the frog's own x) and rolled; scale multiplies the species' own scale"""
    return (tuple(origin), _rot(heading, pitch, roll), scale)

def frog_plane(frog, cam, M=None, **kw):
    """paint one frog onto a fresh Plane (ink weight by its own size). Returns (Plane, info)."""
    pl = Plane(); pl.ink_k = 1.0
    if M is not None:
        M = (M[0], M[1], M[2] * frog.P["scale"])
    else: M = ((0, 0, 0), np.eye(3), frog.P["scale"])
    info = frog.paint(pl, cam, M, **kw)
    return pl, info


# ============================================================================================================================
# ====================================================================== THE PIT (one 3D set, ray-cast per pixel)
# ============================================================================================================================
# World units = frog units (frog 2: head ~2.5 wide, ~4.5 long). y up; the rim circle at y = 0, the mud floor at y = -DEPTH.
# Compass: WEST = world -x (the sun's side), EAST = +x, NORTH = +z. The crowd sits on the WEST rim, so every view up the wall
# toward them is back-lit. sun = the sun's height in degrees over the rim line (the story clock, shot["state"]["sun"]).
PIT_R, PIT_D = 10.0, 46.0
FOREST_R = 70.0

def _hash2(i, j, seed=0):
    h = (i * 374761393 + j * 668265263 + seed * 2246822519) & 0xffffffff
    h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff
    return (h ^ (h >> 16)) / 4294967295.0

_NOISE = {}
def _noise_tex(seed, n=256, blur=6):
    k = (seed, n, blur)
    if k not in _NOISE:
        r = np.random.default_rng(seed).random((n, n)).astype(np.float32)
        r = np.tile(r, (3, 3)); r = cv2.GaussianBlur(r, (0, 0), blur)[n:2 * n, n:2 * n]
        r = (r - r.mean()) / (r.std() + 1e-6)
        _NOISE[k] = r
    return _NOISE[k]

def noise(u, v, scale=1.0, seed=0, blur=6):
    """smooth tileable value noise (~N(0,1)) at (u, v) / scale"""
    t = _noise_tex(seed, 256, blur)
    u, v = np.broadcast_arrays(np.asarray(u, np.float64), np.asarray(v, np.float64))
    mu = ((u / scale) * 32.0) % 256; mv = ((v / scale) * 32.0) % 256
    if mu.ndim == 1: mu, mv = mu[None, :], mv[None, :]
    if mu.ndim == 0: mu, mv = mu.reshape(1, 1), mv.reshape(1, 1)
    return cv2.remap(t, mu.astype(np.float32), mv.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)

def fbm(u, v, scale=1.0, seed=0, oct=3):
    out = 0; a = 1.0; tot = 0
    for o in range(oct):
        out = out + a * noise(u, v, scale / (2 ** o), seed + o * 17); tot += a; a *= .5
    return out / tot

def anoise(az, v, mult, scale=1.0, seed=0):
    """noise(az * mult, v, scale) made exactly periodic in az (no seam where the angle wraps, which is due WEST)"""
    K = max(1, int(round(2 * math.pi * mult / (8.0 * scale))))
    u = (np.asarray(az) / (2 * math.pi)) % 1.0 * 8.0 * scale * K
    return noise(u, v, scale, seed)

_CROWN = {}
def crown_profile(seed, n_trees=150, h0=14.0, h1=22.0, n=8192):
    """tree-line height (world units) over azimuth: round crowns of separate trees (bumps, a few sub-bumps each), periodic"""
    k = (seed, n_trees, h0, h1, n)
    if k in _CROWN: return _CROWN[k]
    rng = np.random.default_rng(seed); g = np.linspace(-math.pi, math.pi, n, endpoint=False)
    prof = np.full(n, h0)
    for i in range(n_trees):
        c = rng.uniform(-math.pi, math.pi); w = rng.uniform(.8, 2.0) * 2 * math.pi / n_trees * 1.5; h = rng.uniform(h0 + (h1 - h0) * .3, h1)
        for j in range(4):
            cj = c + rng.uniform(-.55, .55) * w; wj = w * rng.uniform(.45, .7); hj = h * rng.uniform(.88, 1.0) if j else h
            dd = (g - cj + math.pi) % (2 * math.pi) - math.pi
            q = np.clip(1 - (dd / wj) ** 2, 0, 1)
            prof = np.maximum(prof, h0 + (hj - h0) * np.sqrt(q))
    prof = np.maximum(prof, h0)
    _CROWN[k] = (g, prof)
    return _CROWN[k]

def crown_at(az, seed, **kw):
    g, prof = crown_profile(seed, **kw)
    return np.interp(np.asarray(az), g, prof, period=2 * math.pi)

def sun_dir(sun_deg, az=180.0):
    """unit world vector TO the sun: az 180 = west (-x)"""
    e = math.radians(sun_deg if sun_deg is not None else 10.0); a = math.radians(az)
    return np.array([math.cos(e) * math.cos(a), math.sin(e), math.cos(e) * math.sin(a)])

# sky palettes by the story clock: (zenith, upper, horizon, near-sun, sun core)
def sky_pal(sun):
    if sun is None: sun = 10
    t = float(np.clip((sun - 4) / 10.0, 0, 1))      # 1 = gold (sun 14), 0 = red (sun <= 4)
    z = D.mix("#c08a7a", "#f2d49c", t); up = D.mix("#ec9a5e", "#fac874", t); hz = D.mix("#f07a3a", "#ffd27a", t)
    ns = D.mix("#ff8a3a", "#fff0b8", t); core = D.mix("#ffc070", "#fffbe8", t)
    return dict(zenith=z, upper=up, horizon=hz, near=ns, core=core, rim=D.mix("#ff7a40", "#ffd890", t), t=t)

def _seamless_u(t, band=.1):
    """make a texture wrap round in u: near the seam blend in a copy rolled by half its width (continuous across the seam)"""
    TU = t.shape[1]; u = np.arange(TU, dtype=np.float32)
    d = np.minimum(u, TU - 1 - u) / (band * TU)
    w = (1 - D.smoothstep(0, 1, np.clip(d, 0, 1)))[None, :, None]
    return t * (1 - w) + np.roll(t, TU // 2, axis=1) * w

class Pit:
    """the pit as one layout. render(cam, sun) -> dict(img (h,w,3 float), sky/wall/floor/ground/forest masks, depth, P).
    Extra arguments: h, w, oy (render a taller picture: pixel rows are offset by oy, for the crane in 6), mood dict to tint."""
    def __init__(self, R=PIT_R, D_=PIT_D, seed=3):
        self.R, self.D, self.seed = R, D_, seed
        rng = np.random.default_rng(seed)
        # roots: (u0 along the wall, y top, length, amp, freq, phase, width)
        self.roots = []
        for i in range(46):
            yt = -rng.uniform(.3, 1.0) ** 1.6 * self.D * .75
            self.roots.append((rng.uniform(0, 2 * math.pi * R), yt, rng.uniform(2.5, 9), rng.uniform(.3, 1.2), rng.uniform(.3, .9),
                               rng.uniform(0, 6.28), rng.uniform(.05, .16) * (1.6 if yt > -6 else 1.0)))

    # ---------------------------------------------------------------- rays
    def rays(self, cam, w=W, h=H, oy=0.0, ox=0.0):
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
        yy += oy + .5; xx += ox + .5
        d = (cam.fwd[None, None, :] + ((xx - cam.cx) / cam.f)[..., None] * cam.r[None, None, :] - ((yy - cam.cy) / cam.f)[..., None] * cam.u[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        return d

    def render(self, cam, sun=12, w=W, h=H, oy=0.0, ox=0.0, wall_k=1.0, detail=1.0, rays=None):
        """rays: optional (e (h, w, 3) per-pixel eye points, d (h, w, 3) unit directions) for a moving-eye (crane) picture"""
        R, Dp = self.R, self.D
        if rays is None:
            d = self.rays(cam, w, h, oy, ox); e = np.broadcast_to(cam.e, d.shape)
        else:
            e, d = rays; h, w = d.shape[:2]
        ex, ey, ez = e[..., 0], e[..., 1], e[..., 2]
        INF = 1e9
        # floor disc
        tf = np.where(d[..., 1] < -1e-9, (-Dp - ey) / np.minimum(d[..., 1], -1e-9), INF)
        Pf = e + d * np.where(tf < INF, tf, 0)[..., None]
        tf = np.where((tf > 0) & (Pf[..., 0] ** 2 + Pf[..., 2] ** 2 < R * R), tf, INF)
        # inner wall: the exit root of the infinite cylinder, y in (-D, 0)
        a = d[..., 0] ** 2 + d[..., 2] ** 2; b = 2 * (ex * d[..., 0] + ez * d[..., 2]); c = ex ** 2 + ez ** 2 - R * R
        disc = b * b - 4 * a * c; sq = np.sqrt(np.maximum(disc, 0))
        t2 = np.where(disc > 0, (-b + sq) / (2 * a + 1e-12), INF)
        Pw = e + d * np.where(t2 < INF, t2, 0)[..., None]
        tw = np.where((t2 > 0) & (Pw[..., 1] < 0) & (Pw[..., 1] > -Dp), t2, INF)
        # ground outside the rim
        tg = np.where(np.abs(d[..., 1]) > 1e-9, -ey / np.where(np.abs(d[..., 1]) > 1e-9, d[..., 1], 1), INF)
        Pg = e + d * np.where(tg < INF, tg, 0)[..., None]
        rg = np.sqrt(Pg[..., 0] ** 2 + Pg[..., 2] ** 2)
        tg = np.where((tg > 0) & (rg >= R) & (rg < FOREST_R), tg, INF)
        t = np.minimum(np.minimum(tf, tw), tg)
        floor = (t == tf) & (t < INF); wall = (t == tw) & (t < INF) & ~floor; ground = (t == tg) & (t < INF) & ~floor & ~wall
        rest = t >= INF
        # forest ring and sky (directions)
        az = np.arctan2(d[..., 2], d[..., 0])
        el = np.degrees(np.arcsin(np.clip(d[..., 1], -1, 1)))
        # the tree line: two rows of round crowns (near dark, far behind it in haze)
        tree_h = crown_at(az, self.seed + 5, n_trees=70, h0=9.0, h1=19.0)
        far_h = crown_at(az, self.seed + 7, n_trees=50, h0=17.0, h1=27.0)
        dist_h = FOREST_R
        tree_el = np.degrees(np.arctan2(tree_h - ey, dist_h))
        far_el = np.degrees(np.arctan2(far_h - ey, dist_h * 1.5))
        forest = rest & (el < tree_el); far = rest & ~forest & (el < far_el); sky = rest & ~forest
        img = np.zeros((h, w, 3), np.float32)
        pal = sky_pal(sun); S = sun_dir(sun)
        # ---- sky
        cosang = d @ S
        sun_el = sun if sun is not None else 10
        hz_t = np.clip((el - sun_el * .3) / 40.0, 0, 1)
        skyc = D.ramp(hz_t.astype(np.float32), [(0, pal["horizon"]), (.35, pal["upper"]), (1, pal["zenith"])])
        near = np.clip(cosang, 0, 1) ** 6
        skyc = skyc + (np.array(D.C(pal["near"]), np.float32) - skyc) * (near * .8)[..., None]
        # soft clouds: streaks lit from below by the low sun
        cl = (anoise(az, el * .6, 18, 3.0, self.seed + 9) * .57 + anoise(az, el * 1.2, 36, 1.5, self.seed + 26) * .29 + anoise(az, el * 2.4, 72, .75, self.seed + 43) * .14) \
             * D.smoothstep(2, 14, el) * D.smoothstep(55, 25, el)
        cl = np.clip(cl - .35, 0, 1)
        clc = D.mix(pal["near"], pal["upper"], .5)
        skyc = skyc + (np.array(D.C(clc), np.float32) - skyc) * (cl * .55)[..., None]
        img[sky] = skyc[sky]
        # far crowns: the sky colour thickened (haze), a soft rim toward the sun
        if far.any():
            fcf = skyc * .72 + np.array(D.C("#4a5040"), np.float32) * .28
            fcf = fcf + (np.array(D.C(pal["near"]), np.float32) - fcf) * (np.clip(cosang, 0, 1) ** 10 * .4)[..., None]
            img[far] = fcf[far]
        # ---- forest ring: back-lit trunks and canopy (dark, warm, rimmed toward the sun)
        fcol = np.array(D.C("#2e3a22"), np.float32)
        fb = .55 + .45 * np.clip(cosang, 0, 1) ** 3
        trunks = D.smoothstep(1.2, 1.6, anoise(az, 0, 90, 1.0, self.seed + 11)) * D.smoothstep(tree_el - 2, tree_el - 8, el)
        fc = fcol[None, None, :] * (fb[..., None]) * (1 - .25 * trunks[..., None])
        fc = fc + (np.array(D.C(pal["near"]), np.float32) - fc) * (np.clip(cosang, 0, 1) ** 8 * .55)[..., None]
        edge = D.smoothstep(tree_el - 1.0, tree_el, el) * (.25 + .75 * np.clip(cosang, 0, 1) ** 4)
        fc = fc + (np.array(D.C(pal["rim"]), np.float32) - fc) * (edge * .55)[..., None]
        img[forest] = fc[forest]
        # ---- ground outside the rim (moss and leaf litter, lit low from the west)
        if ground.any():
            gx, gz = Pg[..., 0], Pg[..., 2]
            foot = (np.where(ground, t, 1.0) / cam.f) / np.clip(np.abs(d[..., 1]), .05, 1) * 24.0
            gcol = self._sample(self.ground_tex(), (gx * 24.0 + 512).astype(np.float32), (gz * 24.0 + 512).astype(np.float32), foot, wrap=True)[..., :3]
            gcol = gcol * (.75 + .45 * float(np.clip(S[1] * 3, 0, 1)))
            img[ground] = gcol[ground]
        # ---- wall
        if wall.any():
            img[wall] = self._wall(Pw, d, S, pal, sun, detail, np.where(wall, t, 1.0), cam.f)[wall] * wall_k
        if floor.any():
            img[floor] = self._floor(Pf, d, S, pal, sun, np.where(floor, t, 1.0), cam.f)[floor]
        depth = np.where(rest, 1e4, t)
        P = e + d * np.where(rest, 1e3, t)[..., None]
        return dict(img=np.clip(img, 0, 1), sky=sky, forest=forest, ground=ground, wall=wall, floor=floor, depth=depth, P=P, d=d, pal=pal)

    def lit(self, P, S):
        """a wall point is in sun when the ray to the sun leaves through the opening and the face turns toward the sun"""
        R = self.R; tt = (0 - P[..., 1]) / max(S[1], 1e-3)
        Q = P + S[None, None, :] * tt[..., None]
        rr = np.sqrt(P[..., 0] ** 2 + P[..., 2] ** 2) + 1e-6
        facing = (-(P[..., 0] * S[0] + P[..., 2] * S[2]) / rr) > .02
        return ((Q[..., 0] ** 2 + Q[..., 2] ** 2) < R * R * .995) & facing

    # ---------------------------------------------------------------- textures (painted once, kept on disk, sampled with a mip pyramid)
    TPU = 48.0                                        # texels per world unit
    def _tex(self, name, fn):
        if not hasattr(self, "_texs"): self._texs = {}
        if name in self._texs: return self._texs[name]
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_pit"); os.makedirs(folder, exist_ok=True)
        key = hashlib.sha1((_deep_src(fn) + repr((self.R, self.D, self.seed, self.TPU))).encode()).hexdigest()[:12]
        path = os.path.join(folder, "%s_%s.png" % (name, key))
        if os.path.exists(path):
            t = cv2.imread(path, cv2.IMREAD_UNCHANGED)
            t = t[..., [2, 1, 0] + ([3] if t.shape[2] == 4 else [])].astype(np.float32) / 255
        else:
            t = np.clip(fn(), 0, 1).astype(np.float32)
            o = (t * 255 + .5).astype(np.uint8); o = o[..., [2, 1, 0] + ([3] if o.shape[2] == 4 else [])]
            tmp = path + ".%d.tmp.png" % os.getpid(); cv2.imwrite(tmp, o); os.replace(tmp, path)
        pyr = [t]
        for _ in range(6): pyr.append(cv2.pyrDown(pyr[-1]))
        self._texs[name] = pyr
        return pyr

    def _sample(self, pyr, tu, tv, foot, wrap=True):
        """sample a texture pyramid at texel coords (tu, tv) with footprint `foot` texels per pixel (trilinear)"""
        lev = np.clip(np.log2(np.maximum(foot, 1e-3)), 0, len(pyr) - 1.001)
        out = np.zeros(tu.shape + (pyr[0].shape[2],), np.float32)
        l0 = np.floor(lev).astype(np.int32); fr = (lev - l0)[..., None].astype(np.float32)
        bm = cv2.BORDER_WRAP if wrap else cv2.BORDER_REFLECT
        for L in range(len(pyr)):
            sel = (l0 == L) | (l0 + 1 == L)
            if not sel.any(): continue
            k = 2.0 ** L
            s = cv2.remap(pyr[L], (tu / k).astype(np.float32), (tv / k).astype(np.float32), cv2.INTER_LINEAR, borderMode=bm)
            wgt = np.where((l0 == L)[..., None], 1 - fr, 0) + np.where((l0 + 1 == L)[..., None], fr, 0)
            out += s * wgt
        return out

    def wall_tex(self):
        R, Dp, T = self.R, self.D, self.TPU
        TU, TV = int(round(2 * math.pi * R * T)), int(round(Dp * T))
        def mk():
            rng = np.random.default_rng(self.seed + 100)
            vv, uu = np.mgrid[0:TV, 0:TU].astype(np.float32)
            u = uu / T; y = -vv / T                           # y: 0 at the rim (row 0) down to -D
            depth_t = np.clip(-y / Dp, 0, 1)
            wav = y + .9 * noise(u, y * .2, 6.0, self.seed + 31) + .3 * noise(u, y, 1.5, self.seed + 32)
            band = (np.sin(wav * 1.15) * .5 + .5) * .6 + (np.sin(wav * 3.1 + 1.3) * .5 + .5) * .4
            top = D.ramp(band.astype(np.float32), [(0, "#94602e"), (.4, "#b8823e"), (.7, "#cc9a50"), (1, "#7e5028")])
            deep = D.ramp(band.astype(np.float32), [(0, "#36504c"), (.5, "#4a6660"), (1, "#5e7262")])
            k = D.smoothstep(.12, .8, depth_t)[..., None]
            col = top * (1 - k) + deep * k
            col = col * (1 + .12 * fbm(u, y, 2.0, self.seed + 33)[..., None])
            # dark seams under each stratum lip (a ledge shadow), light tops
            seam = D.smoothstep(.93, .99, np.sin(wav * 1.15 - 1.2) * .5 + .5)
            col = col * (1 - .35 * seam[..., None])
            img = (np.clip(col, 0, 1) * 255).astype(np.uint8).copy()
            # pebbles: shaded ovals
            for i in range(int(TU * TV / 1500)):
                x, yv = rng.uniform(0, TU), rng.uniform(0, TV)
                r = rng.uniform(.05, .22) * T
                if rng.random() < .5: r *= .6
                ang = rng.uniform(0, 180); ry = r * rng.uniform(.55, .85)
                base = np.array(D.C(D.mix("#a89a84", "#6e6458", rng.random())), np.float32) * 255
                for dx in ((0, TU, -TU) if (x < r * 2 or x > TU - r * 2) else (0,)):
                    c = (int((x + dx) * 4), int(yv * 4))
                    cv2.ellipse(img, (c[0] + 6, c[1] + 10), (int(r * 4), int(ry * 4)), ang, 0, 360, tuple(float(v) * .45 for v in base), -1, cv2.LINE_AA, 2)
                    cv2.ellipse(img, c, (int(r * 4), int(ry * 4)), ang, 0, 360, tuple(float(v) for v in base), -1, cv2.LINE_AA, 2)
                    cv2.ellipse(img, (c[0] - int(r * 1.2), c[1] - int(ry * 1.4)), (int(r * 2), int(ry * 1.6)), ang, 0, 360,
                                tuple(min(255, float(v) * 1.35) for v in base), -1, cv2.LINE_AA, 2)
            # roots: tapered dark curves with a lit edge, thicker near the rim
            for (u0, yt, ln, amp, fq, ph, wd) in self.roots:
                ys = np.linspace(yt, yt - ln, 40)
                us = u0 + amp * np.sin(ys * fq + ph) + .3 * np.sin(ys * fq * 3.1 + ph * 2)
                for dx in (0, -2 * math.pi * R, 2 * math.pi * R):
                    pts = np.stack([(us + dx) * T, -ys * T], 1)
                    for kk in range(len(pts) - 1):
                        wpx = max(1, int(wd * T * (1 - kk / len(pts) * .8) * 2))
                        a_, b_ = tuple(int(v * 4) for v in pts[kk]), tuple(int(v * 4) for v in pts[kk + 1])
                        cv2.line(img, a_, b_, (52, 34, 24), wpx, cv2.LINE_AA, 2)
                        cv2.line(img, (a_[0] - 4 * max(1, wpx // 3), a_[1]), (b_[0] - 4 * max(1, wpx // 3), b_[1]), (150, 108, 70), max(1, wpx // 3), cv2.LINE_AA, 2)
            # thin cracks
            for i in range(160):
                x, yv = rng.uniform(0, TU), rng.uniform(0, TV); pts = [(x, yv)]
                for k_ in range(6):
                    x += rng.uniform(-8, 8); yv += rng.uniform(4, 14); pts.append((x, yv))
                cv2.polylines(img, [np.array(pts, np.int32) * 4], False, (60, 42, 32), 1, cv2.LINE_AA, 2)
            col = img.astype(np.float32) / 255
            # moss: under the lip and clumps on the ledges, with darker cores
            moss = D.smoothstep(-3.4, -1.0, y + .9 * noise(u, 0, 3.0, self.seed + 34))
            moss = np.maximum(moss, D.smoothstep(.62, .92, np.sin(wav * 1.15 + .4) * .5 + .5) * D.smoothstep(.5, 1.4, noise(u, y, 2.5, self.seed + 35)) * .9
                              * D.smoothstep(.9, .3, depth_t))
            mn = noise(u, y, .5, self.seed + 36)
            mcol = D.ramp(np.clip(mn * .3 + .5, 0, 1).astype(np.float32), [(0, "#2e4a1c"), (.6, "#5a7a2c"), (1, "#86a03a")])
            col = col * (1 - moss[..., None]) + mcol * moss[..., None]
            # wet: darker and slightly glossy low down
            wet = D.smoothstep(.45, 1.0, depth_t) * np.clip(noise(u * 4, y * .15, 1.0, self.seed + 37) * .5 + .5, 0, 1)
            col = col * (1 - .25 * wet[..., None])
            return _seamless_u(np.dstack([col, np.clip(wet, 0, 1)]))
        return self._tex("wall", mk)

    def floor_tex(self):
        R, T = self.R, self.TPU
        N = int(2 * R * T) + 2
        def mk():
            rng = np.random.default_rng(self.seed + 200)
            vv, uu = np.mgrid[0:N, 0:N].astype(np.float32)
            x = uu / T - R; z = vv / T - R
            n1 = fbm(x, z, 3.0, self.seed + 41)
            col = D.ramp(np.clip(n1 * .3 + .5, 0, 1).astype(np.float32), [(0, "#3a2c20"), (.5, "#56402c"), (1, "#6e5434")])
            img = (np.clip(col, 0, 1) * 255).astype(np.uint8).copy()
            for i in range(900):
                cx, cy = rng.uniform(0, N), rng.uniform(0, N); r = rng.uniform(.05, .22) * T
                base = np.array(D.C(D.mix("#8a7a66", "#5a4a3e", rng.random())), np.float32) * 255
                cv2.ellipse(img, (int(cx * 4), int(cy * 4)), (int(r * 4), int(r * 3)), rng.uniform(0, 180), 0, 360, tuple(float(v) for v in base), -1, cv2.LINE_AA, 2)
            for i in range(90):     # dead leaves and twigs
                cx, cy = rng.uniform(0, N), rng.uniform(0, N); r = rng.uniform(.25, .6) * T
                cv2.ellipse(img, (int(cx * 4), int(cy * 4)), (int(r * 4), int(r * 1.6)), rng.uniform(0, 180), 0, 360,
                            tuple(float(v) for v in np.array(D.C(D.mix("#8a5a2a", "#6a4a2a", rng.random()))) * 255), -1, cv2.LINE_AA, 2)
            col = img.astype(np.float32) / 255
            pud = D.smoothstep(.55, .8, noise(x, z, 3.5, self.seed + 42))
            return np.dstack([col, pud])
        return self._tex("floor", mk)

    def ground_tex(self):
        T = 24.0; N = 1024
        def mk():
            rng = np.random.default_rng(self.seed + 300)
            vv, uu = np.mgrid[0:N, 0:N].astype(np.float32)
            x = uu / T; z = vv / T
            n1 = fbm(x, z, 4.0, self.seed + 21)
            col = D.ramp(np.clip(n1 * .3 + .5, 0, 1).astype(np.float32), [(0, "#3e5222"), (.5, "#5e7030"), (1, "#7a7034")])
            img = (np.clip(col, 0, 1) * 255).astype(np.uint8).copy()
            for i in range(500):
                cx, cy = rng.uniform(0, N), rng.uniform(0, N); r = rng.uniform(.2, .5) * T
                c = np.array(D.C(D.mix("#7a6430", "#5a4a26", rng.random()))) * 255
                cv2.ellipse(img, (int(cx * 4), int(cy * 4)), (int(r * 4), int(r * 1.8)), rng.uniform(0, 180), 0, 360, tuple(float(v) for v in c), -1, cv2.LINE_AA, 2)
            t = _seamless_u(np.dstack([img.astype(np.float32) / 255, np.zeros((N, N), np.float32)]), .15)
            return _seamless_u(t.transpose(1, 0, 2), .15).transpose(1, 0, 2)
        return self._tex("ground", mk)

    def _wall(self, P, d, S, pal, sun, detail, t=None, f=1000.0):
        R, Dp, T = self.R, self.D, self.TPU
        th = np.arctan2(P[..., 2], P[..., 0]); u = (th % (2 * math.pi)) * R; y = P[..., 1]     # the texture seam faces EAST
        # footprint: the world size of a pixel on the wall (grazing views shrink it along the wall: the max axis)
        nrm = -np.stack([P[..., 0], np.zeros_like(y), P[..., 2]], -1) / R
        cosi = np.clip(np.abs(np.einsum("ijk,ijk->ij", d, nrm)), .08, 1)
        foot = (t / f) / cosi * T if t is not None else np.ones_like(y)
        tx = self._sample(self.wall_tex(), (u * T).astype(np.float32), (-y * T).astype(np.float32), foot)
        col, wet = tx[..., :3], tx[..., 3]
        depth_t = np.clip(-y / Dp, 0, 1)
        amb = .5 + .5 * (1 - depth_t) ** 1.5
        sky_c = np.array(D.C(pal["upper"]), np.float32) * .45 + np.array(D.C("#a8bcbc"), np.float32) * .55
        out = col * (amb[..., None] * sky_c)
        Lm = cv2.GaussianBlur(self.lit(P, S).astype(np.float32), (0, 0), 3)
        sunc = np.array(D.C(pal["near"]), np.float32)
        out = out * (1 - Lm[..., None]) + col * sunc * 1.15 * Lm[..., None]
        out = out + np.array(D.C("#c8dcd8"), np.float32) * (wet * .07 * (1 - depth_t * .3))[..., None]
        dk = D.smoothstep(.45, 1.0, depth_t)[..., None]
        out = out * (1 - dk * .3) + np.array(D.C("#22343a"), np.float32) * dk * .3 * np.clip(out.mean(axis=2, keepdims=True) * 2.2, 0, 1)
        # bounce off the wet floor: cool teal lifting the lowest metres so the deep wall keeps its form
        bo = D.smoothstep(.55, 1.0, depth_t)[..., None]
        out = out + col * np.array(D.C("#4a8a8a"), np.float32) * bo * .45
        # damp glints: small wet highlights, warm gold near the rim, cool teal down low
        gl = D.smoothstep(1.25, 1.9, noise(u * 1.4, y * .8, .9, self.seed + 61)) * np.clip(wet * 1.6 + .15, 0, 1)
        gcol = D.ramp(depth_t.astype(np.float32), [(0, pal["near"]), (.45, "#d8c8a0"), (1, "#7ac8c4")])
        out = out + gcol * (gl * (.28 - .1 * depth_t))[..., None]
        return out

    def _floor(self, P, d, S, pal, sun, t=None, f=1000.0):
        R, T = self.R, self.TPU
        x, z = P[..., 0], P[..., 2]
        cosi = np.clip(np.abs(d[..., 1]), .08, 1)
        foot = (t / f) / cosi * T if t is not None else np.ones_like(x)
        tx = self._sample(self.floor_tex(), ((x + R) * T).astype(np.float32), ((z + R) * T).astype(np.float32), foot, wrap=False)
        col, pud = tx[..., :3], tx[..., 3]
        refl = np.array(D.C(pal["upper"]), np.float32) * .85
        col = col * (1 - pud[..., None] * .35) + refl * pud[..., None] * .35
        r = np.sqrt(x * x + z * z) / R
        amb = .5 + .25 * (1 - r)
        return col * amb[..., None]

    # ---------------------------------------------------------------- the opening seen from the floor (a painted cheat)
    def opening(self, pl, cam, sun=12, seed=3, n=480):
        """paint the sky disc as seen from deep in the pit: a gold-to-pale gradient from the WEST edge, a low sun glowing at
        that edge, and treetop silhouettes (far in haze, near dark with a sun rim) crowding in round the opening.
        Physically the trees and the low sun are hidden by the rim from down here; the picture needs them (lead note)."""
        pal = sky_pal(sun)
        ring = [q for q in self.rim_curve(cam, 0, 360, n, y=.1) if q is not None]
        if len(ring) < 8: return None
        A = np.array(ring, np.float64); c = A.mean(0); Rr = float(np.mean(np.linalg.norm(A - c, axis=1)))
        wp = np.array(cam.pt(self.rim_pt(180, 0, .1)), np.float64)
        v = (wp - c) / (np.linalg.norm(wp - c) + 1e-9)
        Hh, Ww = pl.rgb.shape[:2]
        yy, xx = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
        m = rast(poly(ring)).full().astype(np.float32)
        # gradient: gold at the west edge, warm pale through the middle, a cooler pale opposite
        t = np.clip(((xx - wp[0]) * -v[0] + (yy - wp[1]) * -v[1]) / (2 * Rr), 0, 1)
        sky = D.ramp(t.astype(np.float32), [(0, pal["near"]), (.35, pal["upper"]), (1, D.mix(pal["zenith"], "#c8d0d0", .35))])
        pl.rgb = pl.rgb * (1 - m[..., None]) + sky * m[..., None]
        # the sun just inside the west edge, behind the trees
        sp = c + v * Rr * .86
        dd = np.sqrt((xx - sp[0]) ** 2 + (yy - sp[1]) ** 2)
        g = np.exp(-(dd / (Rr * .55)) ** 1.5) * .55 + np.exp(-(dd / (Rr * .14)) ** 2.0) * .6
        pl.rgb = 1 - (1 - pl.rgb) * (1 - np.clip(g * m, 0, 1)[..., None] * np.array(D.C(pal["core"]), np.float32))
        # crowns round the edge: far row (haze) then near row (dark, rimmed toward the sun)
        ang = np.arctan2(A[:, 1] - c[1], A[:, 0] - c[0])
        sun_a = math.atan2(v[1], v[0])
        def row(sd, h0, h1, ntr):
            hgt = crown_at(ang, seed + sd, n_trees=ntr, h0=h0, h1=h1) / 27.0
            pts = [tuple(c + (A[i] - c) * (1 - hgt[i] * .26)) for i in range(len(A))]
            return rast(poly(pts)).full().astype(np.float32)
        near_sun = (np.cos(np.arctan2(yy - c[1], xx - c[0]) - sun_a) * .5 + .5) ** 3
        inner_f = row(11, 15.0, 27.0, 70); far = m * (1 - inner_f)
        haze = sky * .55 + np.array(D.C("#5a5a44"), np.float32) * .45
        pl.rgb = pl.rgb * (1 - far[..., None]) + haze * far[..., None]
        inner_n = row(5, 10.0, 19.0, 90); near = m * (1 - inner_n)
        ncol = np.array(D.C("#2a3020"), np.float32) * (1 - near_sun[..., None] * .3) + np.array(D.C("#4a4a2c"), np.float32) * .0
        pl.rgb = pl.rgb * (1 - near[..., None]) + ncol * near[..., None]
        # the sun rim on the crown edges (strongest toward the sun)
        e1 = np.clip(cv2.GaussianBlur(inner_n, (0, 0), 2.0) - inner_n, 0, 1) * 0 + np.clip(inner_n - cv2.erode(inner_n, np.ones((5, 5), np.uint8)), 0, 1)
        e1 = np.clip(cv2.dilate(near, np.ones((5, 5), np.uint8)) * inner_n, 0, 1)
        rimk = (e1 * (.25 + .9 * near_sun))[..., None]
        pl.rgb = pl.rgb * (1 - rimk) + np.array(D.C(pal["rim"]), np.float32) * rimk
        e2 = np.clip(cv2.dilate(far, np.ones((3, 3), np.uint8)) * inner_f * (1 - near), 0, 1)
        rk2 = (e2 * (.15 + .6 * near_sun))[..., None]
        pl.rgb = pl.rgb * (1 - rk2) + np.array(D.C(pal["near"]), np.float32) * rk2
        return dict(center=tuple(c), radius=Rr, sun=tuple(sp))

    # ---------------------------------------------------------------- the rim: points, the lip, grass, crowd spots
    def rim_pt(self, phi_deg, r_off=0.0, y=0.0):
        a = math.radians(phi_deg); return np.array([(self.R + r_off) * math.cos(a), y, (self.R + r_off) * math.sin(a)])

    def rim_curve(self, cam, phi0=0, phi1=360, n=360, y=0.0, r_off=0.0):
        out = []
        for p in np.linspace(phi0, phi1, n):
            P = self.rim_pt(p, r_off, y)
            out.append(cam.pt(P) if cam.depth(P) > .3 else None)
        return out

    def lip(self, pl, cam, sun=12, phi0=0, phi1=360, ink=6, thick=.55, grass=True, seed=1, n=720, light=None, scale_px=None):
        """the rim's lip: a rounded moss/earth overhang along the circle (seen from below it is the dark edge of the ring),
        with grass blades and small fern fronds standing on it, back-lit"""
        pal = sky_pal(sun); rng = np.random.default_rng(seed)
        pts_o = self.rim_curve(cam, phi0, phi1, n, 0.15, .0)
        pts_i = self.rim_curve(cam, phi0, phi1, n, -thick, -.12)
        segs = []; cur = []
        for a, b in zip(pts_o, pts_i):
            if a is None or b is None or not (-400 < a[0] < W + 400 and -400 < a[1] < H + 400):
                if len(cur) > 2: segs.append(cur)
                cur = []
            else: cur.append((a, b))
        if len(cur) > 2: segs.append(cur)
        for sg in segs:
            shp = poly([p[0] for p in sg] + [p[1] for p in sg[::-1]])
            pl.flat(shp, "#2e3a1c")
            pl.grad(shp, [(0, "#4a5a26"), (1, "#1e2614")], sg[len(sg) // 2][0], sg[len(sg) // 2][1], alpha=.9)
            pl.stroke([p[0] for p in sg], 3, 3, pal["rim"], alpha=.55, taper=(0, 0))
        if grass:
            for i in range(0, n, 2):
                p = phi0 + (phi1 - phi0) * (i + rng.random()) / n
                base = self.rim_pt(p, rng.uniform(-.05, .5), .05)
                if cam.depth(base) < .5: continue
                bx, by = cam.pt(base)
                if not (-60 < bx < W + 60 and -200 < by < H + 60): continue
                hgt = rng.uniform(.4, 1.3) * (1.6 if rng.random() < .12 else 1)
                lean = rng.uniform(-.35, .35)
                tip = base + np.array([lean * math.cos(math.radians(p)), hgt, lean * math.sin(math.radians(p))]) + (base / np.linalg.norm(base)) * rng.uniform(-.2, .25)
                tx, ty = cam.pt(tip)
                wpx = max(1.5, cam.rad(base, .07))
                col = D.mix("#2a3418", "#4e5a24", rng.random())
                pl.stroke([(bx, by), ((bx + tx) / 2 + rng.uniform(-3, 3), (by + ty) / 2), (tx, ty)], wpx, wpx * .25, col, alpha=.95, taper=(0, .6))
                if rng.random() < .5:
                    pl.stroke([((bx + tx) / 2, (by + ty) / 2), (tx, ty)], max(1, wpx * .4), 1, pal["rim"], alpha=.5, taper=(.2, .6))

    def crowd_spot(self, phi_deg, r_off=.4, lean=28.0, scale=1.0, turn=0.0):
        """M for a crowd frog on the rim at angle phi (180 = west), facing the centre, leaning over the lip by `lean` degrees"""
        o = self.rim_pt(phi_deg, r_off, 0.0)
        heading = -phi_deg - 90 + turn          # face toward the pit's centre
        return place(o, heading, lean, 0, scale)

CROWD_ORDER = ["c3", "c5", "c1", "c4", "c6"]      # left to right seen from the pit (C2 rides on C1's head)
def crowd_phi(i, step=13.0, centre=180.0):
    """the rim angle of the i-th crowd frog in CROWD_ORDER (0..4), seen from the pit, left to right"""
    return centre - (2 - i) * step


# ============================================================================================================================
# ====================================================================== BAKING: one fixed grade per shot (shared)
# ============================================================================================================================
def grade_params2(img, median=36.0):
    """the tone fit, clamped (genius lesson): black point <= .05, total gamma .45-2.6"""
    b = float(np.percentile(img.max(axis=2), 1.0) * .9); b = min(b, .05)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(5):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(min(max(m, 1e-3), .999)); g = min(max(g, .6), 1.8)
        if g_tot * g > 2.6: g = 2.6 / g_tot
        if g_tot * g < .45: g = .45 / g_tot
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [b, float(min(max(g_tot, .45), 2.6))]

def restore_sat(img, ref, m, k=1.0):
    """give back the saturation the grade took inside mask m (characters): match ref's chroma, k = how much"""
    if m is None or k <= 0: return img
    l1 = D.lum(img)[..., None]; l0 = D.lum(ref)[..., None]
    c1 = np.linalg.norm(img - l1, axis=2, keepdims=True) + 1e-4; c0 = np.linalg.norm(ref - l0, axis=2, keepdims=True)
    ratio = np.clip(c0 / c1, 1.0, 1.8)
    out = l1 + (img - l1) * (1 + (ratio - 1) * k * m[..., None])
    return np.clip(out, 0, 1)

def finish2(img, L, prm, occl=None, chroma=.9, sat_mask=None, sat_k=.85, protect=None):
    """light pass, the shot's FIXED grade, warm darks, less chroma (not inside the frogs), soften.
    protect: a 0..1 mask of characters that stay OPAQUE: the glow, haze, motes and bloom are air BEHIND them, so under the
    mask the plain paint (its own rim light is in the paint) goes through the vignette only"""
    lit = light_pass(img, L, occl)
    if protect is not None:
        plain = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .08, .12)))
        p = np.clip(protect, 0, 1)[..., None]
        lit = lit * (1 - p) + plain * p
    g = grade_fixed(lit, prm)
    g = warm_darks(g)
    lum = D.lum(g)[..., None]
    ch = chroma if sat_mask is None else chroma + (1 - chroma) * sat_mask[..., None]
    g = np.clip(lum + (g - lum) * ch, 0, 1)
    if sat_mask is not None: g = restore_sat(g, lit, sat_mask, sat_k)
    return D.soften(g, .3, 1.0)

_ARR = {}
def arr_cache(keeper, name, fn, *extra):
    """a float picture kept on disk as float16 .npy (rooms, pits and other heavy raw layers)"""
    key = hashlib.sha1((name + _deep_src(fn) + keeper.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(keeper.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        for old in glob.glob(os.path.join(keeper.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a

class Shot:
    """A shot's kept pictures. bg(): the place (raw float rgb, full frame). layers: name -> fn(state) -> list of Planes
    (painted over bg; a Plane with .frog = True counts toward the saturation mask). L: the light-pass dict (or a fn);
    ref: {layer: state} for the reference picture the ONE grade is measured on. Each (layer, state) is finished over the bg
    with the same grade and cut to its own alpha, so layers move independently and never flash."""
    def __init__(self, keeper, n, bg, layers, L, ref, median=36.0, occl=None, chroma=.88, ver="1", pre=None, protect=0.0):
        self.pre = pre; self.protect = protect
        self.K, self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = keeper, n, bg, layers, L, ref, median, occl, chroma
        self._bg = None; self._prm = None; self._occl = None; self.ver = ver
        self.src = _deep_src(bg) + "".join(_deep_src(f) for f in layers.values()) + repr(L if not callable(L) else _deep_src(L))[:6000] + ver + (_deep_src(pre) if pre else "") + ("|protect%.2f" % protect if protect else "")
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache(self.K, "bg%s" % self.n, self.bgfn, self.ver + hashlib.sha1(self.src.encode()).hexdigest()[:12])
        return self._bg
    def P(self, img):
        """the shot's colour re-light (pre) on a composed raw picture, before the light pass"""
        return self.pre(img) if self.pre is not None else img
    def occl(self):
        if self.occlfn is None: return None
        if self._occl is None: self._occl = self.occlfn()
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return grade_params2(light_pass(self.P(img), self.L_of(), self.occl()), self.median)
            self._prm = self.K.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return finish2(self.P(self.raw_bg()), self.L_of(), self.prm(), self.occl(), self.chroma)
        return self.K.kept("s%s_bg" % self.n, mk, self.src, self.prm())
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32); fm = np.zeros((H, W), np.float32)
            for p in pls:
                a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                if getattr(p, "frog", False): fm = np.maximum(fm, np.clip(p.a, 0, 1))
            pm = fm * self.protect if (self.protect and fm.any()) else None
            fin = finish2(self.P(img), self.L_of(), self.prm(), self.occl(), self.chroma, sat_mask=fm if fm.any() else None, protect=pm)
            return sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return self.K.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt))

def frog_layer(frogs, cam, sun, **kw):
    """paint a list of (Frog, M) back to front on one Plane marked as a frog plane (the grade keeps its saturation)"""
    pl = Plane(); pl.frog = True; infos = []
    order = sorted(frogs, key=lambda fm: -cam.depth(np.array(fm[1][0], float)))
    for fr, M in order:
        M2 = (M[0], M[1], M[2] * fr.P["scale"])
        infos.append(fr.paint(pl, cam, M2, Lw=kw.get("Lw", sun_dir(sun)), **{k: v for k, v in kw.items() if k != "Lw"}))
    return pl, infos

# ====================================================================== v3 HOUSE LOOK: illustrated cel sets (skia vector, ink on every shape)
# Everything here draws on a skia canvas at 1080x1920 and is SHARP: flat fills, one soft core shadow per form, a warm dark ink
# line on every shape (sets 4-6 px, figures 6-9 px), no blur, no haze. Depth = overlap, size, a lighter and greyer far plane.
#   S = cel_surface(); c = S.getCanvas()          a fresh transparent canvas;  cel_np(S) -> (rgb, a) float arrays
#   cel_layers([...]) composes back to front: each item is (rgb, a) or a depthlight Plane
#   sky_cel(c, top, bottom, horizon, sun=(x, y, r), clouds=[(x, y, s), ...])      gradient sky, outlined clouds, a low sun
#   hills_cel, treeline_cel, trunk_cel, canopy_cel, fern_cel, mushroom_cel, tuft_cel, log_cel, stone_cel, puddle_cel, ground_cel
#   pit_up_cel(c, ...)   inside the pit looking up: strata bands, stones, roots, the rim lip, the sky disc; returns the geometry
#   pit_edge_cel(c, ...) the top of the pit wall seen from just inside, the crowd's rim above it
import random as _rnd
import skia as _sk

CEL_INK = "#2a1d1f"
SET_W = 5.0                      # set line width
def _col(h, a=255):
    h = h.lstrip("#"); return _sk.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def _mixh(a, b, t):
    a = a.lstrip("#"); b = b.lstrip("#")
    return "#%02x%02x%02x" % tuple(int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))
def _shade(h, k=.72, cool="#3a3050"): return _mixh(h, cool, 1 - k)
def _lite(h, k=.25): return _mixh(h, "#ffffff", k)
def _fill(col, a=255, blur=0):
    p = _sk.Paint(AntiAlias=True, Color=_col(col, a) if isinstance(col, str) else col)
    if blur: p.setMaskFilter(_sk.MaskFilter.MakeBlur(_sk.kNormal_BlurStyle, blur))
    return p
def _stroke(col, w, cap=_sk.Paint.kRound_Cap):
    return _sk.Paint(AntiAlias=True, Color=_col(col) if isinstance(col, str) else col, Style=_sk.Paint.kStroke_Style, StrokeWidth=w,
                     StrokeCap=cap, StrokeJoin=_sk.Paint.kRound_Join)
def _smooth(pts, closed=True, k=1 / 6):
    p = _sk.Path(); n = len(pts)
    if n < 2: return p
    P_ = list(pts)
    p.moveTo(*P_[0])
    rng = range(n if closed else n - 1)
    for i in rng:
        p0 = P_[(i - 1) % n] if (closed or i > 0) else P_[i]; p1 = P_[i]; p2 = P_[(i + 1) % n]; p3 = P_[(i + 2) % n] if (closed or i + 2 < n) else P_[(i + 1) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k); c2 = (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        p.cubicTo(*c1, *c2, *p2)
    if closed: p.close()
    return p
def _oval(cx, cy, rx, ry): return _sk.Path().addOval(_sk.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
def _poly(pts, closed=True):
    p = _sk.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if closed: p.close()
    return p
def _no_specks(p, min_size=12):
    """drop the tiny contours (slivers and pin-holes) a union leaves, so the ink does not ring them as dots"""
    out = _sk.Path(); cur = None; it = _sk.Path.Iter(p, True)
    def flush(q):
        if q is not None:
            bb = q.computeTightBounds()
            if max(bb.width(), bb.height()) >= min_size: out.addPath(q)
    while True:
        v, pts = it.next()
        if v == _sk.Path.kDone_Verb: break
        if v == _sk.Path.kMove_Verb: flush(cur); cur = _sk.Path(); cur.moveTo(pts[0])
        elif v == _sk.Path.kLine_Verb: cur.lineTo(pts[1])
        elif v == _sk.Path.kQuad_Verb: cur.quadTo(pts[1], pts[2])
        elif v == _sk.Path.kConic_Verb: cur.conicTo(pts[1], pts[2], it.conicWeight())
        elif v == _sk.Path.kCubic_Verb: cur.cubicTo(pts[1], pts[2], pts[3])
        elif v == _sk.Path.kClose_Verb: cur.close()
    flush(cur); out.setFillType(p.getFillType()); return out
def _union(*ps):
    out = ps[0]
    for q in ps[1:]: out = _sk.Op(out, q, _sk.kUnion_PathOp)
    return _no_specks(out)
def _minus(a, b): return _sk.Op(a, b, _sk.kDifference_PathOp)
def _moved(p, dx, dy): q = _sk.Path(p); q.offset(dx, dy); return q

CEL_GRAD = [.22]                 # v3b: strength of the soft light-to-shade gradient inside every inked shape (0 = flat)
CEL_LIGHT = [(.45, -1.0)]        # the direction the light comes FROM on screen (x right, y down): the sun high-right by default
def inked(c, path, col, w=SET_W, shade=None, shade_col=None, soft=2.0, ink=CEL_INK, hi=None, hi_col=None, grad=None):
    """fill, a soft gradient inside the form (light side to shade side), one core shadow (a path clipped to the shape),
    an optional light shape, then the ink line"""
    c.drawPath(path, _fill(col))
    g = CEL_GRAD[0] if grad is None else grad
    if g > 0:
        b = path.computeTightBounds(); lx, ly = CEL_LIGHT[0]; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
        cx_, cy_ = b.centerX(), b.centerY(); R_ = max(b.width(), b.height()) * .5 + 1
        p0 = (cx_ + lx * R_, cy_ + ly * R_); p1 = (cx_ - lx * R_, cy_ - ly * R_)
        c.save(); c.clipPath(path, doAntiAlias=True)
        c.drawRect(b, _sk.Paint(Shader=_sk.GradientShader.MakeLinear(points=[p0, p1],
                   colors=[_col("#fff2d8", int(150 * g)), _col("#fff2d8", 0), _col("#2a1838", 0), _col("#2a1838", int(210 * g))], positions=[0, .38, .55, 1])))
        c.restore()
    if shade is not None or hi is not None:
        c.save(); c.clipPath(path, doAntiAlias=True)
        if shade is not None: c.drawPath(shade, _fill(shade_col or _shade(col), 255, soft))
        if hi is not None: c.drawPath(hi, _fill(hi_col or _lite(col, .3), 255, soft))
        c.restore()
    if w: c.drawPath(path, _stroke(ink, w))

def cel_surface(): return _sk.Surface(W, H)
def cel_np(S):
    a8 = S.makeImageSnapshot().toarray().astype(np.float32) / 255.0          # BGRA premultiplied
    a = a8[..., 3]; rgb = a8[..., [2, 1, 0]] / np.maximum(a[..., None], 1e-4)
    return np.clip(rgb, 0, 1), a
def cel_layers(items, base=None):
    """compose back to front: (rgb, a) pairs or Planes"""
    out = np.zeros((H, W, 3), np.float32) if base is None else base.copy()
    for it in items:
        if hasattr(it, "rgb"): rgb, a = it.rgb, np.clip(it.a, 0, 1)
        else: rgb, a = it
        out = out * (1 - a[..., None]) + rgb * a[..., None]
    return out
def cel_draw(fn):
    S = cel_surface(); c = S.getCanvas(); c.clear(_sk.ColorTRANSPARENT); fn(c); return cel_np(S)

# ---------------------------------------------------------------- sky
GOLD_SKY = ("#8c74a8", "#e8909a", "#ffc88a")       # golden hour: violet top, peach-pink middle, gold at the horizon
GOLD_CLOUD = ("#a87ea8", "#7a5a8c", "#ffd0a0")     # cloud body, its shade underside, the sun-lit top edge
def cloud_cel(c, x, y, s=1.0, col="#ffffff", under="#d8e2f4", seed=1, w=4.5, lit=None):
    r = _rnd.Random(seed)
    p = _sk.Path().addRRect(_sk.RRect.MakeRectXY(_sk.Rect.MakeLTRB(x - 150 * s, y - 30 * s, x + 150 * s, y + 6 * s), 18 * s, 18 * s))
    for i in range(6):
        p = _union(p, _oval(x + (-118 + i * 47 + r.uniform(-10, 10)) * s, y - (26 + r.uniform(0, 42) * math.sin((i + .5) / 6 * math.pi)) * s,
                            (44 + r.uniform(-6, 12)) * s, (38 + r.uniform(-6, 10)) * s))
    inked(c, p, col, w, shade=_sk.Path().addRect(_sk.Rect.MakeLTRB(x - 200 * s, y - 14 * s, x + 200 * s, y + 40 * s)), shade_col=under, soft=1.5,
          hi=_minus(p, _moved(p, -8 * s, 10 * s)) if lit else None, hi_col=lit, grad=0)

def sky_cel(c, top="#5aa6e6", bottom="#ffe2b0", horizon=1000, sun=None, sun_col="#fff4d6", clouds=(), cloud_col="#ffffff", cloud_under="#f0cfc0",
            mid=None, cloud_lit=None, y0=0):
    """sky gradient (top, mid, bottom), a sun with a glow shape, outlined clouds. gold(): the golden-hour preset."""
    mid = mid or _mixh(top, bottom, .45)
    c.drawRect(_sk.Rect.MakeLTRB(0, y0, W, horizon + 40), _sk.Paint(Shader=_sk.GradientShader.MakeLinear(
        points=[(0, y0), (0, horizon)], colors=[_col(top), _col(mid), _col(bottom)], positions=[0, .55, 1])))
    if sun:
        sx, sy, sr = sun
        c.drawCircle(sx, sy, sr * 3.2, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeRadial((sx, sy), sr * 3.2,
                     [_col(sun_col, 150), _col(sun_col, 40), _col(sun_col, 0)], [0, .4, 1])))
        c.drawCircle(sx, sy, sr, _fill(sun_col))
    for i, cl in enumerate(clouds):
        cx, cy, cs = cl[:3]
        cloud_cel(c, cx, cy, cs, cloud_col, cloud_under, seed=i + 3, lit=cloud_lit)
def gold(**kw):
    """sky_cel keyword preset for the golden hour"""
    d = dict(top=GOLD_SKY[0], mid=GOLD_SKY[1], bottom=GOLD_SKY[2], sun_col="#fff0c8", cloud_col=GOLD_CLOUD[0], cloud_under=GOLD_CLOUD[1], cloud_lit=GOLD_CLOUD[2])
    d.update(kw); return d
def sun_glow(c, x, y, r, col="#fff0c8", k=1.0):
    """the low sun: a big soft glow shape and a crisp disc (the one soft light shape allowed)"""
    c.drawCircle(x, y, r * 6, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeRadial((x, y), r * 6,
                 [_col(col, int(200 * k)), _col(col, int(70 * k)), _col(col, 0)], [0, .35, 1])))
    c.drawCircle(x, y, r, _fill(col))

# ---------------------------------------------------------------- land
def hills_cel(c, y, col, amp=60, seed=1, step=200, w=SET_W):
    r = _rnd.Random(seed); pts = [(-60, y)]; x = -60
    while x < W + 200: x += step * r.uniform(.7, 1.3); pts.append((x, y - r.uniform(0, amp)))
    p = _smooth(pts, False, k=.2); p.lineTo(W + 300, H + 50); p.lineTo(-60, H + 50); p.close()
    inked(c, p, col, w)

def canopy_cel(c, x, y, s, col, seed=1, w=SET_W):
    r = _rnd.Random(seed); cn = _oval(x, y, 120 * s, 90 * s)
    for i in range(7):
        a = i / 7 * 6.283 + r.uniform(-.3, .3); cn = _union(cn, _oval(x + 120 * s * math.cos(a), y + 80 * s * math.sin(a), r.uniform(55, 85) * s, r.uniform(50, 75) * s))
    inked(c, cn, col, w, shade=_minus(cn, _moved(cn, -22 * s, -36 * s)), shade_col=_shade(col, .74))
    for i in range(6):
        lx, ly = x + r.uniform(-130, 100) * s, y + r.uniform(-90, 30) * s
        c.drawPath(_smooth([(lx - 18 * s, ly + 6 * s), (lx, ly - 6 * s), (lx + 18 * s, ly + 6 * s)], False), _stroke(_lite(col, .22), 5 * s))

def trunk_cel(c, x, yb, yt, w, col="#8a6048", seed=1, lw=SET_W, roots=True):
    """an outlined tree trunk from yb up to yt (off the top), slightly tapered and bent, bark lines, roots at the foot"""
    r = _rnd.Random(seed); bend = r.uniform(-.06, .06) * (yb - yt)
    L = [(x - w / 2, yb), (x - w * .45 + bend * .5, (yb + yt) / 2), (x - w * .4 + bend, yt)]
    R_ = [(x + w * .4 + bend, yt), (x + w * .45 + bend * .5, (yb + yt) / 2), (x + w / 2, yb)]
    pts = L + R_
    if roots:
        pts = [(x - w * .95, yb + 6), (x - w * .55, yb - w * .25)] + L[1:] + R_[:-1] + [(x + w * .55, yb - w * .25), (x + w * 1.0, yb + 6)]
    p = _smooth(pts, True, k=.12)
    sh = _poly([(x + w * .12 + bend, yt - 10), (x + w * .6 + bend, yt - 10), (x + w * 1.1, yb + 20), (x + w * .15, yb + 20)])
    inked(c, p, col, lw, shade=sh, shade_col=_shade(col, .7))
    for i in range(int((yb - yt) / 110)):
        yy = yt + 60 + i * 110 + r.uniform(-30, 30); xx = x + r.uniform(-.25, .2) * w + bend * (1 - (yy - yt) / (yb - yt))
        c.drawPath(_smooth([(xx, yy), (xx + r.uniform(-6, 6), yy + 40), (xx + r.uniform(-4, 4), yy + 70)], False), _stroke(_shade(col, .55), 3.2))

def fern_cel(c, base, tip, w=50, col="#4f9a3a", seed=1, lw=4.0):
    r = _rnd.Random(seed); (bx, by), (tx, ty) = base, tip
    mx, my = (bx + tx) / 2 + (ty - by) * .12, (by + ty) / 2
    stem = [(bx, by), (mx, my), (tx, ty)]
    n = 9
    for i in range(1, n):
        t = i / n; px = (1 - t) ** 2 * bx + 2 * (1 - t) * t * mx + t * t * tx; py = (1 - t) ** 2 * by + 2 * (1 - t) * t * my + t * t * ty
        dx, dy = 2 * (1 - t) * (mx - bx) + 2 * t * (tx - mx), 2 * (1 - t) * (my - by) + 2 * t * (ty - my); L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L; ln = w * (1 - t * .75)
        for sgn in (-1, 1):
            ex, ey = px + nx * ln * sgn + dx / L * ln * .35, py + ny * ln * sgn + dy / L * ln * .35
            leaf = _smooth([(px, py), ((px + ex) / 2 + dx / L * ln * .18, (py + ey) / 2 + dy / L * ln * .18), (ex, ey), ((px + ex) / 2 - dx / L * ln * .12, (py + ey) / 2 - dy / L * ln * .12)], True, k=.22)
            inked(c, leaf, col if sgn > 0 else _shade(col, .82), lw * .8)
    c.drawPath(_smooth(stem, False), _stroke(CEL_INK, lw * 1.4)); c.drawPath(_smooth(stem, False), _stroke(_shade(col, .6), lw * .6))

def mushroom_cel(c, x, y, s=1.0, cap="#d8483a", stem="#f2e6cc", lw=SET_W):
    st = _smooth([(x - 16 * s, y), (x - 12 * s, y - 50 * s), (x + 12 * s, y - 50 * s), (x + 18 * s, y)], True, k=.15)
    inked(c, st, stem, lw, shade=_poly([(x + 2 * s, y - 60 * s), (x + 30 * s, y - 60 * s), (x + 30 * s, y + 5), (x + 4 * s, y + 5)]))
    cp = _smooth([(x - 56 * s, y - 42 * s), (x - 40 * s, y - 84 * s), (x, y - 100 * s), (x + 40 * s, y - 84 * s), (x + 56 * s, y - 42 * s), (x, y - 50 * s)], True, k=.18)
    inked(c, cp, cap, lw, shade=_oval(x + 30 * s, y - 50 * s, 50 * s, 20 * s))
    for dx, dy, rr in ((-24, -74, 9), (10, -86, 7), (30, -66, 8), (-6, -60, 6)):
        c.drawPath(_oval(x + dx * s, y + dy * s, rr * s, rr * .8 * s), _fill("#fff6e6")); c.drawPath(_oval(x + dx * s, y + dy * s, rr * s, rr * .8 * s), _stroke(CEL_INK, 2.2))

def tuft_cel(c, x, y, s=1.0, col="#5aa83e", lw=3.6, seed=1, n=5, lean=0.0):
    r = _rnd.Random(seed)
    for i in range(n):
        dx = (i - (n - 1) / 2) * 9 * s; h = r.uniform(26, 52) * s * (1.2 - abs(i - (n - 1) / 2) / n); bend = (r.uniform(-12, 12) + lean * 20) * s
        bl = _smooth([(x + dx - 5 * s, y), (x + dx + bend * .5, y - h * .55), (x + dx + bend, y - h), (x + dx + bend * .4 + 2 * s, y - h * .5), (x + dx + 5 * s, y)], True, k=.15)
        inked(c, bl, col if i % 2 else _shade(col, .8), lw)

def log_cel(c, x0, y0, x1, y1, r=60, col="#8a6048", moss="#6aa840", lw=SET_W):
    ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang), math.cos(ang)
    body = _poly([(x0 + nx * r, y0 + ny * r), (x1 + nx * r, y1 + ny * r), (x1 - nx * r, y1 - ny * r), (x0 - nx * r, y0 - ny * r)])
    inked(c, body, col, lw, shade=_poly([(x0 + nx * r, y0 + ny * r), (x1 + nx * r, y1 + ny * r), (x1 + nx * r * .2, y1 + ny * r * .2), (x0 + nx * r * .2, y0 + ny * r * .2)]))
    end = _sk.Path().addOval(_sk.Rect.MakeLTRB(x1 - r * .55, y1 - r, x1 + r * .55, y1 + r))
    inked(c, end, "#d8b080", lw); c.drawPath(_oval(x1, y1, r * .3, r * .55), _stroke("#a07850", 3)); c.drawPath(_oval(x1, y1, r * .12, r * .25), _stroke("#a07850", 3))
    mp = _smooth([(x0 + nx * -r * 1.05, y0 - ny * r * 1.05), ((x0 + x1) / 2 - nx * r * 1.25, (y0 + y1) / 2 - ny * r * 1.25), (x1 - r * .3 - nx * r * 1.05, y1 - ny * r * 1.05),
                  (x1 - r * .4 - nx * r * .6, y1 - ny * r * .6), ((x0 + x1) / 2 - nx * r * .7, (y0 + y1) / 2 - ny * r * .55), (x0 - nx * r * .5, y0 - ny * r * .5)], True, k=.2)
    inked(c, mp, moss, lw * .8, shade=_moved(mp, 0, r * .25))

def stone_cel(c, x, y, rx, ry=None, col="#9a8e86", seed=1, lw=SET_W):
    ry = ry or rx * .7; r = _rnd.Random(seed)
    pts = [(x + rx * math.cos(a) * r.uniform(.85, 1.1), y + ry * math.sin(a) * r.uniform(.85, 1.1)) for a in np.linspace(0, 6.283, 9)[:-1]]
    p = _smooth(pts, True, k=.18)
    inked(c, p, col, lw, shade=_oval(x + rx * .35, y + ry * .45, rx * .9, ry * .7), hi=_oval(x - rx * .35, y - ry * .45, rx * .35, ry * .22), hi_col=_lite(col, .35))

def puddle_cel(c, x, y, rx, ry, sky="#a8c8e8", lw=4.0, rim="#6a5a48"):
    p = _smooth([(x + rx * math.cos(a) * (1 + .12 * math.sin(3 * a)), y + ry * math.sin(a)) for a in np.linspace(0, 6.283, 13)[:-1]], True, k=.2)
    inked(c, p, sky, lw, ink=rim, shade=_oval(x, y + ry * .55, rx * 1.1, ry * .6), shade_col=_shade(sky, .8))
    c.drawLine(x - rx * .5, y - ry * .2, x + rx * .15, y - ry * .2, _stroke("#ffffff", 4)); c.drawLine(x + rx * .25, y - ry * .2, x + rx * .4, y - ry * .2, _stroke("#ffffff", 4))

def ground_cel(c, y, near="#6aa040", far="#9cc060", lw=SET_W, patches=10, seed=3):
    p = _sk.Path().addRect(_sk.Rect.MakeLTRB(-20, y, W + 20, H + 20))
    c.drawPath(p, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeLinear(points=[(0, y), (0, H)], colors=[_col(far), _col(near)])))
    r = _rnd.Random(seed)
    for i in range(patches):
        yy = y + (H - y) * r.random() ** 1.3; k = .4 + 1.4 * (yy - y) / (H - y); xx = r.uniform(0, W)
        c.drawPath(_oval(xx, yy, 90 * k, 14 * k), _fill(_shade(near, .86)))
    c.drawLine(-20, y, W + 20, y, _stroke(CEL_INK, lw))

def treeline_cel(c, y, col="#6a9a70", seed=2, lw=SET_W, h=(80, 160)):
    r = _rnd.Random(seed); pts = [(-60, y)]; x = -60
    while x < W + 100:
        w = r.uniform(70, 130); hh = r.uniform(*h)
        for a in np.linspace(math.pi, 0, 5): pts.append((x + w / 2 + w / 2 * math.cos(a), y - hh * .6 - hh * .4 * math.sin(a)))
        x += w * .85
    pts += [(W + 60, y), (W + 60, H + 40), (-60, H + 40)]
    inked(c, _poly(pts), col, lw)

# ---------------------------------------------------------------- the pit, illustrated
PIT_BANDS = ["#c99a62", "#b5845a", "#a07458", "#8a6a5e", "#75626a", "#5e5e72", "#4f5a70", "#465468"]
def pit_up_cel(c, cx=540, cy=300, rx=470, ry=150, floor_y=1430, sky=("#58a4e6", "#ffe0b0"), sun=None, clouds=(), bands=PIT_BANDS,
               seed=5, lw=SET_W, crowd_draw=None, floor_col=("#7a6a5c", "#5e5a60"), puddle=(330, 1640, 170, 34), roots=7, stones=26, part="all",
               dense=True, clusters=10, cloud=None):
    """looking up from inside the pit: the sky disc at the top, the wall in strata bands (warm brown at the top to cool teal-violet
    lower), outlined stones and hanging roots, the rim lip with grass tufts, and the floor (mid-tone damp earth with a puddle).
    crowd_draw(c, rim_pts): draws the crowd at the rim BEFORE the lip grass goes over their feet. Returns the opening (cx, cy, rx, ry)."""
    r = _rnd.Random(seed)
    if part == "lip": return _pit_lip(c, cx, cy, rx, ry, lw)
    # the wall: bands as nested ellipses, outermost (lowest, nearest) first; every band outlined
    nb = len(bands)
    for i in reversed(range(nb)):
        t = (i + 1) / nb
        erx = rx + (W * .95 - rx) * t ** 1.1 + 260 * t; ery = ry + (floor_y - cy + 220) * t ** 1.25; ecy = cy + 20 * t
        p = _smooth([(cx + erx * math.cos(a) * (1 + .035 * math.sin(5 * a + i)), ecy + ery * math.sin(a) * (1 + .03 * math.sin(7 * a + i * 2)))
                     for a in np.linspace(0, 6.283, 41)[:-1]], True, k=.17)
        col = bands[i]
        inked(c, p, col, lw * .9)
        if dense: soil_marks(c, p, cx - erx, ecy - ery, cx + erx, ecy + ery, col, n=int(40 + 50 * t), seed=seed * 13 + i, s=.7 + .6 * t)
        c.save(); c.clipPath(p, doAntiAlias=True)
        # the light side (sun side, upper right of each band) a little warmer: one soft core shadow on the far side
        c.drawPath(_oval(cx - erx * .9, ecy + ery * .2, erx * .6, ery * .9), _fill(_shade(col, .8), 255, 30))
        c.restore()
    # stones and roots in the bands
    for i in range(stones):
        a = r.uniform(.15, math.pi - .15); t = r.uniform(.15, .95)
        erx = rx + (W * .95 - rx) * t ** 1.1 + 260 * t; ery = ry + (floor_y - cy + 220) * t ** 1.25
        x = cx + erx * math.cos(a) * r.uniform(.6, 1.0); y = cy + ery * math.sin(a) * r.uniform(.5, .95)
        if y > floor_y - 30: continue
        sz = 10 + 26 * t
        stone_cel(c, x, y, sz, sz * .65, col=_mixh("#a09088", bands[min(nb - 1, int(t * nb))], .35), seed=i, lw=lw * .8)
    for i in range(roots):
        a = r.uniform(.25, math.pi - .25); x0 = cx + rx * 1.02 * math.cos(a) * -1; y0 = cy + ry * math.sin(a) * .9 + 8
        x0 = cx + r.uniform(-1, 1) * rx * .95; y0 = cy + ry * math.sqrt(max(0, 1 - ((x0 - cx) / rx) ** 2)) + 10
        L = r.uniform(120, 300); pts = [(x0, y0), (x0 + r.uniform(-30, 30), y0 + L * .4), (x0 + r.uniform(-50, 50), y0 + L * .75), (x0 + r.uniform(-60, 60), y0 + L)]
        c.drawPath(_smooth(pts, False), _stroke(CEL_INK, 9)); c.drawPath(_smooth(pts, False), _stroke("#7a5440", 5))
        c.drawPath(_smooth([pts[1], (pts[1][0] + r.uniform(-40, 40), pts[1][1] + 50)], False), _stroke(CEL_INK, 5.5))
        c.drawPath(_smooth([pts[1], (pts[1][0] + r.uniform(-40, 40), pts[1][1] + 50)], False), _stroke("#7a5440", 2.5))
    if dense:
        for i in range(clusters):
            a = r.uniform(.1, math.pi - .1); t = r.uniform(.2, .9)
            erx = rx + (W * .95 - rx) * t ** 1.1 + 260 * t; ery = ry + (floor_y - cy + 220) * t ** 1.25
            x = cx + erx * math.cos(a) * r.uniform(.55, .95); y = cy + ery * math.sin(a) * r.uniform(.45, .9)
            if y < floor_y - 40: pebbles(c, x, y, n=r.randint(3, 5), s=.6 + .7 * t, col="#a09088", seed=200 + i, lw=lw * .7)
    # the floor: mid-tone damp earth (never black), stones, a puddle with a reflection line
    fl = _smooth([(-40, floor_y + 30), (260, floor_y - 10), (540, floor_y - 24), (820, floor_y - 8), (W + 40, floor_y + 30), (W + 40, H + 40), (-40, H + 40)], True, k=.15)
    c.drawPath(fl, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeLinear(points=[(0, floor_y), (0, H)], colors=[_col(floor_col[0]), _col(floor_col[1])])))
    c.drawPath(fl, _stroke(CEL_INK, lw))
    for i in range(10):
        x = r.uniform(30, W - 30); y = floor_y + 40 + (H - floor_y - 60) * r.random() ** 1.4; s = .5 + (y - floor_y) / (H - floor_y)
        stone_cel(c, x, y, 22 * s, 14 * s, col="#8a7e7a", seed=40 + i, lw=lw * .8)
    if dense:
        soil_marks(c, fl, 0, floor_y, W, H, floor_col[0], n=90, seed=seed + 77, s=1.2)
        for i in range(5): pebbles(c, r.uniform(60, W - 60), r.uniform(floor_y + 80, H - 60), n=4, s=1.2, col="#8a7e7a", seed=300 + i, lw=lw * .8)
    if puddle: puddle_cel(c, *puddle, sky=_mixh(sky[-1], "#ffffff", .1))
    # the sky disc and the crowd at the rim
    op = _oval(cx, cy, rx, ry)
    c.save(); c.clipPath(op, doAntiAlias=True)
    c.drawRect(_sk.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), _sk.Paint(Shader=_sk.GradientShader.MakeLinear(
        points=[(0, cy - ry), (0, cy + ry)], colors=[_col(k) for k in sky])))
    if sun:
        sx, sy, sr = sun
        c.drawCircle(sx, sy, sr * 2.6, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeRadial((sx, sy), sr * 2.6, [_col("#fff4d6", 160), _col("#fff4d6", 0)], [0, 1])))
        c.drawCircle(sx, sy, sr, _fill("#fff4d6"))
    ccol = cloud or (GOLD_CLOUD if len(sky) > 2 else ("#ffffff", "#f0d4c8", None))
    for i, cl in enumerate(clouds): cloud_cel(c, cl[0], cl[1], cl[2], ccol[0], ccol[1], seed=i + 11, w=3.5, lit=ccol[2])
    c.restore()
    rim_pts = [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 40)]
    if crowd_draw: crowd_draw(c, rim_pts)
    if part == "all": _pit_lip(c, cx, cy, rx, ry, lw)
    return (cx, cy, rx, ry)

def _pit_lip(c, cx, cy, rx, ry, lw):
    # the lip: a dark-green turf ring with grass tufts hanging over the edge, ink
    op = _oval(cx, cy, rx, ry)
    lip = _minus(_oval(cx, cy, rx + 34, ry + 22), _oval(cx, cy, rx, ry))
    inked(c, lip, "#5a8a3a", lw, shade=_moved(_oval(cx, cy, rx + 34, ry + 22), 0, 24), shade_col="#3e6a34")
    c.drawPath(op, _stroke(CEL_INK, lw))
    for i, a in enumerate(np.linspace(0, 6.283, 34)[:-1]):
        x = cx + (rx + 6) * math.cos(a); y = cy + (ry + 4) * math.sin(a)
        tuft_cel(c, x, y + 8, .8 + .3 * math.sin(a * 3), "#6ab040", lw=3.2, seed=i, n=4)
    return (cx, cy, rx, ry)

PALS = {   # sky (top, mid, bottom), cloud (body, shade, lit edge), rim light, far hills, far trees: the story sun sinks shot by shot
    12: (("#8fa8dc", "#f2b8a8", "#ffe4b0"), ("#b8a8c8", "#8a7aa0", "#fff0d0"), "#ffd890", "#a8b0b8", "#8a9a8a"),
    11: (("#8c9ad0", "#f0a8a0", "#ffd8a0"), ("#b09cc0", "#86709a", "#ffe8c8"), "#ffd080", "#a8a0b0", "#8a908a"),
    10: (("#8a88c0", "#ec9c9c", "#ffd096"), ("#a88cb4", "#7e6494", "#ffdcb0"), "#ffc878", "#a894a8", "#8a8686"),
    9:  (("#8c74a8", "#e8909a", "#ffc88a"), ("#a87ea8", "#7a5a8c", "#ffd0a0"), "#ffc070", "#b08aa0", "#8a7a8a"),
    6:  (("#6a5090", "#e0707a", "#ff9a5a"), ("#9a6a9a", "#6a4a7a", "#ffb890"), "#ffa060", "#a07090", "#7a6080"),
    5:  (("#5a4488", "#d0607a", "#ff8040"), ("#8a5a90", "#5e3e72", "#ffa070"), "#ff9050", "#906088", "#6a5078"),
    "cold":    (("#4e5e80", "#7e8ea8", "#b4c0d0"), ("#8a96aa", "#5e6a80", "#d0dae6"), "#d0e0f4", "#7a8698", "#6a7686"),
    "stadium": (("#c0704a", "#ffa850", "#ffe8a0"), ("#e89a70", "#b06a50", "#fff4c8"), "#ffe080", "#d0906a", "#a87a5a"),
}
def pal(sun):
    """(sky3, cloud3, rim, hills, trees) for a sun value (12 high gold ... 5 red, 'cold', 'stadium')"""
    if sun in PALS: return PALS[sun]
    ks = [k for k in PALS if isinstance(k, int)]
    return PALS[min(ks, key=lambda k: abs(k - sun))]

def rim_below_cel(c, lip_y=1480, sky=None, sun=(860, 1180, 50), clouds=((260, 260, .8), (800, 420, .55), (520, 150, .45)),
                  bands=PIT_BANDS, seed=8, lw=SET_W, part="all", far=True, P=None, ground_top=None, ferns=0):
    """the rim seen from just inside the pit (a low camera) or at the crowd's height (ground_top < lip_y: a moss ledge from
    ground_top to the lip, with tufts and ferns): golden-hour sky with outlined clouds and a sun glow, far hills and treeline,
    then the pit's top wall bands from lip_y down (soil marks, pebble clusters, roots) and the turf lip.
    P: a pal() tuple (default: pal(9)). part="back": sky + far land (+ ledge); part="front": the lip + wall only (over the crowd's feet)."""
    r = _rnd.Random(seed)
    P = P or pal(9)
    hz = ground_top if ground_top is not None else lip_y
    if part in ("all", "back"):
        sk = sky or P[0]
        sky_cel(c, top=sk[0], mid=sk[1], bottom=sk[-1], horizon=hz, sun=sun, clouds=clouds, cloud_col=P[1][0], cloud_under=P[1][1], cloud_lit=P[1][2],
                sun_col="#fff0c8")
        if sun: sun_glow(c, *sun)
        if far:
            hills_cel(c, hz - 120, P[3], amp=70, seed=seed + 1, step=280, w=lw * .8)
            treeline_cel(c, hz - 20, col=P[4], seed=seed + 2, lw=lw * .85, h=(70, 140))
        if ground_top is not None and ground_top < lip_y:
            gp = _sk.Path().addRect(_sk.Rect.MakeLTRB(-20, ground_top, W + 20, lip_y + 40))
            c.drawPath(gp, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeLinear(points=[(0, ground_top), (0, lip_y)],
                       colors=[_col(_mixh("#8aa858", P[3], .35)), _col("#5a8a38")])))
            c.drawLine(-20, ground_top, W + 20, ground_top, _stroke(CEL_INK, lw))
            soil_marks(c, gp, 0, ground_top, W, lip_y, "#6a9a40", n=int((lip_y - ground_top) / 4), seed=seed + 9, s=.6 + (lip_y - ground_top) / 900)
            rr = _rnd.Random(seed + 3)
            for i in range(int(W / 70)):
                yy = ground_top + (lip_y - ground_top) * rr.random() ** .8
                tuft_cel(c, rr.uniform(0, W), yy, .5 + 1.0 * (yy - ground_top) / max(1, lip_y - ground_top), "#5aa83e", seed=i + 50, n=5)
            for i in range(ferns):
                bx = rr.uniform(-40, W + 40); by = lip_y - rr.uniform(0, 40)
                fern_cel(c, (bx, by), (bx + rr.uniform(-160, 160), by - rr.uniform(240, 420)), w=rr.uniform(70, 110), col=rr.choice(("#3f8a34", "#4f9a3a", "#357a30")), seed=i + 20, lw=5)
    if part in ("all", "front"):
        ys = [lip_y, lip_y + 150, lip_y + 300, H + 40]
        for i in range(3):
            y0, y1 = ys[i], ys[i + 1]
            pts = [(-40, y0)] + [(x, y0 + 10 * math.sin(x / 140 + i * 2 + seed)) for x in range(0, W + 80, 90)] + [(W + 40, y0), (W + 40, H + 40), (-40, H + 40)]
            p = _smooth(pts, True, k=.12)
            inked(c, p, bands[i], lw * .9, shade=_sk.Path().addRect(_sk.Rect.MakeLTRB(-40, y0 + (y1 - y0) * .55, W + 40, H + 40)), shade_col=_shade(bands[i], .86))
            soil_marks(c, p, 0, y0, W, min(H, y1 + 20), bands[i], n=70, seed=seed * 5 + i, s=1.1)
        for i in range(7):
            pebbles(c, r.uniform(40, W - 40), lip_y + r.uniform(70, H - lip_y - 30), n=r.randint(3, 5), s=1.2, col="#a09088", seed=60 + i, lw=lw * .8)
        for i in range(4):
            x0 = r.uniform(60, W - 60); y0 = lip_y + 30; L = r.uniform(160, 320)
            root_cel(c, [(x0, y0), (x0 + r.uniform(-30, 30), y0 + L * .4), (x0 + r.uniform(-50, 50), y0 + L * .75), (x0 + r.uniform(-60, 60), y0 + L)],
                     w=r.uniform(9, 14), seed=i + 3, lw=lw * .8)
        top = [(x, lip_y - 18 + 6 * math.sin(x / 70 + seed)) for x in range(-40, W + 80, 60)]
        bot = [(x, lip_y + 26 + r.uniform(-8, 14)) for x in range(W + 40, -80, -45)]
        turf = _smooth(top + bot, True, k=.14)
        inked(c, turf, "#5a8a3a", lw, shade=_sk.Path().addRect(_sk.Rect.MakeLTRB(-40, lip_y + 8, W + 40, lip_y + 60)), shade_col="#3e6a34")
        grass_band(c, lip_y - 8, s=1.15, col="#6ab040", seed=seed + 40, step=40)

# ---------------------------------------------------------------- v3b texture: still sharp, every mark drawn
def soil_marks(c, clip, x0, y0, x1, y1, col, n=60, seed=1, s=1.0):
    """drawn soil texture inside a band: short dark dashes and ticks, small light flecks, all crisp"""
    r = _rnd.Random(seed); c.save(); c.clipPath(clip, doAntiAlias=True)
    dk = _shade(col, .66); lt = _lite(col, .22)
    for i in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); L = r.uniform(10, 28) * s; a = r.uniform(-.35, .35)
        c.drawLine(x, y, x + L * math.cos(a), y + L * math.sin(a), _stroke(dk, r.uniform(2.2, 3.4) * s))
        if i % 3 == 0:
            c.drawCircle(x + r.uniform(-30, 30) * s, y + r.uniform(-14, 14) * s, r.uniform(2, 3.5) * s, _fill(lt))
    c.restore()

def pebbles(c, x, y, n=4, s=1.0, col="#a09088", seed=1, lw=3.5):
    """a cluster of small outlined pebbles, the biggest first"""
    r = _rnd.Random(seed)
    for i in range(n):
        rr = (16 - i * 2.2) * s * r.uniform(.8, 1.2)
        stone_cel(c, x + r.uniform(-28, 28) * s, y + r.uniform(-10, 10) * s, rr, rr * .7, col=_mixh(col, "#ffffff" if i % 2 else "#3a3050", .12), seed=seed * 7 + i, lw=lw)

def root_cel(c, pts, w=16, col="#7a5440", lw=SET_W, twigs=3, seed=1):
    """a thick outlined root (a tapered tube along pts) with a few thin twigs"""
    r = _rnd.Random(seed)
    path = _smooth(pts, False)
    c.drawPath(path, _stroke(CEL_INK, w + lw * 2)); c.drawPath(path, _stroke(col, w))
    c.drawPath(path, _stroke(_lite(col, .25), max(1.5, w * .22)))
    for i in range(twigs):
        k = r.randint(1, len(pts) - 1); (x, y) = pts[k]; L = r.uniform(40, 90) * w / 16; a = r.uniform(.6, 2.5)
        tw = _smooth([(x, y), (x + math.cos(a) * L * .5 + r.uniform(-10, 10), y + math.sin(a) * L * .5), (x + math.cos(a) * L, y + math.sin(a) * L)], False)
        c.drawPath(tw, _stroke(CEL_INK, w * .35 + lw)); c.drawPath(tw, _stroke(col, w * .35))

def leaves_cel(c, x, y, s=1.0, ang=0.0, col="#3f8a34", n=5, seed=1, lw=SET_W):
    """a spray of big outlined leaves from (x, y), fanning about the angle ang (degrees, 0 = right, -90 = up): frame-edge foreground"""
    r = _rnd.Random(seed)
    for i in range(n):
        a = math.radians(ang + (i - (n - 1) / 2) * 24 + r.uniform(-8, 8)); L = r.uniform(150, 230) * s; wd = L * .26
        ex, ey = x + math.cos(a) * L, y + math.sin(a) * L; nx, ny = -math.sin(a), math.cos(a)
        mx, my = x + math.cos(a) * L * .5, y + math.sin(a) * L * .5
        leaf = _smooth([(x, y), (mx + nx * wd, my + ny * wd), (ex, ey), (mx - nx * wd, my - ny * wd)], True, k=.2)
        cc = col if i % 2 else _shade(col, .84)
        inked(c, leaf, cc, lw, shade=_minus(leaf, _moved(leaf, nx * wd * .5, ny * wd * .5)), shade_col=_shade(cc, .72))
        c.drawPath(_smooth([(x, y), (mx, my), (ex - math.cos(a) * L * .1, ey - math.sin(a) * L * .1)], False), _stroke(_shade(cc, .6), 2.5))

def grass_band(c, y, x0=-20, x1=None, s=1.0, col="#5aa83e", seed=1, step=46):
    """a row of tufts along y"""
    x1 = W + 20 if x1 is None else x1; r = _rnd.Random(seed); x = x0
    while x < x1:
        tuft_cel(c, x, y + r.uniform(-6, 6), s * r.uniform(.8, 1.25), col, lw=3.6, seed=int(x) + seed, n=r.choice((4, 5, 6)), lean=r.uniform(-.4, .4))
        x += step * s * r.uniform(.7, 1.3)

def figure_light(rgb, a, light=None, rim_col="#ffd890", rim_px=5.0, ink_px=7.0, grad=.22, occl=None):
    """the light layer for a raster figure (people, props): a soft gradient inside the figure along the light, and a rim of
    light just inside the ink on the sun side. Dark pixels (the ink) are left alone. Returns (rgb, a)."""
    import cv2 as _cv
    lx, ly = light or CEL_LIGHT[0]; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
    m = a > .5
    if not m.any(): return rgb, a
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = max(x1 - x0, y1 - y0) / 2 + 1
    t = np.clip(((xx - cx) * lx + (yy - cy) * ly) / R, -1, 1)                   # +1 toward the light
    sub = rgb[y0:y1, x0:x1].copy(); lum = sub.mean(-1)
    keep = (lum > .22)[..., None]
    lite = np.array(D.C("#fff2d8"), np.float32); dark = np.array(D.C("#2a1838"), np.float32)
    up = np.clip(t, 0, 1)[..., None] * grad * .55; dn = np.clip(-t, 0, 1)[..., None] * grad
    sub = np.where(keep, sub * (1 - up - dn) + lite * up + dark * dn, sub)
    # rim: inside the figure, within ink_px..ink_px+rim_px of the edge, on the side facing the light
    am = (a[y0:y1, x0:x1] > .5).astype(np.uint8)
    dist = _cv.distanceTransform(np.pad(am, 2), _cv.DIST_L2, 5)[2:-2, 2:-2]
    sh = int(round(ink_px + rim_px))
    M = np.float32([[1, 0, -lx * sh], [0, 1, -ly * sh]])
    shifted = _cv.warpAffine(np.pad(am, 0), M, (am.shape[1], am.shape[0]), borderValue=0)
    rim = (dist > ink_px * .8) & (dist < ink_px + rim_px) & (shifted == 0) & keep[..., 0]
    rimf = _cv.GaussianBlur(rim.astype(np.float32), (0, 0), .7)[..., None]
    sub = sub * (1 - rimf * .85) + np.array(D.C(rim_col), np.float32) * rimf * .85
    out = rgb.copy(); out[y0:y1, x0:x1] = sub
    return out, a

def contact(c, x, y, rx, ry, k=.5):
    """a contact/occlusion shadow: a flat dark oval with a slightly soft edge where a form meets the ground"""
    c.drawOval(_sk.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), _sk.Paint(AntiAlias=True, Color=_sk.Color(40, 22, 40, int(255 * k)),
               MaskFilter=_sk.MaskFilter.MakeBlur(_sk.kNormal_BlurStyle, max(2, ry * .25))))


def pit_down_cel(c, rim=(540, 560, 760, 640), floor=(540, 1330, 300, 120), P=None, bands=PIT_BANDS, seed=4, lw=SET_W, part="all"):
    """looking DOWN into the pit from high over its centre: moss ground outside the rim (top corners), the rim as a big ellipse,
    the wall in strata bands narrowing down to the floor (mid-tone earth, a puddle). part="back" / "lip" (the turf ring only)."""
    P = P or pal(9); r = _rnd.Random(seed)
    rx0, ry0, rrx, rry = rim; fx, fy, frx, fry = floor
    if part in ("all", "back"):
        c.drawRect(_sk.Rect.MakeLTRB(0, 0, W, H), _fill("#5a8a38"))
        soil_marks(c, _sk.Path().addRect(_sk.Rect.MakeLTRB(0, 0, W, H)), 0, 0, W, H, "#6a9a40", n=260, seed=seed + 1, s=1.2)
        nb = len(bands)
        for i in range(nb + 1):
            t = i / nb
            cx = rx0 + (fx - rx0) * t; cy = ry0 + (fy - ry0) * t ** .8
            ex = rrx + (frx - rrx) * t ** .7; ey = rry + (fry - rry) * t ** .7
            p = _smooth([(cx + ex * math.cos(a) * (1 + .03 * math.sin(5 * a + i)), cy + ey * math.sin(a) * (1 + .03 * math.sin(7 * a + i)))
                         for a in np.linspace(0, 6.283, 41)[:-1]], True, k=.17)
            col = bands[min(i, nb - 1)] if i < nb else "#7a6a5c"
            inked(c, p, col, lw * .9, shade=_moved(p, ex * .18, 0), shade_col=_shade(col, .82))
            if i < nb: soil_marks(c, p, cx - ex, cy - ey, cx + ex, cy + ey, col, n=40 + i * 6, seed=seed * 11 + i, s=1.0 - .5 * t)
        for i in range(12):
            a = r.uniform(0, 6.283); t = r.uniform(.1, .8)
            cx = rx0 + (fx - rx0) * t; cy = ry0 + (fy - ry0) * t ** .8; ex = rrx + (frx - rrx) * t ** .7; ey = rry + (fry - rry) * t ** .7
            pebbles(c, cx + ex * .85 * math.cos(a), cy + ey * .85 * math.sin(a), n=3, s=1.0 - .5 * t, seed=400 + i, lw=lw * .7)
        puddle_cel(c, fx - frx * .3, fy + fry * .25, frx * .35, fry * .25, sky=_mixh(P[0][-1], "#ffffff", .1))
    if part in ("all", "lip"):
        ring = _minus(_oval(rx0, ry0, rrx + 40, rry + 36), _oval(rx0, ry0, rrx, rry))
        inked(c, ring, "#5a8a38", lw, shade=_minus(_oval(rx0, ry0, rrx + 40, rry + 36), _moved(_oval(rx0, ry0, rrx + 40, rry + 36), 0, -24)), shade_col="#3e6a34")
        c.drawPath(_oval(rx0, ry0, rrx, rry), _stroke(CEL_INK, lw))
        for i, a in enumerate(np.linspace(0, 6.283, 60)[:-1]):
            tuft_cel(c, rx0 + (rrx + 10) * math.cos(a), ry0 + (rry + 8) * math.sin(a) + 6, .9, "#6ab040", lw=3.2, seed=i + 5, n=4)
