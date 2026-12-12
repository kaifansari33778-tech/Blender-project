"""cast_king.py - the shared cast of one_year_king (Artist A owns it). skia only, no image generation.

The house cel finish (two_frogs v4b): every part is its own flat fill with ONE hard crescent shadow (the shape minus itself moved
toward the light), a small sharp white gloss, an optional hard rim on the lit edge, and its own thick warm ink line (#2a1d1f), so
every overlap gets inner ink. No blur, haze or glow is ever drawn on a figure.

People are Historically ball-head people: a white ball head, a flat acting face (eyes, brows, mouth), ROUND BALL HANDS, real
clothes as soft forms (robe, ermine cape, cloak, apron, tabard) over a bean body.

API
    draw(c, name, x, y, scale=1.0, pose=None, expression=None, yaw=0, pitch=0, mouth=None, blink=0.0, look=None,
         full=False, prop=True, mirror=False) -> info
        c          a skia canvas
        name       a key of CAST (see names())
        (x, y)     the screen point of the HEAD CENTRE
        scale      1.0 = head radius 100 px (the head is 200 px across)
        pose       a key of POSES (see poses()); default the character's own
        expression a key of EXPRESSIONS (see expressions()); default the character's own
        yaw        -60..60 degrees, >0 turns the face to screen right (3/4 views); the crown, hair, beard and body follow
        pitch      -20..20, >0 looks down
        mouth      None = the expression's mouth; a float 0..1 = lip-sync openness in the expression's mood (beats file);
                   a string = any mouth shape name (MOUTHS)
        blink      0..1, 1 = eyes shut (beats file)
        look       (dx, dy) in -1..1, moves the pupils
        full       False = chest-up (the torso runs on below the frame, no legs ever show);
                   True = the whole figure with legs/robe hem and feet (wide shots), feet at y + 590*scale
        mirror     mirror the arm pose left/right
      info = dict(head=(x, y, r), mouth=(x, y), feet=(x, y) | None, hands=[(x, y), (x, y)], top=y_of_crown_or_hat)
    sprite(name, scale, **kw) -> (skia.Image, (ax, ay))  the figure alone on a transparent image; ax, ay = head centre in it
    set_light(dx, dy, rim=None)  screen direction TO the light (shadow crescents fall on the far side); rim = hex for a hard
                   lit-edge band (back/side light) or None
    ink_for(scale) the outline width in px used at a scale

Lip-sync: pass mouth=<0..1> per frame; the shape keeps the expression's mood (smile corners up, crying corners down).
Blinks: pass blink=<0..1>; happy/closed/squeezed eyes ignore it.
"""
import math
import numpy as np
import skia

INK = (42, 29, 31)
INKC = skia.Color(*INK)
LIGHT = [-.55, -.83]           # screen direction TO the light (up-left)
RIM = [None]
SKIN, SKIN_SH = "#fbf8f2", "#cdc3d6"
EYE = "#3a2420"                # dark warm brown eyes
MOUTH_IN, TONGUE = "#5a1a26", "#e8707a"


def set_light(dx, dy, rim=None):
    n = math.hypot(dx, dy) or 1.0
    LIGHT[0], LIGHT[1] = dx / n, dy / n
    RIM[0] = rim


def ink_for(scale):
    return max(3.6, min(9.5, 3.4 + 2.6 * scale))


# ------------------------------------------------------------------------------------------------ paint and path helpers
def C(h, a=255):
    if not isinstance(h, str):
        return h
    h = h.lstrip("#")
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def mix(a, b, t):
    a = a.lstrip("#"); b = b.lstrip("#")
    return "#" + "".join("%02x" % max(0, min(255, int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t))) for i in (0, 2, 4))


def shade(h, k=.62, toward="#3c2c5a"):
    """a shadow colour: darker and pulled toward violet, never plain grey"""
    return mix(mix(h, "#000000", 1 - k), toward, .22)


def fill(col, a=255):
    return skia.Paint(AntiAlias=True, Color=C(col, a))


def stroke(col, w, cap=skia.Paint.kRound_Cap):
    return skia.Paint(AntiAlias=True, Color=C(col) if isinstance(col, str) else col, Style=skia.Paint.kStroke_Style,
                      StrokeWidth=w, StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join)


def poly(pts, closed=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if closed:
        p.close()
    return p


def smooth(pts, closed=True, k=1 / 6):
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0])
    for i in (range(n) if closed else range(n - 1)):
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        p.cubicTo(p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k, p2[0] - (p3[0] - p1[0]) * k,
                  p2[1] - (p3[1] - p1[1]) * k, p2[0], p2[1])
    if closed:
        p.close()
    return p


def oval(cx, cy, rx, ry, rot=0):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    if rot:
        m = skia.Matrix(); m.setRotate(rot, cx, cy); p.transform(m)
    return p


def rrect(x0, y0, x1, y1, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)); return p


def moved(path, dx, dy):
    q = skia.Path(path); q.offset(dx, dy); return q


def xform(path, deg=0, sx=1, sy=1, tx=0, ty=0):
    q = skia.Path(path); m = skia.Matrix(); m.setScale(sx, sy); m.postRotate(deg); m.postTranslate(tx, ty); q.transform(m); return q


def op(a, b, kind):
    r = skia.Op(a, b, kind)
    return r if r is not None else skia.Path()


def minus(a, b): return op(a, b, skia.PathOp.kDifference_PathOp)
def inter(a, b): return op(a, b, skia.PathOp.kIntersect_PathOp)


def union(*ps):
    out = ps[0]
    for p in ps[1:]:
        out = op(out, p, skia.PathOp.kUnion_PathOp)
    return out


def tube(pts, w, cap=skia.Paint.kRound_Cap):
    out = skia.Path(); stroke(INKC, w, cap).getFillPath(smooth(pts, False) if len(pts) > 2 else poly(pts, False), out); return out


def taper(c, pts, w, col=INKC, w0=.35, w1=.35):
    """an inked stroke, thick in the middle and thin toward the ends (brows, folds, hair strands)"""
    path = smooth(pts, False) if len(pts) > 2 else poly(pts, False)
    m = skia.PathMeasure(path, False); L = m.getLength()
    if L < 1:
        return
    n = max(8, int(L / 3)); a = []; b = []
    for i in range(n + 1):
        t = i / n; pos, tan = m.getPosTan(L * t)
        e = w0 + (1 - w0) * min(1, t / .5) if t < .5 else w1 + (1 - w1) * min(1, (1 - t) / .5)
        hw = w / 2 * (e ** .6)
        a.append((pos.x() - tan.y() * hw, pos.y() + tan.x() * hw)); b.append((pos.x() + tan.y() * hw, pos.y() - tan.x() * hw))
    c.drawPath(poly(a + b[::-1]), fill(col) if isinstance(col, str) else skia.Paint(AntiAlias=True, Color=col))


# ------------------------------------------------------------------------------------------------ the cel part
class Ctx:
    """drawing context of one figure: ink widths in LOCAL units (the canvas is scaled so the head radius is 100)"""
    def __init__(self, scale):
        self.s = scale
        self.lw = ink_for(scale) / scale
        self.li = self.lw * .55


def cel(c, X, path, col, sh=None, amt=None, gloss=0.0, deco=None, ink=True, rim=True, lw=None, gloss_at=None):
    """flat fill + one hard crescent shadow + optional sharp gloss + hard rim on the lit edge + its own ink line"""
    if path is None or path.isEmpty():
        return
    sh = sh or shade(col)
    c.drawPath(path, fill(col))
    b = path.getBounds(); rr = .5 * min(b.width(), b.height())
    a = amt if amt is not None else max(6.0, rr * .42)
    c.save(); c.clipPath(path, doAntiAlias=True)
    mv = moved(path, LIGHT[0] * a, LIGHT[1] * a)
    c.drawPath(minus(path, mv), fill(sh))
    if deco:
        deco(c)
    if rim and RIM[0]:
        rw = max(2.5, 3.2 / X.s * 1.6) if X else 3
        c.drawPath(minus(path, moved(path, -LIGHT[0] * rw, -LIGHT[1] * rw)), fill(RIM[0], 235))
    if gloss > 0:
        if gloss_at:
            gx, gy = gloss_at
        else:
            gx, gy = b.centerX() + LIGHT[0] * b.width() * .26, b.centerY() + LIGHT[1] * b.height() * .28
        gw, gh = rr * .26 * gloss, rr * .085 * gloss
        ang = math.degrees(math.atan2(LIGHT[1], LIGHT[0])) + 90
        c.drawPath(oval(gx, gy, gw, gh, ang), fill("#ffffff", 230))
        c.drawCircle(gx - LIGHT[1] * gw * 1.25, gy + LIGHT[0] * gw * 1.25, max(1.2, gh * .5), fill("#ffffff", 220))
    c.restore()
    if ink:
        c.drawPath(path, stroke(INKC, lw if lw is not None else X.lw))


def inkline(c, X, pts, k=1.0, col=INKC):
    taper(c, pts, X.li * 1.7 * k, col)


# ------------------------------------------------------------------------------------------------ the face
def fp(lon, lat, yaw, pitch, R=100.0):
    """a point on the ball head (lon, lat degrees; lat > 0 up) -> local x, y, x-foreshortening, visible"""
    a = math.radians(max(-89, min(89, lon + yaw))); b = math.radians(lat - pitch)
    return R * math.sin(a) * math.cos(b), -R * math.sin(b), max(.22, math.cos(a)), math.cos(math.radians(lon + yaw)) > .08


EXPRESSIONS = {
    # party kings
    "feast":     dict(eyes="happy", brows="up", mouth="grin", blush=True, mood=1),
    "drunk":     dict(eyes="half", brows="drunk", mouth="drunk", blush=True, blush_k=1.6, mood=1, spin=True),
    "worried":   dict(eyes="side", brows="worried", mouth="wavy", sweat=True, mood=-.5, look=(-1, 0)),
    "crying":    dict(eyes="squeeze", brows="sad", mouth="wail", tears=True, mood=-1),
    "beg":       dict(eyes="wet", brows="sad", mouth="wail_small", tears=True, mood=-1),
    "smug":      dict(eyes="lidded", brows="smug", mouth="smirk", mood=.6),
    # the quiet young king
    "calm":      dict(eyes="dot", brows="flat", mouth="soft", mood=.3),
    "thoughtful": dict(eyes="dot", brows="think", mouth="flat", mood=0, look=(.7, -.8)),
    "warm":      dict(eyes="kind", brows="up", mouth="warm", mood=1),
    "determined": dict(eyes="dot", brows="determined", mouth="firm", mood=-.1),
    # the boatman and the rest
    "kind":      dict(eyes="kind", brows="flat", mouth="soft", mood=.5),
    "neutral":   dict(eyes="dot", brows="flat", mouth="flat", mood=0),
    "curious":   dict(eyes="dot", brows="raise1", mouth="o", mood=0),
    "cheer":     dict(eyes="happy", brows="up", mouth="open_smile", mood=1),
    "work":      dict(eyes="dot", brows="determined", mouth="firm", mood=0),
    "smile":     dict(eyes="dot", brows="flat", mouth="smile", mood=.8),
    "surprised": dict(eyes="wide", brows="up", mouth="o", mood=0),
    "sad":       dict(eyes="down", brows="sad", mouth="frown", mood=-.8),
    # the timekeeper (deadpan all film; the tiny smile is the payoff) and K1 the baker
    "deadpan":   dict(eyes="heavy", brows="low", mouth="flat", mood=0),
    "tiny_smile": dict(eyes="heavy_smile", brows="lift", mouth="tiny_smile", mood=.6),
    "squint":    dict(eyes="squint1", brows="squint", mouth="flat", mood=0),
    "frozen":    dict(eyes="wide", brows="up", mouth="o", mood=0, look=(0, -1)),
    "jolly":     dict(eyes="happy", brows="up", mouth="open_smile", blush=True, mood=1),
    "dismayed":  dict(eyes="wide", brows="worried", mouth="frown", mood=-.6),
    "sly":       dict(eyes="lidded", brows="smug", mouth="smirk", mood=.6, look=(1, 0)),
    "doze":      dict(eyes="closed", brows="low", mouth="flat", mood=0),
    "whoop":     dict(eyes="happy", brows="up", mouth="grin", blush=True, mood=1),
    "kind_old":  dict(eyes="heavy_smile", brows="lift", mouth="soft", mood=.5),
}

EYE_LON, EYE_LAT, BROW_LAT, MOUTH_LAT = 27, 4, 24, -33


def _eye(c, X, kind, side, blink, look, k=1.0, sx=1.0):
    """an eye centred at 0,0 in face space (already translated and squashed); side -1 = screen-left eye"""
    lx, ly = look
    lw3 = X.li * 1.25
    if kind == "squint1":                                         # one eye screwed to a slit, the other heavy-lidded
        kind = "slit" if side < 0 else "heavy"
    if kind == "slit":
        taper(c, [(-14, -2), (0, 1), (14, -3)], X.li * 2.6, w0=.5, w1=.5)
        taper(c, [(-12, 8), (0, 6), (12, 8)], X.li * 1.1)
        return
    if kind in ("heavy", "heavy_smile"):                          # the timekeeper: a flat heavy lid over half the eye, the pupil low
        if blink >= .82:
            taper(c, [(-13, 2), (0, 5), (13, 2)], X.li * 2.2); return
        rx, ry = 11.5 * k, 14 * k
        c.drawPath(oval(lx * 2, 3 + ly, rx, ry), fill(EYE))
        c.drawCircle(-3 + lx * 2, 6 + ly, 3.0 * k, fill("#ffffff"))
        lid = -1 + 10 * blink
        c.save(); c.clipPath(oval(lx * 2, 3 + ly, rx + 4, ry + 4), doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-22, -26, 22, lid), fill(SKIN)); c.restore()
        taper(c, [(-16, lid + 1), (0, lid - 1), (16, lid + 1)], X.li * 2.4)
        if kind == "heavy_smile":                                 # the cheeks lift: a curved lower lid pushes the eye into a smile
            c.save(); c.clipPath(oval(0, 3, rx + 4, ry + 4), doAntiAlias=True)
            c.drawPath(oval(0, 26, 20, 12), fill(SKIN)); c.restore()
            taper(c, [(-14, 17), (0, 12), (14, 17)], X.li * 2.0)
        else:
            taper(c, [(-10, 24), (0, 27), (10, 24)], X.li * 1.0)
        return
    if kind in ("dot", "kind", "wet", "lidded", "down") and blink >= .82:
        taper(c, [(-12, -1), (0, 4), (12, -1)], X.li * 2.0); return
    if kind in ("dot", "kind", "wet", "lidded", "down"):
        ry = 15 * k * (1 - .85 * blink); rx = 10.5 * k
        oy = 4 if kind == "down" else 0
        c.drawPath(oval(lx * 2.5, oy + ly * 2.5, rx, max(2, ry)), fill(EYE))
        c.drawCircle(-3.2 + lx * 2.5, -5 * (1 - blink) + oy + ly * 2.5, 3.6 * k, fill("#ffffff"))
        if kind == "wet":                                         # brimming: a second catch-light and a wet lower lid
            c.drawCircle(3.5 + lx * 2.5, 6 + ly * 2.5, 2.2 * k, fill("#ffffff"))
            c.drawPath(oval(0, 17, 12, 4), fill("#9ad6f2")); c.drawPath(oval(0, 17, 12, 4), stroke(INKC, X.li * .8))
        if kind == "kind":                                        # the cheek pushes a soft lower lid up: warm, kind eyes
            taper(c, [(-11, 19), (0, 14), (11, 19)], X.li * 1.4)
        if kind == "lidded":                                      # smug: a flat upper lid over the top third
            c.save(); c.clipPath(oval(0, 0, rx + 3, ry + 3), doAntiAlias=True)
            c.drawRect(skia.Rect.MakeLTRB(-20, -24, 20, -ry * .25), fill(SKIN)); c.restore()
            taper(c, [(-14, -ry * .22), (0, -ry * .3), (14, -ry * .22)], X.li * 2.0)
        if kind == "down":
            taper(c, [(-13, -9), (0, -12), (13, -9)], X.li * 1.7)
        return
    if kind == "happy":
        taper(c, [(-13, 5), (0, -9), (13, 5)], X.li * 2.3, w0=.3, w1=.3); return
    if kind == "closed":
        taper(c, [(-12, -1), (0, 5), (12, -1)], X.li * 2.1); return
    if kind == "squeeze":                                         # >  < : screwed shut
        s = -side
        taper(c, [(-12 * s, -10), (9 * s, 0), (-12 * s, 10)], X.li * 2.3, w0=.4, w1=.4); return
    if kind == "half":                                            # drunk: a heavy lid over half the eye, the pupil low
        rx, ry = 12.5 * k, 14 * k
        c.drawPath(oval(0, 0, rx, ry), fill(EYE))
        c.drawCircle(-3, 5, 3.2, fill("#ffffff"))
        c.save(); c.clipPath(oval(0, 0, rx + 4, ry + 4), doAntiAlias=True)
        c.drawPath(poly([(-20, -24), (20, -24), (20, 1 + 3 * side), (-20, 1 - 3 * side)]), fill(SKIN)); c.restore()
        taper(c, [(-15, 1 - 3 * side), (0, -1), (15, 1 + 3 * side)], X.li * 2.2)
        return
    if kind in ("side", "wide"):                                  # a white eye with an outline and a pupil
        rx, ry = (15, 13) if kind == "side" else (14, 17)
        rx *= k; ry *= k * (1 - .85 * blink)
        if ry < 3:
            taper(c, [(-12, -1), (0, 4), (12, -1)], X.li * 2.0); return
        e = oval(0, 0, rx, ry); c.drawPath(e, fill("#ffffff"))
        px = (lx * (rx - 7)) if kind == "side" else lx * 3
        c.save(); c.clipPath(e, doAntiAlias=True)
        c.drawCircle(px, ly * 3 + (2 if kind == "side" else 0), 7.8 * k, fill(EYE))
        c.drawCircle(px - 2.5, ly * 3 - 2, 2.4, fill("#ffffff"))
        if kind == "side":                                        # a flat worried lid over the top
            c.drawRect(skia.Rect.MakeLTRB(-25, -25, 25, -ry * .45), fill(SKIN))
        c.restore()
        c.drawPath(e, stroke(INKC, lw3))
        if kind == "side":
            taper(c, [(-rx - 2, -ry * .35), (0, -ry * .5), (rx + 2, -ry * .35)], X.li * 2.0)


def _brow(c, X, kind, side, k=1.0, col=INKC, w=None):
    """side -1 = screen-left brow; points are relative to the eye centre; inner end points to the face centre"""
    s = -side  # +1 toward the centre for the left brow
    yb = -26
    table = {
        "flat": ((9, yb - 1), (-15, yb - 2)),
        "up": ((9, yb - 9), (-15, yb - 8)),
        "worried": ((9, yb - 10), (-15, yb + 2)),
        "sad": ((9, yb - 10), (-16, yb + 4)),
        "determined": ((10, yb + 12), (-15, yb - 8)),
        "think": ((9, yb - 3), (-15, yb - 3)) if side < 0 else ((9, yb - 9), (-15, yb - 12)),
        "smug": ((9, yb - 8), (-15, yb - 10)) if side < 0 else ((9, yb + 3), (-15, yb + 1)),
        "raise1": ((9, yb - 12), (-15, yb - 10)) if side > 0 else ((9, yb), (-15, yb - 1)),
        "drunk": ((9, yb - 10), (-15, yb - 4)) if side < 0 else ((9, yb - 4), (-15, yb - 9)),
        "bushy_kind": ((9, yb - 3), (-17, yb + 1)),
        "low": ((9, yb + 5), (-17, yb + 5)),
        "lift": ((9, yb - 5), (-17, yb - 2)),
        "squint": ((10, yb + 10), (-15, yb + 4)) if side < 0 else ((9, yb - 2), (-16, yb - 4)),
    }
    (ix, iy), (ox, oy) = table.get(kind, table["flat"])
    mid = ((ix * s + ox * s) / 2, (iy + oy) / 2 - (3 if kind in ("up", "flat", "smug", "raise1", "low", "lift") else 0))
    taper(c, [(ix * s, iy), mid, (ox * s, oy)], (w or X.li * 3.4) * k, col, w0=.75, w1=.3)


MOUTHS = ("smile", "soft", "warm", "grin", "open_smile", "drunk", "wavy", "wail", "wail_small", "firm", "flat", "smirk", "o",
          "frown", "tiny_smile")


def _open_shape(c, X, path, teeth=False, tongue=True, mood=0):
    c.drawPath(path, fill(MOUTH_IN))
    b = path.getBounds()
    c.save(); c.clipPath(path, doAntiAlias=True)
    if teeth:
        c.drawRect(skia.Rect.MakeLTRB(b.left(), b.top() - 2, b.right(), b.top() + min(10, b.height() * .3)), fill("#ffffff"))
    if tongue and b.height() > 12:
        c.drawPath(oval(b.centerX() + 3, b.bottom() - 2, b.width() * .3, b.height() * .32), fill(TONGUE))
    c.restore()
    c.drawPath(path, stroke(INKC, X.li * 1.7))


def _mouth(c, X, kind, mood=0.0, t=None):
    """centred at 0,0 in face space"""
    li = X.li
    if t is not None:                                             # lip-sync: openness t in the expression's mood
        if t < .08:
            kind = "smile" if mood > .35 else ("frown" if mood < -.35 else "flat")
        else:
            h = 6 + 30 * t; cu = 7 * mood; wd = 22 + 6 * abs(mood)
            p = smooth([(-wd, -cu), (0, -2 + cu * .2), (wd, -cu), (wd * .6, h * .7), (0, h), (-wd * .6, h * .7)], k=.18)
            _open_shape(c, X, p, teeth=mood > .3, mood=mood); return
    if kind == "smile":
        taper(c, [(-22, -4), (0, 9), (22, -4)], li * 2.0)
    elif kind == "soft":
        taper(c, [(-16, -1), (0, 6), (16, -1)], li * 1.8)
    elif kind == "warm":
        taper(c, [(-28, -6), (-14, 6), (0, 10), (14, 6), (28, -6)], li * 2.2)
        taper(c, [(-30, -11), (-28, -4)], li * 1.3); taper(c, [(30, -11), (28, -4)], li * 1.3)
    elif kind == "grin":
        p = smooth([(-36, -9), (-18, -4), (0, -3), (18, -4), (36, -9), (24, 18), (0, 34), (-24, 18)], k=.17)
        _open_shape(c, X, p, teeth=True)
    elif kind == "open_smile":
        p = smooth([(-26, -6), (0, -2), (26, -6), (16, 16), (0, 24), (-16, 16)], k=.17)
        _open_shape(c, X, p, teeth=False)
    elif kind == "drunk":
        p = smooth([(-24, -2), (2, -2), (30, -12), (24, 10), (4, 22), (-16, 12)], k=.17)
        _open_shape(c, X, p, teeth=True)
    elif kind == "wavy":
        taper(c, [(-22, 2), (-11, -5), (0, 2), (11, -5), (22, 2)], li * 1.9)
    elif kind == "wail":
        p = smooth([(-30, 8), (-14, -3), (0, -6), (14, -3), (30, 8), (20, 32), (0, 44), (-20, 32)], k=.17)
        _open_shape(c, X, p, teeth=False)
        c.drawPath(oval(0, -2, 18, 4.5), fill("#ffffff")); c.drawPath(oval(0, -2, 18, 4.5), stroke(INKC, li))
    elif kind == "wail_small":
        p = smooth([(-20, 6), (0, -4), (20, 6), (12, 20), (0, 25), (-12, 20)], k=.17)
        _open_shape(c, X, p, teeth=False)
    elif kind == "firm":
        taper(c, [(-18, 0), (0, 1), (18, -1)], li * 2.3)
    elif kind == "flat":
        taper(c, [(-14, 0), (14, 1)], li * 1.9)
    elif kind == "smirk":
        taper(c, [(-18, 3), (2, 2), (22, -9)], li * 2.0); taper(c, [(22, -9), (25, -13)], li)
    elif kind == "o":
        p = oval(0, 4, 8, 10); c.drawPath(p, fill(MOUTH_IN)); c.drawPath(p, stroke(INKC, li * 1.5))
    elif kind == "frown":
        taper(c, [(-20, 6), (0, -3), (20, 6)], li * 2.0)
    elif kind == "tiny_smile":                                    # the payoff: a short line whose corners clearly lift
        taper(c, [(-22, -8), (-12, 1), (0, 4), (12, 1), (22, -8)], li * 2.3)
        taper(c, [(-27, -13), (-22, -6)], li * 1.4); taper(c, [(27, -13), (22, -6)], li * 1.4)


def _at(c, x, y, sx, sy=1.0):
    c.save(); c.translate(x, y); c.scale(sx, sy)


def draw_face(c, X, ex, yaw, pitch, mouth=None, blink=0.0, look=None, spec=None):
    """ex: an EXPRESSIONS dict; spec: the character (brow colour, eye bags, wrinkles, beard covering the jaw)"""
    spec = spec or {}
    lk = look if look is not None else ex.get("look", (0, 0))
    bk = 1.0
    browcol = C(spec.get("brow_col", "#2a1d1f")); brow_w = spec.get("brow_w", None)
    for side in (-1, 1):
        x, y, sx, vis = fp(side * EYE_LON, EYE_LAT, yaw, pitch)
        if not vis:
            continue
        _at(c, x, y, sx, math.cos(math.radians(pitch)))
        _eye(c, X, ex["eyes"], side, blink if ex["eyes"] not in ("happy", "closed", "squeeze") else 0, lk, spec.get("eye_k", 1.12))
        if spec.get("bags"):
            taper(c, [(-10, 22), (0, 25), (10, 22)], X.li * 1.1)
        if spec.get("wrinkles") and ex["eyes"] != "squeeze":
            taper(c, [(side * 19, 6), (side * 25, 10), (side * 27, 16)], X.li * 1.0)
            taper(c, [(-12, -40), (12, -40)], X.li * .9) if side < 0 else None
        c.restore()
        bx, by, bsx, bvis = fp(side * EYE_LON, EYE_LAT, yaw, pitch)
        _at(c, bx, by, bsx)
        _brow(c, X, ex["brows"] if not spec.get("brow_kind") or ex["brows"] not in ("flat",) else spec["brow_kind"], side, bk,
              browcol, brow_w)
        c.restore()
    # cheeks: flat blush with hatch ticks, never a blurred glow
    if ex.get("blush"):
        kk = ex.get("blush_k", 1.0)
        for side in (-1, 1):
            x, y, sx, vis = fp(side * 40, -14, yaw, pitch)
            if not vis:
                continue
            _at(c, x, y, sx)
            c.drawPath(oval(0, 0, 15 * kk, 8 * kk), fill("#ef7d86", 150))
            for j in (-1, 0, 1):
                taper(c, [(j * 7 - 3, 3), (j * 7 + 3, -4)], X.li * .9, C("#c8505e"))
            c.restore()
    mx, my, msx, mvis = fp(0, MOUTH_LAT, yaw, pitch)
    if spec.get("mouth_dy"):
        my += spec["mouth_dy"]
    _at(c, mx, my, msx)
    if isinstance(mouth, (int, float)):
        _mouth(c, X, ex["mouth"], ex.get("mood", 0), t=float(mouth))
    else:
        _mouth(c, X, mouth or ex["mouth"], ex.get("mood", 0))
    c.restore()
    if ex.get("tears"):
        for side in (-1, 1):
            x, y, sx, vis = fp(side * EYE_LON, EYE_LAT - 4, yaw, pitch)
            if not vis:
                continue
            strm = smooth([(x - 7 * side * sx, y + 8), (x + 2 * side, y + 40), (x - 3 * side, y + 80), (x + 10 * side, y + 82),
                           (x + 12 * side, y + 40), (x + 9 * side * sx, y + 8)], k=.18)
            c.drawPath(strm, fill("#8fd3f4")); c.drawPath(strm, stroke(INKC, X.li * .9))
            c.drawPath(oval(x + 2 * side, y + 30, 2.5, 8), fill("#ffffff", 220))
            for j, (dx, dy, r) in enumerate(((34, -12, 6), (48, 6, 4.5))):
                d = smooth([(x + side * dx, y + dy - r * 1.9), (x + side * dx + r, y + dy), (x + side * dx, y + dy + r),
                            (x + side * dx - r, y + dy)], k=.2)
                c.drawPath(d, fill("#8fd3f4")); c.drawPath(d, stroke(INKC, X.li * .8))
    if ex.get("sweat"):
        x, y, sx, vis = fp(-48 if yaw >= 0 else 48, 30, yaw, pitch)
        d = smooth([(x, y - 16), (x + 8, y), (x, y + 8), (x - 8, y)], k=.2)
        c.drawPath(d, fill("#9ad8f6")); c.drawPath(d, stroke(INKC, X.li * .9)); c.drawCircle(x - 2, y - 1, 2.2, fill("#ffffff"))


# ------------------------------------------------------------------------------------------------ hair, beards, hats
def head_path(R=100.0):
    return oval(0, 0, R, R)


def _cap_region(yaw, pitch, lat_front, lat_side, lon_part=0.0, wav=0.0, seed=1, R=104.0):
    """the part of the (slightly bigger) head ball above a hairline: lat_front at the face, lat_side toward the ears"""
    pts = []
    for lon in range(-120, 121, 8):
        w = (abs(lon) / 90.0)
        lat = lat_front + (lat_side - lat_front) * min(1, w) ** 1.4 + wav * math.sin(lon * .21 + seed)
        a = math.radians(max(-92, min(92, lon + yaw)))
        pts.append((R * math.sin(a) * math.cos(math.radians(lat - pitch)), -R * math.sin(math.radians(lat - pitch))))
    pts = [(-R * 1.2, -R * .2)] + pts + [(R * 1.2, -R * .2), (R * 1.2, -R * 1.5), (-R * 1.2, -R * 1.5)]
    return inter(oval(0, 0, R, R), poly(pts))


def draw_hair_back(c, X, spec, yaw, pitch):
    """hair that hangs BEHIND the head (long side hair), drawn before the head"""
    h = spec.get("hair")
    col = spec.get("hair_col", "#4a3428")
    if h == "long_grey":
        p = smooth([(-102, -20), (-112, 40), (-96, 118), (-70, 120), (-74, 50), (74, 50), (70, 120), (96, 118), (112, 40),
                    (102, -20)], k=.16)
        cel(c, X, xform(p, tx=-yaw * .5), col, amt=12)
    if h == "bun":
        x, y, sx, vis = fp(0, 70, yaw * .3, pitch)
        cel(c, X, oval(x - yaw * .9, -96, 34, 28), col, amt=10)


def draw_hair_front(c, X, spec, yaw, pitch, crowned=False):
    h = spec.get("hair"); col = spec.get("hair_col", "#4a3428")
    if not h or h == "bald":
        return
    if h == "wisps":                                          # thin grey wisps sticking out above the ears
        for side in (-1, 1):
            x, y, sx, vis = fp(side * 88, 18, yaw, pitch)
            if abs(side * 88 + yaw) > 115:
                continue
            for j in range(3):
                taper(c, [(x - side * 4, y - 14 + j * 12), (x + side * 22, y - 22 + j * 14), (x + side * 34, y - 14 + j * 18)],
                      X.li * 2.2, C(col), w0=.6, w1=.2)
        return
    if h in ("tufts", "long_grey"):                           # old kings: grey curly tufts above the ears, under the crown
        for side in (-1, 1):
            x, y, sx, vis = fp(side * 86, 22, yaw, pitch)
            if abs(side * 86 + yaw) > 115:
                continue
            xo = x + side * 10
            t = union(oval(xo, y - 6, 20, 17), oval(xo + side * 4, y + 14, 18, 16), oval(xo - side * 6, y - 22, 16, 13))
            cel(c, X, t, col, amt=7)
        return
    if h == "short":                                          # young king / workers: a soft cap of hair with a fringe
        reg = _cap_region(yaw, pitch, 46, 6, wav=3.5, seed=spec.get("seed", 1))
        cel(c, X, reg, col, amt=16, gloss=.32)
        return
    if h == "swept":                                          # the smug young party king: a swoop over the brow
        reg = _cap_region(yaw, pitch, 42, 2, wav=2.5)
        x, y, sx, vis = fp(-18, 44, yaw, pitch)
        sw = smooth([(x - 52, y - 8), (x - 10, y - 30), (x + 40, y - 22), (x + 62, y + 6), (x + 30, y + 2), (x - 6, y + 12),
                     (x - 40, y + 8)], k=.2)
        cel(c, X, union(reg, sw), col, amt=16, gloss=.8)
        return
    if h == "bun":
        reg = _cap_region(yaw, pitch, 50, 14, wav=1.5)
        cel(c, X, reg, col, amt=16, gloss=.6)
        return


def draw_beard(c, X, spec, yaw, pitch):
    b = spec.get("beard"); col = spec.get("beard_col", "#e8e2da")
    if not b:
        return
    dx = math.sin(math.radians(yaw)) * 52
    if b == "full":                                           # a big jaw beard; the mouth sits on bare skin above it
        p = smooth([(-92, 2), (-98, 60), (-70, 140), (-30, 182), (8, 196), (44, 176), (78, 132), (98, 60), (92, 2), (74, 30),
                    (44, 52), (14, 60), (-18, 58), (-50, 48), (-76, 26)], k=.15)
        p = xform(p, tx=dx * .8)
        def strands(cc):
            for i in range(-3, 4):
                taper(cc, [(i * 22 + dx * .8, 80), (i * 24 + dx * .8 + 4, 130 - abs(i) * 8), (i * 20 + dx * .8, 165 - abs(i) * 12)],
                      X.li * 1.0, C(shade(col, .55)))
        cel(c, X, p, col, amt=22, deco=strands)
        mo = smooth([(-46 + dx, 30), (-20 + dx, 20), (0 + dx, 26), (20 + dx, 20), (46 + dx, 30), (24 + dx, 38), (0 + dx, 34),
                     (-24 + dx, 38)], k=.18)
        return ("moustache", mo, col)
    if b == "short":                                          # the boatman: a short grey jaw beard, stubble-rough
        p = smooth([(-90, 8), (-88, 58), (-56, 108), (-8, 126), (40, 116), (78, 72), (92, 8), (66, 44), (36, 68), (0, 72),
                    (-36, 66), (-66, 42)], k=.15)
        p = xform(p, tx=dx * .7)
        def ticks(cc):
            for i in range(-4, 5):
                taper(cc, [(i * 18 + dx * .7, 88 - abs(i) * 4), (i * 18 + dx * .7 + 3, 100 - abs(i) * 5)], X.li * .8,
                      C(shade(col, .6)))
        cel(c, X, p, col, amt=16, deco=ticks)
        mo = smooth([(-30 + dx, 33), (-12 + dx, 24), (0 + dx, 27), (12 + dx, 24), (30 + dx, 33), (12 + dx, 33), (0 + dx, 31),
                     (-12 + dx, 33)], k=.18)
        return ("moustache", mo, col)
    if b == "droop":                                          # the skinny king: a long thin drooping moustache
        mo = []
        for side in (-1, 1):
            mo.append(smooth([(dx + 2 * side, 22), (dx + side * 26, 24), (dx + side * 40, 46), (dx + side * 42, 86),
                              (dx + side * 34, 88), (dx + side * 30, 50), (dx + side * 18, 36), (dx, 34)], k=.17))
        return ("moustache", union(*mo), col)
    if b == "stubble":
        return None
    if b == "long":                                           # the timekeeper: a long white beard to the belly, the mouth left bare
        p = smooth([(-88, 4), (-92, 70), (-76, 150), (-44, 236), (-12, 296), (6, 306), (28, 280), (56, 220), (80, 144), (92, 70),
                    (88, 4), (70, 44), (40, 70), (0, 76), (-40, 70), (-70, 44)], k=.15)
        p = xform(p, tx=dx * .75)
        def strands(cc):
            for i in range(-3, 4):
                taper(cc, [(i * 20 + dx * .75, 110), (i * 17 + dx * .75 + 4, 190 - abs(i) * 14), (i * 10 + dx * .75, 260 - abs(i) * 30)],
                      X.li * .95, C(shade(col, .6)))
        cel(c, X, p, col, amt=24, deco=strands)
        mo = []
        for side in (-1, 1):                                  # a drooping white moustache that frames the mouth, never covers it
            L = MO_LIFT[0]                                    # 0 = drooping, 1 = lifted with the smile: the tips curl UP past the centre
            droop = [(2, 30), (24, 28), (40, 40), (46, 62), (38, 66), (30, 48), (16, 42), (0, 42)]
            lift = [(2, 36), (24, 34), (42, 28), (56, 16), (54, 26), (38, 40), (18, 46), (0, 46)]
            pts = [(dx + side * (u[0] + (v[0] - u[0]) * L), u[1] + (v[1] - u[1]) * L) for u, v in zip(droop, lift)]
            mo.append(smooth(pts, k=.17))
        return ("moustache", union(*mo), col)


def draw_moustache(c, X, m):
    if m:
        cel(c, X, m[1], m[2], amt=7)


def draw_ear(c, X, yaw, pitch):
    if abs(yaw) < 12:
        return
    side = -1 if yaw > 0 else 1
    x, y, sx, vis = fp(side * 84, -4, yaw, pitch)
    p = smooth([(x - side * 2, y - 16), (x + side * 13, y - 12), (x + side * 15, y + 6), (x + side * 2, y + 17)], False)
    c.drawPath(p, stroke(INKC, X.li * 1.6))


def crown_pts(yaw, rc=74.0, y0=-60.0, tilt=.2, n=72):
    out = []
    for i in range(n):
        th = 2 * math.pi * i / n; ph = th + math.radians(yaw)
        out.append((th, rc * math.sin(ph), y0 + tilt * rc * math.cos(ph), math.cos(ph)))
    return out


def draw_crown(c, X, yaw, kind="party", pitch=0):
    """a 3D ring of a crown that turns with the head. party = tall points with ball tips over a red velvet dome, jewels.
    circlet = a thin band with three small points (the quiet young king)."""
    gold, gold_sh = "#f3c13c", "#b8661c"
    if kind == "party":
        rc, y0, bh, ph_, n = 76.0, -56.0 - pitch * .8, 30.0, 52.0, 8
    else:
        rc, y0, bh, ph_, n = 82.0, -46.0 - pitch * .8, 13.0, 20.0, 3
    tilt = .22
    yr = math.radians(yaw)
    def P(th, h):
        ph = th + yr
        return rc * math.sin(ph), y0 - h + tilt * rc * math.cos(ph)
    ths = [2 * math.pi * k / n + (math.pi / n if kind == "party" else 0) for k in range(n)] if kind == "party" else \
        [math.radians(a) for a in (-38, 0, 38)]
    def spike(th, front):
        w = .21 if kind == "party" else .16
        a, b_ = P(th - w, bh * .7), P(th + w, bh * .7)
        t = P(th, bh + ph_)
        pth = smooth([a, (t[0] - 3, t[1] + 8), t, (t[0] + 3, t[1] + 8), b_, P(th, bh * .4)], k=.08)
        cel(c, X, pth, gold if front else mix(gold, gold_sh, .5), gold_sh, amt=6, rim=front)
        if kind == "party":
            cel(c, X, oval(t[0], t[1] - 3, 8.5, 8.5), gold if front else mix(gold, gold_sh, .5), gold_sh, amt=4, gloss=1.0 if front else 0)
    if kind == "party":
        for th in ths:
            if math.cos(th + yr) < 0:
                spike(th, False)
        # velvet dome
        top = []
        for i in range(0, 37):
            th = math.pi * i / 36 - math.pi / 2
            top.append((rc * .98 * math.sin(th), y0 - bh * .5 - 62 * math.cos(th) ** .9))
        dome = xform(smooth(top + [(rc * .98, y0), (-rc * .98, y0)], k=.12), tx=math.sin(yr) * 8)
        def fur(cc):
            pass
        cel(c, X, dome, "#c8283a", "#7a1430", amt=18, gloss=.8)
        x0, y0p = math.sin(yr) * 8, y0 - bh * .5 - 62
        cel(c, X, oval(x0, y0p - 8, 13, 12), gold, gold_sh, amt=5, gloss=1)
        c.drawPath(poly([(x0 - 3, y0p - 32), (x0 + 3, y0p - 32), (x0 + 3, y0p - 18), (x0 - 3, y0p - 18)]), fill(gold))
        cel(c, X, union(rrect(x0 - 4, y0p - 44, x0 + 4, y0p - 18, 3), rrect(x0 - 11, y0p - 37, x0 + 11, y0p - 30, 3)), gold, gold_sh, amt=3)
    # the band: front half of the ring between y0 and y0 - bh
    front = [(x, y) for th, x, y, z in crown_pts(yaw, rc, y0, tilt, 90) if z >= 0]
    fr = sorted([(th, x, y, z) for th, x, y, z in crown_pts(yaw, rc, y0, tilt, 180) if z >= -0.02], key=lambda q: q[1])
    lower = [(x, y) for th, x, y, z in fr]
    upper = [(x, y - bh) for th, x, y, z in fr][::-1]
    band = poly(lower + upper)
    def jewels(cc):
        for i, th in enumerate([2 * math.pi * k / n for k in range(n)] if kind == "party" else []):
            ph = th + yr
            if math.cos(ph) < .15:
                continue
            x, y = P(th, bh * .5)
            col = "#d8223a" if i % 2 == 0 else "#2f7ae0"
            cc.drawPath(oval(x, y, 7.5 * max(.35, math.cos(ph)), 8), fill(col))
            cc.drawPath(oval(x, y, 7.5 * max(.35, math.cos(ph)), 8), stroke(INKC, X.li * .9))
            cc.drawCircle(x - 2, y - 3, 2, fill("#ffffff"))
        taper(cc, [(lower[0][0], lower[0][1] - bh * .82), (0 + math.sin(yr) * rc * .2, y0 - bh * .82 + tilt * rc), (lower[-1][0], lower[-1][1] - bh * .82)], X.li * .8, C(gold_sh))
    cel(c, X, band, gold, gold_sh, amt=12, deco=jewels, gloss=.6)
    for th in ths:
        if math.cos(th + yr) >= 0:
            spike(th, True)


def draw_hood_back(c, X, spec, yaw):
    col = spec["hood"]
    dx = -math.sin(math.radians(yaw)) * 14
    p = smooth([(dx - 118, 10), (dx - 104, -96), (dx - 20, -146), (dx + 70, -128), (dx + 120, -40), (dx + 122, 60),
                (dx + 140, 160), (dx - 140, 160)], k=.16)
    cel(c, X, p, col, amt=26)


def draw_hood_front(c, X, spec, yaw):
    """the hood's rim comes over the top of the head and down the cheeks; it shades the brow"""
    col = spec["hood"]
    fx = math.sin(math.radians(yaw)) * 30
    outer = smooth([(-120, 20), (-106, -92), (-30, -140), (60, -128), (118, -50), (122, 30), (112, 110), (-112, 110)], k=.16)
    outer = xform(outer, tx=-math.sin(math.radians(yaw)) * 12)
    opening = oval(fx, 20, 84, 92)
    rim = minus(outer, opening)
    rim = minus(rim, rrect(-200, 70, 200, 260, 0))
    cel(c, X, rim, col, amt=20, deco=lambda cc: taper(cc, [(fx - 70, -40), (fx, -78), (fx + 70, -40)], X.li * 1.3, C(shade(col, .5))))


HATS = ("cloth_cap", "straw", "scarf", "helmet", "none")


def draw_hat(c, X, spec, yaw, pitch):
    h = spec.get("hat"); col = spec.get("hat_col", "#7a6a58")
    if not h:
        return
    yr = math.radians(yaw); dx = math.sin(yr) * 14
    if h == "cloth_cap":                                     # a soft floppy worker's cap
        p = smooth([(-98 + dx, -30), (-84 + dx, -86), (-20 + dx, -118), (60 + dx, -110), (108 + dx, -60), (100 + dx, -30),
                    (40 + dx, -44), (-40 + dx, -44)], k=.16)
        cel(c, X, p, col, amt=18, gloss=.5)
        taper(c, [(-92 + dx, -36), (0 + dx, -48), (98 + dx, -36)], X.li * 1.4)
    elif h == "straw":                                       # a wide straw hat: brim ellipse and crown
        brim = oval(dx * 1.2, -58, 158, 34)
        crown_ = smooth([(-68 + dx, -62), (-62 + dx, -118), (0 + dx, -134), (62 + dx, -118), (68 + dx, -62)], k=.18)
        def weave(cc):
            for i in range(-6, 7):
                taper(cc, [(i * 22 + dx * 1.2, -80), (i * 26 + dx * 1.2, -38)], X.li * .8, C("#b08a3a"))
        cel(c, X, brim, col, amt=12, deco=weave)
        cel(c, X, crown_, col, amt=16, gloss=.5)
        band = inter(crown_, rrect(-90 + dx, -82, 90 + dx, -64, 0))
        cel(c, X, band, "#a8452e", amt=5)
    elif h == "scarf":                                       # a headscarf knotted at the back
        reg = _cap_region(yaw, pitch, 50, -8, wav=0)
        cel(c, X, reg, col, amt=16, gloss=.4,
            deco=lambda cc: [taper(cc, [(-70 + i * 35 + dx, -60), (-60 + i * 35 + dx, -20)], X.li * .9, C(shade(col, .6))) for i in range(5)])
        side = -1 if yaw > 0 else 1
        kx = side * 96 - dx
        cel(c, X, union(oval(kx, -10, 16, 14), smooth([(kx, -4), (kx + side * 30, 30), (kx + side * 14, 40), (kx - side * 4, 8)], k=.2)), col, amt=6)
    elif h == "beret":                                       # the court painter's floppy beret, slumped to one side
        p = smooth([(-96 + dx, -48), (-90 + dx, -100), (-20 + dx, -124), (70 + dx, -116), (124 + dx, -84), (118 + dx, -58), (40 + dx, -62),
                    (-40 + dx, -58)], k=.16)
        cel(c, X, p, col, amt=18, gloss=.5)
        cel(c, X, oval(dx - 6, -126, 10, 9), col, amt=4)
    elif h == "tall":                                        # the adviser's tall stiff hat, a little brim, a gold band
        p = smooth([(-74 + dx, -60), (-80 + dx, -190), (-60 + dx, -236), (60 + dx, -236), (80 + dx, -190), (74 + dx, -60)], k=.1)
        cel(c, X, oval(dx, -60, 116, 22), col, amt=8)
        cel(c, X, p, col, amt=22, gloss=.6)
        band = inter(p, rrect(-90 + dx, -100, 90 + dx, -74, 0))
        cel(c, X, band, "#e0a83a", amt=5)
    elif h == "feather_cap":                                 # a courtier's soft cap with a long feather
        p = smooth([(-98 + dx, -40), (-80 + dx, -104), (0 + dx, -124), (84 + dx, -100), (100 + dx, -40)], k=.16)
        cel(c, X, p, col, amt=18, gloss=.5)
        fe = smooth([(30 + dx, -110), (90 + dx, -190), (150 + dx, -220), (120 + dx, -170), (60 + dx, -108)], k=.18)
        cel(c, X, fe, "#f2ece0", "#c8bcb0", amt=8)
    elif h == "helmet":                                      # a guard's kettle helmet (no weapon: the guards lead, they do not hurt)
        dome = smooth([(-96 + dx, -36), (-90 + dx, -92), (0 + dx, -126), (90 + dx, -92), (96 + dx, -36)], k=.18)
        brim = oval(dx, -38, 128, 20)
        cel(c, X, brim, col, amt=8)
        cel(c, X, dome, col, amt=22, gloss=1.1)
        cel(c, X, oval(dx, -124, 10, 8), "#c8a040", amt=4)


# ------------------------------------------------------------------------------------------------ bodies and clothes
ROBES = ("king", "boatman", "young_king", "timekeeper")
FLOUR, FLOUR_SH = "#f1ebe0", "#d9cfc0"


MO_LIFT = [0.0]


def draw_smile_cheeks(c, X, yaw, pitch, k=1.0):
    """a smile pushes the cheeks up: two round cheek apples (shade crescent under the eye) and crow's-foot crinkles; k 0..1;
    k > 1 adds a small glint by the eye"""
    for side in (-1, 1):
        x, y, sx, vis = fp(side * 44, 4, yaw, pitch)
        if not vis:
            continue
        r = 22 * min(1.0, k)
        arc = smooth([(x - r * 1.1, y - 2), (x, y - r * .7), (x + r * 1.1, y - 2)], False)
        c.drawPath(arc, stroke(INKC, X.li * 1.2))
        c.drawOval(skia.Rect.MakeXYWH(x - r * .9, y + 2, r * 1.8, r * .9), fill("#f4a0a8", 150))
        ex_, ey_, _, v2 = fp(side * 74, -26, yaw, pitch)
        if v2:
            for j in (-1, 0, 1):
                taper(c, [(ex_, ey_ + j * 9), (ex_ + side * 14 * min(1.0, k), ey_ + j * 13)], X.li * .9, C(INKC))
    if k > 1:
        gx, gy, _, v = fp(-60, -64, yaw, pitch)
        if v:
            st = poly([(gx, gy - 18), (gx + 4, gy - 4), (gx + 18, gy), (gx + 4, gy + 4), (gx, gy + 18), (gx - 4, gy + 4), (gx - 18, gy), (gx - 4, gy - 4)])
            c.drawPath(st, fill("#fff6c8")); c.drawPath(st, stroke(INKC, X.li * .6))


def draw_ruddy(c, X, yaw, pitch):
    """ruddy cheeks for K1 the baker in every expression: flat pink ovals with hatch ticks"""
    for side in (-1, 1):
        x, y, sx, vis = fp(side * 42, -16, yaw, pitch)
        if not vis:
            continue
        _at(c, x, y, sx)
        c.drawPath(oval(0, 0, 18, 10), fill("#ef7d86", 165))
        for j in (-1, 0, 1):
            taper(c, [(j * 8 - 3, 3), (j * 8 + 3, -4)], X.li * .9, C("#c8505e"))
        c.restore()


def draw_flour_face(c, X, yaw, pitch):
    """a flour smudge on one cheek and the nose-bridge: a dusty patch with its own thin ink edge and specks, so it reads on a
    white face (flour on white skin is invisible without the edge and the grey specks)"""
    x, y, sx, vis = fp(-50, 4, yaw, pitch)
    if vis:
        _at(c, x, y, sx)
        for j in range(2):                                     # two finger swipes across the cheek
            o = j * 11
            p = smooth([(-26, -4 + o), (-8, -12 + o), (16, -10 + o), (28, -2 + o), (14, -3 + o), (-6, -4 + o), (-22, 2 + o)], k=.18)
            c.drawPath(p, fill("#e4dbcc")); c.drawPath(p, stroke(C("#b8ac9c"), X.li * .8))
        for (dx, dy, r) in ((30, 10, 2.6), (-30, 14, 2.2), (6, 22, 2.0)):
            c.drawCircle(dx, dy, r, fill("#c4b8a8"))
        c.restore()
    x, y, sx, vis = fp(30, 52, yaw, pitch)
    if vis:
        _at(c, x, y, sx)
        for (dx, dy, r) in ((0, 0, 3.2), (9, 5, 2.4), (-7, 7, 2.0), (4, -7, 2.2)):
            c.drawCircle(dx, dy, r, fill("#c4b8a8"))
        c.restore()


BUILDS = {   # sw shoulder half width, bw belly half width, hw hem half width, neck: extra neck length (head lifted)
    "fat":    dict(sw=124, bw=196, hw=176, neck=0, sy=118),
    "skinny": dict(sw=80, bw=78, hw=92, neck=34, sy=124),
    "stocky": dict(sw=116, bw=132, hw=134, neck=0, sy=118),
    "mid":    dict(sw=106, bw=104, hw=112, neck=0, sy=120),
    "slim":   dict(sw=98, bw=90, hw=100, neck=4, sy=122),
    "old":    dict(sw=104, bw=112, hw=120, neck=0, sy=124),
    "small":  dict(sw=82, bw=86, hw=90, neck=0, sy=110),
}


def torso_path(B, L, yaw, full, sit=False):
    """the soft bean torso; L = bottom y. With yaw the body narrows a little and the centre moves"""
    sw, bw, hw = B["sw"], B["bw"], B["hw"]
    k = 1 - .1 * abs(math.sin(math.radians(yaw)))
    by = 300 if not sit else 290
    hy = L
    if not full:
        hw = max(hw, bw) * 1.28
    pts = [(-40, 76), (-sw * .72, 96), (-sw, 150), (-sw * 1.0 - (bw - sw) * .25, 220), (-bw, by), (-hw - (14 if full else 0), hy - 50),
           (-hw * .92 - (16 if full else 0), hy), (0, hy + 8), (hw * .92 + (16 if full else 0), hy), (hw + (14 if full else 0), hy - 50),
           (bw, by), (sw * 1.0 + (bw - sw) * .25, 220), (sw, 150), (sw * .72, 96), (40, 76)]
    if sit:
        pts[5] = (-bw - 34, hy - 70); pts[-6] = (bw + 34, hy - 70)
    pts = [(x * k, y) for x, y in pts]
    return smooth(pts, k=.16)


def ermine_dots(c, X, region_bounds, seed=3, step=46):
    rnd = np.random.default_rng(seed)
    x0, y0, x1, y1 = region_bounds
    j = 0
    for y in np.arange(y0, y1, step * .8):
        off = (j % 2) * step * .5; j += 1
        for x in np.arange(x0 + off, x1, step):
            xx, yy = x + rnd.uniform(-6, 6), y + rnd.uniform(-5, 5)
            tail = smooth([(xx, yy - 8), (xx + 4, yy + 4), (xx, yy + 9), (xx - 4, yy + 4)], k=.2)
            c.drawPath(tail, fill(INKC)); taper(c, [(xx - 6, yy - 10), (xx, yy - 6), (xx + 6, yy - 10)], X.li * .9)


def gold_chain(c, X, cx, yaw, top=150, depth=120, w=86):
    pts = []
    for i in range(15):
        t = i / 14; a = math.pi * t
        pts.append((cx - w * math.cos(a), top + depth * math.sin(a) ** 1.3))
    for x, y in pts:
        c.drawCircle(x, y, 7.5, fill("#f3c13c")); c.drawCircle(x, y, 7.5, stroke(INKC, X.li * .9))
    mx, my = cx, top + depth + 22
    cel(c, X, oval(mx, my, 24, 24), "#f3c13c", "#b8661c", amt=9, gloss=1.0,
        deco=lambda cc: (cc.drawPath(oval(mx, my, 10, 10), fill("#d8223a")), cc.drawPath(oval(mx, my, 10, 10), stroke(INKC, X.li * .8))))


def draw_clothes(c, X, spec, B, L, yaw, full, sit, layer):
    """layer 'body' = the main garment; 'over' = cape, cloak, apron, tabard over it (after back arms, before front arms)"""
    k = 1 - .1 * abs(math.sin(math.radians(yaw)))
    cx = math.sin(math.radians(yaw)) * B["sw"] * .42
    body = torso_path(B, L, yaw, full, sit)
    outfit = spec["outfit"]
    if layer == "body":
        col = spec["cloth"]
        def folds(cc):
            for i, fx in enumerate((-.55, -.2, .25, .6)):
                x = cx + fx * B["bw"]
                taper(cc, [(x, 330 + (i % 2) * 30), (x + fx * 12, min(L - 40, 520 + i * 20))], X.li * 1.1, C(shade(col, .55)))
            if outfit == "worker":
                taper(cc, [(cx, 110), (cx, 200)], X.li * 1.2, C(shade(col, .5)))
            if outfit in ("king", "young_king"):
                pass
        cel(c, X, body, col, amt=50 if B["bw"] < 150 else 70, deco=folds)
        if outfit == "king":                                           # the robe's ermine front trim from cape to hem
            trim = inter(body, rrect(cx - 26 * k, 200, cx + 26 * k, L + 30, 0))
            cel(c, X, trim, "#f6f1e6", SKIN_SH, amt=12, deco=lambda cc: ermine_dots(cc, X, (cx - 26, 220, cx + 26, L), 7, 30))
        if outfit == "young_king":                                     # cream tunic shows in the open front of the cloak; belt
            belt = inter(body, rrect(-300, 318, 300, 346, 0))
            cel(c, X, belt, "#7a4e34", amt=8)
            cel(c, X, rrect(cx - 15, 314, cx + 15, 350, 5), "#d9b04a", amt=5)
        if outfit in ("worker", "servant", "guard", "crowd", "boatman", "baker", "timekeeper"):
            if spec.get("belt"):
                belt = inter(body, rrect(-300, 330, 300, 352, 0))
                cel(c, X, belt, spec["belt"], amt=8)
        return body
    # ---- over-garments
    if outfit == "king":
        sw = B["sw"]
        cape = smooth([(-46, 74), (-sw * .8, 92), (-sw - 16, 150), (-sw - 22, 228), (-sw * .7, 262), (-sw * .35, 240),
                       (cx - 30, 262), (cx, 236), (cx + 30, 262), (sw * .35, 240), (sw * .7, 262), (sw + 22, 228), (sw + 16, 150),
                       (sw * .8, 92), (46, 74)], k=.14)
        cape = xform(cape, sx=k)
        cel(c, X, cape, "#f6f1e6", SKIN_SH, amt=26, deco=lambda cc: ermine_dots(cc, X, (-sw - 20, 100, sw + 20, 262), 11, 44))
        gold_chain(c, X, cx, yaw, top=150, depth=95 if B["bw"] < 150 else 110, w=min(80, sw * .62))
    elif outfit == "young_king":
        sw = B["sw"]
        cloak = minus(xform(smooth([(-52, 72), (-sw * .85, 90), (-sw - 10, 150), (-sw - 22, 360), (-sw - 26, L + 10), (sw + 26, L + 10),
                                    (sw + 22, 360), (sw + 10, 150), (sw * .85, 90), (52, 72)], k=.14), sx=k),
                      poly([(cx - 26, 100), (cx + 26, 100), (cx + 58, L + 20), (cx - 58, L + 20)]))
        cel(c, X, cloak, spec["cloak"], amt=40,
            deco=lambda cc: [taper(cc, [(cx + s_ * (60 + j * 30), 380), (cx + s_ * (66 + j * 34), L - 20)], X.li * 1.0,
                                   C(shade(spec["cloak"], .55))) for s_ in (-1, 1) for j in range(2)])
        collar = xform(smooth([(-58, 70), (-70, 102), (-28, 126), (0, 112), (28, 126), (70, 102), (58, 70)], k=.16), sx=k, tx=cx * .3)
        cel(c, X, collar, spec["cloak"], amt=12)
        cel(c, X, oval(cx, 120, 13, 13), "#f3c13c", "#b8661c", amt=5, gloss=1)
    elif outfit == "boatman":
        sw = B["sw"]
        cape = xform(smooth([(-70, 80), (-sw - 14, 130), (-sw - 22, 250), (-sw * .4, 290), (cx, 270), (sw * .4, 290), (sw + 22, 250),
                             (sw + 14, 130), (70, 80)], k=.15), sx=k)
        cel(c, X, cape, spec["hood"], amt=28,
            deco=lambda cc: [taper(cc, [(cx + j * 40, 140), (cx + j * 46, 270)], X.li, C(shade(spec["hood"], .55))) for j in (-1, 1)])
        rope = inter(body, rrect(-300, 345, 300, 360, 0))
        cel(c, X, rope, "#c8a46a", amt=5)
        c.drawPath(smooth([(cx + 10, 355), (cx + 24, 420), (cx + 16, 470)], False), stroke("#c8a46a", 9 / 1.0))
    elif outfit == "worker" and spec.get("apron"):
        ap = inter(body, xform(smooth([(-70, 190), (70, 190), (96, 600), (-96, 600)], k=.05), sx=k, tx=cx))
        def pocket(cc):
            cc.drawPath(rrect(cx - 34, 380, cx + 34, 430, 6), stroke(INKC, X.li * 1.1))
            for xx in (-1, 1):
                taper(cc, [(cx + xx * 66, 190), (cx + xx * 44, 90)], X.li * 0.1)
        cel(c, X, ap, spec["apron"], amt=34, deco=pocket)
        for xx in (-1, 1):
            c.drawPath(smooth([(cx + xx * 60, 194), (cx + xx * 48, 120), (cx + xx * 30, 84)], False), stroke(INKC, X.lw * 1.0 + 9))
            c.drawPath(smooth([(cx + xx * 60, 194), (cx + xx * 48, 120), (cx + xx * 30, 84)], False), stroke(spec["apron"], 9))
    elif outfit in ("servant", "guard"):
        tab = inter(body, xform(rrect(-62, 84, 62, 640, 20), sx=k, tx=cx))
        def emblem(cc):
            cc.drawRect(skia.Rect.MakeLTRB(cx - 70, 84, cx, 640), fill(spec.get("tab2", "#f3c13c")))
            if outfit == "guard":
                cc.drawPath(poly([(cx - 26, 250), (cx - 26, 212), (cx - 12, 230), (cx, 206), (cx + 12, 230), (cx + 26, 212), (cx + 26, 250)]),
                            fill("#f3c13c"))
                cc.drawPath(poly([(cx - 26, 250), (cx - 26, 212), (cx - 12, 230), (cx, 206), (cx + 12, 230), (cx + 26, 212), (cx + 26, 250)]),
                            stroke(INKC, X.li))
        cel(c, X, tab, spec["tab"], amt=30, deco=emblem if outfit == "servant" else emblem)
    elif outfit == "baker":                                            # a big white flour apron, bib to knee, dusted
        ap = inter(body, xform(smooth([(-74, 150), (74, 150), (112, 420), (118, L + 40), (-118, L + 40), (-112, 420)], k=.06), sx=k, tx=cx))
        def dust(cc):
            rnd = np.random.default_rng(5)
            for _ in range(26):
                xx, yy = cx + rnd.uniform(-100, 100), rnd.uniform(180, min(L, 700))
                cc.drawPath(oval(xx, yy, rnd.uniform(5, 13), rnd.uniform(3, 7), rnd.uniform(0, 180)), fill(FLOUR_SH))
            cc.drawPath(rrect(cx - 40, 400, cx + 40, 456, 8), stroke(INKC, X.li * 1.1))
            taper(cc, [(cx - 112, 352), (cx + 112, 352)], X.li * 1.0, C(shade("#f4efe6", .7)))
        cel(c, X, ap, "#f7f3ec", SKIN_SH, amt=34, deco=dust)
        for xx in (-1, 1):                                             # the neck strap
            c.drawPath(smooth([(cx + xx * 62, 156), (cx + xx * 46, 110), (cx + xx * 28, 80)], False), stroke(INKC, X.lw + 10))
            c.drawPath(smooth([(cx + xx * 62, 156), (cx + xx * 46, 110), (cx + xx * 28, 80)], False), stroke("#f7f3ec", 10))
    elif outfit == "timekeeper":                                       # a plain grey tabard with a small gold hourglass on it
        tab = inter(body, xform(rrect(-70, 84, 70, L + 30, 18), sx=k, tx=cx))
        def emblem(cc):
            ex_, ey_ = cx, 420
            g = poly([(ex_ - 18, ey_ - 24), (ex_ + 18, ey_ - 24), (ex_ + 3, ey_), (ex_ + 18, ey_ + 24), (ex_ - 18, ey_ + 24), (ex_ - 3, ey_)])
            cc.drawPath(g, fill("#e8b84a")); cc.drawPath(g, stroke(INKC, X.li * 1.1))
            cc.drawRect(skia.Rect.MakeLTRB(ex_ - 24, ey_ - 30, ex_ + 24, ey_ - 24), fill("#b8803a"))
            cc.drawRect(skia.Rect.MakeLTRB(ex_ - 24, ey_ + 24, ex_ + 24, ey_ + 30), fill("#b8803a"))
            taper(cc, [(cx - 52, 330), (cx - 50, L - 20)], X.li * 1.0, C(shade(spec["tab"], .6)))
            taper(cc, [(cx + 52, 330), (cx + 50, L - 20)], X.li * 1.0, C(shade(spec["tab"], .6)))
        cel(c, X, tab, spec["tab"], amt=30, deco=emblem)
    elif outfit == "crowd" and spec.get("shawl"):
        sh_ = xform(smooth([(-70, 78), (-B["sw"] - 10, 130), (-B["sw"] * .5, 210), (cx, 250), (B["sw"] * .5, 210), (B["sw"] + 10, 130), (70, 78)], k=.15), sx=k)
        cel(c, X, sh_, spec["shawl"], amt=22)


def draw_legs(c, X, spec, B, yaw, kind):
    """only for full figures: stubby legs and round-toed shoes. Robes cover the legs; only the shoes peek out."""
    shoes = spec.get("shoes", "#4a3030"); legc = spec.get("legs", "#6b5a58")
    robe = spec["outfit"] in ROBES
    if robe and kind != "sit":
        for side in (-1, 1):
            cel(c, X, oval(side * 46 + math.sin(math.radians(yaw)) * 14, 578, 40, 19), shoes, amt=9, gloss=.6)
        return
    if kind == "sit":
        for side in (-1, 1):
            if not robe:
                cel(c, X, tube([(side * 44, 440), (side * 52, 560)], 56), legc, amt=14)
            cel(c, X, oval(side * 54, 588, 40, 22), shoes, amt=10, gloss=.6)
        return
    sp = 1 if kind in ("walk", "walk_a", "walk_b") else 0
    flip = -1 if kind == "walk_b" else 1
    for side in (-1, 1):
        lift = (-24 if side * flip > 0 else 0) * sp
        fx = side * (40 + 18 * sp)
        if not robe:
            cel(c, X, tube([(side * 36, 430), (fx, 560 + lift)], 52), legc, amt=14)
        cel(c, X, oval(fx + side * 6 + math.sin(math.radians(yaw)) * 14, 584 + lift, 38, 20), shoes, amt=9, gloss=.6)


# ------------------------------------------------------------------------------------------------ arms, ball hands, props
def ik(sh, hand, l1, l2, bend):
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]; d = math.hypot(dx, dy) or 1
    if d >= l1 + l2 - 1:
        return ((sh[0] + hand[0]) / 2, (sh[1] + hand[1]) / 2)
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d); h = math.sqrt(max(0, l1 * l1 - a * a))
    mx, my = sh[0] + dx * a / d, sh[1] + dy * a / d
    return mx + bend * h * (-dy / d), my + bend * h * (dx / d)


def ball_hand(c, X, x, y, r=27):
    cel(c, X, oval(x, y, r, r), SKIN, SKIN_SH, amt=r * .5, gloss=.9)


def draw_arm(c, X, spec, sh, hand, bend, sleeve, w=50, bell=False, cuff=None, hold=None):
    el = ik(sh, hand, 128, 122, bend)
    pts = [sh, el, hand]
    t = tube(pts, w)
    if bell:                                                   # a robe sleeve that opens toward the wrist
        dx, dy = hand[0] - el[0], hand[1] - el[1]; d = math.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d; nx, ny = -uy, ux
        a, b = w * .5, w * .95
        m0 = (el[0] + ux * d * .25, el[1] + uy * d * .25)
        fl = smooth([(m0[0] + nx * a, m0[1] + ny * a), (hand[0] - ux * 8 + nx * b, hand[1] - uy * 8 + ny * b),
                     (hand[0] - ux * 2, hand[1] - uy * 2), (hand[0] - ux * 8 - nx * b, hand[1] - uy * 8 - ny * b),
                     (m0[0] - nx * a, m0[1] - ny * a)], k=.1)
        t = union(t, fl)
    if hold and hold.get("under"):
        hold["fn"](c, X, hand)
    if spec.get("rolled") and not bell:
        cel(c, X, tube([sh, el], w), sleeve, amt=w * .32)
        cel(c, X, tube([el, hand], w * .78), SKIN, SKIN_SH, amt=w * .25)
        ux_, uy_ = hand[0] - el[0], hand[1] - el[1]; dd = math.hypot(ux_, uy_) or 1; ux_, uy_ = ux_ / dd, uy_ / dd
        cel(c, X, tube([(el[0] - ux_ * 6, el[1] - uy_ * 6), (el[0] + ux_ * 16, el[1] + uy_ * 16)], w * 1.12, skia.Paint.kRound_Cap),
            sleeve, amt=8)
        if spec.get("flour"):
            for j, (fx_, fy_) in enumerate(((.55, -6), (.7, 8), (.8, -10))):
                c.drawCircle(el[0] + (hand[0] - el[0]) * fx_ + fy_ * .5, el[1] + (hand[1] - el[1]) * fx_ + fy_, 4.5, fill(FLOUR_SH))
    else:
        cel(c, X, t, sleeve, amt=w * .32)
    dx, dy = hand[0] - el[0], hand[1] - el[1]; d = math.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d
    if cuff:
        cw = w * (1.0 if bell else .62)
        cp = tube([(hand[0] - ux * 16 - uy * cw, hand[1] - uy * 16 + ux * cw), (hand[0] - ux * 16 + uy * cw, hand[1] - uy * 16 - ux * cw)], 22,
                  skia.Paint.kRound_Cap)
        cel(c, X, cp, cuff, amt=6, deco=(lambda cc: ermine_dots(cc, X, (hand[0] - 60, hand[1] - 60, hand[0] + 60, hand[1] + 60), 5, 26))
            if cuff == "#f6f1e6" else None)
    if hold and not hold.get("under") and hold.get("before_hand"):
        hold["fn"](c, X, hand)
    ball_hand(c, X, hand[0] + ux * 6, hand[1] + uy * 6)
    if hold and hold.get("after_hand"):
        hold["after_hand"](c, X, hand)
    return el


# props: each fn(c, X, hand) draws the prop held by a ball hand at `hand`; the ball is drawn over the grip
def p_goblet(tilt=0, wine=True, spill=False):
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(tilt)
        bowl = smooth([(-34, -78), (34, -78), (28, -40), (12, -22), (-12, -22), (-28, -40)], k=.12)
        stem = rrect(-6, -26, 6, 18, 3); foot = oval(0, 22, 24, 8)
        cel(c, X, foot, "#f3c13c", "#b8661c", amt=4)
        cel(c, X, stem, "#f3c13c", "#b8661c", amt=4)
        cel(c, X, bowl, "#f3c13c", "#b8661c", amt=14, gloss=1.1,
            deco=lambda cc: [cc.drawCircle(x, -54, 4.5, fill("#d8223a")) for x in (-14, 0, 14)])
        if wine:
            cel(c, X, oval(0, -78, 33, 7), "#8a1a3a", "#5a0e26", amt=3)
        if spill:
            for i, (dx, dy, r) in enumerate(((44, -96, 9), (64, -76, 7), (78, -50, 5.5))):
                d = smooth([(dx - r, dy), (dx, dy - r * 1.6), (dx + r, dy), (dx, dy + r)], k=.2)
                c.drawPath(d, fill("#9a1c40")); c.drawPath(d, stroke(INKC, X.li))
        c.restore()
    return dict(fn=fn, before_hand=True)


def p_drumstick(ang=-35):
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(ang)
        bone = union(rrect(-8, -10, 8, 58, 6), oval(-8, 60, 10, 10), oval(8, 60, 10, 10))
        cel(c, X, bone, "#f6efe0", "#cfc3b8", amt=5)
        meat = smooth([(0, -30), (-40, -64), (-46, -118), (-14, -150), (26, -140), (44, -98), (30, -58)], k=.16)
        def crisp(cc):
            for i in range(3):
                taper(cc, [(-24 + i * 18, -126 + i * 6), (-16 + i * 18, -96 + i * 8)], X.li * .9, C("#7a3a16"))
        cel(c, X, meat, "#c8742c", "#7e3a1a", amt=18, gloss=1.2, deco=crisp)
        c.restore()
    return dict(fn=fn, before_hand=True)


def p_oar(top=(-40, -470), bot=(60, 900)):
    def fn(c, X, h):
        pole = tube([top, bot], 22, skia.Paint.kButt_Cap)
        cel(c, X, pole, "#a8784a", "#6a4430", amt=7)
        bx, by = bot; ux, uy = bot[0] - top[0], bot[1] - top[1]; d = math.hypot(ux, uy); ux, uy = ux / d, uy / d
        blade = smooth([(bx - ux * 150 - uy * 14, by - uy * 150 + ux * 14), (bx - uy * 46, by + ux * 46), (bx + ux * 40, by + uy * 40),
                        (bx + uy * 46, by - ux * 46), (bx - ux * 150 + uy * 14, by - uy * 150 - ux * 14)], k=.12)
        cel(c, X, blade, "#b8885a", "#6a4430", amt=16)
    return dict(fn=fn, before_hand=True)


def p_hammer():
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(14)
        cel(c, X, rrect(-8, -150, 8, 40, 5), "#a8784a", "#6a4430", amt=5)
        cel(c, X, rrect(-40, -182, 40, -142, 8), "#8a94a0", "#4e5664", amt=10, gloss=1)
        c.restore()
    return dict(fn=fn, before_hand=True)


def p_hoe():
    def fn(c, X, h):
        a, b = (h[0] + 10, h[1] - 330), (h[0] + 2, h[1] + 300)
        cel(c, X, tube([a, b], 16, skia.Paint.kButt_Cap), "#a8784a", "#6a4430", amt=5)
        bl = poly([(a[0] - 10, a[1] - 4), (a[0] + 62, a[1] + 4), (a[0] + 58, a[1] + 34), (a[0] - 4, a[1] + 22)])
        cel(c, X, bl, "#8a94a0", "#4e5664", amt=8)
    return dict(fn=fn, before_hand=True)


def p_basket():
    def fn(c, X, h):
        b = smooth([(-80, -50), (80, -50), (66, 50), (-66, 50)], k=.08)
        b = moved(b, h[0] - 30, h[1] + 40)
        def weave(cc):
            bb = b.getBounds()
            for i in range(6):
                y = bb.top() + 12 + i * 17
                taper(cc, [(bb.left(), y), (bb.right(), y)], X.li * .8, C("#8a5a24"))
            for i in range(9):
                x = bb.left() + 10 + i * 18
                taper(cc, [(x, bb.top()), (x - 4, bb.bottom())], X.li * .6, C("#8a5a24"))
        bb = b.getBounds()
        for i, (dx, col) in enumerate(((-40, "#d8452e"), (0, "#e8b32e"), (36, "#7ab03a"), (-18, "#e86a2e"), (20, "#d8452e"))):
            cel(c, X, oval(bb.centerX() + dx, bb.top() - 8 - (i // 3) * 16, 20, 18), col, amt=7, gloss=1)
        cel(c, X, b, "#d4a050", "#8a5a24", amt=16, deco=weave)
    return dict(fn=fn, before_hand=True)


def p_plank():
    def fn(c, X, h):
        p = poly([(h[0] - 200, h[1] - 40), (h[0] + 330, h[1] - 6), (h[0] + 328, h[1] + 26), (h[0] - 202, h[1] - 8)])
        cel(c, X, p, "#c89a5e", "#80583a", amt=10, deco=lambda cc: taper(cc, [(h[0] - 160, h[1] - 22), (h[0] + 300, h[1] + 8)], X.li * .8, C("#80583a")))
    return dict(fn=fn, before_hand=True)


def p_tray():
    def fn(c, X, h):
        cx_, cy_ = 0, h[1] - 18
        tray = oval(cx_, cy_, 130, 26)
        cel(c, X, tray, "#d8dce4", "#8a90a4", amt=10, gloss=1)
        chick = smooth([(cx_ - 70, cy_ - 8), (cx_ - 60, cy_ - 56), (cx_ - 10, cy_ - 78), (cx_ + 50, cy_ - 62), (cx_ + 70, cy_ - 14)], k=.16)
        cel(c, X, chick, "#c8742c", "#7e3a1a", amt=18, gloss=1.2)
        for s_ in (-1, 1):
            cel(c, X, union(rrect(cx_ + s_ * 56 - 6, cy_ - 50, cx_ + s_ * 56 + 6, cy_ - 30, 4), oval(cx_ + s_ * 60, cy_ - 54, 9, 9)), "#f6efe0", amt=3)
    return dict(fn=fn, before_hand=True)


def p_hanky():
    def fn(c, X, h):
        p = smooth([(h[0] - 10, h[1] - 30), (h[0] + 40, h[1] - 50), (h[0] + 52, h[1] - 6), (h[0] + 30, h[1] + 40), (h[0] + 4, h[1] + 60),
                    (h[0] - 14, h[1] + 20)], k=.16)
        cel(c, X, p, "#f4f0f8", SKIN_SH, amt=10, deco=lambda cc: taper(cc, [(h[0] + 10, h[1] - 20), (h[0] + 20, h[1] + 30)], X.li * .8, C("#a8a0c0")))
    return dict(fn=fn, before_hand=True)


def p_shovel():
    def fn(c, X, h):
        a, b = (h[0] + 20, h[1] - 300), (h[0] - 10, h[1] + 230)
        cel(c, X, tube([a, b], 16, skia.Paint.kButt_Cap), "#a8784a", "#6a4430", amt=5)
        bl = smooth([(b[0] - 34, b[1] - 10), (b[0] + 34, b[1] - 6), (b[0] + 30, b[1] + 56), (b[0], b[1] + 80), (b[0] - 30, b[1] + 52)], k=.12)
        cel(c, X, bl, "#8a94a0", "#4e5664", amt=10, gloss=.8)
        cel(c, X, rrect(a[0] - 26, a[1] - 14, a[0] + 26, a[1] + 4, 6), "#a8784a", "#6a4430", amt=4)
    return dict(fn=fn, before_hand=True)


def p_dough(dx=64, dy=26):
    """bread dough on the counter under both hands (drawn under the arm)"""
    def fn(c, X, h):
        x0, y0 = h[0] + dx, h[1] + dy
        p = smooth([(x0 - 110, y0 + 20), (x0 - 90, y0 - 22), (x0 - 30, y0 - 40), (x0 + 40, y0 - 36), (x0 + 104, y0 - 10), (x0 + 110, y0 + 22),
                    (x0, y0 + 34)], k=.16)
        cel(c, X, p, "#f2dfb4", "#c8a470", amt=18, gloss=.7,
            deco=lambda cc: [cc.drawCircle(x0 + a, y0 + b, 4, fill(FLOUR)) for a, b in ((-60, -8), (30, -20), (70, 6), (-20, 12))])
    return dict(fn=fn, under=True)


def p_hanky_folded(dx=0, dy=-16):
    """a neatly folded white handkerchief held out flat on the palm (the boatman's offer)"""
    def fn(c, X, h):
        draw_hanky(c, X, h[0] + dx, h[1] + dy, 1.0)
    return dict(fn=fn, after_hand=fn)


def draw_hanky(c, X, x, y, k=1.0, n=1):
    """folded handkerchief(s) in local units: a small white square in perspective with a blue stitched border and a lace corner;
    n > 1 stacks them (the boatman's bench pile)"""
    for i in range(n):
        yy = y - i * 13 * k
        top = poly([(x - 52 * k, yy - 6 * k), (x + 2 * k, yy - 24 * k), (x + 56 * k, yy - 8 * k), (x + 2 * k, yy + 10 * k)])
        side = poly([(x - 52 * k, yy - 6 * k), (x + 2 * k, yy + 10 * k), (x + 56 * k, yy - 8 * k), (x + 56 * k, yy + 2 * k),
                     (x + 2 * k, yy + 20 * k), (x - 52 * k, yy + 4 * k)])
        cel(c, X, side, "#e4e0ee", "#b8b0cc", amt=4)
        def stitch(cc, yy=yy):
            q = poly([(x - 40 * k, yy - 6 * k), (x + 2 * k, yy - 19 * k), (x + 44 * k, yy - 8 * k), (x + 2 * k, yy + 5 * k)])
            pe = skia.Paint(AntiAlias=True, Color=C("#5d86c8"), Style=skia.Paint.kStroke_Style, StrokeWidth=X.li * .9,
                            PathEffect=skia.DashPathEffect.Make([7.0, 5.0], 0))
            cc.drawPath(q, pe)
        cel(c, X, top, "#fbf9fc", "#cfc8dc", amt=6, deco=stitch)


def p_jug(tilt=-50):
    """a tall pewter wine jug, pouring: a red stream falls from its lip"""
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(tilt)
        body = smooth([(-34, -10), (-44, 60), (-36, 120), (36, 120), (44, 60), (34, -10), (24, -40), (40, -66), (-30, -60), (-26, -40)], k=.14)
        cel(c, X, body, "#b8bcc8", "#6a7080", amt=14, gloss=1)
        c.restore()
        a = math.radians(tilt); lx, ly = h[0] + (-30 * math.cos(a) + 66 * math.sin(a)), h[1] + (-30 * math.sin(a) - 66 * math.cos(a))
        st = smooth([(lx, ly), (lx - 8, ly + 60), (lx - 10, ly + 150)], False)
        c.drawPath(st, stroke(INKC, X.lw + 9)); c.drawPath(st, stroke("#9a1c40", 9))
    return dict(fn=fn, before_hand=True)


def p_plan():
    """a rolled plan (a scroll) carried under the arm / in the hand"""
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(-18)
        cel(c, X, rrect(-120, -16, 120, 16, 14), "#f0e4c4", "#b8a07a", amt=8,
            deco=lambda cc: [taper(cc, [(x, -14), (x, 14)], X.li, C("#b8a07a")) for x in (-60, 0, 60)])
        cel(c, X, oval(120, 0, 12, 16), "#e8d8b0", "#b8a07a", amt=4)
        cel(c, X, rrect(-30, -18, -14, 18, 3), "#c8283c", amt=3)
        c.restore()
    return dict(fn=fn, before_hand=True)


def p_palette():
    def fn(c, X, h):
        p = smooth([(h[0] - 100, h[1] - 20), (h[0] - 40, h[1] - 70), (h[0] + 60, h[1] - 60), (h[0] + 100, h[1] - 10), (h[0] + 60, h[1] + 40),
                    (h[0] - 50, h[1] + 44)], k=.16)
        p = minus(p, oval(h[0] - 50, h[1] + 4, 14, 12))
        def blobs(cc):
            for (dx, dy, col) in ((-20, -40, "#5d86c8"), (20, -42, "#5d86c8"), (56, -24, "#d8223a"), (60, 10, "#f3c13c"), (20, 20, "#ffffff")):
                cc.drawPath(oval(h[0] + dx, h[1] + dy, 13, 10), fill(col)); cc.drawPath(oval(h[0] + dx, h[1] + dy, 13, 10), stroke(INKC, X.li))
        cel(c, X, p, "#c89a62", "#8a5a34", amt=10, deco=blobs)
    return dict(fn=fn, before_hand=True)


def p_brush(blue=True):
    def fn(c, X, h):
        cel(c, X, tube([(h[0] - 10, h[1] + 40), (h[0] + 30, h[1] - 150)], 12, skia.Paint.kButt_Cap), "#a8784a", "#6a4430", amt=4)
        tip = smooth([(h[0] + 24, h[1] - 146), (h[0] + 40, h[1] - 150), (h[0] + 40, h[1] - 196), (h[0] + 32, h[1] - 214), (h[0] + 26, h[1] - 192)], k=.15)
        cel(c, X, tip, "#4a7ad0" if blue else "#5a4a3a", amt=4)
        if blue:
            d = smooth([(h[0] + 32, h[1] - 120), (h[0] + 38, h[1] - 104), (h[0] + 32, h[1] - 96), (h[0] + 26, h[1] - 104)], k=.2)
            c.drawPath(d, fill("#6a9ae8")); c.drawPath(d, stroke(INKC, X.li * .8))
    return dict(fn=fn, before_hand=True)


def p_palace():
    """a little palace model on a red cushion, held on both palms"""
    def fn(c, X, h):
        x0, y0 = h[0] + 110, h[1] - 10
        cel(c, X, rrect(x0 - 130, y0 - 20, x0 + 130, y0 + 24, 18), "#c8283c", "#7a1028", amt=10)
        for k_, (dx, w, hh) in enumerate(((-70, 34, 150), (70, 34, 150), (0, 120, 100))):
            cel(c, X, rrect(x0 + dx - w / 2, y0 - 20 - hh, x0 + dx + w / 2, y0 - 18, 4), "#f4ead8", "#c8a8b8", amt=8,
                deco=lambda cc, dx=dx, hh=hh: cc.drawPath(rrect(x0 + dx - 7, y0 - hh * .7, x0 + dx + 7, y0 - hh * .45, 3), fill("#ffd27a")))
            if k_ < 2:
                cel(c, X, poly([(x0 + dx - 26, y0 - 20 - hh), (x0 + dx + 26, y0 - 20 - hh), (x0 + dx, y0 - 80 - hh)]), "#4a6aa8", amt=8)
        cel(c, X, poly([(x0 - 70, y0 - 120), (x0 + 70, y0 - 120), (x0, y0 - 168)]), "#4a6aa8", amt=10)
    return dict(fn=fn, before_hand=True)


def p_fan():
    def fn(c, X, h):
        cel(c, X, tube([(h[0], h[1] + 30), (h[0] + 10, h[1] - 200)], 12, skia.Paint.kButt_Cap), "#a8784a", "#6a4430", amt=4)
        fan = union(*[oval(h[0] + 10 + math.cos(a) * 70, h[1] - 230 + math.sin(a) * 70, 34, 50, math.degrees(a) + 90)
                      for a in np.linspace(-math.pi * .95, -math.pi * .05, 7)])
        cel(c, X, fan, "#2f9a8a", "#1a5a54", amt=16, gloss=.6)
    return dict(fn=fn, before_hand=True)


def p_grape():
    def fn(c, X, h):
        cel(c, X, oval(h[0] + 4, h[1] - 34, 16, 16), "#8a4aaa", "#4a1e6a", amt=6, gloss=1)
    return dict(fn=fn, before_hand=True)


PROPS = dict(goblet=p_goblet, drumstick=p_drumstick, oar=p_oar, hammer=p_hammer, hoe=p_hoe, basket=p_basket, plank=p_plank,
             tray=p_tray, hanky=p_hanky, shovel=p_shovel, dough=p_dough, hanky_folded=p_hanky_folded, jug=p_jug, plan=p_plan,
             palette=p_palette, brush=p_brush, palace=p_palace, fan=p_fan, grape=p_grape)

# ------------------------------------------------------------------------------------------------ poses
# arms: (side, hand (x, y), bend sign, layer 'front'|'back', prop name or None, prop kwargs); legs 'stand'|'walk'|'sit'
POSES = {
    "idle":     dict(arms=[(-1, (-150, 420), 1, "front", None, {}), (1, (150, 420), -1, "front", None, {})]),
    "feast":    dict(arms=[(-1, (-172, 120), 1, "front", "goblet", dict(tilt=-10)), (1, (168, 168), -1, "front", "drumstick", dict(ang=-4))]),
    "toast":    dict(arms=[(-1, (-215, -70), -1, "back", "goblet", dict(tilt=-8, spill=True)), (1, (66, 330), -1, "front", None, {})]),
    "drink":    dict(arms=[(1, (215, -40), 1, "back", "goblet", dict(tilt=34, spill=True)), (-1, (-60, 330), 1, "front", None, {})]),
    "fret":     dict(arms=[(-1, (-34, 262), 1, "front", None, {}), (1, (36, 270), -1, "front", None, {})]),
    "beg":      dict(arms=[(-1, (-24, 182), 1, "front", None, {}), (1, (26, 186), -1, "front", "hanky", {})]),
    "dragged":  dict(arms=[(-1, (-250, 150), -1, "back", None, {}), (1, (250, 150), 1, "back", None, {})]),
    "reach":    dict(arms=[(-1, (-270, 40), -1, "back", None, {}), (1, (200, 230), 1, "back", None, {})]),
    "calm":     dict(arms=[(-1, (-26, 360), 1, "front", None, {}), (1, (28, 366), -1, "front", None, {})]),
    "think":    dict(arms=[(1, (44, 112), -1, "front", None, {}), (-1, (70, 318), 1, "front", None, {})]),
    "wave":     dict(arms=[(1, (240, -70), 1, "back", None, {}), (-1, (-150, 420), 1, "front", None, {})]),
    "open":     dict(arms=[(-1, (-230, 230), -1, "back", None, {}), (1, (230, 230), 1, "back", None, {})]),
    "throne":   dict(arms=[(-1, (-190, 330), -1, "back", None, {}), (1, (190, 330), 1, "back", None, {})], legs="sit"),
    "oar":      dict(arms=[(1, (168, 170), -1, "front", "oar", dict(top=(150, -430), bot=(192, 700))), (-1, (-40, 352), 1, "front", None, {})]),
    "hammer":   dict(arms=[(1, (150, 112), -1, "back", "hammer", {}), (-1, (-150, 420), 1, "front", None, {})]),
    "plank":    dict(arms=[(-1, (-150, 60), 1, "back", "plank", {}), (1, (150, 420), -1, "front", None, {})]),
    "hoe":      dict(arms=[(1, (176, 190), -1, "front", "hoe", {}), (-1, (150, 330), 1, "front", None, {})]),
    "basket":   dict(arms=[(-1, (-150, 330), 1, "front", "basket", {}), (1, (150, 420), -1, "front", None, {})]),
    "shovel":   dict(arms=[(1, (120, 260), -1, "front", "shovel", {}), (-1, (110, 120), 1, "front", None, {})]),
    "tray":     dict(arms=[(-1, (-112, 330), 1, "front", "tray", {}), (1, (112, 330), -1, "front", None, {})]),
    "lead":     dict(arms=[(1, (250, 150), 1, "front", None, {}), (-1, (-150, 420), 1, "front", None, {})]),
    "cheer":    dict(arms=[(-1, (-200, -80), -1, "back", None, {}), (1, (200, -80), 1, "back", None, {})]),
    "point":    dict(arms=[(1, (275, 120), 1, "back", None, {}), (-1, (-150, 420), 1, "front", None, {})]),
    # K1 the baker: both ball hands pressed into the dough on the counter
    "knead":    dict(arms=[(-1, (-70, 296), 1, "front", "dough", {}), (1, (74, 302), -1, "front", None, {})]),
    # the timekeeper and the Year Glass (the glass stands to the screen-RIGHT; mirror=True for a glass on the left)
    "keep":     dict(arms=[(-1, (-22, 330), 1, "front", None, {}), (1, (24, 334), -1, "front", None, {})]),
    "flip_a":   dict(arms=[(1, (250, -40), 1, "back", None, {}), (-1, (236, 180), 1, "front", None, {})]),
    "flip_b":   dict(arms=[(1, (252, 60), 1, "back", None, {}), (-1, (240, 270), 1, "front", None, {})]),
    "steady":   dict(arms=[(1, (250, 40), 1, "back", None, {}), (-1, (244, 250), 1, "front", None, {})]),
    # seated on the throne (legs "sit"), for the locked camera
    "throne_cup":   dict(arms=[(-1, (-262, 150), -1, "back", "goblet", dict(tilt=-4)), (1, (190, 330), 1, "back", None, {})], legs="sit"),
    "throne_sip":   dict(arms=[(1, (46, 118), -1, "front", "goblet", dict(tilt=-34)), (-1, (-190, 330), -1, "back", None, {})], legs="sit"),
    "throne_toast": dict(arms=[(1, (215, -80), 1, "back", "goblet", dict(tilt=-8, spill=True)), (-1, (-190, 330), -1, "back", None, {})], legs="sit"),
    "throne_point": dict(arms=[(1, (270, -40), 1, "back", None, {}), (-1, (-190, 330), -1, "back", None, {})], legs="sit"),
    "throne_lap":   dict(arms=[(-1, (-70, 380), 1, "front", None, {}), (1, (74, 384), -1, "front", None, {})], legs="sit"),
    "throne_drum":  dict(arms=[(1, (176, 150), -1, "front", "drumstick", dict(ang=-10)), (-1, (-180, 240), 1, "front", None, {})]),
    # standing extras
    "pour":     dict(arms=[(1, (210, 60), 1, "back", "jug", dict(tilt=-58)), (-1, (-30, 340), 1, "front", None, {})]),
    "offer_palace": dict(arms=[(1, (150, 210), -1, "front", "palace", {}), (-1, (-40, 230), 1, "front", None, {})]),
    "fan":      dict(arms=[(1, (190, 40), 1, "back", "fan", {}), (-1, (-150, 420), 1, "front", None, {})]),
    "offer_grape": dict(arms=[(1, (240, 120), 1, "back", "grape", {}), (-1, (-150, 420), 1, "front", None, {})]),
    "bow":      dict(arms=[(-1, (-40, 300), 1, "front", None, {}), (1, (40, 304), -1, "front", None, {})]),
    "lift":     dict(arms=[(-1, (-150, 80), -1, "back", None, {}), (1, (150, 80), 1, "back", None, {})]),
    "hug":      dict(arms=[(-1, (-130, -150), -1, "back", None, {}), (1, (130, -150), 1, "back", None, {})]),
    "walk":     dict(arms=[(-1, (-150, 400), 1, "front", None, {}), (1, (150, 400), -1, "front", None, {})], legs="walk"),
    "walk_plan": dict(arms=[(1, (110, 250), -1, "front", "plan", {}), (-1, (-150, 400), 1, "front", None, {})], legs="walk"),
    "glance_plan": dict(arms=[(1, (110, 250), -1, "front", "plan", {}), (-1, (-60, 360), 1, "front", None, {})]),
    "paint":    dict(arms=[(1, (170, 90), -1, "back", "brush", {}), (-1, (-160, 240), 1, "front", "palette", {})]),
    "doze":     dict(arms=[(-1, (-22, 330), 1, "front", None, {}), (1, (24, 334), -1, "front", None, {})]),
    "whoop":    dict(arms=[(-1, (-200, -90), -1, "back", None, {}), (1, (200, -90), 1, "back", None, {})]),
    # the boatman offers the folded hanky on his palm
    "offer":    dict(arms=[(1, (226, 236), -1, "front", "hanky_folded", {}), (-1, (-40, 352), 1, "front", None, {})]),
}

# ------------------------------------------------------------------------------------------------ the cast
KING_ROBE = dict(outfit="king", cloth="#c42a3c", sleeve="#c42a3c", cuff="#f6f1e6", bell=True, crown="party", shoes="#5a2a2a")
CAST = {
    "king_fat":    dict(KING_ROBE, build="fat", hair="tufts", hair_col="#e4ded8", brow_col="#8a807e", pose="feast", expression="feast",
                        label="PARTY KING 1 - the fat one"),
    "king_skinny": dict(KING_ROBE, build="skinny", hair="wisps", hair_col="#d8d2cc", beard="droop", beard_col="#d8d2cc",
                        brow_col="#8a807e", bags=True, pose="drink", expression="drunk", label="PARTY KING 2 - the skinny one"),
    "king_beard":  dict(KING_ROBE, build="stocky", hair="tufts", hair_col="#b0562e", beard="full", beard_col="#b8602e",
                        brow_col="#7a3a1e", brow_w=None, pose="fret", expression="worried", label="PARTY KING 3 - the bearded one"),
    "king_young":  dict(KING_ROBE, build="mid", hair="swept", hair_col="#2e2a3a", pose="toast", expression="smug",
                        label="PARTY KING 4 - young and smug"),
    "young_king":  dict(outfit="young_king", build="slim", cloth="#ece2ca", sleeve="#5d7087", cloak="#5d7087", cuff="#e6dcc4",
                        hair="short", hair_col="#6a4630", crown="circlet", shoes="#5a3e2e", pose="calm", expression="calm",
                        label="THE QUIET YOUNG KING"),
    "boatman":     dict(outfit="boatman", build="old", cloth="#5e5246", sleeve="#5e5246", hood="#6e5c48", beard="short",
                        beard_col="#e4e0da", brow_col="#9a948e", brow_kind="bushy_kind", brow_w=None, wrinkles=True, shoes="#3e3030",
                        pose="oar", expression="kind", label="THE BOATMAN"),
    "builder":     dict(outfit="worker", build="stocky", cloth="#d0703a", sleeve="#d0703a", apron="#8a5a3a", hat="cloth_cap",
                        hat_col="#7a7064", legs="#5a4a40", belt=None, pose="hammer", expression="work", label="BUILDER"),
    "farmer":      dict(outfit="worker", build="mid", cloth="#6e9a3c", sleeve="#6e9a3c", hat="straw", hat_col="#e8c45c",
                        legs="#6a5440", belt="#7a4e34", beard="stubble", pose="hoe", expression="smile", label="FARMER"),
    "worker":      dict(outfit="worker", build="mid", cloth="#3f78b8", sleeve="#3f78b8", hat="scarf", hat_col="#d8452e",
                        legs="#4a4048", belt="#5a3a2a", pose="basket", expression="cheer", label="WORKER"),
    "mason":       dict(outfit="worker", build="slim", cloth="#8a6aa8", sleeve="#8a6aa8", hair="short", hair_col="#2e2a3a",
                        apron="#c8b490", legs="#4a4048", pose="plank", expression="work", seed=4, label="WORKER - planks"),
    "servant":     dict(outfit="servant", build="slim", cloth="#f0e8da", sleeve="#f0e8da", tab="#b8283a", tab2="#f3c13c",
                        hair="short", hair_col="#3a2a26", pose="tray", expression="neutral", legs="#4a3a3a", label="SERVANT"),
    "guard":       dict(outfit="guard", build="stocky", cloth="#8a94a0", sleeve="#8a94a0", tab="#b8283a", tab2="#b8283a",
                        hat="helmet", hat_col="#9aa4b0", pose="lead", expression="neutral", legs="#4a3a3a", label="PALACE GUARD"),
    "baker":       dict(outfit="baker", build="fat", cloth="#c98a52", sleeve="#c98a52", rolled=True, flour=True, ruddy=True,
                        hair="tufts", hair_col="#e4ded8", brow_col="#8a807e", belt=None, legs="#6a5040", pose="knead",
                        expression="jolly", label="K1 THE BAKER (the fat king before the crown)"),
    "timekeeper":  dict(outfit="timekeeper", build="small", cloth="#5a5468", sleeve="#5a5468", tab="#a4a2ac", hair="wisps",
                        hair_col="#ece8e4", beard="long", beard_col="#e2dee8", brow_col="#b4acb4", brow_w=None, bags=True, shoes="#3e3030", pose="keep", expression="deadpan", label="THE TIMEKEEPER"),
    "painter":     dict(outfit="crowd", build="mid", cloth="#c8963a", sleeve="#c8963a", hat="beret", hat_col="#4a3a5a", hair="short",
                        hair_col="#3a2a26", beard="droop", beard_col="#3a2a26", legs="#4a3a3a", pose="paint", expression="deadpan",
                        label="THE COURT PAINTER"),
    "crowd_a":     dict(outfit="crowd", build="mid", cloth="#d89a2e", sleeve="#d89a2e", hair="short", hair_col="#4a3428",
                        pose="wave", expression="cheer", label="SHORE CROWD"),
    "crowd_b":     dict(outfit="crowd", build="small", cloth="#c0505a", sleeve="#c0505a", hat="scarf", hat_col="#e8d8b8",
                        shawl="#e8d8b8", pose="calm", expression="smile", label="SHORE CROWD"),
    "crowd_c":     dict(outfit="crowd", build="old", cloth="#4f8a7a", sleeve="#4f8a7a", hair="tufts", hair_col="#e4ded8",
                        beard="short", beard_col="#e4e0da", pose="idle", expression="neutral", label="SHORE CROWD"),
    "crowd_d":     dict(outfit="crowd", build="small", cloth="#7a5ab0", sleeve="#7a5ab0", hair="bun", hair_col="#2a2228",
                        pose="cheer", expression="cheer", label="SHORE CROWD"),
    "crowd_e":     dict(outfit="crowd", build="mid", cloth="#5a7ab8", sleeve="#5a7ab8", hair="short", hair_col="#b0562e", seed=7,
                        pose="point", expression="surprised", label="SHORE CROWD"),
}


def names(): return list(CAST)
def poses(): return list(POSES)
def expressions(): return list(EXPRESSIONS)


def _shoulders(B):
    return (-B["sw"] * .86, B["sy"] + 18), (B["sw"] * .86, B["sy"] + 18)


def draw(c, name, x, y, scale=1.0, pose=None, expression=None, yaw=0, pitch=0, mouth=None, blink=0.0, look=None, full=False,
         prop=True, mirror=False, crown="default", legs=None, tilt=0.0):
    spec = CAST[name]
    crown_kind = spec.get("crown") if crown == "default" else crown
    pose = pose or spec["pose"]; expression = expression or spec["expression"]
    P = pose if isinstance(pose, dict) else POSES[pose]; ex = expression if isinstance(expression, dict) else EXPRESSIONS[expression]
    legk = legs or P.get("legs", "stand")
    B = BUILDS[spec["build"]]
    X = Ctx(scale)
    sit = legk == "sit"
    robe = spec["outfit"] in ROBES
    L = ((570 if robe else 470) if not sit else 420) if full else 1150
    neck = B["neck"]
    c.save(); c.translate(x, y); c.scale(scale, scale)
    # the whole body hangs from the head centre; a long neck lifts the head
    c.save(); c.translate(0, neck)
    arms = []
    for (side, hand, bend, layer, pname, pkw) in P["arms"]:
        if mirror:
            side, hand, bend = -side, (-hand[0], hand[1]), -bend
        arms.append((side, hand, bend, layer, pname, pkw))
    sL, sR = _shoulders(B)
    hold_fx = lambda pname, pkw: (PROPS[pname](**pkw) if (pname and prop) else None)
    if full and not robe:
        draw_legs(c, X, spec, B, yaw, "sit" if sit else legk)
    if spec.get("hood"):
        c.save(); c.translate(0, -neck); draw_hood_back(c, X, spec, yaw); c.restore()
    hands = []
    for (side, hand, bend, layer, pname, pkw) in arms:
        if layer == "back":
            sh = sL if side < 0 else sR
            draw_arm(c, X, spec, sh, hand, bend, spec["sleeve"], w=50, bell=spec.get("bell", False), cuff=spec.get("cuff"),
                     hold=hold_fx(pname, pkw)); hands.append(hand)
    if neck:
        cel(c, X, rrect(-24, 20 - neck, 24, 100, 12), SKIN, SKIN_SH, amt=10)
    if full and sit:                                    # seated: the drape over the shins, behind the torso and lap
        k_ = 1 - .1 * abs(math.sin(math.radians(yaw)))
        drape = xform(smooth([(-B["bw"] * .95, 430), (B["bw"] * .95, 430), (B["bw"] * .82, 575), (0, 584), (-B["bw"] * .82, 575)], k=.12), sx=k_)
        cel(c, X, drape, spec["cloth"] if spec["outfit"] != "young_king" else spec["cloak"], amt=30,
            deco=lambda cc: [taper(cc, [(j * 34, 450), (j * 38, 570)], X.li, C(shade(spec["cloth"], .55))) for j in (-1, 0, 1)])
    draw_clothes(c, X, spec, B, L, yaw, full, sit, "body")
    if full and sit:                                    # the lap: thighs coming toward us, two knees
        lapc = spec["cloth"] if spec["outfit"] != "young_king" else spec["cloak"]
        for sd in (-1, 1):
            kn = xform(oval(sd * B["bw"] * .5, 430, B["bw"] * .56, 52), sx=k_)
            cel(c, X, kn, lapc, amt=20, gloss=.4)
    draw_clothes(c, X, spec, B, L, yaw, full, sit, "over")
    if full and robe:                                   # the shoes peek out under the robe hem
        draw_legs(c, X, spec, B, yaw, "sit" if sit else legk)
    c.restore()
    # ---- the head (lifted by the neck); tilt = a roll of the head about its centre (degrees)
    c.save(); c.rotate(tilt)
    draw_hair_back(c, X, spec, yaw, pitch)
    cel(c, X, head_path(), SKIN, SKIN_SH, amt=30, gloss=.55)
    draw_ear(c, X, yaw, pitch)
    if spec.get("hood"):
        # the hood shades the brow: a hard shadow band under its rim
        c.save(); c.clipPath(head_path(), doAntiAlias=True)
        fx = math.sin(math.radians(yaw)) * 30
        c.drawPath(minus(oval(0, 0, 130, 130), oval(fx, 40, 92, 96)), fill(SKIN_SH)); c.restore()
    MO_LIFT[0] = float(ex.get("mo_lift", 0.0))
    mo = draw_beard(c, X, spec, yaw, pitch)
    draw_hair_front(c, X, spec, yaw, pitch)
    face_spec = dict(brow_col=spec.get("brow_col", "#2a1d1f"), bags=spec.get("bags"), wrinkles=spec.get("wrinkles"),
                     brow_kind=spec.get("brow_kind"), brow_w=spec.get("brow_w"))
    draw_face(c, X, ex, yaw, pitch, mouth=mouth, blink=blink, look=look, spec=face_spec)
    if spec.get("ruddy") and not ex.get("blush"):
        draw_ruddy(c, X, yaw, pitch)
    if mo:
        # the moustache sits over the top lip only; the open mouth stays readable below it
        draw_moustache(c, X, mo)
    if ex.get("cheeks"):
        draw_smile_cheeks(c, X, yaw, pitch, ex["cheeks"])
    if spec.get("flour"):
        draw_flour_face(c, X, yaw, pitch)
    if spec.get("hood"):
        draw_hood_front(c, X, spec, yaw)
    top = -100
    if crown_kind:
        draw_crown(c, X, yaw, crown_kind, pitch)
        top = -175 if crown_kind == "party" else -120
    draw_hat(c, X, spec, yaw, pitch)
    c.restore()
    # ---- front arms (over the body, under nothing): hands in front of the chest
    c.save(); c.translate(0, neck)
    for (side, hand, bend, layer, pname, pkw) in arms:
        if layer == "front":
            sh = sL if side < 0 else sR
            draw_arm(c, X, spec, sh, hand, bend, spec["sleeve"], w=50, bell=spec.get("bell", False), cuff=spec.get("cuff"),
                     hold=hold_fx(pname, pkw)); hands.append(hand)
    c.restore()
    c.restore()
    mx, my, _, _ = fp(0, MOUTH_LAT, yaw, pitch)
    return dict(head=(x, y, 100 * scale), mouth=(x + mx * scale, y + my * scale),
                feet=((x, y + (590 + neck) * scale) if full else None),
                hands=[(x + h[0] * scale, y + (h[1] + neck) * scale) for h in hands], top=y + top * scale)


def sprite(name, scale=1.0, pad=40, **kw):
    """the figure alone on a transparent image -> (skia.Image, (ax, ay)) with (ax, ay) the head centre inside it"""
    full = kw.get("full", False)
    w = int(760 * scale + pad * 2); h = int((((800 if full else 1250)) + 260) * scale + pad * 2)
    ax, ay = w / 2, 250 * scale + pad
    surf = skia.Surface(w, h); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT)
    draw(cc, name, ax, ay, scale, **kw)
    return surf.makeImageSnapshot(), (ax, ay)


# ================================================================================================ THE YEAR GLASS (running gag prop)
BRONZE, BRONZE_SH, BRONZE_DK = "#d49a3e", "#8a5226", "#9a6a34"
SAND, SAND_SH = "#f2d27e", "#c39446"
GLASS_NECK = -380.0                     # local y of the neck (the glass is symmetric about it: a flipped glass = level 1 - level)


def _bulb(upper):
    """one bulb as a closed path in local units (origin = the base of the frame, y up negative)"""
    pts = [(58, -64), (92, -100), (100, -172), (88, -252), (54, -322), (20, -362), (11, GLASS_NECK)]
    if upper:
        pts = [(x, 2 * GLASS_NECK - y) for x, y in pts]
    right = pts; left = [(-x, y) for x, y in pts[::-1]]
    return smooth(left + right, k=.14)


def _turned_post(x, y0, y1, w):
    """a turned post: a shaft with three bulbs and collars"""
    p = rrect(x - w / 2, y1, x + w / 2, y0, w / 2)
    for yy, rx, ry in ((y0 - 40, w * .95, w * .7), ((y0 + y1) / 2, w * .9, w * .75), (y1 + 40, w * .95, w * .7)):
        p = union(p, oval(x, yy, rx, ry))
    for yy in (y0 - 14, y1 + 14, (y0 + y1) / 2 - 30, (y0 + y1) / 2 + 30):
        p = union(p, rrect(x - w * .8, yy - 6, x + w * .8, yy + 6, 4))
    return p


def draw_glass(c, x, y, scale=1.0, level=1.0, bottom=None, tilt=0.0, stream=None, step=True, glint=True, timekeeper_light=None):
    """THE YEAR GLASS, a man-height hourglass in a bronze frame with four turned posts, on a low step.
        (x, y)  the screen point of the floor at the centre of its base (or of the step)
        scale   the CAST scale (1.0 = a head radius of 100 px); the glass is ~830 local units tall with the step,
                so at the same scale as a standing figure (690 tall) it is a little over man height
        level   0..1, the sand left in the TOP bulb (1 = full, the year just begun; 0 = the last grain has fallen)
        bottom  the pile in the bottom bulb, default 1 - level
        tilt    degrees about the neck (the flip in two drawings: e.g. 70 then 0 with level -> 1 - level).
                The frame is symmetric, so a glass that has been flipped is drawn upright with the levels swapped.
        stream  draw the falling thread (default: when there is sand on top and the glass is upright)
    returns dict(top=(x, y) of the finial, neck=(x, y), base=(x, y), posts=[(x, y_top, y_bot) of the two front posts])"""
    X = Ctx(scale)
    b = (1.0 - level) if bottom is None else bottom
    level = max(0.0, min(1.0, level)); b = max(0.0, min(1.0, b))
    if stream is None:
        stream = level > .005 and abs(tilt) < 1
    c.save(); c.translate(x, y); c.scale(scale, scale)
    if step:                                                       # a low step, stone with a bronze edge
        cel(c, X, rrect(-200, -44, 200, 0, 6), "#cfae86", "#8e6a58", amt=10)
        cel(c, X, oval(0, -44, 200, 24), "#e8cba0", "#b08a70", amt=6)
        taper(c, [(-196, -30), (196, -30)], X.li * 1.0, C(BRONZE_SH))
        c.translate(0, -44)
    c.save()
    c.rotate(tilt) if False else None
    c.translate(0, GLASS_NECK); c.rotate(tilt); c.translate(0, -GLASS_NECK)
    # back posts (behind the glass): darker, thinner
    for px in (-96, 96):
        cel(c, X, _turned_post(px, -60, -702, 18), BRONZE_DK, BRONZE_SH, amt=6, rim=False)
    # caps: the bottom cap and its foot, the top cap and finial
    def cap(yb, up):
        s_ = -1 if up else 1
        slab = rrect(-160, yb - 34, 160, yb, 12) if not up else rrect(-160, yb, 160, yb + 34, 12)
        cel(c, X, slab, BRONZE, BRONZE_SH, amt=12, gloss=.8,
            deco=lambda cc: [cc.drawCircle(xx, yb - 17 if not up else yb + 17, 6, fill("#f6d47a")) for xx in (-110, -55, 0, 55, 110)])
        moul = rrect(-136, yb - 64, 136, yb - 34, 10) if not up else rrect(-136, yb + 34, 136, yb + 64, 10)
        cel(c, X, moul, BRONZE, BRONZE_SH, amt=10)
    cap(0, False)
    foot = union(rrect(-150, -6, -110, 14, 6), rrect(110, -6, 150, 14, 6))
    cel(c, X, foot, BRONZE_DK, BRONZE_SH, amt=4)
    # the glass bulbs: a pale tint, the sand, then ink, then the hard glints
    lo, hi = _bulb(False), _bulb(True)
    neck = rrect(-12, GLASS_NECK - 18, 12, GLASS_NECK + 18, 6)
    glass = union(lo, hi, neck)
    c.drawPath(glass, fill("#e6f0f4", 120))
    # bottom pile: a mound with a sharp peak where the thread lands
    floor_y = -64
    hp = 4 + 268 * (b ** .85) if b > 0 else 0
    if hp > 0:
        mound = smooth([(-120, floor_y + 6), (-120, floor_y - hp * .42), (-62, floor_y - hp * .78), (-16, floor_y - hp * .98), (0, floor_y - hp),
                        (16, floor_y - hp * .98), (62, floor_y - hp * .78), (120, floor_y - hp * .42), (120, floor_y + 6)], k=.12)
        mound = inter(mound, lo)
        cel(c, X, mound, SAND, SAND_SH, amt=22, ink=False,
            deco=lambda cc: [cc.drawCircle(xx, floor_y - hp * .3 + yy, 3, fill(SAND_SH)) for xx, yy in ((-40, 10), (24, -4), (60, 14), (-70, 22))])
        top_line = inter(smooth([(-120, floor_y - hp * .42), (-62, floor_y - hp * .78), (-16, floor_y - hp * .98), (0, floor_y - hp),
                                 (16, floor_y - hp * .98), (62, floor_y - hp * .78), (120, floor_y - hp * .42)], False, k=.12), lo)
        c.save(); c.clipPath(lo, doAntiAlias=True)
        c.drawPath(smooth([(-120, floor_y - hp * .42), (-62, floor_y - hp * .78), (-16, floor_y - hp * .98), (0, floor_y - hp),
                           (16, floor_y - hp * .98), (62, floor_y - hp * .78), (120, floor_y - hp * .42)], False, k=.12),
                   stroke(C(SAND_SH), X.li * 1.6))
        c.restore()
    # top sand: rests on the floor of the top bulb (at the neck), a dip in its surface while it runs
    if level > 0:
        hs = 8 + 292 * (level ** .85)
        ys = GLASS_NECK - hs
        body = rrect(-140, ys, 140, GLASS_NECK + 20, 0)
        if stream and level > .03:
            body = minus(body, poly([(-46, ys - 2), (46, ys - 2), (0, ys + min(34, hs * .5))]))
        body = inter(body, union(hi, neck))
        cel(c, X, body, SAND, SAND_SH, amt=16, ink=False)
        c.save(); c.clipPath(union(hi, neck), doAntiAlias=True)
        if stream and level > .03:
            c.drawPath(poly([(-140, ys), (-46, ys), (0, ys + min(34, hs * .5)), (46, ys), (140, ys)], closed=False), stroke(C(SAND_SH), X.li * 1.6))
        else:
            c.drawPath(poly([(-140, ys), (140, ys)], closed=False), stroke(C(SAND_SH), X.li * 1.6))
        c.restore()
    # the thread of falling sand: thick enough to read on a phone (>= 7 px at 1080 wide), catching the window light
    if stream:
        sw = max(9.0, 7.5 / scale)
        y_end = floor_y - hp + 2 if hp > 0 else floor_y
        th = rrect(-sw / 2, GLASS_NECK, sw / 2, y_end, sw / 2)
        c.drawPath(th, fill(SAND)); c.drawPath(th, stroke(C(SAND_SH), X.li * .9))
        if glint:
            c.drawRect(skia.Rect.MakeLTRB(-sw / 2 + 1, GLASS_NECK + 20, -sw / 2 + max(2.5, sw * .3), y_end - 10), fill("#fff8e0"))
        for k_ in range(3):                                        # a few grains bouncing off the peak
            c.drawCircle((-1) ** k_ * (10 + 7 * k_), y_end - 6 - 5 * k_, 3.2, fill(SAND))
    c.drawPath(glass, stroke(INKC, X.lw * .9))
    if glint:                                                      # hard white glints: a long sliver and a small star on each bulb
        for up in (False, True):
            sgn = -1 if up else 1
            yA = (GLASS_NECK + sgn * 200) if False else None
            if not up:
                sl = smooth([(-74, -110), (-82, -170), (-72, -250), (-60, -248), (-68, -172), (-62, -112)], k=.18)
                st = (-48, -290)
            else:
                sl = smooth([(-74, -650), (-82, -590), (-72, -510), (-60, -512), (-68, -588), (-62, -648)], k=.18)
                st = (-48, -470)
            c.drawPath(sl, fill("#ffffff", 235))
            c.drawPath(smooth([(st[0], st[1] - 12), (st[0] + 3, st[1] - 3), (st[0] + 12, st[1]), (st[0] + 3, st[1] + 3), (st[0], st[1] + 12),
                               (st[0] - 3, st[1] + 3), (st[0] - 12, st[1]), (st[0] - 3, st[1] - 3)], k=.05), fill("#ffffff", 240))
    # the top cap, the front posts, the finial
    cap(-760, True)
    for px in (-128, 128):
        cel(c, X, _turned_post(px, -60, -702, 24), BRONZE, BRONZE_SH, amt=8, gloss=.9)
    fin = union(oval(0, -788, 26, 20), rrect(-8, -830, 8, -790, 4), oval(0, -836, 13, 13))
    cel(c, X, fin, BRONZE, BRONZE_SH, amt=8, gloss=1.0)
    c.restore()
    c.restore()
    st = 44 if step else 0
    return dict(top=(x, y - (836 + st) * scale), neck=(x, y + (GLASS_NECK - st) * scale), base=(x, y),
                posts=[(x + px * scale, y - (702 + st) * scale, y - (60 + st) * scale) for px in (-128, 128)])


# ================================================================================================ farewell portraits (G2)
def draw_portrait(c, x, y, w, h, who="king_skinny", expression="crying", yaw=8, empty=False, plaque=True):
    """a farewell portrait in an ornate gold frame: (x, y) = the top-left of the frame, w x h its outer size in px.
    who/expression: the king painted mid-sob (chest-up). empty=True: the bare primed canvas (the last frame in the gallery)."""
    t = max(18.0, w * .085)
    X = Ctx(w / 600.0)
    outer = rrect(x, y, x + w, y + h, t * .25); inner = rrect(x + t, y + t, x + w - t, y + h - t, 2)
    # the canvas
    c.save(); c.clipPath(inner, doAntiAlias=True)
    if empty:
        c.drawPath(inner, fill("#efe4cc"))
        for i in range(0, int(w), 9):                              # a faint linen weave, not a texture fill
            c.drawLine(x + i, y, x + i, y + h, stroke(C("#e2d4b8"), 1.2))
        c.drawPath(poly([(x + t, y + t), (x + w - t, y + t), (x + w - t, y + t + h * .06), (x + t, y + t + h * .1)]), fill("#d8c8a8"))
    else:
        bg = rrect(x, y, x + w, y + h, 0)
        c.drawPath(bg, fill("#4e3a52"))
        drape = smooth([(x + w * .55, y), (x + w, y), (x + w, y + h * .7), (x + w * .8, y + h * .5), (x + w * .62, y + h * .22)], k=.16)
        c.drawPath(drape, fill("#7a2a3a"))
        for j in range(3):
            c.drawPath(smooth([(x + w * (.66 + j * .1), y), (x + w * (.7 + j * .1), y + h * .35)], False), stroke(C("#5a1a2a"), 4))
        sc = (w - 2 * t) / 340.0
        draw(c, who, x + w / 2 - 6 * sc, y + t + 230 * sc, sc, pose="beg" if who != "king_beard" else "fret", expression=expression, yaw=yaw)
        c.drawPath(inner, fill("#c89a50", 26))                     # old varnish: one flat warm film over the paint
    c.restore()
    # the gold frame: bevel (outer lit, inner shaded), corner rosettes, a crest on top
    ring = minus(outer, inner)
    def bevel(cc):
        mid = rrect(x + t * .45, y + t * .45, x + w - t * .45, y + h - t * .45, 3)
        cc.drawPath(mid, stroke(C("#b8762a"), max(2.0, t * .12)))
        for i in range(int((w - 2 * t) // (t * 1.1))):
            xx = x + t + t * .55 + i * t * 1.1
            for yy in (y + t * .5, y + h - t * .5):
                cc.drawCircle(xx, yy, t * .12, fill("#f8dc8a"))
    cel(c, None, ring, "#e8b448", "#a8682a", amt=t * .35, gloss=.6, deco=bevel, lw=max(3.0, t * .16))
    c.drawPath(inner, stroke(INKC, max(3.0, t * .14)))
    for (cx_, cy_) in ((x + t * .5, y + t * .5), (x + w - t * .5, y + t * .5), (x + t * .5, y + h - t * .5), (x + w - t * .5, y + h - t * .5)):
        ros = union(*[oval(cx_ + math.cos(a) * t * .38, cy_ + math.sin(a) * t * .38, t * .28, t * .28) for a in np.linspace(0, 2 * math.pi, 6)[:-1]])
        cel(c, None, ros, "#f3c13c", "#b8661c", amt=t * .15, gloss=.8, lw=max(2.5, t * .1))
        c.drawCircle(cx_, cy_, t * .16, fill("#d8223a")); c.drawCircle(cx_, cy_, t * .16, stroke(INKC, max(2.0, t * .07)))
    crest = smooth([(x + w / 2 - t * 1.5, y + t * .3), (x + w / 2 - t * 1.1, y - t * .55), (x + w / 2 - t * .4, y - t * .5), (x + w / 2, y - t * 1.05),
                    (x + w / 2 + t * .4, y - t * .5), (x + w / 2 + t * 1.1, y - t * .55), (x + w / 2 + t * 1.5, y + t * .3)], k=.16)
    cel(c, None, crest, "#f3c13c", "#b8661c", amt=t * .3, gloss=.9, lw=max(3.0, t * .16))
    c.drawCircle(x + w / 2, y - t * .2, t * .22, fill("#d8223a")); c.drawCircle(x + w / 2, y - t * .2, t * .22, stroke(INKC, max(2.0, t * .08)))
    if plaque:
        pq = rrect(x + w / 2 - t * 1.8, y + h - t * .82, x + w / 2 + t * 1.8, y + h - t * .18, t * .12)
        cel(c, None, pq, "#2e2420", amt=2, lw=max(2.0, t * .08))
        c.drawLine(x + w / 2 - t * 1.2, y + h - t * .5, x + w / 2 + t * 1.2, y + h - t * .5, stroke(C("#e8b448"), max(2.0, t * .08)))


# ================================================================================================ ROUND 3: the beats' NEW drawings
# (beats.md "For Artist A's cast file"): props, poses, the asleep face, the adviser and the courtier, and draw() extras.
def p_bundle():
    """a knotted cloth bundle on a short stick over the shoulder: the sack hangs behind, up and outward of the hand"""
    def fn(c, X, h):
        cel(c, X, tube([(h[0] - 20, h[1] + 30), (h[0] + 110, h[1] - 120)], 14), "#8a5a3a", "#5a3424", amt=4)
        b = smooth([(h[0] + 200, h[1] - 150), (h[0] + 150, h[1] - 214), (h[0] + 80, h[1] - 192), (h[0] + 72, h[1] - 124), (h[0] + 132, h[1] - 88)], k=.16)
        cel(c, X, b, "#c8a46a", "#8a6a3a", amt=14, gloss=.4)
        cel(c, X, oval(h[0] + 110, h[1] - 134, 18, 12), "#c8a46a", "#8a6a3a", amt=4)
    return dict(fn=fn, before_hand=True)


def p_cushion():
    """the big party crown on a red tasselled cushion, held on both palms (hand = the right hand; the cushion sits left of it)"""
    def fn(c, X, h):
        x0, y0 = h[0] - 110, h[1] - 14
        cu = smooth([(x0 - 140, y0), (x0 - 120, y0 - 40), (x0, y0 - 52), (x0 + 120, y0 - 40), (x0 + 140, y0), (x0 + 120, y0 + 30), (x0, y0 + 40),
                     (x0 - 120, y0 + 30)], k=.12)
        cel(c, X, cu, "#c8283c", "#7a1028", amt=14, gloss=.6)
        for sx in (-1, 1):
            cel(c, X, oval(x0 + sx * 146, y0 + 8, 12, 18), "#f3c13c", "#b8661c", amt=4)
        c.save(); c.translate(x0, y0 - 20); c.scale(.8, .8); c.translate(0, 60)
        draw_crown(c, X, 0, "party", 0)
        c.restore()
    return dict(fn=fn, before_hand=True)


def p_plan_open():
    """the plan unrolled between two ball hands (hand = the right hand; the sheet spans to the left)"""
    def fn(c, X, h):
        x1, y1 = h[0], h[1]; x0 = x1 - 240
        sh = poly([(x0, y1 - 150), (x1, y1 - 150), (x1, y1 + 20), (x0, y1 + 20)])
        cel(c, X, sh, "#f0e4c4", "#c8b08a", amt=10,
            deco=lambda cc: ([taper(cc, [(x0 + 30, y1 - 110 + i * 34), (x1 - 40 - (i % 2) * 40, y1 - 110 + i * 34)], X.li * .8, C("#5d7087")) for i in range(4)]
                             + [cc.drawRect(skia.Rect.MakeLTRB(x0 + 150, y1 - 120, x0 + 200, y1 - 70), stroke("#c8503a", 5))]))
        for x in (x0, x1):
            cel(c, X, rrect(x - 12, y1 - 160, x + 12, y1 + 30, 10), "#e8d8b0", "#b8a07a", amt=4)
    return dict(fn=fn, before_hand=True)


PROPS.update(bundle=p_bundle, cushion=p_cushion, plan_open=p_plan_open)


def _arm(side, hand, bend, layer, prop=None, kw=None):
    return (side, hand, bend, layer, prop, kw or {})


POSES.update({
    "arm_down":         dict(arms=[_arm(1, (60, 520), 1, "front")]),
    "arm_down_hold":    dict(arms=[_arm(1, (60, 520), 1, "front", "drumstick", dict(ang=-20))]),
    "arm_down_empty":   dict(arms=[_arm(1, (60, 520), 1, "front")]),
    "asleep_slumped":   dict(arms=[_arm(-1, (-70, 410), 1, "front"), _arm(1, (80, 420), -1, "front")], legs="sit"),
    "bundle_shoulder":  dict(arms=[_arm(1, (150, 70), 1, "back", "bundle"), _arm(-1, (-150, 410), 1, "front")]),
    "carry_level":      dict(arms=[_arm(-1, (190, 170), 1, "back"), _arm(1, (250, 200), 1, "front")]),
    "carry_level_tug":  dict(arms=[_arm(-1, (170, 180), 1, "back"), _arm(1, (226, 212), 1, "front")]),
    "cling_level":      dict(arms=[_arm(-1, (160, 40), -1, "back"), _arm(1, (190, 90), 1, "front")]),
    "cushion":          dict(arms=[_arm(1, (110, 270), -1, "front", "cushion"), _arm(-1, (-110, 270), 1, "front")]),
    "face_down":        dict(arms=[_arm(-1, (-270, 90), -1, "front"), _arm(1, (270, 100), 1, "front")]),
    "goblet_tip":       dict(arms=[_arm(1, (210, 110), 1, "back", "goblet", dict(tilt=-70, spill=True)), _arm(-1, (-150, 410), 1, "front")]),
    "hand_on_glass":    dict(arms=[_arm(1, (250, 40), 1, "back"), _arm(-1, (-180, 150), 1, "front", "goblet", dict(tilt=-6))]),
    "hands_held":       dict(arms=[_arm(-1, (-18, 330), 1, "front"), _arm(1, (22, 336), -1, "front")]),
    "hands_only":       dict(arms=[_arm(-1, (-90, 300), 1, "front"), _arm(1, (90, 306), -1, "front")]),
    "hands_only_fold":  dict(arms=[_arm(-1, (-10, 320), 1, "front"), _arm(1, (16, 324), -1, "front")]),
    "hands_only_open":  dict(arms=[_arm(-1, (-200, 250), 1, "front"), _arm(1, (200, 256), -1, "front")]),
    "hands_up_hold":    dict(arms=[_arm(-1, (-130, -170), -1, "back"), _arm(1, (130, -170), 1, "back")]),
    "hanky_dab":        dict(arms=[_arm(1, (70, 20), 1, "front", "hanky"), _arm(-1, (-150, 410), 1, "front")]),
    "hanky_up":         dict(arms=[_arm(1, (200, -130), 1, "back", "hanky"), _arm(-1, (-150, 410), 1, "front")]),
    "hat_tip":          dict(arms=[_arm(1, (124, -74), 1, "back"), _arm(-1, (-150, 410), 1, "front")]),
    "hold_plan":        POSES["glance_plan"],
    "hold_plan_open":   dict(arms=[_arm(1, (130, 260), -1, "front", "plan_open"), _arm(-1, (-110, 266), 1, "front")]),
    "hold_up_small":    dict(arms=[_arm(1, (120, 40), 1, "front", "grape"), _arm(-1, (-150, 410), 1, "front")]),
    "jug_hold":         dict(arms=[_arm(1, (170, 220), -1, "front", "jug", dict(tilt=0)), _arm(-1, (-40, 340), 1, "front")]),
    "jug_pour":         POSES["pour"],
    "lean_back":        dict(arms=[_arm(-1, (-170, 300), 1, "back"), _arm(1, (170, 300), -1, "back")]),
    "oar_rest":         POSES["oar"],
    "offer_folded":     POSES["offer"],
    "palette_low":      dict(arms=[_arm(1, (150, 270), -1, "front", "brush"), _arm(-1, (-160, 240), 1, "front", "palette")]),
    "palette_brush_up": POSES["paint"],
    "press_plank":      dict(arms=[_arm(-1, (-120, 330), 1, "front"), _arm(1, (130, 330), -1, "front")]),
    "reach_low":        dict(arms=[_arm(1, (230, 380), 1, "front"), _arm(-1, (-150, 410), 1, "front")]),
    "stride_bag":       dict(arms=[_arm(1, (150, 70), 1, "back", "bundle"), _arm(-1, (-150, 400), 1, "front")], legs="walk"),
    "throne_goblet":    POSES["throne_cup"],
    "throne_goblet_down": dict(arms=[_arm(1, (200, 300), -1, "front"), _arm(-1, (-190, 330), -1, "back")], legs="sit"),
    "throne_goblet_out": dict(arms=[_arm(1, (262, 150), 1, "back", "goblet", dict(tilt=-6)), _arm(-1, (-190, 330), -1, "back")], legs="sit"),
    "tie_rope":         dict(arms=[_arm(-1, (-60, 330), 1, "front"), _arm(1, (80, 320), -1, "front")]),
    "tie_rope_pull":    dict(arms=[_arm(-1, (-150, 300), 1, "front"), _arm(1, (170, 290), -1, "front")]),
    "hug":              POSES["hug"],
})
EXPRESSIONS["asleep"] = dict(eyes="closed", brows="low", mouth="o", mood=0)
CAST.update({
    "adviser":  dict(outfit="crowd", build="skinny", cloth="#3a5a4a", sleeve="#3a5a4a", hat="tall", hat_col="#2a2a3a", hair="short",
                     hair_col="#2a2228", beard="droop", beard_col="#2a2228", legs="#3a3030", pose="think", expression="neutral",
                     label="THE ADVISER - tall hat, thin moustache"),
    "courtier": dict(outfit="crowd", build="mid", cloth="#7a4a9a", sleeve="#7a4a9a", hat="feather_cap", hat_col="#4a2a5a",
                     hair="short", hair_col="#6a4630", shawl="#e8d8b8", legs="#4a3a3a", pose="idle", expression="neutral",
                     label="COURTIER"),
})

_draw_core = draw
_LERP_KEYS = ("yaw", "pitch", "tilt")


def _np(v): return v[4:] if isinstance(v, str) and v.startswith("NEW:") else v


def _shift_pose(P, dx, dy):
    return dict(P, arms=[(s, (h[0] + dx, h[1] + dy), b, l, pn, pk) for (s, h, b, l, pn, pk) in P["arms"]])


def draw(c, name, x, y, scale=1.0, pose=None, expression=None, yaw=0, pitch=0, mouth=None, blink=0.0, look=None, full=False,
         prop=True, mirror=False, crown="default", legs=None, tilt=0.0, hands_dx=0.0, hands_dy=0.0, lids=None, eyes=None, **_ignored):
    """draw() with the beats' extras: "NEW:" prefixes are dropped; pose may be a POSES dict; hands_dx/hands_dy move both hands
    (px at scale 1); lids 0..1 lowers the lids (as blink); eyes "half" = lids .5; tilt rolls the head; legs overrides the pose's legs
    ("stand", "sit", "walk", "walk_a", "walk_b"). Other keys (neck, brow_l, hammer, ...) are accepted and ignored."""
    name = _np(name); pose = _np(pose); expression = _np(expression)
    spec = CAST[name]
    P = pose if isinstance(pose, dict) else POSES[pose or spec["pose"]]
    if hands_dx or hands_dy:
        P = _shift_pose(P, hands_dx, hands_dy)
    if legs in ("walk_a",):
        legs = "walk"
    bl = blink
    if eyes == "half":
        bl = max(bl, .5)
    if lids is not None and lids > 0:
        bl = max(bl, float(lids))
    if mouth == "wail":
        mouth = "open"
    return _draw_core(c, name, x, y, scale, pose=P, expression=expression, yaw=yaw, pitch=pitch, mouth=mouth, blink=bl, look=look,
                      full=full, prop=prop, mirror=mirror, crown=crown, legs=legs, tilt=tilt)


def lerp_params(a, b, t):
    """the beats' eased in-between of two drawings: a, b = cast_king.draw() kwargs dicts (as beats_full.json shots[id].drawings[..]["cast"],
    "cast" renamed to "name"); t = blend (extrapolates past 0..1 for wind-ups and settles). Returns kwargs for draw(): yaw, pitch, tilt,
    look, hands_dx/dy, lids lerp; both poses' hand points lerp; expression, mouth, props and legs switch where t crosses 0.5."""
    if t <= 0 and t > -1e-9 or a == b:
        return dict(a)
    out = dict(a if t < .5 else b)
    for k in _LERP_KEYS + ("hands_dx", "hands_dy", "lids"):
        va, vb = a.get(k), b.get(k)
        if va is not None or vb is not None:
            va = va or 0.0; vb = vb or 0.0
            out[k] = va + (vb - va) * t
    la, lb = a.get("look"), b.get("look")
    if la is not None or lb is not None:
        la = la or (0, 0); lb = lb or (0, 0)
        out["look"] = (la[0] + (lb[0] - la[0]) * t, la[1] + (lb[1] - la[1]) * t)
    pa = POSES[_np(a.get("pose") or CAST[_np(a["name"])]["pose"])]; pb = POSES[_np(b.get("pose") or CAST[_np(b["name"])]["pose"])]
    if pa is not pb and len(pa["arms"]) == len(pb["arms"]):
        src = pa if t < .5 else pb
        arms = []
        for (A, Bq, S_) in zip(pa["arms"], pb["arms"], src["arms"]):
            h = (A[1][0] + (Bq[1][0] - A[1][0]) * t, A[1][1] + (Bq[1][1] - A[1][1]) * t)
            arms.append((S_[0], h, S_[2], S_[3], S_[4], S_[5]))
        out["pose"] = dict(src, arms=arms)
    return out


def draw_reach(c, name, sx, sy, hx, hy, scale=1.0, prop=None, prop_kw=None, w=50):
    """an arm alone coming in from outside the frame: shoulder at (sx, sy) (off the edge), ball hand at (hx, hy), in screen px;
    the sleeve and cuff of `name`'s outfit; prop = a PROPS name held in the hand"""
    spec = CAST[_np(name)]; X = Ctx(scale)
    c.save(); c.translate(sx, sy); c.scale(scale, scale)
    hold = PROPS[prop](**(prop_kw or {})) if prop else None
    draw_arm(c, X, spec, (0, 0), ((hx - sx) / scale, (hy - sy) / scale), 1, spec["sleeve"], w=w, bell=spec.get("bell", False),
             cuff=spec.get("cuff"), hold=hold)
    c.restore()


try:                                   # the modern young man lives in Artist C's cast_C.py; registering it here makes "modern" a cast name
    import cast_C as _cast_C           # noqa: F401  (cast_C imports this module; by now everything above is defined)
except Exception:
    pass


# the timekeeper's payoff smile in two steps (shot 39): the corners lift and the moustache rises, then the full smile with happy eyes
EXPRESSIONS["tk_smile_half"] = dict(eyes="heavy_smile", brows="lift", mouth="smile", mood=.7, mo_lift=.5, cheeks=.6)
EXPRESSIONS["tk_smile"] = dict(eyes="happy", brows="lift", mouth="open_smile", mood=1, mo_lift=1.0, cheeks=1.2, blush=True)
