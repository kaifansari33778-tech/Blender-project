"""The ambush at Ichijoji for the full video, shots 31-42 (video/musashi/shotlist_full.md, artist_requests_full.md), Artist B, 2026-12-05.

Built from the approved stills B1-B9 (fight_frames_b.py: imported, never edited). Every still is split into PARTS: each part is one drawing
(a place, a figure in one state, a cut piece, a prop, a blood shape) drawn once into a kept layer by the build (video/musashi/build/shots_full_b.py)
and only placed per frame. A part with variants (a face, a buckle, a fall) is a set of separate drawings, swapped, never blended.

Changes from the stills (requests + user rules):
  - no matchlock guns at Ichijoji: spears and bows only (B2).
  - sword kills are dismemberment (36-39): bodies cut in half, arms flying, halves parting on t, flat cartoon blood, red cut faces with a bone line,
    each kill preceded by terror drawings (the victims whole, afraid, before the hit).
  - B7: the banner is cut and falls; the boy is never shown hit.
  - B8-B9: the walk-out uses real step drawings (walks.py) with the bob.
  - B1: Denshichiro lies in two halves (the approved D7/D8 cut him diagonally in two), not whole.
Parts are drawn in full-frame coordinates (1080 x 1920); a part's pivot is given in PIV[(shot, part)]."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fight_frames_b import *                     # the B stills' cast, places, rimmed(), stu_head(), top_man(), ring_bg(), FROZEN, NEAR ...
import fight_frames_b as FB9
import kyoto2 as KY                              # spray, jet, pool, cut_face, half, stump, feet_of, ground_contact
import walks as WK
_hold = FB9._hold

BLOOD_ = KY.BLOOD if hasattr(KY, "BLOOD") else "#a0121a"
M.EXPR.update({
    "b_nervous": dict(eyes="dot", brows="sad", mouth="wavy", sweat=True), "b_nervous_blink": dict(eyes="closed", brows="sad", mouth="wavy", sweat=True),
    "b_calm_smirk": dict(eyes="half", brows="flat", mouth="smirk"), "b_calm_blink": dict(eyes="closed", brows="flat", mouth="smirk"),
    "b_cold": dict(eyes="dot", brows="angry", mouth="flat"), "b_fear": dict(eyes="wide", brows="sad", mouth="open", sweat=True),
    "b_terror": dict(eyes="wide", brows="sad", mouth="shout", sweat=True), "b_scream": dict(eyes="closed", brows="sad", mouth="shout", tear=True),
    "b_frozen": dict(eyes="wide", brows="up", mouth="o", sweat=True), "b_smirk": dict(eyes="dot", brows="angry", mouth="smirk"),
    "b_stern": dict(eyes="dot", brows="angry", mouth="flat"),
    "b_boy_lips": dict(eyes="dot", brows="sad", mouth="wavy"), "b_boy_gulp": dict(eyes="dot", brows="sad", mouth="o"),
})

# ------------------------------------------------------------------ cut tools
INK_ = "#0c090b"
def piece(draw, region, cuts, inside=True, w=40):
    """draw(c) clipped to region (inside or outside), with a red cut face, a bone line and an ink edge along each cut (p0, p1, side)"""
    def d(c):
        c.save(); c.clipPath(region, skia.ClipOp.kIntersect if inside else skia.ClipOp.kDifference, True)
        c.saveLayer(None, None); draw(c)
        for p0, p1, side in cuts:
            KY.cut_face(c, p0, p1, side, w)
            c.drawPath(poly([p0, p1], False), skia.Paint(AntiAlias=True, Color=C(INK_), Style=skia.Paint.kStroke_Style, StrokeWidth=14, BlendMode=skia.BlendMode.kSrcATop))
        c.restore(); c.restore()
    return d
def halves(draw, p0, p1, w=40):
    """(side +1, side -1) of the line p0 -> p1 (for a line going right: (upper, lower); going down: (right, left))"""
    return KY.half(draw, p0, p1, 1, w), KY.half(draw, p0, p1, -1, w)
def limb(draw, region, p0, p1, w=26):
    """a severed limb: draw clipped INSIDE region, cut face along p0 -> p1 facing out of the region; and the body left over (outside it)"""
    # the cut face must lie inside the piece: side chosen by testing which side of the line the region's centre is on
    b = region.getBounds(); cx, cy = b.centerX(), b.centerY()
    s = 1 if ((p1[0] - p0[0]) * (cy - p0[1]) - (p1[1] - p0[1]) * (cx - p0[0])) > 0 else -1
    return piece(draw, region, [(p0, p1, s)], True, w), piece(draw, region, [(p0, p1, -s)], False, w)
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_in(t): t = max(0.0, min(1.0, t)); return t * t

def red_face(c, x, y, r, a=110):
    """rage: the face flushes red (SrcATop over what is drawn)"""
    c.drawPath(oval(x, y, r, r * .9), skia.Paint(AntiAlias=True, Color=C("#e03a2a", a), BlendMode=skia.BlendMode.kSrcATop))

# ================================================================== 31  B1: top-down on Denshichiro's halves, the school's heads from the edges
B1H = [(220, 130, 0, 0, False), (560, 95, 0, 1, False), (880, 150, 0, 2, True), (80, 760, -90, 4, False), (1000, 640, 90, 3, False), (1000, 1000, 90, 5, True)]
B1_BODY = (290, 440, 1.42)
B1_CUT = ((90, 860), (640, 470))            # across his chest, shoulder to the other hip, on the body lying diagonally
def p31_bg(c):
    doodle.LIGHT[0] = (0.8, -0.4)
    vgrad(c, (0, 0, W, H), "#c0703c", "#8a4426")
    r = random.Random(11); x = -40
    while x < W:
        w_ = r.uniform(120, 170); col = hexmix("#b8683a", "#d08a4e", r.random())
        c.drawRect(skia.Rect.MakeLTRB(x, -10, x + w_, H + 10), fillp(C(col, 255)))
        for k in range(7):
            gx = x + r.uniform(10, w_ - 10); y0 = r.uniform(-100, H); c.drawPath(smooth([(gx, y0), (gx + r.uniform(-6, 6), y0 + 140), (gx + r.uniform(-8, 8), y0 + 300)], False), strokep(C("#7a3a1e", 90), r.uniform(2, 4)))
        y0 = r.uniform(0, 400)
        while y0 < H: c.drawLine(x + 2, y0, x + w_ - 2, y0, strokep(C("#5a2a16", 120), 3)); y0 += r.uniform(500, 800)
        hand_line(c, x, -10, x, H + 10, C("#4a2010"), 6); x += w_
    glow(c, 1080, 300, 900, "#ff7a3a", 120)
    c.drawRect(skia.Rect.MakeLTRB(1010, -10, 1100, H + 10), fillp(C("#3a1408", 130)))
    box(c, rect(1030, -20, 1110, H + 20), "#d2421e", INKB, 10); c.drawRect(skia.Rect.MakeLTRB(1036, -20, 1052, H + 20), fillp(C("#f07040")))
    for yy in (300, 900, 1500): box(c, rect(1022, yy, 1110, yy + 40, 4), "#2a1a14", INKB, 6)
    c.drawPath(rect(-20, 1250, W + 20, H + 20), fillp(C("#3a1a10", 90)))
    blade_draw(c, 190, 1120, -12, 330, "bokken", 1.0); blade_draw(c, 760, 1060, 170, 250, "bokken", 1.0, grip=8)
    for k in range(5): c.drawLine(540 + k * 8, 1040 + k * 6, 556 + k * 9, 1070 + k * 4, strokep(C("#efd29a"), 6))
B1_POOLC = (330, 560)
def p31_pool(c):
    hx, hy, s = B1_BODY
    pool = oval(hx - 90, hy - 40, 230, 170, rot=-30)
    for k in range(5): pool = union(pool, oval(hx - 230 + k * 40, hy - 160 + (k % 2) * 50 + k * 50, 70, 50))
    pool = union(pool, oval(380, 660, 260, 120, rot=-36))                 # the cut bled out between the halves
    c.drawPath(moved(pool, 0, 6), fillp(C("#3a0a0a"))); c.drawPath(pool, fillp(C(BLOOD_D))); c.drawPath(inter(pool, moved(pool, -18, -18)), fillp(C(BLOOD)))
    c.drawPath(oval(hx - 60, hy - 30, 36, 14, rot=-30), fillp(C("#ff8080")))
def _den31(cc):
    hx, hy, s = B1_BODY
    actor(cc, "denshichiro", hx, hy, s, view="front", face=1, pose="flail", expr="dead_x", rot=-38, ground=False, opt=dict(swords=False))
def p31_body(c):
    """the two halves lying on the boards, the upper one slid off the cut toward the top left; contact shadows hard along their edges"""
    up, lo = halves(_den31, *B1_CUT, w=44)
    def both(cc):
        cc.save(); cc.translate(-46, -34); cc.rotate(-4); up(cc); cc.restore(); lo(cc)
    lay_ = layer(both)
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(darken(lay_.copy(), 0, (40, 10, 5))), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType), 14, 18, skia.SamplingOptions(), skia.Paint(Alphaf=.55))
    put_layer(c, lay_)
    KY.spray(c, 360, 660, -150, 200, n=10, seed=31, w=.8)
def p31_head(i, rage=False):
    x_, y_, rot, n, hel = B1H[i]
    def d(c):
        if rage:
            c.saveLayer(None, None)
            stu_head(c, x_, y_, .95, rot, n=n, helmet=hel, eyes="angry", brows="angry", mouth="grit")
            fx, fy = (x_, y_ + 20) if rot == 0 else ((x_ + 20, y_) if rot < 0 else (x_ - 20, y_))
            red_face(c, fx, fy, 80 * .95, 120); c.restore()
        else:
            stu_head(c, x_, y_, .95, rot, n=n, helmet=hel, eyes="wide", brows="up", mouth="o")
            c.drawPath(oval(x_ + (60 if rot == 0 else 0), y_ + (-40 if rot == 0 else 60), 10, 16), fillp(C("#9ad0ff")))       # a drop of sweat
    return d
def p31_mark(i):
    x_, y_, rot, n, hel = B1H[i]; mx, my = x_ + (90 if rot == 0 else (60 if rot < 0 else -60)), y_ - (60 if rot == 0 else 100)
    return (lambda c: anger_mark(c, mx, my, .9)), (mx, my)
def b31_lean(i):
    """the way head i leans in (toward the middle of the frame), a unit vector"""
    x_, y_, rot, n, hel = B1H[i]
    return (0, 1) if rot == 0 else ((1, 0) if rot < 0 else (-1, 0))

# ================================================================== 32  B2: pre-dawn under the pine, the boy, spears and bows rise from the bushes
def p32_bg(c):
    doodle.LIGHT[0] = (-0.3, 0.6)
    vgrad(c, (0, 0, W, 760), "#121636", "#2e2c5a"); vgrad(c, (0, 760, W, 1060), "#2e2c5a", "#6a4468")
    stars(c, 700, 50, 7, "#d8dcff"); sky_bands(c, 500, 980, ["#4a3e70", "#5a4470", "#3a3466"], seed=4, n=9, alpha=150)
    hills(c, 1000, "#24203e", seed=3, hgt=150); hills(c, 1040, "#1a1830", seed=8, hgt=80)
    c.drawRect(skia.Rect.MakeLTRB(0, 1030, W, H), fillp(C("#141220")))
    great_pine(c, 760, 1090, 1.25, col="#1c2a30", dark="#0e161a", lite_="#2e4448", trunk="#2a2026", trunk_d="#160f14", seed=3, rimc="#a8683a", rim_side=-1)
    glow(c, 560, 820, 520, "#ff8a3a", 110)
    yoshioka_banner(c, 330, 1060, 1.0)
    lantern(c, 760, 560, .9); c.drawLine(760, 494, 760, 380, strokep(INKB, 6))
def p32_man(i):
    def d(c):
        doodle.LIGHT[0] = (-0.3, 0.6)
        if i == 0: rimmed(c, "student", 140, 610, .92, (0.9, 0.1), "#ffa860", view="34", face=1, pose="spear", hold="spear", expr="k_rage", stance="weight", opt=dict(n=0, helmet=True, armour=True))
        else: rimmed(c, "student", 960, 600, .9, (-0.9, 0.1), "#ffa860", view="34", face=-1, pose="sword_up", hold=wield("katana", -70, 380), expr="k_sneer", stance="proud", opt=dict(n=3, helmet=True, armour=True))
    return d
def p32_boy(mouth="wavy", eyes="dot"):
    """the boy: face boy_nervous_lips (mouth wavy) / boy_nervous_gulp (mouth o); eyes dot / left / right / closed (blink)"""
    def d(c):
        doodle.LIGHT[0] = (-0.3, 0.6)
        rimmed(c, "matashichiro", 570, 600, 1.45, (0.9, -0.1), "#ffb070", view="front", face=1, pose="stand", expr="b_boy_gulp" if mouth == "o" else "b_boy_lips", eyes=eyes)
    return d
B32_SWEAT = (650, 520)
def p32_sweat(c):
    x, y = B32_SWEAT; c.drawPath(smooth([(x, y - 22), (x + 12, y), (x, y + 12), (x - 12, y)], k=.3), fillp(C("#9ad0ff"))); c.drawPath(smooth([(x, y - 22), (x + 12, y), (x, y + 12), (x - 12, y)], k=.3), strokep(INKB, 4))
B32_WEAP = [("spear", 40, 1180, -10), ("bow", 220, 1100, -6), ("spear", 330, 1110, -4), ("spear", 820, 1110, 6), ("bow", 900, 1100, 8), ("spear", 1060, 1180, 10)]   # none over the boy
def p32_weapons(c):
    """the weapons going up behind the bushes: spears and bows only (no guns at Ichijoji)"""
    for kind, x_, y_, a in B32_WEAP:
        if kind == "spear": spear_prop(c, x_ - math.sin(math.radians(a)) * 80, y_ + 120, x_ + math.sin(math.radians(a)) * 360, y_ - 330, 14, "#4a3426", tip_len=80)
        else: bow_prop(c, x_, y_ - 150, 400, a, "#2a1f1c")
def p32_mid(c):
    doodle.LIGHT[0] = (-0.3, 0.6)
    for k, (x_, y_) in enumerate(((60, 1000), (230, 1020), (410, 990), (600, 1010), (780, 990), (960, 1000))):
        stu_head(c, x_, y_, .62, 0, n=k, eyes="dot", brows="angry", mouth="grit", helmet=True, yaw=(-20, 10, -10, 20, -15, 15)[k], shoulders=False)
    for k, (x_, y_) in enumerate(((150, 1170), (930, 1180))):
        spear_prop(c, x_ + 60, 1400, x_ + 140 - k * 200, 860, 16, "#4a3426", tip_len=80)
    for k, (x_, y_, w_, h_) in enumerate(((60, 1120, 230, 90), (330, 1100, 220, 86), (600, 1120, 240, 92), (880, 1100, 240, 90), (180, 1240, 300, 110), (560, 1250, 320, 110), (960, 1240, 280, 110),
                                          (60, 1420, 360, 110), (500, 1440, 400, 100), (1000, 1430, 360, 110))):
        bush(c, x_, y_, w_, h_, "#1e3232", "#0c1618", "#36504a", seed=40 + k)
        if k == 3:
            for j, (hx_, hy_) in enumerate(((150, 1180), (930, 1190))):
                rimmed(c, "student", hx_, hy_, .95, (0.3 * (1 - 2 * j), -1), "#ffa860", view="34", face=1 - 2 * j, pose="spear", expr="k_sneer", eyes=("right", "left")[j], opt=dict(n=j + 2, helmet=True))
    c.drawRect(skia.Rect.MakeLTRB(0, 1560, W, H), fillp(C("#081010", 110)))
    for (lx, ly, ls) in ((170, 1520, 1.0), (900, 1600, 1.1)):
        glow(c, lx, ly, 420, "#ff8a3a", 150); lantern(c, lx, ly, ls)
def p32_low(c):
    doodle.LIGHT[0] = (-0.3, 0.6)
    def low(cc):
        for k, (x_, y_, a_) in enumerate(((330, 1500, -8), (560, 1560, 4), (720, 1490, 10), (60, 1720, -6), (1020, 1780, 8), (420, 1800, 0))):
            spear_prop(cc, x_ - 30, y_ + 260, x_ + math.sin(math.radians(a_)) * 200, y_ - 180, 14, "#4a3426", tip_len=80)
        for k, (x_, y_) in enumerate(((300, 1560), (470, 1600), (640, 1580), (790, 1560), (110, 1780), (330, 1820), (760, 1840), (980, 1820))):
            stu_head(cc, x_, y_, .58, 0, n=k, eyes="dot", brows="angry", mouth="flat", helmet=True, yaw=(-20, 10, -10, 20, -15, 15, 0, 10)[k], shoulders=False)
    buf = layer(low); rim(buf, (-0.2, 1), 6, 16, "#ffa860"); rim(buf, (0, -1), 5, 12, "#ffc890", .8); put_layer(c, buf)
    for k, (x_, y_, w_, h_) in enumerate(((240, 1680, 260, 80), (600, 1700, 280, 86), (920, 1910, 320, 110), (300, 1940, 360, 120))):
        bush(c, x_, y_, w_, h_, "#1e3232", "#0c1618", "#36504a", seed=90 + k)
def p32_glow(c):
    for (x, y, r, a) in ((560, 820, 520, 70), (170, 1520, 420, 90), (900, 1600, 420, 90), (760, 560, 200, 90)): glow(c, x, y, r, "#ff9a4a", a)

# ================================================================== 33  B3: straight down on the ring, the lone figure on the path
B3C = (540, 760)
def p33_bg(c):
    doodle.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#3e5650", "#2a3e3c")
    grass_tufts(c, 0, H, "#4e6a5c", n=260, seed=2, h=(14, 30), alpha=200); ground_strokes(c, 0, H, "#22342e", n=200, seed=4, wmin=10, wmax=40, alpha=160)
    CX, CY = B3C
    for (p0, p1, w_) in (((760, -60), (300, 1700), 170), ((-60, 560), (1140, 980), 150)):
        pth = smooth([p0, ((p0[0] + p1[0]) / 2 + 20, (p0[1] + p1[1]) / 2), p1], False)
        area = skia.Path(); strokep(INK, w_ * .8).getFillPath(pth, area)
        c.save(); c.clipPath(area, doAntiAlias=True); c.drawPaint(fillp(C("#4e5648")))
        ground_strokes(c, 0, H, "#5e6454", n=260, seed=int(w_), wmin=8, wmax=26, alpha=220); ground_strokes(c, 0, H, "#3a4238", n=200, seed=int(w_) + 1, wmin=6, wmax=20, alpha=200)
        for o in (-.18, .18): c.drawPath(moved(pth, o * w_, 0), strokep(C("#3a4036", 200), 7))
        c.restore()
    r = random.Random(4)
    c.drawPath(oval(CX - 20 + 40, CY - 30 + 60, 250, 220), fillp(C("#081210", 130)))
    pads = [(CX - 40 + 170 * math.cos(math.radians(a)) * r.uniform(.5, 1.0), CY - 40 + 150 * math.sin(math.radians(a)) * r.uniform(.5, 1.0)) for a in range(0, 360, 40)] + [(CX - 40, CY - 40)]
    for k, (px, py) in enumerate(pads): needle_pad(c, px, py, r.uniform(90, 130), r.uniform(60, 80), "#2c4a40", "#16241f", "#4f7a62", seed=60 + k)
    bx, by = 690, 900
    c.save(); c.translate(bx, by); c.rotate(-30)
    c.drawPath(moved(rect(-10, -30, 40, 150, 4), 14, 18), fillp(C("#0a1418", 120))); box(c, rect(0, -30, 40, 150, 4), "#efe6d2", INKB, 5); c.drawRect(skia.Rect.MakeLTRB(0, -30, 40, 0), fillp(C("#1a1418")))
    c.drawCircle(-6, -36, 9, fillp(C(WOOD_D))); c.restore()
    box(c, oval(bx - 70, by - 10, 50, 36), "#3a2a22", INKB, 6); box(c, oval(bx - 70, by - 12, 34, 34), "#3a2a22", INKB, 6)
    c.drawPath(smooth([(bx - 90, by - 24), (bx - 120, by - 70), (bx - 96, by - 30)], k=.2), strokep(C(GOLDC), 8)); c.drawPath(smooth([(bx - 50, by - 24), (bx - 20, by - 70), (bx - 44, by - 30)], k=.2), strokep(C(GOLDC), 8))
def p33_ring(c):
    doodle.LIGHT[0] = (0.6, -0.8)
    CX, CY = B3C; r = random.Random(9)
    for (rad, n, off) in ((310, 24, 0), (395, 18, 7)):
        for k in range(n):
            a = 360 * k / n + off + r.uniform(-3, 3); rr = rad + r.uniform(-14, 14)
            x_, y_ = CX + rr * math.cos(math.radians(a)), CY + rr * .92 * math.sin(math.radians(a))
            if y_ > 1210: continue
            top_man(c, x_, y_, a + r.uniform(-8, 8), .82)
B33_LONE = (800, 230)
def p33_lone(smirk=False):
    """the lone figure seen from above, his face tipped up to us (calm, then a small smirk); his long dawn shadow"""
    def d(c):
        doodle.LIGHT[0] = (0.6, -0.8)
        x, y = B33_LONE
        c.drawPath(smooth([(x - 30, y + 20), (x - 160, y + 240), (x - 200, y + 290), (x - 140, y + 250), (x + 30, y + 40)], k=.2), fillp(C("#0a1418", 120)))
        top_musashi(c, x, y, .95, ang=110)
        hd = dict(M.CAST["musashi_r"]("front", 1)["head"]); hd.update(eyes="dot", brows="angry" if smirk else "flat", mouth="smirk" if smirk else "flat")
        c.save(); c.translate(x - 14, y + 26); c.rotate(20); c.scale(.42, .42); doodle.draw_head(c, yaw=0, pitch=-20, **hd); c.restore()
    return d
def p33_tag(which):
    def d(c):
        if which == "dozens": gags.letter(c, "x DOZENS", 270, 1185, 74, fill="#f4ecd8", edge="#1a1418", ew=14, rot=-4)
        else: gags.letter(c, "x1", 950, 340, 84, fill="#f4ecd8", edge="#1a1418", ew=14, rot=6)
    return d
TAG33 = {"dozens": (270, 1160), "one": (950, 320)}

# ================================================================== 34  B4: moonlit pine, alone, the crow opens one eye
def p34_bg(c):
    doodle.LIGHT[0] = (0.0, -1.0)
    vgrad(c, (0, 0, W, 1040), "#0a1030", "#2a3866"); stars(c, 900, 70, 12, "#dfe6ff")
    sky_bands(c, 150, 900, ["#33406e", "#2a3664"], seed=6, n=8, alpha=160)
    glow(c, 540, 500, 560, "#9ab0e8", 120); c.drawCircle(540, 500, 250, fillp(C("#e4e8d4")))
    for (mx_, my_, mr) in ((470, 430, 60), (610, 560, 44), (500, 600, 30), (640, 420, 26)): c.drawCircle(mx_, my_, mr, fillp(C("#d0d6c6")))
    hills(c, 1010, "#1a2244", seed=5, hgt=120); c.drawRect(skia.Rect.MakeLTRB(0, 1000, W, H), fillp(C("#141a30")))
    road = poly([(470, 1000), (620, 1000), (1300, H), (-200, H)]); c.drawPath(road, fillp(C("#2a3048")))
    side = poly([(-60, 1060), (1140, 1110), (1140, 1190), (-60, 1150)]); c.drawPath(side, fillp(C("#262c44")))
    ground_strokes(c, 1010, 1300, "#3a4260", n=80, seed=3, alpha=200)
    for k in range(9): d_ = (690 + k * 46, 1018 - k * 2); glow(c, *d_, 30, "#ff9a40", 180); c.drawCircle(*d_, 5, fillp(C("#ffc070")))
    pine_col = dict(col="#18223a", dark="#0a1020", lite_="#2a3a5a", trunk="#1a1a26", trunk_d="#0c0c14")
    BR = [((-20, -560), (300, -760), (640, -760), 240, 64), ((20, -620), (-60, -860), (-160, -940), 220, 64), ((-40, -400), (-160, -440), (-260, -340), 170, 54), ((40, -300), (220, -280), (340, -200), 150, 50)]
    great_pine(c, 150, 1160, 1.0, tw=1.9, seed=5, rimc="#b8c8f0", rim_side=1, pads=BR, **pine_col)
    c.drawPath(smooth([(560, 404), (700, 398), (860, 390)], False), strokep(INKB, 22)); c.drawPath(smooth([(560, 404), (700, 398), (860, 390)], False), strokep(C("#1a1a26"), 12))
def p34_crow(state):
    return lambda c: crow(c, 700, 398, .62, state, face=-1)
B34_MS = (560, 570, 1.0)
def p34_ms(blink=False):
    def d(c):
        doodle.LIGHT[0] = (0.0, -1.0)
        rimmed(c, "musashi_r", 560, 570, 1.0, (0, -1), "#e8f0ff", d1=8, d2=20, view="34", face=1, pose="fold2", expr="b_calm_blink" if blink else "b_calm_smirk", eyes=None if blink else "right",
               outer=(5, "#c8d8ff", .9), ground=("dirt", (0.15, -1)))
    return d
def p34_fg(c): M.foreground(c, "grass", col="#0a0e1c", seed=4)

# ================================================================== 35  B5: only his eyes in a slit of light between pine needles
def p35_bg(brow="hard", eyes="right"):
    return lambda c: _p35(c, brow, eyes)
def _p35(c, brow, eyes):
    """b5 without its needle twigs (they sway as their own layer); brow level (flat) or hard (angry)"""
    doodle.LIGHT[0] = (0.6, -0.3)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#070b0c")))
    hd = dict(M.CAST["musashi_r"]("front", 1)["head"]); hd.update(eyes=eyes, brows="angry" if brow == "hard" else "flat", mouth="flat", marks=())
    s = 5.0; cx, cy = 540, 600 - 6 * s
    buf = layer(lambda cc: (cc.translate(cx, cy), cc.scale(s, s), doodle.draw_head(cc, yaw=0, pitch=0, **hd)))
    al = buf[:, :, 3:4].astype(np.float32) / 255
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    S0, S1 = 392, 690
    lit = np.clip(np.minimum(yy - S0, S1 - yy) / 26, 0, 1)
    shade = np.array([58, 30, 18], np.float32); gold = np.array([120, 200, 255], np.float32)
    px = buf[:, :, :3].astype(np.float32)
    dark_part = px * .16 + shade * al * .84
    dark_part = np.where(yy > 760, px * .03, dark_part)
    lit_part = px * .78 + gold * al * .22
    buf[:, :, :3] = np.clip(lit * lit_part + (1 - lit) * dark_part, 0, 255).astype(np.uint8)
    put_layer(c, buf)
    band = layer(lambda cc: (cc.translate(cx, cy), cc.scale(s, s), cc.drawPath(inter(rect(-130, -62, 130, -40), oval(0, -2, 106, 104)), fillp(C("#a0202a")))))
    put_layer(c, band, .55)
    mane = layer(lambda cc: (cc.translate(cx, cy), cc.scale(s, s), doodle.draw_head(cc, yaw=0, pitch=0, **hd)))
    m = outer_rim(mane, (0, -1), 7, "#7a90c0", .8); m[460:, :, :] = 0; put_layer(c, m)
B35_NEEDLES = ((-40, 250, 30, 200, 1), (1120, 260, 150, 200, 2), (-60, 1000, -16, 360, 3), (1140, 1040, 196, 360, 4), (200, 1160, -40, 300, 5), (900, 1160, 220, 300, 6), (540, 1180, -90, 220, 7))
def p35_needles(i):
    x0, y0, a0, L_, sd = B35_NEEDLES[i]
    return lambda c: needle_cluster(c, x0, y0, a0, L_, 1.0, seed=sd, rimc="#ffcf7a" if y0 < 700 else "#2e4a3a")

def split_at(draw, p0, p1, keep_pt, w=40):
    """the two pieces of draw along the line p0 -> p1: (the piece holding keep_pt, the other)"""
    a, b = halves(draw, p0, p1, w)
    s = ((p1[0] - p0[0]) * (keep_pt[1] - p0[1]) - (p1[1] - p0[1]) * (keep_pt[0] - p0[0]))
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; n1 = (dy, -dx)                           # KY.half side +1 normal
    on_plus = (n1[0] * (keep_pt[0] - p0[0]) + n1[1] * (keep_pt[1] - p0[1])) > 0
    return (a, b) if on_plus else (b, a)
def split_seg(draw, p0, p1, keep_pt, w=18):
    """like split_at, but the red cut face and the bone line run only along the segment p0 -> p1 (the body's own length), not the whole frame:
    a clean split (the K1 look) instead of a long red pole"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; Ln = math.hypot(dx, dy); ux, uy = dx / Ln, dy / Ln; far = 4000
    a0 = (p0[0] - ux * far, p0[1] - uy * far); a1 = (p1[0] + ux * far, p1[1] + uy * far); nx, ny = uy, -ux
    reg = poly([a0, a1, (a1[0] + nx * far, a1[1] + ny * far), (a0[0] + nx * far, a0[1] + ny * far)])
    on_plus = (nx * (keep_pt[0] - p0[0]) + ny * (keep_pt[1] - p0[1])) > 0
    def side(inside):
        def d(c):
            c.save(); c.clipPath(reg, skia.ClipOp.kIntersect if inside else skia.ClipOp.kDifference, True)
            c.saveLayer(None, None); draw(c)
            sd = -1 if inside else 1                                      # the face lies inside this piece
            KY.cut_face(c, p0, p1, sd, w)
            c.drawPath(poly([a0, a1], False), skia.Paint(AntiAlias=True, Color=C(INK_), Style=skia.Paint.kStroke_Style, StrokeWidth=10, BlendMode=skia.BlendMode.kSrcATop))
            c.restore(); c.restore()
        return d
    return (side(True), side(False)) if on_plus else (side(False), side(True))
def region_poly(p0, p1, ux, uy, L_):
    """a strip from the cut segment p0-p1 running L_ along (ux, uy)"""
    return poly([p0, p1, (p1[0] + ux * L_, p1[1] + uy * L_), (p0[0] + ux * L_, p0[1] + uy * L_)])
def sil(draw, L_=(-0.6, -1), col="#fff2c0"):
    """a black silhouette of draw with a thin light edge outside it (B6c)"""
    def d(c):
        buf = layer(draw); darken(buf, 0, (12, 6, 4)); put_layer(c, outer_rim(buf, L_, 6, col, 1.0)); put_layer(c, buf)
    return d
def dust_kick(c, x, y, s=1.0, seed=1, col="#c8bcb0", a=170):
    r = random.Random(seed)
    for k in range(9):
        c.drawPath(oval(x + r.uniform(-160, 160) * s, y - r.uniform(0, 70) * s, r.uniform(40, 90) * s, r.uniform(20, 40) * s), fillp(C(col, a)))
    for k in range(7):
        c.drawPath(oval(x + r.uniform(-220, 220) * s, y - r.uniform(40, 200) * s, 9 * s, 5 * s, rot=r.uniform(0, 180)), fillp(C("#3a3430")))

# ================================================================== 36  B6: over his shoulder down the corridor; two men come apart
B6L = dict(x=235, y=575, s=.9)                                   # the near left man: cut diagonally, the upper half slides off to the left
B6L_CUT = ((110, 930), (400, 680))
B6R = dict(x=855, y=610, s=.9)                                   # the near right man: his sword arm off at the upper arm
B6R_CUT = ((640, 715), (770, 655)); B6R_U = (-.42, -.91)
B6R_PIV = (705, 685)
def p36_bg(c):
    """b6's place, ring, far men and speed lines (no struck men, no Musashi)"""
    doodle.LIGHT[0] = (0.0, -1.0)
    HZ = 590
    vgrad(c, (0, 0, W, HZ), "#3a4a62", "#a8b0b8"); sky_bands(c, 200, 560, ["#5a6a80", "#8a94a4"], seed=3, n=10, alpha=170)
    glow(c, VP[0] + 40, HZ, 420, "#ffcf7a", 190)
    c.drawPath(oval(VP[0] + 40, HZ + 4, 120, 40), fillp(C("#fff0c0")))
    hills(c, HZ + 10, "#3a465a", seed=2, hgt=70); hills(c, HZ + 26, "#2a3446", seed=6, hgt=40)
    vgrad(c, (0, HZ, W, H), "#4a5464", "#2a3240")
    path = poly([(VP[0] - 30, HZ), (VP[0] + 30, HZ), (1000, H), (-200, H)]); c.drawPath(path, fillp(C("#6a6e72")))
    ground_strokes(c, HZ + 10, H, "#3a4250", n=160, seed=5, alpha=200)
    great_pine(c, VP[0] + 70, HZ + 20, .36, col="#1a2430", dark="#0c1218", lite_="#2a3a44", trunk="#1a1a22", trunk_d="#0c0c12", seed=3, rimc="#ffcf7a", rim_side=-1)
    yoshioka_banner(c, VP[0] - 30, HZ + 30, .38)
    actor(c, "matashichiro", VP[0] + 10, HZ - 60, .3, view="front", face=-1, expr="b_nervous")
    r = random.Random(6)
    for k in range(16):
        side_ = -1 if k % 2 else 1; x_ = VP[0] + side_ * (90 + (k // 2) * 52) + r.uniform(-10, 10); y_ = HZ - 50 + (k // 2) * 10
        if 60 < x_ < 1020: dark_actor(c, "student", x_, y_, .2 + k * .008, k=.5, tint=(40, 46, 60), view="34", face=-side_, pose="spear", hold="spear", expr="k_horror", opt=dict(n=k, helmet=k % 3 == 0))
def p36_speed(c):
    r = random.Random(61)
    for k in range(40):
        a = math.radians(r.uniform(40, 150)); r0 = r.uniform(120, 260); r1 = 1500; ww = r.uniform(3, 10)
        p = poly([(VP[0] + r0 * math.cos(a), VP[1] + r0 * math.sin(a)), (VP[0] + r1 * math.cos(a - ww / 900), VP[1] + r1 * math.sin(a - ww / 900)), (VP[0] + r1 * math.cos(a + ww / 900), VP[1] + r1 * math.sin(a + ww / 900))])
        c.drawPath(p, fillp(C("#e8eef4", 120)))
def p36_mid(c):
    """the two smaller men behind, recoiling in horror"""
    doodle.LIGHT[0] = (0.0, -1.0)
    rimmed(c, "student", 300, 720, .58, (0.6, -1), "#ffd9a0", view="34", face=1, pose="hands_up", expr="b_terror", stance="recoil", rot=-10, opt=dict(n=1))
    rimmed(c, "student", 840, 700, .56, (-0.6, -1), "#ffd9a0", view="34", face=-1, pose="hands_up", expr="b_terror", stance="recoil", rot=10, opt=dict(n=4, helmet=True))
def _b6l(expr):
    return lambda c: (doodle.LIGHT.__setitem__(0, (0.0, -1.0)), rimmed(c, "student", B6L["x"], B6L["y"], B6L["s"], (0.6, -1), "#ffd9a0", view="34", face=1, pose="spear", hold="spear", expr=expr, stance="weight", rot=-12, opt=dict(n=2)))
def _b6r(expr):
    return lambda c: (doodle.LIGHT.__setitem__(0, (0.0, -1.0)), rimmed(c, "student", B6R["x"], B6R["y"], B6R["s"], (-0.6, -1), "#ffd9a0", view="34", face=-1, pose="sword_up", hold=wield("katana", -70, 380), expr=expr, stance="weight", rot=10, opt=dict(n=5, helmet=True)))
def p36_left(state):
    """terror: whole and screaming; upper / lower: the halves of the dead man"""
    if state == "terror": return _b6l("b_terror")
    up, lo = split_at(_b6l("dead_x"), *B6L_CUT, keep_pt=(B6L["x"], B6L["y"]), w=40)
    return up if state == "upper" else lo
def p36_right(state):
    if state == "terror": return _b6r("b_terror")
    reg = region_poly(B6R_CUT[0], B6R_CUT[1], B6R_U[0], B6R_U[1], 700)
    arm, body = limb(_b6r("b_scream"), reg, *B6R_CUT, w=24)
    if state == "arm": return arm
    def bd(c):
        body(c); KY.stump(c, B6R_PIV[0] + 6, B6R_PIV[1] + 10, -24, 26)
    return bd
def p36_blood(v):
    """v 0: the spurts at the hit; 1: the jets spread"""
    def d(c):
        x, y = B6R_PIV; KY.jet(c, x, y - 10, -70 - 10 * v, 200 + 80 * v, 22, seed=36 + v)
        KY.spray(c, 300, 800, -150, 180 + 80 * v, n=10, seed=40 + v, w=.8); KY.spray(c, 250, 760, -120, 140 + 60 * v, n=7, seed=44 + v, w=.7)
    return d
def p36_arm_drops(c):
    KY.spray(c, B6R_PIV[0], B6R_PIV[1], -60, 160, n=6, seed=48, w=.6)
def p36_ms(swing):
    """Musashi from behind: wind-up (sword high over his right shoulder) or the follow-through with its white trail"""
    def d(c):
        doodle.LIGHT[0] = (0.0, -1.0)
        if swing:
            trail = smooth([(330, 1000), (560, 720), (900, 560), (640, 800), (380, 1030)], k=.2); c.drawPath(trail, fillp(C("#ffffff", 215)))
        def mus(cc):
            actor(cc, "musashi_r", 330, 990, 1.8, view="back", face=1, pose="bk_left", rot=7 if swing else 2, ground=False)
            if swing: draw_arm(cc, [(500, 1190), (640, 1040), (720, 880)], sleeve=INDIGO, hand="grip", w=118, hand_scale=1.6, hold=lambda c2, x, y, a: blade_draw(c2, x, y, -38, 300, "katana", 1.5))
            else: draw_arm(cc, [(500, 1190), (560, 1000), (540, 820)], sleeve=INDIGO, hand="grip", w=118, hand_scale=1.6, hold=lambda c2, x, y, a: blade_draw(c2, x, y, -128, 330, "katana", 1.5))
        buf = layer(mus); rim(buf, (0.3, -1), 13, 30, "#ffe0a8"); put_layer(c, buf)
        if swing: impact_star(c, 820, 700, 90, seed=5)
    return d
def p36_dust(c):
    dust_kick(c, 300, 1880, 1.4, seed=36); dust_kick(c, 760, 1900, 1.2, seed=37)
def p36_fg(c):
    fg = layer(lambda cc: (spear_prop(cc, -80, 1500, 300, -100, 34, "#3a2a20", tip=False), spear_prop(cc, 1180, 1700, 880, -60, 30, "#3a2a20", tip=False),
                           cc.drawPath(smooth([(-60, 1240), (90, 1290), (140, 1600), (110, 1960), (-60, 1960)], k=.15), fillp(C("#2a1e18"))),
                           cc.drawPath(smooth([(1140, 1240), (990, 1280), (950, 1600), (980, 1960), (1140, 1960)], k=.15), fillp(C("#2a1e18")))))
    put_layer(c, blur_layer(fg, 26, ang=20))

# ================================================================== 37  B6a: inside the ring, two swords: a man split from the head down, another's arms flying
B6A_MEN = [(90, 520, 1.0, 1), (330, 400, .8, 1), (760, 400, .8, -1), (990, 520, 1.0, -1), (560, 330, .62, -1)]
B6A_SPLIT = 2; B6A_ARMS = 1
B6A_SPLIT_X = 768
def _b6a_man(k, expr):
    x_, y_, s_, f_ = B6A_MEN[k]
    dk = (None if expr == "dead_x" else (.7, (22, 18, 30))) if k == B6A_SPLIT else (.3, (22, 18, 30))      # the man who is split stands in the light: his halves must read
    if k == B6A_SPLIT:                                                     # the split man: front view, bigger, spear in the far hand only, so the K1 halves read
        return lambda c: (doodle.LIGHT.__setitem__(0, (-0.6, -1.0)), rimmed(c, "student", B6A_SPLIT_X, 430, .92, (-0.8, -0.4), "#ffc070", dark=dk, view="front", face=1, pose="hands_up" if expr == "b_terror" else "flail", expr=expr, opt=dict(n=k, helmet=False, swords=False)))
    return lambda c: (doodle.LIGHT.__setitem__(0, (-0.6, -1.0)), rimmed(c, "student", x_, y_, s_, (-0.8, -0.4), "#ffc070", dark=dk, view="34", face=f_, pose="spear", hold=None if (expr == "k_horror" and k in (3, 4)) else "spear", expr=expr, opt=dict(n=k, helmet=k % 2 == 0)))   # after the cut the two behind him let their spears go: the gap stays clear
def p37_bg(c):
    doodle.LIGHT[0] = (-0.6, -1.0)
    HZ = 1180
    vgrad(c, (0, 0, W, HZ), "#2e3a54", "#b8a8a0"); sky_bands(c, 300, 1100, ["#5a6680", "#c09a8a", "#8a8ea0"], seed=11, n=12, alpha=170)
    glow(c, 200, HZ - 40, 600, "#ffc070", 200)
    c.drawRect(skia.Rect.MakeLTRB(0, HZ, W, H), fillp(C("#2e3440"))); ground_strokes(c, HZ, H, "#4a5260", n=120, seed=3, alpha=200)
def p37_men(state):
    """the three men not cut, terror before the hit, horror after"""
    def d(c):
        for k in (0, 3, 4): _b6a_man(k, "b_terror" if state == "terror" else "k_horror")(c)
    return d
def p37_split(state, w=9):
    """w 9 on the hit frame (a thin line), w 24 once the halves fall apart (the full red face and bone, like K1)"""
    if state == "terror": return _b6a_man(B6A_SPLIT, "b_terror")
    x_, y_, s_, f_ = B6A_MEN[B6A_SPLIT]
    rt, lf_ = split_seg(_b6a_man(B6A_SPLIT, "dead_x"), (B6A_SPLIT_X, 150), (B6A_SPLIT_X + 4, 900), keep_pt=(B6A_SPLIT_X + 50, y_), w=w)
    return rt if state == "right" else lf_
B6A_ARMCUT = [((440, 575), (560, 575)), ((150, 585), (240, 585))]          # the two forearms, cut below the elbow
def p37_arms(state):
    if state == "terror": return _b6a_man(B6A_ARMS, "b_terror")
    reg = union(region_poly((440, 575), (560, 575), 0, 1, 140), region_poly((150, 585), (240, 585), 0, 1, 140), rect(495, 100, 545, 880))
    base = _b6a_man(B6A_ARMS, "b_scream")
    def arms(c):
        c.save(); c.clipPath(reg, doAntiAlias=True); c.saveLayer(None, None); base(c)
        for (p0, p1) in B6A_ARMCUT: KY.cut_face(c, p0, p1, -1, 18)
        c.restore(); c.restore()
    def body(c):
        c.save(); c.clipPath(reg, skia.ClipOp.kDifference, True); base(c); c.restore()
        KY.stump(c, 500, 572, 90, 24); KY.stump(c, 195, 582, 90, 24)
    return arms if state == "arms" else body
B6A_ARMPIV = (360, 640)
def p37_spears(c):
    # none crosses the split man (x 620-920, y 240-900): the right-hand spears come in low, under his waist
    for (x0, y0, x1, y1) in ((-80, 640, 700, 700), (1160, 1060, 520, 800), (-60, 980, 600, 760), (1140, 1180, 560, 860), (200, -40, 520, 640)):
        spear_prop(c, x0, y0, x1, y1, 16, "#4a3426", tip_len=90)
def p37_ms(c):
    doodle.LIGHT[0] = (-0.6, -1.0)
    rimmed(c, "musashi_r", 400, 640, 1.0, (-0.8, -0.5), "#ffd090", d1=10, d2=24, view="34", face=1, pose="two_sw", stance="crouch", expr="grit", eyes="right",
           hold=wield("katana", 6, 360), hold_b=wield("wakizashi", -150, 300), opt=dict(swords=False), outer=(5, "#ffd090", .7), ground=("dirt", (-0.8, -0.5)))
def p37_ms_ready(c):
    doodle.LIGHT[0] = (-0.6, -1.0)
    rimmed(c, "musashi_r", 400, 640, 1.0, (-0.8, -0.5), "#ffd090", d1=10, d2=24, view="34", face=1, pose="two_up", stance="crouch", expr="k_grit", eyes="right",
           hold=wield("katana", -60, 360), hold_b=wield("wakizashi", -120, 300), opt=dict(swords=False), outer=(5, "#ffd090", .7), ground=("dirt", (-0.8, -0.5)))
def p37_trails(c):
    c.drawPath(smooth([(560, 120), (700, 400), (760, 760), (790, 1000), (770, 760), (720, 400)], k=.2), fillp(C("#ffffff", 225)))     # the downward cut
    c.drawPath(smooth([(120, 520), (300, 610), (520, 640), (300, 650), (110, 560)], k=.2), fillp(C("#ffffff", 200)))                  # the side cut
def p37_blood(v):
    def d(c):
        KY.spray(c, B6A_SPLIT_X, 300, -90, 200 + 80 * v, n=12, seed=70 + v, w=.85); KY.jet(c, B6A_SPLIT_X, 520, -80, 180 + 70 * v, 22, seed=72 + v)
        for k_, yy in enumerate((400, 560, 720)):                          # drops out of the gap, both ways, as the halves part
            KY.spray(c, B6A_SPLIT_X - 20, yy, -160, 90 + 50 * v, n=6, seed=80 + k_ + v, w=.7); KY.spray(c, B6A_SPLIT_X + 20, yy, -20, 90 + 50 * v, n=6, seed=90 + k_ + v, w=.7)
        KY.jet(c, 500, 575, 100, 140 + 40 * v, 16, seed=74 + v); KY.jet(c, 195, 585, 80, 140 + 40 * v, 16, seed=76 + v)
    return d
def p37_dust(c):
    for k in range(9): r_ = random.Random(k); c.drawPath(oval(540 - 260 + k * 60, 1190 - r_.uniform(0, 50), r_.uniform(30, 60), r_.uniform(16, 30)), fillp(C("#c8bcb0", 150)))
def p37_fg(c):
    fg = layer(lambda cc: (spear_prop(cc, -120, 300, 420, 560, 46, "#2a1e18"), spear_prop(cc, 1200, 1500, 900, 1060, 46, "#2a1e18"), spear_prop(cc, -120, 1180, 330, 900, 50, "#2a1e18"),
                           spear_prop(cc, 1200, 1240, 760, 920, 50, "#2a1e18"), spear_prop(cc, 120, -120, 400, 380, 40, "#2a1e18")))
    put_layer(c, blur_layer(fg, 22, ang=-30))
    c.drawRect(skia.Rect.MakeLTRB(0, 1260, W, H), fillp(C("#141820", 120)))
    spear_prop(c, 80, 1700, 1000, 1560, 18, "#3a2a20", tip_len=90)
    def near(cc):
        for x_, f_ in ((-30, 1), (1110, -1)):
            for dx in (0, 110 * f_):
                cc.drawPath(smooth([(x_ + dx - 70, 1500), (x_ + dx + 70, 1500), (x_ + dx + 80, 1960), (x_ + dx - 80, 1960)], k=.1), fillp(C("#2a1e18")))
            cc.drawPath(oval(x_ + 60 * f_, 1880, 150, 60), fillp(C("#1a1210")))
    put_layer(c, blur_layer(layer(near), 18, ang=90))
    hk = layer(lambda cc: (cc.translate(640, 1720), cc.rotate(-20), cc.drawPath(oval(0, 0, 110, 70), fillp(C("#2a1f1c"))), cc.drawPath(oval(0, 40, 150, 30), fillp(C("#2a1f1c")))))
    rim(hk, (-0.8, -0.5), 4, 10, "#ffc070"); put_layer(c, hk)

# ================================================================== 38  B6b: straight down: he spins, the ring falls apart in halves
B6B_C = (540, 700)
def _b6b_victims():
    r = random.Random(12); out = []
    for k in range(20): r.uniform(-20, 20)                       # keep the still's random sequence for the outer ring
    for k in range(9):
        a = 360 * k / 9 + 20; rr = 400 + r.uniform(-20, 30); hx, hy = B6B_C[0] + rr * math.cos(math.radians(a)), B6B_C[1] + rr * math.sin(math.radians(a))
        if hy > 1150: continue
        out.append((k, a, hx, hy))
    return out
B6B_V = _b6b_victims()
def _b6b_cut(a, hx, hy):
    ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
    cp = (hx - 120 * ux, hy - 120 * uy); px_, py_ = -uy, ux
    return cp, (cp[0] + 200 * px_, cp[1] + 200 * py_), (cp[0] - 200 * px_, cp[1] - 200 * py_)
def p38_bg(c):
    doodle.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#3e5650", "#2a3e3c")
    grass_tufts(c, 0, H, "#4e6a5c", n=240, seed=5, h=(14, 30), alpha=200); ground_strokes(c, 0, H, "#22342e", n=200, seed=6, wmin=10, wmax=40, alpha=160)
    CX, CY = B6B_C
    c.save(); c.clipPath(oval(CX, CY, 330, 330), doAntiAlias=True); c.drawPaint(fillp(C("#56604e"))); ground_strokes(c, CY - 340, CY + 340, "#6a6e5c", n=120, seed=8, wmin=8, wmax=24); c.restore()
def p38_outer(state):
    """the outer ring still standing: spears in at him before, recoiling outward after"""
    def d(c):
        doodle.LIGHT[0] = (0.6, -0.8); r = random.Random(12); CX, CY = B6B_C
        for k in range(20):
            a = 360 * k / 20 + 9; rr = 600 + (0 if state == "terror" else 30)
            x_, y_ = CX + rr * math.cos(math.radians(a)), CY + rr * math.sin(math.radians(a)); j = r.uniform(-20, 20)
            if y_ < 1180: top_man(c, x_, y_, a + 180 + j if state == "terror" else a + j, .82)
    return d
def _b6b_fig(k, a, hx, hy, expr, pose):
    return lambda c: (doodle.LIGHT.__setitem__(0, (0.6, -0.8)), actor(c, "student", hx, hy, .46, view="front", face=1, pose=pose, expr=expr, rot=a + 90, ground=False, opt=dict(n=k, helmet=k % 3 == 0, swords=False)))
def p38_terror(c):
    for (k, a, hx, hy) in B6B_V:
        c.drawPath(oval(hx - 50 * math.cos(math.radians(a)) + 10, hy - 50 * math.sin(math.radians(a)) + 14, 70, 70), fillp(C("#0a1418", 110)))
        _b6b_fig(k, a, hx, hy, "b_terror38", "hands_up")(c)
def p38_upper(i):
    k, a, hx, hy = B6B_V[i]; cp, p0, p1 = _b6b_cut(a, hx, hy)
    up, lo = split_seg(_b6b_fig(k, a, hx, hy, "b_scream", "flail"), *_b6b_seg(a, cp), keep_pt=(hx, hy), w=26)    # PAT-02: pain, not X eyes; a wide red face + bone at the waist
    return up
def _b6b_seg(a, cp, r=70):
    px_, py_ = -math.sin(math.radians(a)), math.cos(math.radians(a))
    return (cp[0] + r * px_, cp[1] + r * py_), (cp[0] - r * px_, cp[1] - r * py_)
def p38_pools(c):
    for i, (k, a, hx, hy) in enumerate(B6B_V):
        cp = _b6b_cut(a, hx, hy)[0]; KY.pool(c, cp[0] - 6 * math.cos(math.radians(a)), cp[1] - 6 * math.sin(math.radians(a)), 42, 32, seed=k)
def p38_lower(i):
    """one man's legs, cut at the waist and knocked flat beside where he stood: drawn by hand as two hakama legs with white tabi and
    straw sandals, a red cut face at the waist, lit cloth (not a dark mass), and a hard contact shadow on the grass"""
    k, a, hx, hy = B6B_V[i]; cp = _b6b_cut(a, hx, hy)[0]
    ang = a + 180 + (62 if i % 2 else -62)                                 # fallen sideways, not pointing at Musashi: no ring
    hak = ("#7a6258", "#8a6a50", "#6a6470")[k % 3]
    def shape(c, sh):
        ink = C("#0c1a1c", 115) if sh else INK
        def F(path, col):
            c.drawPath(path, fillp(ink if sh else C(col)))
        legs = []
        for side in (-1, 1):
            sp = side * 7
            x1, y1 = 150 * math.cos(math.radians(sp)), 150 * math.sin(math.radians(sp)) + side * 16
            legs.append((tube([(6, side * 18), (80, side * 20 + sp * 2.2), (x1, y1)], 40), (x1, y1), sp))
        for lg, (x1, y1), sp in legs:
            if not sh: c.drawPath(lg, strokep(INK, 10))
        for lg, (x1, y1), sp in legs:
            F(lg, hak)
            if not sh:
                c.save(); c.clipPath(lg, skia.ClipOp.kIntersect, True)            # one shadow shape per leg, on the side away from the light
                c.drawPath(rect(-20, (12 if sp > 0 else -2), 200, 60), fillp(C("#3a2c2c", 120))); c.restore()
                c.drawPath(poly([(30, sp * 1.8), (130, sp * 3.6)], False), strokep(C("#3a2c2c", 140), 3))
            foot = oval(x1 + 26, y1 + sp * .6, 24, 15, sp * 1.5)
            if not sh:
                c.drawPath(oval(x1 + 30, y1 + sp * .6, 26, 18, sp * 1.5), fillp(C("#c8a060"))); c.drawPath(oval(x1 + 30, y1 + sp * .6, 26, 18, sp * 1.5), strokep(INK, 5))
            F(foot, "#f4f0ea")
            if not sh: c.drawPath(foot, strokep(INK, 5))
        band = rect(-14, -46, 18, 46, 10); F(band, "#2a2632")
        if not sh:
            c.drawPath(band, strokep(INK, 6))
            c.drawPath(oval(-16, 0, 13, 44), fillp(C(KY.BLOOD))); c.drawPath(oval(-16, 0, 13, 44), strokep(C(KY.BLOOD_D), 4))
            c.drawCircle(-16, -18, 6, fillp(C(KY.BONE))); c.drawCircle(-16, 18, 6, fillp(C(KY.BONE)))
    def d(c):
        c.save(); c.translate(cp[0] + 12, cp[1] + 16); c.rotate(ang); c.scale(.7, .7); shape(c, True); c.restore()     # legs to the scale of the men (.46)
        c.save(); c.translate(*cp); c.rotate(ang); c.scale(.7, .7); shape(c, False); c.restore()
    return d
def p38_pivot(i):
    k, a, hx, hy = B6B_V[i]; return _b6b_cut(a, hx, hy)[0]
def p38_hand(i):
    """a severed hand still gripping its sword, flying out"""
    k, a, hx, hy = B6B_V[i]; cp = _b6b_cut(a, hx, hy)[0]
    def d(c):
        x, y = cp[0] + 60 * math.cos(math.radians(a + 70)), cp[1] + 60 * math.sin(math.radians(a + 70))
        blade_draw(c, x, y, a + 40, 200, "katana", .8); draw_hand(c, x, y, a + 40, "grip", scale=.9)
        KY.stump(c, x - 26 * math.cos(math.radians(a + 40)), y - 26 * math.sin(math.radians(a + 40)), a + 40 + 180, 14)
    return d
def p38_blood(v):
    def d(c):
        for (k, a, hx, hy) in B6B_V:
            cp = _b6b_cut(a, hx, hy)[0]; ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
            gx, gy = cp[0] + 60 * ux, cp[1] + 60 * uy                               # out of the gap between legs and body, sideways: never a red line across a body
            KY.spray(c, gx, gy, a + 90, 70 + 50 * v, n=4, seed=80 + k + 10 * v, w=.6, spread=30); KY.spray(c, gx, gy, a - 90, 70 + 50 * v, n=4, seed=90 + k + 10 * v, w=.6, spread=30)
    return d
def p38_trail(c):
    CX, CY = B6B_C; pts = []
    for k in range(80):
        t = k / 79; th = math.radians(-90 + t * 600); rr = 90 + 260 * t; pts.append((CX + rr * math.cos(th), CY + rr * math.sin(th)))
    for w_, a_ in ((60, 120), (36, 235)): c.drawPath(smooth(pts, False), strokep(C("#ffffff", a_), w_))
    for k in range(0, 80, 8): x_, y_ = pts[k]; c.drawCircle(x_, y_, 6, fillp(C("#ffffff")))
    for (x_, y_) in ((CX + 300, CY - 80), (CX - 280, CY + 60)): impact_star(c, x_, y_, 60, seed=int(x_))
def p38_ms(c):
    doodle.LIGHT[0] = (0.6, -0.8); CX, CY = B6B_C
    a = math.radians(-20); blade_draw(c, CX + 60 * math.cos(a), CY + 60 * math.sin(a), -20, 300, "katana", 1.0)
    blade_draw(c, CX - 70, CY + 20, 160, 220, "wakizashi", 1.0)
    top_musashi(c, CX, CY, 1.15, ang=-20, swords=None)

# ================================================================== 39  B6c: black on the rising sun, the last man before the leader cut in two
B6C_SLASH = ((40, 1080), (1080, 260))
B6C_V0 = (720, 330, .55, 34)                     # the man the slash cuts in two
def p39_bg(c):
    doodle.LIGHT[0] = (0.6, -1.0)
    vgrad(c, (0, 0, W, H), "#ff7a1e", "#ffb24a"); c.drawCircle(760, 900, 360, fillp(C("#ffd27a")))
    speed_lines(c, 760, 760, r0=420, r1=1600, n=40, col="#fff0c0", a=110)
    def gr(cc):
        cc.drawPath(smooth([(-40, 1150), (300, 1130), (700, 1160), (1120, 1120), (1120, H + 20), (-40, H + 20)], k=.1), fillp(C("#000000")))
        for k in range(30): r_ = random.Random(k); x_ = r_.uniform(0, W); cc.drawPath(poly([(x_ - 10, 1150), (x_ + r_.uniform(-20, 20), 1150 - r_.uniform(40, 110)), (x_ + 10, 1150)]), fillp(C("#000000")))
    sil(gr)(c)
def p39_terror(c):
    def f(cc):
        actor(cc, "student", 720, 360, .55, view="34", face=-1, pose="spear", hold="spear", expr="b_terror", stance="weight", rot=6, opt=dict(n=1, helmet=True))
        actor(cc, "student", 950, 600, .55, view="34", face=-1, pose="sword_up", hold=wield("katana", -70, 300), expr="b_terror", stance="weight", rot=4, opt=dict(n=2))
        actor(cc, "student", 760, 880, .55, view="side", face=-1, pose="hands_up", expr="b_terror", stance="recoil", rot=-6, opt=dict(n=4))
        actor(cc, "musashi_r", 180, 700, .85, view="34", face=1, pose="two_up", stance="stride", lean=4, expr="grit", hold=wield("katana", -60, 430), hold_b=wield("wakizashi", -110, 300), opt=dict(swords=False))
    sil(f)(c)
def _v0(cc):
    x, y, s, r = B6C_V0; actor(cc, "student", x, y, s, view="34", face=-1, pose="flail", expr="hit", stance="recoil", rot=r, opt=dict(n=1, helmet=True))
def p39_cut(c):
    """after the slash: the two other men flung, Musashi through, sprays; the cut man's legs"""
    def f(cc):
        actor(cc, "student", 950, 600, .55, view="34", face=-1, pose="flail", expr="hit", stance="recoil", rot=58, opt=dict(n=2))
        actor(cc, "student", 760, 880, .55, view="side", face=-1, pose="flail", expr="hit", stance="recoil", rot=-30, opt=dict(n=4))
        actor(cc, "musashi_r", 180, 700, .85, view="34", face=1, pose="cut_two", stance="stride", lean=10, expr="grit", hold=wield("katana", 22, 430), hold_b=wield("wakizashi", 200, 300), opt=dict(swords=False))
        for (x_, y_, a_) in ((1010, 560, -10), (820, 840, -80)): blood_splash(cc, x_, y_, .7, a_, seed=x_)
        spear_prop(cc, 860, 520, 1060, 400, 14, "#000000", tip_len=70)
        up, lo = split_at(_v0, *B6C_SLASH, keep_pt=(B6C_V0[0], B6C_V0[1]), w=26); lo(cc)
        KY.spray(cc, 760, 520, -60, 160, n=8, seed=39, w=.7)
    sil(f)(c)
def p39_upper(c):
    up, lo = split_at(_v0, *B6C_SLASH, keep_pt=(B6C_V0[0], B6C_V0[1]), w=26)
    sil(lambda cc: (up(cc), spear_prop(cc, 700, 260, 1000, 120, 14, "#000000", tip_len=70)))(c)
B6C_UP_PIV = (720, 420)
def p39_slash(c):
    c.drawPath(smooth([(40, 1080), (560, 680), (1080, 260), (1076, 290), (560, 712), (52, 1094)], k=.05), fillp(C("#ffffff")))
    c.drawPath(smooth([(10, 1110), (560, 690), (1100, 240)], False), strokep(C("#ffffff", 90), 30))

# ================================================================== 40  B7: the banner cut, it falls toward the lens over the boy (never shown hit)
B7_BAN = (430, 1160, 1.42, 270)                       # pole foot x, y, scale, cut height (banner units)
B7_CUTPT = (430, 1160 - 270 * 1.42)
def p40_bg(c):
    doodle.LIGHT[0] = (0.4, -1.0)
    vgrad(c, (0, 0, W, H), "#4a5a72", "#9aa2ac"); sky_bands(c, 100, 1000, ["#6a7a90", "#8a94a4"], seed=8, n=12, alpha=160)
    glow(c, 760, 1100, 600, "#ffd08a", 150)
    great_pine(c, 980, 1500, 1.4, col="#1a2430", dark="#0c1218", lite_="#2a3a44", trunk="#1a1a22", trunk_d="#0c0c12", seed=9, rimc="#ffd08a", rim_side=-1)
    actor(c, "matashichiro", 700, 1160, 1.25, view="front", face=-1, expr="neutral")
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1120, W, H)); vgrad(c, (0, 1120, W, 1260), "#0c1016", "#06080c"); c.drawRect(skia.Rect.MakeLTRB(0, 1260, W, H), fillp(C("#06080c"))); c.restore()
    c.drawPath(smooth([(-40, 1130), (300, 1110), (700, 1134), (1120, 1106), (1120, 1160), (-40, 1180)], k=.1), fillp(C("#06080c")))
def p40_men(state):
    def d(c):
        doodle.LIGHT[0] = (0.4, -1.0)
        def low(cc):
            for k, (x_, y_) in enumerate(((90, 1250), (260, 1300), (880, 1270), (1010, 1240), (150, 1480), (940, 1500), (560, 1480))):
                if state == "shock": stu_head(cc, x_, y_, .62, 0, n=k, eyes="wide", brows="up", mouth="o", helmet=True, yaw=(-20, 10, -10, 20, -15, 15, 0)[k], shoulders=False)
                else: stu_head(cc, x_, y_, .62, 0, n=k, eyes="wide", brows="sad", mouth="shout", helmet=True, yaw=(-20, 10, -10, 20, -15, 15, 0)[k], shoulders=False)
                spear_prop(cc, x_ + 50, y_ + 200, x_ + 70, y_ - 240, 12, "#4a3426", tip_len=70)
            for (x0, y0, x1, y1, w_) in ((-60, 1620, 480, 1760, 120), (1140, 1600, 600, 1780, 130), (300, 1980, 520, 1700, 150), (760, 1980, 600, 1720, 110), (-60, 1860, 300, 1820, 90)):
                rt = smooth([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 40), (x1, y1)], False); cc.drawPath(rt, strokep(INKB, w_ + 16)); cc.drawPath(rt, strokep(C("#16161e"), w_))
            cc.drawPath(oval(540, 1800, 260, 120), fillp(C("#16161e")))
        buf = layer(low); darken(buf, .45, (14, 18, 26)); rim(buf, (0.3, -1), 5, 14, "#ffd08a"); put_layer(c, buf)
    return d
def _ban_pole(c, y0, y1):
    c.drawLine(0, y0, 0, y1, strokep(INKB, 22)); c.drawLine(0, y0, 0, y1, strokep(C(WOOD_D), 12))
def p40_stub(c):
    x, y, s, cut = B7_BAN; c.save(); c.translate(x, y); c.scale(s, s); _ban_pole(c, 0, -cut)
    c.drawPath(poly([(-11, -cut + 8), (11, -cut - 8), (11, -cut + 2), (-11, -cut + 16)]), fillp(C("#efd29a"))); c.restore()
def p40_top(c):
    """the cut top (cloth, crest, pole) as the still shows it: turned -17 deg about the cut and pitched toward the lens"""
    x, y, s, cut = B7_BAN; col = "#efe6d2"; fall = .55
    c.save(); c.translate(x, y); c.scale(s, s)
    c.translate(0, -cut); c.rotate(-17); sc_ = 1 + .55 * fall; c.scale(sc_, sc_ * (1 - .25 * fall)); c.translate(0, cut)
    _ban_pole(c, -cut - 30, -760); c.drawPath(poly([(-11, -cut - 30 + 8), (11, -cut - 30 - 8), (11, -cut - 30 + 4), (-11, -cut - 30 + 18)]), fillp(C("#efd29a")))
    c.drawLine(0, -760, 170, -760, strokep(INKB, 18)); c.drawLine(0, -760, 170, -760, strokep(C(WOOD_D), 9))
    cl = smooth([(8, -754), (170, -754), (176, -560), (166, -330), (172, -300), (8, -312)], k=.05)
    c.drawPath(cl, strokep(INKB, 9)); c.drawPath(cl, fillp(C(col)))
    c.save(); c.clipPath(cl, doAntiAlias=True); c.drawPath(moved(cl, 26, 0), fillp(C("#1c1030", 40)))
    for k in range(3): c.drawPath(smooth([(30 + k * 52, -754), (36 + k * 52, -520), (28 + k * 52, -300)], False), strokep(C("#1c1030", 26), 7))
    c.restore()
    c.drawRect(skia.Rect.MakeLTRB(8, -754, 170, -706), fillp(C("#1a1418")))
    c.drawCircle(89, -650, 40, fillp(C("#1a1418"))); crest_mark(c, 89, -650, 28, "diamond", col=col)
    f = skia.Font(skia.Typeface.MakeFromFile(r"C:\Windows\Fonts\YuGothB.ttc"), 104)
    for k, ch_ in enumerate("吉岡"): c.drawString(ch_, 37, -486 + k * 128, f, fillp(C("#1a1418")))
    for k in range(5): c.drawCircle(8, -740 + k * 100, 7, fillp(C("#1a1418")))
    c.restore()
def p40_chips(c):
    for k in range(6): a = math.radians(-20 - k * 22); c.drawPath(oval(430 + 90 * math.cos(a) + k * 6, 776 + 70 * math.sin(a), 13, 6, rot=k * 30), fillp(C("#efd29a")))
def p40_arc(c):
    arc = smooth([(60, 1060), (380, 820), (760, 650), (1010, 600), (800, 700), (420, 900), (90, 1080)], k=.18)
    c.drawPath(arc, fillp(C("#ffffff", 235))); c.drawPath(arc, strokep(C("#d8e6ff"), 4))
def p40_arm(c):
    draw_arm(c, [(-160, 1040), (40, 1000), (170, 930)], sleeve=INDIGO, hand="grip", w=96, hand_scale=1.25, hold=lambda cc, x, y, a: blade_draw(cc, x, y, -14, 560, "katana", 1.2))
def p40_dust(c):
    """where the banner top lands: a puff of dust over the dark heads"""
    dust_kick(c, 640, 1260, 1.0, seed=40, col="#8a94a4", a=150)

# ================================================================== 41-42  B8 / B9: he walks out toward us through the frozen ring; then the sun breaks
B8_FEET = (540, 1673, 1.8)
def p41_bg(gold):
    def d(c):
        ring_bg(c, gold)
    return d
def p41_frozen(state, gold):
    """the far frozen men: 'frozen' (jaws dropped) or 'back' (fear, backing off: each shifted away from his path)"""
    def d(c):
        doodle.LIGHT[0] = (0.2, -1.0)
        for (x_, y_, s_, f_, p_, h_, n_, hel) in FROZEN:
            dx = 0 if state == "frozen" else (-40 if x_ < 540 else 40)
            ground_at(c, "student", x_ + dx, y_, s_, ("dirt", (0.2, -1)), "under", view="34", face=f_, pose=p_, opt=dict(n=n_, helmet=hel))
            dark_actor(c, "student", x_ + dx, y_, s_, k=.62, tint=(50, 56, 70), view="34", face=f_, pose=p_ if state == "frozen" else "hands_up", hold=_hold(h_) if state == "frozen" else None,
                       expr="b_frozen" if state == "frozen" else "b_fear", stance="stand" if state == "frozen" else "recoil", opt=dict(n=n_, helmet=hel))
    return d
def p41_near(state, gold):
    """the men nearest his path: frozen with jaws dropped, or dropping (two tip over dead, two down on the road)"""
    rc = "#ffcf7a" if gold else "#dfe8f0"
    def d(c):
        doodle.LIGHT[0] = (0.2, -1.0)
        for i, (x_, y_, s_, f_, p_, h_, n_, hel) in enumerate(NEAR):
            if state == "drop":
                if i in (0, 3):
                    rimmed(c, "student", x_ + f_ * -30, y_ + 70, s_, (0.2 * -f_, -1), rc, view="34", face=f_, pose="flail", expr="hit", stance="recoil", rot=-f_ * 34, opt=dict(n=n_, helmet=hel))
                    blood_splash(c, x_ + 40 * f_, y_ + 20, .7, -90 - f_ * 60, seed=i + 3)
                else:
                    lx = 200 if f_ > 0 else 880; ly = 1150
                    c.drawPath(oval(lx + f_ * 60, ly + 10, 170, 26), fillp(C(BLOOD_D))); c.drawPath(oval(lx + f_ * 50, ly + 4, 120, 16), fillp(C(BLOOD)))
                    actor(c, "student", lx, ly, .55, view="side", face=-f_, stance="lie_back", expr="dead_x", at="feet", opt=dict(n=n_, helmet=hel, swords=False))
            else:
                rimmed(c, "student", x_, y_, s_, (0.2 * -f_, -1), rc, view="34", face=f_, pose=p_, hold=_hold(h_), expr="b_frozen", opt=dict(n=n_, helmet=hel), ground=("dirt", (0.2, -1)))
        if state != "drop":
            spear_prop(c, 770, 1120, 910, 640, 13, "#4a3426", tip_len=70)
    return d
def p41_front(gold):
    rc = "#ffcf7a" if gold else "#dfe8f0"
    def d(c):
        doodle.LIGHT[0] = (0.2, -1.0)
        c.drawPath(oval(300, 1830, 300, 40), fillp(C(BLOOD_D))); c.drawPath(oval(260, 1822, 200, 24), fillp(C(BLOOD)))
        spear_prop(c, -40, 1760, 380, 1730, 14, "#4a3426", tip_len=80); spear_prop(c, 1120, 1880, 640, 1720, 14, "#4a3426", tip_len=80)
        rimmed(c, "student", 60, 1850, .62, (0.2, -1), rc, view="side", face=-1, stance="lie_back", expr="dead_x", at="feet", opt=dict(n=4, helmet=False, swords=False))
        c.drawPath(oval(860, 1700, 200, 30), fillp(C(BLOOD_D)))
        rimmed(c, "student", 1050, 1690, .48, (-0.2, -1), rc, view="side", face=1, stance="lie_back", expr="dead_x", at="feet", opt=dict(n=2, helmet=True, swords=False))
        box(c, inter(oval(700, 1850, 70, 60), rect(600, 1700, 800, 1852)), LACQ, INKB, 8); c.drawPath(oval(680, 1810, 20, 10), fillp(C("#ffffff", 70)))
    return d
M.EXPR.update({"b_terror38": dict(eyes="terror", brows="up", mouth="scream", sweat=True)})      # shot 38 before the cut: terrified, not cheerful
M.EXPR.update({"b_calm_level": dict(eyes="dot", brows="flat", mouth="flat"), "b_small_smirk": dict(eyes="dot", brows="angry", mouth="smirk"),
               "b_jaw": dict(eyes="wide", brows="up", mouth="open", sweat=True)})
def p41_ms(i, expr="b_calm_level", rc="#e6eef6"):
    """walk drawing i (0..7) of walks.py, front view, feet on the road; i = 'stop' for him standing still"""
    x, gy, s = B8_FEET
    if i == "stop":
        def d(c):
            doodle.LIGHT[0] = (0.2, -1.0)
            rimmed(c, "musashi_r", 540, 560, 1.8, (0.15, -1), rc, d1=14, d2=30, view="front", face=1, pose="walk_sw", hold=katana_red(-78, 280), opt=dict(swords=False), expr=expr,
                   outer=(6, rc, .6), ground=("dirt", (0.2, -1)))
        return d
    def d(c):
        doodle.LIGHT[0] = (0.2, -1.0)
        WK.walk_fn("musashi_r", x, gy, s, i, view="front", face=1, pose="walk_sw", expr=expr, light=0.2, surface="dirt", rim=rc, trouser="#6c6a73", hold=katana_red(-78, 280), opt=dict(swords=False))(c)
    return d
def p42_crow(state):
    def d(c):
        px, py = 720 + 420 * .62 - 30, 800 + 40 - 700 * .62 + 6
        if state == "perched": crow(c, px, py, .4, "open", face=-1)
        elif state == "fly_a": crow(c, px + 20, py - 150, .42, "fly", face=1)
        else:
            c.save(); c.translate(px + 20, py - 150); c.scale(1, .72); c.translate(-(px + 20), -(py - 150)); crow(c, px + 20, py - 150, .42, "fly", face=1); c.restore()
    return d
