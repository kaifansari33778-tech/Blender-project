"""cast_C.py - Artist C's helpers for crab_pulls shots 21-33 (the people section).

Imports crab_cast (Artist B's cast library, read only) and adds:
  kept states      every drawing of a shot is painted once with depthlight Planes, finished with the shot-18 light pass and a
                   FIXED grade (the same black point and gamma for every state of a shot, so swaps never flicker), and kept on
                   disk (build/cache_C/) as an opaque full frame or a trimmed RGBA sprite; per frame the shot only places images
  head_view()      yaw / pitch / roll of a ball head seen by a Cam (top-down and high views: draw upright, roll the raster)
  rust_claw()      the puller's claw (crab_cast.Crab._claw, CRAB_LOOKS['puller']) coming out of a sleeve: carcinization
  stalks()         eye stalks growing clean out of the top of a ball head (rust stalk, crab eye bulb, puller lid)
  sleeve()         a sleeve tube with no hand (for the claw)
  person parts     torso(), hero/friend/uncle/aunt heads with their hair, caps, moustache, bun
  speech_sprite()  the spoken line (caption font, dark edge, soft drop) as a screen-fixed sprite
No grain. Light: the source behind the figures, glow, rays, haze, rim, bloom; faces stay white."""
import sys, os, math, hashlib, json
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import crab_cast as K
from crab_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_C"); os.makedirs(CACHE, exist_ok=True)
SKIN, SKIN_SH = K.SKIN, K.SKIN_SH
PULLER = K.CRAB_LOOKS["puller"]

# ------------------------------------------------------------------ cast colours (sheet_people.jpg, shot list cast)
HERO_HAIR = "#2a1e1a"
TEE, TEE_SH = "#3c5e6e", "#14222a"
SHIRT, SHIRT_SH = "#ece8e0", "#9a96a4"
TIE = "#2e4a7a"
JUMPER, JUMPER_SH = "#5e7a56", "#243222"        # green jumper (reading, the stack)
LACE = "#f08a2a"                                 # the one warm accent: orange laces
HOOD, HOOD_SH = "#6e3e50", "#28141e"            # friend: maroon hoodie
CAP_NAVY = "#2c3442"
FRIEND_HAIR = "#1e1614"
UNCLE_CAP = "#5a5a62"
COAT, COAT_SH = "#7a6e44", "#33301c"            # uncle: olive coat
MOUST = "#5a4a44"
AUNT_HAIR = "#2a1e1e"
TOP_M, TOP_M_SH = "#9a4a6a", "#4a1a30"          # aunt: magenta top
SHAWL, SHAWL_SH = "#d8a448", "#7a5420"


# ------------------------------------------------------------------ the kept-image cache
_SRC = [os.path.join(HERE, n) for n in ("crab_cast.py", "cast_C.py")] + [os.path.join(K.KIT, "depthlight.py")]
def _stamp():
    return "|".join("%d" % int(os.path.getmtime(f)) for f in _SRC if os.path.exists(f))

def _key(name, args):
    return name + "_" + hashlib.sha1(repr((name, sorted(args.items()) if isinstance(args, dict) else args, _stamp())).encode()).hexdigest()[:14]

def to_skia(rgba8):
    """uint8 RGBA (straight alpha) -> premultiplied raster skia image"""
    a = rgba8[..., 3:4].astype(np.float32) / 255
    pm = rgba8.copy(); pm[..., :3] = (rgba8[..., :3].astype(np.float32) * a + .5).astype(np.uint8)
    img = skia.Image.fromarray(np.ascontiguousarray(pm), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return img.makeRasterImage() or img

_MEM = {}
def kept(name, fn, deps=(), **args):
    """fn(**args) -> dict(name -> uint8 RGBA array or (array, (x0, y0))) painted once, kept on disk as PNG.
    deps: the shot file's functions the drawing depends on (their source is part of the key). Returns {name: (skia image, (x0, y0))}."""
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
    res = fn(); meta = {}   # args only key the drawing
    for nm, v in res.items():
        arr, (x0, y0) = (v if isinstance(v, tuple) else (v, (0, 0)))
        if arr.shape[2] == 3: arr = np.dstack([arr, np.full(arr.shape[:2], 255, np.uint8)])
        f_ = "%s_%s.png" % (k, nm)
        tmp = os.path.join(CACHE, "tmp_%d_%s" % (os.getpid(), f_))
        cv2.imwrite(tmp, cv2.cvtColor(arr, cv2.COLOR_RGBA2BGRA)); os.replace(tmp, os.path.join(CACHE, f_))
        meta[nm] = (f_, int(x0), int(y0)); out[nm] = (to_skia(arr), (int(x0), int(y0)))
    tmp = idx + ".%d.tmp" % os.getpid(); json.dump(meta, open(tmp, "w")); os.replace(tmp, idx)
    _MEM[k] = out; return out


# ------------------------------------------------------------------ the finish: the shot-18 light pass + a fixed grade
def grade_params(img, median=34.0):
    """grade18's black point and gamma for this picture (computed once per shot on its first state)"""
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(K.Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(K.Lstar(x)) - median) < 1.0: break
    return (b, g_tot)

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(sun=(x,y), glow=[(x,y,r,col,k,falloff)], rays=dict(mask=, k=, length=, tint=), haze=[(y0,y1,col,k)],
    motes=dict(box, n, seed), bloom=(thr,k,tint), vig=k)"""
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
    img = D.vignette(img, k=L.get("vig", .18), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return img

def finish(layers, L, prm=None, median=34.0, occl=None):
    """layers: [(Plane, compose opts)] back to front -> (float RGB, grade params)"""
    img = D.compose(layers)
    img = light_pass(img, L, occl)
    if prm is None: prm = grade_params(img, median)
    img = grade_fixed(img, prm)
    img = D.soften(img, .3, 1.0)
    return img, prm

def rgba8(img, a=None):
    rgb = D.to8(img)
    al = np.full(rgb.shape[:2], 255, np.uint8) if a is None else (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    return np.dstack([rgb, al])

def sprite_of(img, a, pad=4, feather=0.0):
    """cut a trimmed RGBA sprite from a finished frame with the alpha a (full frame) -> (array, (x0, y0))"""
    if feather: a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), feather)
    ys, xs = np.nonzero(a > .004)
    if not len(xs): return np.zeros((1, 1, 4), np.uint8), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgba8(img[y0:y1, x0:x1], a[y0:y1, x0:x1]), (x0, y0)

def patch_of(img, box, feather=10):
    """a rectangular patch of a finished frame with feathered edges (mouth / eye / hand variants laid over a base)"""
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

def put_rot(c, item, ang, px, py, dx=0.0, dy=0.0):
    """a sprite turned by ang degrees about the screen point (px, py)"""
    c.save(); c.translate(px + dx, py + dy); c.rotate(ang); c.translate(-px, -py)
    img, (x0, y0) = item; c.drawImage(img, x0, y0, LIN); c.restore()


# ------------------------------------------------------------------ the spoken line (screen-fixed sprite)
def speech_sprite(lines, x, y, size=56, edge=9):
    """lines: list of (text, dx); y = baseline of the first line. Same look as crab_cast.speech_line (ARLRDBD, dark edge, soft drop)."""
    f = K.font(size)
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(0)
    for i, (ln, dx) in enumerate(lines):
        wdt = f.measureText(ln); xx = x + dx - wdt / 2; yy = y + i * size * 1.12
        blob = skia.TextBlob(ln, f)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawTextBlob(blob, xx, yy + 6, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.06, .05, .07, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=edge * 2,
                       StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, xx, yy, p)
        c.drawTextBlob(blob, xx, yy, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, 1)))
    img = sf.makeImageSnapshot()
    a = np.frombuffer(img.tobytes(), np.uint8).reshape(H, W, 4)[..., 3]
    ys, xs = np.nonzero(a)
    x0, y0, x1, y1 = max(0, xs.min() - 2), max(0, ys.min() - 2), min(W, xs.max() + 3), min(H, ys.max() + 3)   # clamped to the frame
    return (img.makeSubset(skia.IRect.MakeLTRB(int(x0), int(y0), int(x1), int(y1))).makeRasterImage(), (int(x0), int(y0)))

def put_pop(c, item, p, cx, cy):
    """pop-in: p = entrance progress (0..1.1..1)"""
    if p <= 0: return
    c.save(); c.translate(cx, cy); c.scale(p, p); c.translate(-cx, -cy)
    put(c, item, alpha=min(1.0, p * 1.6)); c.restore()

def pop_p(lf, start, n=6):
    t = (lf - start) / n
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    # 0 -> 1.10 at 2/3 -> 1.0
    return 1.10 * (t / .6667) if t < .6667 else 1.10 - .10 * (t - .6667) / .3333


# ------------------------------------------------------------------ heads seen by a camera
def head_view(cam, P, F, U, r_world):
    """a ball head at world P, face direction F, crown direction U, seen by cam -> (x, y, r, yaw, pitch, roll).
    Draw the head with K.head(yaw, pitch) upright, then turn its raster by roll (degrees, screen, clockwise +)."""
    x, y = cam.pt(P); r = cam.rad(P, r_world)
    def cvec(v):    # camera coords, x right, y up, z toward the viewer
        v = np.asarray(v, float); return np.array([v @ cam.r, v @ cam.u, -(v @ cam.fwd)])
    Fc, Uc = cvec(unit(F)), cvec(unit(U))
    if math.hypot(Uc[0], Uc[1]) > .08:
        rho = math.atan2(Uc[0], Uc[1])                  # crown leans to screen right by rho
    else:
        rho = math.atan2(-Fc[0], -Fc[1])                # crown at the viewer: roll so the face points screen-down
    c_, s_ = math.cos(-rho), math.sin(-rho)
    def unroll(v): return np.array([c_ * v[0] - s_ * v[1], s_ * v[0] + c_ * v[1], v[2]])
    U2, F2 = unroll(Uc), unroll(Fc)
    p = math.atan2(U2[2], U2[1])
    a = math.atan2(F2[0], F2[1] * -math.sin(p) + F2[2] * math.cos(p))
    return x, y, r, math.degrees(a), math.degrees(p), math.degrees(rho)

def roll_plane(pl, ang, cx, cy):
    """turn a whole Plane's raster about (cx, cy) by ang degrees (clockwise on screen)"""
    if abs(ang) < .01: return pl
    M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0)
    q = Plane()
    q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    q.a = np.clip(cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)
    q.rgb = np.clip(q.rgb, 0, q.a[..., None]); return q

def rot2(v, ang):
    a = math.radians(ang); return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))

def unroll_light(L, ang):
    """the light vector to draw an upright head with, so it is right after the raster is turned by ang"""
    x, y = rot2((L[0], L[1]), -ang); return (x, y, L[2])


# ------------------------------------------------------------------ the cast's heads (hair, caps, beards on the ball)
def hero_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rim=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, HERO_HAIR, K.hair_region(36, 12, -44, 14), L, rim=rim, rim_dir=rd, ink=ink * .85,
                 vol=1.07, quiff=(-10, 40, 1.0) if abs(pitch) < 50 else None, locks=6, seed=7)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)

def friend_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, FRIEND_HAIR, K.hair_region(40, 14, -46, 16), L, rim=rim, rim_dir=rd, ink=ink * .85, vol=1.05, locks=3, seed=9)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    K.cap_backwards(p, hx, hy, r, yaw, pitch, CAP_NAVY, L, rim=rim, rim_dir=rd, ink=ink)

def uncle_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=K.RIM):
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, "#6a5a52", K.hair_region(26, 4, -10, 6), L, rim=rim, rim_dir=rd, ink=ink * .7, vol=1.03, locks=2, seed=4)
    K.short_beard(p, hx, hy, r, yaw, pitch, MOUST, L, rim=rim, rim_dir=rd, ink=ink * .8, top=-200, seed=4)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    K.flat_cap(p, hx, hy, r, yaw, pitch, UNCLE_CAP, L, rim=rim, rim_dir=rd, ink=ink)

def aunt_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=K.RIM, bun_first=None):
    bx, by, bz = K.on_ball(hx, hy, r * 1.12, 180, 42, yaw, pitch)
    def bun():
        form(p, ellipse(bx, by - r * .05, r * .40, r * .36), AUNT_HAIR, light=L, shade="#100a0a", core=.2, rim=rim, rim_dir=rd,
             rim_px=5, spec=(.2, 16), ink=ink, R=r * .3)
        p.stroke([(bx - r * .25, by - r * .05), (bx, by - r * .2), (bx + r * .25, by - r * .02)], r * .03, 1.5, "#5a4440", alpha=.6, taper=(.3, .3))
    if bz < 0: bun()                                    # the bun behind the head
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, AUNT_HAIR, K.hair_region(42, 4, -30, 4), L, rim=rim, rim_dir=rd, ink=ink * .85, vol=1.05, locks=5, seed=11)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    if bz >= 0: bun()
    # small gold earring on the visible side
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r, sg * 96, -26, yaw, pitch)
        if z > -.05:
            form(p, ellipse(x, y + r * .06, r * .045, r * .06), "#e8c060", light=L, shade="#8a6020", core=.2, spec=(.5, 10), ink=2.5, R=4)

HEADS = dict(hero=hero_head, friend=friend_head, uncle=uncle_head, aunt=aunt_head)


# ------------------------------------------------------------------ bodies
def torso(p, hx, hy, r, col, shade, L, rd, ink=13, bottom=4.6, w=1.0, lean=0.0, rim_px=12, R=220, yaw_off=0.0, ao=.6):
    """the house bean torso under a head (chest-up shots run off the frame bottom). yaw_off shifts the belly toward the face side."""
    k = r * w; o = r * yaw_off
    tor = spline([(hx - r * .5 + lean * .2, hy + r * .8), (hx - k * 1.15 + o * .5, hy + r * 1.05), (hx - k * 1.32 + o, hy + r * 1.7),
                  (hx - k * 1.18 + o + lean, hy + r * bottom), (hx + k * 1.22 + o + lean, hy + r * bottom), (hx + k * 1.36 + o, hy + r * 1.7),
                  (hx + k * 1.15 + o * .5, hy + r * 1.05), (hx + r * .5 + lean * .2, hy + r * .82)], t=.8)
    m = form(p, tor, col, light=L, shade=shade, core=.1, grad=.8, bounce="#6a5a6a", rim=K.RIM, rim_dir=rd, rim_px=rim_px,
             ink=ink, ao=ao, ao_r=24, R=R)
    return m.full(), tor

def sleeve(p, sh, wrist, col, shade, L, rd, w=60, bend=.15, ink=12, cuff=True):
    """a sleeve tube with no hand: the claw (or anything) comes out of its mouth. Returns the mouth centre and the direction."""
    sh, wrist = np.array(sh, float), np.array(wrist, float)
    d = wrist - sh; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh + d * .5 + nrm * Ln * bend
    sp = D.sample_spline([tuple(sh), tuple(el), tuple(wrist)], 30)
    cp = [(x, y) for x, y, _, _ in sp]
    tube = D.taper_poly(cp, w * 2, w * 1.75, taper=(0, 0))
    form(p, tube, col, light=L, shade=shade, core=.12, grad=.75, rim=K.RIM, rim_dir=rd, rim_px=6, ink=ink, R=w)
    x, y, tx, ty = sp[-1]; nx, ny = -ty, tx
    if cuff:   # rib cuff: a band with ribs
        cb = D.taper_poly([(x - tx * w * .55, y - ty * w * .55), (x, y)], w * 1.8, w * 1.8, taper=(0, 0))
        form(p, cb, mix(col, "#000000", .18), light=L, shade=mix(shade, "#000000", .2), core=.12, rim=K.RIM, rim_dir=rd, rim_px=4, ink=ink * .8, R=w * .4)
        for j in range(-3, 4):
            q = (x - tx * w * .3 + nx * w * .25 * j, y - ty * w * .3 + ny * w * .25 * j)
            p.stroke([(q[0] - tx * w * .22, q[1] - ty * w * .22), (q[0] + tx * w * .2, q[1] + ty * w * .2)], 2.5, 2.5, mix(col, "#000000", .55), alpha=.6, taper=(0, 0))
    # the dark mouth of the sleeve
    p.flat(ellipse(x + tx * 2, y + ty * 2, w * .22, w * .82, math.degrees(math.atan2(ty, tx))), "#1a1016", alpha=.9)
    if bend and abs(bend) > .05:
        x2, y2, tx2, ty2 = sp[len(sp) // 2]; nx2, ny2 = -ty2, tx2; sg = 1 if bend > 0 else -1
        bx, by = x2 + nx2 * w * .9 * sg, y2 + ny2 * w * .9 * sg
        p.stroke([(bx, by), (bx - nx2 * sg * w * .5 - tx2 * w * .3, by - ny2 * sg * w * .5 - ty2 * w * .3)], ink * .55, 1, INK, alpha=.85, taper=(0, .6))
    return (x, y), (tx, ty)


# ------------------------------------------------------------------ carcinization: the puller's claw on a sleeve
class _ScreenCam(Cam):
    """an almost orthographic camera whose world units are screen pixels (x right, y down on screen = -y world)"""
    def __init__(self):
        super().__init__((540, -960, -20000.0), (540, -960, 0.0), f=20000.0)

_SC = None
def _sc():
    global _SC
    if _SC is None: _SC = _ScreenCam()
    return _SC

def S(px, py, dz=0.0):
    """world point for screen pixel (px, py); dz > 0 toward the viewer"""
    c = _sc(); z = 20000.0 - dz
    return c.e + c.fwd * z + c.r * (px - c.cx) * z / c.f - c.u * (py - c.cy) * z / c.f

def Sd(dx, dy, dz=0.0):
    c = _sc(); return unit(c.r * dx - c.u * dy - c.fwd * dz)

def rust_claw(p, wrist, d, size=200, open_=22, up=(0, -1, 0), L=(.5, -.5, .5), rd=(1, -.3, 0), ink=11, k=1.0, detail=1.0, seed=3, look="puller"):
    """the puller's claw (crab_cast.Crab._claw, the same drawing as the crabs', rust colours) growing out of a sleeve mouth at
    `wrist` (screen px), pointing along d = (dx, dy, dz) on screen (dz toward the viewer), its upper finger toward `up` (screen).
    size: the claw's length scale in px (the hand + fingers are about 1.05 x size long)."""
    cr = K.Crab((0, 0, 0), s=float(size), look=look, seed=seed)
    dd = Sd(*d); uu = Sd(*up); uu = unit(uu - (uu @ dd) * dd); ww = np.cross(dd, uu)
    s = float(size)
    E = S(*wrist, 0.0) + dd * s * .02
    B = E - dd * s * .03
    H0 = E + dd * s * .16
    hl = .62 * s * k
    Hc = H0 + dd * hl * .5
    axes = [dd * hl * .5, uu * .23 * s * k, ww * .19 * s * k]
    tipbase = H0 + dd * hl * .9
    op = math.radians(open_); fl = .42 * s * k
    fix_pts, dac_pts = [], []
    for t in np.linspace(0, 1, 9):
        a = -op * .35 + math.radians(14) * t * t
        fix_pts.append(tipbase - uu * .07 * s * k + (dd * math.cos(a) + uu * math.sin(a)) * fl * t)
        b = op * .65 - math.radians(16) * t * t
        dac_pts.append(tipbase + uu * .08 * s * k + (dd * math.cos(b) + uu * math.sin(b)) * fl * 1.04 * t)
    g = dict(B=B, E=E, H0=H0, Hc=Hc, axes=axes, d=dd, u=uu, fix=fix_pts, dac=dac_pts, k=k)
    rdf = (lambda P: (rd[0], rd[1], 0))
    cr._claw(p, _sc(), L, g, "R", rdf, ink, detail)
    return dict(tip=_sc().pt(fix_pts[-1]), dtip=_sc().pt(dac_pts[-1]), hand=_sc().pt(Hc))


# ------------------------------------------------------------------ carcinization: eye stalks out of the top of the head
def stalks(p, hx, hy, r, yaw, pitch, grow=1.0, look=(0, 0), lid=.55, tilt=0.0, L=(.5, -.5, .5), rd=(1, -.3, 0), ink=10,
           lean=(0.0, 0.0), spread=22, base_lat=62, length=1.15, bend=0.0, bulb=.27, roll=0.0, droop=0.0):
    """two eye stalks growing clean out of the top of a ball head (cartoon antennae, no tearing): a rust socket ring on the
    crown, a segmented rust stalk, the crab eye bulb with the puller's flat lid. grow 0..1 (0 = nothing).
    lean = (dlon, dlat) direction the tips lean (deg); length in head radii; bend curls the tips toward `look`."""
    if grow <= 0: return
    Lc = PULLER
    order = []
    for sg in (-1, 1):
        lon0, lat0 = sg * spread, base_lat
        b = K.on_ball(hx, hy, r * .99, lon0, lat0, yaw, pitch)
        # stalk tip: out along the local up of that crown point, leaning
        Ln = r * length * grow
        # local 3D in head coords
        la, lo = math.radians(lat0), math.radians(lon0)
        n0 = np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])
        up = np.array([0, 1, 0.0]) * .75 + n0 * .25 + np.array([math.radians(lean[0]) + sg * .12, -droop, math.radians(lean[1])])   # droop bends the stalks down
        up = up / np.linalg.norm(up)
        pts3 = [n0 * r + up * Ln * t + np.array([bend * look[0], 0, 0]) * Ln * t * t * .3 for t in np.linspace(0, 1, 6)]
        scr = []
        for P3 in pts3:
            rr = float(np.linalg.norm(P3)); lat = math.degrees(math.asin(P3[1] / rr)); lon = math.degrees(math.atan2(P3[0], P3[2]))
            scr.append(K.on_ball(hx, hy, rr, lon, lat, yaw, pitch))
        order.append((np.mean([q[2] for q in scr]), sg, b, scr))
    order.sort(key=lambda t: t[0])         # far stalk first
    w0 = r * .085 * (.6 + .4 * grow)
    for _, sg, b, scr in order:
        pts = [(q[0], q[1]) for q in scr]
        # the socket: a little rust ring sitting on the crown
        form(p, ellipse(b[0], b[1], w0 * 1.45, w0 * .75, 0), mix(Lc["shell"], "#000000", .1), light=L, shade=mix(Lc["shell"], "#1a1018", .5),
             core=.1, rim=K.RIM, rim_dir=rd, rim_px=3, ink=ink * .7, R=w0)
        if math.hypot(pts[-1][0] - pts[0][0], pts[-1][1] - pts[0][1]) > 3:
            tube = D.taper_poly(pts, w0 * 2, w0 * 1.6, taper=(0, 0))
            m = form(p, tube, mix(Lc["leg"], Lc["shell"], .4), light=L, shade=mix(Lc["shell"], "#2a1c2c", .45), core=.1, grad=.7,
                     rim=K.RIM, rim_dir=rd, rim_px=4, spec=(.15, 18), ink=ink * .75, R=w0)
            mm = m.full()
            for t in (.35, .65):     # segment rings
                i = int(t * (len(pts) - 1)); q = np.array(pts[i]); q2 = np.array(pts[min(len(pts) - 1, i + 1)])
                tdir = (q2 - q) / (np.linalg.norm(q2 - q) + 1e-6); nrm = np.array([-tdir[1], tdir[0]])
                p.stroke([tuple(q - nrm * w0 * .95), tuple(q + tdir * w0 * .15), tuple(q + nrm * w0 * .95)], 2.5, 2.5, mix(Lc["shell"], "#140a10", .6), alpha=.7, clip=mm, taper=(.1, .1))
        # the eye bulb on top
        tx, ty = pts[-1]; rb = r * bulb * (.55 + .45 * grow)
        form(p, ellipse(tx, ty, rb, rb * 1.05), Lc["bulb"], light=L, shade=mix(Lc["bulb"], "#6a5a68", .45), core=.15, rim=K.RIM, rim_dir=rd,
             rim_px=max(2, rb * .2), ink=ink * .75, R=rb)
        other_x = order[0][3][-1][0] if sg == order[1][1] else order[1][3][-1][0]
        inner_left = other_x < tx
        t_ = tilt * (1 if inner_left else -1)
        D.eye(p, tx + look[0] * rb * .14, ty + look[1] * rb * .1, rb * .58, rb * .72, iris="#2a2018", look=look, lid=lid, lid_tilt=t_,
              skin=Lc["bulb"], lw=max(2, ink * .45))
        p.flat(ellipse(tx - rb * .42, ty - rb * .55, rb * .15, rb * .11, -30), "#ffffff", alpha=.8)


# ------------------------------------------------------------------ lettering as a Mask (painted signs)
def text_mask(text, size, cx, cy, sx=1.0, name="ARLRDBD.TTF", wobble=0.0, seed=0):
    """the text as a depthlight Mask centred on (cx, cy) (cap middle), squeezed in x by sx (a sign turning on its chain)"""
    f = K.font(size, name)
    w = int(f.measureText(text) + size); h = int(size * 1.6)
    sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(0)
    c.drawString(text, size * .5, size * 1.15, f, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
    a = np.frombuffer(sf.makeImageSnapshot().tobytes(), np.uint8).reshape(h, w, 4)[..., 3].astype(np.float32) / 255
    ys, xs = np.nonzero(a > .02); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    if wobble:    # a painted hand: each column nudged a little
        r_ = np.random.default_rng(seed); off = np.cumsum(r_.normal(0, wobble, a.shape[1])); off -= off.mean()
        a = np.pad(a, ((6, 6), (0, 0))); a2 = np.zeros_like(a)
        for j in range(a.shape[1]): a2[:, j] = np.roll(a[:, j], int(np.clip(round(off[j] * .3), -5, 5)))
        a = a2
    nw = max(1, int(a.shape[1] * sx))
    a = cv2.resize(a, (nw, a.shape[0]), interpolation=cv2.INTER_AREA)
    from depthlight import Mask
    return Mask(a, int(cx - nw / 2), int(cy - a.shape[0] / 2))

def letters(p, text, size, cx, cy, col, edge_col=None, edge=0, sx=1.0, clip=None, wobble=0.6, seed=0):
    m = text_mask(text, size, cx, cy, sx, wobble=wobble, seed=seed)
    if edge:
        k = int(edge * 2 + 1)
        from depthlight import Mask
        big = cv2.dilate(np.pad(m.a, edge + 2), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
        mb = Mask(big, m.x0 - edge - 2, m.y0 - edge - 2)
        a = mb.a * (mb.crop_of(clip) if clip is not None else 1)
        p.over_box(mb, np.broadcast_to(np.array(D.C(edge_col), np.float32), a.shape + (3,)), a)
    a = m.a * (m.crop_of(clip) if clip is not None else 1)
    p.over_box(m, np.broadcast_to(np.array(D.C(col), np.float32), a.shape + (3,)), a)
    return m


# ------------------------------------------------------------------ the stall sign (OPEN / CLOSED), turning on its chains
def stall_sign(p, cx, top, w, h, side="OPEN", turn=0.0, hooks=None, L=(.4, -.5, .6), rd=(1, -.2, 0), ink=10, cap=80, light_k=1.0):
    """a hanging painted board. side OPEN (green) / CLOSED (red); turn in degrees about the vertical axis (0 = flat to us).
    hooks: the two chain anchor points (screen). The board's thickness shows as an edge strip when turned."""
    t = math.radians(turn); cw = abs(math.cos(t)); hw = w / 2 * max(.06, cw)
    th = 16 * abs(math.sin(t))                                    # the edge strip
    sgn = 1 if math.sin(t) >= 0 else -1
    x0, x1 = cx - hw, cx + hw; y0, y1 = top, top + h
    hooks = hooks or [(cx - w * .36, top - 110), (cx + w * .36, top - 110)]
    att = [(cx - hw * .72, y0 + 10), (cx + hw * .72, y0 + 10)]
    for (hx_, hy_), (ax, ay) in zip(hooks, att):                  # chains: links as small ovals
        n = int(math.hypot(ax - hx_, ay - hy_) / 14)
        for i in range(n + 1):
            q = i / max(1, n); x, y = hx_ + (ax - hx_) * q, hy_ + (ay - hy_) * q
            ang = math.degrees(math.atan2(ay - hy_, ax - hx_))
            p.ink(ellipse(x, y, 7, 4 if i % 2 else 2.2, ang), 3, "#2a2226")
            p.flat(ellipse(x, y, 6, 3 if i % 2 else 1.6, ang), "#b8b0a8")
        form(p, ellipse(ax, ay, 7, 7), "#9a9094", light=L, shade="#4a4248", core=.2, spec=(.5, 6), ink=3, R=4)
    face_col = {"OPEN": "#3e6e5c", "CLOSED": "#8e2e2c"}[side]
    if th > 1:   # edge strip on the side turning away
        ex = x1 if sgn > 0 else x0
        strip = poly([(ex, y0 + 2), (ex + sgn * th, y0 + 6), (ex + sgn * th, y1 - 2), (ex, y1)])
        form(p, strip, "#7a5030", light=L, shade="#3a2214", core=.2, ink=ink * .7, R=6)
    board = spline([(x0 + 8, y0), (x1 - 8, y0), (x1, y0 + 8), (x1, y1 - 8), (x1 - 8, y1), (x0 + 8, y1), (x0, y1 - 8), (x0, y0 + 8)], t=.25)
    m = form(p, board, face_col, light=L, shade=mix(face_col, "#140c14", .55), core=-.2, grad=.6, rim=K.RIM, rim_dir=rd, rim_px=6 * light_k,
             ink=ink, R=max(8, hw * .3))
    bm = m.full()
    # wood: plank seams and grain showing through the paint, a worn lighter edge
    for k in (1, 2):
        y = y0 + h * k / 3
        p.stroke([(x0, y), (x1, y + 1)], 3, 3, mix(face_col, "#000000", .5), alpha=.6, clip=bm, taper=(0, 0))
    r_ = np.random.default_rng(3)
    for _ in range(14):
        y = r_.uniform(y0 + 6, y1 - 6); xa = r_.uniform(x0, x1); ln = r_.uniform(.15, .45) * (x1 - x0)
        p.stroke([(xa, y), (xa + ln * .5, y + r_.normal(0, 2)), (xa + ln, y + r_.normal(0, 2))], 2, 1, mix(face_col, "#000000", .35), alpha=.35, clip=bm, taper=(.3, .3))
    p.stroke([(x0 + 6, y0 + 7), (x1 - 6, y0 + 7)], 4, 4, mix(face_col, "#fff0d0", .35), alpha=.5, clip=bm, taper=(.1, .1))
    if cw > .2:
        border = spline([(x0 + 14 * cw, y0 + 14), (x1 - 14 * cw, y0 + 14), (x1 - 14 * cw, y1 - 14), (x0 + 14 * cw, y1 - 14)], t=.15)
        p.ink(border, 4, "#efe2c2", alpha=.8, clip=bm)
        size = cap / .72
        tw = K.font(size).measureText(side)
        sx = min(1.0, (w - 70) / tw) * cw
        letters(p, side, size, cx, (y0 + y1) / 2 + 2, "#f4ead2", "#1e1418", edge=3, sx=sx, clip=bm, seed=1 if side == "OPEN" else 2)
    return m
