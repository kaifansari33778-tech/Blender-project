"""Dead Life: the seven sample stills for the user's approval (1080 x 1920, graded, no captions; only the time tags in 3/4/5).
Run: python deadlife_samples.py [1 2 ... 7 sheet]   (no argument = everything). Output: agents/artist/work/dead_life/samples/"""
import os, sys, math, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from deadlife import *
import deadlife as DL

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "dead_life", "samples"); os.makedirs(OUT, exist_ok=True)
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "video", "emuwar", "build", "grade.py")
_s = importlib.util.spec_from_file_location("emuwar_grade_dl", os.path.abspath(_p)); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
HARD = dict(ao=.03)
G.SHOT.update({
    "dl1": dict(G.BASE, gamma=1.0, sat=1.04, con=.12, mood=(-.02, -.004, .03), vig=.2, bot=.12, **HARD),       # night plaza: cool, one warm spotlight
    "dl2": dict(G.MORNING, gamma=1.02, sat=.9, rays=.08, ray_side=1, mood=(-.012, .004, .02), **HARD),           # funeral: soft cool window light
    "dl3": dict(G.MORNING, gamma=1.04, sat=.94, rays=.06, ray_side=1, mood=(-.004, .006, .012), **HARD),
    "dl4": dict(G.OFFICE, gamma=1.04, sat=.96, mood=(-.012, .01, .01), **HARD),                                  # office: flat fluorescent
    "dl5": dict(G.LAMP, gamma=1.0, sat=.96, mood=(.03, .008, -.03), **HARD),                                     # cafe at night: warm lamps, blue window
    "dl6": dict(G.BASE, gamma=1.0, sat=.96, mood=(-.01, 0, .02), **HARD),                                        # bedroom, evening lamp
    "dl7": dict(G.DUSK, gamma=1.08, sat=1.04, rays=.14, ray_side=1, **HARD),                                     # sunrise street
})

def render(sid, draw):
    buf = np.zeros((H, W, 4), np.uint8); surf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); c = surf.getCanvas()
    c.clear(C("#000000")); post = draw(c)
    G.apply(buf, sid)
    if post: post(c)                                                    # overlays after the grade (time tags)
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)

# ============================================================ 1. the hook: high angle, YOU in the spotlight, the crowd judging
def s1(c):
    doodle.LIGHT[0] = (0.0, -1.0)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#1e1c30")))
    VX, VY = 540, -1400                                                 # the floor seen from above: its lines run to a point far above the frame
    rows = [0]; y = 0
    while y < H + 200: y += 60 + y * .09; rows.append(y)
    for j in range(len(rows) - 1):
        for i in range(-16, 17):
            x0 = 540 + i * 150; f = lambda X, Y: VX + (X - VX) * (Y - VY) / (H - VY)
            q = poly([(f(x0, rows[j]), rows[j]), (f(x0 + 150, rows[j]), rows[j]), (f(x0 + 150, rows[j + 1]), rows[j + 1]), (f(x0, rows[j + 1]), rows[j + 1])])
            c.drawPath(q, fillp(C("#2a2840" if (i + j) % 2 else "#24233a")))
    for i in range(-16, 18): x0 = 540 + i * 150; hand_line(c, VX + (x0 - VX) * (0 - VY) / (H - VY), 0, x0, H, C("#16142a"), 5)
    for y_ in rows: hand_line(c, -20, y_, W + 20, y_, C("#16142a"), 5)
    # the spotlight pool and its cone
    c.drawPath(oval(540, 1190, 330, 120), fillp(C("#f8d890", 60)))
    glow(c, 540, 1180, 420, "#ffd88a", 150); glow(c, 540, 1190, 220, "#fff0c8", 120)
    beam(c, [(380, -40), (700, -40), (860, 1220), (220, 1220)], "#fff0c8", 34, 30)
    vignette(c, 120, "#08061a")
    # the far row (top): leaning in, judging, phones up
    far = ((190, 280, .66, 1, "front", "judge", 0, "phone_up"), (370, 225, .64, 1, "34", "side_eye", 1, None), (560, 200, .62, -1, "front", "sneer", 2, "phone_up"),
           (750, 230, .64, -1, "34", "disgust", 3, None), (900, 285, .66, -1, "front", "suspicious", 4, "phone_up"))
    for (x, y, s, f, v, e, n, p) in far:
        buf = fig("crowd", x, y, s, view=v, face=f, expr=e, opt=dict(n=n), pose=p or "hug_self", hold=phone(dy=-60) if p else None, stance="lean_in", lean=-6)
        put(c, outer_glow(buf, "#5a6aff", 10, .25)); put(c, buf)
        if p: glow(c, x + (88 if f > 0 else -88) * s * 1.2, y + 20 * s, 150 * s, "#9fd8ff", 110)
    # the side rows
    sides = ((195, 610, .84, 1, "34", "side_eye", 5, "phone_up"), (905, 590, .84, -1, "34", "judge", 6, "phone_up"), (200, 990, .9, 1, "34", "gawk", 7, "phone_up"), (885, 1000, .92, -1, "34", "sneer", 1, "phone_up"))
    def side_fig(x, y, s, f, v, e, n, p):
        buf = fig("crowd", x, y, s, view=v, face=f, expr=e, opt=dict(n=n), pose=p, hold=phone(dy=-60), stance="lean_in")
        plant(c, buf, 0.0, a_cast=90); glow(c, x + 120 * f * s, y - 10, 170 * s, "#9fd8ff", 90)
    for sd in sides[:2]: side_fig(*sd)
    # YOU: hunched in the pool of light, sweating, eyes up at them
    you = fig("you", 540, 660, .95, view="front", face=1, pose="clutch", stance="slump", expr="anxious", pitch=-6)
    rim(you, (0, -1), 7, 17, "#fff3d0"); rim(you, (-1, -.2), 7, 13, "#ffe2a0", .8); rim(you, (1, -.2), 7, 13, "#ffe2a0", .8)
    put(c, outer_glow(you, "#ffe6a8", 22, .7)); plant(c, you, 0.0, a_cast=150, cast=(1.0, .2))
    gags.reaction_fx(c, 540, 620, .95, "drops", side=1)
    for sd in sides[2:]: side_fig(*sd)
    # the near row: backs of heads and phones held up, filming him (their screens show him, REC)
    for (x, s, f, n) in ((150, 1.45, 1, 0), (930, 1.5, -1, 4)):
        buf = fig("crowd", x, 1660, s, view="back", face=f, opt=dict(n=n), pose="phone_up", hold=phone(screen=True, dy=-96, s=1.25))
        put(c, buf)
    return None

# ============================================================ 2. the funeral: three-quarter room, the photo on the easel, the closed coffin, mourners crying
def s2(c):
    P = funeral_room(c, "34")
    flower_stand(c, 120, 1050, .75, seed=3)
    coffin(c, 140, 560, 1050, h=120, top=36)
    lily_spray(c, 350, 880, .85, seed=5, w=1.3)
    easel(c, 830, 1080, .85); you_portrait(c, 830, 720, 250, 320, tilt=0)
    doodle.LIGHT[0] = (0.8, -0.6)
    plant(c, fig("mourner", 620, 800, .7, view="34", face=-1, expr="grief", opt=dict(n=1), pose="hug_self"), 0.8, a_cast=110)
    plant(c, fig("mourner", 240, 960, 1.0, view="34", face=1, expr="sad", opt=dict(n=2), pose="hug_self", head_rot=10, pitch=6), 0.8, a_cast=120)
    plant(c, fig("mourner", 830, 980, 1.0, view="34", face=-1, expr="sob", opt=dict(n=0), pose="tissue", hold=tissue()), 0.8, a_cast=120)
    chair_row(c, 1700)

def chair_row(c, y, xs=(-60, 290, 640, 990), col="#3a2418", seat="#6a2a3a"):
    """a near row of funeral-home chairs seen from behind: wooden backs with padded wine panels"""
    for x in xs:
        bk = rect(x - 130, y, x + 130, y + 300, 26); box(c, bk, col, INKB, 9)
        pn = rect(x - 100, y + 30, x + 100, y + 280, 18); box(c, pn, seat, INKB, 6); c.drawPath(minus(pn, moved(pn, -22, -16)), fillp(C("#1c1030", 80)))
        c.drawPath(smooth([(x - 120, y + 10), (x, y + 2), (x + 120, y + 10)], False), strokep(C("#ffe8c0", 120), 6))

# ============================================================ 3. one hour later: the uncle at the food table, the room glancing at him
def food_table(c, x0, x1, y):
    table(c, x0, x1, y, depth=110, col="#8c5c40", cloth="#f4f1ea", drop=300)
    for k, (fx, kind) in enumerate(((x0 + 70, "sand"), (x0 + 230, "cake"), (x0 + 370, "urn"))):
        if kind == "sand":
            c.drawPath(oval(fx, y - 50, 80, 18), strokep(INKB, 7)); c.drawPath(oval(fx, y - 50, 80, 18), fillp(C("#d8d4dc")))
            c.drawPath(poly([(fx - 40, y - 54), (fx + 30, y - 54), (fx - 6, y - 92)]), fillp(C("#f2d9a0"))); c.drawPath(poly([(fx - 40, y - 54), (fx + 30, y - 54), (fx - 6, y - 92)]), strokep(INKB, 4))
        elif kind == "cake":
            ck = poly([(fx - 60, y - 50), (fx + 20, y - 50), (fx + 20, y - 110), (fx - 60, y - 110)]); box(c, ck, "#f4e0c0", INKB, 6); c.drawRect(skia.Rect.MakeLTRB(fx - 60, y - 84, fx + 20, y - 76), fillp(C("#7a3a2a")))
            c.drawPath(oval(fx - 20, y - 50, 80, 14), strokep(INKB, 5))
        else:
            box(c, rect(fx - 40, y - 200, fx + 40, y - 50, 14), "#c8ccd4", INKB, 7); box(c, rect(fx - 50, y - 216, fx + 50, y - 196, 6), "#8a8e98", INKB, 6); c.drawLine(fx + 40, y - 100, fx + 62, y - 100, strokep(INKB, 9))
            for k2 in range(3): box(c, rect(fx - 120 + k2 * 30, y - 86, fx - 98 + k2 * 30, y - 52, 4), "#ffffff", INKB, 4)
def crumbs(c, x, y, s=1.0, seed=2):
    r = random.Random(seed)
    for k in range(9): px, py = x + r.uniform(-60, 60) * s, y + r.uniform(-10, 70) * s; c.drawPath(oval(px, py, 6 * s, 4 * s), fillp(C("#e8c890"))); c.drawPath(oval(px, py, 6 * s, 4 * s), strokep(INKB, 2))
def near_table(c, y=1400, col="#f4f1ea"):
    """the buffet table close to the lens: a white cloth top running across the frame, picked-over platters (he got there first)"""
    top = poly([(-40, y), (W + 40, y - 30), (W + 40, y + 200), (-40, y + 230)]); box(c, top, col, INKB, 9)
    c.drawPath(poly([(-40, y + 230), (W + 40, y + 200), (W + 40, H + 10), (-40, H + 10)]), fillp(C("#c8c0b8"))); vgrad(c, (0, y + 420, W, H), "#c8c0b8", "#6a5a60"); hand_line(c, -40, y + 230, W + 40, y + 200, INKB, 9)
    for k in range(6): x_ = 80 + k * 190; c.drawPath(poly([(x_ - 6, y + 236), (x_ + 40, H), (x_ - 40, H)]), fillp(C("#1c1030", 40))); ink_line(c, [(x_, y + 240), (x_ + 10, H)], 6, C("#9a9098"))
    for (px, py, rx, kind) in ((230, y + 100, 150, "crumbs"), (620, y + 80, 170, "one"), (930, y + 70, 110, "cups")):
        if kind == "cups":
            for k in range(3): box(c, rect(px - 70 + k * 50, py - 50, px - 34 + k * 50, py + 10, 6), "#ffffff", INKB, 5)
            continue
        pl = oval(px, py, rx, rx * .26); c.drawPath(moved(pl, 0, 10), fillp(C("#1a1020", 60))); box(c, pl, "#c8ccd8", INKB, 7); c.drawPath(oval(px, py - 4, rx * .8, rx * .18), strokep(C("#a8acb8"), 4))
        if kind == "one": c.save(); c.translate(px + 20, py - 8); c.scale(.9, .6); c.drawPath(poly([(-50, 26), (50, 26), (10, -34)]), fillp(C("#f2d9a0"))); c.drawPath(poly([(-50, 26), (50, 26), (10, -34)]), strokep(INKB, 6)); c.restore()
        crumbs(c, px - 30, py - 30, 1.0, seed=int(px))
def s3(c):
    P = funeral_room(c, "side")
    coffin(c, 700, 1060, 1090, h=80, top=24, stand=120); lily_spray(c, 880, 865, .5, seed=8, w=1.2)
    easel(c, 730, 1090, .55); you_portrait(c, 730, 860, 150, 190)
    doodle.LIGHT[0] = (0.8, -0.6)
    plant(c, fig("mourner", 140, 740, .62, view="34", face=1, expr="side_eye", opt=dict(n=3), pose="glance"), 0.8)
    plant(c, fig("mourner", 960, 760, .6, view="34", face=-1, expr="judge", opt=dict(n=1), pose="hug_self"), 0.8)
    plant(c, fig("uncle", 380, 560, 1.08, view="34", face=1, expr="stuffed", pose="eat", hold=plate_hold(.95), hold_b=sandwich(dx=10, dy=-30, ang=-50)), 0.8, a_cast=130)
    crumbs(c, 490, 660, 1.0)
    near_table(c)
    def post(c): time_tag(c, "1 HOUR LATER", 540, 150, 1.0)
    return post

# ============================================================ 4. one week later: the office from desk height; the new guy spins in YOUR chair, YOUR box in the bin
def office_chair(c, x, seat_y, s=1.0, col="#2e3238"):
    c.save(); c.translate(x, seat_y); c.scale(s, s)
    c.drawLine(0, 30, 0, 210, strokep(INKB, 30)); c.drawLine(0, 30, 0, 210, strokep(C("#8a8e98"), 16))
    for a in (-160, -110, -60, -20, 30):
        ex = math.cos(math.radians(a + 90)) * 150; c.drawLine(0, 210, ex, 236, strokep(INKB, 26)); c.drawLine(0, 210, ex, 236, strokep(C(col), 14)); c.drawCircle(ex, 250, 18, fillp(C("#1a1c20"))); c.drawCircle(ex, 250, 18, strokep(INKB, 5))
    box(c, rect(-150, -10, 150, 40, 18), col, INKB, 8)
    c.restore()
def bin_box(c, x, y, s=1.0):
    """the bin with YOU's cardboard box tipped into it: the mug, the drooping plant and his framed photo sticking out"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.translate(0, 70)
    you_portrait(c, -10, -300, 150, 120, frame="#c8a060", ribbon=False, tilt=-16)
    mug_prop(c, 80, -250, .9); plant_prop(c, -110, -240, .8, droop=.8)
    bx = poly([(-150, -240), (150, -220), (134, -130), (-142, -140)]); box(c, bx, "#c89a5a", INKB, 7); c.drawPath(poly([(-150, -240), (-200, -300), (-100, -280), (-60, -232)]), fillp(C("#d8aa6a"))); c.drawPath(poly([(-150, -240), (-200, -300), (-100, -280), (-60, -232)]), strokep(INKB, 6))
    c.restore()
    b = poly([(x - 150 * s, y - 170 * s), (x + 150 * s, y - 170 * s), (x + 118 * s, y), (x - 118 * s, y)]); box(c, b, "#3a4250", INKB, 8)
    for k in range(-3, 4): c.drawLine(x + k * 36 * s, y - 160 * s, x + k * 29 * s, y - 10 * s, strokep(C("#2a303c"), 6))
    c.drawPath(rect(x - 160 * s, y - 186 * s, x + 160 * s, y - 160 * s, 6), fillp(C("#4a5262"))); c.drawPath(rect(x - 160 * s, y - 186 * s, x + 160 * s, y - 160 * s, 6), strokep(INKB, 6))
def s4(c):
    P = office(c)
    box(c, rect(560, 900, 1100, 1010, 6), "#e8e4dc", INKB, 7)             # his old desk at the right, the monitor on it
    box(c, rect(760, 660, 1000, 860, 10), "#2a2e36", INKB, 8); c.drawRect(skia.Rect.MakeLTRB(776, 676, 984, 844), fillp(C("#9ac8f0"))); box(c, rect(860, 860, 900, 905, 3), "#4a4e58", INKB, 5)
    gags.letter(c, "WELCOME!", 880, 780, 34, fill="#ffffff", edge="#2a4a8a", ew=5, drop=False)
    doodle.LIGHT[0] = (-0.3, -1.0)
    k = .98 * 1.0; hy = 520; seat = hy + 364 * k
    nb = layer(lambda cc: MS.at_head(cc, "newbie", 560, hy, 1.0, view="front", face=1, pose="spin", stance="sit", expr="beaming", rot=-8, ground=False))
    box(c, rect(430, 600, 650, 900, 60), "#2e3238", INKB, 9); c.drawLine(560, 890, 600, 960, strokep(INKB, 26)); c.drawLine(560, 890, 600, 960, strokep(C("#8a8e98"), 12))
    seat = 960; office_chair(c, 610, seat, 1.0)
    for r_, a0 in ((330, 200), (390, 210)):                               # the spin: motion arcs round the chair
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(560 - r_, seat - 60 - r_ * .3, 560 + r_, seat - 60 + r_ * .3), a0, 130); c.drawPath(arc, strokep(C("#ffffff", 200), 12)); c.drawPath(arc, strokep(INKB, 3))
    put(c, nb)
    office_chair(c, 560, seat - 10, 1.0) if False else None
    gags.reaction_fx(c, 560, hy, 1.0, "sparkles", side=1)
    c.drawPath(oval(560, seat + 255, 230, 30), fillp(C("#1a1020", 120)))
    bin_box(c, 200, 1230, .95); c.drawPath(oval(200, 1236, 150, 20), fillp(C("#1a1020", 140)))
    # the edge of the desk at the bottom: we are at desk height
    c.drawPath(poly([(-20, 1560), (W + 20, 1500), (W + 20, H + 10), (-20, H + 10)]), fillp(C("#d8d2c4"))); c.drawPath(poly([(-20, 1560), (W + 20, 1500)], False), strokep(INKB, 9))
    box(c, rect(140, 1590, 560, 1700, 10), "#3a3e48", INKB, 7)
    for kx in range(9):
        for ky in range(2): c.drawPath(rect(160 + kx * 44, 1606 + ky * 44, 196 + kx * 44, 1640 + ky * 44, 5), fillp(C("#5a5e68")))
    for (nx, ny, col) in ((700, 1620, "#ffe86a"), (820, 1600, "#ff9ab8"), (760, 1720, "#9ae8ff")): r_ = poly([(nx, ny), (nx + 100, ny - 6), (nx + 104, ny + 70), (nx + 4, ny + 76)]); box(c, r_, col, INKB, 5)
    def post(c): time_tag(c, "1 WEEK LATER", 540, 150, 1.0, col="#7fd0ff")
    return post

# ============================================================ 5. one month later: the cafe at night, over the empty chair
def s5(c):
    P = cafe(c)
    doodle.LIGHT[0] = (0.0, -1.0)
    for (who, x, hy, s, f, v, e, pose, n) in (("friend", 270, 660, .82, 1, "34", "giggle", "laugh_back", 1), ("friend", 810, 660, .84, -1, "34", "howl", "laugh_point", 2), ("friend", 540, 600, .9, 1, "front", "howl", "laugh_slap", 0)):
        put(c, layer(lambda cc, who=who, x=x, hy=hy, s=s, f=f, v=v, e=e, pose=pose, n=n: MS.at_head(cc, who, x, hy, s, view=v, face=f, expr=e, pose=pose, stance="sit", opt=dict(n=n), ground=False)))
    for (x, y) in ((360, 640), (720, 600)): pass
    # the table top over their laps, cups and plates
    top = oval(540, 1090, 520, 110); c.drawPath(moved(top, 0, 28), fillp(C("#2a160e"))); box(c, top, "#a8703e", INKB, 9); c.drawPath(oval(540, 1080, 470, 84), strokep(C("#c8905a"), 6))
    for (cx_, cy_, col) in ((300, 1060, "#f4f1ea"), (560, 1040, "#e84a3a"), (790, 1070, "#f4f1ea")): mug_prop(c, cx_, cy_ - 30, .7, col=col, band="#2e4a3a")
    c.drawPath(oval(430, 1110, 70, 18), fillp(C("#f4f1ea"))); c.drawPath(oval(430, 1110, 70, 18), strokep(INKB, 5))
    mug_prop(c, 560, 1150, .75, col="#f4f1ea", band=MUSTARD)                   # the empty place: an untouched cup in his colour
    for (k_, sg) in ((0, 1), (1, -1)): gags.reaction_fx(c, (270, 810)[k_], 660, .82, "tear", side=sg)
    # the empty chair: its bentwood back big in the near foreground, to the left (we look over it)
    c.save(); c.translate(-170, 0)
    ch = smooth([(150, 1960), (130, 1560), (200, 1470), (540, 1450), (860, 1480), (920, 1560), (900, 1960)], k=.12)
    inner = smooth([(230, 1960), (220, 1600), (270, 1540), (540, 1525), (790, 1550), (830, 1610), (820, 1960)], k=.12)
    rail = minus(ch, inner); wd, wdd = "#9a6238", "#6a3e22"
    c.drawPath(rail, strokep(INKB, 12)); c.drawPath(rail, fillp(C(wd))); c.save(); c.clipPath(rail, doAntiAlias=True); c.drawPath(moved(rail, 0, 22), fillp(C(wdd))); c.restore()
    for xx in (380, 540, 700): sp = rect(xx - 18, 1520, xx + 18, 1960, 8); c.drawPath(sp, strokep(INKB, 10)); c.drawPath(sp, fillp(C(wd))); c.drawRect(skia.Rect.MakeLTRB(xx + 4, 1520, xx + 18, 1960), fillp(C(wdd)))
    c.drawPath(rail, strokep(INKB, 7)); c.drawPath(smooth([(200, 1478), (540, 1458), (860, 1488)], False), strokep(C("#ffd890", 230), 7))
    c.restore()
    def post(c): time_tag(c, "1 MONTH LATER", 540, 150, 1.0, col="#ff8ac0")
    return post

# ============================================================ 6. the clothes he never wore: back view at the mirror, the jacket held up, staring faces in the glass
def jacket_prop(c, x, y, s=1.0, hanger=True):
    """THE JACKET on a hanger, flat: the hook at (x, y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if hanger: c.drawPath(smooth([(0, 40), (0, 10), (14, -6), (0, -22), (-12, -10)], False), strokep(INKB, 9)); c.drawPath(smooth([(-130, 86), (0, 40), (130, 86)], False), strokep(INKB, 10))
    body = smooth([(-120, 70), (-60, 50), (0, 60), (60, 50), (120, 70), (190, 260), (150, 290), (120, 200), (124, 380), (-124, 380), (-120, 200), (-150, 290), (-190, 260)], k=.08)
    c.drawPath(body, strokep(INKB, 12)); c.drawPath(body, fillp(C(PINK)))
    c.save(); c.clipPath(body, doAntiAlias=True); rnd = random.Random(2)
    for row in range(6):
        for k in range(-3, 4):
            bx_, by_ = k * 58 + (29 if row % 2 else 0), 100 + row * 50; bp = poly([(bx_, by_ - 24), (bx_ + 11, by_ - 24), (bx_ + 3, by_ - 5), (bx_ + 13, by_ - 5), (bx_ - 6, by_ + 27), (bx_ - 2, by_ + 5), (bx_ - 11, by_ + 5)])
            c.drawPath(bp, fillp(C(BOLT))); c.drawPath(bp, strokep(INKB, 2.5))
    c.drawRect(skia.Rect.MakeLTRB(-200, 350, 200, 390), fillp(C(TEAL))); c.drawPath(minus(body, moved(body, -26, 0)), fillp(C("#1c1030", 60))); c.restore()
    c.drawLine(0, 64, 0, 380, strokep(INKB, 6)); c.drawPath(body, strokep(INKB, 6))
    c.restore()
def s6(c):
    P = bedroom(c)
    MX0, MY0, MX1, MY1 = 520, 200, 1000, 1240                            # the tall standing mirror
    fr = rect(MX0, MY0, MX1, MY1, 30); c.drawPath(fr, strokep(INKB, 50)); c.drawPath(fr, strokep(C("#c8955a"), 34))
    gl = rect(MX0 + 18, MY0 + 18, MX1 - 18, MY1 - 18, 18)
    def reflect(cc):
        vgrad(cc, (MX0, MY0, MX1, MY1), "#5a7680", "#7a5a4a")             # the room behind him, in the glass
        cc.drawRect(skia.Rect.MakeLTRB(MX0, 1050, MX1, MY1), fillp(C("#7a4e32")))
        glow(cc, 940, 980, 300, "#ffc670", 150)
        doodle.LIGHT[0] = (0.9, -0.5)
        for k, (gx, gy, gs, e) in enumerate(((620, 400, .42, "gawk"), (900, 360, .4, "judge"), (610, 800, .38, "sneer"), (920, 760, .4, "shock"), (760, 290, .34, "side_eye"))):
            gh = layer(lambda c3, gx=gx, gy=gy, gs=gs, e=e, k=k: gags.reaction_head(c3, gx, gy, gs, e if e in gags.REACTIONS else "deadpan", head=dict(hair=("short", "bob", "curls", "long", "tuft")[k], hair_col="dark")) if e in gags.REACTIONS else actor(c3, "crowd", gx, gy, gs, view="front", expr=e, opt=dict(n=k), ground=False, pose="hug_self"))
            darken(gh, .75, (60, 90, 140)); put(cc, gh, .5)
        you_r = fig("you", 760, 430, .78, view="front", face=-1, expr="hesitant", eyes="left", pose="clutch")
        plant(cc, you_r, 0.9, a_cast=90)
        jacket_prop(cc, 760, 500, .74, hanger=True)
        for sx in (-1, 1): MS.draw_hand(cc, 760 + sx * 92, 560, sx * 20, "grip", flip=sx < 0, scale=.66)
        cc.drawPath(poly([(MX0, MY0 + 200), (MX0 + 160, MY0), (MX0 + 230, MY0), (MX0, MY0 + 330)]), fillp(C("#ffffff", 40)))
        cc.drawPath(poly([(MX1 - 60, MY1), (MX1, MY1 - 90), (MX1, MY1 - 20), (MX1 - 20, MY1)]), fillp(C("#ffffff", 40)))
    c.save(); c.clipPath(gl, doAntiAlias=True); reflect(c); c.restore(); c.drawPath(gl, strokep(INKB, 6))
    for lx in (MX0 + 40, MX1 - 40): c.drawLine(lx, MY1, lx - 20 if lx < 700 else lx + 20, MY1 + 60, strokep(INKB, 20)); c.drawLine(lx, MY1, lx - 20 if lx < 700 else lx + 20, MY1 + 60, strokep(C("#c8955a"), 10))
    c.drawPath(oval(760, MY1 + 64, 280, 18), fillp(C("#1a1020", 120)))
    # YOU from behind, the jacket held up in front of him (its sleeves and the hanger hook show past him)
    doodle.LIGHT[0] = (-0.9, -0.5)
    # the floor in front: a rug, his pile of safe clothes (all the same plain hoodies), his sneakers
    c.drawPath(oval(470, 1640, 430, 150), fillp(C("#3a5a6a"))); c.drawPath(oval(470, 1640, 430, 150), strokep(INKB, 8)); c.drawPath(oval(470, 1640, 360, 110), strokep(C("#e8d8b0"), 8))
    for k, col in enumerate(("#8a8a94", MUSTARD, "#5a5e6a", "#8a8a94", MUSTARD)):
        fy = 1700 - k * 44; fp = rect(700 - k * 6, fy, 960 - k * 4, fy + 46, 14); c.drawPath(fp, strokep(INKB, 8)); c.drawPath(fp, fillp(C(col))); c.drawLine(720 - k * 6, fy + 24, 940, fy + 24, strokep(shade_of(col, .7), 4))
    for (sx_, sy_) in ((210, 1660), (300, 1690)): sp_ = shoe_path(sx_, sy_, 1); c.drawPath(sp_, strokep(INKB, 9)); c.drawPath(sp_, fillp(C(SNEAK))); c.drawRect(skia.Rect.MakeLTRB(sx_ - 26, sy_ - 8, sx_ + 58, sy_), fillp(C("#c8c4d4")))
    # YOU in profile at the mirror: the jacket held out on its hanger at arm's length, not daring to put it on
    me = fig("you", 300, 560, 1.12, view="side", face=1, pose="offer", expr="hesitant", eyes="right")
    MS.HAND_LOG.clear(); fig("you", 300, 560, 1.12, view="side", face=1, pose="offer", expr="hesitant", eyes="right"); hx_, hy_, _ = MS.HAND_LOG[-1]; MS.HAND_LOG.clear()
    rim(me, (-1, -.3), 7, 15, "#ffd890", .9)
    jacket_prop(c, hx_ + 8, hy_ - 30, .92)
    plant(c, me, -0.9, a_cast=130)
    gags.reaction_fx(c, 760, 430, .78, "drop", side=1); gags.reaction_fx(c, 300, 560, 1.12, "drops", side=1)

# ============================================================ 7. so wear it: the hero walks out at sunrise in the jacket, low camera, nobody even looks
def s7(c):
    P = street(c)
    doodle.LIGHT[0] = (0.0, -1.0)
    # the risen sun sits right behind him: a big disc that shows round his torso and under his arms, with long rays
    for k in range(14):
        a = math.pi * (k / 13.0) + math.pi; a2 = a + .07
        beam(c, [(540, 860), (540 + 1500 * math.cos(a), 860 + 1500 * math.sin(a)), (540 + 1500 * math.cos(a2), 860 + 1500 * math.sin(a2))], "#fff0c0", 26, 10)
    glow(c, 540, 860, 520, "#ffd890", 200); c.drawCircle(540, 860, 250, fillp(C("#fff3cf"))); glow(c, 540, 860, 320, "#ffffff", 170)
    for (x, hy, s, f, n, p, v, ey) in ((215, 1000, .36, 1, 0, "phone_look", "34", "down"), (330, 1060, .3, 1, 2, "stand", "back", None),
                                       (800, 990, .38, -1, 1, "phone_look", "34", "down"), (905, 1040, .34, -1, 3, "stand", "back", None)):
        w = fig("walker", x, hy, s, view=v, face=f, opt=dict(n=n), pose=p, hold=phone(dy=-40) if p == "phone_look" else None, expr="bored", eyes=ey, stance="stride")
        rim(w, (1 if x < 540 else -1, -.4), 4, 8, "#ffcf8a", .9); plant(c, w, -1 if x < 540 else 1, a_cast=120)
    hero = fig("you", 540, 450, 1.35, view="34", face=1, pose="stride_swing", stance="stride", expr="confident", opt=dict(jacket=True))
    rim(hero, (1, -.3), 8, 20, "#ffe2a0"); rim(hero, (-1, -.3), 8, 20, "#ffd08a"); rim(hero, (0, -1), 8, 16, "#fff2d0")
    put(c, outer_glow(hero, "#ffd890", 26, .85)); plant(c, hero, 0.0, a_cast=170, cast=(1.3, .16))
    gags.reaction_fx(c, 540, 450, 1.35, "sparkles", side=1)

def contact_sheet():
    ims = [cv2.imread(os.path.join(OUT, "s%d.png" % k)) for k in range(1, 8)]
    g, w, h = 20, 360, 640; S_ = np.full((2 * h + 3 * g, 4 * w + 5 * g, 3), 28, np.uint8)
    for k, im in enumerate(ims):
        r_, c_ = (0, k) if k < 4 else (1, k - 4); x = g + c_ * (w + g) + (0 if k < 4 else (w + g) // 2); y = g + r_ * (h + g)
        S_[y:y + h, x:x + w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
        cv2.putText(S_, "s%d" % (k + 1), (x + 10, y + 36), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, "sheet.jpg"), S_, [cv2.IMWRITE_JPEG_QUALITY, 92])

def hands_report(tag):
    bad = [(round(x), round(y), k) for (x, y, k) in MS.HAND_LOG if x < 60 or x > 1020 or 1290 <= y <= 1440 or y < 30]
    print(tag, "hands outside the safe box:", bad); MS.HAND_LOG.clear()
FRAMES = {1: ("dl1", s1), 2: ("dl2", s2), 3: ("dl3", s3), 4: ("dl4", s4), 5: ("dl5", s5), 6: ("dl6", s6), 7: ("dl7", s7)}
if __name__ == "__main__":
    args = sys.argv[1:] or [str(k) for k in sorted(FRAMES)] + ["sheet"]
    for a in args:
        if a == "sheet": contact_sheet(); print("sheet"); continue
        sid, fn = FRAMES[int(a)]; MS.HAND_LOG.clear(); img = render(sid, fn); hands_report("s" + a); cv2.imwrite(os.path.join(OUT, "s%s.png" % a), img); print("s" + a)
