"""shots_A.py - Artist A: one_year_king shots 1-10, 16, 20-22, 26, 29, 34, 38, 39 and 56. SHOTS = {shot id: draw(c, f, st)}.

Places:
  bakery (1, 2)           bakery_king.py, painted in screen space
  gallery (3, 4)          gallery_king.wall_strip (the flat wall, panned by the camera's pan_x) + rope_strip in front (parallax)
  the throne hall         throne_king.py plates, ray-cast ONCE per camera by `python3 build/shots_A.py prep` into cache_A/plate_<cam>.png:
                            R    the LOCKED camera (7, 10, 16, 20, 22, 26, 29, 34, 38, 56) - never moves
                            C5   low close at the glass (5, 39)      C6  low at the dais foot (6)
                            C9   high over the throne (9)            C21 close on the throne (8, 21)
Grades are baked (grade.SHOT_ONEYEAR = None): every kept plate is drawn once through the shot's plate matrix, every figure sprite
through the shot's figure matrix (heads stay white enough to read at night). 34 (time-lapse) is the one shot graded per frame.
Drawings come from ../beats_full.json shots[id].drawings (the "cast" dict per drawing id); drawing -> drawing_b at `blend` is the eased
in-between from cast_king.lerp_params (hands, yaw, pitch, look lerp; the expression switches at 0.5; past 0..1 = wind-up / settle).
"""
import os, sys, json, math, types
from collections import OrderedDict
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import numpy as np
import cv2
import skia
import scenelib as SL
import cast_king as K
import sets_king as S
import throne_king as TK
import gallery_king as G
import bakery_king as BK

W, H = 1080, 1920
LIN = SL.LIN
ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, "cache_A")
os.makedirs(CACHE, exist_ok=True)

# ============================================================================================ the beats' drawing table
def _load_drawings():
    p = os.path.join(ROOT, "beats_full.json")
    try:
        b = json.load(open(p, encoding="utf-8"))
        return {str(k): v.get("drawings", {}) for k, v in b["shots"].items()}
    except Exception:
        return {}
DRAWINGS = _load_drawings()


def dspec(sid, aid, did):
    """the cast dict of a drawing id ("cast" renamed "name"), or None for a prop / set drawing"""
    d = DRAWINGS.get(str(sid), {}).get(aid, {}).get(did)
    if not d or not d.get("cast"):
        return None
    q = dict(d["cast"]); q["name"] = q.pop("cast")
    return q


def actor(st, aid):
    return (st.get("actors") or {}).get(aid) or {}


def params(st, aid, remap=None, **over):
    """draw() kwargs for actor aid at this frame: the eased in-between of drawing -> drawing_b, the blink, then `over` on top.
    remap(spec) -> spec is applied to both drawings first (e.g. seat a standing pose on the throne)."""
    sid = st.get("id"); a = actor(st, aid)
    A = dspec(sid, aid, a.get("drawing")); B = dspec(sid, aid, a.get("drawing_b")) or A
    if A is None:
        return None
    if remap:
        A = remap(dict(A)); B = remap(dict(B))
    t = float(a.get("blend") or 0.0)
    t = round(t * 32) / 32.0                 # in-betweens kept on a 1/32 grid: a loop re-uses its drawings (1-2 px steps at most)
    p = K.lerp_params(A, B, t) if (B is not A and t) else dict(A)
    if a.get("blink"):
        p["blink"] = 1.0
    if a.get("lids") is not None:
        p["lids"] = max(float(p.get("lids") or 0.0), float(a["lids"]))
    p.update(over)
    return p


def drawing(st, aid):
    a = actor(st, aid)
    t = float(a.get("blend") or 0.0)
    return a.get("drawing_b") if (t >= .5 and a.get("drawing_b")) else a.get("drawing")


def settle(st, aid, px=110.0):
    """the wind-up / settle of an eased swap as a small position offset (blend past 0..1)"""
    t = float(actor(st, aid).get("blend") or 0.0)
    return (t - 1.0) * px if t > 1 else (t * px if t < 0 else 0.0)


def ch(st, aid, key, d=0.0):
    v = actor(st, aid).get(key)
    return d if v is None else float(v)


# ============================================================================================ grades (baked)
def grade_matrix(sat=1.0, gain=(1, 1, 1), lift=(0, 0, 0), contrast=1.0):
    lr, lg, lb = .2126, .7152, .0722
    s = sat
    M = np.array([[lr * (1 - s) + s, lg * (1 - s), lb * (1 - s)], [lr * (1 - s), lg * (1 - s) + s, lb * (1 - s)],
                  [lr * (1 - s), lg * (1 - s), lb * (1 - s) + s]], np.float32) * contrast
    off = (1 - contrast) * .5
    out = []
    for i in range(3):
        out += [float(M[i, 0] * gain[i]), float(M[i, 1] * gain[i]), float(M[i, 2] * gain[i]), 0.0, float((off + lift[i]) * gain[i])]
    return out + [0, 0, 0, 1, 0]


PLATE_M = {
    "gold":   grade_matrix(1.06, (1.05, 1.0, .94), (.01, .0, .0), 1.03),
    "night":  grade_matrix(.55, (.40, .46, .80), (.02, .02, .07), 1.06),
    "dawn":   grade_matrix(.78, (.88, .80, .92), (.06, .04, .08), 1.0),
    "shaft":  grade_matrix(.45, (.46, .44, .56), (.02, .02, .04), 1.08),
    "bakery": grade_matrix(1.06, (1.04, 1.0, .93), (.01, .0, .0), 1.03),
    "gallery": grade_matrix(1.02, (1.02, 1.0, .97), (.01, .01, .01), 1.0),
}
FIG_M = {
    "gold":   grade_matrix(1.04, (1.03, 1.0, .96)),
    "night":  grade_matrix(.82, (.80, .83, 1.0), (.0, .0, .03)),
    "dawn":   grade_matrix(.92, (1.0, .94, .98), (.03, .02, .04)),
    "shaft":  grade_matrix(.95, (1.0, .95, .88), (.0, .0, .0), 1.04),
    "bakery": grade_matrix(1.04, (1.04, 1.0, .94)),
    "gallery": grade_matrix(1.0, (1.02, 1.0, .98)),
}
RIM = {"gold": "#ffe2b0", "night": "#b8c4ff", "dawn": "#ffd0c8", "shaft": "#ffe2b0", "bakery": "#ffd890", "gallery": None}


def mix_m(a, b, t):
    return [x + (y - x) * t for x, y in zip(a, b)]


def cf(m):
    return skia.ColorFilters.Matrix(m)


def paint_m(m, alpha=1.0):
    p = skia.Paint(AntiAlias=True, ColorFilter=cf(m))
    if alpha < 1:
        p.setAlphaf(max(0.0, alpha))
    return p


# ============================================================================================ figures: kept sprites
_SPR = OrderedDict()


def sprite(name, s, light, mood, **kw):
    """the figure drawn once at cast scale s, through the mood's figure matrix: (img, ax, ay, hands rel. to the head)"""
    key = repr((name, round(s, 4), light, mood, sorted((k, repr(v)) for k, v in kw.items())))
    if key in _SPR:
        _SPR.move_to_end(key); return _SPR[key]
    full = kw.get("full", False)
    w = int(1300 * s) + 80; h = int((560 + (720 if full else 1250)) * s) + 80
    ax, ay = w / 2, 560 * s + 40
    sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(0)
    K.set_light(light[0], light[1], RIM.get(mood) if mood in RIM else None)
    m = FIG_M.get(mood)
    if m:
        c.saveLayer(None, paint_m(m))
    meta = K.draw(c, name, ax, ay, s, **kw)
    if m:
        c.restore()
    img, (l, t) = SL.trim(sf.makeImageSnapshot())
    hands = [(hx - ax, hy - ay) for hx, hy in (meta or {}).get("hands", [])]
    out = (img, ax - l, ay - t, hands)
    _SPR[key] = out
    if len(_SPR) > 90:
        _SPR.popitem(last=False)
    return out


def put(c, sp, x, y, alpha=1.0, rot=0.0, flt=None):
    img, ax, ay, _ = sp
    if img is None:
        return
    p = skia.Paint(AntiAlias=True)
    if alpha < 1:
        p.setAlphaf(max(0.0, alpha))
    if flt is not None:
        p.setColorFilter(cf(flt))
    if rot:
        c.save(); c.translate(x, y); c.rotate(rot); c.drawImage(img, -ax, -ay, LIN, p); c.restore()
    else:
        c.drawImage(img, x - ax, y - ay, LIN, p)


def fig(c, x, y, s, mood, p, light=(-.3, -1.0), alpha=1.0, rot=0.0, flt=None):
    """draw the figure of params p (from params()) with its head at (x, y)"""
    if not p:
        return None
    q = dict(p); name = q.pop("name")
    sp = sprite(name, s, light, mood, **q)
    put(c, sp, x, y, alpha, rot, flt)
    return sp


def contact(c, x, y, s, w=130, a=80):
    c.drawOval(skia.Rect.MakeLTRB(x - w * s, y - 12 * s, x + w * s, y + 30 * s), S.P_fill("#3a2030", a))


# ============================================================================================ the hall: cameras, plates, bases
CAMS = {
    "R":   dict(TK.CAM),
    "C5":  dict(pos=(2.55, 2.75, 37.3), yaw=-2, pitch=0.0, f=1150, cy=900),
    "C6":  dict(pos=(0.1, 1.5, 34.0), yaw=0, pitch=0.0, f=1000, cy=1150),
    "C9":  dict(pos=(-1.6, 7.2, 34.0), yaw=8, pitch=-24.0, f=1050, cy=960),
    "C21": dict(pos=(-0.25, 3.0, 37.2), yaw=4, pitch=0.0, f=1150, cy=860),
}


def cam(k):
    d = CAMS[k]
    return S.Cam(d["pos"], yaw=d["yaw"], pitch=d["pitch"], f=d["f"], cy=d["cy"])


def view(k):
    return types.SimpleNamespace(cam=cam(k))


def plate_path(k): return os.path.join(CACHE, "plate_%s_v1.png" % k)


def build_plate(k):
    """ray-cast the hall from camera k (about 25 s) with the banners and the throne's back; kept as a PNG"""
    saved = TK.CAM
    TK.CAM = CAMS[k]
    try:
        pl = TK.throne_plate(ss=2); pl.cam = TK.cam()
        TK.banners(pl); TK.throne_back(pl)
    finally:
        TK.CAM = saved
    img = (np.clip(pl.rgb, 0, 1) * 255).astype(np.uint8)
    tmp = plate_path(k) + ".%d.tmp.png" % os.getpid()
    cv2.imwrite(tmp, img[..., ::-1]); os.replace(tmp, plate_path(k))


_RGB = {}


def plate_rgb(k):
    if k not in _RGB:
        if not os.path.exists(plate_path(k)):
            build_plate(k)
        _RGB[k] = cv2.imread(plate_path(k))[..., ::-1].copy()
    return _RGB[k]


def np_img(rgb):
    a = np.concatenate([rgb, np.full(rgb.shape[:2] + (1,), 255, np.uint8)], 2)
    return SL.to_raster(skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType))


def surf(fn, w=W, h=H):
    sf = skia.Surface(w, h); c = sf.getCanvas(); c.clear(0); fn(c)
    return SL.to_raster(sf.makeImageSnapshot())


class _Cap:
    def __init__(s, cm): s.cam = cm; s.fns = []
    def overlay(s, fn, depth=None, bias=0.0): s.fns.append(fn)


_KEPT = {}


def kept(key, build):
    if key not in _KEPT:
        _KEPT[key] = build()
    return _KEPT[key]


def throne_front_img(k, mood):
    def b():
        cp = _Cap(cam(k)); TK.throne_front(cp)
        def d(c):
            c.saveLayer(None, paint_m(PLATE_M[mood]))
            for fn in cp.fns: fn(c)
            c.restore()
        return surf(d)
    return kept(("front", k, mood), b)


def candles(c, cm, mood):
    """night: a tall iron candle stand left of the dais, warm flames and a hard warm pool of light (set light)"""
    for (X, Z) in ((-2.75, 40.7),):
        b = cm.project((X, .9, Z)); t = cm.project((X, 4.2, Z)); s_ = cm.scale_at((X, 2, Z), 1.0)
        for r, a in ((2.6, 40), (1.7, 52), (1.0, 70)):
            c.drawCircle(t[0], t[1], r * s_, S.P_fill("#ffb860", a))
        c.drawLine(b[0], b[1], t[0], t[1] + .2 * s_, S.P_ink(max(5, .12 * s_)))
        c.drawLine(b[0], b[1], t[0], t[1] + .2 * s_, S.P_ink(max(2.5, .06 * s_), "#6a5a5a"))
        foot = S.poly([(b[0] - .45 * s_, b[1]), (b[0] + .45 * s_, b[1]), (b[0], b[1] - .5 * s_)])
        S.cel_shape(c, foot, "#4a4048", "#2a2228", amt=4, ink=3)
        arm = S.poly([(t[0] - .7 * s_, t[1] + .25 * s_), (t[0] + .7 * s_, t[1] + .25 * s_), (t[0] + .7 * s_, t[1] + .34 * s_), (t[0] - .7 * s_, t[1] + .34 * s_)])
        S.cel_shape(c, arm, "#4a4048", "#2a2228", amt=2, ink=3)
        for dx in (-.6, 0, .6):
            x = t[0] + dx * s_; y = t[1] + .25 * s_
            cnd = skia.Path(); cnd.addRect(skia.Rect.MakeXYWH(x - .08 * s_, y - .5 * s_, .16 * s_, .5 * s_))
            S.cel_shape(c, cnd, "#f6efe0", "#c8b8a0", amt=2, ink=2.5)
            fl = S.smooth([(x, y - .9 * s_), (x + .1 * s_, y - .62 * s_), (x, y - .52 * s_), (x - .1 * s_, y - .62 * s_)], k=.2)
            c.drawPath(fl, S.P_fill("#ffd25a")); c.drawPath(fl, S.P_ink(2))


def shaft_poly(cm, target, half=1.3):
    """one shaft of light from the rose window down to the floor at `target` (world x, z), in screen px"""
    rx, ry, rr = TK.T["rose"]
    a = cm.project((rx - rr * .8, ry, 51.9)); b = cm.project((rx + rr * .8, ry, 51.9))
    X, Z = target
    p = cm.project((X - half, .9, Z)); q = cm.project((X + half, .9, Z))
    return [a[:2], b[:2], (q[0], q[1] + 60), (p[0], p[1] + 60)]


def draw_shaft(c, pts, alpha=1.0, dust_t=None, seed=5):
    path = S.poly(pts)
    c.drawPath(path, S.P_fill("#ffd8a0", int(70 * alpha)))
    inner = [(pts[0][0] * .7 + pts[1][0] * .3, pts[0][1]), (pts[0][0] * .3 + pts[1][0] * .7, pts[1][1]),
             (pts[3][0] * .25 + pts[2][0] * .75, pts[2][1]), (pts[3][0] * .75 + pts[2][0] * .25, pts[3][1])]
    c.drawPath(S.poly(inner), S.P_fill("#ffe8c0", int(46 * alpha)))
    if dust_t is not None:
        rnd = np.random.default_rng(seed)
        c.save(); c.clipPath(path, doAntiAlias=True)
        x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
        for i in range(36):
            u, v, sp = rnd.uniform(0, 1), rnd.uniform(0, 1), rnd.uniform(.0006, .0016)
            vv = (v + dust_t * sp) % 1
            c.drawCircle(x0 + (x1 - x0) * u + 8 * math.sin(dust_t * .03 + i), y0 + (y1 - y0) * vv, 2.2 + i % 3, S.P_fill("#fff4dc", int(170 * alpha)))
        c.restore()


# ---- the island seen through the right back window (34)
def island_insert(state):
    """the island in the window, full frame (transparent outside the window's bounding box), painted flat"""
    cm = cam("R")
    xs = [cm.project((x, y, 52.0)) for x in (4.1 - 1.4, 4.1 + 1.4) for y in (1.2, 11.6)]
    x0, x1 = min(p[0] for p in xs), max(p[0] for p in xs); y0, y1 = min(p[1] for p in xs), max(p[1] for p in xs)
    def d(c):
        r = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        hy = y0 + (y1 - y0) * .5
        S.grad_fill(c, S.poly([(x0, y0), (x1, y0), (x1, hy), (x0, hy)]), (0, y0), (0, hy), ["#ffcfa0", "#ffe8c0"])
        S.grad_fill(c, S.poly([(x0, hy), (x1, hy), (x1, y1), (x0, y1)]), (0, hy), (0, y1), ["#6a8ac0", "#4a64a0"])
        w = x1 - x0; cx = (x0 + x1) / 2
        isl = S.smooth([(cx - w * .46, hy + 6), (cx - w * .34, hy - 30), (cx - w * .12, hy - 58), (cx + w * .06, hy - 70), (cx + w * .26, hy - 44),
                        (cx + w * .44, hy + 6)], k=.16)
        S.cel_shape(c, isl, "#5a9a4a" if state != "wild" else "#3e7a3e", "#2f6a3a", light=(-.6, -.8), amt=8, ink=3)
        c.drawPath(S.poly([(cx - w * .46, hy + 6), (cx + w * .44, hy + 6), (cx + w * .4, hy + 12), (cx - w * .42, hy + 12)]), S.P_fill("#f0d8a0"))
        if state == "wild":
            for i in range(7):
                bx = cx - w * .3 + i * w * .09; by = hy - 40 - 16 * math.sin(i * 1.3)
                c.drawCircle(bx, by, 14, S.P_fill("#2f6a3a")); c.drawCircle(bx, by, 14, S.P_ink(2.5))
        else:
            for i, (hx, hh) in enumerate(((-.22, -30), (-.06, -48), (.1, -50), (.24, -30))):
                bx = cx + w * hx; by = hy + hh
                c.drawRect(skia.Rect.MakeXYWH(bx - 9, by - 10, 18, 14), S.P_fill("#f4ead8"))
                c.drawPath(S.poly([(bx - 12, by - 10), (bx + 12, by - 10), (bx, by - 22)]), S.P_fill("#c8503a"))
                c.drawRect(skia.Rect.MakeXYWH(bx - 9, by - 10, 18, 14), S.P_ink(2))
                if state == "smoke" and i % 2 == 0:
                    sm = S.smooth([(bx, by - 22), (bx + 6, by - 50), (bx - 4, by - 80), (bx + 8, by - 110)], False)
                    c.drawPath(sm, S.P_ink(7, "#d8d0d8"))
                if state == "lights":
                    c.drawCircle(bx, by - 3, 9, S.P_fill("#ffb040", 120)); c.drawCircle(bx, by - 3, 4, S.P_fill("#ffe27a"))
            if state == "lights":
                for i in range(6):
                    c.drawCircle(cx - w * .3 + i * w * .12, hy - 8, 3.5, S.P_fill("#ffe27a"))
    return surf(d), (x0, y0, x1, y1)


def base(k, mood, island=None):
    """the kept, graded hall from camera k: plate (+ the island in the window) through the plate matrix (+ candles at night).
    mood None = ungraded (34 grades per frame)."""
    def b():
        rgb = plate_rgb(k)
        if island:
            ins, (x0, y0, x1, y1) = island_insert(island)
            arr = ins.toarray(colorType=skia.kRGBA_8888_ColorType)
            lum = rgb.astype(np.float32).mean(2) / 255.0
            win = np.zeros(lum.shape, np.float32)
            xa, xb, ya, yb = int(max(0, x0)), int(min(W, x1)), int(max(0, y0)), int(min(H, y1))
            win[ya:yb, xa:xb] = 1
            m = (np.clip((lum - .72) / .1, 0, 1) * win * (arr[..., 3] / 255.0))[..., None]
            rgb = (rgb * (1 - m) + arr[..., :3] * m).astype(np.uint8)
        img = np_img(rgb)
        def d(c):
            if mood:
                c.drawImage(img, 0, 0, LIN, paint_m(PLATE_M[mood]))
            else:
                c.drawImage(img, 0, 0)
            if mood == "night":
                candles(c, cam(k), mood)
        return surf(d)
    return kept(("base", k, mood, island), b)


def glass(c, x, y, s, level, mood, tilt=0.0, bottom=None, stream=None, flt=None, shadow=True):
    m = flt if flt is not None else FIG_M.get(mood)
    if shadow:
        c.drawOval(skia.Rect.MakeLTRB(x - 210 * s, y - 10 * s, x + 230 * s, y + 46 * s), S.P_fill("#3a2030", 70))
    r = skia.Rect.MakeLTRB(x - 700 * s, y - 1300 * s, x + 700 * s, y + 200 * s)
    if m:
        c.saveLayer(r, paint_m(m))
    K.set_light(-.3, -1.0, None)
    out = K.draw_glass(c, x, y, s, level=level, bottom=bottom, tilt=tilt, stream=stream)
    if m:
        c.restore()
    return out


def glass_state(st, default_level=1.0):
    """level, bottom, tilt, stream for the glass actor: sand, flow, flips (rot_add), the tilted drawing (on its side)"""
    a = actor(st, "glass")
    d = a.get("drawing") or ""
    sand = a.get("sand"); sand = default_level if sand is None else float(sand)
    flow = a.get("flow"); rot = float(a.get("rot_add") or 0.0)
    tilt = 0.0; bottom = None
    if d == "tilted":
        tilt = 90.0 * (1 - min(1.0, rot / 178.59)); sand = 0.0; bottom = 1.0           # on its side, then turned up: the full bulb rises
    elif rot:
        tilt = rot
    if d in ("empty",):
        sand = 0.0
    stream = (flow is None or float(flow) > .5) and sand > .004 and abs(tilt) < 1
    return sand, bottom, tilt, stream


def grain(c, g, gl, s, t):
    """the last grain falling from the neck to the pile: t 0..1"""
    if g is None or t <= 0 or t >= 1:
        return
    nx, ny = g["neck"]; bx, by = g["base"]
    y = ny + (by - ny) * .72 * t * t
    c.drawCircle(nx, y, max(3.0, 7 * s), S.P_fill("#f2d27e")); c.drawCircle(nx, y, max(3.0, 7 * s), S.P_ink(2))


# ============================================================================================ shared placements on the locked camera
def placements(k):
    v = view(k)
    return dict(king=TK.king_place(v), tk=TK.tk_place(v), glass=TK.glass_place(v), cam=v.cam)


def world_fig(cm, X, floor_y, Z, cheat=1.0):
    """head point and cast scale for a standing figure whose feet are at (X, floor_y, Z)"""
    hy = floor_y + 590 * TK.HEAD_M * TK.CHEAT * cheat / 100.0
    x, y, z = cm.project((X, hy, Z))
    return x, y, TK.HEAD_M * TK.CHEAT * cheat * cm.f / z / 100.0


def seat(sp):
    """a standing pose name seated on the throne"""
    m = {"toast": "throne_toast", "drink": "throne_sip", "point": "throne_point", "cheer": "cheer", "feast": "throne_cup",
         "calm": "throne", "idle": "throne"}
    p = K._np(sp.get("pose"))
    sp["pose"] = m.get(p, p)
    sp["legs"] = "sit"; sp["full"] = True
    return sp


def tk_params(st, aid="timekeeper", **over):
    """the timekeeper on the locked camera keeps the approved staging: mirrored (the glass on his left), facing it"""
    def r(sp):
        sp["mirror"] = True; sp["yaw"] = -abs(sp.get("yaw", 18) or 18)
        if sp.get("look"):
            sp["look"] = (-sp["look"][0], sp["look"][1])
        return sp
    return params(st, aid, remap=r, **over)


def locked(c, st, mood, king=None, king_remap=seat, king_over=None, behind=None, front=None, island=None, flt=None, base_img=None,
           tk="timekeeper", shaft=None, glass_level=None, k="R"):
    """the locked-camera shot: base, [behind], seated king, throne arms, glass, timekeeper, [front]"""
    P = placements(k); cm = P["cam"]
    bimg = base_img or base(k, mood, island)
    c.drawImage(bimg, 0, 0, LIN, paint_m(flt) if flt else None)
    if shaft:
        shaft(c, cm)
    if behind:
        behind(c, P)
    if king:
        x, y, s = P["king"]
        p = params(st, king, remap=king_remap, **(king_over or {}))
        a = actor(st, king)
        fig(c, x + float(a.get("dx") or 0), y + float(a.get("dy") or 0) + settle(st, king, 60), s, mood, p,
            flt=None if not flt else flt)
    c.drawImage(throne_front_img(k, mood if mood in PLATE_M else "gold"), 0, 0, LIN, paint_m(flt) if flt else None)
    g = None
    if "glass" in (st.get("actors") or {}) or glass_level is not None:
        gx, gy, gs = P["glass"]
        lev, bot, tilt, stream = glass_state(st, glass_level if glass_level is not None else 1.0)
        g = glass(c, gx, gy, gs, lev, mood, tilt=tilt, bottom=bot, stream=stream, flt=(mix_m(FIG_M["gold"], FIG_M["gold"], 0) if False else flt))
        gr = actor(st, "glass").get("grain")
        if gr is not None:
            grain(c, g, None, gs, float(gr))
    if tk and tk in (st.get("actors") or {}):
        tx, ty, ts = P["tk"]
        a = actor(st, tk)
        contact(c, tx, ty + 590 * ts, ts, 120)
        fig(c, tx + float(a.get("dx") or 0), ty + float(a.get("dy") or 0) + settle(st, tk, 60), ts, mood, tk_params(st, tk), flt=flt)
    if front:
        front(c, P)
    return P, g


# ============================================================================================ the shots
def _crown_at(c, x, y, s, yaw=0.0, pitch=0.0, rot=0.0, alpha=1.0):
    """the party crown alone, placed as if on a head at (x, y) with cast scale s"""
    if alpha < 1:
        c.saveLayerAlpha(None, int(255 * alpha))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    K.draw_crown(c, K.Ctx(s), yaw, "party", pitch)
    c.restore()
    if alpha < 1:
        c.restore()


def _glint(c, x, y, r, a=255):
    for (dx, dy) in ((1, 0), (0, 1)):
        p = S.poly([(x - r * dx - 4 * dy, y - r * dy - 4 * dx), (x + 4 * dy, y + 4 * dx), (x + r * dx - 4 * dy, y + r * dy - 4 * dx), (x - 4 * dy, y - 4 * dx)])
    star = S.poly([(x, y - r), (x + r * .18, y - r * .18), (x + r, y), (x + r * .18, y + r * .18), (x, y + r), (x - r * .18, y + r * .18), (x - r, y),
                   (x - r * .18, y - r * .18)])
    c.drawPath(star, S.P_fill("#fff6d0", a))


# ---- 1: the bakery, low over the dough; the crown's glint comes down from the top
BAKER1 = (520, 860, 1.95)
TABLE = dict(y_top=1560, y_edge=1612)


def shot1(c, f, st):
    lf = st.get("lf", 0)
    with SL.camera(c, st):
        c.drawImage(kept(("bak", "L"), lambda: surf(lambda cc: cc.drawImage(BK.bakery("oven_left"), 0, 0, LIN, paint_m(PLATE_M["bakery"])))), 0, 0, LIN)
        BK.dust(c, lf + 40, "oven_left")
        a = actor(st, "k1"); x, y, s = BAKER1
        fig(c, x, y + float(a.get("dy") or 0), s, "bakery", params(st, "k1"), light=(.7, -.7))
        c.drawImage(kept(("table", "L"), lambda: surf(lambda cc: cc.drawImage(BK.table("oven_left", **TABLE), 0, 0, LIN, paint_m(PLATE_M["bakery"])))), 0, 0, LIN)
        cr = actor(st, "crown")
        if cr.get("drawing") == "descending_top":
            dy = float(cr.get("dy") or 0.0)
            gy = 180 + dy
            beam = S.poly([(500, -40), (620, -40), (600 + 0, gy + 40), (520, gy + 40)])
            c.drawPath(beam, S.P_fill("#ffe2a0", 60))
            for r, al in ((70, 60), (40, 120)):
                c.drawCircle(560, gy, r, S.P_fill("#ffe8a8", al))
            _glint(c, 560, gy, 46 + 6 * math.sin(lf * .4))


# ---- 2: the reverse; the crown falls onto his head (4-frame smear), a flour puff
BAKER2 = (560, 880, 1.95)


def shot2(c, f, st):
    lf = st.get("lf", 0); L = f - 74
    with SL.camera(c, st):
        c.drawImage(kept(("bak", "R"), lambda: surf(lambda cc: cc.drawImage(BK.bakery("oven_right"), 0, 0, LIN, paint_m(PLATE_M["bakery"])))), 0, 0, LIN)
        BK.dust(c, lf + 90, "oven_right")
        a = actor(st, "k1"); x, y, s = BAKER2
        yy = y + float(a.get("dy") or 0)
        p = params(st, "k1")
        fig(c, x, yy, s, "bakery", p, light=(-.7, -.7))
        c.drawImage(kept(("table", "R"), lambda: surf(lambda cc: cc.drawImage(BK.table("oven_right", **TABLE), 0, 0, LIN, paint_m(PLATE_M["bakery"])))), 0, 0, LIN)
        cr = actor(st, "crown"); dy = float(cr.get("dy") or 0.0)
        yaw = float(p.get("yaw", 30)) if p else 30.0
        hx, hy = x + 6 * s, yy - 18 * s                        # the crown sits on his tufts, a little crooked
        if cr.get("drawing") == "falling":
            if dy > -690:
                # the smear: the last 4 frames before the landing (the crown moves ~80-230 px a frame)
                fall_f = 132 - f
                if 0 < fall_f <= 5:
                    prev = [-674.4, -597.6, -469.6, -290.4, -60.0]
                    i = 5 - fall_f
                    top = prev[i - 1] if i > 0 else -700
                    for k_, fr in enumerate((.25, .5, .75)):
                        _crown_at(c, hx, hy + dy + (top - dy) * fr, s, yaw, -8, 8, alpha=.22 + .12 * k_)
                    for j in (-80, -30, 30, 80):
                        c.drawLine(hx + j * s, hy + top - 200 * s, hx + j * s * .9, hy + dy - 170 * s, S.P_ink(4, "#fff2c0"))
                _crown_at(c, hx, hy + dy, s, yaw, -8, 8)
        fl = actor(st, "flour")
        al = float(fl.get("alpha") or 0.0)
        if al > 0:
            pf = fl.get("puff"); pf = min(1.0, (f - 132) / 10.0) if pf is None else float(pf)
            stp = 1 if pf < .34 else (2 if pf < .67 else 3)              # the puff in three drawings
            k3 = (.3, .48, .62)[stp - 1]
            fy = hy - 90 * s + float(fl.get("dy") or 0.0)
            c.saveLayerAlpha(None, int(255 * min(1.0, al)))
            for i, (dx_, dy_, r) in enumerate(((-150, 10, 60), (-80, -40, 74), (0, -60, 86), (90, -36, 72), (160, 14, 58), (-30, 10, 66), (60, 20, 60))):
                q = skia.Path(); q.addCircle(hx + dx_ * s * k3, fy + dy_ * s * k3, r * s * k3 * .9)
                S.cel_shape(c, q, "#fbf6ec", "#e2d6c2", light=(-.6, -.8), amt=10 * s * k3, ink=0)
            for i in range(10):
                ang = i * .63; rr = (210 + 30 * (i % 3)) * s * k3
                c.drawCircle(hx + math.cos(ang) * rr, fy + math.sin(ang) * rr * .5 - 20, 6 * s, S.P_fill("#fbf6ec"))
            c.restore()
        if cr.get("drawing") != "falling":
            _crown_at(c, hx, hy + dy, s, yaw, -8, 8)


# ---- 3: the gallery tracking past K2, K3, K4 sobbing in their portraits
GAL_X0 = -880


def _gal_strip():
    def b():
        img = G.wall_strip(2600, [(1951 - 0, "king_skinny", "crying", -8), (1280, "king_beard", "crying", 8), (610, "king_young", "crying", 10)])
        return surf(lambda cc: cc.drawImage(img, 0, 0, LIN, paint_m(PLATE_M["gallery"])), 2600, H)
    return kept("galstrip", b)


def shot3(c, f, st):
    with SL.camera(c, st):
        c.drawImage(_gal_strip(), GAL_X0, 0, LIN)
    cam_ = st.get("camera") or {}
    px = float(cam_.get("pan_x") or 0.0)
    rope = kept("rope", lambda: G.rope_strip(3400))
    c.drawImage(rope, GAL_X0 - 400 + px * 1.35 - px, 0, LIN)


# ---- 4: the empty frame and the deadpan painter
def shot4(c, f, st):
    with SL.camera(c, st):
        c.drawImage(kept("gal4", lambda: surf(lambda cc: cc.drawImage(G.wall_strip(1080, [(360, None)]), 0, 0, LIN, paint_m(PLATE_M["gallery"])))), 0, 0, LIN)
        a = actor(st, "painter")
        p = params(st, "painter")
        fig(c, 755, 700 + float(a.get("dy") or 0) + settle(st, "painter", 70), 1.12, "gallery", p, light=(-.6, -.8))


# ---- 5: low close: the timekeeper's hand on the full glass
def shot5(c, f, st):
    with SL.camera(c, st):
        P = placements("C5")
        c.drawImage(base("C5", "gold"), 0, 0, LIN)
        gx, gy, gs = P["glass"]
        lev, bot, tilt, stream = glass_state(st, 1.0)
        glass(c, gx, gy, gs, lev, "gold", stream=stream)
        tx, ty, ts = P["tk"]
        a = actor(st, "timekeeper")
        contact(c, tx, ty + 590 * ts, ts, 120)
        hold = dict(arms=[(1, (190, 150), 1, "back", None, {}), (-1, (-20, 330), 1, "front", None, {})])
        fig(c, tx - 70, ty + float(a.get("dy") or 0), ts, "gold", tk_params(st, full=True, pose=hold))


# ---- 6: the crown lifted off sobbing K3 onto a whooping K1
K3_6 = (262, 640, 1.85)          # chest-up, tight (critic): hands end above the caption band (y < 1290)
K1_6 = (818, 625, 1.8)
GUARD_6 = dict(y=175, s=1.0)


def shot6(c, f, st):
    with SL.camera(c, st):
        c.drawImage(base("C6", "gold"), 0, 0, LIN)
        a1 = actor(st, "k1"); a3 = actor(st, "k3"); cr = actor(st, "crown"); g = actor(st, "guard")
        x1, y1, s1 = K1_6; y1 += float(a1.get("dy") or 0) + settle(st, "k1", 70)
        x3, y3, s3 = K3_6; y3 += float(a3.get("dy") or 0) + settle(st, "k3", 50)
        d = cr.get("drawing") or "on_k3"
        y3c = y3 - 20 * s3; y1c = y1 - 20 * s1
        if d == "on_k3":
            cx, cy, cs, cyaw, t = x3, y3c, s3, 30, 0.0
        elif d == "lifted":
            t = float(cr.get("carry") or 0.0); l = float(cr.get("lift") or 0.0)
            cx = x3 + (x1 - x3) * t; cy = y3c + (y1c - y3c) * t - l * 60; cs = s3 + (s1 - s3) * t; cyaw = 30 - 60 * t
        else:
            cx, cy, cs, cyaw, t = x1, y1c, s1, -30, 1.0
        # the sorry guard stands BEHIND and between them, face in frame; his ball hands hold the crown's sides
        gdy = float(g.get("dy") or 0.0)
        gs = GUARD_6["s"]; gx = x3 + 210 + (x1 - x3 - 420) * t; gy = GUARD_6["y"] - gdy * .5
        holding = (d == "lifted") or (d == "on_k3" and f >= 530) or (d != "on_k3" and gdy > -40)
        if holding:
            hl = ((cx - 100 * cs - gx) / gs, (cy - 70 * cs - gy) / gs); hr = ((cx + 100 * cs - gx) / gs, (cy - 70 * cs - gy) / gs)
            gp = dict(arms=[(-1, hl, -1, "back", None, {}), (1, hr, 1, "back", None, {})])
        else:
            gp = dict(arms=[(-1, (-150, 420), 1, "front", None, {}), (1, (150, 420), -1, "front", None, {})])
        gyaw = -20 if cx < gx else 20
        if g:
            fig(c, gx, gy, gs, "gold", dict(name="guard", pose=gp, expression="sad", yaw=gyaw, pitch=8,
                                           blink=1.0 if g.get("blink") else 0.0), light=(-.3, -1))
        p1 = params(st, "k1", crown=None)
        if p1 and K._np(p1.get("pose")) == "idle":                               # waiting: hands held at his chest, above the band
            p1["pose"] = "hands_held"
        if p1:
            p1["hands_dy"] = -70                                                    # hands up, clear of the band (y < 1290)
        p3 = params(st, "k3", crown=None)
        fig(c, x3, y3, s3, "gold", p3, light=(-.3, -1))
        fig(c, x1, y1, s1, "gold", p1, light=(-.3, -1))
        rot = float(cr.get("rot_add") or 0.0)
        _crown_at(c, cx, cy, cs, cyaw, -10, rot)
        if holding and g:                                       # the hands over the crown's rim (drawn after it)
            for hx_, hy_ in ((cx - 100 * cs, cy - 70 * cs), (cx + 100 * cs, cy - 70 * cs)):
                q = skia.Path(); q.addCircle(hx_, hy_, 27 * gs)
                S.cel_shape(c, q, "#f8f4ec", "#d8cfc8", amt=10 * gs, ink=K.ink_for(gs), gloss=.6)


# ---- 7: locked R0: the timekeeper turns the glass up; the servant pours
def shot7(c, f, st):
    def kr(sp):
        sp = seat(sp); sp["mirror"] = True; sp["yaw"] = -abs(sp.get("yaw", 30)) * .7
        if sp.get("look"):
            sp["look"] = (-sp["look"][0], sp["look"][1])
        return sp
    def servant(c_, P):
        cm = P["cam"]
        x, y, s = world_fig(cm, -1.95, .9, 40.25)
        a = actor(st, "servant")
        p = params(st, "servant", yaw=22)
        contact(c_, x, y + 590 * s, s, 110)
        fig(c_, x + 20, y + float(a.get("dy") or 0) + settle(st, "servant", 50), s, "gold", p)
    locked(c, st, "gold", king="k1", king_remap=kr, front=servant)


# ---- 8: close: gold chains piled on K1, then the drumstick
def _chain(c, x, y, s, k, drop=0.0):
    w = (150 - k * 14) * s; d = (150 + k * 40) * s
    pts = [(x - w, y + 180 * s - drop), (x - w * .7, y + 180 * s + d * .7 - drop), (x, y + 180 * s + d - drop), (x + w * .7, y + 180 * s + d * .7 - drop),
           (x + w, y + 180 * s - drop)]
    path = S.smooth(pts, False, k=.2)
    c.drawPath(path, S.P_ink(22 * s))
    c.drawPath(path, S.P_ink(14 * s, "#f3c13c"))
    meas = skia.PathMeasure(path, False); L = meas.getLength()
    n = int(L / (26 * s))
    for i in range(n):
        pos = meas.getPosTan(i * L / max(1, n))[0]
        c.drawCircle(pos.x(), pos.y(), 9 * s, S.P_fill("#f3c13c")); c.drawCircle(pos.x(), pos.y(), 9 * s, S.P_ink(2.5))
        c.drawCircle(pos.x() - 3 * s, pos.y() - 3 * s, 3 * s, S.P_fill("#fff4c8"))
    q = skia.Path(); q.addCircle(x, y + 180 * s + d - drop + 16 * s, 26 * s)
    S.cel_shape(c, q, "#f3c13c", "#b8661c", amt=8 * s, ink=4, gloss=1)


LEG_LAND = 871          # "feasts" vowel at f869 (timing.md): the leg lands 2 frames after it


def _roast_leg(c, hx, hy, s, ang=-24.0):
    """a roast leg as big as his forearm, held by the bone at (hx, hy): meat up, bone down; a ball hand over the bone"""
    c.save(); c.translate(hx, hy); c.rotate(ang); c.scale(s, s)
    X = K.Ctx(s)
    bone = K.union(K.rrect(-12, -30, 12, 70, 8), K.oval(-12, 74, 15, 15), K.oval(12, 74, 15, 15))
    K.cel(c, X, bone, "#f4ecdc", "#c8b8a0", amt=6)
    meat = K.smooth([(-70, -40), (-92, -130), (-70, -220), (0, -258), (70, -220), (92, -130), (70, -40), (20, -18), (-20, -18)], k=.16)
    K.cel(c, X, meat, "#c8783a", "#8a4420", amt=26, gloss=.8,
          deco=lambda cc: [K.taper(cc, [(-50 + 25 * i, -200 + 8 * i), (-30 + 25 * i, -150 + 8 * i)], X.li, K.C("#8a4420")) for i in range(4)])
    K.cel(c, X, K.oval(0, -6, 28, 28), K.SKIN, K.SKIN_SH, amt=12, gloss=.8)          # his ball hand round the bone
    c.restore()


def shot8(c, f, st):
    with SL.camera(c, st):
        P = placements("C21")
        c.drawImage(base("C21", "gold"), 0, 0, LIN)
        x, y, s = P["king"]
        a = actor(st, "k1")
        y += float(a.get("dy") or 0)
        landed = f >= LEG_LAND
        def r(sp):
            sp = seat(sp); sp["full"] = True; sp["prop"] = False
            return sp
        p = params(st, "k1", remap=r)
        # the change is a 1-frame swap on the landing frame: bowed under the chains -> beaming with the leg (critic A-4)
        A = dspec(st.get("id"), "k1", "chains_drumstick" if landed else "chains_bowed_34L")
        if A:
            p = r(dict(A)); p["prop"] = False
            if a.get("blink"): p["blink"] = 1.0
        p["pose"] = dict(arms=[(-1, (-190, 330), -1, "back", None, {}), (1, (150, 260), -1, "front", None, {})], legs="sit")
        if landed:
            y += -6.0 * max(0.0, 1 - (f - LEG_LAND) / 6.0) ** 3                  # a 6 px settle up on the landing
        fig(c, x, y, s, "gold", p, light=(-.3, -1))
        c.drawImage(throne_front_img("C21", "gold"), 0, 0, LIN)
        chn = ch(st, "k1", "chain", 1.0)
        for k in range(3):
            _chain(c, x, y, s, k)
        _chain(c, x, y, s, 3, drop=(1 - chn) * 420)
        hx, hy = x + 150 * s, y + 260 * s                                        # his ball hand
        K.set_light(-.3, -1, "#ffe2b0")
        ls = s * .72; la = -38.0                                                  # leg about forearm size, meat tipped out, clear of his face
        sx, sy = 1080 + 140, hy - 380                                             # servant's shoulder just off the right edge (no pole arm)
        if landed:
            _roast_leg(c, hx, hy, ls, la)
            up = min(1.0, (f - LEG_LAND) / 10.0)                                  # the servant's empty hand goes back out to the right
            if up < 1:
                e = up * up
                K.draw_reach(c, "servant", sx + 200 * e, sy, hx + 70 * s + 320 * e, hy - 60 * s - 220 * e, 1.25)
        else:
            t = min(1.0, max(0.0, (f - (LEG_LAND - 14)) / 13.0))                   # the servant's hand brings the leg in from upper right, 13 f, ease out
            e = 1 - (1 - t) ** 3
            if t > 0:
                lx = hx + 380 * (1 - e); ly = hy - 300 * (1 - e)
                K.draw_reach(c, "servant", sx, sy, lx + 70 * s, ly - 60 * s, 1.25)
                _roast_leg(c, lx, ly, ls, la + 20 * (1 - e))


# ---- 9: high over the throne: the palace model, then six servants crowd in
S9 = [  # (world x, floor y, z, pose, side it comes from (dx, dy) in px); heads clear of the caption band, no figure cut at rest
    ("s0", -1.9, .9, 40.5, "offer_palace", (-900, 0)),
    ("s1", 1.75, .9, 40.5, "fan", (700, -300)),
    ("s2", -2.7, .9, 41.8, "offer_grape", (-800, -300)),
    ("s3", 2.5, .9, 41.8, "pour", (700, -400)),
    ("s4", -3.0, .6, 39.6, "tray", (-700, 400)),
    ("s5", 1.25, .6, 39.2, "tray", (500, 800)),
]


SERV = ["servant", "servant_b", "servant_c", "servant", "servant_b", "servant_c"]
K.CAST.setdefault("servant_b", dict(K.CAST["servant"], hair="bun", hair_col="#6a4630"))
K.CAST.setdefault("servant_c", dict(K.CAST["servant"], hair="tufts", hair_col="#b0562e", tab="#3f78b8"))


def shot9(c, f, st):
    with SL.camera(c, st):
        P = placements("C9"); cm = P["cam"]
        c.drawImage(base("C9", "gold"), 0, 0, LIN)
        x, y, s = P["king"]
        a = actor(st, "k1")
        p = params(st, "k1", remap=seat)
        fig(c, x, y + float(a.get("dy") or 0) + settle(st, "k1", 50), s, "gold", p, light=(-.3, -1))
        c.drawImage(throne_front_img("C9", "gold"), 0, 0, LIN)
        sv = actor(st, "servants")
        order = sorted(S9, key=lambda q: -cm.dist((q[1], q[2], q[3])))
        for (sid_, X, Y, Z, pose, (ox, oy)) in order:
            t = 1.0 if sid_ == "s0" else float(sv.get(sid_ + ".in") if sv.get(sid_ + ".in") is not None else (1.0 if f > 990 else 0.0))
            if t <= 0:
                continue
            hx, hy, hs = world_fig(cm, X, Y, Z)
            px = hx + ox * (1 - t); py = hy + oy * (1 - t)
            yaw = -25 if X > 0 else 25
            contact(c, px, py + 590 * hs, hs, 100)
            fig(c, px, py, hs, "gold", dict(name=SERV[int(sid_[1])], pose=pose, expression="smile" if sid_ != "s0" else "neutral", yaw=yaw,
                                           pitch=20, full=True, mirror=X > 0), light=(-.3, -1))


# ---- 10: locked, night: the last grain; the goblet stops at his lips
def shot10(c, f, st):
    locked(c, st, "night", king="k1")


# ---- 16: locked, night: K2, K3, K4 in the identical party pose
def shot16(c, f, st):
    locked(c, st, "night", king="king")


# ---- 20: K4 flips the glass over; the timekeeper turns it back without looking
def _standing(st, aid, mood, X=1.2, Z=40.05, xo=0.0):
    def f_(c, P):
        a = actor(st, aid)
        if not a:
            return
        x, y, s = world_fig(P["cam"], X, .9, Z)
        x += float(a.get("dx") or 0) + xo; y += float(a.get("dy") or 0) + settle(st, aid, 50)
        contact(c, x, y + 590 * s, s, 110)
        fig(c, x, y, s, mood, params(st, aid))
    return f_


def shot20(c, f, st):
    locked(c, st, "night", front=_standing(st, "k4", "night", X=1.15))


# ---- 21: close on K4: the guards' shadows, then their sorry faces
def shot21(c, f, st):
    with SL.camera(c, st):
        P = placements("C21")
        c.drawImage(base("C21", "night"), 0, 0, LIN)
        x, y, s = P["king"]
        a = actor(st, "k4")
        def r(sp):
            sp = seat(sp); sp["full"] = True
            return sp
        fig(c, x, y + float(a.get("dy") or 0) + settle(st, "k4", 60), s, "night", params(st, "k4", remap=r), light=(-.3, -1))
        c.drawImage(throne_front_img("C21", "night"), 0, 0, LIN)
        g = actor(st, "guards")
        sh = ch(st, "k4", "shadow", 0.0)
        if g.get("drawing") != "enter_left" and sh > 0:
            # two soft, body-shaped guard shadows slide over him from the left (critic A-1): one outline each, no boxes, no figures
            lay = skia.Paint(ImageFilter=skia.ImageFilters.Blur(10, 10)); lay.setAlphaf(.42)
            c.saveLayer(None, lay)
            for (gx, gy, gr) in ((-60, 560, 175), (200, 500, 185)):
                xx = gx - 560 * (1 - sh)
                body = S.smooth([(xx - gr * 1.15, gy - gr * .45), (xx - gr * .95, gy - gr * 1.05), (xx, gy - gr * 1.25), (xx + gr * .95, gy - gr * 1.05),
                                 (xx + gr * 1.15, gy - gr * .45), (xx + gr * .8, gy + gr * .7), (xx + gr * 2.0, gy + gr * 1.5), (xx + gr * 2.2, H + 50),
                                 (xx - gr * 2.2, H + 50), (xx - gr * 2.0, gy + gr * 1.5), (xx - gr * .8, gy + gr * .7)], k=.14)
                c.drawPath(body, S.P_fill("#1a1430", 255))
            c.restore()
        if g.get("drawing") == "enter_left":
            dx = float(g.get("dx") or 0.0)
            for i, (gx, gy, gs, yaw) in enumerate(((150, 640, 1.25, 30), (330, 520, 1.05, 25))[::-1]):
                fig(c, gx + dx, gy, gs, "night", dict(name="guard", pose="lead", expression="sad", yaw=yaw, blink=1.0 if g.get("blink") else 0.0),
                    light=(-.3, -1))


# ---- 22: locked, night: two sorry guards lift K4 level; he hugs the glass; the timekeeper steadies it
def shot22(c, f, st):
    def front(c_, P):
        cm = P["cam"]; gx, gy, gs = P["glass"]
        g = actor(st, "guards"); a = actor(st, "k4")
        hx_, hy_, hs = world_fig(cm, 1.0, .9, 40.1)                    # a guard's head on the top step
        # the drag (critic A): guards haul him left ~210 px over 2226-2318, leaning, stepping; camera locked
        u = min(1.0, max(0.0, (f - 2226) / 92.0)); du = u * u * (3 - 2 * u)
        drag = -150 * du                                   # 150 px: the rear guard ends just inside the left edge
        moving = 0.02 < u < 0.98
        k4x = gx - 200 * hs + float(a.get("dx") or 0.0) + drag
        axis_y = hy_ + 200 * hs
        gp = params(st, "guards")
        for i, gxw in enumerate((k4x - 360 * hs, k4x - 150 * hs)):
            q = dict(gp) if gp else gp
            step = (f // 7 + i) % 2
            if q is not None and moving:
                q["legs"] = "walk_a" if step else "walk_b"
            bob = -6 * hs * abs(math.sin((f + 3 * i) * math.pi / 7)) if moving else 0.0
            contact(c_, gxw, hy_ + 590 * hs, hs, 110)
            fig(c_, gxw, hy_ + bob, hs, "night", q, rot=-6.0 if moving else -2.0)
        p = params(st, "k4", pose="cling_level")
        img, ax, ay, _ = sprite(p.pop("name"), hs, (-.3, -1.0), "night", **p)
        c_.save(); c_.translate(k4x, axis_y); c_.rotate(90); c_.drawImage(img, -ax, -ay, LIN); c_.restore()
        tears = ch(st, "k4", "tears", 0.0)
        if tears > 0:
            for i in range(4):
                u = ((f * .07 + i * .25) % 1.0)
                tx = k4x + 30 * hs + u * 160 * hs; ty = axis_y - 60 * hs - math.sin(u * math.pi) * 90 * hs
                c_.drawCircle(tx, ty, 9 * hs, S.P_fill("#8ac8f0", int(255 * min(1, tears)))); c_.drawCircle(tx, ty, 9 * hs, S.P_ink(2))
    locked(c, st, "night", front=front)


# ---- 26: locked, dawn: the timekeeper turns the glass up; the young king turns to watch
def shot26(c, f, st):
    locked(c, st, "dawn", king="young_king")


# ---- 29: locked, dawn: the young king walks in, stops at the glass with his plan; the timekeeper dozes
def shot29(c, f, st):
    def front(c_, P):
        a = actor(st, "young_king")
        x, y, s = world_fig(P["cam"], 1.15, .9, 40.05)
        x += float(a.get("dx") or 0); y += float(a.get("dy") or 0) + settle(st, "young_king", 50)
        contact(c_, x, y + 590 * s, s, 110)
        fig(c_, x, y, s, "dawn", params(st, "young_king"))
    locked(c, st, "dawn", front=front)


# ---- 34: locked, time-lapse: the empty throne; days and nights pass; the island in the window gets smoke, then lights
def shot34(c, f, st):
    cyc = float((st.get("light") or {}).get("cycle") or (st.get("lf", 0) / max(1, st.get("f1", 1) - st.get("f0", 0))))
    n = .5 - .5 * math.cos(2 * math.pi * 2 * cyc)
    pm = mix_m(PLATE_M["gold"], PLATE_M["night"], n)
    fm = mix_m(grade_matrix(), mix_m(grade_matrix(), [x for x in FIG_M["night"]], 1.0), n * .8)
    d = drawing(st, "window") or "island_wild"
    isl = {"island_wild": "wild", "island_smoke": "smoke", "island_lights": "lights"}.get(d, "wild")
    b = base("R", None, isl)
    def tk_flt(c_, P):
        pass
    P = placements("R")
    c.drawImage(b, 0, 0, LIN, paint_m(pm))
    c.drawImage(throne_front_img("R", "gold"), 0, 0, LIN, paint_m(mix_m(grade_matrix(), PLATE_M["night"], n)))
    gx, gy, gs = P["glass"]
    lev, bot, tilt, stream = glass_state(st, .8)
    glass(c, gx, gy, gs, lev, None, stream=stream, flt=fm)
    tx, ty, ts = P["tk"]
    a = actor(st, "timekeeper")
    contact(c, tx, ty + 590 * ts, ts, 120)
    fig(c, tx, ty + float(a.get("dy") or 0), ts, "gold", tk_params(st), flt=fm)


# ---- 38: locked: the empty hall, one shaft on the timekeeper and the glass, the last grain
def _shaft_on(target, alpha=1.0, dust=None, shift=0.0):
    def fn(c, cm):
        pts = shaft_poly(cm, target)
        pts = [(x + shift * (1 - i / 3.0 if i < 2 else 0), y) for i, (x, y) in enumerate(pts)]
        draw_shaft(c, pts, alpha, dust)
    return fn


def shot38(c, f, st):
    locked(c, st, "shaft", shaft=_shaft_on((2.75, 40.7), 1.0, st.get("lf", 0)))


# ---- 39: cut-in: the timekeeper's face in the shaft; he looks up; the tiny smile
def shot39(c, f, st):
    with SL.camera(c, st):
        P = placements("C5")
        c.drawImage(base("C5", "shaft"), 0, 0, LIN)
        gx, gy, gs = P["glass"]
        glass(c, gx, gy, gs, 0.0, "shaft", stream=False)
        beam = S.poly([(260, -40), (760, -40), (1000, 1920), (420, 1920)])
        c.drawPath(beam, S.P_fill("#ffd8a0", 64))
        a = actor(st, "timekeeper")
        p = params(st, "timekeeper")
        # the payoff in two steps: deadpan -> the corners lift and the moustache rises -> the full smile (happy eyes, cheeks up, glint)
        t = float(a.get("blend") or 0.0)
        if a.get("drawing_b") == "smile_small" or a.get("drawing") == "smile_small":
            done = a.get("drawing") == "smile_small" and a.get("drawing_b") in (None, "smile_small") and t == 0
            if done or t >= .9:
                p["expression"] = "tk_smile"; p.pop("look", None); p.pop("lids", None); p["blink"] = 0.0
            elif t >= .2:
                p["expression"] = "tk_smile_half"; p["blink"] = 0.0
        fig(c, 600, 780 + float(a.get("dy") or 0) + settle(st, "timekeeper", 40), 2.2, "shaft", p, light=(-.5, -.9))   # hands below the band


# ---- 56: locked: the modern young man on the throne; the timekeeper, kind; the shaft settles on the throne
def shot56(c, f, st):
    sh = float((st.get("light") or {}).get("shaft") or 0.0)
    if (st.get("light") or {}).get("shaft") is None:
        sh = 1.0 if f >= 5958 else 0.0
    def kr(sp):
        sp = seat(sp); sp["pose"] = "c_throne" if sp["pose"] in ("throne", "c_throne") else sp["pose"]
        return sp
    locked(c, st, "shaft", king="modern", king_remap=kr,
           shaft=_shaft_on((.1 + 1.6 * (1 - sh), 40.9), .35 + .65 * sh, st.get("lf", 0)))


SHOTS = {"1": shot1, "2": shot2, "3": shot3, "4": shot4, "5": shot5, "6": shot6, "7": shot7, "8": shot8, "9": shot9, "10": shot10,
         "16": shot16, "20": shot20, "21": shot21, "22": shot22, "26": shot26, "29": shot29, "34": shot34, "38": shot38, "39": shot39,
         "56": shot56}


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "prep":
    import time
    for k in (sys.argv[2:] or list(CAMS)):
        if os.path.exists(plate_path(k)) and "--force" not in sys.argv:
            print(k, "kept", flush=True); continue
        t = time.time(); build_plate(k); print(k, "built", round(time.time() - t, 1), "s", flush=True)
