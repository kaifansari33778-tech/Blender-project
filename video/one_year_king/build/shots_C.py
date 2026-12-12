"""shots_C.py - Artist C: one_year_king shots 11-15 (the crossing and the wild island), 44-52 (the answer and the reveal),
53-55 and 57-59 (the moral with the modern young man). The end card (6286-6487) is the renderer's standard scenelib.end_card.

House look (two_frogs v3 / LEAD_BRIEF): thick warm ink on every shape, hard cel figures from cast_king (never blurred, never hazed),
painterly sets (sets_king ray-cast plates, or 2D planes with a soft gradient inside each form and one light source).
Each shot: one kept plate (baked once with the shot's mood grade, cast_C.GRADES), figures as kept sprites from cast_king.draw(),
drawings read from st["actors"][id]["drawing"] / "drawing_b" + "blend" (beats), camera through scenelib.camera.
"""
import os, sys, json, math
import numpy as np
import skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import stubs
import scenelib as L
import cast_king as K
import sets_king as S
import cast_C as CC
from cast_C import (kept, spr, put, bake, surface_img, plate_img, inked, poly, smooth, oval, vgrad, radial, contact, breath,
                    P_fill, P_ink, C, LIN, W, H)

ROOT = os.path.dirname(HERE)
C = CC.C


# ================================================================================================ beats helpers
def actor(st, k): return (st.get("actors") or {}).get(k) or {}


def cur(st, k, default):
    """the drawing on screen: drawing_b once blend >= .5, else drawing (both from the beats; shot-list default before)"""
    a = actor(st, k)
    d, db = a.get("drawing"), a.get("drawing_b")
    if db and float(a.get("blend") or 0.0) >= .5: return str(db)
    return str(d or default)


def chan(st, k, ch, default=0.0):
    v = actor(st, k).get(ch)
    return default if v is None else v


def bl(st, k):
    """the in-between progress drawing -> drawing_b (0..1, can overshoot a little)"""
    return float(actor(st, k).get("blend") or 0.0)


def a_blink(st, k, lf, period=110, off=37):
    """the beats' blink (True) or lids (0..1) if keyed, else a slow loop"""
    a = actor(st, k)
    if a.get("blink"): return 1.0
    if a.get("lids") is not None and st.get("beats"): return 1.0 if float(a.get("lids")) > .5 else 0.0
    return blink(lf, period, off)


def swap_lf(st, k, name, fallback):
    """local frame where actor k switched to drawing `name` (from the shot list's beats), else fallback"""
    sh = st.get("shot") or {}
    for b in sh.get("beats") or []:
        for s_ in b.get("set") or []:
            if s_.get("id") == k and s_.get("drawing") == name:
                return int(b.get("frame", sh.get("f0", 0))) - int(sh.get("f0", 0))
    return fallback


def ease_io(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


_WORDS = None


def talk(f, amp=.7):
    """lip-sync openness from words.json: open in the middle of each spoken word, on twos"""
    global _WORDS
    if _WORDS is None:
        _WORDS = json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))
    f = f - f % 2
    for w in _WORDS:
        if w["f0"] <= f < w["f1"]:
            t = (f - w["f0"]) / max(1, w["f1"] - w["f0"])
            return round(amp * math.sin(math.pi * t) * (1 if (f // 4) % 2 == 0 else .6), 1)
    return 0.0


def blink(lf, period=110, off=37):
    return 1.0 if ((lf + off) % period) < 3 else 0.0


def draw_plate(c, img):
    c.drawImage(img, 0, 0, LIN)


def ball(c, x, y, r):
    """a ball hand in the cast finish (redrawn over a prop the hand grips)"""
    X = K.Ctx(r / 27.0)
    c.save(); c.translate(x, y); c.scale(r / 27.0, r / 27.0)
    K.ball_hand(c, X, 0, 0)
    c.restore()


def clipped_sprite(c, sp, x, y, discs):
    """draw only the parts of a sprite inside the given screen discs (the hands, over a prop)"""
    p = skia.Path()
    for (dx, dy, r) in discs: p.addCircle(dx, dy, r)
    c.save(); c.clipPath(p, doAntiAlias=True); put(c, sp, x, y); c.restore()


# ---- sky and cloud helpers for 2D plates
def clouds(c, items, lit="#ffe2c8", shd="#c890a8", rim="#fff4e4", inkw=4.0):
    for (cx, cy, w, h, seed) in items:
        p = S.cloud_path(cx, cy, w, h, seed)
        c.drawPath(p, P_fill(lit))
        c.save(); c.clipPath(p, doAntiAlias=True)
        q = skia.Path(p); q.offset(0, -h * .32)
        d = skia.Op(p, q, skia.PathOp.kDifference_PathOp)
        if d: c.drawPath(d, P_fill(shd))
        q2 = skia.Path(p); q2.offset(-6, 7)
        d2 = skia.Op(p, q2, skia.PathOp.kDifference_PathOp)
        if d2: c.drawPath(d2, P_fill(rim, 230))
        c.restore()
        c.drawPath(p, P_ink(inkw))


def rect_path(x0, y0, x1, y1):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); return p


def rrect_path(x0, y0, x1, y1, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)); return p


def grad_path(c, path, p0, p1, cols, pos=None):
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([p0, p1], [C(q) for q in cols], pos)))


def light_shape(c, pts, col, a):
    """a flat translucent light shape with hard edges (behind figures only)"""
    c.drawPath(poly(pts), P_fill(col, a))


# ================================================================================================ the modern room (53-55)
def city_sky(c, x0, y0, x1, y1, dusk=False):
    """sunrise (or dusk) over city rooftops, seen through a window: sky gradient, outlined clouds, inked roofs and lit windows"""
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    if dusk:
        vgrad(c, (x0, y0, x1, y1), ["#6a5a9a", "#c87a9a", "#f4a070", "#ffc888"], [0, .45, .8, 1])
    else:
        vgrad(c, (x0, y0, x1, y1), ["#8aa8dc", "#c8c0e0", "#ffd8b0", "#fff0d0"], [0, .4, .78, 1])
    sx, sy = x0 + (x1 - x0) * .62, y0 + (y1 - y0) * .78
    c.drawCircle(sx, sy, 64, P_fill("#fff4d6" if not dusk else "#ffd890")); c.drawCircle(sx, sy, 64, P_ink(4))
    clouds(c, [(x0 + (x1 - x0) * .25, y0 + (y1 - y0) * .25, 300, 70, 31), (x0 + (x1 - x0) * .8, y0 + (y1 - y0) * .42, 240, 56, 32)],
           lit="#ffe4cc" if not dusk else "#f8b898", shd="#b898c0" if not dusk else "#9a6a9a")
    rnd = np.random.default_rng(4)
    base = y1
    # two rows of rooftops: the far row paler
    for row, (col, sh, hmin, hmax, wy) in enumerate((("#b8a8c8", "#9a8ab0", 90, 190, "#ffe8a8"), ("#8a7aa0", "#6a5a84", 60, 140, "#ffd880"))):
        x = x0 - 20
        while x < x1 + 20:
            w = rnd.uniform(90, 170); h = rnd.uniform(hmin, hmax) + row * 10
            top = base - h - (0 if row else 40)
            pts = [(x, base + 10), (x, top), (x + w, top), (x + w, base + 10)]
            if rnd.random() < .4:
                pts = [(x, base + 10), (x, top + 26), (x + w / 2, top - 18), (x + w, top + 26), (x + w, base + 10)]
            pth = poly(pts)
            inked(c, pth, col, sh, light=(.6, -.8), amt=10, ink=3.5)
            for wx in np.arange(x + 16, x + w - 24, 34):
                for wy_ in np.arange(top + 40, base - 10, 44):
                    if rnd.random() < .45:
                        c.drawRect(skia.Rect.MakeXYWH(wx, wy_, 14, 18), P_fill(wy if (dusk or rnd.random() < .3) else sh))
            if rnd.random() < .3:   # a water tank or chimney
                inked(c, rect_path(x + w * .6, top - 40, x + w * .6 + 26, top + 2), sh, None, amt=0, ink=3)
            x += w + rnd.uniform(-10, 20)
    c.restore()


def room_wall(c, col_top, col_bot, x0=0, y0=0, x1=W, y1=H):
    vgrad(c, (x0, y0, x1, y1), [col_top, col_bot])


def poster(c, x, y, w, h, col, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang)
    p = rect_path(-w / 2, -h / 2, w / 2, h / 2)
    inked(c, p, col, amt=6, ink=4)
    c.drawPath(oval(0, -h * .1, w * .24, w * .24), P_fill("#f4e8c8")); c.drawPath(oval(0, -h * .1, w * .24, w * .24), P_ink(3))
    c.drawPath(poly([(-w * .35, h * .35), (-w * .05, h * .05), (w * .1, h * .22), (w * .35, h * .35)]), P_fill(K.shade(col, .7)))
    c.restore()


def plant(c, x, y, s=1.0):
    pot = poly([(x - 44 * s, y - 70 * s), (x + 44 * s, y - 70 * s), (x + 34 * s, y), (x - 34 * s, y)])
    inked(c, pot, "#d0704a", "#9a4a34", amt=10 * s, ink=4)
    for i, ang in enumerate((-60, -30, -5, 20, 50, -85, 80)):
        a = math.radians(ang - 90); L_ = (110 + 30 * (i % 3)) * s
        ex, ey = x + math.cos(a) * L_, y - 70 * s + math.sin(a) * L_
        nx, ny = -math.sin(a) * L_ * .2, math.cos(a) * L_ * .2
        mx, my = (x + ex) / 2, (y - 70 * s + ey) / 2
        leaf = smooth([(x, y - 70 * s), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)], k=.2)
        inked(c, leaf, "#5aa04a", "#2f6a3a", amt=8 * s, ink=3.5)


def mug(c, x, y, s=1.0, col="#e8e0d0"):
    body = rrect_path(x - 30 * s, y - 64 * s, x + 30 * s, y, 8 * s)
    h_ = skia.Path(); h_.addOval(skia.Rect.MakeLTRB(x + 20 * s, y - 52 * s, x + 52 * s, y - 16 * s))
    c.drawPath(h_, P_ink(16 * s)); c.drawPath(h_, P_ink(8 * s, col))
    inked(c, body, col, amt=8 * s, ink=4)
    c.drawPath(oval(x, y - 62 * s, 28 * s, 7 * s), P_fill("#6a3a2a")); c.drawPath(oval(x, y - 62 * s, 28 * s, 7 * s), P_ink(3))


# ---------------------------------------------------------------------------------------- 53: close at a modern window, morning
def _plate53():
    def d(c):
        room_wall(c, "#e8dccc", "#cbb8b0")
        # the window: big, top-right, through it the city at sunrise
        wx0, wy0, wx1, wy1 = 120, 40, 1040, 1010
        city_sky(c, wx0, wy0, wx1, wy1)
        # window frame and mullions (inked painted wood)
        fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(wx0 - 40, wy0 - 40, wx1 + 40, wy1 + 30))
        fr = skia.Op(fr, rect_path(wx0, wy0, wx1, wy1), skia.PathOp.kDifference_PathOp)
        inked(c, fr, "#f4efe6", "#c8bcc4", light=(.7, -.7), amt=14, ink=5)
        for mx in ((wx0 + wx1) / 2,):
            inked(c, rect_path(mx - 14, wy0, mx + 14, wy1), "#f4efe6", "#c8bcc4", light=(.7, -.7), amt=8, ink=4.5)
        inked(c, rect_path(wx0, (wy0 + wy1) / 2 - 12, wx1, (wy0 + wy1) / 2 + 12), "#f4efe6", "#c8bcc4", light=(.7, -.7), amt=8, ink=4.5)
        # the sunlight falling into the room: a flat warm shape on the wall below the sill
        light_shape(c, [(wx0 + 200, wy1 + 30), (wx1, wy1 + 30), (wx1 + 40, H), (wx0 + 380, H)], "#ffe8b8", 70)
        # the sill (a deep ledge in front of him), with a plant and a mug
        # curtain at the left edge
        cur_ = smooth([(-30, -20), (150, -20), (110, 500), (170, 1100), (-30, 1100)], k=.12)
        inked(c, cur_, "#e8b86a", "#b8803a", light=(.7, -.6), amt=26, ink=5)
        for x in (30, 80):
            K.taper(c, [(x + 20, 60), (x, 600), (x + 30, 1060)], 4, C("#b8803a"))
    return bake(surface_img(d), "ok_modern_morning")


def _sill_front(c):
    # the sill: a deep ledge in front of him (covers his body below the chest), a plant and a mug on it
    sill = poly([(-20, 1040), (W + 20, 1040), (W + 20, 1110), (-20, 1110)])
    inked(c, sill, "#f2ebe0", "#c8bcc4", light=(.6, -.8), amt=0, ink=5)
    c.drawPath(poly([(-20, 1110), (W + 20, 1110), (W + 20, 1150), (-20, 1150)]), P_fill("#c8bcc4"))
    c.drawPath(poly([(-20, 1110), (W + 20, 1110), (W + 20, 1150), (-20, 1150)]), P_ink(5))
    vgrad(c, (-20, 1150, W + 20, H), ["#d8c8c0", "#b8a8b0"])
    c.drawLine(-20, 1150, W + 20, 1150, P_ink(5))
    for x in range(60, W, 240):
        c.drawPath(rrect_path(x, 1210, x + 180, 1560, 14), P_ink(3.5, "#a898a0"))
    plant(c, 930, 1080, 1.0)
    mug(c, 140, 1080, 1.1)


def shot53(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p53", CC.src_key(_plate53, city_sky), _plate53)
    with L.camera(c, st):
        draw_plate(c, pl)
        sp = spr("modern", 1.8, (.75, -.65), "#fff0c8", pose="c_sill", expression="thoughtful", yaw=26, look=(.8, -.3),
                 blink=1.0 if 70 <= lf < 73 else 0.0)
        y = 700 + breath(lf, 2.5)
        put(c, sp, 560, y)
        _sill_front(c)
        clipped_sprite(c, sp, 560, y, [(560 - 150 * 1.8, y + 216 * 1.8, 50), (560 + 150 * 1.8, y + 206 * 1.8, 50)])


# ---------------------------------------------------------------------------------------- 54: low full figure, stand -> spring
def _plate54():
    def d(c):
        room_wall(c, "#e4d8cc", "#c8b4ae")
        # the window behind him (right), the light coming in
        wx0, wy0, wx1, wy1 = 560, 150, 1000, 760
        city_sky(c, wx0, wy0, wx1, wy1)
        fr = skia.Op(rect_path(wx0 - 30, wy0 - 30, wx1 + 30, wy1 + 26), rect_path(wx0, wy0, wx1, wy1), skia.PathOp.kDifference_PathOp)
        inked(c, fr, "#f4efe6", "#c8bcc4", light=(.7, -.7), amt=10, ink=5)
        inked(c, rect_path((wx0 + wx1) / 2 - 10, wy0, (wx0 + wx1) / 2 + 10, wy1), "#f4efe6", "#c8bcc4", amt=6, ink=4)
        # the door at the left, ajar, a coat hook
        dr = rect_path(40, 300, 330, 1130)
        inked(c, dr, "#c89a6a", "#8a5a3a", light=(.7, -.7), amt=16, ink=5)
        for (a, b) in ((80, 360), (80, 760)):
            c.drawPath(rrect_path(a, b, a + 210, b + 330, 10), P_ink(4, "#8a5a3a"))
        c.drawCircle(300, 740, 14, P_fill("#e8c45c")); c.drawCircle(300, 740, 14, P_ink(3))
        poster(c, 470, 420, 140, 190, "#7aa0c8", -3)
        # floor (low lens: a deep warm wood floor in perspective)
        fl = poly([(-20, 1130), (W + 20, 1130), (W + 20, H), (-20, H)])
        grad_path(c, fl, (0, 1130), (0, H), ["#c8966a", "#a87450"])
        for i in range(-8, 14):
            x0_ = 540 + i * 70; x1_ = 540 + i * 260
            c.drawLine(x0_, 1130, x1_, H, P_ink(3, "#8a5a3a"))
        c.drawLine(-20, 1130, W + 20, 1130, P_ink(6))
        light_shape(c, [(600, 1130), (1000, 1130), (1100, 1500), (560, 1500)], "#ffe8b8", 80)
        # skirting
        c.drawPath(poly([(-20, 1100), (W + 20, 1100), (W + 20, 1130), (-20, 1130)]), P_fill("#f0e8dc")); c.drawLine(-20, 1100, W + 20, 1100, P_ink(4))
        # a bed corner at the right
        bed = rrect_path(820, 900, 1120, 1180, 30)
        inked(c, bed, "#7aa0c8", "#4a6a98", light=(-.6, -.8), amt=20, ink=5)
        inked(c, rrect_path(860, 860, 1120, 960, 30), "#f4efe6", "#c8bcc4", light=(-.6, -.8), amt=12, ink=5)
    return bake(surface_img(d), "ok_modern_morning")


def _bag(c, x, y, s=1.0):
    b = rrect_path(x - 60 * s, y - 40 * s, x + 60 * s, y + 70 * s, 22 * s)
    inked(c, b, "#d0703a", "#9a4a2a", light=(.6, -.8), amt=14 * s, ink=5)
    c.drawPath(rrect_path(x - 40 * s, y - 6 * s, x + 40 * s, y + 40 * s, 10 * s), P_ink(4))


S54 = 1.45
K.POSES.update({
    "c_stand54":  dict(arms=[(-1, (-46, 176), 1, "front", None, {}), (1, (150, 330), -1, "front", None, {})]),
    "c_spring54": dict(arms=[(1, (196, -70), 1, "back", None, {}), (-1, (-46, 176), 1, "front", None, {})]),
})


def _strap54(c, sp, x, y):
    """the backpack strap over his left shoulder, his hand gripping it (the hand redrawn over the strap)"""
    s = S54
    pts = [(x - 120 * s, y + 96 * s), (x - 46 * s, y + 182 * s), (x + 10 * s, y + 300 * s), (x + 40 * s, y + 520 * s)]
    c.drawPath(smooth(pts, False), P_ink(30))
    c.drawPath(smooth(pts, False), P_ink(20, "#d0703a"))
    clipped_sprite(c, sp, x, y, [(x - 46 * s, y + 182 * s, 31 * s)])


def shot54(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p54", CC.src_key(_plate54, city_sky), _plate54)
    d = cur(st, "modern", "stand_full_34L")
    with L.camera(c, st):
        draw_plate(c, pl)
        if d == "spring_stride":
            t = lf - swap_lf(st, "modern", "spring_stride", 55)
            settle = 1 - ease_io(t / 8.0)
            x = 540 - 30 + 14 * settle + float(chan(st, "modern", "dx", 0.0)) * .5
            y = 600 + float(chan(st, "modern", "dy", 6 * settle)) * .5
            sp = spr("modern", S54, (.75, -.65), "#fff0c8", pose="c_spring54", expression="cheer", yaw=-24, look=(-.6, -.2))
            c.save(); c.translate(x, y + 500); c.rotate(-4 + 3 * settle); c.translate(-x, -y - 500)
            put(c, sp, x, y); _strap54(c, sp, x, y)
            c.restore()
        else:
            x, y = 540, 640 + breath(lf, 2.0)
            sp = spr("modern", S54, (.75, -.65), "#fff0c8", pose="c_stand54", expression="calm", yaw=-22, blink=blink(lf, 120, 20))
            put(c, sp, x, y); _strap54(c, sp, x, y)


# ---------------------------------------------------------------------------------------- 55: high over his desk at dusk
def _plate55():
    def d(c):
        room_wall(c, "#8a6a8a", "#5a4a6a")
        wx0, wy0, wx1, wy1 = 90, 120, 990, 560
        city_sky(c, wx0, wy0, wx1, wy1, dusk=True)
        fr = skia.Op(rect_path(wx0 - 34, wy0 - 34, wx1 + 34, wy1 + 30), rect_path(wx0, wy0, wx1, wy1), skia.PathOp.kDifference_PathOp)
        inked(c, fr, "#d8c0c0", "#9a7a98", light=(0, -1), amt=10, ink=5)
        inked(c, rect_path((wx0 + wx1) / 2 - 12, wy0, (wx0 + wx1) / 2 + 12, wy1), "#d8c0c0", "#9a7a98", amt=6, ink=4)
        # dusk light thrown on the wall under the window
        light_shape(c, [(wx0, wy1 + 30), (wx1, wy1 + 30), (wx1 - 60, 980), (wx0 + 60, 980)], "#f8a878", 46)
        # the chair back behind him
        ch = rrect_path(300, 640, 780, 1300, 60)
        inked(c, ch, "#3e3a4e", "#28243a", light=(0, -1), amt=24, ink=6, rim="#f0a070")
    return bake(surface_img(d), "ok_modern_dusk")


def _desk55(c):
    # the desk seen from above: its near edge across the bottom, a closed notebook, a pencil, a lamp
    desk = poly([(-30, 1010), (W + 30, 1010), (W + 30, H), (-30, H)])
    grad_path(c, desk, (0, 1010), (0, 1500), ["#b07a58", "#8a5a44"])
    c.drawLine(-30, 1010, W + 30, 1010, P_ink(6))
    c.drawPath(poly([(-30, 1010), (W + 30, 1010), (W + 30, 1036), (-30, 1036)]), P_fill("#d09a70"))
    c.drawLine(-30, 1036, W + 30, 1036, P_ink(3.5))
    light_shape(c, [(120, 1036), (960, 1036), (1000, 1280), (80, 1280)], "#ffb880", 50)
    nb = poly([(380, 1110), (690, 1090), (706, 1250), (392, 1268)])
    inked(c, nb, "#3f78b8", "#2a4e80", light=(0, -1), amt=10, ink=5)
    c.drawLine(420, 1107, 432, 1265, P_ink(5, "#f4efe6"))
    pen = poly([(740, 1200), (900, 1150), (906, 1164), (746, 1214)])
    inked(c, pen, "#f3c13c", amt=0, ink=3.5)
    # lamp: base at the right, the arm, the head pointing down at the desk
    inked(c, oval(880, 1080, 80, 26), "#4a4a5a", "#2a2a3a", amt=8, ink=5)
    c.drawPath(smooth([(880, 1070), (930, 860), (840, 780)], False), P_ink(18)); c.drawPath(smooth([(880, 1070), (930, 860), (840, 780)], False), P_ink(10, "#5a5a6a"))
    head = poly([(780, 760), (880, 740), (860, 830), (740, 850)])
    inked(c, head, "#e8c45c", "#b88a2a", amt=10, ink=5)


def shot55(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p55", CC.src_key(_plate55, city_sky), _plate55)
    with L.camera(c, st):
        draw_plate(c, pl)
        sp = spr("modern", 1.6, (-.2, -1), "#ffc090", pose="c_lean", expression="curious", yaw=-10, pitch=-14, look=(0, -1),
                 mouth="soft", blink=blink(lf, 100, 50))
        put(c, sp, 540, 700 + breath(lf, 2.5, 110))
        _desk55(c)


# ---------------------------------------------------------------------------------------- 57: the balcony at golden hour
def _plate57():
    def d(c):
        # outside sky (golden hour) at the left, the palace wall with the open doors behind him
        vgrad(c, (0, 0, W, H), ["#f6a868", "#ffd090", "#ffe8b8"], [0, .5, 1])
        clouds(c, [(170, 220, 300, 70, 41)], lit="#ffd8b0", shd="#d08a88")
        wall = rect_path(240, -40, W + 40, 1060)
        grad_path(c, wall, (240, 0), (W, 0), ["#e8c49a", "#c89a78"])
        c.drawPath(wall, P_ink(6))
        # stone courses on the wall
        for y in range(40, 1060, 90):
            c.drawLine(240, y, W + 40, y, P_ink(2.5, "#a87a5a"))
        # the doorway: a tall arch, doors swung open
        ax0, ax1, atop, abot = 470, 950, 170, 1060
        arch = skia.Path(); arch.moveTo(ax0, abot); arch.lineTo(ax0, atop + 240)
        arch.arcTo(skia.Rect.MakeLTRB(ax0, atop, ax1, atop + 480), 180, 180, False); arch.lineTo(ax1, abot); arch.close()
        # inside: the warm hall, a floor, a long table, candles
        c.save(); c.clipPath(arch, doAntiAlias=True)
        vgrad(c, (ax0, atop, ax1, abot), ["#ffcf7a", "#f4a050", "#c86a3a"], [0, .6, 1])
        for i, x in enumerate((520, 640, 780, 900)):
            c.drawPath(rect_path(x, atop + 60, x + 40, abot - 260), P_fill("#d88a4a")); c.drawPath(rect_path(x, atop + 60, x + 40, abot - 260), P_ink(3))
        fl = poly([(ax0, abot - 260), (ax1, abot - 260), (ax1, abot), (ax0, abot)])
        grad_path(c, fl, (0, abot - 260), (0, abot), ["#c8603a", "#a84a34"])
        for k in range(6):
            c.drawLine(ax0, abot - 260 + k * 48, ax1, abot - 260 + k * 48, P_ink(2, "#8a3a2a"))
        tab = poly([(ax0 + 20, abot - 330), (ax1 - 20, abot - 330), (ax1 - 20, abot - 290), (ax0 + 20, abot - 290)])
        inked(c, tab, "#f4ece0", "#c8b8b8", amt=0, ink=3)
        c.drawPath(rect_path(ax0 + 20, abot - 290, ax1 - 20, abot - 250), P_fill("#8a3a2a")); c.drawPath(rect_path(ax0 + 20, abot - 290, ax1 - 20, abot - 250), P_ink(3))
        for x in range(ax0 + 50, ax1 - 30, 60):
            c.drawCircle(x, abot - 340, 12, P_fill("#e8a03a")); c.drawCircle(x, abot - 340, 12, P_ink(2.5))
        # a chandelier
        c.drawPath(oval(710, atop + 120, 120, 22), P_ink(8, "#e8b84a")); c.drawPath(oval(710, atop + 120, 120, 22), P_ink(2.5))
        for x in range(600, 830, 46):
            c.drawRect(skia.Rect.MakeXYWH(x - 5, atop + 84, 10, 30), P_fill("#fff4d6"))
            c.drawPath(oval(x, atop + 76, 6, 10), P_fill("#ffd060"))
        c.restore()
        c.drawPath(arch, P_ink(8))
        # the doors swung open (seen edge-on), carved wood
        for (x0, x1) in ((ax0 - 70, ax0), (ax1, ax1 + 70)):
            dpath = poly([(x0, atop + 200), (x1, atop + 240), (x1, abot), (x0, abot + 20)])
            inked(c, dpath, "#9a5a34", "#6a3a24", light=(-.7, -.6), amt=10, ink=5)
        # arch moulding
        mould = skia.Path(); mould.addArc(skia.Rect.MakeLTRB(ax0 - 30, atop - 30, ax1 + 30, atop + 510), 180, 180)
        c.drawPath(mould, P_ink(30)); c.drawPath(mould, P_ink(20, "#f0d8b0"))
        # the light pouring out of the door onto the balcony floor (flat shape, behind him)
        # balcony floor and balustrade
        fl = poly([(-30, 1060), (W + 30, 1060), (W + 30, H), (-30, H)])
        grad_path(c, fl, (0, 1060), (0, H), ["#e0b890", "#b08a70"])
        for i in range(-6, 12):
            c.drawLine(540 + i * 90, 1060, 540 + i * 300, H, P_ink(2.5, "#9a7458"))
        for y in (1120, 1210, 1330, 1480, 1670):
            c.drawLine(-30, y, W + 30, y, P_ink(2.5, "#9a7458"))
        light_shape(c, [(ax0, 1060), (ax1, 1060), (ax1 + 200, H), (ax0 - 40, H)], "#ffd890", 90)
        c.drawLine(-30, 1060, W + 30, 1060, P_ink(6))
        # balustrade on the left (the open air side): posts and a rail
        for x in range(-20, 250, 64):
            post = smooth([(x - 16, 1060), (x - 22, 960), (x - 12, 900), (x - 20, 830), (x + 20, 830), (x + 12, 900), (x + 22, 960), (x + 16, 1060)], k=.12)
            inked(c, post, "#f0dcc0", "#c09a80", light=(-.7, -.6), amt=8, ink=4)
        inked(c, rect_path(-30, 800, 260, 836), "#f4e4cc", "#c09a80", amt=6, ink=4.5)
    return bake(surface_img(d), "ok_hall_gold")


_PARTY = [("king_young", 590, 790, .22, "toast", "feast", -10), ("servant", 700, 800, .2, "tray", "neutral", 10),
          ("crowd_d", 800, 805, .2, "cheer", "cheer", 0), ("crowd_a", 880, 800, .2, "wave", "cheer", -20)]


def _rail57(c):
    """the balcony's balustrade rail in front of him (his hands rest on it), posts below it"""
    for x in range(-10, W + 40, 92):
        post = smooth([(x - 22, H + 20), (x - 30, 1460), (x - 16, 1380), (x - 26, 1250), (x + 26, 1250), (x + 16, 1380), (x + 30, 1460), (x + 22, H + 20)], k=.12)
        inked(c, post, "#f0dcc0", "#c09a80", light=(-.7, -.6), amt=10, ink=5)
    vgrad(c, (-30, 1250, W + 30, 1270), ["#a07a60", "#a07a60"])
    rail = rrect_path(-30, 1170, W + 30, 1252, 14)
    inked(c, rail, "#f6e6cc", "#c8a084", light=(-.4, -.9), amt=14, ink=6, rim="#fff4dc")


def shot57(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p57", CC.src_key(_plate57), _plate57)
    d = cur(st, "modern", "balcony_34L")
    with L.camera(c, st):
        draw_plate(c, pl)
        # the party inside, small, lit from the hall; a little bounce on twos
        for i, (nm, x, y, s, pose, ex, yw) in enumerate(_PARTY):
            bob = 4 * abs(math.sin((lf // 2) * 2 * .18 + i * 1.3))
            put(c, spr(nm, s, (0, -1), "#fff0c8", pose=pose, expression=ex, yaw=yw, full=True), x, y - bob)
        b57 = bl(st, "modern") if actor(st, "modern").get("drawing_b") == "turn_to_doors" else 0.0
        if d == "turn_to_doors" or b57 >= .5:
            t = 8.0 if st.get("beats") else lf - swap_lf(st, "modern", "turn_to_doors", 73)
            sp = spr("modern", 1.5, (.8, -.5), "#ffd890", pose="c_rail", expression="smile", yaw=34, look=(1, -.4), mouth="soft")
            x = 380 + 6 * (1 - ease_io(t / 8.0))
        else:
            sp = spr("modern", 1.5, (.8, -.5), "#ffd890", pose="c_rail", expression="smile", yaw=-22, look=(-.2, 0),
                     blink=blink(lf, 100, 30))
            x = 380
        y = 680 + breath(lf, 2)
        put(c, sp, x, y)
        _rail57(c)
        clipped_sprite(c, sp, x, y, [(x - 170 * 1.5, y + 336 * 1.5, 48), (x + 150 * 1.5, y + 336 * 1.5, 48)])


# ---------------------------------------------------------------------------------------- 59: frame 1's camera, the workbench at sunrise
def _plate59():
    def d(c):
        # the half-built house behind him: timber frame against the sunrise sky; the light from the top
        vgrad(c, (0, 0, W, H), ["#ffe6a8", "#ffc888", "#f0a878", "#c89a90"], [0, .25, .55, 1])
        clouds(c, [(180, 150, 320, 70, 51), (900, 300, 260, 60, 52)], lit="#fff0d0", shd="#e0a088")
        # a far green hill with the palace
        hill = smooth([(-40, 900), (200, 640), (520, 560), (820, 640), (1120, 860), (1120, 1100), (-40, 1100)], k=.18)
        grad_path(c, hill, (0, 560), (0, 1000), ["#8ac860", "#5a9a48"]); c.drawPath(hill, P_ink(5))
        # timber frame: posts and beams of the house he is building (inked wood)
        for x in (90, 330, 760, 990):
            inked(c, rect_path(x - 22, 380, x + 22, 1300), "#d8a868", "#9a6a3a", light=(-.2, -1), amt=10, ink=5, rim="#fff0c0")
        for y in (380, 700):
            inked(c, rect_path(40, y - 20, 1040, y + 20), "#d8a868", "#9a6a3a", light=(-.2, -1), amt=8, ink=5, rim="#fff0c0")
        brace = poly([(110, 690), (130, 670), (320, 400), (300, 420)]); inked(c, brace, "#d8a868", "#9a6a3a", amt=0, ink=4)
        brace = poly([(970, 690), (950, 670), (780, 400), (800, 420)]); inked(c, brace, "#d8a868", "#9a6a3a", amt=0, ink=4)
        # the sunrise pouring from the top: flat warm shapes behind him
        light_shape(c, [(260, -20), (820, -20), (980, 1300), (100, 1300)], "#fff4c8", 70)
        light_shape(c, [(400, -20), (680, -20), (760, 1300), (320, 1300)], "#fffbe8", 60)
    return bake(surface_img(d), "ok_island_last")


def _bench59(c, lf):
    # the workbench in the foreground and the plank he presses into place (frame 1's dough counter)
    top = poly([(-40, 1140), (W + 40, 1140), (W + 40, 1230), (-40, 1230)])
    inked(c, top, "#c89060", "#8a5a3a", light=(0, -1), amt=0, ink=6)
    c.drawPath(poly([(-40, 1230), (W + 40, 1230), (W + 40, H), (-40, H)]), P_fill("#8a5a3a")); c.drawLine(-40, 1230, W + 40, 1230, P_ink(6))
    for x in range(-40, W + 40, 140):
        c.drawLine(x, 1240, x, H, P_ink(3, "#6a4028"))
    plank = poly([(150, 1110), (930, 1100), (950, 1180), (140, 1194)])
    inked(c, plank, "#f0c888", "#b8864a", light=(0, -1), amt=12, ink=6, rim="#fff4d0")
    for (a, b) in ((220, 1140), (500, 1134), (760, 1128)):
        c.drawPath(oval(a, b, 34, 6), P_ink(2.5, "#b8864a"))
    # nails, a hammer, a pencil
    for x in (180, 905):
        c.drawCircle(x, 1150, 6, P_fill("#8a8a9a")); c.drawCircle(x, 1150, 6, P_ink(2.5))
    # sawdust in the light (floating specks, slow)
    rnd = np.random.default_rng(9)
    for i in range(26):
        x = rnd.uniform(200, 880); y0 = rnd.uniform(200, 1000)
        y = (y0 + lf * rnd.uniform(.3, .8)) % 1000 + 150
        if 480 < y < 820 and 330 < x < 720: continue          # keep specks off his face
        r = rnd.uniform(2.5, 5)
        c.drawCircle(x + 8 * math.sin(lf * .03 + i), y, r, P_fill("#fff6d8", 220))


def shot59(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p59", CC.src_key(_plate59), _plate59)
    d = cur(st, "modern", "work_plank_34L")
    t_sw = swap_lf(st, "modern", "look_up_smile", 34)
    with L.camera(c, st):
        draw_plate(c, pl)
        x, y = 520, 640
        b59 = bl(st, "modern") if actor(st, "modern").get("drawing_b") == "look_up_smile" else (1.0 if d == "look_up_smile" else 0.0)
        if b59 > 0 or d == "look_up_smile":
            t = max(0.0, min(1.0, b59)) if st.get("beats") else ease_io((lf - t_sw) / 10.0)
            pitch = round(10 - 24 * t, 0)
            pitch = int(pitch / 4) * 4
            ex = "warm" if t >= .5 else "calm"
            sp = spr("modern", 1.65, (0, -1), "#fff0b8", pose="c_press", expression=ex, yaw=-20, pitch=pitch, look=(0, -1), prop=False)
        else:
            press = 2 * abs(math.sin(lf * .09))
            sp = spr("modern", 1.65, (0, -1), "#fff0b8", pose="c_press", expression="calm", yaw=-20, pitch=12, look=(0, .9), prop=False)
            y += press
        put(c, sp, x, y)
        _bench59(c, lf)
        # the ball hands come back over the plank (clip the same sprite to the hands)
        hx = [(-110, 330), (112, 334)]
        discs = [(x + hx_ * 1.65, y + hy * 1.65 + 4 * 1.65, 46) for hx_, hy in hx]
        clipped_sprite(c, sp, x, y, discs)



# ================================================================================================ the sea and the boat (11, 14, 15, 44, 45)
NIGHT = dict(sun=S.norm((-.35, .42, 1.0)), sun_col=S.hexf("#c8d4f4") * .8, zen=S.hexf("#2a2e5e"), mid=S.hexf("#4a4a82"),
             hor=S.hexf("#9a7a9e"), glow=S.hexf("#eef0ff"), amb=S.hexf("#5a5e8e"), sea=S.hexf("#26345e"), sea_far=S.hexf("#6a6290"),
             cloud=("#6a6a9a", "#3e3e6a", "#d0d8f4"))
WOOD, WOOD_SH, WOOD_LT = "#a8744a", "#6a4430", "#d0a070"


def boat_inside(c, apex, y_floor, thwart=None, light=(-.6, -.8), rim=None, night=False, wood=(WOOD, WOOD_SH, WOOD_LT)):
    """the inside of a rowing boat seen from a seat: two gunwales running from the bottom corners to the bow (or stern) at
    `apex`, the floor boards between them converging there, and a thwart (seat plank) across at y = thwart"""
    w, wsh, wlt = wood
    ax, ay = apex
    floor = poly([(-200, H + 40), (ax - 30, ay), (ax + 30, ay), (W + 200, H + 40)])
    grad_path(c, floor, (0, ay), (0, H), [K.shade(w, .7), K.shade(w, .5)])
    for k in range(-5, 6):
        c.drawLine(ax + k * 8, ay, ax + k * 260, H + 40, P_ink(3, K.shade(w, .38)))
    # ribs across the floor
    for t in (.18, .36, .58, .82):
        y = ay + (H - ay) * t
        hw = 40 + (W * .9) * t
        c.drawPath(smooth([(ax - hw, y + 30 * t), (ax, y), (ax + hw, y + 30 * t)], False), P_ink(14 * t + 4))
        c.drawPath(smooth([(ax - hw, y + 30 * t), (ax, y), (ax + hw, y + 30 * t)], False), P_ink(8 * t + 2, wlt))
    for sd in (-1, 1):
        ex = -200 if sd < 0 else W + 200
        g = poly([(ex, H + 60), (ax + sd * 18, ay - 10), (ax + sd * 42, ay + 4), (ex + sd * 240, H + 60)])
        inked(c, g, w, wsh, light=light, amt=16, ink=6, rim=rim)
        c.drawPath(smooth([(ex + sd * 120, H + 60), (ax + sd * 30, ay - 2)], False), P_ink(3, wlt))
    if thwart is not None:
        th = poly([(-40, thwart), (W + 40, thwart - 10), (W + 40, thwart + 70), (-40, thwart + 80)])
        inked(c, th, wlt, w, light=light, amt=14, ink=6, rim=rim)
        c.drawPath(poly([(-40, thwart + 80), (W + 40, thwart + 70), (W + 40, thwart + 100), (-40, thwart + 110)]), P_fill(wsh))
        c.drawLine(-40, thwart + 110, W + 40, thwart + 100, P_ink(5))
        for x in (120, 960):
            c.drawCircle(x, thwart + 34, 7, P_fill("#5a5a6a")); c.drawCircle(x, thwart + 34, 7, P_ink(2.5))


# ---------------------------------------------------------------------------------------- 44: the young king close in the bow, sunrise behind
CLOUDS44 = [(170, 250, 380, 90, 61), (900, 150, 300, 72, 62), (820, 560, 230, 52, 63)]


def _plate44():
    SK = dict(S.SKIES["sunrise"]); SK["sun"] = S.norm((.34, .2, 1.0))
    cam = S.Cam((0, 1.3, 0), yaw=0, pitch=3, f=1000)
    pl = S.outdoor(cam, SK, clouds=CLOUDS44, sun_r=86)
    img = plate_img(pl)
    def d(c):
        c.drawImage(img, 0, 0)
        boat_inside(c, (560, 1010), 1010, thwart=1170, light=(.3, -1), rim="#ffe8b8")
    return bake(surface_img(d), "ok_sea_sunrise")


def shot44(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p44", CC.src_key(_plate44, boat_inside, str(S.SKIES["sunrise"]), CLOUDS44), _plate44)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        y = 660 + breath(lf, 2.2)
        sp = spr("young_king", 1.9, (.35, -1), "#fff2c8", pose="calm", expression="warm", yaw=-22, look=(-.1, 0), blink=blink(lf, 90, 20))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-50, -50, W + 50, 1175)); put(c, sp, 520, y); c.restore()
        # the thwart he sits behind (redrawn over the cloak hem)
        th = poly([(-40, 1170), (W + 40, 1160), (W + 40, 1240), (-40, 1250)])
        inked(c, th, WOOD_LT, WOOD, light=(.3, -1), amt=14, ink=6, rim="#ffe8b8")


# ---------------------------------------------------------------------------------------- 45: profile at the stern, the palace far behind
CLOUDS45 = [(260, 200, 400, 92, 71), (900, 300, 300, 70, 72)]


def far_palace(c, x, y, s=1.0, lit=True):
    """the kingdom on its hill across the water: a soft green-violet hill, the palace with towers, windows still lit gold"""
    hill = smooth([(x - 330 * s, y + 210 * s), (x - 200 * s, y + 60 * s), (x - 40 * s, y + 10 * s), (x + 130 * s, y + 40 * s),
                   (x + 340 * s, y + 200 * s), (x + 340 * s, y + 240 * s), (x - 330 * s, y + 240 * s)], k=.18)
    grad_path(c, hill, (0, y), (0, y + 220 * s), ["#a8b088", "#8a8a8a"]); c.drawPath(hill, P_ink(3.5))
    # town roofs at the foot of the hill
    for i in range(9):
        hx = x - 260 * s + i * 62 * s; hy = y + 190 * s - (i % 3) * 8 * s
        b = poly([(hx - 22 * s, hy + 20 * s), (hx - 22 * s, hy), (hx, hy - 16 * s), (hx + 22 * s, hy), (hx + 22 * s, hy + 20 * s)])
        c.drawPath(b, P_fill(["#d8a088", "#c89080", "#e0b090"][i % 3])); c.drawPath(b, P_ink(2.2))
    # the palace
    body = poly([(x - 90 * s, y + 30 * s), (x - 90 * s, y - 40 * s), (x + 90 * s, y - 40 * s), (x + 90 * s, y + 30 * s)])
    inked(c, body, "#f4e2c4", "#c8a8a8", light=(.6, -.8), amt=10 * s, ink=3)
    for tx in (-90, 0, 90):
        tw = 22 * s; ty = y - (120 if tx == 0 else 90) * s
        t_ = poly([(x + tx * s - tw, y + 30 * s), (x + tx * s - tw, ty), (x + tx * s + tw, ty), (x + tx * s + tw, y + 30 * s)])
        inked(c, t_, "#f4e2c4", "#c8a8a8", light=(.6, -.8), amt=6 * s, ink=3)
        cone = poly([(x + tx * s - tw * 1.3, ty), (x + tx * s + tw * 1.3, ty), (x + tx * s, ty - 46 * s)])
        inked(c, cone, "#c42a3c", "#7a1a2a", amt=4 * s, ink=3)
        if lit:
            c.drawRect(skia.Rect.MakeXYWH(x + tx * s - 7 * s, ty + 18 * s, 14 * s, 18 * s), P_fill("#ffd04a"))
    if lit:
        for wx in (-60, -30, 30, 60):
            c.drawRect(skia.Rect.MakeXYWH(x + wx * s - 7 * s, y - 20 * s, 14 * s, 20 * s), P_fill("#ffd04a"))
            c.drawRect(skia.Rect.MakeXYWH(x + wx * s - 7 * s, y - 20 * s, 14 * s, 20 * s), P_ink(1.8))


def _plate45():
    SK = dict(S.SKIES["sunrise"]); SK["sun"] = S.norm((.7, .16, 1.0))
    cam = S.Cam((0, 1.6, 0), yaw=0, pitch=12, f=1000)
    pl = S.outdoor(cam, SK, clouds=CLOUDS45, sun_r=80)
    img = plate_img(pl)
    hz = 960 + 1000 * math.tan(math.radians(12))
    def d(c):
        c.drawImage(img, 0, 0)
        far_palace(c, 300, hz - 205, 1.0)
        c.drawLine(-10, hz, W + 10, hz, P_ink(4))
        # the wake behind the stern: two long white curves widening toward us
        rnd = np.random.default_rng(45)
        for i in range(70):
            t = rnd.uniform(0, 1) ** 1.6
            sd = -1 if i % 2 else 1
            cxw = 640 + sd * (30 + 520 * t) + rnd.uniform(-30, 30) * t
            cyw = hz + 30 + (H - hz) * t
            wl = 14 + 90 * t
            c.drawPath(oval(cxw, cyw, wl, 3 + 6 * t, -sd * 18), P_fill("#f4f2ea", 230))
        # the stern: its post rising at the bottom right, the gunwale running off the bottom
        g = poly([(260, H + 40), (760, 1180), (1120, 1100), (1120, H + 40)])
        inked(c, g, WOOD, WOOD_SH, light=(.7, -.7), amt=20, ink=6, rim="#ffe8b8")
        post = smooth([(820, 1240), (850, 1060), (900, 980), (950, 1000), (920, 1090), (900, 1240)], k=.15)
        inked(c, post, WOOD_LT, WOOD, light=(.7, -.7), amt=14, ink=6)
        for t in (.3, .6):
            c.drawLine(260 + 500 * t, H + 40 - (H + 40 - 1180) * t, 1120, 1100 + (H - 1100) * t, P_ink(3, WOOD_SH))
    return bake(surface_img(d), "ok_sea_sunrise")


def shot45(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p45", CC.src_key(_plate45, far_palace, str(S.SKIES["sunrise"]), CLOUDS45), _plate45)
    d = cur(st, "young_king", "profile_look_back")
    soft = d == "profile_soft"
    sb = max(0.0, min(1.0, bl(st, "young_king"))) if actor(st, "young_king").get("drawing_b") == "profile_soft" else (1.0 if soft else 0.0)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        sp = spr("young_king", 1.4, (.8, -.6), "#fff2c8", pose="calm", expression="calm" if soft else "warm", yaw=-60,
                 look=(-1, round(.6 * sb, 1)), mouth=talk(f, .6), blink=a_blink(st, "young_king", lf, 80, 10))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-50, -50, W + 50, 1135)); put(c, sp, 760, 700 + breath(lf, 2)); c.restore()
        # the stern gunwale he sits behind (redrawn over the cloak)
        g = poly([(440, 1160), (1120, 1120), (1120, 1230), (440, 1270)])
        inked(c, g, WOOD_LT, WOOD, light=(.7, -.7), amt=14, ink=6, rim="#ffe8b8")


# ---------------------------------------------------------------------------------------- night: 14 (wide) and 15 (the boatman close)
CLOUDS_N = [(220, 230, 380, 86, 81), (860, 360, 300, 66, 82)]


def _night_plate(cam, clouds=CLOUDS_N, sun_r=60, at=(0.0, 0.0), moon=(-.3, .2, 1.0)):
    isl = S.Island("wild", at=at)
    SK = dict(NIGHT); SK["sun"] = S.norm(moon)
    pl = S.outdoor(cam, SK, islands=[isl], clouds=clouds, sun_r=sun_r)
    return pl


def _plate14():
    cam = S.Cam((-14, 3.0, -360), yaw=0, pitch=-4.8, f=2300)
    pl = _night_plate(cam, moon=(.2, .2, 1.0), sun_r=70)
    return bake(plate_img(pl), "ok_beach_moon")


def boat_toward(c, x, y, s, lantern=True, oars=0.0):
    """the rowing boat seen bow-on, coming toward us, small: hull V, gunwale ring, two oars out to the sides"""
    hull = smooth([(x - 70 * s, y - 20 * s), (x + 70 * s, y - 20 * s), (x + 40 * s, y + 40 * s), (x, y + 60 * s), (x - 40 * s, y + 40 * s)], k=.12)
    inked(c, hull, WOOD, WOOD_SH, light=(-.4, -.9), amt=10 * s, ink=4)
    c.drawPath(smooth([(x - 70 * s, y - 20 * s), (x, y - 6 * s), (x + 70 * s, y - 20 * s)], False), P_ink(5)); 
    c.drawPath(smooth([(x - 70 * s, y - 20 * s), (x, y - 6 * s), (x + 70 * s, y - 20 * s)], False), P_ink(3, WOOD_LT))
    for sd in (-1, 1):
        a = math.radians(14 + 18 * oars)
        ox, oy = x + sd * 60 * s, y - 14 * s
        ex, ey = ox + sd * 150 * s * math.cos(a), oy + 70 * s * math.sin(a)
        c.drawLine(ox, oy, ex, ey, P_ink(8)); c.drawLine(ox, oy, ex, ey, P_ink(4, WOOD_LT))
        c.drawPath(oval(ex + sd * 12 * s, ey + 4 * s, 20 * s, 8 * s, sd * 20), P_fill(WOOD_LT)); c.drawPath(oval(ex + sd * 12 * s, ey + 4 * s, 20 * s, 8 * s, sd * 20), P_ink(3))
        c.drawPath(oval(ex + sd * 14 * s, ey + 14 * s, 30 * s, 6 * s), P_ink(3, "#c8d0ee"))
    c.drawPath(smooth([(x - 90 * s, y + 50 * s), (x, y + 72 * s), (x + 90 * s, y + 50 * s)], False), P_ink(4, "#c8d0ee"))


def shot14(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p14", CC.src_key(_plate14, _night_plate, str(NIGHT), CLOUDS_N), _plate14, kit=True)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        y = 1000 + 1.5 * math.sin(lf * .1)
        s = 1.0 + lf * .0015
        ph = ((lf // 3) % 3) / 2.0
        # the boatman (small, three-quarter front, rowing toward us), lantern the only warm point
        sp = spr("boatman", .19 * s, (-.4, -.9), "#c8d4f4", pose="c_oar", expression="sad", yaw=18, prop=False)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, y - 4 * s)); put(c, sp, 540, y - 60 * s); c.restore()
        boat_toward(c, 540, y, s, oars=ph)
        # lantern on its pole at the stern behind him
        lx, ly = 590, y - 96 * s
        c.drawLine(585, y - 20 * s, lx, ly, P_ink(5)); c.drawLine(585, y - 20 * s, lx, ly, P_ink(2.5, WOOD))
        radial(c, lx, ly + 12, 46, [("#ffd890", 120), ("#ffd890", 0)])
        c.drawPath(rrect_path(lx - 9, ly, lx + 9, ly + 22, 4), P_fill("#ffd87a")); c.drawPath(rrect_path(lx - 9, ly, lx + 9, ly + 22, 4), P_ink(2.5))


def _plate15():
    cam = S.Cam((0, 1.5, -330), yaw=-14, pitch=6, f=1100)
    pl = _night_plate(cam, clouds=[(250, 180, 360, 80, 83), (900, 300, 280, 62, 84)], sun_r=54, moon=(.2, .5, 1.0))
    img = plate_img(pl)
    def d(c):
        c.drawImage(img, 0, 0)
        boat_inside(c, (520, 1060), 1060, thwart=None, light=(-1, -.3), rim="#ffc878")
    return bake(surface_img(d), "ok_beach_moon")


def shot15(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p15", CC.src_key(_plate15, _night_plate, boat_inside, str(NIGHT)), _plate15, kit=True)
    ph = math.sin(lf * 2 * math.pi / 96)             # the slow row stroke
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        # the lantern at the left on its pole, its warm light falling on him (flat light shape behind him)
        lx, ly = 220, 520 + .8 * math.sin(lf * .07)
        radial(c, lx, ly + 30, 300, [("#ffc070", 90), ("#ffc070", 0)])
        c.drawLine(130, 1300, 200, ly - 60, P_ink(12)); c.drawLine(130, 1300, 200, ly - 60, P_ink(6, WOOD))
        c.drawLine(200, ly - 60, lx, ly - 30, P_ink(6))
        lp = rrect_path(lx - 34, ly - 30, lx + 34, ly + 56, 10)
        inked(c, lp, "#ffd87a", "#e8a040", light=(1, 0), amt=8, ink=5)
        for xx in (lx - 12, lx + 12): c.drawLine(xx, ly - 30, xx, ly + 56, P_ink(3))
        inked(c, poly([(lx - 40, ly - 30), (lx + 40, ly - 30), (lx, ly - 62)]), "#5a4a4a", amt=0, ink=4)
        x, y = 600 + 6 * ph, 680 + 4 * ph
        sp = spr("boatman", 1.65, (-1, -.35), "#ffc878", pose="c_oar", expression="kind", yaw=24, look=(-.2, .3), prop=False,
                 blink=blink(lf, 100, 40))
        put(c, sp, x, y)
        # the oar shaft across the lower frame (never raised), then his ball hands back over it
        hx1, hy1 = x - 120 * 1.65, y + 270 * 1.65
        hx2, hy2 = x + 120 * 1.65, y + 250 * 1.65   # (the hanky stack sits at the far right of the bench, clear of this hand)
        a = (hy2 - hy1) / (hx2 - hx1)
        sx0, sx1 = -60, W + 60
        shaft = [(sx0, hy1 + a * (sx0 - hx1)), (sx1, hy1 + a * (sx1 - hx1))]
        c.drawLine(*shaft[0], *shaft[1], P_ink(40)); c.drawLine(*shaft[0], *shaft[1], P_ink(28, "#c89060"))
        c.drawLine(shaft[0][0], shaft[0][1] - 6, shaft[1][0], shaft[1][1] - 6, P_ink(6, "#e8b880"))
        clipped_sprite(c, sp, x, y, [(hx1, hy1 + 8, 52), (hx2, hy2 + 8, 52)])
        # the hanky stack on the bench beside him, the empty bow seat
        bench = poly([(-40, 1190), (W + 40, 1170), (W + 40, 1250), (-40, 1270)])
        inked(c, bench, WOOD_LT, WOOD, light=(-1, -.3), amt=12, ink=6, rim="#ffc878")
        c.drawPath(poly([(-40, 1270), (W + 40, 1250), (W + 40, 1280), (-40, 1300)]), P_fill(WOOD_SH))
        X = K.Ctx(1.0)
        c.save(); c.translate(960, 1170); c.scale(1.5, 1.5); K.draw_hanky(c, X, 0, 0, 1.0, 6); c.restore()


# ---------------------------------------------------------------------------------------- 11: straight down on the sea at dusk
def _plate11():
    def d(c):
        # the sea from high: deep violet-blue lower, the warm dusk reflection toward the shore at the top
        vgrad(c, (0, 0, W, H), ["#e89a7a", "#a87a9a", "#5a5a8a", "#2e3e6a"], [0, .22, .55, 1])
        # long outlined swells: soft lighter crests with an ink line on their lee side
        rnd = np.random.default_rng(11)
        for i in range(22):
            y0 = 380 + i * 72 + rnd.uniform(-14, 14)
            amp = rnd.uniform(10, 22); ph = rnd.uniform(0, 6)
            pts = [(x, y0 + amp * math.sin(x * .006 + ph) + 8 * math.sin(x * .017 + i)) for x in range(-40, W + 80, 60)]
            band = pts + [(x, y + 16) for x, y in pts[::-1]]
            c.drawPath(poly(band), P_fill("#ffffff", 22 if y0 > 900 else 30))
            c.drawPath(smooth(pts, False), P_ink(3, "#24305a", 200))
        # the kingdom's shore at the top: sand, a harbour wall, roofs and the palace with lit windows
        shore = smooth([(-40, 300), (200, 330), (520, 300), (820, 340), (1120, 310), (1120, -40), (-40, -40)], k=.16)
        grad_path(c, shore, (0, 0), (0, 340), ["#8a6a7a", "#b88a7a"]); c.drawPath(shore, P_ink(5))
        sand = smooth([(-40, 300), (200, 330), (520, 300), (820, 340), (1120, 310), (1120, 280), (820, 305), (520, 268), (200, 296), (-40, 268)], k=.16)
        c.drawPath(sand, P_fill("#e8c0a0")); c.drawPath(sand, P_ink(3))
        for i in range(16):
            hx = 40 + i * 66; hy = 120 + (i * 37 % 5) * 26
            r = rrect_path(hx - 24, hy - 18, hx + 24, hy + 18, 4)
            inked(c, r, ["#c8604a", "#b8504a", "#d8805a"][i % 3], amt=5, ink=2.5)
            c.drawLine(hx - 24, hy, hx + 24, hy, P_ink(2))
            if i % 2 == 0:
                c.drawCircle(hx + 30, hy + 22, 5, P_fill("#ffd060"))
        pal = rrect_path(430, 20, 650, 140, 8)
        inked(c, pal, "#f0d8c0", "#b89aa8", amt=8, ink=3.5)
        for tx in (440, 540, 640):
            c.drawCircle(tx, 40, 26, P_fill("#c42a3c")); c.drawCircle(tx, 40, 26, P_ink(3))
        for wx in range(460, 640, 30):
            c.drawRect(skia.Rect.MakeXYWH(wx, 90, 12, 14), P_fill("#ffd04a"))
        # the quay
        inked(c, poly([(560, 300), (600, 300), (600, 420), (560, 420)]), "#b8a090", amt=0, ink=3)
        # the far island: a dark jungle hump at the right edge
        isl = smooth([(1120, 1240), (980, 1200), (900, 1100), (930, 980), (1000, 900), (1120, 880)], k=.2)
        inked(c, isl, "#2e4a3e", "#1e3028", light=(-.6, -.8), amt=18, ink=5)
        rnd2 = np.random.default_rng(3)
        for i in range(9):
            cx, cy = 980 + rnd2.uniform(-20, 100), 920 + i * 34
            inked(c, oval(cx, cy, 44, 34), "#35594a", "#1e3028", light=(-.6, -.8), amt=8, ink=3)
    return bake(surface_img(d), "ok_sea_dusk")


def boat_top(c, x, y, s=1.0, ang=0.0, back=True, front=True):
    """the boat from straight above: a pointed hull (bow DOWN the frame), its inside, two thwarts"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    hull = smooth([(0, -150), (58, -110), (66, 0), (40, 110), (0, 150), (-40, 110), (-66, 0), (-58, -110)], k=.16)
    inner = smooth([(0, -130), (44, -100), (52, 0), (30, 100), (0, 128), (-30, 100), (-52, 0), (-44, -100)], k=.16)
    if back:
        inked(c, hull, WOOD, WOOD_SH, light=(-.6, -.8), amt=8, ink=5)
        c.drawPath(inner, P_fill("#7a5038")); c.drawPath(inner, P_ink(3.5))
        for yy in (-70, 50):
            c.drawPath(rect_path(-50, yy - 10, 50, yy + 10), P_fill(WOOD_LT)); c.drawPath(rect_path(-50, yy - 10, 50, yy + 10), P_ink(3))
    if front:
        c.drawPath(skia.Op(hull, inner, skia.PathOp.kDifference_PathOp), P_fill(WOOD_LT))
        c.drawPath(hull, P_ink(5)); c.drawPath(inner, P_ink(3.5))
    c.restore()


def shot11(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p11", CC.src_key(_plate11), _plate11)
    d = cur(st, "k1", "boat_hunched_cry")
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        bx, by = 540, 900 + (float(chan(st, "boat", "dy", 0.0)) * -.6 if st.get("beats") else lf * .25)
        # the wake: two white lines from the stern back toward the kingdom
        for sd in (-1, 1):
            pts = [(bx + sd * 30, by - 140), (bx + sd * 70, by - 320), (bx + sd * 150, by - 560), (bx + sd * 260, 330)]
            c.drawPath(smooth(pts, False), P_ink(14, "#f4f0f4", 200)); c.drawPath(smooth(pts, False), P_ink(4, "#24305a", 160))
        c.drawPath(smooth([(bx - 90, by + 150), (bx, by + 186), (bx + 90, by + 150)], False), P_ink(6, "#f4f0f4", 220))
        # oars out to the sides (3 drawings on threes)
        ph = (lf // 3) % 3
        for sd in (-1, 1):
            a = math.radians([-18, 0, 18][ph])
            ox, oy = bx + sd * 50, by - 70
            ex, ey = ox + sd * 150 * math.cos(a), oy + 150 * math.sin(a)
            c.drawLine(ox, oy, ex, ey, P_ink(11)); c.drawLine(ox, oy, ex, ey, P_ink(6, WOOD_LT))
            c.drawPath(oval(ex + sd * 14, ey, 26, 10, math.degrees(a) * sd), P_fill(WOOD_LT)); c.drawPath(oval(ex + sd * 14, ey, 26, 10, math.degrees(a) * sd), P_ink(3))
        boat_top(c, bx, by, 1.0, back=True, front=False)
        # the boatman at the stern (top), K1 in the bow (bottom), both faces turned up to us
        clip = smooth([(0, -130), (44, -100), (52, 0), (30, 100), (0, 128), (-30, 100), (-52, 0), (-44, -100)], k=.16)
        clip.offset(bx, by)
        c.save(); c.clipPath(clip, doAntiAlias=True)
        put(c, spr("boatman", .3, (-.6, -.8), "#ffc8a0", pose="c_oar", expression="sad", yaw=10, pitch=-18, prop=False), bx, by - 70)
        if d == "boat_wail":
            put(c, spr("king_fat", .3, (-.6, -.8), "#ffc8a0", pose="c_hunch", expression="crying", yaw=-10, pitch=-20), bx, by + 48)
        else:
            put(c, spr("king_fat", .3, (-.6, -.8), "#ffc8a0", pose="c_hunch", expression="beg", yaw=-10, pitch=-8), bx, by + 52)
        c.restore()
        boat_top(c, bx, by, 1.0, back=False, front=True)
        if d == "boat_wail":   # tears spraying sideways (white specks with ink)
            t = lf - swap_lf(st, "k1", "boat_wail", 52)
            for i, (dx, dy) in enumerate(((-1, -.4), (1, -.4), (-1.2, .1), (1.2, .1))):
                r = 6 + 10 * ((t + i * 5) % 20) / 20.0
                px, py = bx + dx * (40 + 4 * ((t + i * 5) % 20)), by + 40 + dy * 30
                c.drawCircle(px, py, 6, P_fill("#e8f6ff")); c.drawCircle(px, py, 6, P_ink(2.5))



# ================================================================================================ the island (12, 13, 46-49, 51, 52, 58)
import jungle_king as JK
import lookdev_king2 as LK2
from lookdev_king import fig_at, HEAD_M


def bow_out(c, prow=(250, 1030), right_y=1090, water_y=1250, light=(-.6, -.8), rim=None, wood=(WOOD, WOOD_SH, WOOD_LT), sea="#3a4a7a"):
    """the boat's bow seen from the water just in front of it: the gunwale running from the prow (left) to the right edge, the
    planked hull below to the waterline, a curled prow post at the left, a white waterline. Figures sit BEHIND it."""
    w, wsh, wlt = wood
    px, py = prow
    hull = smooth([(px, py), (px + 300, py + 30), (W + 60, right_y), (W + 60, water_y + 50), (px + 340, water_y + 20), (px + 30, water_y - 60)], k=.12)
    grad_path(c, hull, (0, py), (0, water_y + 40), [w, K.shade(w, .55)])
    c.save(); c.clipPath(hull, doAntiAlias=True)
    for k in range(1, 5):
        t = k / 5.0
        c.drawPath(smooth([(px + 20 * t, py + (water_y - 60 - py) * t), (px + 330, py + 30 + (water_y - 10 - py - 30) * t),
                           (W + 60, right_y + (water_y + 50 - right_y) * t)], False), P_ink(3.5, K.shade(w, .4)))
    if rim:
        q = skia.Path(hull); q.offset(-light[0] * 8, -light[1] * 8)
        d = skia.Op(hull, q, skia.PathOp.kDifference_PathOp)
        if d: c.drawPath(d, P_fill(rim))
    stripe = smooth([(px, py + 26), (px + 300, py + 54), (W + 60, right_y + 26), (W + 60, right_y + 44), (px + 300, py + 72), (px, py + 44)], k=.1)
    c.drawPath(stripe, P_fill("#e0a83a")); c.drawPath(stripe, P_ink(2.5))
    c.restore()
    c.drawPath(hull, P_ink(6))
    gun = smooth([(px - 10, py - 6), (px + 300, py + 22), (W + 60, right_y - 6)], False)
    c.drawPath(gun, P_ink(26)); c.drawPath(gun, P_ink(14, wlt))
    post = smooth([(px + 10, py + 40), (px - 20, py - 60), (px - 10, py - 150), (px + 40, py - 180), (px + 64, py - 140), (px + 34, py - 120)], False)
    c.drawPath(post, P_ink(34)); c.drawPath(post, P_ink(20, "#e0a83a"))
    c.drawPath(smooth([(px - 40, water_y - 40), (px + 340, water_y + 26), (W + 60, water_y + 56)], False), P_ink(10, "#eef2f6"))
    c.drawPath(smooth([(px - 40, water_y - 40), (px + 340, water_y + 26), (W + 60, water_y + 56)], False), P_ink(3, sea))


def birds(c, pts, s=1.0, col="#f4f0f4", t=0.0):
    for i, (x, y) in enumerate(pts):
        f_ = (int(t / 6) + i) % 2
        a = 16 * s if f_ else -8 * s
        b = smooth([(x - 22 * s, y - a), (x - 8 * s, y - 2), (x, y + 4 * s), (x + 8 * s, y - 2), (x + 22 * s, y - a)], False)
        c.drawPath(b, P_ink(7 * s + 2)); c.drawPath(b, P_ink(4 * s, col))


# ---------------------------------------------------------------------------------------- 12: low from the waterline, the jungle looms
def _plate12():
    pl = JK.jungle_plate(JK.cam())
    JK.dress_jungle(pl, seed=3, prow=False, eyes=False, moon=(820, 150, 52))
    img = plate_img(pl)
    def d(c):
        c.drawImage(img, 0, 0)
        # lift the near-black interior a little (dusky violet-brown, under the figure only by construction)
        c.drawRect(skia.Rect.MakeLTRB(0, 800, W, 1140), skia.Paint(BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeLinear(
            [(0, 800), (0, 1140)], [C("#3a2a40", 0), C("#3a2a40", 255), C("#2a2238", 255)], [0, .5, 1])))
    return bake(surface_img(d), "ok_jungle_gloom")


def shot12(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p12", CC.src_key(_plate12), _plate12, kit=True)
    bob = 2 * math.sin(lf * 2 * math.pi / 70)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        birds(c, [(700 + lf * .9, 520 - lf * .6), (790 + lf * .8, 470 - lf * .7), (620 + lf * .7, 430 - lf * .5)], .9, t=lf)
        sp = spr("king_fat", 1.15, (-.75, -.66), "#c8d0f0", pose="fret", expression="worried", yaw=34, look=(1, -.6),
                 blink=blink(lf, 90, 60))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1150 + bob)); put(c, sp, 520, 900 + bob); c.restore()
        # wet cheeks: two tear tracks (flat blue shapes with ink)
        for sd in (-1, 1):
            tx = 520 + 1.15 * (sd * 40 + 22); ty = 900 + bob + 1.15 * 30
            tr = smooth([(tx - 7, ty), (tx + 7, ty), (tx + 9, ty + 46), (tx, ty + 58), (tx - 9, ty + 46)], k=.2)
            c.drawPath(tr, P_fill("#8ad0f0")); c.drawPath(tr, P_ink(2.5))
        c.save(); c.translate(0, bob)
        bow_out(c, prow=(230, 1060), right_y=1110, water_y=1270, light=(-.75, -.66), rim="#9aa4d0", sea="#1e2a48")
        c.restore()


# ---------------------------------------------------------------------------------------- 13: close at the jungle's edge at night
def _plate13():
    pl = JK.jungle_plate(JK.cam())
    JK.dress_jungle(pl, seed=7, prow=False, eyes=False, moon=(160, 120, 48))
    img = plate_img(pl)
    def d(c):
        c.save(); c.translate(560, 1060); c.scale(1.7, 1.7); c.translate(-560, -1060); c.drawImage(img, 0, 0, LIN); c.restore()
        c.drawRect(skia.Rect.MakeLTRB(0, 500, W, 1300), skia.Paint(BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeLinear(
            [(0, 500), (0, 1300)], [C("#3a3050", 0), C("#40304a", 255), C("#3a2c44", 255)], [0, .4, 1])))
        # the moonlit sand at his feet
        sand = smooth([(-40, 1180), (300, 1150), (700, 1170), (1120, 1140), (1120, H + 40), (-40, H + 40)], k=.16)
        grad_path(c, sand, (0, 1140), (0, H), ["#a8a0c0", "#6a6488"]); c.drawPath(sand, P_ink(5))
        rnd = np.random.default_rng(13)
        for i in range(14):
            x, y = rnd.uniform(40, 1040), rnd.uniform(1480, 1880)
            c.drawPath(oval(x, y, rnd.uniform(14, 30), rnd.uniform(5, 9)), P_fill("#585478"))
        for (x, y, a) in ((120, 1600, -20), (930, 1700, 15)):
            sh = smooth([(x - 30, y), (x, y - 26), (x + 30, y), (x, y + 10)], k=.2)
            inked(c, sh, "#e8d8e0", "#a898b8", light=(-.75, -.66), amt=6, ink=3)
    return bake(surface_img(d), "ok_beach_moon")


def jungle_eyes(c, lf, lids=None):
    """two pairs of round pale eyes in the leaves at the upper right (curious animals), slow blinks on a 50 f loop"""
    for i, (x, y, s, gap) in enumerate(((760, 330, 1.6, 50), (900, 430, 1.3, 42))):
        shut = (lids[i] > .5) if lids else (((lf + i * 23) % 50) < 3)
        for sd in (-1, 1):
            ex = x + sd * gap / 2
            if shut:
                c.drawPath(smooth([(ex - 12 * s, y), (ex, y + 4 * s), (ex + 12 * s, y)], False), P_ink(3.5, "#e8f27a"))
                continue
            e = oval(ex, y, 12 * s, 11 * s)
            c.drawPath(e, P_fill("#e8f27a")); c.drawPath(e, P_ink(2.5))
            c.drawPath(oval(ex + 2 * s, y + 1 * s, 4.5 * s, 7 * s), P_fill("#1a1216"))
            c.drawCircle(ex - 3 * s, y - 4 * s, 2.4 * s, P_fill("#ffffff"))


def shot13(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p13", CC.src_key(_plate13), _plate13, kit=True)
    d = cur(st, "k1", "beach_goblet_34L")
    tip = d == "goblet_tip"
    t_sw = swap_lf(st, "k1", "goblet_tip", 61)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        lids = (float(chan(st, "eyes", "p1.lids", 0.0)), float(chan(st, "eyes", "p2.lids", 0.0))) if st.get("beats") else None
        jungle_eyes(c, lf, lids)
        S13 = 2.2
        x, y = 500, 800 + breath(lf, 2.2)
        sp = spr("king_fat", S13, (-.75, -.66), "#c8d4f4", pose="c_goblet_tip13" if tip else "c_goblet13", expression="beg", yaw=-24,
                 look=(0, .6) if tip else (-.2, .2))
        c.save(); c.translate(x, y); c.rotate(-3); c.translate(-x, -y); put(c, sp, x, y); c.restore()
        if tip and 0 <= lf - t_sw < 14:
            k = (lf - t_sw) / 10.0
            dx, dy = x - 40 * S13 - 6, y + 160 * S13 + 70 + 260 * k * k
            if k <= 1:
                drop = smooth([(dx, dy - 22), (dx + 11, dy + 2), (dx, dy + 13), (dx - 11, dy + 2)], k=.2)
                c.drawPath(drop, P_fill("#c42a5a")); c.drawPath(drop, P_ink(3))


# ---------------------------------------------------------------------------------------- the built island plates
def _built(cam, people=False, sky="sunrise2", sun=None, clouds=None, sun_r=None, extra=None):
    SK = dict(S.SKIES[sky])
    if sun is not None: SK["sun"] = S.norm(sun)
    isl = S.Island("built")
    if clouds is None:
        clouds = [(190, 260, 420, 100, 21), (860, 150, 340, 84, 22), (700, 470, 260, 58, 23)]
    pl = S.outdoor(cam, SK, islands=[isl], ss=2, clouds=clouds, sun_r=95 if sun_r is None else sun_r)
    LK2.dress_built(pl, cam, SK, isl, people=people)
    if extra: extra(pl, cam, SK, isl)
    return pl, SK, isl


def light_for(cam, SK, rim="#fff0c8"):
    d = np.asarray(SK["sun"], float)
    lx, ly = float(d @ cam.right), float(-(d @ cam.up))
    n = math.hypot(lx, ly) or 1
    return (lx / n, ly / n), rim


CAM46 = dict(pos=(8, 1.2, -150), yaw=-6, pitch=5, f=1250)


def _plate46(lit):
    """two states, each baked once: before 'built' the sun is still behind the hill (the island in cool shade),
    after it the sun has cleared the hilltop (warm light on the palace, the slopes and the village)"""
    cam = S.Cam(**CAM46)
    top = (-28 - 8, 66 - 1.2, 34 + 150)
    sun = (top[0], top[1] + (14 if lit else -6), top[2])
    pl, SK, isl = _built(cam, sun=sun, sun_r=110, clouds=[(170, 220, 420, 96, 26), (900, 300, 320, 80, 27)])
    img = plate_img(pl)
    if not lit:
        def d(c):
            c.drawImage(img, 0, 0, LIN, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(CC.grade_matrix(.72, (.66, .7, .9), (.0, .0, .03), .95))))
        img = surface_img(d)
    return bake(img, "ok_island_sunrise")


def _built_f(st):
    """the frame of the stressed word 'built' in this shot (words.json), shot-local"""
    f0 = int((st.get("shot") or {}).get("f0", 4833))
    try:
        for w_ in json.load(open(os.path.join(ROOT, "words.json"))):
            if w_.get("w", "").lower().startswith("built") and f0 <= int(w_["f0"]) < f0 + 120:
                return int(w_["f0"]) - f0 + 1
    except Exception:
        pass
    return 18


def shot46(c, f, st):
    lf = st.get("lf", 0)
    a = kept("p46a", CC.src_key(_plate46, _built, CAM46), lambda: _plate46(False), kit=True)
    b = kept("p46b", CC.src_key(_plate46, _built, CAM46), lambda: _plate46(True), kit=True)
    tb = _built_f(st)
    t = min(max((lf - tb) / 12.0, 0.0), 1.0)          # the light sweep: 12 frames from the vowel of BUILT
    te = ease_io(t)
    tf = ease_io(min(max((lf - tb - 2) / 10.0, 0.0), 1.0))   # his face: rim and expression lift over 10 frames
    bob = 2 * math.sin(lf * 2 * math.pi / 80)
    with L.camera(c, st):
        c.drawImage(a, 0, 0, LIN)
        if te > 0:
            # the lit state wiped down from the hilltop: a soft edge running top -> bottom
            edge = -260 + (H + 520) * te
            c.saveLayer(None, None)
            c.drawImage(b, 0, 0, LIN)
            mp = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
            mp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, edge - 260), skia.Point(0, edge)], [skia.Color4f(0, 0, 0, 1).toColor(), skia.Color4f(0, 0, 0, 0).toColor()]))
            c.drawRect(skia.Rect.MakeWH(W, H), mp)
            c.restore()
            # the sweep's bright leading edge
            if te < 1:
                gp = skia.Paint(BlendMode=skia.BlendMode.kScreen)
                gp.setShader(skia.GradientShader.MakeLinear([skia.Point(0, edge - 220), skia.Point(0, edge + 20)],
                             [C("#ffe0a0", 0), C("#ffe0a0", int(110 * (1 - te))), C("#ffe0a0", 0)], [0, .55, 1]))
                c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 1150), gp)
        # the gloss on the white palace as the light reaches it
        g = max(0.0, 1 - abs(lf - tb - 5) / 7.0)
        if g > 0:
            px, py = PAL46
            radial(c, px, py, 150, [("#fff6d8", int(200 * g)), ("#fff6d8", 0)])
            for ang in range(0, 180, 45):
                r_ = 70 * g; ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                c.drawLine(px - ca * r_, py - sa * r_, px + ca * r_, py + sa * r_, P_ink(5 * g, "#ffffff"))
        # the bow with the young king in it, three-quarter toward his island
        c.save(); c.translate(0, bob)
        kx, ky = 700, 760
        kw = dict(pose="c_calm", yaw=-26, look=(-.7, -.3), mouth=talk(f, .5), blink=blink(lf, 100, 30))
        s0 = spr("young_king", 1.45, (-.2, -1), "#9aa8d0", expression="calm", **kw)
        s1 = spr("young_king", 1.45, (-.35, -.94), "#ffd890", expression="c_proud", **kw)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1150))
        if tf < 1: put(c, s0, kx, ky)
        if tf > 0: put(c, s1, kx, ky - 6 * tf, tf)
        c.restore()
        bow_out(c, prow=(500, 1136), right_y=1150, water_y=1300, light=(-.2, -1), rim="#ffe8b8", sea="#5a6aa8")
        c.restore()


PAL46 = (420, 600)


# ---------------------------------------------------------------------------------------- 47: 12's camera on the built island
CAM47 = dict(pos=(0, 2.2, -104), yaw=-6, pitch=3, f=1300)


def _plate47(birds_on):
    cam = S.Cam(**CAM47)
    pl, SK, isl = _built(cam, people=False)
    return bake(plate_img(pl), "ok_island_sunrise")


def shot47(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p47", CC.src_key(_plate47, _built, CAM47), lambda: _plate47(False), kit=True)
    bob = 2 * math.sin(lf * 2 * math.pi / 70)
    after = cur(st, "island", "built") == "birds_smoke"
    t_sw = swap_lf(st, "island", "birds_smoke", 69)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        if after or float(chan(st, "island", "birds", 0.0)) > 0:
            k = float(chan(st, "island", "birds", 0.0)) * 57 if st.get("beats") else lf - t_sw
            birds(c, [(300 + k * 1.4, 520 - k * 1.1), (360 + k * 1.2, 480 - k * 1.3), (250 + k * 1.1, 470 - k * .9), (410 + k, 540 - k * 1.2)], .8,
                  col="#ffffff", t=lf)
        sp = spr("young_king", 1.15, (.4, -.9), "#fff0c8", pose="calm", expression="smile", yaw=-34, look=(-1, -.6),
                 blink=blink(lf, 90, 30), mouth=talk(f, .5))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1150 + bob)); put(c, sp, 520, 900 + bob); c.restore()
        c.save(); c.translate(0, bob)
        bow_out(c, prow=(230, 1060), right_y=1110, water_y=1270, light=(.4, -.9), rim="#ffe8b8", sea="#5a6aa8")
        c.restore()


# ---------------------------------------------------------------------------------------- 48: high over the slopes, the farmer waves, a door opens
_ISL = {}
_orig_remap = S._remap


def _safe_remap(grid, gx, gy):
    """sets_king._remap with an empty query (a view with no sea pixel: the foam pass) returns an empty array instead of failing"""
    if np.size(gx) == 0:
        return np.zeros(np.shape(gx), np.float32)
    return _orig_remap(grid, gx, gy)


S._remap = _safe_remap


def isl_built():
    if "b" not in _ISL: _ISL["b"] = S.Island("built")
    return _ISL["b"]


def _cam48():
    isl = isl_built()
    return S.Cam((-8, isl.hat(-8, -52) + 3.2, -52), yaw=4, pitch=3, f=1000)


HOUSES48 = [(-24, -38, 8), (-15, -37, -4), (-6, -38, 6), (3, -37, -6)]
DOOR48 = (-6, -38)


def _extra48(pl, cam, SK, isl):
    def row(c):
        for (x, z, yw) in sorted(HOUSES48, key=lambda q: -cam.dist((q[0], 0, q[1]))):
            y = isl.hat(x, z)
            S.house(c, cam, x, y - .5, z, w=5.5, d=6, hgt=3.6, yaw=yw, roof=["#c8503a", "#4a6aa8", "#d0703a", "#5d7087"][int(abs(x)) % 4],
                    wall="#f6eedc", sun=SK["sun"], detail=True, amb_k=.95)
    pl.overlay(row, depth=cam.dist((-10, 0, -37)) - 3)


def _plate48():
    cam = _cam48()
    pl, SK, isl = _built(cam, extra=_extra48)
    return bake(plate_img(pl), "ok_island_sunrise")


def shot48(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p48", CC.src_key(_plate48, _built, _extra48, HOUSES48), _plate48, kit=True)
    door = cur(st, "homes", "row") == "door_open_wave"
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        # the woman stepping out of a door in the row of homes, waving (small, far)
        if door:
            k = lf - swap_lf(st, "homes", "door_open_wave", 46)
            pose = "wave" if (k // 8) % 2 == 0 else "c_wave_up"
            cam = _cam48(); isl = isl_built()
            P = (DOOR48[0], isl.hat(*DOOR48) - .5 + 5.9 * HEAD_M * 1.4, DOOR48[1] - 3.4)
            fx, fy, fs = fig_at(cam, P, 1.4)
            put(c, spr("crowd_b", round(fs, 2), (.3, -1), "#fff0c8", pose=pose, expression="cheer", yaw=10, full=True), fx, fy)
        # the farmer in his field, close, looking up and waving with his ball hand
        pose = "c_wave_up" if (lf // 10) % 2 == 0 else "wave"
        sp = spr("farmer_band", 1.0, (.3, -1), "#fff0c8", pose=pose, expression="cheer", yaw=-20, pitch=-14, look=(0, -1))
        put(c, sp, 420, 720 + breath(lf, 2))
        # young wheat in front of him (covers him below the chest): a dense inked band, then stalks on top
        band = smooth([(-40, 1060), (200, 1030), (420, 1050), (700, 1025), (1120, 1045), (1120, H + 40), (-40, H + 40)], k=.14)
        grad_path(c, band, (0, 1030), (0, H), ["#a8c85a", "#6a9a3a"]); c.drawPath(band, P_ink(5))
        for y in range(1120, H, 70):
            c.drawPath(smooth([(-40, y), (540, y + 10), (W + 40, y)], False), P_ink(3, "#4e7a30"))
        rnd = np.random.default_rng(48)
        for i in range(60):
            x = rnd.uniform(-20, W + 20); yb = rnd.uniform(1060, 1330); h = rnd.uniform(70, 130)
            sw = 6 * math.sin(lf * .05 + i)
            st_ = smooth([(x, yb), (x + sw * .5, yb - h * .5), (x + sw, yb - h)], False)
            c.drawPath(st_, P_ink(7)); c.drawPath(st_, P_ink(3.5, "#9ac85a"))
            c.drawPath(oval(x + sw, yb - h - 10, 7, 16), P_fill("#e8d070")); c.drawPath(oval(x + sw, yb - h - 10, 7, 16), P_ink(2.5))



# ---------------------------------------------------------------------------------------- 49: low on the beach, the people waiting
CAM49 = dict(pos=(6, 1.4, -92), yaw=-8, pitch=-2, f=1100)


def _plate49():
    cam = S.Cam(**CAM49)
    pl, SK, isl = _built(cam)
    return bake(plate_img(pl), "ok_island_sunrise")


ROW49 = [   # name, x, y (head centre), scale, yaw, expression, idle pose
    ("crowd_c", 150, 560, 1.0, 22, "smile", "calm"),
    ("farmer_band", 930, 540, 1.0, -24, "smile", "calm"),
    ("worker_band", 330, 690, 1.15, 16, "cheer", "calm"),
    ("mason_band", 760, 680, 1.12, -18, "smile", "calm"),
    ("crowd_b", 560, 600, 1.05, -4, "smile", "calm"),
    ("builder_band", 120, 860, 1.25, 26, "cheer", "calm"),
    ("crowd_a", 960, 850, 1.25, -26, "cheer", "calm"),
]


def shot49(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p49", CC.src_key(_plate49, _built, CAM49), _plate49, kit=True)
    up = cur(st, "people", "waiting_row") == "wave_up"
    t_sw = swap_lf(st, "people", "wave_up", 51)
    pa = actor(st, "people")
    def p_up(i):
        n = "p%d." % (min(i, 4) + 1)
        if (n + "drawing") in pa:
            d_, db_ = pa.get(n + "drawing"), pa.get(n + "drawing_b")
            return d_ == "wave_up" or (db_ == "wave_up" and float(pa.get(n + "blend") or 0) >= .5)
        return None
    lt = ((.45, -.9), "#fff0c8")
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        for i, (nm, x, y, s, yw, ex, idle) in enumerate(ROW49):
            if nm == "crowd_b":      # the child on her hip, peeking over her shoulder (drawn first: behind her)
                kk = lf - t_sw - 2 * i
                pu = p_up(i)
                cs = spr("crowd_d", .62, lt[0], lt[1], pose="cheer" if (pu if pu is not None else (up and kk >= 0)) else "calm", expression="cheer", yaw=-20)
                c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, y + 160)); put(c, cs, x + 120, y + 70); c.restore()
            k = lf - t_sw - 2 * i
            pu = p_up(i)
            if (pu if pu is not None else (up and k >= 0)):
                k = max(k, 0)
                pose = "c_both_up" if ((k // 9) + i) % 2 == 0 else "cheer"
                ex_ = "cheer"
            else:
                pose, ex_ = idle, ex
            sp = spr(nm, s, lt[0], lt[1], pose=pose, expression=ex_, yaw=yw, blink=blink(lf, 100, 17 * i))
            put(c, sp, x, y + breath(lf, 1.5, 90, i))


# ---------------------------------------------------------------------------------------- 51: at the jetty, the builder takes his hands
CAM51 = dict(pos=(11.5, 2.5, -103.5), yaw=-14, pitch=-4, f=1000)


def _plate51():
    cam = S.Cam(**CAM51)
    pl, SK, isl = _built(cam, people=False)
    return bake(plate_img(pl), "ok_island_sunrise")


def shot51(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p51", CC.src_key(_plate51, _built, CAM51), _plate51, kit=True)
    shake = 4 * math.sin(lf * 2 * math.pi / 16)
    lt = ((.45, -.9), "#fff0c8")
    SK_, SB_ = 2.1, 1.95
    kx, ky = 330, 760 + shake * .3
    bx, by = 790, 720 + shake * .3
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        b = spr("builder_band", SB_, lt[0], lt[1], pose="c_take51", expression="cheer", yaw=-26, blink=blink(lf, 80, 30))
        k = spr("young_king", SK_, lt[0], lt[1], pose="c_greet51", expression="warm", yaw=26, mouth=talk(f, .5))
        put(c, k, kx, ky)
        put(c, b, bx, by)
        # their joined ball hands at chest height, shaking a little: the king's one between the builder's two
        clipped_sprite(c, k, kx, ky, [(kx + 119 * SK_ + 8, ky + 200 * SK_ + 6, 62)])
        ball(c, bx - 96 * SB_ + 4, by + 214 * SB_ + 10 + shake * .7, 27 * SB_)
        ball(c, bx - 120 * SB_ + 4, by + 262 * SB_ + 10 + shake * .7, 27 * SB_)


# ---------------------------------------------------------------------------------------- 52: wide from the beach, the path up the hill
CAM52 = dict(pos=(-10, 1.9, -84), yaw=-8, pitch=0, f=1300)


def _plate52(bright):
    cam = S.Cam(**CAM52)
    pl, SK, isl = _built(cam, people=False)
    img = plate_img(pl)
    if not bright:   # the hill under a passing cloud: the same plate a little darker and cooler
        def d(c):
            c.drawImage(img, 0, 0, LIN, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(CC.grade_matrix(.9, (.84, .86, .94), (0, 0, .01), 1.0))))
        img = surface_img(d)
    return bake(img, "ok_island_sunrise")


WALK52 = [  # name, x, y (head centre), scale, yaw, expression, phase: near the lens on the path, walking up it toward the palace
    ("farmer_band", 215, 860, .98, -30, "smile", 0),
    ("crowd_d", 860, 850, .92, -34, "cheer", 5),
    ("young_king", 545, 790, 1.12, -24, "warm", 3),
]


def shot52(c, f, st):
    lf = st.get("lf", 0)
    a = kept("p52a", CC.src_key(_plate52, _built, CAM52), lambda: _plate52(False), kit=True)
    b = kept("p52b", CC.src_key(_plate52, _built, CAM52), lambda: _plate52(True), kit=True)
    lit = cur(st, "island", "built") == "brighten"
    t = ease_io((lf - swap_lf(st, "island", "brighten", 47)) / 24.0) if lit else 0.0
    lt = ((.45, -.9), "#fff0c8")
    with L.camera(c, st):
        c.drawImage(a, 0, 0, LIN)
        if t > 0:
            p = skia.Paint(); p.setAlphaf(t); c.drawImage(b, 0, 0, LIN, p)
        # the group walking up the path past the lens, the king among his people; a slow drift left (up the path) and a step bob
        wk = float(chan(st, "walkers", "walk", lf / 140.0)) if st.get("beats") else lf / 140.0
        for i, (nm, x, y, sc, yw, ex, ph) in enumerate(WALK52):
            step = abs(math.sin((lf + ph * 4) * math.pi / 18))
            pose = "c_calm" if ((lf + ph * 4) // 18) % 2 else "calm"
            kw = dict(pose=pose, expression=ex, yaw=yw, look=(-.6, -.4), blink=blink(lf, 110, 13 * i))
            if nm == "young_king":
                kw.update(mouth=talk(f, .5))
            sp = spr(nm, sc, lt[0], lt[1], **kw)
            put(c, sp, x - wk * 40, y - 8 * step)


# ---------------------------------------------------------------------------------------- 58: wide on the island beach, he carries a plank
CAM58 = dict(pos=(20, 1.5, -93), yaw=-25, pitch=2, f=1600)


def _plate58():
    cam = S.Cam(**CAM58)
    pl, SK, isl = _built(cam, people=False)
    img = plate_img(pl)
    def d(c):
        c.drawImage(img, 0, 0)
        spit = smooth([(-40, 1000), (300, 985), (700, 992), (1120, 975), (1120, H + 40), (-40, H + 40)], k=.14)
        grad_path(c, spit, (0, 975), (0, H), ["#f2c89a", "#d8a07a"]); c.drawPath(spit, P_ink(5))
        c.drawPath(smooth([(-40, 1010), (300, 996), (700, 1003), (1120, 986)], False), P_ink(6, "#fff4e4"))
        rnd = np.random.default_rng(58)
        for i in range(18):
            x, y = rnd.uniform(20, 1060), rnd.uniform(1080, 1880)
            c.drawPath(oval(x, y, rnd.uniform(16, 34), rnd.uniform(4, 8)), P_fill("#c89070"))
        for (x, y) in ((140, 1560), (860, 1720), (520, 1820)):
            sh = smooth([(x - 26, y), (x, y - 22), (x + 26, y), (x, y + 8)], k=.2)
            inked(c, sh, "#fbe8e0", "#d8a8a0", light=(.45, -.9), amt=5, ink=3)
        frame58(c)
    return bake(surface_img(d), "ok_island_last")


def frame58(c):
    """the half-built house near the right: a stone plinth, posts, a beam, rafters against the sunrise"""
    base_y = 1010
    inked(c, poly([(620, base_y), (1060, base_y), (1040, base_y - 40), (640, base_y - 40)]), "#c8b8a8", "#8a7a78", amt=8, ink=5)
    for x in (660, 800, 900, 1020):
        inked(c, rect_path(x - 12, base_y - 360, x + 12, base_y - 40), "#d8a868", "#9a6a3a", light=(.45, -.9), amt=8, ink=5)
    inked(c, rect_path(640, base_y - 380, 1050, base_y - 350), "#d8a868", "#9a6a3a", light=(.45, -.9), amt=6, ink=5)
    for x0, x1 in ((660, 840), (1020, 840)):
        inked(c, poly([(x0, base_y - 372), (x0 + (8 if x0 < x1 else -8), base_y - 384), (x1, base_y - 560), (x1 + (-8 if x0 < x1 else 8), base_y - 548)]),
              "#d8a868", "#9a6a3a", amt=0, ink=4.5)
    inked(c, poly([(660, base_y - 200), (676, base_y - 210), (800, base_y - 370), (784, base_y - 360)]), "#d8a868", "#9a6a3a", amt=0, ink=4)
    # a plank pile
    for i in range(4):
        inked(c, rect_path(560 - i * 6, base_y - 14 - i * 16, 740 - i * 6, base_y - i * 16), "#f0c888", "#b8864a", amt=4, ink=3.5)


def shot58(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p58", CC.src_key(_plate58, _built, frame58, CAM58), _plate58, kit=True)
    lt = ((.45, -.9), "#fff0c8")
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        # depth on a diagonal: the builder and the mason small at the half-built house, he big and near, waist-up, with his plank
        hit = (lf // 8) % 2
        sm, sb = .56, .62
        contact(c, 930, 1100, 60, 12, 90); contact(c, 720, 1150, 66, 13, 90)
        put(c, spr("mason_band", sm, lt[0], lt[1], pose="plank", expression="work", yaw=-26, full=True, blink=blink(lf, 90, 40)),
            930, 1100 - 590 * sm)
        put(c, spr("builder_band", sb, lt[0], lt[1], pose="hammer", expression="cheer" if lf > 20 else "work", yaw=-30, full=True,
                   blink=blink(lf, 100, 10)), 720, 1150 - 590 * sb - 4 * hit)
        x = 330 + (float(chan(st, "modern", "dx", 0.0)) * .8 if st.get("beats") else lf * .8)
        step = abs(math.sin(lf * math.pi / 16))
        put(c, spr("modern", 1.7, lt[0], lt[1], pose="c_carry", expression="warm", yaw=30, look=(.7, -.2), blink=blink(lf, 120, 50)),
            x, 900 - 10 * step)


# ---------------------------------------------------------------------------------------- 50: the portrait gallery from the far end
import gallery_king as G
CAM50 = dict(pos=(-1.3, 2.3, 0.4), yaw=-22, pitch=8, f=1100)
HANG50 = [(-1, 4.2, "king_young", "crying", 10, False), (-1, 9.4, "king_beard", "crying", 10, False), (-1, 14.6, "king_skinny", "crying", 10, False),
          (-1, 19.8, "king_fat", "crying", 10, False), (-1, 25.0, "king_young", "crying", 10, False), (-1, 30.2, "king_beard", "crying", 10, False),
          (1, 6.0, None, "crying", 0, True), (1, 11.2, "king_skinny", "crying", -10, False), (1, 16.4, "king_fat", "crying", -10, False),
          (1, 21.6, "king_beard", "crying", -10, False), (1, 26.8, "king_skinny", "crying", -10, False)]


def hang_back(pl, items):
    """A's hang_portraits for a camera looking back down the corridor (-z): the picture's left edge goes to the far end"""
    cam = pl.cam; g = G.GAL
    for (side, zc, who, ex, yaw, empty) in sorted(items, key=lambda q: q[1]):
        x = side * (g["W"] - .02)
        a, b = (zc + g["pw"] / 2, zc - g["pw"] / 2) if side > 0 else (zc - g["pw"] / 2, zc + g["pw"] / 2)
        corners3 = [(x, g["py"] + g["ph"] / 2, a), (x, g["py"] + g["ph"] / 2, b), (x, g["py"] - g["ph"] / 2, b), (x, g["py"] - g["ph"] / 2, a)]
        sp = [cam.project(p) for p in corners3]
        if min(q[2] for q in sp) < .3: continue
        img = G._portrait_img(who, ex, yaw, empty)
        src = [skia.Point(0, 0), skia.Point(760, 0), skia.Point(760, 1000), skia.Point(0, 1000)]
        dst = [skia.Point(q[0], q[1]) for q in sp]
        m = skia.Matrix(); m.setPolyToPoly(src, dst)
        def fn(c, m=m, img=img):
            c.save(); c.concat(m); c.drawImage(img, 0, 0, LIN); c.restore()
        pl.overlay(fn, depth=cam.dist((x, g["py"], zc)) - .6)


def _plate50():
    cam = S.Cam(**CAM50)
    pl = G.gallery(cam, ss=2)
    pl.cam = cam
    G.hang_portraits(pl, HANG50)
    return bake(plate_img(pl), "ok_gallery_marble")


def shot50(c, f, st):
    lf = st.get("lf", 0)
    pl = kept("p50", CC.src_key(_plate50, hang_back, CAM50, HANG50, K.draw_portrait), _plate50, kit=True)
    with L.camera(c, st):
        c.drawImage(pl, 0, 0, LIN)
        # dust in the window light: slow specks, kept off the painted faces
        rnd = np.random.default_rng(50)
        for i in range(30):
            x = rnd.uniform(380, 900); y = (rnd.uniform(300, 1200) + lf * rnd.uniform(-.2, .3)) % 1000 + 260
            c.drawCircle(x + 6 * math.sin(lf * .02 + i), y, rnd.uniform(2, 4), P_fill("#fff4dc", 180))


# ================================================================================================ the table
SHOTS = {}
SHOTS[50] = shot50
SHOTS.update({12: shot12, 13: shot13, 46: shot46, 47: shot47, 48: shot48, 49: shot49, 51: shot51, 52: shot52, 58: shot58})
SHOTS.update({11: shot11, 14: shot14, 15: shot15, 44: shot44, 45: shot45})
SHOTS.update({53: shot53, 54: shot54, 55: shot55, 57: shot57, 59: shot59})
