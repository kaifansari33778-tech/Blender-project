"""shots_A.py - Artist A: dog_farmer shots 1-6 (the hook: the bone, the freeze, the snap, the bitten hand, the hurt), 16-19 (the evening
lock: the set grows, the waiter, the nose-push) and 52 (the last picture: the untouched bone).

Every shot = a few kept pictures (one per drawing state): the Farmyard render from dog_cast (one 3D layout) + painted figures from
dog_cast, the depthlight light pass and ONE fixed grade per shot (measured on its reference state, clamped: black point <= .05), each
layer finished over the bg and cut to its own alpha, so the small moves (breath, the bone's flight, the skid, the nose-push) are placed per
frame. The dog's black, the indigo shirt and the red check get their PAINTED colours mixed back inside their masks after the grade (keep=),
so black stays black with a blue sheen. A smooth toe on luminance (toe_curve) sets the deep blacks. Drawings come from beats_full.json:
drawing -> drawing_b at blend >= .5 (on_screen()); eased channels are read per frame. The camera is the beats' own (scenelib.camera).
grade.SHOT_DOG[shot] is None (baked here). Preview: python3 build/render.py still <frame> <out.png>"""
import os, sys, math, json, hashlib, glob
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import dog_cast as DC
from dog_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK_W, W, H, LIN, HSPEC, PAL
import scenelib as SL

KP = DC.Keeper(os.path.join(HERE, "cache_A"), "A4")   # bump on every edit of a constant a kept picture reads
RIM = DC.RIM
LF = (-.35, -.45, .82)          # the figures' key: a soft front fill (the lamp/sky behind gives the rim)

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}

def on_screen(st, aid, default):
    a = act(st, aid); d = a.get("drawing")
    if not d: return default
    if isinstance(d, list): d = d[0]
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return d

def ch(st, aid, name, default=0.0):
    v = act(st, aid).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default

def pop(st, aid):
    b = ch(st, aid, "blend", 1.0); return 1.0 + max(0.0, b - 1.0) * .6

def lerp(a, b, t): return a + (b - a) * t
def q(x, n): return round(max(0.0, min(1.0, x)) * n) / n
def light_ch(st, name, default=0.0):
    v = (st.get("light") or {}).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default
def blink(st, aid): return bool(act(st, aid).get("blink"))

def tag(c, st, text):
    ov = st.get("overlays")
    if st.get("beats") is not None or st.get("actors"):
        ok = False
        if isinstance(ov, dict): ok = any(isinstance(o, dict) and o.get("text") == text for o in ov.values()) or "tag_parable" in ov
        elif isinstance(ov, list): ok = any(isinstance(o, dict) and (o.get("text") == text or o.get("id") == "tag_parable") for o in ov)
        if not ok: return
    DC.source_tag(c, text, 1.0)

# ====================================================================== cache, Shot, frame (the fish/crow pattern)
_ARR = {}
def arr_cache(name, fn, *extra):
    key = hashlib.sha1((name + DC._deep_src(fn) + KP.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(KP.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        for old in glob.glob(os.path.join(KP.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a

def _blot(rng, H, W, cell):
    g = rng.standard_normal((H // cell + 3, W // cell + 3)).astype(np.float32)
    return cv2.resize(g, (W + 3 * cell, H + 3 * cell), interpolation=cv2.INTER_CUBIC)[cell:cell + H, cell:cell + W]

def floor_grain(img, gd, seed=0):
    """the near yard floor is one smooth tone once the camera is close (fails the flat gate): flat painted patches of trodden earth
    (posterized blotches, soft edges), a light fine tooth, straw strands and dark grit, strongest on the nearest ground, nothing on
    walls or sky"""
    H, W = gd.shape; rng = np.random.default_rng(seed)
    near = np.clip((9.0 - np.minimum(gd, 99)) / 6.0, 0, 1) * np.isfinite(gd)
    near = cv2.GaussianBlur(near.astype(np.float32), (0, 0), 3)
    n = .7 * _blot(rng, H, W, 90) + .45 * _blot(rng, H, W, 34)
    lvl = (n > -.7).astype(np.float32) + (n > .1) + (n > .9) - 1.2        # four flat tones, like painted patches
    lvl = cv2.GaussianBlur(lvl, (0, 0), 1.6)
    tooth = _blot(rng, H, W, 6) * .35
    k = (.085 * lvl + .03 * tooth) * near
    out = img * (1 + k[..., None]) + (.018 * lvl * near)[..., None] * np.array((1.0, .82, .66), np.float32)
    lite = np.zeros((H, W), np.float32); dark = np.zeros((H, W), np.float32)
    ys, xs = np.nonzero(near > .35)
    if len(xs):
        for i in rng.choice(len(xs), min(len(xs) // 900, 2600), replace=False):   # straw: short light strokes, mostly lying across
            x, y = int(xs[i]), int(ys[i]); L = rng.uniform(14, 46) * near[y, x]; an = rng.uniform(-.45, .45) + (np.pi if rng.random() < .5 else 0)
            cv2.line(lite, (x, y), (int(x + L * np.cos(an)), int(y + L * .4 * np.sin(an))), 1.0, int(rng.integers(2, 4)), cv2.LINE_AA)
        for i in rng.choice(len(xs), min(len(xs) // 2800, 800), replace=False):  # grit: small dark pits
            x, y = int(xs[i]), int(ys[i]); r = rng.uniform(2, 6) * near[y, x]
            cv2.ellipse(dark, (x, y), (max(1, int(r * 1.4)), max(1, int(r * .7))), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    lite = cv2.GaussianBlur(lite, (0, 0), .7) * near; dark = cv2.GaussianBlur(dark, (0, 0), .7) * near
    straw = np.array((.95, .78, .48), np.float32)
    out = out * (1 - .55 * lite[..., None]) + straw * (.55 * lite[..., None]) * np.maximum(lum := img.mean(axis=2, keepdims=True) * 2.2, .35)
    out = out * (1 - .45 * dark[..., None])
    return np.clip(out, 0, None).astype(np.float32)

def yard(cam, tod, **kw):
    """the Farmyard render for a named camera (or (eye, target, f)) + light state, kept: img, occl, the run's own plane (rgb, a), and meta
    (pts, L, lamp_xy)"""
    def mkcam():
        return DC.Farmyard.cam(cam) if isinstance(cam, str) else DC.Farmyard.cam_at(*cam)
    nm = "yard_%s_%s" % (cam if isinstance(cam, str) else "c%s" % hashlib.sha1(repr(cam).encode()).hexdigest()[:6], tod)
    def mk():
        r = DC.Farmyard().render(mkcam(), tod, **kw)
        img = floor_grain(r["img"], r["ground_depth"], seed=sum(map(ord, nm)))
        return np.concatenate([img, r["occl"][..., None], r["run"][0], r["run"][1][..., None]], axis=2)
    def mkm():
        r = DC.Farmyard().render(mkcam(), tod, **kw)
        return dict(pts={k: list(map(float, v)) for k, v in r["pts"].items()}, L=json.loads(json.dumps(r["L"], default=float)),
                    lamp=list(map(float, r["lamp_xy"])), horizon=float(r["horizon"]))
    a = arr_cache(nm, mk, repr(kw), repr(cam), "grain3")
    m = KP.json(nm + "_meta", mkm, repr(kw), repr(cam))
    return dict(img=a[..., :3], occl=a[..., 3], run_rgb=a[..., 4:7], run_a=a[..., 7], **m)

def run_plane(y):
    p = Plane(); p.rgb[:] = y["run_rgb"]; p.a[:] = y["run_a"]; return p

def zcam(name, k, zx, zy):
    """a yard camera pushed in: the same eye and target, focal x k, and the picture scaled about the screen point (zx, zy), so what sat at
    p now sits at Z + k (p - Z). Returns (eye, target, f, cx, cy) for yard()."""
    e, t, f = DC.Farmyard.CAMS[name]
    return (tuple(map(float, e)), tuple(map(float, t)), float(f * k), float(zx + k * (540 - zx)), float(zy + k * (960 - zy)))

def coat_sheen(p, seed=0, dens=1.0):
    """a big black coat is one flat tone after the toe (flat gate): short glossy fur strokes in two tones (the coat's own highlight and a
    cool blue-grey), lying along the body, clipped to the black of the coat only (not the tan, the white or the collar)"""
    lum = p.rgb.mean(axis=2)
    m = ((p.a > .95) & (lum < .25)).astype(np.uint8)
    m = cv2.erode(m, np.ones((7, 7), np.uint8)).astype(np.float32)
    ys, xs = np.nonzero(m)
    if not len(xs): return
    rng = np.random.default_rng(seed)
    hi = mix(PAL["dog_black_hi"], "#9aaad0", .5)
    for i in rng.choice(len(xs), min(int(len(xs) / 380 * dens), 1800), replace=False):
        x, y = float(xs[i]), float(ys[i]); L = rng.uniform(14, 34); an = rng.uniform(-.6, .2)
        col = hi if rng.random() < .65 else "#4a5270"
        p.stroke([(x, y), (x + L * math.cos(an), y + L * math.sin(an))], rng.uniform(2.6, 4.4), .8, col, alpha=rng.uniform(.55, .85), clip=m, taper=(.2, .9))

def chest_up(hy, r): return (1990 - hy) / r     # the body runs off the frame bottom: no knees, no boots

def consts_key():
    """a hash of every UPPER-CASE constant defined so far in this module (tuples, dicts, numbers, strings)"""
    g = globals()
    items = sorted((k, repr(v)) for k, v in g.items() if k.isupper() and isinstance(v, (tuple, list, dict, int, float, str)))
    return hashlib.sha1(repr(items).encode()).hexdigest()[:12]

class Shot:
    """bg(): raw float rgb full frame. layers: name -> fn(state) -> list of Planes. L: light-pass dict (or fn). ref: {layer: state} the
    reference picture the ONE grade is measured on (clamped). keep: {layer: k} mixes the painted colours back in inside the layer's mask."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, occl="ref", chroma=.92, restore=None, keep=None, fixed=None, toe=None):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = n, bg, layers, L, ref, median, occl, chroma
        self.restore = restore or {}; self.keep = keep or {}; self.fixed = fixed; self.toe = toe
        self._bg = None; self._prm = None; self._occl = None
        self.src = DC._deep_src(bg) + "".join(DC._deep_src(f) for f in layers.values()) + (DC._deep_src(L) if callable(L) else repr(L))[:4000]
        self.src += consts_key()    # the module's constants (cameras, placements) a kept picture reads: an edit to one re-bakes
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache("bg%s" % self.n, self.bgfn, hashlib.sha1(DC._deep_src(self.bgfn).encode()).hexdigest(), consts_key())
        return self._bg
    def occl(self):
        if self.occlfn is None: return None
        if self._occl is None:
            if self.occlfn == "ref":
                def mk():
                    a = np.zeros((H, W), np.float32)
                    for nm, stt in self.ref.items():
                        for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                    return cv2.GaussianBlur(a, (0, 0), 6)
                self._occl = arr_cache("occl%s" % self.n, mk, hashlib.sha1(self.src.encode()).hexdigest(), repr(self.ref))
            else: self._occl = self.occlfn()
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            if self.fixed is not None: self._prm = list(self.fixed); return self._prm
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return DC.grade_clamp(DC.grade_params(DC.light_pass(img, self.L_of(), self.occl()), self.median))
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return toe_curve(DC.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma), self.toe)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm(), repr(self.toe))
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = DC.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            if nm in self.keep:
                k = self.keep[nm]; km = a
                if isinstance(k, tuple): k, kmask = k; km = np.clip(kmask(stt), 0, 1) * a
                fin = DC.keep_mix(fin, img, km, keep=k, prm=self.prm())
            if nm in self.restore: fin = DC.restore(fin, a, self.restore[nm])
            fin = toe_curve(fin, self.toe)
            return DC.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt),
                       repr(self.restore.get(nm)), repr(self.keep.get(nm) if not isinstance(self.keep.get(nm), tuple) else self.keep[nm][0]), repr(self.toe))

def toe_curve(img, toe):
    """part of the shot's ONE baked grade: a smooth toe on luminance below `knee` (f(1) = 1, f'(1) = 1, so no kink), pulling the ink and the
    deepest shadows down to deep, NEUTRAL darks; a floor keeps them off pure black. toe = (knee, q0[, floor])."""
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .85
    out = out * (1 - n) + (out * .35 + y[..., None] * .65) * n          # the darkest go neutral-cool, never brown
    return np.clip(out, 0, 1).astype(np.float32)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0, blur=0.0):
    if blur < .3: return DC.put(c, item, dx, dy, alpha, scale, about, rot)
    img, (x0, y0) = item
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    pt = skia.Paint(Alphaf=alpha, ImageFilter=skia.ImageFilters.Blur(blur, blur))
    c.drawImage(img, x0 + dx, y0 + dy, LIN, pt)
    c.restore()

def frame(c, st, S, items, after=None):
    """the finished bg under the beats' camera, then items [(layer, state, dict(dx, dy, alpha, scale, about, rot, blur))] in order"""
    with SL.camera(c, st):
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            put(c, S.layer(nm, stt), **kw)
        if after: after(c)

def lamp_flicker(c, st, xy, r=260):
    fl = light_ch(st, "lamp", 0.0)
    if abs(fl) < .002: return
    pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
    k = max(0.0, fl) * 3.0
    if k <= 0: return
    pt.setShader(skia.GradientShader.MakeRadial(tuple(xy), r, [skia.Color4f(1, .72, .4, k), skia.Color4f(1, .7, .4, 0)]))
    c.drawCircle(xy[0], xy[1], r, pt)

def motes(c, f, box, n=26, seed=3, col=(1, .86, .6), drift=1.0):
    r_ = np.random.default_rng(seed)
    pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
    x0, y0, x1, y1 = box
    for i in range(n):
        x = r_.uniform(x0, x1); y = r_.uniform(y0, y1); sp = r_.uniform(.15, .45); rr = r_.uniform(1.6, 3.2); a = r_.uniform(.25, .6)
        yy = y0 + ((y - y0 - f * sp * drift) % (y1 - y0)); xx = x + 14 * math.sin(f * .02 + i)
        pt.setColor4f(skia.Color4f(col[0], col[1], col[2], a * .6)); c.drawCircle(xx, yy, rr, pt)

_RAIN = {}
def rain_img(seed=0, k=1.0):
    key = (seed, k)
    if key not in _RAIN:
        pl = DC.rain_layer(0, k=k, n=260, seed=seed, ang=10, box=(0, 0, W, H * 2))
        _RAIN[key] = DC.to_skia(np.clip(pl.rgb / np.maximum(pl.a[..., None], 1e-4), 0, 1), np.clip(pl.a, 0, 1))
    return _RAIN[key]

def rain_draw(c, f, k):
    """rain streaks moving on twos: one tall baked tile scrolled"""
    if k <= .01: return
    img = rain_img()
    ff = (f // 2) * 2
    off = (ff * 70) % (H * 2)
    pt = skia.Paint(Alphaf=min(1.0, k))
    c.drawImage(img, -ff * 70 * math.tan(math.radians(10)) % 60 - 30, off - H * 2, LIN, pt)
    c.drawImage(img, -ff * 70 * math.tan(math.radians(10)) % 60 - 30, off, LIN, pt)

def rd_to(a, b):
    d = np.array(b, float) - np.array(a, float); d /= (np.linalg.norm(d) + 1e-9); return (float(d[0]), float(d[1]))

def plane_of(fn):
    p = Plane(); fn(p); return p

def dust_puff(c, x, y, k, s=60, col=(.78, .64, .46)):
    if k <= 0 or k >= 1: return
    pt = skia.Paint(AntiAlias=True)
    for i, (dx, dy) in enumerate(((-1, 0), (0, -.4), (1, 0), (-.5, -.2), (.6, -.25))):
        r = s * (.35 + .65 * k) * (.6 + .15 * i)
        pt.setColor4f(skia.Color4f(col[0], col[1], col[2], .55 * (1 - k)))
        c.drawCircle(x + dx * s * (.3 + k), y + dy * s * (.3 + k * .6), r, pt)


# ====================================================================== SHOT 1: KEN_IN_LOW, dusk_violet. The bone lands; he ate well.
CAM1 = "KEN_IN_LOW"; TOD1 = "dusk_violet"
CAM1Z = zcam(CAM1, 1.45, 544, -20)    # pushed in: the gate, step and lamp above him, the farmer chest-up
FARM1 = (770, 1050, 200)
DOG1 = dict(x=240, y=1170, s=160, yaw=-128, pitch=6)
HAND1 = (500, 760)
STACK1 = (1000, 1790, 420)

def s1_dog_draw(p, ears="normal", eyes="open", tail=0.0, an=False):
    return DC.dog(p, DOG1["x"], DOG1["y"], DOG1["s"], yaw=DOG1["yaw"], pitch=DOG1["pitch"], L=LF, rd=(.45, -1), body="fed15", collar="strip",
                  pose="lie", head_yaw=-62, head_pitch=-4, ears=ears, eyes=eyes, look=(.5, -.4), tail="ground", wag=tail * .35, pips="flat")

def s1_anch():
    def mk():
        p = Plane(); a = s1_dog_draw(p)
        pw = a["paws"]; ps = [pw[k] for k in (0, 1) if k in pw]
        mid = (float(np.mean([q_[0] for q_ in ps])), float(np.mean([q_[1] for q_ in ps]))) if ps else (420.0, 1000.0)
        return dict(paws=[list(map(float, q_)) for q_ in ps], land=mid)
    return KP.json("s1_anch", mk, repr(DOG1))

Y1KW = dict(gate=1.0)
def s1_bg():
    y = yard(CAM1Z, TOD1, **Y1KW)
    return y["img"]

def s1_L():
    y = yard(CAM1Z, TOD1, **Y1KW); L = dict(y["L"])
    L["haze"] = list(L.get("haze", [])) + [[1380, 1920, [.16, .12, .18], .3]]
    L["vig"] = .2
    return L

def s1_farmer(stt):
    blinked = stt
    p = Plane()
    hx, hy, r = FARM1
    DC.farmer(p, hx, hy, r, -18, 8, HSPEC(mouth="smile", eyes="closed" if blinked else "open", look=(-.45, .35)), LF, rd_to((hx, hy), yard(CAM1Z, TOD1, **Y1KW)["lamp"]),
              scarf="torn", bottom=chest_up(hy, r), hunch=.3, brows="soft",
              arms=[dict(sh="near", hand=HAND1, hr=62, bend=-.12), dict(sh="far", hand=(hx + 200, hy + 600), hr=62, bend=.1, front=False)])
    return [p]


def s1_dog(stt):
    ears, blinked, tail = stt
    p = Plane(); s1_dog_draw(p, ears=ears, eyes="closed" if blinked else "open", tail=tail); return [p]

def s1_bone(stt):
    p = Plane()
    if stt == "air":
        DC.bone(p, 540, 700, 200, ang=-30, L=LF, rd=(.4, -1), ink=5)
    else:
        lx, ly = s1_anch()["land"]
        DC.contact(p, lx, ly + 24, 110, 20, alpha=.7, blur=8)
        DC.bone(p, lx, ly, 200, ang=-8, L=LF, rd=(.4, -1), ink=5)
    return [p]

def s1_stack(stt):
    p = Plane(); x, y, w = STACK1
    DC.contact(p, x, y, w * .6, 22, alpha=.7, blur=10)
    DC.stack(p, x, y, w, L=LF, rd=(-.6, -1)); return [p]

S1 = Shot(1, s1_bg, dict(farmer=s1_farmer, dog=s1_dog, bone=s1_bone, stack=s1_stack), s1_L,
          dict(farmer=False, dog=("normal", False, 0.0), stack=0), median=40, keep=dict(dog=.82, farmer=.6), toe=(.42, 5.0, .03))

def bone_flight(arc):
    """the bone's parabola from the farmer's hand (arc 0) to the straw between the paws (arc 1): returns (dx, dy, rot) for the 'air' sprite"""
    lx, ly = s1_anch()["land"]
    x0, y0 = HAND1[0] - 10, HAND1[1] + 10
    t = max(0.0, min(1.0, arc))
    x = lerp(x0, lx, t); y = lerp(y0, ly, t) - 4 * 260 * t * (1 - t)
    return x - 540, y - 700, -30 + 200 * t

def shot1(c, f, st):
    d = on_screen(st, "dog", "lying_34rear_plump")
    ears = "forward" if "ears_fwd" in d else "normal"
    tail = q(.5 + .5 * ch(st, "dog", "tail", 0.0), 2) * 2 - 1
    b = on_screen(st, "bone", "in_air")
    arc = ch(st, "bone", "arc", .45 + .55 * min(1, f / 63))
    items = [("farmer", blink(st, "farmer"), dict(dy=ch(st, "farmer", "dy", 0.0))), ("stack", 0)]
    if b == "landed": items.append(("bone", "landed", dict(scale=pop(st, "bone"), about=tuple(s1_anch()["land"]))))
    items.append(("dog", (ears, blink(st, "dog"), tail), dict(dy=ch(st, "dog", "dy", 0.0), scale=pop(st, "dog"), about=(DOG1["x"], DOG1["y"] + 200))))
    if b != "landed":
        dx, dy, rot = bone_flight(arc); items.append(("bone", "air", dict(dx=dx, dy=dy, rot=rot, about=(540, 700))))
    def after(c):
        y = yard(CAM1Z, TOD1, **Y1KW); lmx, lmy = y["lamp"]; lamp_flicker(c, st, y["lamp"]); motes(c, f, (lmx - 260, lmy - 200, lmx + 260, lmy + 300), drift=1.0)
    frame(c, st, S1, items, after)
    tag(c, st, "A parable")


# ====================================================================== SHOT 2: DOG_MESH. His face over the bone; THE FREEZE.
CAM2 = "DOG_MESH"; TOD2 = "dusk_violet"
DOG2 = dict(x=560, y=640, s=225)

def s2_bg():
    return yard(CAM2, TOD2, skip=("north_w", "north_e", "gate"))["img"]

def s2_L():
    L = dict(yard(CAM2, TOD2, skip=("north_w", "north_e", "gate"))["L"]); L["vig"] = .22; return L

def s2_dog(stt):
    mode, blinked = stt
    p = Plane()
    if mode == "calm":
        DC.dog(p, DOG2["x"], DOG2["y"], DOG2["s"], yaw=-32, pitch=10, L=LF, rd=(.7, -1), body="fed15", pose="lie", head_pitch=6, head_yaw=-6,
               ears="normal", eyes="closed" if blinked else "half", lid=.05, look=(-.15, .25), pips="flat", tail="ground")
    else:   # THE FREEZE: ears pinned, head low, the whale eye, the lip crack
        DC.dog(p, DOG2["x"], DOG2["y"] + 26, DOG2["s"], yaw=-32, pitch=10, L=LF, rd=(.7, -1), body="fed15", pose="lie", head_pitch=18, head_yaw=-14,
               ears="back", eyes="whale", look=(.4, .1), pips="hard", lip=.75, tail="ground")
    return [p]

def s2_bone(stt):
    p = Plane()
    DC.contact(p, 590, 1110, 150, 24, alpha=.7, blur=10)
    DC.bone(p, 590, 1075, 300, ang=-14, L=LF, rd=(.6, -1), ink=8)
    return [p]

def s2_mesh(stt):
    p = Plane()
    DC.mesh_screen(p, poly([(-40, -40), (W + 40, -40), (W + 40, H + 40), (-40, H + 40)]), cell=118, ang=2.0, w=4.2, alpha=.8, rd=(.6, -1))
    # the gate's top rail and a post edge, out of focus near the lens
    p.flat(poly([(-40, 90), (W + 40, 70), (W + 40, 128), (-40, 148)]), "#5a4030")
    p.flat(poly([(940, -40), (1040, -40), (1040, H + 40), (940, H + 40)]), "#4e3828")
    return [p]

S2 = Shot(2, s2_bg, dict(bone=s2_bone, dog=s2_dog, mesh=s2_mesh), s2_L, dict(bone=0, dog=("calm", False), mesh=0), median=38,
          keep=dict(dog=.82), toe=(.42, 5.0, .03))

def shot2(c, f, st):
    d = on_screen(st, "dog", "lying_34F_close")
    mode = "freeze" if "freeze" in d else "calm"
    items = [("dog", (mode, blink(st, "dog") and mode == "calm"), dict(dy=ch(st, "dog", "dy", 0.0))), ("bone", 0),
             ("mesh", 0, dict(blur=2.2))]
    frame(c, st, S2, items)
    tag(c, st, "A parable")


# ====================================================================== SHOT 3: SNAP_PROFILE. BIT.
CAM3 = "SNAP_PROFILE"; TOD3 = "dusk_violet"
DOG3 = dict(x=430, y=770, s=210)
FARM3 = (830, 1010, 195)
BITE3 = (545, 850)          # the clamp: the ball hand in the jaws, near the frame centre
HR3 = 78
JAW3 = .3

def s3_dog_draw(p, in_mouth=None, at=None):
    x, y = at if at else s3_at()
    return DC.dog(p, x, y, DOG3["s"], yaw=-90, pitch=4, L=LF, rd=(.55, -1), body="fed15", pose="snap", mouth="bite", jaw=JAW3,
                  ears="back", eyes="open", pips="hard", look=(.7, 0), head_pitch=-4, tail="mid", in_mouth=in_mouth)

def s3_at():
    """where the dog must stand so the middle of his bite lands on BITE3"""
    def mk():
        p = Plane(); a = s3_dog_draw(p, at=(DOG3["x"], DOG3["y"]))
        n, ch_ = a["nose"], a["chin"]
        hx_, hy_ = n[0] - DOG3["s"] * .5, (n[1] + ch_[1]) / 2 + DOG3["s"] * .02
        return [float(DOG3["x"] + BITE3[0] - hx_), float(DOG3["y"] + BITE3[1] - hy_)]
    return KP.json("s3_at", mk, repr(DOG3), repr(BITE3), JAW3)

def s3_anch(): return dict(hand=list(BITE3))

def s3_bg():
    y = yard(CAM3, TOD3, skip=("north_e", "north_w", "gate"))
    img = y["img"].copy()
    # the kennel floor, dark and cool where the caption sits
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    xx = np.arange(W, dtype=np.float32)[None, :, None]
    mot = .5 + .25 * np.sin(xx * .031 + yy * .017) * np.sin(xx * .013 - yy * .041) + .25 * np.sin(xx * .07 + yy * .11)
    k = np.clip((yy - 1060) / 260, 0, 1) * (.42 + .16 * mot)
    img = img * (1 - k) + np.array((.12, .12, .19), np.float32) * k
    return img   # (no gate post: it ran down through the standing farmer)

def s3_L():
    L = dict(yard(CAM3, TOD3, skip=("north_e", "north_w", "gate"))["L"]); L["vig"] = .24
    L["glow"] = list(L.get("glow", [])) + [[700, 300, 520, [1, .66, .5], .22]]
    return L

def s3_farmer(stt):
    p = Plane(); hx, hy, r = FARM3
    DC.farmer(p, hx, hy, r, -30, 6, HSPEC(mouth="open", eyes="wide", lid=0.0, look=(-.85, -.25)), LF, (.5, -1), scarf="torn",
              bottom=chest_up(hy, r), hunch=.2, brows="up", sleeves="down",
              arms=[dict(sh="near", hand=BITE3, hr=HR3, bend=-.22, front=True),
                    dict(sh="far", hand=(hx + 40, hy + 360), hr=HR3 * .95, bend=.35, front=True)])   # the other hand flies to his chest
    return [p]

def s3_dog(stt):
    p = Plane()
    def bite(q_):
        DC.ball(q_, BITE3[0], BITE3[1], HR3, LF, (.5, -1), ink=10)
    s3_dog_draw(p, in_mouth=bite)
    return [p]

def s3_teeth(stt):
    """the clamp made legible: small teeth over the ball hand, the upper row biting down, the lower row up, a dark seam where they sink"""
    p = Plane(); x, y, r = BITE3[0], BITE3[1], HR3
    m = rast(ellipse(x, y, r * 1.02, r * 1.02)).full()
    for row, n_, sgn in ((-.46, 4, 1), (.5, 3, -1)):
        yy = y + row * r
        p.stroke([(x - r * .8, yy + sgn * 3), (x + r * .8, yy + sgn * 3)], 6, 6, "#5a2a2a", alpha=.55, clip=m, blur=2)
        for i_ in range(n_):
            tx = x + (i_ - (n_ - 1) / 2) * r * .4
            tp = [(tx - r * .16, yy - sgn * r * .1), (tx + r * .16, yy - sgn * r * .1), (tx, yy + sgn * r * .34)]
            p.multiply(ellipse(tx, yy + sgn * r * .3, r * .09, r * .05), (.62, .4, .42), alpha=.6, blur=2, clip=m)   # the dent it sinks into
            p.flat(poly(tp), "#f6f1e6")
            p.ink(poly(tp), 3, INK_W, alpha=.85)
    return [p]

S3 = Shot(3, s3_bg, dict(farmer=s3_farmer, dog=s3_dog, teeth=s3_teeth), s3_L, dict(farmer=0, dog=0, teeth=0), median=36, keep=dict(dog=.84, farmer=.6), toe=(.44, 5.5, .028))

def shot3(c, f, st):
    dd = ch(st, "dog", "dy", 0.0)
    items = [("farmer", 0, dict(dy=ch(st, "farmer", "dy", 0.0))), ("dog", 0, dict(dy=dd)), ("teeth", 0, dict(dy=dd))]
    frame(c, st, S3, items)
    tag(c, st, "A parable")


# ====================================================================== SHOT 4: GATE_TWO. The leftover smile; G1 the eyes go round.
CAM4 = "GATE_TWO"; TOD4 = "dusk_violet"
CAM4Z = zcam(CAM4, 1.35, 303, 1400)      # pushed in on the run: the dog at the farmer's shoulder, the farmer chest-up in front
FARM4 = (760, 1050, 200)
DOG4 = dict(x=290, y=880, s=92)

def s4_bg(): return yard(CAM4Z, TOD4)["img"]
def s4_L():
    L = dict(yard(CAM4Z, TOD4)["L"]); L["vig"] = .2; return L

def s4_dog(stt):
    p = Plane()
    DC.dog(p, DOG4["x"], DOG4["y"], DOG4["s"], yaw=-35, pitch=12, L=LF, rd=(.8, -.6), body="fed15", pose="guard", ears="back", eyes="open", lid=.3,
           pips="hard", look=(.6, .1), head_yaw=-10, tail="ground")
    return [p]

def s4_fence(stt):
    p = Plane()   # the run's wire in front of him (the plank wall and kennel stay behind him in the bg)
    DC.mesh_screen(p, ellipse(DOG4["x"], DOG4["y"] + 80, 360, 280), cell=40, ang=0.0, w=2.0, alpha=.7, rd=(.8, -.6))
    return [p]

def s4_farmer(stt):
    eyes = stt
    p = Plane(); hx, hy, r = FARM4
    DC.farmer(p, hx, hy, r, -22, 12, HSPEC(mouth="smile", eyes="wide" if eyes == "round" else "open", lid=.0 if eyes == "round" else .22,
                                           look=(-.2, .5) if eyes != "round" else (0, 0)), LF, (.7, -.8), scarf="torn",
              bottom=chest_up(hy, r), hunch=.45, brows="up" if eyes == "round" else "soft",
              arms=[dict(sh="far", hand=(hx + 60, hy + 560), hr=66, bend=.12, front=True),
                    dict(sh="near", hand=(hx - 90, hy + 500), hr=68, bend=-.2, front=True)])
    return [p]

S4 = Shot(4, s4_bg, dict(dog=s4_dog, fence=s4_fence, farmer=s4_farmer), s4_L, dict(dog=0, fence=0, farmer="smile"), median=40,
          keep=dict(dog=.82, farmer=.6), toe=(.42, 5.0, .03))

def shot4(c, f, st):
    d = on_screen(st, "farmer", "halfbent_34FL_smile")
    items = [("dog", 0, dict(dy=ch(st, "dog", "dy", 0.0))), ("fence", 0),
             ("farmer", "round" if "roundeyes" in d else "smile", dict(dy=ch(st, "farmer", "dy", 0.0), scale=pop(st, "farmer"), about=(FARM4[0], FARM4[1] + 500)))]
    frame(c, st, S4, items)


# ====================================================================== SHOT 5: the hand insert. The neat oval of dents; G1 he blows on it.
HAND5 = (370, 950, 165)     # close insert: the arm in frame is under ~1.6 head heights
FACE5 = (750, 1000, 190)

def s5_bg():
    img = yard(CAM4, TOD4)["img"]
    return cv2.GaussianBlur(img, (0, 0), 9)

def s5_L():
    L = dict(yard(CAM4, TOD4)["L"]); L["vig"] = .22; return L

def s5_face(stt):
    p = Plane(); hx, hy, r = FACE5
    if stt == "blow":
        spec = HSPEC(mouth="purse", eyes="open", lid=.3, look=(-.3, -.9))
        brows = "up"
    else:
        spec = HSPEC(mouth="flat", eyes="closed" if stt == "blink" else "open", lid=.2, look=(-.3, -.9))
        brows = "worried"
    DC.farmer(p, hx, hy, r, -12, -22, spec, LF, (.6, -1), scarf="torn", bottom=chest_up(hy, r), hunch=.2, brows=brows)
    return [p]

def s5_hand(stt):
    """his hand held up to look at: the blue sleeve to the wrist (cuff), the big ball hand, and the bite: one curved row of small dark-red
    tooth dents across the back of the hand, two deeper marks below it, the skin pinked round them"""
    p = Plane(); x, y, r = HAND5
    # the sleeve runs to a smaller hand inside the big one, so the big ball overlaps the cuff (the hand comes out of the sleeve)
    DC.sleeve(p, (-90, 1500), (x, y - r * .1), LF, (.6, -1), r * .62, ink=14, w=r * .66, bend=.08, rim=RIM, col=PAL["farmer_shirt"],
              shade=PAL["farmer_shirt_sh"])
    DC.ball(p, x, y, r, LF, (.6, -1), ink=14)
    m = rast(ellipse(x, y, r, r * .97)).full()
    tilt = math.radians(-24)
    def at(u, v):    # hand-local (u, v) in radii, the bite turned to lie across the knuckles at a slant
        return x + (u * math.cos(tilt) - v * math.sin(tilt)) * r, y + (u * math.sin(tilt) + v * math.cos(tilt)) * r
    p.multiply(ellipse(*at(-.05, .02), r * .6, r * .42, rot=math.degrees(tilt)), (1.0, .82, .82), alpha=.5, blur=r * .12, clip=m)  # sore skin
    n = 8
    for i in range(n):
        t = math.radians(198 + (342 - 198) * i / (n - 1))
        u, v = .55 * math.cos(t), .1 + .42 * math.sin(t)
        px, py = at(u, v)
        ang = math.degrees(math.atan2(.42 * math.cos(t), -.55 * math.sin(t))) + math.degrees(tilt)
        deep = i in (0, n - 1)                       # the canines at the two ends went deeper
        sz = r * (.075 if deep else .052)
        p.flat(ellipse(px, py + sz * .3, sz * 1.5, sz * 1.0, rot=ang), "#ecbcb8", alpha=.75, clip=m)    # the raised, pinked lip of the dent
        e = ellipse(px, py, sz * (1.0 if deep else 1.3), sz * (.9 if deep else .6), rot=ang)
        p.flat(e, "#9a1e2a" if deep else "#8e2a32", clip=m)
        p.multiply(e, (.6, .45, .5), alpha=.45, blur=1, clip=m)
        p.ink(e, 2, INK_W, alpha=.55)
    return [p]

S5 = Shot(5, s5_bg, dict(face=s5_face, hand=s5_hand), s5_L, dict(face="look", hand=0), median=42, keep=dict(face=.6, hand=.5), toe=(.58, 8.5, .022))

def shot5(c, f, st):
    d = on_screen(st, "farmer", "hand_insert_34FL")
    blow = "blow" in d
    fs = "blow" if blow else ("blink" if blink(st, "farmer") else "look")
    dy = ch(st, "farmer", "dy", 0.0)
    items = [("face", fs, dict(dy=dy, blur=3.5, scale=pop(st, "farmer"), about=(FACE5[0], FACE5[1] + 300))), ("hand", 0, dict(dy=dy * .6))]
    def after(c):
        pf = ch(st, "farmer", "puff", 0.0)
        if blow and 0 < pf < 1:
            pfq = q(pf, 6)
            mx, my = FACE5[0] - 18, FACE5[1] + 70
            x = lerp(mx, HAND5[0] + 40, pfq); y = lerp(my, HAND5[1] + 120, pfq)
            pt = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(6, 6))
            for k, (ox, oy) in enumerate(((0, 0), (-18, 10), (16, 8))):
                pt.setColor4f(skia.Color4f(1, .97, .92, .45 * (1 - pfq) + .1)); c.drawCircle(x + ox, y + oy, 22 + 40 * pfq - k * 5, pt)
    frame(c, st, S5, items, after)


# ====================================================================== SHOT 6: YARD_HIGH. "It hurts." The dusk drains to rain.
CAM6 = "YARD_HIGH"
FARM6 = (700, 805, 66)

def s6_bg_v(): return yard(CAM6, "dusk_violet")["img"]
def s6_bg_r(): return yard(CAM6, "rain_dusk")["img"]
def s6_L_v():
    L = dict(yard(CAM6, "dusk_violet")["L"]); L["vig"] = .2; return L
def s6_L_r():
    L = dict(yard(CAM6, "rain_dusk")["L"]); L["vig"] = .22; return L

def s6_fig(stt):
    blinked, wet = stt
    p = Plane(); hx, hy, r = FARM6
    DC.dog(p, 445, 1265, 15, yaw=-150, pitch=50, L=LF, rd=(.5, -1), body="fed15", pose="lie", ears="back", eyes="half", tail="ground")
    DC.farmer(p, hx, hy, r, 8, -34, HSPEC(mouth="flat", eyes="closed" if blinked else "wide", lid=.05, look=(0, -.6)), LF, (.5, -1), scarf="torn",
              legs="stand", bottom=3.9, ground=hy + r * 6.0, hunch=.15, brows="up", wet=.4 if wet else 0.0,
              arms=[dict(sh="near", hand=(hx - 6, hy + r * 2.0), hr=r * .3, bend=-.3), dict(sh="far", hand=(hx + r * .9, hy + r * 3.4), hr=r * .3, bend=.1)])
    return [p]

S6V = Shot("6v", s6_bg_v, dict(fig=s6_fig), s6_L_v, dict(fig=(False, False)), median=40, keep=dict(fig=.6), toe=(.5, 6.5, .03))
S6R = Shot("6r", s6_bg_r, dict(fig=s6_fig), s6_L_r, dict(fig=(False, True)), median=44, keep=dict(fig=.6), toe=(.38, 4.2, .036))

def shot6(c, f, st):
    dr = max(0.0, min(1.0, light_ch(st, "drain", 0.0 if f < 598 else min(1.0, (f - 598) / 40))))
    rn = max(0.0, min(1.0, light_ch(st, "rain", dr)))
    bl = blink(st, "farmer"); dy = ch(st, "farmer", "dy", 0.0)
    with SL.camera(c, st):
        if dr < .999:
            img, _ = S6V.bg(); c.drawImage(img, 0, 0, LIN); put(c, S6V.layer("fig", (bl, False)), dy=dy)
        if dr > .001:
            img, _ = S6R.bg()
            c.saveLayer(None, skia.Paint(Alphaf=dr))
            c.drawImage(img, 0, 0, LIN); put(c, S6R.layer("fig", (bl, True)), dy=dy)
            c.restore()
        rain_draw(c, f, rn * .8)


# ====================================================================== SHOTS 16-18: EVENING_LOCK. The set grows; same camera.
CAM16 = zcam("EVENING_LOCK", 1.4, 540, 1010)    # pushed in: the step and lamp over his shoulder, everyone chest-up and close
FARM16 = (800, 1060, 200)
DOGX = 300
DOG16 = dict(x=DOGX - 50, y=1060, s=110)
DOG17 = dict(x=DOGX - 40, y=1080, s=104)
DOG18 = dict(x=DOGX - 80, y=1150, s=104)
BOWL16 = (360, 1100, 320)      # the lick-and-skid gag sits above the caption band
CRATE = (440, 1540, 380)

def ev_bg(tod): return yard(CAM16, tod)["img"]
def ev_L(tod):
    L = dict(yard(CAM16, tod)["L"]); L["vig"] = .2; return L

def ev_plate(p, food):
    st_ = yard(CAM16, "dusk_amber")["pts"]["step"]
    DC.plate(p, st_[0] + 90, st_[1] - 16, 168, el=.28, food=food, L=LF, rd=(-.2, -1), steam=0.0)

def ev_bowl(p, state, x=470, y=1000, w=250, el=.36):
    DC.contact(p, x, y + w * .32, w * .55, 22, alpha=.7, blur=10)
    return DC.bowl(p, x, y, w, el=el, state=state, L=LF, rd=(.2, -1))

def s16_bg(): return ev_bg("dusk_amber")
def s16_L(): return ev_L("dusk_amber")
def s17_bg(): return ev_bg("dusk_rose")
def s17_L(): return ev_L("dusk_rose")
def s18_bg(): return ev_bg("dusk_violet")
def s18_L(): return ev_L("dusk_violet")

def s16_props(stt):
    p = Plane(); ev_plate(p, "stew"); return [p]

def s16_bowl(stt):
    p = Plane(); x, y, w = BOWL16; ev_bowl(p, "strip" if stt == "strip" else "empty", x, y, w); return [p]

SPIN = {"spin_a": (-70, .0), "spin_b": (20, .9), "spin_c": (110, .0), "spin_d": (200, -.9)}
def s16_dog(stt):
    d, blinked = stt
    p = Plane()
    if d == "lick":
        DC.dog(p, BOWL16[0] - 120, BOWL16[1] - 200, 122, yaw=-30, pitch=10, L=LF, rd=(.3, -1), body="fed0", pose="chin", collar="strip", head_yaw=-20,
               head_pitch=-15, mouth="lick", jaw=.35, tongue=True, eyes="closed", ears="forward", pips="raised", tail="up", wag=.5)
    else:
        vy, cu = SPIN[d]
        DC.dog(p, DOG16["x"], DOG16["y"], DOG16["s"], yaw=vy, pitch=8, L=LF, rd=(.3, -1), body="fed0", pose="stand", curve=cu, mouth="joy", jaw=.5,
               eyes="closed" if blinked else "open", ears="perk", pips="raised", head_yaw=(-30 if 60 < vy % 360 < 250 else 0), tail="up", wag=.8)
    coat_sheen(p, seed=17)
    return [p]

def s16_farmer(stt):
    blinked = stt
    p = Plane(); hx, hy, r = FARM16
    DC.farmer(p, hx, hy, r, -26, 10, HSPEC(mouth="smile", eyes="closed" if blinked else "open", lid=0.0, look=(-.6, .35)), LF, (-.4, -1), scarf="torn",
              bottom=chest_up(hy, r), hunch=.35, brows="up",
              arms=[dict(sh="near", hand=(hx - 230, hy + 560), hr=64, bend=-.25), dict(sh="far", hand=(hx + 90, hy + 720), hr=64, bend=.1, front=False)])
    return [p]

S16 = Shot(16, s16_bg, dict(props=s16_props, bowl=s16_bowl, dog=s16_dog, farmer=s16_farmer), s16_L,
           dict(props=0, bowl="strip", dog=("spin_a", False), farmer=False), median=42, keep=dict(dog=.82, farmer=.6), toe=(.42, 5.0, .03))

def shot16(c, f, st):
    a = act(st, "dog"); d = a.get("drawing")
    if isinstance(d, list): d = d[0]
    d = on_screen(st, "dog", d or "spin_a")
    lick = d == "lick_skid"
    if not lick and d not in SPIN: d = ["spin_a", "spin_b", "spin_c", "spin_d"][((f - 1562) // 4) % 4]
    sk = ch(st, "dog", "skid", 0.0) * 40
    items = [("props", 0), ("bowl", "empty" if lick else "strip", dict(dx=sk)),
             ("dog", ("lick", False) if lick else (d, blink(st, "dog")), dict(dx=sk, dy=ch(st, "dog", "dy", 0.0), scale=pop(st, "dog"), about=(DOG16["x"], DOG16["y"] + 250))),
             ("farmer", blink(st, "farmer"), dict(dy=ch(st, "farmer", "dy", 0.0)))]
    frame(c, st, S16, items, lambda c: lamp_flicker(c, st, yard(CAM16, "dusk_amber")["lamp"]))

def s17_props(stt):
    p = Plane(); ev_plate(p, "bread_onion")
    x, y, w = CRATE
    DC.contact(p, x, y + w * .55 + 40, w * .62, 22, alpha=.7, blur=10)
    DC.crate(p, x, y, w, el=.28, L=LF, rd=(.2, -1))
    DC.bowl(p, x, y - 22, 300, el=.36, state="chop", L=LF, rd=(.2, -1))
    return [p]

def s17_dog(stt):
    wag, blinked = stt
    p = Plane()
    DC.dog(p, DOG17["x"], DOG17["y"], DOG17["s"], yaw=-40, pitch=6, L=LF, rd=(.3, -1), body="fed8", pose="sit", mouth="closed", eyes="closed" if blinked else "open",
           ears="normal", pips="up", look=(.6, -.2), head_yaw=-10, tail="ground", wag=wag)
    coat_sheen(p, seed=17)
    return [p]

def s17_farmer(stt):
    blinked = stt
    p = Plane(); hx, hy, r = FARM16
    DC.farmer(p, hx, hy, r, -24, 6, HSPEC(mouth="smile", eyes="closed" if blinked else "happy", look=(-.5, .3)), LF, (-.4, -1), scarf="torn",
              bottom=chest_up(hy, r), hunch=.3, brows="proud",
              arms=[dict(sh="near", hand=(hx - 280, hy + 400), hr=64, bend=-.3), dict(sh="far", hand=(hx - 60, hy + 480), hr=64, bend=.25)])
    return [p]

S17 = Shot(17, s17_bg, dict(props=s17_props, dog=s17_dog, farmer=s17_farmer), s17_L, dict(props=0, dog=(-.6, False), farmer=False), median=42,
           keep=dict(dog=.82, farmer=.6), toe=(.42, 5.0, .03))

def shot17(c, f, st):
    a = act(st, "dog"); d = a.get("drawing")
    if isinstance(d, list) or not d: d = ["sit_wag_a", "sit_wag_b"][((f - 1661) // 6) % 2]
    wag = -.6 if d.endswith("_a") else .6
    items = [("props", 0), ("dog", (wag, blink(st, "dog")), dict(dy=ch(st, "dog", "dy", 0.0))), ("farmer", blink(st, "farmer"), dict(dy=ch(st, "farmer", "dy", 0.0)))]
    frame(c, st, S17, items, lambda c: lamp_flicker(c, st, yard(CAM16, "dusk_rose")["lamp"]))

def s18_props(stt):
    p = Plane(); ev_plate(p, "bread")
    x, y, w = CRATE
    DC.contact(p, x, y + w * .55 + 40, w * .62, 22, alpha=.7, blur=10)
    DC.crate(p, x, y, w, el=.28, L=LF, rd=(.2, -1))
    DC.cloth(p, x, y, w, el=.28, L=LF, rd=(.2, -1))
    DC.bowl(p, x, y - 24, 300, el=.36, state="steak", L=LF, rd=(.2, -1))
    return [p]

THUMP = {0: "ground", 1: "thump1", 2: "thump2"}
def s18_dog(stt):
    th = stt
    p = Plane()
    DC.dog(p, DOG18["x"], DOG18["y"], DOG18["s"], yaw=-30, pitch=12, L=LF, rd=(.3, -1), body="fed15", pose="chin", eyes="up", pips="up", ears="normal", look=(.2, -1),
           tail=THUMP[th])
    coat_sheen(p, seed=17)
    return [p]

def s18_farmer(stt):
    look = stt
    p = Plane(); hx, hy, r = FARM16
    if look == 0:
        spec = HSPEC(mouth="smile", eyes="closed", lid=.2); pitch = -12; brows = "proud"
    else:
        spec = HSPEC(mouth="flat", eyes="open", lid=.15, look=(-.8 * look, .9 * look)); pitch = 4 + 10 * look; brows = "up"
    def basin_hold(q_, h):
        DC.basin(q_, h[0] - 14, h[1] - 28, 290, lift=0.0, tilt=-14, L=LF, rd=(-.3, -1))
    DC.farmer(p, hx, hy, r, -18, pitch, spec, LF, (-.4, -1), scarf="napkin", bottom=chest_up(hy, r), hunch=.15, brows=brows,
              arms=[dict(sh="near", hand=(hx - 190, hy - 280), hr=64, bend=-.35, hold=basin_hold, before_head=False),
                    dict(sh="far", hand=(hx + 60, hy + 560), hr=64, bend=.4, napkin=True, napkin_at=.55)])
    return [p]

S18 = Shot(18, s18_bg, dict(props=s18_props, dog=s18_dog, farmer=s18_farmer), s18_L, dict(props=0, dog=0, farmer=0), median=40,
           keep=dict(dog=.82, farmer=.6), toe=(.42, 5.0, .03))

def shot18(c, f, st):
    th = ch(st, "dog", "thump", 0.0)
    ts = 0 if th <= .01 or th >= .99 else (1 if th < .5 else 2)
    pu = ch(st, "dog", "puff", 0.0)
    fl = on_screen(st, "farmer", "waiter_flourish_34FL")
    pupil = ch(st, "farmer", "pupil", 0.0)
    look = 0 if "flourish" in fl else (.5 if pupil < .5 else 1.0)
    items = [("props", 0), ("dog", ts, dict(dy=ch(st, "dog", "dy", 0.0))), ("farmer", look, dict(dy=ch(st, "farmer", "dy", 0.0), scale=pop(st, "farmer"),
                                                                                                 about=(FARM16[0], FARM16[1] + 500)))]
    def after(c):
        lamp_flicker(c, st, yard(CAM16, "dusk_violet")["lamp"])
        if 0 < pu < 1: dust_puff(c, DOG18["x"] - 230, DOG18["y"] + 120, pu, 70)
        # steam off the steak (loop 'bg:steam' rise): soft wisps on twos
        ff = (f // 2) * 2
        pt = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(8, 8))
        for i in range(3):
            ph = ((ff * .012 + i / 3) % 1.0)
            x = CRATE[0] - 28 + (i - 1) * 56 + 22 * math.sin(ph * 6 + i); y = CRATE[1] - 90 - ph * 280
            pt.setColor4f(skia.Color4f(1, .96, .9, .4 * math.sin(ph * math.pi))); c.drawCircle(x, y, 25 + ph * 36, pt)
    frame(c, st, S18, items, after)


# ====================================================================== SHOT 19: FLOOR_BOWL. Every last bite; the NOSE-PUSH.
CAM19 = zcam("FLOOR_BOWL", 1.2, 540, -300); TOD19 = "dusk_violet"   # the floor (and the bowl) a little higher: above the caption band
DOG19 = dict(x=310, y=950, s=195)       # ONE dog lying behind the bowl (as in 52): head (dog() anchors the HEAD) over the rim, collar at the neck
FARM19 = (870, 960, 180)                # chest-up beyond the bowl, the napkin on his forearm
BOWL19 = (590, 1110, 420)

def s19_dog_draw(p, mode="lick0", eyes_up=False):
    kw = dict(yaw=-30, pitch=10, L=LF, rd=(.5, -1), body="fed15", pose="chin", collar="strip", head_yaw=-20, head_pitch=-15, tail="up", wag=.4)
    if mode in ("lick0", "lick1"):
        return DC.dog(p, DOG19["x"], DOG19["y"], DOG19["s"], mouth="lick", jaw=.2 if mode == "lick1" else .35, tongue=True, eyes="half", lid=.25,
                      ears="forward", pips="flat", look=(.7, .6), **kw)
    return DC.dog(p, DOG19["x"], DOG19["y"], DOG19["s"], mouth="closed", eyes="up" if eyes_up else "open", lid=.1, ears="normal", pips="up",
                  look=(.7, -1) if eyes_up else (.7, .5), **kw)

def s19_bg(): return yard(CAM19, TOD19)["img"]
def s19_L():
    L = dict(yard(CAM19, TOD19)["L"]); L["vig"] = .22; return L

def s19_bowl(stt):
    p = Plane(); x, y, w = BOWL19
    DC.contact(p, x, y + w * .3, w * .55, 26, alpha=.75, blur=10)
    DC.bowl(p, x, y, w, el=.42, state="empty", L=LF, rd=(.3, -1))
    return [p]

def s19_dog(stt):
    mode, eyes_up = stt
    p = Plane(); s19_dog_draw(p, mode, eyes_up); coat_sheen(p, seed=19)
    return [p]

def s19_farmer(stt):
    falter, blinked = stt
    p = Plane(); hx, hy, r = FARM19
    spec = HSPEC(mouth="flat" if falter else "smile", eyes="closed" if blinked else "open", lid=.25, look=(-.7, .8))
    def basin_hold(q_, h):
        DC.basin(q_, h[0] + 24, h[1] - 14, 250, lift=0.0, tilt=10, L=LF, rd=(-.3, -1))
    DC.farmer(p, hx, hy, r, -34, 22, spec, LF, (-.4, -1), scarf="napkin", bottom=chest_up(hy, r), hunch=.35,
              brows="worried" if falter else "soft",
              arms=[dict(sh="near", hand=(hx - 190, hy + 560), hr=60, bend=-.35, napkin=True, napkin_at=.5),
                    dict(sh="far", hand=(hx + 120, hy - 60), hr=64, bend=.25, hold=basin_hold)])
    return [p]

S19 = Shot(19, s19_bg, dict(bowl=s19_bowl, farmer=s19_farmer, dog=s19_dog), s19_L, dict(bowl=0, dog=("lick0", False), farmer=(False, False)),
           median=40, keep=dict(dog=.84, farmer=.6), toe=(.42, 5.0, .03))

def shot19(c, f, st):
    d = on_screen(st, "dog", "eat_last_34FR_floor")
    push = ch(st, "bowl", "push", 0.0) * 30
    if "push" in d:
        mode = "push"; eu = ch(st, "dog", "pupil", 0.0) >= .5
    else:
        chew = ch(st, "dog", "chew", 0.0); mode = "lick1" if (chew % 1.0) >= .5 else "lick0"; eu = False
    fd = on_screen(st, "farmer", "knee_face_corner_34L")
    items = [("bowl", 0, dict(dx=push)), ("farmer", ("falter" in fd, blink(st, "farmer")), dict(dy=ch(st, "farmer", "dy", 0.0))),
             ("dog", (mode, eu), dict(dx=push * .8, dy=ch(st, "dog", "dy", 0.0), scale=pop(st, "dog"), about=(DOG19["x"], DOG19["y"] + 200)))]
    frame(c, st, S19, items)


# ====================================================================== SHOT 52: KEN_IN_LOW, dusk_cool. The raw bone, untouched.
TOD52 = "dusk_cool"
BOWL52 = (560, 1010, 380)
DOG52 = dict(x=300, y=800, s=190)
FARM52 = (760, 600, 50)

def s52_bg(): return yard(CAM1, TOD52, **Y1KW)["img"]
def s52_L():
    L = dict(yard(CAM1, TOD52, **Y1KW)["L"]); L["vig"] = .24
    L["haze"] = list(L.get("haze", [])) + [[1300, 1920, [.1, .12, .2], .3]]
    return L

def s52_farmer(stt):
    blinked = stt
    p = Plane(); hx, hy, r = FARM52
    st_ = yard(CAM1, TOD52, **Y1KW)["pts"]["step"]
    DC.farmer(p, hx, hy, r, -12, 18, HSPEC(mouth="flat", eyes="closed" if blinked else "half", lid=.4, look=(0, .8)), LF, (0, -1), scarf="bandage",
              legs="sit", bottom=3.9, ground=st_[1] + 40, hunch=.5, brows="worried",
              arms=[dict(sh="left", hand=(hx - 8, hy + r * 3.3), hr=r * .3, bend=-.2), dict(sh="right", hand=(hx + r * .4, hy + r * 3.5), hr=r * .3, bend=.2)])
    return [p]

def s52_fence(stt): return [run_plane(yard(CAM1, TOD52, **Y1KW))]

def s52_stack(stt):
    p = Plane(); x, y, w = STACK1
    DC.contact(p, x, y, w * .6, 22, alpha=.7, blur=10)
    DC.stack(p, x, y, w, L=LF, rd=(-.6, -1)); return [p]

def s52_bowl(stt):
    p = Plane(); x, y, w = BOWL52
    DC.contact(p, x, y + w * .28, w * .55, 26, alpha=.75, blur=12)
    DC.bowl(p, x, y, w, el=.4, state="bone", L=LF, rd=(.2, -1))
    return [p]

def s52_dog(stt):
    blinked = stt
    p = Plane()
    DC.dog(p, DOG52["x"], DOG52["y"], DOG52["s"], yaw=-40, pitch=10, L=LF, rd=(.5, -1), body="fed15", pose="chin", eyes="closed" if blinked else "open",
           lid=.35, pips="flat", ears="normal", look=(.7, .4), head_yaw=-12, tail="ground")
    return [p]

S52 = Shot(52, s52_bg, dict(farmer=s52_farmer, fence=s52_fence, stack=s52_stack, bowl=s52_bowl, dog=s52_dog), s52_L,
           dict(farmer=False, fence=0, stack=0, bowl=0, dog=False), median=34, keep=dict(dog=.84, farmer=.6), toe=(.44, 5.5, .028))

def shot52(c, f, st):
    items = [("farmer", blink(st, "farmer"), dict(dy=ch(st, "farmer", "dy", 0.0))), ("fence", 0), ("stack", 0), ("bowl", 0),
             ("dog", blink(st, "dog"), dict(dy=ch(st, "dog", "dy", 0.0)))]
    frame(c, st, S52, items, lambda c: lamp_flicker(c, st, yard(CAM1, TOD52, **Y1KW)["lamp"]))


# ====================================================================== registry
import placeholder as PH
SHOTS = {str(k): v for k, v in PH.shots_for("A").items()}
SHOTS.update({"1": shot1, "2": shot2, "3": shot3, "4": shot4, "5": shot5, "6": shot6, "16": shot16, "17": shot17, "18": shot18,
              "19": shot19, "52": shot52})
