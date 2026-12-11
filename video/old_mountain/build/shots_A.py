"""shots_A.py - Artist A: old_mountain shots 1-6 (the hook: the walk, the trip, the fall, the roll, the landing, the sit, the face
drains), 9-11 (the rule, the jupan set to three, the hill's shadow), 39-41 (the trust fall, the laughing roll, the climb) and 59-60 (the
close at sunrise: frame 1's lens answered, one bead flicked UP).

Every shot = a few kept pictures (one per drawing state): the Pass render from mountain_cast (ONE 3D layout, a named or aimed camera, a
light state) + figures painted from mountain_cast, the depthlight light pass and ONE fixed grade per shot (measured on its reference
state, clamped: black point <= .05), each layer finished over the bg and cut to its own alpha, so the moves (the roll path, the stick's
cartwheel, the jupan's fall) are placed per frame. A smooth toe on luminance (toe_curve) sets the deep neutral blacks. Drawings come
from beats_full.json (drawing -> drawing_b at blend >= .5, latched); eased channels are read per frame; the camera is the beats' own
(scenelib.camera). grade.SHOT_MOUNTAIN[shot] is None (baked here).

LOCAL TIMING OVERRIDES (Critic review v1, lead 2026-12-11; beats_full.json is NOT edited - B and C work from it in parallel):
  shot 1  (MAJ-01)  the old man's and the stick's channels are read 12 frames AHEAD (retimed()): the trip drawing lands on f50 (was 62),
                    the stick's cartwheel flight is the same path, 12 frames earlier (f50-74).
  shot 10 (MAJ-02)  the jupan's channels are read 19 frames ahead: the hand enters ~f952, the beads latch at THREE on f963 (was ~976);
                    the count highlight + 2 clack ticks on f963-968; the pushing hand sits BESIDE the frame, never over the rods.
  shot 6  (MAJ-03)  the cheek drain is a 2-step latch: half-drained on f553, fully drained on f559 (was one swap at 573); the cloud
                    light is read 20 frames ahead (under way at 553, full ~560).
  shot 60 (MAJ-05)  a push-in on the jupan for the last flick: 1.0 -> 1.75 over f5844-5852, held to f5878, out by f5892 (the jupan is
                    ~65 % of the width); the moving bead (years units, lower bead 3) gets the highlight + ticks on f5861-5866; the thumb
                    pushes from below, never over the bead.
  shot 2  (MIN-04)  the fall is keyed here per frame (no hang): an accelerating plank fall onto the stone f87-112, a 2-frame squash at
                    the contact (f112-113), a small settle, then lying across the stone (the beats' path channel is not used)."""
import os, sys, math, json, hashlib, glob
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import mountain_cast as MC
from mountain_cast import D, Plane, ellipse, spline, poly, rast, mix, INK_W, W, H, LIN, HSPEC, PAL
import scenelib as SL
import shotutil as U

KP = MC.Keeper(os.path.join(HERE, "cache_A"), "A1", files=(os.path.abspath(__file__),))
RIM = MC.RIM
_FLARE = [0.0]
_torso0 = MC.torso
def _make_flared():
    """the shared torso with the body widened below the chest into a bell, used only while _FLARE is set (inside OLD() here): a chest-up
    body running to the frame bottom otherwise reads as a tube. A copy, so the frozen cast stays unchanged (its edits re-bake every artist)."""
    import inspect
    s = inspect.getsource(_torso0)
    assert "        wd = wf * .82" in s
    s = s.replace("        wd = wf * .82", "        wf *= 1 + _FL[0] * min(1.0, max(0.0, dd - 1.8) / 5.0)\n        wd = wf * .82")
    g = dict(MC.__dict__); g["_FL"] = _FLARE
    exec(compile(s, "torso_flared", "exec"), g)
    return g["torso"]
_TF = _make_flared()
def _torso_switch(*a, **k): return (_TF if _FLARE[0] else _torso0)(*a, **k)
MC.torso = _torso_switch       # identical to the cast's torso whenever _FLARE is 0 (every other artist's call)
def _belled(fn):
    def g(*a, flare=.42, **k):
        """the cast figure with the bell body when chest-up (bottom > 5.5)"""
        _FLARE[0] = flare if k.get("bottom", 6.5) > 5.5 else 0.0
        try: return fn(*a, **k)
        finally: _FLARE[0] = 0.0
    return g
OLD = _belled(MC.old_man)
_layer_v = "bell1" + MC._deep_src(_belled) + MC._deep_src(_make_flared)    # the layers' figures go through these: their edits re-bake
VIL = _belled(MC.villager)

def retimed(st, f, shifts):
    """LOCAL TIMING OVERRIDE (see the header): a copy of st whose actors in `shifts` {actor: frames ahead} (and 'light' if given) are read
    from the beats at f + shift, clamped inside the same shot. Returns (st2, g) with g the shifted frame of the first actor."""
    f0, f1 = int(st.get("f0", 0)), int(st.get("f1", f + 1))
    st2 = dict(st); st2["actors"] = dict(st.get("actors") or {}); g = f
    for i, (aid, d) in enumerate(shifts.items()):
        gg = max(f0, min(f1 - 1, f + d))
        if i == 0: g = gg
        s = tl_state(gg)
        if aid == "light": st2["light"] = s.get("light")
        else: st2["actors"][aid] = (s.get("actors") or {}).get(aid)
    return st2, g

_TLX = [None]
def tl_state(f):
    """the beats' state at another frame (contacts are read from the roll channel one and two frames back)"""
    if _TLX[0] is None:
        import timeline as TLM_; _TLX[0] = TLM_.Timeline()
    return _TLX[0].state(f)

LF = (-.35, -.45, .82)          # the figures' key: a soft front fill (the sun behind gives the rim)

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}

def on_screen(st, aid, default):
    a = act(st, aid); d = a.get("drawing")
    if not d: return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return d

def ch(st, aid, name, default=0.0):
    v = act(st, aid).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default

def light_ch(st, name, default=0.0):
    v = (st.get("light") or {}).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default

def pop(st, aid):
    b = ch(st, aid, "blend", 1.0); return 1.0 + max(0.0, b - 1.0) * .6

def lerp(a, b, t): return a + (b - a) * t
def clamp01(x): return max(0.0, min(1.0, x))
def blink(st, aid): return bool(act(st, aid).get("blink"))

def swap(st, aid, name, frame, f):
    """latched swap: drawing `name` from the first frame it is on screen (blend >= .5) on every later frame of the shot"""
    return U.latched(st, aid, [name], frame, f)

def mix_of(st, aid, name):
    """blend 0..1 toward drawing `name` (eased swaps), 1 once it is the drawing"""
    v = U.blend_of(st, aid, name)
    return 0.0 if v is None else v

def tag_folk(c, st, f):
    """the source plate 'A Korean folktale' as the timeline keys it (lead: 0-261, no slide, fades out at 261)"""
    for ov in (st.get("overlays") or {}).values():
        if not isinstance(ov, dict) or ov.get("type", ov.get("kind")) != "source_tag" or not ov.get("on"): continue
        a = float(ov.get("alpha", 1.0)) * (1.0 - float(ov.get("out_p") or 0.0))
        if a <= .003: continue
        if a < .999:
            c.saveLayerAlpha(None, int(255 * a)); MC.source_tag(c, ov.get("text", "A Korean folktale"), 1.0); c.restore()
        else: MC.source_tag(c, ov.get("text", "A Korean folktale"), 1.0)

def rd_to(a, b):
    d = np.array(b, float) - np.array(a, float); n = np.linalg.norm(d)
    return (float(d[0] / n), float(d[1] / n)) if n > 1e-6 else (1.0, -.3)

# ====================================================================== the Pass, kept
def P_(z, dx=0.0, h=0.0):
    x = float(MC.path_x(z)) + dx; return (x, float(MC.ground_h(x, z)) + h, float(z))

def aimed(eye, target, f, at=None, want=None, roll=0.0, up=(0, 1, 0)):
    """a Pass camera from eye to target; if at (a world point) and want (screen x, y): the frame centre is shifted so `at` lands there"""
    c = MC.Pass.cam_at(eye, target, f=f, roll=roll, up=up)
    if at is not None and want is not None:
        x, y = c.pt(at); c.cx += want[0] - x; c.cy += want[1] - y
    return c

def pass_r(name, camfn, tod, **kw):
    """the Pass render for a camera (a function -> PCam), kept: img (with the layout's grass), occl, and meta (pts, L, sun, horizon)"""
    def mk():
        r = MC.Pass().render(camfn(), tod, pine_green=True, **kw)
        return np.concatenate([r["img"], r["occl"][..., None]], axis=2)
    def mkm():
        cm = camfn(); r = MC.Pass().render(cm, tod, pine_green=True, **kw)
        return dict(pts={k: list(map(float, v)) for k, v in r["pts"].items()}, L=json.loads(json.dumps(r["L"], default=float)),
                    sun=list(map(float, r["sun_xy"])), horizon=float(r["horizon"]), stone_r=float(cm.rad(MC.stone_pos(), .42)))
    ex = (repr(kw), MC._deep_src(camfn), U.consts_key(globals()))
    a = U.arr_cache(KP, "pass_" + name, mk, *ex)
    m = KP.json("pass_%s_meta" % name, mkm, *ex)
    return dict(img=a[..., :3], occl=a[..., 3], **m)

# ====================================================================== the Shot (one fixed grade, kept layers)
def toe_curve(img, toe):
    """part of the shot's ONE baked grade: a smooth toe on luminance below `knee` (no kink), the ink and the deepest shadows to deep
    NEUTRAL darks; a floor keeps them off pure black. toe = (knee, q0[, floor])."""
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .85
    out = out * (1 - n) + (out * .35 + y[..., None] * .65) * n
    return np.clip(out, 0, 1).astype(np.float32)

class Shot:
    """bg(): raw float rgb. layers: name -> fn(state) -> list of Planes. L: light-pass dict or fn. ref: {layer: state} the reference
    picture the ONE grade is measured on (clamped). keep: {layer: k} the painted colours mixed back inside the layer's mask."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, occl="ref", chroma=.92, keep=None, toe=(.42, 4.0, .03), restore=None):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = n, bg, layers, L, ref, median, occl, chroma
        self.keep = keep or {}; self.toe = toe; self.restore = restore or {}
        self._bg = None; self._prm = None; self._occl = None
        self.src = MC._deep_src(bg) + "".join(MC._deep_src(f) for f in layers.values()) + (MC._deep_src(L) if callable(L) else repr(L))[:4000]
        self.src += U.consts_key(globals())
    def raw_bg(self):
        if self._bg is None: self._bg = U.arr_cache(KP, "bg%s" % self.n, self.bgfn, hashlib.sha1(self.src.encode()).hexdigest())
        return self._bg
    def occl(self):
        if self._occl is None:
            def mk():
                a = np.zeros((H, W), np.float32)
                for nm, stt in self.ref.items():
                    for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                return cv2.GaussianBlur(a, (0, 0), 6)
            self._occl = U.arr_cache(KP, "occl%s" % self.n, mk, hashlib.sha1(self.src.encode()).hexdigest(), repr(self.ref))
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return MC.grade_clamp(MC.grade_params(MC.light_pass(img, self.L_of(), self.occl()), self.median))
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return toe_curve(MC.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma), self.toe)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm(), repr(self.toe))
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = MC.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            if nm in self.keep: fin = MC.keep_mix(fin, img, a, keep=self.keep[nm], prm=self.prm())
            if nm in self.restore: fin = MC.restore(fin, a, self.restore[nm])
            fin = toe_curve(fin, self.toe)
            return MC.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt),
                       repr(self.keep.get(nm)), repr(self.toe), _layer_v)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0, blur=0.0, sx=1.0, sy=1.0):
    if sx != 1.0 or sy != 1.0:              # a screen-space squash (contact) about the moved `about`, then the usual turn and scale
        img, (x0, y0) = item
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.save(); c.translate(ax + dx, ay + dy); c.scale(sx, sy); c.translate(-ax - dx, -ay - dy)
        put(c, item, dx, dy, alpha, scale, about, rot, blur); c.restore(); return
    if blur < .3: return MC.put(c, item, dx, dy, alpha, scale, about, rot)
    img, (x0, y0) = item
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha, ImageFilter=skia.ImageFilters.Blur(blur, blur)))
    c.restore()

def frame(c, st, S, items, after=None, pan=None):
    """the finished bg under the beats' camera, then items [(layer, state, dict(dx, dy, alpha, scale, about, rot, blur, sx, sy))] in order.
    pan=(dx, dy, s): the bg drawn scaled s about the frame centre and shifted (a camera that follows the action across the plate)"""
    with SL.camera(c, st):
        img, _ = S.bg()
        if pan:
            pdx, pdy, ps = pan
            w2, h2 = W * ps / 2, H * ps / 2
            c.drawImageRect(img, skia.Rect.MakeLTRB(W / 2 - w2 + pdx, H / 2 - h2 + pdy, W / 2 + w2 + pdx, H / 2 + h2 + pdy), LIN)
        else:
            c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)
            c.drawImage(img, 0, 0, LIN)
        for it in items:
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            put(c, S.layer(nm, stt), **kw)
        if after: after(c)

def glow_add(c, x, y, r, col, k):
    if k <= .003: return
    pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
    pt.setShader(skia.GradientShader.MakeRadial((x, y), r, [skia.Color4f(col[0], col[1], col[2], k), skia.Color4f(col[0], col[1], col[2], 0)]))
    c.drawCircle(x, y, r, pt)

def wash(c, col, k, rect=None, grad=None):
    """a screen-space multiply wash (a cloud or hill shadow): col rgb, k 0..1; grad=(y0, y1) fades it in from y0 to y1"""
    if k <= .003: return
    pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kMultiply)
    cc = [1 - (1 - v) * k for v in col]
    if grad:
        pt.setShader(skia.GradientShader.MakeLinear([(0, grad[0]), (0, grad[1])], [skia.Color4f(1, 1, 1, 1), skia.Color4f(cc[0], cc[1], cc[2], 1)]))
    else: pt.setColor4f(skia.Color4f(cc[0], cc[1], cc[2], 1))
    c.drawRect(rect or skia.Rect.MakeLTRB(-60, -60, W + 60, H + 60), pt)

def plane_of(fn):
    p = Plane(); fn(p); return p

def grass_fg(p, y0, y1, seed=0, col="#6a8c5c", lit="#aac476", dens=1.0, x0=-40, x1=W + 40):
    """near-lens grass in cool shade across the bottom (the band's dark field, and the 'something in front' of a chest-up figure): a soft
    base with painted patches, then many blades in three tones, tips standing above the base's edge"""
    r_ = np.random.default_rng(seed)
    edge = [(x0, y1 + 200), (x0, y0 + 60)] + [(x0 + (x1 - x0) * u, y0 + 30 * math.sin(u * 9 + seed) + 20) for u in np.linspace(.1, .9, 7)] + [(x1, y0 + 10), (x1, y1 + 200)]
    m = p.flat(spline(edge, t=.4), col)
    mf = m.full()
    for k in range(8):                    # a smooth darkening toward the lens (a flat base fails the flat gate)
        yk = y0 + (y1 + 200 - y0) * k / 8.0
        p.multiply(poly([(x0, yk), (x1, yk), (x1, y1 + 220), (x0, y1 + 220)]), (.93, .94, .96), alpha=.6, clip=mf, blur=50)
    for i in range(int(40 * dens)):       # painted patches inside the base
        cx, cy = r_.uniform(x0, x1), r_.uniform(y0 + 40, y1 + 100)
        p.flat(ellipse(cx, cy, r_.uniform(50, 140), r_.uniform(20, 50), rot=r_.uniform(-20, 20)), mix(col, lit if r_.random() < .5 else "#3a5040", r_.uniform(.15, .35)), alpha=.8, clip=mf, blur=6)
    for i in range(int(260 * dens)):
        x = r_.uniform(x0, x1); yb = r_.uniform(y0 + 40, y1 + 160); L = r_.uniform(60, 170)
        an = -math.pi / 2 + r_.uniform(-.5, .5)
        cc = mix(col, lit if r_.random() < .6 else "#34483a", r_.uniform(.2, .6))
        p.stroke([(x, yb), (x + L * .3 * math.cos(an), yb - L * .55), (x + L * .45 * math.cos(an), yb - L)], r_.uniform(7, 14), 1.5, cc, taper=(0, .8))

def edge_tufts(p, n=70, seed=0, col="#5a7a3a", lit="#9ab85a", L=60):
    """grass blades growing up over a lying figure's outline (it lies IN the grass, seen from above): a Plane to put OVER it"""
    r_ = np.random.default_rng(seed); q = Plane()
    m = (p.a > .5).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cs: return q
    pts = np.concatenate([c[:, 0, :] for c in cs], 0)
    for i in r_.choice(len(pts), min(n, len(pts)), replace=False):
        x, y = map(float, pts[i]); an = r_.uniform(0, 2 * math.pi); ln = r_.uniform(.5, 1) * L
        x0, y0 = x - math.cos(an) * ln * .45, y - math.sin(an) * ln * .45
        cc = mix(col, lit, r_.uniform(0, .8))
        q.stroke([(x0, y0), (x0 + math.cos(an) * ln * .5 + r_.uniform(-6, 6), y0 + math.sin(an) * ln * .5), (x0 + math.cos(an) * ln, y0 + math.sin(an) * ln)],
                 r_.uniform(5, 9), 1.2, cc, taper=(0, .85))
    return q

def grass_dent(p, grow=26, k=.62, col="#1a3018"):
    """the grass pressed flat around a body that slapped down: a darker silhouette all round it (lead), under everything"""
    a = cv2.dilate((p.a > .3).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1, 2 * grow + 1))).astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), 7) * k
    s = Plane(); s.rgb[:] = np.array(D.C(col), np.float32) * a[..., None]; s.a[:] = a; return s

def flying_blades(step, n=30, seed=332):
    """loose grass blades thrown up by the contact (332), seen from above: out from the body's edge, turning, on twos (step 0..5)"""
    r_ = np.random.default_rng(seed); p = Plane()
    hx, hy = TD["head"]
    for i in range(n):
        a0 = r_.uniform(0, 2 * math.pi); rx, ry = r_.uniform(300, 420), r_.uniform(420, 620)
        bx, by = hx + rx * math.cos(a0), hy + 380 + ry * math.sin(a0)
        if not (60 < bx < 1020 and 230 < by < 1270): continue
        d = 22 + 34 * step; L_ = r_.uniform(30, 52) * (1 + .12 * step); an = r_.uniform(0, math.pi) + step * r_.uniform(.3, .7)
        x, y = bx + d * math.cos(a0), by + d * math.sin(a0) - 10 * step
        if step >= 4 and i % 2: continue
        cc = mix("#5a7a3a", "#b4c872", r_.uniform(0, 1))
        p.stroke([(x - L_ / 2 * math.cos(an), y - L_ / 2 * math.sin(an)), (x + L_ / 2 * math.cos(an), y + L_ / 2 * math.sin(an))], 7, 2, cc, taper=(0, .7))
    return p

def ground_shadow(p, dx=16, dy=22, blur=14, k=.55, col="#1c2a1c"):
    """a lying figure's shadow on the grass, from the plane's own alpha (offset away from the light): returns a Plane to put UNDER it"""
    a = np.roll(np.roll(p.a, int(dy), 0), int(dx), 1)
    a = cv2.GaussianBlur(cv2.dilate(a, np.ones((9, 9), np.uint8)), (0, 0), blur) * k
    s = Plane(); s.rgb[:] = np.array(D.C(col), np.float32) * a[..., None]; s.a[:] = a; return s

def td_legs(p, hx, hy, r, bottom_y, spread=.18, col=None, shade=None, L=LF, rd=(.5, -1), feet="sandal"):
    """legs seen from straight above (a body lying face up): two baji legs from the hips, a little apart, the feet toes-up and turned out"""
    col = col or PAL["hanbok_white"]; shade = shade or PAL["hanbok_shade"]
    for sg in (-1, 1):
        hip = (hx + sg * r * .5, hy + r * 3.7); ft = (hx + sg * r * (.7 + spread * 3), bottom_y - r * .35)
        knee = ((hip[0] + ft[0]) / 2 + sg * r * (.1 + spread * .8), (hip[1] + ft[1]) / 2)      # knees fallen outward
        sh = D.taper_poly([hip, knee, ft], r * 1.05, r * .6, taper=(0, 0))
        m = MC.form(p, sh, col, light=L, shade=shade, core=.1, grad=.7, rim=RIM, rim_dir=rd, rim_px=6, ink=12, R=r * .5)
        p.stroke([(knee[0] - r * .3, knee[1] - r * .4), (knee[0] + r * .2, knee[1] + r * .1)], 6, 1, mix(shade, "#3a3040", .3), alpha=.6, clip=m.full(), taper=(.1, .7))
        band = (ft[0], ft[1] - r * .05)
        p.stroke([(band[0] - r * .32, band[1]), (band[0] + r * .32, band[1] - r * .03)], r * .2, r * .2, mix(col, "#7a7a8a", .35), taper=(0, 0))
        fx, fy = ft[0] + sg * r * .12, ft[1] + r * .3        # the foot, toes up, turned out
        sole = ellipse(fx + sg * r * .08, fy - r * .05, r * .3, r * .4, rot=-sg * (25 + 40 * spread))
        MC.form(p, sole, PAL["sandal"] if feet == "sandal" else "#f1ece2", light=L, shade="#8a7040" if feet == "sandal" else "#b9b4b8", core=.1, rim=RIM,
                rim_dir=rd, rim_px=4, ink=10, R=r * .2)
        if False:
            for j in range(-2, 3): p.stroke([(fx - r * .22, fy + j * r * .12), (fx + r * .22, fy + j * r * .12 - sg * r * .05)], 3, 3, "#8a6a3a", alpha=.7, taper=(0, 0))

# ====================================================================== the figures (one function each, so a kept picture keys on it)
def stick_line(hand, ang, L0=520.0, up=.35):
    """the stick through a ball hand at screen angle ang (degrees from straight down), `up` of it above the hand"""
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a)
    return (hand[0] - dx * L0 * up, hand[1] - dy * L0 * up, hand[0] + dx * L0 * (1 - up), hand[1] + dy * L0 * (1 - up))

def stick_plane(cx, cy, L0, rot, r=100):
    """the walking stick alone, centred at (cx, cy), turned rot degrees"""
    p = Plane(); a = math.radians(rot); dx, dy = math.sin(a) * L0 / 2, math.cos(a) * L0 / 2
    MC.walking_stick(p, cx - dx, cy - dy, cx + dx, cy + dy, r=r, L=LF, rd=(.6, -1)); return p

def jupan_plane(x, y, w, ang, years=0.0, months=0.0, tilt=0.0, rd=(.6, -1)):
    p = Plane(); MC.jupan(p, x, y, w, ang, LF, rd, state=dict(years=years, months=months, second=0), tilt=tilt); return p

def roll_body(p, R, face, k, stains, rd, clothes="outdoor", cheeks="pink", age="now"):
    """one of the 4 log-roll drawings, drawn UPRIGHT at the canonical spot (540, 560): k 0 front, 1 side, 2 back three-quarter (cheek,
    ear and brow tips show), 3 the other side. Turn it 90 degrees on screen to lie across the frame."""
    yaw = (0, 75, 125, -75)[k]
    spec = dict(laugh=HSPEC(eyes="happy", mouth="laugh"), swirl=HSPEC(eyes="swirl", mouth="o"), alarm=HSPEC(eyes="wide", mouth="o"))[face]
    hx, hy = 540, 560
    OLD(p, hx, hy, R, yaw=yaw, pitch=-6, spec=spec, L=LF, rd=rd, cheeks=cheeks, health="well", age=age, clothes=clothes, stains=stains,
               legs="stand", ground=hy + R * 6.6, bottom=4.0, brows="lifted" if face != "laugh" else "joy",
               arms=[dict(sh="near", hand=(hx + R * .7, hy + R * 2.7), hr=R * .32, bend=.25), dict(sh="far", hand=(hx - R * .8, hy + R * 2.5), hr=R * .32, front=False)])
ROLL_C = (540, 560 + 105 * 3.0)       # the canonical roll body's middle (R = 105): the sprite's turning point

# ====================================================================== SHOT 1: PATH_WALK, afternoon_warm. He walks, humming; THE TRIP.
def cam1():
    sp = MC.stone_pos()
    return aimed(P_(38.6, 1.6, .55), (sp[0], sp[1] + .2, sp[2] + 3), 1150.0, at=sp, want=(700, 950))
FIG1 = (330, 560, 150)
HAND1 = (560, 760)

def s1_bg():
    return pass_r("p1", cam1, "afternoon_warm", cairn=False)["img"]

def s1_L():
    pr = pass_r("p1", cam1, "afternoon_warm", cairn=False); L = dict(pr["L"])
    L["haze"] = list(L.get("haze", [])) + [[1260, 1920, [.2, .22, .2], .22]]
    L["vig"] = .18; return L

def s1_rd():
    return rd_to(FIG1[:2], pass_r("p1", cam1, "afternoon_warm", cairn=False)["sun"])

def s1_old(stt):
    trip, blinked = stt
    p = Plane(); hx, hy, r = FIG1
    if not trip:
        OLD(p, hx, hy, r, yaw=24, pitch=-10, spec=HSPEC(eyes="closed", mouth="hum", lid=0.0), L=LF, rd=s1_rd(), cheeks="pink", clothes="outdoor",
                   bundle=True, bottom=U.chest_up(hy, r), stick=stick_line(HAND1, -28),
                   arms=[dict(sh="near", hand=HAND1, hr=48, bend=-.15), dict(sh="far", hand=(hx - 250, hy + 470), hr=46, front=False)])
    else:
        OLD(p, hx, hy, r, yaw=24, pitch=14, spec=HSPEC(eyes="wide", mouth="o", lid=0.0), L=LF, rd=s1_rd(), cheeks="pink", clothes="outdoor",
                   bundle=True, bottom=U.chest_up(hy, r), brows="lifted",
                   arms=[dict(sh="near", hand=(hx + 330, hy + 220), hr=48, bend=-.3), dict(sh="far", hand=(hx - 300, hy + 160), hr=46, bend=.2, front=False)])
    return [p]

def s1_stick(stt):
    return [stick_plane(540, 700, 520, 0)]

def s1_fg(stt):
    p = Plane(); grass_fg(p, 1200, 1920, seed=1, dens=.8); return [p]

S1 = Shot(1, s1_bg, dict(old=s1_old, stick=s1_stick, fg=s1_fg), s1_L, dict(old=(False, False)), median=44, keep=dict(old=.55))

def shot1(c, f, st):
    st, g = retimed(st, f, dict(old=12, stick=12))          # MAJ-01: the trip lands on f50
    trip = swap(st, "old", "trip_34FR_low", 62, g)
    items = []
    if trip:
        items.append(("old", (True, False), dict(dy=ch(st, "old", "dy"), rot=8 * pop(st, "old"), scale=pop(st, "old"), about=(FIG1[0], FIG1[1] + 420))))
    else:
        items.append(("old", (False, False), dict(dy=ch(st, "old", "dy"))))
    if swap(st, "stick", "cartwheel", 62, g):
        t = ch(st, "stick", "arc", 0.0)
        x = lerp(HAND1[0], 1250, t); y = lerp(HAND1[1] - 60, -200, t) - 520 * t * (1 - t)
        items.append(("stick", 0, dict(dx=x - 540, dy=y - 700, rot=-28 + ch(st, "stick", "rot_add"), about=(540, 700))))
    items.append(("fg", 0))
    frame(c, st, S1, items)
    tag_folk(c, st, f)

# ====================================================================== SHOT 2: STONE_GROUND. The rigid fall over the stone.
def cam2():
    sp = MC.stone_pos()
    return aimed((sp[0] + .35, sp[1] + .05, sp[2] - 1.6), (sp[0], sp[1] + 1.9, sp[2] + 2.0), 820.0, at=(sp[0], sp[1] + .1, sp[2]), want=(540, 1130))
FALL2 = (520, 640, 130)

def s2_bg(): return pass_r("p2", cam2, "afternoon_warm", stone=True)["img"]
def s2_L():
    L = dict(pass_r("p2", cam2, "afternoon_warm")["L"]); L["vig"] = .32
    L["haze"] = list(L.get("haze", [])) + [[1240, 1920, [.16, .2, .18], .25]]; return L
def s2_rd(): return rd_to(FALL2[:2], pass_r("p2", cam2, "afternoon_warm")["sun"])

def s2_old(stt):
    p = Plane(); hx, hy, r = FALL2
    OLD(p, hx, hy, r, yaw=12, pitch=24, spec=HSPEC(eyes="wide", mouth="o", lid=0.0), L=LF, rd=s2_rd(), cheeks="pink", clothes="outdoor",
               bundle=True, bottom=7.5, brows="lifted", sash_jupan=False,
               arms=[dict(sh="near", hand=(hx + 260, hy + 120), hr=44, bend=-.3), dict(sh="far", hand=(hx - 250, hy + 100), hr=44, bend=.25, front=False)])
    return [p]
def s2_jupan(stt): return [jupan_plane(700, 760, 300, -20)]
def s2_stick(stt): return [stick_plane(540, 400, 600, 0)]
def s2_fg(stt):
    p = Plane(); r_ = np.random.default_rng(4)
    for i in range(46):     # grass blades in the near plane, either side of the stone
        x = r_.uniform(-40, W + 40); yb = r_.uniform(1250, 1980); L0 = r_.uniform(160, 420)
        if 300 < x < 780 and yb < 1300: continue
        an = -math.pi / 2 + r_.uniform(-.35, .35)
        p.stroke([(x, yb), (x + L0 * .25 * math.cos(an), yb - L0 * .55), (x + L0 * .4 * math.cos(an), yb - L0)], r_.uniform(14, 26), 2, mix("#2a4630", "#5e7e44", r_.uniform(0, .5)), taper=(0, .8))
    return [p]

def s2_stone(stt):
    """the stone's own pixels laid back over the falling body (he pitches over it, his legs behind it)"""
    pr = pass_r("p2", cam2, "afternoon_warm"); (sx, sy), rr = pr["pts"]["stone"], pr["stone_r"]
    m = rast(ellipse(sx, sy - rr * .28, rr * 1.02, rr * .78)).full()
    m = cv2.GaussianBlur(m, (0, 0), 1.2)
    p = Plane(); p.rgb[:] = pr["img"] * m[..., None]; p.a[:] = m; return [p]

def s2_near(stt):
    """the near grass in shade along the bottom: with him lying over the stone, the frame's darks come from here"""
    p = Plane(); r_ = np.random.default_rng(22)          # blades only (a solid dark base crushes to one flat black)
    for i in range(300):
        x = r_.uniform(-40, W + 40); yb = r_.uniform(1540, 1990); L0 = r_.uniform(120, 260); an = -math.pi / 2 + r_.uniform(-.4, .4)
        p.stroke([(x, yb), (x + L0 * .25 * math.cos(an), yb - L0 * .55), (x + L0 * .4 * math.cos(an), yb - L0)], r_.uniform(12, 22), 2,
                 mix("#16221a", "#3a5236", r_.uniform(0, .6)), taper=(0, .8))
    return [p]

S2 = Shot(2, s2_bg, dict(old=s2_old, jupan=s2_jupan, stick=s2_stick, fg=s2_fg, stone=s2_stone, near=s2_near), s2_L, dict(old=0), median=42, keep=dict(old=.55))

def shot2(c, f, st):
    t = ch(st, "old", "path", 0.0)
    pivot = (FALL2[0], FALL2[1] + 520)
    rot = -(70 - 30 * (1 - t)) + ch(st, "old", "rot_add")       # pitched toward the lens: 40 -> 70 degrees over the shot
    items = []
    a = ch(st, "stick", "arc", 0.0)
    items.append(("stick", 0, dict(dx=lerp(-300, 520, a), dy=lerp(-40, -120, a) - 160 * a * (1 - a), rot=ch(st, "stick", "rot_add"), about=(540, 400))))
    # MIN-04 (local override): an accelerating plank fall onto the stone, keyed per frame here, no hang. From the trip (pitched toward
    # the lens, still in the air) he goes over like a plank about his feet: the head swings right and down onto the far side of the
    # stone (head stays above the band), a 2-frame squash on contact, a small settle, then he lies across it.
    u = clamp01((f - 87) / 25.0)                      # contact at f112
    if f < 112:
        ang = -22 + 104 * u * u; dy = lerp(-260, 0, u * u); dx = lerp(-60, -150, u)
        kw = dict(dx=dx, dy=dy, rot=ang, about=pivot)
    else:
        e = f - 112
        ang = 82 - 7 * math.exp(-e / 4.0) * math.sin(e * .9)        # the settle
        kw = dict(dx=-150, dy=0, rot=ang, about=pivot)
        if e < 2: kw.update(sx=1.08, sy=.9)
    items.append(("old", 0, kw))
    if f < 102: items.append(("stone", 0))                # once he is over it, the stone is behind him
    j = ch(st, "jupan", "path", 0.0)
    items.append(("jupan", 0, dict(dx=lerp(-60, 120, j), dy=lerp(-80, -40, j) - 120 * j * (1 - j), rot=ch(st, "jupan", "rot_add") * .3, about=(700, 760))))
    items.append(("fg", 0)); items.append(("near", 0))
    frame(c, st, S2, items, after=lambda c_: (wash(c_, (.8, .9, 1.0), .45), wash(c_, (.78, .86, 1.0), .5, grad=(600, 1920))))   # the near path's warm darks cooled to neutral
    tag_folk(c, st, f)

# ====================================================================== SHOT 3 / 40: SLOPE_HIGH. The log roll toward the lens.
def cam3(): return MC.Pass.cam("SLOPE_HIGH", cy=900)
R3 = 105

def s3_bg(): return pass_r("p3", cam3, "afternoon_warm")["img"]
def s3_L():
    L = dict(pass_r("p3", cam3, "afternoon_warm")["L"]); L["vig"] = .34
    L["haze"] = list(L.get("haze", [])) + [[1250, 1920, [.18, .22, .2], .2]]; return L
def s3_rd(): return rd_to((540, 760), pass_r("p3", cam3, "afternoon_warm")["sun"])

def s3_old(stt):
    k, = stt; p = Plane(); roll_body(p, R3, "swirl", k, 0, s3_rd()); return [p]
def s3_jupan(stt): return [jupan_plane(300, 900, 260, 0)]
def s3_stick(stt): return [stick_plane(540, 400, 560, 0)]

def roll_fg(stt):
    """the slope seen from high has no near darks: a strip of near grass in cool shade across the bottom corner"""
    p = Plane(); grass_fg(p, 1450, 1920, seed=33, col="#121a16", lit="#3a5034", dens=.8); return [p]

S3 = Shot(3, s3_bg, dict(old=s3_old, jupan=s3_jupan, stick=s3_stick, fg=roll_fg), s3_L, dict(old=(0,)), median=42, keep=dict(old=.55))

def roll_items(st, S, path, roll, start, end, s0, s1, tilt=-6.0, bounce=0.0, f=None):
    """the rolling body BIG (lead: 80-95 % of the width, face 20 %+): drawing from the roll angle (on twos: 4 drawings), lying across the
    frame near the middle while the camera pans down the slope with him (roll_pan). A ground contact (the drawing changes) squashes
    1.12 x .88 for 2 frames. start/end/s0/s1 are kept for the old calls; the size is now fixed."""
    k = int(((roll + 45) % 360) // 90)
    t = clamp01(path); te = 1 - (1 - t) ** 1.6
    x = lerp(468, 456, te); y = lerp(800, 840, te) - bounce
    kw = dict(dx=x - ROLL_C[0], dy=y - ROLL_C[1], rot=90 + tilt, scale=1.18, about=ROLL_C)
    if f is not None and roll_contact(f, k): kw.update(sx=1.12, sy=.88)
    return ("old", (k,), kw)

def roll_k(f):
    try:
        a = (tl_state(f).get("actors") or {}).get("old") or {}
        return int((((float(a.get("roll", 0.0)) // 45) * 45 + 45) % 360) // 90)
    except Exception: return None

def roll_contact(f, k):
    """the drawing changed this frame or the frame before: the body slaps the ground"""
    k1, k2 = roll_k(f - 1), roll_k(f - 2)
    return (k1 is not None and k1 != k) or (k1 is not None and k2 is not None and k2 != k1)

def roll_pan(path):
    """the camera following him down the slope: the plate slides up as he comes down (the slope line stays behind him)"""
    te = 1 - (1 - clamp01(path)) ** 1.6
    return (lerp(-30, 30, te), lerp(150, -150, te), 1.18)

def shot3(c, f, st):
    path, roll = ch(st, "old", "path"), ch(st, "old", "roll")
    roll = (roll // 45) * 45                               # on twos
    items = []
    a = ch(st, "stick", "arc", 0.0)
    items.append(("stick", 0, dict(dx=lerp(330, 380, a), dy=lerp(160, 760, a) - 220 * math.sin(a * math.pi * 3) ** 2, rot=ch(st, "stick", "rot_add"),
                                   scale=lerp(.45, 1.0, a), about=(540, 400))))
    items.append(roll_items(st, S3, path, roll, (580, 760), (520, 900), .7, 1.12, f=f))
    j = ch(st, "jupan", "path", 0.0); hop = ch(st, "jupan", "hop", 0.0)
    te = clamp01(j)
    items.append(("jupan", 0, dict(dx=lerp(260, 0, te), dy=lerp(-90, 60, te) - hop * 2.4, rot=ch(st, "jupan", "rot_add") * .25, scale=lerp(.45, 1.15, te), about=(300, 900))))
    items.append(("fg", 0))
    pan = roll_pan(path)
    for it in items:
        if it[0] in ("stick", "jupan"): it[2]["dy"] = it[2].get("dy", 0) + pan[1] * .6     # the props ride the plate
    frame(c, st, S3, items, pan=pan)
    tag_folk(c, st, f)

# ====================================================================== SHOT 4: FOOT_TOPDOWN (TOPDOWN_LOCK). He rolls in, slaps down flat.
def cam4(): return MC.Pass.cam("FOOT_TOPDOWN")
TD = MC.TOPDOWN_LOCK

def s4_bg(): return pass_r("p4", cam4, "afternoon_warm")["img"]
def s4_L():
    L = dict(pass_r("p4", cam4, "afternoon_warm")["L"]); L["vig"] = .2; L["glow"] = [[900, 120, 900, [1, .85, .6], .25]]; return L

def flat_legs(p, hx, hy, r, sole_y=1235, apart=.75, L=LF, rd=(.5, -1)):
    """legs lying flat seen from straight above: straight, a little apart, the feet tipped up so the straw SOLES face the lens (lead)"""
    col, shade = PAL["hanbok_white"], PAL["hanbok_shade"]
    for sg in (-1, 1):
        hip = (hx + sg * r * .48, hy + r * 3.6); ank = (hx + sg * r * apart, sole_y - r * .62)
        sh = D.taper_poly([hip, ((hip[0] + ank[0]) / 2, (hip[1] + ank[1]) / 2), ank], r * 1.0, r * .62, taper=(0, 0))
        m = MC.form(p, sh, col, light=L, shade=shade, core=.1, grad=.7, rim=RIM, rim_dir=rd, rim_px=6, ink=12, R=r * .5)
        p.stroke([(ank[0] - r * .3, ank[1] - r * .02), (ank[0] + r * .3, ank[1] - r * .02)], r * .18, r * .18, mix(col, "#7a7a8a", .35), taper=(0, 0))
        fx, fy = ank[0] + sg * r * .06, sole_y - r * .22             # the sole, toe end down the frame
        sole = spline([(fx - r * .26, fy - r * .38), (fx + r * .26, fy - r * .38), (fx + r * .3, fy + r * .05), (fx + r * .2, fy + r * .36),
                       (fx - r * .2, fy + r * .36), (fx - r * .3, fy + r * .05)], t=.4)
        sm = MC.form(p, sole, PAL["sandal"], light=L, shade="#8a7040", core=.1, rim=RIM, rim_dir=rd, rim_px=4, ink=10, R=r * .2).full()
        for j in range(-3, 4):                                          # the woven straw ridges across the sole
            p.stroke([(fx - r * .28, fy + j * r * .1), (fx + r * .28, fy + j * r * .1)], 3, 3, "#8a6a3a", alpha=.65, clip=sm, taper=(0, 0))
        p.stroke([(fx, fy - r * .36), (fx, fy + r * .34)], 3, 3, "#7a5a2a", alpha=.5, clip=sm, taper=(0, 0))

def s4_flat(p, eyes, look=(0, 0)):
    hx, hy = TD["head"]; r = TD["head_r"]
    flat_legs(p, hx, hy, r)
    OLD(p, hx, hy, r, yaw=0, pitch=0, spec=HSPEC(eyes=eyes, mouth="o" if eyes == "swirl" else "flat", lid=0.0, look=look), L=LF, rd=(.5, -1),
               cheeks="pink", clothes="outdoor", bottom=4.0, brows="lifted", sash_jupan=False,
               arms=[dict(sh="left", hand=(hx - 430, hy + 175), hr=46, bend=.04), dict(sh="right", hand=(hx + 430, hy + 195), hr=46, bend=-.04)])

def s4_old(stt):
    mode, k = stt; p = Plane()
    if mode == "roll":
        hx, hy = TD["head"]; r = TD["head_r"] * .9
        yaw = (0, 75, 125, -75)[k]
        td_legs(p, hx, hy, r, 1215, spread=.0)
        OLD(p, hx, hy, r, yaw=yaw, pitch=0, spec=HSPEC(eyes="swirl", mouth="o"), L=LF, rd=(.5, -1), cheeks="pink", clothes="outdoor",
                   bottom=4.0, brows="lifted", sash_jupan=False,
                   arms=[dict(sh="near", hand=(hx + r * .8, hy + r * 2.7), hr=40), dict(sh="far", hand=(hx - r * .8, hy + r * 2.6), hr=40, front=False)])
    elif mode == "swirl":
        s4_flat(p, "swirl")
    else:
        s4_flat(p, "half", look=(0, .7))
    return [grass_dent(p), ground_shadow(p, 30, 38, 18, .6, "#16241a"), p, edge_tufts(p, 90, seed=4 + len(mode))]
def s4_jupan(stt):
    p = jupan_plane(TD["chest_prop"][0], TD["chest_prop"][1], 1080 * TD["prop_w"], 0); return [ground_shadow(p, 8, 12, 8, .5, "#4a4040"), p]
def s4_stick(stt):
    p = stick_plane(930, 980, 640, 14); return [ground_shadow(p, 10, 14, 5, .6), p]
def s4_clack(stt):
    p = Plane(); x, y = TD["chest_prop"]
    MC.bead_clack(p, x - 140, y - 100, 34); MC.bead_clack(p, x + 150, y - 90, 30); return [p]

def s4_blades(stt): return [flying_blades(stt)]

S4 = Shot(4, s4_bg, dict(old=s4_old, jupan=s4_jupan, stick=s4_stick, clack=s4_clack, blades=s4_blades), s4_L, dict(old=("swirl", 0), jupan=0), median=44, keep=dict(old=.55))

def shot4(c, f, st):
    items = [("stick", 0)]
    if not swap(st, "old", "flat_back_swirl", 332, f):
        path, roll = ch(st, "old", "path"), ch(st, "old", "roll")
        k = int((((roll // 45) * 45 + 45) % 360) // 90)
        x = lerp(-520, 0, 1 - (1 - clamp01(path)) ** 1.4)
        items.append(("old", ("roll", k), dict(dx=x)))
    elif not swap(st, "old", "flat_back_eyes_down", 389, f):
        sw = ch(st, "old", "swirl", 0.0)
        items.append(("old", ("swirl", 0), dict(dy=ch(st, "old", "dy"), rot=6 if sw >= .5 else 0, about=TD["head"])))
    else:
        items.append(("old", ("down", 0), dict(dy=ch(st, "old", "dy"))))
    fall = ch(st, "jupan", "fall", 0.0)
    if swap(st, "jupan", "landed_chest", 381, f):
        items.append(("jupan", 0, dict(dx=10 * ch(st, "jupan", "slide"), dy=ch(st, "old", "dy"))))
        if ch(st, "jupan", "ticks") > .5: items.append(("clack", 0))
    elif fall > 0:
        sc = lerp(1.9, 1.0, fall); x, y = TD["chest_prop"]
        items.append(("jupan", 0, dict(dy=lerp(-900, 0, fall), scale=sc, about=(x, y), blur=6 * (1 - fall), rot=lerp(-25, 0, fall))))
    if 332 <= f < 344: items.append(("blades", (f - 332) // 2))                   # loose blades thrown up by the contact, on twos
    frame(c, st, S4, items)

# ====================================================================== SHOT 5: FOOT_SIT. He sits up in the grass, the jupan in his lap.
def cam5(): return MC.Pass.cam("FOOT_SIT", cy=1050)
FIG5 = (560, 620, 140)

def s5_bg():
    """a gentle top-down ramp so the open sky is not one flat blue (the flat gate)"""
    img = pass_r("p5", cam5, "afternoon_warm")["img"]
    return np.clip(img * np.linspace(.86, 1.04, H, dtype=np.float32)[:, None, None], 0, 1)
def s5_L():
    L = dict(pass_r("p5", cam5, "afternoon_warm")["L"]); L["vig"] = .18
    L["haze"] = list(L.get("haze", [])) + [[1240, 1920, [.18, .22, .2], .22]]; return L
def s5_rd(): return rd_to(FIG5[:2], pass_r("p5", cam5, "afternoon_warm")["sun"])
def s5_jupan_fn(p):
    MC.jupan(p, 560, 1110, 380, 0, LF, (.5, -1), state=dict(years=0, months=0, second=0))
def s5_old(stt):
    back, = stt; p = Plane(); hx, hy, r = FIG5
    if not back:                       # dazed, sitting up, hands down on the jupan in his lap
        OLD(p, hx, hy, r, yaw=-30, pitch=4, spec=HSPEC(eyes="half", mouth="o", lid=0.0, look=(.4, -.3)),
            L=LF, rd=s5_rd(), cheeks="pink", clothes="outdoor", bottom=U.chest_up(hy, r), grass=True, jupan=s5_jupan_fn, sash_jupan=False,
            arms=[dict(sh="near", hand=(hx - 150, hy + 500), hr=46, bend=.1), dict(sh="far", hand=(hx + 170, hy + 500), hr=46, bend=-.1)])
    else:                              # the swap (lead): arms crossed, the face still to camera (three-quarter), worried eyes glancing back
        OLD(p, hx, hy, r, yaw=32, pitch=-4, spec=HSPEC(eyes="wide", mouth="frown", lid=0.0, look=(.55, -.2)),
            L=LF, rd=s5_rd(), cheeks="pink", clothes="outdoor", bottom=U.chest_up(hy, r), grass=True, jupan=s5_jupan_fn, sash_jupan=False,
            brows="sad",
            arms=[dict(sh="near", hand=(hx + 130, hy + 330), hr=46, bend=.35), dict(sh="far", hand=(hx - 120, hy + 300), hr=46, bend=-.35)])
    return [p]
def s5_fg(stt):
    p = Plane(); grass_fg(p, 1250, 1920, seed=5, dens=1.0); return [p]

S5 = Shot(5, s5_bg, dict(old=s5_old, fg=s5_fg), s5_L, dict(old=(False,)), median=42, keep=dict(old=.55))

def shot5(c, f, st):
    back = swap(st, "old", "sit_lookback_34R", 458, f)        # latched: one frame old, the next new (no dissolve)
    items = [("old", (back,)), ("fg", 0)]
    frame(c, st, S5, items)

# ====================================================================== SHOT 6: FACE_CLOSE. The cheek ovals drain on 'white'.
def cam6(): return MC.Pass.cam("FACE_CLOSE", cy=1250)
FIG6 = (540, 650, 300)

def s6_bg(): return pass_r("p6", cam6, "afternoon_warm")["img"]
def s6_L():
    L = dict(pass_r("p6", cam6, "afternoon_warm")["L"]); L["vig"] = .2; return L
def s6_old(stt):
    """white: 0 pink | 1 half-drained (the first latch, the eyes already wide) | 2 drained (MAJ-03: two hard steps, never a dissolve)"""
    white, = stt; white = int(white); p = Plane(); hx, hy, r = FIG6; yaw, pitch = 22, -6
    OLD(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=HSPEC(eyes="wide" if white else "half", mouth="flat" if white else "o", lid=0.0, look=(-.1, -.1)), L=LF,
               rd=rd_to((hx, hy), pass_r("p6", cam6, "afternoon_warm")["sun"]), cheeks="drained" if white else "pink", clothes="outdoor",
               bottom=U.chest_up(hy, r), grass=True, brows="lifted" if white else "calm", arms=[])
    if white == 1:                     # the cheek ovals at half strength over the drained head (same place and size as the cast's)
        hm = rast(ellipse(hx, hy, r * .97, r * .97)).full()
        for sg in (-1, 1):
            x, y, z = MC.on_ball(hx, hy, r, sg * 42, -22, yaw, pitch)
            if z > .2: p.flat(ellipse(x, y, r * .13 * z ** .7, r * .085), PAL["cheek_pink"], alpha=.42, clip=hm, blur=max(1, r * .012))
    return [p]

S6 = Shot(6, s6_bg, dict(old=s6_old), s6_L, dict(old=(0,)), median=42, keep=dict(old=.55))

def shot6(c, f, st):
    st, g = retimed(st, f, dict(light=20))                    # MAJ-03: the cloud light under way at 553
    items = [("old", (2 if f >= 559 else 1 if f >= 553 else 0,))]        # two hard latches (553 half, 559 full), no dissolve
    def after(c):
        k = light_ch(st, "cloud", 0.0)
        wash(c, (.62, .7, .86), .42 * k)
    frame(c, st, S6, items, after)

# ====================================================================== SHOT 9: STONE_REVERSE. The stone near; he sits below it, staring.
def cam9():
    sp = MC.stone_pos()
    return aimed((sp[0] - .5, sp[1] + 1.35, sp[2] + 1.3), (sp[0] + .2, sp[1] - 1.5, sp[2] - 8.0), 900.0, at=(sp[0], sp[1] + .1, sp[2]), want=(250, 1050))
FIG9 = (700, 640, 125)

def s9_bg(): return pass_r("p9", cam9, "afternoon_warm")["img"]
def s9_L():
    L = dict(pass_r("p9", cam9, "afternoon_warm")["L"]); L["vig"] = .2
    L["haze"] = list(L.get("haze", [])) + [[1240, 1920, [.18, .22, .2], .2]]; return L
def s9_old(stt):
    p = Plane(); hx, hy, r = FIG9
    OLD(p, hx, hy, r, yaw=-28, pitch=-14, spec=HSPEC(eyes="open", mouth="flat", lid=0.0, look=(-.5, -.45)), L=LF,
               rd=rd_to((hx, hy), pass_r("p9", cam9, "afternoon_warm")["sun"]), cheeks="drained", health="shaken", clothes="outdoor",
               bottom=4.6, sash_jupan=False, brows="lifted", jupan=lambda p_: MC.jupan(p_, hx, hy + 330, 240, 0, LF, (.5, -1), state=dict(years=0, months=0, second=0)),
               arms=[dict(sh="near", hand=(hx - 110, hy + 330), hr=40), dict(sh="far", hand=(hx + 120, hy + 330), hr=40)])
    return [p]
def s9_grass(stt):
    p = Plane(); grass_fg(p, 1130, 1920, seed=9, dens=.8); return [p]

S9 = Shot(9, s9_bg, dict(old=s9_old, grass=s9_grass), s9_L, dict(old=0), median=42, keep=dict(old=.55), toe=(.3, 3.0, .03))

def shot9(c, f, st):
    frame(c, st, S9, [("old", 0, dict(dy=ch(st, "old", "dy"))), ("grass", 0)])

# ====================================================================== SHOT 10: SHADOW_CLOSE. The jupan set to three.
def cam10(): return MC.Pass.cam("SHADOW_CLOSE", cy=1300)
FIG10 = (540, 600, 260)
JUP10 = (540, 980, 440)

def jup_push(x, y, w, yrs, hr=56, gap=.7):
    """where a thumb pushes the next years bead up to the beam (the jupan's own geometry, ang 0: rod 1, under the next bead)"""
    bt = w * .05; pc = (w - 2 * bt) / 5; bh = pc * .94 * .5; pitch = bh * 1.14; bmt = bh * .55
    hgt = 7 * pitch + bmt + 2 * bt; beam1 = -hgt / 2 + bt + 2 * pitch + bmt
    k = int(min(3, max(0, math.floor(yrs)))); fk = yrs - math.floor(yrs)
    v = beam1 + pitch * (k + 1.5 - fk) + bh * .5 + hr * gap
    return (x - w / 2 + bt + pc * 1.5, y + v)

def jupan_hi(p, x, y, w, L, rd, yrs, months, hi):
    """the jupan with the count highlight (MAJ-05): the ring round the moved bead(s) and 2 clack ticks just above them at the beam"""
    a = MC.jupan(p, x, y, w, 0, L, rd, state=dict(years=yrs, months=months, second=0), hi=hi)
    if hi:
        rod, b = hi[0]; bx = a["beads"][rod * 5 + b][0]
        MC.bead_clack(p, bx + w * .09, a["beam"][0][1] - w * .035, max(18, w * .07))
    return a

def jup_side(x, y, w, yrs, hr=56):
    """the counting hand BESIDE the frame (MAJ-05: never over the rods), at the height of the bead being pushed up"""
    bt = w * .05; pc = (w - 2 * bt) / 5; bh = pc * .94 * .5; pitch = bh * 1.14; bmt = bh * .55
    hgt = 7 * pitch + bmt + 2 * bt; beam1 = -hgt / 2 + bt + 2 * pitch + bmt
    k = int(min(3, max(0, math.floor(yrs)))); fk = yrs - math.floor(yrs)
    return (x - w / 2 - hr * .8, y + beam1 + pitch * (k + 1.5 - fk))

def s10_bg():
    """the shadowed sky is one flat blue: a gentle top-down gradient (deeper at the top) breaks it"""
    img = pass_r("p10", cam10, "afternoon_shadow", hill_shadow=1.0)["img"].copy()
    ramp = np.linspace(.8, 1.06, H, dtype=np.float32)[:, None, None]
    return np.clip(img * ramp, 0, 1)
def s10_L():
    L = dict(pass_r("p10", cam10, "afternoon_shadow", hill_shadow=1.0)["L"]); L["vig"] = .24
    L["haze"] = list(L.get("haze", [])); return L
def s10_old(stt):
    yrs, hi = stt; p = Plane(); hx, hy, r = FIG10; x, y, w = JUP10
    Lq = (-.3, -.2, .9)
    OLD(p, hx, hy, r, yaw=-24, pitch=-18, spec=HSPEC(eyes="half", mouth="flat", lid=0.0, look=(0, .8)), L=Lq, rd=(.2, -1),
               cheeks="drained", health="shaken", clothes="outdoor", bottom=U.chest_up(hy, r), sash_jupan=False, brows="sad",
               jupan=lambda p_: jupan_hi(p_, x, y, w, Lq, (.2, -1), yrs, 0, [(1, 1), (1, 2), (1, 3)] if hi else None),
               arms=[dict(sh="left", hand=(jup_side(x, y, w, yrs) if 0 < yrs < 3 else (x - w * .53, y + 20)), hr=56, bend=.25),
                     dict(sh="right", hand=(x + w * .53, y + 20), hr=56, bend=-.25)])
    p.multiply(poly([(-40, 1150), (W + 40, 1110), (W + 40, H + 40), (-40, H + 40)]), (.26, .3, .46), alpha=1.0, blur=70)   # his jacket in the hill's cool shadow
    return [p]
def s10_hand(stt):
    p = Plane(); MC.ball(p, stt[0], stt[1], 54, (-.3, -.2, .9), (.2, -1)); return [p]

S10 = Shot(10, s10_bg, dict(old=s10_old, hand=s10_hand), s10_L, dict(old=(0, False)), median=38, keep=dict(old=.5))

def shot10(c, f, st):
    st, g = retimed(st, f, dict(jupan=19))                    # MAJ-02: the beads latch at three on f963
    b = clamp01(mix_of(st, "jupan", "y3"))
    yrs = round(b * 3 * 4) / 4.0
    items = [("old", (yrs, yrs >= 3 and 963 <= f < 969), dict(dy=ch(st, "old", "dy")))]
    frame(c, st, S10, items)

# ====================================================================== SHOT 11: FOOT_HIGH. The hill's long shadow slides over him.
def cam11(): return MC.Pass.cam("FOOT_HIGH")
FIG11 = (560, 700, 120)

def s11_bg(): return pass_r("p11", cam11, "afternoon_warm")["img"]
def s11_L():
    L = dict(pass_r("p11", cam11, "afternoon_warm")["L"]); L["vig"] = .22; return L
def s11_old(stt):
    p = Plane(); hx, hy, r = FIG11
    OLD(p, hx, hy, r, yaw=26, pitch=38, spec=HSPEC(eyes="half", mouth="flat", lid=0.0, look=(0, .8)), L=LF, rd=(.3, -1), cheeks="drained", health="shaken",
               clothes="outdoor", bottom=4.4, sash_jupan=False, brows="sad", legs="cross",
               jupan=lambda p_: MC.jupan(p_, hx, hy + 380, 300, 0, LF, (.3, -1), state=dict(years=3, months=0, second=0)),
               arms=[dict(sh="near", hand=(hx + 150, hy + 390), hr=40), dict(sh="far", hand=(hx - 150, hy + 390), hr=40)])
    return [p]

S11 = Shot(11, s11_bg, dict(old=s11_old), s11_L, dict(old=0), median=42, keep=dict(old=.55), toe=(.3, 3.0, .03))

def shot11(c, f, st):
    def after(c):
        k = light_ch(st, "shadow", 0.0)
        edge = lerp(-300, H + 400, k)          # the shadow's edge slides down the frame and over him
        pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kMultiply)
        pt.setShader(skia.GradientShader.MakeLinear([(0, edge - 160), (0, edge + 40)], [skia.Color4f(.68, .74, .9, 1), skia.Color4f(1, 1, 1, 1)]))
        c.drawRect(skia.Rect.MakeLTRB(-60, -60, W + 60, H + 60), pt)
    frame(c, st, S11, [("old", 0, dict(dy=ch(st, "old", "dy")))], after)

# ====================================================================== SHOT 39: CREST_TRUST, morning_gold. The trust fall.
def cam39():
    sp = MC.stone_pos()
    return aimed(P_(41.6, .4, .35), (sp[0] - .5, sp[1] + 4.0, sp[2] + 1.0), 1000.0, at=(sp[0] - .6, sp[1], sp[2]), want=(60, 1240))
FIG39 = (520, 640, 145)
PIV39 = (520, 1640)            # his heels: the plank turns about them

def s39_bg():
    """the near pine's crown floats into the right edge with its trunk out of frame: painted out with the sky's own column beside it"""
    img = pass_r("p39", cam39, "morning_gold")["img"].copy()
    y0, y1, x0 = 516, 770, 850
    col = img[y0:y1, x0 - 24:x0 - 20].mean(1, keepdims=True)
    w = np.clip((np.arange(x0 - 30, W) - (x0 - 30)) / 24.0, 0, 1)[None, :, None] * np.clip((np.arange(y0, y1) - y0) / 16.0, 0, 1)[:, None, None]
    img[y0:y1, x0 - 30:] = img[y0:y1, x0 - 30:] * (1 - w) + col * w
    return img
def s39_L():
    L = dict(pass_r("p39", cam39, "morning_gold")["L"]); L["vig"] = .2; return L
def s39_old(stt):
    p = Plane(); hx, hy, r = FIG39
    OLD(p, hx, hy, r, yaw=-26, pitch=-10, spec=HSPEC(eyes="closed", mouth="smile", lid=0.0), L=(-.2, -.3, .9),
               rd=rd_to((hx, hy), pass_r("p39", cam39, "morning_gold")["sun"]), cheeks="returned", health="strong", clothes="bed", stains=0,
               bottom=U.chest_up(hy, r), brows="calm",
               arms=[dict(sh="near", hand=(hx + 170, hy + 330), hr=46, bend=.45), dict(sh="far", hand=(hx - 150, hy + 300), hr=46, bend=-.45)])
    p.multiply(poly([(-40, 1060), (W + 40, 1060), (W + 40, H + 40), (-40, H + 40)]), (.5, .56, .72), alpha=.7, blur=90)   # backlit: his front in cool shade
    return [p]
def s39_fg(stt):
    p = Plane(); grass_fg(p, 1240, 1920, seed=39, col="#58785a", lit="#8aa868", dens=.9); return [p]

S39 = Shot(39, s39_bg, dict(old=s39_old, fg=s39_fg), s39_L, dict(old=0), median=44, keep=dict(old=.5))

def shot39(c, f, st):
    ang = 0.0
    if swap(st, "old", "trust_fall_70", 3742, f): ang = 70.0 * min(pop(st, "old"), 1.04)
    elif swap(st, "old", "trust_fall_30", 3736, f): ang = 30.0
    u = ang / 70.0                 # the frame follows the fall so the face stays in: head ends near (700, 1000), heels off left
    items = [("old", 0, dict(dx=-760 * u, dy=-298 * u + ch(st, "old", "dy") + 2 * math.sin(f * .16) * (1 if ang >= 70 else 0) * .5, rot=ang,
                             about=PIV39)), ("fg", 0)]
    frame(c, st, S39, items)

# ====================================================================== SHOT 40: SLOPE_HIGH in morning gold. The laughing roll.
def s40_bg(): return pass_r("p40", cam3, "morning_gold")["img"]
def s40_L():
    L = dict(pass_r("p40", cam3, "morning_gold")["L"]); L["vig"] = .18
    L["haze"] = list(L.get("haze", [])) + [[1250, 1920, [.18, .22, .2], .2]]; return L
def s40_old(stt):
    k, = stt; p = Plane()
    roll_body(p, R3, "laugh", k, 1, rd_to((540, 760), pass_r("p40", cam3, "morning_gold")["sun"]), clothes="bed", cheeks="returned")
    return [p]

S40 = Shot(40, s40_bg, dict(old=s40_old, fg=roll_fg), s40_L, dict(old=(0,)), median=44, keep=dict(old=.55))

def shot40(c, f, st):
    if swap(st, "old", "roll_land_bounce", 3905, f):
        b = -ch(st, "old", "dy") + 1.5 * ch(st, "old", "bob")
        it = roll_items(st, S40, 1.0, 0, (580, 760), (520, 900), .7, 1.12, bounce=b)
        if 3905 <= f < 3907: it[2].update(sx=1.12, sy=.88)                     # the landing contact
        pan = roll_pan(1.0)
    else:
        it = roll_items(st, S40, ch(st, "old", "path"), (ch(st, "old", "roll") // 45) * 45, (580, 760), (520, 900), .7, 1.12, f=f)
        pan = roll_pan(ch(st, "old", "path"))
    frame(c, st, S40, [it, ("fg", 0)], pan=pan)

# ====================================================================== SHOT 41: CLIMB_LOW. On all fours up the slope past the jige farmer.
def cam41(): return aimed(P_(33.0, .5, .45), P_(50.0, 0, 3.0), 1000.0)
def bank_y(x): return 1262.0 - .3 * x          # the near slope's top edge: it rises to the TOP RIGHT (lead)
FARM41 = (930, 600, 60)                          # small, kind, further up the slope, standing on it (feet on bank_y)

def s41_bg(): return pass_r("p41", cam41, "morning_gold")["img"]
def s41_L():
    L = dict(pass_r("p41", cam41, "morning_gold")["L"]); L["vig"] = .18
    L["haze"] = list(L.get("haze", [])) + [[1300, 1920, [.18, .2, .2], .18]]; return L
def s41_rd(x, y): return rd_to((x, y), pass_r("p41", cam41, "morning_gold")["sun"])

def s41_bank(stt):
    """the near grass bank he climbs: its edge rises to the top right; painted base, a darkening toward the lens, mottle, blades on the edge"""
    p = Plane(); r_ = np.random.default_rng(41)
    edge = [(-60, bank_y(-60))] + [(x, bank_y(x) + 10 * math.sin(x * .013)) for x in np.linspace(0, W, 10)] + [(W + 60, bank_y(W + 60))]
    m = p.flat(spline(edge + [(W + 60, H + 80), (-60, H + 80)], t=.3), "#6e8e58"); mf = m.full()
    for k in range(8):
        yk = 900 + 1100 * k / 8.0
        p.multiply(poly([(-60, yk), (W + 60, yk - 320), (W + 60, H + 80), (-60, H + 80)]), (.93, .94, .96), alpha=.6, clip=mf, blur=50)
    for i in range(50):
        cx, cy = r_.uniform(-40, W + 40), r_.uniform(900, H)
        p.flat(ellipse(cx, cy, r_.uniform(50, 140), r_.uniform(18, 45), rot=-17 + r_.uniform(-8, 8)),
               mix("#6e8e58", "#a8c070" if r_.random() < .5 else "#3a5040", r_.uniform(.15, .35)), alpha=.8, clip=mf, blur=6)
    for i in range(420):
        x = r_.uniform(-40, W + 40); yb = bank_y(x) + r_.uniform(10, 900); L_ = r_.uniform(40, 120)
        an = -math.pi / 2 + r_.uniform(-.45, .45)
        p.stroke([(x, yb), (x + L_ * .3 * math.cos(an), yb - L_ * .55), (x + L_ * .45 * math.cos(an), yb - L_)], r_.uniform(5, 11), 1.3,
                 mix("#6e8e58", "#b0c878" if r_.random() < .6 else "#34483a", r_.uniform(.2, .6)), taper=(0, .8))
    return [p]

def crawl_leg(p, hip, knee, foot, r, rd, col=None, shade=None):
    """one baji leg bent at the knee (thigh + shin as two tapered tubes) ending in a straw sandal"""
    col = col or PAL["hanbok_white"]; shade = shade or PAL["hanbok_shade"]
    for a_, b_, w0, w1 in ((hip, knee, r * 1.0, r * .8), (knee, foot, r * .8, r * .55)):
        sh = D.taper_poly([a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2), b_], w0, w1, taper=(0, 0))
        MC.form(p, sh, col, light=LF, shade=shade, core=.1, grad=.7, rim=RIM, rim_dir=rd, rim_px=6, ink=12, R=r * .4)
    MC.sandal(p, foot[0] + r * .1, foot[1] + r * .25, r * .75, toe=1, L=LF, rd=rd)

def s41_old(stt):
    """ON ALL FOURS facing up the slope (to the right): hands planted ahead on the grass, the near knee up, the far knee down, the face
    three-quarter to camera, determined. Drawn from parts: the torso tipped along the slope, the head upright, sleeves to the hands."""
    k, = stt; p = Plane(); r = 78
    reach = (0, 1, 0, -1)[k]
    hip = (330, 1000); sho = (585, 880)
    rd = s41_rd(*sho)
    hand_f = (690 + 30 * reach, bank_y(690 + 30 * reach) - 30)      # far hand (behind)
    hand_n = (640 - 30 * reach, bank_y(640 - 30 * reach) - 22)      # near hand
    knee_d = (250, bank_y(250) - 30); foot_d = (110, bank_y(110) - 18)
    knee_u = (470, 960 - 20 * reach); foot_u = (455, bank_y(455) - 22)
    # far side: far leg (knee down) and far arm, behind the torso
    crawl_leg(p, (hip[0] + 10, hip[1] - 8), knee_d, foot_d, r, rd, col=mix(PAL["hanbok_white"], "#9aa0b0", .25))
    MC.sleeve(p, (sho[0] + 30, sho[1] - 10), hand_f, LF, rd, r * .4, col=mix(PAL["hanbok_white"], "#9aa0b0", .25), shade=PAL["hanbok_shade"], bend=-.12)
    # the torso: a bean along the hip -> shoulder line
    ax, ay = sho[0] - hip[0], sho[1] - hip[1]; Ln = math.hypot(ax, ay); ux, uy = ax / Ln, ay / Ln; nx, ny = -uy, ux
    pts = []
    for tt, hw in ((-.12, .95), (.2, 1.25), (.55, 1.3), (.9, 1.15), (1.1, .8)):
        cx, cy = hip[0] + ax * tt, hip[1] + ay * tt
        pts.append((cx + nx * hw * r, cy + ny * hw * r))
    back = [(hip[0] + ax * tt - nx * hw * r, hip[1] + ay * tt - ny * hw * r) for tt, hw in ((1.1, .75), (.9, 1.0), (.55, 1.05), (.2, 1.1), (-.12, .9))]
    body = spline(pts + back, t=.5)
    bm = MC.form(p, body, PAL["hanbok_white"], light=LF, shade=PAL["hanbok_shade"], core=.1, grad=.8, rim=RIM, rim_dir=rd, rim_px=10, ink=13, R=r * 1.2).full()
    p.stroke([(sho[0] - 40, sho[1] - 50), (hip[0] + 60, hip[1] - 30)], 5, 3, mix(PAL["hanbok_shade"], "#5a5a6a", .3), alpha=.5, clip=bm, taper=(.2, .4))
    for sx_, sy_ in ((420, 960), (500, 930)):                             # grass stains from the rolling
        p.flat(ellipse(sx_, sy_, 22, 12, rot=-20), "#7a9a50", alpha=.55, clip=bm, blur=3)
    # near leg (knee up) and near arm in front
    crawl_leg(p, (hip[0] + 30, hip[1] + 20), knee_u, foot_u, r, rd)
    # the head: upright, forward of the shoulders, three-quarter to camera, determined
    hx, hy = sho[0] + 95, sho[1] - 95
    MC.old_head(p, hx, hy, r, 34, -6, HSPEC(eyes="open", mouth="grit", lid=.15, look=(.5, -.1)), LF, rd, cheeks="returned", health="strong",
                brows="angry")
    MC.sleeve(p, (sho[0] - 10, sho[1] + 20), hand_n, LF, rd, r * .42, col=PAL["hanbok_white"], shade=PAL["hanbok_shade"], bend=.15)
    return [p]

def s41_farmer(stt):
    """small and kind (lead decision 5), now with legs: baji trousers, wrapped calves, straw sandals, standing on the slope"""
    turned, = stt; p = Plane(); hx, hy, r = FARM41
    VIL("jige_farmer", p, hx, hy, r, yaw=150 if not turned else -40, pitch=-8,
        spec=HSPEC(eyes="wide" if turned else "open", mouth="o" if turned else "smile", brows="raised", lid=0.0), L=LF,
        rd=s41_rd(hx, hy), bottom=4.0, legs="stand", ground=bank_y(hx) + 6)
    return [p]

def s41_fg(stt):
    """a few near blades in front along the bottom (the band's field)"""
    p = Plane(); r_ = np.random.default_rng(141)
    for i in range(160):
        x = r_.uniform(-40, W + 40); yb = r_.uniform(1500, 1960); L_ = r_.uniform(80, 180); an = -math.pi / 2 + r_.uniform(-.5, .5)
        p.stroke([(x, yb), (x + L_ * .3 * math.cos(an), yb - L_ * .55), (x + L_ * .45 * math.cos(an), yb - L_)], r_.uniform(8, 14), 1.5,
                 mix("#56744a", "#a8c070" if r_.random() < .5 else "#2e4030", r_.uniform(.2, .6)), taper=(0, .8))
    return [p]

S41 = Shot(41, s41_bg, dict(bank=s41_bank, old=s41_old, farmer=s41_farmer, fg=s41_fg), s41_L, dict(old=(0,), farmer=(False,)), median=44,
           keep=dict(old=.55, farmer=.5))

def shot41(c, f, st):
    turned = swap(st, "jige_farmer", "turn_watch_34FR", 3980, f)
    path = ch(st, "old", "path")
    k = int(path * 16) % 4
    dx = lerp(-70, 60, path)                                     # he climbs up the slope line: dy follows the bank's rise
    items = [("bank", 0),
             ("farmer", (turned,), dict(scale=pop(st, "jige_farmer"), about=(FARM41[0], bank_y(FARM41[0])))),
             ("old", (k,), dict(dx=dx, dy=-.3 * dx - 6 * abs(math.sin(path * 8 * math.pi)), scale=.74, about=(400, bank_y(400)))),
             ("fg", 0)]
    frame(c, st, S41, items)

# ====================================================================== SHOT 59: SUNRISE_PATH. He climbs back up, steady, at sunrise.
def cam59():
    sp = MC.stone_pos()
    return aimed((sp[0] + .6, sp[1] + 1.5, sp[2] + 1.2), P_(36.0, -.2, .6), 1000.0, at=(sp[0], sp[1] + .15, sp[2]), want=(930, 1160))
def sun59():
    c = cam59(); fw = np.array([c.fwd[0], 0, c.fwd[2]]); fw /= np.linalg.norm(fw)
    return tuple(fw * math.cos(math.radians(2.5)) + np.array([0, math.sin(math.radians(2.5)), 0]))
FIG59 = (480, 640, 140)

def s59_bg(): return pass_r("p59", cam59, "sunrise", sun=sun59(), stone=False)["img"]
def s59_L():
    L = dict(pass_r("p59", cam59, "sunrise", sun=sun59(), stone=False)["L"]); L["vig"] = .2; return L
def s59_old(stt):
    p = Plane(); hx, hy, r = FIG59
    OLD(p, hx, hy, r, yaw=-28, pitch=-6, spec=HSPEC(eyes="open", mouth="smile", lid=0.0, look=(.1, -.2)), L=LF,
               rd=rd_to((hx, hy), pass_r("p59", cam59, "sunrise", sun=sun59(), stone=False)["sun"]), cheeks="returned", health="strong", age="later", clothes="later",
               bottom=U.chest_up(hy, r), stick=stick_line((hx - 220, hy + 420), 12),
               jupan=lambda p_: MC.jupan(p_, hx + 200, hy + 430, 230, 70, LF, (.3, -1), state=dict(years=2, months=10, second=0)),
               arms=[dict(sh="near", hand=(hx - 220, hy + 420), hr=46), dict(sh="far", hand=(hx + 200, hy + 470), hr=46)])
    return [p]

S59 = Shot(59, s59_bg, dict(old=s59_old), s59_L, dict(old=0), median=44, keep=dict(old=.55))

def shot59(c, f, st):
    path = ch(st, "old", "path")
    items = [("old", 0, dict(dy=lerp(60, 0, path) + 6 * math.sin(path * 4 * math.pi), scale=lerp(.94, 1.0, path), about=(480, 1500)))]
    def after(c):
        s = pass_r("p59", cam59, "sunrise", sun=sun59(), stone=False)["sun"]
        glow_add(c, s[0], s[1], 520, (1, .78, .5), .28 * light_ch(st, "sun", 0.0))
        glow_add(c, s[0], s[1], 150, (1, .95, .8), .5 * light_ch(st, "sun", 0.0))
    frame(c, st, S59, items, after)

# ====================================================================== SHOT 60: PATH_WALK at sunrise. One bead flicked UP. THE LAST FRAME.
FIG60 = (340, 600, 150)
JUP60 = (600, 900, 400)

def s60_bg(): return pass_r("p60", cam1, "sunrise", cairn=True)["img"]
def s60_L():
    L = dict(pass_r("p60", cam1, "sunrise", cairn=True)["L"]); L["vig"] = .18; return L
def s60_rd(): return rd_to(FIG60[:2], pass_r("p60", cam1, "sunrise", cairn=True)["sun"])
def s60_old(stt):
    p = Plane(); hx, hy, r = FIG60
    OLD(p, hx, hy, r, yaw=24, pitch=-8, spec=HSPEC(eyes="open", mouth="smile", lid=0.0, look=(.6, .3)), L=LF, rd=s60_rd(),
               cheeks="returned", health="strong", age="later", clothes="later", bottom=U.chest_up(hy, r),
               arms=[dict(sh="far", hand=(hx - 200, hy + 560), hr=48, front=False)])
    return [p]
def s60_jupan(stt):
    yrs, hi = stt; x, y, w = JUP60; p = Plane()
    # the holding arm goes BEHIND the frame (MAJ-05: nothing over the rods); only its ball hand shows, gripping the right end bar
    MC.sleeve(p, (FIG60[0] + 150, FIG60[1] + 330), (x + w * .5, y + 60), LF, s60_rd(), 50, col=PAL["hanbok_white"], shade=PAL["hanbok_shade"])
    jupan_hi(p, x, y, w, LF, s60_rd(), yrs, 10, [(1, 3)] if hi else None)
    MC.ball(p, x + w * .5, y + 60, 50, LF, s60_rd())
    return [p]
def s60_hand(stt):
    """the counting hand comes up from BELOW the jupan (MAJ-05): the sleeve rises from his lap, so the bead it pushes is never covered"""
    p = Plane(); MC.sleeve(p, (stt[0] - 110, stt[1] + 520), (stt[0], stt[1]), LF, s60_rd(), 48, col=PAL["hanbok_white"], shade=PAL["hanbok_shade"], bend=.08); return [p]

S60 = Shot(60, s60_bg, dict(old=s60_old, jupan=s60_jupan, hand=s60_hand), s60_L, dict(old=0, jupan=(2, False)), median=44, keep=dict(old=.55))

def shot60(c, f, st):
    lift = ch(st, "old", "lift", 0.0)
    b = clamp01(mix_of(st, "jupan", "y3m10"))
    yrs = 2 + round(b * 4) / 4.0
    ly = -60 * lift
    x, y, w = JUP60
    hx, hy_ = jup_push(x, y, w, yrs, hr=48, gap=1.15)       # the thumb from BELOW the bead it pushes up, never over it (MAJ-05)
    items = [("old", 0, dict(dy=ch(st, "old", "dy"))),
             ("jupan", (yrs, 5861 <= f < 5867), dict(dy=ly + ch(st, "old", "dy") * .5)),
             ("hand", (int(hx), int(hy_)), dict(dy=ly + ch(st, "old", "dy") * .5))]
    def after(c):
        s = pass_r("p60", cam1, "sunrise", cairn=True)["sun"]
        glow_add(c, s[0], s[1], 600, (1, .8, .52), .18 * light_ch(st, "warm", 0.0))
        wash(c, (1.0, .93, .84), .25 * light_ch(st, "warm", 0.0))
    # MAJ-05 push-in on the jupan for the last flick: 1.75x about the jupan, in over 5844-5852, held, out by 5892
    k = 0.0
    if 5844 <= f < 5852: k = U.ease_io((f - 5844) / 8.0)
    elif 5852 <= f < 5878: k = 1.0
    elif 5878 <= f < 5892: k = 1 - U.ease_io((f - 5878) / 14.0)
    s = 1 + .75 * k
    if s > 1.0005:
        c.save(); c.translate(x, y - 40 * k); c.scale(s, s); c.translate(-x, -y)
        frame(c, st, S60, items, after); c.restore()
    else:
        frame(c, st, S60, items, after)


SHOTS = {1: shot1, 2: shot2, 3: shot3, 4: shot4, 5: shot5, 6: shot6, 9: shot9, 10: shot10, 11: shot11,
         39: shot39, 40: shot40, 41: shot41, 59: shot59, 60: shot60}
