"""cast_C.py - Artist C's cast and sets for two_frogs (shots 1-3, 30-38, 42-47).

Base: cc_base_C.py (house ball head, faces, hair on the ball, beards, arms, folds) and agents/artist/kit/depthlight.py.
The frogs, the crowd and the pit come from build/frogs_cast.py (Artist A, imported READ ONLY in the shot file).

  kept states   every drawing of a shot is painted once, finished with the light pass and ONE fixed grade per shot,
                kept in build/cache_C/; per frame a shot only places images
  people        the moral section (sincere, no gags): the climber (dark ponytail with an orange band, leaf-green jacket,
                orange shoes = frog 2's rhyme), the big bald man in an olive-brown jumper (= the bullfrog), the woman in a
                pale lime cardigan with a low knot (= the glass frog), the grey-haired man with a grey moustache in a grey coat
                (= the toad). Ball heads, round ball hands, real clothes, chest-up and big.
  places        the people's pit at dawn (worm's-eye from the floor, the rim from below, along the rim, the wall side-on,
                the wall from above), the forest floor at fern height (golden hour / sunrise), the oak leaf.
No grain. Light: the source behind the figures, glow, haze, rim, warm front fill; faces stay white."""
import sys, os, math, hashlib, json
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cc_base_C as K
from cc_base_C import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, Mask

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_C"); os.makedirs(CACHE, exist_ok=True)
SKIN, SKIN_SH = K.SKIN, K.SKIN_SH


# ------------------------------------------------------------------ the kept-image cache
_SRC = [os.path.join(HERE, n) for n in ("cc_base_C.py", "cast_C.py")] + [os.path.join(K.KIT, "depthlight.py")]
def _stamp():
    return "|".join("%d" % int(os.path.getmtime(f)) for f in _SRC if os.path.exists(f))

def _key(name, args):
    return name + "_" + hashlib.sha1(repr((name, sorted(args.items()) if isinstance(args, dict) else args, _stamp())).encode()).hexdigest()[:14]

def to_skia(rgba8):
    a = rgba8[..., 3:4].astype(np.float32) / 255
    pm = rgba8.copy(); pm[..., :3] = (rgba8[..., :3].astype(np.float32) * a + .5).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(pm), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return img.makeRasterImage() or img

_MEM = {}
def kept(name, fn, deps=(), **args):
    """fn() -> {name: uint8 RGBA array or (array, (x0, y0))}, painted once and kept on disk. Returns {name: (skia image, (x0, y0))}."""
    import inspect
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


# ------------------------------------------------------------------ the finish: light pass + ONE fixed grade per shot
def grade_params(img, median=34.0):
    """ONE tone fit per shot (genius lessons): black point held at <= .05, total gamma clamped to .45-2.6"""
    b = min(.05, float(np.percentile(img.max(axis=2), 1.0) * .9))
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(K.Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        g = min(max(g * g_tot, .45), 2.6) / g_tot
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(K.Lstar(x)) - median) < 1.0 or g_tot in (.45, 2.6): break
    return (b, g_tot)

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: lift the deepest shadows a little toward a warm plum-brown (never blue-black)"""
    lum = D.lum(img)[..., None]; t = np.clip(1 - lum / .22, 0, 1) ** 2
    img = img + t * k * np.array([.55, .38, .2], np.float32)
    # and pull blue out of the darks (Critic LOOK-C1: dark-tone b must sit at 0..+6, never cold violet)
    t2 = np.clip(1 - lum / .35, 0, 1)
    img = img * (1 + t2 * np.array([.06, .02, -.22], np.float32))
    return np.clip(img, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(sun, glow=[(x,y,r,col,k,falloff)], rays=dict(mask,k,length,tint,src), haze=[(y0,y1,col,k)], motes, bloom, vig)"""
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
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1)
            mot.add(ellipse(x, y, 2.5, 2.5), mo.get("col", "#fff0d0"), alpha=r_.uniform(.4, .9), blur=1)
        img = img + mot.rgb * .8
    bl = L.get("bloom", (.8, .4, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .08, .05)))
    img = D.tone(img, black=.02, contrast=1.04, sat=L.get("sat", .86))           # Critic LOOK-C1: colour strength down to the reference (<= 43)
    return img

def finish(layers, L, prm=None, median=34.0, occl=None):
    img = D.compose(layers)
    img = light_pass(img, L, occl)
    if prm is None: prm = grade_params(img, median)
    img = grade_fixed(img, prm)
    img = warm_darks(img, max(.1, L.get("warm", .06)))         # warm shadows always (dark b >= 0)
    img = np.minimum(img, L.get("cap", .985))          # never a clipped white field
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
        ramp_x = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / feather, 0, 1)
        ramp_y = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / feather, 0, 1)
        a = np.minimum(ramp_x[None, :], ramp_y[:, None])
    return rgba8(img[y0:y1, x0:x1], a), (x0, y0)


# ------------------------------------------------------------------ per-frame drawing
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
def put(c, item, dx=0.0, dy=0.0, alpha=1.0):
    img, (x0, y0) = item
    if alpha >= .999:
        c.drawImage(img, x0 + dx, y0 + dy, LIN)
    elif alpha > .002:
        p = skia.Paint(Alphaf=alpha); c.drawImage(img, x0 + dx, y0 + dy, LIN, p)

def put_scaled(c, item, s, px, py, dx=0.0, dy=0.0, alpha=1.0):
    """a sprite scaled by s about the screen point (px, py) (a walker coming nearer)"""
    c.save(); c.translate(px + dx, py + dy); c.scale(s, s); c.translate(-px, -py); put(c, item, alpha=alpha); c.restore()


# ====================================================================== heads

def keep_sat(img, ref, a, k=1.0):
    """give a key character back the saturation the tone fit took (genius brown-cat lesson): inside alpha a, the
    chroma of img is scaled toward the chroma it had in ref (the picture before the grade), at most x1.75"""
    if a is None: return img
    l1 = D.lum(img)[..., None]; l0 = D.lum(ref)[..., None]
    c1 = np.linalg.norm(img - l1, axis=2, keepdims=True) + 1e-4; c0 = np.linalg.norm(ref - l0, axis=2, keepdims=True)
    f = np.clip(c0 / c1, 1.0, 1.75) ** k
    out = l1 + (img - l1) * (1 + (f - 1) * a[..., None])
    return np.clip(out, 0, 1)

def finish2(layers, L, prm=None, median=34.0, occl=None, sat_a=None):
    """finish() + keep_sat over the key characters' alpha"""
    img = D.compose(layers)
    img = light_pass(img, L, occl); ref = img
    if prm is None:
        prm = grade_params(img, median); prm = (prm[0], min(max(prm[1], L.get("gmin", .45)), L.get("gmax", 2.6)))
    img = grade_fixed(img, prm)
    img = keep_sat(img, ref, sat_a)
    img = warm_darks(img, max(.1, L.get("warm", .06)))
    img = np.minimum(img, L.get("cap", .985))
    img = D.soften(img, .3, 1.0)
    return img, prm


# ====================================================================== the moral's people (sincere: no gags, no ear props)
CLIMB_HAIR, CLIMB_HAIR_SH = "#3a241e", "#120806"
JACKET, JACKET_SH = "#4c8a40", "#173a20"        # leaf green = frog 2
ORANGE, ORANGE_SH = "#f08a2a", "#8a3a0c"        # the band, the shoes = frog 2's toes
MAN_KNIT, MAN_KNIT_SH = "#7a6a3c", "#2c2614"    # olive-brown = the bullfrog
LIME, LIME_SH = "#c6d68c", "#5c6c34"            # pale lime cardigan = the glass frog
TOP_W, TOP_W_SH = "#efe8dc", "#9a92a0"
WOMAN_HAIR = "#7a4228"
COAT, COAT_SH = "#80808a", "#2e2e38"            # grey = the toad
GREY_HAIR = "#bdb8b4"
SCARF, SCARF_SH = "#8a5a5a", "#3a2024"

def rolled(p, cx, cy, deg):
    """turn everything painted on plane p by deg about (cx, cy) (a head tilt, a figure leaning over a rim seen from below)"""
    if not deg: return p
    M = cv2.getRotationMatrix2D((float(cx), float(cy)), -float(deg), 1.0)
    p.rgb = cv2.warpAffine(p.rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    p.a = cv2.warpAffine(p.a, M, (W, H), flags=cv2.INTER_LINEAR)
    return p

def climber_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM, tail=True):
    """the climber: dark hair with a side part, a ponytail at the back tied with an ORANGE band"""
    lat = 1 if yaw >= 0 else -1
    # the ponytail behind the head (drawn first: the ball covers its root)
    tx, ty, tz = K.on_ball(hx, hy, r * 1.05, 180, 18, yaw, pitch)
    if tail and abs(yaw) > 12:
        bx = tx - lat * r * .1
        pt = spline([(bx - lat * r * .05, ty - r * .18), (bx - lat * r * .45, ty + r * .05), (bx - lat * r * .62, ty + r * .55),
                     (bx - lat * r * .5, ty + r * .95), (bx - lat * r * .38, ty + r * .6), (bx - lat * r * .12, ty + r * .2)], t=.8)
        m = form(p, pt, CLIMB_HAIR, light=L, shade=CLIMB_HAIR_SH, core=.15, grad=.8, rim=rimc, rim_dir=rd, rim_px=max(4, r * .05), spec=(.2, 16), ink=ink, R=r * .25).full()
        for k in range(4):
            p.stroke([(bx - lat * r * (.12 + k * .08), ty - r * .05), (bx - lat * r * (.4 + k * .04), ty + r * .4), (bx - lat * r * (.45 + k * .02), ty + r * .8)],
                     r * .03, 1.5, mix(CLIMB_HAIR, "#000000", .5), alpha=.6, clip=m, taper=(.2, .6))
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, CLIMB_HAIR, K.hair_region(26, -2, -40, 8, ), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.07,
                 locks=8, seed=21, shade=CLIMB_HAIR_SH)
    # the orange band where the tail is tied (a short thick band on the back of the head)
    if tail and abs(yaw) > 60:
        a0 = (tx - lat * r * .02, ty - r * .22); a1 = (tx - lat * r * .2, ty + r * .12)
        p.stroke([a0, a1], r * .16, r * .16, ORANGE, taper=(0, 0))
        p.stroke([a0, a1], r * .045, r * .045, ORANGE_SH, alpha=.6, taper=(0, 0))
    else:     # turned to us: the orange band shows as a hair band over the crown, ear to ear
        pts = [K.on_ball(hx, hy, r * 1.09, lo, 52 - abs(lo) * .25, yaw, pitch) for lo in range(-95, 96, 10)]
        vis = [(x, y) for x, y, z in pts if z > -.02]
        if len(vis) > 2:
            p.stroke(vis, r * .1, r * .1, ORANGE, taper=(.15, .15)); p.stroke(vis, r * .03, r * .03, ORANGE_SH, alpha=.5, taper=(.15, .15))
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(spec, marks=tuple(spec.get("marks", ())) + ("blush",)), ink)

def man_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM, jowls=True, cap=False):
    """the big bald man (the bullfrog's rhyme): heavy jowls widening the lower face, a shine on the crown, short dark
    stubble round the back and the sides"""
    lat = 1 if yaw >= 0 else -1
    # jowls: a wider soft lower face behind the ball
    jx, jy, _ = K.on_ball(hx, hy, r, 0, -38, yaw, pitch)
    if jowls: form(p, ellipse(jx, jy + r * .02, r * 1.0, r * .6), SKIN, light=L, shade=SKIN_SH, core=.18, grad=.75, rim=rimc, rim_dir=rd, rim_px=max(4, r * .05), ink=ink, R=r * .6)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False, ao=0)
    # the jowl creases from the nose wings down
    hm = rast(ellipse(hx, hy, r * .99, r * .98)).full()
    for sg in (-1, 1):
        a = K.on_ball(hx, hy, r, sg * 30, -18, yaw, pitch); b = K.on_ball(hx, hy, r, sg * 44, -48, yaw, pitch)
        if a[2] > .15:
            p.stroke([a[:2], ((a[0] + b[0]) / 2 + sg * r * .04, (a[1] + b[1]) / 2), b[:2]], max(3, r * .03), 1.5, "#8a7078", alpha=.75, taper=(.2, .6))
    sx, sy, sz = K.on_ball(hx, hy, r, -18, 55, yaw, pitch)
    if sz > .2: p.add(ellipse(sx, sy, r * .24, r * .11, -25), "#ffffff", alpha=.35, blur=r * .05)
    if cap: flat_cap(p, hx, hy, r, yaw, L, rd, ink, rimc)
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(spec, marks=tuple(spec.get("marks", ())) + ("cheekline",)), ink)

CAP, CAP_SH = "#5a4630", "#221a10"            # olive-brown tweed: the bullfrog's colours

def flat_cap(p, hx, hy, r, yaw, L, rd, ink, rimc):
    """a heavy flat cap pulled low: a soft tweed crown over the top of the ball, the brim jutting toward the face side,
    its shadow across the brow line"""
    lat = 1 if yaw >= 0 else -1; o = lat * r * min(.3, abs(yaw) / 90 * .5)
    crown = spline([(hx - r * 1.04, hy - r * .26), (hx - r * .95, hy - r * .66), (hx - r * .45, hy - r * 1.04), (hx + r * .35, hy - r * 1.06),
                    (hx + r * .92, hy - r * .7), (hx + r * 1.05, hy - r * .3), (hx + o * .5, hy - r * .42)], t=.8, closed=True)
    m = form(p, crown, CAP, light=L, shade=CAP_SH, core=.12, grad=.7, rim=rimc, rim_dir=rd, rim_px=max(5, r * .04), ink=ink, R=r * .4).full()
    K.knit(p, m, (int(hx - r * 1.2), int(hy - r * 1.2), int(hx + r * 1.2), int(hy)), CAP_SH, step=max(14, r * .1), a=.25)
    p.stroke([(hx - r * .2 + o * .3, hy - r * 1.02), (hx + r * .05 + o * .5, hy - r * .55), (hx + r * .1 + o * .6, hy - r * .3)], max(3, r * .02), 1.5, CAP_SH, alpha=.6)
    bx = hx + o * 1.1
    p.multiply(ellipse(bx, hy - r * .24, r * .8, r * .16), (.6, .55, .6), alpha=.6, blur=r * .08)          # the brim's shadow on the brow
    form(p, ellipse(bx, hy - r * .38, r * .86, r * .15, -lat * 4), CAP, light=L, shade=CAP_SH, core=.1, grad=.6, rim=rimc, rim_dir=rd,
         rim_px=max(4, r * .03), ink=ink, R=r * .15)

def woman_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    """the woman (the glass frog's rhyme): warm auburn hair, a centre part, a low knot at the nape, small pearl studs"""
    lat = 1 if yaw >= 0 else -1
    kx, ky, kz = K.on_ball(hx, hy, r * 1.05, 180, -20, yaw, pitch)
    knot = lambda: form(p, ellipse(kx - lat * r * .3, ky + r * .2, r * .42, r * .34), WOMAN_HAIR, light=L, shade="#2a1008", core=.18, rim=rimc,
                        rim_dir=rd, rim_px=5, spec=(.2, 14), ink=ink, R=r * .25)
    if kz < 0: knot()
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    hm_ = K.paint_hair(p, hx, hy, r, yaw, pitch, WOMAN_HAIR, K.hair_region(40, -10, -60, 18), L, rim=rimc, rim_dir=rd, ink=ink * .85, vol=1.05,
                 locks=9, seed=7, shade="#2a1008")
    pa = [K.on_ball(hx, hy, r * 1.05, 4, la, yaw, pitch) for la in (40, 60, 80)]      # the centre part
    if pa[0][2] > .1: p.stroke([q[:2] for q in pa], max(2, r * .02), 1, "#2a1008", alpha=.8, clip=hm_.full(), taper=(.1, .5))
    if kz >= 0: knot()
    K.draw_face(p, hx, hy, r, yaw, pitch, dict(spec, marks=tuple(spec.get("marks", ())) + ("blush",)), ink)

def grey_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rimc=K.RIM):
    """the grey man (the toad's rhyme): receding grey hair, a thick grey moustache, bushy grey brows, forehead lines"""
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, GREY_HAIR, K.hair_region(58, 0, -46, 34), L, rim=rimc, rim_dir=rd, ink=ink * .8, vol=1.06,
                 locks=8, seed=11, shade="#6a6670")
    sp = dict(spec); sp.setdefault("brow_col", "#6a6670")
    sp["marks"] = tuple(sp.get("marks", ())) + ("forehead", "crow")
    K.draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    for sg in (-1, 1):        # bushy brow tufts over the brow lines
        x, y, z = K.on_ball(hx, hy, r, sg * 28, 20, yaw, pitch)
        if z > .15:
            p.stroke([(x - r * .14, y + r * .02), (x, y - r * .05), (x + r * .14, y + r * .02)], r * .07, r * .05, "#d8d4d0", alpha=.9, taper=(.3, .3))
            p.stroke([(x - r * .14, y + r * .02), (x, y - r * .05), (x + r * .14, y + r * .02)], r * .02, r * .02, "#5a5660", alpha=.7, taper=(.3, .3))
    moustache(p, hx, hy, r, yaw, pitch, "#8e8a90", L, rimc, rd, ink)

def moustache(p, hx, hy, r, yaw, pitch, col, L, rimc, rd, ink, droop=.85):
    """one thick walrus moustache over the mouth: a soft wide shape drooping at the ends, strands, ink"""
    pts = []
    for lo, la in ((0, -18), (14, -17), (26, -21), (32, -30 * droop), (24, -30), (12, -27), (0, -26), (-12, -27), (-24, -30), (-32, -30 * droop), (-26, -21), (-14, -17)):
        x, y, z = K.on_ball(hx, hy, r * 1.03, lo, la, yaw, pitch); pts.append((x, y, z))
    if np.mean([q[2] for q in pts]) < .2: return
    shp = spline([q[:2] for q in pts], t=.7)
    m = form(p, shp, col, light=L, shade="#5a5660", core=.12, grad=.8, rim=rimc, rim_dir=rd, rim_px=3, ink=ink * .45, R=r * .06).full()
    a = K.on_ball(hx, hy, r * 1.03, 0, -21, yaw, pitch); b = K.on_ball(hx, hy, r * 1.03, 0, -27, yaw, pitch)
    p.stroke([a[:2], b[:2]], max(2, r * .018), 1, "#6a6670", alpha=.7, clip=m, taper=(.2, .5))

HEADS = dict(climber=climber_head, man=man_head, woman=woman_head, grey=grey_head)
CLOTH = dict(climber=(JACKET, JACKET_SH), man=(MAN_KNIT, MAN_KNIT_SH), woman=(LIME, LIME_SH), grey=(COAT, COAT_SH))

def torso(p, hx, hy, r, col, shade, L, rd, rimc, ink=13, bottom=4.6, w=1.0, lean=0.0, rim_px=12, R=220, yaw_off=0.0, ao=.6):
    """the house bean torso under a head (chest-up shots run off the frame bottom)"""
    k = r * w; o = r * yaw_off
    tor = spline([(hx - r * .5 + lean * .2, hy + r * .8), (hx - k * 1.15 + o * .5, hy + r * 1.05), (hx - k * 1.32 + o, hy + r * 1.7),
                  (hx - k * 1.18 + o + lean, hy + r * bottom), (hx + k * 1.22 + o + lean, hy + r * bottom), (hx + k * 1.36 + o, hy + r * 1.7),
                  (hx + k * 1.15 + o * .5, hy + r * 1.05), (hx + r * .5 + lean * .2, hy + r * .82)], t=.8)
    m = form(p, tor, col, light=L, shade=shade, core=.1, grad=.8, bounce="#5a5a7a", rim=rimc, rim_dir=rd, rim_px=rim_px,
             ink=ink, ao=ao, ao_r=24, R=R)
    return m.full(), tor

def dressed(p, who, hx, hy, r, yaw, pitch, spec, L, rd, rimc="#ffe0c0", ink=12, bottom=6.5, head=True, w=1.0, lean=0.0):
    """chest-up body in its costume, then the head. Returns the body mask.
       climber  leaf-green zip jacket: stand collar, zip with a pull, chest pocket, a grey tee at the neck
       man      olive-brown crew-neck jumper: ribbed neck, cable knit, a worn elbow patch is left to the arms
       woman    pale lime cardigan open over a cream top, buttons, ribbed edges, a fine chain
       grey     grey wool coat: lapels, buttons, a dusty-red scarf at the neck"""
    col, shd = CLOTH[who]; lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45) + lean * .3
    bm, tor = torso(p, hx, hy, r, col, shd, L, rd, rimc, ink=ink, bottom=bottom, w=w * (1.18 if who == "man" else 1.0), lean=lean,
                    rim_px=12, R=260, yaw_off=.12 * lat)
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(shd, col, .4), n=10, r=(40, 110), a=.2, seed=len(who))
    if who == "climber":
        tee = poly([(fx - r * .32, hy + r * .84), (fx + r * .32, hy + r * .84), (fx + r * .2, hy + r * 1.3), (fx - r * .2, hy + r * 1.3)])
        form(p, tee, "#8a8a92", light=L, shade="#3a3a44", core=.1, ink=5, R=8, clip=bm)
        for sg in (-1, 1):    # stand collar, open at the throat
            cl = poly([(fx + sg * r * .12, hy + r * 1.2), (fx + sg * r * .66, hy + r * .78), (fx + sg * r * .74, hy + r * 1.04), (fx + sg * r * .18, hy + r * 1.46)])
            form(p, cl, mix(JACKET, "#ffffff", .1), light=L, shade=JACKET_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=10, clip=bm)
        p.stroke([(fx, hy + r * 1.35), (fx + lat * 4, 1990)], 7, 7, "#24301c", alpha=.9, clip=bm, taper=(0, 0))          # zip
        form(p, poly([(fx - 7, hy + r * 1.5), (fx + 7, hy + r * 1.5), (fx + 6, hy + r * 1.85), (fx - 6, hy + r * 1.85)]), ORANGE, light=L, shade=ORANGE_SH, spec=(.4, 6), ink=3, R=3)
        px_ = fx - lat * r * .72
        p.stroke([(px_ - r * .32, hy + r * 1.95), (px_ + r * .3, hy + r * 1.9)], 5, 5, mix(JACKET, "#000000", .5), clip=bm)
        p.stroke([(px_ - r * .3, hy + r * 1.95), (px_ - r * .3, hy + r * 2.4)], 4, 4, mix(JACKET, "#000000", .45), alpha=.7, clip=bm)
        p.stroke([(px_ + r * .28, hy + r * 1.9), (px_ + r * .28, hy + r * 2.35)], 4, 4, mix(JACKET, "#000000", .45), alpha=.7, clip=bm)
        for sg in (-1, 1):   # seam from the collar over the shoulder
            p.stroke([(hx + sg * r * .5, hy + r * .95), (hx + sg * r * .95, hy + r * 1.35), (hx + sg * r * 1.2, hy + r * 1.9)], 4, 4, mix(JACKET, "#000000", .5), alpha=.55, clip=bm, taper=(0, 0))
        K.folds(p, bm, [[(hx - r * .9, hy + r * 2.0), (hx - r * .5, hy + r * 2.6)], [(hx + r * .9, hy + r * 2.3), (hx + r * .5, hy + r * 3.0)]],
                w=r * .22, dark="#04140a", lit="#c8f0b0", a=.45, blur=10, light2=(1, -.3))
    elif who == "man":
        nk = spline([(fx - r * .55, hy + r * .82), (fx, hy + r * 1.12), (fx + r * .55, hy + r * .82)], closed=False)
        p.stroke([(fx - r * .62, hy + r * .8), (fx, hy + r * 1.14), (fx + r * .62, hy + r * .8)], r * .2, r * .2, mix(MAN_KNIT, "#000000", .12), clip=bm, taper=(.1, .1))
        for k in range(-6, 7):
            t = k / 6.0; x = fx + t * r * .58; y = hy + r * (.8 + .32 * (1 - t * t))
            p.stroke([(x, y - r * .08), (x, y + r * .08)], 3, 3, mix(MAN_KNIT, "#000000", .45), alpha=.6, clip=bm, taper=(0, 0))
        K.knit(p, bm, (int(hx - 1.8 * r), int(hy + r * 1.2), int(hx + 1.8 * r), 1920), mix(MAN_KNIT_SH, "#000000", .2), step=int(r * .2), a=.35)
        K.folds(p, bm, [[(hx - r * 1.1, hy + r * 2.0), (hx - r * .7, hy + r * 2.7)], [(hx + r * 1.0, hy + r * 2.3), (hx + r * .6, hy + r * 3.0)]],
                w=r * .22, dark="#140c04", lit="#f0e0b0", a=.45, blur=10, light2=(1, -.3))
    elif who == "woman":
        tee = poly([(fx - r * .48, hy + r * .85), (fx + r * .48, hy + r * .85), (fx + r * .42, 1990), (fx - r * .42, 1990)])
        form(p, tee, TOP_W, light=L, shade=TOP_W_SH, core=.1, ink=6, R=20, clip=bm)
        p.stroke([(fx - r * .42, hy + r * .88), (fx, hy + r * 1.1), (fx + r * .42, hy + r * .88)], r * .06, r * .06, mix(TOP_W, "#000000", .2), clip=bm, taper=(.2, .2))
        p.stroke([(fx - r * .3, hy + r * .95), (fx, hy + r * 1.32), (fx + r * .3, hy + r * .95)], 3, 3, "#e8c86a", clip=bm)
        K.knit(p, bm, (int(hx - 1.6 * r), int(hy + r), int(hx + 1.6 * r), 1920), LIME_SH, step=int(r * .15), a=.25)
        for sg in (-1, 1):
            edge = [(fx + sg * r * .5, hy + r * .85), (fx + sg * r * .46, 1990)]
            p.stroke(edge, r * .14, r * .14, mix(LIME, "#000000", .08), clip=bm, taper=(0, 0))
            p.stroke(edge, 3, 3, mix(LIME, "#000000", .45), clip=bm, taper=(0, 0))
            if sg == lat:
                for k in range(3):
                    form(p, ellipse(fx + sg * r * .47, hy + r * (1.6 + .75 * k), r * .06, r * .06), "#f4f0e0", light=L, shade="#9a9478", spec=(.5, 6), ink=3, R=4, clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.0), (hx - r * .6, hy + r * 2.7)], [(hx + r * .95, hy + r * 2.3), (hx + r * .6, hy + r * 3.0)]],
                w=r * .22, dark="#1a2008", lit="#fbffe0", a=.45, blur=10, light2=(1, -.3))
    elif who == "grey":
        sc = spline([(hx - r * .75, hy + r * .72), (hx, hy + r * 1.08), (hx + r * .75, hy + r * .72), (hx + r * .8, hy + r * 1.1), (hx, hy + r * 1.45), (hx - r * .8, hy + r * 1.1)], t=.7)
        form(p, sc, SCARF, light=L, shade=SCARF_SH, core=.12, rim=rimc, rim_dir=rd, rim_px=5, ink=8, R=30)
        for sg in (-1, 1):   # lapels
            lp = poly([(fx + sg * r * .1, hy + r * 1.4), (fx + sg * r * .78, hy + r * 1.0), (fx + sg * r * .66, hy + r * 1.75), (fx + sg * r * .14, hy + r * 2.5)])
            form(p, lp, mix(COAT, "#ffffff", .08), light=L, shade=COAT_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=12, clip=bm)
        for k in range(3):
            form(p, ellipse(fx + lat * r * .28, hy + r * (2.7 + .7 * k), r * .07, r * .07), "#2a2a30", light=L, shade="#0a0a0c", spec=(.5, 6), ink=3, R=4, clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)]],
                w=r * .22, dark="#04040e", lit="#e0e0f0", a=.45, blur=10, light2=(1, -.3))
    if bottom > 5:
        K.folds(p, bm, [[(hx - r * .7, hy + r * 4.9), (hx - r * .45, hy + r * 5.9)], [(hx + r * .55, hy + r * 5.1), (hx + r * .3, hy + r * 6.2)]],
                w=r * .2, dark=mix(shd, "#000000", .5), lit=mix(col, "#ffffff", .6), a=.4, blur=10, light2=(1, -.3))
    if head:
        HEADS[who](p, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink, rimc=rimc)
    return bm

def arm(p, who, sh, hand, L, rd, rimc, hr, ink=12, w=None, bend=.18):
    return K.arm(p, sh, hand, CLOTH[who][0], L, hr, rim=rimc, rim_dir=rd, ink=ink, w=w, bend=bend)

def ball_hand(p, x, y, r, L, rd, rimc, ink=11):
    return D.ball_hand(p, x, y, r, col=SKIN, light=L, shade=SKIN_SH, rim=rimc, rim_dir=rd, ink=ink)

def shoe(p, x, y, s, ang, L, rd, rimc, ink=9):
    """an orange trainer (sole toward (x, y)), s = length, turned by ang degrees"""
    t = math.radians(ang); cs, sn = math.cos(t), math.sin(t)
    R_ = lambda u, v: (x + u * cs - v * sn, y + u * sn + v * cs)
    up = spline([R_(-s * .5, 0), R_(-s * .48, -s * .32), R_(-s * .1, -s * .36), R_(s * .3, -s * .22), R_(s * .5, -s * .08), R_(s * .5, 0)], t=.6)
    form(p, up, ORANGE, light=L, shade=ORANGE_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=5, ink=ink, R=s * .15)
    p.stroke([R_(-s * .52, s * .02), R_(s * .52, s * .02)], s * .1, s * .1, "#f4ece0", taper=(.1, .1))
    for k in range(3):
        p.stroke([R_(-s * .05 + k * s * .1, -s * .3 + k * s * .04), R_(s * .02 + k * s * .1, -s * .2 + k * s * .04)], 3, 3, "#fff4e0", alpha=.8, taper=(0, 0))



# ====================================================================== the people's pit at dawn (A's wet ochre-teal earth at person scale)
EARTH = ["#8a6e48", "#6e6a52", "#7c5e40", "#5e6a5a", "#8a7450"]       # ochre / teal-olive strata (the frogs' pit, bigger)
DAWN_SKY = [(0, "#a8a8d0"), (.5, "#d6bed0"), (1, "#f2ccb4")]         # lilac over peach (the sun still under the rim)
DAWN_DEEP = "#262a48"

def earth_tex(p, clip, box, seed=0, scale=1.0, strata=None, roots=8, stones=40, cool=0.0, deep=None):
    """wet earth: mottled strata, pebbles, root threads, damp dark streaks. strata: list of polylines (bands follow them)"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    K.mottle(p, clip, box, "#3a3040", n=int(26 * scale), r=(40 * scale, 140 * scale), a=.22, seed=seed)
    for i, pts in enumerate(strata or []):
        col = EARTH[(i + seed) % len(EARTH)]
        p.stroke(pts, 26 * scale, 34 * scale, mix(col, "#2a2a40", cool), alpha=.55, clip=clip, blur=6 * scale, taper=(.1, .1))
        p.stroke(pts, 3 * scale, 3 * scale, "#2a2018", alpha=.45, clip=clip, taper=(.1, .1))
    for _ in range(stones):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(6, 22) * scale
        p.flat(ellipse(x + rr * .2, y + rr * .3, rr, rr * .7), "#1e1a20", alpha=.35, clip=clip, blur=2)
        p.flat(ellipse(x, y, rr, rr * .7, r_.uniform(-30, 30)), mix("#a8987a", "#6a7080", r_.uniform(0, .6)), alpha=.9, clip=clip)
        p.flat(ellipse(x - rr * .3, y - rr * .25, rr * .35, rr * .2), "#f0e8d8", alpha=.35, clip=clip)
        p.ink(ellipse(x, y, rr, rr * .7), 2 * scale, "#2a2024", alpha=.7, clip=clip)
    for _ in range(roots):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); L_ = r_.uniform(60, 200) * scale; a = r_.uniform(0, 6.28)
        pts = [(x, y), (x + math.cos(a) * L_ * .5 + r_.uniform(-20, 20), y + math.sin(a) * L_ * .5 + r_.uniform(-20, 20)), (x + math.cos(a + .4) * L_, y + math.sin(a + .4) * L_)]
        p.stroke(pts, 7 * scale, 1.5, "#4a3424", alpha=.85, clip=clip, taper=(.1, .8))
        p.stroke([(px + 2, py - 2) for px, py in pts], 2 * scale, 1, "#c8a880", alpha=.45, clip=clip, taper=(.1, .8))
    for _ in range(int(14 * scale)):      # damp streaks running down
        x = r_.uniform(x0, x1); y = r_.uniform(y0, y1)
        p.stroke([(x, y), (x + r_.uniform(-6, 6), y + r_.uniform(40, 140) * scale)], 6 * scale, 1, "#1a1828", alpha=.25, clip=clip, blur=2, taper=(.3, .6))

def grass_fringe(p, pts, L, rd, rimc, h=40, n=120, col="#4e6a3a", seed=0, out=(0, -1), alpha=1.0):
    """a fringe of grass blades along a polyline, pointing along out (the side away from the pit)"""
    r_ = np.random.default_rng(seed); sp = D.sample_spline(pts, n)
    for x, y, tx, ty in sp:
        for _ in range(2):
            hh = h * r_.uniform(.5, 1.3); lean = r_.uniform(-.5, .5)
            ox, oy = out
            tip = (x + (ox + lean * -oy) * hh, y + (oy + lean * ox) * hh)
            c = mix(col, "#c8d890", r_.uniform(0, .35))
            p.stroke([(x, y), ((x + tip[0]) / 2, (y + tip[1]) / 2), tip], max(3, h * .12), 1, c, alpha=alpha, taper=(0, .9))

def dawn_sky(p, shape, p0, p1, clouds=True, seed=0, warm=0.0):
    stops = [(t, mix(c, "#ffc890", warm * (t ** 1.5))) for t, c in DAWN_SKY]
    m = p.grad(shape, stops, p0, p1)
    if clouds:
        r_ = np.random.default_rng(seed); x0, y0, x1, y1 = m.box
        for _ in range(7):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, (y0 + y1) / 2)
            w = r_.uniform(120, 260)
            p.flat(ellipse(x, y, w, w * .16), mix("#f6e4e0", "#ffe0b0", warm), alpha=.55, blur=10, clip=m.full())
            p.flat(ellipse(x + 20, y + w * .07, w * .8, w * .08), "#b8a8c8", alpha=.35, blur=8, clip=m.full())
    return m

def worm_rim(cx, cy, rx, ry, seed=0, n=90):
    """the pit's mouth seen from its floor: an irregular ring (polar wobble), screen points"""
    r_ = np.random.default_rng(seed); ph = r_.uniform(0, 6.28, 4)
    pts = []
    for k in range(n):
        a = k / n * 6.283
        w = 1 + .035 * math.sin(3 * a + ph[0]) + .02 * math.sin(7 * a + ph[1]) + .012 * math.sin(13 * a + ph[2])
        pts.append((cx + rx * w * math.cos(a), cy + ry * w * math.sin(a)))
    return pts

def pit_from_floor(sky, wall, cx, cy, rx, ry, L, rd, rimc, seed=4, sun_line=0.0):
    """42: looking straight up the people's pit. sky: plane for the pale dawn disc; wall: the earth ring IN FRONT of the
    people at the rim (paint it after them). The strata are rings round the mouth, wider apart toward the lens; the earth
    is lit by the sky at the lip and falls to blue-violet toward the lens."""
    rim = worm_rim(cx, cy, rx, ry, seed)
    dawn_sky(sky, poly([(-60, -60), (1140, -60), (1140, 1980), (-60, 1980)]), (cx, cy - ry), (cx, cy + ry), seed=seed)
    sky.flat(ellipse(cx, cy + ry * .1, rx * .8, ry * .7), "#fff0e4", alpha=.3, blur=90)
    ring = D.path_diff(poly([(-80, -80), (1160, -80), (1160, 2000), (-80, 2000)]), poly(rim))
    m = wall.grad(ring, [(0, "#9a8462"), (.3, "#7a6a50"), (1, "#4e4a44")], (cx, cy - ry * .2), (cx, cy + ry * 3.6))
    wm = m.full()
    strata = []
    for k, s in enumerate((1.05, 1.12, 1.21, 1.33, 1.49, 1.7, 1.97, 2.32, 2.8, 3.4)):
        strata.append([(cx + (x - cx) * s, cy + (y - cy) * s * (1 + .025 * k)) for x, y in rim[::3]] + [(cx + (rim[0][0] - cx) * s, cy + (rim[0][1] - cy) * s * (1 + .025 * k))])
    r_ = np.random.default_rng(seed)
    for i, pts in enumerate(strata):          # wide soft bands of ochre / teal-olive earth, a dark seam under each
        col = EARTH[(i + seed) % len(EARTH)]; wdt = 30 + 16 * i
        wall.stroke(pts, wdt, wdt, col, alpha=.7, clip=wm, blur=8 + 2 * i, taper=(0, 0))
        wall.stroke([(x * 1.0, y + wdt * .45) for x, y in pts], 4 + i * .6, 4 + i * .6, "#2a2018", alpha=.5, clip=wm, blur=1.5, taper=(0, 0))
        wall.stroke([(x, y - wdt * .4) for x, y in pts], 3 + i * .4, 3 + i * .4, "#e8d0b0", alpha=.22, clip=wm, blur=1.5, taper=(0, 0))
    K.mottle(wall, wm, (0, 0, W, H), "#3a3040", n=40, r=(50, 160), a=.25, seed=seed)
    for _ in range(46):     # stones sitting in the strata, bigger toward the lens
        k = r_.integers(0, len(strata)); pts = strata[k]; x, y = pts[r_.integers(0, len(pts))]
        rr = (8 + 3.5 * k) * r_.uniform(.6, 1.4)
        wall.flat(ellipse(x + rr * .2, y + rr * .35, rr, rr * .6), "#1e1a20", alpha=.4, clip=wm, blur=2)
        wall.flat(ellipse(x, y, rr, rr * .62, r_.uniform(-30, 30)), mix("#b8a888", "#707888", r_.uniform(0, .6)), clip=wm)
        wall.flat(ellipse(x - rr * .3, y - rr * .25, rr * .4, rr * .18), "#fff4e4", alpha=.4, clip=wm)
        wall.ink(ellipse(x, y, rr, rr * .62), 2.5, "#2a2024", alpha=.8, clip=wm)
    for k in range(30):      # roots hanging from near the lip toward the lens (radial), with root hairs
        a = r_.uniform(0, 6.28); s0 = r_.uniform(1.0, 1.15); s1 = s0 + r_.uniform(.3, .9)
        p0 = (cx + rx * s0 * math.cos(a), cy + ry * s0 * math.sin(a)); a1 = a + r_.uniform(-.2, .2)
        p1 = (cx + rx * s1 * math.cos(a1), cy + ry * s1 * math.sin(a1))
        pm = ((p0[0] + p1[0]) / 2 + r_.uniform(-30, 30), (p0[1] + p1[1]) / 2 + r_.uniform(-30, 30))
        wdt = r_.uniform(6, 14) * s0
        wall.stroke([p0, pm, p1], wdt, 1.5, "#3a2818", clip=wm, taper=(.05, .85))
        wall.stroke([(p0[0] - 2, p0[1] - 2), (pm[0] - 2, pm[1] - 2), (p1[0] - 2, p1[1] - 2)], wdt * .3, 1, "#d8b890", alpha=.5, clip=wm, taper=(.05, .85))
    # depth: the earth falls to blue-violet toward the lens (the pit floor's cold), lit pale at the lip by the sky
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    t = np.clip((d - 1.0) / 1.9, 0, 1) ** .8
    deep = np.array(D.C(DAWN_DEEP), np.float32)
    wall.rgb = wall.rgb * (1 - t[..., None] * .62) + deep * wall.a[..., None] * t[..., None] * .62 * .6
    lip = np.exp(-((d - 1.0) / .09) ** 2) * wall.a
    wall.rgb = wall.rgb + (np.array(D.C("#dcd4e8"), np.float32) * wall.a[..., None] - wall.rgb) * (lip[..., None] * .45)
    # moss at the lip, and grass clumps against the sky
    wall.stroke(rim + [rim[0]], 30, 30, "#4e6640", alpha=.8, clip=wm, blur=5, taper=(0, 0))
    for (x, y) in rim[::2]:
        a = math.atan2(y - cy, x - cx)
        for _ in range(4):
            hh = r_.uniform(16, 40); lean = r_.uniform(-.5, .5)
            tip = (x - math.cos(a + lean) * hh, y - math.sin(a + lean) * hh)
            wall.stroke([(x + math.cos(a) * 8, y + math.sin(a) * 8), tip], 7, 1, mix("#2a3828", "#5a6e4c", r_.uniform(0, .6)), taper=(0, .9))
    wall.ink(poly(rim), 7, (.16, .14, .2), alpha=.9)
    return dict(rim=rim, wall_mask=wm)


def earth_wall(p, box, seed=0, horiz=True, scale=1.0, top_col="#8a7656", bot_col="#2a2c44", vp=None, n=9, grass_top=None):
    """a flat earth wall (seen side-on or from above): horizontal strata (fanning to vp when given), mottle, stones,
    roots, damp streaks; falls to blue-violet toward bot. Returns the wall mask."""
    x0, y0, x1, y1 = box
    m = p.grad(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), [(0, top_col), (1, bot_col)], (0, y0), (0, y1))
    wm = m.full(); r_ = np.random.default_rng(seed)
    ys = np.cumsum(r_.uniform(.6, 1.4, n)); ys = y0 + (ys - ys[0]) / (ys[-1] - ys[0] + 1e-6) * (y1 - y0) * .95 + 20
    strata = []
    for i, y in enumerate(ys):
        pts = [(x, y + 14 * math.sin(x / 140 + i * 1.7) + 8 * math.sin(x / 53 + i)) for x in np.linspace(x0 - 40, x1 + 40, 24)]
        strata.append(pts)
        col = EARTH[(i + seed) % len(EARTH)]; wdt = 40 * scale * r_.uniform(.7, 1.4)
        p.stroke(pts, wdt, wdt, col, alpha=.5, clip=wm, blur=10 * scale, taper=(0, 0))
        p.stroke([(x, yy + wdt * .5) for x, yy in pts], 4 * scale, 4 * scale, "#22180f", alpha=.45, clip=wm, blur=1.5, taper=(0, 0))
        p.stroke([(x, yy - wdt * .45) for x, yy in pts], 3 * scale, 3 * scale, "#f0d8b8", alpha=.2, clip=wm, blur=1.5, taper=(0, 0))
    K.mottle(p, wm, box, "#3a3040", n=int(30 * scale), r=(50 * scale, 160 * scale), a=.25, seed=seed)
    for _ in range(int(40 * scale)):
        i = r_.integers(0, len(strata)); pts = strata[i]; x, y = pts[r_.integers(0, len(pts))]
        x += r_.uniform(-40, 40); rr = r_.uniform(8, 24) * scale
        p.flat(ellipse(x + rr * .2, y + rr * .35, rr, rr * .6), "#1e1a20", alpha=.4, clip=wm, blur=2)
        p.flat(ellipse(x, y, rr, rr * .62, r_.uniform(-30, 30)), mix("#b8a888", "#707888", r_.uniform(0, .6)), clip=wm)
        p.flat(ellipse(x - rr * .3, y - rr * .25, rr * .4, rr * .18), "#fff4e4", alpha=.4, clip=wm)
        p.ink(ellipse(x, y, rr, rr * .62), 2.5 * scale, "#2a2024", alpha=.8, clip=wm)
    for _ in range(int(12 * scale)):
        x = r_.uniform(x0, x1); y = r_.uniform(y0, y0 + (y1 - y0) * .7); L_ = r_.uniform(80, 260) * scale
        pts = [(x, y), (x + r_.uniform(-50, 50), y + L_ * .5), (x + r_.uniform(-80, 80), y + L_)]
        w0 = r_.uniform(6, 13) * scale
        p.stroke(pts, w0, 1.5, "#3a2818", clip=wm, taper=(.05, .85))
        p.stroke([(a - 2, b - 2) for a, b in pts], w0 * .3, 1, "#d8b890", alpha=.5, clip=wm, taper=(.05, .85))
    for _ in range(int(18 * scale)):
        x = r_.uniform(x0, x1); y = r_.uniform(y0, y1)
        p.stroke([(x, y), (x + r_.uniform(-6, 6), y + r_.uniform(60, 180) * scale)], 7 * scale, 1, "#1a1828", alpha=.22, clip=wm, blur=2, taper=(.3, .6))
    if grass_top is not None:
        grass_fringe(p, grass_top, None, None, None, h=46 * scale, n=90, seed=seed)
    return wm

def soft_heads(p, items, L, rd, rimc):
    """soft shapes of the three at the rim (45): ball heads in their colours, mouths open/closed, no detail"""
    for (who, x, y, r, mouth) in items:
        col = C3 = CLOTH[who][0]
        form(p, ellipse(x, y + r * 1.25, r * 1.4, r * .6), col, light=L, shade=CLOTH[who][1], core=.1, rim=rimc, rim_dir=rd, rim_px=6, ink=6, R=60)
        HEADS[who](p, x, y, r, 0, 18, dict(eyes="open", lid=.4, brows="calm", mouth=mouth, look=(0, .6), mouth_lat=-32), L, rd, ink=6, rimc=rimc)


# ====================================================================== the rim at afterglow / the forest (painted 2D sets that match A's pit palette)
AFTER_SKY = [(0, "#8e86b0"), (.45, "#d8a8b4"), (.8, "#f2c09a"), (1, "#f8d4a8")]

def tree_line(p, y, seed=0, col="#6e6488", h=(120, 260), n=16, alpha=1.0, blur=3):
    """a soft line of tree crowns and trunks against the sky (far, hazy)"""
    r_ = np.random.default_rng(seed)
    for k in range(n):
        x = -80 + k * (1240 / n) + r_.uniform(-30, 30); hh = r_.uniform(*h)
        p.flat(poly([(x - 9, y), (x + 9, y), (x + 6, y - hh * .7), (x - 6, y - hh * .7)]), mix(col, "#000000", .15), alpha=alpha, blur=blur)
        for j in range(4):
            p.flat(ellipse(x + r_.uniform(-50, 50), y - hh * r_.uniform(.6, 1.0), r_.uniform(50, 90), r_.uniform(40, 70)), col, alpha=alpha, blur=blur)
    p.flat(poly([(-60, y - 30), (1140, y - 30), (1140, y + 400), (-60, y + 400)]), col, alpha=alpha, blur=blur)

def moss_ground(p, top, seed=0, near=1980, base=("#7a8a4a", "#4e6034", "#2e3a28"), litter=60, lip=None):
    """mossy ground from the line `top` (list of points) to the bottom: gradient, clumps, leaf litter, twigs; lip: dark pit edge"""
    shp = poly(top + [(1140, 2000), (-60, 2000)])
    y0 = min(y for x, y in top)
    m = p.grad(shp, [(0, base[0]), (.35, base[1]), (1, base[2])], (0, y0), (0, near)).full()
    r_ = np.random.default_rng(seed)
    for _ in range(140):
        x, y = r_.uniform(-40, 1120), r_.uniform(y0, near); s = .4 + (y - y0) / (near - y0 + 1)
        p.flat(ellipse(x, y, 60 * s, 22 * s), mix(base[1], "#a8b868", r_.uniform(0, .5)), alpha=.5, blur=6 * s, clip=m)
    for _ in range(litter):
        x, y = r_.uniform(-40, 1120), r_.uniform(y0 + 20, near); s = .4 + 1.2 * (y - y0) / (near - y0 + 1)
        col = mix("#b8743a", "#e0a850", r_.uniform(0, 1))
        a = r_.uniform(0, 180)
        form(p, ellipse(x, y, 34 * s, 14 * s, a), col, light=(-.3, -.6, .7), shade=mix(col, "#3a2010", .55), core=.1, ink=3 * s, R=8 * s, clip=m)
        p.stroke([(x - 30 * s * math.cos(math.radians(a)), y - 30 * s * math.sin(math.radians(a))), (x + 30 * s * math.cos(math.radians(a)), y + 30 * s * math.sin(math.radians(a)))],
                 2 * s, 1, mix(col, "#3a2010", .6), alpha=.7, clip=m)
    for _ in range(250):
        x, y = r_.uniform(-40, 1120), r_.uniform(y0, near); s = .3 + (y - y0) / (near - y0 + 1)
        p.stroke([(x, y), (x + r_.uniform(-6, 6), y - 20 * s)], 3 * s + 1, 1, mix("#3a4a24", "#b8c878", r_.uniform(0, .7)), alpha=.8, clip=m, taper=(0, .9))
    return m

def fern(p, base, tip, w=60, col="#4a6a30", seed=0, alpha=1.0, blur=0):
    """one fern frond: a curved rachis with paired leaflets"""
    r_ = np.random.default_rng(seed); (x0, y0), (x1, y1) = base, tip
    mid = ((x0 + x1) / 2 + (y1 - y0) * .15, (y0 + y1) / 2)
    sp = D.sample_spline([base, mid, tip], 24)
    q = Plane()
    for i, (x, y, tx, ty) in enumerate(sp[1:], 1):
        t = i / len(sp); L_ = w * (1 - t) ** .7 * (.4 + .6 * math.sin(t * math.pi) ** .3)
        for sg in (-1, 1):
            nx, ny = -ty * sg, tx * sg
            q.flat(spline([(x, y), (x + nx * L_ * .6 + tx * L_ * .2, y + ny * L_ * .6 + ty * L_ * .2 - 2), (x + nx * L_ + tx * L_ * .45, y + ny * L_ + ty * L_ * .45),
                           (x + nx * L_ * .5 + tx * L_ * .05, y + ny * L_ * .5 + ty * L_ * .05 + 4)], t=.8), mix(col, "#c8e090", r_.uniform(0, .25)))
    q.stroke([base, mid, tip], w * .08, 2, mix(col, "#000000", .3), taper=(0, .8))
    if blur:
        q.rgb = cv2.GaussianBlur(q.rgb, (0, 0), blur); q.a = cv2.GaussianBlur(q.a, (0, 0), blur)
    q.rgb *= alpha; q.a *= alpha
    p.rgb = q.rgb + p.rgb * (1 - q.a[..., None]); p.a = q.a + p.a * (1 - q.a)


# ====================================================================== the forest floor at fern height (1, 47) and the oak leaf (2, 3; B 16)
GOLD_SKY = [(0, "#c89a7a"), (.45, "#f0c080"), (.8, "#ffe0a0"), (1, "#fff0c4")]
SUNRISE_SKY = [(0, "#a8a0c8"), (.45, "#f0b8a0"), (.8, "#ffd8a0"), (1, "#fff0c8")]

def forest_back(p, horizon=900, sun=(260, 330), sky=GOLD_SKY, seed=1, trunk_col="#7a5a6a", far_col="#c09078"):
    """the static back of the forest at fern height: sky, the low sun, far crowns, trunks and fern stems against the light"""
    p.grad(poly([(-60, -60), (1140, -60), (1140, horizon + 120), (-60, horizon + 120)]), sky, (0, 0), (0, horizon))
    p.flat(ellipse(sun[0], sun[1], 330, 260), "#fff4d0", alpha=.55, blur=90)
    tree_line(p, horizon - 30, seed=seed, col=far_col, h=(260, 520), n=12, alpha=.55, blur=10)
    r_ = np.random.default_rng(seed)
    for k in range(9):          # trunks, violet in the haze, thicker nearer
        x = -40 + k * 150 + r_.uniform(-40, 40); w = r_.uniform(26, 70)
        if abs(x - sun[0]) < 90: x += 180
        col = mix(trunk_col, far_col, r_.uniform(.1, .5))
        p.flat(poly([(x - w / 2, horizon + 20), (x + w / 2, horizon + 20), (x + w * .38, -80), (x - w * .38, -80)]), col, alpha=.9, blur=3)
        p.stroke([(x + w * .36, horizon + 10), (x + w * .28, -80)], 4, 3, "#ffd8a0", alpha=.45)
    for k in range(26):         # fern stems and fronds near the ground, back-lit
        x = r_.uniform(-40, 1120); hh = r_.uniform(90, 260)
        fern(p, (x, horizon + 40), (x + r_.uniform(-80, 80), horizon + 40 - hh), w=r_.uniform(30, 60),
             col=mix("#6a7a3a", "#b0a060", r_.uniform(0, .6)), seed=int(r_.integers(1e6)), alpha=.75, blur=2.5)

def forest_floor(p, ox=0.0, seed=7, horizon=900, near=1960, hole=None, palette=("#c8b068", "#7a8a3c", "#36441e"), litter=30):
    """the mossy floor from the horizon to the lens, in WORLD x (screen x = world x - ox): a wide strip can be drawn in tiles.
    hole = (world x0, world x1, y_far, y_near): the pit's black-umber mouth in the moss"""
    shp = poly([(-60, horizon), (1140, horizon), (1140, near + 40), (-60, near + 40)])
    m = p.grad(shp, [(0, palette[0]), (.25, palette[1]), (1, palette[2])], (0, horizon), (0, near)).full()
    r_ = np.random.default_rng(seed)
    X0, X1 = -300, 2700
    def s_of(y): return .15 + 1.6 * ((y - horizon) / (near - horizon)) ** 1.2
    for _ in range(420):
        x, y = r_.uniform(X0, X1), horizon + (near - horizon) * r_.uniform(0, 1) ** 1.5; s = s_of(y); sx = x - ox
        if sx < -200 or sx > 1280: continue
        p.flat(ellipse(sx, y, 70 * s, 20 * s), mix(palette[1], "#d8d080", r_.uniform(0, .6)), alpha=.55, blur=4 * s + 1, clip=m)
    for _ in range(litter * 3):
        x, y = r_.uniform(X0, X1), horizon + 10 + (near - horizon) * r_.uniform(0, 1) ** 1.4; s = s_of(y); sx = x - ox
        a = r_.uniform(0, 180); col = mix("#b8743a", "#e8b050", r_.uniform(0, 1))
        if sx < -100 or sx > 1180: continue
        form(p, ellipse(sx, y, 22 * s, 8 * s, a), col, light=(-.4, -.6, .7), shade=mix(col, "#3a2010", .55), core=.1, ink=1.6 * s, R=5 * s, clip=m)
    for _ in range(900):
        x, y = r_.uniform(X0, X1), horizon + (near - horizon) * r_.uniform(0, 1) ** 1.3; s = s_of(y); sx = x - ox
        if sx < -40 or sx > 1120: continue
        p.stroke([(sx, y), (sx + r_.uniform(-6, 6) * s, y - 26 * s)], 3 * s + 1, 1, mix("#4a5a24", "#e0d080", r_.uniform(0, .8)), alpha=.85, clip=m, taper=(0, .9))
    if hole is not None:
        x0, x1, yf, yn = hole; cx = (x0 + x1) / 2 - ox; rx = (x1 - x0) / 2; ry = (yn - yf) / 2; cy = (yf + yn) / 2
        if cx + rx > -100 and cx - rx < 1180:
            p.flat(ellipse(cx, cy, rx + 30, ry + 14), "#3a2c18", alpha=.6, blur=14)
            hm = p.grad(ellipse(cx, cy, rx, ry), [(0, "#5a3e22"), (.28, "#1e140c"), (1, "#060404")], (cx, cy - ry), (cx, cy + ry * .6))
            p.stroke([(cx - rx * math.cos(t), cy - ry * math.sin(t)) for t in np.linspace(.15, math.pi - .15, 30)], 5, 5, "#ffd890", alpha=.55)
            for k in range(60):          # grass on the near lip, black against the dark
                t = r_.uniform(.05, math.pi - .05); bx, by = cx - rx * math.cos(t), cy + ry * math.sin(t)
                p.stroke([(bx, by + 4), (bx + r_.uniform(-8, 8), by - r_.uniform(12, 34))], 4, 1, mix("#3a4a20", "#8a9a48", r_.uniform(0, .6)), taper=(0, .9))
    return m

def oak_leaf(p, x, y, s=1.0, ang=0.0, col="#d08a34", flip=1.0, light=(-.4, -.6, .7), rimc="#ffe0a0"):
    """the oak leaf: lobed outline, midrib, veins, short stem; flip < 1 squashes it across its midrib (tumbling)"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(u, v): return (x + (u * ca - v * flip * sa) * s, y + (u * sa + v * flip * ca) * s)
    lobes = [(0, 0), (-12, 14), (-30, 10), (-34, 24), (-52, 20), (-58, 34), (-76, 26), (-86, 30), (-100, 14), (-108, 0)]
    up = [T(u, v) for u, v in lobes]; dn = [T(u, -v) for u, v in lobes[::-1]]
    shp = spline(up + dn[1:], t=.6, closed=True)
    form(p, shp, col, light=light, shade=mix(col, "#5a2a10", .55), core=.12, ink=3 * s, R=8 * s, rim=rimc, rim_px=4 * s)
    p.stroke([T(12, 0), T(-104, 0)], 3 * s, 1.5 * s, mix(col, "#4a2008", .5), alpha=.8)
    for u in (-24, -46, -70, -90):
        for sg in (-1, 1): p.stroke([T(u + 8, 0), T(u - 4, sg * 18)], 1.6 * s, 1, mix(col, "#4a2008", .45), alpha=.6)
