"""The Artist's gag kit (user, 2026-12-04: "most of the humour must be in the visuals").

Everything is drawn in the kit's own flat style: the dark purple-brown INK outline (heavier on the shadow side, via doodle.Group),
flat fills, one crisp shadow shape, no gradients except a highlight strip on glossy UI. Faces stay the kit's white circle.

Two halves:
  1. REACTION FACES. Importing this module adds eye and mouth shapes to doodle.draw_face (a hook, so doodle.py and every disk-cache key
     built on its modification time stay untouched) and registers the reactions in mithridates.EXPR when that module is loaded.
       reaction_head(c, x, y, s, "deadpan", yaw=0, head=dict(hair=..., hat=...))     a standalone head with the reaction and its effects
       actor(c, who, x, y, s, expr="deadpan", ...); reaction_fx(c, x, y, s, "deadpan")  a cast figure (head at x, y) plus the effects
     REACTIONS lists them: deadpan, side_eye, sweat, shock, dead_eyes, smug_sparkle, tiny_tear, disgust, horror, dazed, starry, creepy_grin,
     derp, facepalm, fury, nervous_smile.
  2. GAG OVERLAYS, each a local drawing centred on (0, 0) at s = 1 sized for a 1080 x 1920 frame, all text by parameters:
       chat_screen, review_card, receipt, progress_bar, scoreboard, health_bar, hearts_bar, plus_one, achievement, quest_log, stamp,
       label_arrow, sign (wood | post | placard | hanging | parchment | banner | crate), newspaper, freeze_tag, notepad, search_bar,
       trophy, medal, rosette, certificate, big_word, notification, stink, sparkle, question,
       slide, price_tag, tracking, status_line, button_prompt, no_sign, bubble (speech | thought, ICONS or text), puff, speed_lines,
       heat_lines, sound_word, tally, hang_tag, carved, wanted.  stamp_in(c, sp, x, y, t) lands a kept stamp over ~9 frames.
     Draw directly:   draw(c, "stamp", x, y, s, text="DENIED")
     Or keep it (fast): sp = sprite("stamp", s=1.2, text="DENIED"); put(c, sp, x, y)       # about 1-3 ms a frame; sprite() is cached by its arguments
     Helpers for the edit: grey_out(buf, k) for a freeze-frame grey-out on a BGRA numpy frame.

Rules for using them are in agents/artist/ARTIST.md, section "Drawing gags (user, 2026-12-04)". Sample sheet: agents/artist/work/gags/."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
import doodle
from doodle import (C, fillp, strokep, poly, smooth, oval, rect, moved, turned, minus, union, inter, capsule, tube, ink_line, shade_of, Group,
                    INK, OUT, INN, FACE, SKIN, on_head, draw_head, draw_hand, face as typeface)

INKH = "#392d34"
PAPER, PAPER_D, PARCH, PARCH_D = "#fbf8f1", "#d9d2c6", "#f0dfb4", "#c9ad78"
RED, RED_D, GOLD, GOLD_D, GREEN, BLUE, GREY = "#d23a35", "#8f1f2c", "#f2c84b", "#b98a2a", "#5cc75a", "#4f8fd6", "#8d8690"
UI_DARK = "#2b2530"
F_HEAVY, F_BLACK, F_ROUND, F_UI, F_UIB, F_SLAB, F_SERIF, F_STENCIL, F_MONO, F_IMPACT = (
    "GILSANUB.TTF", "ariblk.ttf", "ARLRDBD.TTF", "segoeui.ttf", "segoeuib.ttf", "ROCKEB.TTF", "georgiab.ttf", "STENCIL.TTF", "courbd.ttf", "impact.ttf")

# ============================================================ 1. reaction faces (hook into doodle.draw_face)
G_EYES = ("deadpan", "side_l", "side_r", "squeeze", "blank", "spiral", "sparkle", "star", "teary", "pin", "lidded")
G_MOUTHS = ("line", "tongue", "teeth", "tiny_o", "forced", "bleh", "wobble")

def _eye(c, e, x, y, k, s, yaw):
    """one custom eye at (x, y); k = sideways squeeze on the turned ball, s = -1 screen-left eye, 1 screen-right eye"""
    ink = fillp(INK); kk = max(k, .4); rx, ry = 10 * kk, 14
    lid = lambda y0, half: ink_line(c, [(x - half * kk, y0), (x + half * kk, y0)], FACE + 3.5)
    if e == "deadpan":                       # flat straight lid low over the eye, the bottom of the pupil under it: "I saw that."
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 40, y + 1, x + 40, y + 40)); c.drawPath(oval(x, y + 1, rx * 1.05, ry * .95), ink); c.restore(); lid(y + 1, 19)
    elif e == "lidded":                      # heavy-lidded, bored (half again, a little lower than the kit's "half")
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 40, y + 4, x + 40, y + 40)); c.drawPath(oval(x, y + 2, rx * 1.1, ry), ink); c.restore(); lid(y + 4, 18)
    elif e in ("side_l", "side_r"):          # narrowed eye, pupil pushed hard to one side: the side-eye
        gx = -14 if e == "side_l" else 14
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 40, y - 1, x + 40, y + 11)); c.drawPath(oval(x + gx * kk, y + 3, rx * .95, ry), ink); c.restore()
        ink_line(c, [(x - 19 * kk, y - 1 + (2 if gx > 0 else -2)), (x + 19 * kk, y - 1 - (2 if gx > 0 else -2))], FACE + 3.5)
        ink_line(c, [(x - 13 * kk, y + 13), (x + 13 * kk, y + 13)], FACE * .8)
    elif e == "squeeze":                     # > <  (disgust, strain, a big laugh)
        d = -s
        ink_line(c, [(x - d * 14 * kk, y - 12), (x + d * 9 * kk, y), (x - d * 14 * kk, y + 12)], FACE + 3)
    elif e == "blank":                       # dead eyes: empty white ovals, a pin of a pupil, tired bags under
        o = oval(x, y, rx * 1.45, ry * 1.12); c.drawPath(o, fillp(SKIN)); c.drawPath(o, strokep(INK, 3.6)); c.drawCircle(x, y + 1, 2.6, ink)
        ink_line(c, [(x - 13 * kk, y + 23), (x, y + 27), (x + 13 * kk, y + 23)], 3.2, C("#8d8690"))
    elif e == "pin":                         # horror: wide white eye, tiny pupil
        o = oval(x, y - 2, rx * 1.5, ry * 1.25); c.drawPath(o, fillp(SKIN)); c.drawPath(o, strokep(INK, 4)); c.drawPath(oval(x, y, 3.8 * kk + 1, 5), ink)
    elif e == "spiral":                      # dazed
        pts = [(x + math.cos(t) * t * 2.1 * kk, y + math.sin(t) * t * 2.1) for t in [i * .35 for i in range(2, 26)]]
        c.drawPath(smooth(pts, False), strokep(INK, 3.4))
    elif e == "sparkle":                     # the dot eye with a big four-point glint: smug, proud, delighted
        c.drawPath(oval(x, y - 1, rx * 1.12, ry * 1.12), ink); c.drawPath(_star4(x - 3.5 * kk, y - 6, 8.5, 2.2), fillp(SKIN)); c.drawCircle(x + 3.5 * kk, y + 6, 2.2, fillp(SKIN))
    elif e == "star":                        # starry-eyed
        p = _star(x, y, 17 * max(k, .55), 7.5 * max(k, .55), 5, -90); c.drawPath(p, fillp(C(GOLD))); c.drawPath(p, strokep(INK, 3.4))
    elif e == "teary":                       # glossy eye about to spill: two glints, a wet line along the bottom
        c.drawPath(oval(x, y - 1, rx * 1.18, ry * 1.18), ink); c.drawCircle(x - 3 * kk, y - 7, 4.2, fillp(SKIN)); c.drawCircle(x + 3.5 * kk, y + 4, 2.2, fillp(SKIN))
        c.drawPath(smooth([(x - 15 * kk, y + 13), (x, y + 19), (x + 15 * kk, y + 13)], False), strokep(C("#7cc8ef"), 4.2))

def _mouth(c, m, mx, my, mk):
    q = lambda x, y: (mx + x * mk, my + y); ln = strokep(INK, FACE + 1)
    if m == "line": ink_line(c, [q(-24, 0), q(24, 0)], FACE + 2.5)                       # the deadpan line: long, straight, no curve at all
    elif m == "tiny_o": o = oval(mx, my + 3, 6 * mk + 1, 7); c.drawPath(o, fillp(C("#70303a"))); c.drawPath(o, strokep(INK, 3.4))
    elif m in ("tongue", "bleh"):            # disgust: a wide flat open mouth, the tongue out over the lip
        mo = smooth([q(-26, -4), q(0, -9), q(26, -4), q(18, 12), q(-18, 12)], k=.18); c.drawPath(mo, fillp(C("#70303a"))); c.drawPath(mo, strokep(INK, FACE))
        tg = smooth([q(-13, 4), q(13, 4), q(14, 24), q(0, 33), q(-14, 24)], k=.2); c.drawPath(tg, fillp(C("#ef8f98"))); c.drawPath(tg, strokep(INK, 3.6)); c.drawLine(*q(0, 10), *q(0, 23), strokep(C("#c2606c"), 3))
    elif m == "teeth":                       # the creepy grin: a wide crescent, a row of teeth
        mo = smooth([q(-38, -12), q(0, -6), q(38, -12), q(26, 18), q(0, 24), q(-26, 18)], k=.16); c.drawPath(mo, fillp(SKIN)); c.drawPath(mo, strokep(INK, FACE + 1))
        c.save(); c.clipPath(mo, doAntiAlias=True)
        for kx in (-24, -12, 0, 12, 24): c.drawLine(*q(kx, -14), *q(kx, 26), strokep(INK, 3))
        c.drawPath(smooth([q(-36, 4), q(0, 9), q(36, 4)], False), strokep(INK, 3)); c.restore()
    elif m == "forced":                      # the forced smile: teeth clenched, corners pulled up
        mo = smooth([q(-30, -10), q(0, -2), q(30, -10), q(24, 10), q(0, 14), q(-24, 10)], k=.16); c.drawPath(mo, fillp(SKIN)); c.drawPath(mo, strokep(INK, FACE))
        c.save(); c.clipPath(mo, doAntiAlias=True); c.drawLine(*q(-30, 3), *q(30, 3), strokep(INK, 3))
        for kx in (-14, 0, 14): c.drawLine(*q(kx, -12), *q(kx, 16), strokep(INK, 3))
        c.restore()
    elif m == "wobble": c.drawPath(smooth([q(-20, 3), q(-10, -3), q(0, 3), q(10, -3), q(20, 3)], False), ln)

_ORIG_FACE = getattr(doodle.draw_face, "_orig", doodle.draw_face)
def _face(c, yaw, pitch, eyes, brows, mouth, sweat=False, blush=False, tear=False, stubble=False, marks=(), brow_w=1.0):
    pair = list(eyes) if isinstance(eyes, (tuple, list)) else [eyes, eyes]
    base = tuple("none" if e in G_EYES else e for e in pair)
    _ORIG_FACE(c, yaw, pitch, base, brows, "none" if mouth in G_MOUTHS else mouth, sweat, blush, tear and not any(e in G_EYES for e in pair), stubble, marks, brow_w)
    for s, e in zip((-1, 1), pair):
        if e in G_EYES:
            x, y, k, vis = on_head(s * 30, 6, yaw, pitch)
            if vis: _eye(c, e, x, y, k, s, yaw)
    if mouth in G_MOUTHS:
        mx, my, mk, _ = on_head(0, 30, yaw, pitch); _mouth(c, mouth, mx, my, max(mk, .45))
_face._orig = _ORIG_FACE
doodle.draw_face = _face                 # draw_head looks the name up in doodle at call time, so every head (actor() included) gets the new shapes

# reaction -> head arguments (only draw_head keywords) and effects drawn round the head
REACTIONS = {
    "deadpan":       (dict(eyes="deadpan", brows="flat", mouth="line"), ()),
    "side_eye":      (dict(eyes="side_r", brows=("flat", "angry"), mouth="flat"), ()),
    "sweat":         (dict(eyes="dot", brows="sad", mouth="forced"), ("drops",)),
    "shock":         (dict(eyes="pin", brows="up", mouth="o"), ("lines",)),
    "dead_eyes":     (dict(eyes="blank", brows="flat", mouth="line"), ()),
    "smug_sparkle":  (dict(eyes="lidded", brows="up", mouth="smirk"), ("sparkles",)),
    "tiny_tear":     (dict(eyes="teary", brows="sad", mouth="wobble"), ("tear",)),
    "disgust":       (dict(eyes="squeeze", brows="sad", mouth="tongue"), ()),
    "horror":        (dict(eyes="pin", brows="sad", mouth="wavy"), ("gloom", "drop")),
    "dazed":         (dict(eyes="spiral", brows="flat", mouth="wobble"), ("stars",)),
    "starry":        (dict(eyes="star", brows="up", mouth="open"), ("sparkles",)),
    "creepy_grin":   (dict(eyes="lidded", brows="angry", mouth="teeth"), ()),
    "derp":          (dict(eyes="x", brows="up", mouth="bleh"), ()),
    "facepalm":      (dict(eyes="closed", brows="sad", mouth="flat"), ("palm",)),
    "fury":          (dict(eyes="angry", brows="angry", mouth="grit"), ("vein",)),
    "nervous_smile": (dict(eyes="dot", brows="sad", mouth="forced"), ("drop",)),
}

def register(EXPR=None):
    """add the reactions to an EXPR table (mithridates.EXPR by default) so actor(expr="deadpan") works. Effects still need reaction_fx()."""
    if EXPR is None:
        m = sys.modules.get("mithridates")
        if m is None:
            try: import mithridates as m
            except Exception: return
        EXPR = m.EXPR
    for k, (hd, _) in REACTIONS.items(): EXPR.setdefault(k, dict(hd))
register()

def side_eye(direction=1):
    """head args for a side-eye toward screen right (1) or left (-1)"""
    e = "side_r" if direction > 0 else "side_l"; return dict(eyes=e, brows=("flat", "angry") if direction > 0 else ("angry", "flat"), mouth="flat")

def _star(cx, cy, r, ri, n=5, a0=-90):
    return poly([(cx + (r if i % 2 == 0 else ri) * math.cos(math.radians(a0 + i * 180 / n)), cy + (r if i % 2 == 0 else ri) * math.sin(math.radians(a0 + i * 180 / n))) for i in range(n * 2)])
def _star4(cx, cy, r, ri):
    pts = []
    for i in range(8):
        a = math.radians(-90 + i * 45); rr = r if i % 2 == 0 else ri; pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return smooth(pts, k=.08)
def _drop(c, x, y, h, col="#8fd3f5", ang=0):
    p = smooth([(0, -h), (h * .42, -h * .05), (h * .36, h * .42), (0, h * .58), (-h * .36, h * .42), (-h * .42, -h * .05)], k=.17)
    p = turned(moved(p, x, y), ang, x, y); c.drawPath(p, strokep(INK, 7)); c.drawPath(p, fillp(C(col)))
    c.drawPath(turned(oval(x - h * .13, y + h * .08, h * .09, h * .18), ang, x, y), fillp(C("#ffffff", 220)))

def reaction_fx(c, x, y, s, name, yaw=0, side=1, sleeve="#5e6f9b"):
    """the effects of a reaction round a head centred at (x, y), head radius 100 s. side: which side the drops/marks go (1 = screen right)."""
    fx = REACTIONS[name][1] if name in REACTIONS else ((name,) if isinstance(name, str) else tuple(name))
    c.save(); c.translate(x, y); c.scale(s, s); d = side
    for f in fx:
        if f == "drops":                     # two big sweat drops on the top corner of the head (the reference's commonest take)
            _drop(c, d * 64, -78, 30, ang=d * 14); _drop(c, d * 104, -30, 21, ang=d * 22)
        elif f == "drop": _drop(c, d * 92, -54, 26, ang=d * 18)
        elif f == "lines":                   # shock lines: short tapered strokes thrown out round the top of the head
            for a in range(-170, -5, 22):
                ar = math.radians(a); ink_line(c, [(math.cos(ar) * 132, math.sin(ar) * 128), (math.cos(ar) * 176, math.sin(ar) * 170)], 10)
        elif f == "sparkles":
            for (sx, sy, r) in ((d * 140, -96, 30), (d * 176, -36, 18), (d * 118, -150, 14)):
                p = _star4(sx, sy, r, r * .26); c.drawPath(p, strokep(INK, 7)); c.drawPath(p, fillp(C("#fff3b0")))
        elif f == "stars":                   # dazed: little stars circling
            for i in range(4):
                a = math.radians(-160 + i * 48); p = _star(math.cos(a) * 128, -92 + math.sin(a) * 26, 17, 7.5, 5, -90 + i * 20); c.drawPath(p, strokep(INK, 6)); c.drawPath(p, fillp(C(GOLD)))
        elif f == "tear":                    # one small tear down the cheek of the eye nearest us
            ex, ey, _, _ = on_head(d * 30, 6, yaw, 0); _drop(c, ex + d * 4, ey + 34, 15, "#a9dcf5")
        elif f == "gloom":                   # dawning horror: a blue shade comes down over the top of the face, with hanging lines
            c.save(); c.clipPath(oval(0, 0, 102, 99), doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-110, -110, 110, -28), fillp(C("#6b74c8", 120)))
            for kx in (-56, -30, -4, 22, 48): c.drawLine(kx, -96, kx, -36 - (abs(kx) % 3) * 6, strokep(C("#4a4f9a"), 5))
            c.restore()
        elif f == "vein":                    # the anger mark: four curved bits bowed in toward an empty centre, red with the ink edge
            vx, vy, r_ = d * 78, -74, 30
            for q_ in range(4):
                a0 = 45 + q_ * 90; P_ = lambda ang, rr: (vx + rr * math.cos(math.radians(ang)), vy + rr * math.sin(math.radians(ang)))
                arc = smooth([P_(a0 - 36, r_), P_(a0, r_ * .42), P_(a0 + 36, r_)], False)
                c.drawPath(arc, strokep(INK, 16)); c.drawPath(arc, strokep(C(RED), 8))
        elif f == "steam":                   # two puffs blown out at the temples
            for k_ in (-1, 1):
                for (px_, py_, rr) in ((118, -96, 26), (146, -122, 20), (164, -150, 14)):
                    c.drawCircle(k_ * px_, py_, rr, strokep(INK, 9)); c.drawCircle(k_ * px_, py_, rr, fillp(C("#f4f1f6")))
        elif f == "palm":                    # face-palm: a sleeve from below the chin, the open glove flat over the eyes, the mouth left showing
            sl = tube([(d * 52, 200), (d * 30, 130), (d * 18, 92)], 70); c.drawPath(sl, strokep(INK, 12)); c.drawPath(sl, fillp(C(sleeve)))
            draw_hand(c, d * 12, 70, d * -10, "open", flip=d < 0, scale=1.3)
    c.restore()

def reaction_head(c, x, y, s=1.0, name="deadpan", yaw=0, pitch=0, head=None, side=1, rot=0, sleeve="#5e6f9b"):
    """a standalone kit head (white circle) acting a reaction, with its effects. head: draw_head arguments (hair, hair_col, hat, beard, ...)."""
    hd = dict(head or {}); hd.update(REACTIONS[name][0])
    if name == "side_eye": hd.update(side_eye(side))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); draw_head(c, yaw=yaw, pitch=pitch, **hd); c.restore()
    reaction_fx(c, x, y, s, name, yaw, side, sleeve)

def cast_head(who, view="front", face=1):
    """draw_head arguments of a Mithridates cast member (for chat avatars, reaction heads)"""
    import mithridates as M
    hd = dict(M.CAST[who](view, face)["head"]); [hd.pop(k, None) for k in ("eyes", "brows", "mouth")]; return hd

# ============================================================ 2. lettering and panels
def font(name, size): return skia.Font(typeface(name), size)
def tw(s, fn, size): return font(fn, size).measureText(s)
def fit(s, fn, size, maxw):
    """the size at which s fits maxw (never larger than size)"""
    w = tw(s, fn, size); return size if w <= maxw else size * maxw / w
def wrap(s, fn, size, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cur and tw(t, fn, size) > maxw: out.append(cur); cur = w
        else: cur = t
    if cur: out.append(cur)
    return out

def letter(c, s, cx, y, size, fill="#ffffff", edge=INKH, ew=None, fn=F_HEAVY, rot=0, align="c", drop=True, hand=0, seed=1, maxw=None):
    """display lettering in the kit's style: a solid dark edge, a crisp dark drop shape (no blur), flat fill.
    hand > 0 wobbles each letter (degrees and px) for hand-painted signs. maxw shrinks it to fit. Returns the width."""
    if maxw: size = fit(s, fn, size, maxw)
    f = font(fn, size); w = f.measureText(s); ew = size * .16 if ew is None else ew
    x0 = cx - w / 2 if align == "c" else (cx - w if align == "r" else cx)
    c.save(); c.rotate(rot, cx, y)
    rnd = random.Random(seed); glyphs = []; x = x0
    for ch in s:
        a = f.measureText(ch); glyphs.append((ch, x, rnd.uniform(-hand, hand), rnd.uniform(-hand, hand) * .6)); x += a
    def run(paint, dx=0, dy=0):
        if not hand: c.drawString(s, x0 + dx, y + dy, f, paint); return
        for ch, gx, r_, gy in glyphs:
            c.save(); c.rotate(r_, gx + size * .3, y + gy); c.drawString(ch, gx + dx, y + gy + dy, f, paint); c.restore()
    if drop and ew: run(strokep(C(edge), ew), size * .05, size * .07); run(fillp(C(edge)), size * .05, size * .07)
    if ew: run(strokep(C(edge), ew))
    run(fillp(C(fill))); c.restore(); return w

def plain(c, s, x, y, size, col=INKH, fn=F_UIB, align="l", maxw=None):
    """small UI or document text: no edge"""
    if maxw: size = fit(s, fn, size, maxw)
    f = font(fn, size); w = f.measureText(s); x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    c.drawString(s, x0, y, f, fillp(C(col) if isinstance(col, str) else col)); return w

def panel(c, path, fill, shade=None, amount=16, out=OUT * .8, inn=INN * .8, after=None, hi=None):
    """a flat shape with the kit's outline (heavier on the shadow side) and one crisp shadow shape"""
    g = Group(out=out, inn=inn); g.part(path, C(fill) if isinstance(fill, str) else fill, C(shade) if isinstance(shade, str) else shade, amount=amount, soft=.6, after=after, hi=hi); g.draw(c)

def tick(c, x, y, s=1.0, col=GREEN, w=9):
    ink_line(c, [(x - 16 * s, y), (x - 4 * s, y + 13 * s), (x + 20 * s, y - 16 * s)], w * s + 6, C(INKH)); ink_line(c, [(x - 16 * s, y), (x - 4 * s, y + 13 * s), (x + 20 * s, y - 16 * s)], w * s, C(col))
def cross(c, x, y, s=1.0, col=RED, w=9):
    for a, b in (((-15, -15), (15, 15)), ((-15, 15), (15, -15))):
        pts = [(x + a[0] * s, y + a[1] * s), (x + b[0] * s, y + b[1] * s)]; ink_line(c, pts, w * s + 6, C(INKH)); ink_line(c, pts, w * s, C(col))

def avatar(c, cx, cy, r, who=None, head=None, expr="neutral", bg="#cfe3ea"):
    """a round contact picture: a kit head in a circle. who = a Mithridates cast name, or head = draw_head arguments"""
    circ = oval(cx, cy, r, r); c.drawPath(circ, fillp(C(bg))); c.save(); c.clipPath(circ, doAntiAlias=True)
    hd = dict(head or (cast_head(who) if who else {})); hd.update(REACTIONS[expr][0] if expr in REACTIONS else {})
    if expr not in REACTIONS:
        try:
            import mithridates as M; hd.update(M.EXPR.get(expr, {}))
        except Exception: pass
    k = r / 118; c.translate(cx, cy + r * .2); c.scale(k, k); draw_head(c, **hd); c.restore(); c.drawPath(circ, strokep(INK, max(3, r * .09)))

# ============================================================ 3. the overlays (local drawings, centred on 0, 0)
def _phone(c, w=620, h=1140):
    """an outline phone: a flat dark body, a pale screen, a pill notch. Returns the screen rect."""
    body = rect(-w / 2, -h / 2, w / 2, h / 2, 78); panel(c, body, "#2e2933", "#1c181f", amount=18, out=OUT)
    sx0, sy0, sx1, sy1 = -w / 2 + 26, -h / 2 + 26, w / 2 - 26, h / 2 - 26
    c.drawPath(rect(sx0, sy0, sx1, sy1, 56), fillp(C("#f3eee4")))
    c.drawPath(rect(-58, sy0 + 14, 58, sy0 + 44, 15), fillp(C("#2e2933")))
    c.drawPath(rect(w / 2 - 6, -h / 2 + 220, w / 2 + 7, -h / 2 + 330, 6), fillp(C("#2e2933"))); c.drawPath(rect(w / 2 - 6, -h / 2 + 220, w / 2 + 7, -h / 2 + 330, 6), strokep(INK, 5))
    return sx0, sy0, sx1, sy1

def _bubble(c, x0, y0, txt, mine, maxw, size=40, col_me="#ffe08a", col_them="#ffffff"):
    lines = wrap(txt, F_UIB, size, maxw - 60); lh = size * 1.18; bw = max(tw(l, F_UIB, size) for l in lines) + 58; bh = lh * len(lines) + 34
    x = x0 if not mine else x0 + maxw - bw
    b = rect(x, y0, x + bw, y0 + bh, 30); tail = poly([(x + (bw - 22 if mine else 22), y0 + bh - 22), (x + (bw + 16 if mine else -16), y0 + bh + 6), (x + (bw - 44 if mine else 44), y0 + bh - 4)])
    panel(c, union(b, tail), col_me if mine else col_them, "#e2c56a" if mine else "#ddd6ce", amount=9, out=5.5, inn=3)
    for i, l in enumerate(lines): plain(c, l, x + 29, y0 + 17 + size * .92 + i * lh, size)
    return x, x + bw, y0 + bh

def chat_screen(c, contact="ROME", msgs=(("them", "Pay up."), ("me", "no")), n=None, seen=True, typing=False, typing_phase=0, who=None, head=None, expr="neutral", status="online"):
    """a phone chat. msgs: (side, text) with side "me" or "them", each 1-5 words. n: show only the first n (to pop them in on words).
    seen: "Seen" with a double tick under the last "me" bubble. typing: a bubble of three dots (typing_phase 0-2 lifts one dot)."""
    sx0, sy0, sx1, sy1 = _phone(c); hb = sy0 + 170
    c.save(); c.clipPath(rect(sx0, sy0, sx1, sy1, 56), doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(sx0, sy0, sx1, hb), fillp(C("#4a4058"))); c.restore()
    ink_line(c, [(sx0, hb), (sx1, hb)], 5)
    ink_line(c, [(sx0 + 46, sy0 + 112), (sx0 + 30, sy0 + 98), (sx0 + 46, sy0 + 84)], 7, C("#ffffff"))
    avatar(c, sx0 + 118, sy0 + 104, 44, who, head, expr); plain(c, contact, sx0 + 182, sy0 + 104, 40, "#ffffff", F_UIB, maxw=sx1 - sx0 - 200)
    if status: plain(c, status, sx0 + 184, sy0 + 140, 25, "#cfc6e0", F_UI)
    y = hb + 40; maxw = sx1 - sx0 - 80; last_me = None
    for i, (side, txt) in enumerate(msgs[:n] if n is not None else msgs):
        x0b, x1b, y = _bubble(c, sx0 + 40, y, txt, side == "me", maxw); y += 34
        if side == "me": last_me = (x1b, y)
    if seen and last_me:
        x1b, yb = last_me; plain(c, "Seen", x1b - 62, yb + 2, 26, GREY, F_UIB, align="r")
        for dx in (-44, -28): ink_line(c, [(x1b + dx, yb - 7), (x1b + dx + 7, yb), (x1b + dx + 19, yb - 14)], 4.5, C(BLUE))
        y += 30
    if typing:
        b = rect(sx0 + 40, y, sx0 + 190, y + 76, 34); panel(c, b, "#ffffff", "#ddd6ce", amount=8, out=5.5, inn=3)
        for i in range(3): c.drawCircle(sx0 + 78 + i * 37, y + 38 - (10 if i == typing_phase % 3 else 0), 10, fillp(C(GREY)))
    c.drawPath(rect(sx0 + 30, sy1 - 96, sx1 - 30, sy1 - 30, 33), fillp(C("#ffffff"))); c.drawPath(rect(sx0 + 30, sy1 - 96, sx1 - 30, sy1 - 30, 33), strokep(INK, 4))
    plain(c, "Message", sx0 + 62, sy1 - 52, 28, "#b5aeb8", F_UI)

def review_card(c, name="KING OF PONTUS", stars=1, text="Did not float.", who=None, head=None, expr="neutral", sub=None, w=760):
    """a one-star review card: avatar, name, a row of five stars (the first `stars` gold), the review in 2-6 words"""
    lines = wrap('"%s"' % text, F_UIB, 48, w - 90); h = 230 + len(lines) * 58 + (40 if sub else 0)
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 34), PAPER, PAPER_D, amount=14)
    avatar(c, -w / 2 + 92, -h / 2 + 90, 54, who, head, expr); plain(c, name, -w / 2 + 166, -h / 2 + 82, 40, INKH, F_BLACK, maxw=w - 200)
    for i in range(5):
        p = _star(-w / 2 + 190 + i * 62, -h / 2 + 128, 27, 12); c.drawPath(p, strokep(INK, 7)); c.drawPath(p, fillp(C(GOLD if i < stars else "#e4dfe6")))
    for i, l in enumerate(lines): plain(c, l, -w / 2 + 50, -h / 2 + 230 + i * 58, 48, INKH, F_UIB)
    if sub: plain(c, sub, -w / 2 + 50, h / 2 - 30, 28, GREY, F_UI)

def _zig(x0, x1, y, n=14, a=16):
    return [(x0 + (x1 - x0) * i / (2 * n), y + (a if i % 2 else 0)) for i in range(2 * n + 1)]

def receipt(c, title="INVOICE", items=(("Ransom", "20 T"), ("Raise, own idea", "+30 T")), total=("TOTAL", "50 T"), note=None, circle=None, w=520):
    """a paper receipt strip: title, dashed rules, item rows (label, amount), a bold total, a zigzag torn bottom. circle = index of a row ringed in red pen."""
    rh = 58; h = 220 + rh * len(items) + (60 if note else 0)
    top = [(-w / 2, -h / 2), (w / 2, -h / 2)]; bot = _zig(w / 2, -w / 2, h / 2, 13, 18)
    panel(c, poly(top + bot), PAPER, PAPER_D, amount=12)
    letter(c, title, 0, -h / 2 + 70, 50, INKH, edge=INKH, ew=0, fn=F_MONO, maxw=w - 60)
    dash = lambda y: [c.drawLine(x, y, x + 14, y, strokep(C(GREY), 4)) for x in range(int(-w / 2 + 30), int(w / 2 - 30), 26)]
    dash(-h / 2 + 100); y = -h / 2 + 152
    for i, (a, b) in enumerate(items):
        plain(c, a, -w / 2 + 34, y, 34, INKH, F_MONO, maxw=w * .62); plain(c, b, w / 2 - 34, y, 34, INKH, F_MONO, align="r")
        if circle == i: c.drawPath(oval(0, y - 12, w / 2 - 6, 36, -2), strokep(C(RED), 6))
        y += rh
    dash(y - 26); plain(c, total[0], -w / 2 + 34, y + 30, 44, INKH, F_MONO); plain(c, total[1], w / 2 - 34, y + 30, 44, INKH, F_MONO, align="r")
    if note: plain(c, note, 0, y + 88, 30, GREY, F_MONO, align="c", maxw=w - 60)

def progress_bar(c, frac=.97, label="LOADING EMPIRE...", pct=True, w=780, col=None, sub=None):
    """a loading / progress bar: label over a chunky bar, the fill in segments, the percentage at the right"""
    col = col or (GREEN if frac >= .34 else RED); h = 92
    letter(c, label, -w / 2 + 6, -h / 2 - 24, 46, "#ffffff", align="l", maxw=w * (.78 if pct else 1))
    if pct: letter(c, "%d%%" % round(frac * 100), w / 2, -h / 2 - 24, 46, "#ffffff", align="r")
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 30), "#f3eee4", "#d6cfc3", amount=10)
    fx = -w / 2 + 14 + (w - 28) * max(0, min(1, frac))
    if frac > .01:
        c.save(); c.clipPath(rect(-w / 2 + 14, -h / 2 + 14, fx, h / 2 - 14, 18), doAntiAlias=True); c.drawPaint(fillp(C(col)))
        c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h / 2 + 14, w / 2, -h / 2 + 30), fillp(C("#ffffff", 90)))
        for x in range(int(-w / 2), int(w / 2), 56): c.drawPath(poly([(x, h / 2), (x + 26, h / 2), (x + 56, -h / 2), (x + 30, -h / 2)]), fillp(C("#000000", 26)))
        c.restore(); c.drawPath(rect(-w / 2 + 14, -h / 2 + 14, fx, h / 2 - 14, 18), strokep(INK, 4))
    if sub: plain(c, sub, 0, h / 2 + 52, 32, "#ffffff", F_UIB, align="c")

def scoreboard(c, left="ROME", right="PONTUS", a=2, b=1, sub="FINAL", left_col="#b8323c", right_col="#6a3a92", heads=None, w=860):
    """a sports scoreboard: header strip, two team plates in their colours, big amber digits. heads = (left draw_head args, right draw_head args) for small faces."""
    h = 430
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 26), "#7a5236", "#4e3324", amount=16)                 # wooden frame: it can hang in an ancient place
    c.drawPath(rect(-w / 2 + 26, -h / 2 + 26, w / 2 - 26, h / 2 - 26, 14), fillp(C("#1e2a2c")))
    if sub: letter(c, sub, 0, -h / 2 + 88, 46, GOLD, maxw=w - 120)
    for k, (name, sc, col) in enumerate(((left, a, left_col), (right, b, right_col))):
        cx = (-1 if k == 0 else 1) * w * .25
        panel(c, rect(cx - 170, -h / 2 + 116, cx + 170, -h / 2 + 186, 12), col, shade_of(col), amount=8, out=5, inn=3)
        letter(c, name, cx, -h / 2 + 168, 42, "#ffffff", maxw=310)
        c.drawPath(rect(cx - 110, -h / 2 + 206, cx + 110, h / 2 - 46, 16), fillp(C("#0f1516"))); c.drawPath(rect(cx - 110, -h / 2 + 206, cx + 110, h / 2 - 46, 16), strokep(INK, 5))
        letter(c, str(sc), cx, h / 2 - 66, 150, "#ffcf3f", edge="#5a3a10", ew=10, fn=F_IMPACT, drop=False, maxw=200)
        if heads and heads[k]:
            c.save(); c.translate(cx + (-1 if k == 0 else 1) * 150, -h / 2 + 30); c.scale(.42, .42); draw_head(c, **heads[k]); c.restore()
    c.drawCircle(0, 30, 11, fillp(C("#ffcf3f"))); c.drawCircle(0, 80, 11, fillp(C("#ffcf3f")))

def health_bar(c, frac=.15, name="KING", w=620, col=None, label="HP"):
    """a game health bar: a name tag, a framed bar, red fill with a highlight, segment ticks"""
    col = col or (RED if frac < .35 else GREEN); h = 64
    letter(c, name, -w / 2 + 4, -h / 2 - 18, 40, "#ffffff", align="l", maxw=w * .7)
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 14), UI_DARK, "#171319", amount=8, out=6, inn=3)
    fx = -w / 2 + 10 + (w - 20) * max(0, min(1, frac))
    if frac > 0:
        c.drawPath(rect(-w / 2 + 10, -h / 2 + 10, fx, h / 2 - 10, 8), fillp(C(col))); c.drawPath(rect(-w / 2 + 14, -h / 2 + 14, fx - 4, -h / 2 + 22, 4), fillp(C("#ffffff", 110)))
    for i in range(1, 10): x = -w / 2 + w * i / 10; c.drawLine(x, -h / 2 + 10, x, h / 2 - 10, strokep(C("#000000", 90), 3))
    if label: letter(c, label, w / 2 - 14, h / 2 - 16, 34, "#ffffff", align="r", ew=6)

def hearts_bar(c, full=1.5, n=5, size=60, gap=14):
    """a row of hearts: full ones red, a half heart, the rest empty"""
    x0 = -(n * size + (n - 1) * gap) / 2 + size / 2
    for i in range(n):
        x = x0 + i * (size + gap); r = size / 2
        p = smooth([(x, -r * .35), (x + r * .5, -r * .95), (x + r, -r * .45), (x + r * .85, r * .15), (x, r * .95), (x - r * .85, r * .15), (x - r, -r * .45), (x - r * .5, -r * .95)], k=.18)
        c.drawPath(p, strokep(INK, 9)); c.drawPath(p, fillp(C("#3a3340")))
        v = max(0, min(1, full - i))
        if v > 0:
            c.save(); c.clipRect(skia.Rect.MakeLTRB(x - r - 2, -r - 2, x - r + 2 * r * v, r + 2)); c.drawPath(p, fillp(C("#e2403e"))); c.drawPath(oval(x - r * .45, -r * .4, r * .18, r * .12, -30), fillp(C("#ffffff", 200))); c.restore()

def plus_one(c, text="+1", col=GREEN, size=150, icon=None, rot=-6):
    """a game pick-up number. icon: a callable(c, x, y, size) drawn to its left"""
    w = tw(text, F_IMPACT, size)
    if icon: icon(c, -w / 2 - size * .55, -size * .35, size * .7)
    letter(c, text, 0, size * .36, size, col, ew=size * .14, fn=F_IMPACT, rot=rot)
    letter(c, text, 0, size * .36, size, col, ew=0, fn=F_IMPACT, rot=rot, drop=False)

def trophy_icon(c, x, y, s=1.0, col=GOLD):
    c.save(); c.translate(x, y); c.scale(s, s)
    cup = smooth([(-40, -50), (40, -50), (36, -6), (14, 16), (-14, 16), (-36, -6)], k=.14)
    for k_ in (-1, 1): c.drawPath(oval(k_ * 44, -26, 16, 20), strokep(INK, 16)); c.drawPath(oval(k_ * 44, -26, 16, 20), strokep(C(col), 7))
    g = Group(out=6, inn=3); g.part(union(cup, rect(-8, 12, 8, 34), rect(-30, 32, 30, 50, 6)), C(col), C(GOLD_D), amount=12); g.draw(c)
    p = _star(0, -20, 15, 6.5); c.drawPath(p, fillp(C("#fff3b0"))); c.restore()

def achievement(c, title="Shortest reign", sub="ACHIEVEMENT UNLOCKED", icon=trophy_icon, w=840):
    """a game achievement pop-up: dark pill, a round icon, the small gold heading, the title"""
    h = 170; panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, h / 2), UI_DARK, "#171319", amount=10)
    c.drawPath(oval(-w / 2 + h / 2, 0, h / 2 - 18, h / 2 - 18), fillp(C("#4a4058"))); c.drawPath(oval(-w / 2 + h / 2, 0, h / 2 - 18, h / 2 - 18), strokep(C(GOLD), 6))
    if icon: icon(c, -w / 2 + h / 2, 6, 1.0)
    plain(c, sub, -w / 2 + h + 10, -16, 32, GOLD, F_BLACK, maxw=w - h - 50)
    plain(c, title, -w / 2 + h + 10, 46, 50, "#ffffff", F_UIB, maxw=w - h - 50)

def quest_log(c, title="QUEST LOG", items=(("Become king", True), ("Survive mother", True), ("Beat Rome", False)), w=700):
    """a game quest list: header, items with a box, a tick or a cross; done items struck and greyed. item state: True done, False open, "x" failed"""
    rh = 82; h = 130 + rh * len(items)
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 22), "#2b2530", "#171319", amount=10)
    c.drawPath(rect(-w / 2, -h / 2, w / 2, -h / 2 + 90, 22), fillp(C("#4a4058"))); c.drawPath(rect(-w / 2, -h / 2, w / 2, h / 2, 22), strokep(INK, 6))
    letter(c, title, 0, -h / 2 + 64, 46, GOLD, maxw=w - 60)
    y = -h / 2 + 140
    for txt, st in items:
        bx = -w / 2 + 58; c.drawPath(rect(bx - 22, y - 22, bx + 22, y + 22, 7), fillp(C("#f3eee4"))); c.drawPath(rect(bx - 22, y - 22, bx + 22, y + 22, 7), strokep(INK, 5))
        if st is True: tick(c, bx + 2, y - 2, 1.0)
        elif st == "x": cross(c, bx, y, .9)
        col = "#a8a0ad" if st is True else ("#ff8f86" if st == "x" else "#ffffff")
        ww = plain(c, txt, bx + 48, y + 15, 42, col, F_UIB, maxw=w - 150)
        if st is True or st == "x": c.drawLine(bx + 44, y + 1, bx + 52 + ww, y + 1, strokep(C(col), 5))
        y += rh

def stamp(c, text="DENIED", col=RED, rot=-14, size=120, fn=F_STENCIL, seed=4, worn=.5, sub=None):
    """a rubber stamp: double border, heavy letters, worn ink (specks knocked out). Any text."""
    w = tw(text, fn, size) + size * .9; h = size * 1.42 + (size * .4 if sub else 0)
    c.save(); c.rotate(rot); c.saveLayer(None, skia.Paint(Alphaf=.92))
    cc = C(col); r1 = rect(-w / 2, -h / 2, w / 2, h / 2, size * .16); r2 = rect(-w / 2 + size * .13, -h / 2 + size * .13, w / 2 - size * .13, h / 2 - size * .13, size * .1)
    c.drawPath(r1, strokep(cc, size * .1)); c.drawPath(r2, strokep(cc, size * .045))
    f = font(fn, size); yb = size * .36 - (size * .2 if sub else 0); c.drawString(text, -f.measureText(text) / 2, yb, f, fillp(cc))
    if sub: f2 = font(F_BLACK, size * .26); c.drawString(sub, -f2.measureText(sub) / 2, yb + size * .42, f2, fillp(cc))
    rnd = random.Random(seed); clear = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut)
    for _ in range(int(260 * worn)):
        x, y = rnd.uniform(-w / 2, w / 2), rnd.uniform(-h / 2, h / 2); r = rnd.uniform(1.5, size * .05); clear.setColor(skia.Color(0, 0, 0, rnd.randint(120, 255))); c.drawCircle(x, y, r, clear)
    for _ in range(int(10 * worn)):
        x = rnd.uniform(-w / 2, w / 2); clear.setColor(skia.Color(0, 0, 0, 150)); c.drawPath(capsule(x, -h / 2, x + rnd.uniform(-60, 60), h / 2, rnd.uniform(2, 5)), clear)
    c.restore(); c.restore()

def label_arrow(c, text="THE TASTER", dx=-260, dy=240, size=54, col="#ffffff", arrow="#ffffff", bend=.35, tag=False, rot=0):
    """a label at (0, 0) with a hand-drawn curved arrow whose point lands on (dx, dy). tag=True puts the words on a white tag."""
    w = tw(text, F_HEAVY, size)
    if tag: panel(c, turned(rect(-w / 2 - 26, -size * .98, w / 2 + 26, size * .34, 14), rot), PAPER, PAPER_D, amount=8, out=6, inn=3); letter(c, text, 0, 0, size, INKH, ew=0, rot=rot, drop=False)
    else: letter(c, text, 0, 0, size, col, rot=rot)
    sx, sy = (0, size * .55) if abs(dy) > abs(dx) * .6 else ((w / 2 + 20) * (1 if dx > 0 else -1), -size * .3)
    if dy < 0 and abs(dy) > abs(dx) * .6: sy = -size * 1.15
    mx, my = (sx + dx) / 2 - (dy - sy) * bend, (sy + dy) / 2 + (dx - sx) * bend
    L = math.hypot(dx - mx, dy - my) or 1; ux, uy = (dx - mx) / L, (dy - my) / L; ex, ey = dx - ux * 30, dy - uy * 30
    pts = [(sx, sy), (mx, my), (ex, ey)]; ink_line(c, pts, 26, C(INKH)); ink_line(c, pts, 14, C(arrow))
    head = poly([(dx + ux * 6, dy + uy * 6), (ex - uy * 30 - ux * 14, ey + ux * 30 - uy * 14), (ex + uy * 30 - ux * 14, ey - ux * 30 - uy * 14)])
    c.drawPath(head, strokep(C(INKH), 12)); c.drawPath(head, fillp(C(arrow)))

def _wood(c, path, col="#a8784a", seed=2, grain=True):
    rnd = random.Random(seed); b = path.getBounds()
    def lines(cc):
        if not grain: return
        for i in range(6):
            y = b.top() + (i + .5) * b.height() / 6 + rnd.uniform(-6, 6)
            cc.drawPath(smooth([(b.left() + 20, y), (b.centerX() - 60, y + rnd.uniform(-5, 5)), (b.centerX() + 80, y + rnd.uniform(-5, 5)), (b.right() - 20, y)], False), strokep(shade_of(col, .8), 3.5))
    panel(c, path, col, shade_of(col, .72), amount=16, after=lines)

def sign(c, text="NO REFUNDS", kind="wood", w=None, size=72, col=None, ink=None, rot=-3, seed=2):
    """a sign in the period's own materials (hand-lettered, slight wobble). kind:
    wood (board), post (board on a post), placard (board on a stick, held), hanging (plank on two ropes), parchment (pinned notice), banner (cloth), crate (stencil on a box).
    1-4 words; two lines allowed with '|'."""
    lines = text.split("|"); fnt = F_STENCIL if kind == "crate" else F_SLAB
    w = w or max(tw(l, fnt, size) for l in lines) + size * 1.3; lh = size * 1.12; h = lh * len(lines) + size * .9
    ink = ink or ("#2e2228" if kind in ("parchment", "placard", "banner") else ("#f6eedb" if kind in ("wood", "post", "hanging") else "#3a2a20"))
    if kind == "post": panel(c, rect(-18, 0, 18, h * 1.6 + 260), "#7a5236", "#4e3324", amount=10)
    if kind == "placard": panel(c, rect(-14, 0, 14, h / 2 + 360), "#8c5c40", "#55362c", amount=8)
    if kind == "hanging":
        for k_ in (-1, 1): ink_line(c, [(k_ * w * .32, -h / 2 - 160), (k_ * w * .36, -h / 2 + 10)], 7, C("#8a6a48"))
    c.save(); c.rotate(rot)
    if kind in ("wood", "post", "hanging"): _wood(c, rect(-w / 2, -h / 2, w / 2, h / 2, 14), col or "#9a6a40", seed)
    elif kind == "placard": panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 8), col or "#f1e6cc", PARCH_D, amount=14)
    elif kind == "parchment":
        p = smooth([(-w / 2, -h / 2), (0, -h / 2 - 8), (w / 2, -h / 2), (w / 2 + 6, 0), (w / 2, h / 2), (0, h / 2 + 10), (-w / 2, h / 2), (-w / 2 - 6, 0)], k=.06)
        panel(c, p, col or PARCH, PARCH_D, amount=16); c.drawCircle(0, -h / 2 + 22, 10, fillp(C(RED_D))); c.drawCircle(0, -h / 2 + 22, 10, strokep(INK, 4))
    elif kind == "banner":
        p = poly([(-w / 2 - 40, -h / 2), (w / 2 + 40, -h / 2), (w / 2 + 6, 0), (w / 2 + 40, h / 2), (-w / 2 - 40, h / 2), (-w / 2 - 6, 0)])
        panel(c, p, col or "#e8dcc0", "#b8a886", amount=14)
    elif kind == "crate":
        bx = rect(-w / 2, -h / 2 - 40, w / 2, h / 2 + 40, 6); _wood(c, bx, col or "#b58a55", seed, grain=False)
        for y in (-h / 2 - 40 + 22, h / 2 + 40 - 22): c.drawLine(-w / 2, y, w / 2, y, strokep(INK, 5))
        for k_ in (-1, 1): c.drawPath(poly([(k_ * w / 2, -h / 2 - 18), (k_ * w / 2 - k_ * 30, -h / 2 - 18), (-k_ * w / 2 + k_ * 30, h / 2 + 18), (-k_ * w / 2, h / 2 + 18)]), fillp(C("#000000", 26)))
    if kind in ("wood", "post", "hanging"):
        for k_ in (-1, 1): c.drawCircle(k_ * (w / 2 - 22), -h / 2 + 22, 6, fillp(C("#3a2d30")))
    for i, l in enumerate(lines):
        y = -h / 2 + size * .45 + lh * (i + .78)
        if kind == "crate": letter(c, l, 0, y, size, ink, ew=0, fn=fnt, drop=False, maxw=w - 40)
        else: letter(c, l, 0, y, size, ink, edge="#2e2228" if ink != "#2e2228" else "#2e2228", ew=size * .1 if ink != "#2e2228" else 0, fn=fnt, drop=False, hand=2.2, seed=seed + i, maxw=w - 50)
    c.restore()

def newspaper(c, masthead="THE DAILY SCROLL", headline="KING DRINKS POISON. FINE.", sub=None, date="63 BC  -  ONE OBOL", picture=None, w=780, h=1040):
    """a front page: masthead, date line, a big headline (<= 6 words, wraps to 2-3 lines), a picture (callable(c, x0, y0, x1, y1) or a placeholder), grey columns"""
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 10), "#efe9dc", "#cfc6b4", amount=18)
    letter(c, masthead, 0, -h / 2 + 100, 72, INKH, ew=0, fn=F_SERIF, drop=False, maxw=w - 70)
    for y in (-h / 2 + 128, -h / 2 + 176): c.drawLine(-w / 2 + 30, y, w / 2 - 30, y, strokep(INK, 4))
    plain(c, date, 0, -h / 2 + 162, 26, INKH, F_SERIF, align="c", maxw=w - 80)
    hs = 92; lines = wrap(headline, F_BLACK, hs, w - 70)
    while len(lines) > 3 and hs > 50: hs -= 6; lines = wrap(headline, F_BLACK, hs, w - 70)
    y = -h / 2 + 196
    for l in lines: y += hs * 1.06; plain(c, l, 0, y, hs, INKH, F_BLACK, align="c", maxw=w - 60)
    y += 26
    if sub: plain(c, sub, 0, y + 30, 34, INKH, F_SERIF, align="c", maxw=w - 80); y += 50
    px0, py0, px1, py1 = -w / 2 + 34, y + 10, w * .14, h / 2 - 40
    c.drawRect(skia.Rect.MakeLTRB(px0, py0, px1, py1), fillp(C("#d9d2c4")))
    if picture: c.save(); c.clipRect(skia.Rect.MakeLTRB(px0, py0, px1, py1)); picture(c, px0, py0, px1, py1); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(px0, py0, px1, py1), strokep(INK, 5))
    rnd = random.Random(3); yy = py0 + 14
    while yy < h / 2 - 50:
        c.drawLine(px1 + 26, yy, w / 2 - 34 - rnd.uniform(0, 50), yy, strokep(C("#8d8690"), 7)); yy += 22

def freeze_tag(c, name="THE TASTER", job="Job: eats first", problem="Problem: poison", col="#b8323c", w=640, rot=-4):
    """the freeze-frame introduction: a slanted colour strip with the name, a white card under it with the job and the problem (each <= 4 words)"""
    c.save(); c.rotate(rot)
    lines = [l for l in (job, problem) if l]; ch = 30 + 64 * len(lines)
    panel(c, rect(-w / 2 + 30, 40, w / 2 - 10, 40 + ch, 10), PAPER, PAPER_D, amount=10)
    for i, l in enumerate(lines): plain(c, l, -w / 2 + 66, 40 + 66 + i * 64, 46, INKH, F_UIB, maxw=w - 110)
    panel(c, poly([(-w / 2, -66), (w / 2 + 10, -80), (w / 2 - 10, 48), (-w / 2 + 14, 54)]), col, shade_of(col), amount=10)
    letter(c, name, 0, 22, 78, "#ffffff", maxw=w - 60)
    c.restore()

def notepad(c, title="TO DO", items=(("Become immune", True), ("Trust no one", True), ("Die of old age", "x")), w=620, hand=True):
    """a notepad page with spiral rings: title, items with a box and a tick (True), a cross ("x") or nothing (False); done items struck through"""
    rh = 92; h = 200 + rh * len(items)
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 12), "#fbf4d6", "#d9cfa6", amount=14)
    for i in range(len(items) + 1):
        y = -h / 2 + 168 + 22 + i * rh
        if y < h / 2 - 16: c.drawLine(-w / 2 + 20, y, w / 2 - 20, y, strokep(C("#9fc1dd"), 3))
    c.drawLine(-w / 2 + 92, -h / 2 + 90, -w / 2 + 92, h / 2 - 10, strokep(C("#e08a8a"), 3))
    for x in range(int(-w / 2 + 60), int(w / 2 - 30), 70):
        c.drawCircle(x, -h / 2 + 14, 13, fillp(C("#3a3340"))); c.drawPath(smooth([(x - 9, -h / 2 + 18), (x - 4, -h / 2 - 22), (x + 10, -h / 2 - 22), (x + 12, -h / 2 + 4)], False), strokep(C("#9a95a4"), 8))
    letter(c, title, 0, -h / 2 + 96, 60, INKH, ew=0, fn=F_SLAB, drop=False, hand=1.8 if hand else 0, maxw=w - 80)
    y = -h / 2 + 168
    for txt, st in items:
        bx = -w / 2 + 130; c.drawPath(rect(bx - 22, y - 26, bx + 22, y + 18, 5), strokep(INK, 5))
        if st is True: tick(c, bx + 4, y - 6, 1.15)
        elif st == "x": cross(c, bx, y - 4, 1.0)
        ww = plain(c, txt, bx + 46, y + 12, 44, "#2f3a6a", F_UIB, maxw=w - 210)
        if st is True: ink_line(c, [(bx + 40, y - 4), (bx + 52 + ww, y - 7)], 6, C("#2f3a6a"))
        y += rh

def search_bar(c, query="how to survive poison", n=None, suggestions=(), cursor=True, w=880):
    """a search bar with a typed query (n = how many letters are typed so far) and suggestions under it, the untyped part in bold"""
    q = query[:n] if n is not None else query; h = 104
    if suggestions:
        sh = 80 * len(suggestions) + 40; panel(c, rect(-w / 2 + 6, 0, w / 2 - 6, h / 2 + sh, 26), "#ffffff", "#ddd6ce", amount=10)
        for i, sg in enumerate(suggestions):
            y = h / 2 + 62 + i * 80; _glass(c, -w / 2 + 62, y - 12, .7, GREY)
            pre = sg[:len(q)] if sg.lower().startswith(q.lower()) else ""; x = -w / 2 + 110
            x += plain(c, pre, x, y, 38, "#6b6370", F_UI, maxw=w - 160); plain(c, sg[len(pre):], x, y, 38, INKH, F_UIB, maxw=w / 2 - x - 30)
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, h / 2), "#ffffff", "#ddd6ce", amount=10)
    _glass(c, -w / 2 + 64, -2, 1.0, INKH)
    ww = plain(c, q, -w / 2 + 120, 16, 44, INKH, F_UIB, maxw=w - 170)
    if cursor: c.drawLine(-w / 2 + 128 + ww, -26, -w / 2 + 128 + ww, 28, strokep(C(BLUE), 5))
def _glass(c, x, y, s, col):
    c.drawCircle(x - 5 * s, y - 5 * s, 17 * s, strokep(C(col), 7 * s)); c.drawLine(x + 7 * s, y + 7 * s, x + 21 * s, y + 21 * s, strokep(C(col), 8 * s))

def trophy(c, plate="WORST PLAN", col=GOLD, s=1.0):
    """a big gold cup on a plinth with an engraved plate"""
    c.save(); c.scale(s, s)
    for k_ in (-1, 1): c.drawPath(oval(k_ * 150, -230, 54, 70), strokep(INK, 40)); c.drawPath(oval(k_ * 150, -230, 54, 70), strokep(C(col), 22))
    cup = smooth([(-150, -330), (150, -330), (138, -190), (90, -110), (34, -80), (-34, -80), (-90, -110), (-138, -190)], k=.14)
    g = Group(out=8, inn=4); g.part(union(cup, rect(-26, -90, 26, 0), oval(0, -8, 80, 22)), C(col), C(GOLD_D), amount=26, hi=C("#fff0b0")); g.draw(c)
    c.drawPath(oval(0, -330, 150, 22), fillp(C(GOLD_D))); c.drawPath(oval(0, -330, 150, 22), strokep(INK, 6))
    panel(c, rect(-170, 0, 170, 150, 10), "#4e3324", "#2e1e15", amount=14)
    panel(c, rect(-140, 30, 140, 120, 6), "#e8c860", GOLD_D, amount=8, out=5, inn=3)
    plain(c, plate, 0, 90, 44, INKH, F_BLACK, align="c", maxw=255)
    c.restore()

def medal(c, text="1st", ribbon=("#b8323c", "#2f6fae"), col=GOLD, s=1.0):
    """a medal on a V ribbon with a short word on the disc"""
    c.save(); c.scale(s, s)
    for k_, rc in ((-1, ribbon[0]), (1, ribbon[1])): panel(c, poly([(k_ * 30, -300), (k_ * 110, -300), (k_ * 40, -40), (k_ * -24, -60)]), rc, shade_of(rc), amount=10)
    g = Group(out=8, inn=4); g.part(oval(0, 40, 120, 120), C(col), C(GOLD_D), amount=24); g.draw(c)
    c.drawPath(oval(0, 40, 92, 92), strokep(C(GOLD_D), 6)); letter(c, text, 0, 70, 84, "#fff3b0", edge=GOLD_D, ew=10, drop=False, maxw=160)
    c.restore()

def rosette(c, lines=("BEST", "SURVIVOR"), col="#2f6fae", ring=GOLD, s=1.0):
    """a prize rosette: pleated ring, two tails, 1-3 short lines on the disc"""
    c.save(); c.scale(s, s)
    for k_ in (-1, 1): panel(c, poly([(k_ * 10, 40), (k_ * 90, 40), (k_ * 120, 330), (k_ * 80, 300), (k_ * 50, 340)]), col, shade_of(col), amount=10)
    pl = smooth([((190 + (16 if i % 2 else 0)) * math.cos(math.radians(i * 10)), (190 + (16 if i % 2 else 0)) * math.sin(math.radians(i * 10))) for i in range(36)], k=.1)
    panel(c, pl, col, shade_of(col), amount=16); panel(c, oval(0, 0, 150, 150), ring, GOLD_D, amount=14)
    c.drawPath(oval(0, 0, 128, 128), fillp(C(PAPER))); c.drawPath(oval(0, 0, 128, 128), strokep(INK, 5))
    n = len(lines); sz = 52 if n <= 2 else 40
    for i, l in enumerate(lines): plain(c, l, 0, (i - (n - 1) / 2) * sz * 1.1 + sz * .36, sz, INKH, F_BLACK, align="c", maxw=220)
    c.restore()

def certificate(c, title="CERTIFICATE", kind="OF IMMUNITY", name="Mithridates VI", line="for drinking poison daily", seal=True, w=880, h=640):
    """a parchment certificate: border, title, kind, the name big, one line, a wax seal with ribbons, a signature squiggle"""
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 8), "#f4e7c4", PARCH_D, amount=18)
    for d, wd in ((26, 6), (40, 3)): c.drawPath(rect(-w / 2 + d, -h / 2 + d, w / 2 - d, h / 2 - d, 4), strokep(C("#9a7440"), wd))
    for kx in (-1, 1):
        for ky in (-1, 1): c.drawPath(_star4(kx * (w / 2 - 33), ky * (h / 2 - 33), 22, 6), fillp(C("#9a7440")))
    letter(c, title, 0, -h / 2 + 130, 74, "#6b4a2a", ew=0, fn=F_SLAB, drop=False, maxw=w - 140)
    plain(c, kind, 0, -h / 2 + 190, 42, "#6b4a2a", F_SERIF, align="c", maxw=w - 160)
    plain(c, name, 0, -h / 2 + 320, 80, INKH, F_SERIF, align="c", maxw=w - 140); c.drawLine(-w / 2 + 120, -h / 2 + 340, w / 2 - 120, -h / 2 + 340, strokep(C("#9a7440"), 3))
    plain(c, line, 0, -h / 2 + 405, 40, INKH, F_UI, align="c", maxw=w - 160)
    c.drawPath(smooth([(w * .06, h / 2 - 110), (w * .12, h / 2 - 150), (w * .16, h / 2 - 100), (w * .2, h / 2 - 140), (w * .26, h / 2 - 104), (w * .36, h / 2 - 120)], False), strokep(C("#2f3a6a"), 5))
    c.drawLine(w * .04, h / 2 - 90, w * .38, h / 2 - 90, strokep(C("#9a7440"), 3))
    if seal:
        sx, sy = -w * .28, h / 2 - 120
        for k_ in (-1, 1): panel(c, poly([(sx + k_ * 10, sy), (sx + k_ * 54, sy), (sx + k_ * 70, sy + 150), (sx + k_ * 44, sy + 128), (sx + k_ * 26, sy + 156)]), "#b8323c", RED_D, amount=8, out=5, inn=3)
        wax = smooth([((74 + (7 if i % 2 else -3)) * math.cos(math.radians(i * 22.5)) + sx, (74 + (7 if i % 2 else -3)) * math.sin(math.radians(i * 22.5)) + sy) for i in range(16)], k=.14)
        panel(c, wax, "#a8222c", "#6e1420", amount=12); c.drawPath(oval(sx, sy, 46, 46), strokep(C("#6e1420"), 5)); c.drawPath(_star(sx, sy, 28, 12), fillp(C("#6e1420")))

def big_word(c, text="YOU DIED", col=RED, size=170, fn=F_IMPACT, edge=INKH, rot=0):
    """a giant game or comic word over the picture (GAME OVER, NOPE, WAR: OVER)"""
    letter(c, text, 0, size * .36, size, col, edge=edge, ew=size * .12, fn=fn, rot=rot, maxw=960)

def notification(c, app="MESSENGER", text="Rome has declared war", who=None, head=None, w=900):
    """a notification banner as it drops from the top of a phone screen"""
    h = 170; panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 40), "#fbf8f1", PAPER_D, amount=10)
    avatar(c, -w / 2 + 86, 0, 52, who, head)
    plain(c, app, -w / 2 + 160, -22, 30, GREY, F_BLACK, maxw=w - 260); plain(c, "now", w / 2 - 36, -22, 28, GREY, F_UI, align="r")
    plain(c, text, -w / 2 + 160, 40, 44, INKH, F_UIB, maxw=w - 200)

def stink(c, n=3, col="#7c9a3a", h=150):
    """wavy stink lines rising from (0, 0)"""
    for i in range(n):
        x = (i - (n - 1) / 2) * 44; p = smooth([(x, 0), (x + 18, -h * .25), (x - 14, -h * .5), (x + 16, -h * .75), (x, -h)], False)
        c.drawPath(p, strokep(INK, 16)); c.drawPath(p, strokep(C(col), 8))

def sparkle(c, r=40, col="#fff3b0"):
    """one four-point sparkle (a glint on a prize, a ring, a smug face)"""
    p = _star4(0, 0, r, r * .26); c.drawPath(p, strokep(INK, max(5, r * .18))); c.drawPath(p, fillp(C(col)))

def question(c, text="?", size=150, col="#ffffff", rot=8):
    """a big ? or ! popping over a head"""
    letter(c, text, 0, size * .36, size, col, fn=F_HEAVY, rot=rot)


# ---- added for the Director's requests (agents/director/out/gag_kit_requests.md)
def slide(c, title="THE PLAN", bullets=("Step 1: poison", "Step 2: ???", "Step 3: empire"), w=860, h=600):
    """a presentation slide: title bar, 3 bullets (each <= 4 words), page number"""
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 12), "#ffffff", "#dcd6e0", amount=16)
    c.drawPath(rect(-w / 2, -h / 2, w / 2, -h / 2 + 130, 12), fillp(C("#3f5f9a"))); c.drawPath(rect(-w / 2, -h / 2, w / 2, h / 2, 12), strokep(INK, 6))
    letter(c, title, 0, -h / 2 + 92, 66, "#ffffff", maxw=w - 80)
    for i, b in enumerate(bullets):
        y = -h / 2 + 230 + i * 110; c.drawCircle(-w / 2 + 70, y - 16, 11, fillp(C("#3f5f9a")))
        plain(c, b, -w / 2 + 104, y, 56, INKH, F_UIB, maxw=w - 150)
    plain(c, "2", w / 2 - 30, h / 2 - 22, 26, GREY, F_UI, align="r")

def price_tag(c, text="1 HOUSE", col="#f4e7c4", string=True, rot=-8):
    """a card tag on a string: the price or a verdict (1-2 words)"""
    c.save(); c.rotate(rot); w = max(220, tw(text, F_BLACK, 62) + 120); h = 130
    p = poly([(-w / 2 + 50, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2 + 50, h / 2), (-w / 2, 0)])
    panel(c, p, col, PARCH_D, amount=12); c.drawCircle(-w / 2 + 40, 0, 12, fillp(C("#6f7f8f"))); c.drawCircle(-w / 2 + 40, 0, 12, strokep(INK, 4))
    if string: ink_line(c, [(-w / 2 + 40, 0), (-w / 2 - 40, -50), (-w / 2 - 90, -130)], 5, C("#8a6a48"))
    plain(c, text, 25, 22, 62, INKH, F_BLACK, align="c", maxw=w - 90); c.restore()

def tracking(c, title="DELIVERY STATUS", steps=(("Left harbour", True), ("At sea", True), ("Harbour floor", "x")), w=820):
    """delivery tracking: a title, steps on a line with ticked dots; state True done, False to come, "x" failed"""
    n = len(steps); rh = 120; h = 130 + rh * n
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 26), PAPER, PAPER_D, amount=14)
    letter(c, title, 0, -h / 2 + 78, 48, INKH, ew=0, fn=F_BLACK, drop=False, maxw=w - 80)
    x = -w / 2 + 90; y0 = -h / 2 + 160
    for i, (txt, st) in enumerate(steps):
        y = y0 + i * rh
        if i < n - 1: c.drawLine(x, y, x, y + rh, strokep(C(GREEN if st is True else "#c9c2cc"), 12))
        col = GREEN if st is True else (RED if st == "x" else "#c9c2cc"); c.drawCircle(x, y, 26, fillp(C(col))); c.drawCircle(x, y, 26, strokep(INK, 5))
        if st is True: ink_line(c, [(x - 11, y), (x - 3, y + 9), (x + 13, y - 10)], 7, C("#ffffff"))
        elif st == "x": cross(c, x, y, .6, "#ffffff", 7)
        plain(c, txt, x + 60, y + 18, 52, INKH if st is not False else GREY, F_UIB, maxw=w - 200)

def status_line(c, label="STATUS:", value="IMMUNE (MOSTLY)", col=GOLD, rot=-4):
    """a game status line: small label, big value"""
    letter(c, label, 0, -40, 50, "#ffffff", rot=rot, maxw=900); letter(c, value, 0, 50, 84, col, rot=rot, maxw=960)

def button_prompt(c, question="SURRENDER?", yes="YES", no="NO", cursor=1, w=760):
    """a yes/no game prompt; cursor: 0 none, 1 over YES, 2 over NO, or (x, y) local"""
    h = 380; panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 30), UI_DARK, "#171319", amount=14)
    letter(c, question, 0, -h / 2 + 120, 84, "#ffffff", maxw=w - 80)
    for k_, (t, col) in enumerate(((yes, "#3f9a52"), (no, "#c23a35"))):
        cx = (-1 if k_ == 0 else 1) * w * .24; panel(c, rect(cx - 150, 30, cx + 150, 140, 26), col, shade_of(col), amount=10, out=6, inn=3)
        letter(c, t, cx, 108, 62, "#ffffff", maxw=260)
    if cursor:
        cx, cy = ((-w * .24 + 40, 120) if cursor == 1 else (w * .24 + 40, 120)) if cursor in (1, 2) else cursor
        draw_hand(c, cx, cy + 90, -12, "point", scale=1.1)

def no_sign(c, r=120, inner=None):
    """the red prohibition ring and bar, over any icon: inner = callable(c, r) drawn first"""
    if inner: inner(c, r)
    ring = minus(oval(0, 0, r, r), oval(0, 0, r * .78, r * .78)); bar = turned(rect(-r * .82, -r * .12, r * .82, r * .12), 45)
    shp = union(ring, inter(bar, oval(0, 0, r * .9, r * .9))); c.drawPath(shp, strokep(INK, 10)); c.drawPath(shp, fillp(C(RED)))

# small icons for bubbles: each f(c, r) centred on 0, 0
def icon_coin(c, r):
    c.drawCircle(0, 0, r, fillp(C(GOLD))); c.drawCircle(0, 0, r, strokep(INK, max(4, r * .1))); c.drawCircle(0, 0, r * .7, strokep(C(GOLD_D), max(3, r * .07)))
    plain(c, "$", 0, r * .36, r * 1.0, GOLD_D, F_BLACK, align="c")
def icon_skull(c, r):
    sk = union(oval(0, -r * .12, r * .8, r * .72), rect(-r * .42, r * .3, r * .42, r * .78, r * .12)); c.drawPath(sk, strokep(INK, max(4, r * .12))); c.drawPath(sk, fillp(C(PAPER)))
    for k_ in (-1, 1): c.drawPath(oval(k_ * r * .3, -r * .1, r * .18, r * .22), fillp(C(INKH)))
    for k_ in (-1, 0, 1): c.drawLine(k_ * r * .16, r * .5, k_ * r * .16, r * .78, strokep(INK, max(3, r * .07)))
def icon_bottle(c, r):
    b = union(oval(0, r * .22, r * .52, r * .58), rect(-r * .17, -r * .8, r * .17, -r * .1, 4)); c.drawPath(b, strokep(INK, max(4, r * .12))); c.drawPath(b, fillp(C("#c9b48a")))
    c.drawPath(inter(b, rect(-r, r * .1, r, r)), fillp(C("#a8e04a"))); c.drawPath(b, strokep(INK, max(3, r * .06)))
def icon_crown(c, r):
    cr = poly([(-r * .8, r * .5), (-r * .8, -r * .45), (-r * .4, 0), (0, -r * .7), (r * .4, 0), (r * .8, -r * .45), (r * .8, r * .5)]); c.drawPath(cr, strokep(INK, max(4, r * .12))); c.drawPath(cr, fillp(C(GOLD)))
def icon_heart(c, r):
    p = smooth([(0, -r * .35), (r * .5, -r * .95), (r, -r * .45), (r * .85, r * .15), (0, r * .95), (-r * .85, r * .15), (-r, -r * .45), (-r * .5, -r * .95)], k=.18); c.drawPath(p, strokep(INK, max(4, r * .12))); c.drawPath(p, fillp(C("#e2403e")))
def icon_sword(c, r):
    bl = poly([(-r * .1, r * .3), (-r * .1, -r * .85), (0, -r), (r * .1, -r * .85), (r * .1, r * .3)]); c.save(); c.rotate(35)
    c.drawPath(bl, strokep(INK, max(4, r * .1))); c.drawPath(bl, fillp(C("#d5dbe3"))); c.drawPath(rect(-r * .4, r * .28, r * .4, r * .42, 4), fillp(C(GOLD))); c.drawPath(rect(-r * .4, r * .28, r * .4, r * .42, 4), strokep(INK, 4))
    c.drawPath(rect(-r * .09, r * .42, r * .09, r * .85, 4), fillp(C("#6b4a3a"))); c.restore()
def icon_tick(c, r): tick(c, 0, 0, r / 22)
def icon_cross(c, r): cross(c, 0, 0, r / 18)
def icon_text(t):
    return lambda c, r: letter(c, t, 0, r * .4, r * 1.2, "#ffffff", maxw=r * 2.4)
ICONS = dict(coin=icon_coin, skull=icon_skull, bottle=icon_bottle, crown=icon_crown, heart=icon_heart, sword=icon_sword, tick=icon_tick, cross=icon_cross)

def bubble(c, kind="speech", icons=("bottle", "=", "skull"), text=None, w=None, h=240, tail=(-1, 1), n=None):
    """a speech or thought bubble holding 1-3 icons (names from ICONS, a callable(c, r), or "=" "+" "?" "!" as signs) or a short text.
    n = how many icons are shown so far (to pop one per word). tail: direction of the tail (x sign, y sign)."""
    items = list(icons)[:n] if (icons and n is not None) else list(icons or ())
    k = max(1, len(icons or ())) ; r = 70
    w = w or (max(320, k * 170 + 80) if not text else tw(text, F_HEAVY, 64) + 140)
    tx, ty = tail
    if kind == "thought":
        bub = union(*[oval(math.cos(math.radians(a)) * w * .4, math.sin(math.radians(a)) * h * .33, w * .2, h * .3) for a in range(0, 360, 40)], oval(0, 0, w * .44, h * .38))
        for i, (dx, dy, rr) in enumerate(((w * .36, h * .56, 26), (w * .46, h * .78, 16))): c.drawPath(oval(tx * dx, ty * dy, rr, rr), strokep(INK, 9)); c.drawPath(oval(tx * dx, ty * dy, rr, rr), fillp(C("#ffffff")))
    else:
        bub = union(rect(-w / 2, -h / 2, w / 2, h / 2, h * .42), poly([(tx * w * .12, ty * h * .3), (tx * w * .42, ty * h * .82), (tx * w * .3, ty * h * .3)]))
    panel(c, bub, "#ffffff", "#ddd6ce", amount=10, out=7, inn=3)
    if text: letter(c, text, 0, 22, 64, INKH, ew=0, drop=False, maxw=w - 80)
    x0 = -(len(icons) - 1) * 85
    for i, ic in enumerate(items):
        x = x0 + i * 170; c.save(); c.translate(x, 0)
        if callable(ic): ic(c, r)
        elif ic in ICONS: ICONS[ic](c, r)
        else: letter(c, ic, 0, 30, 96, INKH, ew=0, drop=False)
        c.restore()

def puff(c, r=60, col="#efe9e2", seed=3):
    """a dust or smoke puff (a fall, an exit, a 'poof')"""
    rnd = random.Random(seed); p = union(*[oval(rnd.uniform(-r, r), rnd.uniform(-r * .4, r * .3), r * rnd.uniform(.45, .7), r * rnd.uniform(.4, .6)) for _ in range(7)])
    c.drawPath(p, strokep(INK, 8)); c.drawPath(p, fillp(C(col))); dx, dy = doodle.sh_off(r * .2); c.drawPath(minus(p, moved(p, dx, dy)), fillp(C("#cbc3cf")))

def speed_lines(c, length=260, n=5, gap=34, dir=-1):
    """motion lines trailing behind a moving thing (dir -1 = lines to the left)"""
    for i in range(n):
        y = (i - (n - 1) / 2) * gap; L = length * (.6 + .4 * ((i * 37) % 5) / 4); ink_line(c, [(0, y), (dir * L, y)], 9)

def heat_lines(c, n=3, h=120, col="#ffffff"):
    """wavy lines rising (hunger, heat, smell without the green)"""
    stink(c, n, col, h)

def sound_word(c, text="thud", size=96, col="#ffffff", rot=-8, seed=5):
    """a drawn sound word in our hand (no sound in the video: the word does it)"""
    letter(c, text, 0, size * .36, size, col, fn=F_HEAVY, rot=rot, hand=4, seed=seed)

def tally(c, n=7, col="#efe9dc", h=110):
    """chalk tally marks scratched on a wall: groups of five"""
    x = 0; rnd = random.Random(n)
    for i in range(n):
        if i % 5 == 4: ink_line(c, [(x - 4 * 34 - 16, h * .78), (x - 34 + 16, h * .22)], 9, C(col)); x += 40; continue
        ink_line(c, [(x + rnd.uniform(-3, 3), 0), (x + rnd.uniform(-3, 3), h)], 9, C(col)); x += 34

def hang_tag(c, text="DO NOT EAT", col=PARCH, rot=10):
    """a paper tag hanging on a string from (0, 0) (tie it to a bottle neck, a crate, a crown)"""
    ink_line(c, [(0, 0), (10, 60), (4, 120)], 4.5, C("#8a6a48")); c.save(); c.translate(4, 120); c.rotate(rot)
    w = max(200, tw(text, F_BLACK, 44) + 70); p = poly([(-30, 0), (30, 0), (w / 2, 30), (w / 2, 120), (-w / 2, 120), (-w / 2, 30)])
    panel(c, p, col, PARCH_D, amount=10, out=6, inn=3); c.drawCircle(0, 16, 8, strokep(INK, 4))
    plain(c, text, 0, 90, 44, INKH, F_BLACK, align="c", maxw=w - 40); c.restore()

def carved(c, text="HERE LIES A TASTER", w=None, size=64, col="#b9b2a6"):
    """a line cut into stone: dark inner shadow on top, light lip below"""
    f = font(F_SLAB, size); w = w or f.measureText(text) + 80; h = size * 1.6
    panel(c, rect(-w / 2, -h / 2, w / 2, h / 2, 8), col, shade_of(col, .78), amount=12)
    x0 = -f.measureText(text) / 2; y = size * .36
    c.drawString(text, x0, y + 3, f, fillp(C("#f4efe6", 160))); c.drawString(text, x0, y, f, fillp(shade_of(col, .42))); c.drawString(text, x0, y - 2, f, fillp(shade_of(col, .25)))

def wanted(c, title="WANTED", who=None, head=None, expr="smug", reward="REWARD: 1 TALENT", w=560, h=760):
    """a wanted poster: big title, a portrait (kit head), one reward line"""
    p = smooth([(-w / 2, -h / 2), (0, -h / 2 - 8), (w / 2, -h / 2), (w / 2 + 6, 0), (w / 2, h / 2), (0, h / 2 + 10), (-w / 2, h / 2), (-w / 2 - 6, 0)], k=.06)
    panel(c, p, PARCH, PARCH_D, amount=16); letter(c, title, 0, -h / 2 + 130, 104, "#4e3324", ew=0, fn=F_SLAB, drop=False, maxw=w - 60)
    c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 60, -h / 2 + 170, w / 2 - 60, h / 2 - 150), fillp(C("#e4cf9c"))); c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 60, -h / 2 + 170, w / 2 - 60, h / 2 - 150), strokep(INK, 5))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(-w / 2 + 60, -h / 2 + 170, w / 2 - 60, h / 2 - 150)); c.translate(0, 60); c.scale(1.25, 1.25)
    hd = dict(head or (cast_head(who) if who else {})); hd.update(REACTIONS[expr][0] if expr in REACTIONS else _expr_of(expr)); draw_head(c, **hd); c.restore()
    plain(c, reward, 0, h / 2 - 70, 46, "#4e3324", F_SLAB, align="c", maxw=w - 70)
def _expr_of(name):
    try:
        import mithridates as M; return dict(M.EXPR.get(name, {}))
    except Exception: return {}

def stamp_in(c, sp, x, y, t):
    """a kept stamp coming down onto the paper: t 0..1 over about 9 frames. It drops from 1.35x, eased (no bounce), the ink fades up as it lands."""
    if t <= 0: return
    u = min(1.0, t); e = 1 - (1 - u) ** 3; put(c, sp, x, y, alpha=min(1.0, .25 + u * 1.2), scale=1.35 - .35 * e)

# ============================================================ 4. keeping them as images
ITEMS = {f.__name__: f for f in (chat_screen, review_card, receipt, progress_bar, scoreboard, health_bar, hearts_bar, plus_one, achievement, quest_log, stamp,
                                  label_arrow, sign, newspaper, freeze_tag, notepad, search_bar, trophy, medal, rosette, certificate, big_word, notification,
                                  stink, sparkle, question, trophy_icon, slide, price_tag, tracking, status_line, button_prompt, no_sign, bubble, puff,
                                  speed_lines, heat_lines, sound_word, tally, hang_tag, carved, wanted)}

def draw(c, item, x, y, s=1.0, rot=0, **kw):
    """draw an overlay now (vector): fine for stills; for video keep it with sprite()"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if item == "trophy_icon": trophy_icon(c, 0, 0, 1.0, **kw)
    else: ITEMS[item](c, **kw)
    c.restore()

class Sprite:
    __slots__ = ("img", "ox", "oy")
    def __init__(self, img, ox, oy): self.img, self.ox, self.oy = img, ox, oy      # (ox, oy) = where the drawing's (0, 0) sits inside img
    @property
    def size(self): return self.img.width(), self.img.height()

_KEEP = {}
def sprite(item, s=1.0, rot=0, pad=2400, **kw):
    """the overlay drawn once into a trimmed, premultiplied image, kept by its arguments (stable repr). Per frame use put()."""
    key = (item, round(s, 4), round(rot, 3), repr(sorted(kw.items(), key=lambda t: t[0])))
    if key in _KEEP: return _KEEP[key]
    surf = skia.Surface(pad, pad); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0)); draw(c, item, pad / 2, pad / 2, s, rot, **kw)
    img = surf.makeImageSnapshot(); a = img.toarray()[:, :, 3]
    ys = a.any(1).nonzero()[0]; xs = a.any(0).nonzero()[0]
    if len(xs) == 0: sp = Sprite(img.makeSubset(skia.IRect.MakeWH(1, 1)).makeRasterImage(), 0, 0)
    else:
        l, t, r, b = max(0, xs[0] - 2), max(0, ys[0] - 2), min(pad, xs[-1] + 3), min(pad, ys[-1] + 3)
        sp = Sprite(img.makeSubset(skia.IRect.MakeLTRB(int(l), int(t), int(r), int(b))).makeRasterImage(), pad / 2 - l, pad / 2 - t)
    _KEEP[key] = sp; return sp

def put(c, sp, x, y, alpha=1.0, scale=1.0):
    """draw a kept overlay with its (0, 0) at (x, y). At scale 1 and whole pixels this is the cheap path (about 1-3 ms); a pop-in overshoot may scale it."""
    p = None if alpha >= .999 else skia.Paint(Alphaf=max(0.0, alpha))
    if abs(scale - 1) < 1e-3: c.drawImage(sp.img, round(x - sp.ox), round(y - sp.oy), skia.SamplingOptions(), p); return
    c.save(); c.translate(x, y); c.scale(scale, scale); c.drawImage(sp.img, -sp.ox, -sp.oy, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()

def pop_scale(t, over=.12):
    """an overlay's arrival: 0 -> 1.12 -> 1 over t in 0..1 (use about 8 frames: 5 up, 3 settle). The sound-free 'sting'."""
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    if t < .62: u = t / .62; return (1 + over) * (1 - (1 - u) ** 3)
    u = (t - .62) / .38; return 1 + over * (1 - u * u * (3 - 2 * u))

def grey_out(buf, k=1.0, tint=(1.0, .98, .94)):
    """freeze-frame grey-out on an opaque BGRA numpy frame, in place (k 0..1). Run it before the overlay that labels the freeze."""
    import numpy as np
    bgr = buf[:, :, :3].astype(np.float32); y = bgr @ np.array([.0722, .7152, .2126], np.float32)
    g = np.stack([y * tint[2], y * tint[1], y * tint[0]], -1)
    buf[:, :, :3] = np.clip(bgr * (1 - k) + g * k, 0, 255).astype(np.uint8)
