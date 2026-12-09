"""Miyamoto Musashi: the cast, the props, the big-pose drawings and the places.
Japan, about 1597-1645 (late Sengoku into early Edo): Harima village, the Yoshioka dojo in Kyoto, the hanging pine at Ichijoji, Ganryujima in the
Kanmon strait (1612), the Reigando cave near Kumamoto. Nothing modern except deliberate overlays.

The story's colours: each place its own (village: dry straw and cedar under a warm sky; dojo: honey wood and paper light; the pine: indigo dawn
going rose; the island: sea cyan and pale sand; the duel's strike: red; the cave: black rock and one amber lamp). Musashi always wears the same dark
indigo-charcoal kimono and slate hakama; Kojiro the crimson haori so the two read apart at phone size.

The look (REFERENCE_MOTION_RULES.md, 2026-12-05) is applied by importing this file, in place, on the house character (no new rig):
  - hard cel shading: every Group part's shadow edge is crisp (no blur), no soft gradient down the body; a larger one-side shadow shape on the body
    (about a quarter of the figure), a shadow under the chin and under every fold;
  - bolder, blacker outlines on characters;
  - glove hands with FOUR digits (three fingers and a thumb), about 30 % of the head height, as separate drawings: open, fist, grip, point (plus the old
    cup / pinch / flat / thumb kinds, redrawn to three fingers);
  - kimono sleeves are wide and drawn as cloth (no stick arms).
How to use (see musashi_demo.py):
    P = village(c)                                  # a place draws itself, sets the light, returns anchors and P["front"]
    actor(c, "musashi", 540, 600, 1.4, view="34", face=1, pose="two_up", expr="angry", hold=bokken_hold())
    P["front"](c); finish(c); caption(c, [...])
Big changes are their own drawings: strike_musashi(), kojiro_hit(), kojiro_miss(), seijuro_down(), musashi_boat(), old_musashi_writing()."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import doodle
from doodle import *
from places import *
import mithridates as M
from mithridates import actor, EXPR, S, front_only
import gags                                                             # reaction eyes and mouths (hooks draw_face; registers into M.EXPR)

# ============================================================ the look upgrades, applied in place
INKB = skia.Color(30, 22, 27)                                           # character line: near black (the reference's outlines read black at phone size)
_PART0 = doodle.Group.part
def _hard_part(self, path, fill, shade=None, amount=24, soft=1.6, grad=None, after=None, line=True, hi=None):
    """hard cel shading: the shadow shape keeps a crisp edge and there is no airbrushed gradient on a character"""
    return _PART0(self, path, fill, shade, amount, 0.0, None, after, line, hi)
doodle.Group.part = _hard_part
doodle.Group.__init__.__defaults__ = (INKB, 10.5, 5.4)                  # bolder contour (was 8.5 / 5.0)

def hand_parts4(kind):
    """Glove hands with four digits (three fingers and a thumb), wrist at (0, 0), fingers toward -y, about 66 wide and 80 long (at the arm's hand_scale .86
    that is ~ 30 % of the 200 px head). Returns (base, front parts, inner lines) like doodle.hand_parts: the base goes under a held prop, the front parts over it."""
    cap = capsule
    palm = rect(-31, -50, 31, 4, 22)
    # inner lines (2026-12-05 hands fix): SHORT lines that start at the contour between two fingers and stop inside the glove, drawn thin and tapered by
    # _hand_lines; they never run the whole length of a finger and never cut a finger off. Front parts are unioned before drawing (one contour).
    if kind == "open":                                                   # three fat fingers held together, parted by short lines; the thumb stands off
        base = union(palm, cap(-19, -46, -21, -76, 21), cap(0, -48, 0, -84, 21.5), cap(19, -46, 20, -74, 21), cap(24, -12, 46, -36, 19))
        return base, [], [((-9.5, -74), (-9.5, -56)), ((9.5, -74), (9.5, -56))]
    if kind == "fist":                                                   # three knuckles in a row on top, the thumb across the front
        base = union(rect(-33, -54, 33, 4, 24), oval(-20, -52, 14, 13), oval(0, -55, 14, 13), oval(20, -52, 14, 13))
        return union(base, cap(25, -22, -2, -32, 18)), [], [((-10, -64), (-10, -53)), ((10, -64), (10, -53)), ((-8, -43), (8, -42), (26, -33))]   # the thumb: one curved line, not a closed pill
    if kind == "point":                                                  # the first finger out, two folded, thumb along them
        base = union(rect(-31, -50, 31, 4, 22), oval(2, -50, 14, 13), oval(20, -48, 14, 13), cap(-18, -44, -20, -96, 20))
        return union(base, cap(24, -16, 4, -30, 17)), [], [((11, -60), (11, -50)), ((-8, -56), (-7, -46)), ((-2, -39), (12, -36), (27, -27))]
    if kind == "grip":                                                   # palm and thumb behind the shaft; three curled fingers wrap over it: rounded rolls, each a
        # little over the next, knuckle out at the left, fingertip tucked in at the right; ONE thin crease between two fingers (2026-12-05: the block read as an "E")
        f_ = [cap(-37, -50, -4, -43, 19), cap(-38, -34, -3, -27, 19), cap(-36, -18, -5, -12, 19)]
        return (union(rect(-24, -58, 32, 4, 20), cap(24, -50, 28, -24, 17)), [union(*f_)],
                [((-3, -36), (-12, -38.5), (-24, -41.5)), ((-3, -20), (-12, -22.5), (-24, -25.5))])     # creases from the tucked fingertips, the knuckle side a soft wave
    if kind == "thumb":
        side = [oval(24, -42 + i * 16, 12, 9) for i in range(3)]; return union(rect(-30, -50, 30, 4, 22), *side, cap(-17, -38, -21, -92, 20)), [], [((36, -34 + i * 16), (25, -34 + i * 16)) for i in range(2)]
    if kind == "flat":
        return union(smooth([(-19, 2), (-21, -40), (-15, -84), (-2, -98), (11, -88), (17, -44), (19, 2)], k=.2), cap(15, -20, 30, -52, 16)), [], [((2, -94), (2, -74)), ((14, -12), (17, -30), (26, -48))]
    if kind == "cup":
        return smooth([(-25, 4), (-30, -40), (-23, -80), (-2, -92), (18, -80), (24, -42), (25, 4)], k=.2), [cap(21, -24, 37, -62, 18)], [((-3, -88), (-2, -70))]
    if kind == "pinch":
        return union(rect(-31, -46, 29, 4, 21), oval(16, -46, 14, 12), cap(-15, -42, -4, -80, 18)), [cap(23, -26, 8, -72, 16)], [((5, -56), (5, -46)), ((-5, -46), (-4, -60))]   # the thumb stays a front part: a knife passes under it
    if kind == "brush":                                                  # holding a writing brush upright: two fingers curled round it, the first finger on top
        f_ = [cap(-33, -50, -4, -44, 18), cap(-32, -34, -3, -28, 18)]
        return (union(rect(-28, -52, 30, 4, 20), cap(24, -46, 28, -20, 16)), [union(*f_), cap(-4, -62, -26, -66, 15)],
                [((-3, -37), (-12, -39.5), (-22, -42)), ((-30, -59), (-21, -56))])
    return oval(0, -32, 32, 32), [], []
doodle.hand_parts = hand_parts4

# ============================================================ HAND_STYLE (user, 2026-12-05: "the problem is still in the arms, only where his fingers are").
#   "current": the four-digit glove with short finger lines (above).
#   "A" pointy gloves: every finger a soft cone that tapers to a point and bends on a smooth curve; the whole hand ONE outline, no line between
#       fingers or at a knuckle; a white glove cuff at the wrist, no seam between cuff and hand.
#   "B" round hands: a ball, no fingers; a held prop sinks into the ball (a lens of the ball's lower half drawn over it) with a contact shadow.
# Set before import with the env var HAND_STYLE, or set musashi.HAND_STYLE at run time (the shape functions read it on every call).
HAND_STYLE = os.environ.get("HAND_STYLE", "current")
def cone(x0, y0, x1, y1, r0, bend=0.0, n=22, pw=.5):
    """a finger: a soft cone from its root (x0, y0), radius r0, to a sharp tip (x1, y1), along a curve bowed sideways by `bend` (+ = to the left of
    the root->tip direction); the root end round so it melts into the palm"""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    cx, cy = (x0 + x1) / 2 + nx * bend * 2, (y0 + y1) / 2 + ny * bend * 2
    Lf, Rt = [], []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        px, py = u * u * x0 + 2 * u * t * cx + t * t * x1, u * u * y0 + 2 * u * t * cy + t * t * y1
        tx, ty = 2 * u * (cx - x0) + 2 * t * (x1 - cx), 2 * u * (cy - y0) + 2 * t * (y1 - cy); tl = math.hypot(tx, ty) or 1
        r = r0 * (u ** pw) * (1 - .25 * t * t) if i < n else 0
        Lf.append((px - ty / tl * r, py + tx / tl * r)); Rt.append((px + ty / tl * r, py - tx / tl * r))
    p = poly(Lf + Rt[::-1][1:]); return union(p, oval(x0, y0, r0, r0))
def _parts_A(kind):
    palm = rect(-29, -52, 29, 4, 22)
    knuck = union(rect(-31, -50, 31, 4, 24), oval(-19, -50, 14, 12), oval(0, -53, 14, 12), oval(19, -50, 14, 12))   # a fist: soft bumps in the contour only
    if kind == "open":
        return union(palm, cone(-18, -42, -26, -86, 14.5, 2), cone(0, -46, -1, -94, 15, 1), cone(18, -42, 24, -84, 14.5, -2), cone(22, -12, 52, -42, 13, -3)), [], []
    if kind == "fist":
        return union(knuck, cone(26, -20, 46, -48, 12.5, -2)), [], []
    if kind == "point":
        return union(rect(-30, -48, 30, 4, 22), oval(4, -48, 14, 12), oval(20, -46, 13, 11), cone(-16, -42, -20, -108, 14, 1), cone(24, -14, 42, -46, 12, -2)), [], []
    if kind == "grip":                                                   # palm and thumb behind the shaft; the three fingers curl over it, tips tucked at the right
        f_ = [cone(-34, -52, -6, -40, 14, 7, pw=.35), cone(-35, -35, -5, -23, 14, 7, pw=.35), cone(-33, -18, -7, -6, 13, 6, pw=.35)]
        return union(rect(-24, -58, 32, 4, 20), cone(22, -40, 16, -78, 12.5, 2)), [union(*f_)], []
    if kind == "thumb":
        return union(knuck, cone(-16, -40, -20, -104, 14.5, 1)), [], []
    if kind == "flat":
        return union(palm, cone(-14, -44, -18, -100, 11.5, 1), cone(0, -46, 0, -108, 12, 0), cone(14, -44, 18, -98, 11.5, -1), cone(22, -12, 44, -50, 11, -4)), [], []
    if kind == "cup":
        return union(rect(-27, -54, 27, 4, 22), oval(-12, -54, 15, 12), oval(10, -55, 15, 12)), [cone(22, -18, 34, -62, 12.5, -3)], []   # fingers curled under what it holds
    if kind == "pinch":
        return union(rect(-30, -46, 28, 4, 21), oval(14, -44, 13, 11), cone(-14, -40, 0, -86, 12, -5)), [cone(24, -22, 6, -78, 12, 5)], []
    if kind == "brush":
        f_ = [cone(-33, -50, -3, -42, 13, 6), cone(-32, -34, -2, -26, 13, 6)]
        return union(rect(-28, -52, 30, 4, 20), cone(22, -36, 10, -74, 11, 4)), [union(*f_), cone(-4, -60, -40, -70, 11, -3)], []
    return union(palm, cone(0, -46, 0, -100, 13)), [], []
BALL = (0, -34, 32)                                                      # style B: the ball's centre and radius (hand-local)
def _parts_B(kind):
    bx, by, br = BALL; ball = oval(bx, by, br, br)
    if kind in ("grip", "brush", "cup", "pinch"):                        # a prop sinks into the ball: the ball's lower lens goes back over it
        return ball, [inter(oval(bx, by, br, br), oval(bx + 4, by + 30, br + 4, br + 4))], []
    return ball, [], []
HOLD_STYLE = {"A": {"grip": (-20, -30), "brush": (-18, -38)}, "B": {"grip": (-4, -34), "brush": (-4, -36), "cup": (0, -26), "pinch": (0, -34)}}
def hand_parts_any(kind):
    if HAND_STYLE == "A": return _parts_A(kind)
    if HAND_STYLE == "B": return _parts_B(kind)
    return hand_parts4(kind)
doodle.hand_parts = hand_parts_any

# ============================================================ hand and forearm as ONE drawing (user, 2026-12-05: "the hands are not that smooth, there are
# separation marks"). The old glove was its own Group pasted on the sleeve end: its full outline cut across the wrist, a hem line, a cuff band and a dark
# sleeve mouth stacked four lines there, and its shadow was cast in the hand's rotated space (the wrong side). Now, in the arm's own space:
#   1. ONE thick outline round the union of sleeve + glove (+ the fingers that come over a prop);
#   2. the glove fill with its hard cel shadow (same light as the sleeve), short thin finger lines;
#   3. the sleeve fill OVER the wrist: its end (the cuff edge) is the only line between hand and arm;
#   4. the held prop; 5. the fingers that wrap over the prop: thick line only where they lie over the prop, thin where they lie on the palm.
HAND_CTR = []                                                            # (device x, y, radius) of each arm's palm or ball centre
HAND_LOG = []                                                            # (device x, y, kind) of every hand drawn: for checking crops
HAND_OUT = .78                                                           # glove contour weight against the sleeve's
HAND_LINE = .55                                                          # finger lines: x INN, tapered (the reference's are about a third of its contour)
def _hm(x, y, ang, flip, sc):
    m = skia.Matrix(); m.setTranslate(x, y); m.preRotate(ang); m.preScale(-sc if flip else sc, sc); return m
def _tp(p, m): q = skia.Path(p); q.transform(m); return q
def _outline(c, p, out, inn, ink=None):
    """the Group's outer contour (thicker on the shadow side) for one path"""
    ink = INKB if ink is None else ink; w1 = out * 1.12 + inn * .3; c.drawPath(p, strokep(ink, w1))
    for k_ in (.34, .67, 1.0): dx, dy = sh_off(-out * 1.3 * k_); c.drawPath(moved(p, dx, dy), strokep(ink, w1))
def _cel_fill(c, p, fill, shade, amount):
    c.drawPath(p, fillp(fill))
    if shade is not None:
        c.save(); c.clipPath(p, doAntiAlias=True); dx, dy = sh_off(amount); c.drawPath(minus(p, moved(p, dx, dy)), fillp(shade)); c.restore()
def _hand_lines(c, lines, m, sc):
    if HAND_STYLE in ("A", "B"): return                                  # one outline, no inner lines at all
    for ln in lines:
        q = [m.mapXY(*p) for p in ln]; ink_line(c, [(p.x(), p.y()) for p in q], INN * HAND_LINE * 1.5 * sc, INKB)
def _hand_shapes(kind, m, wrist=False):
    base, parts, lines = doodle.hand_parts(kind)
    if wrist: base = union(base, rect(-22, -6, 22, 26, 8))               # the wrist runs on into the sleeve (hidden under it)
    fr = union(*parts) if parts else None
    return _tp(base, m), (_tp(fr, m) if fr is not None else None), lines
def _contact(c, fr, sc):
    """a small soft contact shadow round the part of the hand that lies over a prop (styles A and B)"""
    c.save(); c.clipPath(fr, skia.ClipOp.kDifference, True)
    pt = skia.Paint(AntiAlias=True, Color=skia.Color(40, 24, 34, 110), Style=skia.Paint.kStroke_Style, StrokeWidth=7 * sc)
    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.2 * sc)); c.drawPath(moved(fr, *sh_off(1.5 * sc)), pt); c.restore()
def _hand_front(c, fr, under, sc, tint, out, inn, prop=True):
    """the fingers over a prop: the thick contour only where they stand over something else, a thin line where they lie on the glove or sleeve"""
    if fr is None: return
    if HAND_STYLE == "B":                                                # the ball's lower lens back over the prop: no lens edge without a prop
        if not prop: return
        _contact(c, fr, sc); c.save(); c.clipPath(fr, doAntiAlias=True); _cel_fill(c, under, SKIN, C(tint), 12 * sc); c.restore()
        c.drawPath(fr, strokep(INKB, inn * 1.3)); return
    if HAND_STYLE == "A" and prop: _contact(c, fr, sc)
    c.save(); c.clipPath(under, skia.ClipOp.kDifference, True); _outline(c, fr, out * HAND_OUT, inn); c.restore()
    _cel_fill(c, fr, SKIN, C(tint), 7 * sc); c.drawPath(fr, strokep(INKB, inn * .8))
def draw_hand(c, x, y, ang, kind="open", flip=False, scale=1.0, tint="#cbc7d5", layer="all", out=None, inn=None):
    """a glove on its own (no sleeve): one contour round palm, fingers and thumb, thin short finger lines, the cel shadow cast by the scene light.
    layer: "all", or "back" then "front" with a held prop drawn between the two calls (same API as doodle.draw_hand)"""
    out = Group().out if out is None else out; inn = INN * .9 if inn is None else inn
    m = _hm(x, y, ang, flip, scale); base, fr, lines = _hand_shapes(kind, m)
    if layer != "front":
        _outline(c, union(base, fr) if (fr is not None and layer == "all") else base, out * HAND_OUT, inn)
        _cel_fill(c, base, SKIN, C(tint), 12 * scale); c.drawPath(base, strokep(INKB, inn * .8))
    if layer != "back": _hand_front(c, fr, base, scale, tint, out, inn, prop=(layer == "front")); _hand_lines(c, lines, m, scale)
def _cuff_col(sleeve):
    """the cuff band's colour: the sleeve lifted toward a pale grey-lilac, more on dark cloth (a dark cuff on a dark sleeve vanished)"""
    h = sleeve if isinstance(sleeve, str) else "#%02x%02x%02x" % (skia.ColorGetR(sleeve), skia.ColorGetG(sleeve), skia.ColorGetB(sleeve))
    r, g, b = (int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)); lum = (r * .3 + g * .59 + b * .11) / 255
    return C(hexmix(h, "#cfc6dc", .3 if lum < .3 else .16))
HOLD_AT = {"grip": (-20, -30), "brush": (-18, -38)}                # hand-local point the held prop passes through (the old kit used the wrist)
_DA0 = doodle.draw_arm
def draw_arm(c, pts, sleeve="#5e6f9b", hand="fist", w=54, bell=False, cuff=None, bare=False, flip_hand=False, hand_ang=None, hold=None, hand_scale=.86, tint="#cbc7d5", join=None, reach=.8, join_fx=None, short=False):
    """same arguments as doodle.draw_arm. A sleeved arm and its glove are drawn as one shape (see above); bell and bare arms keep the old drawing
    (their gloves use the new draw_hand)."""
    if bell or bare or not hand: return _DA0(c, pts, sleeve, hand, w, bell, cuff, bare, flip_hand, hand_ang, hold, hand_scale, tint, join, reach, join_fx, short)
    pts = [pts[0]] + [(pts[0][0] + (x - pts[0][0]) * reach, pts[0][1] + (y - pts[0][1]) * reach) for x, y in pts[1:]]
    path = smooth(pts, False); meas = skia.PathMeasure(path, False); L = meas.getLength()
    pos, tan = meas.getPosTan(L); ang = math.degrees(math.atan2(tan.y(), tan.x())) + 90 if hand_ang is None else hand_ang
    tb = skia.Path(); strokep(INK, w, cap="butt").getFillPath(path, tb)
    nx, ny = -tan.y(), tan.x(); ex, ey = pos.x() + tan.x() * 2, pos.y() + tan.y() * 2
    endc = capsule(ex + nx * w * .52, ey + ny * w * .52, ex - nx * w * .52, ey - ny * w * .52, 17)      # the sleeve's end: a touch wider, softly squared
    sl = union(tb, oval(pts[0][0], pts[0][1], w * .5, w * .5), endc if HAND_STYLE != "B" else oval(pos.x(), pos.y(), w * .46, w * .46))   # B: no flared sleeve end (it showed as a bar under the ball)
    hx_, hy_ = pos.x() + tan.x() * 4, pos.y() + tan.y() * 4
    m = _hm(hx_, hy_, ang, flip_hand, hand_scale); base, fr, lines = _hand_shapes(hand, m, wrist=True)
    mp = c.getTotalMatrix().mapXY(hx_, hy_); HAND_LOG.append((mp.x(), mp.y(), hand))
    T_ = c.getTotalMatrix(); q_ = m.mapXY(*BALL[:2]); q1 = m.mapXY(BALL[0] + BALL[2], BALL[1]); a_, b_ = T_.mapXY(q_.x(), q_.y()), T_.mapXY(q1.x(), q1.y())
    HAND_CTR.append((a_.x(), a_.y(), math.hypot(b_.x() - a_.x(), b_.y() - a_.y())))   # the palm / ball centre and the ball's radius on screen
    g0 = Group(); out, inn = g0.out, g0.inn
    _outline(c, sl, out, inn)                                           # 1 one contour round arm and hand: the sleeve at the body's weight, the glove a little
    _outline(c, union(sl, base, fr) if fr is not None else union(sl, base), out * HAND_OUT, inn)     #   lighter (all strokes go down before any fill, so no line crosses the wrist)
    _cel_fill(c, base, SKIN, C(tint), 12 * hand_scale); c.drawPath(base, strokep(INKB, inn * .8))   # 2 the glove
    col = cuff or sleeve
    HA = HOLD_STYLE.get(HAND_STYLE, HOLD_AT)
    gp = m.mapXY(*HA[hand]) if hand in HA else pos            # a grip holds its prop where the curled fingers are, so they really wrap it
    hfront = bool(hold) and (getattr(hold, "front", False) or any(getattr(d_, "front", False) for d_ in (getattr(hold, "__defaults__", None) or ())))
    if hold and not hfront and HAND_STYLE != "B": hold(c, gp.x(), gp.y(), ang)   # 3 the prop: in front of the palm, BEHIND the sleeve (so the cuff edge stays seen)
    _cel_fill(c, sl, C(sleeve), shade_of(sleeve), 15)                                                 # 4 the sleeve over the wrist
    bandc = C(cuff) if cuff else _cuff_col(sleeve)
    if HAND_STYLE in ("A", "B"):                                        # the glove's own cuff: white like the glove, one line only where it meets the sleeve
        raw = _tp(doodle.hand_parts(hand)[0], m)
        mx_ = lambda a, b: (ex + nx * a * hand_scale - tan.x() * b * hand_scale, ey + ny * a * hand_scale - tan.y() * b * hand_scale,
                            ex - nx * a * hand_scale - tan.x() * b * hand_scale, ey - ny * a * hand_scale - tan.y() * b * hand_scale)   # across the ARM's end (a turned fist must not swing it out)
        c.save(); c.clipPath(raw, skia.ClipOp.kDifference, True); c.drawPath(sl, strokep(INKB, inn * 1.25)); c.restore()   # sleeve line: none across the glove
        if HAND_STYLE == "A":                                           # a flared glove cuff, its glove-side edge well inside the palm (no seam there)
            band = capsule(*mx_(min(22, w * .42 / hand_scale), 2), 16 * hand_scale)
            c.save(); c.clipPath(sl, doAntiAlias=True); _cel_fill(c, raw, SKIN, C(tint), 12 * hand_scale); c.restore()   # the palm back over the sleeve's end
            c.drawPath(band, fillp(SKIN))
            c.save(); c.clipPath(raw, skia.ClipOp.kDifference, True); c.drawPath(band, strokep(INKB, inn * 1.1)); c.restore()
        else:                                                           # a small cuff ring, the ball sitting on it
            pa, pb = m.mapXY(-15, 0), m.mapXY(15, 0); band = capsule(pa.x(), pa.y(), pb.x(), pb.y(), 11 * hand_scale); ball = raw   # under the ball, in the ball's own frame
            c.drawPath(band, fillp(SKIN))
            c.drawPath(band, strokep(INKB, inn * 1.1))
            _cel_fill(c, ball, SKIN, C(tint), 12 * hand_scale); c.drawPath(ball, strokep(INKB, inn * 1.3))   # the whole ball over the sleeve's end
            if hold and not hfront: hold(c, gp.x(), gp.y(), ang)        # the prop in front of the ball (its lens goes back over it below)
    def cuff_band():                                                    # the cuff: a lighter band at the sleeve's end (reads on dark sleeves), its edge line
        c.drawPath(endc, fillp(bandc)); dx, dy = sh_off(5); c.save(); c.clipPath(endc, doAntiAlias=True); c.drawPath(minus(endc, moved(endc, dx, dy)), fillp(shade_of(sleeve), )); c.restore()
        c.drawPath(endc, strokep(INKB, inn * .75))
    if HAND_STYLE not in ("A", "B"):
        cuff_band()
        c.drawPath(sl, strokep(INKB, inn * 1.25))                       # the sleeve's own line: over the glove the cuff edge, over a prop the sleeve's contour
    if join is not None:                                                # no line where the arm leaves the body (39)
        seg = skia.Path(); meas.getSegment(0, min(L * .5, 70), seg, True); patch = skia.Path(); strokep(INK, w + OUT * 2 + INN + 3).getFillPath(seg, patch); patch = union(patch, oval(pts[0][0], pts[0][1], w * .5 + OUT + INN, w * .5 + OUT + INN))
        c.save(); c.clipPath(join, doAntiAlias=True); c.clipPath(patch, doAntiAlias=True); c.drawPaint(fillp(C(sleeve)))
        if join_fx: join_fx(c)
        c.restore()
    if hfront: hold(c, gp.x(), gp.y(), ang)                             #   a prop marked front=True (a hilt at the hip) goes over the sleeve
    _hand_front(c, fr, union(sl, base), hand_scale, tint, out, inn, prop=bool(hold))     # 5 the fingers that wrap over it
    _hand_lines(c, lines, m, hand_scale)                                # 6 the short finger lines, last
doodle.draw_arm = draw_arm
doodle.draw_hand = draw_hand
gags.draw_hand = draw_hand

# ============================================================ colours
INDIGO, INDIGO_D = "#3b4157", "#262a3a"                                 # Musashi's kimono: worn indigo-charcoal
SLATE = "#6c6a73"                                                       # his hakama: faded slate
UNDER = "#e9e1cf"                                                       # under-kimono (juban) at the neck
CRIMSON, CRIMSON_D = "#c23b3b", "#8a2328"                               # Kojiro's haori
KOJ_KIMONO, KOJ_HAKAMA = "#efe6d2", "#5a4a7a"                           # his pale kimono and plum hakama
WOOD, WOOD_D, WOOD_L = "#b98a52", "#7c5632", "#d9b27a"                  # oak / cedar
OAR, OAR_D = "#c9a067", "#8c6638"                                       # the oar's pale weathered wood
STEEL, STEEL_D, STEEL_L = "#c9d2dc", "#8b95a3", "#f4f7fa"
BLOOD, BLOOD_D = "#d21f2a", "#8e0f18"
GOLDY = "#e2b84a"

def hexmix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#"); return "#" + "".join("%02x" % int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))
def _sgn(v): return 1 if v >= 0 else -1

# ============================================================ face extra: a scruffy beard drawn inside the head (a hook, like gags.py; doodle.py untouched)
_PREV_FACE = doodle.draw_face
def _face(c, yaw, pitch, eyes, brows, mouth, sweat=False, blush=False, tear=False, stubble=False, marks=(), brow_w=1.0):
    for m in marks:
        if not m.startswith("scruff"): continue
        lt, dk = {"scruff": ("#5a4e54", "#3a3036"), "scruff_grey": ("#d4d0d8", "#9c96a4"), "scruff_salt": ("#7c7884", "#55515e")}[m]
        ya = math.radians(yaw)
        def q(x, y):
            a_ = max(-math.pi / 2, min(math.pi / 2, math.asin(max(-1, min(1, x / R))) + ya)); return (R * math.sin(a_), y + pitch)
        top = [(-104, 36), (-92, 52), (-80, 46), (-68, 62), (-52, 56), (-38, 68), (-22, 62), (-8, 72), (0, 66), (8, 72), (22, 62), (38, 68), (52, 56), (68, 62), (80, 46), (92, 52), (104, 36)]
        bot = [(104, 60), (60, 120), (0, 130), (-60, 120), (-104, 60)]
        beard = poly([q(x, y) for x, y in top + bot])
        mx, my, mk, _ = on_head(0, 30, yaw, pitch); hole = oval(mx, my + 12, 24 * max(mk, .5), 12)
        beard = minus(beard, hole)
        for k in (-1, 1):                                                # a thin moustache over the lip
            x0, y0 = q(k * 6, 18); x1, y1 = q(k * 30, 24); ink_line(c, [(x0, y0), (x1, y1)], 7, C(lt))
        c.drawPath(beard, fillp(C(lt))); dx, dy = sh_off(16); c.drawPath(minus(beard, moved(beard, dx * .9, dy * .5)), fillp(C(dk)))
        for k in range(-3, 4):
            x0, y0 = q(k * 24, 66); ink_line(c, [(x0, y0), (x0 + 3, y0 + 16)], 3.5, C(dk))
        c.drawPath(beard, strokep(INKB, 3.5))
    _PREV_FACE(c, yaw, pitch, eyes, brows, mouth, sweat, blush, tear, stubble, tuple(m for m in marks if not m.startswith("scruff")), brow_w)
doodle.draw_face = _face

# ============================================================ Musashi's own hair style "mane": an unkempt mane swept back off a HIGH hairline (the face stays clear,
# so the hair's thrown shadow does not mask the eyes), ragged spikes round the crown; the back like "wild"
_HP0 = doodle.hair_path
def _hair_path(style, yaw=0, seed=1, back=False):
    if style != "mane": return _HP0(style, yaw, seed, back)
    if back: return _HP0("wild", yaw, seed, True)
    sx = -yaw * .35; sl = lambda pts: [(x + sx * (1 - min(1, abs(x) / 112)), y) for x, y in pts]
    fr = sl([(100, 4), (98, -30), (80, -60), (52, -70), (34, -62), (12, -78), (-10, -66), (-34, -80), (-58, -66), (-82, -58), (-99, -30), (-101, 4)])
    p = poly(doodle._jag(150, 390, 9, 112, 146, -6, seed, 4) + fr)
    return _turn_mane(p, yaw), []
def _turn_mane(p, yaw, style="mane"):
    """doodle._turn_hair without the two curved locks over the face edge: on the jagged mane they read as a crack across the cheek"""
    if abs(yaw) < 18: return p
    R = doodle.R; s = 1 if yaw > 0 else -1; m = R * math.sin(math.radians(max(5, 80 - abs(yaw)))); low = doodle.HAIR_LOW.get(style, 96)
    half = rect(-220, -220, 0, low) if s > 0 else rect(0, -220, 220, low); half = inter(half, oval(-s * 30, low - 170, 190, 170)); big = oval(0, -5, 115, 111)
    if style == "bald_sides": half = inter(half, rect(-220, -34, 220, low))
    backm = minus(inter(big, half), oval(s * R * .6, 0, R * .6 + m, 132))
    if abs(yaw) > 45: p = minus(p, rect(34, -44, 240, 240) if s > 0 else rect(-240, -44, -34, 240))
    elif abs(yaw) > 24: p = minus(p, rect(70, -40, 240, 240) if s > 0 else rect(-240, -40, -70, 240))
    return union(p, backm)
_TH0 = doodle._turn_hair
def _turn_hair_ms(p, yaw, style):
    """this story: the samurai's shaved-pate side hair also drops the face-edge locks (they read as a dark blot on the cheek)"""
    if p is not None and style == "bald_sides": return _turn_mane(p, yaw, style)
    return _TH0(p, yaw, style)
doodle._turn_hair = _turn_hair_ms
doodle.hair_path = _hair_path

# ============================================================ hair pieces worn as head parts (they share the head's contour)
def topknot(col="black", kind="chonmage", yaw_off=0):
    """kind "chonmage": the samurai's folded queue lying forward on a shaved pate (worn with hair="bald_sides");
    "high": a young man's high tied tail (Kojiro), the bound root on the crown and a long brush falling behind"""
    lt, dk = HAIRCOL[col]
    def f(g, yaw=0, back=False):
        sy = math.sin(math.radians(yaw)); cy_ = math.cos(math.radians(yaw))
        if kind == "chonmage":
            if back: p = union(rect(-13, -132, 13, -88, 9), oval(0, -96, 20, 10))
            else:
                L_ = 16 + 58 * abs(sy); x0 = -sy * 34; x1 = x0 + _sgn(yaw) * L_ if abs(sy) > .2 else x0
                p = union(capsule(x0, -112, x1, -118 if abs(sy) > .2 else -132, 26), oval(x0, -100, 20, 11))
            g.part(p, C(lt), C(dk), amount=7, after=lambda c: c.drawLine(-sy * 34 - 12, -108, -sy * 34 + 12, -108, strokep(C("#f2efe6"), 5)))
        else:
            rx = -sy * 50; tail_dir = -_sgn(yaw) if abs(yaw) > 8 else 1
            root = oval(rx, -106, 20, 16); td = tail_dir
            tail = smooth([(rx - td * 8, -118), (rx + td * 30, -152), (rx + td * 84, -146), (rx + td * 116, -96), (rx + td * 126, -10), (rx + td * 108, 46), (rx + td * 100, -16), (rx + td * 84, -84), (rx + td * 44, -116), (rx + td * 12, -100)], k=.16)
            if back: tail = smooth([(rx - 22, -120), (rx + 22, -120), (rx + 34, -20), (rx + 12, 70), (rx - 12, 40), (rx - 30, -20)], k=.16)
            def det(c):
                c.drawPath(rect(rx - 18, -124, rx + 18, -110, 5), fillp(C("#f2efe6"))); c.drawPath(rect(rx - 18, -124, rx + 18, -110, 5), strokep(INKB, 3))
            g.part(tail, C(lt), C(dk), amount=10); g.part(root, C(lt), C(dk), amount=6, after=det)
    return f
def tied_mane(col="black", band=None):
    """Musashi's unkempt hair: a rough mane gathered at the back with a cord, loose ragged locks sticking out. band: a headband (hachimaki) colour."""
    lt, dk = HAIRCOL[col]
    def f(g, yaw=0, back=False):
        sy = math.sin(math.radians(yaw)); bx = -sy * 96 if not back else 0
        r = random.Random(3); pts = []
        for k in range(9):                                               # a ragged tail of hair tied at the nape
            a = math.radians(200 + k * 17.5); rr = 40 + (14 if k % 2 else 0)
            pts.append((bx - _sgn(yaw) * 30 + rr * math.cos(a) * 1.2, -40 + rr * math.sin(a) * -1.4 + 40))
        sg = _sgn(yaw or 1); bx = -sy * 100
        tail = smooth([(bx - sg * 6, -16), (bx - sg * 44, 8), (bx - sg * 54, 70), (bx - sg * 44, 136), (bx - sg * 62, 172), (bx - sg * 22, 152), (bx - sg * 12, 90), (bx + sg * 4, 30)], k=.16) if not back else                smooth([(-36, 40), (36, 40), (46, 120), (16, 104), (0, 150), (-16, 104), (-46, 120)], k=.14)
        if back: g.part(tail, C(lt), C(dk), amount=12)   # turned views: no tail (drawn over the head it read as a lock across the cheek)
        if band:
            bb = inter(rect(-130, -62, 130, -40), oval(0, -2, 106, 104))
            def bdet(c):
                if not back and abs(yaw) > 8:
                    kx = -sy * 100; c.drawPath(poly([(kx, -50), (kx - _sgn(yaw) * 70, -30), (kx - _sgn(yaw) * 60, -8)]), fillp(C(band))); c.drawPath(poly([(kx, -50), (kx - _sgn(yaw) * 70, -30), (kx - _sgn(yaw) * 60, -8)]), strokep(INKB, 4))
            g.part(bb, C(band), shade_of(band, .6), amount=6, after=bdet)
    return f
def hachimaki(col="#f2efe6"):
    """a cloth headband knotted at the back (the boatman; Musashi at the duel wears a red-brown one)"""
    def f(g, yaw=0, back=False):
        sy = math.sin(math.radians(yaw)); bb = inter(rect(-130, -64, 130, -38), oval(0, -2, 107, 104))
        def det(c):
            kx = -sy * 98 if not back else 0
            if back or abs(yaw) > 20:
                for t in (-1, 1): c.drawPath(smooth([(kx, -52), (kx - _sgn(yaw or 1) * 46, -40 + t * 18), (kx - _sgn(yaw or 1) * 70, -24 + t * 26)], False), strokep(INKB, 16)); c.drawPath(smooth([(kx, -52), (kx - _sgn(yaw or 1) * 46, -40 + t * 18), (kx - _sgn(yaw or 1) * 70, -24 + t * 26)], False), strokep(C(col), 9))
        g.part(bb, C(col), shade_of(col, .62), amount=6, after=det)
    return f

# ============================================================ clothing (drawn inside the body, in body units)
def _body_path(i, robe=True):
    sh, be, he, L, b = i["sh"], i["be"], i["he"], i["L"], i["b"]
    if i["robe"]: pts = [(-sh * .7, 60), (sh * .7, 60), (sh, 118), (be * .78, 240), (be, 400), (he, L - 30), (he * .82, L), (0, L + 8), (-he * .82, L), (-he, L - 30), (-be, 400), (-be * .78, 240), (-sh, 118)]
    else: pts = [(-sh * .7, 60), (sh * .7, 60), (sh, 118), (be * .78, 230), (be * .96, 350), (be * 1.06, L - 16), (be * .98, L + 2), (be * .5, L - 5), (0, L + 4), (-be * .5, L - 5), (-be * .98, L + 2), (-be * 1.06, L - 16), (-be * .96, 350), (-be * .78, 230), (-sh, 118)]
    return smooth([(x + b(y), y) for x, y in pts], k=.15)
def cel(c, i, dark=70, k=1.0):
    """the one-side cel shadow of the whole body: a crisp shape about a quarter of the figure on the side away from the light, laid over every cloth piece"""
    p = _body_path(i); lx, ly = doodle.LIGHT[0]; n = math.hypot(lx, ly) or 1; dx, dy = lx / n, ly / n
    c.drawPath(minus(p, moved(p, dx * 86 * k, dy * 30 * k)), fillp(C("#1c1030", dark)))
def dress(kimono=INDIGO, hakama=SLATE, obi="#2b2630", under=UNDER, collar=None, crest=None, haori=None, haori_lining=None, obi_y=336, short=False, ties=True, kosode=False):
    """the samurai's dress, worn left over right: kimono with the crossed collar (the white under-kimono shows at the neck), obi, pleated hakama with the
    front ties. haori: a short open jacket in that colour over it (Kojiro). short: knee-length kimono tucked up, no hakama (the boy, the boatman). kosode: farm cloth."""
    col_c = collar or hexmix(kimono, "#14101a", .45)
    def f(c, i):
        x, b, L = i["cx"], i["b"], i["L"]; back = i["back"]; X = lambda y, dx=0: x + dx + b(y)
        c.drawPaint(fillp(C(kimono)))
        if not short: c.drawRect(skia.Rect.MakeLTRB(-400, obi_y + 20, 400, 1200), fillp(C(hakama)))
        if not back:
            c.drawPath(poly([(X(56, -44), 56), (X(56, 44), 56), (X(176, -8), 176)]), fillp(C(under)))
            long = smooth([(X(56, 46), 54), (X(130, 8), 128), (X(obi_y, -78), obi_y + 4)], False)          # the top (left) panel's edge: from the left of the neck to the right hip: a "y"
            short_ = smooth([(X(56, -46), 54), (X(150, -10), 150)], False)
            for p in (long, short_): c.drawPath(p, strokep(INKB, 26 + 10)); c.drawPath(p, strokep(C(col_c), 26))
            if crest:                                                    # a small family crest on the chest
                cx_, cy_ = X(150, 66), 150; c.drawCircle(cx_, cy_, 20, fillp(C("#f2efe6"))); c.drawCircle(cx_, cy_, 20, strokep(INKB, 3)); crest_mark(c, cx_, cy_, 14, crest)
        else:
            c.drawPath(smooth([(-60, 60), (0, 74), (60, 60)], False), strokep(C(col_c), 22))
        if not short:                                                    # hakama: the pleats fan out from the obi; the front ties cross under it; the side slit
            for k in (-2, -1, 0, 1, 2):
                x0 = X(obi_y + 30, k * 26); x1 = X(L, k * 56)
                ink_line(c, [(x0, obi_y + 34), ((x0 + x1) / 2 + k * 4, (obi_y + L) / 2), (x1, L + 6)], 5.5 if k else 7, (shade_of(hakama, .5)))
            for s in (-1, 1): ink_line(c, [(X(obi_y, s * 120), obi_y + 30), (X(obi_y + 110, s * 140), obi_y + 150)], 6, (shade_of(hakama, .45)))
            if ties and not back:
                kx = X(obi_y + 40, 4); c.drawPath(poly([(kx - 34, obi_y + 26), (kx + 34, obi_y + 26), (kx + 26, obi_y + 48), (kx - 26, obi_y + 48)]), fillp((shade_of(hakama, .8))))
                c.drawPath(poly([(kx - 34, obi_y + 26), (kx + 34, obi_y + 26), (kx + 26, obi_y + 48), (kx - 26, obi_y + 48)]), strokep(INKB, 3.5))
        else:
            for s in (-1, 0, 1): ink_line(c, [(X(obi_y + 40, s * 50), obi_y + 44), (X(L, s * 70), L)], 5, (shade_of(kimono, .5)))
        if haori:                                                        # the open haori over everything to the hip: two front panels, a dark lining edge
            hb = 520
            if back: c.drawRect(skia.Rect.MakeLTRB(-400, 50, 400, hb), fillp(C(haori)))
            else:
                for s in (-1, 1):
                    pan = poly([(X(56, s * 40), 50), (X(56, s * 400), 50), (X(hb, s * 400), hb), (X(hb, s * 56), hb), (X(220, s * 50), 220)])
                    c.drawPath(pan, fillp(C(haori))); c.drawPath(smooth([(X(56, s * 40), 54), (X(220, s * 50), 220), (X(hb, s * 56), hb)], False), strokep(C(haori_lining or hexmix(haori, "#14101a", .5)), 14))
                    ink_line(c, [(X(56, s * 46), 56), (X(220, s * 58), 220), (X(hb, s * 64), hb - 2)], 4.5, INKB)
                ink_line(c, [(X(hb, -400), hb), (X(hb, 400), hb)], 5, INKB)
                for s in (-1, 1): crest_mark(c, X(150, s * 108), 150, 15, "wheel", col="#f2efe6")
                kx = X(250, 0); c.drawPath(smooth([(X(250, -50), 250), (kx, 268), (X(250, 50), 250)], False), strokep(C("#f2efe6"), 6))      # the haori cord
        ob = smooth([(-220, obi_y - 6), (X(obi_y), obi_y + 8), (220, obi_y - 6)], False)
        c.drawPath(ob, strokep(INKB, 44 + 9)); c.drawPath(ob, strokep(C(obi), 44)); c.drawPath(moved(ob, 0, -12), strokep(lite(obi, .25), 6))
        cel(c, i)
        if not back:                                                     # fold shadows: under the collar crossing, at the sleeves, under the obi
            c.drawPath(smooth([(X(170, -40), 170), (X(200, -6), 214), (X(250, -40), 232)], k=.2), fillp(C("#1c1030", 55)))
            c.drawPath(smooth([(-200, obi_y + 26), (X(obi_y + 40), obi_y + 50), (200, obi_y + 26), (200, obi_y + 40), (X(obi_y + 60), obi_y + 70), (-200, obi_y + 40)]), fillp(C("#1c1030", 60)))
    return f
def crest_mark(c, x, y, r, kind="wheel", col=None):
    """a family crest (mon), our own simple marks: "wheel" (a ring with spokes), "diamond" (four lozenges), "dot" """
    cc = C(col) if col else INKB
    if kind == "wheel":
        c.drawCircle(x, y, r, strokep(cc, r * .26))
        for a in range(0, 180, 45): ra = math.radians(a); c.drawLine(x - r * math.cos(ra), y - r * math.sin(ra), x + r * math.cos(ra), y + r * math.sin(ra), strokep(cc, r * .18))
    elif kind == "diamond":
        for (dx, dy) in ((0, -1), (1, 0), (0, 1), (-1, 0)): c.drawPath(poly([(x + dx * r * .5, y + dy * r * .5 - r * .3), (x + dx * r * .5 + r * .3, y + dy * r * .5), (x + dx * r * .5, y + dy * r * .5 + r * .3), (x + dx * r * .5 - r * .3, y + dy * r * .5)]), fillp(cc))
    else: c.drawCircle(x, y, r * .5, fillp(cc))

# ============================================================ swords worn at the hip, and on the back
def _tsuka(c, x, y, ang, L=110, w=22, ito="#2b2630", same="#f2efe6", tsuba=GOLDY, wak=False):
    """a sword hilt: the braided grip (ito over white ray skin), a round guard (tsuba). (x, y) = the guard, ang = where the grip points (degrees)."""
    c.save(); c.translate(x, y); c.rotate(ang)
    g = Group(out=7.5, inn=4)
    g.part(rect(0, -w / 2, L, w / 2, w * .45), C(ito), shade_of(ito, .5), amount=5, after=lambda c: [c.drawPath(poly([(k, -w / 2 + 3), (k + 9, 0), (k, w / 2 - 3), (k - 9, 0)]), fillp(C(same))) for k in range(16, int(L) - 8, 19)])
    g.part(oval(L, 0, 8, w * .55), C("#3a3236"), None)
    g.part(oval(-4, 0, 8, w * 1.25), C(tsuba), shade_of(tsuba, .6), amount=3)
    g.draw(c); c.restore()
def _saya(c, x, y, ang, L=420, w=22, col="#1f1a20"):
    """a lacquered scabbard from the guard at (x, y) toward ang"""
    c.save(); c.translate(x, y); c.rotate(ang)
    g = Group(out=7.5, inn=4); g.part(smooth([(0, -w / 2), (L * .96, -w / 2 + 2), (L, 0), (L * .96, w / 2 - 1), (0, w / 2)], k=.06), C(col), shade_of(col, .5), amount=5,
                                       hi=C("#ffffff", 50)); g.draw(c); c.restore()
def daisho_behind(c, view, d):
    """the two scabbards through the obi on the left hip, seen sticking out behind the body"""
    if view == "back": return
    a = 160 if d > 0 else 20                                             # tails point back and down
    if view == "front":
        _saya(c, d * -40 + 150, 350, 18, 330); _saya(c, d * -40 + 140, 372, 30, 240); return
    _saya(c, -d * 70, 350, a - d * 2, 380); _saya(c, -d * 60, 372, a - d * 10, 270)
def daisho_front(c, view, d, pose):
    """the two hilts at the left hip, pointing forward and up (the katana above, the wakizashi under it)"""
    if view == "back":
        _saya(c, 60, 345, 168, 300); return
    if view == "front":
        _tsuka(c, 112, 350, 200, 96, 22); _tsuka(c, 118, 376, 192, 72, 19); return
    if pose in ("_hilt", "draw"): return
    x0 = d * 130
    _tsuka(c, x0, 344, -18 if d > 0 else 198, 112, 23); _tsuka(c, x0 - d * 8, 372, -8 if d > 0 else 188, 82, 19)
def one_sword_front(c, view, d, pose):
    if view in ("back", "front") or pose in ("_hilt", "draw", "two_up", "two_mid", "strike", "lunge"): return
    _tsuka(c, d * 130, 344, -18 if d > 0 else 198, 112, 23)
def one_sword_behind(c, view, d):
    if view in ("back", "front"): return
    _saya(c, -d * 70, 350, (160 if d > 0 else 20) - d * 4, 440)
def nodachi_back(c, view, d, drawn=False):
    """Kojiro's very long sword "the Drying Pole" slung on his back: the hilt over the shoulder, the scabbard tip past the far hip"""
    if view == "back":
        _saya(c, -100, -40, 62, 600, 26, "#2a1e34"); _tsuka(c, -100, -40, 242, 150, 25); return
    if drawn:
        _saya(c, -d * 150, -60, 62 if d > 0 else 118, 600, 26, "#2a1e34"); return
    _saya(c, -d * 150, -60, 62 if d > 0 else 118, 600, 26, "#2a1e34"); _tsuka(c, -d * 150, -60, 242 if d > 0 else -62, 150, 25)

# ============================================================ weapons and props held in the hand: hold(c, hx, hy, angle, d)
def blade_draw(c, x, y, ang, L=520, kind="katana", s=1.0, grip=110, blur=False):
    """a sword or wooden sword held at (x, y) (the middle of the grip). ang: the direction the point goes (degrees, 0 = right, -90 = up).
    kind: "katana" (steel, curved), "nodachi" (much longer), "bokken" (oak wooden sword), "oar" (Musashi's sword carved from an oar: longer, thicker, raw),
    "stick" (the boy's rough stick), "wakizashi"."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    g = Group(out=7.5, inn=4)
    if kind in ("katana", "nodachi", "wakizashi"):
        Lb = {"katana": L, "nodachi": L * 1.55, "wakizashi": L * .62}[kind]; w = 26 if kind != "nodachi" else 28
        bl = smooth([(grip * .5 + 10, -w / 2), (Lb * .55, -w / 2 - Lb * .03), (Lb * .97, -w * .3 - Lb * .045), (Lb, -Lb * .05), (Lb * .93, w * .1 - Lb * .035), (Lb * .5, w / 2 - Lb * .02), (grip * .5 + 10, w / 2)], k=.08)
        g.part(bl, C(STEEL), C(STEEL_D), amount=8, after=lambda c: ink_line(c, [(grip * .5 + 20, -w * .1), (Lb * .5, -w * .1 - Lb * .03), (Lb * .9, -w * .1 - Lb * .045)], 4, C(STEEL_L)))
        g.draw(c)
        _tsuka(c, grip * .5 + 6, 0, 180, grip + 6, 24, tsuba=GOLDY if kind != "nodachi" else "#c9cfd6")
    elif kind in ("bokken", "oar"):
        Lb = L * (1.1 if kind == "oar" else 1.0); w = 30 if kind == "oar" else 24; col, dk = (OAR, OAR_D) if kind == "oar" else (WOOD, WOOD_D)
        bl = smooth([(-grip * .6, -w * .45), (Lb * .5, -w / 2 - Lb * .02), (Lb * .97, -w * .3 - Lb * .03), (Lb, -Lb * .03), (Lb * .95, w * .2 - Lb * .025), (Lb * .5, w / 2 - Lb * .014), (-grip * .6, w * .45)], k=.07)
        def grain(c):
            for k_, o in ((.15, -5), (.4, 4), (.7, -3)): ink_line(c, [(Lb * k_, o), (Lb * (k_ + .18), o - 3 - Lb * .01)], 3, C(dk))
            if kind == "oar":                                             # knife facets: flat cut planes along the blade
                for k_ in (.22, .48, .74): c.drawPath(poly([(Lb * k_, -w / 2 - Lb * .015), (Lb * (k_ + .1), -w / 2 - Lb * .02), (Lb * (k_ + .07), 0), (Lb * (k_ - .02), 0)]), fillp(C(lite(col, .25) if False else "#e2c08a")))
        g.part(bl, C(col), C(dk), amount=7, after=grain); g.draw(c)
    elif kind == "stick":
        bl = smooth([(-L * .35, -9), (L * .3, -12), (L * .62, -10), (L * .64, -26), (L * .68, -24), (L * .7, -9), (L, -7), (L + 4, 3), (L, 9), (L * .3, 12), (-L * .35, 10), (-L * .38, 0)], k=.1)
        g.part(bl, C("#9a7046"), C("#6a4a2c"), amount=6, after=lambda c: [c.drawCircle(L * k_, 0, 4, fillp(C("#5a3c22"))) for k_ in (-.1, .2, .5, .84)]); g.draw(c)
    elif kind == "knife":
        g.part(smooth([(10, -8), (L * .9, -6), (L, 0), (L * .9, 6), (10, 8)], k=.1), C(STEEL), C(STEEL_D), amount=4); g.part(rect(-60, -10, 12, 10, 6), C("#3a3236"), None); g.draw(c)
    elif kind == "brush":
        g.part(rect(-L * .7, -7, L * .3, 7, 6), C("#a8824e"), C("#6a4a2c"), amount=3); g.part(smooth([(L * .3, -9), (L * .5, -6), (L * .58, 0), (L * .5, 6), (L * .3, 9)], k=.15), C("#2b2427"), None); g.draw(c)
    c.restore()
def hilt_hold():
    """the hand closed on a sheathed sword's hilt at the hip: the grip points forward and up, the scabbard runs back"""
    class Hh:
        front = True                                                     # drawn over the sleeve (draw_arm)
        def __call__(self, c, x, y, a, d): _tsuka(c, x - d * 34, y + 26, -40 if d > 0 else 220, 128, 22)
        def __repr__(self): return "hilt_hold()"
    return Hh()
def wield(kind="bokken", ang=-60, L=520, dx=0, dy=0):
    """a hold function for actor(): the weapon passes through the hand at a fixed screen angle (ang for a figure facing right; mirrored for face -1)"""
    class H:
        def __call__(self, c, x, y, a, d): blade_draw(c, x + dx * d, y + dy, ang if d > 0 else 180 - ang, L, kind)
        def __repr__(self): return "wield(%s,%s,%s,%s,%s)" % (kind, ang, L, dx, dy)
    return H()

# ============================================================ the cast
def _musashi(view, d, age="adult", band=None, swords=True, beard=True):
    """Miyamoto Musashi. adult: wild unkempt black hair tied back with a cord, a scruffy beard, a plain worn indigo kimono and slate hakama, the katana and
    wakizashi through his obi. boy (13): untidy short hair, no topknot, a short farm kimono, bare legs. old: grey mane, grey beard, wrinkles, plain dark robe."""
    if age == "boy":
        return S(dict(hair="tuft", hair_col="black", seed=4, brow_w=1.4), dict(build="slim", robe=False, skirt=True, length=392, foot=516, cloth="#7a6a52", legs=None, shoe="sandal", shoes="#6a4a2c",
                 clothing=[dress("#7a6a52", obi="#4a3a2c", short=True, under="#e2d6bc")]), dict(w=50, reach=1.0, hand_scale=.9), scale=.82)
    if age == "old":
        return S(dict(hair="mane", hair_col="grey", seed=4, marks=("scruff_grey", "wrinkles"), brow_w=1.5, hat=tied_mane("grey")),
                 dict(build="mid", cloth="#4a4652", clothing=[dress("#4a4652", hakama="#5a5660", obi="#2b2630")]), dict(w=70, reach=1.0, hand_scale=.9), scale=.97)
    head = dict(hair="mane", hair_col="black", seed=4, marks=("scruff",) if beard else (), brow_w=1.5, hat=tied_mane("black", band))
    return S(head, dict(build="mid", cloth=INDIGO, clothing=[dress(INDIGO, SLATE)], shoe="sandal", shoes="#5a3c26"), dict(w=70, reach=1.0, hand_scale=.9),
             behind=daisho_behind if swords else None, front=daisho_front if swords else None)
def _kojiro(view, d, sword="back"):
    """Sasaki Kojiro: young, clean-shaven, elegant: a high tied tail, the crimson haori over a pale kimono and plum hakama, the very long nodachi on his back.
    sword: "back" (sheathed on his back), "drawn" (the empty scabbard stays on his back; the blade is in his hands)"""
    head = dict(hair="short", hair_col="black", seed=6, brow_w=1.1, hat=topknot("black", "high"))
    return S(head, dict(build="slim", cloth=CRIMSON, clothing=[dress(KOJ_KIMONO, KOJ_HAKAMA, obi="#e2b84a", under="#ffffff", collar="#5a4a7a", haori=CRIMSON, haori_lining="#e2b84a")], shoe="sandal", shoes="#3a2a2a"),
             dict(w=66, reach=1.0, hand_scale=.9), scale=1.0, behind=lambda c, view, d_: nodachi_back(c, view, d_, sword == "drawn"))
def _samurai(n=0):
    def spec(view, d, swords=True, young=False):
        """samurai of the period: shaved pate and the folded topknot (chonmage). 0: Arima Kihei, a big man in brown with a wheel crest; 1: Yoshioka Seijuro,
        the school's master, in black with the school's crest; 2: Denshichiro, his brother, taller, grey-green; 3-5: Yoshioka men in browns and blues."""
        n_ = n % 6
        k_, h_, build, crest, sc, mk = (("#7a5a3a", "#4e4a44", "stout", "wheel", 1.06, ()), ("#2e2a30", "#6a6a72", "mid", "diamond", 1.0, ()), ("#5a6a5a", "#3e3a42", "slim", "diamond", 1.05, ()),
                                       ("#7a6248", "#4a4650", "mid", None, .98, ()), ("#46607a", "#5a5458", "stout", None, 1.0, ()), ("#8a7a5a", "#3e4250", "slim", None, .97, ()))[n_]
        head = dict(hair="short" if young else "bald_sides", hair_col="black", seed=n_ + 2, marks=mk, brow_w=1.2, hat=topknot("black", "high" if young else "chonmage"))
        return S(head, dict(build=build, cloth=k_, clothing=[dress(k_, h_, crest=crest)], shoe="sandal", shoes="#4a3428"), dict(w=68, reach=1.0, hand_scale=.9), scale=sc,
                 behind=daisho_behind if swords else None, front=daisho_front if swords else None)
    return spec
def _boatman(view, d):
    """the boatman who rowed Musashi over: a white headband, a short indigo work coat (hanten) tucked up, bare legs"""
    return S(dict(hair="short", hair_col="black", seed=8, stubble=True, hat=hachimaki("#f2efe6")), dict(build="stout", robe=False, skirt=True, length=430, cloth="#4a5a7a", legs=None, shoe="sandal", shoes="#6a4a2c",
             clothing=[dress("#4a5a7a", obi="#c9b48a", short=True, under="#e2d6bc")]), dict(w=56, reach=1.0, hand_scale=.9), scale=.96)
def _villager(n=0):
    def spec(view, d):
        """village people of Harima: farmers in plain cloth, a woman with a headscarf"""
        n_ = n % 3
        if n_ == 2: return S(dict(hair="bun", hair_col="black", hat=hachimaki("#c9b48a")), dict(build="slim", cloth="#8a6a5a", clothing=[dress("#8a6a5a", "#5a4a40", obi="#c9b48a", short=False, ties=False)], shoe="sandal"), dict(w=56, reach=1.0), scale=.92)
        return S(dict(hair=("short", "bald_sides")[n_], hair_col=("black", "grey")[n_], marks=(("wrinkles",), ())[n_ % 2]), dict(build=("slim", "stout")[n_], robe=False, skirt=True, length=430, cloth=("#6a7a5a", "#7a6a52")[n_], legs=None, shoe="sandal",
                 clothing=[dress(("#6a7a5a", "#7a6a52")[n_], obi="#4a3a2c", short=True, under="#e2d6bc")]), dict(w=56, reach=1.0), scale=.95)
    return spec

CAST = {"musashi": _musashi, "musashi_boy": lambda view, d, **k: _musashi(view, d, age="boy", **k), "musashi_old": lambda view, d, **k: _musashi(view, d, age="old", **k),
        "kojiro": _kojiro, "arima": _samurai(0), "seijuro": _samurai(1), "denshichiro": _samurai(2), "yoshioka": lambda view, d, n=0, swords=True, young=False: _samurai(3 + n)(view, d, swords, young),
        "boatman": _boatman, "villager": lambda view, d, n=0: _villager(n)(view, d)}
M.CAST.update(CAST)
M._floor_shield = lambda *a, **k: None                                 # no shields in this story: a lying samurai's hilts must not turn into a floor shield

def _top(who, s, **kw):
    sf = skia.Surface(1400, 2600); cc = sf.getCanvas(); cc.clear(0); actor(cc, who, 700, 900, s, **kw)
    a = np.frombuffer(sf.makeImageSnapshot().tobytes(), np.uint8).reshape(2600, 1400, 4)[:, :, 3]; ys = np.where(a.any(axis=1))[0]; return ys[0]
def at_head(c, who, x, hy, s, **kw):
    """draw a cast member so that his REAL head centre lands at (x, hy), whatever the stance's drop (a kneeling or seated body): measured against the standing drawing"""
    k0 = {kk: v for kk, v in kw.items() if kk not in ("stance", "pose", "hold", "hold_b", "lean", "drop", "hip", "legs", "rot")}
    off = _top(who, s, **kw) - _top(who, s, **k0)
    return actor(c, who, x, hy - off, s, **kw)

# ============================================================ new arm poses (each arm: elbow, wrist, hand, extra) for a figure facing right
def _poses_ms(o):
    return {
        "two_up": dict(a=((50, -60), (34, -170), "grip"), b=((80, -26), (150, -150), "grip"), rot=-2, head_rot=-4),        # both hands high: the sword raised over the head
        "two_mid": dict(a=((o + 20, 50), (o + 64, 70), "grip"), b=((-o + 70, 70), (o + 156, 92), "grip"), rot=2),           # both hands at the belly, the sword pointing at the enemy
        "strike": dict(a=((96, 10), (190, 40), "grip"), b=((70, 40), (300, 60), "grip"), rot=8, head_rot=4),               # follow-through: arms out and down, the sword forward
        "lunge": dict(a=((110, -10), (220, -20), "grip"), b=((-80, 40), (-150, 60), "open"), rot=6),                         # one arm out with the sword, the other back for balance
        "_hilt": dict(a=((o + 30, 80), (o + 26, 188), "grip"), b=((-o, 84), (-o - 6, 158), "fist"), head_rot=-4),            # the hand on the hilt at the hip
        "stick": dict(a=((o + 20, 40), (o + 70, 30), "grip"), b=((-o + 40, 80), (o + 70 - 0, 120), "grip"), rot=-2),         # the boy: a stick held in both hands, across the body, point up and forward
        "stick_up": dict(a=((70, 0), (130, -50), "grip"), b=((40, 60), (150, 30), "grip"), rot=-3, head_rot=-6),   # the boy: the stick held in both hands, raised and pointing up at the man
        "carve": dict(a=((o + 10, 70), (o + 80, 120), "grip"), b=((-o + 40, 76), (o + 30, 96), "pinch")),                    # one hand holds the oar across the lap, the other draws the knife along it
        "write": dict(a=((o + 30, 90), (o + 120, 60), "brush"), b=((-o + 30, 90), (o - 20, 150), "open"), head_rot=10),       # the brush hand forward over the desk, the other steadies the paper
        "row": dict(a=((60, 20), (130, 10), "grip"), b=((90, 40), (200, 30), "grip"), rot=8),
        "fists_up": dict(a=((70, 40), (60, -40), "fist"), b=((-70, 40), (-60, -40), "fist")),
        "hands_up": dict(a=((86, -28), (114, -118), "open"), b=((-82, -18), (-122, -102), "open")),
    }
_P0 = M._poses
M._poses = lambda o: dict(_P0(o), **_poses_ms(o))
M.POSES = sorted(M._poses(70))

# ============================================================ effects
def impact_star(c, x, y, r=200, seed=3, col="#fff6c8", core="#ffffff", rim="#ffb43a", n=11):
    """the spiky impact star (2-frame hit spark): uneven long spikes, yellow-white, an orange rim, a white core"""
    rnd = random.Random(seed); pts = []
    for k in range(n * 2):
        a = math.radians(k * 180 / n + rnd.uniform(-6, 6)); rr = r * (rnd.uniform(.75, 1.15) if k % 2 == 0 else rnd.uniform(.28, .38)); pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    p = poly(pts); c.drawPath(p, strokep(INKB, 12)); c.drawPath(p, fillp(C(rim)))
    p2 = poly([(x + (px - x) * .72, y + (py - y) * .72) for px, py in pts]); c.drawPath(p2, fillp(C(col)))
    c.drawCircle(x, y, r * .2, fillp(C(core)))
def speed_lines(c, cx, cy, r0=380, r1=1400, n=46, seed=2, col="#ffffff", a=200, w=(5, 16)):
    """radial speed lines converging on the hit (drawn on the background, the figures over them)"""
    rnd = random.Random(seed)
    for k in range(n):
        ang = rnd.uniform(0, 2 * math.pi); a0 = r0 * rnd.uniform(.9, 1.3); ww = rnd.uniform(*w)
        p = poly([(cx + a0 * math.cos(ang), cy + a0 * math.sin(ang)), (cx + r1 * math.cos(ang - ww / r1 * 6), cy + r1 * math.sin(ang - ww / r1 * 6)), (cx + r1 * math.cos(ang + ww / r1 * 6), cy + r1 * math.sin(ang + ww / r1 * 6))])
        c.drawPath(p, fillp(C(col, a)))
def blood_splash(c, x, y, s=1.0, ang=0, seed=4):
    """a flat bold cartoon splash: a lobed blob with pointed flicks and round drops, thrown toward ang (degrees)"""
    rnd = random.Random(seed); c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    blob = oval(0, 0, 30, 22)
    for k in range(9): a = math.radians(rnd.uniform(-70, 70)); L = rnd.uniform(90, 190); wd = rnd.uniform(.18, .32); blob = union(blob, smooth([(math.cos(a + wd) * 26, math.sin(a + wd) * 20), (math.cos(a + .05) * L * .7, math.sin(a + .05) * L * .56), (math.cos(a) * L, math.sin(a) * L * .8), (math.cos(a - .05) * L * .7, math.sin(a - .05) * L * .56), (math.cos(a - wd) * 26, math.sin(a - wd) * 20)], k=.12))
    c.drawPath(blob, strokep(INKB, 9)); c.drawPath(blob, fillp(C(BLOOD))); c.drawPath(oval(-8, -8, 12, 7), fillp(C("#ff7a7a")))
    for k in range(6):
        a = math.radians(rnd.uniform(-50, 50)); L = rnd.uniform(170, 240); rr = rnd.uniform(8, 17)
        c.drawCircle(math.cos(a) * L, math.sin(a) * L * .8, rr + 4, fillp(INKB)); c.drawCircle(math.cos(a) * L, math.sin(a) * L * .8, rr, fillp(C(BLOOD)))
    c.restore()
def anger_mark(c, x, y, s=1.0):
    """the bowed-in anger mark, red with the ink edge (used above a tiny far figure where a face cannot carry it)"""
    for q_ in range(4):
        a0 = 45 + q_ * 90; P_ = lambda ang, rr: (x + rr * s * math.cos(math.radians(ang)), y + rr * s * math.sin(math.radians(ang)))
        arc = smooth([P_(a0 - 36, 34), P_(a0, 14), P_(a0 + 36, 34)], False); c.drawPath(arc, strokep(INKB, 16 * s)); c.drawPath(arc, strokep(C("#e0302c"), 8 * s))
def ground_shadow(c, x, y, rx, ry=None, a=90):
    """the oval cast shadow under a figure: a flat crisp shape"""
    c.drawPath(oval(x, y, rx, ry or rx * .14), fillp(C("#1a1020", a)))

# ============================================================ props
def notice_board(c, x, y, s=1.0, name=True):
    """a village notice board (kosatsu): a plank board on two posts under a small shingled roof, a paper challenge pinned to it and, brushed across it, the boy's name"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-170, 170): box(c, rect(px - 14, -420, px + 14, 0, 4), WOOD_D, INKB, 8)
    box(c, rect(-210, -400, 210, -150, 6), "#c9a06a", INKB, 8)
    for k in range(1, 4): hand_line(c, -206, -400 + k * 62, 206, -400 + k * 62, shade_of("#c9a06a", .6), 4)
    rf = poly([(-260, -420), (0, -500), (260, -420), (250, -404), (0, -470), (-250, -404)]); box(c, rf, "#5a4a44", INKB, 8)
    pp = rect(-40, -380, 170, -170, 3); c.drawPath(pp, fillp(C("#f4efe2"))); c.drawPath(pp, strokep(INKB, 4))
    for k in range(5): c.drawLine(150 - k * 34, -362, 150 - k * 34, -190 + (k % 2) * 10, strokep(C("#4a4044"), 6))
    if name:                                                             # "Musashi" in big brush kanji on a second sheet, slapped on beside it
        pp2 = rect(-190, -390, -80, -160, 3); c.save(); c.rotate(-4, -135, -275); c.drawPath(pp2, fillp(C("#fbf8ee"))); c.drawPath(pp2, strokep(INKB, 4))
        f = skia.Font(skia.Typeface.MakeFromFile(r"C:\Windows\Fonts\YuGothB.ttc"), 82); c.drawString("武", -176, -285, f, fillp(C("#1a1418"))); c.drawString("蔵", -176, -185, f, fillp(C("#1a1418"))); c.restore()
    c.restore()
def minka(c, x, y, w=320, h=170, s=1.0, seed=1, wall="#d8c4a0", thatch="#a88a58"):
    """a farmhouse: plastered wall with timber posts, a thick steep thatched roof with a ridge"""
    r = random.Random(seed); c.save(); c.translate(x, y); c.scale(s, s)
    box(c, rect(0, -h, w, 0), wall, INKB, 7)
    for k in range(5): xx = k * w / 4; c.drawRect(skia.Rect.MakeLTRB(xx - 7, -h, xx + 7, 0), fillp(C(WOOD_D)))
    box(c, rect(w * .38, -h * .78, w * .62, 0), "#3a2c26", INKB, 6)
    rf = smooth([(-50, -h + 20), (w * .2, -h - 170), (w * .8, -h - 170), (w + 50, -h + 20), (w * .5, -h + 6)], k=.08); box(c, rf, thatch, INKB, 7)
    c.save(); c.clipPath(rf, doAntiAlias=True)
    for k in range(18): xx = -40 + k * (w + 80) / 17; c.drawLine(xx, -h + 30, xx + r.uniform(-10, 10), -h - 150, strokep(shade_of(thatch, .72), 4))
    c.drawRect(skia.Rect.MakeLTRB(w * .6, -h - 200, w + 80, -h + 30), fillp(C("#2a1a10", 60))); c.restore()
    box(c, rect(w * .18, -h - 190, w * .82, -h - 162, 8), "#6a5440", INKB, 6)
    c.restore()
def jp_pine(c, x, y, s=1.0, col="#2f5a46", dark_=None, trunk="#5a4434", seed=2, hang=1.0, flip=1, line=True):
    """a Japanese pine: a twisting trunk, long branches reaching sideways, flat cloud-shaped pads of needles with a darker underside"""
    r = random.Random(seed); c.save(); c.translate(x, y); c.scale(s * flip, s)
    tr = smooth([(-40, 0), (-30, -200), (10, -380), (-20, -560), (30, -700), (60, -700), (20, -560), (50, -380), (14, -200), (40, 0)], k=.15)
    box(c, tr, trunk, INKB if line else False, 9)
    pads = [(-260 * hang, -520, 230, 60), (220, -640, 200, 56), (-90, -780, 190, 64), (160, -420, 170, 50), (-380 * hang, -380, 200, 46), (40, -880, 150, 56)]
    for (px, py, w, h) in pads:
        br = smooth([(0, py + 120), (px * .5, py + 30), (px, py + 10)], False); c.drawPath(br, strokep(INKB if line else C(trunk), 30)); c.drawPath(br, strokep(C(trunk), 18))
        p = oval(px, py, w, h)
        for k in range(5): p = union(p, oval(px + (k - 2) * w * .38, py - h * .45 + r.uniform(-8, 8), w * .32, h * .7))
        box(c, p, col, INKB if line else False, 8); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, 0, -h * .55), fillp(C(dark_ or hexmix(col, "#0a1410", .45)))) if False else None
        c.drawPath(minus(p, moved(p, 0, h * .5)), fillp(C(dark_ or hexmix(col, "#0a1410", .45)))); c.restore()
    c.restore()
def mountains(c, y, col, seed=1, hgt=300, snow=None):
    r = random.Random(seed); pts = [(-60, y)]; x = -60
    while x < W + 100: x += r.uniform(140, 260); pts.append((x, y - hgt * r.uniform(.4, 1.0))); x += r.uniform(80, 160); pts.append((x, y - hgt * r.uniform(.15, .4)))
    pts += [(W + 100, y + 400), (-60, y + 400)]; box(c, smooth(pts, k=.12), col, False)
def boat(c, x, y, s=1.0, face=1, col="#a07a4e"):
    """a small wooden ferry boat seen from the side: a long hull, a raised pointed bow, a flat stern, plank lines. (x, y) = the waterline under the middle."""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    hull = smooth([(-470, -150), (-460, -40), (-380, 30), (300, 34), (430, -20), (520, -200), (540, -214), (500, -150), (-470, -150)], k=.06)
    box(c, hull, col, INKB, 10); c.save(); c.clipPath(hull, doAntiAlias=True)
    for k in (-110, -70, -30): c.drawPath(smooth([(-470, k), (0, k + 14), (480, k - 30)], False), strokep(shade_of(col, .6), 5))
    c.drawRect(skia.Rect.MakeLTRB(-500, -10, 560, 60), fillp(C("#1c1030", 70))); c.restore()
    gun = smooth([(-480, -158), (0, -150), (500, -172), (546, -220)], False); c.drawPath(gun, strokep(INKB, 26)); c.drawPath(gun, strokep(C(hexmix(col, "#ffffff", .2)), 14))
    c.restore()
def boat_inside(c, x, y, s=1.0, face=1, col="#a07a4e"):
    """the far inner wall of the hull, drawn before the people sitting in the boat"""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    box(c, smooth([(-470, -150), (-470, -190), (0, -186), (500, -206), (540, -214), (500, -160), (-470, -150)], k=.06), hexmix(col, "#2a1a10", .45), INKB, 8); c.restore()
def waves(c, y0, y1, col="#2e8fb0", hi="#9fe0ee", seed=3, n=40):
    r = random.Random(seed)
    for i in range(n):
        y = y0 + (y1 - y0) * r.random() ** .8; x = r.uniform(-40, W + 40); k = .4 + 1.4 * (y - y0) / max(1, y1 - y0)
        c.drawPath(smooth([(x - 40 * k, y), (x - 14 * k, y - 9 * k), (x + 10 * k, y - 2 * k), (x + 34 * k, y - 10 * k), (x + 50 * k, y)], False), strokep(C(hi), 5 * k))
def shavings(c, x, y, s=1.0, n=6, seed=5):
    r = random.Random(seed)
    for k in range(n):
        px, py = x + r.uniform(-30, 140) * s, y - r.uniform(10, 140) * s; rr = r.uniform(10, 18) * s
        p = smooth([(px - rr, py), (px, py - rr), (px + rr, py), (px + rr * .2, py + rr * .5), (px - rr * .3, py + rr * .1)], False)
        c.drawPath(p, strokep(INKB, 9 * s)); c.drawPath(p, strokep(C("#efd29a"), 5 * s))
def oil_lamp(c, x, y, s=1.0, lit=True):
    """an oil lamp of the period: a clay dish of oil on a short wooden stand, a pith wick and a small flame"""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, rect(-12, -150, 12, 0, 5), WOOD_D, INKB, 6); box(c, oval(0, 0, 60, 14), WOOD_D, INKB, 6)
    box(c, smooth([(-62, -160), (62, -160), (40, -136), (-40, -136)], k=.1), "#a0624a", INKB, 6)
    if lit:
        fl = smooth([(30, -164), (44, -200), (40, -246), (54, -218), (60, -184), (48, -160)], k=.2); c.drawPath(fl, fillp(C("#ffb63a"))); c.drawPath(moved(oval(46, -184, 8, 16), 0, 0), fillp(C("#fff6d0")))
    c.restore()
def low_desk(c, x, y, w=420, s=1.0, col="#6a4a30"):
    c.save(); c.translate(x, y); c.scale(s, s)
    for px in (-w / 2 + 30, w / 2 - 30): box(c, rect(px - 14, -100, px + 14, 0, 4), shade_of(col, .7) if False else hexmix(col, "#000000", .3), INKB, 6)
    box(c, poly([(-w / 2, -100), (w / 2, -100), (w / 2 + 30, -130), (-w / 2 + 30, -130)]), hexmix(col, "#ffffff", .12), INKB, 7)
    box(c, rect(-w / 2, -100, w / 2, -82, 3), col, INKB, 6); c.restore()
def paper_sheet(c, x, y, w=260, h=110, ang=0, lines=3, title=None):
    """a sheet on the desk seen from a low angle, brush columns on it"""
    c.save(); c.translate(x, y); c.rotate(ang)
    p = poly([(-w / 2, 0), (w / 2, 0), (w / 2 - 30, -h), (-w / 2 + 30, -h)]); c.drawPath(p, fillp(C("#f6efdc"))); c.drawPath(p, strokep(INKB, 4))
    for k in range(lines): xx = w / 2 - 50 - k * 44; c.drawLine(xx, -h + 14, xx + 8, -18, strokep(C("#2b2427"), 7))
    c.restore()
def book_five_rings(c, x, y, s=1.0, ang=-6):
    """the finished book: a stitched cover with the title strip 五輪書"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    box(c, rect(-90, -130, 90, 130, 6), "#3e4a6a", INKB, 8)
    for k in (-80, -30, 30, 80): c.drawCircle(-74, k, 5, fillp(C("#e2d6bc")))
    c.drawLine(-74, -120, -74, 120, strokep(C("#e2d6bc"), 3))
    box(c, rect(10, -110, 64, 100, 3), "#f4efe2", INKB, 4)
    f = skia.Font(skia.Typeface.MakeFromFile(r"C:\Windows\Fonts\YuGothB.ttc"), 46)
    for k, ch in enumerate("五輪書"): c.drawString(ch, 14, -60 + k * 56, f, fillp(C("#1a1418")))
    c.restore()

# ============================================================ places (each draws itself and its light; returns anchors and front(c))
def _light(v): doodle.LIGHT[0] = v
def village(c):
    """Harima, 1596: a dusty village street in the late afternoon. Low camera: horizon low, sky big. Warm straw and cedar under a pale blue sky, sun from the right."""
    _light((0.7, -1.0)); HZ = 1060
    vgrad(c, (0, 0, W, HZ), "#6fa8d6", "#f8dcae")
    for (x_, y_, s_, sd) in ((230, 260, 1.4, 1), (820, 420, 1.0, 2), (560, 140, .8, 3)): cloud(c, x_, y_, s_, "#ffffff", "#f1d6c4", sd)
    glow(c, 980, 520, 520, "#fff1c4", 150)
    mountains(c, HZ - 60, "#9db0c4", seed=4, hgt=260); mountains(c, HZ - 10, "#7e9a8c", seed=7, hgt=150)
    for (x_, s_, sd) in ((-40, .62, 1), (190, .5, 2), (760, .55, 3)): minka(c, x_, HZ + 20, 320, 170, s_, sd)
    vgrad(c, (0, HZ, W, H), "#d9b47e", "#a87a4a"); hand_line(c, 0, HZ, W, HZ, shade_of("#d9b47e", .6), 7)
    road = poly([(380, HZ), (640, HZ), (W + 300, H), (-300, H)]); c.drawPath(road, fillp(C("#e6c792")))
    for k in range(9): y_ = HZ + 30 + k ** 1.6 * 14; hand_line(c, 540 - (y_ - HZ) * .5, y_, 540 - (y_ - HZ) * .3 + 40, y_ + 4, C("#c9a26a"), 4)
    vignette(c, 40, "#3a2010")
    def front(c):
        r = random.Random(5)
        for (x0, x1) in ((-40, 300), (820, 1120)):
            x = x0
            while x < x1:
                hh = r.uniform(140, 260); lean = r.uniform(-50, 50)
                c.drawPath(smooth([(x - 22, H + 10), (x + lean * .4, H - hh * .6), (x + lean, H - hh), (x + lean * .5 + 10, H - hh * .5), (x + 22, H + 10)], k=.2), fillp(C("#3a3020")))
                x += r.uniform(30, 60)
    return dict(horizon=HZ, front=front)
def dojo(c):
    """the Yoshioka school in Kyoto: a long hall of honey-coloured boards, paper-screened windows glowing on the left, a hanging scroll and a rack of wooden swords.
    Seen a little off-centre. Light from the screens on the left."""
    _light((-0.7, -1.0))
    vp = (640, 760); back = (250, 300, 1080 + 200, 900)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fillp(C("#7a5434")))
    box(c, rect(-50, 150, W + 50, 900), "#c99a62", False)                       # back wall
    for k in range(7): xx = -40 + k * 190; box(c, rect(xx, 150, xx + 34, 900), "#6a4428", INKB, 6)
    box(c, rect(-50, 120, W + 50, 170), "#5a3a22", INKB, 7); box(c, rect(-50, 860, W + 50, 900), "#5a3a22", INKB, 7)
    for (x0, x1) in ((-20, 300),):                                            # shoji panels glowing (the window wall)
        box(c, rect(x0, 200, x1, 820, 2), "#fbf1d6", INKB, 7)
        for k in range(1, 5): hand_line(c, x0 + k * (x1 - x0) / 5, 200, x0 + k * (x1 - x0) / 5, 820, C("#8a6a48"), 5)
        for k in range(1, 7): hand_line(c, x0, 200 + k * 620 / 7, x1, 200 + k * 620 / 7, C("#8a6a48"), 5)
    box(c, rect(470, 230, 610, 620, 4), "#efe6cc", INKB, 6); box(c, rect(456, 220, 624, 240, 4), "#4a3a2a", INKB, 5); box(c, rect(456, 610, 624, 630, 4), "#4a3a2a", INKB, 5)
    f = skia.Font(skia.Typeface.MakeFromFile(r"C:\Windows\Fonts\YuGothB.ttc"), 96)
    for k, ch in enumerate("吉岡"): c.drawString(ch, 492, 360 + k * 120, f, fillp(C("#2a2226")))
    box(c, rect(720, 330, 1060, 350, 3), "#5a3a22", INKB, 5); box(c, rect(720, 470, 1060, 490, 3), "#5a3a22", INKB, 5)
    for k in range(6):
        xx = 760 + k * 52; blade_draw(c, xx, 410, -90, 180, "bokken", .6)
    # the floor: boards running toward the viewer
    fl = rect(-50, 900, W + 50, H + 10); c.drawPath(fl, fillp(C("#d6a868")))
    for k in range(-14, 20): x0 = vp[0] + (k * 60 - 0); hand_line(c, vp[0] + k * 70 * .9, 900, vp[0] + k * 70 * 4.2, H + 10, C("#a87a44"), 5)
    for y_ in (960, 1060, 1210, 1430, 1750): hand_line(c, -50, y_, W + 50, y_ + 6, C("#b8884e"), 3)
    beam(c, [(0, 300), (300, 280), (900, 1500), (300, 1700)], "#fff1c8", 46, 40)
    glow(c, 140, 520, 600, "#fff3d0", 120)
    vignette(c, 50, "#2a1408")
    return dict(floor=900, front=lambda c: None)
def pine_dawn(c):
    """the hanging pine at Ichijoji before sunrise: an indigo sky going rose and orange at the horizon, rice-field dikes, the great pine's long branches;
    everything near is a dark silhouette with a warm rim from the sunrise behind. Light from behind (right, low)."""
    _light((0.8, -0.5)); HZ = 1000
    vgrad(c, (0, 0, W, 520), "#232a52", "#7a4a78"); vgrad(c, (0, 520, W, HZ), "#7a4a78", "#f09a5a")
    glow(c, 760, HZ - 20, 520, "#ffcf7a", 200); c.drawCircle(760, HZ - 4, 70, fillp(C("#ffe2a0")))
    stars(c, 380, 30, 5, "#e8e4ff")
    mountains(c, HZ - 30, "#5a3a62", seed=3, hgt=200); mountains(c, HZ, "#3e2a4e", seed=8, hgt=110)
    vgrad(c, (0, HZ, W, H), "#3a2a3e", "#1c1622")
    for k in range(5): y_ = HZ + 40 + k ** 1.7 * 40; hand_line(c, -40, y_, W + 40, y_ - 20, C("#8a5a6a"), 5)
    jp_pine(c, 130, 1120, 1.2, col="#1e2430", trunk="#1a1620", seed=4, hang=.6, flip=1, line=False)
    vignette(c, 70, "#0c0816")
    def front(c):
        r = random.Random(9); sh = C("#120c16")
        x = -40
        while x < W + 60:                                                # the near reeds and dike: a dark band along the bottom
            hh = r.uniform(160, 320); lean = r.uniform(-60, 60)
            c.drawPath(smooth([(x - 24, H + 10), (x + lean * .4, H - hh * .6), (x + lean, H - hh), (x + lean * .5 + 10, H - hh * .5), (x + 24, H + 10)], k=.2), fillp(sh)); x += r.uniform(26, 54)
        c.drawRect(skia.Rect.MakeLTRB(0, H - 120, W, H), fillp(sh))
    return dict(horizon=HZ, front=front)
def island_sea(c, boat_y=1180):
    """the Kanmon strait, morning: a bright sky, cyan sea with wave marks, Ganryujima ahead (a low island with a pale beach and one pine); the far shore hills."""
    _light((0.6, -1.0)); HZ = 560
    vgrad(c, (0, 0, W, HZ), "#5aa8e0", "#d8f0f6")
    for (x_, y_, s_, sd) in ((200, 200, 1.2, 4), (760, 330, .9, 5)): cloud(c, x_, y_, s_, "#ffffff", "#cfe3f2", sd)
    mountains(c, HZ, "#8fb2c4", seed=11, hgt=90)
    vgrad(c, (0, HZ, W, H), "#7fd0e2", "#1f7fa8")
    isl = smooth([(470, HZ + 14), (560, HZ - 40), (700, HZ - 62), (860, HZ - 48), (980, HZ - 10), (1040, HZ + 16)], k=.12); isl.lineTo(470, HZ + 16); isl.close()
    box(c, isl, "#5f8a5a", INKB, 6)
    beach = smooth([(520, HZ + 16), (640, HZ - 6), (900, HZ - 6), (1000, HZ + 16)], k=.12); box(c, beach, "#f0dfb4", INKB, 5)
    jp_pine(c, 900, HZ - 40, .14, col="#2f5a46", seed=6, line=False)
    waves(c, HZ + 20, H, "#2e8fb0", "#c8f0f6", n=60)
    glow(c, 900, 120, 500, "#fffbe8", 120)
    vignette(c, 30, "#0a2030")
    return dict(horizon=HZ, beach=(700, HZ - 6), front=lambda c: None)
def strike_bg(c):
    """the duel's one hit: the beach and sky swing to a flat red with white speed lines rushing to the point of impact"""
    _light((-0.5, -1.0))
    vgrad(c, (0, 0, W, H), "#e23a2a", "#6a0e14")
    c.drawPath(smooth([(-40, 1180), (300, 1140), (700, 1170), (1120, 1130), (1120, H), (-40, H)], k=.1), fillp(C("#4a0a10")))
def cave(c):
    """Reigando, the 'spirit rock cave': rough black-brown rock all round, one amber oil lamp on the floor desk; a dim stone Kannon carving in a niche far behind.
    Light from the lamp (low, right of the figure)."""
    _light((0.8, -0.3))
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#140e12")))
    r = random.Random(4)
    for k in range(26):                                                  # rock lumps: big flat planes, lighter toward the lamp
        cx, cy = r.uniform(-100, W + 100), r.uniform(-100, 1300); rad = r.uniform(140, 300)
        d = math.hypot(cx - 760, cy - 900) / 900; col = hexmix("#6a4a3a", "#140e12", min(1, d * 1.1))
        p = smooth([(cx + rad * math.cos(a) * r.uniform(.7, 1.1), cy + rad * math.sin(a) * r.uniform(.6, 1.0)) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], k=.12)
        c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(C(hexmix(col, "#000000", .5)), 7))
    mouth = smooth([(620, -40), (1120, -40), (1120, 560), (980, 520), (860, 380), (760, 200), (680, 80)], k=.18)
    c.save(); c.clipPath(mouth, doAntiAlias=True); vgrad(c, (600, -40, W, 600), "#0e1838", "#2a3a6a"); stars(c, 560, 40, 9, "#dfe6ff"); moon(c, 960, 170, 56, "#f4f0d8")
    mountains(c, 560, "#1a2440", seed=5, hgt=140); c.restore(); c.drawPath(mouth, strokep(C("#2a1e1a"), 12))
    niche = smooth([(170, 640), (180, 420), (260, 340), (340, 420), (350, 640)], k=.15); c.drawPath(niche, fillp(C("#0c080a")))
    c.save(); c.translate(260, 640); c.scale(.42, .42)                      # the carved Kannon: a standing figure in relief, barely lit
    c.drawPath(union(oval(0, -360, 60, 64), smooth([(-80, -290), (80, -290), (120, 0), (-120, 0)], k=.1), oval(0, -380, 110, 120)), fillp(C("#3a2e2e")))
    c.drawPath(oval(0, -380, 110, 120), strokep(C("#4e3e38"), 8)); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(0, 1200, W, H), fillp(C("#2a1c16")))
    c.drawPath(smooth([(-40, 1220), (300, 1190), (700, 1210), (1120, 1180), (1120, 1240), (-40, 1260)], k=.1), fillp(C("#4a3022")))
    glow(c, 760, 980, 760, "#ffb048", 170); glow(c, 760, 980, 300, "#ffe0a0", 120)
    vignette(c, 110, "#050305")
    def front(c):
        c.drawPath(smooth([(-60, -60), (260, -60), (180, 300), (40, 700), (-60, 900)], k=.15), fillp(C("#0a0608")))
        c.drawPath(smooth([(W + 60, -60), (820, -60), (960, 260), (1000, 600), (W + 60, 760)], k=.15), fillp(C("#0a0608")))
        c.drawPath(smooth([(-60, 1560), (300, 1600), (700, 1640), (1140, 1580), (1140, H + 20), (-60, H + 20)], k=.12), fillp(C("#0a0608")))
    return dict(floor=1220, front=front)
def nobori(c, x, y, s=1.0, text="吉岡", col="#f4efe2", ink="#1a1418"):
    """a tall war banner on a pole (the school's): a vertical cloth hung from a cross bar, the name brushed down it"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, -760, strokep(INKB, 20)); c.drawLine(0, 0, 0, -760, strokep(C(WOOD_D), 11)); c.drawLine(0, -740, 150, -740, strokep(INKB, 16)); c.drawLine(0, -740, 150, -740, strokep(C(WOOD_D), 8))
    cl = poly([(8, -736), (150, -736), (146, -320), (8, -330)]); c.drawPath(cl, fillp(C(col))); c.drawPath(cl, strokep(INKB, 7))
    c.drawRect(skia.Rect.MakeLTRB(8, -736, 150, -690), fillp(C("#1a1418")))
    f = skia.Font(skia.Typeface.MakeFromFile(r"C:\Windows\Fonts\YuGothB.ttc"), 110)
    for k, ch in enumerate(text): c.drawString(ch, 22, -560 + k * 130, f, fillp(C(ink)))
    c.restore()
def crowd_backs(c, base=H + 20, items=((120, 1.5), (520, 1.7), (930, 1.6)), col="#100a14", rim="#ff9a62", spears=True):
    """the near row of school men seen from behind as dark shapes with a warm rim of dawn on their right edges: shoulders, a round head, a topknot, a spear shaft"""
    for (x, s) in items:
        hy = base - 300 * s
        p = union(oval(x, hy, 100 * s, 98 * s), capsule(x - 8 * s, hy - 112 * s, x + 8 * s, hy - 82 * s, 22 * s),
                  smooth([(x - 230 * s, base), (x - 200 * s, hy + 180 * s), (x - 90 * s, hy + 110 * s), (x + 90 * s, hy + 110 * s), (x + 200 * s, hy + 180 * s), (x + 230 * s, base)], k=.15))
        if spears:
            sx = x + 160 * s; p = union(p, capsule(sx, base, sx + 30 * s, hy - 520 * s, 13 * s), poly([(sx + 30 * s - 14 * s, hy - 510 * s), (sx + 34 * s, hy - 640 * s), (sx + 30 * s + 16 * s, hy - 510 * s)]))
        c.drawPath(moved(p, 7 * s, -3 * s), fillp(C(rim))); c.drawPath(p, fillp(C(col)))
def broken_bokken(c, x, y, s=1.0):
    """the master's wooden sword, broken in two on the floor"""
    blade_draw(c, x, y, -8, 220, "bokken", s); blade_draw(c, x + 330 * s, y + 20 * s, 168, 140, "bokken", s * .9, grip=10)
    for k in range(4): c.drawLine(x + 250 * s + k * 9, y - 10 * s, x + 262 * s + k * 9, y + 14 * s, strokep(C("#efd29a"), 5))
def dark_actor(c, who, x, y, s, k=.16, tint=(26, 16, 34), rim=None, rim_dx=8, **kw):
    """a cast member drawn as a near-silhouette (a foreground man against the dawn): every colour pressed toward a dark tint, with an optional warm rim on one side"""
    def mat(kk, t): return skia.ColorFilters.Matrix([kk, 0, 0, 0, t[0] / 255 * (1 - kk), 0, kk, 0, 0, t[1] / 255 * (1 - kk), 0, 0, kk, 0, t[2] / 255 * (1 - kk), 0, 0, 0, 1, 0])
    if rim:
        rc = tuple(int(rim.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
        c.saveLayer(None, skia.Paint(ColorFilter=mat(0.0, rc))); actor(c, who, x + rim_dx, y - 3, s, **kw); c.restore()
    c.saveLayer(None, skia.Paint(ColorFilter=mat(k, tint))); r = actor(c, who, x, y, s, **kw); c.restore(); return r

# ============================================================ 15 s motion test additions (2026-12-05): poses, faces, the headband knot from behind
_P1 = M._poses
def _poses_15(o):
    return {
        "windup": dict(a=((30, -40), (-46, -70), "grip"), b=((10, 20), (-54, -14), "grip"), rot=-5, head_rot=3),          # stick cocked back over the shoulder, both hands
        "coil": dict(a=((10, -30), (-84, -46), "grip"), b=((-10, 30), (-96, 6), "grip"), rot=-11, head_rot=6),             # further coiled: hands behind the head line
        "follow": dict(a=((110, -10), (214, 30), "grip"), b=((90, 30), (196, 64), "grip"), rot=9, head_rot=-2),             # strike follow-through: arms out forward and down
        "bat_follow": dict(a=((96, -50), (170, -150), "grip"), b=((80, -14), (156, -118), "grip"), rot=-4, head_rot=-3),     # bats upward: arms forward and high, the sword pointing up
        "rest": dict(a=((70, 60), (60, -10), "grip"), b=hb_(o), head_rot=4),                                               # the sword resting on his shoulder, the other arm loose
        "knot_reach": dict(a=((70, -30), (14, -150), "open"), b=hb_(o)),                                                   # (back view) the hand up behind the head, open
        "knot_tug": dict(a=((76, -20), (20, -140), "fist"), b=hb_(o)),                                                     # (back view) closed on the knot, pulling
        "staff": dict(a=((o + 20, 70), (o + 60, 110), "grip"), b=hb_(o)),                                                  # one hand on a planted staff beside him
    }
def hb_(o): return ((-o - 4, 86), (-o + 6, 168), "open")
M._poses = lambda o: dict(_P1(o), **_poses_15(o))
M.POSES = sorted(M._poses(70))
M.EXPR.update({
    "laugh": dict(eyes="happy", brows="up", mouth="shout"), "laugh_b": dict(eyes="happy", brows="up", mouth="open"),
    "hit": dict(eyes="x", brows="up", mouth="o"), "dead_x": dict(eyes="x", brows="flat", mouth="o"),
    "grit": dict(eyes="dot", brows="angry", mouth="grit"), "set": dict(eyes="angry", brows="angry", mouth="grin"),
    "smug_shut": dict(eyes="closed", brows="flat", mouth="smirk"), "smug_shut_brow": dict(eyes="closed", brows=("flat", "up"), mouth="smirk"),
    "deadpan": dict(eyes="dot", brows="flat", mouth="flat"), "bored": dict(eyes="half", brows="flat", mouth="flat"), "smirk": dict(eyes="half", brows=("flat", "up"), mouth="smirk"),
    "confused": dict(eyes=("dot", "wide"), brows=("sad", "up"), mouth="wavy"), "inhale": dict(eyes="half", brows="up", mouth="o"),
})
_TM0 = tied_mane
def tied_mane(col="black", band=None):
    """as before; from the back a headband now shows its knot and two tails (shot 9: he tugs it tight)"""
    f0 = _TM0(col, band)
    def f(g, yaw=0, back=False):
        f0(g, yaw, back)
        if band and back:                                                # the knot and two short tails, one cloth shape with the head's contour
            kp = union(oval(0, -50, 18, 14), capsule(-6, -44, -26, 18, 13), capsule(6, -44, 30, 26, 13))
            g.part(kp, C(band), shade_of(band, .6), amount=6)
    return f
