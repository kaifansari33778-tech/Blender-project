"""depthlight.py - the depth and light passes measured on the Historically frames (2026-12-07).

Numbers this kit is tuned to (agents/artist/research/historically_depth_light_study.md):
  ink on the hero   10-20 px at 1080 wide (median 14), near-neutral dark (24,20,26)
  ink on far planes  4-8 px, lighter and tinted toward the plane colour
  far-plane blur     1-3 px sigma (they soften, they do not smear); lens foreground 6-12
  far-plane contrast 1/3 to 1/2 of the hero's (haze), chroma muted (hero cloth chroma ~11, ours was ~22)
  faces              not paper white: median L 67-92 with a soft gradient (soft-gradient share 0.33-0.40)
  value              brightest area BEHIND the hero (sky, sun, window); corners about as bright as the centre
  noise              0.05-0.09 (compression only): no grain

How a picture is built with it:
  1. each depth plane is a Plane (premultiplied float RGB + alpha);
  2. forms are painted onto planes with form(): flat colour -> soft dome gradient -> one hard core shadow
     -> cool bounce -> warm rim -> ink, with contact AO under them;
  3. compose() blurs, hazes and mutes each plane by its depth and stacks them;
  4. the light layer goes over everything: rays(), bloom(), glow(), haze_band(), vignette(), tone().
No grain anywhere."""
import math
import numpy as np, cv2, skia

W, H = 1080, 1920
INK = (0.095, 0.078, 0.10)


# ---------------------------------------------------------------- colour helpers
def C(c):
    if isinstance(c, str):
        c = c.lstrip("#"); return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    c = tuple(float(v) for v in c[:3])
    return tuple(v / 255 for v in c) if max(c) > 1.001 else c

def mix(a, b, t):
    a, b = C(a), C(b); return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def mul(a, b):
    a, b = C(a), C(b); return tuple(a[i] * b[i] for i in range(3))

def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0 + 1e-9), 0, 1); return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- paths
def spline(pts, closed=True, t=1.0):
    """Catmull-Rom through the points, as cubic Beziers (t<1 tightens)."""
    p = skia.Path(); n = len(pts)
    P = [tuple(map(float, q)) for q in pts]
    p.moveTo(*P[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[(i - 1) % n] if (closed or i > 0) else P[0]
        p1, p2 = P[i], P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else P[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6 * t, p1[1] + (p2[1] - p0[1]) / 6 * t)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6 * t, p2[1] - (p3[1] - p1[1]) / 6 * t)
        p.cubicTo(*c1, *c2, *p2)
    if closed: p.close()
    return p

def poly(pts, closed=True):
    p = skia.Path(); p.moveTo(*map(float, pts[0]))
    for q in pts[1:]: p.lineTo(*map(float, q))
    if closed: p.close()
    return p

def ellipse(cx, cy, rx, ry, rot=0.0, n=48):
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + rx * math.cos(a) * ca - ry * math.sin(a) * sa, cy + rx * math.cos(a) * sa + ry * math.sin(a) * ca)
            for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]

def P(x):
    """anything shape-like -> skia.Path (a list of points is splined)"""
    if isinstance(x, skia.Path): return x
    return spline(x)

def path_union(*ps):
    out = P(ps[0])
    for q in ps[1:]: out = skia.Op(out, P(q), skia.PathOp.kUnion_PathOp)
    return out

def path_diff(a, b): return skia.Op(P(a), P(b), skia.PathOp.kDifference_PathOp)
def path_and(a, b): return skia.Op(P(a), P(b), skia.PathOp.kIntersect_PathOp)


# ---------------------------------------------------------------- raster
class Mask:
    """alpha raster of a shape in its own padded box (may reach outside the frame, so domes stay round at the edge)"""
    def __init__(self, a, x0, y0): self.a, self.x0, self.y0 = a, x0, y0
    @property
    def box(self): return self.x0, self.y0, self.x0 + self.a.shape[1], self.y0 + self.a.shape[0]
    def full(self):
        out = np.zeros((H, W), np.float32); self.paste(out, self.a); return out
    def paste(self, dst, src, op="max"):
        x0, y0, x1, y1 = self.box
        fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if fx0 >= fx1 or fy0 >= fy1: return
        s = src[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0]
        if op == "max": dst[fy0:fy1, fx0:fx1] = np.maximum(dst[fy0:fy1, fx0:fx1], s)
        else: dst[fy0:fy1, fx0:fx1] = s
    def crop_of(self, full):
        """the part of a full-frame array under this box (zeros outside the frame)"""
        x0, y0, x1, y1 = self.box
        out = np.zeros(self.a.shape + full.shape[2:], np.float32)
        fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if fx0 < fx1 and fy0 < fy1: out[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0] = full[fy0:fy1, fx0:fx1]
        return out

def rast(shape, stroke=None, pad=6, cap="round", lim=500):
    path = P(shape)
    b = path.computeTightBounds()
    sw = stroke or 0
    x0 = int(math.floor(b.left() - sw - pad)); y0 = int(math.floor(b.top() - sw - pad))
    x1 = int(math.ceil(b.right() + sw + pad)); y1 = int(math.ceil(b.bottom() + sw + pad))
    x0, y0, x1, y1 = max(x0, -lim), max(y0, -lim), min(x1, W + lim), min(y1, H + lim)
    w, h = max(1, x1 - x0), max(1, y1 - y0)
    surf = skia.Surface(w, h); c = surf.getCanvas(); c.translate(-x0, -y0)
    pt = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)
    if stroke:
        pt.setStyle(skia.Paint.kStroke_Style); pt.setStrokeWidth(stroke)
        pt.setStrokeCap(skia.Paint.kRound_Cap if cap == "round" else skia.Paint.kButt_Cap)
        pt.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawPath(path, pt)
    a = surf.toarray()[..., 3].astype(np.float32) / 255
    return Mask(a, x0, y0)


# ---------------------------------------------------------------- planes
class Plane:
    """one depth plane: premultiplied RGB + alpha, full frame"""
    ink_k = 1.0   # line-weight-by-depth: hero planes 1.1-1.2, far planes 0.4-0.6
    def __init__(self, fill=None):
        self.rgb = np.zeros((H, W, 3), np.float32); self.a = np.zeros((H, W), np.float32)
        if fill is not None: self.rgb[:] = C(fill); self.a[:] = 1

    def over_box(self, m, rgb, alpha):
        """composite straight-colour rgb (h,w,3) with alpha (h,w) at the mask's box"""
        x0, y0, x1, y1 = m.box
        fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if fx0 >= fx1 or fy0 >= fy1: return
        sl = (slice(fy0 - y0, fy1 - y0), slice(fx0 - x0, fx1 - x0))
        a = alpha[sl][..., None]; col = rgb[sl] if rgb.ndim == 3 else rgb
        R = self.rgb[fy0:fy1, fx0:fx1]; A = self.a[fy0:fy1, fx0:fx1]
        R[:] = col * a + R * (1 - a); A[:] = a[..., 0] + A * (1 - a[..., 0])

    def flat(self, shape, col, alpha=1.0, clip=None, blur=0):
        m = rast(shape, pad=6 + int(blur * 3)); a = m.a * alpha
        if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
        if clip is not None: a = a * m.crop_of(clip)
        self.over_box(m, np.broadcast_to(np.array(C(col), np.float32), a.shape + (3,)), a); return m

    def grad(self, shape, stops, p0, p1, alpha=1.0, clip=None, blur=0):
        """linear gradient fill: stops [(t, col), ...] from point p0 to p1"""
        m = rast(shape, pad=6 + int(blur * 3)); h, w = m.a.shape
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); xx += m.x0; yy += m.y0
        d = np.array(p1, np.float32) - p0; t = ((xx - p0[0]) * d[0] + (yy - p0[1]) * d[1]) / (d @ d)
        col = ramp(np.clip(t, 0, 1), stops)
        a = m.a * alpha
        if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
        if clip is not None: a = a * m.crop_of(clip)
        self.over_box(m, col, a); return m

    def multiply(self, shape_or_mask, col, alpha=1.0, blur=0, clip=None):
        """darken what is already painted (cast shadows, AO): only where this plane has paint"""
        m = shape_or_mask if isinstance(shape_or_mask, Mask) else rast(shape_or_mask, pad=6 + int(blur * 3))
        a = m.a * alpha
        if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
        if clip is not None: a = a * m.crop_of(clip)
        x0, y0, x1, y1 = m.box
        fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if fx0 >= fx1 or fy0 >= fy1: return m
        a = a[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0][..., None]
        k = np.array(C(col), np.float32)
        R = self.rgb[fy0:fy1, fx0:fx1]; R[:] = R * (1 - a + a * k); return m

    def add(self, shape_or_mask, col, alpha=1.0, blur=0, clip=None):
        """screen-add light onto what is already painted"""
        m = shape_or_mask if isinstance(shape_or_mask, Mask) else rast(shape_or_mask, pad=6 + int(blur * 3))
        a = m.a * alpha
        if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
        if clip is not None: a = a * m.crop_of(clip)
        x0, y0, x1, y1 = m.box
        fx0, fy0, fx1, fy1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if fx0 >= fx1 or fy0 >= fy1: return m
        a = a[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0][..., None]
        A = self.a[fy0:fy1, fx0:fx1][..., None]; k = np.array(C(col), np.float32)
        R = self.rgb[fy0:fy1, fx0:fx1]; R[:] = R + (A - R) * a * k; return m

    def ink(self, shape, w, col=INK, alpha=1.0, clip=None):
        w = w * self.ink_k
        m = rast(shape, stroke=w); a = m.a * alpha
        if clip is not None: a = a * m.crop_of(clip)
        self.over_box(m, np.broadcast_to(np.array(C(col), np.float32), a.shape + (3,)), a); return m

    def stroke(self, pts, w0, w1=None, col=INK, alpha=1.0, clip=None, taper=(0.25, 0.25), blur=0):
        """a tapered brush stroke along a spline (folds, hair, beard strands)"""
        m = rast(taper_poly(pts, w0, w0 if w1 is None else w1, taper), pad=6 + int(blur * 3))
        a = m.a * alpha
        if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
        if clip is not None: a = a * m.crop_of(clip)
        self.over_box(m, np.broadcast_to(np.array(C(col), np.float32), a.shape + (3,)), a); return m

    def straight(self):
        a = np.maximum(self.a, 1e-5)[..., None]; return np.clip(self.rgb / a, 0, 1)

    def copy(self):
        q = Plane(); q.rgb = self.rgb.copy(); q.a = self.a.copy(); return q


def ramp(t, stops):
    stops = [(s, np.array(C(c), np.float32)) for s, c in stops]
    out = np.zeros(t.shape + (3,), np.float32) + stops[0][1]
    for (s0, c0), (s1, c1) in zip(stops, stops[1:]):
        k = np.clip((t - s0) / (s1 - s0 + 1e-9), 0, 1)[..., None]
        out = np.where((t >= s0)[..., None], c0 + (c1 - c0) * k, out)
    return out


def sample_spline(pts, n=80, closed=False):
    p = spline(pts, closed=closed); meas = skia.PathMeasure(p, False); L = meas.getLength()
    out = []
    for i in range(n):
        pos, tan = meas.getPosTan(L * i / (n - 1))
        out.append((pos.x(), pos.y(), tan.x(), tan.y()))
    return out

def taper_poly(pts, w0, w1, taper=(0.25, 0.25), n=60):
    s = sample_spline(pts, n)
    left, right = [], []
    for i, (x, y, tx, ty) in enumerate(s):
        u = i / (n - 1); w = w0 + (w1 - w0) * u
        k = 1.0
        if taper[0] and u < taper[0]: k = math.sin(u / taper[0] * math.pi / 2)
        if taper[1] and u > 1 - taper[1]: k = min(k, math.sin((1 - u) / taper[1] * math.pi / 2))
        hw = max(0.3, w * k / 2); nx, ny = -ty, tx
        left.append((x + nx * hw, y + ny * hw)); right.append((x - nx * hw, y - ny * hw))
    return poly(left + right[::-1])


# ---------------------------------------------------------------- the form pass: soft painted shading
def dome(m, R=None, smooth=0.22, flat=0.0):
    """normals of a pillow built from the shape: quarter-circle profile on the distance to the edge, smoothed"""
    mb = (m.a > 0.5).astype(np.uint8)
    d = cv2.distanceTransform(mb, cv2.DIST_L2, 5)
    R = R or max(2.0, float(d.max()))
    t = np.clip(d / R, 0, 1)
    h = np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)) * R * (1 - flat)
    h = cv2.GaussianBlur(h, (0, 0), max(1.0, R * smooth))
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8
    n = np.dstack([-gx, -gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n

def norm3(v):
    v = np.array(v, np.float32); return v / np.linalg.norm(v)

def form(pl, shape, col, light=(-.5, -.6, .65), shade=None, core=0.08, core_soft=1.2, grad=0.55,
         bounce=None, bounce_k=.35, rim=None, rim_k=1.0, rim_dir=None, rim_px=10, spec=None, env=None,
         ink=12, ink_col=INK, ao=0.0, ao_r=18, ao_col=(.35, .28, .32), clip=None, R=None, smooth=.22, flat=0.0,
         normal_fn=None, alpha=1.0):
    """paint one form: flat colour -> soft dome gradient -> one hard core shadow -> cool bounce -> warm rim -> ink.
    light: direction TO the key (x right, y down, z toward the viewer).
    shade: colour of the core shadow (default: the base pulled down and toward purple, as the reference).
    env: metal - (sky, horizon, ground) colours reflected by the normal's y.
    Returns the Mask."""
    m = rast(shape, pad=max(6, int(ao_r * 2) if ao else 6))
    if ao:  # contact shadow on what is under, before the form covers it
        o = cv2.GaussianBlur(m.a, (0, 0), ao_r * .5)
        pl.multiply(Mask(np.clip(o * 1.6, 0, 1) * ao, m.x0, m.y0), ao_col)
    n = normal_fn(m) if normal_fn else dome(m, R, smooth, flat)
    L = norm3(light)
    ndl = n[..., 0] * L[0] + n[..., 1] * L[1] + n[..., 2] * L[2]
    base = np.array(C(col), np.float32)
    sh = np.array(C(shade) if shade is not None else mul(col, (.58, .52, .64)), np.float32)
    # soft gradient across the whole form (the reference's painted roll-off)
    s = smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = base * (1 - grad * 0.32 + grad * 0.5 * s)
    if env is not None:  # metal: reflect sky above / horizon / ground below
        e = ramp(np.clip(n[..., 1] * .5 + .5, 0, 1), [(0, env[0]), (.55, env[1]), (1, env[2])])
        lit = lit * .45 + e * .55
    # one hard core shadow shape
    if core is not None:
        hard = smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
        shadow = sh * (0.85 + 0.25 * s)
        if bounce is not None:
            bb = np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1)
            bb = bb * (1 - n[..., 2]) ** 1.5
            shadow = shadow + (np.array(C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
        out = shadow * (1 - hard) + lit * hard
    else:
        out = lit
    if spec is not None:
        k, p = spec if isinstance(spec, tuple) else (spec, 30)
        Hh = norm3(L + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p
        out = out + smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = norm3(rim_dir if rim_dir is not None else (-L[0], -L[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(C(rim), np.float32) - out) * np.clip(r, 0, 1)
    a = m.a * alpha
    if clip is not None: a = a * m.crop_of(clip)
    pl.over_box(m, np.clip(out, 0, 1), a)
    if ink: pl.ink(shape, ink, ink_col, clip=clip)
    return m


# ---------------------------------------------------------------- house face: detailed eye, ball hand
def eye(pl, x, y, rx, ry, iris="#5a3a26", look=(0, 0), lid=0.0, lid_tilt=0.0, ink=INK, skin="#e9dfd8", rot=0.0, lw=6):
    """the house eye: dark oval socket, coloured iris with a darker ring, pupil, highlight, lid line.
    lid 0..1 covers the eye from the top (0.45 = smug half-lid); lid_tilt in degrees (+ = inner end down)."""
    out = ellipse(x, y, rx, ry, rot)
    pl.flat(out, ink)
    clipm = rast(out).full()
    ix, iy = x + look[0] * rx * .35, y + look[1] * ry * .3
    pl.flat(ellipse(ix, iy, rx * .78, ry * .8, rot), iris, clip=clipm)
    ring = rast(ellipse(ix, iy, rx * .78, ry * .8, rot), stroke=max(2, rx * .16))
    pl.over_box(ring, np.broadcast_to(np.array(mix(iris, (0, 0, 0), .55), np.float32), ring.a.shape + (3,)), ring.a * ring.crop_of(clipm))
    pl.flat(ellipse(ix, iy + ry * .05, rx * .42, ry * .45, rot), (.05, .04, .05), clip=clipm)
    pl.flat(ellipse(ix - rx * .28, iy - ry * .3, rx * .22, ry * .2, rot), (1, 1, 1), clip=clipm)
    pl.flat(ellipse(ix + rx * .22, iy + ry * .32, rx * .1, ry * .09, rot), (1, 1, 1), alpha=.7, clip=clipm)
    if lid > 0:  # the lid: skin-coloured cover from the top with a dark lid line
        t = math.radians(lid_tilt)
        yl = y - ry + 2 * ry * lid
        cx_, sx = math.cos(t), math.sin(t)
        lp = [(x - rx * 1.6, yl - rx * 1.6 * sx - ry * 3), (x + rx * 1.6, yl + rx * 1.6 * sx - ry * 3),
              (x + rx * 1.6, yl + rx * 1.6 * sx), (x - rx * 1.6, yl - rx * 1.6 * sx)]
        pl.flat(poly(lp), skin, clip=clipm)
        big = rast(ellipse(x, y, rx + lw, ry + lw, rot)).full()
        pl.stroke([(x - rx * 1.25, yl - rx * 1.25 * sx), (x, yl - ry * .06), (x + rx * 1.25, yl + rx * 1.25 * sx)], lw, lw, ink, clip=big, taper=(.15, .15))


def ball_hand(pl, x, y, r, col="#f3ece4", light=(-.5, -.6, .65), shade="#b9a8a6", rim=None, rim_dir=None, ink=10,
              knuckles=0, k_ang=0.0, bounce="#d9c3b0"):
    """the house fingerless ball hand; knuckles>0 draws grip creases"""
    m = form(pl, ellipse(x, y, r, r * .96), col, light, shade=shade, bounce=bounce, rim=rim, rim_dir=rim_dir, ink=ink)
    for i in range(knuckles):
        a = math.radians(k_ang); u = (i - (knuckles - 1) / 2) * r * .42
        cx, cy = x + math.cos(a) * r * .35 - math.sin(a) * u, y + math.sin(a) * r * .35 + math.cos(a) * u
        pl.stroke([(cx - math.cos(a) * r * .28, cy - math.sin(a) * r * .28), (cx + math.cos(a) * r * .22, cy + math.sin(a) * r * .22)],
                  ink * .55, ink * .3, taper=(.2, .5))
    return m


# ---------------------------------------------------------------- compose planes by depth
def compose(planes, base=None):
    """planes: list of (Plane, dict(blur=px, haze=0..1, haze_col=c, desat=0..1, lift=c)) back to front.
    Measured: far planes blur 1-3 px, lens foreground 6-12 px; haze takes far contrast to 1/3-1/2 of the hero's."""
    out = np.zeros((H, W, 3), np.float32) if base is None else base.copy()
    for pl, o in planes:
        rgb, a = pl.rgb.copy(), pl.a.copy()
        b = o.get("blur", 0)
        if b:
            rgb = cv2.GaussianBlur(rgb, (0, 0), b); a = cv2.GaussianBlur(a, (0, 0), b)
        d = o.get("desat", 0)
        if d:
            l = (rgb @ np.array([.3, .59, .11], np.float32))[..., None]; rgb = rgb + (l - rgb) * d
        h = o.get("haze", None)
        if h is not None and (isinstance(h, np.ndarray) or h):
            hc = np.array(C(o.get("haze_col", (.9, .8, .7))), np.float32)
            if isinstance(h, np.ndarray): h = h[..., None]
            rgb = rgb * (1 - h) + hc * a[..., None] * h
        out = rgb + out * (1 - a[..., None])
    return out


# ---------------------------------------------------------------- light layer (goes over everything)
def lum(img): return img @ np.array([.2126, .7152, .0722], np.float32)

def bloom(img, thr=.72, k=.55, sigmas=(6, 18, 48), tint=(1, .85, .65)):
    """glow round bright lights and bright rims: threshold, three blurs, screen"""
    l = lum(img); m = smoothstep(thr, 1.0, l)[..., None] * img
    g = sum(cv2.GaussianBlur(m, (0, 0), s) * w for s, w in zip(sigmas, (.5, .3, .2)))
    g = g * np.array(C(tint), np.float32) * k
    return 1 - (1 - img) * (1 - np.clip(g, 0, 1))

def rays(img, src, light_mask, k=.35, length=.55, steps=40, tint=(1, .8, .55), decay=.96):
    """god rays: radial smear of the visible light (sky minus occluders) away from the source, screened on"""
    acc = np.zeros_like(light_mask); w = 1.0; tot = 0
    for i in range(steps):
        s = 1 - length * i / steps
        M = np.float32([[s, 0, src[0] * (1 - s)], [0, s, src[1] * (1 - s)]])
        acc += cv2.warpAffine(light_mask, M, (W, H), flags=cv2.INTER_LINEAR) * w; tot += w; w *= decay
    acc = cv2.GaussianBlur(acc / tot, (0, 0), 3)
    g = acc[..., None] * np.array(C(tint), np.float32) * k
    return 1 - (1 - img) * (1 - np.clip(g, 0, 1))

def glow(img, x, y, r, col=(1, .75, .4), k=.6, falloff=2.0):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    g = np.exp(-d ** falloff)[..., None] * np.array(C(col), np.float32) * k
    return 1 - (1 - img) * (1 - np.clip(g, 0, 1))

def haze_band(img, y0, y1, col, k=.35, x=None):
    """atmospheric layer lying on the horizon: strongest at y0..y1 centre, fading out"""
    yy = np.arange(H, dtype=np.float32)[:, None]
    c, hw = (y0 + y1) / 2, (y1 - y0) / 2
    t = np.exp(-((yy - c) / hw) ** 2) * k
    t = np.broadcast_to(t, (H, W))[..., None]
    return img * (1 - t) + np.array(C(col), np.float32) * t

def vignette(img, k=.18, col=(.12, .08, .12)):
    """light: the reference keeps corners near the centre's brightness"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
    t = (smoothstep(.75, 1.35, d) * k)[..., None]
    return img * (1 - t) + np.array(C(col), np.float32) * t

def tone(img, black=.012, contrast=1.04, sat=1.0, warm_shadows=(1.02, 1.0, .97)):
    """gentle film curve; blacks reach ~0-1 L like the reference ink; optional overall saturation"""
    x = np.clip((img - black) / (1 - black), 0, 1)
    x = x + (x * x * (3 - 2 * x) - x) * (contrast - 1) * 2
    if sat != 1.0:
        l = lum(x)[..., None]; x = l + (x - l) * sat
    l = lum(x)[..., None]; ws = np.array(warm_shadows, np.float32)
    x = x * (ws + (1 - ws) * l)
    return np.clip(x, 0, 1)

def soften(img, k=.35, s=1.1):
    """the reference's smooth finish: a very light blur mixed in (anti-alias the hard edges, never grain)"""
    return img * (1 - k) + cv2.GaussianBlur(img, (0, 0), s) * k

def silhouette_rim(pl, light2d, col, width=10, k=.9, inner=3):
    """backlight eating the outline: a warm band inside the plane's silhouette on the side facing the light"""
    a = pl.a
    b = cv2.GaussianBlur(a, (0, 0), width * .6)
    gx = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3)
    g = np.hypot(gx, gy) + 1e-6
    d = norm3((light2d[0], light2d[1], 0))
    facing = np.clip(-(gx * d[0] + gy * d[1]) / g, 0, 1)
    er = cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=inner)
    dist = cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 5)
    band = np.exp(-(dist / width) ** 2) * (a > .5)
    r = (facing ** 1.2 * band * k)[..., None] * np.array(C(col), np.float32)
    pl.rgb[:] = 1 - (1 - pl.rgb) * (1 - np.clip(r, 0, 1) * a[..., None]) - (1 - a[..., None]) * 0
    pl.rgb[:] = np.minimum(pl.rgb, a[..., None])

def to8(img): return (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)

def save(img, path):
    cv2.imwrite(path, cv2.cvtColor(to8(img), cv2.COLOR_RGB2BGR))


# ---------------------------------------------------------------- painterly sky helpers
def cloud(pl, cx, cy, w, h, col, lit, shade, seed=0, light=(.3, 1, .4), soft=3, lumps=7, ink=0, alpha=1.0):
    """a painted cumulus: lumpy top, flat-ish base, soft edge, lit underside/side, no hard outline"""
    rng = np.random.default_rng(seed)
    pts = []
    us = np.sort(rng.random(lumps)) * .9 + .05
    for u in us:
        x = cx - w / 2 + w * u
        r = h * (.35 + .55 * math.sin(u * math.pi)) * (.6 + .8 * rng.random())
        pts.append(ellipse(x, cy - r * .35, r * 1.05, r * .8))
    shp = path_union(*[spline(p) for p in pts], poly([(cx - w / 2, cy), (cx + w / 2, cy), (cx + w / 2 - h * .2, cy + h * .25), (cx - w / 2 + h * .2, cy + h * .25)]))
    m = rast(shp, pad=12)
    n = dome(m, smooth=.3)
    Ld = norm3(light); ndl = n[..., 0] * Ld[0] + n[..., 1] * Ld[1] + n[..., 2] * Ld[2]
    t = smoothstep(-.3, .7, ndl)[..., None]
    colr = np.array(C(shade), np.float32) * (1 - t) + np.array(C(lit), np.float32) * t
    colr = colr * .7 + np.array(C(col), np.float32) * .3
    a = cv2.GaussianBlur(m.a, (0, 0), soft) * alpha
    pl.over_box(m, colr, a); return m
