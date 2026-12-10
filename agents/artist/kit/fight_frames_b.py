"""Musashi fight sample frames, the ambush: B1-B9 (video/musashi/fight_frames_brief.md). 1080 x 1920 stills, graded, captions after the grade, no grain.
Run: python fight_frames_b.py [b1 ... b9 sheet]   Output: agents/artist/work/musashi/fights/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from musashi_fights_b import *
import musashi_grade as GR
import gags
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "musashi", "fights"); os.makedirs(OUT, exist_ok=True)
G = GR.G; HARD = dict(ao=.03)
G.SHOT.update({
    "b_hot": dict(G.DUSK, sat=1.02, gamma=1.0, rays=0, mood=(.04, -.01, -.03), **HARD),          # B1 Denshichiro's hall: hottest
    "b_pre": dict(G.BASE, sat=.98, gamma=1.0, rays=0, mood=(-.012, -.006, .036), sh=(-.01, 0, .03), **HARD),   # B2 pre-dawn indigo, lantern orange
    "b_steel": dict(G.MORNING, sat=.92, gamma=1.02, rays=0, **HARD),                              # B3, B5-B8 blue-grey steel dawn
    "b_moon": dict(G.BASE, sat=.9, gamma=.98, rays=0, mood=(-.02, -.004, .04), **HARD),          # B4 moonlight
    "b_impact": dict(G.BASE, sat=1.05, gamma=1.0, con=.14, rays=0, **HARD),
    "b_gold": dict(G.GOLD, gamma=1.04, rays=.12, ray_side=1, **HARD),                             # B9 the sun breaks
})
def frame(sid, draw, cap, hot=(), big=False):
    buf = np.zeros((H, W, 4), np.uint8); surf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); c = surf.getCanvas()
    c.clear(C("#000000")); draw(c)
    GR.apply(buf, sid); caption(c, cap, hot=hot, big=big)
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)
def save(name, img): cv2.imwrite(os.path.join(OUT, name), img, [cv2.IMWRITE_JPEG_QUALITY, 93])
import kyoto2 as KY                                   # grounding: feet_of (where a figure really meets the ground) and ground_contact
def ground_at(c, who, x, y, s, ground, part, **kw):
    """the user: figures must stand on solid ground. ground = (surface, light_dir); part "under" (contact + cast shadow) or "over" (surface over the soles)"""
    if not ground: return
    q = {k: v for k, v in kw.items() if k not in ("view", "face", "pose", "stance", "hold", "hold_b", "expr", "eyes", "outer")}
    gy, fx, sp = KY.feet_of(who, x, y, s, kw.get("at", "head"), kw.get("view", "34"), kw.get("face", 1), kw.get("pose", "stand"), kw.get("stance", "stand"), **{k: v for k, v in q.items() if k != "at"})
    KY.ground_contact(c, (min(fx) + max(fx)) / 2, gy, sp, ground[1], ground[0], part, feet=fx, seed=int(x))
def rimmed(c, who, x, y, s, L, col, d1=None, d2=None, a=1.0, dark=None, outer=None, ground=None, **kw):
    """draw a cast member with a hard rim light inside the silhouette on the light side (and optionally pressed dark first); ground: stand him on it"""
    ground_at(c, who, x, y, s, ground, "under", **kw)
    buf, info = fig_layer(who, x, y, s, **kw)
    if dark: darken(buf, *dark)
    d1 = d1 or 7 * s + 3; d2 = d2 or d1 + 9 * s + 4
    rim(buf, L, d1, d2, col, a)
    if outer: put_layer(c, outer_rim(buf, L, outer[0], outer[1], outer[2] if len(outer) > 2 else 1.0))
    put_layer(c, buf); ground_at(c, who, x, y, s, ground, "over", **kw); return info
def stu_head(c, x, y, s, rot, n=0, eyes="angry", brows="angry", mouth="grit", helmet=False, yaw=0, shoulders=True):
    """a student's head and shoulders leaning in from a frame edge, seen from above: the crown toward the edge (rot), the face toward the middle"""
    spec = M.CAST["student"]("front", 1, n=n, helmet=helmet)["head"]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if shoulders:
        g = Group(); sh = smooth([(-250, -60), (-200, -170), (0, -210), (200, -170), (250, -60), (230, 40), (0, -20), (-230, 40)], k=.2)
        g.part(sh, C(STU), C(STU_D), amount=30, after=lambda cc: (cc.drawPath(smooth([(-70, -40), (0, 50), (70, -40)], False), strokep(C("#e2d6bc"), 26)),))
        c.save(); c.translate(0, -60); g.draw(c); c.restore()
        for sx in (-1, 1): draw_hand(c, sx * 190, -40, sx * 20, "fist", flip=sx < 0, scale=1.25)
    doodle.draw_head(c, yaw=yaw, pitch=8, eyes=eyes, brows=brows, mouth=mouth, **spec)
    c.restore()

# ---------------------------------------------------------------- B1 "So the school got angry": top-down on the body, furious heads from the edges
def b1(c):
    doodle.LIGHT[0] = (0.8, -0.4)
    vgrad(c, (0, 0, W, H), "#c0703c", "#8a4426")
    r = random.Random(11); x = -40
    while x < W:                                                         # the veranda boards from above: planks of uneven width, worn, grain, nail heads
        w_ = r.uniform(120, 170); col = hexmix("#b8683a", "#d08a4e", r.random())
        c.drawRect(skia.Rect.MakeLTRB(x, -10, x + w_, H + 10), fillp(C(col, 255)))
        for k in range(7):
            gx = x + r.uniform(10, w_ - 10); y0 = r.uniform(-100, H); c.drawPath(smooth([(gx, y0), (gx + r.uniform(-6, 6), y0 + 140), (gx + r.uniform(-8, 8), y0 + 300)], False), strokep(C("#7a3a1e", 90), r.uniform(2, 4)))
        y0 = r.uniform(0, 400)
        while y0 < H: c.drawLine(x + 2, y0, x + w_ - 2, y0, strokep(C("#5a2a16", 120), 3)); y0 += r.uniform(500, 800)
        hand_line(c, x, -10, x, H + 10, C("#4a2010"), 6); x += w_
    glow(c, 1080, 300, 900, "#ff7a3a", 120)                              # the hot evening light from the open side (right)
    c.drawRect(skia.Rect.MakeLTRB(1010, -10, 1100, H + 10), fillp(C("#3a1408", 130)))            # the veranda's vermilion edge beam, seen from above
    box(c, rect(1030, -20, 1110, H + 20), "#d2421e", INKB, 10); c.drawRect(skia.Rect.MakeLTRB(1036, -20, 1052, H + 20), fillp(C("#f07040")))
    for yy in (300, 900, 1500): box(c, rect(1022, yy, 1110, yy + 40, 4), "#2a1a14", INKB, 6)
    c.drawPath(rect(-20, 1250, W + 20, H + 20), fillp(C("#3a1a10", 90)))
    # the body: Denshichiro on his back (a front-view drawing seen from straight above), head upper left, diagonal across the frame
    hx, hy, s = 290, 440, 1.42
    pool = oval(hx - 90, hy - 40, 230, 170, rot=-30)
    for k in range(5): pool = union(pool, oval(hx - 230 + k * 40, hy - 160 + (k % 2) * 50 + k * 50, 70, 50))
    c.drawPath(moved(pool, 0, 6), fillp(C("#3a0a0a"))); c.drawPath(pool, fillp(C(BLOOD_D))); c.drawPath(inter(pool, moved(pool, -18, -18)), fillp(C(BLOOD)))
    c.drawPath(oval(hx - 60, hy - 30, 36, 14, rot=-30), fillp(C("#ff8080")))
    blade_draw(c, 190, 1120, -12, 330, "bokken", 1.0)                    # the extra-long wooden sword, snapped in two beside him
    blade_draw(c, 760, 1060, 170, 250, "bokken", 1.0, grip=8)
    for k in range(5): c.drawLine(540 + k * 8, 1040 + k * 6, 556 + k * 9, 1070 + k * 4, strokep(C("#efd29a"), 6))
    lay = layer(lambda cc: actor(cc, "denshichiro", hx, hy, s, view="front", face=1, pose="flail", expr="dead_x", rot=-38, ground=False, opt=dict(swords=False)))
    c.drawImage(skia.Image.fromarray(np.ascontiguousarray(darken(lay.copy(), 0, (40, 10, 5))), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType), 14, 18, skia.SamplingOptions(), skia.Paint(Alphaf=.5))
    put_layer(c, lay)
    blood_splash(c, hx + 40, hy - 150, .55, -70, seed=5)
    # furious students lean in from the top, left and right edges
    for (x_, y_, rot, n, hel) in ((220, 130, 0, 0, False), (560, 95, 0, 1, False), (880, 150, 0, 2, True), (80, 760, -90, 4, False), (1000, 640, 90, 3, False), (1000, 1000, 90, 5, True)):
        stu_head(c, x_, y_, .95, rot, n=n, helmet=hel)
        gx, gy = x_ + (0 if rot == 0 else (110 if rot < 0 else -110)), y_ + (110 if rot == 0 else -60)
        anger_mark(c, x_ + (90 if rot != 90 else -90) * (1 if rot == 0 else 0) + (0 if rot == 0 else (60 if rot < 0 else -60)), y_ - (60 if rot == 0 else 100), .9)
def cap_b1(): return [["SO", "THE", "SCHOOL"], ["GOT", "ANGRY"]]

# ---------------------------------------------------------------- B2 "and set up an ambush.": pre-dawn under the pine, the boy, weapons rise from the bushes
def b2(c):
    doodle.LIGHT[0] = (-0.3, 0.6)
    vgrad(c, (0, 0, W, 760), "#121636", "#2e2c5a"); vgrad(c, (0, 760, W, 1060), "#2e2c5a", "#6a4468")
    stars(c, 700, 50, 7, "#d8dcff"); sky_bands(c, 500, 980, ["#4a3e70", "#5a4470", "#3a3466"], seed=4, n=9, alpha=150)
    hills(c, 1000, "#24203e", seed=3, hgt=150); hills(c, 1040, "#1a1830", seed=8, hgt=80)
    c.drawRect(skia.Rect.MakeLTRB(0, 1030, W, H), fillp(C("#141220")))
    great_pine(c, 760, 1090, 1.25, col="#1c2a30", dark="#0e161a", lite_="#2e4448", trunk="#2a2026", trunk_d="#160f14", seed=3, rimc="#a8683a", rim_side=-1)
    glow(c, 560, 820, 520, "#ff8a3a", 110)
    yoshioka_banner(c, 330, 1060, 1.0)
    lantern(c, 760, 560, .9); c.drawLine(760, 494, 760, 380, strokep(INKB, 6))
    L_ = (0.5, -0.2)
    rimmed(c, "student", 140, 610, .92, (0.9, 0.1), "#ffa860", view="34", face=1, pose="spear", hold="spear", expr="stern", stance="weight", opt=dict(n=0, helmet=True, armour=True))
    rimmed(c, "student", 960, 600, .9, (-0.9, 0.1), "#ffa860", view="34", face=-1, pose="sword_up", hold=wield("katana", -70, 380), expr="stern", stance="proud", opt=dict(n=3, helmet=True, armour=True))
    rimmed(c, "matashichiro", 570, 600, 1.45, (0.9, -0.1), "#ffb070", view="front", face=1, pose="stand", expr="neutral", eyes="dot")
    # the bushes in front, with the hidden men's helmets just over them, and the weapons coming up
    r = random.Random(5)
    for (x_, y_) in ((90, 1010), (300, 1040), (520, 1030), (760, 1050), (980, 1010), (200, 1150), (650, 1160), (900, 1140)):
        pass
    weap = [("spear", 40, 1180, -10), ("bow", 250, 1100, -6), ("gun", 400, 1110, -70), ("gun", 720, 1110, -108), ("bow", 830, 1100, 8), ("spear", 1060, 1180, 10)]
    for kind, x_, y_, a in weap:
        if kind == "spear": spear_prop(c, x_ - math.sin(math.radians(a)) * 80, y_ + 120, x_ + math.sin(math.radians(a)) * 360, y_ - 330, 14, "#4a3426", tip_len=80)
        elif kind == "bow": bow_prop(c, x_, y_ - 150, 400, a, "#2a1f1c")
        else: matchlock(c, x_, y_ - 40, a, 300, 1.0)
    for k, (x_, y_) in enumerate(((60, 1000), (230, 1020), (410, 990), (600, 1010), (780, 990), (960, 1000))):
        stu_head(c, x_, y_, .62, 0, n=k, eyes="dot", brows="angry", mouth="flat", helmet=True, yaw=(-20, 10, -10, 20, -15, 15)[k], shoulders=False)
    for k, (x_, y_) in enumerate(((150, 1170), (930, 1180))):
        spear_prop(c, x_ + 60, 1400, x_ + 140 - k * 200, 860, 16, "#4a3426", tip_len=80)
    for k, (x_, y_, w_, h_) in enumerate(((60, 1120, 230, 90), (330, 1100, 220, 86), (600, 1120, 240, 92), (880, 1100, 240, 90), (180, 1240, 300, 110), (560, 1250, 320, 110), (960, 1240, 280, 110),
                                          (60, 1420, 360, 110), (500, 1440, 400, 100), (1000, 1430, 360, 110))):
        bush(c, x_, y_, w_, h_, "#1e3232", "#0c1618", "#36504a", seed=40 + k)
        if k == 3:
            for j, (hx_, hy_) in enumerate(((150, 1180), (930, 1190))):
                rimmed(c, "student", hx_, hy_, .95, (0.3 * (1 - 2 * j), -1), "#ffa860", view="34", face=1 - 2 * j, pose="spear", expr="stern", eyes=("right", "left")[j], opt=dict(n=j + 2, helmet=True))
    c.drawRect(skia.Rect.MakeLTRB(0, 1560, W, H), fillp(C("#081010", 110)))
    for (lx, ly, ls) in ((170, 1520, 1.0), (900, 1600, 1.1)):                # lanterns set in the bushes light the hidden men from below
        glow(c, lx, ly, 420, "#ff8a3a", 150); lantern(c, lx, ly, ls)
    def low(cc):
        for k, (x_, y_, a_) in enumerate(((330, 1500, -8), (560, 1560, 4), (720, 1490, 10), (60, 1720, -6), (1020, 1780, 8), (420, 1800, 0))):
            spear_prop(cc, x_ - 30, y_ + 260, x_ + math.sin(math.radians(a_)) * 200, y_ - 180, 14, "#4a3426", tip_len=80)
        for k, (x_, y_) in enumerate(((300, 1560), (470, 1600), (640, 1580), (790, 1560), (110, 1780), (330, 1820), (760, 1840), (980, 1820))):
            stu_head(cc, x_, y_, .58, 0, n=k, eyes="dot", brows="angry", mouth="flat", helmet=True, yaw=(-20, 10, -10, 20, -15, 15, 0, 10)[k], shoulders=False)
    buf = layer(low); rim(buf, (-0.2, 1), 6, 16, "#ffa860"); rim(buf, (0, -1), 5, 12, "#ffc890", .8); put_layer(c, buf)
    for k, (x_, y_, w_, h_) in enumerate(((240, 1680, 260, 80), (600, 1700, 280, 86), (920, 1910, 320, 110), (300, 1940, 360, 120))):
        bush(c, x_, y_, w_, h_, "#1e3232", "#0c1618", "#36504a", seed=90 + k)
def cap_b2(): return [["AND", "SET", "UP"], ["AN", "AMBUSH"]]

# ---------------------------------------------------------------- B3 "Dozens of men against one guy.": straight down on the ring
def top_man(c, x, y, ang, s=1.0, helmet=True, spear=True, shadow=(14, 20), col=STU):
    """a student from straight above: shoulders, a lacquered helmet, the spear held pointing outward (ang = where he faces, degrees)"""
    a = math.radians(ang); fx, fy = math.cos(a), math.sin(a); rx, ry = -fy, fx
    P = lambda f, r_: (x + (fx * f + rx * r_) * s, y + (fy * f + ry * r_) * s)
    sh = smooth([P(-20, -70), P(20, -64), P(26, 0), P(20, 64), P(-20, 70), P(-40, 0)], k=.25)
    c.drawPath(moved(union(sh, oval(*P(4, 0), 46 * s, 46 * s)), shadow[0] * s, shadow[1] * s), fillp(C("#0a1418", 120)))
    if spear:
        b0, t0 = P(-60, 52), P(150, 40); spear_prop(c, *b0, *t0, 8 * s, "#4a3426", tip_len=46 * s)
    box(c, sh, col, INKB, 6 * s); c.save(); c.clipPath(sh, doAntiAlias=True); c.drawPath(moved(sh, -fx * 10 * s - 8 * s, -fy * 10 * s + 10 * s), fillp(C(STU_D))); c.restore()
    hx, hy = P(4, 0)
    box(c, oval(hx, hy, 40 * s, 40 * s), LACQ if helmet else "#2a2226", INKB, 6 * s)
    c.drawPath(oval(hx - 12 * s, hy - 14 * s, 14 * s, 8 * s), fillp(C("#8a90a8", 160)))
    fist = P(40, 46); c.drawCircle(*fist, 12 * s, fillp(C("#ffffff"))); c.drawCircle(*fist, 12 * s, strokep(INKB, 4 * s))
def b3(c):
    doodle.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#3e5650", "#2a3e3c")
    grass_tufts(c, 0, H, "#4e6a5c", n=260, seed=2, h=(14, 30), alpha=200); ground_strokes(c, 0, H, "#22342e", n=200, seed=4, wmin=10, wmax=40, alpha=160)
    CX, CY = 540, 760
    for (p0, p1, w_) in (((760, -60), (300, 1700), 170), ((-60, 560), (1140, 980), 150)):     # the crossroads: two paths of pale earth
        pth = smooth([p0, ((p0[0] + p1[0]) / 2 + 20, (p0[1] + p1[1]) / 2), p1], False)
        area = skia.Path(); strokep(INK, w_ * .8).getFillPath(pth, area)
        c.save(); c.clipPath(area, doAntiAlias=True); c.drawPaint(fillp(C("#4e5648")))
        ground_strokes(c, 0, H, "#5e6454", n=260, seed=int(w_), wmin=8, wmax=26, alpha=220); ground_strokes(c, 0, H, "#3a4238", n=200, seed=int(w_) + 1, wmin=6, wmax=20, alpha=200)
        for o in (-.18, .18): c.drawPath(moved(pth, o * w_, 0), strokep(C("#3a4036", 200), 7))     # cart ruts
        c.restore()
    # the lone figure on the hill path, top edge, with his long dawn shadow: mane, red headband knot, shoulders, two swords
    c.drawPath(smooth([(770, 250), (640, 470), (600, 520), (660, 480), (830, 270)], k=.2), fillp(C("#0a1418", 120)))
    top_musashi(c, 800, 230, .95, ang=110)
    # the pine crown (offset), the boy and the banner at its edge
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
    # the ring: about forty men, two loose ranks, spears pointing out
    r = random.Random(9); N = 0
    for (rad, n, off) in ((310, 24, 0), (395, 18, 7)):
        for k in range(n):
            a = 360 * k / n + off + r.uniform(-3, 3); rr = rad + r.uniform(-14, 14)
            x_, y_ = CX + rr * math.cos(math.radians(a)), CY + rr * .92 * math.sin(math.radians(a))
            if y_ > 1210: continue
            top_man(c, x_, y_, a + r.uniform(-8, 8), .82); N += 1
    gags.letter(c, "x DOZENS", 270, 1185, 74, fill="#f4ecd8", edge="#1a1418", ew=14, rot=-4)
    gags.letter(c, "x1", 950, 340, 84, fill="#f4ecd8", edge="#1a1418", ew=14, rot=6)
    return N
def cap_b3(): return [["DOZENS", "OF", "MEN"], ["AGAINST", "ONE", "GUY"]]

# ---------------------------------------------------------------- B4 "Musashi showed up early,": moonlit pine, alone, the crow asleep
def b4(c):
    doodle.LIGHT[0] = (0.0, -1.0)
    vgrad(c, (0, 0, W, 1040), "#0a1030", "#2a3866"); stars(c, 900, 70, 12, "#dfe6ff")
    sky_bands(c, 150, 900, ["#33406e", "#2a3664"], seed=6, n=8, alpha=160)
    glow(c, 540, 500, 560, "#9ab0e8", 120); c.drawCircle(540, 500, 250, fillp(C("#e4e8d4")))
    for (mx_, my_, mr) in ((470, 430, 60), (610, 560, 44), (500, 600, 30), (640, 420, 26)): c.drawCircle(mx_, my_, mr, fillp(C("#d0d6c6")))
    hills(c, 1010, "#1a2244", seed=5, hgt=120); c.drawRect(skia.Rect.MakeLTRB(0, 1000, W, H), fillp(C("#141a30")))
    road = poly([(470, 1000), (620, 1000), (1300, H), (-200, H)]); c.drawPath(road, fillp(C("#2a3048")))
    side = poly([(-60, 1060), (1140, 1110), (1140, 1190), (-60, 1150)]); c.drawPath(side, fillp(C("#262c44")))
    ground_strokes(c, 1010, 1300, "#3a4260", n=80, seed=3, alpha=200)
    for k in range(9): lantern_dot = (690 + k * 46, 1018 - k * 2); glow(c, *lantern_dot, 30, "#ff9a40", 180); c.drawCircle(*lantern_dot, 5, fillp(C("#ffc070")))  # far off: the school not yet come
    # the pine: trunk at the left, a long limb over the moon to the right where the crow sleeps
    pine_col = dict(col="#18223a", dark="#0a1020", lite_="#2a3a5a", trunk="#1a1a26", trunk_d="#0c0c14")
    BR = [((-20, -560), (300, -760), (640, -760), 240, 64), ((20, -620), (-60, -860), (-160, -940), 220, 64), ((-40, -400), (-160, -440), (-260, -340), 170, 54), ((40, -300), (220, -280), (340, -200), 150, 50)]
    perch = great_pine(c, 150, 1160, 1.0, tw=1.9, seed=5, rimc="#b8c8f0", rim_side=1, pads=BR, **pine_col)
    crow(c, 700, 398, .62, "sleep", face=-1)
    c.drawPath(smooth([(560, 404), (700, 398), (860, 390)], False), strokep(INKB, 22)); c.drawPath(smooth([(560, 404), (700, 398), (860, 390)], False), strokep(C("#1a1a26"), 12))
    crow(c, 700, 398, .62, "sleep", face=-1)
    rimmed(c, "musashi_r", 560, 570, 1.0, (0, -1), "#e8f0ff", d1=8, d2=20, view="34", face=1, pose="fold2", expr="stern", eyes="right", outer=(5, "#c8d8ff", .9), ground=("dirt", (0.15, -1)))
    M.foreground(c, "grass", col="#0a0e1c", seed=4)
def cap_b4(): return [["MUSASHI", "SHOWED"], ["UP", "EARLY"]]

# ---------------------------------------------------------------- B5 "hid,": only his eyes in a slit of first light
def b5(c):
    doodle.LIGHT[0] = (0.6, -0.3)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#070b0c")))
    hd = dict(M.CAST["musashi_r"]("front", 1)["head"]); hd.update(eyes="right", brows="angry", mouth="flat", marks=())
    s = 5.0; cx, cy = 540, 600 - 6 * s
    buf = layer(lambda cc: (cc.translate(cx, cy), cc.scale(s, s), doodle.draw_head(cc, yaw=0, pitch=0, **hd)))
    al = buf[:, :, 3:4].astype(np.float32) / 255
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    S0, S1 = 392, 690                                                    # the one strip of light: brows and eyes
    lit = np.clip(np.minimum(yy - S0, S1 - yy) / 26, 0, 1)                # feathered edges, not a ruler cut
    shade = np.array([58, 30, 18], np.float32)                             # BGR of the dark blue shade over everything else
    gold = np.array([120, 200, 255], np.float32)
    px = buf[:, :, :3].astype(np.float32)
    dark_part = px * .16 + shade * al * .84
    dark_part = np.where(yy > 760, px * .03, dark_part)                    # the lower face goes into the black of the roots
    lit_part = px * .78 + gold * al * .22
    buf[:, :, :3] = np.clip(lit * lit_part + (1 - lit) * dark_part, 0, 255).astype(np.uint8)
    # the red band keeps a little of its red in the shade; the mane's edge catches a thin cold rim
    put_layer(c, buf)
    band = layer(lambda cc: (cc.translate(cx, cy), cc.scale(s, s), cc.drawPath(inter(rect(-130, -62, 130, -40), oval(0, -2, 106, 104)), fillp(C("#a0202a")))))
    put_layer(c, band, .55)
    mane = layer(lambda cc: (cc.translate(cx, cy), cc.scale(s, s), doodle.draw_head(cc, yaw=0, pitch=0, **hd)))
    m = outer_rim(mane, (0, -1), 7, "#7a90c0", .8); m[460:, :, :] = 0; put_layer(c, m)
    for (x0, y0, a0, L_, sd) in ((-40, 250, 30, 200, 1), (1120, 260, 150, 200, 2), (-60, 1000, -16, 360, 3), (1140, 1040, 196, 360, 4), (200, 1160, -40, 300, 5), (900, 1160, 220, 300, 6), (540, 1180, -90, 220, 7)):
        needle_cluster(c, x0, y0, a0, L_, 1.0, seed=sd, rimc="#ffcf7a" if y0 < 700 else "#2e4a3a")
def cap_b5(): return [["HID"]]

# ---------------------------------------------------------------- B6 "and cut straight through": over his shoulder down a corridor through the ring
VP = (600, 545)
def b6(c):
    doodle.LIGHT[0] = (0.0, -1.0)
    HZ = 590
    vgrad(c, (0, 0, W, HZ), "#3a4a62", "#a8b0b8"); sky_bands(c, 200, 560, ["#5a6a80", "#8a94a4"], seed=3, n=10, alpha=170)
    glow(c, VP[0] + 40, HZ, 420, "#ffcf7a", 190)
    c.drawPath(oval(VP[0] + 40, HZ + 4, 120, 40), fillp(C("#fff0c0")))      # the sun's rim on the horizon
    hills(c, HZ + 10, "#3a465a", seed=2, hgt=70); hills(c, HZ + 26, "#2a3446", seed=6, hgt=40)
    vgrad(c, (0, HZ, W, H), "#4a5464", "#2a3240")
    path = poly([(VP[0] - 30, HZ), (VP[0] + 30, HZ), (1000, H), (-200, H)]); c.drawPath(path, fillp(C("#6a6e72")))
    ground_strokes(c, HZ + 10, H, "#3a4250", n=160, seed=5, alpha=200)
    great_pine(c, VP[0] + 70, HZ + 20, .36, col="#1a2430", dark="#0c1218", lite_="#2a3a44", trunk="#1a1a22", trunk_d="#0c0c12", seed=3, rimc="#ffcf7a", rim_side=-1)
    yoshioka_banner(c, VP[0] - 30, HZ + 30, .38)
    actor(c, "matashichiro", VP[0] + 10, HZ - 60, .3, view="front", face=-1, expr="neutral")
    # far ring on the horizon, frozen
    r = random.Random(6)
    for k in range(16):
        side_ = -1 if k % 2 else 1; x_ = VP[0] + side_ * (90 + (k // 2) * 52) + r.uniform(-10, 10); y_ = HZ - 50 + (k // 2) * 10
        if 60 < x_ < 1020: dark_actor(c, "student", x_, y_, .2 + k * .008, k=.5, tint=(40, 46, 60), view="34", face=-side_, pose="spear", hold="spear", expr="shock", opt=dict(n=k, helmet=k % 3 == 0))
    # the corridor of speed lines converging on the banner
    for k in range(40):
        a = math.radians(r.uniform(40, 150)); r0 = r.uniform(120, 260); r1 = 1500; ww = r.uniform(3, 10)
        p = poly([(VP[0] + r0 * math.cos(a), VP[1] + r0 * math.sin(a)), (VP[0] + r1 * math.cos(a - ww / 900), VP[1] + r1 * math.sin(a - ww / 900)), (VP[0] + r1 * math.cos(a + ww / 900), VP[1] + r1 * math.sin(a + ww / 900))])
        c.drawPath(p, fillp(C("#e8eef4", 120)))
    # mid men knocked outward, near men flung aside with blood (X eyes)
    rimmed(c, "student", 300, 720, .58, (0.6, -1), "#ffd9a0", view="34", face=1, pose="flail", expr="hit", stance="recoil", rot=-16, opt=dict(n=1))
    rimmed(c, "student", 840, 700, .56, (-0.6, -1), "#ffd9a0", view="34", face=-1, pose="flail", expr="hit", stance="recoil", rot=18, opt=dict(n=4, helmet=True))
    blood_splash(c, 340, 650, .55, -150, seed=3); blood_splash(c, 800, 640, .55, -30, seed=9)
    rimmed(c, "student", 235, 575, .9, (0.6, -1), "#ffd9a0", view="34", face=1, pose="flail", expr="hit", stance="recoil", rot=-28, opt=dict(n=2), hold=None)
    rimmed(c, "student", 855, 610, .9, (-0.6, -1), "#ffd9a0", view="34", face=-1, pose="flail", expr="hit", stance="recoil", rot=26, opt=dict(n=5, helmet=True))
    blood_splash(c, 270, 480, 1.0, -160, seed=6); blood_splash(c, 820, 520, 1.0, -20, seed=12)
    impact_star(c, 820, 700, 90, seed=5)
    # Musashi from behind, near, the sword out to the right in the follow-through, a white trail behind the blade
    trail = smooth([(330, 1000), (560, 720), (900, 560), (640, 800), (380, 1030)], k=.2); c.drawPath(trail, fillp(C("#ffffff", 215)))
    def mus(cc):
        actor(cc, "musashi_r", 330, 990, 1.8, view="back", face=1, pose="bk_left", rot=7, ground=False)
        draw_arm(cc, [(500, 1190), (640, 1040), (720, 880)], sleeve=INDIGO, hand="grip", w=118, hand_scale=1.6, hold=lambda c2, x, y, a: blade_draw(c2, x, y, -38, 300, "katana", 1.5))
    buf = layer(mus); rim(buf, (0.3, -1), 13, 30, "#ffe0a8"); put_layer(c, buf)
    # foreground: blurred spear shafts and legs at both edges
    fg = layer(lambda cc: (spear_prop(cc, -80, 1500, 300, -100, 34, "#3a2a20", tip=False), spear_prop(cc, 1180, 1700, 880, -60, 30, "#3a2a20", tip=False),
                           cc.drawPath(smooth([(-60, 1240), (90, 1290), (140, 1600), (110, 1960), (-60, 1960)], k=.15), fillp(C("#2a1e18"))),
                           cc.drawPath(smooth([(1140, 1240), (990, 1280), (950, 1600), (980, 1960), (1140, 1960)], k=.15), fillp(C("#2a1e18")))))
    put_layer(c, blur_layer(fg, 26, ang=20))
def cap_b6(): return [["AND", "CUT", "STRAIGHT"], ["THROUGH"]]

# ---------------------------------------------------------------- B6a: inside the ring, low: spears thrust from every side, he ducks under them with two swords
def b6a(c):
    doodle.LIGHT[0] = (-0.6, -1.0)
    HZ = 1180
    vgrad(c, (0, 0, W, HZ), "#2e3a54", "#b8a8a0"); sky_bands(c, 300, 1100, ["#5a6680", "#c09a8a", "#8a8ea0"], seed=11, n=12, alpha=170)
    glow(c, 200, HZ - 40, 600, "#ffc070", 200)
    c.drawRect(skia.Rect.MakeLTRB(0, HZ, W, H), fillp(C("#2e3440"))); ground_strokes(c, HZ, H, "#4a5260", n=120, seed=3, alpha=200)
    # the ring looming over him: men seen from below, dark against the sky, rim-lit from the dawn at the left
    for k, (x_, y_, s_, f_) in enumerate(((90, 520, 1.0, 1), (330, 400, .8, 1), (760, 400, .8, -1), (990, 520, 1.0, -1), (560, 330, .62, -1))):
        rimmed(c, "student", x_, y_, s_, (-0.8, -0.4), "#ffc070", dark=(.3, (22, 18, 30)), view="34", face=f_, pose="spear", expr="shout", opt=dict(n=k, helmet=k % 2 == 0))
    # spears thrust at him from every side; he ducks under the crossing shafts
    MX, MY = 540, 820
    for (x0, y0, x1, y1) in ((-80, 640, 700, 700), (1160, 600, 380, 690), (-60, 980, 600, 760), (1140, 1000, 470, 770), (200, -40, 520, 640), (900, -40, 600, 640)):
        spear_prop(c, x0, y0, x1, y1, 16, "#4a3426", tip_len=90)
    for (x_, y_, a_) in ((380, 690, 0), (690, 690, 0)): impact_star(c, x_, y_, 40, seed=x_)
    rimmed(c, "musashi_r", 400, 640, 1.0, (-0.8, -0.5), "#ffd090", d1=10, d2=24, view="34", face=1, pose="two_sw", stance="crouch", expr="grit", eyes="right",
           hold=wield("katana", 6, 360), hold_b=wield("wakizashi", -150, 300), opt=dict(swords=False), outer=(5, "#ffd090", .7), ground=("dirt", (-0.8, -0.5)))
    # dust kicked up at his feet, foreground spear shafts blurred at the frame edges
    for k in range(9): r_ = random.Random(k); c.drawPath(oval(MX - 260 + k * 60, 1190 - r_.uniform(0, 50), r_.uniform(30, 60), r_.uniform(16, 30)), fillp(C("#c8bcb0", 150)))
    fg = layer(lambda cc: (spear_prop(cc, -120, 300, 420, 560, 46, "#2a1e18"), spear_prop(cc, 1200, 360, 680, 590, 46, "#2a1e18"), spear_prop(cc, -120, 1180, 330, 900, 50, "#2a1e18"),
                           spear_prop(cc, 1200, 1240, 760, 920, 50, "#2a1e18"), spear_prop(cc, 120, -120, 400, 380, 40, "#2a1e18")))
    put_layer(c, blur_layer(fg, 22, ang=-30))
    c.drawRect(skia.Rect.MakeLTRB(0, 1260, W, H), fillp(C("#141820", 120)))
    # the near ground: a dropped spear, a knocked-off helmet and the legs of two ring men, out of focus
    spear_prop(c, 80, 1700, 1000, 1560, 18, "#3a2a20", tip_len=90)
    def near(cc):
        for x_, f_ in ((-30, 1), (1110, -1)):
            for dx in (0, 110 * f_):
                cc.drawPath(smooth([(x_ + dx - 70, 1500), (x_ + dx + 70, 1500), (x_ + dx + 80, 1960), (x_ + dx - 80, 1960)], k=.1), fillp(C("#2a1e18")))
            cc.drawPath(oval(x_ + 60 * f_, 1880, 150, 60), fillp(C("#1a1210")))
    put_layer(c, blur_layer(layer(near), 18, ang=90))
    hk = layer(lambda cc: (cc.translate(640, 1720), cc.rotate(-20), cc.drawPath(oval(0, 0, 110, 70), fillp(C("#2a1f1c"))), cc.drawPath(oval(0, 40, 150, 30), fillp(C("#2a1f1c")))))
    rim(hk, (-0.8, -0.5), 4, 10, "#ffc070"); put_layer(c, hk)
def cap_b6a(): return [["AND", "CUT"]]

# ---------------------------------------------------------------- B6b: straight down: the spiral of his two blades, the ring knocked outward like dominoes
def b6b(c):
    doodle.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#3e5650", "#2a3e3c")
    grass_tufts(c, 0, H, "#4e6a5c", n=240, seed=5, h=(14, 30), alpha=200); ground_strokes(c, 0, H, "#22342e", n=200, seed=6, wmin=10, wmax=40, alpha=160)
    CX, CY = 540, 700
    c.save(); c.clipPath(oval(CX, CY, 330, 330), doAntiAlias=True); c.drawPaint(fillp(C("#56604e"))); ground_strokes(c, CY - 340, CY + 340, "#6a6e5c", n=120, seed=8, wmin=8, wmax=24); c.restore()
    # the outer ring still standing, then the inner men down, each knocked outward (head away from him), dominoes
    r = random.Random(12)
    for k in range(20):
        a = 360 * k / 20 + 9; rr = 600
        x_, y_ = CX + rr * math.cos(math.radians(a)), CY + rr * math.sin(math.radians(a))
        if y_ < 1180: top_man(c, x_, y_, a + 180 + r.uniform(-20, 20), .82)
    for k in range(9):
        a = 360 * k / 9 + 20; rr = 400 + r.uniform(-20, 30); hx, hy = CX + rr * math.cos(math.radians(a)), CY + rr * math.sin(math.radians(a))
        if hy > 1150: continue
        blood_splash(c, hx + 40 * math.cos(math.radians(a)), hy + 40 * math.sin(math.radians(a)), .45, a, seed=k)
        actor(c, "student", hx, hy, .46, view="front", face=1, pose="flail", expr="hit", rot=a + 90, ground=False, opt=dict(n=k, helmet=k % 3 == 0, swords=False))
        bx, by = hx + 150 * math.cos(math.radians(a + 25)), hy + 150 * math.sin(math.radians(a + 25))
        spear_prop(c, bx, by, bx + 160 * math.cos(math.radians(a + 70)), by + 160 * math.sin(math.radians(a + 70)), 8, "#4a3426", tip_len=40)
    # the spiral blade trail and Musashi at its centre, two swords out
    pts = []
    for k in range(80):
        t = k / 79; th = math.radians(-90 + t * 600); rr = 90 + 260 * t; pts.append((CX + rr * math.cos(th), CY + rr * math.sin(th)))
    for w_, a_ in ((60, 120), (36, 235)):
        sp = smooth(pts, False); c.drawPath(sp, strokep(C("#ffffff", a_), w_))
    for k in range(0, 80, 8): x_, y_ = pts[k]; c.drawCircle(x_, y_, 6, fillp(C("#ffffff")))
    a = math.radians(-20); blade_draw(c, CX + 60 * math.cos(a), CY + 60 * math.sin(a), -20, 300, "katana", 1.0)
    blade_draw(c, CX - 70, CY + 20, 160, 220, "wakizashi", 1.0)
    top_musashi(c, CX, CY, 1.15, ang=-20, swords=None)
    for (x_, y_) in ((CX + 300, CY - 80), (CX - 280, CY + 60)): impact_star(c, x_, y_, 60, seed=int(x_))
def cap_b6b(): return [["STRAIGHT"]]

# ---------------------------------------------------------------- B6c: impact frame: flat sunrise orange, black silhouettes, one white slash through three men
def b6c(c):
    doodle.LIGHT[0] = (0.6, -1.0)
    vgrad(c, (0, 0, W, H), "#ff7a1e", "#ffb24a")
    c.drawCircle(760, 900, 360, fillp(C("#ffd27a")))
    speed_lines(c, 760, 760, r0=420, r1=1600, n=40, col="#fff0c0", a=110)
    def figs(cc):
        cc.drawPath(smooth([(-40, 1150), (300, 1130), (700, 1160), (1120, 1120), (1120, H + 20), (-40, H + 20)], k=.1), fillp(C("#000000")))
        for k in range(30): r_ = random.Random(k); x_ = r_.uniform(0, W); cc.drawPath(poly([(x_ - 10, 1150), (x_ + r_.uniform(-20, 20), 1150 - r_.uniform(40, 110)), (x_ + 10, 1150)]), fillp(C("#000000")))
        actor(cc, "student", 720, 330, .55, view="34", face=-1, pose="flail", expr="hit", stance="recoil", rot=34, opt=dict(n=1, helmet=True))
        actor(cc, "student", 950, 600, .55, view="34", face=-1, pose="flail", expr="hit", stance="recoil", rot=58, opt=dict(n=2))
        actor(cc, "student", 760, 880, .55, view="side", face=-1, pose="flail", expr="hit", stance="recoil", rot=-30, opt=dict(n=4))
        actor(cc, "musashi_r", 180, 700, .85, view="34", face=1, pose="cut_two", stance="stride", lean=10, expr="grit", hold=wield("katana", 22, 430), hold_b=wield("wakizashi", 200, 300), opt=dict(swords=False))
        for (x_, y_, a_) in ((790, 290, -40), (1010, 560, -10), (820, 840, -80)): blood_splash(cc, x_, y_, .7, a_, seed=x_)
        spear_prop(cc, 700, 260, 1000, 120, 14, "#000000", tip_len=70); spear_prop(cc, 860, 520, 1060, 400, 14, "#000000", tip_len=70)
    buf = layer(figs); darken(buf, 0, (12, 6, 4))
    put_layer(c, outer_rim(buf, (-0.6, -1), 6, "#fff2c0", 1.0)); put_layer(c, buf)
    sl = poly([(60, 1060), (1060, 280), (1068, 300), (80, 1080)]); c.drawPath(smooth([(40, 1080), (560, 680), (1080, 260), (1076, 290), (560, 712), (52, 1094)], k=.05), fillp(C("#ffffff")))
    c.drawPath(smooth([(10, 1110), (560, 690), (1100, 240)], False), strokep(C("#ffffff", 90), 30))
def cap_b6c(): return [["THROUGH"]]

# ---------------------------------------------------------------- B7 "to the leader.": the banner cut, falling toward the lens over the boy
def b7(c):
    doodle.LIGHT[0] = (0.4, -1.0)
    vgrad(c, (0, 0, W, H), "#4a5a72", "#9aa2ac"); sky_bands(c, 100, 1000, ["#6a7a90", "#8a94a4"], seed=8, n=12, alpha=160)
    glow(c, 760, 1100, 600, "#ffd08a", 150)
    great_pine(c, 980, 1500, 1.4, col="#1a2430", dark="#0c1218", lite_="#2a3a44", trunk="#1a1a22", trunk_d="#0c0c12", seed=9, rimc="#ffd08a", rim_side=-1)
    # the boy's helmet top under the banner (only the helmet: he is never shown hit)
    actor(c, "matashichiro", 700, 1160, 1.25, view="front", face=-1, expr="neutral")
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1120, W, H)); vgrad(c, (0, 1120, W, 1260), "#0c1016", "#06080c"); c.drawRect(skia.Rect.MakeLTRB(0, 1260, W, H), fillp(C("#06080c"))); c.restore()
    c.drawPath(smooth([(-40, 1130), (300, 1110), (700, 1134), (1120, 1106), (1120, 1160), (-40, 1180)], k=.1), fillp(C("#06080c")))
    r = random.Random(3)
    def low(cc):
        for k, (x_, y_) in enumerate(((90, 1250), (260, 1300), (880, 1270), (1010, 1240), (150, 1480), (940, 1500), (560, 1480))):
            stu_head(cc, x_, y_, .62, 0, n=k, eyes="dot", brows="angry", mouth="o", helmet=True, yaw=(-20, 10, -10, 20, -15, 15, 0)[k], shoulders=False)
            spear_prop(cc, x_ + 50, y_ + 200, x_ + 70, y_ - 240, 12, "#4a3426", tip_len=70)
        for (x0, y0, x1, y1, w_) in ((-60, 1620, 480, 1760, 120), (1140, 1600, 600, 1780, 130), (300, 1980, 520, 1700, 150), (760, 1980, 600, 1720, 110), (-60, 1860, 300, 1820, 90)):
            rt = smooth([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 40), (x1, y1)], False); cc.drawPath(rt, strokep(INKB, w_ + 16)); cc.drawPath(rt, strokep(C("#16161e"), w_))
        cc.drawPath(oval(540, 1800, 260, 120), fillp(C("#16161e")))
    buf = layer(low); darken(buf, .45, (14, 18, 26)); rim(buf, (0.3, -1), 5, 14, "#ffd08a"); put_layer(c, buf)
    # the banner: cut through the pole, the top with the crest tipping forward toward us
    yoshioka_banner(c, 430, 1160, 1.42, cut=270, lean=-17, fall=.55)
    for k in range(6): a = math.radians(-20 - k * 22); c.drawPath(oval(430 + 90 * math.cos(a) + k * 6, 776 + 70 * math.sin(a), 13, 6, rot=k * 30), fillp(C("#efd29a")))
    # the blade trail: a white crescent across the pole, Musashi's sword at its end, his arm from the left edge
    arc = smooth([(60, 1060), (380, 820), (760, 650), (1010, 600), (800, 700), (420, 900), (90, 1080)], k=.18)
    c.drawPath(arc, fillp(C("#ffffff", 235))); c.drawPath(arc, strokep(C("#d8e6ff"), 4))
    draw_arm(c, [(-160, 1040), (40, 1000), (170, 930)], sleeve=INDIGO, hand="grip", w=96, hand_scale=1.25, hold=lambda cc, x, y, a: blade_draw(cc, x, y, -14, 560, "katana", 1.2))
def cap_b7(): return [["TO", "THE", "LEADER"]]

# ---------------------------------------------------------------- B8 / B9: the reverse, he walks toward us; the ring frozen; then the sun breaks
def ring_bg(c, gold=False):
    doodle.LIGHT[0] = (0.2, -1.0)
    HZ = 800
    if gold:
        vgrad(c, (0, 0, W, HZ), "#4a5a86", "#ffc878"); sky_bands(c, 200, 760, ["#ff9a6a", "#ffd0a0", "#c08aa0"], seed=5, n=12, alpha=190)
        glow(c, 780, HZ - 10, 700, "#ffb050", 230); c.drawCircle(780, HZ - 4, 120, fillp(C("#fff1c0")))
        for k in range(14):
            a = math.radians(-180 + k * 13); c.drawPath(poly([(780, HZ), (780 + 1400 * math.cos(a - .025), HZ + 1400 * math.sin(a - .025)), (780 + 1400 * math.cos(a + .025), HZ + 1400 * math.sin(a + .025))]), fillp(C("#fff0c0", 40)))
    else:
        vgrad(c, (0, 0, W, HZ), "#3a4864", "#c4c4c2"); sky_bands(c, 200, 760, ["#5a6884", "#9aa0ac"], seed=5, n=12, alpha=170)
        glow(c, 780, HZ, 520, "#ffe0b0", 110)
    hills(c, HZ + 10, "#3a3e58" if gold else "#3a4458", seed=4, hgt=90); c.drawRect(skia.Rect.MakeLTRB(0, HZ, W, H), fillp(C("#4a4a50" if gold else "#40464e")))
    road = poly([(500, HZ), (640, HZ), (1250, H), (-170, H)]); c.drawPath(road, fillp(C("#7a7068" if gold else "#666a6e")))
    ground_strokes(c, HZ + 10, H, "#2e3036", n=150, seed=7, alpha=180); grass_tufts(c, HZ + 20, 1200, "#2a3430", n=40, seed=3, x0=-40, x1=300); grass_tufts(c, HZ + 20, 1200, "#2a3430", n=40, seed=4, x0=800, x1=1120)
    rc = "#ffcf7a" if gold else "#c8d4e0"
    BR = [((-20, -560), (-260, -700), (-480, -640), 220, 60), ((20, -620), (260, -760), (420, -700), 220, 60), ((0, -640), (40, -880), (-60, -960), 180, 60), ((-30, -380), (-230, -380), (-380, -300), 170, 50)]
    perch = great_pine(c, 720, HZ + 40, .62, col="#1a2430", dark="#0c1218", lite_="#2a3a44", trunk="#1a1a22", trunk_d="#0c0c12", seed=3, rimc=rc, rim_side=-1, pads=BR)
    c.save(); c.translate(560, HZ + 60); c.rotate(-8); yoshioka_banner(c, 0, 0, .5, cut=200, lean=-78, fall=0); c.restore()     # the cut banner lying by the pine
    return perch
FROZEN = [  # (x, head y, s, face, pose, hold, n, helmet) - frozen mid-move
    (170, 700, .42, 1, "spear_up", "spear", 0, True), (300, 690, .4, 1, "two_up", "katana", 1, False), (420, 700, .38, 1, "hands_up", None, 2, True),
    (860, 690, .4, -1, "spear", "spear", 3, True), (980, 700, .42, -1, "two_up", "katana", 4, False), (700, 690, .36, -1, "hands_up", None, 5, False),
]
NEAR = [  # the men nearest his path (fall in B9)
    (110, 820, .7, 1, "spear_up", "spear", 1, False), (300, 860, .62, 1, "guard", "katana", 2, True), (790, 860, .62, -1, "drop", None, 0, True), (960, 820, .7, -1, "two_up", "katana", 3, False),
]
def _hold(h):
    return {"katana": wield("katana", -60, 380), "spear": "spear", None: None}[h]
def b8(c, gold=False):
    perch = ring_bg(c, gold)
    px, py = 720 + 420 * .62 - 30, 800 + 40 - 700 * .62 + 6
    if not gold: crow(c, px, py, .4, "open", face=-1)
    for (x_, y_, s_, f_, p_, h_, n_, hel) in FROZEN:
        ground_at(c, "student", x_, y_, s_, ("dirt", (0.2, -1)), "under", view="34", face=f_, pose=p_, opt=dict(n=n_, helmet=hel))
        dark_actor(c, "student", x_, y_, s_, k=.62, tint=(50, 56, 70), view="34", face=f_, pose=p_, hold=_hold(h_), expr="shock", opt=dict(n=n_, helmet=hel))
    rc = "#ffcf7a" if gold else "#dfe8f0"
    for i, (x_, y_, s_, f_, p_, h_, n_, hel) in enumerate(NEAR):
        if gold:
            if i in (0, 3):                                              # tipping over rigid, X eyes
                rimmed(c, "student", x_ + f_ * -30, y_ + 70, s_, (0.2 * -f_, -1), rc, view="34", face=f_, pose="flail", expr="hit", stance="recoil", rot=-f_ * 34, opt=dict(n=n_, helmet=hel))
                blood_splash(c, x_ + 40 * f_, y_ + 20, .7, -90 - f_ * 60, seed=i + 3)
            else:                                                        # down on the road
                lx = 200 if f_ > 0 else 880; ly = 1150
                blood = oval(lx + f_ * 60, ly + 10, 170, 26); c.drawPath(blood, fillp(C(BLOOD_D))); c.drawPath(oval(lx + f_ * 50, ly + 4, 120, 16), fillp(C(BLOOD)))
                actor(c, "student", lx, ly, .55, view="side", face=-f_, stance="lie_back", expr="dead_x", at="feet", opt=dict(n=n_, helmet=hel, swords=False))
        else:
            rimmed(c, "student", x_, y_, s_, (0.2 * -f_, -1), rc, view="34", face=f_, pose=p_, hold=_hold(h_), expr="shock", opt=dict(n=n_, helmet=hel), ground=("dirt", (0.2, -1)))
    if not gold:                                                         # the spear sliding out of the open hand
        spear_prop(c, 770, 1120, 910, 640, 13, "#4a3426", tip_len=70)
        for k in range(3): c.drawLine(915 + k * 14, 600 - k * 10, 925 + k * 14, 570 - k * 10, strokep(C("#ffffff"), 4))
    if gold: crow(c, px + 20, py - 150, .42, "fly", face=1)
    step = (dict(K=(.16, .42), A=(.22, .80)), dict(K=(-.12, .5), A=(-.14, 1.0))) if not gold else (dict(K=(-.16, .42), A=(-.22, .80)), dict(K=(.12, .5), A=(.14, 1.0)))
    rimmed(c, "musashi_r", 540, 560, 1.8, (0.15, -1), rc, d1=14, d2=34 if gold else 26, view="front", face=1, pose="walk_sw", hold=katana_red(-78, 280), opt=dict(swords=False), expr="stern", eyes="dot",
           legs=step, hip=10 if not gold else -10, lean=2, rot=2 if not gold else -2, head_rot=-3 if gold else 2, outer=(6, rc, .8 if gold else .4), ground=("dirt", (0.2, -1)))
    # the ground in front of him: men he cut down on the way out, dropped spears, a helmet
    blood = oval(300, 1830, 300, 40); c.drawPath(blood, fillp(C(BLOOD_D))); c.drawPath(oval(260, 1822, 200, 24), fillp(C(BLOOD)))
    spear_prop(c, -40, 1700, 560, 1640, 14, "#4a3426", tip_len=80); spear_prop(c, 1120, 1880, 640, 1720, 14, "#4a3426", tip_len=80)
    rimmed(c, "student", 60, 1850, .62, (0.2, -1), rc, view="side", face=-1, stance="lie_back", expr="dead_x", at="feet", opt=dict(n=4, helmet=False, swords=False))
    blood2 = oval(860, 1700, 200, 30); c.drawPath(blood2, fillp(C(BLOOD_D)))
    rimmed(c, "student", 1050, 1690, .48, (-0.2, -1), rc, view="side", face=1, stance="lie_back", expr="dead_x", at="feet", opt=dict(n=2, helmet=True, swords=False))
    box(c, inter(oval(700, 1850, 70, 60), rect(600, 1700, 800, 1852)), LACQ, INKB, 8); c.drawPath(oval(680, 1810, 20, 10), fillp(C("#ffffff", 70)))
def b9(c): b8(c, gold=True)
def cap_b8(): return [["THEN"]]
def cap_b9(): return [["HE", "WALKED", "OUT"]]

FR = {1: (b1, "b_hot", cap_b1, ()), 2: (b2, "b_pre", cap_b2, ()), 3: (b3, "b_steel", cap_b3, ("ONE",)), 4: (b4, "b_moon", cap_b4, ()), 5: (b5, "b_steel", cap_b5, ()),
      6: (b6, "b_steel", cap_b6, ()), "6a": (b6a, "b_steel", cap_b6a, ()), "6b": (b6b, "b_steel", cap_b6b, ()), "6c": (b6c, "b_impact", cap_b6c, ()),
      7: (b7, "b_steel", cap_b7, ()), 8: (b8, "b_steel", cap_b8, ()), 9: (b9, "b_gold", cap_b9, ())}
ORDER = ["1", "2", "3", "4", "5", "6", "6a", "6b", "6c", "7", "8", "9"]
def sheet():
    fr = [(k, cv2.imread(os.path.join(OUT, "B%s.jpg" % k))) for k in ORDER]
    tw, th, g = 540, 960, 16; cols = 4
    S = np.full((3 * th + 4 * g, cols * tw + (cols + 1) * g, 3), 24, np.uint8)
    for i, (k, f) in enumerate(fr):
        if f is None: continue
        x = g + (i % cols) * (tw + g); y = g + (i // cols) * (th + g); S[y:y + th, x:x + tw] = cv2.resize(f, (tw, th), interpolation=cv2.INTER_AREA)
        cv2.putText(S, "B" + k, (x + 12, y + 44), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 3, cv2.LINE_AA)
    save("sheet_ambush.jpg", S)
    P = np.full((480 + 2 * g, 12 * 270 + 13 * g, 3), 24, np.uint8)                # phone thumbnails, 270 x 480
    for i, (k, f) in enumerate(fr):
        if f is not None: x = g + i * (270 + g); P[g:g + 480, x:x + 270] = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)
    save("sheet_ambush_phone.jpg", P)
if __name__ == "__main__":
    args = sys.argv[1:] or ["b" + k for k in ORDER] + ["sheet"]
    for a in args:
        if a == "sheet": sheet(); print("sheet"); continue
        k = a[1:]; fn, sid, cp, hot = FR[int(k) if k.isdigit() else k]; save("B%s.jpg" % k, frame(sid, fn, cp(), hot)); print("B" + k)
