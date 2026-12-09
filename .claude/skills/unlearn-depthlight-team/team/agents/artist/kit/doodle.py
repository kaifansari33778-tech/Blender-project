"""The Artist's drawing kit, part 1: the character.
Built the way the reference studio describes its own process: circle head and bean body first, clothing over it,
clean line, flat colour, one designed shadow shape; light is added later as its own layer (see places.py).
Units: head radius R = 100 (head 200 wide). A standing figure is about 600 tall (head = one third). Screen 1080 x 1920.
Point numbers in comments refer to agents/artist/02-checklist-and-analysis.md."""
import math, random, os
import skia

W, H = 1080, 1920
R = 100.0
INK = 0xFF392D34                 # dark purple-brown, measured from the reference (67)
ARM_JOIN = True                   # paint the sleeve into the body where the arm leaves it (False: keep the arm's own contour; close-ups)
HAIR_SHINE = 70                  # the light streak on hair (0 = none; the close-up look paints it instead)
OUT, INN, FACE = 8.5, 5.0, 5.0   # outer contour, inner line, face line: about 5% / 3% / 2.5% of the head width (68-70)
FONTS = r"C:\Windows\Fonts"

# ------------------------------------------------------------ small helpers
def C(h, a=255):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def fillp(color, blur=0):
    p = skia.Paint(AntiAlias=True, Color=color)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def strokep(color, w, blur=0, cap="round"):
    p = skia.Paint(AntiAlias=True, Color=color, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap if cap == "round" else skia.Paint.kButt_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p
def poly(pts, closed=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if closed: p.close()
    return p
def smooth(pts, closed=True, k=1 / 6):
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0])
    for i in (range(n) if closed else range(n - 1)):
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        p.cubicTo(p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k, p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k, p2[0], p2[1])
    if closed: p.close()
    return p
def oval(cx, cy, rx, ry, rot=0):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    if rot: m = skia.Matrix(); m.setRotate(rot, cx, cy); p.transform(m)
    return p
def rect(x0, y0, x1, y1, r=0):
    p = skia.Path()
    if r: p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r))
    else: p.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    return p
def moved(path, dx, dy): q = skia.Path(path); q.offset(dx, dy); return q
def turned(path, deg, cx=0, cy=0):
    q = skia.Path(path); m = skia.Matrix(); m.setRotate(deg, cx, cy); q.transform(m); return q
def minus(a, b): return skia.Op(a, b, skia.kDifference_PathOp)
def union(*ps):
    out = ps[0]
    for p in ps[1:]: out = skia.Op(out, p, skia.kUnion_PathOp)
    return out
def inter(a, b): return skia.Op(a, b, skia.kIntersect_PathOp)
def capsule(x0, y0, x1, y1, w):
    out = skia.Path(); strokep(INK, w).getFillPath(poly([(x0, y0), (x1, y1)], False), out); return out
def tube(pts, w):
    out = skia.Path(); strokep(INK, w).getFillPath(smooth(pts, False), out); return out
def spike(c, x0, y0, x1, y1, w, color=INK):
    """a fold or strand line: thick at the root, a point at the tip (58, 71)"""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w / 2, dx / L * w / 2
    c.drawPath(poly([(x0 + nx, y0 + ny), (x1, y1), (x0 - nx, y0 - ny)]), fillp(color)); c.drawCircle(x0, y0, w / 2, fillp(color))
def ink_line(c, pts, w, color=INK, closed=False):
    """a hand-inked stroke: thick in the middle, thinner toward both ends (71)"""
    path = smooth(pts, closed) if len(pts) > 2 else poly(pts, False); m = skia.PathMeasure(path, False); L = m.getLength(); n = max(8, int(L / 4)); a = []; b = []
    for i in range(n + 1):
        t = i / n; pos, tan = m.getPosTan(L * t); hw = w / 2 * (.38 + .62 * math.sin(math.pi * t) ** .55); a.append((pos.x() - tan.y() * hw, pos.y() + tan.x() * hw)); b.append((pos.x() + tan.y() * hw, pos.y() - tan.x() * hw))
    c.drawPath(poly(a + b[::-1]), fillp(color)); c.drawCircle(*pts[0], w * .19, fillp(color)); c.drawCircle(*pts[-1], w * .19, fillp(color))
def shade_of(hexs, k=.68, toward=(70, 50, 110)):
    """a shadow colour: darker and pulled toward purple-blue, never plain grey (88)"""
    h = hexs.lstrip("#"); rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return skia.Color(*[int(v * k + t * (1 - k) * .55) for v, t in zip(rgb, toward)])

LIGHT = [(-0.5, -1.0)]            # where the light comes from (upper left by default). Scenes may change it. (131)
def sh_off(amount):
    lx, ly = LIGHT[0]; n = math.hypot(lx, ly) or 1; return (lx / n * amount, ly / n * amount)

class Group:
    """Parts sharing one thick outer contour; lines between parts inside the group are thinner (69)."""
    def __init__(self, ink=INK, out=OUT, inn=INN): self.items = []; self.ink = ink; self.out = out; self.inn = inn
    def part(self, path, fill, shade=None, amount=24, soft=1.6, grad=None, after=None, line=True, hi=None):
        self.items.append(dict(path=path, fill=fill, shade=shade, amount=amount, soft=soft, grad=grad, after=after, line=line, hi=hi)); return self
    def draw(self, c):
        for it in self.items:
            if it["line"]:
                w1 = self.out * 1.12 + self.inn * .3; c.drawPath(it["path"], strokep(self.ink, w1))                # about 5 px on the lit side, about 16 on the shadow side (68, 71)
                for k_ in (.34, .67, 1.0): dx, dy = sh_off(-self.out * 1.3 * k_); c.drawPath(moved(it["path"], dx, dy), strokep(self.ink, w1))
        for it in self.items:
            p = it["path"]; c.drawPath(p, fillp(it["fill"])); c.save(); c.clipPath(p, doAntiAlias=True); b = p.getBounds()
            if it["grad"] is not None:                                   # darker toward the bottom (85)
                c.drawRect(b, skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, b.top()), (0, b.bottom())], colors=[skia.Color(0, 0, 0, 0), it["grad"]])))
            if it["shade"] is not None:                                  # one designed shadow shape, soft edge (80-82)
                dx, dy = sh_off(it["amount"]); c.drawPath(minus(p, moved(p, dx, dy)), fillp(it["shade"], it["soft"]))
            if it["hi"] is not None:
                dx, dy = sh_off(-it["amount"] * .9); c.drawPath(minus(p, moved(p, dx, dy)), fillp(it["hi"], it["soft"]))
            if it["after"]: it["after"](c)
            c.restore()
            if it["line"]: c.drawPath(p, strokep(self.ink, self.inn))

# ------------------------------------------------------------ the head
SKIN = C("#ffffff")
def skin_shadow(tint="#cbc7d5"): return C(tint)
HAIRCOL = {"tan": ("#d8b07c", "#9c6843"), "brown": ("#8c5c40", "#55362c"), "black": ("#4b4048", "#262027"), "ginger": ("#e09a58", "#a85e33"),
           "grey": ("#d9d6dc", "#9a95a4"), "silver": ("#b4b0c0", "#7c778c"), "blond": ("#efd88e", "#b99148"), "teal": ("#7fb8bf", "#3f7f8c"), "white": ("#f1eef2", "#b9b3c2"),
           "flax": ("#e2bf86", "#9c6c3e")}      # flax: a straw blond with a brown shadow, so long hair never reads as a gold crown or helmet

def on_head(ax, ay, yaw, pitch):
    """a point on the front of the head ball, after turning it: returns x, y, sideways squeeze, visible? (19, 20)"""
    a, b = math.radians(ax + yaw), math.radians(ay + pitch)
    return R * math.sin(a) * math.cos(b), R * math.sin(b), max(0.0, math.cos(a)), math.cos(a) > .08

def draw_face(c, yaw, pitch, eyes, brows, mouth, sweat=False, blush=False, tear=False, stubble=False, marks=(), brow_w=1.0):
    ink = fillp(INK); ln = strokep(INK, FACE + 1)
    for s in (-1, 1):
        x, y, k, vis = on_head(s * 30, 6, yaw, pitch)
        if not vis: continue
        rx, ry = 10 * max(k, .4), 14
        e = eyes[0 if s < 0 else 1] if isinstance(eyes, (tuple, list)) else eyes
        if blush:
            bx, by, bk, bv = on_head(s * 40, 20, yaw, pitch)
            if bv: c.drawPath(oval(bx, by, 15 * bk, 8), fillp(C("#f4a3a8", 150), 3))
        if e == "dot": c.drawPath(oval(x, y, rx, ry), ink)
        elif e in ("up", "down", "left", "right", "camera"):                # the same oval, looking somewhere: it slides inside the eye and squeezes a little at the edge
            gx, gy = dict(up=(0, -16), down=(0, 11), left=(-13, 0), right=(13, 0), camera=(-yaw * .12, 0))[e]
            if e == "down": c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 40, y - 3, x + 40, y + 40)); c.drawPath(oval(x + gx, y + gy, rx * 1.05, ry), ink); c.restore(); c.drawLine(x - 15 * k, y - 3, x + 15 * k, y - 3, ln)
            else: c.drawPath(oval(x + gx, y + gy, rx * (.92 if gx else 1), ry * (.9 if gy else 1)), ink)
        elif e == "closed": ink_line(c, [(x - 17 * k, y - 4), (x, y + 7), (x + 17 * k, y - 4)], FACE + 3)
        elif e == "shut": ink_line(c, [(x - 17 * k, y + 1), (x, y + 3), (x + 17 * k, y + 1)], FACE + 3)        # dead: a straight closed line, not the curved lid of sleep
        elif e == "drowsy":                                               # half way to shut: a lid line over the lower half of the oval
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 40, y + 3, x + 40, y + 40)); c.drawPath(oval(x, y, rx * 1.05, ry), ink); c.restore(); c.drawLine(x - 16 * k, y + 3, x + 16 * k, y + 3, ln)
        elif e == "happy": ink_line(c, [(x - 17 * k, y + 6), (x, y - 8), (x + 17 * k, y + 6)], FACE + 3)
        elif e == "half":
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 40, y - 1, x + 40, y + 40)); c.drawPath(oval(x, y, rx * 1.1, ry * 1.1), ink); c.restore(); c.drawLine(x - 16 * k, y - 1, x + 16 * k, y - 1, ln)
        elif e == "wide":                                                 # the same solid oval, taller, with a small glint
            c.drawPath(oval(x, y - 3, rx * 1.15, ry * 1.3), ink); c.drawCircle(x - 3 * max(k, .4), y - 10, 3.4, fillp(SKIN))
        elif e == "terror":                                               # terrified: a big white eye ringed in ink, a tiny pupil in the middle
            c.drawPath(oval(x, y - 4, rx * 1.9, ry * 1.45), fillp(C("#ffffff"))); c.drawPath(oval(x, y - 4, rx * 1.9, ry * 1.45), strokep(INK, 4.2)); c.drawCircle(x, y - 3, 5.2, ink)
        elif e == "x":
            c.drawLine(x - 11, y - 10, x + 11, y + 10, ln); c.drawLine(x - 11, y + 10, x + 11, y - 10, ln)
        elif e == "angry":
            c.save(); c.clipPath(poly([(x - s * 30, y - 2 + 12), (x + s * 30, y - 2 - 12), (x + s * 30, y + 40), (x - s * 30, y + 40)]) if False else poly([(x - 30, y - 2 + s * 9), (x + 30, y - 2 - s * 9), (x + 30, y + 40), (x - 30, y + 40)]), doAntiAlias=True); c.drawPath(oval(x, y + 2, rx * 1.25, ry), ink); c.restore()
        if tear and e in ("closed", "dot", "half"):
            t = smooth([(x, y + 10), (x + 7, y + 26), (x, y + 34), (x - 7, y + 26)]); c.drawPath(t, fillp(C("#a9dcf5"))); c.drawPath(t, strokep(INK, 3))
        bx, by, bk, bv = on_head(s * 30, -17, yaw, pitch); bw = (FACE + 2.5) * brow_w; b = brows[0 if s < 0 else 1] if isinstance(brows, (tuple, list)) else brows; d = 17 * max(bk, .4)
        if b == "flat": ink_line(c, [(bx - d, by + 2), (bx, by - 2), (bx + d, by + 2)], bw)
        elif b == "up": ink_line(c, [(bx - d, by - 8), (bx, by - 15), (bx + d, by - 8)], bw)
        elif b == "angry": ink_line(c, [(bx - s * d, by + 13), (bx, by + 3), (bx + s * d, by - 8)], bw + 2)
        elif b == "sad": ink_line(c, [(bx - s * d, by - 11), (bx, by - 3), (bx + s * d, by + 6)], bw)
    if "wrinkles" in marks:                                               # age: a line under each eye and two on the brow (15)
        for s in (-1, 1):
            x, y, k, vis = on_head(s * 30, 6, yaw, pitch)
            if vis: k = max(k, .4); ink_line(c, [(x - 15 * k, y + 21), (x, y + 27), (x + 15 * k, y + 21)], 4, C("#8d8690")); ink_line(c, [(x + s * 20 * k, y + 2), (x + s * 31 * k, y - 2)], 3.4, C("#8d8690"))
        fx, fy, fk, _ = on_head(0, -42, yaw, pitch); fk = max(fk, .45)
        for j in (0, 1): ink_line(c, [(fx - (26 - j * 8) * fk, fy - j * 11), (fx, fy + 2 - j * 11), (fx + (26 - j * 8) * fk, fy - j * 11)], 3.4, C("#8d8690"))
    if "wrinkles_soft" in marks:                                          # age without the under-eye curve (it read as a second pair of shut eyes): crow's feet and brow lines only
        for s in (-1, 1):
            x, y, k, vis = on_head(s * 30, 6, yaw, pitch)
            if vis: k = max(k, .4); ink_line(c, [(x + s * 21 * k, y + 4), (x + s * 31 * k, y + 1)], 3.0, C("#9a94a0")); ink_line(c, [(x + s * 21 * k, y + 11), (x + s * 29 * k, y + 14)], 3.0, C("#9a94a0"))
        fx, fy, fk, _ = on_head(0, -44, yaw, pitch); fk = max(fk, .45)
        for j in (0, 1): ink_line(c, [(fx - (24 - j * 8) * fk, fy - j * 10), (fx, fy + 2 - j * 10), (fx + (24 - j * 8) * fk, fy - j * 10)], 3.0, C("#9a94a0"))
    if "mole" in marks:
        x, y, k, vis = on_head(47, 27, yaw, pitch)
        if vis: c.drawCircle(x, y, 4.6, fillp(INK))
    mx, my, mk, mv = on_head(0, 30, yaw, pitch); mk = max(mk, .45); q = lambda x, y: (mx + x * mk, my + y)
    if stubble:
        for i in range(-4, 5): c.drawLine(mx + i * 9 * mk, my + 14, mx + i * 9 * mk, my + 24 + (4 - abs(i)) * 2, strokep(C("#8d8690"), 2.5))
    side = abs(yaw) > 48 and mouth in ("open", "shout", "o")
    if mouth == "flat": ink_line(c, [q(-18, 0), q(0, 2), q(18, 0)], FACE + 3)
    elif mouth == "smile": ink_line(c, [q(-22, -4), q(0, 9), q(22, -4)], FACE + 3)
    elif mouth == "smirk":
        c.drawPath(smooth([q(-22, 4), q(0, 7), q(26, -6)], False), ln); c.drawLine(*q(26, -12), *q(29, -1), strokep(INK, FACE))
    elif mouth == "frown": ink_line(c, [q(-20, 6), q(0, -3), q(20, 6)], FACE + 3)
    elif mouth == "wavy": c.drawPath(smooth([q(-26, 2), q(-13, -5), q(0, 3), q(13, -5), q(26, 2)], False), ln)
    elif mouth in ("open", "shout", "o") and not side:
        m = smooth([q(-24, -6), q(0, -2), q(24, -6), q(15, 20), q(-15, 20)]) if mouth == "open" else (poly([q(-28, -10), q(28, -14), q(20, 26), q(-18, 22)]) if mouth == "shout" else oval(mx, my + 6, 11 * mk, 14))
        c.drawPath(m, fillp(C("#70303a"))); c.save(); c.clipPath(m, doAntiAlias=True); c.drawPath(oval(mx + 2, my + 24, 17 * mk, 10), fillp(C("#e98f96"))); c.restore(); c.drawPath(m, strokep(INK, FACE))
    elif mouth == "scream":                                               # a tall open scream: narrow at the top, round below, no smile curve anywhere
        m = smooth([q(0, -10), q(13, -6), q(17, 14), q(10, 32), q(0, 35), q(-10, 32), q(-17, 14), q(-13, -6)])
        c.drawPath(m, fillp(C("#5a2430"))); c.save(); c.clipPath(m, doAntiAlias=True); c.drawPath(oval(mx, my + 34, 11 * mk, 8), fillp(C("#e98f96"))); c.restore(); c.drawPath(m, strokep(INK, FACE))
    elif mouth in ("grin", "grit"):
        m = smooth([q(-30, -8), q(0, -2), q(32, -12), q(24, 15), q(-22, 15)]) if mouth == "grin" else smooth([q(-28, -8), q(0, -4), q(28, -8), q(24, 13), q(-24, 13)])
        c.drawPath(m, fillp(SKIN)); c.drawPath(m, strokep(INK, FACE))
        for k in (-14, 0, 14): c.drawLine(*q(k, -6), *q(k, 14), strokep(INK, 3.2))
        if mouth == "grit": c.drawLine(*q(-26, 3), *q(26, 3), strokep(INK, 3.2))
    if sweat:
        sx, sy, sk, sv = on_head(-58 if yaw >= 0 else 58, -22, yaw, pitch); d = smooth([(sx, sy - 16), (sx + 9, sy + 4), (sx, sy + 13), (sx - 9, sy + 4)]); c.drawPath(d, fillp(C("#a9dcf5"))); c.drawPath(d, strokep(INK, 3))

def side_mouth(c, yaw, pitch, mouth):
    """in a strongly turned head an open mouth breaks the circle: a wedge on the edge (13)"""
    if not (abs(yaw) > 48 and mouth in ("open", "shout", "o")): return
    s = 1 if yaw > 0 else -1; mx, my, _, _ = on_head(0, 30, yaw, pitch); ex = s * math.sqrt(max(0, R * R - my * my))
    m = smooth([(mx - s * 14, my - 14), (ex + s * 16, my - 20), (ex + s * 4, my + 4), (ex + s * 10, my + 24), (mx - s * 10, my + 20)], k=.12)
    c.drawPath(m, strokep(INK, OUT + FACE)); c.drawPath(m, fillp(C("#70303a"))); c.save(); c.clipPath(m, doAntiAlias=True); c.drawPath(oval(mx + s * 14, my + 22, 22, 12), fillp(C("#e98f96"))); c.restore(); c.drawPath(m, strokep(INK, FACE))

def _jag(a0, a1, n, r0, r1, cy=-8, seed=1, sweep=0):
    """lock tips round the head from angle a0 to a1 (degrees; 180 = screen left, 270 = top, 360 = right)"""
    rnd = random.Random(seed); pts = []
    for i in range(n * 2 + 1):
        a = a0 + (a1 - a0) * i / (n * 2); tip = i % 2 == 1; r = (r1 + rnd.uniform(-8, 8)) if tip else (r0 + rnd.uniform(-3, 3)); aa = math.radians(a + (sweep if tip else 0))
        pts.append((r * math.cos(aa), cy + r * math.sin(aa)))
    return pts
def _arc(a0, a1, r, cy=-6, step=12): return [(r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, step)]
HAIR_LOW = {"short": 46, "bun": 56, "bald_sides": 66, "tuft": 60, "fringe": 70, "bowl": 60, "curls": 74, "gaul_long": 112}        # how far down the back of the head the hair comes in a turned view
def _turn_hair(p, yaw, style):
    """in a turned head the hair covers the back of the ball and leaves the facing side (19): general for every style"""
    if p is None or abs(yaw) < 18: return p
    s = 1 if yaw > 0 else -1; m = R * math.sin(math.radians(max(5, 80 - abs(yaw)))); low = HAIR_LOW.get(style, 96)
    half = rect(-220, -220, 0, low) if s > 0 else rect(0, -220, 220, low); half = inter(half, oval(-s * 30, low - 170, 190, 170)); big = oval(0, -5, 115, 111)      # the nape is a curve, not a straight cut
    if style == "bald_sides": half = inter(half, rect(-220, -34, 220, low))
    backm = minus(inter(big, half), oval(s * R * .6, 0, R * .6 + m, 132))
    if abs(yaw) > 45: p = minus(p, rect(34, -44, 240, 240) if s > 0 else rect(-240, -44, -34, 240))
    elif abs(yaw) > 24: p = minus(p, rect(70, -40, 240, 240) if s > 0 else rect(-240, -40, -70, 240))
    ex = lambda y: s * R * .6 - s * (R * .6 + m) * math.sqrt(max(0, 1 - (y / 132) ** 2))          # x of the hair-to-face edge at height y
    locks = [union(smooth([(ex(y0) - s * 8, y0 - 22), (ex(y0) + s * ln * .62, y0 - 4), (ex(y0) + s * ln, y0 + 30), (ex(y0) + s * ln * .3, y0 + 17), (ex(y0 + 24) - s * 8, y0 + 26)], k=.22)) for (y0, ln) in ((-46, 44), (4, 30)) if y0 + 26 < low]     # two uneven curved locks fall over the edge of the face (53)
    return union(p, backm, *locks)
def _gaul_long_turned(yaw):
    """gaul_long in a turned head: the facing curtain goes behind the cheek, the back of the ball is covered, and the far mass falls behind the ear to the shoulder"""
    s = 1 if yaw > 0 else -1; b = -s; p, _ = _hair_front("gaul_long", yaw); p = minus(_turn_hair(p, yaw, "gaul_long"), oval(s * 70, 66, 104, 134))      # a smooth cut on the facing side, not a step
    fall = smooth([(b * 40, -70), (b * 130, -24), (b * 154, 60), (b * 164, 120), (b * 168, 164), (b * 140, 142), (b * 120, 176), (b * 98, 142), (b * 72, 170), (b * 56, 132), (b * 34, 118), (b * 36, 60)], k=.14)
    return union(p, fall)
def hair_path(style, yaw=0, seed=1, back=False):
    if back:
        if style == "wild": return union(oval(0, -8, 112, 108), poly(_jag(0, 360, 13, 114, 146, -4, seed)[:-1])), []
        if style == "tuft": return union(oval(0, -10, 110, 104), poly(_jag(150, 390, 8, 108, 128, -8, seed) + [(60, 84), (30, 100), (0, 84), (-30, 102), (-60, 84)])), []
        if style == "short": return inter(oval(0, -10, 109, 104), rect(-140, -140, 140, 62)), []
        if style == "bun": return union(oval(0, -4, 112, 108), oval(0, -104, 54, 46)), []
        if style == "bald_sides": return inter(oval(0, 0, 116, 110), rect(-140, -30, 140, 84)), []
        if style == "gaul": return union(oval(0, -6, 110, 106), poly(_jag(130, 410, 11, 112, 164, -6, seed))), []
        if style == "long": return union(oval(0, -8, 116, 110), smooth([(-116, 0), (-128, 230), (-60, 262), (0, 250), (60, 262), (128, 230), (116, 0)], k=.12)), []
        if style == "gaul_long": return union(oval(0, -12, 122, 118), smooth([(-120, -10), (-150, 80), (-166, 160), (-134, 140), (-108, 176), (-76, 146), (-40, 178), (0, 150), (40, 178), (76, 146), (108, 176), (134, 140), (166, 160), (150, 80), (120, -10)], k=.14)), []
        p, t = _hair_front("back", 0, seed); return p, t
    if style == "gaul_long" and abs(yaw) >= 18: return _gaul_long_turned(yaw), []
    p, t = _hair_front(style, yaw, seed); return _turn_hair(p, yaw, style), t
def _hair_front(style, yaw=0, seed=1):
    rnd = random.Random(seed); sx = -yaw * .35                              # the fringe slides the opposite way to the turn
    sl = lambda pts: [(x + sx * (1 - min(1, abs(x) / 112)), y) for x, y in pts]
    if style == "wild":                                                    # a lion's mane swept up off the brow, in the manner of Alexander's portraits
        fr = sl([(96, 62), (102, 12), (88, -30), (64, -58), (44, -34), (28, -72), (6, -50), (-18, -80), (-44, -44), (-66, -64), (-90, -28), (-102, 12), (-96, 62)])
        return poly(_jag(136, 404, 9, 113, 148, -6, seed, 4) + fr), []
    if style == "tuft":                                                    # a boy's untidy short hair
        fr = sl([(102, 34), (98, -18), (76, -46), (52, -26), (30, -58), (4, -34), (-22, -62), (-48, -32), (-74, -50), (-98, -18), (-102, 34)])
        return poly(_jag(158, 382, 7, 109, 132, -8, seed, -6) + fr), []
    if style == "short":                                                   # a Roman crop: close cap, short straight fringe
        fr = sl([(106, 16), (99, -24), (84, -50), (62, -54), (44, -64), (22, -58), (0, -66), (-22, -58), (-44, -64), (-62, -54), (-84, -50), (-99, -24), (-106, 16)])
        return poly(_arc(172, 368, 109) + fr), []
    if style == "bun":                                                     # parted in the middle, drawn back to a knot
        fr = [(108, 42), (101, -6), (80, -40), (42, -62), (sx * .3, -76), (-42, -62), (-80, -40), (-101, -6), (-108, 42)]
        return union(smooth(_arc(164, 376, 111) + fr, k=.12), oval(-yaw * 1.5, -116 + abs(yaw) * .35, 48, 42)), []
    if style == "bald_sides":
        return union(*[smooth([(s * 86, -56), (s * 120, -34), (s * 128, 18), (s * 114, 58), (s * 95, 42), (s * 101, 0), (s * 93, -30)], k=.18) for s in (-1, 1)]), []
    if style == "gaul_long":                                               # a Gaul's long heavy hair: swept back off a high brow, falling in two thick curtains to the shoulders, a few lock tips at the ends
        pts = [(100, -8), (94, 40), (93, 86), (104, 112), (94, 150), (118, 136), (124, 172), (142, 142), (168, 160), (164, 112), (156, 56), (150, 8), (130, -30)]
        pts += [(124 * math.cos(math.radians(a)), -14 + 124 * math.sin(math.radians(a))) for a in range(340, 199, -20)]
        pts += [(-x, y) for (x, y) in reversed(pts[:13])]
        pts += [(-94, -40), (-72, -62), (-44, -76), (-16, -88), (14, -82), (44, -86), (74, -64), (96, -40)]
        return smooth(sl(pts), k=.13), []
    if style == "gaul":                                                    # stiff limed spikes swept back
        fr = sl([(102, 14), (97, -38), (62, -62), (0, -72), (-62, -62), (-97, -38), (-102, 14)])
        return poly(_jag(164, 376, 8, 113, 170, -6, seed, -5 if yaw >= 0 else 5) + fr), []
    capp = [((116 + 7 * math.sin(a * .21 + seed)) * math.cos(math.radians(a)), -8 + (116 + 7 * math.sin(a * .21 + seed)) * math.sin(math.radians(a))) for a in range(168, 373, 12)]
    if style == "fringe":
        fr = [(128, 34), (104, 6), (96, -30), (78, 0), (58, -58), (42, -18), (20, -66), (4, -30), (-22, -72), (-38, -26), (-60, -60), (-76, -4), (-96, -34), (-106, 8), (-130, 30)]
        fr = [(x + sx * (1 - abs(x) / 110) + rnd.uniform(-3, 3), y + rnd.uniform(-4, 4)) for x, y in fr]; return poly(capp + fr), fr
    if style == "bowl":
        fr = [(106, 6), (98, -40), (60, -62), (20, -70), (-20, -70), (-60, -62), (-98, -40), (-106, 6)]; fr = [(x + sx * (1 - abs(x) / 110), y) for x, y in fr]; return union(poly(capp + [fr[0], fr[-1]]), smooth(capp[:1] + fr + capp[-1:])), fr[1:-1:2]
    if style == "curls":
        p = oval(0, -34, 104, 80)
        for i in range(7): a = math.radians(180 + i * 30); p = union(p, oval(108 * math.cos(a), -20 + 92 * math.sin(a), 40, 37))
        p = union(p, oval(-106, 16, 27, 32), oval(106, 16, 27, 32)); p = minus(p, oval(sx * .6, 40, 84, 78)); return p, []
    if style == "long":
        fr = [(100, -20), (70, -50), (40, -34), (10, -60), (-30, -40), (-70, -56), (-100, -20)]; fr = [(x + sx * (1 - abs(x) / 110), y) for x, y in fr]
        p = poly(capp + [(118, 60), (126, 230), (84, 250)] + [(88, 40)] + fr + [(-88, 40), (-84, 250), (-126, 230), (-118, 60)]); return p, fr[1:-1:2]
    if style == "back": return union(oval(0, -10, 116, 110), poly([(-114, 0), (-118, 84), (-84, 52), (-62, 108), (-34, 62), (-6, 116), (24, 64), (52, 110), (78, 56), (112, 92), (114, 0)])), []
    return None, []

def draw_head(c, yaw=0, pitch=0, eyes="dot", brows="flat", mouth="flat", hair=None, hair_col="brown", hat=None, beard=None, glasses=False, back=False, seed=1,
              sweat=False, blush=False, tear=False, stubble=False, tint="#cbc7d5", skin="#ffffff", marks=(), brow_w=1.0, moustache=None):
    g = Group(); head = oval(0, 0, 102, 99); hp, tips = hair_path(hair, yaw, seed, back) if hair else (None, [])
    hatg = Group()
    if hat: hat(hatg, yaw, back)
    hat_shape = union(*[it["path"] for it in hatg.items]) if hatg.items else None
    lt, dk = [C(x) for x in HAIRCOL.get(hair_col, HAIRCOL["brown"])]
    def face(c):
        if not back:                                                      # hair and hat throw one crisp shadow down the face (84)
            for sp_, d in ((hp, 12), (hat_shape, 17)):
                if sp_ is not None: dx, dy = sh_off(-d); c.drawPath(moved(sp_, dx * .5, dy), fillp(C(tint), .8))
        if not back: draw_face(c, yaw, pitch, eyes, brows, mouth, sweat, blush, tear, stubble, marks, brow_w)
        if moustache and not back:                                        # a Gaul's drooping moustache: two separate tapered strands over the lip, the ends hanging past the mouth corners
            mx, my, mk, _ = on_head(0, 30, yaw, pitch); ml, md = [C(x) for x in HAIRCOL[moustache]]
            q = lambda x, y: (R * math.sin(math.asin(max(-1, min(1, x / R))) + math.radians(yaw)) * math.cos(math.radians(30 + pitch)), my + y)     # every point on the ball, so the far strand foreshortens
            for s in (-1, 1):
                if math.cos(math.asin(min(1, 57 / R)) + math.radians(yaw) * s) < .12: continue      # the far strand's tip has gone round the ball
                m = smooth([q(s * 3, -21), q(s * 26, -24), q(s * 44, -14), q(s * 54, 8), q(s * 57, 40), q(s * 52, 70), q(s * 46, 40), q(s * 40, 10), q(s * 26, -6), q(s * 4, -8)], k=.16)
                c.drawPath(m, fillp(ml)); dx, dy = sh_off(7); c.drawPath(minus(m, moved(m, dx, dy)), fillp(md, .8)); c.drawPath(m, strokep(INK, INN))
                ink_line(c, [q(s * 14, -15), q(s * 38, -12), q(s * 49, 20)], 3.2, md)
        if beard and not back:
            mx, my, mk, _ = on_head(0, 30, yaw, pitch); bl, bd = [C(x) for x in HAIRCOL[beard]]
            b = smooth([(mx - 78, my - 34), (mx - 96, my + 20), (mx - 60, my + 78), (mx, my + 96), (mx + 60, my + 78), (mx + 96, my + 20), (mx + 78, my - 34), (mx + 44, my - 2), (mx + 22, my - 14), (mx, my - 10), (mx - 22, my - 14), (mx - 44, my - 2)])
            hole = oval(mx, my + 8, 22, 12); b = minus(b, hole); c.drawPath(b, fillp(bl)); dx, dy = sh_off(14); c.drawPath(minus(b, moved(b, dx, dy)), fillp(bd, 3)); c.drawPath(b, strokep(INK, INN))
            for k in (-44, 44): spike(c, mx + k, my + 30, mx + k * .8, my + 64, 6, bd)
    if beard and not back:
        mx, my, _, _ = on_head(0, 30, yaw, pitch); g.part(smooth([(mx - 92, my - 10), (mx - 70, my + 66), (mx, my + 104), (mx + 70, my + 66), (mx + 92, my - 10)]), C(HAIRCOL[beard][0]), None)
    g.part(head, C(skin), C(tint), amount=40, soft=.8, after=face)
    if hp is not None:
        def strands(c):                                                   # three flat tones: base, one crisp shadow shape, one light streak
            c.drawPaint(fillp(lt)); dx, dy = sh_off(26); c.drawPath(minus(hp, moved(hp, dx, dy)), fillp(dk, .8))
            lx, ly = sh_off(1)
            if HAIR_SHINE: c.drawPath(smooth([(lx * 78 - 46, ly * 60 - 28), (lx * 60, ly * 86 - 6), (lx * 30 + 44, ly * 80 - 8)], False), strokep(skia.Color(255, 255, 255, HAIR_SHINE), 13))
            for (x, y) in tips: spike(c, x - 2, y + 2, x - 14, y - 50, 8)
            if back or hair == "back":
                for k in (-70, -36, 0, 36, 70): ink_line(c, [(k, 86 - abs(k) * .25), (k * .8, 30), (k * .45, -30)], 6, dk)
            if hair == "gaul_long":                                       # long strands: swept back over the crown, down each curtain (clipped to the hair)
                if not back:
                    for k in (-56, -20, 18, 52): ink_line(c, [(k - yaw * .3, -66), (k * 1.1 - yaw * .5, -94), (k * 1.25 - yaw * .7, -112)], 5, dk)
                for sd_ in (-1, 1):
                    for o in (0, 26): ink_line(c, [(sd_ * (108 + o), -6), (sd_ * (114 + o), 70), (sd_ * (126 + o * 1.2), 150)], 5, dk)
            if hair == "curls" and not back:
                for i in range(6): a = math.radians(195 + i * 30); x, y = 92 * math.cos(a), -22 + 80 * math.sin(a); ink_line(c, [(x - 20, y + 12), (x - 12, y - 14), (x + 12, y - 12), (x + 14, y + 8), (x + 2, y + 10), (x, y)], 6)
        g.part(hp, lt, None, after=strands)
    g.items += hatg.items
    g.draw(c)
    if not back: side_mouth(c, yaw, pitch, mouth)
    if glasses and not back:
        for s in (-1, 1):
            x, y, k, vis = on_head(s * 27, 4, yaw, pitch)
            if vis: r = rect(x - 24 * max(k, .4), y - 17, x + 24 * max(k, .4), y + 15, 3); c.drawPath(r, fillp(C("#ffffff", 70))); c.drawPath(r, strokep(INK, 4))
        a = on_head(-12, 2, yaw, pitch); b = on_head(12, 2, yaw, pitch); c.drawLine(a[0], a[1], b[0], b[1], strokep(INK, 4))

# ---- hats: each adds parts to the head's group so it shares the head's contour (54, 55)
def _band(yaw): return -yaw * .25
def crown(g, yaw=0, back=False):
    s = _band(yaw); p = poly([(-80 + s, -66), (-90 + s, -150), (-64 + s, -118), (-46 + s, -172), (-24 + s, -122), (0 + s, -184), (24 + s, -122), (46 + s, -172), (64 + s, -118), (90 + s, -150), (80 + s, -66)])
    p = union(p, smooth([(-80 + s, -66), (0 + s, -52), (80 + s, -66), (80 + s, -84), (0 + s, -70), (-80 + s, -84)]))
    def det(c):
        c.drawPath(smooth([(-84 + s, -84), (s, -70), (84 + s, -84)], False), strokep(C("#b98a33"), 16)); c.drawPath(poly([(-44 + s, -190), (-18 + s, -190), (-52 + s, -60), (-78 + s, -60)]), fillp(C("#fff6cf", 130)))
        if not back: gx = yaw * .9; c.drawPath(oval(gx, -104, 11, 14), fillp(C("#d7263a"))); c.drawPath(oval(gx, -104, 11, 14), strokep(INK, 3.5)); c.drawCircle(gx - 3, -109, 3.2, fillp(SKIN))
    g.part(p, C("#f2cf6b"), C("#b9862f"), amount=12, after=det)
def flat_cap(g, yaw=0, back=False):
    s = _band(yaw); p = smooth([(-122 + s, -58), (-112, -104), (-44, -142), (50, -142), (116, -110), (132 + s, -62), (60 + s, -44), (-50 + s, -44)])
    g.part(p, C("#8b6059"), C("#5c3b42"), amount=18, after=lambda c: c.drawPath(smooth([(-116 + s, -70), (-40 + s, -56), (50 + s, -56), (124 + s, -76)], False), strokep(INK, INN)))
def felt_cap(color="#5f7d4a", feather="#c8503c"):
    """a tall soft felt cap that leans back, with a rolled brim and one feather"""
    def f(g, yaw=0, back=False):
        s = _band(yaw)
        g.part(smooth([(52 + s, -96), (120 + s, -190), (150 + s, -150), (96 + s, -76)], k=.2), C(feather), shade_of(feather), amount=8, after=lambda c: ink_line(c, [(60 + s, -92), (128 + s, -168)], 4))
        g.part(smooth([(-96 + s, -62), (-104, -112), (-60, -168), (20, -196), (96, -150), (104 + s, -66), (0 + s, -48)], k=.18), C(color), shade_of(color), amount=20, soft=.8)
        g.part(smooth([(-112 + s, -66), (-60 + s, -88), (0 + s, -80), (70 + s, -90), (118 + s, -70), (60 + s, -44), (-50 + s, -42)], k=.2), C(color), shade_of(color, .8), amount=8, soft=.8)
    return f
def chef_hat(g, yaw=0, back=False):
    p = union(oval(-50, -150, 54, 48), oval(0, -170, 60, 54), oval(52, -150, 54, 48), poly([(-60, -150), (60, -150), (58, -70), (0, -62), (-58, -70)]))
    g.part(p, C("#fbf8f1"), C("#c9c2d0"), amount=16, after=lambda c: (c.drawPath(smooth([(-60, -94), (0, -86), (60, -94)], False), strokep(INK, INN)), spike(c, -20, -100, -24, -150, 6), spike(c, 24, -100, 30, -146, 6)))
def skullcap(color="#b45ad0"):
    def f(g, yaw=0, back=False):
        p = inter(oval(0, 0, 104, 101), rect(-140, -140, 140, -52)); g.part(p, C(color), shade_of(color), amount=14); g.part(oval(0, -106, 13, 10), C(color), shade_of(color), amount=5)
    return f
def mitre(g, yaw=0, back=False):
    p = smooth([(-74, -62), (-84, -150), (0, -260), (84, -150), (74, -62), (0, -50)], k=.1)
    def det(c): c.drawRect(skia.Rect.MakeLTRB(-13, -262, 13, -50), fillp(C("#e9d48a"))); c.drawPath(smooth([(-80, -92), (0, -80), (80, -92)], False), strokep(C("#e9d48a"), 20)); c.drawLine(-13, -250, -13, -62, strokep(INK, 3.5)); c.drawLine(13, -250, 13, -62, strokep(INK, 3.5))
    g.part(p, C("#f6f1e6"), C("#c9c0c8"), amount=18, after=det)
def bowler(g, yaw=0, back=False):
    g.part(union(inter(oval(0, -70, 92, 96), rect(-140, -200, 140, -66)), oval(0, -66, 138, 20)), C("#4b464e"), C("#2a262e"), amount=16, after=lambda c: c.drawPath(smooth([(-90, -84), (0, -74), (90, -84)], False), strokep(C("#6a646e"), 12)))
def wide_hat(g, yaw=0, back=False):
    g.part(union(oval(0, -62, 170, 26), smooth([(-70, -66), (-76, -120), (-30, -196), (30, -196), (76, -120), (70, -66)])), C("#4f4a50"), C("#2c282e"), amount=16, after=lambda c: c.drawPath(smooth([(-74, -84), (0, -74), (74, -84)], False), strokep(INK, INN)))
def helmet(color="#9aa3ad", plume="#c8323c"):
    def f(g, yaw=0, back=False):
        g.part(smooth([(-16, -110), (0, -210), (40, -150), (16, -104)]), C(plume), shade_of(plume), amount=8)
        p = union(inter(oval(0, 0, 112, 110), rect(-140, -140, 140, -34)), oval(0, -36, 126, 16)); g.part(p, C(color), shade_of(color), amount=18, hi=C("#ffffff", 90))
    return f

# ------------------------------------------------------------ the body
FOOT = 600                                                              # the ground under a standing figure, in body units
BUILD = {"slim": (54, 104, 108), "mid": (60, 128, 130), "stout": (66, 148, 148), "wide": (72, 168, 166)}   # half widths: shoulders, belly, hem (24, 25, 29)

def body_shape(build="mid", robe=True, bend=0, length=None, turn=0, skirt=False):
    sh, be, he = BUILD[build]; L = length or (578 if robe else 446)
    b = lambda y: (bend * ((y - 70) / 400) ** 1.5 * 100 if y > 70 else 0) + turn * 16 * math.sin(max(0, min(1, (y - 70) / 330)) * math.pi)
    if robe: pts = [(-sh * .7, 60), (sh * .7, 60), (sh, 118), (be * .78, 240), (be, 400), (he, L - 30), (he * .82, L), (0, L + 8), (-he * .82, L), (-he, L - 30), (-be, 400), (-be * .78, 240), (-sh, 118)]
    elif skirt: pts = [(-sh * .7, 60), (sh * .7, 60), (sh, 118), (be * .78, 230), (be * .96, 350), (be * 1.06, L - 16), (be * .98, L + 2), (be * .5, L - 5), (0, L + 4), (-be * .5, L - 5), (-be * .98, L + 2), (-be * 1.06, L - 16), (-be * .96, 350), (-be * .78, 230), (-sh, 118)]   # a short tunic that flares to a hem
    else: pts = [(-sh * .7, 60), (sh * .7, 60), (sh, 118), (be * .78, 230), (be, 370), (be * .84, L), (0, L + 6), (-be * .84, L), (-be, 370), (-be * .78, 230), (-sh, 118)]
    return smooth([(x + b(y), y) for x, y in pts], k=.15), b

def shoe_path(fx, fy, d=0, kind="shoe"):
    """a foot seen from the side (d = -1 or 1: the way the toe points) or from the front or back (d = 0): heel, arch and toe, not a dome (26)"""
    if d == 0: return smooth([(fx - 25, fy), (fx - 27, fy - 14), (fx - 16, fy - 31), (fx + 16, fy - 31), (fx + 27, fy - 14), (fx + 25, fy)], k=.2)
    h = 44 if kind == "boot" else 33
    return smooth([(fx - d * 25, fy), (fx - d * 28, fy - h * .6), (fx - d * 16, fy - h), (fx + d * 12, fy - h * .94), (fx + d * 30, fy - 20), (fx + d * 50, fy - 14), (fx + d * 57, fy - 5), (fx + d * 52, fy)], k=.2)

def limb(pts, w0, w1, calf=0.0):
    """a tapered limb along a smooth line: w0 wide at its root, w1 at its end, with a calf swell past the middle (26)"""
    path = smooth(pts, False) if len(pts) > 2 else poly(pts, False); m = skia.PathMeasure(path, False); L = m.getLength(); n = 22; a = []; b = []
    for i in range(n + 1):
        t = i / n; pos, tan = m.getPosTan(L * t); hw = (w0 + (w1 - w0) * t) / 2 * (1 + calf * math.exp(-((t - .6) / .17) ** 2)); a.append((pos.x() - tan.y() * hw, pos.y() + tan.x() * hw)); b.append((pos.x() + tan.y() * hw, pos.y() - tan.x() * hw))
    return union(poly(a + b[::-1]), oval(pts[0][0], pts[0][1], w0 / 2, w0 / 2), oval(pts[-1][0], pts[-1][1], w1 / 2, w1 / 2))
def leg_shape(hip, knee, ankle, w, bare=True, back_side=1):
    """a leg with anatomy (Critic RR-12): full at the thigh, narrower at the knee, a calf that swells on the BACK of the shin (back_side = +1: the left-hand normal of the
    hip-to-ankle line, -1: the right-hand one), then a narrow ankle. w = the kit's leg_w. Trousers (bare=False) keep more width at the ankle."""
    w0, wk, wa, cb = (w * 2 + 8, w * 1.34, w * .92, w * .36) if bare else (w * 2 + 8, w * 1.6, w * 1.34, w * .24)
    path = smooth([hip, knee, ankle], False); m = skia.PathMeasure(path, False); L = m.getLength() or 1
    uk = max(.2, min(.8, math.hypot(knee[0] - hip[0], knee[1] - hip[1]) / (math.hypot(knee[0] - hip[0], knee[1] - hip[1]) + math.hypot(ankle[0] - knee[0], ankle[1] - knee[1]) or 1)))
    n = 30; a = []; b = []
    for i in range(n + 1):
        u = i / n; pos, tan = m.getPosTan(L * u)
        if u <= uk: base = (w0 + (wk - w0) * (u / uk) ** .8) / 2; calf = 0.0
        else: v = (u - uk) / (1 - uk); base = (wk + (wa - wk) * v ** 1.3) / 2; calf = cb * math.exp(-((v - .3) / .2) ** 2)
        hb, hf = base + calf, base + calf * .18                             # the back of the leg carries the calf; the shin side stays nearly straight
        hl, hr = (hb, hf) if back_side > 0 else (hf, hb)
        a.append((pos.x() - tan.y() * hl, pos.y() + tan.x() * hl)); b.append((pos.x() + tan.y() * hr, pos.y() - tan.x() * hr))
    return union(poly(a + b[::-1]), oval(hip[0], hip[1], w0 / 2, w0 / 2), oval(ankle[0], ankle[1], wa / 2, wa / 2))
def _robe_leg(g, hx, hy, kx, ky, ax, ay, be, cloth, legs, trim, far):
    """a seated leg in a long robe (Critic RR-12): the thigh ends in a rounded knee drawn OVER the shin (the knee break), cloth folds pull over the knee,
    the hem sits on the shin with its trim, and under it the dark mouth of the robe and a narrow ankle go down to the shoe"""
    cl = shade_of(cloth, .84, (60, 40, 90)) if far else C(cloth); sd = shade_of(cloth, .6); ht = .6
    ex, ey = kx + (ax - kx) * ht, ky + (ay - ky) * ht; dx, dy = ax - kx, ay - ky; Ls = math.hypot(dx, dy) or 1; ux, uy = dx / Ls, dy / Ls; nx, ny = -uy, ux
    tx, ty = kx - hx, ky - hy; Lt = math.hypot(tx, ty) or 1; vx, vy = tx / Lt, ty / Lt
    g.part(limb([(ex - ux * 10, ey - uy * 10), (ax, ay + 6)], be * .36, be * .3), shade_of(legs, .62), None, line=True)            # ankle under the hem
    hw = be * .4
    def shin_fx(c):
        fd = skia.Color(26, 14, 40, 84)
        for k_, ln in ((-.45, .62), (.32, .5)):                              # two folds hang from the knee down the shin
            x0, y0 = kx + nx * hw * k_ + ux * 30, ky + ny * hw * k_ + uy * 30; x1, y1 = x0 + ux * Ls * ht * ln - nx * 6, y0 + uy * Ls * ht * ln - ny * 6
            c.drawPath(poly([(x0 - nx * 9, y0 - ny * 9), (x1, y1), (x0 + nx * 9, y0 + ny * 9)]), fillp(fd, .8)); ink_line(c, [(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2)], 4)
        e = smooth([(ex - nx * (hw + 12) - ux * 6, ey - ny * (hw + 12) - uy * 6), (ex + ux * 8, ey + uy * 8), (ex + nx * (hw + 12) - ux * 6, ey + ny * (hw + 12) - uy * 6)], False)
        c.drawPath(e, strokep(INK, 13 + INN * 2)); c.drawPath(e, strokep(C(trim) if trim else shade_of(cloth, .55), 13))
    shin = union(limb([(kx, ky), (ex, ey)], be * .74, be * .8), smooth([(ex - nx * (hw + 12), ey - ny * (hw + 12)), (ex + ux * 14, ey + uy * 14), (ex + nx * (hw + 12), ey + ny * (hw + 12)), (ex - ux * 30, ey - uy * 30)], k=.2))
    g.part(shin, cl, sd, amount=16, soft=.9, after=shin_fx)
    def thigh_fx(c):                                                       # the cloth pulls from the hip toward the knee and bunches over it
        px, py = -vy, vx
        for k_ in (-.3, .25):
            x0, y0 = kx - vx * 16 + px * be * .4 * k_, ky - vy * 16 + py * be * .4 * k_; x1, y1 = x0 - vx * Lt * .45, y0 - vy * Lt * .45
            c.drawPath(poly([(x0 - px * 8, y0 - py * 8), (x1, y1), (x0 + px * 8, y0 + py * 8)]), fillp(skia.Color(26, 14, 40, 70), .8))
        ink_line(c, [(kx + px * be * .3 - vx * 8, ky + py * be * .3 - vy * 8), (kx + vx * be * .3, ky + vy * be * .3), (kx - px * be * .3 - vx * 8, ky - py * be * .3 - vy * 8)], 4.5)
    g.part(limb([(hx, hy), (kx, ky)], be * .92, be * .84), cl, sd, amount=24, soft=.9, after=thigh_fx)
STAND_LEG = dict(knee=(0, 0), foot=(0, 1.0))
def draw_legs(c, build="mid", robe=True, cloth="#5e6f9b", legs="#6b6468", shoes="#3d3438", yaw=0, length=None, back=False, shoe="shoe", foot=None, leg_fx=None, leg_w=29, pose=None, hip=0, drop=0, trim=None, **_):
    """legs and feet, drawn before the body. pose = (leg on screen left, leg on screen right); each None (hidden) or dict(knee=(dx, dy), foot=(dx, dy), toe=-1|0|1):
    foot is where the ankle goes, measured from the standing hip in leg lengths ((0, 1) = straight down to the ground); knee is how far the knee is pushed off the straight line.
    hip and drop move the hips sideways and down (a shifted weight, a crouch, a seat). Bare and trousered legs taper to the ankle with a calf curve. Under a robe only the feet show,
    unless a pose is given: then the robe is drawn round each leg (sitting, kneeling)."""
    sh, be, he = BUILD[build]; L = length or (578 if robe else 446); FT = foot or FOOT; bare = legs is None; g = Group(); hy0 = L - 40; LL = FT - 24 - hy0; out = []
    for i, s in enumerate((-1, 1)):
        P = STAND_LEG if pose is None else pose[i]
        if P is None: continue
        hx0 = s * (he if robe else be) * .36; hx = hx0 + hip; hy = hy0 + drop                 # K and A place knee and ankle outright, in leg lengths from the standing hip
        ax, ay = (hx0 + P["A"][0] * LL, hy0 + P["A"][1] * LL) if "A" in P else (hx0 + P["foot"][0] * LL, hy0 + P["foot"][1] * LL)
        kx, ky = (hx0 + P["K"][0] * LL, hy0 + P["K"][1] * LL) if "K" in P else ((hx + ax) / 2 + P["knee"][0] * LL, (hy + ay) / 2 + P["knee"][1] * LL)
        d = P.get("toe", 0 if back else ((1 if yaw > 0 else -1) if abs(yaw) > 18 else s)); sa = math.degrees(math.atan2(ay - ky, ax - kx)) - 90
        if abs(sa) < 50 and ay >= hy0 + LL * .94: sa = 0                     # a foot on the ground stays flat on it
        if not robe:
            bk = (1 if d > 0 else -1) if d else (1 if s < 0 else -1)            # which side of the line the calf swells on: behind the toe, or outward in a front view
            lp = leg_shape((hx, hy), (kx, ky), (ax, ay), leg_w, bare, bk)
            g.part(lp, SKIN if bare else C(legs), C("#c4bfd9") if bare else shade_of(legs), amount=11, soft=.8, after=(lambda c, hx=hx, hy=hy, ay=ay: leg_fx(c, hx, min(hy, ay) - 40, max(hy, ay) + 40)) if leg_fx else None)
        elif pose is not None and P.get("wrap"):                           # a seated / kneeling robe: thigh, knee, shin, hem, ankle (RR-12)
            _robe_leg(g, hx, hy, kx, ky, ax, ay, be, cloth, legs or "#6b6468", trim, far=(i == 0 and pose[1] is not None))
            out.append(oval(hx, hy, be * .46 - OUT, be * .46 - OUT))
        elif pose is not None and P.get("cloth"):                           # cloth: the same robe-covered leg, drawn under the body (an in-between of standing and sitting)
            g.part(limb([(hx, hy), (kx, ky), (ax, ay + 6)], be * .92, be * .64), C(cloth), shade_of(cloth, .6), amount=24, soft=.9)
        if shoe:
            sp = turned(shoe_path(ax, ay + 24, d, shoe), sa, ax, ay) if abs(sa) > 3 else shoe_path(ax, ay + 24, d, shoe); col = SKIN if shoe == "sandal" else C(shoes)
            def sdet(c, ax=ax, ay=ay, d=d, sa=sa):
                c.save(); c.rotate(sa, ax, ay); fy = ay + 24; c.drawRect(skia.Rect.MakeLTRB(ax - 70, fy - 7, ax + 70, fy + 4), fillp(shade_of(shoes, .5)))                                        # the sole
                if shoe == "sandal":
                    for k in (-.1, .45): ink_line(c, [(ax + (d * 44 * k if d else -24) - 4, fy - 36), (ax + (d * 44 * k if d else 24) + (10 * d if d else 0), fy - 6)], 6.5, C(shoes))
                    if d == 0: ink_line(c, [(ax - 26, fy - 20), (ax + 26, fy - 20)], 6.5, C(shoes))
                elif shoe == "boot": ink_line(c, [(ax - 30, fy - 34), (ax + 30, fy - 34)], 5, shade_of(shoes, .5))
                c.restore()
            g.part(sp, col, C("#c4bfd9") if shoe == "sandal" else shade_of(shoes, .6), amount=7, soft=.8, after=sdet)
    g.draw(c); return out

def draw_body(c, build="mid", robe=True, bend=0, cloth="#5e6f9b", legs="#6b6468", shoes="#3d3438", clothing=(), yaw=0, length=None, turn=None, back=False, skirt=False, shoe="shoe", foot=None, leg_fx=None, leg_w=29, legs_on=True):
    """the pear body. `clothing` is a list of functions(c, info) drawn clipped inside the body, in order (57). Legs and feet come from draw_legs (person() draws them itself so the body can lean over them)."""
    turn = max(-1, min(1, yaw / 45)) if turn is None else turn; g = Group(); body, b = body_shape(build, robe, bend, length, turn, skirt); sh, be, he = BUILD[build]; L = length or (578 if robe else 446)
    if legs_on: draw_legs(c, build, robe, cloth, legs, shoes, yaw, length, back, shoe, foot, leg_fx, leg_w)
    info = dict(sh=sh, be=be, he=he, L=L, b=b, yaw=yaw, cx=yaw * .62 + b(260), back=back, build=build, robe=robe)
    def det(c):
        for f in clothing: f(c, info)
        dx, dy = sh_off(-10); c.drawPath(oval(b(80) + dx, 66 + abs(dy) * 2.2, 78, 40), fillp(C("#1a1020", 105), 2.5))      # the head's shadow on the chest (83)
    g.part(body, C(cloth), shade_of(cloth, .6), amount=58, soft=.9, grad=skia.Color(30, 16, 40, 70), after=det); g.draw(c)

# ---- clothing pieces (drawn inside the body) --------------------------------------------------
def folds(c, i):
    """robe folds: crisp shadow wedges rising from the hem, each with a short tapered line at its root (58, 60)"""
    L, he, b = i["L"], i["he"], i["b"]; sd = skia.Color(26, 14, 40, 78)
    for k, h, lean, wd in ((-.7, 190, 14, 46), (-.2, 250, 6, 40), (.3, 170, -6, 44), (.74, 220, -14, 42)):
        x = he * k + b(L); c.drawPath(smooth([(x - 4, L + 14), (x + lean * .5, L - h * .5), (x + lean, L - h), (x + lean + wd * .35, L - h * .45), (x + wd, L + 14)], k=.12), fillp(sd, .8))
        ink_line(c, [(x - 2, L + 8), (x + lean * .3, L - h * .3), (x + lean * .55, L - h * .5)], 7)
def creases(c, i):
    """pull shapes: a shadow under each arm and a roll of cloth over the belly (60)"""
    be, b = i["be"], i["b"]; sd = skia.Color(26, 14, 40, 70)
    for s in (-1, 1):
        x0 = s * be * .8 + b(220); c.drawPath(smooth([(x0, 190), (x0 - s * be * .3, 250), (x0 - s * be * .46, 300), (x0 - s * be * .14, 292), (x0 + s * 6, 270)], k=.14), fillp(sd, .8))
    c.drawPath(smooth([(-be - 10, 404), (b(420), 440), (be + 10, 404), (be + 10, 422), (b(440), 462), (-be - 10, 422)]), fillp(sd, .8))
def hem(color="#e9c65a", w=24, dots=None):
    """a trim band round the bottom of a robe; it follows the curve of the hem (59)"""
    def f(c, i):
        L, he, b = i["L"], i["he"], i["b"]; p = smooth([(-he - 20 + b(L), L - 44), (b(L), L - 14), (he + 20 + b(L), L - 44)], False); c.drawPath(p, strokep(INK, w + INN * 2)); c.drawPath(p, strokep(C(color), w))
        if dots:
            for k in range(-4, 5): x = k * he * .22 + b(L); c.drawCircle(x, L - 14 - abs(k) ** 1.6 * 1.9, 5, fillp(C(dots)))
    f.is_hem = True; f.hem_col = color; return f
def mantle(color="#b8323c", fur="#f4efe4", y=126):
    """a fur collar lying round the neck under the head, with ermine spots (57). Kept between the shoulders so the arms do not cut it."""
    def f(c, i):
        x = i["cx"] * .4; E = [(x - 66, y - 40), (x - 40, y - 4), (x, y + 12), (x + 40, y - 4), (x + 66, y - 40)]; edge = smooth(E, False, k=.16)
        c.drawPath(moved(edge, 0, 12), strokep(skia.Color(26, 14, 40, 90), 30, blur=4)); c.drawPath(edge, strokep(INK, 30 + INN * 2)); c.drawPath(edge, strokep(C(fur), 30)); m = skia.PathMeasure(edge, False); L = m.getLength()
        for k in range(1, 6): pos, tan = m.getPosTan(L * k / 6); c.drawPath(oval(pos.x(), pos.y() + 2, 3.2, 6.5, math.degrees(math.atan2(tan.y(), tan.x())) + 100), fillp(INK))
    return f
def open_coat(shirt="#e9e2d2", lapel=None, edge=True):
    """a coat worn open: shirt in a V, lapels, and the two front edges falling to the hem with a shadow under each (57)"""
    def f(c, i):
        x = i["cx"]; L = i["L"]; b = i["b"]; g1 = poly([(x - 34, 56), (x + 34, 56), (x + 52 + b(L), L + 20), (x - 52 + b(L), L + 20)]); c.drawPath(g1, fillp(C(shirt)))
        for s in (-1, 1):
            if edge: c.drawPath(poly([(x + s * 34, 56), (x + s * 52 + b(L), L + 20), (x + s * 30 + b(L), L + 20), (x + s * 20, 110)]), fillp(skia.Color(26, 14, 40, 60), 3))
            ink_line(c, [(x + s * 34, 60), (x + s * 44 + b(300), 300), (x + s * 52 + b(L), L + 16)], 7)
            if lapel: l = poly([(x + s * 30, 60), (x + s * 66, 104), (x + s * 40, 200), (x + s * 26, 168)]); c.drawPath(l, fillp(C(lapel))); c.drawPath(minus(l, moved(l, -s * 7, -6)), fillp(shade_of(lapel), 1.5)); c.drawPath(l, strokep(INK, INN))
    return f
def trim_front(color="#e9c65a", n=5):
    """a decorated band straight down the front with studs"""
    def f(c, i):
        x = i["cx"]; L = i["L"]; r = rect(x - 15, 60, x + 15, L + 20); c.drawPath(r, fillp(C(color))); c.drawPath(r, strokep(INK, INN))
        for k in range(n): c.drawCircle(x, 150 + k * (L - 190) / max(1, n - 1), 6, fillp(shade_of(color, .55)))
    return f
def fringe_sash(color="#b45ad0", y=372):
    """a wide cloth belt with a hanging end and a cut fringe (56)"""
    def f(c, i):
        p = smooth([(-200, y - 8), (i["b"](y), y + 8), (200, y - 8)], False); c.drawPath(p, strokep(INK, 50 + INN * 2)); c.drawPath(p, strokep(C(color), 50)); c.drawPath(moved(p, 0, 15), strokep(shade_of(color), 14))
        for k in (-.5, .1, .6): ink_line(c, [(k * 80 + 10, y - 14), (k * 80 + 4, y + 16)], 5, shade_of(color, .5))
        x = i["cx"] - 44 + i["b"](y); t = rect(x - 24, y + 14, x + 24, y + 176); c.drawPath(t, fillp(C(color))); c.drawRect(skia.Rect.MakeLTRB(x + 6, y + 30, x + 24, y + 176), fillp(shade_of(color))); c.drawPath(t, strokep(INK, INN))
        for k in range(6): c.drawLine(x - 20 + k * 8, y + 176, x - 20 + k * 8, y + 198, strokep(INK, 4))
    return f
def belt(color="#6b4a3a", buckle="#e9c65a", y=384):
    def f(c, i):
        p = smooth([(-200, y - 6), (i["b"](y), y + 10), (200, y - 6)], False); c.drawPath(p, strokep(INK, 30 + INN * 2)); c.drawPath(p, strokep(C(color), 30))
        if buckle: x = i["cx"] + i["b"](y); r = rect(x - 16, y - 12, x + 16, y + 24, 3); c.drawPath(r, fillp(C(buckle))); c.drawPath(r, strokep(INK, INN))
    return f
def sash(color="#b45ad0", y=372, tail=True):
    def f(c, i):
        p = smooth([(-200, y - 8), (i["b"](y), y + 8), (200, y - 8)], False); c.drawPath(p, strokep(INK, 46 + INN * 2)); c.drawPath(p, strokep(C(color), 46)); c.drawPath(moved(p, 0, 14), strokep(shade_of(color), 14))
        if tail: x = i["cx"] - 40 + i["b"](y); t = rect(x - 22, y + 10, x + 22, y + 170); c.drawPath(t, fillp(C(color))); c.drawPath(t, strokep(INK, INN)); c.drawRect(skia.Rect.MakeLTRB(x + 6, y + 30, x + 22, y + 170), fillp(shade_of(color)))
    return f
def coat(panel="#e9e2d2", lapel=None):
    """an open coat: a lighter shirt panel down the middle, with lapels (57)"""
    def f(c, i):
        x = i["cx"]; p = poly([(x - 30, 60), (x + 30, 60), (x + 44, i["L"] + 20), (x - 44, i["L"] + 20)]); c.drawPath(p, fillp(C(panel))); c.drawPath(p, strokep(INK, INN))
        if lapel:
            for s in (-1, 1): l = poly([(x + s * 30, 62), (x + s * 62, 100), (x + s * 34, 190), (x + s * 20, 150)]); c.drawPath(l, fillp(C(lapel))); c.drawPath(l, strokep(INK, INN))
    return f
def tie(color="#5d5350"):
    def f(c, i): x = i["cx"]; t = poly([(x - 9, 70), (x + 9, 70), (x + 15, 190), (x, 214), (x - 15, 190)]); c.drawPath(t, fillp(C(color))); c.drawPath(t, strokep(INK, INN))
    return f
def buttons(n=3, y0=130, dy=46):
    def f(c, i):
        for k in range(n): x = i["cx"] + 16 + i["b"](y0 + k * dy); c.drawCircle(x, y0 + k * dy, 7, fillp(C("#f4efe4"))); c.drawCircle(x, y0 + k * dy, 7, strokep(INK, 3.5))
    return f
def stripes(color="#8f97c9", n=5, y0=150, dy=62, w=9):
    """bands that curve round the body to show it is round (59)"""
    def f(c, i):
        for k in range(n): y = y0 + k * dy; c.drawPath(smooth([(-220, y - 16), (i["b"](y), y + 10), (220, y - 16)], False), strokep(C(color), w))
    return f
def collar(color="#f4efe4"):
    def f(c, i):
        x = i["cx"]
        for s in (-1, 1): p = poly([(x, 96), (x + s * 46, 70), (x + s * 40, 112)]); c.drawPath(p, fillp(C(color))); c.drawPath(p, strokep(INK, INN))
    return f
def drape(color="#7b6fc0"):
    """cloth from one shoulder across the body"""
    def f(c, i): p = poly([(10, 56), (60, 60), (160, 200), (160, 520), (-160, 520), (-160, 250)]); c.drawPath(p, fillp(C(color))); dx, dy = sh_off(18); c.drawPath(minus(p, moved(p, dx, dy)), fillp(shade_of(color), 6)); c.drawPath(p, strokep(INK, INN))
    return f
def apron(color="#f4efe4"):
    def f(c, i): p = smooth([(-50, 150), (50, 150), (64, i["L"] - 30), (-64, i["L"] - 30)], k=.08); c.drawPath(p, fillp(C(color))); c.drawPath(p, strokep(INK, INN)); c.drawLine(-50, 150, -70, 100, strokep(INK, INN)); c.drawLine(50, 150, 70, 100, strokep(INK, INN))
    return f

# ------------------------------------------------------------ arms and hands
def hand_parts(kind):
    """White glove hands in local units: wrist at (0,0), fingers toward -y, about 62 wide (41-46).
    Returns (base shape, front parts, inner lines). The front parts are drawn OVER a held prop and the base UNDER it, so the prop passes between thumb and fingers (45).
    Closed shapes: "fist" (thumb across), "grip" (four finger lobes wrapped round a shaft), "cup" (a flat hand under a bowl, thumb over its side), "pinch" (finger and thumb holding a small thing)."""
    cap = capsule; block = rect(-30, -48, 30, 4, 20); thumb = cap(24, -30, 31, -12, 15)
    top = [oval(-21 + i * 14, -47, 9.6, 11) for i in range(4)]; top_l = [((-14 + i * 14, -55), (-14 + i * 14, -41)) for i in range(3)]
    if kind == "open":                                                    # a mitten: fingers together, parted only by short lines; the thumb stands off (41)
        tips = (-60, -70, -67, -55); base = union(rect(-29, -46, 29, 4, 18), *[oval(-21 + i * 14, tips[i] + 15, 9.4, 17) for i in range(4)], cap(22, -12, 43, -31, 17))
        return base, [], [((-14 + i * 14, min(tips[i], tips[i + 1]) + 9), (-14 + i * 14, -40)) for i in range(3)]
    if kind == "fist": return union(block, *top), [thumb], top_l
    if kind == "point": return union(block, *top[1:], cap(-20, -40, -21, -86, 19)), [thumb], top_l[1:] + [((-9.5, -58), (-9.5, -40))]
    if kind == "thumb":
        side = [oval(24, -40 + i * 13, 11, 7.6) for i in range(4)]; return union(block, *side, cap(-17, -36, -21, -90, 19)), [], [((16, -33.5 + i * 13), (31, -33.5 + i * 13)) for i in range(3)]
    if kind == "flat":                                                    # a hand seen edge-on, fingers together (praying, chopping)
        return smooth([(-17, 2), (-19, -40), (-14, -84), (-2, -98), (10, -88), (15, -44), (17, 2)], k=.2), [cap(14, -20, 28, -52, 15)], [((-4, -92), (-3, -56)), ((5, -90), (6, -60))]
    if kind == "grip":                                                    # the palm and thumb go behind the shaft; four round finger lobes come over it
        return union(rect(-22, -52, 30, 4, 18), cap(22, -44, 26, -22, 15)), [oval(-18, -43 + i * 13.5, 17, 8.4) for i in range(4)], []
    if kind == "cup":                                                     # a flat hand under a bowl: the bowl sits on it, the thumb comes up over the bowl's side
        return smooth([(-24, 4), (-29, -40), (-22, -80), (-2, -92), (17, -80), (23, -42), (24, 4)], k=.2), [cap(20, -24, 36, -62, 17)], [((-9, -84), (-8, -58)), ((4, -86), (5, -60))]
    if kind == "pinch":                                                   # three fingers folded, the first finger and the thumb meet on a small thing
        return union(rect(-30, -44, 28, 4, 20), *top[2:]), [cap(-17, -40, -5, -76, 17), cap(22, -26, 8, -70, 15)], top_l[2:]
    return oval(0, -30, 30, 30), [], []

def draw_hand(c, x, y, ang, kind="open", flip=False, scale=1.0, tint="#cbc7d5", layer="all"):
    """layer: "all", or "back" then "front" with a held prop drawn between the two calls"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(-scale if flip else scale, scale)
    base, parts, lines = hand_parts(kind); g = Group(out=OUT * .82, inn=INN * .9)
    def inner(c):
        for a, b in lines: ink_line(c, [a, b], INN * 1.3)
    if layer != "front": g.part(base, SKIN, C(tint), amount=13, soft=.8, after=inner)
    if layer != "back":
        for p in parts: g.part(p, SKIN, C(tint), amount=6, soft=.8)
    g.draw(c); c.restore()

def draw_arm(c, pts, sleeve="#5e6f9b", hand="fist", w=54, bell=False, cuff=None, bare=False, flip_hand=False, hand_ang=None, hold=None, hand_scale=.86, tint="#cbc7d5", join=None, reach=.8, join_fx=None, short=False):
    """one smooth tube from shoulder to wrist (37); a cuff band (48) or a wide bell sleeve; then a white glove hand.
    `hold(c, x, y, ang)` draws a prop before the fingers so the hand closes over it."""
    pts = [pts[0]] + [(pts[0][0] + (x - pts[0][0]) * reach, pts[0][1] + (y - pts[0][1]) * reach) for x, y in pts[1:]]      # arms are short: the wrist hangs about level with the belly (38)
    path = smooth(pts, False); meas = skia.PathMeasure(path, False); L = meas.getLength(); t = tube(pts, w)
    pos, tan = meas.getPosTan(L); ang = math.degrees(math.atan2(tan.y(), tan.x())) + 90 if hand_ang is None else hand_ang
    if bell:                                                              # the sleeve opens out toward the wrist
        p0, t0 = meas.getPosTan(max(0, L - 78)); n0 = (-t0.y(), t0.x()); n1 = (-tan.y(), tan.x()); a, b = w * .5, w * .86
        t = union(t, smooth([(p0.x() + n0[0] * a, p0.y() + n0[1] * a), (pos.x() + n1[0] * b, pos.y() + n1[1] * b), (pos.x() + tan.x() * 8, pos.y() + tan.y() * 8), (pos.x() - n1[0] * b, pos.y() - n1[1] * b), (p0.x() - n0[0] * a, p0.y() - n0[1] * a)], k=.1))
    def crease(c):
        if bell: c.drawPath(oval(pos.x() - tan.x() * 4, pos.y() - tan.y() * 4, w * .7, 13, ang), fillp(C("#1a1020", 120)))
        elif not bare and L > 60:                                         # the sleeve's hem, and the fold shadow on the inside of the elbow
            p4, t4 = meas.getPosTan(L - 15); nx, ny = -t4.y(), t4.x(); ink_line(c, [(p4.x() + nx * w * .52, p4.y() + ny * w * .52), (p4.x() + t4.x() * 3, p4.y() + t4.y() * 3), (p4.x() - nx * w * .52, p4.y() - ny * w * .52)], INN * 1.1)
    g = Group(); col = "#ffffff" if bare else sleeve
    if hand and bell: draw_hand(c, pos.x() - tan.x() * 14, pos.y() - tan.y() * 14, ang, hand, flip_hand, hand_scale, tint)   # the hand comes out of the sleeve
    g.part(t, C(col), C(tint) if bare else shade_of(sleeve), amount=15, after=crease); g.draw(c)
    if bare and short:                                                    # a short sleeve over a bare arm: its mouth is a dark opening the arm comes out of
        seg = skia.Path(); meas.getSegment(0, min(L * .46, 74), seg, True); st = skia.Path(); strokep(INK, w + 12, cap="butt").getFillPath(seg, st); st = union(st, oval(pts[0][0], pts[0][1], w * .5 + 6, w * .5 + 6))
        pe, te = meas.getPosTan(min(L * .46, 74)); mo = oval(pe.x() + te.x() * 2, pe.y() + te.y() * 2, w * .5 + 5, 8, math.degrees(math.atan2(te.y(), te.x())) + 90); c.drawPath(mo, strokep(INK, OUT)); c.drawPath(mo, fillp(shade_of(sleeve, .4)))
        g2 = Group(); g2.part(st, C(sleeve), shade_of(sleeve), amount=15); g2.draw(c); col = sleeve; bare_join = True
    if join is not None and (not bare or short):                                     # no line where the arm leaves the body: sleeve and body are one piece of cloth (39)
        seg = skia.Path(); meas.getSegment(0, min(L * (.3 if bare else .5), 44 if bare else 70), seg, True); patch = skia.Path(); strokep(INK, w + OUT * 2 + INN + 3).getFillPath(seg, patch); patch = union(patch, oval(pts[0][0], pts[0][1], w * .5 + OUT + INN, w * .5 + OUT + INN))
        c.save(); c.clipPath(join, doAntiAlias=True); c.clipPath(patch, doAntiAlias=True); c.drawPaint(fillp(C(col)))
        if join_fx: join_fx(c)
        c.restore()
    if not bare and not bell and L > 50:                                   # the sleeve ends in a rolled cuff, a little wider than the arm
        p3, t3 = meas.getPosTan(L - 7); nx, ny = -t3.y(), t3.x(); cp = capsule(p3.x() + nx * w * .5, p3.y() + ny * w * .5, p3.x() - nx * w * .5, p3.y() - ny * w * .5, 20); cc = cuff or sleeve
        c.drawPath(cp, strokep(INK, OUT + INN)); c.drawPath(cp, fillp(C(cc))); c.save(); c.clipPath(cp, doAntiAlias=True); dx, dy = sh_off(7); c.drawPath(minus(cp, moved(cp, dx, dy)), fillp(shade_of(cc, .6), .8)); c.restore(); c.drawPath(cp, strokep(INK, INN * .8))
    if hand and not bell and not bare:                                    # the dark mouth of the sleeve
        mo = oval(pos.x() + tan.x() * 1, pos.y() + tan.y() * 1, w * .44, 9, ang); c.drawPath(mo, fillp(shade_of(sleeve, .42))); c.drawPath(mo, strokep(INK, INN * .8))
    hx_, hy_ = pos.x() + tan.x() * 4, pos.y() + tan.y() * 4
    if hold and hand and not bell: draw_hand(c, hx_, hy_, ang, hand, flip_hand, hand_scale, tint, "back"); hold(c, pos.x(), pos.y(), ang); draw_hand(c, hx_, hy_, ang, hand, flip_hand, hand_scale, tint, "front")
    else:
        if hold: hold(c, pos.x(), pos.y(), ang)
        if hand and not bell: draw_hand(c, hx_, hy_, ang, hand, flip_hand, hand_scale, tint)

SH_L, SH_R = (-62, 138), (62, 138)
def arm(side, elbow, wrist):
    """points for an arm: side -1 = the figure's arm on screen left"""
    return [SH_L if side < 0 else SH_R, elbow, wrist]

# ------------------------------------------------------------ a whole person
def person(c, x, y, s=1.0, rot=0, flip=False, head=None, head_rot=0, head_dx=0, head_dy=0, body=None, arms=(), arms_behind=(), back=False, body_on=True, ground=False, halo=None, behind=None, over=None, front=None, lean=0, hip=0, drop=0, legs=None, piv=None):
    """(x, y) = centre of the head on screen. s = scale (1.0 gives a 200 px head). arms: dicts for draw_arm, each with pts.
    piv: the body-unit height the lean turns about (default: the ground under a robe, the hip otherwise); in-betweens pass it so it moves smoothly."""
    head = dict(head or {}); body = dict(body or {})
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(-s if flip else s, s)
    FT = body.get("foot") or FOOT
    if ground: dx, dy = sh_off(-34); c.drawPath(oval(dx * 1.6, FT + 2, 190, 26), fillp(C("#1a1020", 105), 1.5))                                   # soft contact shadow (30)
    if halo: c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 0, 14, 14, C(halo, 170))))
    sleeve = body.get("sleeve", body.get("cloth", "#5e6f9b")); tint = head.get("tint", "#c4bfd9"); bkw = {k: v for k, v in body.items() if k != "sleeve"}
    cl = bkw.get("cloth", "#5e6f9b"); yw = head.get("yaw", 0); tr = bkw.get("turn", max(-1, min(1, yw / 45)))
    jp, jb = body_shape(bkw.get("build", "mid"), bkw.get("robe", True), bkw.get("bend", 0), bkw.get("length"), tr, bkw.get("skirt", False)) if (body_on and sleeve == cl) else (None, None)
    def jfx(c):                                                           # the body's own shading carries on over the join
        b0 = jp.getBounds(); c.drawRect(b0, skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, b0.top()), (0, b0.bottom())], colors=[skia.Color(0, 0, 0, 0), skia.Color(30, 16, 40, 70)])))
        dx, dy = sh_off(58); c.drawPath(minus(jp, moved(jp, dx, dy)), fillp(shade_of(cl, .6), .9)); dx, dy = sh_off(-10); c.drawPath(oval(jb(80) + dx, 66 + abs(dy) * 2.2, 78, 40), fillp(C("#1a1020", 105), 2.5))
    def do_arm(a):
        a = dict(a); a.setdefault("sleeve", sleeve); a.setdefault("tint", tint); a.setdefault("join", jp if ARM_JOIN else None); a.setdefault("join_fx", jfx if (jp is not None and ARM_JOIN) else None); draw_arm(c, **a)
    robe_ = bkw.get("robe", True)
    if piv is None: piv = FT if (robe_ and not any(q and q.get("wrap") for q in (legs or ()))) else (bkw.get("length") or (578 if robe_ else 446)) - 40
    wrapped = any(q and q.get("wrap") for q in (legs or ())) and not back      # a robe folded over the lap: the legs go over the body, and the hip joins it without a line
    def do_legs():
        trim = next((getattr(f, "hem_col") for f in bkw.get("clothing", ()) if getattr(f, "hem_col", None)), None)      # a seated robe's hem on the shin carries the robe's own trim
        pt = draw_legs(c, yaw=head.get("yaw", 0), back=back, pose=legs, hip=hip, drop=drop, trim=trim, **{k: v for k, v in bkw.items() if k not in ("clothing", "bend", "turn", "skirt")})
        if wrapped and pt:
            bp, _ = body_shape(bkw.get("build", "mid"), robe_, bkw.get("bend", 0), bkw.get("length"), tr, bkw.get("skirt", False)); c.drawPath(inter(moved(bp, hip, drop), union(*pt)), fillp(C(cl)))
    if body_on and not wrapped: do_legs()
    c.save(); c.translate(hip, drop); c.rotate(lean, 0, piv)                 # the body leans over planted feet: spine lean, hip shift, drop (28, 101)
    if behind: behind(c)                                                  # a cloak, a scabbard: anything that hangs behind the body
    for a in arms_behind: do_arm(a)
    if body_on: draw_body(c, yaw=head.get("yaw", 0), back=back, legs_on=False, **bkw)
    if over: over(c)                                                      # over the body and under the head (a cloak seen from behind)
    if body_on and wrapped: c.save(); c.rotate(-lean, 0, piv); c.translate(-hip, -drop); do_legs(); c.restore()
    for a in arms:
        if a.get("under"): a = {k: v for k, v in a.items() if k != "under"}; do_arm(a)
    c.save(); c.translate(head_dx, head_dy); c.rotate(head_rot); draw_head(c, back=back, **head); c.restore()
    for a in arms:
        if not a.get("under"): do_arm(a)
    if front: front(c)
    c.restore()
    if halo: c.restore()
    c.restore()

# ------------------------------------------------------------ frame, text
def new_frame(w=W, h=H): s = skia.Surface(w, h); return s, s.getCanvas()
def save(surface, path): surface.makeImageSnapshot().save(path, skia.kPNG)
_FACE = {}
def face(name):
    if name not in _FACE: _FACE[name] = skia.Typeface.MakeFromFile(os.path.join(FONTS, name))
    return _FACE[name]
CAPTION_FONT = "ARLRDBD.TTF"       # heavy rounded sans already on this machine; the reference's own font is not identified
CAP_H, CAP_TOP, CAP_PITCH = 42, 1321, 68   # capital height, top of the first line, line pitch: measured on the reference, never moved
def text(c, s, cx, y, size, fill="#ffffff", stroke="#1d1418", sw=None, font=None, grad=None, rot=0, shadow=True, align="c"):
    f = skia.Font(face(font or CAPTION_FONT), size); w = f.measureText(s); sw = size * .2 if sw is None else sw; x = cx - w / 2 if align == "c" else cx
    c.save(); c.rotate(rot, cx, y)
    if shadow: c.drawString(s, x + size * .04, y + size * .09, f, strokep(C("#000000", 110), sw, blur=size * .06))
    if sw: c.drawString(s, x, y, f, strokep(C(stroke), sw))
    p = skia.Paint(AntiAlias=True, Color=C(fill))
    if grad: p.setShader(skia.GradientShader.MakeLinear(points=[(0, y - size * .78), (0, y)], colors=[C(grad[0]), C(grad[1])]))
    c.drawString(s, x, y, f, p); c.restore(); return w
def _cap_size(h=CAP_H):
    f = skia.Font(face(CAPTION_FONT), 100); return 100 * h / -f.measureText("H", bounds=None) if False else h / (f.getMetrics().fCapHeight / 100)
def caption(c, lines, hot=(), big=False):
    """lines: one list of words, or two lists for two lines. White capitals 42 px high, solid black edge about 6 px, soft glow,
    top of the first line at y 1321, centred. hot = the stress word in red. big = the whole phrase enlarged 1.5 times instead."""
    if lines and isinstance(lines[0], str): lines = [lines]
    size = _cap_size(CAP_H * (1.5 if big else 1)); f = skia.Font(face(CAPTION_FONT), size); sp = f.measureText(" ") * .9; hot = [h.upper() for h in hot]
    wd = lambda ws: sum(f.measureText(w.upper()) for w in ws) + sp * (len(ws) - 1)
    if len(lines) == 1 and wd(lines[0]) > 800: k = min(range(1, len(lines[0])), key=lambda k: abs(wd(lines[0][:k]) - wd(lines[0][k:]))); lines = [lines[0][:k], lines[0][k:]]
    for n, words in enumerate(lines[:2]):
        ws = [w.upper() for w in words]; tw = sum(f.measureText(w) for w in ws) + sp * (len(ws) - 1); x = W / 2 - tw / 2; y = CAP_TOP + CAP_H * (1.5 if big else 1) + n * CAP_PITCH * (1.5 if big else 1)
        for w in ws:
            c.drawString(w, x, y + 3, f, strokep(C("#000000", 120), 22, blur=7)); c.drawString(w, x, y, f, strokep(C("#0c090b"), 12)); c.drawString(w, x, y, f, fillp(C("#f0262c" if w in hot else "#ffffff"))); x += f.measureText(w) + sp

def arc_text(c, s, cx, cy, r, mid_deg=-90, size=70, fill="#ffffff", stroke="#2b3fae", sw=12, font="ariblk.ttf", spacing=1.05):
    """letters set round a circle, each turned to follow it (188)"""
    f = skia.Font(face(font), size); ws = [f.measureText(ch) * spacing for ch in s]; tot = sum(ws); a = math.radians(mid_deg) - tot / r / 2
    for ch, w in zip(s, ws):
        am = a + w / r / 2; x, y = cx + r * math.cos(am), cy + r * math.sin(am); c.save(); c.translate(x, y); c.rotate(math.degrees(am) + 90)
        if sw: c.drawString(ch, -w / spacing / 2, 0, f, strokep(C(stroke), sw))
        c.drawString(ch, -w / spacing / 2, 0, f, fillp(C(fill))); c.restore(); a += w / r

# ------------------------------------------------------------ ancient wardrobe (added for the Hellenistic and Roman stories; general, reusable)
SD = skia.Color(26, 14, 40, 84)                                           # a crisp cloth shadow, pulled toward purple
def _lit_left(): return LIGHT[0][0] <= 0

# ---- headwear
def diadem(color="#fbf7ee", wind=1, tails=True):
    """the Hellenistic royal diadem: a white cloth band tied at the back of the head with two hanging ends. Never a metal crown."""
    def f(g, yaw=0, back=False):
        sd = shade_of(color, .78); s = 1 if yaw >= 0 else -1; t = abs(yaw)
        if back: x0, y0, d = 0, -48, 1
        elif t > 24: x0, y0, d = -s * 92, -66, -s
        else: x0, y0, d = -wind * 94, -66, -wind
        if tails:
            if back: T = [[(-8, -48), (-26, 14), (-22, 74), (-40, 124)], [(8, -48), (22, 24), (38, 70), (32, 138)]]
            else: T = [[(x0, y0), (x0 + d * 16, y0 + 36), (x0 + d * 10, y0 + 84), (x0 + d * 26, y0 + 124)], [(x0, y0), (x0 + d * 34, y0 + 18), (x0 + d * 46, y0 + 60), (x0 + d * 70, y0 + 86)]]
            for tp in T: g.part(tube(tp, 17), C(color), sd, amount=6, soft=.8)
        band = inter(smooth([(-130, -96), (-70, -70), (0, -60), (70, -70), (130, -96), (130, -70), (70, -45), (0, -35), (-70, -45), (-130, -70)], k=.18), oval(0, 0, 106, 103))      # it follows the curve of the skull and stops at the head's edge
        g.part(band, C(color), sd, amount=8, soft=.8)
        if back or t > 24: g.part(oval(x0, y0, 15, 17), C(color), sd, amount=5, soft=.8)
    return f
def fillet(color="#e9c65a"):
    """a thin ribbon round the hair"""
    def f(g, yaw=0, back=False): g.part(inter(smooth([(-130, -84), (0, -58), (130, -84), (130, -68), (0, -43), (-130, -68)], k=.16), oval(0, 0, 106, 103)), C(color), shade_of(color, .7), amount=5, soft=.8)
    return f
def veil(color="#b0527a", stephane=None):
    """a mantle drawn up over the head and falling to the shoulders (a Greek or Roman woman); stephane = a gold crescent diadem at the brow"""
    def f(g, yaw=0, back=False):
        sd = shade_of(color, .7); sx = R * math.sin(math.radians(yaw)) * .45; s = 1 if yaw >= 0 else -1; t = abs(yaw)
        outer = [(-126, 156), (-136, 30), (-116, -66), (-56, -128), (0, -138), (56, -128), (116, -66), (136, 30), (126, 156)]
        if back:
            g.part(smooth(outer + [(0, 178)], k=.16), C(color), sd, amount=30, soft=.8, after=lambda c: [ink_line(c, [(k, 150), (k * .7, 40), (k * .3, -60)], 6, sd) for k in (-70, -10, 54)]); return
        tf = max(.12, 1 - t / 58)                                         # the facing side thins to an edge as the head turns
        xr = (lambda xin: xin + (132 - xin) * (1 - tf)) if s > 0 else (lambda xin: xin - abs(sx) * 1.2)
        xl = (lambda xin: xin - abs(sx) * 1.2) if s > 0 else (lambda xin: xin + (132 - xin) * (1 - tf))
        inner = [(xr(84), 156), (xr(94), 40), (xr(74), -44), (sx, -98), (-xl(74), -44), (-xl(94), 40), (-xl(84), 156)]
        g.part(smooth(outer + inner, k=.14), C(color), sd, amount=14, soft=.8)
        if stephane: g.part(smooth([(sx - 64, -66), (sx, -90), (sx + 64, -66), (sx + 50, -106), (sx, -126), (sx - 50, -106)], k=.2), C(stephane), shade_of(stephane, .7), amount=7, soft=.8)
    return f
def _peaked(d, tall=1.0):
    P = [(-110, -36), (-112, -92), (-72, -142), (-14, -170), (30, -196 * tall), (72, -192 * tall), (88, -164), (64, -148), (98, -104), (110, -36), (0, -50)]
    return smooth([(x * d, y) for x, y in P], k=.18)
def _cheeks(g, yaw, d, col, sd, pts):
    for q in (-1, 1):
        if abs(yaw) > 45 and q == d: continue
        g.part(smooth([(q * x, y) for x, y in pts], k=.2), col, sd, amount=7, soft=.8)
def kyrbasia(color="#a8563a", band=None):
    """the Persian soft cap: a peak that flops forward, cheek flaps and a neck flap"""
    def f(g, yaw=0, back=False):
        d = 1 if yaw >= 0 else -1; sd = shade_of(color, .7)
        if back: g.part(smooth([(-112, -50), (112, -50), (106, 92), (0, 118), (-106, 92)], k=.16), C(color), sd, amount=16, soft=.8)
        else: _cheeks(g, yaw, d, C(color), sd, [(86, -46), (118, -32), (126, 40), (106, 96), (86, 62), (94, 0)])
        g.part(_peaked(d), C(color), sd, amount=18, soft=.8, after=(lambda c: c.drawPath(smooth([(-114, -62), (0, -49), (114, -62)], False), strokep(C(band), 15))) if band else None)
    return f
def phrygian_helmet(color="#c9a24a"):
    """a Hellenistic bronze helmet with a forward-curling top, a brow rim and pointed cheek pieces"""
    def f(g, yaw=0, back=False):
        d = 1 if yaw >= 0 else -1; sd = shade_of(color, .66)
        if not back: _cheeks(g, yaw, d, C(color), sd, [(92, -40), (116, -28), (110, 40), (86, 80), (74, 30), (86, -10)])
        g.part(_peaked(d, 1.08), C(color), sd, amount=18, soft=.8, hi=C("#ffffff", 100), after=lambda c: c.drawPath(smooth([(-114, -64), (0, -51), (114, -64)], False), strokep(shade_of(color, .5), 9)))
        if back: g.part(oval(0, -32, 128, 20), C(color), sd, amount=6, soft=.8)
    return f
def _bowl(d, yaw, back):
    """a plain helmet bowl that ends at the brow, with a neck guard at the back only: seen as a flare low down from behind, as a small lip behind the head in a turned view. No brim at the front or sides."""
    p = inter(oval(0, 0, 110, 108), smooth([(-130, -150), (130, -150), (130, -52), (0, -38), (-130, -52)], k=.1))
    if back: return union(inter(oval(0, 0, 110, 108), rect(-140, -150, 140, -18)), poly([(-98, -36), (98, -36), (112, -12), (-112, -12)]))
    if abs(yaw) > 24: return union(p, poly([(-d * 96, -66), (-d * 128, -34), (-d * 98, -30)]))
    return p
def montefortino(color="#c9a24a", plume="#3a2c30"):
    """the late-Republic legionary's bronze helmet: a plain dome, a top knob with a horsehair tail, cheek pieces, a neck guard"""
    def f(g, yaw=0, back=False):
        d = 1 if yaw >= 0 else -1; sd = shade_of(color, .66)
        g.part(smooth([(-6, -112), (-d * 10, -152), (-d * 46, -178), (-d * 78, -150), (-d * 72, -118), (-d * 52, -140), (-d * 26, -128), (6, -108)], k=.2), C(plume), shade_of(plume, .7), amount=6, soft=.8)
        if not back: _cheeks(g, yaw, d, C(color), sd, [(96, -44), (114, -34), (112, 30), (94, 66), (84, 30), (92, -10)])
        dome = _bowl(d, yaw, back)
        g.part(dome, C(color), sd, amount=18, soft=.8, hi=C("#ffffff", 100), after=lambda c: c.drawPath(smooth([(-112, -58), (0, -46), (112, -58)], False), strokep(shade_of(color, .5), 7))); g.part(oval(0, -113, 13, 12), C(color), sd, amount=4, soft=.8)
    return f
def crest_helmet(color="#c9a24a", plume="#c8323c", crest="fore"):
    """a Roman officer's helmet with a horsehair crest: "fore" runs front to back (narrow from the front, a long fan in profile), "cross" runs ear to ear"""
    def f(g, yaw=0, back=False):
        d = 1 if yaw >= 0 else -1; sd = shade_of(color, .66); t = math.radians(abs(yaw))
        fan = [(-132, -74), (-142, -150), (-78, -220), (0, -242), (78, -220), (142, -150), (132, -74), (96, -106), (0, -128), (-96, -106)]
        k = (1 if crest == "cross" else .22) if back else (max(.24, math.cos(t)) if crest == "cross" else max(.22, math.sin(t)))
        pts = [(x * k, y) for x, y in fan]
        if crest == "fore" and not back and k > .4: pts = [(x - d * 26 * k, y + (30 if x * d < -50 else 0)) for x, y in pts]     # it sweeps down the back of the helmet
        def lines(c):
            for a in range(-3, 4): ink_line(c, [(a * 30 * k, -124 - (3 - abs(a)) * 2), (a * 44 * k, -212 + abs(a) * 14)], 5, shade_of(plume, .55))
        g.part(smooth(pts, k=.16), C(plume), shade_of(plume, .7), amount=12, soft=.8, after=lines)
        if not back: _cheeks(g, yaw, d, C(color), sd, [(96, -44), (114, -34), (112, 30), (94, 66), (84, 30), (92, -10)])
        g.part(_bowl(d, yaw, back), C(color), sd, amount=18, soft=.8, hi=C("#ffffff", 100), after=lambda c: c.drawPath(smooth([(-112, -58), (0, -46), (112, -58)], False), strokep(shade_of(color, .5), 7)))
    return f

# ---- cloth pieces (functions(c, info), drawn clipped inside the body). info["back"] is True when the figure is seen from behind.
def wrap(color="#e8e0cf", trim=None, side=1, curved=False, y_hip=318, stripe=None):
    """a himation (curved=False) or a toga (curved=True, stripe = the coloured border): one big cloth hung from a shoulder, crossing the body to the other hip"""
    def f(c, i):
        s = side * (-1 if i["back"] else 1); L = i["L"]; be = i["be"]; sd = shade_of(color, .68)
        top = [(s * 26, 40), (s * 12, 150), (-s * 34, 262), (-s * (be + 44), y_hip - 22)] if curved else [(s * 22, 40), (-s * 12, 132), (-s * 70, 232), (-s * (be + 44), y_hip)]
        edge = smooth(top, False, k=.2); area = skia.Path(edge); area.lineTo(-s * 280, L + 80); area.lineTo(s * 280, L + 80); area.lineTo(s * 280, 20); area.close()
        c.drawPath(moved(area, -s * 3, 15), fillp(SD, .8)); c.drawPath(area, fillp(C(color))); c.save(); c.clipPath(area, doAntiAlias=True)
        ox, oy = s * 66, 92
        for (k, y, w) in ((1.0, 392, 30), (.52, 476, 34), (.04, 548, 30)):                                    # folds fall from the shoulder: crisp shapes, each with one root line
            ex, ey = -s * be * k, y; sag = 44 if curved else 16; mx, my = (ox + ex) / 2 - s * sag * .4, (oy + ey) / 2 + sag
            c.drawPath(smooth([(ox, oy), (mx, my), (ex, ey), (ex + s * 8, ey + w), (mx + s * 10, my + w * 1.1)], k=.2), fillp(sd, .8)); ink_line(c, [(ex, ey + w * .5), (mx + s * 4, my + w * .6), ((ox + mx) / 2, (oy + my) / 2 + w * .3)], 6)
        end = poly([(s * 44, 40), (s * 280, 40), (s * 280, 404), (s * be * .84, 432), (s * be * .64, 396), (s * be * .46, 428), (s * 50, 384)])                     # the end thrown back over the shoulder
        c.drawPath(moved(end, -s * 10, 12), fillp(SD, .8)); c.drawPath(end, fillp(lite(color, .1) if False else C(color))); c.drawPath(inter(end, moved(end, s * 30, -20)), fillp(sd, .8))
        ink_line(c, [(s * 46, 70), (s * 48, 240), (s * 50, 384), (s * be * .46, 428), (s * be * .64, 396), (s * be * .84, 432)], 6.5)
        if stripe: c.drawPath(moved(edge, s * 2, 15), strokep(C(stripe), 17))
        elif trim: c.drawPath(moved(edge, s * 3, 22), strokep(C(trim), 9))
        c.restore(); ink_line(c, top, INN + 2.5)
    return f
def lite(hexs, k=.25):
    h = hexs.lstrip("#"); return skia.Color(*[int(int(h[i:i + 2], 16) * (1 - k) + 255 * k) for i in (0, 2, 4)])
def chlamys(color="#6a3a92", trim="#e9c65a", side=1, brooch="#e9c65a"):
    """the front of a cloak pinned on one shoulder: it covers the other shoulder and falls away on a diagonal. Pair it with cape() behind the body."""
    def f(c, i):
        if i["back"]: return
        s = side; be = i["be"]; edge = [(s * 80, 66), (s * 30, 150), (-s * 40, 300), (-s * (be + 40), 474)]
        e = smooth(edge, False, k=.2); area = skia.Path(e); area.lineTo(-s * 280, 474); area.lineTo(-s * 280, 20); area.lineTo(s * 92, 20); area.close()
        c.drawPath(moved(area, s * 4, 15), fillp(SD, .8)); c.drawPath(area, fillp(C(color))); c.save(); c.clipPath(area, doAntiAlias=True); ox, oy = s * 60, 100
        for (k, y, w) in ((.3, 236, 30), (.86, 330, 36)):
            ex, ey = -s * be * k - s * 20, y; mx, my = (ox + ex) / 2, (oy + ey) / 2 + 24
            c.drawPath(smooth([(ox, oy), (mx, my), (ex, ey), (ex - s * 4, ey + w), (mx + s * 8, my + w)], k=.2), fillp(shade_of(color, .64), .8))
        if trim: c.drawPath(moved(e, -s * 8, -7), strokep(C(trim), 11))
        c.restore(); ink_line(c, edge, INN + 2.5)
        if brooch: c.drawCircle(s * 62, 104, 17, strokep(INK, INN + 3)); c.drawCircle(s * 62, 104, 17, fillp(C(brooch))); c.drawCircle(s * 62, 104, 8, fillp(shade_of(brooch, .6))); c.drawCircle(s * 57, 99, 4, fillp(C("#ffffff", 200)))
    return f
def cape(color="#6a3a92", trim=None, length=556, spread=44, wind=0, lining=None):
    """a cloak hanging behind the figure: person(behind=cape(...)) from the front, person(over=lambda c: cape(...)(c, True)) from behind"""
    def f(c, back=False):
        w = 132 + spread; pts = [(-66, 64), (66, 64), (w * .84 + wind * .3, 250), (w + wind, length - 44), (w * .82 + wind, length - 2), (w * .34 + wind * .7, length - 20), (wind * .5, length + 2), (-w * .36 + wind * .3, length - 18), (-w * .82, length - 2), (-w, length - 44), (-w * .84, 250)]
        p = smooth(pts, k=.14); g = Group(); base = color if back else (lining or color)
        def det(c):
            for k, h in (((-.62, 300), (-.12, 390), (.42, 330), (.8, 260)) if back else ((-.88, 280), (.88, 300))):
                x = w * k + wind * .6; c.drawPath(smooth([(x - 5, length + 10), (x - 8 * k, length - h * .5), (x - 22 * k, length - h), (x + 14 - 10 * k, length - h * .45), (x + 34, length + 10)], k=.12), fillp(SD, .8)); ink_line(c, [(x - 2, length), (x - 6 * k, length - h * .35), (x - 14 * k, length - h * .6)], 6.5)
            if trim: c.drawPath(moved(smooth(pts[3:10], False, k=.14), 0, -17), strokep(C(trim), 11))
        g.part(p, C(base) if back else shade_of(base, .8), shade_of(base, .56), amount=46, soft=.9, grad=skia.Color(30, 16, 40, 70), after=det); g.draw(c)
    return f
def pleats(n=5, y0=300):
    """the long folds of a chiton or a robe: narrow crisp wedges from the girdle to the hem"""
    def f(c, i):
        L, he, b = i["L"], i["he"], i["b"]
        for k in range(n):
            t = (k + .5) / n * 2 - 1; x = he * t * .86 + b(L); w = 13 + 6 * math.cos(k * 2.1); y = y0 + 30 * abs(math.sin(k * 1.7))
            c.drawPath(poly([(x * .8 + b(y0) * .2, y), (x + w, L + 16), (x - w * .7, L + 16)]), fillp(SD, .8)); ink_line(c, [(x * .8 + b(y0) * .2, y + 40), (x * .9 + b(L) * .1, (y + L) / 2 + 30)], 5)
    return f
def overfold(color, y=292, trim=None, pins="#e9c65a"):
    """the folded-over top of a peplos, with its loose lower edge and shoulder pins"""
    def f(c, i):
        b = i["b"]; be = i["be"]; pts = [(-be - 44, y - 26), (-be * .6 + b(y), y + 8), (-be * .2 + b(y), y - 8), (be * .25 + b(y), y + 10), (be * .66 + b(y), y - 6), (be + 44, y - 20)]
        edge = smooth(pts, False, k=.2); area = skia.Path(edge); area.lineTo(280, 20); area.lineTo(-280, 20); area.close()
        c.drawPath(moved(area, 0, 17), fillp(SD, .8)); c.drawPath(area, fillp(C(color))); c.save(); c.clipPath(area, doAntiAlias=True)
        if trim: c.drawPath(moved(edge, 0, -13), strokep(C(trim), 9))
        for x in (-be * .45, be * .1, be * .52): c.drawPath(poly([(x + b(y) - 4, y - 150), (x + 13 + b(y), y + 16), (x - 9 + b(y), y + 16)]), fillp(SD, .8))
        c.restore(); ink_line(c, pts, INN + 2.5)
        if pins and not i["back"]:
            for q in (-1, 1): c.drawCircle(q * 52, 92, 9, strokep(INK, INN)); c.drawCircle(q * 52, 92, 9, fillp(C(pins)))
    return f
def cuirass(color="#c9a24a", y=338):
    """a muscle cuirass: metal to the waist with a curved lower edge, chest and belly drawn with a few lines, one shadow band, one hard streak of light (86)"""
    def f(c, i):
        b = i["b"]; x = i["cx"] * (0 if i["back"] else 1); bx = b(y); be = i["be"]; q = 1 if _lit_left() else -1; dk = shade_of(color, .45)
        pts = [(-be - 44, y - 34), (bx - 70, y - 6), (bx, y + 16), (bx + 70, y - 6), (be + 44, y - 34)]
        area = smooth(pts, False, k=.2); area.lineTo(280, 20); area.lineTo(-280, 20); area.close()
        c.drawPath(moved(area, 0, 15), fillp(SD, .8)); c.drawPath(area, fillp(C(color))); c.save(); c.clipPath(area, doAntiAlias=True)
        c.drawPath(smooth([(x + q * 46, 20), (x + q * 62, 190), (x + q * 40, y + 40), (q * 300, y + 40), (q * 300, 20)], k=.14), fillp(shade_of(color, .64), .8))
        c.drawPath(poly([(x - q * 78, 126), (x - q * 60, 122), (x - q * 70, y - 44), (x - q * 84, y - 40)]), fillp(C("#ffffff", 120)))
        if i["back"]: ink_line(c, [(0, 120), (2, y - 30)], INN + 1, dk)
        else:
            for s in (-1, 1): ink_line(c, [(x + s * 76, 172), (x + s * 40, 198), (x + s * 5, 180)], INN + 2, dk); ink_line(c, [(x + s * 44, 246), (x + s * 24, 254), (x + s * 6, 248)], INN, dk); ink_line(c, [(x + s * 40, 290), (x + s * 22, 297), (x + s * 6, 292)], INN, dk)
            ink_line(c, [(x, 190), (x + 1, y - 4)], INN + .5, dk)
        c.restore(); ink_line(c, pts, INN + 2.5)
    return f
def pteruges(color="#e8dcc0", tip="#b8323c", y0=330, rows=2, h=58):
    """the skirt of leather strips under a cuirass"""
    def f(c, i):
        b = i["b"]
        for r in range(rows - 1, -1, -1):
            yy = y0 + r * (h - 14)
            for k in range(-8, 9):
                x = k * 27 + (13 if r else 0) + b(yy); p = rect(x - 12, yy - 24, x + 12, yy + h, 9)
                c.drawPath(p, fillp(C(color) if r == 0 else shade_of(color, .8))); c.drawRect(skia.Rect.MakeLTRB(x - 12, yy + h - 15, x + 12, yy + h - 6), fillp(C(tip))); c.drawPath(p, strokep(shade_of(color, .42), INN * .8))
    return f
def mail(color="#a3abb5", y=418, straps="#8c6a4a"):
    """a mail shirt: rows of small rings, a dagged lower edge, leather shoulder doubling. The legionary's armour before the plate kind."""
    def f(c, i):
        be = i["be"]; n = 8; pts = [(-be - 50 + k * (2 * be + 100) / (n * 2), y + (12 if k % 2 else -8)) for k in range(n * 2 + 1)]; q = 1 if _lit_left() else -1
        area = poly(pts + [(280, 20), (-280, 20)]); c.drawPath(moved(area, 0, 13), fillp(SD, .8)); c.drawPath(area, fillp(C(color))); c.save(); c.clipPath(area, doAntiAlias=True)
        c.drawPath(smooth([(q * 40, 20), (q * 62, 200), (q * 46, y + 40), (q * 300, y + 40), (q * 300, 20)], k=.14), fillp(shade_of(color, .66), .8))
        ln = strokep(shade_of(color, .5), 3.6); row = 0; yy = 100
        while yy < y + 14:
            xx = -be - 46 + (12 if row % 2 else 0)
            while xx < be + 46: c.drawArc(skia.Rect.MakeLTRB(xx, yy, xx + 22, yy + 18), 20, 140, False, ln); xx += 24
            yy += 16; row += 1
        c.restore(); ink_line(c, pts, INN + 1.5)
        if straps and not i["back"]:
            for s in (-1, 1): p = poly([(s * 30, 50), (s * 78, 50), (s * 70, 190), (s * 36, 198)]); c.drawPath(p, fillp(C(straps))); c.drawPath(p, strokep(INK, INN)); c.drawCircle(s * 52, 176, 7, fillp(C("#e9c65a")))
    return f
def torc(color="#e9c65a"):
    """a Gaulish neck ring, open at the front with two knobs"""
    def f(c, i):
        if i["back"]: return
        x = i["cx"] * .5
        for s in (-1, 1): p = smooth([(x + s * 58, 78), (x + s * 50, 116), (x + s * 13, 134)], False); c.drawPath(p, strokep(INK, 21)); c.drawPath(p, strokep(C(color), 12))
        for s in (-1, 1): c.drawCircle(x + s * 13, 134, 12, strokep(INK, INN + 2)); c.drawCircle(x + s * 13, 134, 12, fillp(C(color))); c.drawCircle(x + s * 13 - 3, 130, 3.4, fillp(C("#ffffff", 200)))
    return f
def baldric(color="#6b4a3a", side=1, w=22):
    """a sword strap from one shoulder to the other hip"""
    def f(c, i):
        s = side * (-1 if i["back"] else 1); p = smooth([(s * 74, 54), (s * 10, 190), (-s * (i["be"] + 30), 392)], False); c.drawPath(moved(p, 0, 9), strokep(SD, w)); c.drawPath(p, strokep(INK, w + INN * 2)); c.drawPath(p, strokep(C(color), w))
    return f
def pelt(color="#8a6a48", spot="#5c4332", y=236):
    """a ragged animal skin over the shoulders"""
    def f(c, i):
        be = i["be"]; n = 6; pts = [(-be - 50 + k * (2 * be + 100) / (n * 2), y + (34 if k % 2 else -14) + 10 * math.sin(k * 2.3)) for k in range(n * 2 + 1)]
        area = poly(pts + [(280, 20), (-280, 20)]); c.drawPath(moved(area, 0, 15), fillp(SD, .8)); c.drawPath(area, fillp(C(color))); c.save(); c.clipPath(area, doAntiAlias=True)
        for (sx_, sy_, r_) in ((-60, 150, 15), (40, 190, 18), (84, 120, 12), (-20, 110, 11), (-100, 210, 13)): c.drawPath(oval(sx_, sy_, r_, r_ * .7, 20), fillp(C(spot)))
        c.restore(); ink_line(c, pts, INN + 2)
    return f
def zigzag(color="#e9c65a", y=500, amp=14, w=8, n=9):
    """a zigzag band round the body (Persian dress); it sags in the middle to show the body is round (59)"""
    def f(c, i):
        he = max(i["he"], i["be"]) + 36; b = i["b"]
        c.drawPath(poly([(-he + k * he / n + b(y), y + (amp if k % 2 else -amp) + 18 * (1 - (k / n - 1) ** 2)) for k in range(n * 2 + 1)], False), strokep(C(color), w))
    return f
def clavi(color="#8a2f46", w=11, dx=36):
    """the two vertical stripes of a Roman tunic"""
    def f(c, i):
        for s in (-1, 1): x = i["cx"] + s * dx; c.drawLine(x, 40, x + i["b"](i["L"]) + s * 8, i["L"] + 20, strokep(C(color), w, cap="butt"))
    return f
def girdle(color="#e9c65a", y=330, w=13, knot=True):
    """a cord tied round the waist with two hanging ends"""
    def f(c, i):
        p = smooth([(-220, y - 12), (i["b"](y), y + 8), (220, y - 12)], False); c.drawPath(p, strokep(INK, w + INN * 2)); c.drawPath(p, strokep(C(color), w))
        if knot and not i["back"]:
            x = i["cx"] * .6 + i["b"](y)
            for dx in (-9, 9): t = tube([(x, y + 8), (x + dx, y + 50), (x + dx * 1.6, y + 92)], 9); c.drawPath(t, strokep(INK, INN * 2)); c.drawPath(t, fillp(C(color)))
            c.drawCircle(x, y + 8, 10, strokep(INK, INN + 2)); c.drawCircle(x, y + 8, 10, fillp(C(color)))
    return f
def leg_checks(color="#e9c65a", w=4.5):
    """a plaid on trouser legs (Gauls). Use as body leg_fx."""
    def f(c, x, y0, y1):
        for k in (-13, 12): c.drawLine(x + k, y0, x + k, y1, strokep(C(color), w))
        yy = y0 + 20
        while yy < y1: c.drawLine(x - 44, yy, x + 44, yy, strokep(C(color), w)); yy += 32
    return f
def leg_zigzag(color="#e9c65a", w=5):
    """zigzag bands on trouser legs (Persian trousers)"""
    def f(c, x, y0, y1):
        yy = y0 + 24
        while yy < y1 - 6: c.drawPath(poly([(x - 44 + k * 14.6, yy + (9 if k % 2 else -9)) for k in range(7)], False), strokep(C(color), w)); yy += 38
    return f
