"""shotkit.py - everything a shot file needs. In shots_*.py: from shotkit import *
A Shot = the place + layers (each a drawing function of a small state). Every layer is drawn once per state, gets the shot's light
and ONE fixed grade, and is kept on disk; frame() then only moves the kept pictures, so rendering is fast. No image generator."""
import os, sys, math, json, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import walk_cast as G
from walk_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Cam, INK_W, RIM, W, H, LIN, SP
import scenelib as SL

_OWN = [os.path.join(HERE, n) for n in sorted(os.listdir(HERE)) if n.startswith("cast_") and n.endswith(".py")] + [os.path.abspath(__file__)]
KP = G.Keeper(os.path.join(HERE, "cache_shots"), G._filehash(*_OWN))      # a change in a cast_*.py file redraws every shot that is kept

# ---------------------------------------------------------------------------------------------------- beats readers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}

def chan(st, aid, k, d=0.0):
    v = act(st, aid).get(k)
    try: return float(v) if v is not None else d
    except (TypeError, ValueError): return d

def cur(st, aid, part="", default=None, valid=None, fallback=None, f=None):
    """the drawing on screen for actor aid (part '' or 'eyes.' / 'head.' / 'path.'): drawing_b once blend >= .5, else drawing.
    valid: the names this shot draws (others -> default). fallback [(frame, name)]: used when the shot has no beats."""
    if not st.get("beats") and fallback is not None:
        cur_ = default
        for fr, nm in fallback:
            if (f if f is not None else st["f0"] + st["lf"]) >= fr: cur_ = nm
        return cur_
    a = act(st, aid)
    d, db, b = a.get(part + "drawing"), a.get(part + "drawing_b"), a.get(part + "blend")
    name = db if (db and b is not None and float(b) >= .5) else d
    if isinstance(name, list): name = name[0]
    if not name or (valid is not None and name not in valid): return default
    return name

def blend_pos(st, aid, part, table, default=0.0):
    """a continuous position between drawing and drawing_b (by the beats' blend): table {name: value}"""
    a = act(st, aid)
    d, db, b = a.get(part + "drawing"), a.get(part + "drawing_b"), a.get(part + "blend")
    v0 = table.get(d, default)
    if db and b is not None: return v0 + (table.get(db, v0) - v0) * ease(min(1.03, float(b)))
    return v0

def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def lin(a, b, t): return a + (b - a) * t

# Motion rule (Critic v1, A3): nothing holds and then hops. A walk is a continuous phase baked as many drawings; a turn is tw()
# over 8-14 frames baked at small angle steps; places move on every frame.
def tw(f, f0, n): return ease((f - f0) / float(n))
def qz(v, s_): return round(round(v / s_) * s_, 4)
def phase(t, cyc, n, off=0.0): return int((t / float(cyc) + off) * n) % n
def swing(ph, n): return math.cos(2 * math.pi * ph / n)
def keyed(f, keys):
    """eased position through [(frame, value), ...]"""
    if f <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if f <= b: return lin(va, vb, ease((f - a) / float(b - a)))
    return keys[-1][1]
def ramp(t, v, n=10.0):
    """distance walked after t frames at v px/frame, speeding up over the first n"""
    return 0.0 if t <= 0 else (v * t * t / (2 * n) if t < n else v * (t - n / 2))

def blink_on(st, aid, f, f0, first=50, every=(170, 140, 200)):
    if act(st, aid).get("blink"): return True
    t = f0 + first; i = 0
    while t <= f:
        if t <= f < t + 3: return True
        t += every[i % len(every)]; i += 1
    return False

def breath(f, amp=2.5, period=90.0, ph=0.0): return amp * math.sin(2 * math.pi * (f / period + ph))

def aim(eye, P, sx, sy, f, up=(0, 1, 0)):
    tgt = np.array(P, float)
    for _ in range(40):
        cam = Cam(eye, tuple(tgt), f=f, up=up)
        x, y = cam.pt(P); d = cam.depth(tgt)
        if abs(x - sx) < .2 and abs(y - sy) < .2: break
        tgt = tgt + cam.r * (x - sx) / f * d - cam.u * (y - sy) / f * d
    return cam

def const_src(*fns):
    """the VALUES of the plain module tables and numbers the drawing functions read. G._deep_src keys only on code, so a figure moved
    in a table (COL26, SIDE24, Z29) kept its old drawing for every state already in the cache: one-frame sideways jumps in 26"""
    def plain(o, d=0):
        if o is None or isinstance(o, (bool, int, float, str)): return True
        if isinstance(o, (list, tuple)): return d < 6 and all(plain(x, d + 1) for x in o)
        return isinstance(o, dict) and d < 6 and all(plain(k, d + 1) and plain(v, d + 1) for k, v in o.items())
    import types; seen, out = set(), {}; todo = [f for f in fns if callable(f)]
    while todo:
        f = todo.pop()
        if f in seen or not hasattr(f, "__code__"): continue
        seen.add(f); codes = [f.__code__]
        while codes:
            co = codes.pop(); codes += [k for k in co.co_consts if isinstance(k, types.CodeType)]
            for n in co.co_names:
                o = f.__globals__.get(n)
                if isinstance(o, types.FunctionType) and o.__module__ == f.__module__: todo.append(o)
                elif n in f.__globals__ and not n.startswith("_") and plain(o): out[n] = repr(o)
    return repr(sorted(out.items()))

_ARR = {}
def arr_cache(name, fn, *extra):
    key = hashlib.sha1((name + G._deep_src(fn) + KP.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(KP.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        import glob
        for old in glob.glob(os.path.join(KP.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a; return a

# ---------------------------------------------------------------------------------------------------- key colours
# The warm light, the haze and the grade wash the key clothes out (navy -> slate, orange -> brown, brick -> brown). After the grade
# each key garment gets its OWN painted hue back, and part of its painted depth; light and shadow stay. (hue from, to, least saturation,
# how much of the painted chroma, brightness)
# Shot(..., keys={"layer": "p"}) uses them; add your own story colours here.
KEY_HUES = dict(p=[(205, 240, .36, .62, .66), (8, 32, .60, .92, .95)], f=[(34, 52, .58, .84, .86)], b=[(-12, 16, .55, .86, .82)])      # planner, follower, Beanie
def key_colours(fin, raw, a, who, kc=.9, kl=.5):
    raw = np.clip(raw, 0, 1).astype(np.float32); out = np.clip(fin, 0, 1)
    hsv = cv2.cvtColor(raw, cv2.COLOR_RGB2HSV); h, s = hsv[..., 0], hsv[..., 1]
    ss = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
    lr, lf_ = D.lum(raw), D.lum(out); l = lf_ + (lr - lf_) * kl
    for h0, h1, s0, ch, br in KEY_HUES[who]:
        d = np.abs((h - (h0 + h1) / 2.0 + 180) % 360 - 180) - (h1 - h0) / 2.0
        m = cv2.GaussianBlur((ss(1 - d / 6.0) * ss((s - s0 + .08) / .12)).astype(np.float32), (0, 0), .7) * np.clip(a, 0, 1)
        lb = (l * br)[..., None]; tint = raw / np.clip(lr, .02, None)[..., None] * lb
        out = out + (np.clip(lb + (tint - lb) * ch, 0, 1) - out) * (m * kc)[..., None]
    if who == "p":                                        # his black quiff, strap and bag: the haze turned them taupe
        m = ss((.30 - lr) / .14) * ss((.34 - s + .16) / .16 + (lr < .12)) * np.clip(a, 0, 1)
        out = out + (raw * .9 - out) * (cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7) * .6)[..., None]
    return out

# ---------------------------------------------------------------------------------------------------- the bake
class Shot:
    """bg(): the place (raw float rgb). layers: name -> fn(state) -> list of Planes. L: the light pass. ref: {layer: state}
    for the picture the ONE grade is measured on. Each (layer, state) is finished over the bg and cut to its own alpha."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, chroma=.9, ver="1", keys=None):
        self.keys = keys or {}
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.chroma, self.ver = n, bg, layers, L, ref, median, chroma, ver
        self._bg = None; self._prm = None
        self.bgc = const_src(bg)
        self.src = G._deep_src(bg) + "".join(G._deep_src(f) for f in layers.values()) + repr(L if not callable(L) else G._deep_src(L))[:6000] + ver
        self.src += const_src(*[f for f in (bg, L, *layers.values()) if getattr(f, "__module__", None) != G.__name__])
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache("bg%s" % self.n, self.bgfn, self.ver, self.bgc)
        return self._bg
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return G.grade_params(G.light_pass(img, self.L_of()), self.median)
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return G.finish(self.raw_bg(), self.L_of(), self.prm(), None, self.chroma)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm())
    def layer(self, nm, stt):
        who = self.keys.get(nm); kx = (who, KEY_HUES[who], G._deep_src(key_colours)) if who else ()
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = G.finish(img, self.L_of(), self.prm(), None, self.chroma)
            if who: fin = key_colours(fin, img, a, who).astype(np.float32)
            return G.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt), *map(repr, kx))
    def alpha(self, nm, stt):
        """the raw (unfinished) alpha of a layer state, full frame (for ghosts)"""
        def mk():
            a = np.zeros((H, W), np.float32)
            for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            return a
        return arr_cache("al%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, repr(stt))

def motes(c, f, box, n=26, seed=3, col=(1, .93, .8), k=.55, r=(2.0, 4.5), vx=.35, vy=-.25):
    """dust in the light, drawn LIVE every frame (idle life)"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    p_ = skia.Paint(AntiAlias=True); p_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.4))
    for i in range(n):
        bx, by = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(*r); ph = r_.uniform(0, 6.28); sp = r_.uniform(.5, 1.3)
        x = x0 + ((bx - x0) + f * vx * sp + 12 * math.sin(f * .03 + ph)) % (x1 - x0)
        y = y0 + ((by - y0) + f * vy * sp + 9 * math.sin(f * .04 + ph * 2)) % (y1 - y0)
        a = k * (.55 + .45 * math.sin(f * .05 + ph))
        p_.setColor(skia.Color4f(col[0], col[1], col[2], max(0.0, a))); c.drawCircle(x, y, rr, p_)

def min_drift(drift, n, cover, v=.56):
    """idle life: a drift of at least v px/frame (0.35 measured as still, 0.5 passes); the cover zoom grows to hide every edge"""
    d = math.hypot(*drift)
    if d > 0 and d / n < v: drift = (drift[0] * v * n / d, drift[1] * v * n / d)
    cover = max(cover, 1 + (abs(drift[0]) + 12) / W, 1 + (abs(drift[1]) + 12) / H)
    return drift, cover

def frame(c, st, S, items, drift=(30.0, 0.0), cover=1.04, live=None, top=None):
    """the finished bg under the shot camera (+ a slow drift inside a small cover zoom: never shows an edge), then items
    [(layer, state, dict(dx, dy, alpha, scale, about, rot))] in order, then live(c) (layer graphics, motes) under the same
    camera, then top(c) in screen space."""
    lf = st.get("lf", 0); n = max(1, st.get("f1", 1) - st.get("f0", 0) - 1); t = lf / n - .5
    drift, cover = min_drift(drift, n, cover)
    with SL.camera(c, st):
        c.save(); c.translate(W / 2 + drift[0] * t, H / 2 + drift[1] * t); c.scale(cover, cover); c.translate(-W / 2, -H / 2)
        img, _ = S.bg()
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            if it is None: continue
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            G.put(c, S.layer(nm, stt), **kw)
        if live: live(c)
        c.restore()
    if top: top(c)

def ink_for(r): return float(min(13.0, max(4.5, r * .08)))

def P(ink_k=1.3):
    p = Plane(); p.ink_k = ink_k; return p

_ZK = [1.0]
def _zf(z):
    if z is None: return (lambda q: q), 1.0
    K, ax, ay = z
    return (lambda q: (ax + (q[0] - ax) * K, ay + (q[1] - ay) * K)), K

def _zarms(arms, z):
    if z is None: return arms
    zp, K = _zf(z); out = []
    for a in arms:
        a = dict(a); a["hand"] = zp(a["hand"]); a["hr"] = a.get("hr", 40) * K; out.append(a)
    return out

def body(look, hx, hy, r, yaw, pitch, L, rd, arms=(), bottom=7.5, lean=0.0, ink=None, w=None, z=None, stride=None):
    zp, K = _zf(z); hx, hy = zp((hx, hy)); r *= K; _ZK[0] = K
    p = P(); G.person(p, look, hx, hy, r, yaw, pitch, SP(), L, rd, ink=ink or ink_for(r), bottom=bottom, arms=_zarms(arms, z), lean=lean * K, head=False, w=w, stride=stride)
    _ZK[0] = 1.0; return p

def headp(look, hx, hy, r, yaw, pitch, spec, L, rd, ink=None, z=None):
    zp, K = _zf(z); hx, hy = zp((hx, hy)); r *= K
    p = P(); G.head_full(p, G.LOOKS[look] if isinstance(look, str) else look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink or ink_for(r)); return p

def whole(look, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), bottom=7.5, ink=None, ink_k=1.3, z=None, stride=None, foot_y=None):
    zp, K = _zf(z); hx, hy = zp((hx, hy)); r *= K; _ZK[0] = K
    p = P(ink_k); G.person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink or ink_for(r), bottom=bottom, arms=_zarms(arms, z), stride=stride, foot_y=foot_y)
    _ZK[0] = 1.0; return p

def cup_hold(s, L, rd, tilt=0.0, dy=-10):
    return lambda p, h: G.cup(p, h[0], h[1] + dy * _ZK[0], s * _ZK[0], L, rd, tilt=tilt)

def silrim(p, rd, k=.55, w=10):
    D.silhouette_rim(p, (rd[0], rd[1]), "#ffe2b0", width=w, k=k); return p

def shadow_plane(ell, a=.45, blur=18, col=(.2, .16, .2)):
    p = Plane()
    for (x, y, rx, ry) in ell: p.flat(ellipse(x, y, rx, ry), col, alpha=a, blur=blur)
    return p


TROUSERS = ["#2c3244", "#3a3a40", "#4a4036", "#2a2a2e", "#40485a", "#5a4a3a", "#30383a"]
SHOES = ["#2a2a2e", "#e8e4dc", "#6a3a22", "#1e1e22", "#c84a2a", "#f0ece4"]
def grounded(p, q, look, x, y, r, yaw, pitch, sp, L, rd, bottom=7.5, stride=None, arms=(), ink=None):
    """a figure seen down to its shoes: person() with two legs and the look's shoes, a contact shadow in q. stride = walk phase"""
    import zlib; lk = dict(G.LOOKS[look] if isinstance(look, str) else look)
    lk.setdefault("shoe", SHOES[zlib.crc32(str(lk.get("col")).encode()) % len(SHOES)])
    ink = ink or ink_for(r); s_ = math.sin(math.radians(yaw))
    fy = y + r * (bottom + 2.3 * max(.45, 1 - max(0, pitch) / 70.0))
    if q is not None: q.flat(ellipse(x - s_ * r * .1, fy - r * .02, r * 1.25, r * .26), (.18, .14, .18), alpha=.5, blur=max(3, r * .08))
    G.person(p, lk, x, y, r, yaw, pitch, sp, L, rd, ink=ink, bottom=bottom, arms=arms, stride=stride, foot_y=fy)

def arc_hand(shoulder, length, deg):
    """a hand on a circle round the shoulder: 90 = hanging down, 0 = to screen right, -90 = straight up, 180 = to screen left.
    Move an arm by easing deg, never by easing x and y: on a straight line the arm shrinks halfway."""
    a = math.radians(deg); return (shoulder[0] + length * math.cos(a), shoulder[1] + length * math.sin(a))

def swing_arm(x, y, r, yaw, ph, n, down=3.5):
    """the near arm of a small walker, swinging against the legs"""
    d = 1 if yaw >= 0 else -1; c_ = swing(ph, n) * (1 if yaw < 0 else -1)
    return dict(sh="near", hand=(x + d * r * (1.2 - .22 * c_), y + r * (down + .12 * c_)), bend=.1 * -d, hr=r * .3)

# shared face specs
CALM = SP(mouth="flat", lid=.22)
LOOKS_EYES = {"down": (0, .9), "ahead": (-.7, -.1), "side": (.8, 0), "c": (0, 0), "l": (-.95, 0), "r": (.95, 0), "ul": (-.6, -.7),
              "c2": (.1, .1), "far": (-.5, -.3)}

