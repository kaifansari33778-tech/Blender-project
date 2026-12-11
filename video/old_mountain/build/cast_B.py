"""cast_B.py - Artist B's own extras for old_mountain shots 13-25 and 27-37 (all in the old man's ondol room).

People, the jupan, the quilt, the yo / begae / soban and THE ROOM come from build/mountain_cast.py (Artist A, READ ONLY). This file holds
only B's pipeline and painting helpers (copied from dog_farmer cast_B: tex, fbm, light_paint, finish with ONE fixed grade + toe + keep,
black level, neutral_darks, bake), B's live effects (steam, dust in the door beam, the tier glow and rays) and B's painted room pieces
for close cameras where a 3D room reads plain (genius lesson: painted 2D walls are allowed for close shots; colours from MC.PAL):
the hanji door with its lattice and paper fibres, the oiled ondol floor paper (squares, sheen, grain), the plastered wall, the plum
screen, the oil lamp, the quilt lump and the flying quilt. No grain anywhere, no text anywhere."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import ellipse, spline, poly, rast, mix, Mask
import mountain_cast as MC

W, H = 1080, 1920
INK = MC.INK
CACHE = os.path.join(HERE, "cache_B")
KEEP = MC.Keeper(CACHE, "b1", files=[os.path.abspath(__file__)])
PAL = MC.PAL
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)


class Plane(D.Plane):
    """depthlight Plane whose default line colour is the warm ink (never near-black)"""
    def ink(self, shape, w, col=INK, alpha=1.0, clip=None):
        return D.Plane.ink(self, shape, w, col, alpha, clip)
    def stroke(self, pts, w0, w1=None, col=INK, alpha=1.0, clip=None, taper=(0.25, 0.25), blur=0):
        return D.Plane.stroke(self, pts, w0, w1, col, alpha, clip, taper, blur)

def form(pl, shape, col, **kw):
    kw.setdefault("ink_col", INK)
    return D.form(pl, shape, col, **kw)


# ====================================================================== small helpers
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_in(t): t = max(0.0, min(1.0, t)); return t ** 3
def lerp(a, b, t): return a + (b - a) * t
def C3(c): return np.array(D.C(c), np.float32)
def box_(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def noise(h, w, cells, seed, blur=0.0):
    """smooth value noise 0..1 (h, w), cells = (cy, cx)"""
    r = np.random.default_rng(seed)
    a = cv2.resize(r.random(cells).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
    return (a - a.min()) / (a.max() - a.min() + 1e-6)

def fbm(h, w, seed, octaves=((5, 3, .5), (14, 9, .3), (40, 26, .2))):
    """three octaves (cells y, cells x, weight) of smooth noise, 0..1-ish, mean .5"""
    out = np.zeros((h, w), np.float32)
    for i, (cy, cx, wt) in enumerate(octaves):
        out += (noise(h, w, (cy, cx), seed + 17 * i) - .5) * wt
    return out + .5

def tex(pl, clip, k=.16, seed=0, octaves=None, tint=(1.0, .97, .94), lift=None):
    """paint variation (never grain): multiply the plane's colour by 1 +- k with a three-octave field, inside clip (full-frame alpha)"""
    n = fbm(H, W, seed, octaves or ((5, 3, .5), (14, 9, .3), (40, 26, .2)))
    f = 1 + (n - .5) * 2 * k
    m = np.clip(clip, 0, 1)[..., None]
    col = f[..., None] * np.float32(tint) + (1 - np.float32(tint)) * (1 - f[..., None])
    pl.rgb[:] = pl.rgb * (1 - m) + pl.rgb * col * m
    if lift is not None:
        pl.rgb[:] = pl.rgb + m * pl.a[..., None] * lift
    return n

def radial(cx, cy, r, h=H, w=W):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    return np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1)

def light_paint(pl, clip, cx, cy, r, col, k=.5, p=1.6):
    """a soft pool of colour light painted INTO the plane (the lamp on the wall); the light pass adds the glow on top"""
    g = (radial(cx, cy, r) ** p)[..., None] * k * np.clip(clip, 0, 1)[..., None]
    pl.rgb[:] = pl.rgb + (C3(col) * pl.a[..., None] - pl.rgb) * g * .6 + C3(col) * g * .25 * pl.a[..., None]

def shade_paint(pl, clip, fn, col=(.35, .28, .32), k=.6):
    """darken by a full-frame field fn (0..1) inside clip"""
    a = (np.clip(fn, 0, 1) * k * np.clip(clip, 0, 1))[..., None]
    pl.rgb[:] = pl.rgb * (1 - a + a * C3(col))

def hline(pl, p0, p1, w, col=INK, alpha=1.0, clip=None, bow=1.5, seed=0):
    """a hand-drawn background edge: slightly bowed, tapered ends, uneven weight"""
    r = np.random.default_rng(seed)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L; b = r.uniform(-bow, bow)
    pl.stroke([p0, (mx + nx * b, my + ny * b), p1], w * r.uniform(.85, 1.1), w * r.uniform(.7, 1.0), col, alpha=alpha, clip=clip, taper=(.08, .08))

def grain_lines(pl, clip, box, n, col, seed=0, vertical=False, alpha=.3, w=(1.5, 3.5)):
    """wood grain strokes in a board"""
    r = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        if vertical:
            x = x0 + (x1 - x0) * (i + r.uniform(.2, .8)) / n
            pts = [(x + r.uniform(-2, 2), y0 - 5), (x + r.uniform(-5, 5), (2 * y0 + y1) / 3), (x + r.uniform(-5, 5), (y0 + 2 * y1) / 3), (x + r.uniform(-2, 2), y1 + 5)]
        else:
            y = y0 + (y1 - y0) * (i + r.uniform(.2, .8)) / n
            pts = [(x0 - 5, y + r.uniform(-2, 2)), ((2 * x0 + x1) / 3, y + r.uniform(-4, 4)), ((x0 + 2 * x1) / 3, y + r.uniform(-4, 4)), (x1 + 5, y + r.uniform(-2, 2))]
        pl.stroke(pts, r.uniform(*w), r.uniform(w[0] * .6, w[1] * .8), col, alpha=alpha * r.uniform(.5, 1.2), clip=clip, taper=(.15, .15))


# ====================================================================== the finish: light pass + ONE fixed grade + toe + keep
def toe_curve(img, toe):
    """fish GRADE-01: a smooth toe on luminance below `knee` (no kink), a floor (never pure black), the very darkest pulled neutral"""
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .92
    out = out * (1 - n) + y[..., None] * n
    return np.clip(out, 0, 1).astype(np.float32)

def finish(layers, Lp, prm=None, median=34.0, occl=None, toe=(.16, 1.2, .03), keep=(), chroma=.92):
    """layers [(Plane, opts)] back to front -> (float RGB, prm). keep: [(Plane, k)] painted colours mixed back where SEEN."""
    img = D.compose(layers)
    painted = img.copy()
    img = MC.light_pass(img, Lp, occl)
    if prm is None: prm = MC.grade_clamp(MC.grade_params(img, median))
    img = MC.grade_fixed(img, prm)
    img = MC.warm_darks(img, Lp.get("warm", .05))
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    for (pl_, k) in keep:
        vis = pl_.a.copy(); after = False
        for (q, _) in layers:
            if q is pl_: after = True; continue
            if after: vis = vis * (1 - np.clip(q.a, 0, 1))
        img = MC.keep_mix(img, painted, vis, keep=k, prm=prm)
    img = toe_curve(img, toe)
    img = D.soften(img, .3, 1.0)
    return img, prm

def lit(glows=(), core=(), haze=(), rays=None, bloom=(.8, .3, (1, .86, .66)), vig=.16, sat=.97, motes=None, vig_col=(.08, .07, .1), warm=.05):
    Lp = dict(glow=list(glows), core=list(core), haze=list(haze), bloom=bloom, vig=vig, sat=sat, vig_col=vig_col, warm=warm)
    if rays: Lp["rays"] = rays
    if motes: Lp["motes"] = motes
    return Lp

def sprite(img, a, pad=3):
    return MC.sprite_of(img, np.clip(a, 0, 1), pad)

def black_level(img, deep=True):
    v_ = np.concatenate([img[:1290], img[1440:]]).reshape(-1, 3)[::5]
    return np.clip(np.percentile(v_, 2, axis=0) - (.05 if deep is True else float(deep)), 0, .3).astype(np.float32)

def apply_black(img, bk):
    img = np.clip((img - bk) / (1 - bk), 0, 1)
    fl_ = np.clip(1 - img / .1, 0, 1); return img + .03 * fl_ * fl_      # a floor: deep, never pure black

def deep_black(img, deep=True):
    return apply_black(img, black_level(img, deep)) if deep else img

def neutral_darks(img, k=1.0, knee=.16):
    """(critic GRADE-01) the floor of the picture neutral: below the knee each pixel's colour is pulled toward its own grey, fully at
    black, none at the knee, so the darkest 2 % carry no magenta or blue lift. Mids and lights keep their tint."""
    if not k: return img
    y = img @ np.float32([.299, .587, .114])
    w = (np.clip(1 - y / knee, 0, 1) ** 1.5 * k)[..., None]
    return (img * (1 - w) + y[..., None] * w).astype(np.float32)

def bake(name, builder, jobs, median=34.0, fixed=None, toe=(.16, 1.2, .03), deps=(), v=1, deep=True, neutral=0.0, deep_each=False):
    """jobs: [(builder kwargs, {key: 'full' | (plane tag, None | box, [tags in front])})]; the FIRST job is the grade reference.
    builder(**kw) -> (layers, Lp, occl, planes{tag: Plane}, keep[(tag, k)]). Returns {key: (skia image, (x0, y0))}, all kept."""
    deps = tuple(deps) + (builder,)
    src = hashlib.sha1("".join(MC._deep_src(d) for d in deps).encode()).hexdigest()[:12]
    meta = dict(prm=None)
    def run_all():
        out = {}; prm = list(fixed) if fixed else None; bk = None
        for kw, ex in jobs:
            layers, Lp, occl, planes, keep = builder(**kw)
            img, prm2 = finish(layers, Lp, prm, median=median, occl=occl, toe=toe, keep=[(planes[t], k) for t, k in keep if t in planes])
            if deep:   # (fish GRADE-01) one per-channel black level for the whole shot, measured on the reference state
                if bk is None:
                    bk = black_level(img, deep); print("bake %s black level %s" % (name, np.round(bk, 3)))
                # deep_each: a light change baked as states (the door flooding open, the blaze) lifts the inks with it; each
                # state then takes its own black level ON TOP of the shot's (never shallower), so the inks stay at the floor
                img = apply_black(img, np.maximum(bk, black_level(img, deep)) if deep_each else bk)
            img = neutral_darks(img, neutral)
            if prm is None: prm = prm2; print("bake %s prm %s" % (name, [round(float(x), 3) for x in prm]))
            for key, spec in ex.items():
                if spec == "full": out[key] = (img, None, (0, 0)); continue
                tag, bx, front = (spec + (None, (), ))[:3] if len(spec) == 2 else spec
                a = planes[tag].a.copy()
                for t2 in (front or ()): a *= 1 - np.clip(planes[t2].a, 0, 1)
                if bx is not None:
                    bm = np.zeros_like(a); x0, y0, x1, y1 = bx; bm[y0:y1, x0:x1] = 1
                    a *= cv2.GaussianBlur(bm, (0, 0), 6)
                out[key] = sprite(img, a)
        return out
    res = {}
    cache = {}
    def get_all():
        if "d" not in cache: cache["d"] = run_all()
        return cache["d"]
    keys = [k for _, ex in jobs for k in ex]
    for k in keys:
        def fn(k=k):
            r = get_all()[k]
            return r if r[1] is not None else (r[0], None)
        res[k] = KEEP.kept("%s_%s" % (name, k), fn, src, v, repr(jobs), repr(fixed), repr(toe), median, deep, neutral, deep_each)
    return res

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    MC.put(c, item, dx, dy, alpha, scale, about, rot)


# ====================================================================== cloth model (fish B): a dark flat garment gets form
def cloth_model(p, L, thr=.24, rim_col=(1, .86, .82), k=1.0, seed=0):
    a = p.a; st_ = p.straight(); lum = st_ @ np.float32([.3, .59, .11])
    d = ((a > .9) & (lum < thr)).astype(np.uint8)
    if d.sum() < 500: return
    d = cv2.erode(d, np.ones((7, 7), np.uint8)).astype(np.float32); d = cv2.GaussianBlur(d, (0, 0), 3)
    ys, xs = np.nonzero(d > .05); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    lx = -1.0 if L[0] < 0 else 1.0
    tx = (xx - x0) / max(1, x1 - x0); tx = tx if lx > 0 else 1 - tx
    ty = (yy - y0) / max(1, y1 - y0)
    rng = np.random.default_rng(seed)
    ph = cv2.resize(rng.uniform(0, 6.28, (8, 3)).astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
    folds = (.5 + .5 * np.sin(xx / 26.0 + ph * 1.4 + yy / 300.0)) ** 3
    lift = (.10 * tx ** 1.5 + .06 * (1 - ty) + .09 * folds * (.4 + .6 * tx)) * k
    dk = d[y0:y1, x0:x1][..., None]
    st_[y0:y1, x0:x1] = st_[y0:y1, x0:x1] + dk * lift[..., None] * np.float32([.9, .86, 1.0])
    p.rgb = np.clip(st_, 0, 1) * a[..., None]

def face_fill(p, hx, hy, r, col="#fff0dc", k=.18):
    """the warm front fill on a ball face (crow lesson: a back-lit face must not go grey)"""
    p.add(ellipse(hx - r * .1, hy + r * .05, r * .9, r * .85), col, alpha=k, blur=r * .3, clip=p.a)

def wet_sheen(p, L, k=.5, seed=0, col=(.82, .9, 1.0)):
    """wet fur/cloth: small bright streak highlights on the light side of dark paint (rain), inside the plane"""
    a = p.a; st_ = p.straight(); lum = st_ @ np.float32([.3, .59, .11])
    d = ((a > .9) & (lum < .3)).astype(np.float32)
    if d.sum() < 200: return
    r = np.random.default_rng(seed)
    hl = np.zeros((H, W), np.float32)
    ys, xs = np.nonzero(d[::6, ::6] > .5)
    if not len(xs): return
    idx = r.choice(len(xs), min(len(xs), 260), replace=False)
    for i in idx:
        x, y = xs[i] * 6, ys[i] * 6; ln = r.uniform(6, 16); ang = r.uniform(60, 120)
        x2, y2 = x + math.cos(math.radians(ang)) * ln, y + math.sin(math.radians(ang)) * ln
        cv2.line(hl, (int(x), int(y)), (int(x2), int(y2)), float(r.uniform(.4, 1.0)), 2, cv2.LINE_AA)
    hl = cv2.GaussianBlur(hl, (0, 0), 1.0) * d
    side = np.ones_like(hl)
    xs_ = np.nonzero(a.max(axis=0) > .5)[0]
    if len(xs_):
        xx = np.arange(W, dtype=np.float32); t = np.clip((xx - xs_.min()) / max(1, xs_.max() - xs_.min()), 0, 1)
        side = (t if L[0] > 0 else 1 - t)[None, :] * .7 + .3
    st_ = st_ + (hl * side * k)[..., None] * np.float32(col)
    p.rgb = np.clip(st_, 0, 1) * a[..., None]


# ====================================================================== B's PROPS (no text anywhere)

def oil_lamp(pl, x, y, s, L, ink=6, flame=True):
    """the kitchen oil lamp: brass base and font, a glass chimney with the flame (base centre at (x, y), height ~ 2.6 s)"""
    base = spline([(x - s * .55, y), (x - s * .5, y - s * .18), (x - s * .2, y - s * .3), (x - s * .5, y - s * .6), (x - s * .45, y - s * .95),
                   (x + s * .45, y - s * .95), (x + s * .5, y - s * .6), (x + s * .2, y - s * .3), (x + s * .5, y - s * .18), (x + s * .55, y)], t=.6)
    form(pl, base, "#b88a3a", light=L, shade="#5a3a1a", core=-.2, spec=(.6, 30), env=("#ffe0a0", "#b88a3a", "#3a2410"), ink=ink, R=s * .3)
    collar = box_(x - s * .28, y - s * 1.12, x + s * .28, y - s * .95)
    form(pl, collar, "#8a6a2a", light=L, ink=ink * .8, R=6)
    ch = spline([(x - s * .25, y - s * 1.1), (x - s * .38, y - s * 1.5), (x - s * .2, y - s * 1.95), (x - s * .16, y - s * 2.6),
                 (x + s * .16, y - s * 2.6), (x + s * .2, y - s * 1.95), (x + s * .38, y - s * 1.5), (x + s * .25, y - s * 1.1)], t=.6)
    pl.flat(ch, "#ffe8c0", alpha=.35); pl.ink(ch, ink * .6, "#7a5a3a", alpha=.7)
    if flame:
        fl = spline([(x, y - s * 1.95), (x - s * .14, y - s * 1.5), (x, y - s * 1.22), (x + s * .14, y - s * 1.5)], t=.9)
        pl.flat(fl, "#ffd890"); pl.flat(ellipse(x, y - s * 1.42, s * .06, s * .14), "#fffaf0")
        pl.add(ch, "#ffcf80", alpha=.4, blur=6)
    return (x, y - s * 1.5)




# ============================================================================================================================
# B's PAINTED ROOM PIECES (close cameras). Painted in a flat texture space, then warped onto a quad of the frame (a homography),
# so lattice, paper fibres and floor-sheet seams foreshorten with the wall or floor. Colours from MC.PAL (one palette per place).
# ============================================================================================================================
def _u8(c): return tuple(float(v) for v in C3(c))

def warp_in(pl, tex_rgb, tex_a, quad, clip=None):
    """lay a flat texture (h, w, 3) + alpha (h, w) onto the frame quad [(tl), (tr), (br), (bl)] (straight colour), OVER the plane"""
    h, w = tex_a.shape
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    rgb = cv2.warpPerspective(tex_rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    a = cv2.warpPerspective(tex_a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    if clip is not None: a = a * clip
    pl.rgb[:] = rgb * a[..., None] + pl.rgb * (1 - a[..., None]); pl.a[:] = a + pl.a * (1 - a)
    return a, M

def _fbm_tex(h, w, seed, cells=((4, 4, .5), (12, 12, .3), (40, 40, .2))):
    out = np.zeros((h, w), np.float32)
    for i, (cy, cx, wt) in enumerate(cells):
        out += (noise(h, w, (cy, cx), seed + 13 * i) - .5) * wt
    return out + .5

def _line(img, p0, p1, col, w, alpha=1.0):
    """anti-aliased line into a float rgb texture (alpha-blended), drawn in its own small box"""
    h, w_ = img.shape[:2]; pad = int(w) + 3
    x0, x1 = int(max(0, min(p0[0], p1[0]) - pad)), int(min(w_, max(p0[0], p1[0]) + pad + 1))
    y0, y1 = int(max(0, min(p0[1], p1[1]) - pad)), int(min(h, max(p0[1], p1[1]) + pad + 1))
    if x0 >= x1 or y0 >= y1: return
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    cv2.line(m, (int(round((p0[0] - x0) * 4)), int(round((p0[1] - y0) * 4))), (int(round((p1[0] - x0) * 4)), int(round((p1[1] - y0) * 4))),
             1.0, max(1, int(round(w))), cv2.LINE_AA, 2)
    m = m[..., None] * alpha; sub = img[y0:y1, x0:x1]
    sub[:] = sub * (1 - m) + np.float32(col) * m

def fibres(img, n, seed, col, alpha=(.08, .25), ln=(8, 40), w=(1, 2), box=None):
    """mulberry-paper fibres: short curly strands, lighter or darker than the sheet"""
    r = np.random.default_rng(seed); h, w_ = img.shape[:2]
    x0, y0, x1, y1 = box or (0, 0, w_, h)
    m = np.zeros((h, w_), np.float32)
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); a = r.uniform(0, 6.28); L_ = r.uniform(*ln); cu = r.uniform(-.08, .08)
        pts = []
        for k in range(6):
            pts.append((x, y)); a += cu * 3; x += math.cos(a) * L_ / 5; y += math.sin(a) * L_ / 5
        cv2.polylines(m, [np.int32(np.array(pts) * 4)], False, float(r.uniform(*alpha)), int(r.uniform(*w)), cv2.LINE_AA, 2)
    m = cv2.GaussianBlur(m, (0, 0), .7)[..., None]
    img[:] = img * (1 - m) + np.float32(col) * m

def hanji_tex(w, h, glow, base=None, seed=0, open_=0.0, lattice=None, frame_w=None, bars=(9, 3), dark_room=False, outside=None):
    """a sliding hanji door (ttisal-mun) seen flat: wooden frame, dense vertical bars, three bands of horizontal bars, mulberry paper
    with fibres, lit from BEHIND (glow 0..1.4: grey day .55, dim .3, night .12, white-gold 1.3). open_ 0..1: the panel slides LEFT,
    the opening (right part) shows `outside` (an (h, w, 3) picture) or a bright void. Returns rgb, a (straight colour)."""
    base = C3(base or PAL["hanji"]); lat = C3(lattice or PAL["lattice"])
    rgb = np.zeros((h, w, 3), np.float32); a = np.ones((h, w), np.float32)
    fw = frame_w or max(8, int(w * .045))
    # the opening: outside first (only seen where the panel is gone)
    sx = int(round(w * open_ * .92))
    if outside is not None: rgb[:] = cv2.resize(outside, (w, h), interpolation=cv2.INTER_AREA)
    else: rgb[:] = np.float32([1.0, .95, .84]) * min(1.0, .6 + glow * .4)
    # the paper panel (slid left by sx), painted on its own
    pan = np.zeros((h, w, 3), np.float32)
    lum = .52 + .48 * min(1.3, glow)
    n = _fbm_tex(h, w, seed)
    sheet = base * lum * (1 + (n[..., None] - .5) * .18)
    # glow centre brighter (backlit paper: a soft hot spot), the edges dimmer
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    hot = np.exp(-(((xx - w * .55) / (w * .55)) ** 2 + ((yy - h * .42) / (h * .6)) ** 2))
    sheet = sheet * (.78 + .32 * hot[..., None] * min(1.0, glow + .2))
    pan[:] = sheet
    fibres(pan, int(w * h / 260), seed + 1, np.minimum(1, base * lum * 1.12), alpha=(.12, .35), ln=(10, 34))
    fibres(pan, int(w * h / 900), seed + 2, base * lum * .78, alpha=(.08, .22), ln=(8, 24))
    # paper sheet seams (the hanji is pasted in overlapping sheets): faint horizontal lines
    for k in range(1, 4):
        y_ = h * k / 4 + (k % 2) * 7
        _line(pan, (fw, y_), (w - fw, y_), base * lum * .86, 2, .5)
    # the lattice: dark wood against the lit paper (a silhouette from inside)
    ink_ = lat * (.35 + .25 * (1 - min(1, glow)))
    nv, nb = bars
    bw = max(3, int(w * .018))
    for i in range(1, nv + 1):
        x_ = fw + (w - 2 * fw) * i / (nv + 1)
        _line(pan, (x_, fw), (x_, h - fw), ink_, bw)
    for band in (.12, .5, .86):
        for j in (-1, 0, 1):
            y_ = h * band + j * h * .028
            _line(pan, (fw, y_), (w - fw, y_), ink_, bw)
    # the frame (stiles and rails), with wood grain
    fr = lat * .9
    for (x0_, y0_, x1_, y1_) in ((0, 0, fw, h), (w - fw, 0, w, h), (0, 0, w, fw), (0, h - fw, w, h), (0, int(h * .62), w, int(h * .62) + fw // 2)):
        pan[y0_:y1_, x0_:x1_] = fr * (1 + (n[y0_:y1_, x0_:x1_, None] - .5) * .5)
    # place the panel
    if sx < w:
        rgb[:, :w - sx] = pan[:, sx:] if sx > 0 else pan
        if sx > 0:   # the panel's leading edge casts a soft shadow strip on the opening
            e = w - sx
            sh = np.clip(1 - (np.arange(w) - e) / max(6, w * .05), 0, 1)[None, :, None] * (np.arange(w) >= e)[None, :, None]
            rgb[:] = rgb * (1 - .35 * sh)
    return np.clip(rgb, 0, 1), a

def floor_tex(w, h, seed=0, base=None, sheet=(5, 6), sheen=None, top_down=False):
    """the oiled ondol floor paper (jangpan-ji) flat: big amber sheets with overlapping seams, each sheet its own tone, oil streaks and
    rubbed paler patches, a fine fibre tooth. sheen: [(u, v, ru, rv, col, k)] soft highlight pools (the door's light on the oil)."""
    base = C3(base or PAL["ondol_floor"])
    n = _fbm_tex(h, w, seed, ((3, 3, .5), (10, 10, .3), (36, 36, .2)))
    rgb = np.broadcast_to(base, (h, w, 3)).copy() * (1 + (n[..., None] - .5) * .22)
    r = np.random.default_rng(seed)
    nx, ny = sheet
    sw, sh_ = w / nx, h / ny
    for j in range(ny + 1):
        off = (j % 2) * sw * .5
        for i in range(-1, nx + 1):
            x0, y0 = int(i * sw + off), int(j * sh_)
            x1, y1 = int(x0 + sw), int(y0 + sh_)
            xa, xb, ya, yb = max(0, x0), min(w, x1), max(0, y0), min(h, y1)
            if xa >= xb or ya >= yb: continue
            k = r.uniform(.86, 1.1); tint = np.float32([1, r.uniform(.96, 1.02), r.uniform(.9, 1.02)])
            rgb[ya:yb, xa:xb] *= k * tint
            # the overlap: a slightly darker band and a thin dark seam line on two sides
            ov = max(3, int(sw * .03))
            rgb[ya:min(yb, ya + ov), xa:xb] *= .9; rgb[ya:yb, xa:min(xb, xa + ov)] *= .92
    for j in range(ny + 1):
        off = (j % 2) * sw * .5; y_ = j * sh_
        _line(rgb, (0, y_), (w, y_), base * .42, 3.0, .75)
        for i in range(-1, nx + 1):
            x_ = i * sw + off
            _line(rgb, (x_, y_), (x_, y_ + sh_), base * .42, 3.0, .75)
    # oil streaks and rubbed patches
    for _ in range(int(w * h / 60000)):
        x, y = r.uniform(0, w), r.uniform(0, h); L_ = r.uniform(40, 200); ang = r.uniform(-.3, .3)
        _line(rgb, (x, y), (x + math.cos(ang) * L_, y + math.sin(ang) * L_), base * r.uniform(.7, 1.25), r.uniform(3, 9), r.uniform(.08, .2))
    fibres(rgb, int(w * h / 500), seed + 5, base * 1.15, alpha=(.05, .14), ln=(6, 20))
    fibres(rgb, int(w * h / 900), seed + 6, base * .7, alpha=(.05, .14), ln=(6, 20))
    rgb = cv2.GaussianBlur(rgb, (0, 0), .6)
    for (u, v, ru, rv, col, k) in (sheen or ()):
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        g = np.exp(-(((xx - u * w) / (ru * w)) ** 2 + ((yy - v * h) / (rv * h)) ** 2))[..., None] * k
        rgb = rgb + (C3(col) - rgb) * g * .5 + C3(col) * g * .25
    return np.clip(rgb, 0, 1), np.ones((h, w), np.float32)

def plaster_tex(w, h, seed=0, base="#c8b89a", k=.2):
    """the room's mud-plaster wall papered over with pale hanji (dobae): soft mottle, sheet seams, a few stains"""
    b = C3(base); n = _fbm_tex(h, w, seed)
    rgb = np.broadcast_to(b, (h, w, 3)).copy() * (1 + (n[..., None] - .5) * 2 * k)
    r = np.random.default_rng(seed)
    sw = w / max(1, round(w / 260.0))
    x = sw
    while x < w:
        _line(rgb, (x + r.uniform(-3, 3), 0), (x + r.uniform(-3, 3), h), b * .82, 2, .45); x += sw * r.uniform(.9, 1.1)
    for _ in range(5):
        cx, cy = r.uniform(0, w), r.uniform(0, h); rr = r.uniform(30, 90)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        g = np.exp(-(((xx - cx) / rr) ** 2 + ((yy - cy) / (rr * .7)) ** 2))[..., None] * r.uniform(.05, .12)
        rgb = rgb * (1 - g * .6)
    fibres(rgb, int(w * h / 700), seed + 1, b * 1.1, alpha=(.06, .16), ln=(8, 26))
    return np.clip(rgb, 0, 1), np.ones((h, w), np.float32)

def screen_tex(w, h, seed=0, panels=4):
    """the byeongpung: folding panels of pale silk with plain plum branches (no writing, no seal), dark wood borders"""
    base = C3(PAL["screen_plum"]); rgb = np.broadcast_to(base, (h, w, 3)).copy()
    n = _fbm_tex(h, w, seed); rgb *= (1 + (n[..., None] - .5) * .16)
    r = np.random.default_rng(seed); pw = w / panels
    bark, blos = C3("#4a3428"), C3("#d86a7a")
    for i in range(panels):
        x0 = i * pw
        # a plum branch per panel: a crooked trunk from the bottom, two side twigs, blossoms
        x, y = x0 + pw * r.uniform(.3, .7), h * .95; pts = [(x, y)]
        for k in range(6):
            x += r.uniform(-pw * .2, pw * .2); y -= h * r.uniform(.08, .13); pts.append((x, y))
        for a_, b_ in zip(pts[:-1], pts[1:]):
            _line(rgb, a_, b_, bark, max(2, 11 - pts.index(b_) * 1.5), .9)
        for k in range(2, len(pts) - 1):     # side twigs, crooked, thinner
            bx, by = pts[k]; d = 1 if r.random() < .5 else -1; tw = [(bx, by)]
            for _ in range(3):
                bx += d * r.uniform(pw * .06, pw * .12); by -= r.uniform(h * .01, h * .05); tw.append((bx, by))
            for a_, b_ in zip(tw[:-1], tw[1:]): _line(rgb, a_, b_, bark, 3, .85)
            pts.append(tw[-1])
        for k in range(10):
            bx, by = pts[r.integers(2, len(pts))]; bx += r.uniform(-pw * .25, pw * .25); by += r.uniform(-h * .05, h * .05)
            if not (x0 + 12 < bx < x0 + pw - 12): continue
            cv2.circle(rgb, (int(bx * 4), int(by * 4)), int(r.uniform(4, 8) * 4), tuple(float(v) for v in blos * r.uniform(.85, 1.1)), -1, cv2.LINE_AA, 2)
        bd = C3("#3a2820")
        rgb[:, int(x0):int(x0) + 6] = bd; rgb[:, int(x0 + pw) - 6:int(x0 + pw)] = bd
    rgb[:10] = C3("#3a2820"); rgb[-14:] = C3("#3a2820")
    return np.clip(rgb, 0, 1), np.ones((h, w), np.float32)

def outside_tex(w, h, tod="boy_day", seed=0, hill=True):
    """what the open door shows: the yard's packed earth, the low stone wall, and far away the green pass with the path (28)"""
    sky = {"boy_day": ("#bcd8ec", "#f4e8c8"), "door_bright": ("#fff2d0", "#fff8e8"), "tier4": ("#fff4d8", "#fffaf0")}.get(tod, ("#bcd8ec", "#f4e8c8"))
    rgb = np.zeros((h, w, 3), np.float32)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    rgb[:] = C3(sky[0]) * (1 - yy) + C3(sky[1]) * yy
    if hill:
        xs = np.arange(w, dtype=np.float32)
        ridge = h * (.42 - .16 * np.exp(-((xs - w * .62) / (w * .32)) ** 2) + .02 * np.sin(xs / w * 9 + seed))
        far = h * (.46 - .08 * np.exp(-((xs - w * .2) / (w * .3)) ** 2))
        Y = np.arange(h, dtype=np.float32)[:, None]
        rgb = np.where((Y > far[None, :])[..., None], C3(PAL["ridge_far"]) * .9 + .1, rgb)
        rgb = np.where((Y > ridge[None, :])[..., None], C3(PAL["grass_lit"]) * (.9 + .2 * (Y / h))[..., None] ** 0, rgb)
        # the path: a pale thread winding up the hill
        for k in range(30):
            t = k / 29.0
            px = w * (.5 + .12 * math.sin(t * 5)); py = h * (.62 - .26 * t)
            _line(rgb, (px, py), (px + w * .02, py - h * .01), C3(PAL["path_earth"]), max(1, 5 * (1 - t) + 1), .8)
        yard = h * .66
        rgb[int(yard):] = C3(PAL["path_earth"]) * .95
        rgb[int(yard):int(yard + h * .05)] = C3(PAL["stone_wall"])
    rgb = cv2.GaussianBlur(rgb, (0, 0), max(1.0, w / 300))   # far: soft
    return np.clip(rgb, 0, 1)


# ---------------------------------------------------------------------- light states of the room (B's own, tier1-tier4 included)
#   glow: how bright the hanji is from behind; tint: the day's colour through it; wall: wall brightness; amb: room ambient tint
TOD = {
    "day_grey":    dict(glow=.62, tint="#e4e8ee", wall=.62, amb="#9aa4b8", key="#dfe6f2"),
    "dim_grey":    dict(glow=.4, tint="#d2d8e2", wall=.46, amb="#7c8698", key="#c8d2e4"),
    "dark_cool":   dict(glow=.26, tint="#b8c2d6", wall=.34, amb="#5c6680", key="#a8b6d0"),
    "night_lamp":  dict(glow=.12, tint="#7e8cb4", wall=.3, amb="#3a4668", key="#8898c8"),
    "boy_day":     dict(glow=.9, tint="#fff0d4", wall=.6, amb="#a8a4a8", key="#ffe2b0"),
    "tier1":       dict(glow=.6, tint="#e8e8ea", wall=.56, amb="#959cae", key="#e4e6ee"),
    "tier2":       dict(glow=.82, tint="#fff0d8", wall=.62, amb="#a8a2a6", key="#ffe8c0"),
    "tier3":       dict(glow=1.02, tint="#fff0cc", wall=.7, amb="#b8aaa0", key="#ffdca0"),
    "tier4":       dict(glow=1.35, tint="#fff6dc", wall=.8, amb="#c8b49c", key="#ffe2a8"),
    "door_bright": dict(glow=1.25, tint="#fff4d8", wall=.78, amb="#c4b4a0", key="#ffe4b0"),
}

def room_eye(back, floor_y, vp, door=None, door_open=0.0, tod="day_grey", screen=None, seed=0, wall_tone=None, outside=None,
             floor_span=(-1800, 2880), wall_top=-40, beam=True, sheet=(20, 11), side_wall=None):
    """an eye-level view of the room painted into `back`: the papered wall (with the hanji door and, optionally, the plum screen) down to
    floor_y, the oiled floor paper below in perspective toward vp. door = (x0, y0, x1, y1) on the wall (frontal, the wall faces the lens a
    little off-centre); screen = (x0, y0, x1, y1). side_wall = x where a darker side wall turns away (left of it). Returns anchors."""
    T = TOD[tod]; an = dict(floor_y=floor_y, vp=vp, door=door)
    # the wall
    wt, wa = plaster_tex(1080, max(40, int(floor_y - wall_top)), seed, base=wall_tone or "#cbbd9e")
    wt = wt * T["wall"] * C3(T["amb"]) / max(C3(T["amb"]).max(), 1e-3) ** 0 * .9 + wt * T["wall"] * .1
    warp_in(back, wt, wa, [(0, wall_top), (W, wall_top), (W, floor_y), (0, floor_y)])
    cm = np.zeros((H, W), np.float32); cm[max(0, wall_top):int(floor_y)] = 1
    if side_wall is not None:
        back.multiply(box_(-20, wall_top, side_wall, floor_y), (.55, .55, .66), alpha=.8)
        hline(back, (side_wall, wall_top), (side_wall, floor_y), 7, mix(PAL["lattice"], "#140c10", .5), seed=seed + 3)
    # the baseboard and the wall's darker foot
    back.multiply(box_(-20, floor_y - 80, W + 20, floor_y), (.62, .58, .64), alpha=.6, blur=24)
    # the door
    if door is not None:
        x0, y0, x1, y1 = door
        dw, dh = int(x1 - x0), int(y1 - y0)
        out = outside_tex(dw, dh, tod, seed) if (door_open > 0 and outside is None) else outside
        ht, ha = hanji_tex(dw, dh, T["glow"], seed=seed + 7, open_=door_open, outside=out)
        ht = np.clip(ht * C3(T["tint"]) * 1.06, 0, 1)
        warp_in(back, ht, ha, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
        # the door's thick outer frame (mun-teul) and the sill
        fr = PAL["lattice"]
        for bx in (box_(x0 - 26, y0 - 30, x1 + 26, y0), box_(x0 - 26, y0 - 30, x0, y1), box_(x1, y0 - 30, x1 + 26, y1)):
            form(back, bx, mix(fr, "#000000", .25), light=(.0, -.4, .8), core=None, ink=5, R=8)
        sill = box_(x0 - 40, y1, x1 + 40, y1 + 26)
        form(back, sill, mix(fr, "#000000", .1), light=(.0, -.6, .7), core=None, ink=5, R=8)
        grain_lines(back, rast(sill).full(), (x0 - 40, y1, x1 + 40, y1 + 26), 3, "#2a1a10", seed=seed + 8, alpha=.4)
        # light spill around the door on the wall
        gx, gy = (x0 + x1) / 2, (y0 + y1) / 2
        light_paint(back, cm, gx, gy, max(dw, dh) * 1.1, T["key"], k=.35 * min(1.2, T["glow"] + .2), p=1.8)
        an["door_c"] = (gx, gy)
    if screen is not None:
        sx0, sy0, sx1, sy1 = screen
        st_, sa = screen_tex(int(sx1 - sx0), int(sy1 - sy0), seed + 11)
        st_ = st_ * (T["wall"] * .9 + .1)
        warp_in(back, st_, sa, [(sx0, sy0), (sx1, sy0), (sx1, sy1), (sx0, sy1)])
        back.ink(box_(sx0, sy0, sx1, sy1), 5, mix(PAL["lattice"], "#140c10", .5))
        back.multiply(box_(sx0 - 10, sy1 - 30, sx1 + 30, sy1 + 30), (.5, .46, .5), alpha=.5, blur=14)
    # the floor in perspective: a far edge at floor_y spanning floor_span, a near edge below the frame
    fx0, fx1 = floor_span; ny = H + 260
    def at(x, y):   # a point on the line from vp through (x, floor_y), at height y
        t = (y - vp[1]) / max(1e-3, (floor_y - vp[1])); return vp[0] + (x - vp[0]) * t
    quad = [(fx0, floor_y), (fx1, floor_y), (at(fx1, ny), ny), (at(fx0, ny), ny)]
    door_u = None
    sheen = []
    if door is not None:
        u = (an["door_c"][0] - fx0) / (fx1 - fx0)
        sheen = [(u, .2, .05, .3, T["key"], .7 * min(1.3, T["glow"]))]
    ft, fa = floor_tex(2400, 1600, seed + 21, sheet=sheet, sheen=sheen)
    ft = ft * (T["wall"] * .75 + .25) * (C3(T["amb"]) * .35 + .65)
    warp_in(back, ft, fa, quad, clip=None)
    fm = np.zeros((H, W), np.float32); fm[int(floor_y):] = 1; an["floor_mask"] = fm
    # depth: the far floor a little hazy and darker toward the lens bottom (the room's shadow), never flat
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    shade_paint(back, fm, np.clip((yy * H - floor_y) / (H - floor_y + 1), 0, 1) ** 1.3 * np.ones((1, W), np.float32), col=(.32, .3, .38), k=.55)
    hline(back, (-20, floor_y), (W + 20, floor_y), 6, mix(PAL["lattice"], "#140c10", .55), seed=seed + 4)
    an["at"] = at
    return an

def light_floor_beam(back, poly_pts, col, k=.45, blur=30):
    """the door's light lying on the floor (a soft trapezoid)"""
    back.add(poly(poly_pts), col, alpha=k, blur=blur)


# ============================================================================================================================
# B's SOFT PROPS PER CAMERA (colours from MC.PAL): the quilt over a body, the yo, the begae, the soban and its bowl, the steam, the lump
# ============================================================================================================================
def quilt_cover(pl, outline, L, rd=None, seams=(), ridge=None, rim=None, ink=9, R=160, shade=None, seed=0, lit_k=1.0):
    """the persimmon ibul as a padded soft form: outline (spline pts, closed), quilting seams [(pts)] as stitched dips with a lit
    puff beside each, an optional ridge (pts) where it lies over the body (a lit crest and a cool fall-off). Returns the Mask."""
    shp = spline(outline, t=.6)
    m = form(pl, shp, PAL["quilt"], light=L, shade=shade or PAL["quilt_sh"], core=.02, core_soft=3.0, grad=.7, bounce="#c86a48",
             bounce_k=.3, rim=rim or "#ffd2a0", rim_dir=rd, rim_px=9, ink=ink, R=R)
    cm = m.full()
    tex(pl, cm, k=.22, seed=seed, tint=(1.0, .95, .9), octaves=((6, 4, .45), (16, 11, .35), (44, 30, .2)))
    nq = fbm(H, W, seed + 3, ((5, 3, .5), (15, 9, .3), (40, 24, .2)))
    qq = cv2.GaussianBlur(np.floor(np.clip((nq - .3) / .4, 0, .999) * 4) / 3.0, (0, 0), 9)     # soft posterized patches of light and shade
    pl.rgb[:] = pl.rgb * (1 - np.clip(cm, 0, 1)[..., None] * (.18 - .36 * qq)[..., None])
    # (flat gate) a big quilt is the frame's largest flat patch: a woven-in motif of small rings, and soft fabric folds
    ys_, xs_ = np.nonzero(cm > .5)
    if len(xs_):
        x0, x1, y0, y1 = xs_.min(), xs_.max(), ys_.min(), ys_.max(); step = max(46, min(110, R * .5))
        rng = np.random.default_rng(seed + 7)
        for j, y in enumerate(np.arange(y0, y1 + step, step * .8)):
            for x in np.arange(x0 + (step * .5 if j % 2 else 0), x1 + step, step):
                pl.flat(ellipse(x, y, step * .15, step * .11), "#ffc48a", alpha=.13, clip=cm)
                pl.flat(ellipse(x, y, step * .06, step * .045), "#8a3414", alpha=.2, clip=cm)
        for k in range(int(max(3, (x1 - x0) * (y1 - y0) / 160000))):
            cx, cy = rng.uniform(x0, x1), rng.uniform(y0, y1); ln = rng.uniform(120, 320); an_ = rng.uniform(0, math.pi)
            ca, sa = math.cos(an_), math.sin(an_)
            fold = [(cx - ca * ln / 2, cy - sa * ln / 2), (cx + ca * ln * .05 - sa * 14, cy + sa * ln * .05 + ca * 14), (cx + ca * ln / 2, cy + sa * ln / 2)]
            pl.stroke(fold, 18, 6, "#6a2008", alpha=.22, clip=cm, taper=(.4, .4), blur=7)
            pl.stroke([(x + L[0] * 14, y + L[1] * 14) for x, y in fold], 12, 4, "#ffc08a", alpha=.18, clip=cm, taper=(.4, .4), blur=6)
    for pts in seams:      # a quilting line: a dark stitched dip, a soft puff lit on the light side
        pl.stroke(pts, 5, 4, mix(PAL["quilt_sh"], "#3a1008", .35), alpha=.75, clip=cm, taper=(.1, .1))
        off = [(x + L[0] * 10, y + L[1] * 10) for x, y in pts]
        pl.stroke(off, 16, 14, "#ffb070", alpha=.22, clip=cm, taper=(.2, .2), blur=5)
        for k in range(len(pts) - 1):      # the stitches
            (x0, y0), (x1, y1) = pts[k], pts[k + 1]
            for t in np.linspace(.15, .85, 3):
                x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                pl.flat(ellipse(x, y, 2.2, 2.2), "#f6d8b8", alpha=.6, clip=cm)
    if ridge is not None:
        pl.stroke(ridge, 60, 40, "#ffb27a", alpha=.28, clip=cm, taper=(.3, .3), blur=18)
    return m

def yo_mat(pl, outline, L, rd=None, ink=7, seed=0):
    """the pale cotton yo mattress: a thick flat cushion, its side edge darker, piping along the top edge"""
    shp = spline(outline, t=.35)
    m = form(pl, shp, PAL["yo"], light=L, shade=mix(PAL["yo"], "#5a5a7a", .45), core=-.25, grad=.55, rim="#fff4e0", rim_dir=rd, rim_px=6,
             ink=ink, R=60)
    cm = m.full()
    tex(pl, cm, k=.16, seed=seed, octaves=((6, 4, .45), (16, 11, .35), (44, 30, .2)))      # (flat gate) a white yo clips to one tone
    pl.rgb[:] = pl.rgb * (1 - np.clip(cm, 0, 1)[..., None] * np.float32([.1, .11, .1]))     # keep the white under the clip
    return m

def begae(pl, cx, cy, rx, ry, L, rd=None, cap_side=1, cap_r=None, ink=8, seed=0, ang=0.0):
    """the begae pillow: a stuffed cylinder of pale buckwheat cloth, round embroidered end-caps (a red disc with a pale flower and
    ring stitches). The pillow body is an ellipse rx x ry at angle ang; cap_side = +1 / -1 shows the right / left cap, 0 none."""
    body = ellipse(cx, cy, rx, ry, rot=ang)
    m = form(pl, body, PAL["begae"], light=L, shade=mix(PAL["begae"], "#4a3a4a", .45), core=.0, grad=.7, rim="#fff0d0", rim_dir=rd, rim_px=6,
             ink=ink, R=ry)
    tex(pl, m.full(), k=.12, seed=seed)
    if cap_side:
        a = math.radians(ang); ex, ey = cx + cap_side * math.cos(a) * rx * .86, cy + cap_side * math.sin(a) * rx * .86
        cr = cap_r or ry * .92
        cap = ellipse(ex, ey, cr * .55, cr, rot=ang)
        cm = form(pl, cap, PAL["begae_cap"], light=L, core=None, grad=.5, ink=ink * .8, R=cr * .4).full()
        pl.ink(ellipse(ex, ey, cr * .38, cr * .7, rot=ang), 3, "#f0d8a8", alpha=.8, clip=cm)
        for k in range(6):     # a little embroidered flower
            t = k / 6 * 6.283
            pl.flat(ellipse(ex + math.cos(t) * cr * .12, ey + math.sin(t) * cr * .26, cr * .07, cr * .12, rot=ang), "#f4e0b0", alpha=.9, clip=cm)
        pl.flat(ellipse(ex, ey, cr * .06, cr * .1), "#3a6a4a", clip=cm)
    return m

def soban_tray(pl, cx, top_y, w, el, L, rd=None, ink=8, leg_h=None, seed=0):
    """the small round soban table: a round top (ellipse w x el*w), a lip, a skirt and four curved legs. Returns the top's centre y."""
    rx, ry = w / 2, w / 2 * el; lh = leg_h or w * .32
    for sx in (-.62, -.22, .22, .62):
        lx = cx + sx * rx; leg = spline([(lx - 9, top_y + ry * .5), (lx + 9, top_y + ry * .5), (lx + 9 + sx * 22, top_y + ry * .3 + lh),
                                         (lx - 7 + sx * 26, top_y + ry * .3 + lh)], t=.4)
        form(pl, leg, mix(PAL["soban"], "#000000", .3), light=L, core=None, ink=ink * .7, R=10)
    skirt = poly([(cx - rx, top_y), (cx + rx, top_y), (cx + rx * .96, top_y + ry * .55 + 22), (cx - rx * .96, top_y + ry * .55 + 22)])
    form(pl, path_union_(ellipse(cx, top_y + 22, rx * .98, ry * .98), skirt), mix(PAL["soban"], "#000000", .25), light=L, core=None, ink=ink, R=20)
    m = form(pl, ellipse(cx, top_y, rx, ry), PAL["soban"], light=L, core=None, grad=.5, spec=(.18, 18), ink=ink, R=ry)
    grain_lines(pl, m.full(), (cx - rx, top_y - ry, cx + rx, top_y + ry), 6, "#3a2416", seed=seed, alpha=.3)
    pl.ink(ellipse(cx, top_y, rx * .9, ry * .86), 2.5, "#3a2416", alpha=.5)
    return top_y

def path_union_(*ps):
    return D.path_union(*ps)

def porridge_bowl(pl, cx, cy, w, el, L, rd=None, ink=7, full=1.0, spoon=True, skin=False, seed=0):
    """a white porcelain bowl of rice porridge (juk) on the tray, a brass spoon resting across. cy = the rim's centre."""
    rx, ry = w / 2, w / 2 * el
    body = spline([(cx - rx, cy), (cx - rx * .92, cy + w * .2), (cx - rx * .55, cy + w * .38), (cx + rx * .55, cy + w * .38),
                   (cx + rx * .92, cy + w * .2), (cx + rx, cy)], t=.5)
    form(pl, path_union_(body, ellipse(cx, cy, rx, ry)), "#f2eee6", light=L, shade="#9a98b0", core=.05, grad=.6, rim="#ffffff", rim_dir=rd,
         rim_px=6, ink=ink, R=w * .3)
    pl.flat(ellipse(cx, cy + w * .38, rx * .3, ry * .25), "#cac6c0", alpha=.9)
    pl.ink(ellipse(cx, cy + w * .3, rx * .45, ry * .3), 2.4, "#4a5a8a", alpha=.5)         # a plain blue ring on the bowl
    inner = ellipse(cx, cy, rx * .9, ry * .82)
    form(pl, inner, PAL["porridge"], light=(-L[0], -L[1], L[2]), core=None, grad=.4, ink=0, R=ry)
    cm = rast(inner).full()
    if skin: pl.multiply(inner, (.9, .86, .8), alpha=.6)
    r = np.random.default_rng(seed)
    for _ in range(14):
        gx, gy = cx + r.uniform(-.6, .6) * rx, cy + r.uniform(-.5, .5) * ry
        pl.flat(ellipse(gx, gy, w * .02, w * .012, rot=r.uniform(0, 180)), "#ffffff", alpha=.6, clip=cm)
    pl.ink(ellipse(cx, cy, rx, ry), ink * .7)
    if spoon:
        sp = [(cx + rx * .2, cy - ry * .1), (cx + rx * 1.4, cy + ry * .9)]
        pl.stroke(sp, w * .05, w * .04, "#c8a24a", taper=(.05, .2))
        pl.flat(ellipse(cx + rx * .1, cy - ry * .15, w * .09, w * .05, rot=35), "#d8b45a")
        pl.ink(ellipse(cx + rx * .1, cy - ry * .15, w * .09, w * .05, rot=35), 2.5)
    return (cx, cy)

def quilt_lump(pl, cx, base_y, w, h, L, rd=None, ink=10, seed=0):
    """the quilt fallen over the seated boy: a big soft orange mound (head and shoulders under it), its hem pooled on the floor"""
    o = [(cx - w * .55, base_y), (cx - w * .5, base_y - h * .22), (cx - w * .36, base_y - h * .5), (cx - w * .22, base_y - h * .8),
         (cx - w * .05, base_y - h * .98), (cx + w * .14, base_y - h * .96), (cx + w * .28, base_y - h * .74), (cx + w * .4, base_y - h * .45),
         (cx + w * .52, base_y - h * .2), (cx + w * .6, base_y)]
    m = quilt_cover(pl, o, L, rd=rd, ink=ink, R=w * .4, seed=seed,
                    seams=[[(cx - w * .38, base_y - h * .3), (cx - w * .05, base_y - h * .42), (cx + w * .38, base_y - h * .28)],
                           [(cx - w * .2, base_y - h * .72), (cx + w * .05, base_y - h * .8), (cx + w * .25, base_y - h * .66)]])
    # draped folds radiating down from the head bump
    for k, xx in enumerate((-.3, -.1, .15, .36)):
        pl.stroke([(cx + w * .02, base_y - h * .82), (cx + w * xx, base_y - h * .4), (cx + w * xx * 1.3, base_y - h * .05)], 14, 4,
                  mix(PAL["quilt_sh"], "#2a0a08", .2), alpha=.45, clip=m.full(), taper=(.4, .1), blur=4)
    return m

def steam(c, f, x, y, h=220, n=4, alpha=.32, seed=0, w=26, col=(1, 1, 1)):
    """live rising steam: soft curling wisps from (x, y), cheap (a few blurred strokes per frame)"""
    r = np.random.default_rng(seed)
    for i in range(n):
        ph = r.uniform(0, 6.28); sp = r.uniform(.5, .9); per = h / sp
        t = ((f * sp + i * per / n) % per) / per
        pts = []
        for k in range(7):
            u = k / 6.0; yy = y - (t * .6 + u * .5) * h
            xx = x + math.sin(ph + f / 23.0 + u * 4.0) * w * (.4 + u) + (i - n / 2) * w * .5
            pts.append((xx, yy))
        a = alpha * math.sin(t * math.pi)
        if a <= .01: continue
        path = skia.Path(); path.moveTo(*pts[0])
        for p_ in pts[1:]: path.lineTo(*p_)
        pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w * (.5 + t), StrokeCap=skia.Paint.kRound_Cap,
                        Color=skia.Color4f(col[0], col[1], col[2], a))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * .55))
        c.drawPath(path, pt)
