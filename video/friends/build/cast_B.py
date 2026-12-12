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


def _rng(seed): return np.random.default_rng(abs(int(seed)))

# ====================================================================== small helpers
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_in(t): t = max(0.0, min(1.0, t)); return t ** 3
def lerp(a, b, t): return a + (b - a) * t
def C3(c): return np.array(D.C(c), np.float32)
def box_(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def noise(h, w, cells, seed, blur=0.0):
    """smooth value noise 0..1 (h, w), cells = (cy, cx)"""
    r = _rng(seed)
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
    r = _rng(seed)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L; b = r.uniform(-bow, bow)
    pl.stroke([p0, (mx + nx * b, my + ny * b), p1], w * r.uniform(.85, 1.1), w * r.uniform(.7, 1.0), col, alpha=alpha, clip=clip, taper=(.08, .08))

def grain_lines(pl, clip, box, n, col, seed=0, vertical=False, alpha=.3, w=(1.5, 3.5)):
    """wood grain strokes in a board"""
    r = _rng(seed); x0, y0, x1, y1 = box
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

POST_BAKE = None    # optional hook (name, img float rgb, occl) -> img, applied to every baked state after the grade (set by shots_B)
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
            if POST_BAKE is not None: img = POST_BAKE(name, img, occl, planes)    # shots_B: paint texture in big flat set areas (flat gate)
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
    rng = _rng(seed)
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
    r = _rng(seed)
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
    r = _rng(seed); h, w_ = img.shape[:2]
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



# ============================================================================================================================
# QWorld: textured quads in 3D, ray-cast per pixel (one layout per set, seen the same way by every named camera)
# ============================================================================================================================
Cam = MC.Cam
def V(*a): return np.array(a, np.float64)

def _pyr(rgb, a, n=6):
    lv = [(rgb.astype(np.float32), a.astype(np.float32))]
    for _ in range(n):
        r_, a_ = lv[-1]
        if min(r_.shape[:2]) < 8: break
        lv.append((cv2.pyrDown(r_), cv2.pyrDown(a_)))
    return lv

class QWorld:
    """quads: O (a corner), U and V (edge vectors, metres), tex (rgb (h, w, 3) straight, a (h, w)), tag (the Plane it is painted into),
    shade (lit by the world's point lights + ambient) or emit (unlit), glass (painted over what is behind, no z write), ink (edge width
    in px at 1 m; 0 = none), edges (which of the 4 edges are inked: 0 = O->O+U, 1 = O+U->O+U+V, 2 = ->O+V, 3 = O+V->O)."""
    def __init__(self, amb=(.35, .36, .42)):
        self.q = []; self.lights = []; self.amb = np.float32(amb)
    def quad(self, O, U, V_, tex, tag="back", shade=True, glass=False, ink=0.0, edges=(0, 1, 2, 3), ink_col=None, two_sided=True,
             gain=1.0, name=None, ink_k=1.0):
        rgb, a = tex if isinstance(tex, tuple) else (tex, np.ones(tex.shape[:2], np.float32))
        self.q.append(dict(O=np.asarray(O, float), U=np.asarray(U, float), V=np.asarray(V_, float), pyr=_pyr(rgb, a), tag=tag, shade=shade,
                           glass=glass, ink=ink, edges=edges, ink_col=ink_col or INK, gain=gain, name=name))
        return self.q[-1]
    def box(self, lo, hi, texs, tag="back", ink=0.0, faces=("top", "front", "left", "right", "back", "bottom"), **kw):
        """an axis-aligned box: texs = dict(face -> tex) or one tex for all"""
        x0, y0, z0 = lo; x1, y1, z1 = hi
        F = dict(top=((x0, y1, z0), (x1 - x0, 0, 0), (0, 0, z1 - z0)), bottom=((x0, y0, z0), (x1 - x0, 0, 0), (0, 0, z1 - z0)),
                 front=((x0, y1, z0), (x1 - x0, 0, 0), (0, y0 - y1, 0)), back=((x0, y1, z1), (x1 - x0, 0, 0), (0, y0 - y1, 0)),
                 left=((x0, y1, z1), (0, 0, z0 - z1), (0, y0 - y1, 0)), right=((x1, y1, z0), (0, 0, z1 - z0), (0, y0 - y1, 0)))
        for f_ in faces:
            t_ = texs.get(f_) if isinstance(texs, dict) else texs
            if t_ is None: continue
            self.quad(F[f_][0], F[f_][1], F[f_][2], t_, tag=tag, ink=ink, **kw)
    def light(self, P, col, k=1.0, r=2.0, spot=None):
        """a point light (warm lamp, cold street lamp, phone): falloff 1 / (1 + (d / r)^2); spot = (direction, cos cut) or None"""
        self.lights.append((np.asarray(P, float), np.float32(D.C(col) if isinstance(col, str) else col), float(k), float(r), spot))

    def render(self, cam, tags=("back",), ssaa=1):
        """-> dict(tag -> Plane), zbuf (H, W) metres, idmap (H, W) index of the front quad"""
        planes = {t: Plane() for t in tags}
        zbuf = np.full((H, W), np.inf, np.float32); idm = np.full((H, W), -1, np.int32)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        Dr = (np.float32(cam.r)[None, None] * ((xx - cam.cx) / cam.f)[..., None] + np.float32(cam.u)[None, None] * ((cam.cy - yy) / cam.f)[..., None]
              + np.float32(cam.fwd)[None, None])
        e = cam.e
        def cdepth(q): return cam.depth(q["O"] + (q["U"] + q["V"]) * .5)
        order = sorted(range(len(self.q)), key=lambda i: (self.q[i]["glass"], -cdepth(self.q[i])))
        for qi in order:
            q = self.q[qi]
            if q["tag"] not in planes: continue
            O, U, Vv = q["O"], q["U"], q["V"]
            corners = [O, O + U, O + U + Vv, O + Vv]
            dz = [cam.depth(P) for P in corners]
            if max(dz) <= .02: continue
            if min(dz) > .05:
                pts = np.array([cam.pt(P) for P in corners])
                bx0, by0 = int(max(0, pts[:, 0].min() - 3)), int(max(0, pts[:, 1].min() - 3))
                bx1, by1 = int(min(W, pts[:, 0].max() + 4)), int(min(H, pts[:, 1].max() + 4))
            else: bx0, by0, bx1, by1 = 0, 0, W, H
            if bx1 - bx0 < 3 or by1 - by0 < 3: continue
            d_ = Dr[by0:by1, bx0:bx1]
            n = np.cross(U, Vv); n = n / (np.linalg.norm(n) + 1e-12)
            dn = d_ @ np.float32(n)
            with np.errstate(divide="ignore", invalid="ignore"):
                t = np.float32((O - e) @ n) / dn
            t = np.where(np.isfinite(t), t, -1.0).astype(np.float32)
            UU, VV = float(U @ U), float(Vv @ Vv)
            u = (np.float32((e - O) @ U) + t * (d_ @ np.float32(U))) / UU
            v = (np.float32((e - O) @ Vv) + t * (d_ @ np.float32(Vv))) / VV
            ok = np.isfinite(t) & (t > .02)
            u = np.where(ok, u, -9); v = np.where(ok, v, -9)
            gu = np.hypot(*np.gradient(u)) + 1e-6; gv = np.hypot(*np.gradient(v)) + 1e-6
            gu = np.minimum(gu, 1.0); gv = np.minimum(gv, 1.0)
            cov = (np.clip(np.minimum(u, 1 - u) / gu + .5, 0, 1) * np.clip(np.minimum(v, 1 - v) / gv + .5, 0, 1) * ok)
            if q["glass"]: vis = cov * (t < zbuf[by0:by1, bx0:bx1] - .002)
            else: vis = cov * (t < zbuf[by0:by1, bx0:bx1] + .002)
            if vis.max() <= 0: continue
            # texture with mip levels by footprint
            pyr = q["pyr"]; th, tw = pyr[0][1].shape
            fp = np.maximum(gu * tw, gv * th)
            lev = np.clip(np.log2(np.maximum(fp, 1e-3)), 0, len(pyr) - 1)
            rgb = np.zeros(u.shape + (3,), np.float32); al = np.zeros(u.shape, np.float32)
            lo_, hi_ = int(lev[vis > 0].min()), int(math.ceil(lev[vis > 0].max()))
            for L_ in range(lo_, hi_ + 1):
                w_ = np.clip(1 - np.abs(lev - L_), 0, 1)
                if w_.max() <= 0: continue
                pr, pa = pyr[L_]; h2, w2 = pa.shape
                mx = np.float32(np.clip(u, 0, 1) * w2 - .5); my = np.float32(np.clip(v, 0, 1) * h2 - .5)
                rgb += cv2.remap(pr, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * w_[..., None]
                al += cv2.remap(pa, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * w_
            a = al * vis
            if q["shade"] and not q["glass"] or (q["glass"] and q["shade"]):
                P = e[None, None].astype(np.float32) + d_ * t[..., None]
                nn = np.float32(n)
                if (e - O) @ n < 0: nn = -nn
                lit = np.broadcast_to(self.amb, rgb.shape).copy()
                for (LP, col, k, r, spot) in self.lights:
                    dv = np.float32(LP)[None, None] - P; dd = np.linalg.norm(dv, axis=2) + 1e-6
                    ndl = np.clip((dv @ nn) / dd, 0, 1)
                    fall = 1.0 / (1.0 + (dd / r) ** 2)
                    if spot is not None:
                        sd = np.float32(unit_(spot[0])); cs = -(dv @ sd) / dd
                        fall = fall * np.clip((cs - spot[1]) / max(1e-3, 1 - spot[1]) * 3, 0, 1)
                    lit += (ndl * fall * k)[..., None] * col
                rgb = rgb * lit * q["gain"]
            else: rgb = rgb * q["gain"]
            pl = planes[q["tag"]]
            R = pl.rgb[by0:by1, bx0:bx1]; A = pl.a[by0:by1, bx0:bx1]
            R[:] = rgb * a[..., None] + R * (1 - a[..., None]); A[:] = a + A * (1 - a)
            if not q["glass"]:
                wz = vis > .5
                zb = zbuf[by0:by1, bx0:bx1]; zb[wz] = t[wz]; idm[by0:by1, bx0:bx1][wz] = qi
            # ink on the chosen edges, clipped to what of this quad is seen (nearer quads painted later cover it)
            if q["ink"]:
                im = Plane()
                for ei in q["edges"]:
                    A0, B0 = corners[ei], corners[(ei + 1) % 4]
                    seg = clip_seg(cam, A0, B0)
                    if seg is None: continue
                    p0, p1, z0 = seg
                    w = max(1.2, q["ink"] * 1.0 / max(.3, z0))
                    hline(im, p0, p1, min(w, 16), col="#ffffff", bow=1.0, seed=qi * 7 + ei)
                m = np.zeros((H, W), np.float32); m[by0:by1, bx0:bx1] = (vis > .02).astype(np.float32)
                m = cv2.dilate(m, np.ones((9, 9), np.uint8))
                ia = im.a * m * (zbuf + .05 >= 0)
                col = np.float32(D.C(q["ink_col"]))
                pl.rgb[:] = col * ia[..., None] + pl.rgb * (1 - ia[..., None]); pl.a[:] = np.maximum(pl.a, ia * (pl.a > .01))
        return planes, zbuf, idm

def unit_(v):
    v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)

def clip_seg(cam, A, B, near=.06):
    """project a world segment, clipped to the near plane: (p0, p1, min depth) or None"""
    za, zb = cam.depth(A), cam.depth(B)
    if za < near and zb < near: return None
    if za < near: A = A + (B - A) * (near - za) / (zb - za); za = near
    if zb < near: B = B + (A - B) * (near - zb) / (za - zb); zb = near
    return cam.pt(A), cam.pt(B), min(za, zb)


# ============================================================================================================================
# FLAT TEXTURES (straight colour, painted variation, never grain)
# ============================================================================================================================
def T(rgb, a=None):
    rgb = np.clip(rgb, 0, 1).astype(np.float32)
    return rgb, (np.ones(rgb.shape[:2], np.float32) if a is None else a.astype(np.float32))

def mottle(w, h, base, seed=0, k=.14, cells=((3, 3, .5), (9, 9, .3), (30, 30, .2)), tint=(1.0, .98, .95)):
    n = _fbm_tex(h, w, seed, cells)
    f = 1 + (n[..., None] - .5) * 2 * k
    return C3(base) * f * np.float32(tint) + C3(base) * f * (1 - np.float32(tint)) * .0

def plaster(w, h, base, seed=0, k=.12, stains=3, cracks=2):
    img = mottle(w, h, base, seed, k)
    r = _rng(seed)
    fibres(img, int(w * h / 1400), seed + 3, C3(base) * 1.08, alpha=(.05, .14), ln=(6, 22))
    fibres(img, int(w * h / 1800), seed + 4, C3(base) * .86, alpha=(.05, .12), ln=(6, 22))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for _ in range(stains):
        cx, cy, rr = r.uniform(0, w), r.uniform(0, h), r.uniform(.08, .25) * w
        g = np.exp(-(((xx - cx) / rr) ** 2 + ((yy - cy) / (rr * .7)) ** 2))[..., None]
        img = img * (1 - .08 * g)
    for _ in range(cracks):
        x, y = r.uniform(0, w), r.uniform(0, h); a = r.uniform(0, 6.28)
        for _k in range(6):
            x2, y2 = x + math.cos(a) * r.uniform(8, 24), y + math.sin(a) * r.uniform(8, 24)
            _line(img, (x, y), (x2, y2), C3(base) * .7, 1.2, .5); x, y = x2, y2; a += r.uniform(-.6, .6)
    return T(cv2.GaussianBlur(img, (0, 0), .6))

def tiles(w, h, nx, ny, base, grout, seed=0, var=.08, gw=None, sheen=.0, offset=0.0):
    img = np.zeros((h, w, 3), np.float32); r = _rng(seed)
    tw, th = w / nx, h / ny; gw = gw or max(2, int(min(tw, th) * .06))
    for j in range(ny):
        off = (j % 2) * offset * tw
        for i in range(-1, nx + 1):
            x0, x1 = int(i * tw + off), int((i + 1) * tw + off); y0, y1 = int(j * th), int((j + 1) * th)
            xa, xb = max(0, x0), min(w, x1)
            if xa >= xb: continue
            img[y0:y1, xa:xb] = C3(base) * r.uniform(1 - var, 1 + var) * np.float32([1, r.uniform(.98, 1.02), r.uniform(.97, 1.03)])
    n = _fbm_tex(h, w, seed + 9); img *= (1 + (n[..., None] - .5) * .16)
    g = C3(grout)
    for j in range(ny + 1):
        y = int(j * th); img[max(0, y - gw // 2):y + gw - gw // 2] = g
        off = (j % 2) * offset * tw
        if j < ny:
            for i in range(-1, nx + 2):
                x = int(i * tw + off); img[int(j * th):int((j + 1) * th), max(0, x - gw // 2):max(0, x + gw - gw // 2)] = g
    if sheen:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        img += (np.exp(-((xx - w * .6) / (w * .3)) ** 2 - ((yy - h * .4) / (h * .4)) ** 2) * sheen)[..., None]
    return T(cv2.GaussianBlur(img, (0, 0), .7))

def planks(w, h, n, base, seed=0, var=.1, vertical=False, seam=None):
    """boards along x (or y): own tone per board, grain lines, dark seams, butt joints"""
    r = _rng(seed); img = mottle(w, h, base, seed, .08)
    if vertical: img = img.transpose(1, 0, 2).copy(); w, h = h, w
    bh = h / n
    for j in range(n):
        y0, y1 = int(j * bh), int((j + 1) * bh)
        img[y0:y1] *= r.uniform(1 - var, 1 + var)
        grain_img(img, (0, y0, w, y1), int(bh / 7) + 3, C3(base) * r.uniform(.68, .82), seed + j)
        _line(img, (0, y0), (w, y0), C3(seam or base) * .38, max(2, bh * .06), .9)
        for _k in range(r.integers(0, 3)):
            x = r.uniform(0, w); _line(img, (x, y0), (x, y1), C3(base) * .4, max(2, bh * .05), .8)
    if vertical: img = img.transpose(1, 0, 2).copy()
    return T(cv2.GaussianBlur(img, (0, 0), .6))

def grain_img(img, box, n, col, seed=0):
    r = _rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        y = y0 + (y1 - y0) * (i + r.uniform(.2, .8)) / n; x = x0
        while x < x1:
            L_ = r.uniform(40, 160); y2 = y + r.uniform(-2, 2)
            _line(img, (x, y), (x + L_, y2), col, r.uniform(1, 2.2), r.uniform(.12, .3)); x += L_; y = y2

def brick(w, h, nx, ny, base, mortar, seed=0):
    return tiles(w, h, nx, ny, base, mortar, seed, var=.12, offset=.5)

def metal(w, h, base, seed=0, vertical=True, k=.1):
    img = mottle(w, h, base, seed, .06); r = _rng(seed)
    for _ in range(int((w if vertical else h) * .6)):
        if vertical:
            x = r.uniform(0, w); _line(img, (x, 0), (x + r.uniform(-3, 3), h), C3(base) * r.uniform(1 - k, 1 + k * 1.4), r.uniform(1, 2.5), .35)
        else:
            y = r.uniform(0, h); _line(img, (0, y), (w, y + r.uniform(-3, 3)), C3(base) * r.uniform(1 - k, 1 + k * 1.4), r.uniform(1, 2.5), .35)
    return T(img)

def snow_ground(w, h, seed=0, base=None, shade="#9aa8c4", ridges=14, prints=0, slush=None):
    """snow on the ground seen flat: wind ridges (a lit face and a cool lee), soft mottle, sparkle-free (no grain), footprints"""
    base = C3(base or PAL["snow"]); sh = C3(shade); r = _rng(seed)
    n = _fbm_tex(h, w, seed, ((3, 3, .5), (10, 10, .3), (30, 30, .2)))
    img = base * (1 + (n[..., None] - .5) * .2) * 1.0
    img = img * (1 - .35 * (1 - n[..., None])) + sh * .35 * (1 - n[..., None])
    for k_ in range(ridges):
        y = r.uniform(0, h); amp = r.uniform(6, 24); ph = r.uniform(0, 6.28); L_ = r.uniform(.3, .9) * w; x0 = r.uniform(-.2, .8) * w
        xs = np.linspace(x0, x0 + L_, 40); ys = y + amp * np.sin(xs / r.uniform(60, 180) + ph)
        for i in range(len(xs) - 1):
            _line(img, (xs[i], ys[i] + 4), (xs[i + 1], ys[i + 1] + 4), sh * 1.02, r.uniform(5, 11), .22)
            _line(img, (xs[i], ys[i] - 2), (xs[i + 1], ys[i + 1] - 2), base * 1.06, r.uniform(2, 4), .35)
    for k_ in range(prints):
        x, y = r.uniform(.1, .9) * w, r.uniform(0, h)
        for s_ in range(6):
            px, py = x + (s_ % 2) * 22 - 11, y + s_ * 60
            if 0 < py < h:
                pm = np.zeros((h, w), np.float32); cv2.ellipse(pm, (int(px), int(py)), (9, 18), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
                pm = cv2.GaussianBlur(pm, (0, 0), 2)[..., None]; img = img * (1 - .25 * pm) + sh * .25 * pm
    if slush is not None:
        img = img * (1 - slush[..., None]) + C3("#6a7080") * slush[..., None]
    return T(cv2.GaussianBlur(img, (0, 0), .8))

def glass(w, h, tint="#9ab0c4", alpha=.28, seed=0, frost=0.0, streaks=6, snow_base=0.0, edge=None):
    """a glass panel: a faint tint, diagonal reflection streaks, a frosted band at the bottom, snow caught along the bottom rail"""
    r = _rng(seed)
    rgb = np.broadcast_to(C3(tint), (h, w, 3)).copy() * (1 + (_fbm_tex(h, w, seed)[..., None] - .5) * .2)
    a = np.full((h, w), alpha, np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for _ in range(streaks):
        c0 = r.uniform(-.3, 1.2) * w; wd = r.uniform(.02, .09) * w
        d = np.abs((xx - c0) + (yy - h) * .55)
        s = np.clip(1 - d / wd, 0, 1) ** 1.5 * r.uniform(.12, .3)
        rgb = rgb + s[..., None] * .6; a = a + s
    if frost:
        fb = np.clip((yy / h - (1 - frost)) / .05, 0, 1); rgb = rgb * (1 - fb[..., None] * .5) + .9 * fb[..., None] * .5; a = np.maximum(a, fb * .55)
    if snow_base:
        sn = np.clip(1 - (h - yy) / (h * snow_base * (1 + .5 * np.sin(xx / 37.0 + seed))), 0, 1)
        rgb = rgb * (1 - sn[..., None]) + C3(PAL["snow"]) * sn[..., None]; a = np.maximum(a, sn)
    return T(rgb, np.clip(a, 0, 1))

def rug(w, h, base, stripe, seed=0, n=5):
    img = mottle(w, h, base, seed, .1)
    for i in range(n):
        y = int(h * (i + .5) / n); img[max(0, y - h // 40):y + h // 40] = C3(stripe) * (1 + (_fbm_tex(1, w, seed + i)[0][:, None] - .5) * .1)
    fibres(img, int(w * h / 600), seed + 1, C3(base) * 1.15, alpha=(.08, .2), ln=(4, 12))
    fibres(img, int(w * h / 600), seed + 2, C3(base) * .8, alpha=(.08, .2), ln=(4, 12))
    return T(img)

def sky_night(w, h, seed=0, top="#0e1626", low="#2a3850", glow_col="#56607a", clouds=.25):
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    img = C3(top) * (1 - yy) + C3(low) * yy
    img = np.broadcast_to(img, (h, w, 3)).copy()
    n = _fbm_tex(h, w, seed, ((3, 5, .5), (8, 14, .3), (20, 30, .2)))
    img = img * (1 + (n[..., None] - .5) * clouds) + C3(glow_col) * (yy ** 2) * .3
    return T(img)

def skyline(w, h, seed=0, col="#1c2433", lit="#e0b070", n=14, density=.25, roof_y=(.15, .6), snow=0.0):
    """far city roofs at night: blocks with a few lit windows (no signs, no letters), alpha = the roofs"""
    r = _rng(seed); rgb = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
    x = -r.uniform(0, 60)
    while x < w:
        bw = r.uniform(.06, .16) * w; top = int(r.uniform(*roof_y) * h); c = C3(col) * r.uniform(.8, 1.2)
        x0, x1 = int(max(0, x)), int(min(w, x + bw))
        rgb[top:, x0:x1] = c * (1 + (_fbm_tex(h - top, x1 - x0, int(seed + x) & 0xffff)[..., None] - .5) * .15) if x1 > x0 else 0
        a[top:, x0:x1] = 1
        if snow and x1 > x0: rgb[top:top + max(2, int(h * .012)), x0:x1] = C3(PAL["snow"]) * .7
        ww, wh = max(3, int(bw * .09)), max(4, int(h * .025))
        for yy_ in range(top + wh * 2, h - wh, wh * 2):
            for xx_ in range(x0 + ww, x1 - ww, ww * 2):
                if r.random() < density:
                    rgb[yy_:yy_ + wh, xx_:xx_ + ww] = C3(lit) * r.uniform(.6, 1.1)
        x += bw + r.uniform(0, .02) * w
    return T(rgb, a)

def solid(w, h, col, k=.1, seed=0):
    return T(mottle(w, h, col, seed, k))


# ============================================================================================================================
# LIVE SNOW: kept sheets of soft flakes, scrolled per frame (cheap), two depths
# ============================================================================================================================
def snow_sheet(seed=0, n=260, size=(2.5, 6.0), h=H, blur=1.0, alpha=(.45, .95), col=(1, 1, 1)):
    """a full-width sheet of flakes H tall that tiles vertically -> (rgb, a)"""
    r = _rng(seed); a = np.zeros((h, W), np.float32)
    for _ in range(n):
        x, y, s = r.uniform(0, W), r.uniform(0, h), r.uniform(*size)
        for dy in (-h, 0, h):
            cv2.circle(a, (int(x * 4), int((y + dy) * 4)), int(s * 4), float(r.uniform(*alpha)), -1, cv2.LINE_AA, 2)
    a = cv2.GaussianBlur(a, (0, 0), blur)
    return np.broadcast_to(np.float32(col), (h, W, 3)).copy(), np.clip(a, 0, 1)

def snow_items(name, seeds=((1, 260, (2.0, 4.5), .8), (2, 90, (4.5, 8.5), 1.6), (3, 30, (9, 15), 4.0)), col=(1, 1, 1), alpha=1.0):
    out = []
    for (sd, n, sz, bl) in seeds:
        out.append(KEEP.kept("%s_snow%d" % (name, sd), lambda sd=sd, n=n, sz=sz, bl=bl: snow_sheet(sd, n, sz, blur=bl, col=col,
                                                                                                    alpha=(.35 * alpha, .9 * alpha)), n, sz, bl, col, alpha))
    return out

def draw_snow(c, items, f, speed=(2.2, 3.6, 5.5), drift=(.4, .7, 1.1), alpha=(1, 1, 1), clip=None):
    """scroll each flake sheet down at its speed (px / frame) with a sideways sway"""
    for i, it in enumerate(items):
        img, (x0, y0) = it
        dy = (f * speed[i]) % H; dx = math.sin(f / (47.0 + 9 * i) + i) * 14 * drift[i] + f * drift[i] * .3
        dx = (dx % W)
        for ox in (-W, 0):
            for oy in (-H, 0):
                MC.put(c, it, dx + ox, dy + oy, alpha=alpha[i])


# ============================================================================================================================
# A SET = a QWorld + named cameras + light states. render(cam, tod) -> dict(back=Plane, front=Plane, Lp=light dict, an=anchors)
# ============================================================================================================================
class Set:
    CAMS = {}
    TOD = ()
    def cam(self, name, **over):
        """a named lens (a Cam); over: eye=, target=, f=, cx=, cy=, roll= replace the stored values"""
        d = dict(self.CAMS[name]); d.update(over)
        if "head" in d:
            return self.frame(d["head"], d.get("xy", (540, 700)), d.get("r", 140), d.get("yaw", 0.0), d.get("pitch", 0.0), d.get("f", 1300.0),
                              roll=d.get("roll", 0.0))
        return Cam(d["eye"], d["target"], f=d.get("f", 1300.0), cx=d.get("cx", 540.0), cy=d.get("cy", 960.0), roll=d.get("roll", 0.0))
    def build(self, tod, **opt): raise NotImplementedError
    def render(self, cam, tod, tags=("back", "front"), extra_lights=(), **opt):
        if isinstance(cam, str): cam = self.cam(cam)
        w, Lw = self.build(tod, **opt)
        for l_ in extra_lights: w.light(*l_)
        planes, zbuf, idm = w.render(cam, tags=tags)
        out = dict(planes, zbuf=zbuf, cam=cam, world=w)
        out["Lp"] = self.light_for(cam, tod, Lw)
        return out
    def light_for(self, cam, tod, Lw):
        """the light pass of the set seen through cam: glows at the projected lamps (only those in front of the lens)"""
        glows, core = [], []
        for (P, col, rad, k) in Lw.get("glows", ()):
            if cam.depth(P) < .1: continue
            x, y = cam.pt(P); rr = rad * cam.f / max(.3, cam.depth(P))
            glows.append((x, y, min(1400, rr), tuple(np.float32(D.C(col))), k))
        return dict(glow=glows, core=core, haze=list(Lw.get("haze", ())), vig=Lw.get("vig", .22), vig_col=Lw.get("vig_col", (.05, .05, .07)),
                    bloom=Lw.get("bloom", (.8, .3, (.9, .94, 1.0))), warm=Lw.get("warm", .03), sat=Lw.get("sat", .97))
    def pt(self, cam, P): return cam.pt(P)
    @staticmethod
    def frame(head_P, head_xy, r_px, yaw=0.0, pitch=0.0, f=1300.0, r_m=.16, roll=0.0):
        """a lens that puts a head of r_m metres at world head_P on screen at head_xy with radius r_px, looking along (yaw, pitch)
        (yaw 0 = +z, 90 = +x; pitch < 0 looks down). The head stays on the lens axis; the principal point moves it on screen."""
        a, b = math.radians(yaw), math.radians(pitch)
        d = np.array([math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b)])
        dist = f * r_m / r_px
        P = np.asarray(head_P, float); eye = P - d * dist
        return Cam(eye, P, f=f, cx=float(head_xy[0]), cy=float(head_xy[1]), roll=roll)
    def head_at(self, cam, P, r_m=.16):
        """screen head (x, y, r) of a ball head of radius r_m metres centred at world P"""
        x, y = cam.pt(P); return x, y, cam.rad(P, r_m)


# ============================================================================================================================
# THE BUS SHELTER (B; C renders it read-only). World: metres, y up, the street at z < 1, the shelter's back panel at z = 3.
# The bench runs along the back panel (seat top y .46, front edge z 2.5); seat places SEAT_L (Max) and SEAT_R (Theo).
# ============================================================================================================================
class Shelter(Set):
    SEAT_Y = .46
    SEAT_L = (-.42, .46, 2.72)          # Max sits here (hip point on the seat)
    SEAT_R = (.38, .46, 2.72)           # Theo sits here
    HEAD_SIT = .57                      # head centre above the seat for a seated adult (cartoon head r .16 m: hip 3.55 r under the head)
    R_M = .16                           # the cartoon head radius in metres (every set uses it: Set.frame, head_at)
    LAMP = (0.0, 2.28, 2.45)
    CAMS = dict(
        SHELTER_HIGH=dict(eye=(-.55, 2.75, .75), target=(-.36, 1.02, 2.72), f=1560.0, cy=860.0),
        PHONE_OTS=dict(eye=(-.18, 1.48, 2.55), target=(-.6, .98, 2.2), f=1300.0),
        FACE_GLOW=dict(eye=(-.62, 1.24, 1.72), target=(-.4, 1.24, 2.72), f=1450.0, cy=900.0),
        SHELTER_SIDE=dict(eye=(1.85, .95, 2.05), target=(-.2, .95, 2.72), f=1150.0, cy=900.0),
        BENCH_TWO=dict(eye=(.55, .72, 1.35), target=(-.1, 1.05, 2.72), f=1100.0, cy=960.0),
        KEY_LOW=dict(eye=(0.0, .78, 1.95), target=(0.0, .86, 2.72), f=1300.0, cy=1000.0),
        BENCH_OTS=dict(eye=(.62, 1.42, 2.95), target=(-.42, 1.16, 2.6), f=1250.0, cy=900.0),
    )
    TOD = ("night", "night_warm")
    def build(self, tod="night", snow=1.0, lamp=1.0, seed=0, phone=None):
        w = QWorld(amb=(.16, .19, .27) if tod == "night" else (.2, .19, .22))
        # ground: the pavement (under the roof: slabs, a dusting) and the snow round it; the road at the front
        w.quad((-8, 0, -6), (16, 0, 0), (0, 0, 7.0), snow_ground(1400, 700, seed + 1, prints=0,
               slush=np.clip(_fbm_tex(700, 1400, seed + 9) * 1.6 - .55, 0, .55) * np.linspace(1, .2, 700, dtype=np.float32)[:, None]), ink=0)
        w.quad((-8, 0, 1.0), (16, 0, 0), (0, 0, 9.0), snow_ground(1800, 1100, seed + 2, prints=3, ridges=24), ink=0)
        pv = tiles(1200, 300, 12, 3, "#9a9ea6", "#6a6e78", seed + 3, var=.07)
        pr, pa = pv; dust = np.clip(_fbm_tex(300, 1200, seed + 4) * 1.5 - .45, 0, 1) * .65
        pr = pr * (1 - dust[..., None]) + C3(PAL["snow"]) * dust[..., None]
        w.quad((-2.0, .003, 1.7), (4.0, 0, 0), (0, 0, 1.4), (pr, pa))
        # the curb between the pavement and the road
        w.box((-8, 0, .86), (8, .14, 1.0), dict(top=snow_ground(1600, 40, seed + 5, ridges=2), front=solid(1600, 40, "#7a8088", .12, seed + 6)), ink=2.0)
        # the shelter: back panel (glass in a steel frame), left side panel, roof (glass with snow), four posts
        steel, steel_d = "#5a6470", "#3e4652"
        gb = glass(900, 600, tint="#7e93a8", alpha=.26, seed=seed + 7, frost=.16, snow_base=.05 * snow)
        w.quad((-1.8, 2.25, 3.0), (3.6, 0, 0), (0, -2.1, 0), gb, glass=True, ink=0, shade=True)
        gs = glass(360, 600, tint="#7e93a8", alpha=.3, seed=seed + 8, frost=.16, snow_base=.06 * snow)
        w.quad((-1.8, 2.25, 1.75), (0, 0, 1.25), (0, -2.1, 0), gs, glass=True, ink=0, shade=True)
        for (x, z) in ((-1.84, 1.71), (1.76, 2.96), (-1.84, 2.96), (1.76, 1.71)):
            w.box((x, 0, z), (x + .08, 2.42, z + .08), metal(40, 600, steel, seed + int(abs(x) * 10)), ink=2.5)
        for y_ in (.15, 2.25):            # rails top and bottom of the back panel
            w.box((-1.8, y_ - .04, 2.98), (1.8, y_ + .04, 3.04), metal(900, 20, steel_d, seed + 11, vertical=False), ink=2.0)
        w.box((-1.84, 1.18, 1.75), (-1.78, 1.22, 3.0), metal(300, 10, steel_d, seed + 12, vertical=False), ink=1.5)
        rf = glass(900, 400, tint="#6a7e92", alpha=.45, seed=seed + 13, streaks=3)
        rr, ra = rf; sn = np.clip(_fbm_tex(400, 900, seed + 14) * 1.8 - .5, 0, 1) * snow
        rr = rr * (1 - sn[..., None]) + C3(PAL["snow"]) * sn[..., None]; ra = np.maximum(ra, sn * .95)
        w.quad((-1.9, 2.44, 1.6), (3.8, 0, 0), (0, .1, 1.55), (rr, ra), glass=True, ink=0, shade=True)
        w.box((-1.9, 2.4, 1.58), (1.9, 2.48, 1.66), dict(front=metal(900, 20, steel, seed + 15, vertical=False),
                                                       top=snow_ground(900, 20, seed + 16, ridges=1)), ink=2.5)
        # the bench: three wooden slats on two steel legs, snow on the far end
        for i, (z0, y0) in enumerate(((2.5, .44), (2.64, .44), (2.78, .44))):
            w.box((-1.3, y0, z0), (1.3, y0 + .035, z0 + .12), dict(top=planks(900, 50, 1, "#8a6a4a", seed + 20 + i), front=solid(900, 20, "#5a4230", .1, seed + 23)), ink=2.0)
        w.box((-1.3, .62, 2.92), (1.3, .74, 2.96), dict(front=planks(900, 50, 1, "#8a6a4a", seed + 24)), ink=2.0)
        w.box((-1.3, .78, 2.92), (1.3, .9, 2.96), dict(front=planks(900, 50, 1, "#8a6a4a", seed + 25)), ink=2.0)
        for x in (-1.15, 1.1):
            w.box((x, 0, 2.52), (x + .05, .44, 2.9), dict(front=metal(20, 200, steel_d, seed + 26), left=metal(100, 200, steel_d, seed + 27),
                                                         right=metal(100, 200, steel_d, seed + 28)), ink=2.0)
        # beyond the shelter: a snowy hedge, a railing, far blocks with a few lit windows, the night sky
        hg = mottle(1600, 200, "#22342c", seed + 30, .25)
        hsn = np.clip(1 - np.linspace(0, 1, 200, dtype=np.float32)[:, None] * 3.5 + (_fbm_tex(200, 1600, seed + 31) - .5), 0, 1)
        hg = hg * (1 - hsn[..., None]) + C3(PAL["snow"]) * .85 * hsn[..., None]
        w.quad((-9, 1.1, 5.2), (18, 0, 0), (0, -1.1, 0), T(hg), ink=0)
        w.quad((-9, 1.1, 5.2), (18, 0, 0), (0, 0, .6), snow_ground(1600, 100, seed + 32, ridges=3), ink=0)
        w.quad((-40, 22, 34), (80, 0, 0), (0, -22, 0), skyline(1800, 500, seed + 33, n=18, density=.18, roof_y=(.05, .5), snow=.6), shade=False, gain=1.0)
        w.quad((-80, 60, 60), (160, 0, 0), (0, -60, 0), sky_night(800, 400, seed + 34), shade=False)
        # far street lamps (cold) along the road side: posts, heads
        for x in (-6.5, 7.0):
            w.box((x, 0, 6.2), (x + .1, 4.2, 6.3), metal(20, 400, steel_d, seed + 40), ink=1.5)
            w.box((x - .3, 4.15, 6.2), (x + .4, 4.3, 6.35), dict(bottom=solid(40, 20, "#f2f6ff", .02), front=solid(40, 10, steel_d, .05)), shade=False, ink=1.0)
        lc = "#c8d8f0"
        w.box((2.2, 0, 5.7), (2.28, 3.7, 5.78), metal(20, 400, steel_d, seed + 41), ink=1.5)          # a lamp post behind the shelter
        w.box((1.95, 3.66, 5.68), (2.5, 3.78, 5.82), dict(bottom=solid(40, 20, "#f2f6ff", .02), front=solid(40, 10, steel_d, .05)), shade=False, ink=1.0)
        w.light((2.22, 3.6, 5.74), lc, 2.2, 2.5)
        if lamp: w.light(self.LAMP, lc, 2.6 * lamp, 1.0)
        w.light((-6.4, 4.1, 6.25), lc, 3.0, 3.0); w.light((7.1, 4.1, 6.25), lc, 3.0, 3.0)
        w.light((0, 30, -20), "#5a6a90", .25, 200.0)          # the night sky's fill
        if phone is not None: w.light(phone[0], phone[1], phone[2], phone[3])
        if lamp:   # the lamp housing under the roof: a bright bar
            w.box((-.5, 2.36, 2.38), (.5, 2.4, 2.52), dict(bottom=solid(200, 30, "#f4f8ff", .02)), shade=False, ink=1.5)
        Lw = dict(glows=[(self.LAMP, lc, .5, .45 * lamp), ((2.22, 3.62, 5.74), lc, .9, .45), ((-6.4, 4.1, 6.25), lc, 1.2, .35), ((7.1, 4.1, 6.25), lc, 1.2, .35)],
                  haze=[(0, 900, "#5a6890", .06)], vig=.26, vig_col=(.03, .035, .05), bloom=(.78, .3, (.86, .92, 1.0)))
        return w, Lw


# ============================================================================================================================
# more world helpers: oriented boxes, walls with openings, depth of field
# ============================================================================================================================
def obox(w, C, ax, ay, az, texs, tag="back", ink=2.0, faces=("top", "front", "left", "right", "back", "bottom"), **kw):
    """an oriented box: centre C, half-axis vectors ax (right), ay (up), az (depth, away from the front face)"""
    C, ax, ay, az = (np.asarray(v, float) for v in (C, ax, ay, az))
    F = dict(top=(C - ax + ay - az, 2 * ax, 2 * az), bottom=(C - ax - ay - az, 2 * ax, 2 * az),
             front=(C - ax + ay - az, 2 * ax, -2 * ay), back=(C - ax + ay + az, 2 * ax, -2 * ay),
             left=(C - ax + ay + az, -2 * az, -2 * ay), right=(C + ax + ay - az, 2 * az, -2 * ay))
    for f_ in faces:
        t_ = texs.get(f_) if isinstance(texs, dict) else texs
        if t_ is None: continue
        w.quad(F[f_][0], F[f_][1], F[f_][2], t_, tag=tag, ink=ink, **kw)

def wall_z(w, z, x0, x1, y0, y1, tex_fn, holes=(), tag="back", ink=0.0, seed=0, flip=False):
    """a wall on the plane z = const from x0..x1, y0..y1 with rectangular openings [(hx0, hx1, hy0, hy1)]; tex_fn(w_px, h_px, seed) per piece
    (pieces share one texture scale: 300 px a metre)"""
    xs = sorted(set([x0, x1] + [v for h_ in holes for v in h_[:2]]))
    for i in range(len(xs) - 1):
        a, b = xs[i], xs[i + 1]
        ys = [y0, y1] + [v for h_ in holes if h_[0] <= a and h_[1] >= b for v in h_[2:]]
        ys = sorted(set(ys))
        for j in range(len(ys) - 1):
            c_, d_ = ys[j], ys[j + 1]
            if any(h_[0] <= a and h_[1] >= b and h_[2] <= c_ and h_[3] >= d_ for h_ in holes): continue
            tx = tex_fn(max(8, int((b - a) * 300)), max(8, int((d_ - c_) * 300)), seed + i * 13 + j)
            w.quad((a, d_, z), (b - a, 0, 0), (0, c_ - d_, 0), tx, tag=tag, ink=ink)

def wall_x(w, x, z0, z1, y0, y1, tex_fn, holes=(), tag="back", ink=0.0, seed=0):
    """a wall on the plane x = const from z0..z1 with openings [(hz0, hz1, hy0, hy1)]"""
    zs = sorted(set([z0, z1] + [v for h_ in holes for v in h_[:2]]))
    for i in range(len(zs) - 1):
        a, b = zs[i], zs[i + 1]
        ys = sorted(set([y0, y1] + [v for h_ in holes if h_[0] <= a and h_[1] >= b for v in h_[2:]]))
        for j in range(len(ys) - 1):
            c_, d_ = ys[j], ys[j + 1]
            if any(h_[0] <= a and h_[1] >= b and h_[2] <= c_ and h_[3] >= d_ for h_ in holes): continue
            tx = tex_fn(max(8, int((b - a) * 300)), max(8, int((d_ - c_) * 300)), seed + i * 13 + j)
            w.quad((x, d_, a), (0, 0, b - a), (0, c_ - d_, 0), tx, tag=tag, ink=ink)

def dof(pl, zbuf, zf, k=1.0, smax=14.0, levels=(0, 2, 4, 7, 10, 14)):
    """depth of field on a painted plane: the blur grows with |1/z - 1/zf| (focus at zf metres); premultiplied, so edges stay clean"""
    with np.errstate(divide="ignore", invalid="ignore"):
        coc = np.abs(1.0 / np.maximum(zbuf, .05) - 1.0 / zf) * zf * 6.0 * k
    coc = np.where(np.isfinite(zbuf), coc, 3.0 * k)
    coc = cv2.GaussianBlur(np.clip(coc, 0, smax).astype(np.float32), (0, 0), 6)
    lv = [l for l in levels if l <= smax + 1e-6]
    rgb = np.zeros_like(pl.rgb); a = np.zeros_like(pl.a); wsum = np.zeros_like(pl.a)
    for i, s in enumerate(lv):
        lo = lv[i - 1] if i else -1e9; hi = lv[i + 1] if i + 1 < len(lv) else 1e9
        wt = np.where(coc < s, np.clip((coc - lo) / max(1e-3, s - lo), 0, 1) if i else 1.0, np.clip((hi - coc) / max(1e-3, hi - s), 0, 1))
        if wt.max() <= 0: continue
        r_ = cv2.GaussianBlur(pl.rgb, (0, 0), s) if s else pl.rgb; a_ = cv2.GaussianBlur(pl.a, (0, 0), s) if s else pl.a
        rgb += r_ * wt[..., None]; a += a_ * wt; wsum += wt
    wsum = np.maximum(wsum, 1e-6); pl.rgb = rgb / wsum[..., None]; pl.a = a / wsum
    return pl

def cardboard(w, h, seed=0, tape=True, base="#b88a58"):
    img = mottle(w, h, base, seed, .12); r = _rng(seed)
    for _ in range(int(h / 6)):          # the flute ribs, faint
        y = r.uniform(0, h); _line(img, (0, y), (w, y + r.uniform(-2, 2)), C3(base) * r.uniform(.9, 1.06), 1.5, .25)
    if tape:
        y0, y1 = int(h * .44), int(h * .56)
        img[:, int(w * .46):int(w * .54)] = img[:, int(w * .46):int(w * .54)] * .55 + C3("#d8c8a0") * .5
    return T(img)

def fabric(w, h, base, seed=0, k=.1, weave=6, alpha=.12):
    img = mottle(w, h, base, seed, k)
    for x in range(0, w, weave): _line(img, (x, 0), (x, h), C3(base) * .86, 1, alpha)
    for y in range(0, h, weave): _line(img, (0, y), (w, y), C3(base) * 1.08, 1, alpha)
    return T(cv2.GaussianBlur(img, (0, 0), .7))

def glow_tex(w, h, col, edge="#000000", soft=.25, k=1.0):
    """an emissive panel: bright centre falling off to its edges (a light box, a screen, a strip light)"""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.minimum(np.minimum(xx, w - xx) / (w * soft + 1e-6), np.minimum(yy, h - yy) / (h * soft + 1e-6))
    g = np.clip(d, 0, 1) ** .7 * k
    return T(C3(edge) * (1 - g[..., None]) + C3(col) * g[..., None])

def framed_art(w, h, seed=0, cols=("#c8784a", "#4a6a8a", "#e8d0a0"), frame="#3a2a20"):
    """a wall picture: abstract soft shapes (no text), a thin frame"""
    r = _rng(seed); img = mottle(w, h, cols[2], seed, .1)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for c_ in cols[:2]:
        cx, cy, rr = r.uniform(.2, .8) * w, r.uniform(.2, .8) * h, r.uniform(.15, .35) * min(w, h)
        m = np.clip((rr - np.hypot(xx - cx, yy - cy)) / 3, 0, 1)[..., None]
        img = img * (1 - m) + C3(c_) * m
    fw = max(3, int(min(w, h) * .06)); img[:fw] = img[-fw:] = C3(frame); img[:, :fw] = img[:, -fw:] = C3(frame)
    return T(img)


def sky_grad(w, h, stops, seed=0, clouds=.2, cells=((3, 5, .5), (8, 14, .3), (20, 30, .2))):
    t = np.linspace(0, 1, h, dtype=np.float32)
    img = D.ramp(np.broadcast_to(t[:, None], (h, w)).copy(), stops)
    n = _fbm_tex(h, w, seed, cells)
    return T(img * (1 + (n[..., None] - .5) * clouds))

def leaves(w, h, base="#3f6a3a", seed=0, n=26, pot=None):
    """a potted plant seen flat (alpha = the plant): leaf blobs with one shade, a light edge, an ink rim"""
    r = _rng(seed); rgb = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
    ph = int(h * .3) if pot else 0
    for i in range(n):
        ang = r.uniform(-2.6, -.5); L_ = r.uniform(.25, .5) * h
        cx, cy = w / 2 + math.cos(ang) * L_ * .7, (h - ph) + math.sin(ang) * L_
        m = np.zeros((h, w), np.float32)
        cv2.ellipse(m, (int(cx * 4), int(cy * 4)), (int(w * .09 * 4), int(h * .045 * 4)), math.degrees(ang), 0, 360, 1.0, -1, cv2.LINE_AA, 2)
        col = C3(base) * r.uniform(.75, 1.2)
        e = cv2.dilate(m, np.ones((3, 3), np.uint8)) - m
        rgb = rgb * (1 - m[..., None]) + col * m[..., None]; rgb = rgb * (1 - e[..., None]) + C3(INK if not isinstance(INK, tuple) else "#33262b") * e[..., None]
        a = np.maximum(a, np.maximum(m, e))
    if pot:
        y0 = h - ph; m = np.zeros((h, w), np.float32)
        cv2.fillPoly(m, [np.int32([[w * .3, y0], [w * .7, y0], [w * .64, h - 2], [w * .36, h - 2]])], 1.0, cv2.LINE_AA)
        rgb = rgb * (1 - m[..., None]) + C3(pot) * m[..., None] * (1 + (_fbm_tex(h, w, seed)[..., None] - .5) * .2); a = np.maximum(a, m)
    return T(rgb, a)


# ============================================================================================================================
# THE OFFICE (B): an open-plan floor, a full-height window wall at x = 2 over city roofs. Cams WINDOW_SNOW (12), SUIT_DESK (19).
# ============================================================================================================================
class Office(Set):
    MAX_HEAD = (1.2, 1.58, 3.15)        # Max standing in profile facing the window (+x)
    SUIT_HEAD = (.45, 1.22, 5.45)       # SUIT seated at his desk facing the lens (-x)
    CAMS = dict(
        WINDOW_SNOW=dict(eye=(.82, 1.52, 1.95), target=(1.35, 1.42, 3.4), f=1450.0, cy=820.0),
        SUIT_DESK=dict(eye=(-.85, 1.28, 5.25), target=(1.6, 1.12, 5.6), f=1400.0, cy=880.0),
    )
    TOD = ("dusk_warm", "dusk_blue", "night")
    def build(self, tod="dusk_warm", seed=0, snow=1.0):
        night = tod == "night"; warm = tod == "dusk_warm"
        w = QWorld(amb=(.3, .28, .3) if warm else ((.24, .27, .34) if not night else (.12, .14, .2)))
        w.quad((-3, 0, 0), (5, 0, 0), (0, 0, 9), rug(900, 1600, "#5a6070", "#525868", seed + 1, n=0))        # carpet
        w.quad((-3, 3.0, 0), (5, 0, 0), (0, 0, 9), tiles(1000, 1800, 8, 14, "#c8ccd0", "#9a9ea6", seed + 2, var=.03), shade=True)
        for i in range(3):                                   # ceiling light panels (lit on the warm and night states)
            z = 1.5 + i * 2.6
            w.quad((-1.4, 2.99, z), (1.6, 0, 0), (0, 0, .7), glow_tex(200, 90, "#fff6e6" if not night else "#e8f0ff", "#c8c4c0", k=1.0 if (warm or night) else .45), shade=False, ink=1.0)
        wall_z(w, 9.0, -3, 2, 0, 3, lambda a, b, s: plaster(a, b, "#b8b4ae", s), seed=seed + 3)
        wall_x(w, -3.0, 0, 9, 0, 3, lambda a, b, s: plaster(a, b, "#aeb2b4", s), seed=seed + 4)
        w.quad((-2.0, 2.2, 8.98), (1.2, 0, 0), (0, -.8, 0), framed_art(360, 240, seed + 5))
        w.quad((-.4, 2.1, 8.98), (.8, 0, 0), (0, -1.0, 0), framed_art(240, 300, seed + 6, cols=("#4a8a7a", "#d8a040", "#ecdcc0")))
        # the window wall: mullions every 1.2 m, a low sill, glass, the city below at dusk
        for z in np.arange(0, 9.01, 1.2):
            w.box((1.96, 0, z - .04), (2.04, 3.0, z + .04), metal(20, 600, "#4a5058", seed + int(z * 10)), ink=2.0)
        w.box((1.9, 0, 0), (2.04, .32, 9), dict(top=solid(1600, 30, "#6a7078", .08), left=solid(1600, 60, "#5a6068", .1)), ink=2.0)
        w.box((1.96, 2.86, 0), (2.04, 3.0, 9), metal(1600, 20, "#4a5058", seed + 7, vertical=False), ink=1.5)
        w.quad((2.0, 2.86, 0), (0, 0, 9), (0, -2.54, 0), glass(1600, 500, tint="#9ab0c8", alpha=.1, seed=seed + 8, streaks=5), glass=True, ink=0)
        stops = ([(0, "#3a4a78"), (.45, "#a87a90"), (.75, "#f0a870"), (1, "#f8d0a0")] if warm else
                 [(0, "#2a3450"), (.5, "#5a6a88"), (.85, "#8a96aa"), (1, "#a0a8b8")] if not night else
                 [(0, "#0c121e"), (.6, "#1c2638"), (1, "#2a3448")])
        w.quad((70, 90, -300), (0, 0, 700), (0, -120, 0), sky_grad(1400, 400, stops, seed + 9, .16), shade=False)
        w.quad((-300, 90, 300), (400, 0, 0), (0, -120, 0), sky_grad(1000, 400, stops, seed + 19, .16), shade=False)
        for (xd, sd, rng_, dens) in ((40, 10, (.0, .45), .1), (22, 11, (.15, .6), .14), (12, 12, (.3, .75), .18)):
            lit_c = "#f0c080" if not warm else "#ffd8a0"
            w.quad((xd, 8 - xd * .35, -xd * 1.2), (0, 0, 9 + xd * 2.4), (0, -(8 + xd * .2), 0),
                   skyline(1400, 400, seed + sd, density=dens * (1.6 if night else 1.0), roof_y=rng_, col="#2a3040" if not night else "#141a26",
                           lit=lit_c, snow=.5 * snow), shade=False, gain=1.0 if night else (1.25 if warm else 1.0))
        # desks: Max's (the foreground desk front in the band), the far ones, SUIT's desk and the monitor desk at the window
        wood = "#7a5c44"
        for (x0, z0, x1, z1) in ((.15, 2.05, 1.75, 2.6), (-2.6, 6.0, -1.0, 6.8), (-2.6, 3.4, -1.2, 4.2)):
            w.box((x0, .72, z0), (x1, .76, z1), dict(top=planks(500, 200, 1, wood, seed + int(x0 * 7 + z0)), front=solid(400, 20, "#4a3626", .1)), ink=2.5)
            w.box((x0 + .02, 0, z0 + .04), (x1 - .02, .72, z0 + .08), dict(front=solid(400, 200, "#5a5e66", .12, seed + 11)), ink=2.0)
        w.box((-.45, .72, 5.0), (.05, .76, 5.9), dict(top=planks(200, 300, 1, wood, seed + 12), left=solid(300, 20, "#4a3626", .1)), ink=2.5)
        w.box((-.43, 0, 5.02), (-.39, .72, 5.88), dict(left=solid(300, 200, "#4a4e56", .12, seed + 13)), ink=2.0)
        w.box((1.35, .72, 4.7), (1.9, .76, 6.3), dict(top=planks(200, 500, 1, wood, seed + 14), left=solid(500, 20, "#4a3626", .1)), ink=2.0)
        for zc in (5.05, 5.75):                               # two monitors on the window desk, blank glows toward SUIT
            w.box((1.55, .82, zc - .3), (1.6, 1.18, zc + .3), dict(left=glow_tex(200, 120, "#a8d0ff" if night else "#c8d8e8", "#2a3240", soft=.15, k=.9)), shade=False, ink=2.0)
            w.box((1.6, .76, zc - .05), (1.66, .84, zc + .05), solid(20, 20, "#2a2e34"), ink=1.0)
        w.quad((-2.3, .76, 3.55), (.5, 0, 0), (0, .6, 0), leaves(200, 240, seed=seed + 15, pot="#c8b8a0"), ink=0)
        if warm: w.light((70, 8, 3), "#ffb070", 1.3, 80.0)
        else: w.light((70, 8, 3), "#8a9ab8", .9 if not night else .3, 80.0)
        for i in range(3):
            w.light((-.6, 2.8, 1.85 + i * 2.6), "#fff0d8" if not night else "#e0e8ff", (.8 if warm else .35) if not night else .7, 2.2)
        if night:
            w.light((1.5, 1.0, 5.4), "#a8d0ff", 1.2, .9)        # the monitors' cool fill on SUIT
        glows = [((40, 4, 3.5), "#f0a070" if warm else "#8a9ab8", 25.0, .25 if warm else .12)]
        Lw = dict(glows=glows, haze=[(0, 1100, "#f0c0a0" if warm else "#8a96b0", .05)], vig=.22, vig_col=(.04, .04, .06),
                  bloom=(.78, .3, (1, .86, .7) if warm else (.86, .92, 1.0)))
        return w, Lw


class OfficeDoor(Set):
    """the office building's glass front door at street level in the snow (13): the facade at z = 5, the warm lobby behind it, the
    right door leaf swings on a hinge at x = .9 (open 0..1)"""
    MAX_HEAD = (-.08, 1.6, 2.55)
    CAMS = dict(DOOR_OUT=dict(eye=(.25, .78, .9), target=(0.0, 1.55, 4.0), f=1350.0, cy=980.0))
    TOD = ("lobby_on", "lobby_off")
    def build(self, tod="lobby_on", door=1.0, seed=0, snow=1.0):
        on = tod == "lobby_on"
        w = QWorld(amb=(.2, .23, .3))
        w.quad((-8, 0, -4), (16, 0, 0), (0, 0, 9.0), snow_ground(1600, 900, seed + 1, prints=4, ridges=20))
        w.quad((-8, 0, 5.0), (16, 0, 0), (0, 0, -.9), tiles(1600, 90, 16, 1, "#8a8e96", "#5a5e66", seed + 2), ink=0)
        stone = lambda a, b, s: tiles(a, b, max(1, a // 360), max(1, b // 240), "#8e8a84", "#6a6660", s, var=.06)
        wall_z(w, 5.0, -8, 8, 0, 6, stone, holes=[(-2.4, 2.4, .1, 2.6)], seed=seed + 3)
        w.box((-2.5, 2.6, 4.9), (2.5, 2.9, 5.1), dict(front=metal(900, 60, "#3e444c", seed + 4, vertical=False), bottom=solid(900, 30, "#2e3238")), ink=2.5)
        w.box((-2.5, 2.88, 4.6), (2.5, 2.96, 5.1), dict(top=snow_ground(900, 40, seed + 5, ridges=2), front=solid(900, 15, "#3e444c")), ink=2.0)
        for x in (-2.44, -.95, .9, 2.38):
            w.box((x - .03, .1, 4.96), (x + .05, 2.6, 5.04), metal(20, 500, "#3e444c", seed + 6), ink=2.0)
        lob = "#f6d2a0" if on else "#5a6070"
        # the lobby: warm walls, a pale stone floor, a reception desk (plain), ceiling lights
        w.quad((-4, 0, 5.0), (8, 0, 0), (0, 0, 6), tiles(1200, 900, 8, 6, "#c8b8a0" if on else "#6a6a70", "#a89880" if on else "#55565c", seed + 7, sheen=.15 if on else 0))
        wall_z(w, 11.0, -4, 4, 0, 3.4, lambda a, b, s: plaster(a, b, "#d8b890" if on else "#5c626c", s), seed=seed + 8)
        wall_x(w, -4.0, 5, 11, 0, 3.4, lambda a, b, s: plaster(a, b, "#c8a880" if on else "#565c66", s), seed=seed + 9)
        wall_x(w, 4.0, 5, 11, 0, 3.4, lambda a, b, s: plaster(a, b, "#c8a880" if on else "#565c66", s), seed=seed + 10)
        w.quad((-4, 3.4, 5), (8, 0, 0), (0, 0, 6), solid(800, 600, "#e8d8c0" if on else "#4a5058", .06))
        w.box((-1.4, 0, 8.6), (1.6, 1.05, 9.3), dict(top=solid(600, 140, "#e8e0d4" if on else "#6a6c72", .05), front=planks(600, 210, 4, "#8a6a4a" if on else "#4a4440", seed + 11)), ink=2.5)
        for (x, z) in ((-1.8, 6.5), (1.8, 6.5), (0, 9.8)):
            w.quad((x - .35, 3.39, z - .35), (.7, 0, 0), (0, 0, .7), glow_tex(100, 100, "#fff4dc" if on else "#5a6068", "#d8c8a8" if on else "#4a5058"), shade=False)
        w.quad((-3.2, 1.0, 10.98), (.6, 0, 0), (0, .9, 0), leaves(200, 300, seed=seed + 12, pot="#a87850"))
        # glazing either side (fixed) and the two door leaves; the right leaf swings out on its hinge at x = .9
        for (x0, x1) in ((-2.4, -.95), (.9, 2.38)):
            pass
        gl = lambda s_: glass(400, 700, tint="#a0b4c8", alpha=.16, seed=seed + s_, streaks=4, snow_base=.05 * snow)
        w.quad((-2.4, 2.6, 5.0), (1.45, 0, 0), (0, -2.5, 0), gl(13), glass=True)
        w.quad((-.95, 2.6, 5.0), (.93, 0, 0), (0, -2.5, 0), gl(14), glass=True)
        ang = math.radians(78 * door)
        dU = np.array([-.92 * math.cos(ang), 0, -.92 * math.sin(ang)])
        w.quad((.9, 2.55, 5.0), dU, (0, -2.45, 0), gl(15), glass=True)
        hx0 = np.array([.9, 2.55, 5.0])
        for yy_ in (2.55, .12):          # the leaf's frame rails and stile
            w.quad(hx0 * [1, 0, 1] + [0, yy_, 0], dU, (0, -.06, 0), metal(200, 20, "#3e444c", seed + 16, vertical=False), ink=2.0)
        w.quad(hx0 + dU, (0, 0, 0.0001) + np.array([0, 0, .0]) + (dU / np.linalg.norm(dU)) * -.06, (0, -2.45, 0), metal(20, 500, "#3e444c", seed + 17), ink=2.0)
        w.quad(hx0 + dU * .45 + [0, -1.05, 0], dU * .1, (0, -.5, 0), metal(40, 200, "#b8bcc0", seed + 18), ink=1.5)      # the push bar
        if on:
            w.light((0, 3.0, 8.0), "#ffd8a0", 2.6, 3.0); w.light((0, 2.0, 5.6), "#ffc880", 1.4, 1.6)
        w.light((-5, 5.5, 1.0), "#8a9ab8", 1.2, 6.0); w.light((0, 30, -30), "#6a7a9a", .35, 200)
        glows = [((0, 2.6, 7.5), "#ffd09a", 3.0, .5)] if on else []
        Lw = dict(glows=glows, haze=[(0, 900, "#8a96b0", .07)], vig=.24, vig_col=(.03, .035, .05), bloom=(.78, .3, (1, .86, .7) if on else (.86, .92, 1)))
        return w, Lw


# ============================================================================================================================
# THE STAIRWELL (10): a narrow stair rising along +z between two plastered walls, a warm landing light at the top
# ============================================================================================================================
class Stairwell(Set):
    STEP_H, STEP_D = .18, .27
    MAX_HEAD = (0.0, 1.62, 1.05)       # Max at the foot, the sofa end on his shoulder
    CAMS = dict(STAIRS_LOW=dict(head=(0.0, 1.62, 1.05), xy=(520, 760), r=145, yaw=8, pitch=22, f=1150.0))
    TOD = ("warm",)
    def build(self, tod="warm", seed=0, n=13):
        """n: the number of steps to the landing (shot 10 uses a short flight of 8 so the landing, and BOBA on it, are in the frame)"""
        w = QWorld(amb=(.36, .3, .28))
        x0, x1 = -.62, .62
        w.quad((-1, 0, -2), (2, 0, 0), (0, 0, 3.0), tiles(400, 600, 3, 4, "#8a7a6a", "#6a5a4a", seed + 1))
        for i in range(n):          # each step: a tread (wood) and a riser (painted)
            z0 = 1.0 + i * self.STEP_D; y0 = i * self.STEP_H
            w.quad((x0, y0 + self.STEP_H, z0), (x1 - x0, 0, 0), (0, -self.STEP_H, 0), solid(300, 50, "#d8c8b0", .06, seed + i), ink=2.0)
            w.quad((x0, y0 + self.STEP_H, z0), (x1 - x0, 0, 0), (0, 0, self.STEP_D), planks(300, 80, 1, "#8a5e3c", seed + 20 + i), ink=2.0, edges=(0,))
        top = n * self.STEP_H; zt = 1.0 + n * self.STEP_D
        w.quad((x0 - .5, top, zt), (x1 - x0 + 1.0, 0, 0), (0, 0, 2.0), planks(400, 300, 4, "#8a5e3c", seed + 40))      # the landing
        wall = lambda a, b, s_: plaster(a, b, PAL["stair_wall"], s_, k=.14)
        wall_x(w, x0, -2, zt + 2, 0, top + 3.0, wall, seed=seed + 50)
        wall_x(w, x1, -2, zt + 2, 0, top + 3.0, wall, seed=seed + 60, holes=[(zt - .2, zt + 1.4, top, top + 2.1)])
        wall_z(w, zt + 2.0, x0 - .6, x1 + .6, top, top + 3.0, lambda a, b, s_: plaster(a, b, "#d8b890", s_), seed=seed + 70)
        w.quad((x0, top + 3.0, -2), (x1 - x0, 0, 0), (0, 0, zt + 4), solid(200, 800, "#c8b8a0", .08, seed + 80))
        # a wooden handrail on the left wall, rising with the stair, and a skirting string
        for (y_, col) in ((.9, "#6a4428"),):
            P0 = np.array([x0 + .04, y_ + .0, 1.0]); P1 = np.array([x0 + .04, y_ + top, zt])
            w.quad(P0, P1 - P0, (0, -.05, 0), planks(600, 20, 1, col, seed + 90), ink=2.0)
        for i in range(n):
            z0 = 1.0 + i * self.STEP_D; y0 = i * self.STEP_H
            w.quad((x0 + .002, y0 + self.STEP_H + .12, z0), (0, 0, self.STEP_D), (0, -.12, 0), solid(60, 30, "#b8a088", .05), ink=0)
        # the landing: a doorway glow at the top right, a framed picture, the pendant light
        w.quad((x1 - .001, top + 2.1, zt - .2), (0, 0, 1.6), (0, -2.1, 0), glow_tex(300, 400, "#ffe0b0", "#c89a6a", soft=.3, k=.85), shade=False)
        w.quad((x0 + .002, top + 1.9, zt - 1.6), (0, 0, .7), (0, -.5, 0), framed_art(210, 150, seed + 95, cols=("#c86a4a", "#e8b060", "#f0e0c8")))
        w.box((-.12, top + 2.55, zt + .4), (.12, top + 2.7, zt + .64), dict(bottom=solid(40, 40, "#fff0d0", .02), front=solid(40, 20, "#d8b070")), shade=False, ink=1.5)
        w.light((0, top + 2.5, zt + .5), "#ffcf90", 3.2, 2.4); w.light((x1, top + 1.2, zt + .6), "#ffd8a0", 1.6, 1.6)
        w.light((0, 2.2, .4), "#ffd8b0", .5, 1.5)
        Lw = dict(glows=[((0, top + 2.5, zt + .5), "#ffd090", .9, .5), ((x1, top + 1.1, zt + .6), "#ffe0b0", 1.6, .3)],
                  haze=[(0, 800, "#ffe0b8", .08)], vig=.22, vig_col=(.06, .04, .04), bloom=(.76, .35, (1, .86, .66)), warm=.06)
        return w, Lw


# ============================================================================================================================
# GAMER'S FLAT (11, 20): a dim kitchen with the open fridge (KITCHEN_1AM) and her violet-lit room (GAMER_ROOM)
# ============================================================================================================================
class GamerFlat(Set):
    KITCHEN_MAX = (-.35, .78, 1.55)     # heads of the two sitting on the kitchen floor against the cupboards (z 2 = cupboard fronts)
    KITCHEN_GAMER = (.42, .74, 1.5)
    ROOM_GAMER = (0.0, .86, 2.4)        # GAMER cross-legged on the rug
    CAMS = dict(KITCHEN_1AM=dict(head=(0.0, .76, 1.55), xy=(540, 700), r=128, yaw=0, pitch=-48, f=1000.0),
                GAMER_ROOM=dict(head=(0.0, .86, 2.4), xy=(500, 660), r=140, yaw=-10, pitch=-40, f=1150.0))
    TOD = ("fridge", "rgb")
    def build(self, tod="fridge", seed=0, phone=0.0):
        if tod == "fridge": return self._kitchen(seed)
        return self._room(seed, phone)
    def _kitchen(self, seed):
        w = QWorld(amb=(.12, .13, .18))
        w.quad((-3, 0, -2), (6, 0, 0), (0, 0, 4.2), tiles(1200, 840, 10, 7, "#b8b0a4", "#7a726a", seed + 1, sheen=.0))
        # cupboards along z = 2 (doors with a groove and a small handle), a worktop, upper cupboards, the tiled wall
        for i in range(-4, 4):
            x = i * .6
            if i in (1, 2): continue                       # the fridge stands here
            w.box((x, .1, 2.0), (x + .6, .88, 2.6), dict(front=planks(180, 240, 1, "#c8c0b4", seed + 10 + i, vertical=True)), ink=2.0)
            w.box((x + .26, .72, 1.985), (x + .34, .74, 2.0), solid(10, 10, "#8a8a90"), ink=1.0)
        w.box((-2.4, .88, 1.96), (2.4, .92, 2.6), dict(top=solid(900, 120, "#6a6058", .1, seed + 20), front=solid(900, 10, "#4a4038")), ink=2.0)
        w.box((-2.4, 0, 2.0), (2.4, .1, 2.04), solid(900, 20, "#3a3430"), ink=1.5)
        wall_z(w, 2.6, -3, 3, .92, 2.6, lambda a, b, s: tiles(a, b, max(1, a // 45), max(1, b // 45), "#b8c0bc", "#8a9290", s, var=.05), seed=seed + 30)
        for i in range(-4, 4):
            x = i * .6
            if i in (1, 2): continue
            w.box((x, 1.5, 2.25), (x + .6, 2.3, 2.6), dict(front=planks(180, 240, 1, "#c8c0b4", seed + 40 + i, vertical=True), bottom=solid(60, 30, "#8a8478")), ink=2.0)
        # the fridge, door open toward -x: a lit interior box with shelves, a door with shelves
        fx0, fx1 = .6, 1.2
        w.box((fx0, 0, 2.0), (fx1, 1.85, 2.65), dict(top=solid(60, 60, "#d8d8dc"), left=solid(200, 600, "#e8e8ec", .04), right=solid(200, 600, "#e8e8ec", .04)), ink=2.5)
        w.quad((fx0 + .04, 1.8, 2.62), (fx1 - fx0 - .08, 0, 0), (0, -1.72, 0), glow_tex(200, 500, PAL["fridge_light"], "#c8b898", soft=.25, k=1.0), shade=False)
        for y_ in (.5, .9, 1.3):
            w.box((fx0 + .04, y_, 2.06), (fx1 - .04, y_ + .02, 2.6), dict(top=glass(100, 100, tint="#fff8e8", alpha=.5, seed=seed)[0:1][0] if False else solid(100, 100, "#fff6e0", .02), front=solid(100, 10, "#e0d8c0")), shade=False, ink=1.0)
        for (x_, y_, c_) in ((.72, .52, "#e86a4a"), (.86, .55, "#f0d060"), (.98, .92, "#6aa0d8"), (.75, 1.32, "#8ac06a"), (1.05, .52, "#f0f0f0")):
            w.box((x_, y_ + .02, 2.25), (x_ + .1, y_ + .16, 2.4), dict(front=solid(30, 40, c_, .1)), shade=False, ink=1.5)
        dU = np.array([-.62 * math.cos(math.radians(70)), 0, -.62 * math.sin(math.radians(70))])
        w.quad((fx0, 1.85, 2.0), dU, (0, -1.85, 0), solid(200, 600, "#dcdce0", .04), ink=2.5)
        w.quad((fx0 - .02, 1.82, 1.98), dU * .98, (0, -1.78, 0), glow_tex(200, 600, "#f6efdc", "#bab4a4", .3, .8), shade=False, ink=1.5)
        w.light((.9, 1.0, 2.2), PAL["fridge_light"], 3.6, 1.1, spot=((-.1, -.3, -1), .2))
        w.light((0, 3.0, -1.0), "#5a6488", .35, 3.0)
        Lw = dict(glows=[((.9, 1.0, 2.45), "#fff0cc", .7, .55)], haze=[(0, 900, "#e0d8c0", .05)], vig=.3, vig_col=(.03, .03, .04),
                  bloom=(.74, .35, (1, .94, .8)), warm=.03)
        return w, Lw
    def _room(self, seed, phone):
        w = QWorld(amb=(.1, .09, .15))
        w.quad((-3, 0, -1), (6, 0, 0), (0, 0, 5), planks(900, 750, 9, "#5a4a44", seed + 1, vertical=True))
        w.quad((-1.3, .005, 1.4), (2.6, 0, 0), (0, 0, 2.2), rug(600, 500, "#3a3050", "#5a4a78", seed + 2, n=4), ink=2.0)
        wall_z(w, 4.0, -3, 3, 0, 2.6, lambda a, b, s: plaster(a, b, "#3a3448", s, k=.18), seed=seed + 3)
        wall_x(w, -2.0, -1, 4, 0, 2.6, lambda a, b, s: plaster(a, b, "#34304a", s, k=.18), seed=seed + 4)
        # the desk against the back wall with the RGB strip under its edge and two blank-glow monitors; a bed edge at the right
        w.box((-1.2, .72, 3.3), (1.4, .76, 4.0), dict(top=solid(500, 140, "#2a2a32", .1), front=solid(500, 10, "#1a1a22")), ink=2.0)
        w.quad((-1.2, .71, 3.31), (2.6, 0, 0), (0, -.025, 0), glow_tex(600, 10, "#c86aff", "#7a3ac8", soft=.05, k=1.0), shade=False)
        for x in (-1.15, 1.32):
            w.box((x, 0, 3.35), (x + .06, .72, 3.95), solid(20, 200, "#24242c"), ink=1.5)
        for xc in (-.45, .45):
            w.box((xc - .38, .82, 3.75), (xc + .38, 1.3, 3.8), dict(front=glow_tex(200, 120, "#6a7ad8", "#1a1a2a", .12, .55)), shade=False, ink=2.0)
        w.box((1.6, 0, 1.0), (3.0, .5, 3.2), dict(top=fabric(400, 600, "#4a4060", seed + 5), left=fabric(600, 140, "#3a3050", seed + 6)), ink=2.0)
        w.quad((-1.9, 2.0, 3.99), (1.0, 0, 0), (0, -.7, 0), framed_art(300, 210, seed + 7, cols=("#c86aff", "#4ad8d8", "#2a2a3a")))
        w.light((0, .7, 3.4), "#b060ff", 3.0, 1.2); w.light((-1.8, .7, 3.4), "#b060ff", 1.2, 1.0)
        w.light((0, 1.1, 3.7), "#6a7ad8", 1.0, .8)
        if phone: w.light((.62, .1, 2.1), PAL["phone_glow"], 1.4 * phone, .35)
        Lw = dict(glows=[((0, .72, 3.33), "#c870ff", 1.6, .55)], haze=[(0, 800, "#6a4a9a", .07)], vig=.3, vig_col=(.03, .02, .04),
                  bloom=(.7, .4, (.9, .7, 1.0)), warm=.0)
        return w, Lw


# ============================================================================================================================
# SELFIE'S MIRROR CORNER (21): a bedroom corner with a tall standing mirror on the back wall (z = 3), a ring light, fairy lights,
# a dresser. The mirror holds a second render from the mirrored lens (mirror_cam), pasted into the glass.
# ============================================================================================================================
class Mirror(Set):
    MIRROR = dict(x0=-.55, x1=.55, y0=.25, y1=2.05, z=3.0)
    SELFIE_HEAD = (.28, 1.5, 1.95)      # her head (she faces the mirror, +z)
    RING = (-.2, 1.5, 1.3)              # the ring light behind her (between her and the room)
    CAMS = dict(MIRROR_OTS=dict(eye=(.62, 1.56, 1.25), target=(.05, 1.45, 3.0), f=1300.0, cy=860.0))
    TOD = ("ring",)
    def mirror_cam(self, cam):
        """the lens reflected in the mirror plane z = Z: render with it and flip the picture left-right"""
        Z = self.MIRROR["z"]
        ref = lambda P: np.array([P[0], P[1], 2 * Z - P[2]])
        e2 = ref(cam.e); t2 = ref(cam.e + cam.fwd)
        c2 = Cam(e2, t2, f=cam.f, cx=W - cam.cx, cy=cam.cy)
        return c2
    def build(self, tod="ring", seed=0, reflection=False):
        w = QWorld(amb=(.3, .26, .32))
        w.quad((-3, 0, -2), (6, 0, 0), (0, 0, 5.0), planks(900, 750, 8, "#b89878", seed + 1, vertical=True))
        w.quad((-1.2, .004, .8), (2.2, 0, 0), (0, 0, 1.8), rug(500, 400, "#e8d8e0", "#c8a8c8", seed + 2, n=3), ink=1.5)
        wall_z(w, 3.0, -3, 3, 0, 2.7, lambda a, b, s: plaster(a, b, "#e6d4dc", s, k=.1), seed=seed + 3)
        wall_z(w, -2.0, -3, 3, 0, 2.7, lambda a, b, s: plaster(a, b, "#dcc8d4", s, k=.1), seed=seed + 4)
        wall_x(w, -1.6, -2, 3, 0, 2.7, lambda a, b, s: plaster(a, b, "#dccad6", s, k=.1), seed=seed + 5)
        wall_x(w, 1.9, -2, 3, 0, 2.7, lambda a, b, s: plaster(a, b, "#dccad6", s, k=.1), seed=seed + 6)
        w.quad((-3, 2.7, -2), (6, 0, 0), (0, 0, 5), solid(300, 300, "#f0e6ea", .05))
        m = self.MIRROR
        # the mirror's wooden frame (the glass is filled in by the shot from the mirrored render)
        fw = .07
        for (a0, a1, b0, b1) in ((m["x0"] - fw, m["x1"] + fw, m["y1"], m["y1"] + fw), (m["x0"] - fw, m["x1"] + fw, m["y0"] - fw, m["y0"]),
                                 (m["x0"] - fw, m["x0"], m["y0"], m["y1"]), (m["x1"], m["x1"] + fw, m["y0"], m["y1"])):
            w.box((a0, b0, m["z"] - .06), (a1, b1, m["z"] - .01), dict(front=planks(60, 60, 1, "#e8dcc8", seed + 7), top=solid(20, 20, "#c8b8a0"),
                                                                    left=solid(20, 20, "#c8b8a0"), right=solid(20, 20, "#c8b8a0")), ink=2.5)
        if not reflection:
            w.quad((m["x0"], m["y1"], m["z"] - .015), (m["x1"] - m["x0"], 0, 0), (0, m["y0"] - m["y1"], 0), solid(40, 60, "#000000", 0.0),
                   shade=False, name="mirror_glass")
        # a dresser at the right, fairy lights along the wall, the ring light on its stand
        w.box((.75, 0, 2.5), (1.85, .82, 2.98), dict(top=planks(300, 140, 1, "#f0e8e0", seed + 8), front=planks(300, 240, 3, "#e8dcd4", seed + 9),
                                                   left=solid(140, 240, "#d8ccc4", .05)), ink=2.5)
        w.quad((1.0, .82, 2.75), (.25, 0, 0), (0, .45, 0), leaves(100, 180, "#5a8a5a", seed + 10, pot="#f0c8d8"))
        r_ = np.random.default_rng(7)
        for i in range(26):                   # fairy lights: small warm emitters along a sagging wire on the back wall
            x = -2.6 + i * .2; y = 2.35 - .12 * math.sin((i % 13) / 13 * math.pi)
            w.quad((x, y + .02, 2.98), (.035, 0, 0), (0, -.035, 0), glow_tex(10, 10, "#fff0b0", "#e0a040", .5), shade=False)
            w.light((x, y, 2.9), "#ffd080", .05, .4) if i % 6 == 0 else None
        rx, ry, rz = self.RING
        if reflection:      # the ring light is between her and the lens, only seen in the mirror
            ring = np.zeros((300, 300), np.float32); cv2.circle(ring, (600, 600), 520, 1.0, 120, cv2.LINE_AA, 2)
            w.quad((rx - .25, ry + .25, rz), (.5, 0, 0), (0, -.5, 0), T(np.ones((300, 300, 3), np.float32) * C3(PAL["ringlight"]), ring), shade=False)
            w.box((rx - .015, 0, rz - .015), (rx + .015, ry - .25, rz + .015), solid(10, 200, "#4a4a52"), ink=1.5)
        w.light((rx, ry, rz), "#f8f4ff", 2.6, 1.6)
        w.light((0, 2.3, 2.9), "#ffd090", .6, 2.0)
        Lw = dict(glows=[((0, 2.3, 2.95), "#ffd890", 1.8, .18)], haze=[(0, 800, "#f0e0f0", .05)], vig=.2, vig_col=(.05, .04, .06),
                  bloom=(.76, .35, (1, .92, .9)), warm=.03)
        return w, Lw


# ============================================================================================================================
# THE GYM (22, 23 top): rubber floor, a mirror wall, dumbbell racks, cool strip lights; THE DANCE FLOOR (23 middle); THE CAFE (23 bottom)
# ============================================================================================================================
def dumbbell(w, P, L_=.36, r=.07, col="#2a2c32", tag="back"):
    x, y, z = P
    for dx in (-L_ / 2, L_ / 2 - .08):
        w.box((x + dx, y - r, z - r), (x + dx + .08, y + r, z + r), metal(30, 40, col, int(abs(x) * 100 + abs(z) * 10)), tag=tag, ink=1.5)
    w.box((x - L_ / 2 + .08, y - .015, z - .015), (x + L_ / 2 - .08, y + .015, z + .015), metal(60, 10, "#9aa0a8", 3), tag=tag, ink=1.0)

class Gym(Set):
    GYM_HEAD = (0.0, 1.6, 2.0)
    CAMS = dict(GYM_CURL=dict(head=(0.0, 1.6, 2.0), xy=(500, 640), r=140, yaw=-6, pitch=12, f=1200.0),
                PANEL=dict(head=(0.0, 1.6, 2.0), xy=(520, 330), r=118, yaw=-4, pitch=0, f=1200.0, cy=330))
    TOD = ("gym",)
    def build(self, tod="gym", seed=0):
        w = QWorld(amb=(.3, .34, .42))
        w.quad((-4, 0, -2), (8, 0, 0), (0, 0, 8), tiles(1200, 1200, 8, 8, "#3a3e46", "#2a2e34", seed + 1, var=.05))
        wall_z(w, 4.5, -4, 4, 0, 3.4, lambda a, b, s: plaster(a, b, "#c8d0d8", s, k=.08), seed=seed + 2, holes=[(-3.5, 3.5, .3, 2.6)])
        w.quad((-3.5, 2.6, 4.49), (7, 0, 0), (0, -2.3, 0), glass(1400, 460, tint="#8aa0b8", alpha=.55, seed=seed + 3, streaks=8), glass=True)
        w.box((-3.6, .25, 4.3), (3.6, .3, 4.5), solid(900, 20, "#8a9098"), ink=1.5)
        w.quad((-4, 3.4, -2), (8, 0, 0), (0, 0, 7), tiles(800, 700, 8, 7, "#d8dce0", "#aab0b8", seed + 4, var=.02))
        for i in range(4):          # the ceiling strip lights
            x = -2.4 + i * 1.6
            w.quad((x - .08, 3.39, -1), (.16, 0, 0), (0, 0, 5.4), glow_tex(20, 600, "#f4faff", "#b8c8d8", .3, 1.0), shade=False, ink=1.0)
        # a dumbbell rack along the mirror (two tiers) and a bench, a rubber mat, a cable machine frame at the left
        w.box((-3.2, .55, 3.7), (3.2, .6, 4.2), metal(900, 60, "#4a4e56", seed + 5, vertical=False), ink=2.0)
        w.box((-3.2, .95, 3.8), (3.2, 1.0, 4.25), metal(900, 60, "#4a4e56", seed + 6, vertical=False), ink=2.0)
        for i in range(14):
            x = -3.0 + i * .44
            dumbbell(w, (x, .68, 3.95), r=.06 + .004 * (i % 4)); dumbbell(w, (x + .1, 1.08, 4.02), r=.05 + .004 * (i % 3))
        for x in (-3.15, 3.1):
            w.box((x, 0, 3.7), (x + .06, 1.0, 4.25), metal(20, 200, "#3a3e46", seed + 7), ink=1.5)
        w.box((-.45, .0, 2.2), (.45, .45, 2.55), dict(top=fabric(300, 120, "#2a2a30", seed + 8), front=solid(300, 140, "#1e1e24")), ink=2.0)
        w.box((-3.6, 0, 1.0), (-3.5, 2.4, 1.1), metal(20, 500, "#5a6068", seed + 9), ink=1.5)
        w.box((-3.6, 2.3, 1.0), (-2.6, 2.4, 1.1), metal(200, 20, "#5a6068", seed + 10), ink=1.5)
        for i in range(4): w.light((-2.4 + i * 1.6, 3.3, 1.5), "#e8f4ff", 1.1, 2.2)
        w.light((0, 2.6, 4.4), "#b8d0f0", 1.4, 2.0)
        Lw = dict(glows=[((-.8, 3.39, 1.8), "#e8f4ff", .8, .25), ((.8, 3.39, 1.8), "#e8f4ff", .8, .25)], haze=[(0, 700, "#c8d8f0", .06)],
                  vig=.2, vig_col=(.04, .05, .07), bloom=(.78, .3, (.9, .96, 1.0)), warm=.0)
        return w, Lw

class Dance(Set):
    HEAD = (0.0, 1.6, 2.0)
    CAMS = dict(PANEL=dict(head=(0.0, 1.6, 2.0), xy=(540, 930 - 650), r=118, yaw=4, pitch=0, f=1200.0))
    TOD = ("club",)
    def build(self, tod="club", seed=0):
        w = QWorld(amb=(.12, .08, .14))
        n = 8; r_ = np.random.default_rng(seed)
        fl = np.zeros((600, 1200, 3), np.float32)
        cols = [C3("#a03a8a"), C3("#3a4ab8"), C3("#d86ab0"), C3("#5a2a8a")]
        for j in range(6):
            for i in range(12):
                fl[j * 100 + 4:(j + 1) * 100 - 4, i * 100 + 4:(i + 1) * 100 - 4] = cols[r_.integers(0, 4)] * r_.uniform(.4, 1.1)
        w.quad((-6, 0, -1), (12, 0, 0), (0, 0, 9), T(cv2.GaussianBlur(fl, (0, 0), 3)), shade=False, gain=.55)
        wall_z(w, 7.0, -8, 8, 0, 5, lambda a, b, s: plaster(a, b, "#2a1a34", s, k=.25), seed=seed + 1)
        for (x, col) in ((-3, "#ff4ad0"), (0, "#4a8aff"), (3, "#d04aff")):     # spot heads high on the back wall and their beams
            w.quad((x - .2, 4.2, 6.98), (.4, 0, 0), (0, -.3, 0), glow_tex(40, 30, "#ffffff", col, .4), shade=False)
            w.light((x, 4.0, 6.5), col, 2.2, 3.5)
        # a crowd of dark heads and shoulders far behind (silhouettes on the lit floor), a DJ booth glow
        for i in range(14):
            x = -5.5 + i * .82 + r_.uniform(-.2, .2); z = 4.6 + r_.uniform(-.4, .6); s_ = r_.uniform(.85, 1.1)
            bd = np.zeros((300, 200), np.float32)
            cv2.ellipse(bd, (100, 230), (90, 130), 0, 0, 360, 1.0, -1, cv2.LINE_AA); cv2.circle(bd, (100, 70), 50, 1.0, -1, cv2.LINE_AA)
            w.quad((x - .35 * s_, 1.85 * s_, z), (.7 * s_, 0, 0), (0, -1.85 * s_, 0), T(np.ones((300, 200, 3), np.float32) * C3("#24142c") * r_.uniform(.8, 1.3), bd), shade=False)
        w.box((-1.5, 0, 6.2), (1.5, 1.1, 6.8), dict(front=glow_tex(300, 110, "#ff6ad8", "#3a1040", .2, .8), top=solid(300, 60, "#1a1020")), shade=False, ink=2.0)
        w.light((0, 2.5, 1.0), "#ff80d0", .9, 2.0); w.light((-2, 1.0, 2.5), "#6a7aff", .8, 1.5)
        Lw = dict(glows=[((-3, 4.0, 6.9), "#ff4ad0", 2.0, .45), ((0, 4.0, 6.9), "#4a8aff", 2.0, .4), ((3, 4.0, 6.9), "#d04aff", 2.0, .45)],
                  haze=[(0, 600, "#a03a8a", .12)], vig=.28, vig_col=(.03, .01, .04), bloom=(.65, .45, (1, .6, .95)), warm=.0)
        return w, Lw

class Cafe(Set):
    HEAD = (0.0, 1.25, 2.0)
    CAMS = dict(PANEL=dict(head=(0.0, 1.25, 2.0), xy=(520, 1560 - 1300), r=118, yaw=-4, pitch=-4, f=1200.0))
    TOD = ("amber",)
    def build(self, tod="amber", seed=0):
        w = QWorld(amb=(.34, .28, .24))
        w.quad((-4, 0, -1), (8, 0, 0), (0, 0, 7), planks(900, 800, 9, "#7a5232", seed + 1, vertical=True))
        brickt = lambda a, b, s: brick(a, b, max(1, a // 70), max(1, b // 26), "#9a5a3a", "#d8c0a0", s)
        wall_z(w, 4.5, -4, 4, 0, 3.2, brickt, seed=seed + 2, holes=[(.6, 3.4, .9, 2.6)])
        w.quad((.6, 2.6, 4.6), (2.8, 0, 0), (0, -1.7, 0), glow_tex(500, 300, "#ffe0a0", "#d8a060", .35, .9), shade=False)
        for x in (.6, 1.53, 2.47, 3.4):
            w.box((x - .03, .9, 4.45), (x + .03, 2.6, 4.55), solid(10, 200, "#3a2418"), ink=1.5)
        w.box((.5, .85, 4.3), (3.5, .9, 4.55), planks(400, 30, 1, "#6a4428", seed + 3), ink=1.5)
        w.box((-3.6, 1.6, 4.2), (.2, 1.64, 4.5), planks(500, 30, 1, "#6a4428", seed + 4), ink=1.5)     # a shelf with jars
        for i in range(9):
            x = -3.4 + i * .4
            w.box((x, 1.64, 4.3), (x + .2, 1.64 + .18 + .04 * (i % 3), 4.42), dict(front=glass(30, 40, tint=["#c88a4a", "#8aa04a", "#e0c070"][i % 3], alpha=.8, seed=i)), ink=1.5)
        w.box((-3.6, 0, 3.0), (.3, 1.05, 3.6), dict(top=planks(500, 100, 1, "#5a3a22", seed + 5), front=planks(500, 150, 5, "#8a5a36", seed + 6, vertical=True)), ink=2.5)
        for x in (-2.2, -.2, 1.8):          # pendant lamps
            w.box((x - .005, 2.2, 2.5), (x + .005, 3.2, 2.51), solid(4, 40, "#2a2020"), ink=1.0)
            w.box((x - .16, 2.05, 2.34), (x + .16, 2.2, 2.66), dict(bottom=solid(40, 40, "#fff0c8", .02), front=solid(40, 20, "#c88a3a"), left=solid(40, 20, "#a87030"),
                                                              right=solid(40, 20, "#a87030")), ink=1.5, shade=False)
            w.light((x, 2.0, 2.5), "#ffc070", 1.8, 1.4)
        w.box((-1.0, .72, 1.4), (1.0, .76, 2.6), dict(top=planks(300, 200, 1, "#8a5a36", seed + 7), front=solid(300, 10, "#4a2e1c")), ink=2.0)
        w.light((2.0, 1.8, 4.3), "#ffd090", 2.2, 3.0)
        Lw = dict(glows=[((2.0, 1.8, 4.6), "#ffd090", 1.8, .4), ((-.2, 2.05, 2.5), "#ffc070", .5, .35)], haze=[(0, 700, "#f0c890", .07)],
                  vig=.22, vig_col=(.05, .03, .02), bloom=(.76, .35, (1, .86, .62)), warm=.05)
        return w, Lw


# ============================================================================================================================
# THE BISTRO (5, 6, 9, 42; B builds it, A asked): a warm booth along a panelled wall; the table (top y .75) runs x -1.1..1.1, z 1.3..2.1;
# the booth seat (top y .46) behind it at z 2.35..2.85 with a tall padded back to y 1.25; string lights, framed art, a candle on the
# table. Diners sit at z ~2.55 (heads y ~1.03). The birthday corner (9, 42) is the same room: a small round table at x 2.4, bunting.
# ============================================================================================================================
class Bistro(Set):
    TABLE_Y = .62
    CANDLE = (0.0, .69, 2.08)
    CAMS = dict(
        BOOTH_EYE=dict(eye=(0.0, 1.05, -.6), target=(0.0, 1.0, 2.6), f=1150.0, cy=860.0),
        TABLE_HIGH=dict(eye=(0.0, 2.35, .35), target=(0.0, .95, 2.3), f=1050.0, cy=900.0),
        CAKE_SIDE=dict(eye=(-.4, 1.45, -.9), target=(.4, 1.3, 2.4), f=1100.0, cy=880.0),
        CAKE_REVERSE=dict(eye=(.0, .95, 2.7), target=(0.0, 1.05, 0.0), f=1150.0, cy=900.0),
    )
    TOD = ("warm", "candle", "candle_out")
    @staticmethod
    def candle_at(table_y=.62, table_z=(1.85, 2.32)):
        return (0.0, table_y + .07, table_z[1] - .24)
    def build(self, tod="warm", seed=0, candle=1.0, table=True, booth=True, table_tag="back", floor_front=True, table_y=.62, table_z=(1.85, 2.32)):
        """table_y, table_z (near, far): a lower table pulled toward the lens keeps it to the bottom quarter of the frame (shots 5, 6)"""
        zn, zf = table_z
        w = QWorld(amb=(.36, .27, .22) if tod != "candle_out" else (.3, .24, .22))
        wood = PAL["bistro_wood"]
        fl = planks(1400, 1400, 14, "#5a3a26", seed + 1, vertical=True)
        if table and table_tag == "front" and floor_front:   # the floor in front of the table belongs to the front layer (figures stand behind it)
            r_, a_ = fl; zc = zn - .01; cut = int(1400 * (zc + 5) / 12.0)
            w.quad((-6, 0, -5), (12, 0, 0), (0, 0, zc + 5), (r_[:cut], a_[:cut]), tag="front")
            w.quad((-6, 0, zc), (12, 0, 0), (0, 0, 7 - zc), (r_[cut:], a_[cut:]))
        else:
            w.quad((-6, 0, -5), (12, 0, 0), (0, 0, 12.0), fl)
        # the back wall (z 3): wainscot of vertical boards to y 1.0, warm plaster above, a picture rail
        wall_z(w, 3.0, -6, 6, 0, 1.0, lambda a, b, s_: planks(a, b, 30, wood, s_, vertical=True), seed=seed + 2)
        wall_z(w, 3.0, -6, 6, 1.0, 3.2, lambda a, b, s_: plaster(a, b, PAL["bistro_wall"], s_, k=.16), seed=seed + 3)
        w.box((-6, .98, 2.96), (6, 1.04, 3.0), dict(front=planks(1200, 20, 1, "#4a2a18", seed + 4), top=solid(1200, 10, "#4a2a18")), ink=2.0)
        # the front wall behind the lens (for the reverse) and the side walls
        wall_z(w, -1.6, -6, 6, 0, 3.2, lambda a, b, s_: plaster(a, b, mix(PAL["bistro_wall"], "#c88a58", .25), s_, k=.16), seed=seed + 5, flip=True)
        wall_z(w, -1.6, -6, 6, 0, 1.0, lambda a, b, s_: planks(a, b, 30, wood, s_, vertical=True), seed=seed + 6, flip=True)
        wall_x(w, -3.0, -1.6, 3.0, 0, 3.2, lambda a, b, s_: plaster(a, b, PAL["bistro_wall"], s_, k=.16), seed=seed + 7)
        wall_x(w, 3.4, -1.6, 3.0, 0, 3.2, lambda a, b, s_: plaster(a, b, PAL["bistro_wall"], s_, k=.16), seed=seed + 8)
        w.quad((-6, 3.2, -1.6), (12, 0, 0), (0, 0, 4.6), planks(1200, 500, 10, "#3a2418", seed + 9))
        # the front wall (the reverse looks at it): a window on the snowy street, art, its own string of bulbs
        w.quad((-1.0, 2.4, -1.595), (1.6, 0, 0), (0, -1.2, 0), sky_night(300, 200, seed + 59), shade=False)
        w.quad((-1.0, 2.4, -1.59), (1.6, 0, 0), (0, -1.2, 0), skyline(500, 380, seed + 60, density=.35, snow=.7), shade=False)
        w.box((-1.06, 1.16, -1.62), (.66, 1.22, -1.5), dict(top=planks(300, 20, 1, wood, seed + 61), front=solid(300, 10, "#4a2a18")), ink=2.0)
        for x in (-1.0, -.2, .6):
            w.box((x - .03, 1.2, -1.6), (x + .03, 2.42, -1.55), dict(front=solid(10, 100, "#4a2a18", .05)), ink=2.0)
        for i, x in enumerate((1.0, 1.9)):
            w.quad((x + .6, 2.25, -1.585), (-.6, 0, 0), (0, -.7, 0), framed_art(200, 230, seed + 62 + i, cols=("#e8b060", "#7a5a8a", "#f0dcc0")), ink=2.0)
        # framed art and a mirror on the back wall, sconces
        for i, x in enumerate((-2.2, -.9, .5, 1.8)):
            w.quad((x, 2.3, 2.99), (.75 if i % 2 else .6, 0, 0), (0, -.55 if i % 2 else -.75, 0), framed_art(240, 220, seed + 10 + i,
                   cols=("#e8b060", "#6a8a6a", "#f0dcc0") if i % 2 else ("#c86a4a", "#3a5a7a", "#e8d0a0")), ink=2.0)
        for x in (-1.55, 1.25, 2.95):
            w.box((x - .06, 1.6, 2.92), (x + .06, 1.8, 3.0), dict(front=solid(30, 40, "#ffd890", .03)), shade=False, ink=1.5)
            w.light((x, 1.72, 2.8), "#ffc070", 1.1, 1.3)
        # string lights along the top of the back wall: small warm bulbs
        glows = []
        for i in range(26):
            x = -3.0 + i * .26; y = 2.75 - .12 * math.sin(math.pi * ((i % 6) / 6.0))
            w.box((x - .025, y - .03, 2.9), (x + .025, y + .03, 2.95), dict(front=solid(10, 10, "#fff0c0", .01)), shade=False, ink=0)
            glows.append(((x, y, 2.9), "#ffd890", .06, .3))
            w.box((x - .025, y - .03, -1.58), (x + .025, y + .03, -1.54), dict(back=solid(10, 10, "#fff0c0", .01)), shade=False, ink=0)
            glows.append(((x, y, -1.56), "#ffd890", .06, .3))
        w.light((0, 2.7, 2.6), "#ffc880", 1.4, 3.0)
        if booth:   # the booth: a long padded seat and back (deep red leather with buttoned panels), wooden frame
            leather = lambda a, b, s_: tiles(a, b, max(2, a // 120), 2, "#8a2a22", "#5a1a14", s_, var=.06, sheen=.1)
            w.box((-3.0, 0, 2.35), (3.4, .46, 2.85), dict(top=leather(1400, 120, seed + 20), front=planks(1400, 100, 1, wood, seed + 21)), ink=2.5)
            w.box((-3.0, .46, 2.78), (3.4, 1.25, 2.96), dict(front=leather(1400, 220, seed + 22), top=planks(1400, 30, 1, wood, seed + 23)), ink=2.5)
        if table:   # the table: a dark wood top on a pedestal, a cloth runner, the candle in a glass
            tt = table_tag
            w.box((-1.4, table_y - .04, zn), (1.4, table_y, zf), dict(top=planks(1100, 200, 3, "#5a3420", seed + 30), front=solid(900, 20, "#3a2214", .08)), ink=2.5, tag=tt)
            cl = lambda a_, b_: fabric(a_, b_, "#5a2422", seed + 31, k=.16)
            w.quad((-1.42, table_y - .02, zn - .01), (2.84, 0, 0), (0, -(table_y - .02), 0), cl(1100, 300), ink=2.0, tag=tt)       # the long cloth to the floor
            w.light((0, .9, .2), "#ffb878", .9, 2.6)
            cx, cy, cz = self.candle_at(table_y, table_z)
            w.box((cx - .025, table_y + .002, cz - .025), (cx + .025, cy, cz + .025), dict(front=glass(30, 40, tint="#e8c890", alpha=.5)[0:1] and solid(30, 40, "#d8a860", .05),
                  top=solid(10, 10, "#fff0c0", .02)), shade=False, ink=1.5, tag=table_tag)
            if candle > 0: w.light((cx, cy + .05, cz), PAL["candle"], .45 * candle, .9); glows.append(((cx, cy - .02, cz), PAL["candle"], .05, .7 * candle))
        Lw = dict(glows=glows, haze=[(0, 700, "#ffcf98", .07)], vig=.22, vig_col=(.06, .03, .02), bloom=(.76, .38, (1, .84, .62)), warm=.08)
        return w, Lw


# ============================================================================================================================
# MAX'S STUDIO, BARE (14) and THE FRONT STEPS (15)
# ============================================================================================================================
class MaxFlat(Set):
    CAMS = dict(BOX_SIT=dict(head=(0.0, 1.02, 2.0), xy=(540, 560), r=160, yaw=-8, pitch=-34, f=1300.0))
    TOD = ("day", "night")
    def build(self, tod="day", seed=0):
        night = tod == "night"
        w = QWorld(amb=(.55, .56, .62) if not night else (.26, .29, .4))
        w.quad((-5, 0, -3), (10, 0, 0), (0, 0, 8.0), planks(1200, 1000, 12, "#8a7a68", seed + 1, vertical=True))
        wl = lambda a, b, s_: plaster(a, b, PAL["apt_grey"], s_, k=.14, stains=4)
        wall_z(w, 3.4, -5, 5, 0, 2.8, wl, holes=[(.3, 1.7, .8, 2.4)], seed=seed + 2)
        wall_x(w, -2.2, -3, 3.4, 0, 2.8, wl, seed=seed + 3)
        wall_x(w, 2.4, -3, 3.4, 0, 2.8, wl, seed=seed + 4)
        sky = sky_grad(500, 400, [(0, "#9aa8bc"), (1, "#c8ccd4")] if not night else [(0, "#0e1830"), (1, "#26324c")], seed + 5)
        w.quad((-4, 4, 6), (8, 0, 0), (0, -4, 0), sky, shade=False)
        w.quad((-6, 1.2, 5.5), (12, 0, 0), (0, -1.2, 0), skyline(1400, 200, seed + 6, density=.1 if not night else .3, snow=.6), shade=False)
        for x in (.3, 1.0, 1.7):        # the window frame
            w.box((x - .03, .8, 3.36), (x + .03, 2.4, 3.44), dict(front=solid(10, 100, "#d8dce0", .04)), ink=2.0)
        w.box((.25, .76, 3.3), (1.75, .82, 3.46), dict(top=solid(200, 10, "#e0e2e6", .03), front=solid(200, 10, "#c8ccd2", .04)), ink=2.0)
        w.quad((.25, 3.1, 3.35), (1.5, 0, 0), (0, -2.0, 0), solid(60, 60, "#000000"), shade=False) if False else None
        # taped boxes stacked about, a bare mattress edge at the left, a lone lamp cord
        bx = [((-1.6, 0, 2.4), (.6, .5, .5)), ((-1.5, .5, 2.5), (.5, .4, .45)), ((1.2, 0, 2.6), (.7, .55, .5)), ((1.7, 0, 1.9), (.5, .45, .5)),
              ((-1.2, 0, 1.2), (.55, .45, .5)), ((.9, .55, 2.7), (.45, .35, .4))]
        for i, (P, S_) in enumerate(bx):
            cb = cardboard(300, 240, seed + 10 + i)
            w.box(P, (P[0] + S_[0], P[1] + S_[1], P[2] + S_[2]), dict(top=cardboard(300, 300, seed + 20 + i), front=cb, left=cardboard(240, 240, seed + 30 + i),
                  right=cardboard(240, 240, seed + 40 + i), back=cb), ink=2.5)
        # the box Max sits on
        w.box((-.3, 0, 1.75), (.3, .42, 2.25), dict(top=cardboard(300, 260, seed + 50), front=cardboard(300, 220, seed + 51), left=cardboard(260, 220, seed + 52),
              right=cardboard(260, 220, seed + 53)), ink=2.5)
        sun = "#ffe8c8" if not night else "#6a80b0"
        w.light((1.0, 1.8, 3.1), sun, 1.5 if not night else 1.3, 4.0)
        # the window patch on the floor
        w.light((.6, 2.6, 1.0), "#d8dce8" if not night else "#8090b8", 1.2, 4.0)
        Lw = dict(glows=[((1.0, 1.6, 3.4), sun, .9, .25)], haze=[(0, 800, "#c8d0e0" if not night else "#3a4a70", .07)], vig=.24,
                  vig_col=(.05, .05, .07), bloom=(.8, .3, (.9, .94, 1.0)), warm=.0)
        return w, Lw


class Steps(Set):
    CAMS = dict(STEPS_OUT=dict(head=(0.0, 1.95, 1.6), xy=(520, 700), r=150, yaw=10, pitch=4, f=1200.0))
    TOD = ("hall_on", "hall_off")
    def build(self, tod="hall_on", seed=0, door=0.0):
        """door 0 = ajar (a warm hall light spills), 1 = shut"""
        hall = 1.0 if tod == "hall_on" else 0.0
        w = QWorld(amb=(.18, .21, .3))
        w.quad((-8, 0, -6), (16, 0, 0), (0, 0, 8.0), snow_ground(1400, 900, seed + 1, prints=4, ridges=18, base="#aab6ca"))
        for i in range(3):   # three stone steps up to the door
            y0 = i * .17; z0 = 1.8 + i * .3
            w.box((-1.1, y0, z0), (1.1, y0 + .17, 3.0), dict(top=snow_ground(400, 100, seed + 2 + i, ridges=2), front=solid(400, 40, "#8a8e98", .12, seed + 5 + i)), ink=2.0)
        wb = lambda a, b, s_: brick(a, b, max(4, a // 40), max(4, b // 22), "#6a4a42", "#4a3a38", s_)
        wall_z(w, 3.0, -6, 6, 0, 5.0, wb, holes=[(-.55, .55, .51, 2.6)], seed=seed + 10)
        # the door: a dark green panel door hinged at x -.55; ajar shows the warm hall
        ang = math.radians(lerp(34, 0, door))
        dw = 1.1; P0 = np.array([-.55, .51, 3.0]); U_ = np.array([math.cos(ang) * dw, 0, math.sin(ang) * dw])
        w.quad(P0 + np.array([0, 2.09, 0]), U_, (0, -2.09, 0), planks(220, 420, 3, "#2a3a34", seed + 12, vertical=True), ink=2.5)
        w.quad((-.55, 2.6, 3.6), (1.1, 0, 0), (0, -2.09, 0), glow_tex(200, 400, "#ffd8a0", "#a87a50", soft=.4, k=.9 * hall + .05), shade=False)
        w.box((-.7, 2.6, 2.92), (.7, 2.75, 3.1), dict(front=solid(200, 20, "#8a8e98", .1), top=snow_ground(200, 30, seed + 13, ridges=1)), ink=2.0)
        if hall: w.light((0, 1.5, 3.3), "#ffcf90", 2.0 * hall, 2.0)
        w.light((1.6, 2.9, 2.6), "#c8d8f0", .8, 2.0)           # a cold wall lamp
        w.light((0, 2.2, -.5), "#8a9ac0", .7, 3.0)
        w.box((1.5, 2.8, 2.9), (1.7, 3.05, 3.0), dict(front=solid(30, 30, "#f0f4ff", .02)), shade=False, ink=1.5)
        w.light((0, 30, -20), "#5a6a90", .3, 200.0)
        w.quad((-80, 60, 60), (160, 0, 0), (0, -60, 0), sky_night(800, 400, seed + 14), shade=False)
        Lw = dict(glows=[((1.6, 2.92, 2.85), "#c8d8f0", .4, .4)] + ([((0, 1.5, 3.2), "#ffd090", 1.0, .35 * hall)] if hall else []),
                  haze=[(0, 900, "#5a6890", .06)], vig=.24, vig_col=(.03, .035, .05), bloom=(.78, .3, (.86, .92, 1.0)))
        return w, Lw
