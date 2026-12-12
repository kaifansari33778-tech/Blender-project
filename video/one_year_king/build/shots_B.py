"""shots_B.py - Artist B: one_year_king shots 17-19, 23-25, 27, 28, 30-33, 35-37, 40-43 (see ../artist_requests.md, batch B).

The house look (two_frogs v3/v4, one_year_king look gate): A's ray-cast painterly sets (sets_king, imported read-only) with one
light source, A's approved cel cast (cast_king.draw, read-only) plus B's registered poses/props (cast_B), thick warm ink, sharp
figures with no haze over them. Every place and every drawing is drawn ONCE into a kept image (build/cache_B, keyed by the source
of the function that draws it and the shared files it reads); a frame only places kept images under the shot's camera.
ONE grade per shot (GRADE) is baked over the whole picture through one colour matrix.

    python3 shots_B.py build [ids]      draw and keep every layer (plates first; the slow ray-casts run here, not in the render)
    python3 shots_B.py still <id> <f>   one frame to the scratchpad (no caption) for checking
"""
import os, sys, json, math, hashlib, inspect
import numpy as np
import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_king as K
import cast_B as CB
import sets_king as S
import scenelib as SL

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_B")
os.makedirs(CACHE, exist_ok=True)
HEAD_M = .246
SCR = "/tmp/claude-0/s/731341091777/scratchpad/b"

# ================================================================================================ kept images
def _fhash(name):
    p = os.path.join(HERE, name)
    return hashlib.sha1(open(p, "rb").read()).hexdigest()[:12] if os.path.exists(p) else "-"
_FH = {}
def fh(*names):
    return tuple(_FH.setdefault(n, _fhash(n)) for n in names)


def _key(*parts): return hashlib.sha1(repr(parts).encode()).hexdigest()[:24]


# A keeps editing the shared files while B works: kept images are keyed on B's own source; bump these to redraw on A's changes
CAST_EPOCH, SET_EPOCH = 1, 1

_MEM = {}
def kept(key, build, trim=True):
    """build() -> skia.Image (1080x1920, transparent where empty) or an (H, W, 3) float array; kept on disk -> (img, (x, y))"""
    if key in _MEM: return _MEM[key]
    p = os.path.join(CACHE, key + ".png"); pj = os.path.join(CACHE, key + ".json")
    if os.path.exists(p) and os.path.exists(pj):
        img = skia.Image.open(p); off = tuple(json.load(open(pj))["off"])
    else:
        res = build()
        if isinstance(res, np.ndarray):
            rgba = np.concatenate([np.clip(res, 0, 1), np.ones(res.shape[:2] + (1,), np.float32)], 2)
            res = skia.Image.fromarray((rgba * 255 + .5).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType)
        img, off = (SL.trim(res) if trim else (res, (0, 0)))
        if img is None:
            sf = skia.Surface(4, 4); sf.getCanvas().clear(0); img, off = sf.makeImageSnapshot(), (0, 0)
        tmp = p + ".%d.tmp.png" % os.getpid()
        img.save(tmp, skia.kPNG); os.replace(tmp, p)
        json.dump({"off": list(off)}, open(pj + ".%d" % os.getpid(), "w")); os.replace(pj + ".%d" % os.getpid(), pj)
    img = SL.to_raster(img)
    _MEM[key] = (img, off)
    return _MEM[key]


def surf_draw(fn, w=W, h=H):
    sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(0); fn(c); return sf.makeImageSnapshot()


def plate_img(pl):
    return np.clip(pl.rgb, 0, 1).astype(np.float32)


PAINT = skia.Paint(AntiAlias=True, FilterQuality=skia.kMedium_FilterQuality) if hasattr(skia, "kMedium_FilterQuality") else skia.Paint(AntiAlias=True)
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kNone)


def put(c, layer, dx=0.0, dy=0.0, sx=1.0, sy=1.0, rot=0.0, piv=(540, 1920), alpha=1.0):
    img, (ox, oy) = layer
    c.save()
    if dx or dy: c.translate(dx, dy)
    if sx != 1 or sy != 1 or rot:
        c.translate(piv[0], piv[1]); c.rotate(rot); c.scale(sx, sy); c.translate(-piv[0], -piv[1])
    p = skia.Paint(AntiAlias=True)
    if alpha < 1: p.setAlphaf(max(0.0, alpha))
    c.drawImage(img, ox, oy, SAMP, p)
    c.restore()


def breath(lf, period=96, amp=.006, ph=0.0):
    return 1 + amp * math.sin(2 * math.pi * lf / period + ph)


# ================================================================================================ timing helpers
_TL = [None]
_SWAPS = {}
def drawing_of(a):
    """the drawing to show: `drawing`, or `drawing_b` once its blend passes .5 (beats files of the genius_habits kind)"""
    if not a: return None
    d = a.get("drawing")
    if a.get("drawing_b") and float(a.get("blend") or 0) >= .5: d = a.get("drawing_b")
    return d


def since(st, actor, drawing):
    """frames since `actor` first showed `drawing` in this shot (from the timeline itself, so beats edits move it), else None"""
    sid = str(st.get("id")); key = (sid, actor)
    if key not in _SWAPS:
        try:
            import timeline as T
            if _TL[0] is None: _TL[0] = T.Timeline()
            tl = _TL[0]; seq = []
            for f in range(st["f0"], st["f1"]):
                s2 = tl.state(f); seq.append(drawing_of((s2.get("actors") or {}).get(actor)))
            _SWAPS[key] = seq
        except Exception:
            _SWAPS[key] = []
    seq = _SWAPS[key]; lf = st.get("lf", 0)
    for i, d in enumerate(seq):
        if d == drawing:
            return lf - i if lf >= i else None
    return None


def act(st, actor, default):
    return drawing_of((st.get("actors") or {}).get(actor)) or default


def chan(st, actor, key, default=0.0):
    """a beats channel of an actor (blend, dx, dy, down, near ...), else default"""
    a = (st.get("actors") or {}).get(actor) or {}
    v = a.get(key)
    return default if v is None else float(v)


def blink_of(st, actor):
    a = (st.get("actors") or {}).get(actor) or {}
    return bool(a.get("blink"))


def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_io(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


# ================================================================================================ the grade (one per shot)
def _mat(sat=1.0, con=1.0, bri=0.0, mul=(1, 1, 1), add=(0, 0, 0)):
    lr, lg, lb = .2126, .7152, .0722
    s = sat
    M = np.array([[lr * (1 - s) + s, lg * (1 - s), lb * (1 - s)],
                  [lr * (1 - s), lg * (1 - s) + s, lb * (1 - s)],
                  [lr * (1 - s), lg * (1 - s), lb * (1 - s) + s]], np.float64)
    M = np.diag(mul) @ M * con
    off = (np.array(add) + bri + (1 - con) * .5 * np.array(mul))
    out = []
    for i in range(3):
        out += [float(M[i, 0]), float(M[i, 1]), float(M[i, 2]), 0.0, float(off[i])]
    out += [0, 0, 0, 1, 0]
    return out


GRADE = {   # the bake moods of the shot list, each one fixed for its whole shot
    "ok_hall_night": _mat(1.08, 1.04, -.02, (1.04, .95, .98), (.01, -.01, .0)),
    "ok_quay_dusk": _mat(1.02, 1.02, 0, (1.0, .96, 1.04), (0, 0, .01)),
    "ok_hall_dawn": _mat(1.02, 1.02, .01, (1.02, 1.0, 1.01), (0, 0, 0)),
    "ok_hall_noon": _mat(1.04, 1.03, .01, (1.02, 1.01, .98), (0, 0, 0)),
    "ok_quay_dawn": _mat(1.04, 1.02, 0, (1.02, .99, 1.0), (0, 0, 0)),
    "ok_balcony_morning": _mat(1.03, 1.02, .01, (1.0, 1.0, 1.0), (0, 0, 0)),
    "ok_shore_pearl": _mat(.9, 1.02, .01, (.99, 1.0, 1.02), (0, 0, .01)),
    "ok_shore_sunrise": _mat(1.06, 1.03, .01, (1.04, 1.0, .96), (0, 0, 0)),
    "ok_sea_sunrise": _mat(1.06, 1.03, .01, (1.03, 1.0, .97), (0, 0, 0)),
}
_GP = {}
def grade_paint(mood):
    if mood not in _GP:
        p = skia.Paint(); p.setColorFilter(skia.ColorFilters.Matrix(GRADE.get(mood) or _mat())); _GP[mood] = p
    return _GP[mood]


# ================================================================================================ cameras and light
def look_cam(pos, target, f=1000.0, cy=H / 2, cx=W / 2):
    d = np.asarray(target, float) - np.asarray(pos, float)
    yaw = math.degrees(math.atan2(d[0], d[2])); pitch = math.degrees(math.atan2(d[1], math.hypot(d[0], d[2])))
    return S.Cam(pos, yaw=yaw, pitch=pitch, f=f, cx=cx, cy=cy)


def light(dx, dy, rim=None): K.set_light(dx, dy, rim)


def fig(name, x, y, s, **kw):
    """a kept-figure builder: draws A's cast (with B's registered poses) at screen (x, y) head centre, scale s"""
    lt = kw.pop("light", (-.55, -.83, None)); after = kw.pop("after", None); before = kw.pop("before", None); clip = kw.pop("clip", None)
    def b():
        def d(c):
            light(*lt)
            if clip is not None: c.save(); c.clipPath(clip, doAntiAlias=True)
            if before: before(c)
            info = K.draw(c, name, x, y, s, **kw)
            if after: after(c, info)
            if clip is not None: c.restore()
        return surf_draw(d)
    return b


# extra hall light states (registered beside A's gold and dawn; A's own entries untouched)
S.TIMES.setdefault("b_night", dict(sun=S.norm((-1.0, .45, -.3)), sun_col=S.hexf("#8a9ad8") * .55, amb=S.hexf("#c88a82"), amb_hi=S.hexf("#6e4a6e"),
                                   sky_lo=S.hexf("#3e4a8a"), sky_hi=S.hexf("#1e2450"), glass=S.hexf("#4a5aa0")))
S.TIMES.setdefault("b_noon", dict(sun=S.norm((-1.0, .95, -.15)), sun_col=S.hexf("#fff0d0") * 1.2, amb=S.hexf("#b8a8a0"), amb_hi=S.hexf("#9a8c98"),
                                  sky_lo=S.hexf("#fff4d8"), sky_hi=S.hexf("#a8c8e8"), glass=S.hexf("#fff8e4")))

# ================================================================================================ registry
SHOTDEF = {}
def shot(sid, mood):
    def deco(fn):
        SHOTDEF[sid] = (fn, mood); return fn
    return deco


def layers_for(sid):
    """{name: (img, off)} for a shot: every LAYERS_<sid> entry is (builder, deps) -> kept"""
    k = ("L", sid)
    if k in _MEM: return _MEM[k]
    fn = globals()["layers_%s" % sid]
    out = {}
    cf = globals().get("cam_%s" % sid)
    world = (inspect.getsource(cf) if cf else "", repr(globals().get("CAM24")), repr(globals().get("BALC_POS")), repr(globals().get("BOATS_LINE")),
             repr(QUAY) if "QUAY" in globals() else "", repr(globals().get("SKY")) if sid not in (17, 18, 19, 24, 25, 27, 28) else "",
             inspect.getsource(harb) if sid not in (17, 18, 19, 24, 25, 27, 28) else inspect.getsource(hall_plate))
    for name, thunk in fn().items():
        key = _key(sid, name, inspect.getsource(fn), fh("cast_B.py"), _PLATE_SRC.get(sid, ""), CAST_EPOCH, world)
        if name.startswith("plate"):
            key = _key(sid, name, _PLATE_SRC.get(sid, ""), SET_EPOCH, world)
        out[name] = kept(key, thunk, trim=not name.startswith("plate"))
    _MEM[k] = out
    return out


_PLATE_SRC = {}
_PLATES = {}
def plate_fn(sid):
    """decorator: the slow ray-cast plate for a shot (keyed only by its own source and the set engine)"""
    def deco(fn):
        _PLATE_SRC[sid] = inspect.getsource(fn); _PLATES[sid] = fn; return fn
    return deco


def make_draw(sid):
    fn, mood = SHOTDEF[sid]
    def draw(c, f, st):
        L = layers_for(sid)
        c.saveLayer(None, grade_paint(mood))
        c.drawColor(skia.ColorBLACK)
        with SL.camera(c, st):
            fn(c, f, st, L)
        c.restore()
    return draw


def cam_plate(L, c, name="plate"):
    put(c, L[name])


# ================================================================================================ the hall: shared pieces
def hall_plate(cam, time, table=True, dressing=True, food=True, z_from=3.5, flip=False):
    pl = S.hall(cam, time, table=table)
    pl.cam = cam
    if dressing:
        S.hall_dressing(pl)
    if table and food:
        S.feast_items(pl, z_from=z_from)
    rgb = plate_img(pl)
    return rgb[:, ::-1].copy() if flip else rgb


def candle_glows(pts, col=(255, 200, 120), a=70):
    """hard-edged flat light shapes round the candles (set only, drawn under the figures): two stepped discs, no blur"""
    def d(c):
        for (x, y, r) in pts:
            for k, aa in ((1.0, a * .45), (.55, a)):
                c.drawCircle(x, y, r * k, skia.Paint(AntiAlias=True, Color=skia.Color(col[0], col[1], col[2], int(aa))))
    return d


def table_front(c, y_top, y_bot=1940, x0=-40, x1=1120, tilt=0.0, cloth="#f4ece0", sh="#c8b4c4", trim="#e2a83a", lw=7):
    """the near table top as a big inked plane with folds and a gold trim line at its front edge"""
    top = S.poly([(x0, y_top + tilt * -1), (x1, y_top + tilt), (x1, y_bot), (x0, y_bot)])
    S.grad_fill(c, top, (0, y_top), (0, y_bot), [cloth, sh])
    for i in range(9):
        xx = x0 + (x1 - x0) * (i + .5) / 9
        c.drawLine(xx, y_top + 30, xx + (xx - 540) * .25, y_bot, S.P_ink(3, "#c4b4c4"))
    c.drawPath(top, S.P_ink(lw))
    return top


# ================================================================================================ SHOT 17: K2's long gulp
@plate_fn(17)
def plate_17():
    cam = S.Cam((2.5, 1.15, 4.2), yaw=-16, pitch=9, f=900)
    return hall_plate(cam, "b_night", z_from=5.0)


def layers_17():
    g = (-.62, -.78, "#ffd08a")
    def fg(c):
        X = K.Ctx(1.5)
        table_front(c, 1060)
        CB.plate_dish(c, 300, 1200, 190, 52, X)
        CB.roast(c, 300, 1196, 120, X)
        CB.grapes(c, 820, 1110, 24, X)
        CB.candle(c, 980, 1170, 150, X)
        CB.goblet_at(c, 110, 1150, 1.0, 0)
        # the near row, under the caption band: a big pie, a spilled goblet and fruit
        X2 = K.Ctx(2.2)
        CB.pie(c, 720, 1700, 300, 110, X2)
        stain = S.smooth([(200, 1640), (330, 1610), (420, 1660), (380, 1720), (240, 1730)], k=.2)
        c.drawPath(stain, S.P_fill("#b05a7a", 150))
        CB.goblet_at(c, 300, 1660, 1.5, 96, wine=False)
        for i, (x, y, col) in enumerate(((120, 1820, "#d8452e"), (210, 1860, "#e8b32e"), (60, 1900, "#7ab03a"))):
            K.cel(c, X2, K.oval(x, y, 50, 50), col, "#4a2030", amt=18, gloss=.9)
    def glow(c):
        candle_glows([(980, 970, 150)])(c)
    return {
        "plate": _PLATES[17],
        "glow": lambda: surf_draw(glow),
        "k2_raise": fig("king_skinny", 560, 640, 1.6, pose="b_gob_raise", expression="drunk", yaw=24, light=g),
        "k2_gulp": fig("b_k2_stretch", 690, 660, 1.6, pose="b_gulp", expression="b_bliss", yaw=50, pitch=-16, light=g),
        "fg": lambda: surf_draw(fg),
    }


@shot(17, "ok_hall_night")
def shot_17(c, f, st, L):
    put(c, L["plate"]); put(c, L["glow"])
    d = act(st, "k2", "goblet_raise_34R")
    lf = st["lf"]
    if d == "gulp_tilt":
        t = since(st, "k2", d) or 0
        stretch = 1 + .03 * ease_out(t / 6) - .01 * ease_out(max(0, t - 6) / 6)
        rot = -16 * ease_out(t / 6) - 2 * math.sin(math.pi * min(1, t / 6))
        c.save(); c.translate(700, 1150); c.rotate(rot); c.scale(1, stretch * breath(lf)); c.translate(-700, -1150)
        put(c, L["k2_gulp"])
        # the gulp bulge climbs the stretched neck on fours
        ph = ((t // 4) % 5) / 5.0
        y = 960 - ph * 110
        c.drawCircle(706, y, 24, S.P_fill("#fbf8f2")); c.drawCircle(706, y, 24, S.P_ink(5))
        c.restore()
    else:
        put(c, L["k2_raise"], sy=breath(lf), piv=(560, 1300))
    put(c, L["fg"])


# ================================================================================================ SHOT 18: K3 asleep in the pie (top-down)
def layers_18():
    def table(c):
        cloth = S.poly([(0, 0), (W, 0), (W, H), (0, H)])
        S.grad_fill(c, cloth, (0, 0), (W, H), ["#f6ead6", "#e8d2c8", "#b89aac"], [0, .5, 1])
        for i in range(7):                                       # cloth folds hanging toward the table's ends
            x = 80 + i * 160
            c.drawLine(x, 0, x + 30, H, S.P_ink(3, "#d4bcc4"))
        runner = S.poly([(0, 1500), (W, 1440), (W, 1620), (0, 1680)])
        c.drawPath(runner, S.P_fill("#a81c40")); c.drawPath(runner, S.P_ink(6))
        for yy in (1462, 1658):
            c.drawLine(0, yy + (0 if yy < 1500 else 0), W, yy - 60, S.P_ink(5, "#e2a83a"))
        X = K.Ctx(1.2)
        # top row: plates, grapes, a goblet, a candle seen from above
        for (x, y, r) in ((170, 330, 120), (900, 300, 130)):
            K.cel(c, X, K.oval(x, y, r, r), "#eef2f6", "#9aa4bc", amt=r * .12, gloss=.5)
            c.drawPath(K.oval(x, y, r * .72, r * .72), K.stroke(K.C("#b8c0d0"), 4))
        CB.grapes(c, 150, 280, 26, X)
        K.cel(c, X, CB.smooth([(840, 330), (870, 240), (960, 230), (990, 300), (940, 360)], k=.2) if hasattr(CB, "smooth") else K.oval(910, 300, 80, 60),
              "#c8742c", "#7e3a1a", amt=24, gloss=1)
        for (x, y) in ((560, 250), (720, 420)):
            K.cel(c, X, K.oval(x, y, 54, 54), "#f3c13c", "#b8661c", amt=14, gloss=.8)
            K.cel(c, X, K.oval(x, y, 38, 38), "#8a1a3a", "#5a0e26", amt=8, gloss=.6)
        K.cel(c, X, K.oval(380, 470, 40, 40), "#f3c13c", "#b8661c", amt=10)
        K.cel(c, X, K.oval(380, 470, 18, 18), "#f6efe0", "#c8bcc0", amt=5)
        c.drawPath(K.oval(380, 470, 7, 7), K.fill("#ffd25a"))
        # bottom: plates the beard spills over, apples, a bone
        for (x, y, r) in ((860, 1180, 120), (180, 1250, 110)):
            K.cel(c, X, K.oval(x, y, r, r), "#eef2f6", "#9aa4bc", amt=r * .12, gloss=.5)
        for i, (x, y, col) in enumerate(((820, 1160, "#d8452e"), (900, 1210, "#e8b32e"), (860, 1110, "#7ab03a"))):
            K.cel(c, X, K.oval(x, y, 40, 40), col, "#4a2030", amt=14, gloss=.9)
        K.cel(c, X, K.union(K.rrect(150, 1220, 230, 1240, 9), K.oval(150, 1230, 16, 16), K.oval(230, 1230, 16, 16)), "#f6efe0", "#cfc3b8", amt=5)
        for (x, y) in ((990, 1760), (120, 1800), (640, 1820)):
            K.cel(c, X, K.oval(x, y, 110, 110), "#eef2f6", "#9aa4bc", amt=12, gloss=.5)
        CB.grapes(c, 980, 1720, 24, X)
        CB.roast(c, 640, 1840, 90, X)
        # the giant pie under his head
        CB.pie(c, 560, 790, 360, 330, K.Ctx(2.0))
        # the shadow of his head and shoulders on the pie (set, under the figure)
        c.drawPath(K.oval(600, 830, 190, 150, 20), K.fill("#5a1a30", 90))
    def k3(c):
        light(-.6, -.78, "#ffd08a")
        c.save(); c.translate(540, 760); c.rotate(68); c.translate(-540, -760)
        K.draw(c, "king_beard", 540, 760, 1.3, pose="b_fork", expression="b_snore", yaw=0, crown=None)
        c.restore()
        # crust on his cheek, filling splashed round his face
        X = K.Ctx(1.3)
        for (x, y, r) in ((470, 700, 22), (452, 742, 14), (640, 660, 16)):
            K.cel(c, X, K.oval(x, y, r * 1.2, r), "#e8b46a", "#a86a32", amt=6)
        # the crown tipped forward into the filling
        CB.crown_at(c, 680, 690, 1.3, yaw=0, rot=68 + 34, dy=-12, k=1.0)
        K.cel(c, X, K.smooth([(700, 600), (780, 580), (820, 640), (760, 680), (690, 660)], k=.2), "#b8344a", "#7a1a30", amt=8, gloss=.5)
    return {"table": lambda: surf_draw(table), "k3": lambda: surf_draw(k3)}


@shot(18, "ok_hall_night")
def shot_18(c, f, st, L):
    put(c, L["table"])
    lf = st["lf"]
    sn = math.sin(2 * math.pi * lf / 40)                       # the snore: in and out on a 40 f loop
    put(c, L["k3"], sx=1 + .012 * sn, sy=1 + .012 * sn, piv=(470, 800))


# ================================================================================================ SHOT 19: K4 dances on the table
def cam_19():
    cam = look_cam((3.1, 1.12, 8.2), (-0.4, 2.3, 13.0), f=880)
    fx, fy, _ = cam.project((0.05, .93, 11.6))
    return S.Cam(cam.pos, yaw=math.degrees(math.atan2(cam.fwd[0], cam.fwd[2])), pitch=math.degrees(math.asin(cam.fwd[1])), f=880,
                 cx=W / 2 + (500 - fx), cy=H / 2 + (1110 - fy))


@plate_fn(19)
def plate_19():
    return hall_plate(cam_19(), "b_night", z_from=4.0)


def layers_19():
    cam = cam_19()
    fx, fy, _ = cam.project((0.05, .93, 11.6))
    s = 1.07; hx, hy = fx + 10, fy - 590 * s
    g = (-.6, -.78, "#ffd08a")
    def leg(side):
        def b(c):
            c.save(); c.translate(hx, hy); c.scale(s, s)
            X = K.Ctx(s)
            a, e = (side * 50, 520), (side * 250, 380)
            K.cel(c, X, K.tube([a, e], 52), "#f6f1e6", "#cdc3d6", amt=14)
            K.cel(c, X, K.oval(e[0] + side * 30, e[1] - 6, 52, 30, -side * 30), "#5a2a2a", amt=10, gloss=.8)
            c.restore()
        return b
    def crown(c, info):
        CB.crown_at(c, hx, hy, s, yaw=-18, rot=-17, dy=30, k=1.05)
    def near(c):
        X = K.Ctx(1.2)
        for (x, y, k_) in ((150, 1200, 1.0), (880, 1220, 1.1)):
            CB.plate_dish(c, x, y, 130 * k_, 34 * k_, X)
        CB.grapes(c, 150, 1150, 20, X)
        CB.roast(c, 880, 1214, 90, X)
        CB.candle(c, 320, 1180, 120, X); CB.candle(c, 720, 1170, 110, X)
        # the near edge of the table: the cloth drops toward the lens below the caption band
        edge = S.poly([(-40, 1265), (1120, 1250), (1120, 1960), (-40, 1960)])
        S.grad_fill(c, edge, (0, 1260), (0, 1920), ["#f2e4d6", "#b898b0"])
        for i in range(8):
            xx = 60 + i * 140
            c.drawLine(xx, 1270, xx + 20, 1920, S.P_ink(3.5, "#a888a8"))
        c.drawPath(S.poly([(-40, 1265), (1120, 1250), (1120, 1284), (-40, 1299)]), S.P_fill("#e2a83a"))
        c.drawPath(edge, S.P_ink(7))
        X2 = K.Ctx(2.0)
        CB.pie(c, 820, 1720, 230, 80, X2)
        for i, (x, y, col) in enumerate(((150, 1640, "#d8452e"), (250, 1690, "#e8b32e"), (90, 1730, "#7ab03a"))):
            K.cel(c, X2, K.oval(x, y, 46, 46), col, "#4a2030", amt=16, gloss=.9)
    def glow(c):
        candle_glows([(320, 1020, 120), (720, 1020, 110)])(c)
    return {
        "plate": _PLATES[19],
        "glow": lambda: surf_draw(glow),
        "k4a": fig("king_young", hx, hy, s, pose="b_dance_a", expression="b_dance", yaw=-22, full=True, crown=None, light=g,
                   before=leg(1), after=crown),
        "k4b": fig("king_young", hx, hy, s, pose="b_dance_b", expression="b_dance", yaw=-26, full=True, crown=None, light=g,
                   before=leg(-1), after=crown),
        "near": lambda: surf_draw(near),
        "_feet": lambda: surf_draw(lambda c: c.drawCircle(fx, fy, 1, S.P_fill("#000000", 1))),
    }


@shot(19, "ok_hall_night")
def shot_19(c, f, st, L):
    put(c, L["plate"]); put(c, L["glow"])
    bl = chan(st, "k4", "blend", .5); k = act(st, "k4", "table_dance_34L") == "table_dance_34L_b"
    # the dance: the beats' blend sine picks the drawing (12 f a side), the rock eases through it, the bounce is their dy
    piv = (L["_feet"][1][0] + 1, L["_feet"][1][1] + 1)
    put(c, L["k4b" if k else "k4a"], dy=chan(st, "k4", "dy"), rot=-4 + 8 * bl, sy=1 + .012 * abs(math.sin(math.pi * bl)), piv=piv)
    put(c, L["near"])


# ================================================================================================ SHOT 24: the reverse view, the young man in the doorway
CAM24 = dict(pos=(0.0, 1.3, 12.0), f=1050.0)   # low (lead gate): the bowing servants loom at the sides
def cam_24():
    return S.Cam(CAM24["pos"], yaw=180, pitch=0, f=CAM24["f"], cy=720)


@plate_fn(24)
def plate_24():
    return hall_plate(cam_24(), "dawn", table=False, food=False)


def layers_24():
    cam = cam_24(); pr = cam.project
    def door(c):
        z = -1.99
        pts = []
        for i in range(25):
            a = math.pi * i / 24
            pts.append(pr((2.4 * math.cos(a), 5.4 + 2.4 * math.sin(a), z)))
        op = [pr((2.4, 0, z))[:2]] + [(p[0], p[1]) for p in pts] + [pr((-2.4, 0, z))[:2]]
        path = S.poly(op)
        b = path.getBounds()
        S.grad_fill(c, path, (0, b.top()), (0, b.bottom()), ["#a8b8e0", "#f0d8c8", "#ffe8c0"], [0, .6, 1])
        c.save(); c.clipPath(path, doAntiAlias=True)
        S.draw_clouds(c, dict(cloud=("#fff0e0", "#c8a8c8", "#ffffff")), [(b.left() + 120, b.top() + 150, 200, 50, 3), (b.right() - 90, b.top() + 260, 160, 40, 4)], 0)
        hill = S.smooth([(b.left() - 20, b.bottom() - 70), (b.left() + 120, b.bottom() - 120), (b.centerX(), b.bottom() - 95), (b.right() - 80, b.bottom() - 135),
                         (b.right() + 20, b.bottom() - 90), (b.right() + 20, b.bottom() + 10), (b.left() - 20, b.bottom() + 10)], k=.15)
        S.cel_shape(c, hill, "#a8b890", "#7a8a78", amt=10, ink=4)
        steps = S.poly([(b.left(), b.bottom() - 40), (b.right(), b.bottom() - 40), (b.right(), b.bottom()), (b.left(), b.bottom())])
        c.drawPath(steps, S.P_fill("#e8d4b8")); c.drawPath(steps, S.P_ink(4))
        c.restore()
        # the two door leaves swung open against the wall, and the stone frame
        for sd in (-1, 1):
            leaf = S.poly([pr((sd * 2.4, 0, z))[:2], pr((sd * 4.9, 0, z))[:2], pr((sd * 4.9, 6.2, z))[:2], pr((sd * 2.4, 6.2, z))[:2]])
            S.cel_shape(c, leaf, "#9a6448", "#6a3e30", amt=8, ink=5)
            for t in (.3, .7):
                a = pr((sd * (2.4 + 2.5 * t), .3, z)); bb = pr((sd * (2.4 + 2.5 * t), 5.9, z))
                c.drawLine(a[0], a[1], bb[0], bb[1], S.P_ink(3.5, "#5a3428"))
            ring = pr((sd * 2.9, 2.6, z)); c.drawCircle(ring[0], ring[1], 9, S.P_ink(4, "#e2a83a"))
        c.drawPath(path, S.P_ink(10, "#c8a88a")); c.drawPath(path, S.P_ink(5))
    def light_in(c):
        # the dawn pours in: a flat hard-edged light shape on the floor and carpet toward us, and his long shadow
        a, b = pr((-2.4, 0, -1.9)), pr((2.4, 0, -1.9)); a2, b2 = pr((-4.4, 0, 14.0)), pr((4.4, 0, 14.0))
        c.drawPath(S.poly([a[:2], b[:2], b2[:2], a2[:2]]), S.P_fill("#ffe2b0", 70))
        s0, s1 = pr((0, 0, -0.6)), pr((0.8, 0, 9.0))
        sh = S.poly([(s0[0] - 18, s0[1]), (s0[0] + 18, s0[1]), (s1[0] + 40, s1[1]), (s1[0] - 30, s1[1])])
        c.drawPath(sh, S.P_fill("#5a3a5a", 110))
    def yk(c):
        light(.2, -.9, "#fff0c8")
        x, y, sc = cam.project((0, 1.75 * 1.0 + .3, -0.6))
        s_ = HEAD_M * 1.65 * cam.f / sc / 100
        fl = cam.project((0, 0, -0.6))
        hy = fl[1] - 590 * s_
        K.draw(c, "young_king", fl[0], hy, s_, pose="calm", expression="b_small_smile", yaw=10, full=True)
    def servants(c, down=False):
        light(.2, -.9, "#fff0c8")
        # the far pair by the door (true scale), then the near pair big in the foreground (lead gate: faces >= 180 px)
        for (xw, zw, yaw, nm) in ((-1.9, 3.4, 28, "servant"), (1.9, 3.6, -28, "b_servant2")):
            fl = cam.project((xw, 0, zw)); s_ = HEAD_M * 1.4 * cam.f / fl[2] / 100
            hy = fl[1] - 590 * s_
            r = (16 if down else 6) * (-1 if xw < 0 else 1)          # bow_rows -> bow_rows_down: the deeper bow from the hips
            c.save(); c.translate(fl[0], fl[1] - 250 * s_); c.rotate(r); c.translate(-fl[0], -(fl[1] - 250 * s_))
            K.draw(c, nm, fl[0], hy + 30 * s_, s_, pose="calm", expression="b_patient", yaw=yaw, pitch=(32 if down else 12), full=True)
            c.restore()
        for (x, y, sd, nm) in ((205, 760, -1, "b_servant3"), (880, 740, 1, "servant")):
            s_ = .98
            r = (-sd) * (17 if down else 5)                          # they bow toward the doorway in the middle
            px, py = x, y + 420 * s_                                 # the bow pivots at the hips, below the frame
            c.save(); c.translate(px, py); c.rotate(r); c.translate(-px, -py)
            K.draw(c, nm, x, y + (70 if down else 0), s_, pose="bow" if down else "calm", expression="b_patient",
                   yaw=-sd * 38, pitch=(38 if down else 10), full=False)
            c.restore()
    return {"plate": _PLATES[24], "door": lambda: surf_draw(door), "light": lambda: surf_draw(light_in),
            "yk": lambda: surf_draw(yk), "servants": lambda: surf_draw(servants),
            "servants_down": lambda: surf_draw(lambda c: servants(c, True))}


@shot(24, "ok_hall_dawn")
def shot_24(c, f, st, L):
    put(c, L["plate"]); put(c, L["door"]); put(c, L["light"])
    lf = st["lf"]
    down = act(st, "servants", "bow_rows") == "bow_rows_down"      # the beats' bow swap (2503)
    t = since(st, "servants", "bow_rows_down") if down else None
    put(c, L["servants_down" if down else "servants"], sy=1 - (.02 * (1 - ease_out((t or 0) / 8)) if down else 0), piv=(540, 1000))
    put(c, L["yk"], sy=breath(lf, 80, .008), piv=(540, 900))


# ================================================================================================ SHOT 25: the big crown slides to his nose; the circlet
@plate_fn(25)
def plate_25():
    cam = look_cam((3.6, 2.5, 38.5), (-9.0, 4.6, 43.0), f=760)
    return hall_plate(cam, "dawn", table=False, food=False)


def layers_25():
    g = (-.75, -.6, "#ffe4c0")
    X0, Y0, SC = 560, 660, 1.65
    def crown(c):
        light(*g); CB.crown_at(c, X0, Y0, SC, yaw=-18, rot=0, dy=0, k=1.32)
    def arm(c):
        light(*g)
        X = K.Ctx(1.4)
        pts = [(700, -60), (690, 150), (612, 330)]
        K.cel(c, X, K.tube(pts, 64), "#5a5468", amt=18)
        K.cel(c, X, K.tube([(700, -60), (697, 60)], 92, skia.Paint.kButt_Cap), "#6a6478", amt=12)
        K.ball_hand(c, X, 612, 350, 34)
    return {
        "plate": _PLATES[25],
        "yk_bare": fig("young_king", X0, Y0, SC, pose="b_hands_low", expression="b_surprised" if False else "surprised", yaw=-18, crown=None, light=g),
        "yk_hidden": fig("young_king", X0, Y0, SC, pose="b_hands_low", expression="b_hidden", yaw=-18, crown=None, light=g),
        # critic M2: a CUT on the stressed vowel of "crowned" to a closer, new framing that already holds the circlet and the
        # crown on its cushion in his raised hands (no prop pops inside one framing)
        "yk_circ": fig("young_king", 540, 640, 1.85, pose="b_cushion_hi", expression="b_small_smile", yaw=14, light=g),
        "crown": lambda: surf_draw(crown),
        "arm": lambda: surf_draw(arm),
    }


CUT25 = 2626        # "crowned" starts at 2621 (words.json); its stressed vowel about 5 f later


@shot(25, "ok_hall_dawn")
def shot_25(c, f, st, L):
    put(c, L["plate"])
    d = act(st, "young_king", "crowned_big_34L"); lf = st["lf"]
    br = breath(lf)
    if d == "circlet_cushion" or f >= CUT25:
        # the new framing: the same hall pushed in (a punch-in cut, mirrored side light kept), him closer and calm
        c.save(); c.translate(540, 700); c.scale(1.45, 1.45); c.translate(-470, -700)
        put(c, L["plate"]); c.restore()
        put(c, L["yk_circ"], sy=br, piv=(540, 1900))
        return
    if d == "crown_on_nose":
        t = since(st, "young_king", d) or 0
        put(c, L["yk_hidden"], sy=br, piv=(560, 1900))
        dy = -175 + 325 * ease_out(t / 6) + (8 * math.sin(math.pi * min(1, t / 8)) if t < 8 else 0)
        put(c, L["crown"], dy=dy)
        put(c, L["arm"], dy=-175 - 260 * ease_out(t / 14))
        return
    # lowered from the top edge by the timekeeper's arm, landing on his head
    dy = -420 + 245 * ease_io(lf / 26)
    put(c, L["yk_bare"], sy=br, piv=(560, 1900))
    put(c, L["crown"], dy=dy)
    put(c, L["arm"], dy=dy)


# ================================================================================================ SHOT 27: through the Year Glass
@plate_fn(27)
def plate_27():
    cam = look_cam((2.2, 2.35, 42.2), (-0.2, 2.6, 46.6), f=820)
    return hall_plate(cam, "dawn", table=False, food=False)


def layers_27():
    g = (-.9, -.4, "#ffe0a0")
    X0, Y0, SC = 640, 670, 1.7
    def glass(c):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-10, -10, 470, H))
        K.draw_glass(c, 150, 1200, 2.2, level=.98, stream=False)
        c.restore()
    def throne(c):
        X = K.Ctx(1.6)
        back = K.smooth([(300, 1950), (330, 300), (450, 150), (640, 110), (830, 150), (950, 300), (980, 1950)], k=.1)
        K.cel(c, X, back, "#e0a836", "#9a6420", amt=30, gloss=.5)
        inner = K.smooth([(380, 1950), (400, 360), (500, 250), (640, 220), (780, 250), (880, 360), (900, 1950)], k=.1)
        K.cel(c, X, inner, "#b8243a", "#6e1428", amt=40, gloss=.4)
        for (x, y) in ((640, 160), (360, 330), (920, 330)):
            K.cel(c, X, K.oval(x, y, 26, 26), "#f3c13c", "#b8661c", amt=8, gloss=1)
    def arm_fg(c):
        X = K.Ctx(1.6)
        arm = K.smooth([(760, 1130), (1120, 1100), (1120, 1960), (790, 1960)], k=.06)
        K.cel(c, X, arm, "#e0a836", "#9a6420", amt=40, gloss=.6)
        top = K.smooth([(740, 1140), (790, 1090), (1120, 1070), (1120, 1150), (790, 1180)], k=.1)
        K.cel(c, X, top, "#f3c13c", "#b8661c", amt=16, gloss=.8)
        K.cel(c, X, K.oval(770, 1135, 44, 44), "#f3c13c", "#b8661c", amt=10, gloss=1)
    def gob(c):
        light(*g); CB.goblet_at(c, 930, 1100, 1.6, 0)
    return {
        "plate": _PLATES[27], "throne": lambda: surf_draw(throne),
        "tk": fig("timekeeper", 930, 470, .62, pose="keep", expression="deadpan", yaw=-30, light=g),
        "tk_brow": fig("timekeeper", 930, 470, .62, pose="keep", expression="b_brow1", yaw=-30, light=g),
        "yk_hold": fig("young_king", X0, Y0, SC, pose="b_goblet_hold", expression="b_watch", yaw=24, light=g),
        "yk_rest": fig("young_king", X0, Y0, SC, pose="b_goblet_rest", expression="b_watch_r", yaw=24, light=g),
        "arm": lambda: surf_draw(arm_fg), "gob": lambda: surf_draw(gob), "glass": lambda: surf_draw(glass),
    }


@shot(27, "ok_hall_dawn")
def shot_27(c, f, st, L):
    put(c, L["plate"]); put(c, L["throne"])
    d = act(st, "young_king", "throne_watch_34R"); lf = st["lf"]
    t = since(st, "young_king", "goblet_down") if d == "goblet_down" else None
    put(c, L["tk_brow" if act(st, "timekeeper", "edge_brow") == "edge_brow_up" else "tk"])   # the beats: edge_brow_up at 2826
    if d == "goblet_down":
        put(c, L["yk_rest"], sy=breath(lf), piv=(640, 1900))
        put(c, L["arm"]); put(c, L["gob"], dy=-14 * (1 - ease_out(t / 10)))
    else:
        put(c, L["yk_hold"], sy=breath(lf), piv=(640, 1900)); put(c, L["arm"])
    put(c, L["glass"])
    # the sand thread: falling grains on twos, gold, inked
    x = 150; ph = (lf // 2) % 4
    c.drawLine(x, 270, x, 1060, S.P_ink(13)); c.drawLine(x, 270, x, 1060, S.P_ink(7, "#f2d27e"))
    for i in range(9):
        y = 290 + ((i * 90 + ph * 22) % 760)
        c.drawCircle(x + (3 if i % 2 else -3), y, 5, S.P_fill("#fff2c0"))


# ================================================================================================ SHOT 28: the food mountain and one grape
@plate_fn(28)
def plate_28():
    cam = look_cam((3.4, 1.6, 15.5), (-9.0, 3.6, 17.0), f=820)
    return hall_plate(cam, "b_noon", table=False, food=False)


def layers_28():
    g = (-.8, -.6, "#fff0d0")
    def pile(c):
        light(*g)
        X = K.Ctx(1.4)
        tray = K.smooth([(30, 560), (580, 560), (550, 610), (60, 610)], k=.1)
        K.cel(c, X, tray, "#e8c050", "#a8701e", amt=12, gloss=.8)
        tiers = [(560, 250, "roast"), (470, 210, "pie"), (380, 180, "cake"), (290, 150, "fruit"), (200, 130, "roast"), (110, 120, "pie"), (20, 100, "cake")]
        for i, (y, w, kind) in enumerate(tiers):
            cx = 300 + (12 if i % 2 else -12)
            K.cel(c, X, K.oval(cx, y + 6, w * 1.05, 24), "#eef2f6", "#9aa4bc", amt=8)
            if kind == "roast":
                CB.roast(c, cx, y, w * .72, X)
            elif kind == "pie":
                CB.pie(c, cx, y - 30, w * .78, 40, X)
            elif kind == "cake":
                for k_, (ww, hh, col) in enumerate(((1.0, 60, "#f4e6d4"), (.75, 50, "#f2c4cc"))):
                    yy = y - k_ * 60
                    K.cel(c, X, K.rrect(cx - w * .8 * ww, yy - hh, cx + w * .8 * ww, yy, 10), col, "#b890a8", amt=12, gloss=.5)
            else:
                for j in range(7):
                    K.cel(c, X, K.oval(cx - 110 + j * 36, y - 30 - (j % 2) * 26, 30, 30), ["#d8452e", "#e8b32e", "#7ab03a", "#8a4aaa"][j % 4], "#4a2030", amt=10, gloss=.9)
        CB.grapes(c, 470, 520, 18, X)
        K.cel(c, X, K.union(K.rrect(470, 440, 490, 520, 8), K.oval(480, 438, 18, 18)), "#f6efe0", "#cfc3b8", amt=5)
    def front(c):
        X = K.Ctx(1.4)
        table_front(c, 1010)
        for (x, y, r) in ((180, 1140, 150), (640, 1170, 140)):
            CB.plate_dish(c, x, y, r, r * .3, X)
        CB.grapes(c, 180, 1090, 22, X)
        CB.goblet_at(c, 400, 1150, 1.0, 0)
        CB.candle(c, 960, 1180, 140, X, lit=False)
        K.cel(c, X, K.oval(640, 1150, 70, 30), "#e0a25a", "#9a5a2a", amt=8, gloss=.6)
        X2 = K.Ctx(2.0)
        CB.plate_dish(c, 360, 1720, 300, 90, X2)
        CB.roast(c, 360, 1710, 180, X2)
        for i, (x, y, col) in enumerate(((880, 1640, "#d8452e"), (960, 1700, "#e8b32e"), (820, 1730, "#7ab03a"))):
            K.cel(c, X2, K.oval(x, y, 48, 48), col, "#4a2030", amt=16, gloss=.9)
    srv = [("servant", 150, 740, .92, 20), ("b_servant2", 470, 760, .95, -16), ("b_servant3", 310, 700, .86, 8)]
    def servants(ex, look):
        def b():
            def d(c):
                light(*g)
                for nm, x, y, s_, yw in sorted(srv, key=lambda q: q[2]):
                    lk = look if not callable(look) else look(x)
                    K.draw(c, nm, x, y, s_, pose="b_present", expression=ex, yaw=yw, look=lk)
            return surf_draw(d)
        return b
    return {
        "plate": _PLATES[28], "pile": lambda: surf_draw(pile), "front": lambda: surf_draw(front),
        "srv": servants("b_proud", None),
        "srv_look": servants("b_baffled", lambda x: (1, 0) if x < 300 else (-1, 0)),
        "srv_up": servants("b_baffled", (0, -1)),
        "yk_reach": fig("young_king", 790, 620, 1.4, pose="b_grape_reach", expression="b_polite", yaw=-22, light=g),
        "yk_grape": fig("young_king", 790, 620, 1.4, pose="b_grape_up", expression="b_polite", yaw=-22, pitch=6, light=g),
    }


@shot(28, "ok_hall_noon")
def shot_28(c, f, st, L):
    put(c, L["plate"])
    lf = st["lf"]
    ds = act(st, "servants", "present_pile")
    sway = math.sin(2 * math.pi * lf / 70) * .8
    if ds == "exchange_look":
        t = since(st, "servants", ds) or 0
        key = "srv_look" if t < 30 else "srv_up"
    else:
        key = "srv"
    put(c, L["pile"], rot=sway, piv=(300, 700))
    put(c, L[key], sy=breath(lf, 70, .006), piv=(300, 1300))
    dy = act(st, "young_king", "reach_grape_34L")
    if dy == "one_grape_nod":
        t = since(st, "young_king", dy) or 0
        put(c, L["yk_grape"], dy=10 * math.sin(math.pi * min(1, t / 10)), sy=breath(lf), piv=(790, 1900))
    else:
        put(c, L["yk_reach"], sy=breath(lf), piv=(790, 1900))
    put(c, L["front"])


# ================================================================================================ the harbour: shared pieces
SKY = {
    "dusk": dict(S.SKIES["dawn"], sun=S.norm((-.16, .06, 1.0)), sun_col=S.hexf("#f0b0c0") * 1.05, zen=S.hexf("#4e4e8e"), mid=S.hexf("#b888b8"),
                 hor=S.hexf("#f4b4a0"), glow=S.hexf("#ffe0c8"), amb=S.hexf("#8a78a8"), sea=S.hexf("#34507e"), sea_far=S.hexf("#d0a0b8"),
                 cloud=("#eab0c0", "#8a6a98", "#ffd8d0")),
    "dawn": dict(S.SKIES["dawn"]),
    "pearl": dict(S.SKIES["dawn"], sun=S.norm((-.3, .9, .4)), sun_col=S.hexf("#e8e4e0") * .55, zen=S.hexf("#9aa2b6"), mid=S.hexf("#c4c8d2"),
                  hor=S.hexf("#e6e2de"), glow=S.hexf("#f0ece6"), amb=S.hexf("#b4b6c4"), sea=S.hexf("#5a6a7e"), sea_far=S.hexf("#c4c6cc"),
                  cloud=("#eceef2", "#a8acbc", "#ffffff")),
    "sunrise": dict(S.SKIES["sunrise"]),
    "sunrise_c": dict(S.SKIES["sunrise"], sun=S.norm((.16, .13, 1.0))),
    "morning": dict(S.SKIES["sunrise"], sun=S.norm((.3, .35, 1.0)), sun_col=S.hexf("#fff0d0") * 1.15, zen=S.hexf("#6a9ad8"), mid=S.hexf("#a8c8e8"),
                    hor=S.hexf("#f4e4c8"), glow=S.hexf("#fff8e0"), amb=S.hexf("#9aa8c8"), sea=S.hexf("#3a78b0"), sea_far=S.hexf("#c8d8e0"),
                    cloud=("#ffffff", "#b0bcd8", "#ffffff")),
}
QUAY = dict(x0=-14.0, x1=-1.0, top=1.4)


def harb(cam, sky, clouds=(), boxes_extra=(), cyls_extra=(), quay=True, lighthouse=True, island=True, sun_r=74, island_at=(330.0, 1250.0), piles=True):
    """A's harbour (lookdev_king.harbour_plate) with B's skies: the stone quay with its steps, mooring posts, the lighthouse,
    the sea, the wild island on the horizon. Returns the Plate (overlays may follow)."""
    SK = dict(SKY[sky])
    isl = [S.Island("wild", at=island_at)] if island else []
    boxes = []
    if quay:
        boxes = [(10, (QUAY["x0"], -4, -20), (QUAY["x1"], QUAY["top"], 90), "#cbb49a"),
                 (11, (QUAY["x1"], -4, 7.0), (QUAY["x1"] + 1.1, .75, 11.5), "#b89c84"),
                 (12, (QUAY["x1"], -4, 7.0), (QUAY["x1"] + .55, 1.08, 11.5), "#c0a88c")]
    boxes += list(boxes_extra)
    cyls = []
    if quay:
        cyls = [(20 + i, -1.6, z, .2, 0, 1.85, "#5e5a68") for i, z in enumerate((4.0, 24.0, 34.0))]
        if piles: cyls += [(30 + i, x, z, .22, -2, 2.4, "#7a5440") for i, (x, z) in enumerate(((3.6, 8.5), (3.6, 13.5), (6.0, 30), (8.5, 30)))]
    if lighthouse:
        cyls += [(40, -7.5, 62, 2.2, 0, 16.0, "#f2ece4")]
    cyls += list(cyls_extra)

    def seams(tr, col):
        P = tr.point(); y, z, x = P[..., 1], P[..., 2], P[..., 0]
        m = (tr.ID == 10) | (tr.ID == 11) | (tr.ID == 12) | (tr.ID == 13)
        course = np.floor(y / .42)
        joint = np.abs(((z + course * .55) / 1.2) - np.round((z + course * .55) / 1.2)) * 1.2
        rowl = np.abs(y / .42 - np.round(y / .42)) * .42
        topj = (np.abs(x / 1.3 - np.round(x / 1.3)) * 1.3 < .03) | (np.abs(z / 1.3 - np.round(z / 1.3)) * 1.3 < .03)
        top = np.abs(tr.N[..., 1]) > .5
        dk = m & (((rowl < .022) | (joint < .022)) & ~top | (top & topj))
        col[dk] = col[dk] * .7
        lh = tr.ID == 40
        band = lh & ((np.floor(y / 2.2) % 2) == 1)
        col[band] = col[band] * np.array([1.0, .45, .42], np.float32)
        wet = m & (y < .5) & ~top
        col[wet] = col[wet] * np.array([.72, .78, .8], np.float32)
    pl = S.outdoor(cam, SK, islands=isl, boxes=boxes, cyls=cyls, ss=2, clouds=list(clouds), sun_r=sun_r, albedo=seams)
    pl.cam = cam; pl.SK = SK
    if lighthouse:
        def lh(c):
            a = cam.project((-7.5, 16.0, 62)); s_ = cam.scale_at((-7.5, 16, 62), 1.0)
            if a[2] < 1: return
            room = S.poly([(a[0] - 1.3 * s_, a[1]), (a[0] + 1.3 * s_, a[1]), (a[0] + 1.3 * s_, a[1] - 1.8 * s_), (a[0] - 1.3 * s_, a[1] - 1.8 * s_)])
            c.drawPath(room, S.P_fill("#ffe8a8")); c.drawPath(room, S.P_ink(3))
            cap = S.poly([(a[0] - 1.8 * s_, a[1] - 1.8 * s_), (a[0] + 1.8 * s_, a[1] - 1.8 * s_), (a[0], a[1] - 3.4 * s_)])
            S.cel_shape(c, cap, "#c0403a", "#7a2228", amt=s_ * .5, ink=3)
        pl.overlay(lh, depth=cam.dist((-7.5, 16, 62)) - 3)
    return pl


def sun_light(cam, SK, rim):
    d = np.asarray(SK["sun"], float)
    return (float(d @ cam.right), float(-(d @ cam.up)), rim)


def boat_layers(cam, bpos, yaw, L_=5.4, B_=1.8):
    b = lambda: surf_draw(lambda c: S.boat(c, cam, bpos, yaw=yaw, L=L_, B=B_, layer="back"))
    f_ = lambda: surf_draw(lambda c: S.boat(c, cam, bpos, yaw=yaw, L=L_, B=B_, layer="front"))
    return b, f_


def boat_W(bpos, yaw):
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return lambda u, v, h: (bpos[0] + v * ca + u * sa, bpos[1] + h, bpos[2] - v * sa + u * ca)


def at_world(cam, P, cheat=1.0, full=True, ground=None):
    """head centre and scale for a figure standing at world P (feet), cheat x true size"""
    fl = cam.project(P); s_ = HEAD_M * cheat * cam.f / fl[2] / 100
    return fl[0], fl[1] - (590 if full else 0) * s_, s_


def water_lap(c, y0, y1, col="#3a5a8a", hi="#f4eadc", seed=1, n=10):
    """the near water as a flat inked band with crisp wave dashes (no blur)"""
    rnd = np.random.default_rng(seed)
    band = S.poly([(-20, y0), (W + 20, y0), (W + 20, y1), (-20, y1)])
    S.grad_fill(c, band, (0, y0), (0, y1), [col, K.mix(col, "#10182a", .35)])
    for i in range(n):
        x = rnd.uniform(0, W); y = rnd.uniform(y0 + 20, y1 - 10); w = rnd.uniform(60, 160)
        c.drawPath(S.smooth([(x - w / 2, y), (x, y - 8), (x + w / 2, y)], False), S.P_ink(4, hi))


def stone_block(c, x0, y0, x1, y1, col="#c8b098", sh="#8e7a6e", lw=6, courses=2):
    top = S.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    S.cel_shape(c, top, col, sh, light=(-.5, -.8), amt=18, ink=lw)
    for i in range(1, courses):
        y = y0 + (y1 - y0) * i / courses
        c.drawLine(x0, y, x1, y, S.P_ink(lw * .5, "#7a6458"))


# ================================================================================================ SHOT 23: K4 begs on the quay steps at dusk
def cam_23(): return S.Cam((1.3, .95, -1.0), yaw=-9, pitch=6, f=900)


@plate_fn(23)
def plate_23():
    cam = cam_23()
    pl = harb(cam, "dusk", clouds=[(200, 330, 380, 86, 31), (860, 210, 330, 74, 32), (640, 560, 260, 56, 33)])
    return plate_img(pl)


def layers_23():
    cam = cam_23(); SK = SKY["dusk"]
    g = sun_light(cam, SK, "#ffd8d0")
    bpos, byaw = (2.05, 0.0, 6.2), -4
    Wb = boat_W(bpos, byaw)
    bb, bf = boat_layers(cam, bpos, byaw, 5.4, 1.8)
    bx, by, bs = at_world(cam, Wb(-.4, 0, .45), 2.0)
    def steps(c):
        # the bottom quay steps at the left, wet at the water line, the king kneels on the lowest
        stone_block(c, -40, 930, 420, 1180, "#a89aa8", "#6e6478", courses=2)
        stone_block(c, -40, 1180, 640, 1340, "#b8a8b4", "#76687e", courses=1)
        c.drawPath(S.poly([(-40, 1340), (640, 1340), (660, 1380), (-40, 1380)]), S.P_fill("#5a5878"))
        water_lap(c, 1360, 1960, "#4a5a8e", "#e8c8d8", seed=3)
        X = K.Ctx(1.0)
        for i, (x, y) in enumerate(((180, 1630), (720, 1540), (920, 1760))):
            c.drawPath(S.smooth([(x - 90, y), (x, y - 10), (x + 90, y)], False), S.P_ink(5, "#f0c8d0"))
    def ledge(c):
        # critic M4: the near step he kneels behind, its lip just under his hands: he reads chest-up and kneeling, no robe column
        stone_block(c, -40, 1262, 660, 1980, "#b8a8b4", "#76687e", courses=3)
        c.drawPath(S.poly([(-40, 1262), (660, 1262), (660, 1282), (-40, 1282)]), S.P_fill("#d8c8d0"))
        c.drawLine(-40, 1262, 660, 1262, S.P_ink(6))
        water_lap(c, 1380, 1960, "#4a5a8e", "#e8c8d8", seed=5) if False else None
    def hanky(c):
        light(*g)
        hx, hy, _ = cam.project(Wb(.9, 0, .7))
        K.draw_hanky(c, K.Ctx(1.0), hx, hy, 1.2, n=6)
    return {
        "plate": _PLATES[23], "boat_b": bb, "boat_f": bf, "hanky": lambda: surf_draw(hanky),
        "bm": fig("boatman", bx, by, bs, pose="b_hanky_out", expression="b_patient", yaw=-26, full=True, light=g),
        "bm_nod": fig("boatman", bx, by, bs, pose="b_hanky_near", expression="b_nod", yaw=-26, pitch=8, full=True, light=g),
        "steps": lambda: surf_draw(steps),
        "k4": fig("king_young", 330, 830, 1.5, pose="b_beg_gob", expression="b_beg", yaw=24, light=g),
        "ledge": lambda: surf_draw(ledge),
    }


@shot(23, "ok_quay_dusk")
def shot_23(c, f, st, L):
    put(c, L["plate"]); put(c, L["boat_b"])
    d = act(st, "boatman", "stand_hanky"); lf = st["lf"]
    if d == "hanky_offer_nod":
        t = since(st, "boatman", d) or 0
        put(c, L["bm_nod"] if t < 14 else L["bm"], dy=3 * math.sin(math.pi * min(1, t / 8)))
    else:
        put(c, L["bm"])
    put(c, L["boat_f"]); put(c, L["hanky"]); put(c, L["steps"])
    tr = math.sin(lf * 1.7) * 1.6                                  # the goblet trembles in his hands
    put(c, L["k4"], dx=tr * .4, sy=breath(lf, 60, .008), piv=(330, 1340))
    put(c, L["ledge"])


# ================================================================================================ SHOT 30: the gangplank at dawn
def cam_30(): return S.Cam((-3.2, 2.15, 3.0), yaw=30, pitch=5, f=820)


@plate_fn(30)
def plate_30():
    cam = cam_30(); SK = SKY["dawn"]
    pl = harb(cam, "dawn", clouds=[(240, 300, 380, 86, 41), (900, 200, 300, 70, 42), (560, 520, 240, 52, 43)])
    # boats with workers already crossing, small on the pink sea (true scale)
    def far(c):
        light(*sun_light(cam, SK, "#ffe0b0"))
        for (x, z, yw) in ((14, 60, 40), (26, 95, 30), (8, 120, 35)):
            S.boat(c, cam, (x, 0, z), yaw=yw, L=5.0, B=1.6, layer="all", lantern=False)
            for j in range(3):
                Wb = boat_W((x, 0, z), yw); P = Wb(-1.2 + j * 1.1, 0, .4)
                hx, hy, s_ = at_world(cam, P, 1.2)
                K.draw(c, "worker", hx, hy + 330 * s_, s_, pose="cheer" if j == 1 else "idle", expression="cheer", yaw=-30, full=False)
            S.boat(c, cam, (x, 0, z), yaw=yw, L=5.0, B=1.6, layer="front", lantern=False)
    pl.overlay(far, depth=50)
    return plate_img(pl)[:, ::-1].copy()                           # mirrored: the gangplank to the left of the king


def layers_30():
    g = (.05, -1.0, "#ffd8b0")                                   # the sun low behind the boats: a rim on every top edge
    def near(c):
        X = K.Ctx(1.3)
        # the near boat at the left, its gunwale and the gangplank rising into it from the quay
        hull = S.smooth([(-60, 820), (360, 860), (420, 980), (380, 1080), (-60, 1090)], k=.1)
        S.grad_fill(c, hull, (0, 820), (0, 1090), ["#8a5a3a", "#4a2a22"])
        c.drawPath(hull, S.P_ink(7))
        c.drawPath(S.smooth([(-60, 830), (370, 866)], False), S.P_ink(18)); c.drawPath(S.smooth([(-60, 830), (370, 866)], False), S.P_ink(9, "#c8945e"))
        plank = S.poly([(150, 860), (330, 850), (560, 1250), (330, 1270)])
        S.cel_shape(c, plank, "#c89a62", "#80583a", light=(0, -1), amt=10, ink=6)
        for i in range(1, 6):
            t = i / 6
            a = (150 + (330 - 150) * t, 860 + (1270 - 860) * t); b = (330 + (560 - 330) * t, 850 + (1250 - 850) * t)
            c.drawLine(a[0] + 4, a[1], b[0] - 4, b[1], S.P_ink(4, "#8a6040"))
        # the quay stones under everything, below the caption band too
        q = S.poly([(-40, 1220), (1120, 1180), (1120, 1960), (-40, 1960)])
        S.grad_fill(c, q, (0, 1180), (0, 1920), ["#d8b8b0", "#a88a94"])
        for i in range(6):
            c.drawLine(-40, 1260 + i * 120, 1120, 1220 + i * 130, S.P_ink(4, "#8a6e78"))
        for i in range(9):
            c.drawLine(60 + i * 130, 1230, 40 + i * 170, 1960, S.P_ink(4, "#8a6e78"))
        c.drawPath(q, S.P_ink(6))
        for (x, y) in ((140, 1600), (900, 1700)):
            K.cel(c, X, K.oval(x, y, 120, 50), "#c89a62", "#80583a", amt=14)
            c.drawPath(K.oval(x, y - 6, 80, 30), K.stroke(K.C("#8a6040"), 6))
    return {
        "plate": _PLATES[30], "near": lambda: surf_draw(near),
        "yk": fig("b_yk_work", 770, 640, 1.4, pose="b_plan", expression="calm", yaw=-24, light=g),
        "yk_nod": fig("b_yk_work", 770, 640, 1.4, pose="b_plan_nod", expression="b_nod", yaw=-24, pitch=8, light=g),
        "builder": fig("b_builder_ab", 300, 640, 1.22, pose="hammer", expression="work", yaw=26, light=g),
        "builder_nod": fig("b_builder_ab", 300, 640, 1.22, pose="b_hammer_nod", expression="b_firm", yaw=26, pitch=8, light=g),
        "farmer": fig("b_farmer_ab", 300, 630, 1.2, pose="b_hoe_tip", expression="smile", yaw=26, light=g),
        "farmer_walk": fig("b_farmer_ab", 300, 630, 1.2, pose="calm", expression="smile", yaw=40, light=g),
    }


@shot(30, "ok_quay_dawn")
def shot_30(c, f, st, L):
    # the beats: worker builder_step -> builder_nod (3192), walks off right 3212-3236 (dx 0 -> 480);
    # farmer walks in from the left 3218-3236 (dx -480 -> 0), farmer_tip (3236); young_king plan_send_nod (3250)
    put(c, L["plate"]); put(c, L["near"])
    lf = st["lf"]
    dw = act(st, "worker", "builder_step")
    wdx = chan(st, "worker", "dx"); wdy = chan(st, "worker", "dy")
    if wdx < 470:
        w = L["builder_nod"] if (dw == "builder_nod" and wdx < 1) else L["builder"]
        put(c, w, dx=wdx, dy=wdy, sy=breath(lf), piv=(300, 1900))
    df = act(st, "farmer", "farmer_step"); fdx = chan(st, "farmer", "dx")
    if fdx > -470:
        if df == "farmer_tip":
            t = since(st, "farmer", df) or 0
            put(c, L["farmer"], dx=fdx, dy=chan(st, "farmer", "dy") - 6 * math.sin(math.pi * min(1, t / 8)), sy=breath(lf), piv=(300, 1900))
        else:
            put(c, L["farmer_walk"], dx=fdx, dy=chan(st, "farmer", "dy"), piv=(300, 1900))
    dy = act(st, "young_king", "plan_send_34L")
    put(c, L["yk_nod" if dy == "plan_send_nod" else "yk"], dy=chan(st, "young_king", "dy"), piv=(770, 1900))


# ================================================================================================ SHOT 31: high over the loaded boat
def cam_31(): return look_cam((1.05, 2.7, 9.0), (1.05, 0.0, 10.55), f=760, cy=900)   # lead gate: pushed in, the beam ~75 % of the width, faces 200-400 px   # close over the stern: the boat 700 px long in the middle third


@plate_fn(31)
def plate_31():
    pl = harb(cam_31(), "dawn", clouds=[], lighthouse=False, island=False, piles=False)   # the piles read as black tubes from above
    return plate_img(pl)


def layers_31():
    cam = cam_31(); SK = SKY["dawn"]
    g = sun_light(cam, SK, "#ffe0b0")
    bpos, byaw = (1.05, 0.0, 10.4), 3
    Wb = boat_W(bpos, byaw)
    bb, bf = boat_layers(cam, bpos, byaw, 5.6, 2.6)
    names = ["b_worker_ab", "b_mason_ab", "b_worker_ab", "b_farmer_ab", "b_builder_ab", "b_worker_ab", "b_crowd_e_ab", "b_worker_ab", "b_farmer_ab"]   # slate armbands (lead decision 4)
    # rows placed so no face sits in the caption band (y 1290-1440): the near row's heads start below it, the next row ends above it
    seats = [(-1.05, -.6), (-1.05, .6), (-.9 + 99, 0), (-.9 + 99, 0), (0.0, -.5), (0.0, .5), (.9, -.45), (.9, .45), (1.6, 0.0)]   # u+99 = empty seat
    # (the near row is gone: at this distance its faces were cut by the frame edges; the stern holds the cargo instead)
    L_, B_ = 5.6, 2.6
    us = np.linspace(-L_ / 2, L_ / 2, 28)
    half = lambda u: B_ / 2 * max(0.0, 1 - (abs(u) / (L_ / 2)) ** 2.2) ** .55       # the hull plan of sets_king.boat
    sheer = lambda u: .62 + .32 * (abs(u) / (L_ / 2)) ** 3 + (.18 if u > 0 else 0) * (u / (L_ / 2)) ** 4
    def inside_clip(lift):
        a = [cam.project(Wb(u, half(u), sheer(u)))[:2] for u in us]; b = [cam.project(Wb(u, -half(u), sheer(u)))[:2] for u in us]
        pin = S.poly(a + b[::-1])
        up = S.poly([(x, y - lift) for (x, y) in a + b[::-1]])
        return skia.Op(pin, up, skia.PathOp.kUnion_PathOp)
    def crew(c):
        # seated workers: heads and shoulders only, clipped to the hull (plus room for the heads above it), faces up at us
        light(*g)
        pts = []
        for i, ((u, v), nm) in enumerate(zip(seats, names)):
            P = Wb(u, v, 1.05); x, y, z = cam.project(P); s_ = HEAD_M * 1.3 * cam.f / z / 100
            pts.append((y, x, s_, nm, i))
        c.save(); c.clipPath(inside_clip(260), doAntiAlias=True)
        for y, x, s_, nm, i in sorted(pts):
            if seats[i][0] > 50: continue
            pose = ["b_wave_up", "plank", "basket", "hoe", "hammer", "cheer", "wave", "b_wave_up", "cheer"][i]
            K.draw(c, nm, x, y, s_, pose=pose, expression="cheer" if i % 2 == 0 else "b_cheer_up", yaw=[-14, 12, -8, 16, -12, 10, -16, 8, 0][i],
                   pitch=-18, look=(0, -1))
        c.restore()
        # the cargo in the stern: two wicker baskets of tools and a bundle of planks (below the caption band)
        X = K.Ctx(1.0)
        for (u, v, col) in ((-2.0, -.55, "#c8964e"), (-2.05, .5, "#b88440")):
            x, y, z = cam.project(Wb(u, v, .7)); r = HEAD_M * 1.1 * cam.f / z
            K.cel(c, X, K.oval(x, y, r * 1.1, r * .8), col, "#7a5228", amt=r * .25)
            c.drawPath(K.oval(x, y - r * .1, r * .85, r * .55), S.P_fill("#5a3a22"))
            for k in range(-3, 4):
                c.drawLine(x + k * r * .28, y - r * .62, x + k * r * .3, y + r * .7, S.P_ink(4, "#8a5a2a"))
            c.drawPath(K.oval(x, y, r * 1.1, r * .8), S.P_ink(7))
            for j, tc in enumerate(("#8a8f9a", "#a8784a", "#8a8f9a")):          # handles of tools poking out
                c.drawLine(x - r * .4 + j * r * .4, y - r * .2, x - r * .6 + j * r * .5, y - r * 1.0, S.P_ink(22))
                c.drawLine(x - r * .4 + j * r * .4, y - r * .2, x - r * .6 + j * r * .5, y - r * 1.0, S.P_ink(12, tc))
        for k in range(3):
            a_ = cam.project(Wb(-2.5, -.15 + k * .14, .75)); b_ = cam.project(Wb(-1.45, -.15 + k * .14, .8))
            c.drawLine(a_[0], a_[1], b_[0], b_[1], S.P_ink(44)); c.drawLine(a_[0], a_[1], b_[0], b_[1], S.P_ink(30, "#d8a868"))
        # a ladder laid along the gunwale, its far end over the bow
        a = cam.project(Wb(-1.4, 1.05, .95)); b = cam.project(Wb(2.4, .8, 1.0))
        for o in (-10, 10):
            c.drawLine(a[0] + o, a[1], b[0] + o, b[1], S.P_ink(12)); c.drawLine(a[0] + o, a[1], b[0] + o, b[1], S.P_ink(6, "#c89a62"))
        for k in range(1, 9):
            t = k / 9; x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t
            c.drawLine(x - 12, y, x + 12, y, S.P_ink(8)); c.drawLine(x - 9, y, x + 9, y, S.P_ink(4, "#c89a62"))
    def oars(c, pull=0):
        for u in (-1.2, .6):
            for sd in (-1, 1):
                a = cam.project(Wb(u, sd * 1.25, .8)); b = cam.project(Wb(u - .5 + 1.0 * pull, sd * 3.4, .05 + .2 * pull))
                c.drawLine(a[0], a[1], b[0], b[1], S.P_ink(12)); c.drawLine(a[0], a[1], b[0], b[1], S.P_ink(6, "#a8784a"))
                ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                c.drawPath(K.oval(b[0], b[1], 34, 13, ang), S.P_fill("#a8784a")); c.drawPath(K.oval(b[0], b[1], 34, 13, ang), S.P_ink(4))
    def rim(c):
        # from this high the outer hull is hidden: only the gunwale rim reads, drawn over the crew's laps
        a = [cam.project(Wb(u, half(u), sheer(u)))[:2] for u in us]; b = [cam.project(Wb(u, -half(u), sheer(u)))[:2] for u in us]
        for side in (a, b):
            pth = S.smooth(side, False)
            c.drawPath(pth, S.P_ink(30)); c.drawPath(pth, S.P_ink(16, "#c8945e")); c.drawPath(pth, S.P_ink(4, "#e8b878"))
    yx, yy, ys = 185, 330, .5                      # screen-placed on the quay at the top left (a standing figure from this high is a cheat anyway)
    return {"plate": _PLATES[31], "boat_b": bb, "boat_f": bf, "crew": lambda: surf_draw(crew), "oars": lambda: surf_draw(oars),
            "oars_pull": lambda: surf_draw(lambda c: oars(c, 1)), "rim": lambda: surf_draw(rim),
            "yk": fig("young_king", yx, yy, ys, pose="b_wave_up", expression="warm", yaw=24, pitch=-8, full=True, light=g)}


@shot(31, "ok_quay_dawn")
def shot_31(c, f, st, L):
    # the beats: boat loaded_workers / _pull on a 40 f blend sine (the oars), dy 0 -> -40 (pushing off);
    # young_king edge_wave / _b on a 36 f blend sine (the wave, eased through)
    lf = st["lf"]
    bdy = chan(st, "boat", "dy"); bdx = -.75 * bdy
    pull = act(st, "boat", "loaded_workers") == "loaded_workers_pull"
    wb = chan(st, "young_king", "blend", .5)
    put(c, L["plate"])                                              # (lead gate: the separate tiny king is dropped)
    put(c, L["oars_pull" if pull else "oars"], dx=bdx * .3 + bdx, dy=bdy)
    put(c, L["boat_b"], dx=bdx, dy=bdy)
    put(c, L["crew"], dx=bdx, dy=bdy - 4 * chan(st, "boat", "blend", .5))
    put(c, L["rim"], dx=bdx, dy=bdy)


# ================================================================================================ the balcony (32, 33): the palace high over the harbour
BALC_POS = (-20.0, 30.4, -10.0)
BOATS_LINE = [(24, 95), (38, 150), (52, 205), (68, 262), (84, 320)]


def balc_plate(cam):
    pl = harb(cam, "morning", clouds=[(170, 200, 300, 70, 51), (880, 150, 260, 60, 52), (640, 330, 200, 44, 53)], sun_r=60)
    def far(c):
        light(*sun_light(cam, pl.SK, "#fff0d0"))
        for (x, z) in BOATS_LINE:
            S.boat(c, cam, (x, 0, z), yaw=15, L=5.0, B=1.6, layer="all", lantern=False)
        a = cam.project((326, 30, 1250)); s_ = cam.scale_at((326, 30, 1250), 1.0)
        if a[2] > 0:
            S.smoke(c, a[0], a[1] - 4, max(14.0, s_ * 9), n=4, seed=2)          # the island's first thin smoke thread
    pl.overlay(far, depth=40)
    return pl


def cam_32(): return S.Cam(BALC_POS, yaw=15.5, pitch=0, f=900, cy=560)
def cam_33(): return S.Cam((BALC_POS[0], BALC_POS[1] + .4, BALC_POS[2] + 6), yaw=15.5, pitch=0, f=900, cy=880)


@plate_fn(32)
def plate_32(): return plate_img(balc_plate(cam_32()))


@plate_fn(33)
def plate_33(): return plate_img(balc_plate(cam_33()))


def balustrade(c, y_top, y_bot, x0=-40, x1=1120, n=11, col="#f0e2cc", sh="#b8a090", lw=6):
    rail = S.poly([(x0, y_top), (x1, y_top), (x1, y_top + 46), (x0, y_top + 46)])
    base = S.poly([(x0, y_bot - 40), (x1, y_bot - 40), (x1, y_bot), (x0, y_bot)])
    for i in range(n):
        x = x0 + 40 + (x1 - x0 - 80) * i / (n - 1)
        w = (x1 - x0) / n * .32
        b = S.smooth([(x - w * .6, y_top + 46), (x + w * .6, y_top + 46), (x + w * .9, y_top + (y_bot - y_top) * .35), (x + w * .5, y_top + (y_bot - y_top) * .6),
                      (x + w * .8, y_bot - 40), (x - w * .8, y_bot - 40), (x - w * .5, y_top + (y_bot - y_top) * .6), (x - w * .9, y_top + (y_bot - y_top) * .35)], k=.12)
        S.cel_shape(c, b, col, sh, light=(-.4, -.9), amt=w * .4, ink=lw)
    S.cel_shape(c, base, col, sh, light=(-.4, -.9), amt=10, ink=lw)
    S.cel_shape(c, rail, col, sh, light=(-.4, -.9), amt=14, ink=lw, gloss=.4)


def layers_32():
    g = (.3, -.9, "#fff0d0")
    def interior(c):
        # the hall's open balcony doors seen from the floor: the inner wall in shade, the door leaves, the threshold and the balcony
        op = S.poly([(190, 120), (890, 120), (890, 1000), (190, 1000)])
        outside = skia.Path(); outside.addRect(skia.Rect.MakeLTRB(190, 120, 890, 1000))
        # balcony floor through the doors, and its rail
        bf = S.poly([(190, 840), (890, 840), (890, 1000), (190, 1000)])
        S.grad_fill(c, bf, (0, 840), (0, 1000), ["#f2e4cc", "#d8c0a8"])
        for i in range(8):
            c.drawLine(190 + i * 100, 840, 120 + i * 120, 1000, S.P_ink(3, "#c0a890"))
        c.save(); c.clipPath(outside); balustrade(c, 730, 850, 150, 930, n=8, lw=5); c.restore()
        wall = S.poly([(-40, -40), (1120, -40), (1120, 1100), (-40, 1100)])
        wall = skia.Op(wall, op, skia.PathOp.kDifference_PathOp)
        S.grad_fill(c, wall, (0, 0), (1080, 1100), ["#a07a7a", "#7a5a6a"])
        c.drawPath(wall, S.P_ink(8))
        for sd in (-1, 1):                                         # the open door leaves, foreshortened against the reveal
            x0 = 190 if sd < 0 else 890
            leaf = S.poly([(x0, 120), (x0 + sd * 170, 40), (x0 + sd * 170, 1080), (x0, 1000)])
            S.cel_shape(c, leaf, "#9a6448", "#5e3628", light=(-sd * .8, -.5), amt=30, ink=7)
            for t in (.3, .7):
                c.drawLine(x0 + sd * 170 * t, 120 - 80 * t + 30, x0 + sd * 170 * t, 1000 + 80 * t - 30, S.P_ink(4, "#5a3428"))
        arch = S.poly([(160, 120), (920, 120), (920, 80), (160, 80)])
        S.cel_shape(c, arch, "#c8a890", "#8a6e6a", amt=8, ink=7)
        # the hall floor near the lens: polished tiles in perspective with the morning light from the doors on it
        fl = S.poly([(-40, 1000), (1120, 1000), (1120, 1960), (-40, 1960)])
        S.grad_fill(c, fl, (0, 1000), (0, 1920), ["#e8c8a8", "#a8706a"])
        for i in range(-6, 16):
            c.drawLine(540 + (i - 5) * 70, 1000, 540 + (i - 5) * 300, 1960, S.P_ink(3, "#9a6a62"))
        for k_ in range(6):
            y = 1000 + 960 * (k_ / 6) ** 1.6
            c.drawLine(-40, y, 1120, y, S.P_ink(3, "#9a6a62"))
        c.drawPath(S.poly([(190, 1000), (890, 1000), (1060, 1960), (20, 1960)]), S.P_fill("#fff0d0", 60))
        c.drawPath(fl, S.P_ink(6))
        X = K.Ctx(1.2)                                                 # party litter on the floor
        CB.goblet_at(c, 860, 1640, 1.3, 96, wine=False)
        for (x, y, col) in ((120, 1500, "#e85a8a"), (980, 1480, "#5aa0e8"), (700, 1830, "#f3c13c")):
            K.cel(c, X, K.smooth([(x - 40, y), (x, y - 24), (x + 50, y + 6), (x + 6, y + 30)], k=.2), col, amt=8)
    def sleepers(c):
        light(*g)
        # courtier 1: lying on his back across the floor, head toward the lens-left, a cup tipped on his chest
        c.save(); c.translate(330, 1110); c.rotate(-74); c.translate(-330, -1110)
        K.draw(c, "b_courtier2", 330, 1110, .98, pose="b_cup_chest", expression="b_snore", yaw=0)
        c.restore()
        # courtier 2: slumped against the right door post, a party hat over one eye
        c.save(); c.translate(790, 1040); c.rotate(16); c.translate(-790, -1040)
        K.draw(c, "b_courtier1", 790, 1040, 1.0, pose="b_hands_low", expression="b_asleep", yaw=-14)
        CB.party_hat(c, 760, 960, 1.0, rot=-38)
        c.restore()
    return {"plate": _PLATES[32], "interior": lambda: surf_draw(interior), "sleepers": lambda: surf_draw(sleepers)}


@shot(32, "ok_balcony_morning")
def shot_32(c, f, st, L):
    lf = st["lf"]
    put(c, L["plate"], dx=-.25 * lf)                                  # the boats drift: the far plate slides a hair
    put(c, L["interior"])
    sn = math.sin(2 * math.pi * lf / 44)
    put(c, L["sleepers"], sx=1 + .01 * sn, sy=1 + .01 * sn, piv=(540, 1150))


def layers_33():
    g = (.3, -.9, "#fff0d0")
    def arch(c):
        a = S.poly([(-40, -40), (1120, -40), (1120, 1960), (-40, 1960)])
        inner = S.smooth([(70, 1960), (70, 330), (180, 140), (540, 40), (900, 140), (1010, 330), (1010, 1960)], k=.14)
        a = skia.Op(a, inner, skia.PathOp.kDifference_PathOp)
        S.grad_fill(c, a, (0, 0), (0, 1920), ["#d8c4b0", "#a08a8a"])
        c.drawPath(a, S.P_ink(9))
        c.save(); c.clipPath(a, doAntiAlias=True)
        for i in range(9):                                         # the voussoirs of the arch
            t = i / 8; ang = math.pi * (1 - t)
            x0, y0 = 540 + 470 * math.cos(ang), 330 - 290 * math.sin(ang) * (1 if True else 1)
            c.drawLine(x0, y0, 540 + 600 * math.cos(ang), 330 - 400 * math.sin(ang), S.P_ink(5, "#8a7272"))
        c.restore()
    def rail(c):
        balustrade(c, 1000, 1300, -40, 1120, n=9, lw=7)
        fl = S.poly([(-40, 1300), (1120, 1300), (1120, 1960), (-40, 1960)])
        S.grad_fill(c, fl, (0, 1300), (0, 1920), ["#e8d8c4", "#b8a090"]); c.drawPath(fl, S.P_ink(6))
        for i in range(7):
            c.drawLine(-40 + i * 190, 1300, -200 + i * 240, 1960, S.P_ink(3, "#a89080"))
    def hat(c, info):
        x, y, r = info["head"]; CB.tall_hat(c, x, y, r / 100, yaw=-18)
    return {
        "plate": _PLATES[33], "arch": lambda: surf_draw(arch), "rail": lambda: surf_draw(rail),
        "c1": fig("b_courtier1", 240, 570, 1.15, pose="b_rail", expression="b_watch_c", yaw=18, light=g),
        "c2": fig("b_courtier2", 830, 570, 1.15, pose="b_rail", expression="b_watch_c", yaw=-16, light=g),
        "c1t": fig("b_courtier1", 240, 570, 1.15, pose="b_rail", expression="b_tilt", yaw=18, light=g),
        "c2t": fig("b_courtier2", 830, 570, 1.15, pose="b_rail", expression="b_tilt", yaw=-16, light=g),
        "adv": fig("b_adviser", 540, 660, 1.5, pose="b_rail", expression="b_watch_c", yaw=-18, light=g, after=hat),
        "adv_sq": fig("b_adviser", 540, 660, 1.5, pose="b_lean", expression="b_squint", yaw=-18, pitch=-6, light=g, after=hat),
    }


@shot(33, "ok_balcony_morning")
def shot_33(c, f, st, L):
    put(c, L["plate"]); lf = st["lf"]
    da = act(st, "adviser", "watch_34L"); dc = act(st, "courtiers", "watch")
    tc = since(st, "courtiers", "tilt_sync") if dc == "tilt_sync" else None
    tilt = 9 * ease_io((tc or 0) / 10) if tc is not None else 0
    put(c, L["c1t" if tc is not None else "c1"], rot=-tilt, sy=breath(lf), piv=(240, 1150))
    put(c, L["c2t" if tc is not None else "c2"], rot=-tilt, sy=breath(lf, 96, .006, 2), piv=(830, 1150))
    if da == "squint_lean":
        t = since(st, "adviser", da) or 0
        k = 1 + .04 * ease_out(t / 2) + .015 * math.exp(-t / 3) * math.sin(t)
        put(c, L["adv_sq"], sx=k, sy=k, dy=24 * ease_out(t / 2), piv=(540, 1250))
    else:
        put(c, L["adv"], sy=breath(lf), piv=(540, 1250))
    put(c, L["rail"]); put(c, L["arch"])


# ================================================================================================ SHOT 35: the boatman ties up (pearl)
def cam_35(): return S.Cam((3.6, .7, 8.6), yaw=-66, pitch=9, f=820)


@plate_fn(35)
def plate_35():
    pl = harb(cam_35(), "pearl", clouds=[(240, 260, 420, 80, 61), (860, 380, 340, 66, 62)], island=False)   # the island trace fails at this camera
    return plate_img(pl)


def layers_35():
    cam = cam_35(); g = (-.3, -.95, "#ffffff")
    pr = lambda P: cam.project(P)
    def people(c):
        light(*g)
        for (x, z, nm, ex, yw) in ((-2.2, 5.0, "crowd_b", "b_expect", 20), (-2.6, 6.4, "crowd_a", "b_expect", 10), (-2.0, 10.8, "crowd_c", "b_sorry", -15),
                                   (-2.5, 12.0, "crowd_d", "b_expect", -10)):
            hx, hy, s_ = at_world(cam, (x, 1.4, z), 1.2)
            K.draw(c, nm, hx, hy, s_, pose="calm", expression=ex, yaw=yw, full=True)
    def near(c):
        X = K.Ctx(1.6)
        # the iron ring in the quay wall the rope goes to
        c.drawPath(K.oval(80, 1000, 40, 40), K.stroke(K.INKC, 22)); c.drawPath(K.oval(80, 1000, 40, 40), K.stroke(K.C("#6a6a78"), 12))
        # the boat's near gunwale and bench, the oar laid along it, the hanky stack on the bench
        bench = S.poly([(520, 1150), (1120, 1120), (1120, 1220), (540, 1250)])
        S.cel_shape(c, bench, "#c8945e", "#80583a", amt=12, ink=6)
        hull = S.smooth([(-60, 1240), (600, 1210), (1120, 1180), (1120, 1960), (-60, 1960)], k=.05)
        S.grad_fill(c, hull, (0, 1200), (0, 1920), ["#8a5a3a", "#4a2a22"]); c.drawPath(hull, S.P_ink(7))
        for i in range(3):
            c.drawLine(-60, 1330 + i * 140, 1120, 1280 + i * 150, S.P_ink(4, "#3a2018"))
        c.drawPath(S.poly([(-60, 1240), (1120, 1180), (1120, 1210), (-60, 1270)]), S.P_fill("#e0a83a"))
        c.drawLine(-60, 1240, 1120, 1180, S.P_ink(16)); c.drawLine(-60, 1240, 1120, 1180, S.P_ink(7, "#c8945e"))
        oar = K.tube([(-40, 1200), (1100, 1080)], 26, skia.Paint.kButt_Cap)
        K.cel(c, X, oar, "#a8784a", "#6a4430", amt=8)
        K.draw_hanky(c, X, 880, 1110, 1.5, n=7)
    def water(c):
        water_lap(c, 1080, 1260, "#5a6a7e", "#e8eaf0", seed=5, n=6)
    bm = lambda pose: fig("boatman", 610, 690, 1.6, pose=pose, expression="b_weary", yaw=24, light=g)
    return {"plate": _PLATES[35], "people": lambda: surf_draw(people), "water": lambda: surf_draw(water),
            "bm1": bm("b_tie"), "bm2": bm("b_tie2"), "near": lambda: surf_draw(near)}


@shot(35, "ok_shore_pearl")
def shot_35(c, f, st, L):
    lf = st["lf"]
    put(c, L["plate"]); put(c, L["people"]); put(c, L["water"])
    pull = act(st, "boatman", "tie_rope_34R") == "tie_rope_pull"    # the beats: tie / pull on a 30 f blend sine
    put(c, L["bm2" if pull else "bm1"], sy=breath(lf), piv=(610, 1900))
    put(c, L["near"])


# ================================================================================================ crowds as kept sprites (36, 37, 40)
CROWD_NAMES = ["crowd_a", "crowd_b", "crowd_c", "crowd_d", "crowd_e", "worker", "farmer", "servant", "b_courtier1", "b_oldwoman", "builder", "mason"]
_SPR = {}
def sprite(key, fn, w, h):
    """a small figure image kept in memory for the process (drawn by fn(c) about its own centre w/2, h*.3)"""
    if key not in _SPR:
        sf = skia.Surface(int(w), int(h)); c = sf.getCanvas(); c.clear(0); fn(c); _SPR[key] = SL.to_raster(sf.makeImageSnapshot())
    return _SPR[key]


def crowd_people(cam, rows, seed, cheat, g, ex="b_expect"):
    """rows: [(x0, x1, z, n)] world rows on the quay top -> sorted far-to-near list of dicts with screen spot, scale, look"""
    rnd = np.random.default_rng(seed)
    out = []
    for (xa, xb, z, n) in rows:
        for i in range(n):
            x = xa + (xb - xa) * (i + rnd.uniform(.2, .8)) / n
            zz = z + rnd.uniform(-.25, .25)
            hx, hy, s_ = at_world(cam, (x, QUAY["top"], zz), cheat)
            out.append(dict(x=hx, y=hy, s=s_, d=cam.dist((x, 1.4, zz)), nm=CROWD_NAMES[int(rnd.integers(len(CROWD_NAMES)))],
                            yaw=float(rnd.uniform(-30, 30)), left=bool(rnd.uniform() < .35), ph=float(rnd.uniform(0, 6.28))))
    out.sort(key=lambda q: -q["d"])
    return out


def person_img(p, up, g, ex="b_expect", full=True):
    s_ = p["s"]; w, h = 560 * s_ + 40, (1000 if full else 1300) * s_ + 40
    # critic B-2: the hankies are big and white, held up READY beside the face (not waved), the faces expectant or smug
    pose = ("b_hanky_ready_l" if p["left"] else "b_hanky_ready") if up else "b_hanky_low"
    if up and ex == "b_expect":
        ex = "smug" if int(p["ph"] * 100) % 2 else "b_expect"
    exx = ex
    def d(c):
        light(*g); K.draw(c, p["nm"], w / 2, 300 * s_ + 20, s_, pose=pose, expression=exx, yaw=p["yaw"], full=full)
    img = sprite((p["nm"], round(s_, 4), up, p["yaw"], p["left"], ex, full, g), d, w, h)
    return img, (p["x"] - w / 2, p["y"] - 300 * s_ - 20)


# ================================================================================================ SHOT 36: the whole kingdom on the shore, hankies up
def cam_36(): return S.Cam((2.5, 10.0, 3.6), yaw=-90, pitch=-42, f=680, cy=800)   # high and close: the crowd fills y 480-1000 (first pass at x 15 left half the frame empty water)


@plate_fn(36)
def plate_36():
    cam = cam_36()
    land = [(14, (-600, -4, -300), (QUAY["x0"], 1.4, 600), "#a8b080")]
    pl = harb(cam, "pearl", clouds=[], boxes_extra=land, lighthouse=False, island=False)
    def town(c):
        # the shore road, the town and the palace on its hill at the top (true scale, far)
        hz = cam.project((-140, 0, 3.6)); s_ = cam.scale_at((-140, 0, 3.6), 1.0)
        k = .55
        hill = S.smooth([(-40, hz[1] + 30), (200, hz[1] - 120 * k), (520, hz[1] - 210 * k), (800, hz[1] - 130 * k), (1120, hz[1] - 40), (1120, hz[1] + 60), (-40, hz[1] + 60)], k=.14)
        S.cel_shape(c, hill, "#8aa870", "#5a7a58", light=(-.3, -.9), amt=30, ink=5)
        px, py = 520, hz[1] - 210 * k
        for (dx, h_, w_) in ((-110 * k, 150 * k, 34 * k), (110 * k, 150 * k, 34 * k), (0, 210 * k, 44 * k)):
            body = S.poly([(px + dx - w_, py + 20), (px + dx + w_, py + 20), (px + dx + w_, py - h_), (px + dx - w_, py - h_)])
            S.cel_shape(c, body, "#f4ead8", "#b8a8b8", amt=8, ink=4)
            cone = S.poly([(px + dx - w_ * 1.3, py - h_), (px + dx + w_ * 1.3, py - h_), (px + dx, py - h_ - w_ * 2.4)])
            S.cel_shape(c, cone, "#c42a3c", "#7a1430", amt=6, ink=4)
        hall_ = S.poly([(px - 100 * k, py + 20), (px + 100 * k, py + 20), (px + 100 * k, py - 80 * k), (px - 100 * k, py - 80 * k)])
        S.cel_shape(c, hall_, "#f4ead8", "#b8a8b8", amt=8, ink=4)
        for i in range(9):                                     # the town's roofs along the shore
            x = 40 + i * 120; y = hz[1] + 140 + (i % 3) * 30
            S.house(c, S.Cam((0, 0, 0)), 0, 0, 1, door=False, chimney=False) if False else None
            r = S.poly([(x - 50, y), (x + 50, y), (x + 50, y - 50), (x, y - 90), (x - 50, y - 50)])
            S.cel_shape(c, r, "#f2e6d0", "#b8a8a0", amt=6, ink=4)
            rf = S.poly([(x - 60, y - 46), (x, y - 96), (x + 60, y - 46)])
            c.drawPath(rf, S.P_fill(["#c8503a", "#d0703a", "#b8423a"][i % 3])); c.drawPath(rf, S.P_ink(4))
    pl.overlay(town, depth=200)
    def boat(c):
        S.boat(c, cam, (0.1, 0, 6.0), yaw=2, L=5.4, B=1.8, layer="all")
    pl.overlay(boat, depth=cam.dist((0.1, 0, 6.0)) - 3)
    return plate_img(pl)


ROWS36 = [(-13.2, -1.5, z, 9) for z in ()]  # (filled below)


def crowd36():
    cam = cam_36()
    rows = []
    for k_, xq in enumerate(np.linspace(-20.0, -1.9, 14)):
        rows.append(("x", xq, k_))
    out = []
    rnd = np.random.default_rng(36)
    for (_, xq, k_) in rows:
        n = 10
        for i in range(n):
            z = -5.0 + 18.0 * (i + rnd.uniform(.2, .8)) / n
            if xq > -3.4 and 5.0 < z < 9.0:                          # leave the steps and the path to the boat clear
                continue
            hx, hy, s_ = at_world(cam, (xq + rnd.uniform(-.2, .2), QUAY["top"], z), 1.7)
            out.append(dict(x=hx, y=hy, s=s_, d=cam.dist((xq, 1.4, z)), nm=CROWD_NAMES[int(rnd.integers(len(CROWD_NAMES)))],
                            yaw=float(rnd.uniform(-10, 35)), left=bool(rnd.uniform() < .35), ph=float(rnd.uniform(0, 6.28))))
    out.sort(key=lambda q: -q["d"])
    return out


def layers_36():
    return {"plate": _PLATES[36]}


@shot(36, "ok_shore_pearl")
def shot_36(c, f, st, L):
    put(c, L["plate"])
    g = (-.3, -.95, "#ffffff")
    ppl = _MEM.setdefault("crowd36", crowd36())
    up_ = chan(st, "crowd", "up")                                     # the beats' "up" channel 0 -> 1 (3860-3890): the ripple left to right
    lf = st["lf"]
    for p in ppl:
        up = up_ > .03 + .94 * max(0, min(1, p["x"] / W))
        img, (x, y) = person_img(p, up, g, "b_expect")
        bob = 2 * math.sin(lf / 9 + p["ph"]) if up else 0
        c.drawImage(img, x, y + bob, SAMP, None)


# ================================================================================================ SHOT 37: the old woman sobbing, the guards warm up
def cam_37(): return S.Cam((-6.0, 3.1, 0.0), yaw=24, pitch=3, f=820)


@plate_fn(37)
def plate_37():
    pl = harb(cam_37(), "pearl", clouds=[(200, 300, 380, 80, 71), (880, 230, 300, 66, 72)])
    return plate_img(pl)


def layers_37():
    g = (-.3, -.95, "#ffffff")
    def back(c):
        light(*g)
        rnd = np.random.default_rng(37)
        for i in range(9):
            x = 30 + i * 128 + rnd.uniform(-20, 20); y = 330 + (i % 2) * 40
            K.draw(c, CROWD_NAMES[i % len(CROWD_NAMES)], x, y, .5, pose="b_hanky_up" if i % 3 else "b_hanky_up_l", expression="b_expect",
                   yaw=float(rnd.uniform(-25, 25)))
    return {"plate": _PLATES[37], "back": lambda: surf_draw(back),
            "g1": fig("guard", 700, 560, 1.15, pose="b_stretch", expression="b_sorry", yaw=-20, light=g),
            "g1b": fig("guard", 700, 560, 1.15, pose="b_roll", expression="b_sorry", yaw=-20, light=g),
            "g2": fig("guard", 900, 580, 1.1, pose="b_roll", expression="b_sorry", yaw=-28, light=g),
            "g2b": fig("guard", 900, 580, 1.1, pose="b_stretch", expression="b_sorry", yaw=-28, light=g),
            "g1p": fig("guard", 700, 560, 1.15, pose="b_pull", expression="b_sorry_pull", yaw=-20, light=g),
            "g2p": fig("guard", 900, 580, 1.1, pose="b_pull", expression="b_sorry_pull", yaw=-28, light=g),
            "ow": fig("b_oldwoman", 320, 720, 1.5, pose="b_sob", expression="b_sob", yaw=24, light=g)}


@shot(37, "ok_shore_pearl")
def shot_37(c, f, st, L):
    lf = st["lf"]
    put(c, L["plate"]); put(c, L["back"], dy=2 * math.sin(lf / 8))
    d = act(st, "guards", "stretch")
    # the beats: stretch / stretch_b on a 36 f blend sine to 3935, then test_pull (3942, wind-up, overshoot, settle)
    bl = chan(st, "guards", "blend")
    if d == "test_pull":
        k = max(-.1, bl)
        put(c, L["g1p"], dx=-14 * k, piv=(700, 1900)); put(c, L["g2p"], dx=-14 * k, piv=(900, 1900))
    else:
        k = d == "stretch_b"
        put(c, L["g1b" if k else "g1"]); put(c, L["g2b" if k else "g2"])
    sob = chan(st, "old_woman", "dy") / 2.5                            # her shoulders heave on the beats' sob bob
    put(c, L["ow"], sy=1 + .012 * sob, dy=3 * sob, piv=(320, 1900))


# ================================================================================================ SHOT 40: he walks to the boat smiling; the hankies sink
def cam_40(): return S.Cam((-4.6, 2.0, 1.0), yaw=4, pitch=7, f=860)   # yaw 4: the crowd spans the frame behind him, the boat at the right edge


@plate_fn(40)
def plate_40():
    cam = cam_40()
    pl = harb(cam, "sunrise_c", clouds=[(180, 260, 380, 86, 81), (900, 170, 320, 72, 82), (720, 520, 220, 50, 83)], sun_r=96)
    def boat(c):
        S.boat(c, cam, (1.25, 0.0, 10.6), yaw=4, L=5.4, B=1.8, layer="all")
    pl.overlay(boat, depth=cam.dist((1.25, 0, 10.6)) - 2.5)
    return plate_img(pl)


def crowd40():
    cam = cam_40()
    rnd = np.random.default_rng(40)
    out = []
    # SIZE BY SPACE: the crowd right behind him, faces 60-100 px (shot list: 80-140), so the ripple reads
    for (xa, xb, z, n) in ((-9.5, -1.4, 12.5, 11), (-8.5, -1.4, 10.0, 9), (-7.4, -1.5, 8.0, 7)):
        for i in range(n):
            x = xa + (xb - xa) * (i + rnd.uniform(.2, .8)) / n
            hx, hy, s_ = at_world(cam, (x, QUAY["top"], z + rnd.uniform(-.3, .3)), 1.7)
            out.append(dict(x=hx, y=hy, s=s_, d=cam.dist((x, 1.4, z)), nm=CROWD_NAMES[int(rnd.integers(len(CROWD_NAMES)))],
                            yaw=float(rnd.uniform(-20, 20)), left=bool(rnd.uniform() < .35), ph=float(rnd.uniform(0, 6.28))))
    out.sort(key=lambda q: -q["d"])
    return out


def layers_40():
    cam = cam_40(); g = sun_light(cam, SKY["sunrise_c"], "#ffe0a0")
    g = (g[0] * .4, -1.0, g[2])
    def quay(c):
        q = S.poly([(-40, 1180), (1120, 1180), (1120, 1960), (-40, 1960)])
    gx = [(250, 700, 1.0), (850, 690, 1.0)]
    return {"plate": _PLATES[40],
            "g1": fig("guard", 125, 820, .54, pose="b_reach_hk", expression="b_sorry", yaw=26, mirror=True, light=g),
            "g2": fig("guard", 960, 810, .54, pose="b_reach_hk", expression="b_sorry", yaw=-26, light=g),
            "g1d": fig("guard", 125, 820, .54, pose="b_drop_hk", expression="b_confused", yaw=26, light=g),
            "g2d": fig("guard", 960, 810, .54, pose="b_drop_hk", expression="b_confused", yaw=-26, light=g),
            "yk_a": fig("young_king", 540, 640, 1.6, pose="b_walk_a", expression="b_easy", yaw=8, light=g),
            "yk_b": fig("young_king", 540, 640, 1.6, pose="b_walk_b", expression="b_easy", yaw=6, light=g)}


@shot(40, "ok_shore_sunrise")
def shot_40(c, f, st, L):
    lf = st["lf"]
    put(c, L["plate"])
    g = (0.1, -1.0, "#ffe0a0")
    ppl = _MEM.setdefault("crowd40", crowd40())
    dn = chan(st, "crowd", "down")                                    # the beats' "down" channel 0 -> 1 (4213-4253): a ripple left to right
    for p in ppl:
        up = dn < .05 + .9 * (p["x"] / W)
        img, (x, y) = person_img(p, up, g, "b_expect" if up else "b_confused")
        c.drawImage(img, x, y + (2 * math.sin(lf / 9 + p["ph"]) if up else 0), SAMP, None)
    dg = act(st, "guards", "reaching")
    gdy = chan(st, "guards", "dy")
    if dg == "hands_drop":
        put(c, L["g1d"], dy=gdy); put(c, L["g2d"], dy=gdy)
    else:
        put(c, L["g1"]); put(c, L["g2"])
    # the walk toward the lens: walk_smile_bundle / _b on the beats' 30 f blend sine, their step bob, "near" grows him
    k = act(st, "young_king", "walk_smile_bundle") == "walk_smile_bundle_b"
    nr = 1 + .08 * chan(st, "young_king", "near")
    put(c, L["yk_b" if k else "yk_a"], dy=chan(st, "young_king", "dy") * 3, sx=nr, sy=nr, piv=(540, 1900))


# ================================================================================================ SHOT 41: high over the boat leaving the quay (sunrise)
def cam_41(): return look_cam((8.4, 1.5, 12.0), (-4.0, 2.0, 10.0), f=820, cy=660)
# lead gate: from behind the boatman's shoulder in the boat, low over the water, looking back at the quay and its crowd
# (a rower faces the stern, so pulling away he faces the shore). His hooded face in profile, big, at the right.


@plate_fn(41)
def plate_41():
    cam = cam_41()
    land = [(14, (-600, -4, -300), (QUAY["x0"], 1.4, 600), "#c8b890")]
    pl = harb(cam, "sunrise", clouds=[(200, 160, 300, 60, 91), (820, 300, 260, 52, 92)], boxes_extra=land, island=False, piles=False)
    def crowd(c):
        light(-.6, -.7, "#ffe0b0")
        rnd = np.random.default_rng(41)
        ppl = []
        for i in range(60):
            x = rnd.uniform(-8.0, -1.6); z = rnd.uniform(2.0, 17.0)
            ppl.append((x, z))
        for (x, z) in sorted(ppl, key=lambda q: -cam.dist((q[0], 1.4, q[1]))):
            hx, hy, s_ = at_world(cam, (x, 1.4, z), 1.5)
            K.draw(c, CROWD_NAMES[int(rnd.integers(len(CROWD_NAMES)))], hx, hy, s_, pose="b_hanky_dn", expression="b_confused",
                   yaw=float(rnd.uniform(10, 50)), full=True)
    pl.overlay(crowd, depth=cam.dist((-4, 1.4, 9)) - 5)
    return plate_img(pl)


def layers_41():
    g = (-.6, -.7, "#ffe0b0")
    BX, BY, BS = 745, 520, 1.55
    def hands_of(pose):
        sf = skia.Surface(W, H); light(*g)
        return K.draw(sf.getCanvas(), "boatman", BX, BY, BS, pose=pose, expression="b_puzzled", yaw=-68)["hands"]
    def oar_shafts(pose):
        hs = hands_of(pose)
        def before(c):
            X = K.Ctx(1.5)
            for (hx, hy), end in zip(sorted(hs), ((-80, 1480), (230, 1560))):
                o = K.tube([(hx, hy), end], 30, skia.Paint.kButt_Cap)
                K.cel(c, X, o, "#a8784a", "#6a4430", amt=9)
        return before
    def near(c):
        # the boat around him: the stern thwart and the near gunwale low across the frame (below the caption band)
        X = K.Ctx(1.6)
        seat = S.poly([(-60, 1400), (1120, 1380), (1120, 1470), (-60, 1490)])
        S.cel_shape(c, seat, "#c8945e", "#80583a", light=(0, -1), amt=12, ink=6)
        _boat_near(c)
        for x in (90, 1010):                                    # the rowlocks
            K.cel(c, X, K.oval(x, 1478, 26, 14), "#8a8f9a", "#4a4e5a", amt=5)
    def ripples(c):
        for k in range(7):
            y = 820 + k * 70; x0 = 40 + (k * 157) % 700
            c.drawLine(x0, y, x0 + 120 + 20 * k, y, S.P_ink(4, "#fff0dc"))
    return {"plate": _PLATES[41], "ripples": lambda: surf_draw(ripples), "near": lambda: surf_draw(near),
            "bm_a": fig("boatman", BX, BY, BS, pose="b_row", expression="b_puzzled", yaw=-68, light=g, before=oar_shafts("b_row")),
            "bm_b": fig("boatman", BX, BY, BS, pose="b_low_hands", expression="b_puzzled", yaw=-62, light=g, before=oar_shafts("b_low_hands"))}


@shot(41, "ok_sea_sunrise")
def shot_41(c, f, st, L):
    lf = st["lf"]
    # the shore falls away as he rows (the beats' boat dy 0 -> -30 read as the plate shrinking toward the horizon)
    k = 1.05 - .05 * min(1, -chan(st, "boat", "dy") / 30)          # never below 1: no frame edge shows
    put(c, L["plate"], sx=k, sy=k, piv=(300, 700))
    put(c, L["ripples"], dx=-.8 * lf)
    pull = act(st, "boatman", "row_turn_head") == "row_turn_head_pull"   # the beats: rowing on a 44 f blend sine
    bl = chan(st, "boatman", "blend", .5)
    put(c, L["bm_b" if pull else "bm_a"], rot=-2.5 + 4 * bl, piv=(745, 1500))
    put(c, L["near"])


# ================================================================================================ SHOTS 42, 43: in the boat at sunrise
def cam_42(): return S.Cam((60.0, 1.6, 220.0), yaw=8, pitch=3, f=900, cy=900)
def cam_43(): return S.Cam((60.0, 1.0, 220.0), yaw=12, pitch=10, f=900, cy=1200)


@plate_fn(42)
def plate_42():
    pl = harb(cam_42(), "sunrise", clouds=[(220, 300, 400, 90, 101), (880, 180, 320, 74, 102), (600, 520, 240, 50, 103)], quay=False, lighthouse=False)
    return plate_img(pl)


@plate_fn(43)
def plate_43():
    pl = harb(cam_43(), "sunrise", clouds=[(260, 340, 460, 100, 111), (900, 520, 300, 70, 112)], quay=False, lighthouse=False)
    return plate_img(pl)


def boat_inside(c, y_gun=1040, oar=True, near_only=False, floor_only=False):
    """the boat's interior seen from the stern bench: the far gunwale, the bow seat, the floor, the near gunwale at the bottom"""
    X = K.Ctx(1.6)
    if near_only: return _boat_near(c)
    floor = S.poly([(-60, y_gun), (1120, y_gun), (1120, 1960), (-60, 1960)])
    S.grad_fill(c, floor, (0, y_gun), (0, 1920), ["#b88458", "#6a3e2a"])
    for i in range(6):
        c.drawLine(-60, y_gun + 60 + i * 150, 1120, y_gun + 40 + i * 160, S.P_ink(4, "#5a3422"))
    c.drawPath(floor, S.P_ink(6))
    if oar:
        o = K.tube([(-40, 1250), (1120, 1150)], 34, skia.Paint.kButt_Cap)
        K.cel(c, X, o, "#a8784a", "#6a4430", amt=10)
    if floor_only: return


def _boat_near(c):
    near = S.poly([(-60, 1500), (1120, 1470), (1120, 1960), (-60, 1960)])
    S.grad_fill(c, near, (0, 1470), (0, 1920), ["#8a5a3a", "#4a2a22"]); c.drawPath(near, S.P_ink(7))
    c.drawLine(-60, 1500, 1120, 1470, S.P_ink(20)); c.drawLine(-60, 1500, 1120, 1470, S.P_ink(9, "#c8945e"))
    c.drawPath(S.poly([(-60, 1520), (1120, 1490), (1120, 1516), (-60, 1546)]), S.P_fill("#e0a83a"))


def layers_42():
    g = (.24, -.96, "#ffe0a8")   # (.25, -.95) makes skia.Op fail in the cel rim on the boatman (a numeric quirk)
    def bow(c):
        X = K.Ctx(1.2)
        # the bow: two gunwales converging to the curled prow at the right, the bow seat under the young king
        gun = S.smooth([(560, 1030), (820, 900), (1010, 840), (1120, 820)], False)
        c.drawPath(gun, S.P_ink(30)); c.drawPath(gun, S.P_ink(16, "#c8945e"))
        hull = S.poly([(520, 1040), (820, 905), (1120, 830), (1120, 1100), (520, 1100)])
        S.grad_fill(c, hull, (0, 830), (0, 1100), ["#b88458", "#6a3e2a"]); c.drawPath(hull, S.P_ink(6))
        seat = S.poly([(560, 960), (1120, 890), (1120, 950), (580, 1020)])
        S.cel_shape(c, seat, "#c8945e", "#80583a", amt=10, ink=6)
    return {"plate": _PLATES[42], "bow": lambda: surf_draw(bow), "inside": lambda: surf_draw(lambda c: boat_inside(c, 1080, floor_only=True)),
            "near": lambda: surf_draw(lambda c: boat_inside(c, near_only=True)),
            "yk": fig("young_king", 770, 570, 1.15, pose="calm", expression="b_small_smile", yaw=-22, light=g),
            "bm": fig("boatman", 330, 680, 1.5, pose="b_low_hands", expression="b_puzzled", yaw=26, light=g),
            "bm_off": fig("boatman", 330, 680, 1.5, pose="b_offer_r", expression="b_puzzled", yaw=28, light=g)}


@shot(42, "ok_sea_sunrise")
def shot_42(c, f, st, L):
    lf = st["lf"]
    rock = 4 * math.sin(2 * math.pi * lf / 120)                          # the boat rocks on the swell
    put(c, L["plate"], dy=rock * .5)
    c.save(); c.translate(540, 1300); c.rotate(rock * .15); c.translate(-540, -1300)
    put(c, L["inside"]); put(c, L["bow"]); put(c, L["yk"], sy=breath(lf, 100, .006, 1), piv=(770, 1100))
    d = act(st, "boatman", "turned_puzzled")
    if d == "hanky_offer":
        t = since(st, "boatman", d) or 0
        put(c, L["bm_off"], dx=10 * math.exp(-t / 3) * math.sin(t * .8), sy=breath(lf), piv=(330, 1900))
    else:
        put(c, L["bm"], sy=breath(lf), piv=(330, 1900))
    put(c, L["near"])
    c.restore()


def layers_43():
    g = (.25, -.95, "#ffe0a8")
    def hands(c):
        light(*g)
        X = K.Ctx(1.6)
        for (a, b, r) in (((1180, 1000), (760, 1060), 50), ((1180, 1150), (780, 1150), 50)):
            K.cel(c, X, K.tube([a, b], 82), "#5d7087", amt=22)
            K.cel(c, X, K.tube([(b[0] + 40, b[1]), (b[0] + 70, b[1])], 96, skia.Paint.kButt_Cap), "#e6dcc4", amt=8)
            K.ball_hand(c, X, b[0] - 10, b[1], 46)
    def near(c):
        X = K.Ctx(1.6)
        g_ = S.poly([(-60, 1300), (1120, 1250), (1120, 1960), (-60, 1960)])
        S.grad_fill(c, g_, (0, 1250), (0, 1920), ["#8a5a3a", "#4a2a22"]); c.drawPath(g_, S.P_ink(7))
        c.drawLine(-60, 1300, 1120, 1250, S.P_ink(22)); c.drawLine(-60, 1300, 1120, 1250, S.P_ink(10, "#c8945e"))
        for i in range(3):
            c.drawLine(-60, 1420 + i * 150, 1120, 1370 + i * 160, S.P_ink(4, "#3a2018"))
    return {"plate": _PLATES[43], "hands": lambda: surf_draw(hands), "near": lambda: surf_draw(near),
            "bm_ask": fig("boatman", 540, 650, 1.9, pose="b_hold_hanky", expression="b_ask", yaw=22, pitch=-4, light=g),
            "bm_down": fig("boatman", 540, 650, 1.9, pose="b_hold_hanky", expression="b_look_down", yaw=18, pitch=8, light=g),
            "bm_up": fig("boatman", 540, 650, 1.9, pose="b_hold_hanky", expression="b_touched", yaw=20, pitch=-2, light=g)}


@shot(43, "ok_sea_sunrise")
def shot_43(c, f, st, L):
    lf = st["lf"]
    put(c, L["plate"])
    d = act(st, "boatman", "ask_34R")
    t = since(st, "boatman", "hanky_pushed_back") if d == "hanky_pushed_back" else None
    if t is None:
        put(c, L["bm_ask"], sy=breath(lf), piv=(540, 1900))
    else:
        put(c, L["bm_down" if t < 40 else "bm_up"], sy=breath(lf), piv=(540, 1900))
    dh = act(st, "yk_hands", "offscreen_right")                     # the beats: reach_in (4531) dx 320 -> 0 by 4543, fold_back (4543)
    if dh in ("reach_in", "fold_back"):
        hdx = chan(st, "yk_hands", "dx") * 520 / 320
        if dh == "fold_back":
            tf = since(st, "yk_hands", "fold_back") or 0
            hdx -= 16 * math.sin(math.pi * min(1, tf / 10))            # the small push that folds his hand shut
        put(c, L["hands"], dx=hdx)
    put(c, L["near"])


# ================================================================================================ the table of shots
SHOTS = {}
def _register():
    for sid in SHOTDEF:
        SHOTS[sid] = make_draw(sid)
    try:
        import stubs
        p = os.path.join(os.path.dirname(HERE), "shotlist_full.json")
        for s_ in json.load(open(p, encoding="utf-8"))["shots"]:
            if s_.get("batch") == "B" and s_["id"] != "end" and s_["id"] not in SHOTS:
                SHOTS[s_["id"]] = stubs.placeholder("B")
    except Exception:
        pass
_register()


def still(sid, f, out=None):
    import timeline as T
    tl = T.Timeline(); st = tl.state(f)
    assert str(st["id"]) == str(sid), (st["id"], sid)
    sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
    SHOTS[sid](c, f, st)
    out = out or os.path.join(SCR, "s%s_%d.png" % (sid, f))
    sf.makeImageSnapshot().save(out, skia.kPNG)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "build":
        ids = [int(a) for a in sys.argv[2:]] or list(SHOTDEF)
        for sid in ids:
            import time; t = time.time(); layers_for(sid); print("built", sid, "%.1fs" % (time.time() - t), flush=True)
    elif cmd == "still":
        print(still(int(sys.argv[2]), int(sys.argv[3])))
