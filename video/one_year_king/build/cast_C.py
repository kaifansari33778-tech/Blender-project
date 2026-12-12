"""cast_C.py - Artist C's cast additions and helpers for one_year_king (read-only use of A's cast_king / sets_king).

THE MODERN YOUNG MAN ("modern"): a Historically ball-head person in today's clothes - slate-blue hoodie (the young king's
cloak colour #5d7087), sleeves pushed up (forearms show), short dark hair with a tuft, jeans and white sneakers in full figure.
He is drawn with cast_king.draw() like everyone else: this module adds the CAST entry "modern", the outfit "hoodie" (a wrapper
around cast_king.draw_clothes: the hood bunched behind the neck, drawstrings, the kangaroo pocket) and extra poses "c_*" to
cast_king.POSES at import time. cast_king.py itself is never edited. A's shot 56 imports this module read-only:
    import cast_C; cast_king.draw(c, "modern", x, y, scale, pose="c_throne", expression="calm", full=True)

Helpers used by shots_C.py: kept plates on disk (cache_C/), sprites in memory, numpy <-> skia, the baked per-shot grade.
"""
import os, sys, math, hashlib, inspect, pickle
import numpy as np
import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_king as K
import sets_king as S

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_C"); os.makedirs(CACHE, exist_ok=True)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
INK = "#2a1d1f"

# ================================================================================================ the modern young man
SLATE = "#5d7087"
K.CAST["modern"] = dict(outfit="hoodie", build="slim", cloth=SLATE, sleeve=SLATE, rolled=True, hair="short", hair_col="#2a2430",
                        legs="#3e5070", shoes="#f4f0ea", belt=None, pose="c_calm", expression="calm",
                        label="THE MODERN YOUNG MAN (slate hoodie)")

_orig_clothes = K.draw_clothes

# ---- the slate-blue armband (lead decision 4): the island's workers, once sent, wear the young king's colour on the upper arm.
# Drawn by a wrapper round cast_king.draw_arm, only for the "*_band" cast names added here (A's own names are unchanged).
_orig_arm = K.draw_arm


def _arm_with_band(c, X, spec, sh, hand, bend, sleeve, w=50, bell=False, cuff=None, hold=None):
    el = _orig_arm(c, X, spec, sh, hand, bend, sleeve, w=w, bell=bell, cuff=cuff, hold=hold)
    if spec.get("armband") and el is not None:
        dx, dy = el[0] - sh[0], el[1] - sh[1]; d = math.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d
        m = (sh[0] + dx * .5, sh[1] + dy * .5)
        band = K.tube([(m[0] - ux * 15, m[1] - uy * 15), (m[0] + ux * 15, m[1] + uy * 15)], w * 1.16, skia.Paint.kButt_Cap)
        K.cel(c, X, band, SLATE, amt=6)
    return el


K.draw_arm = _arm_with_band
for _n in ("builder", "farmer", "worker", "mason"):
    K.CAST[_n + "_band"] = dict(K.CAST[_n], armband=True)


def _hoodie_clothes(c, X, spec, B, L, yaw, full, sit, layer):
    if spec.get("outfit") != "hoodie":
        return _orig_clothes(c, X, spec, B, L, yaw, full, sit, layer)
    sp = dict(spec); sp["outfit"] = "crowd"
    if layer == "body":
        body = _orig_clothes(c, X, sp, B, L, yaw, full, sit, layer)
        k = 1 - .1 * abs(math.sin(math.radians(yaw)))
        cx = math.sin(math.radians(yaw)) * B["sw"] * .42
        # the ribbed hem band (full figure) and the kangaroo pocket
        if full:
            hem = K.inter(body, K.rrect(-400, L - 46, 400, L + 20, 0))
            K.cel(c, X, hem, K.shade(spec["cloth"], .86, "#3c2c5a"), amt=6)
            pk = K.xform(K.smooth([(-62, 300), (62, 300), (84, 390), (70, 404), (-70, 404), (-84, 390)], k=.1), sx=k, tx=cx)
        else:
            pk = K.xform(K.smooth([(-70, 330), (70, 330), (94, 440), (78, 456), (-78, 456), (-94, 440)], k=.1), sx=k, tx=cx)
        K.cel(c, X, K.inter(body, pk), spec["cloth"], amt=14)
        return body
    # 'over': the hood bunched behind the neck (the head is drawn over its middle), two drawstrings with metal tips
    k = 1 - .1 * abs(math.sin(math.radians(yaw)))
    cx = math.sin(math.radians(yaw)) * B["sw"] * .42
    hood = K.xform(K.smooth([(-122, 104), (-128, 66), (-100, 34), (0, 22), (100, 34), (128, 66), (122, 104), (70, 126), (0, 132), (-70, 126)], k=.16),
                   sx=k, tx=-cx * .6)
    K.cel(c, X, hood, K.shade(spec["cloth"], .9, "#3c2c5a"), amt=22)
    inner = K.xform(K.smooth([(-88, 96), (-70, 58), (0, 46), (70, 58), (88, 96), (40, 112), (-40, 112)], k=.18), sx=k, tx=-cx * .6)
    c.drawPath(inner, K.fill(K.shade(spec["cloth"], .5)))
    for sd in (-1, 1):
        x0 = cx + sd * 24
        pts = [(x0, 104), (x0 + sd * 4, 160), (x0 + sd * 2, 206)]
        c.drawPath(K.smooth(pts, False), K.stroke(K.INKC, X.lw * .9 + 7))
        c.drawPath(K.smooth(pts, False), K.stroke("#eef0f4", 7))
        K.cel(c, X, K.rrect(x0 - 6 + sd * 2, 200, x0 + 6 + sd * 2, 222, 3), "#c8ccd4", amt=3)
    return None


K.draw_clothes = _hoodie_clothes

# extra poses (arms: (side, hand (x, y), bend, layer, prop, prop kwargs)); hands in head-local units, head radius 100
K.POSES.update({
    "c_calm":    dict(arms=[(-1, (-60, 380), 1, "front", None, {}), (1, (62, 384), -1, "front", None, {})]),
    "c_sill":    dict(arms=[(-1, (-150, 210), 1, "front", None, {}), (1, (150, 200), -1, "front", None, {})]),
    "c_rail":    dict(arms=[(-1, (-170, 330), 1, "front", None, {}), (1, (150, 330), -1, "front", None, {})]),
    "c_stand":   dict(arms=[(-1, (-140, 400), 1, "front", None, {}), (1, (128, 396), -1, "front", None, {})]),
    "c_spring":  dict(arms=[(-1, (-210, 250), -1, "back", None, {}), (1, (170, 300), 1, "front", None, {})], legs="walk"),
    "c_lean":    dict(arms=[(-1, (-112, 10), -1, "back", None, {}), (1, (112, 10), 1, "back", None, {})]),
    "c_press":   dict(arms=[(-1, (-110, 330), 1, "front", None, {}), (1, (112, 334), -1, "front", None, {})]),
    "c_carry":   dict(arms=[(-1, (-150, 40), 1, "back", "plank", {}), (1, (130, 400), -1, "front", None, {})], legs="walk"),
    "c_door":    dict(arms=[(-1, (-140, 400), 1, "front", None, {}), (1, (190, 250), -1, "front", None, {})]),
    "c_throne":  dict(arms=[(-1, (-190, 330), -1, "back", None, {}), (1, (190, 330), 1, "back", None, {})], legs="sit"),
    # the young king and the island people
    "c_greet":   dict(arms=[(1, (119, 281), -1, "front", None, {}), (-1, (-100, 330), 1, "front", None, {})]),
    "c_take":    dict(arms=[(-1, (-150, 329), 1, "front", None, {}), (1, (-121, 375), 1, "front", None, {})]),
    "c_gunwale": dict(arms=[(-1, (-150, 360), 1, "front", None, {}), (1, (140, 370), -1, "front", None, {})]),
    "c_wave_up": dict(arms=[(1, (210, -150), 1, "back", None, {}), (-1, (-130, 400), 1, "front", None, {})]),
    "c_both_up": dict(arms=[(-1, (-200, -140), -1, "back", None, {}), (1, (200, -140), 1, "back", None, {})]),
    "c_goblet":  dict(arms=[(-1, (-40, 300), 1, "front", "goblet", dict(tilt=-6, wine=False)), (1, (60, 330), -1, "front", None, {})]),
    "c_goblet_tip": dict(arms=[(-1, (-40, 280), 1, "front", "goblet", dict(tilt=170, wine=False)), (1, (60, 330), -1, "front", None, {})]),
    "c_hunch":   dict(arms=[(-1, (-30, 220), 1, "front", None, {}), (1, (34, 226), -1, "front", None, {})]),
    "c_oar":     dict(arms=[(1, (170, 260), -1, "front", None, {}), (-1, (-120, 270), 1, "front", None, {})]),
})


# ================================================================================================ helpers
def src_key(*objs):
    """a cache key from source text of functions/modules and plain values"""
    h = hashlib.sha1()
    for o in objs:
        try:
            h.update(inspect.getsource(o).encode())
        except Exception:
            h.update(repr(o).encode())
    return h.hexdigest()[:16]


_KIT_KEY = None


def kit_key():
    global _KIT_KEY
    if _KIT_KEY is None:
        h = hashlib.sha1()
        for n in ("sets_king.py", "jungle_king.py", "gallery_king.py", "lookdev_king2.py"):
            h.update(open(os.path.join(HERE, n), "rb").read())
        _KIT_KEY = h.hexdigest()[:10]
    return _KIT_KEY


def to_img(arr):
    """float rgb (H,W,3) 0..1 or uint8 rgb/rgba -> skia.Image"""
    a = arr
    if a.dtype != np.uint8:
        a = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    if a.shape[2] == 3:
        a = np.concatenate([a, np.full(a.shape[:2] + (1,), 255, np.uint8)], 2)
    return skia.Image.fromarray(np.ascontiguousarray(a), skia.ColorType.kRGBA_8888_ColorType)


def from_img(img):
    a = img.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    return a


_MEM = {}


def kept(name, key, build, kit=False):
    """a full-frame picture kept on disk (cache_C/<name>_<key>.png) and in memory. build() -> skia.Image or rgb array.
    kit=True folds the sets_king/cast_king source into the key (plates that use A's Island or sets)."""
    k = "%s_%s_%s" % (name, key, kit_key() if kit else "c")
    if k in _MEM:
        return _MEM[k]
    p = os.path.join(CACHE, k + ".png")
    if os.path.exists(p):
        a = cv2.imread(p, cv2.IMREAD_UNCHANGED)
        a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA) if a.shape[2] == 4 else cv2.cvtColor(a, cv2.COLOR_BGR2RGB)
        img = to_img(a)
    else:
        r = build()
        img = r if isinstance(r, skia.Image) else to_img(r)
        a = from_img(img)
        tmp = p + ".tmp.png"
        cv2.imwrite(tmp, cv2.cvtColor(a, cv2.COLOR_RGBA2BGRA)); os.replace(tmp, p)
    _MEM[k] = img
    return img


def surface_img(fn, w=W, h=H, clear=0):
    sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(clear); fn(c)
    return sf.makeImageSnapshot()


def plate_img(pl):
    return to_img(np.clip(pl.rgb, 0, 1))


_SPR = {}


def spr(name, scale, light, rim, **kw):
    """a cast sprite kept in memory: (img, ax, ay). light = (dx, dy) to the light, rim = hex or None"""
    key = (name, round(scale, 3), light, rim, tuple(sorted((k, repr(v)) for k, v in kw.items())))
    if key not in _SPR:
        K.set_light(light[0], light[1], rim)
        img, (ax, ay) = K.sprite(name, scale, **kw)
        _SPR[key] = (img, ax, ay)
        if len(_SPR) > 400:
            _SPR.pop(next(iter(_SPR)))
    return _SPR[key]


def put(c, sp, x, y, alpha=1.0):
    img, ax, ay = sp
    p = skia.Paint(AntiAlias=True)
    if alpha < 1: p.setAlphaf(alpha)
    c.drawImage(img, x - ax, y - ay, LIN, p)


# ---- the baked grade: one fixed colour matrix per shot (applied to the kept plate; figures keep pure white heads)
def grade_matrix(sat=1.0, gain=(1, 1, 1), lift=(0, 0, 0), contrast=1.0):
    lr, lg, lb = .2126, .7152, .0722
    s = sat
    M = np.array([[lr * (1 - s) + s, lg * (1 - s), lb * (1 - s)],
                  [lr * (1 - s), lg * (1 - s) + s, lb * (1 - s)],
                  [lr * (1 - s), lg * (1 - s), lb * (1 - s) + s]], np.float32)
    M = M * contrast
    off = (1 - contrast) * .5
    out = []
    for i in range(3):
        out += [float(M[i, 0] * gain[i]), float(M[i, 1] * gain[i]), float(M[i, 2] * gain[i]), 0.0, float((off + lift[i]) * gain[i])]
    out += [0, 0, 0, 1, 0]
    return out


GRADES = {   # the bake moods of the shot list, applied once to each kept plate
    "ok_sea_dusk":       grade_matrix(1.06, (1.03, .98, 1.0), (.0, .0, .02), 1.04),
    "ok_jungle_gloom":   grade_matrix(1.0, (.98, 1.0, 1.04), (.01, .01, .03), 1.04),
    "ok_beach_moon":     grade_matrix(.96, (.96, 1.0, 1.06), (.02, .02, .05), 1.02),
    "ok_sea_sunrise":    grade_matrix(1.06, (1.04, 1.0, .97), (.01, .0, .0), 1.03),
    "ok_island_sunrise": grade_matrix(1.08, (1.04, 1.01, .96), (.01, .0, .0), 1.03),
    "ok_gallery_marble": grade_matrix(1.0, (1.02, 1.0, .98), (.01, .01, .01), 1.0),
    "ok_modern_morning": grade_matrix(1.02, (1.02, 1.0, .99), (.01, .01, .02), 1.0),
    "ok_modern_dusk":    grade_matrix(1.06, (1.05, .98, 1.0), (.01, .0, .02), 1.03),
    "ok_hall_gold":      grade_matrix(1.06, (1.05, 1.0, .94), (.01, .0, .0), 1.03),
    "ok_island_last":    grade_matrix(1.1, (1.06, 1.01, .94), (.02, .01, .0), 1.03),
}


def bake(img, mood):
    m = GRADES.get(mood)
    if not m:
        return img
    def f(c):
        c.drawImage(img, 0, 0, LIN, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m)))
    return surface_img(f, img.width(), img.height())


# ---- small drawing helpers in the house look
def C(h, a=255): return K.C(h, a)
def P_fill(col, a=255): return skia.Paint(AntiAlias=True, Color=C(col, a))
def P_ink(w, col=INK, a=255):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=C(col, a),
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def inked(c, path, col, sh=None, light=(-.6, -.8), amt=12, ink=5.0, grad=None, gloss=0.0, rim=None):
    """a set shape in the house look: fill (or a soft vertical gradient grad=(top, bottom)), ONE hard crescent shadow away from
    the light, an optional hard rim on the lit edge, and an even warm ink line"""
    if grad:
        b = path.getBounds()
        c.drawPath(path, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
            [(b.centerX(), b.top()), (b.centerX(), b.bottom())], [C(grad[0]), C(grad[1])])))
    else:
        c.drawPath(path, P_fill(col))
    if amt:
        q = skia.Path(path); q.offset(light[0] * amt, light[1] * amt)
        d = skia.Op(path, q, skia.PathOp.kDifference_PathOp)
        if d: c.drawPath(d, P_fill(sh or K.shade(col, .72)))
    if rim:
        q = skia.Path(path); q.offset(-light[0] * amt * .45, -light[1] * amt * .45)
        d = skia.Op(path, q, skia.PathOp.kDifference_PathOp)
        if d: c.drawPath(d, P_fill(rim))
    if ink: c.drawPath(path, P_ink(ink))


def poly(pts, closed=True): return K.poly(pts, closed)
def smooth(pts, closed=True, k=1 / 6): return K.smooth(pts, closed, k)
def oval(cx, cy, rx, ry, rot=0): return K.oval(cx, cy, rx, ry, rot)


def vgrad(c, rect, cols, pos=None):
    x0, y0, x1, y1 = rect
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, y0), (0, y1)], [C(x) for x in cols], pos)))


def radial(c, x, y, r, cols, pos=None, rect=None):
    rr = rect or (x - r, y - r, x + r, y + r)
    c.drawRect(skia.Rect.MakeLTRB(*rr), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [C(q[0], q[1]) for q in cols], pos)))


def contact(c, x, y, rx, ry, a=90, col="#2a1d3a"):
    """a soft contact shadow under a figure (on the ground, never over a figure)"""
    c.save(); c.translate(x, y); c.scale(1, ry / rx)
    c.drawCircle(0, 0, rx, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), rx, [C(col, a), C(col, 0)], [0.3, 1.0])))
    c.restore()


def breath(lf, amp=2.0, period=96.0, ph=0.0):
    return amp * math.sin(2 * math.pi * lf / period + ph)


def blink_frames(lf, starts, n=3):
    return any(s <= lf < s + n for s in starts)


# the young king's proud look on "I BUILT a new one" (46): open dot eyes, brows lifted, a broad smile
K.EXPRESSIONS["c_proud"] = dict(eyes="dot", brows="up", mouth="grin", mood=1)
K.POSES.update({
    "c_greet51": dict(arms=[(1, (119, 200), -1, "front", None, {}), (-1, (-100, 300), 1, "front", None, {})]),
    "c_take51":  dict(arms=[(-1, (-96, 214), 1, "front", None, {}), (1, (-120, 262), 1, "front", None, {})]),
})
K.POSES.update({
    "c_goblet13":     dict(arms=[(-1, (-40, 175), 1, "front", "goblet", dict(tilt=-6, wine=False)), (1, (70, 215), -1, "front", None, {})]),
    "c_goblet_tip13": dict(arms=[(-1, (-40, 160), 1, "front", "goblet", dict(tilt=170, wine=False)), (1, (70, 215), -1, "front", None, {})]),
})
K.POSES["c_greet51"] = dict(arms=[(1, (119, 200), -1, "front", None, {}), (-1, (-130, 400), 1, "front", None, {})])
