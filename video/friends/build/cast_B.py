"""cast_B.py - Artist B's own sets and helpers for friends (shots 5-6, 9-23, 42). OWNER: Artist B. C renders THE BUS SHELTER from here
READ-ONLY (shots 27-29, 43-44): `Shelter().render(cam_name, tod, ...)`.

People, the phone, the bubble, the props and the Bistro / MaxFlat layouts come from build/friends_cast.py (Artist A, READ ONLY).
This file holds:
  * B's pipeline (copied from old_mountain cast_B): tex, fbm, light_paint, finish with ONE fixed grade + toe + keep, black level,
    neutral_darks, bake (kept in build/cache_B/ keyed on friends_cast.py + depthlight.py + this file + the shot's functions).
  * QWorld: a small 3D world of textured quads ray-cast per pixel (perspective-correct textures with mip levels, point lights,
    z-buffer, ink edges), so every set has ONE layout that every named camera sees the same way.
  * Flat painted textures (never grain): plaster, tiles, planks, brick, pavement with snow, glass, brushed metal, rugs, night skyline.
  * The sets: Shelter (SHELTER_HIGH, PHONE_OTS, FACE_GLOW, SHELTER_SIDE, BENCH_TWO, KEY_LOW, BENCH_OTS), Office (WINDOW_SNOW, DOOR_OUT,
    SUIT_DESK), Stairwell (STAIRS_LOW), GamerFlat (KITCHEN_1AM, GAMER_ROOM), Mirror (MIRROR_OTS), Gym (GYM_CURL, PANEL), Dance (PANEL),
    Cafe (PANEL); snow sheets for live falling snow.
No grain anywhere. No text, signs, logos or numerals anywhere."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import ellipse, spline, poly, rast, mix, Mask
import friends_cast as MC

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

