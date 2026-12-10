"""Mouse Jar (UNLEARN): the shared models - THE RAT (hero), THE FRIEND RAT, THE JAR (three views, rice at any level), the pantry shelf (night / day).
Same rendering as the Dead Life cast: warm dark outline (Group contour, warm_ink), flat colour with one crisp shadow shape per form, soft painted
shade over it, rim light last (rat_layer / jar layers go through deadlife_cu's warm_ink, mute, paint_shade, big_rim).

Animals as animals (user rule): the rat is a real rat on four legs - long body, haunches, thin front legs with small pink hands, a long ringed tail,
round ears, whiskers. It sits up on its haunches like a real rat and holds a grain to its mouth with both front paws; it never stands like a man.
The cartoon part is the face only: the cast's upright black oval eyes, short brows, a mouth with talk shapes, two buck teeth.

How to use:
    rat(c, x, y, s, face=1, pose="stand", size="lean", expr="neutral", mouth=None, who="hero", rot=0)
        (x, y) = the ground under the middle of the rat (for rotated poses the pivot is the middle of the body); s = 1: body about 300 px nose to rump.
        pose: stand, walk, climb, fall, land, sit_eat, sleep, laugh_back, jump, slide, collapse, peer (on a rim, looking down), sit (on haunches, paws down)
        size: lean (hungry), plump, fat (heavy), weak.   who: "hero" (warm brown) or "friend" (slate grey, white blaze, nicked ear, leaner)
        expr: neutral, happy, laugh, talk, worry, panic, exhausted, smug, sleep, surprised, sad, determined
        mouth: None (from expr) or a talk shape: "m" (closed), "a" (open), "o" (round), "e" (wide), "f" (teeth on lip)
    rat_layer(...)            the same, finished as a cast layer (warm ink, mute, soft shade, rim light) -> BGRA numpy
    rice_grain(c, x, y, s, ang)
    jar_side(c, cx, base, w, h, level, part="all"|"back"|"rice"|"front")   seen from outside, a little from above
    jar_top(c, cx, cy, r, level)                                            looking down into it
    jar_inside(c, level, sky="night"|"day"|"ceiling", friend=False)         full frame, from the rice looking up at the rim
    pantry(c, time="night"|"day", shelf_y=1240)                             the shelf, wall, other jars, window
Big changes (fall, land, sleep, collapse, slide) are their own drawings: cut to them, never bend the stand pose into them."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import doodle as D
from doodle import C, fillp, strokep, poly, smooth, oval, rect, moved, turned, minus, union, ink_line, shade_of, Group, INK
from places import box, vgrad, glow, beam, hand_line

W, H = 1080, 1920

def hexmix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#"); return "#" + "".join("%02x" % int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))

# ------------------------------------------------------------ colours
FUR = {"hero": dict(fur="#9a7a62", dark="#6a4e3e", belly="#d8c2a8", blaze=None),          # warm brown-grey, cream belly
       "friend": dict(fur="#8e9098", dark="#5e606c", belly="#d6d6dc", blaze="#f2f2f4")}  # silver-grey, white blaze down the face and chest, a bent whisker
PINK, PINK_D, NOSE = "#e7a9a4", "#b8726e", "#d9737a"
EAR_IN = "#efb2ae"
RICE, RICE_D, RICE_L = "#f3eee2", "#cfc5ae", "#ffffff"
GLASS_L = "#e8f6f4"

# size variants: body half-length, half-height, belly drop, leg thinness, head scale
SIZE = {"lean": dict(rx=122, ry=50, belly=6, leg=1.0, head=1.22, ribs=False, droop=0),
        "plump": dict(rx=132, ry=64, belly=20, leg=.96, head=1.22, ribs=False, droop=0),
        "fat": dict(rx=146, ry=84, belly=40, leg=.88, head=1.18, ribs=False, droop=0),
        "weak": dict(rx=128, ry=52, belly=12, leg=.82, head=1.2, ribs=True, droop=1)}

# ------------------------------------------------------------ helpers
def taper(pts, w0, w1, n=24):
    """a smooth tube along pts, w0 wide at the start and w1 at the end"""
    path = smooth(pts, False) if len(pts) > 2 else poly(pts, False); m = skia.PathMeasure(path, False); L = m.getLength() or 1; a = []; b = []
    for i in range(n + 1):
        t = i / n; pos, tan = m.getPosTan(L * t); hw = (w0 + (w1 - w0) * t) / 2; a.append((pos.x() - tan.y() * hw, pos.y() + tan.x() * hw)); b.append((pos.x() + tan.y() * hw, pos.y() - tan.x() * hw))
    return union(poly(a + b[::-1]), oval(pts[0][0], pts[0][1], w0 / 2, w0 / 2), oval(pts[-1][0], pts[-1][1], max(w1, 2) / 2, max(w1, 2) / 2))
def ell(cx, cy, rx, ry, tilt=0): return turned(oval(cx, cy, rx, ry), tilt, cx, cy)
def rot_pt(p, deg, cx=0, cy=0):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a); x, y = p; return (cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca)
def rice_grain(c, x, y, s=1.0, ang=0, line=True):
    p = ell(x, y, 13 * s, 6 * s, ang)
    if line: c.drawPath(p, strokep(C("#8a7a68"), 2.6 * s))
    c.drawPath(p, fillp(C(RICE))); c.drawPath(ell(x - 3 * s, y - 2 * s, 6 * s, 2 * s, ang), fillp(C(RICE_L)))

# ------------------------------------------------------------ the poses (face right, body units, ground y = 0)
# body: (cx, cy, rx_mul, ry_mul, tilt); head: (hx, hy, ang, tilt_head); hind/front legs: (near, far) as point lists hip -> paw;
# tail: points from the rump; rot: the whole rat turned about the body centre; back: lying on its back (belly drawn on top)
POSES = {
    "stand": dict(body=(0, -78, 1, 1, -4), head=(150, -92, 12), front=([(78, -64), (92, -30), (96, -2)], [(100, -64), (116, -30), (122, -2)]),
                  hind=([(-70, -70), (-86, -30), (-80, -4), (-30, -2)], [(-50, -70), (-62, -30), (-56, -4), (-8, -2)]),
                  tail=[(-118, -70), (-190, -30), (-270, -12), (-350, -30), (-400, -60)]),
    "walk": dict(body=(0, -80, 1, 1, -2), head=(152, -96, 8), front=([(78, -64), (110, -30), (126, -2)], [(100, -64), (86, -30), (80, -2)]),
                 hind=([(-70, -70), (-100, -36), (-110, -4), (-64, -2)], [(-50, -70), (-40, -30), (-30, -4), (14, -2)]),
                 tail=[(-118, -72), (-200, -60), (-280, -40), (-350, -46), (-410, -70)]),
    "climb": dict(body=(0, -80, 1.02, .95, -4), head=(152, -100, -4), front=([(80, -70), (130, -80), (176, -78)], [(100, -70), (150, -96), (190, -104)]),
                  hind=([(-70, -70), (-96, -40), (-110, -14), (-70, -6)], [(-50, -70), (-56, -36), (-40, -10), (0, -6)]),
                  tail=[(-118, -76), (-200, -96), (-270, -84), (-330, -120), (-360, -170)], rot=-72),
    "fall": dict(body=(0, -80, 1, 1.02, 0), head=(150, -92, 30), front=([(78, -64), (100, -14), (130, 6)], [(100, -64), (150, -40), (186, -36)]),
                 hind=([(-70, -70), (-100, -24), (-140, -6), (-150, 30)], [(-50, -70), (-40, -10), (-10, 14), (10, 40)]),
                 tail=[(-118, -76), (-180, -130), (-230, -200), (-200, -260), (-150, -260)], rot=160),
    "land": dict(body=(0, -46, 1.16, .74, 0), head=(160, -52, 4), front=([(80, -40), (130, -14), (176, -4)], [(98, -40), (140, -24), (180, -18)]),
                 hind=([(-80, -40), (-130, -14), (-176, -4), (-140, -2)], [(-60, -40), (-110, -24), (-150, -18), (-120, -16)]),
                 tail=[(-132, -40), (-210, -12), (-290, -4), (-360, -16), (-400, -50)]),
    "sit_eat": dict(body=(-6, -122, .62, 1.62, -86), head=(30, -246, 16), front=([(26, -168), (66, -156), (100, -150)], [(10, -170), (58, -164), (92, -160)]),
                    hind=([(-34, -60), (-14, -26), (-6, -4), (62, -2)], [(-16, -60), (6, -26), (14, -4), (84, -2)]),
                    tail=[(-60, -20), (-140, -6), (-230, -4), (-310, -14), (-360, -44)], grain=True),
    "sit": dict(body=(-6, -122, .62, 1.62, -84), head=(30, -250, 10), front=([(30, -170), (58, -150), (66, -126)], [(14, -170), (46, -150), (52, -128)]),
                hind=([(-34, -60), (-14, -26), (-6, -4), (62, -2)], [(-16, -60), (6, -26), (14, -4), (84, -2)]),
                tail=[(-60, -20), (-140, -6), (-230, -4), (-310, -14), (-360, -44)]),
    "sleep": dict(curl=True, body=(0, -82, .82, 1.5, 0), head=(84, -62, 22), front=(), hind=([(-60, -40), (-30, -14), (-6, -6), (40, -4)],),
                  tail=[(-100, -20), (-60, 4), (20, 8), (110, -4), (150, -40), (130, -70)]),
    "laugh_back": dict(back=True, body=(0, -60, 1.04, .98, 0), head=(152, -60, -40), front=([(80, -90), (110, -150), (100, -190)], [(98, -90), (140, -150), (150, -196)]),
                       hind=([(-70, -90), (-80, -150), (-50, -196), (-20, -210)], [(-50, -90), (-40, -160), (-10, -200), (16, -208)]),
                       tail=[(-118, -50), (-190, -10), (-260, -4), (-330, -20), (-370, -60)]),
    "jump": dict(body=(0, -80, 1.12, .86, -2), head=(158, -94, -8), front=([(82, -70), (140, -84), (196, -86)], [(100, -66), (160, -76), (210, -70)]),
                 hind=([(-80, -66), (-140, -50), (-196, -40), (-236, -36)], [(-62, -66), (-120, -40), (-170, -26), (-210, -24)]),
                 tail=[(-126, -76), (-210, -70), (-300, -86), (-380, -80), (-440, -96)], rot=-58),
    "slide": dict(body=(0, -80, 1, 1, -2), head=(150, -88, 0), front=([(80, -72), (126, -110), (160, -136)], [(100, -64), (150, -50), (190, -60)]),
                  hind=([(-70, -70), (-96, -110), (-110, -140), (-80, -160)], [(-50, -70), (-50, -30), (-30, -10), (10, -4)]),
                  tail=[(-118, -76), (-180, -40), (-240, -10), (-300, 10), (-340, 60)], rot=-86, lines=True),
    "collapse": dict(body=(0, -44, 1.1, .76, 2), head=(156, -40, 18), front=([(80, -36), (130, -8), (170, -2)], [(98, -34), (150, -14), (196, -10)]),
                     hind=([(-80, -36), (-130, -10), (-176, -2), (-150, 0)], [(-60, -36), (-104, -16), (-150, -12), (-120, -10)]),
                     tail=[(-126, -30), (-200, -6), (-280, -2), (-340, -6), (-390, -14)]),
    "peer": dict(body=(0, -78, .98, .96, 12), head=(150, -52, 52), front=([(80, -48), (110, -20), (124, -2)], [(100, -46), (136, -18), (150, -2)]),
                 hind=([(-70, -78), (-84, -36), (-78, -4), (-30, -2)], [(-50, -78), (-60, -36), (-54, -4), (-8, -2)]),
                 tail=[(-118, -84), (-190, -70), (-260, -90), (-330, -80), (-380, -50)]),
}
# v3 (batch A review): lying like a rat, not like a person - lounging on his side propped on the far elbow, the near front paw sweeping (3 drawings);
# sitting up on the rim with the head bent down to look into the jar, tail curled round the feet
_LTAIL = [(-126, -40), (-200, -14), (-280, -6), (-340, -20), (-380, -56)]
_LHIND = ([(-80, -46), (-114, -22), (-128, -8), (-84, -4)], [(-60, -48), (-90, -26), (-104, -12), (-66, -10)])
POSES["lounge"] = dict(back=True, body=(0, -62, 1.04, .98, -16), head=(150, -118, -34), front=([(80, -96), (150, -140), (214, -132)], [(98, -96), (70, -128), (36, -132)]),
                       hind=([(-70, -92), (-96, -150), (-66, -184), (-34, -180)], [(-50, -92), (-66, -140), (-36, -172), (-6, -168)]), tail=_LTAIL)
POSES["lounge_b"] = dict(POSES["lounge"], front=([(80, -96), (160, -120), (230, -92)], POSES["lounge"]["front"][1]))
POSES["lounge_c"] = dict(POSES["lounge"], front=([(80, -96), (150, -80), (214, -40)], POSES["lounge"]["front"][1]))
POSES["sit_look"] = dict(POSES["sit"], head=(52, -230, 38), tail=[(-60, -20), (-90, 6), (-20, 22), (70, 20), (130, 4)])
EXPRS = {   # eyes, brows, mouth
    "neutral": ("dot", "flat", "m"), "happy": ("happy", "up", "smile"), "laugh": ("happy", "up", "laugh"), "talk": ("dot", "up", "a"),
    "worry": ("dot", "sad", "wobble"), "panic": ("terror", "sad", "scream"), "exhausted": ("half", "sad", "pant"), "smug": ("half", "flat", "smirk"),
    "sleep": ("closed", "flat", "m"), "surprised": ("wide", "up", "o"), "sad": ("dot", "sad", "frown"), "determined": ("dot", "angry", "grit"),
    "eat": ("happy", "up", "chew"), "chew_b": ("happy", "up", "chew_b"),
    "starving": ("sparkle", "sad", "o"), "dazed": ("spiral", "flat", "wobble"), "bliss": ("closed", "up", "smile"), "stunned": ("wide", "up", "o"),
    "reel": ("reel", "up", "o"), "reel2": ("reel2", "up", "o"), "reel3": ("reel3", "up", "o"), "riceeyes": ("rice", "up", "smile"),
    "terrified": ("terror", "sad", "wobble"), "curious": ("dot", "up", "m"), "lookup": ("up", "up", "m"), "smug_talk": ("half", "up", "a"),
    "biglaugh": ("happy", "up", "laugh"), "disappointed": ("half", "sad", "frown"), "content": ("closed", "up", "smile"),
}

# ------------------------------------------------------------ the head (head-local: snout to +x, cranium at 0,0)
def _head(c, g_only, F, sz, expr, mouth, who, droop, lw):
    hs = sz["head"]
    cran = oval(0, -4, 60, 58)
    snout = smooth([(-10, -50), (44, -50), (88, -16), (104, 8), (96, 26), (60, 38), (10, 44)], k=.2)
    headp = union(cran, snout)
    far_ear = oval(26, -56, 26, 28); near_ear = turned(oval(-26, -58, 34, 36), -16 - 14 * droop, -26, -40) if droop else oval(-26, -58, 34, 36)
    ear_in = oval(-26, -58, 22, 24) if not droop else turned(oval(-26, -56, 22, 22), -30, -26, -40)
    return headp, far_ear, near_ear, ear_in

def _eye(c, ex, ey, k, eyes, expr="", sc=1.0):
    """one eye of either face. kinds: dot, wide, happy, closed, half, terror, sparkle (gold rice glints in the pupil), spiral (dazed),
    reel (a slot-machine reel blur), rice (a rice-grain icon), pin (tiny pupil), up (looking up), right, left"""
    ink = fillp(INK); lw = 4.6 * sc; rx, ry = 9.5 * k * sc, 13.5 * sc
    if eyes == "dot": c.drawPath(oval(ex, ey, rx, ry), ink); c.drawCircle(ex - 2 * k * sc, ey - 6 * sc, 2.6 * sc, fillp(C("#ffffff", 220)))
    elif eyes in ("up", "right", "left"):
        gx, gy = dict(up=(0, -5), right=(5, 0), left=(-5, 0))[eyes]; c.drawPath(oval(ex + gx * sc, ey + gy * sc, rx, ry), ink); c.drawCircle(ex + (gx - 2) * sc, ey + (gy - 6) * sc, 2.6 * sc, fillp(C("#ffffff", 220)))
    elif eyes == "upw":                                                               # looking far up: whites showing, pupil pressed to the top
        wp = oval(ex, ey, rx * 1.45, ry * 1.25); c.drawPath(wp, fillp(C("#fbf6ea"))); c.drawPath(wp, strokep(INK, lw * .7))
        c.drawPath(oval(ex, ey - ry * .55, rx * .95, ry * .62), ink); c.drawCircle(ex - 2 * sc, ey - ry * .8, 2.4 * sc, fillp(C("#ffffff", 230)))
    elif eyes == "wide": c.drawPath(oval(ex, ey - 2 * sc, rx * 1.2, ry * 1.3), ink); c.drawCircle(ex - 3 * k * sc, ey - 9 * sc, 3.2 * sc, fillp(C("#ffffff")))
    elif eyes == "sparkle":                                                            # big wet pupils with the gold rice shining in them
        c.drawPath(oval(ex, ey - 2 * sc, rx * 1.3, ry * 1.35), ink)
        for (gx, gy, r_) in ((-3, -9, 4.2), (3, 3, 2.6)): c.drawCircle(ex + gx * k * sc, ey + gy * sc, r_ * sc, fillp(C("#ffd870")))
        c.drawCircle(ex - 4 * k * sc, ey - 11 * sc, 1.8 * sc, fillp(C("#ffffff")))
    elif eyes == "happy": ink_line(c, [(ex - 12 * k * sc, ey + 4 * sc), (ex, ey - 8 * sc), (ex + 12 * k * sc, ey + 4 * sc)], lw)
    elif eyes == "closed": ink_line(c, [(ex - 12 * k * sc, ey - 2 * sc), (ex, ey + 6 * sc), (ex + 12 * k * sc, ey - 2 * sc)], lw)
    elif eyes == "half":
        c.save(); c.clipRect(skia.Rect.MakeLTRB(ex - 30 * sc, ey - 1 * sc, ex + 30 * sc, ey + 30 * sc)); c.drawPath(oval(ex, ey, rx * 1.1, ry * 1.1), ink); c.restore()
        ink_line(c, [(ex - 13 * k * sc, ey - 1 * sc), (ex + 13 * k * sc, ey - 1 * sc)], lw)
        if expr == "exhausted": ink_line(c, [(ex - 9 * k * sc, ey + 18 * sc), (ex, ey + 21 * sc), (ex + 9 * k * sc, ey + 18 * sc)], 2.6 * sc, C("#5a4048"))
    elif eyes in ("terror", "pin"):
        c.drawPath(oval(ex, ey - 3 * sc, rx * 1.7, ry * 1.35), fillp(C("#ffffff"))); c.drawPath(oval(ex, ey - 3 * sc, rx * 1.7, ry * 1.35), strokep(INK, 3.6 * sc)); c.drawCircle(ex, ey - 2 * sc, (4.6 if eyes == "terror" else 3.0) * sc, ink)
    elif eyes == "spiral":
        c.drawPath(oval(ex, ey, rx * 1.5, ry * 1.2), fillp(C("#ffffff"))); c.drawPath(oval(ex, ey, rx * 1.5, ry * 1.2), strokep(INK, 3.2 * sc))
        pts = [(ex + math.cos(t * .6) * t * .9 * k * sc, ey + math.sin(t * .6) * t * 1.05 * sc) for t in [i * .5 for i in range(1, 27)]]
        ink_line(c, pts, 2.8 * sc)
    elif eyes in ("reel", "reel2", "reel3"):                                           # a slot reel: a white window with symbols blurred into stripes
        wv = rect(ex - rx * 1.6, ey - ry * 1.4, ex + rx * 1.6, ey + ry * 1.4, 5 * sc); c.drawPath(wv, fillp(C("#ffffff"))); c.save(); c.clipPath(wv, doAntiAlias=True)
        off = {"reel": 0, "reel2": 9, "reel3": 18}[eyes]
        for j in range(-3, 4):
            yy = ey + (j * 12 + off % 12) * sc; c.drawRect(skia.Rect.MakeLTRB(ex - rx * 1.6, yy - 2.5 * sc, ex + rx * 1.6, yy + 2.5 * sc), fillp(C(("#c83a3a", "#e0b020", "#3a8a4a")[(j + off) % 3], 200)))
        c.restore(); c.drawPath(wv, strokep(INK, 3.4 * sc))
    elif eyes == "rice":                                                              # landed: each eye is a rice grain icon
        wv = rect(ex - rx * 1.6, ey - ry * 1.4, ex + rx * 1.6, ey + ry * 1.4, 5 * sc); c.drawPath(wv, fillp(C("#fff8e4"))); c.drawPath(wv, strokep(INK, 3.4 * sc))
        g = ell(ex, ey, 8 * sc, 13 * sc, 20); c.drawPath(g, fillp(C(RICE))); c.drawPath(g, strokep(C("#8a7a68"), 2.6 * sc)); c.drawPath(ell(ex - 2 * sc, ey - 4 * sc, 2.5 * sc, 5 * sc, 20), fillp(C("#ffffff")))
    else: c.drawPath(oval(ex, ey, rx, ry), ink)

def _face(c, F, expr, mouth, who, sz):
    eyes, brows, mth = EXPRS.get(expr, EXPRS["neutral"])
    if mouth: mth = mouth
    ink = fillp(INK); lw = 4.6
    # eyes: the cast's upright ovals; the far eye a touch narrower (head in three-quarter)
    for (ex, ey, k) in ((20, -14, 1.0), (54, -20, .8)): _eye(c, ex, ey, k, eyes, expr)
    # brows
    for (bx, by, k, sgn) in ((20, -38, 1.0, -1), (54, -42, .8, 1)):
        w_ = 10 * k
        if brows == "flat": pts = [(bx - w_, by), (bx + w_, by)]
        elif brows == "up": pts = [(bx - w_, by - 2), (bx, by - 8), (bx + w_, by - 4)]
        elif brows == "sad": pts = [(bx - w_, by + (4 if sgn < 0 else -6)), (bx + w_, by + (-6 if sgn < 0 else 4))]       # inner ends high
        else: pts = [(bx - w_, by + (-6 if sgn < 0 else 4)), (bx + w_, by + (4 if sgn < 0 else -6))]                     # angry: inner ends low
        ink_line(c, pts, 5.2)
    # nose and buck teeth
    c.drawCircle(102, 8, 11, fillp(C(NOSE))); c.drawCircle(102, 8, 11, strokep(INK, 3.4)); c.drawCircle(98, 4, 3.4, fillp(C("#ffffff", 200)))
    mx, my = 74, 30
    teeth = lambda y0=0: (c.drawPath(rect(mx + 6, my - 2 + y0, mx + 14, my + 10 + y0, 2), fillp(C("#fbf6ea"))), c.drawPath(rect(mx + 6, my - 2 + y0, mx + 14, my + 10 + y0, 2), strokep(INK, 2.4)),
                              c.drawPath(rect(mx + 14, my - 2 + y0, mx + 22, my + 10 + y0, 2), fillp(C("#fbf6ea"))), c.drawPath(rect(mx + 14, my - 2 + y0, mx + 22, my + 10 + y0, 2), strokep(INK, 2.4)))
    dark_m = C("#5a2a34"); tongue = C("#e2848c")
    def opening(path, tng=True):
        c.drawPath(path, fillp(dark_m)); c.save(); c.clipPath(path, doAntiAlias=True)
        if tng: c.drawPath(oval(mx + 6, my + 30, 22, 12), fillp(tongue))
        c.restore(); c.drawPath(path, strokep(INK, 3.6))
    if mth == "m": ink_line(c, [(mx - 16, my + 2), (mx + 2, my + 6), (mx + 22, my + 2)], lw); teeth(4)
    elif mth == "smile": ink_line(c, [(mx - 22, my - 4), (mx, my + 10), (mx + 24, my - 2)], lw); teeth(6)
    elif mth == "smirk": ink_line(c, [(mx - 16, my + 4), (mx + 4, my + 6), (mx + 24, my - 6)], lw); teeth(4)
    elif mth == "frown": ink_line(c, [(mx - 16, my + 10), (mx + 2, my + 2), (mx + 22, my + 10)], lw)
    elif mth == "wobble": ink_line(c, [(mx - 18, my + 8), (mx - 8, my + 3), (mx + 2, my + 8), (mx + 12, my + 3), (mx + 22, my + 8)], 4.2)
    elif mth == "a": opening(smooth([(mx - 14, my), (mx + 22, my - 2), (mx + 16, my + 30), (mx - 6, my + 30)], k=.25)); teeth()
    elif mth == "o": opening(oval(mx + 4, my + 12, 11, 14), False)
    elif mth == "e": opening(smooth([(mx - 20, my), (mx + 26, my - 2), (mx + 22, my + 14), (mx - 16, my + 14)], k=.25), False); teeth()
    elif mth == "f": ink_line(c, [(mx - 16, my + 10), (mx + 22, my + 10)], lw); teeth(2)
    elif mth == "laugh": opening(smooth([(mx - 26, my - 4), (mx + 30, my - 6), (mx + 20, my + 40), (mx - 14, my + 40)], k=.3)); teeth()
    elif mth == "scream": opening(oval(mx + 2, my + 20, 18, 26)); teeth()
    elif mth == "pant": opening(smooth([(mx - 12, my + 2), (mx + 20, my), (mx + 16, my + 22), (mx - 6, my + 22)], k=.25)); c.drawPath(oval(mx + 4, my + 34, 9, 14), fillp(tongue)); c.drawPath(oval(mx + 4, my + 34, 9, 14), strokep(INK, 3)); teeth()
    elif mth == "grit": c.drawPath(rect(mx - 16, my - 2, mx + 24, my + 12, 5), fillp(C("#fbf6ea"))); c.drawPath(rect(mx - 16, my - 2, mx + 24, my + 12, 5), strokep(INK, 3.4)); ink_line(c, [(mx - 16, my + 5), (mx + 24, my + 5)], 2.4)
    elif mth == "chew": c.drawPath(oval(mx + 4, my + 8, 14, 9), fillp(dark_m)); c.drawPath(oval(mx + 4, my + 8, 14, 9), strokep(INK, 3.4)); teeth(-2)
    elif mth == "chew_b": c.drawPath(oval(mx - 8, my + 6, 22, 14), fillp(C(sz.get("fur_c", "#b08a70"), 120))); ink_line(c, [(mx - 10, my + 6), (mx + 6, my + 9), (mx + 20, my + 5)], lw); teeth(6)
    # cheek and whiskers
    if expr in ("happy", "laugh", "eat", "smug"): c.drawPath(oval(28, 14, 14, 7), fillp(C("#f0a0a4", 150), 3))
    for k, (dy, ang) in enumerate(((-4, -12), (4, 0), (12, 12))):
        a = math.radians(ang); x0, y0 = 88, 14 + dy
        if who == "friend" and k == 0: ink_line(c, [(x0, y0), (x0 + 36 * math.cos(a), y0 + 36 * math.sin(a) - 3), (x0 + 50, y0 + 14)], 2.2, C("#4a3a40")); continue   # the bent whisker
        ink_line(c, [(x0, y0), (x0 + 40 * math.cos(a), y0 + 40 * math.sin(a) - 3), (x0 + 74 * math.cos(a), y0 + 74 * math.sin(a))], 2.2, C("#4a3a40"))

def rat(c, x, y, s=1.0, face=1, pose="stand", size="lean", expr="neutral", mouth=None, who="hero", rot=0.0, grain=None, line=1.0, shadow=True, ears="up"):
    P = POSES[pose]; sz = dict(SIZE[size]); col = FUR[who]
    if ears == "flat": sz["droop"] = 1.6
    if who == "friend": sz["rx"] *= .94; sz["ry"] *= .92
    fur, dk, belly = col["fur"], col["dark"], col["belly"]
    bx, by, rxm, rym, btilt = P["body"]; rx, ry = sz["rx"] * rxm, sz["ry"] * rym
    if P.get("curl"): rx, ry = 120 * rxm * (sz["rx"] / 122), 60 * rym * (sz["ry"] / 50) ** .6
    R_ = P.get("rot", 0.0) + rot
    old = D.LIGHT[0]; lx, ly = old; lx *= face; L2 = rot_pt((lx, ly), -R_); D.LIGHT[0] = L2
    lift = ry - 50 if not (P.get("back") or P.get("curl") or pose in ("land", "collapse", "sit_eat", "sit")) else 0     # a fatter body sits higher on its legs
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if shadow and not R_: c.drawPath(oval(0, 4, rx * 1.3 + 30, 18), fillp(C("#1e1210", 80), 3))
    if R_: c.translate(bx, by); c.rotate(R_); c.translate(-bx, -by)
    if lift: c.translate(0, -lift * .5)
    from doodle import OUT, INN
    ol = Group.__init__.__defaults__[1] * line; il = Group.__init__.__defaults__[2] * line
    lw = sz["leg"]
    belly_dn = sz["belly"] if not P.get("back") else -sz["belly"]
    farc = hexmix(fur, "#1a1010", .22)
    # far legs and tail (behind the body)
    gb = Group(out=ol * .9, inn=il)
    def leg_paths(pts, front, far):
        w0 = (30 if front else 46) * lw; w1 = (12 if front else 15) * lw
        if front:
            lg = taper(pts[:-1] + [pts[-1]], w0, w1); paw = oval(pts[-1][0] + 6, pts[-1][1] - 2, 13 * lw + 2, 8 * lw + 2)
        else:
            lg = union(oval(pts[0][0], pts[0][1] + 6, 44 * lw, 50 * lw), taper(pts[:3], 30 * lw, 15 * lw)); paw = taper(pts[2:], 15 * lw, 12 * lw)
        return lg, paw
    tail = taper(P["tail"], 22 * (1 + (sz["ry"] - 50) / 160), 4)
    def tail_rings(cc):
        mm = skia.PathMeasure(smooth(P["tail"], False), False); Lt = mm.getLength()
        for k in range(1, 16):
            pos, tan = mm.getPosTan(Lt * k / 16); hw = (22 + (4 - 22) * k / 16) / 2 * .8
            cc.drawLine(pos.x() - tan.y() * hw, pos.y() + tan.x() * hw, pos.x() + tan.y() * hw, pos.y() - tan.x() * hw, strokep(C(PINK_D), 1.8))
    if len(P["hind"]) > 1: lg, paw = leg_paths(P["hind"][1], False, True); gb.part(paw, C(hexmix(PINK, "#402020", .2)), C(PINK_D), 4, .6); gb.part(lg, C(farc), C(dk), 10, .7)
    if len(P["front"]) > 1: lg, paw = leg_paths(P["front"][1], True, True); gb.part(lg, C(farc), C(dk), 6, .7); gb.part(paw, C(hexmix(PINK, "#402020", .2)), C(PINK_D), 3, .6)
    if not P.get("curl"): gb.part(tail, C(PINK), C(PINK_D), 6, .7, after=tail_rings)
    gb.draw(c)
    # the body
    g = Group(out=ol, inn=il)
    tilt = btilt
    if P.get("curl"):
        body = union(ell(bx, by, rx, ry, 0), ell(bx - 30, by + 20, rx * .9, ry * .8, 0))
    else:
        ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        def bp(u, v): return (bx + u * ca - v * sa, by + u * sa + v * ca)
        back_arch = 10 if pose not in ("land", "collapse") else 0
        pts = [bp(rx * 1.02, -ry * .1), bp(rx * .7, -ry * .82), bp(rx * .1, -ry * 1.0 - back_arch), bp(-rx * .55, -ry * 1.02 - back_arch * 1.2), bp(-rx * 1.0, -ry * .4),
               bp(-rx * .98, ry * .5), bp(-rx * .5, ry * .96 + belly_dn * .4), bp(rx * .05, ry * .98 + belly_dn), bp(rx * .6, ry * .7 + belly_dn * .3)]
        body = smooth(pts, k=.2)
    def body_det(cc):
        bc = C(belly)
        if P.get("curl"): cc.drawPath(ell(bx + rx * .35, by + ry * .5, rx * .45, ry * .45), fillp(bc))
        elif P.get("back"): cc.drawPath(ell(bx + rx * .1, by - ry * .55, rx * .8, ry * .55), fillp(bc))
        else:
            ca_, sa_ = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
            cx_, cy_ = bx + rx * .15 * ca_ - ry * .7 * sa_, by + rx * .15 * sa_ + ry * .7 * ca_ + belly_dn * .6
            cc.drawPath(ell(cx_, cy_, rx * .72, ry * .5 + belly_dn * .5, tilt), fillp(bc))
            if col["blaze"]: cc.drawPath(ell(bx + rx * .85 * ca_, by + rx * .85 * sa_ + ry * .3, rx * .26, ry * .55, tilt), fillp(C(col["blaze"])))
        r_ = random.Random(3)                                                    # a few fur strokes in the shadow tone, along the back
        for k in range(6):
            u = -rx * .7 + k * rx * .28; v = -ry * .55 + r_.uniform(-6, 6)
            p0 = (bx + u * math.cos(math.radians(tilt)) - v * math.sin(math.radians(tilt)), by + u * math.sin(math.radians(tilt)) + v * math.cos(math.radians(tilt)))
            if P.get("back"): p0 = (p0[0], 2 * by - p0[1])
            ink_line(cc, [p0, (p0[0] - 16, p0[1] + 10)], 3, C(dk))
        if sz["ribs"] and not P.get("curl"):
            for k in range(3):
                u = rx * (.05 + k * .16); ink_line(cc, [(bx + u, by - ry * .1), (bx + u - 8, by + ry * .35)], 3, C(dk))
    g.part(body, C(fur), C(dk), 26, .8, grad=skia.Color(30, 16, 10, 50), after=body_det)
    # the near hind leg (haunch) and the near front leg over the body
    if P["hind"]:
        lg, paw = leg_paths(P["hind"][0], False, False); g.part(lg, C(fur), C(dk), 14, .7); g.part(paw, C(PINK), C(PINK_D), 4, .6,
            after=lambda cc, q=P["hind"][0][-1]: [ink_line(cc, [(q[0] + 8 + 6 * k, q[1] - 4), (q[0] + 12 + 6 * k, q[1] + 2)], 2, C(PINK_D)) for k in range(3)])
    g.draw(c)
    # the head
    hx, hy, hang = P["head"]; hs = sz["head"]
    if lift: pass
    gh = Group(out=ol, inn=il)
    m = skia.Matrix(); m.setTranslate(hx, hy); m.preRotate(hang); m.preScale(hs, hs)
    def T(p): q = skia.Path(p); q.transform(m); return q
    headp, far_ear, near_ear, ear_in = _head(c, None, face, sz, expr, mouth, who, sz["droop"], ol)
    if who == "hero": near_ear = minus(near_ear, oval(-54, -82, 10, 10))                         # the hero's ear notch (in every rat shot)
    ge = Group(out=ol * .9, inn=il); ge.part(T(far_ear), C(hexmix(fur, "#1a1010", .2)), C(dk), 6, .6, after=lambda cc: cc.drawPath(T(oval(26, -54, 15, 17)), fillp(C(hexmix(EAR_IN, "#402020", .2))))); ge.draw(c)
    def head_det(cc):
        cc.save(); cc.concat(m)
        cc.drawPath(smooth([(14, 10), (60, 6), (98, 20), (70, 42), (20, 40)], k=.25), fillp(C(belly, 200)))                   # the pale muzzle
        if col["blaze"]: cc.drawPath(smooth([(-6, -50), (16, -52), (60, -14), (90, 14), (40, 30), (10, -10)], k=.25), fillp(C(col["blaze"])))
        cc.restore()
    gh.part(T(headp), C(fur), C(dk), 16, .7, after=head_det)
    gh.part(T(near_ear), C(fur), C(dk), 8, .6, after=lambda cc: cc.drawPath(T(ear_in), fillp(C(EAR_IN))))
    gh.draw(c)
    c.save(); c.concat(m); _face(c, face, expr, mouth, who, sz); c.restore()
    # front leg near, over the chest (drawn after the head when the paws are at the mouth)
    gf = Group(out=ol, inn=il)
    if P["front"]:
        lg, paw = leg_paths(P["front"][0], True, False); gf.part(lg, C(fur), C(dk), 8, .7)
        gf.part(paw, C(PINK), C(PINK_D), 3, .6)
    if P.get("curl"): gf.part(tail, C(PINK), C(PINK_D), 6, .7, after=tail_rings)                         # curled up: the tail wraps round the front
    gf.draw(c)
    if P.get("grain") or grain:
        q = P["front"][0][-1]; rice_grain(c, q[0] + 10, q[1] - 12, 1.7, -70)
        lg, paw = leg_paths(P["front"][0], True, False); g2 = Group(out=ol, inn=il); g2.part(paw, C(PINK), C(PINK_D), 3, .6); g2.draw(c)
    if P.get("lines"):                                                            # slide: speed lines up the glass (he slides down)
        for k in range(4): ink_line(c, [(-60 + k * 70, -170 - (k % 2) * 30), (-60 + k * 70 + 0, -240 - (k % 2) * 30)], 4, C("#ffffff", 200))
    c.restore(); D.LIGHT[0] = old

def rat_layer(x, y, s=1.0, rim_dir=(0.4, 1), rim_col="#ffe6c0", k=.62, sat=.86, **kw):
    """the rat finished like the cast: drawn, warm line, muted, soft painted shade, rim light. Returns a BGRA numpy layer (1080x1920 unless w, h given)."""
    import deadlife_cu as K
    from deadlife import layer
    w, h = kw.pop("w", W), kw.pop("h", H)
    K.thin_lines(k); buf = layer(lambda c: rat(c, x, y, s, **kw), w, h); K.thin_lines(1.0)
    K.warm_ink(buf); K.mute(buf, sat); K.paint_shade(buf, (0.4, -1.0), .16, .06); K.big_rim(buf, rim_dir, rim_col, (3, 8), .8)
    return buf

# ============================================================ THE JAR
def _jar_shape(cx, base, w, h):
    """outline of the glass: straight walls, rounded bottom corners, a short shoulder into a wide neck, the thick rim. Returns paths and key ys."""
    hw = w / 2; neck = hw * .86; top = base - h; sh = top + 70
    body = smooth([(cx - hw, base - 40), (cx - hw, sh + 30), (cx - neck, sh - 10), (cx - neck, top + 20), (cx + neck, top + 20), (cx + neck, sh - 10), (cx + hw, sh + 30), (cx + hw, base - 40),
                   (cx + hw - 20, base), (cx - hw + 20, base)], k=.08)
    return body, top, sh, neck
def jar_side(c, cx, base, w=520, h=900, level=.8, part="all", tilt=.16, rice_col=RICE):
    """the jar from outside, a little from above. level 0..1 = rice height. part "back" (back wall + inside shade), "rice", "front" (front glass, rim,
    highlights), or "all". A rat inside goes between "rice" and "front"."""
    body, top, sh, neck = _jar_shape(cx, base, w, h); hw = w / 2
    ey = hw * tilt                                                                   # ellipse half-height for horizontal circles (seen from above)
    inner_bot = base - 30; inner_top = sh + 40
    ry_level = inner_bot - (inner_bot - inner_top) * level
    if part in ("all", "back"):
        c.drawPath(body, fillp(C("#cfe4e2", 70)))                                    # the glass tint
        c.drawPath(ell(cx, top + 24, neck - 10, ey * .86), fillp(C("#9ab4b4", 90)))     # the dark mouth (inside)
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawPath(ell(cx, sh + 30, hw - 14, ey), strokep(C("#ffffff", 70), 4))        # back edge of the shoulder
        for xx in (cx - hw * .55, cx + hw * .7): c.drawLine(xx, top + 40, xx, base - 30, strokep(C("#ffffff", 40), 8))
        c.restore()
    if part in ("all", "rice") and level > 0:
        c.save(); c.clipPath(body, doAntiAlias=True)
        rp = union(rect(cx - hw, ry_level, cx + hw, base + 10), ell(cx, ry_level, hw - 8, ey))
        c.drawPath(rp, fillp(C(hexmix(rice_col, "#c8b898", .35))))
        r_ = random.Random(int(level * 100) + 7)
        for k in range(int(900 * level * hw / 260) + 20):                            # grains packed against the glass, a soft outline
            gx = cx + r_.uniform(-hw + 10, hw - 10); gy = r_.uniform(ry_level + 6, base - 8)
            rice_grain(c, gx, gy, .9, r_.uniform(0, 180), r_.random() < .5)
            if r_.random() < .3: c.drawPath(ell(gx + 3, gy + 4, 9, 3, r_.uniform(0, 180)), fillp(C(RICE_D, 160)))
        top_e = ell(cx, ry_level, hw - 8, ey); c.drawPath(top_e, fillp(C(rice_col))); c.save(); c.clipPath(top_e, doAntiAlias=True)
        for k in range(int(140 * (hw / 260))):                                       # the grain texture on the top surface
            a = r_.uniform(0, 2 * math.pi); rr = math.sqrt(r_.random()); gx = cx + math.cos(a) * rr * (hw - 10); gy = ry_level + math.sin(a) * rr * ey
            rice_grain(c, gx, gy, .8, r_.uniform(0, 180), True)
        c.drawPath(ell(cx + hw * .3, ry_level + ey * .4, hw * .7, ey * .7), fillp(C("#8a7a68", 40), 10)); c.restore()
        c.drawPath(top_e, strokep(C("#b8ad98"), 3))
        c.restore()
    if part in ("all", "front"):
        c.save(); c.clipPath(body, doAntiAlias=True)
        c.drawPath(ell(cx, base - 34, hw - 6, ey), strokep(C("#ffffff", 90), 5))      # the bottom ring
        c.drawPath(rect(cx - hw + 26, sh + 50, cx - hw + 58, base - 60, 16), fillp(C("#ffffff", 120)))         # the long highlight, left
        c.drawPath(rect(cx - hw + 70, sh + 80, cx - hw + 80, base - 120, 5), fillp(C("#ffffff", 80)))
        c.drawPath(rect(cx + hw - 50, sh + 60, cx + hw - 36, base - 90, 7), fillp(C("#ffffff", 90)))           # the thin one, right
        c.drawRect(skia.Rect.MakeLTRB(cx + hw - 30, top, cx + hw, base), fillp(C("#3a5a5c", 40), 6))           # the dark edge of the far side
        c.restore()
        c.drawPath(body, strokep(C("#6f8e8e"), 6)); c.drawPath(body, strokep(C("#ffffff", 120), 2))
        rim = union(ell(cx, top + 18, neck + 16, ey + 14), rect(cx - neck - 16, top + 18, cx + neck + 16, top + 40, 10), ell(cx, top + 40, neck + 16, ey + 14))
        rim_hole = ell(cx, top + 18, neck - 8, ey * .8)
        rimp = minus(rim, rim_hole)
        c.drawPath(rimp, fillp(C("#d7ecea", 200))); c.drawPath(rimp, strokep(C("#5f7e7e"), 6))
        c.drawPath(ell(cx - neck * .45, top + 10, neck * .35, 5), fillp(C("#ffffff", 220)))                  # the rim's glint
        c.drawPath(ell(cx + neck * .6, top + 44, neck * .2, 4), fillp(C("#ffffff", 160)))
    return dict(top=top, rim_y=top + 18, level_y=ry_level, inner_top=inner_top, inner_bot=inner_bot, hw=hw, neck=neck, ey=ey)

def jar_top(c, cx, cy, r=420, level=.8):
    """looking straight down into the jar: the thick rim ring, the glass wall falling away in perspective, the rice disc (bigger when fuller)"""
    rr = r * (.3 + .62 * level) if level > 0 else r * .26
    c.drawCircle(cx, cy, r + 34, fillp(C("#1a1418", 90), 12))
    c.drawCircle(cx, cy, r, fillp(C("#9fbcbc")))
    c.drawCircle(cx, cy, r, skia.Paint(Shader=skia.GradientShader.MakeRadial((cx, cy), r, [C("#2a3a3c"), C("#5a7a7a"), C("#b8d4d2")], [rr / r, (rr / r + 1) / 2, 1])))
    for k in range(12):                                                              # vertical reflections on the wall, radial from above
        a = k * math.pi / 6 + .2; w_ = 7 if k % 3 else 14
        c.drawLine(cx + math.cos(a) * (rr + 10), cy + math.sin(a) * (rr + 10), cx + math.cos(a) * (r - 10), cy + math.sin(a) * (r - 10), strokep(C("#ffffff", 50 if k % 3 else 90), w_))
    if level > 0:
        c.drawCircle(cx, cy, rr, fillp(C(RICE))); c.save(); c.clipPath(oval(cx, cy, rr, rr), doAntiAlias=True)
        r_ = random.Random(11)
        for k in range(int(500 * (rr / 300) ** 2)):
            a = r_.uniform(0, 2 * math.pi); d = math.sqrt(r_.random()) * rr; rice_grain(c, cx + math.cos(a) * d, cy + math.sin(a) * d, .9 * rr / 300 + .3, r_.uniform(0, 180))
        c.drawCircle(cx + rr * .3, cy + rr * .3, rr, fillp(C("#5a4a40", 50), 30)); c.restore()
        c.drawCircle(cx, cy, rr, strokep(C("#5a6a6a"), 4))
    else:
        c.drawCircle(cx, cy, rr, fillp(C("#8aa6a6"))); c.drawCircle(cx - rr * .3, cy - rr * .3, rr * .3, fillp(C("#ffffff", 70), 10)); c.drawCircle(cx, cy, rr, strokep(C("#5a6a6a"), 4))
    ring = minus(oval(cx, cy, r + 26, r + 26), oval(cx, cy, r - 6, r - 6))
    c.drawPath(ring, fillp(C("#d8ecea"))); c.drawPath(ring, strokep(C("#5f7e7e"), 6))
    c.drawPath(minus(oval(cx, cy, r + 26, r + 26), oval(cx + 10, cy + 12, r + 20, r + 20)), fillp(C("#ffffff", 200)))    # the rim's lit edge
    c.drawArc(skia.Rect.MakeLTRB(cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), 200, 50, False, strokep(C("#ffffff"), 8))

def jar_inside(c, level=.8, sky="night", friend=False, cx=540, cy=560):
    """from the rice, looking up: the glass wall as a tunnel closing in toward the rim; through the rim a circle of ceiling or sky.
    The circle is bigger when the rice is high (the rim is near) and small when he is at the bottom."""
    rr = 120 + 360 * level                                                           # the opening's radius on screen
    vgrad(c, (0, 0, W, H), "#2c3e42", "#0e1416")
    for k in range(22):                                                              # the wall: vertical glass lines converging on the opening
        a = k / 22 * 2 * math.pi
        p0 = (cx + math.cos(a) * rr * 1.04, cy + math.sin(a) * rr * 1.04); p1 = (cx + math.cos(a) * 2200, cy + math.sin(a) * 2200)
        c.drawLine(*p0, *p1, strokep(C("#9ec4c4", 40 if k % 4 else 90), 10 if k % 4 else 22))
    for k, f in enumerate((1.35, 1.9, 2.8)):                                         # faint rings: the jar's shoulder and the room seen through the glass
        c.drawCircle(cx, cy, rr * f, strokep(C("#8ab0b0", 50 - k * 12), 14))
    c.drawCircle(cx, cy, rr * 2.2, fillp(C("#d8a860", 26), 60))                     # warm blur of the room through the glass
    c.save(); c.clipPath(oval(cx, cy, rr, rr), doAntiAlias=True)
    if sky == "night":
        vgrad(c, (cx - rr, cy - rr, cx + rr, cy + rr), "#2a3460", "#4a4a70"); c.drawCircle(cx + rr * .35, cy - rr * .3, rr * .16, fillp(C("#f4efd8"))); glow(c, cx + rr * .35, cy - rr * .3, rr * .5, "#c8d4ff", 90)
    elif sky == "day":
        vgrad(c, (cx - rr, cy - rr, cx + rr, cy + rr), "#f6ead2", "#e8d2b0"); glow(c, cx - rr * .2, cy - rr * .2, rr, "#fff6dc", 160)
        c.drawRect(skia.Rect.MakeLTRB(cx - rr, cy + rr * .2, cx + rr, cy + rr * .32), fillp(C("#c8a880")))   # a ceiling beam
    else:
        vgrad(c, (cx - rr, cy - rr, cx + rr, cy + rr), "#e8e0d0", "#c8beac"); c.drawCircle(cx, cy - rr * .1, rr * .2, fillp(C("#fff6dc"))); glow(c, cx, cy - rr * .1, rr * .7, "#fff0c8", 150)
    if friend:                                                                       # the friend peeks in over the rim (his body is behind the rim, outside)
        fs = .45 + .75 * level; rat(c, cx + rr * .62, cy - rr * .52, fs, face=-1, pose="peer", size="lean", expr="talk", who="friend", shadow=False)
    c.restore()
    ring = minus(oval(cx, cy, rr + 40, rr + 40), oval(cx, cy, rr, rr))
    c.drawPath(ring, fillp(C("#c8e0de"))); c.drawPath(ring, strokep(C("#3e5a5a"), 7)); c.drawArc(skia.Rect.MakeLTRB(cx - rr - 20, cy - rr - 20, cx + rr + 20, cy + rr + 20), 200, 70, False, strokep(C("#ffffff"), 9))
    c.drawPath(oval(cx, cy, rr + 40, rr + 40), strokep(C("#ffffff", 60), 3))

# ============================================================ THE PANTRY SHELF
def pantry(c, time="night", shelf_y=1560, window=True):
    """a pantry corner: plank wall, a deep wooden shelf in perspective (front edge at shelf_y), other jars, a tin, a sack, a small window.
    night: blue moonlight from the window (left), the room dark; day: warm sun through the window. The light layer is drawn by pantry_light."""
    night = time == "night"
    wall, wall_d = ("#4a4e66", "#33364a") if night else ("#d8c2a0", "#b89c78")
    vgrad(c, (0, 0, W, shelf_y), hexmix(wall, "#000000", .1), wall)
    for k in range(9):                                                               # vertical planks with a darker seam
        x = k * 128 + 20; c.drawLine(x, 0, x, shelf_y, strokep(C(wall_d), 7))
        for j in range(4): c.drawCircle(x + 64 + (j % 2) * 10, 120 + j * 300 + (k % 3) * 40, 4, fillp(C(wall_d)))
    if window:
        wx0, wy0, wx1, wy1 = 70, 260, 420, 760
        c.drawPath(rect(wx0 - 24, wy0 - 24, wx1 + 24, wy1 + 34, 6), fillp(C("#5a4030" if night else "#9a7048"))); c.drawPath(rect(wx0 - 24, wy0 - 24, wx1 + 24, wy1 + 34, 6), strokep(INK, 6))
        if night: vgrad(c, (wx0, wy0, wx1, wy1), "#1e2848", "#3a4a78"); c.drawCircle(320, 380, 46, fillp(C("#f4efd8"))); glow(c, 320, 380, 160, "#c8d4ff", 90)
        else: vgrad(c, (wx0, wy0, wx1, wy1), "#a8d4f0", "#eef6f8"); glow(c, 260, 330, 260, "#fff6dc", 160)
        c.drawLine((wx0 + wx1) / 2, wy0, (wx0 + wx1) / 2, wy1, strokep(C("#5a4030" if night else "#9a7048"), 14)); c.drawLine(wx0, (wy0 + wy1) / 2, wx1, (wy0 + wy1) / 2, strokep(C("#5a4030" if night else "#9a7048"), 14))
    # the upper shelf with other jars (far, smaller)
    sy2 = 1000
    c.drawPath(poly([(0, sy2 - 70), (W, sy2 - 90), (W, sy2), (0, sy2)]), fillp(C("#6a4a34" if night else "#b8885a")))
    c.drawPath(rect(0, sy2, W, sy2 + 30, 0), fillp(C("#4a3224" if night else "#8a6040"))); c.drawLine(0, sy2, W, sy2, strokep(INK, 6))
    for (x, w_, h_, fill) in ((560, 130, 200, "#c8a050"), (720, 110, 160, "#b0503a"), (870, 150, 230, "#e8e0c8")):
        b = rect(x - w_ / 2, sy2 - 30 - h_, x + w_ / 2, sy2 - 26, 22); c.drawPath(b, fillp(C(hexmix(fill, "#20283a", .45) if night else fill)))
        c.drawPath(rect(x - w_ / 2, sy2 - 30 - h_, x + w_ / 2, sy2 - 30 - h_ * .35, 22), fillp(C("#cfe4e2", 60)))
        c.drawPath(b, strokep(C("#3a3a44"), 5)); c.drawPath(rect(x - w_ / 2 - 6, sy2 - 46 - h_, x + w_ / 2 + 6, sy2 - 24 - h_, 6), fillp(C("#8a6a4a" if night else "#c89a6a")))
        c.drawPath(rect(x - w_ / 2 + 12, sy2 - 26 - h_ * .9, x - w_ / 2 + 22, sy2 - 46, 5), fillp(C("#ffffff", 90)))
    # the main shelf top in perspective, its front edge, the wall's shadow line
    top = poly([(-20, shelf_y - 150), (W + 20, shelf_y - 170), (W + 20, shelf_y), (-20, shelf_y)])
    c.drawPath(top, fillp(C("#7a5638" if night else "#c8965e")))
    for k in range(5): y_ = shelf_y - 150 + k * 32; c.drawLine(-20, y_, W + 20, y_ - 20 + k * 4, strokep(C("#5a3e28" if night else "#a8784a"), 4))
    c.drawPath(rect(-20, shelf_y, W + 20, shelf_y + 70, 0), fillp(C("#5a3a26" if night else "#9a6a40"))); c.drawLine(-20, shelf_y, W + 20, shelf_y, strokep(INK, 8))
    c.drawPath(rect(-20, shelf_y + 70, W + 20, H + 20, 0), fillp(C("#22202c" if night else "#7a6450")))    # below the shelf: dark
    # a tin and a sack at the back corner
    tb = rect(820, shelf_y - 330, 960, shelf_y - 140, 10); c.drawPath(tb, fillp(C("#8a3a34" if not night else "#4a2a34"))); c.drawPath(tb, strokep(INK, 6))
    c.drawPath(rect(820, shelf_y - 300, 960, shelf_y - 230, 0), fillp(C("#e8d8b0" if not night else "#7a7488")))
    sk = smooth([(40, shelf_y - 150), (60, shelf_y - 360), (120, shelf_y - 420), (200, shelf_y - 380), (230, shelf_y - 150)], k=.2)
    c.drawPath(sk, fillp(C("#c8aa78" if not night else "#5a5468"))); c.drawPath(sk, strokep(INK, 6))
    for k in range(3): ink_line(c, [(80 + k * 40, shelf_y - 330), (90 + k * 40, shelf_y - 180)], 4, C("#9a7a50" if not night else "#3e3a4a"))

def pantry_light(c, time="night"):
    """the light layer over the pantry (after the figures are placed under it in a scene, or over the place only): beam, glow, vignette"""
    if time == "night":
        beam(c, [(70, 200), (420, 200), (980, 1300), (380, 1300)], "#b8c8ff", 34, 40); glow(c, 600, 1000, 700, "#7080c0", 50)
    else:
        beam(c, [(70, 200), (420, 200), (1000, 1300), (360, 1300)], "#fff2c8", 60, 40); glow(c, 640, 1000, 700, "#ffd9a0", 70)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((540, 900), 1200, [C("#000000", 0), C("#000000", 0), C("#0a0610", 160)], [0, .55, 1])))

# ============================================================ THE RAT, front / back / top views (v2, 2026-12-06: the shots need them)
def _face_front(c, expr="neutral", mouth=None, who="hero", yaw=0.0, belly="#d8c2a8", fur="#9a7a62", sq=1.0, eyes_kind=None):
    """the rat's face seen from the front, head-local (head centre 0,0, cranium about 136 x 120). yaw -1..1 turns it a little (features slide)."""
    eyes, brows, mth = EXPRS.get(expr, EXPRS["neutral"])
    if mouth: mth = mouth
    if eyes_kind: eyes = eyes_kind
    o = yaw * 20; c.save(); c.scale(1, sq)
    c.drawPath(oval(o, 26, 44, 30), fillp(C(belly, 235)))                             # the pale muzzle
    for sx in (-1, 1):
        k = 1 - .25 * max(0, sx * -yaw) if yaw else 1.0
        _eye(c, o + sx * 30 * (1 - abs(yaw) * .15), -12, k * 1.08, eyes, expr, 1.15)
        bx, by, w_ = o + sx * 30, -42, 13
        if brows == "flat": pts = [(bx - w_, by), (bx + w_, by)]
        elif brows == "up": pts = [(bx - w_, by - 2), (bx, by - 9), (bx + w_, by - 2)]
        elif brows == "sad": pts = [(bx - sx * w_, by - 8), (bx + sx * w_, by + 4)]                                           # inner end high
        else: pts = [(bx - sx * w_, by + 6), (bx + sx * w_, by - 6)]                                                          # angry: inner end low
        ink_line(c, pts, 5.6)
        if expr in ("happy", "laugh", "eat", "smug", "bliss", "riceeyes", "biglaugh", "content", "chew_b"): c.drawPath(oval(o + sx * 46, 14, 13, 7), fillp(C("#f0a0a4", 150), 3))
    for sx in (-1, 1):                                                                # whiskers
        for k, a in enumerate((-14, 0, 14)):
            x0, y0 = o + sx * 26, 24 + k * 6; aa = math.radians(a)
            if who == "friend" and sx > 0 and k == 0: ink_line(c, [(x0, y0), (x0 + 40, y0 - 10), (x0 + 58, y0 + 12)], 2.4, C("#4a3a40")); continue
            ink_line(c, [(x0, y0), (x0 + sx * 50 * math.cos(aa), y0 + 50 * math.sin(aa) - 2), (x0 + sx * 96 * math.cos(aa), y0 + 96 * math.sin(aa))], 2.4, C("#4a3a40"))
    mx, my = o, 46
    dark_m = C("#5a2a34"); tongue = C("#e2848c")
    def teeth(dy=0):
        for x0 in (mx - 9, mx):
            r_ = rect(x0, 31 + dy, x0 + 9, 45 + dy, 2); c.drawPath(r_, fillp(C("#fbf6ea"))); c.drawPath(r_, strokep(INK, 2.6))
    def opening(path, tng=True):
        c.drawPath(path, fillp(dark_m)); c.save(); c.clipPath(path, doAntiAlias=True)
        if tng: c.drawPath(oval(mx, my + 26, 20, 11), fillp(tongue))
        c.restore(); c.drawPath(path, strokep(INK, 3.8))
    lw = 4.8
    if mth in ("m", "f"): ink_line(c, [(mx - 18, my - 2), (mx - 8, my + 3), (mx, my - 1), (mx + 8, my + 3), (mx + 18, my - 2)], lw); teeth(-2)
    elif mth == "smile": ink_line(c, [(mx - 24, my - 6), (mx - 10, my + 4), (mx, my), (mx + 10, my + 4), (mx + 24, my - 6)], lw); teeth(-2)
    elif mth == "smirk": ink_line(c, [(mx - 18, my), (mx, my + 1), (mx + 22, my - 8)], lw); teeth(-2)
    elif mth == "frown": ink_line(c, [(mx - 18, my + 8), (mx, my), (mx + 18, my + 8)], lw)
    elif mth == "wobble": ink_line(c, [(mx - 20, my + 6), (mx - 10, my + 1), (mx, my + 6), (mx + 10, my + 1), (mx + 20, my + 6)], 4.4)
    elif mth == "a": opening(smooth([(mx - 18, my - 2), (mx + 18, my - 2), (mx + 12, my + 30), (mx - 12, my + 30)], k=.25)); teeth(-4)
    elif mth == "o": opening(oval(mx, my + 10, 11, 14), False)
    elif mth == "e": opening(smooth([(mx - 24, my - 2), (mx + 24, my - 2), (mx + 20, my + 14), (mx - 20, my + 14)], k=.25), False); teeth(-4)
    elif mth == "laugh": opening(smooth([(mx - 30, my - 6), (mx + 30, my - 6), (mx + 20, my + 40), (mx - 20, my + 40)], k=.3)); teeth(-6)
    elif mth == "scream": opening(oval(mx, my + 18, 18, 26)); teeth(-6)
    elif mth == "pant": opening(smooth([(mx - 14, my), (mx + 14, my), (mx + 12, my + 22), (mx - 12, my + 22)], k=.25)); c.drawPath(oval(mx, my + 32, 9, 13), fillp(tongue)); c.drawPath(oval(mx, my + 32, 9, 13), strokep(INK, 3)); teeth(-4)
    elif mth == "grit": r_ = rect(mx - 22, my - 4, mx + 22, my + 12, 5); c.drawPath(r_, fillp(C("#fbf6ea"))); c.drawPath(r_, strokep(INK, 3.4)); ink_line(c, [(mx - 22, my + 4), (mx + 22, my + 4)], 2.4)
    elif mth == "chew": c.drawPath(oval(mx, my + 6, 14, 9), fillp(dark_m)); c.drawPath(oval(mx, my + 6, 14, 9), strokep(INK, 3.4)); teeth(-4)
    elif mth == "chew_b":
        for sx in (-1, 1): c.drawPath(oval(mx + sx * 38, my - 4, 22, 16), fillp(C(hexmix(belly, "#ffffff", .2))))         # cheeks puffed
        ink_line(c, [(mx - 14, my + 2), (mx, my + 6), (mx + 14, my + 2)], lw); teeth(-2)
    c.drawPath(oval(mx, 14, 14, 10), fillp(C(NOSE))); c.drawPath(oval(mx, 14, 14, 10), strokep(INK, 3.6)); c.drawCircle(mx - 4, 10, 3.6, fillp(C("#ffffff", 210)))
    c.restore()

def _ears_front(g, fur, dk, who, ears, yaw=0.0, back=False):
    """two big round ears on top (front or back view); ears 'up', 'flat' (pressed back and down), 'droop' (sad)"""
    o = -yaw * 6
    for sx in (-1, 1):
        if ears == "flat": e = ell(o + sx * 70, -30, 36, 22, sx * 30); ei = ell(o + sx * 70, -30, 24, 12, sx * 30)
        elif ears == "droop": e = ell(o + sx * 78, -6, 30, 40, sx * -28); ei = ell(o + sx * 80, -2, 18, 27, sx * -28)          # hanging down beside the head
        else: e = oval(o + sx * 54, -62, 36, 38); ei = oval(o + sx * 54, -60, 24, 26)
        nsx = 1 if back else -1                                                          # the notched ear (his right ear): left in front view, right from behind
        if who == "hero" and sx == nsx and ears == "up": e = minus(e, oval(o + sx * 84, -88, 11, 11))
        if not back: inner = lambda cc, ei=ei: cc.drawPath(ei, fillp(C(EAR_IN)))
        else: inner = lambda cc, ei=ei: cc.drawPath(moved(ei, 0, 10), fillp(C(hexmix(fur, "#000000", .12))))
        g.part(e, C(fur), C(dk), 8, .6, after=inner)

def _paw(g, x, y, r=14, ang=0, flat=False):
    """a rat's small pink hand: a palm and four short fingers (flat = spread on glass)"""
    p = oval(x, y, r * (1.1 if flat else .9), r * .8)
    toes = [oval(x + math.cos(math.radians(ang + a)) * r * (1.25 if flat else 1.0), y + math.sin(math.radians(ang + a)) * r * (1.25 if flat else 1.0), r * .36, r * .36) for a in (-70, -25, 20, 65)]
    g.part(union(p, *toes), C(PINK), C(PINK_D), 3, .6)

def rat_front(c, x, y, s=1.0, pose="sit", size="lean", expr="neutral", mouth=None, who="hero", yaw=0.0, rot=0.0, ears="up", line=1.0, eyes_kind=None, tail=None):
    """the rat facing the camera. (x, y) = the head centre. pose: sit (paws at the chest), hold (a grain at the mouth), cling (on the outside of the glass,
    paws spread, body hanging), press (pressed to the glass, paws up flat), head (head and shoulders only)."""
    sz = SIZE[size]; col = FUR[who]; fur, dk, belly = col["fur"], col["dark"], col["belly"]; hs = sz["head"]
    wb = sz["rx"] / 122 * (1 + (sz["ry"] - 50) / 120); lw = sz["leg"]
    ol = Group.__init__.__defaults__[1] * line; il = Group.__init__.__defaults__[2] * line
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    g = Group(out=ol, inn=il)
    tail_pts = {"sit": [(30, 230), (120, 250), (200, 236), (250, 200)], "hold": [(30, 230), (120, 250), (200, 236), (250, 200)],
                "cling": [(0, 270), (20, 360), (-10, 450), (20, 560)], "press": [(0, 280), (60, 340), (40, 420), (90, 480)], "head": None}[pose]
    if tail is not None: tail_pts = tail                                              # a tail path override (head-local), e.g. curled up out of the caption band
    if tail_pts: g.part(taper(tail_pts, 20, 5), C(PINK), C(PINK_D), 5, .6)
    if pose in ("sit", "hold"):
        for sx in (-1, 1): g.part(ell(sx * 52 * wb, 236, 30 * lw, 16), C(PINK), C(PINK_D), 4, .6)                           # hind feet
        body = smooth([(-46 * wb, 40), (46 * wb, 40), (78 * wb, 120), (92 * wb, 190), (70 * wb, 238), (-70 * wb, 238), (-92 * wb, 190), (-78 * wb, 120)], k=.2)
        for sx in (-1, 1): g.part(ell(sx * 70 * wb, 200, 34 * lw, 38), C(fur), C(dk), 10, .7)                              # haunches
    elif pose == "cling":
        for sx in (-1, 1): g.part(taper([(sx * 36, 230), (sx * 52, 290), (sx * 46, 330)], 26 * lw, 14 * lw), C(fur), C(dk), 6, .7); _paw(g, sx * 46, 338, 13, 90)
        body = smooth([(-44 * wb, 40), (44 * wb, 40), (66 * wb, 130), (54 * wb, 250), (0, 280), (-54 * wb, 250), (-66 * wb, 130)], k=.2)
    elif pose == "press":
        for sx in (-1, 1): g.part(taper([(sx * 46, 220), (sx * 80, 270), (sx * 86, 300)], 28 * lw, 16 * lw), C(fur), C(dk), 6, .7); _paw(g, sx * 88, 306, 15, 90, True)
        body = smooth([(-50 * wb, 40), (50 * wb, 40), (84 * wb, 130), (74 * wb, 240), (0, 270), (-74 * wb, 240), (-84 * wb, 130)], k=.2)
    else:
        body = smooth([(-60 * wb, 40), (60 * wb, 40), (100 * wb, 130), (110 * wb, 260), (-110 * wb, 260), (-100 * wb, 130)], k=.2)
    def bdet(cc):
        cc.drawPath(ell(0, 150 if pose != "head" else 170, 54 * wb, 92, 0), fillp(C(belly)))
        if col["blaze"]: cc.drawPath(ell(0, 80, 22 * wb, 50), fillp(C(col["blaze"])))
        if sz["ribs"]:
            for sx in (-1, 1):
                for k in range(3): ink_line(cc, [(sx * (30 + k * 4), 96 + k * 22), (sx * (54 + k * 3), 104 + k * 22)], 3, C(dk))
    g.part(body, C(fur), C(dk), 22, .8, grad=skia.Color(30, 16, 10, 50), after=bdet)
    g.draw(c)
    ga = Group(out=ol, inn=il)                                                          # front legs and paws over the body
    if pose == "sit":
        for sx in (-1, 1): ga.part(taper([(sx * 48 * wb, 70), (sx * 40 * wb, 108), (sx * 22, 122)], 28 * lw, 18 * lw), C(fur), C(dk), 6, .7); _paw(ga, sx * 20, 128, 13, 90)
    elif pose == "hold":
        for sx in (-1, 1): ga.part(taper([(sx * 50 * wb, 74), (sx * 46, 96), (sx * 24, 84)], 28 * lw, 18 * lw), C(fur), C(dk), 6, .7)
    elif pose == "cling":
        for sx in (-1, 1): ga.part(taper([(sx * 46 * wb, 76), (sx * 96, 84), (sx * 128, 70)], 28 * lw, 18 * lw), C(fur), C(dk), 6, .7); _paw(ga, sx * 140, 66, 15, -90 + sx * 60, True)
    elif pose == "press":
        for sx in (-1, 1): ga.part(taper([(sx * 50 * wb, 70), (sx * 90, 10), (sx * 104, -60)], 28 * lw, 18 * lw), C(fur), C(dk), 6, .7); _paw(ga, sx * 108, -74, 16, -90, True)
    ga.draw(c)
    gh = Group(out=ol, inn=il)
    c.save(); c.scale(hs, hs)
    _ears_front(gh, fur, dk, who, ears, yaw)
    head = union(oval(0, 0, 68, 60), oval(yaw * 14, 24, 52, 40))
    def hdet(cc):
        if col["blaze"]: cc.drawPath(smooth([(yaw * 20 - 12, -60), (yaw * 20 + 12, -60), (yaw * 20 + 26, 20), (yaw * 20 - 26, 20)], k=.3), fillp(C(col["blaze"])))
    gh.part(head, C(fur), C(dk), 14, .7, after=hdet); gh.draw(c)
    _face_front(c, expr, mouth, who, yaw, belly, fur, eyes_kind=eyes_kind)
    c.restore()
    if pose == "hold":                                                                  # paws up under the mouth holding the grain
        rice_grain(c, yaw * 20 * hs, 82 * hs, 2.0, 80)
        gp = Group(out=ol, inn=il)
        for sx in (-1, 1): _paw(gp, yaw * 20 * hs + sx * 16, 90 * hs, 14, -90 - sx * 60)
        gp.draw(c)
    c.restore()

def rat_back(c, x, y, s=1.0, pose="sit_up", size="lean", who="hero", rot=0.0, ears="up", line=1.0, k=0):
    """the rat from behind. (x, y) = the head centre. pose: sit_up (sitting, looking up at the rim), climb (on the glass, paws up; k=0/1 two drawings),
    head (the back of the head and ears only, e.g. from below)."""
    sz = SIZE[size]; col = FUR[who]; fur, dk = col["fur"], col["dark"]; hs = sz["head"]
    wb = sz["rx"] / 122 * (1 + (sz["ry"] - 50) / 120); lw = sz["leg"]
    ol = Group.__init__.__defaults__[1] * line; il = Group.__init__.__defaults__[2] * line
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    g = Group(out=ol, inn=il)
    if pose == "sit_up":
        body = smooth([(-50 * wb, 30), (50 * wb, 30), (84 * wb, 120), (96 * wb, 200), (76 * wb, 250), (-76 * wb, 250), (-96 * wb, 200), (-84 * wb, 120)], k=.2)
        for sx in (-1, 1): g.part(ell(sx * 60 * wb, 254, 30, 12), C(PINK), C(PINK_D), 4, .6)
    elif pose == "climb":
        up = (0, 1) if k == 0 else (1, 0)
        for i, sx in enumerate((-1, 1)):
            hy = -60 - 40 * up[i]; g.part(taper([(sx * 44 * wb, 50), (sx * 78, -10), (sx * 86, hy)], 26 * lw, 16 * lw), C(fur), C(dk), 6, .7); _paw(g, sx * 88, hy - 10, 14, -90, True)
            fy = 250 - 30 * up[1 - i]; g.part(taper([(sx * 50 * wb, 200), (sx * 70, fy - 20), (sx * 64, fy)], 34 * lw, 16 * lw), C(fur), C(dk), 6, .7); _paw(g, sx * 64, fy + 8, 13, 90, True)
        body = smooth([(-48 * wb, 30), (48 * wb, 30), (70 * wb, 130), (60 * wb, 240), (0, 260), (-60 * wb, 240), (-70 * wb, 130)], k=.2)
    else:
        body = smooth([(-60 * wb, 30), (60 * wb, 30), (110 * wb, 140), (120 * wb, 300), (-120 * wb, 300), (-110 * wb, 140)], k=.2)
    tail = {"sit_up": [(20, 240), (110, 262), (200, 250), (260, 210)], "climb": [(0, 250), (-20, 330), (10, 420), (-20, 500)], "head": None}[pose]
    def bdet(cc):
        ink_line(cc, [(0, 50), (2, 120), (-2, 200)], 4, C(dk))                          # the spine
        for j in range(5): ink_line(cc, [(-40 + j * 20, 90 + (j % 2) * 30), (-48 + j * 20, 104 + (j % 2) * 30)], 3, C(dk))
    g.part(body, C(fur), C(dk), 22, .8, grad=skia.Color(30, 16, 10, 50), after=bdet)
    if tail: g.part(taper(tail, 20, 5), C(PINK), C(PINK_D), 5, .6)
    g.draw(c)
    gh = Group(out=ol, inn=il); c.save(); c.scale(hs, hs)
    _ears_front(gh, fur, dk, who, ears, back=True)
    gh.part(oval(0, 0, 66, 60), C(fur), C(dk), 14, .7, after=lambda cc: [ink_line(cc, [(-20 + j * 20, -40 + (j % 2) * 10), (-24 + j * 20, -26 + (j % 2) * 10)], 3, C(dk)) for j in range(3)])
    gh.draw(c)
    for sx in (-1, 1):                                                                  # whisker tips past the cheeks
        for j in range(2): ink_line(c, [(sx * 60, 30 + j * 8), (sx * 96, 22 + j * 14)], 2.4, C("#4a3a40"))
    c.restore(); c.restore()

def rat_top(c, x, y, s=1.0, pose="munch", size="lean", expr="neutral", mouth=None, who="hero", rot=0.0, k=0, line=1.0, eyes_kind=None, ears="up", sweep=None):
    """the rat seen from above (head toward -y before rot). (x, y) = the body centre.
    pose: munch (sitting up, grain at the mouth), curl (asleep in a ball), back (lying on his back, face up; k = 0/1/2 the rice-angel sweep),
    spread (belly-down spread-eagled, face turned up at us), under (falling, seen from below: belly, legs out), wave (on his back waving a grain)"""
    if sweep is not None: k = sweep                                                 # the sweep index under its own name (view_layer uses k for line weight)
    sz = SIZE[size]; col = FUR[who]; fur, dk, belly = col["fur"], col["dark"], col["belly"]; hs = sz["head"]
    wb = sz["rx"] / 122 * (1 + (sz["ry"] - 50) / 120); lw = sz["leg"]
    ol = Group.__init__.__defaults__[1] * line; il = Group.__init__.__defaults__[2] * line
    old = D.LIGHT[0]; D.LIGHT[0] = rot_pt(old, -rot)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    g = Group(out=ol, inn=il)
    face_up = pose in ("back", "under", "spread", "wave")
    belly_show = pose in ("back", "under", "wave")
    if pose == "munch":
        g.part(taper([(0, 80), (40, 170), (130, 210), (220, 190)], 20, 5), C(PINK), C(PINK_D), 5, .6)
        for sx in (-1, 1): g.part(ell(sx * 60 * wb, 70, 22, 34), C(PINK), C(PINK_D), 4, .6)
        body = ell(0, 10, 82 * wb, 92 * (1 + (wb - 1) * .5)); hpos = (0, -88)
    elif pose == "curl":
        g.part(taper([(-40, 80), (-110, 40), (-110, -60), (-40, -110), (40, -116)], 20, 5), C(PINK), C(PINK_D), 5, .6)
        body = oval(0, 0, 100 * wb, 96 * wb); hpos = (40, -40)
    else:
        sweep = (0, 22, 44)[k % 3]
        tail = [(0, 120), (20, 220), (-30, 320), (10, 420)] if pose != "under" else [(0, 120), (60, 200), (130, 220), (200, 180)]
        g.part(taper(tail, 20, 5), C(PINK), C(PINK_D), 5, .6)
        for sx in (-1, 1):                                                             # hind legs out
            if pose == "back": continue                                               # (back: legs tucked, drawn over the belly below)
            a = math.radians(40 + sweep * .6); hx_, hy_ = sx * 50 * wb, 80
            ex_, ey_ = hx_ + sx * math.cos(a) * 120, hy_ + math.sin(a) * 110
            g.part(taper([(hx_, hy_), ((hx_ + ex_) / 2, (hy_ + ey_) / 2 + 6), (ex_, ey_)], 40 * lw, 18 * lw), C(fur), C(dk), 8, .7)
            g.part(ell(ex_ + sx * 8, ey_ + 14, 16, 26, sx * -20), C(PINK), C(PINK_D), 4, .6)
        body = ell(0, 10, 76 * wb, 116 * (1 + (wb - 1) * .4)); hpos = (0, -136)
    def bdet(cc):
        if belly_show: cc.drawPath(ell(0, 20, 54 * wb, 86), fillp(C(belly)))
        else:
            ink_line(cc, [(0, -60), (2, 0), (-2, 60)], 4, C(dk))
            for j in range(4): ink_line(cc, [(-34 + j * 22, -20 + (j % 2) * 40), (-40 + j * 22, -6 + (j % 2) * 40)], 3, C(dk))
        if col["blaze"] and belly_show: cc.drawPath(ell(0, -60, 20, 40), fillp(C(col["blaze"])))
    g.part(body, C(fur), C(dk), 20, .8, after=bdet)
    g.draw(c)
    ga = Group(out=ol, inn=il)
    if pose == "back":                                                                 # lazy on his back: knees up and bent, feet together
        for sx in (-1, 1):
            hip, knee, foot = (sx * 50 * wb, 92), (sx * 70 * wb, 46), (sx * 20, 128)
            ga.part(taper([hip, knee], 44 * lw, 34 * lw), C(fur), C(dk), 8, .7)
            ga.part(taper([knee, ((knee[0] + foot[0]) / 2 + sx * 8, (knee[1] + foot[1]) / 2), foot], 30 * lw, 18 * lw), C(fur), C(dk), 7, .7)
            ga.part(ell(foot[0] + sx * 4, foot[1] + 16, 15, 24, sx * 15), C(PINK), C(PINK_D), 4, .6)
    if face_up:
        sweep = (0, 30, 60)[k % 3]; L_ = 150 if pose == "back" else 110; W_ = 1.35 if pose == "back" else 1.0
        for sx in (-1, 1):
            if pose == "wave" and sx > 0: pts = [(sx * 52 * wb, -70), (sx * 96, -120), (sx * 110, -190)]
            else:
                a = math.radians(-90 + sx * (40 + sweep) if pose == "back" else -90 - sx * (50 + sweep)); pts = [(sx * 52 * wb, -70), (sx * 52 * wb + math.cos(a) * L_ * .55, -70 + math.sin(a) * L_ * .55), (sx * 52 * wb + math.cos(a) * L_, -70 + math.sin(a) * L_)]
            ga.part(taper(pts, 28 * lw * W_, 16 * lw * W_), C(fur), C(dk), 6, .7); _paw(ga, pts[-1][0], pts[-1][1], 14 * W_, math.degrees(math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0])), True)
    elif pose == "munch":
        for sx in (-1, 1): ga.part(taper([(sx * 50 * wb, -40), (sx * 40, -100), (sx * 16, -130)], 24 * lw, 16 * lw), C(fur), C(dk), 6, .7)
    ga.draw(c)
    if pose == "wave": rice_grain(c, 110, -214, 2.0, 70)
    hx, hy = hpos
    c.save(); c.translate(hx, hy)
    if pose == "curl": c.rotate(40)
    c.scale(hs, hs)
    gh = Group(out=ol, inn=il)
    if face_up:
        _ears_front(gh, fur, dk, who, "flat" if pose == "under" else ears)
        gh.part(union(oval(0, 0, 68, 60), oval(0, 24, 52, 40)), C(fur), C(dk), 14, .7); gh.draw(c)
        _face_front(c, expr, mouth, who, 0.0, belly, fur, sq=.92, eyes_kind=eyes_kind)
    else:
        for sx in (-1, 1):
            e = oval(sx * 44, 30 if pose != "curl" else 20, 30, 26); gh.part(e, C(fur), C(dk), 6, .6, after=lambda cc, sx=sx: cc.drawPath(oval(sx * 44, 32, 18, 14), fillp(C(EAR_IN))))
        hd = union(oval(0, 0, 54, 60), smooth([(-30, -30), (30, -30), (14, -96), (0, -108), (-14, -96)], k=.3))
        def hdet(cc):
            eyes, brows, mth = EXPRS.get(expr, EXPRS["neutral"])
            if eyes_kind: eyes = eyes_kind
            for sx in (-1, 1): _eye(cc, sx * 28, -36, .8, "closed" if pose == "curl" else eyes, expr, .9)
            cc.drawPath(oval(0, -104, 11, 9), fillp(C(NOSE))); cc.drawPath(oval(0, -104, 11, 9), strokep(INK, 3))
            for sx in (-1, 1):
                for j in range(3): ink_line(cc, [(sx * 10, -92 + j * 6), (sx * 70, -110 + j * 16)], 2.2, C("#4a3a40"))
        gh.part(hd, C(fur), C(dk), 12, .7, after=hdet); gh.draw(c)
        if pose == "munch":
            rice_grain(c, 0, -122, 1.8, 0); gp = Group(out=ol, inn=il)
            for sx in (-1, 1): _paw(gp, sx * 14, -116, 11, -90)
            gp.draw(c)
    c.restore()
    c.restore(); D.LIGHT[0] = old

def view_layer(fn, x, y, s=1.0, rim_dir=(0.4, 1), rim_col="#ffe6c0", k=.62, sat=.86, w=W, h=H, shade=.16, **kw):
    """any rat view finished like the cast (warm ink, muted, soft shade, rim light) -> BGRA numpy"""
    import deadlife_cu as K
    from deadlife import layer
    K.thin_lines(k); buf = layer(lambda c: fn(c, x, y, s, **kw), w, h); K.thin_lines(1.0)
    K.warm_ink(buf); K.mute(buf, sat); K.paint_shade(buf, (0.4, -1.0), shade, .06)
    if rim_col: K.big_rim(buf, rim_dir, rim_col, (3, 8), .8)
    return buf

# ============================================================ THE JAR, v2 additions: level marks, label, lid, jar_up / jar_down templates, calm rice
MARKS = (("FULL", 1.0), ("3/4", .75), ("1/2", .5), ("1/4", .25))
def level_y(base, h, level):
    """the y of a rice level on a jar_side(cx, base, w, h): inner bottom base-30 .. inner top (shoulder + 40)"""
    top = base - h; sh = top + 70; inner_bot = base - 30; inner_top = sh + 40
    return inner_bot - (inner_bot - inner_top) * level
def jar_marks(c, cx, base, w, h, size=None, label=True, side=-1, col="#ffffff", only=None):
    """the printed level marks on the front glass (white ticks and FULL / 3/4 / 1/2 / 1/4 beside them) and the paper RICE label"""
    import gags
    hw = w / 2; fs = size or max(26, w * .085)
    for txt, lv in MARKS:
        if only and txt not in only: continue
        yy = level_y(base, h, lv); x0 = cx + side * (hw - 12); x1 = x0 - side * hw * .2
        c.drawLine(x0, yy, x1, yy, strokep(C("#2a3a3c", 120), max(4, fs * .14) + 4)); c.drawLine(x0, yy, x1, yy, strokep(C(col, 235), max(4, fs * .14)))
        tw = gags.letter(skia.Surface(4, 4).getCanvas(), txt, 0, 0, fs, fn=gags.F_BLACK, drop=False)
        tx = x1 - side * 14 + (tw / 2 if side < 0 else -tw / 2)
        gags.letter(c, txt, tx, yy + fs * .36, fs, fill=col, edge="#3a4a4e", ew=fs * .12, fn=gags.F_BLACK, drop=False)
    if label:
        ly = level_y(base, h, .13); lh = h * .1
        lb = rect(cx - hw * .55, ly - lh / 2, cx + hw * .55, ly + lh / 2, 10); c.drawPath(lb, fillp(C("#efe2c0"))); c.drawPath(lb, strokep(C("#6a5038"), 5))
        c.drawPath(rect(cx - hw * .55 + 10, ly - lh / 2 + 8, cx + hw * .55 - 10, ly + lh / 2 - 8, 6), strokep(C("#b0603a"), 3))
        gags.letter(c, "RICE", cx, ly + lh * .2, lh * .55, fill="#8a3a2a", edge="#efe2c0", ew=1, fn=gags.F_BLACK, drop=False)
def jar_lid(c, x, y, s=1.0, tilt=.32, col="#c9a860"):
    """the jar's round tin lid lying on the shelf (a disc seen from above at an angle, with its knurled band): (x, y) = the centre of its top"""
    rx, ry = 150 * s, 150 * s * tilt; band = 34 * s
    side = union(ell(x, y + band, rx, ry), rect(x - rx, y, x + rx, y + band))
    box(c, side, hexmix(col, "#3a2a10", .35), INK, 6 * s)
    for k in range(18):
        xx = x - rx + (k + .5) * 2 * rx / 18; c.drawLine(xx, y + 4, xx, y + band + ry * max(0, 1 - ((xx - x) / rx) ** 2) ** .5 - 4, strokep(C(hexmix(col, "#3a2a10", .55)), 3 * s))
    top = ell(x, y, rx, ry); box(c, top, col, INK, 6 * s)
    c.drawPath(ell(x, y, rx * .8, ry * .8), strokep(C(hexmix(col, "#3a2a10", .25)), 5 * s)); c.drawPath(ell(x - rx * .3, y - ry * .3, rx * .35, ry * .25), fillp(C("#fff4d0", 120), 6))
    return dict(rx=rx, ry=ry)

def rice_bed(c, x0, y0, x1, y1, gs=2.0, seed=3, persp=0.0, col=RICE):
    """a calm close-up rice surface: grains packed edge to edge on a cream bed, soft brown outline, a light glint; gs = grain scale at the bottom,
    persp > 0 shrinks grains toward the top (a surface going away)"""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C(hexmix(col, "#c8b898", .3))))
    r_ = random.Random(seed); y = y0 - 10; rows = []
    while y < y1 + 20:
        t = (y - y0) / max(1, (y1 - y0)); sc = gs * (1 - persp * (1 - t)); rows.append((y, sc)); y += 10 * sc
    for (yy, sc) in rows:
        x = x0 - 20 + r_.uniform(0, 20 * sc)
        while x < x1 + 20:
            a = r_.uniform(-50, 50) + (90 if r_.random() < .3 else 0); gx, gy = x, yy + r_.uniform(-3, 3) * sc
            p = ell(gx, gy, 13 * sc, 6.2 * sc, a)
            c.drawPath(moved(p, 1.5 * sc, 2.5 * sc), fillp(C("#9a8a70", 90)))
            c.drawPath(p, fillp(C(hexmix(col, "#e8dcc0", r_.uniform(0, .35)))))
            c.drawPath(p, strokep(C("#b09a7c", 200), 1.6 * sc))
            c.drawPath(ell(gx - 3 * sc, gy - 1.6 * sc, 5 * sc, 1.8 * sc, a), fillp(C("#ffffff", 200)))
            x += r_.uniform(16, 24) * sc

def jar_up(c, r=430, cx=540, cy=520, sky="night", glow_col=None, rim_w=46):
    """THE INSIDE-UP TEMPLATE (shots 2, 12, 14, 20b, 22b, 32, 42): from the rice straight up. The glass wall is a funnel of curved bright bands
    closing in to the rim circle (radius r); through it the sky / ceiling. Everything is drawn from r, so every use matches."""
    vgrad(c, (0, 0, W, H), "#38505a", "#0f171a")
    c.drawCircle(cx, cy, r * 2.6, fillp(C("#5a7a80", 60), 80))
    for k in range(28):                                                              # the wall: curved glass bands sweeping in toward the rim
        a0 = k / 28 * 2 * math.pi; tw = .06 * math.sin(k * 1.7); pts = []
        for j in range(14):
            d = r * 1.02 + j ** 1.6 * 34; a = a0 + tw * j / 13 + .015 * j
            pts.append((cx + math.cos(a) * d, cy + math.sin(a) * d * 1.04))
        ink_line(c, pts, (16 if k % 5 == 0 else 6), C("#c8f0f0", 70 if k % 5 == 0 else 34))
    for f_, a_ in ((1.25, 70), (1.7, 44), (2.4, 30), (3.4, 20)):                       # rings of reflected light (the curved wall)
        c.drawCircle(cx, cy, r * f_, strokep(C("#cfeef0", a_), 10 + f_ * 6))
    c.drawCircle(cx, cy, r * 1.6, fillp(C(glow_col or ("#9fb8ff" if sky == "night" else "#ffe0a8"), 60), 70))
    c.save(); c.clipPath(oval(cx, cy, r, r), doAntiAlias=True)
    if sky == "night":
        vgrad(c, (cx - r, cy - r, cx + r, cy + r), "#3a4a80", "#7a8ab8"); c.drawCircle(cx + r * .42, cy - r * .36, r * .13, fillp(C("#f8f4e0"))); glow(c, cx + r * .42, cy - r * .36, r * .55, "#dfe6ff", 120)
        for (sx, sy) in ((-.5, -.3), (-.2, -.6), (.1, .3), (-.6, .3), (.55, .25)): c.drawCircle(cx + sx * r, cy + sy * r, 3 + r * .004, fillp(C("#ffffff", 200)))
    elif sky == "dawn": vgrad(c, (cx - r, cy - r, cx + r, cy + r), "#f0b890", "#8aa0c8")
    else:
        vgrad(c, (cx - r, cy - r, cx + r, cy + r), "#f4ecdc", "#d8cab0"); c.drawCircle(cx - r * .1, cy - r * .15, r * .16, fillp(C("#fff8e4"))); glow(c, cx - r * .1, cy - r * .15, r * .7, "#fff0c8", 150)
        c.drawRect(skia.Rect.MakeLTRB(cx - r, cy + r * .25, cx + r, cy + r * .36), fillp(C("#b89870")))
    c.restore()
    jar_up_rim(c, r, cx, cy, rim_w)
def jar_up_rim(c, r=430, cx=540, cy=520, rim_w=46):
    """the rim ring of the inside-up view alone (drawn again over anything that leans in over the edge)"""
    ring = minus(oval(cx, cy, r + rim_w, r + rim_w), oval(cx, cy, r, r))
    c.drawPath(ring, fillp(C("#cfe8e6"))); c.drawPath(ring, strokep(C("#2e4a4c"), 8))
    c.drawArc(skia.Rect.MakeLTRB(cx - r - rim_w / 2, cy - r - rim_w / 2, cx + r + rim_w / 2, cy + r + rim_w / 2), 195, 80, False, strokep(C("#ffffff"), 10))
    c.drawArc(skia.Rect.MakeLTRB(cx - r - rim_w / 2, cy - r - rim_w / 2, cx + r + rim_w / 2, cy + r + rim_w / 2), 20, 40, False, strokep(C("#ffffff", 150), 6))
    c.drawCircle(cx, cy, r + 4, strokep(C("#ffffff", 120), 4))

def jar_down(c, depth=.1, cx=540, cy=820, r=520, glass=True, rice=True, seed=11, bite=None):
    """THE TOP-DOWN TEMPLATE: from the rim looking down. depth 0 (rice at the rim) .. 1 (the bare bottom). The rice disc's radius shrinks with depth;
    the glass wall shows as bright bands between the disc and the rim. bite = (angle_deg, size) cuts a cartoon bite out of the disc edge."""
    rr = r * (1 - .62 * depth)
    c.drawCircle(cx, cy, r + 60, fillp(C("#1a1418")))
    c.drawCircle(cx, cy, r, skia.Paint(Shader=skia.GradientShader.MakeRadial((cx, cy), r, [C("#2a3a3c"), C("#5a7a7a"), C("#c8e0de")], [min(.97, rr / r * .98), min(.98, (rr / r + 1) / 2), 1])))
    for k in range(16):
        a = k * math.pi / 8 + .2; c.drawLine(cx + math.cos(a) * (rr + 6), cy + math.sin(a) * (rr + 6), cx + math.cos(a) * (r - 6), cy + math.sin(a) * (r - 6), strokep(C("#ffffff", 40 if k % 4 else 90), 8 if k % 4 else 16))
    if rice:
        disc = oval(cx, cy, rr, rr)
        if bite:
            a, bs = bite; bx, by = cx + math.cos(math.radians(a)) * rr, cy + math.sin(math.radians(a)) * rr
            for j in range(3): disc = minus(disc, oval(bx + math.cos(math.radians(a + 90)) * (j - 1) * bs * .55, by + math.sin(math.radians(a + 90)) * (j - 1) * bs * .55, bs * .5, bs * .5))
        c.save(); c.clipPath(disc, doAntiAlias=True); rice_bed(c, cx - rr, cy - rr, cx + rr, cy + rr, gs=max(1.0, rr / 300), seed=seed)
        c.drawCircle(cx + rr * .35, cy + rr * .4, rr * 1.0, fillp(C("#5a4030", 50), 40)); c.restore()
        c.drawPath(disc, strokep(C("#8a7a68"), 4))
    if glass:
        ring = minus(oval(cx, cy, r + 30, r + 30), oval(cx, cy, r - 4, r - 4)); c.drawPath(ring, fillp(C("#d8ecea"))); c.drawPath(ring, strokep(C("#3e5a5a"), 7))
        c.drawArc(skia.Rect.MakeLTRB(cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), 200, 60, False, strokep(C("#ffffff"), 9))
    return rr

# ============================================================ THE PANTRY, v2: cream wall, window day / night / dawn, tear-off calendar, other jars
def pantry2(c, time="night", shelf_y=1500, window=(560, 180, 980, 640), cal=None, jars=True, lid=None, cobweb=False):
    """the pantry corner the Director drew: cream plank wall, a window (day / night / dawn), a deep shelf in perspective with its front edge at shelf_y,
    other jars (flour, pasta), a tear-off calendar (cal = (x, y, s, weekday, number)), an optional lid on the shelf (lid = (x, y, s)).
    Paint only: night is the blue light layer (pantry2_light), not darker paint."""
    import gags
    wall, wall_d = "#e9dcc0", "#c8b48e"
    vgrad(c, (0, 0, W, shelf_y), "#e2d2b0", wall)
    for k in range(10):
        x = k * 118 + 10; c.drawLine(x, 0, x, shelf_y, strokep(C(wall_d), 6))
    c.drawPath(rect(-20, shelf_y - 420, W + 20, shelf_y - 400, 0), fillp(C("#cdb88e")))                      # a chair rail
    if window:
        wx0, wy0, wx1, wy1 = window
        fr = rect(wx0 - 26, wy0 - 26, wx1 + 26, wy1 + 40, 6); box(c, fr, "#f4ecda", INK, 7)
        if time == "night":
            vgrad(c, (wx0, wy0, wx1, wy1), "#1a2448", "#34467a"); mx_, my_ = wx0 + (wx1 - wx0) * .7, wy0 + (wy1 - wy0) * .3
            glow(c, mx_, my_, 180, "#c8d4ff", 110); c.drawCircle(mx_, my_, 44, fillp(C("#f6f2dc")))
            for (sx, sy) in ((.2, .2), (.4, .6), (.15, .75), (.85, .7)): c.drawCircle(wx0 + sx * (wx1 - wx0), wy0 + sy * (wy1 - wy0), 3, fillp(C("#ffffff", 200)))
        elif time == "dawn": vgrad(c, (wx0, wy0, wx1, wy1), "#f2b888", "#9ab0d8"); glow(c, (wx0 + wx1) / 2, wy1, 200, "#ffd0a0", 150)
        else:
            vgrad(c, (wx0, wy0, wx1, wy1), "#9fd0f0", "#e8f4f8"); glow(c, wx0 + 80, wy0 + 90, 200, "#fff8e0", 170)
            for (cx_, cy_) in ((wx0 + 150, wy0 + 120), (wx1 - 110, wy0 + 260)): c.drawPath(union(oval(cx_, cy_, 60, 26), oval(cx_ + 40, cy_ - 14, 40, 24)), fillp(C("#ffffff", 220)))
        mid = (wx0 + wx1) / 2; c.drawLine(mid, wy0, mid, wy1, strokep(C("#f4ecda"), 16)); c.drawLine(wx0, (wy0 + wy1) / 2, wx1, (wy0 + wy1) / 2, strokep(C("#f4ecda"), 16))
        c.drawPath(rect(wx0 - 40, wy1 + 30, wx1 + 40, wy1 + 56, 4), fillp(C("#e6d8bc"))); c.drawPath(rect(wx0 - 40, wy1 + 30, wx1 + 40, wy1 + 56, 4), strokep(INK, 6))
    if cal: calendar(c, *cal)
    top = poly([(-20, shelf_y - 190), (W + 20, shelf_y - 210), (W + 20, shelf_y), (-20, shelf_y)])
    c.drawPath(top, fillp(C("#b88a5a")))
    for k in range(6): y_ = shelf_y - 190 + k * 34; c.drawLine(-20, y_, W + 20, y_ - 20 + k * 3.4, strokep(C("#9a6e44"), 4))
    c.drawPath(rect(-20, shelf_y, W + 20, shelf_y + 80, 0), fillp(C("#8a5e3a"))); c.drawLine(-20, shelf_y, W + 20, shelf_y, strokep(INK, 8)); c.drawLine(-20, shelf_y + 80, W + 20, shelf_y + 80, strokep(INK, 8))
    c.drawPath(rect(-20, shelf_y + 80, W + 20, H + 20, 0), fillp(C("#3a2a24")))
    if jars:                                                                            # flour and pasta jars at the back
        for (x, w_, h_, fill, txt) in ((140, 170, 300, "#f2ece0", "FLOUR"), (330, 130, 240, "#e8c070", "PASTA")):
            b0 = shelf_y - 150; b = rect(x - w_ / 2, b0 - h_, x + w_ / 2, b0, 22)
            c.drawPath(b, fillp(C("#dcecea", 120))); c.save(); c.clipPath(b, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x - w_ / 2, b0 - h_ * .7, x + w_ / 2, b0), fillp(C(fill)))
            if txt == "PASTA":
                for j in range(14): c.drawLine(x - w_ / 2 + j * 10, b0 - h_ * .68, x - w_ / 2 + j * 10 + 30, b0, strokep(C("#c89a40"), 5))
            c.drawRect(skia.Rect.MakeLTRB(x - w_ / 2 + 12, b0 - h_ + 10, x - w_ / 2 + 26, b0 - 14), fillp(C("#ffffff", 110))); c.restore()
            c.drawPath(b, strokep(C("#5f7e7e"), 6)); lp = rect(x - w_ / 2 - 8, b0 - h_ - 26, x + w_ / 2 + 8, b0 - h_ + 4, 8); c.drawPath(lp, fillp(C("#b08a50"))); c.drawPath(lp, strokep(INK, 6))
            lb = rect(x - w_ * .4, b0 - h_ * .45, x + w_ * .4, b0 - h_ * .25, 6); c.drawPath(lb, fillp(C("#f4ead0"))); c.drawPath(lb, strokep(C("#6a5038"), 4))
            gags.letter(c, txt, x, b0 - h_ * .29, h_ * .1, fill="#6a4a30", edge="#f4ead0", ew=1, fn=gags.F_BLACK, drop=False)
    if cobweb:
        for k in range(6): a = math.radians(k * 15); c.drawLine(W, 0, W - math.cos(a) * 260, math.sin(a) * 260, strokep(C("#ffffff", 120), 2))
        for r_ in (80, 150, 220): c.drawArc(skia.Rect.MakeLTRB(W - r_, -r_, W + r_, r_), 90, 90, False, strokep(C("#ffffff", 100), 2))
    if lid: jar_lid(c, *lid)

def pantry2_light(c, time="night", beam_from=None, a=1.0, vig=True):
    """the light layer over a pantry shot: night = cold moon beam from the window + blue wash; day = warm sun beam; dawn = pink-gold; + vignette"""
    x0, y0, x1, y1 = beam_from or (560, 180, 980, 640)
    quad = [(x0, y0), (x1, y0), (x1 - 200, 1700), (x0 - 520, 1700)]
    if time == "night":
        c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#1a2050", int(120 * a)))); beam(c, quad, "#c8d6ff", int(46 * a), 50)
    elif time == "dawn":
        c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#402038", int(60 * a)))); beam(c, quad, "#ffd8b0", int(50 * a), 50)
    else:
        beam(c, quad, "#fff2c8", int(56 * a), 50); glow(c, (x0 + x1) / 2, (y0 + y1) / 2, 600, "#ffe0a0", int(60 * a))
    if vig: c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((540, 860), 1250, [C("#000000", 0), C("#000000", 0), C("#0a0610", 170)], [0, .5, 1])))

def calendar(c, x, y, s=1.0, text="TUE", big="7", torn=0):
    """a tear-off wall calendar on a nail: red header band with the weekday, a big number; torn = stub pages showing at the top"""
    import gags
    w, h = 200 * s, 240 * s
    c.drawLine(x, y - 30 * s, x, y - 8 * s, strokep(INK, 6 * s)); c.drawCircle(x, y - 32 * s, 7 * s, fillp(C("#7a6a5a")))
    back = rect(x - w / 2, y, x + w / 2, y + h, 8 * s); box(c, back, "#8a5a3a", INK, 6 * s)
    for k in range(torn): ink_line(c, [(x - w / 2 + 14 * s, y + (10 + k * 3) * s), (x + w / 2 - 14 * s, y + (10 + k * 3) * s)], 2 * s, C("#e8e0cc"))
    pg = rect(x - w / 2 + 10 * s, y + 20 * s, x + w / 2 - 10 * s, y + h - 10 * s, 4 * s); box(c, pg, "#fbf6ea", INK, 5 * s)
    c.drawPath(rect(x - w / 2 + 10 * s, y + 20 * s, x + w / 2 - 10 * s, y + 70 * s, 4 * s), fillp(C("#c8402e")))
    gags.letter(c, text, x, y + 60 * s, 38 * s, fill="#ffffff", edge="#7a2018", ew=2 * s, fn=gags.F_BLACK, drop=False)
    gags.letter(c, big, x, y + 190 * s, (110 if len(big) < 4 else 40) * s, fill="#3a2a2a", edge="#fbf6ea", ew=1, fn=gags.F_BLACK, drop=False, maxw=w - 30 * s)

# ============================================================ HUD plate (our own design: a dark slate tag with a rice-grain icon)
JUMP = {"EASY": "#4caf50", "NORMAL": "#e0a020", "HARD": "#e0602a", "IMPOSSIBLE": "#a04848"}
def hud_day(c, x, y, day, s=1.0):
    """the DAY counter: a rounded dark slate plate with a cream border, a rice-grain icon and 'DAY n' (x, y = top-left)"""
    import gags
    w, h = 330 * s, 92 * s
    p = rect(x, y, x + w, y + h, 22 * s); c.drawPath(moved(p, 6 * s, 8 * s), fillp(C("#000000", 90), 4)); c.drawPath(p, fillp(C("#2a2630", 230))); c.drawPath(p, strokep(C("#efe2c0"), 5 * s))
    g = ell(x + 52 * s, y + h / 2, 16 * s, 30 * s, 25); c.drawPath(g, fillp(C(RICE))); c.drawPath(g, strokep(C("#8a7a68"), 3 * s))
    gags.letter(c, "DAY %s" % day, x + 92 * s, y + h * .7, 54 * s, fill="#fff6dc", edge="#1a1418", ew=5 * s, fn=gags.F_BLACK, align="l", drop=False)
def jump_tag(c, x, y, level="EASY", s=1.0, rot=-4):
    """'JUMP: EASY' tag, colour by difficulty (EASY green, NORMAL amber, HARD orange, IMPOSSIBLE grey-red); (x, y) = its centre"""
    import gags
    col = JUMP[level]; txt = "JUMP: " + level; fs = 60 * s
    c.save(); c.translate(x, y); c.rotate(rot)
    tw = gags.letter(skia.Surface(4, 4).getCanvas(), txt, 0, 0, fs, fn=gags.F_BLACK, drop=False)
    w = tw + fs * 1.0; p = rect(-w / 2, -fs * .75, w / 2, fs * .75, fs * .3)
    c.drawPath(moved(p, 6 * s, 8 * s), fillp(C("#000000", 100), 4)); c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(C("#1a1418"), 6 * s))
    gags.letter(c, txt, 0, fs * .36, fs, fill="#ffffff", edge="#1a1418", ew=fs * .12, fn=gags.F_BLACK, drop=False)
    c.restore()
def trajectory(c, pts, p=1.0, col="#ffffff", dot=9):
    """a dotted game trajectory arc along pts (smooth), drawn on to share p (0..1), ending in an arrow head"""
    path = smooth(pts, False); m = skia.PathMeasure(path, False); L = m.getLength(); n = max(1, int(L / 34))
    for i in range(int(n * p) + 1):
        pos, tan = m.getPosTan(L * i / n); c.drawCircle(pos.x(), pos.y(), dot + 3, fillp(C("#1a1418", 160))); c.drawCircle(pos.x(), pos.y(), dot, fillp(C(col)))
    if p >= .99:
        pos, tan = m.getPosTan(L); a = math.atan2(tan.y(), tan.x()); ax, ay = pos.x(), pos.y()
        hd = poly([(ax + math.cos(a) * 30, ay + math.sin(a) * 30), (ax + math.cos(a + 2.5) * 30, ay + math.sin(a + 2.5) * 30), (ax + math.cos(a - 2.5) * 30, ay + math.sin(a - 2.5) * 30)])
        c.drawPath(hd, fillp(C(col))); c.drawPath(hd, strokep(C("#1a1418"), 5))
def speech(c, lines, x, y, size=64, align="l", col="#ffffff"):
    """spoken words beside the speaker: plain white capitals with a dark edge (no bubble), one line under another"""
    import gags
    for i, t in enumerate(lines): gags.letter(c, t, x, y + i * size * 1.15, size, fill=col, edge="#1a1418", ew=size * .14, fn=gags.F_BLACK, align=align, drop=True)

# ============================================================ memory places (batch A, shots 6-7)
def alley(c):
    """a wet alley at night (memory): brick wall with a drainpipe, wet cobbles with a puddle"""
    vgrad(c, (0, 0, W, H), "#2a2e3e", "#1a1c26")
    for row in range(26):
        y = row * 46; off = 0 if row % 2 else 50
        for k in range(-1, 12): c.drawPath(rect(k * 100 + off + 4, y + 4, k * 100 + off + 96, y + 42, 4), fillp(C("#4a3e4a" if (row + k) % 3 else "#54404a")))
    c.drawPath(rect(860, -20, 900, 1300, 10), fillp(C("#3e4650"))); c.drawPath(rect(860, -20, 900, 1300, 10), strokep(INK, 6))
    for y in (200, 600, 1000): c.drawPath(rect(850, y, 910, y + 26, 6), fillp(C("#2e3440")))
    c.drawPath(rect(-20, 1180, W + 20, H + 20, 0), fillp(C("#2a2a34")))
    r_ = random.Random(4)
    for row in range(14):
        for k in range(12):
            cx_ = k * 100 + (row % 2) * 50 + r_.uniform(-6, 6); cy_ = 1210 + row * 52
            c.drawPath(oval(cx_, cy_, 44, 20), fillp(C("#3a3a46"))); c.drawPath(oval(cx_ - 8, cy_ - 6, 20, 6), fillp(C("#7a86a0", 70)))
    c.drawPath(oval(300, 1600, 260, 60), fillp(C("#6a7aa0", 120))); c.drawPath(oval(300, 1600, 260, 60), strokep(C("#9aa8c8", 120), 4))
def alley_bin(c, front=False):
    """the overturned bin lying on its side, its open mouth to the left (front=True: the near rim drawn over the rat)"""
    if not front:
        body = poly([(160, 640), (880, 540), (940, 1150), (200, 1180)]); box(c, body, "#6a7280", INK, 8)
        for k in range(7): x = 260 + k * 95; c.drawLine(x, 620 - k * 12, x + 10, 1170 - k * 4, strokep(C("#555c68"), 8))
        inner = ell(250, 910, 110, 280, 0); c.drawPath(inner, fillp(C("#14141c")))
        for (x, y, a) in ((420, 1200, 20), (560, 1230, -30), (700, 1210, 10)): c.drawPath(ell(x, y, 40, 14, a), fillp(C("#8a7a60"))); c.drawPath(ell(x, y, 40, 14, a), strokep(INK, 4))
    else:
        rim = minus(ell(250, 910, 150, 320, 0), ell(250, 910, 110, 280, 0)); c.drawPath(rim, fillp(C("#8a92a0"))); c.drawPath(rim, strokep(INK, 8))
def rain(c, seed=0, a=110):
    r_ = random.Random(seed)
    for k in range(70): x, y = r_.uniform(-100, W), r_.uniform(-100, H); c.drawLine(x, y, x + 24, y + 110, strokep(C("#c8d4ff", a), 3))
def red_x(c, p=1.0, cx=540, cy=860, size=700):
    """a big red brush-stroke X, drawn on by p (0..1: first stroke then the second)"""
    for i, (a, b) in enumerate((((cx - size / 2, cy - size / 2), (cx + size / 2, cy + size / 2)), ((cx + size / 2, cy - size / 2), (cx - size / 2, cy + size / 2)))):
        q = max(0.0, min(1.0, p * 2 - i))
        if q <= 0: continue
        e = (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q); m_ = ((a[0] + e[0]) / 2 + 8, (a[1] + e[1]) / 2 - 8)
        c.drawPath(taper([a, m_, e], 90, 50), fillp(C("#c8281e", 235))); c.drawPath(taper([a, m_, e], 46, 22), fillp(C("#e84a3a", 200)))
def cathole(c, blink=False):
    """inside a wall hole: dark interior, the round hole at the top filled by a cat's huge yellow eye (slit pupil); blink = lid shut"""
    vgrad(c, (0, 0, W, H), "#2a1e1a", "#120c0a")
    c.drawPath(oval(540, 470, 470, 300), fillp(C("#c8a070")))
    c.save(); c.clipPath(oval(540, 470, 450, 280), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 900), fillp(C("#8a6040")))
    if not blink:
        c.drawPath(oval(540, 480, 420, 260), skia.Paint(Shader=skia.GradientShader.MakeRadial((540, 480), 420, [C("#fff080"), C("#e0a020"), C("#a86010")], [0, .6, 1])))
        for k in range(16): a = k / 16 * 2 * math.pi; ink_line(c, [(540 + math.cos(a) * 120, 480 + math.sin(a) * 80), (540 + math.cos(a) * 380, 480 + math.sin(a) * 230)], 3, C("#b07010", 120))
        c.drawPath(oval(540, 480, 46, 250), fillp(C("#140c08"))); c.drawCircle(420, 360, 40, fillp(C("#ffffff", 220))); c.drawCircle(470, 330, 16, fillp(C("#ffffff", 200)))
        c.drawPath(oval(540, 480, 420, 260), strokep(INK, 10))
    else:
        c.drawPath(oval(540, 480, 440, 280), fillp(C("#9a6a3a"))); ink_line(c, [(140, 470), (540, 540), (940, 470)], 14)
        for k in range(8): ink_line(c, [(200 + k * 90, 470 + 50 * math.sin(k / 7 * math.pi)), (190 + k * 90, 520 + 50 * math.sin(k / 7 * math.pi))], 5)
    c.restore()
    c.drawPath(oval(540, 470, 450, 280), strokep(C("#3a2418"), 26))
    r_ = random.Random(2)
    for k in range(40): x, y = r_.uniform(0, W), r_.uniform(800, H); c.drawCircle(x, y, r_.uniform(2, 5), fillp(C("#6a5040", 120)))
