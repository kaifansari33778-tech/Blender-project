"""Butterfly & Cockroach, batch B drawings (Artist B, 2026-12-06): shots 27-54.
Built on butterfly.py (cast, insects, sneaker, dog) and butterfly_b.py (places). Nothing here changes those files.

    paddle(c, x, y, s, text="AWW"|"EW"|"?", back=False, ang=0, sx=1.0)   the talent-show scorecard: white card, black letters, wooden stick; (x, y) = card centre
    heart(c, x, y, r, col)                                               a heart icon (shot 31)
    scales(c, x, y, s, tilt=0, labels=("RIGHT", "WRONG"), stone=False)    Lady Justice's scales seen in profile; (x, y) = the top of the post (pivot)
    blindfold(c, hx, hy, R, yaw=0, pitch=0, lift=0.0, side=1)             the band over a head (head centre hx, hy, radius R); lift 0..1 folds the corner on 'side' up
    marble(buf)                                                           a finished figure layer turned to pale marble (lines kept)
    person_top(c, who, x, y, s, ang=0, arms="down")                       a cast member seen from straight above (shot 29): head/hair, shoulders, sleeves, ball hands, shoes
    tag_plate(c, x, y, l1, l2)                                            the source tag (2 lines), top-left
    cup_top(c, x, y, s, tip=0.0)                                          a coffee mug from straight above; tip 0..1 (tipping toward +x)
    splash_top(c, x, y, s, p, seed)                                       coffee spreading across a page from above, p 0..1
    desk_top(c)                                                           the boss's desk from straight above (laminate, keyboard, mouse, pen, phone, monitor foot)
    lens_paths(cx, cy)                                                    the two lens shapes of the tinted glasses seen from inside (POV), and the frame
    column(c, x0, x1, y0, y1, top_w, ...)                                 a marble column in perspective (worm's-eye: top narrower)
    speech(c, lines, x, y, size, align)                                   spoken words beside the speaker (white capitals, dark edge)
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, skia
import doodle as D
import mithridates as M
import musashi as MS
import gags
import butterfly as B
from doodle import C, fillp, strokep, poly, smooth, oval, rect, moved, minus, union, inter, ink_line
from musashi import INKB, hexmix
from mithridates import S

W, H = 1080, 1920
PAPER, CARD_INK, STICK, STICK_D = "#fbf8f0", "#1c1618", "#b88a5a", "#7a5634"
BRASS, BRASS_D, BRASS_L = "#c89a48", "#7a5a26", "#f2d690"
MARBLE, MARBLE_D, MARBLE_L = "#e6e4e0", "#b4b2b8", "#fbfaf8"

# ================================================================== the scorecard paddle
def paddle(c, x, y, s=1.0, text="AWW", back=False, ang=0.0, sx=1.0, stick=True):
    """a white card on a stick, held up (x, y = the card centre). sx < 1 squeezes it sideways (the flip); back = the plain back of the card"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(max(.02, sx), 1.0)
    w, h = 150 * s, 110 * s
    if stick:
        st = rect(-11 * s, h - 6 * s, 11 * s, h + 230 * s, 6 * s); c.drawPath(st, fillp(C(STICK))); c.drawPath(rect(2 * s, h - 6 * s, 11 * s, h + 230 * s, 4 * s), fillp(C(STICK_D)))
        c.drawPath(st, strokep(INKB, 4.5 * s))
    card = rect(-w, -h, w, h, 16 * s)
    c.drawPath(moved(card, 7 * s, 9 * s), fillp(C("#1a1020", 70)))
    c.drawPath(card, fillp(C(PAPER if not back else "#e9e2d2")))
    c.drawPath(inter(card, rect(-w, h * .55, w, h + 2)), fillp(C("#d8d2c6")))                 # one shadow shape on the lower edge
    c.drawPath(card, strokep(INKB, 6 * s))
    if back:
        c.drawPath(rect(-w + 22 * s, -h + 22 * s, w - 22 * s, h - 22 * s, 10 * s), strokep(C("#c8bea8"), 5 * s))
    else:
        size = 170 * s
        tw = gags.tw(text, gags.F_BLACK, size)
        if tw > 2 * w * .8: size *= 2 * w * .8 / tw
        gags.letter(c, text, 0, size * .37, size, fill=CARD_INK, edge=PAPER, ew=1, fn=gags.F_BLACK, drop=False)
    c.restore()

# ================================================================== heart icon
def heart(c, x, y, r=60, col="#e2505e"):
    p = skia.Path(); p.moveTo(x, y + r * .95)
    p.cubicTo(x - r * 1.5, y + r * .05, x - r * 1.05, y - r * 1.05, x, y - r * .45)
    p.cubicTo(x + r * 1.05, y - r * 1.05, x + r * 1.5, y + r * .05, x, y + r * .95); p.close()
    c.drawPath(moved(p, r * .06, r * .1), fillp(C("#1a1020", 60)))
    c.drawPath(p, fillp(C(col)))
    c.drawPath(inter(p, moved(p, r * .22, r * .2)), fillp(C(hexmix(col, "#ffffff", .0))))
    c.drawPath(minus(p, moved(p, -r * .12, -r * .14)), fillp(C(hexmix(col, "#3a1020", .35))))
    c.drawPath(p, strokep(INKB, max(3, r * .09)))
    c.drawPath(oval(x - r * .45, y - r * .3, r * .16, r * .1), fillp(C("#ffffff", 200)))

# ================================================================== Lady Justice's scales
def _pan(c, x, y, s, label, stone):
    col, dk, lt = (MARBLE, MARBLE_D, MARBLE_L) if stone else (BRASS, BRASS_D, BRASS_L)
    for dx in (-80, 0, 80):                                                   # three chains to the pan's rim
        ink_line(c, [(x, y - 250 * s), (x + dx * s, y - 4 * s)], 3.6 * s, C(dk))
    bowl = skia.Path(); bowl.moveTo(x - 120 * s, y); bowl.cubicTo(x - 100 * s, y + 70 * s, x + 100 * s, y + 70 * s, x + 120 * s, y); bowl.close()
    c.drawPath(bowl, fillp(C(col))); c.drawPath(inter(bowl, rect(x, y - 10, x + 140 * s, y + 90 * s)), fillp(C(dk, 120)))
    c.drawPath(oval(x, y, 120 * s, 14 * s), fillp(C(lt))); c.drawPath(oval(x, y, 120 * s, 14 * s), strokep(INKB, 4 * s))
    c.drawPath(bowl, strokep(INKB, 5 * s))
    if label:
        sz = 30 * s * (1.0 if len(label) <= 5 else .9)
        gags.letter(c, label, x, y + 40 * s, sz, fill=hexmix(dk, "#000000", .35), edge=lt, ew=sz * .06, fn=gags.F_BLACK, drop=False)
    c.drawCircle(x, y - 252 * s, 7 * s, fillp(C(dk)))
def scales(c, x, y, s=1.0, tilt=0.0, labels=("RIGHT", "WRONG"), stone=False, post=True, only=None):
    """the balance in profile: a post rising to the pivot (x, y), a beam of 2 x 300 s turned by tilt degrees, chains, two pans hanging straight down.
    only = "post" | "beam" (beam, finial, pivot) | "pan_l" | "pan_r" (one pan with its chains, hung from that beam end at tilt): the parts kept apart for animation"""
    col, dk, lt = (MARBLE, MARBLE_D, MARBLE_L) if stone else (BRASS, BRASS_D, BRASS_L)
    if only == "post": post = True
    if post and only in (None, "post"):
        ps = rect(x - 14 * s, y, x + 14 * s, y + 620 * s, 6 * s); c.drawPath(ps, fillp(C(col))); c.drawPath(rect(x + 2 * s, y, x + 14 * s, y + 620 * s), fillp(C(dk, 140)))
        c.drawPath(ps, strokep(INKB, 5 * s))
    a = math.radians(tilt); L = 300 * s
    ends = [(x - L * math.cos(a), y - L * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a))]
    if only == "post": return
    for i, ((ex, ey), lab) in enumerate(zip(ends, labels)):
        if only in (None, ("pan_l", "pan_r")[i]): _pan(c, ex, ey + 250 * s, s, lab, stone)
    if only in ("pan_l", "pan_r"): return
    c.save(); c.translate(x, y); c.rotate(tilt)
    bm = smooth([(-L - 10 * s, -6 * s), (-60 * s, -14 * s), (0, -20 * s), (60 * s, -14 * s), (L + 10 * s, -6 * s), (L + 10 * s, 8 * s), (0, 10 * s), (-L - 10 * s, 8 * s)], k=.1)
    c.drawPath(bm, fillp(C(col))); c.drawPath(inter(bm, rect(-L - 20 * s, 0, L + 20 * s, 20 * s)), fillp(C(dk, 150))); c.drawPath(bm, strokep(INKB, 5 * s))
    for sx_ in (-1, 1): c.drawCircle(sx_ * (L + 4 * s), 0, 11 * s, fillp(C(lt))); c.drawCircle(sx_ * (L + 4 * s), 0, 11 * s, strokep(INKB, 3.5 * s))
    c.restore()
    c.drawPath(oval(x, y - 34 * s, 22 * s, 30 * s), fillp(C(col))); c.drawPath(oval(x, y - 34 * s, 22 * s, 30 * s), strokep(INKB, 4.5 * s))     # the finial
    c.drawCircle(x, y, 16 * s, fillp(C(lt))); c.drawCircle(x, y, 16 * s, strokep(INKB, 4 * s))

# ================================================================== Lady Justice (a marble statue; cast id "justice")
D.HAIRCOL["stone"] = ("#d8d4cc", "#a8a29a")
def _justice(view, d):
    return S(dict(hair="bun", hair_col="stone", seed=3, brow_w=1.1, marks=("lashes",)),
             dict(build="mid", robe=True, cloth="#e2ded6", legs=None, shoe="sandal", shoes="#d0ccc4", clothing=[D.wrap("#d6d2ca", side=1, curved=True), D.pleats(6, 330)]),
             dict(w=56, reach=1.0, hand_scale=.9, cuff="#e2ded6"), scale=1.0)
M.CAST["justice"] = _justice
HEAD_LOG = []                                                                 # (screen x, y, radius, yaw, pitch) of every head drawn (cleared by the caller)
_HB_PREV = D.draw_head
def _head_log(c, yaw=0, pitch=0, **kw):
    m = c.getTotalMatrix(); p0 = m.mapXY(0, 0); p1 = m.mapXY(100, 0)
    HEAD_LOG.append((p0.x(), p0.y(), math.hypot(p1.x() - p0.x(), p1.y() - p0.y()), yaw, pitch, kw.get("back", False)))
    return _HB_PREV(c, yaw=yaw, pitch=pitch, **kw)
_head_log._orig = getattr(_HB_PREV, "_orig", _HB_PREV)
D.draw_head = _head_log
def marble(buf, cool=(222, 224, 228), k=.88):
    """turn a finished colour layer to pale marble: grey value kept, a cool stone tint, the darkest lines kept dark"""
    a = buf[:, :, 3:4].astype(np.float32) / 255.0
    rgb = buf[:, :, :3].astype(np.float32); un = np.where(a > 0, rgb / np.maximum(a, 1e-3), 0)
    g = un.mean(axis=2, keepdims=True); g = np.where(g < 80, g * .8, 255 - (255 - g) * k)
    t = np.array(cool, np.float32)[::-1] / 255.0
    out = np.clip(g * t * (1.06), 0, 255)
    buf[:, :, :3] = np.clip(out * a, 0, 255).astype(np.uint8); return buf
def blindfold(c, hx, hy, R, yaw=0.0, pitch=0.0, lift=0.0, side=1, col="#efece6", dk="#bdb8b0", hand=False, look=0.0):
    """the blindfold band hugging the head ball over the eyes (head units: R = 100); the knot and two ends on the back of the head.
    lift 0..1: the lower edge over the eye on `side` is pinched up into a small fold, showing that eye (drawn, pupil turned by look -1..1);
    hand=True also draws the marble fingers (a ball hand on a forearm) pinching the fold. Returns the fold's tip in screen coordinates."""
    k = R / 100.0
    c.save(); c.translate(hx, hy); c.scale(k, k)
    y0, y1 = -12, 22
    top, bot = [], []
    for i in range(61):
        ax = -150 + i * 300 / 60; sag = max(0.0, math.cos(math.radians(ax + yaw)))
        t = D.on_head(ax, y0 + 4 * sag, yaw, pitch); b_ = D.on_head(ax, y1 + 6 * sag, yaw, pitch)
        if t[3] or b_[3]: top.append(t[:2]); bot.append(b_[:2])
    head = oval(0, 0, 100, 98)
    band = inter(smooth(top + bot[::-1], k=.04), head) if len(top) > 3 else head
    ex, ey, ek, ev = D.on_head(side * 30, 6, yaw, pitch)
    tip = None
    if lift > 0:
        hole = oval(ex, ey + 4, 34 * max(.5, ek) + 6, 26 * lift)
        hole = inter(hole, band)
        c.drawPath(hole, fillp(C("#e4e2de")))                                    # the stone cheek under the lifted edge
        al = smooth([(ex - 27 * ek, ey + 2), (ex, ey - 14), (ex + 27 * ek, ey + 2), (ex, ey + 13)], k=.25)
        c.drawPath(al, fillp(C("#fbf8f6"))); c.drawPath(al, strokep(INKB, 3.4))
        c.drawCircle(ex + look * 12 * ek, ey + 1, 8.5, fillp(INKB)); c.drawCircle(ex + look * 12 * ek - 3, ey - 3, 2.6, fillp(C("#ffffff")))
        c.drawPath(smooth([(ex - 26 * ek, ey - 2), (ex, ey - 16), (ex + 26 * ek, ey - 4)], False), strokep(INKB, 4.4))
        band = minus(band, hole)
    c.drawPath(moved(band, 0, 5), fillp(C("#3a3040", 40)))
    c.drawPath(band, fillp(C(col)))
    lo = [(x, y) for (x, y) in bot]
    c.drawPath(inter(band, smooth(lo + [(p[0], p[1] - 12) for p in lo[::-1]], k=.04)), fillp(C(dk)))                     # one shadow shape: the lower edge
    for i in (1, 2):                                                          # two cloth folds across the band
        fy = y0 + i * (y1 - y0) / 3
        fl = [D.on_head(ax, fy + 3 * math.sin(ax / 25), yaw, pitch) for ax in range(-90, 91, 10)]
        fl = [(q[0], q[1]) for q in fl if q[3]]
        if len(fl) > 2: c.drawPath(inter(smooth(fl, False), band) if False else smooth(fl, False), strokep(C(dk), 2.4))
    c.drawPath(band, strokep(INKB, 4.4))
    if lift > 0:                                                              # the pinched fold standing up from the top edge
        bx_, by_ = ex, ey - 16
        fold = smooth([(bx_ - 30 * ek, by_ + 4), (bx_ - 8, by_ - 40 * lift), (bx_ + 10, by_ - 44 * lift), (bx_ + 30 * ek, by_ + 4)], k=.2)
        c.drawPath(fold, fillp(C(col))); c.drawPath(inter(fold, moved(fold, 6, 10)), fillp(C(dk))); c.drawPath(fold, strokep(INKB, 4.4))
        tip = (bx_, by_ - 42 * lift)
    if abs(yaw) >= 12:                                                        # the knot on the back of the head, at the edge of the ball
        kx = -math.copysign(88, yaw); ky = 8
        for e in (0, 1):
            tail = smooth([(kx, ky + 14), (kx - math.copysign(8 + e * 14, yaw), ky + 66 + e * 10), (kx - math.copysign(14 + e * 20, yaw), ky + 112 + e * 16)], False)
            c.drawPath(tail, strokep(INKB, 18)); c.drawPath(tail, strokep(C(col), 11))
        knot = oval(kx, ky + 2, 15, 18); c.drawPath(knot, fillp(C(col))); c.drawPath(knot, strokep(INKB, 4))
    if hand and tip is not None:                                              # the fingers: a forearm rising from below, a ball hand pinching the fold
        hxp, hyp = tip[0] + 14, tip[1] - 4
        arm = [(hxp + 70, hyp + 230), (hxp + 30, hyp + 100), (hxp, hyp)]
        ink_line(c, arm, 40, INKB); ink_line(c, arm, 31, C("#dedad4"))
        c.drawCircle(hxp, hyp, 24, fillp(C("#e8e4de"))); c.drawPath(inter(oval(hxp, hyp, 24, 24), oval(hxp + 8, hyp + 10, 24, 24)), fillp(C("#c4beb6")))
        c.drawCircle(hxp, hyp, 24, strokep(INKB, 4.4))
    c.restore()
    return (hx + tip[0] * k, hy + tip[1] * k) if tip else None

# ================================================================== people from straight above (shot 29)
TOP = {"boy": dict(body=B.STRIPE_B, stripe=B.STRIPE_A, hair=("#6e4430", "#3e241e"), style="spiky", r=36, sh=58, shoe=B.SNEAK_W),
       "mother": dict(body=B.CORAL, hair=("#a2503a", "#62302a"), style="bun", r=40, sh=70, shoe="#5a4038"),
       "father": dict(body=B.CHECK_A, check=B.CHECK_B, hair=("#7a5640", "#4c3426"), style="bald", r=44, sh=82, shoe="#3a2e2a"),
       "sister": dict(body=B.LILAC, hair=("#6e4430", "#3e241e"), style="pigtails", r=32, sh=50, shoe="#c8323c")}
def person_top(c, who, x, y, s=1.0, ang=0.0, arms="down", look=0.0):
    """seen from straight above, facing ang (0 = facing down the screen, toward +y). arms: "down" (hands by the hips), "clap" (hands together in front),
    "hips", "hold" (both hands in front, holding), "cheek" (hands on the cheeks). look: the head's turn in degrees"""
    t = TOP[who]; r = t["r"] * s; sh = t["sh"] * s
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawPath(oval(10 * s, 14 * s, sh * 1.25, sh * .9), fillp(C("#1a1020", 70)))                      # contact shadow
    for sx_ in (-1, 1):                                                        # shoes poking out in front
        sp = oval(sx_ * sh * .34, sh * .72, 13 * s, 22 * s); c.drawPath(sp, fillp(C(t["shoe"]))); c.drawPath(sp, strokep(INKB, 3 * s))
    body = oval(0, 0, sh, sh * .62)
    c.drawPath(body, fillp(C(t["body"])))
    if "stripe" in t:
        c.save(); c.clipPath(body, doAntiAlias=True)
        for k in range(-4, 5): c.drawPath(oval(0, k * 22 * s, sh * 1.1, 6 * s), fillp(C(t["stripe"])))
        c.restore()
    if "check" in t:
        c.save(); c.clipPath(body, doAntiAlias=True)
        for k in range(-6, 7): c.drawRect(skia.Rect.MakeXYWH(k * 18 * s, -sh, 5 * s, 2 * sh), fillp(C(t["check"], 120))); c.drawRect(skia.Rect.MakeXYWH(-sh, k * 18 * s, 2 * sh, 5 * s), fillp(C(t["check"], 120)))
        c.restore()
    c.drawPath(inter(body, oval(14 * s, 10 * s, sh, sh * .62)), fillp(C("#2a1a30", 50)))
    c.drawPath(body, strokep(INKB, 4.2 * s))
    hand = lambda hx, hy: (c.drawCircle(hx, hy, 14 * s, fillp(C("#ffffff"))), c.drawCircle(hx + 3 * s, hy + 3 * s, 9 * s, fillp(C("#d8d4e0"))), c.drawCircle(hx, hy, 14 * s, strokep(INKB, 3.4 * s)))
    pos = {"down": [(-sh * .98, sh * .2), (sh * .98, sh * .2)], "clap": [(-10 * s, sh * .9), (10 * s, sh * .9)], "hips": [(-sh * 1.05, -4 * s), (sh * 1.05, -4 * s)],
           "hold": [(-26 * s, sh * .85), (26 * s, sh * .85)], "cheek": [(-r * .9, r * .5), (r * .9, r * .5)]}[arms]
    for sx_, (hx, hy) in zip((-1, 1), pos):                                    # sleeves from the shoulders to the hands
        shx = sx_ * sh * .78
        tube = smooth([(shx, -6 * s), ((shx + hx) / 2 + sx_ * 6 * s, (hy - 6 * s) / 2), (hx, hy)], False)
        c.drawPath(tube, strokep(INKB, 30 * s)); c.drawPath(tube, strokep(C(t["body"]), 22 * s))
        hand(hx, hy)
    c.rotate(look)
    hc, hd = t["hair"]
    if t["style"] == "bald":
        c.drawPath(oval(0, 0, r, r), fillp(C("#f4f1ec"))); c.drawPath(oval(4 * s, 6 * s, r * .8, r * .8), fillp(C("#d8d4e0")))
        ring = minus(oval(0, 0, r, r), oval(0, -6 * s, r * .78, r * .74)); c.drawPath(ring, fillp(C(hc)))
        c.drawPath(oval(0, r * .86, r * .62, r * .36), fillp(C(hc))); c.drawPath(oval(0, r * .86, r * .62, r * .36), strokep(INKB, 3.4 * s))   # the beard poking out in front
        c.drawPath(oval(-r * .3, -r * .3, r * .26, r * .16), fillp(C("#ffffff", 220)))
    else:
        c.drawPath(oval(0, 0, r, r), fillp(C(hc)))
        c.drawPath(inter(oval(0, 0, r, r), oval(r * .3, r * .3, r, r)), fillp(C(hd)))
        rnd = random.Random(3)
        for k in range(9):
            a = k / 9 * 2 * math.pi + .2; c.drawPath(smooth([(math.cos(a) * r * .2, math.sin(a) * r * .2), (math.cos(a + .25) * r * .8, math.sin(a + .25) * r * .8)], False), strokep(C(hd), 3 * s))
        if t["style"] == "bun":
            c.drawPath(oval(0, -r * .1, r * .45, r * .42), fillp(C(hc))); c.drawPath(oval(0, -r * .1, r * .45, r * .42), strokep(INKB, 3.4 * s))
            c.drawPath(rect(-r * .9, -r * .2, r * .6, -r * .06, 4 * s), fillp(C("#f2c43a"))); c.drawPath(rect(-r * .9, -r * .2, r * .6, -r * .06, 4 * s), strokep(INKB, 2.6 * s))
        if t["style"] == "pigtails":
            for sx_ in (-1, 1):
                pt = oval(sx_ * r * 1.15, r * .25, r * .32, r * .5); c.drawPath(pt, fillp(C(hc))); c.drawPath(pt, strokep(INKB, 3.2 * s))
                c.drawPath(oval(sx_ * r * .98, r * .1, r * .2, r * .14), fillp(C(B.BOW)))
            c.drawLine(0, -r, 0, r * .6, strokep(C(hd), 3 * s))
        if t["style"] == "spiky":
            sp = poly([(-r * .2, -r * .7), (r * .1, -r * 1.35), (r * .3, -r * .6)]); c.drawPath(sp, fillp(C(hc))); c.drawPath(sp, strokep(INKB, 3 * s))   # the cowlick sticking up (seen end-on, it points back)
        c.drawPath(oval(-r * .35, -r * .35, r * .3, r * .16), fillp(C("#ffffff", 70)))
    c.drawPath(oval(0, 0, r, r), strokep(INKB, 4.2 * s))
    c.restore()

# ================================================================== the source tag
def tag_plate(c, x=70, y=226, l1="OFTEN CREDITED TO NIETZSCHE", l2="not found in his writings", size=34):
    f1 = gags.font(gags.F_BLACK, size); w1 = f1.measureText(l1); f2 = gags.font(gags.F_UIB, size * .8); w2 = f2.measureText(l2)
    w = max(w1, w2) + 56; h = size * 2.35 + 30
    pl = rect(x, y, x + w, y + h, 14); c.drawPath(moved(pl, 5, 7), fillp(C("#0a0608", 90))); c.drawPath(pl, fillp(C("#2a1e22", 225)))
    c.drawPath(rect(x, y, x + 10, y + h, 4), fillp(C("#e8b648")))
    gags.letter(c, l1, x + 30, y + size + 12, size, fill="#fff4e0", edge="#120a0c", ew=size * .1, fn=gags.F_BLACK, align="l", drop=False)
    gags.plain(c, l2, x + 30, y + size * 2.15 + 14, size * .8, col="#e8d6b8", fn=gags.F_UIB)

# ================================================================== spoken words beside the speaker
def speech(c, lines, x, y, size=62, align="l", col="#ffffff"):
    for i, t in enumerate(lines):
        gags.letter(c, t, x, y + i * size * 1.16, size, fill=col, edge="#1a1418", ew=size * .14, fn=gags.F_BLACK, align=align, drop=True)

# ================================================================== the office desk from straight above (shots 41, 44)
def desk_top(c):
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#d9c4a0")))
    rnd = random.Random(5)
    for k in range(40):                                                       # laminate grain
        y = rnd.uniform(0, H); c.drawPath(smooth([(-20, y), (W * .5, y + rnd.uniform(-14, 14)), (W + 20, y + rnd.uniform(-10, 10))], False), strokep(C("#c8ae86", 90), rnd.uniform(2, 6)))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 150), fillp(C("#b39a76"))); c.drawLine(0, 150, W, 150, strokep(INKB, 6))         # the back edge and the divider
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 120), fillp(C("#5a6a7e"))); c.drawLine(0, 120, W, 120, strokep(INKB, 5))
    mb = rect(380, 150, 700, 330, 30); c.drawPath(mb, fillp(C("#3a3e46"))); c.drawPath(mb, strokep(INKB, 5))           # the monitor's foot
    c.drawPath(rect(480, 120, 600, 200, 10), fillp(C("#2a2e36"))); c.drawPath(rect(480, 120, 600, 200, 10), strokep(INKB, 4))
    kb = rect(170, 1500, 860, 1720, 22); c.drawPath(moved(kb, 8, 10), fillp(C("#1a1020", 60))); c.drawPath(kb, fillp(C("#eceae6"))); c.drawPath(kb, strokep(INKB, 5))
    for r_ in range(4):
        for k in range(13):
            kx = 196 + k * 50 + (r_ % 2) * 12; ky = 1528 + r_ * 46
            if kx + 42 < 846: c.drawPath(rect(kx, ky, kx + 42, ky + 38, 7), fillp(C("#d8d6d2"))); c.drawPath(rect(kx, ky, kx + 42, ky + 38, 7), strokep(C("#8a8a94"), 2.4))
    ms = oval(960, 1600, 50, 74); c.drawPath(moved(ms, 6, 8), fillp(C("#1a1020", 60))); c.drawPath(ms, fillp(C("#eceae6"))); c.drawPath(ms, strokep(INKB, 5)); c.drawLine(960, 1530, 960, 1590, strokep(INKB, 3))
    pen = rect(120, 1100, 136, 1360, 8); c.save(); c.rotate(-14, ) ; c.restore()
    c.save(); c.translate(150, 1180); c.rotate(-18); pp = rect(-9, -150, 9, 150, 8); c.drawPath(pp, fillp(C("#2f5fa0"))); c.drawPath(pp, strokep(INKB, 4)); c.drawPath(rect(-9, -150, 9, -110, 6), fillp(C("#e8e4dc"))); c.restore()
    ph = rect(860, 380, 1010, 640, 24); c.drawPath(moved(ph, 6, 8), fillp(C("#1a1020", 60))); c.drawPath(ph, fillp(C("#2a2a32"))); c.drawPath(rect(872, 396, 998, 624, 14), fillp(C("#4a6a8a"))); c.drawPath(ph, strokep(INKB, 5))
    st = rect(80, 330, 260, 520, 10); c.drawPath(st, fillp(C("#f2dc6a"))); c.drawPath(st, strokep(INKB, 4))              # a sticky note
    for k in range(3): c.drawLine(104, 380 + k * 40, 236 - k * 20, 380 + k * 40, strokep(C("#8a7a3a"), 5))
def cup_top(c, x, y, s=1.0, tip=0.0, col="#f4f1ea", band="#2f9a90"):
    """a mug from straight above: tip 0 upright (a ring with coffee), 1 lying on its side toward +x"""
    c.save(); c.translate(x, y)
    c.drawPath(oval(10 * s + 40 * s * tip, 12 * s, 72 * s + 50 * s * tip, 72 * s - 10 * s * tip), fillp(C("#1a1020", 60)))
    if tip < .5:
        k = 1 - tip * .6
        hd = smooth([(60 * s, -26 * s), (104 * s, -28 * s), (106 * s, 26 * s), (60 * s, 26 * s)], False); c.drawPath(hd, strokep(INKB, 24 * s)); c.drawPath(hd, strokep(C(col), 14 * s))
        c.drawPath(oval(0, 0, 70 * s, 70 * s * k), fillp(C(col))); c.drawPath(oval(0, 0, 70 * s, 70 * s * k), strokep(INKB, 5 * s))
        c.drawPath(oval(0, 0, 54 * s, 54 * s * k), fillp(C("#5a3420"))); c.drawPath(oval(-14 * s, -14 * s, 16 * s, 8 * s), fillp(C("#a8784a")))
        c.drawPath(oval(0, 0, 54 * s, 54 * s * k), strokep(INKB, 3.5 * s))
    else:                                                                     # on its side: the body seen lengthwise, mouth toward +x
        bd = rect(-70 * s, -58 * s, 90 * s, 58 * s, 14 * s); c.drawPath(bd, fillp(C(col))); c.drawPath(rect(-20 * s, -58 * s, 0, 58 * s), fillp(C(band)))
        c.drawPath(inter(bd, rect(-80 * s, 20 * s, 100 * s, 70 * s)), fillp(C("#1a1030", 40)))
        hd = smooth([(-30 * s, -58 * s), (-30 * s, -100 * s), (30 * s, -100 * s), (30 * s, -58 * s)], False); c.drawPath(hd, strokep(INKB, 24 * s)); c.drawPath(hd, strokep(C(col), 14 * s))
        c.drawPath(bd, strokep(INKB, 5 * s))
        c.drawPath(oval(90 * s, 0, 18 * s, 58 * s), fillp(C("#3a2014"))); c.drawPath(oval(90 * s, 0, 18 * s, 58 * s), strokep(INKB, 4 * s))
    c.restore()
def splash_top(c, x, y, s=1.0, p=1.0, seed=7):
    """coffee thrown across a surface from above: a tongue from the cup's mouth fanning into a puddle with droplets, p 0..1"""
    if p <= 0: return
    rnd = random.Random(seed); col, hl = C("#6a3a1e"), C("#b8784a")
    L = 420 * s * p; pts = []
    for k in range(22):
        a = -math.pi / 2 + k / 21 * math.pi
        r = (L * (.55 + .45 * math.cos(a) ** 2) + rnd.uniform(-30, 30) * s * p) if k not in (0, 21) else 30 * s
        pts.append((x + max(0, r * math.cos(a)) * 1.0 + 20 * s, y + r * math.sin(a) * .7))
    pd = smooth([(x, y - 34 * s)] + pts[1:-1] + [(x, y + 34 * s)], k=.12)
    c.drawPath(moved(pd, 4 * s, 6 * s), fillp(C("#1a1020", 50))); c.drawPath(pd, fillp(col)); c.drawPath(pd, strokep(INKB, 4.5 * s))
    c.drawPath(oval(x + L * .45, y - L * .12, L * .16, 12 * s), fillp(hl))
    for k in range(int(14 * p)):
        a = rnd.uniform(-1.2, 1.2); r = (L * rnd.uniform(1.0, 1.35)); rr = rnd.uniform(6, 16) * s
        px, py = x + 20 * s + r * math.cos(a), y + r * math.sin(a) * .7
        c.drawCircle(px, py, rr + 3 * s, fillp(INKB)); c.drawCircle(px, py, rr, fillp(col))

# ================================================================== the tinted glasses from inside (POV, shot 49)
def lens_paths(cx=540, cy=760, rx=250, ry=300, gap=36):
    """the two lenses as seen from behind them, close to the eye (big, a little tilted), and the frame ring round each"""
    out = []
    for s_ in (-1, 1):
        x = cx + s_ * (rx + gap / 2)
        p = smooth([(x - rx * .95, cy - ry * .55), (x - rx * .4, cy - ry * 1.0), (x + rx * .5, cy - ry * .98), (x + rx * .98, cy - ry * .45), (x + rx * .92, cy + ry * .5),
                    (x + rx * .3, cy + ry * .98), (x - rx * .5, cy + ry * .95), (x - rx * .98, cy + ry * .4)], k=.16)
        out.append(p)
    return out

# ================================================================== a marble column (courthouse)
def column(c, xb0, xb1, yb, xt0, xt1, yt, col=MARBLE, dk=MARBLE_D, lt=MARBLE_L, flutes=7, lw=6):
    """a fluted column from a base (xb0..xb1 at yb) to a top (xt0..xt1 at yt): converging lines give the worm's-eye"""
    sh = poly([(xb0, yb), (xb1, yb), (xt1, yt), (xt0, yt)]); c.drawPath(sh, fillp(C(col)))
    c.drawPath(poly([(xb0 + (xb1 - xb0) * .62, yb), (xb1, yb), (xt1, yt), (xt0 + (xt1 - xt0) * .62, yt)]), fillp(C(dk, 170)))
    c.drawPath(poly([(xb0 + (xb1 - xb0) * .12, yb), (xb0 + (xb1 - xb0) * .26, yb), (xt0 + (xt1 - xt0) * .26, yt), (xt0 + (xt1 - xt0) * .12, yt)]), fillp(C(lt, 200)))
    for k in range(1, flutes):
        u = k / flutes; c.drawLine(xb0 + (xb1 - xb0) * u, yb, xt0 + (xt1 - xt0) * u, yt, strokep(C(hexmix(dk, "#000000", .2), 150), lw * .45))
    c.drawPath(sh, strokep(INKB, lw))

# ================================================================== batch B poses (each arm: elbow, wrist, hand from its shoulder, figure facing right; o = belly)
def _poses_c(o):
    return {
        "clutch_shoe": dict(a=((o + 16, 56), (o - 30, 12), "grip"), b=((-o + 20, 66), (o + 36, 34), "cup"), head_rot=4),       # the shoe held across the chest (27, 28)
        "card_up": dict(a=((o + 30, -10), (o + 40, -96), "grip"), b=((-o + 20, 66), (-o + 60, 110), "open"), head_rot=-6),    # a scorecard held up beside the head
        "card_hi": dict(a=((60, -40), (70, -150), "grip"), b=((-o + 10, 70), (-o + 40, 130), "open"), rot=-3, head_rot=-4),    # a card raised high (onlookers)
        "peek": dict(a=((o - 10, -30), (-64, -170), "pinch"), b=((-o - 6, 90), (-o + 10, 200), "open"), head_rot=6),          # the near hand lifts the blindfold's corner over the near eye
        "walk_a": dict(a=((o + 14, 84), (o + 44, 150), "fist"), b=((-o - 20, 80), (-o - 44, 138), "fist"), rot=2),      # front-on stride: near arm forward, far arm back
        "walk_b": dict(a=((o + 20, 80), (o + 46, 138), "fist"), b=((-o - 14, 84), (-o - 40, 150), "fist"), rot=-2),
        "hands_low": dict(a=((o + 6, 90), (o + 10, 200), "open"), b=((-o - 6, 90), (-o + 10, 200), "open")),            # Lady Justice's fingers at the blindfold's corner
        "scales_up": dict(a=((80, -40), (96, -150), "grip"), b=((-o - 10, 74), (-o + 30, 140), "open"), head_rot=-4),         # the scales held up high
        "wave_shoe": dict(a=((64, -30), (60, -140), "grip"), b=((-o + 10, 64), (-o + 40, 120), "open"), rot=-3, head_rot=-6),
    }
def _rot_arm(pts, deg):
    t = math.radians(deg); return tuple((x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)) for (x, y) in pts)
def _shoe_up_rot(o):
    """the sneaker raised high (butterfly.py "shoe_up"), the raised arm turned down by r degrees about the shoulder: shoe_up_r0 .. shoe_up_r10 (shot 51's arm.rot)"""
    out = {}
    for r in range(0, 11, 2):
        el, wr = _rot_arm(((70, -48), (64, -166)), r)
        out["shoe_up_r%d" % r] = dict(a=(el, wr, "grip"), b=((-o + 6, 64), (-o + 40, 120), "open"), rot=-4, head_rot=-6)
    return out
_PC0 = M._poses
M._poses = lambda o: dict(_PC0(o), **_poses_c(o), **_shoe_up_rot(o))
M.POSES = sorted(M._poses(70))
