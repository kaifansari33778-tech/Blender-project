"""The Artist's test frames. Run: python frames.py [numbers]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
import doodle
from doodle import *
from places import *
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out"); os.makedirs(OUT_DIR, exist_ok=True)
A = arm

def guard(c, x, y, s, flip=False, yaw=20, col="#6c7f9c", bored=False):
    hd = dict(yaw=yaw, eyes="closed", brows="up", mouth="o", hat=helmet()) if bored else dict(yaw=yaw, brows="flat", mouth="flat", hat=helmet())
    person(c, x, y, s, flip=flip, ground=True, head_rot=8 if bored else 0, head=hd, body=dict(build="stout" if bored else "mid", robe=False, cloth=col, clothing=[creases, belt("#3d3438"), collar("#8fa2bd")]),
           arms=[dict(pts=A(-1, (-110, 230), (-100, 330)), hand="fist"), dict(pts=A(1, (120, 220), (150, 300)), hand="grip", hold=lambda c, hx, hy, a: spear(c, hx, hy - 20, 660, ang=5 if bored else 0))])

def f1():
    """wide shot: a throne room seen a little off-centre. The king under a tall hall, two unlike guards (power, 141-156)."""
    s, c = new_frame(); doodle.LIGHT[0] = (-0.7, -1.0)
    room(c, vp=(640, 1000), back=(210, 300, 980, 1150), wall="#2f5d57", pattern="dots", pat_col="#c9a94f", floor="#c9a36a", floor_kind="tiles", floor2="#8a5a3c", ceiling="#1f2a30", wainscot="#3a3530")
    window(c, 290, 420, 170, 400); window(c, 760, 420, 170, 400)
    banner(c, 610, 360, 150, 300, "#7a2030", sign=lambda c, x, y: coin(c, x, y, 30))
    pillar(c, 70, -40, 1480, 170, "#d8cdbb"); pillar(c, 1050, -40, 1300, 90, "#c9bfae")
    ray = lambda px, Y: 640 + (px - 640) * (Y - 1000) / (1150 - 1000)
    cp = poly([(520, 1150), (680, 1150), (ray(680, H), H), (ray(520, H), H)]); box(c, cp, "#a3283a", dark("#a3283a", .5)); c.save(); c.clipPath(cp, doAntiAlias=True)
    for k in (530, 670): c.drawLine(k, 1150, ray(k, H), H, strokep(C("#e9c65a"), 9))
    c.restore()
    box(c, poly([(380, 1150), (820, 1150), (880, 1240), (310, 1240)]), "#b9b2a6"); box(c, rect(310, 1240, 880, 1286), "#8f887e")
    throne(c, 600, 1215, .95)
    beam(c, [(290, 430), (460, 430), (760, 1500), (380, 1500)], a=40); beam(c, [(760, 430), (930, 430), (1250, 1500), (900, 1500)], a=34)
    wash(c, "#3a3a5a", 40); glow(c, 600, 720, 700, "#ffd9a0", 90); vignette(c, 130)
    person(c, 600, 750, .78, head_rot=-8, head_dx=-6, head=dict(yaw=-12, eyes="half", brows="flat", mouth="smirk", hat=crown), body=dict(build="stout", cloth="#b8323c", clothing=[open_coat("#f4efe4"), hem("#e9c65a", 22, "#b8323c"), folds, sash("#e9c65a", 384, False), mantle("#b8323c")]),
           arms=[dict(pts=A(-1, (-130, 220), (-150, 300)), hand="fist"), dict(pts=A(1, (130, 200), (150, 110)), hand="grip", hold=lambda c, hx, hy, a: goblet(c, hx + 4, hy - 30, 1.1))])
    guard(c, 240, 885, .66, yaw=25); guard(c, 945, 915, .62, flip=True, yaw=12, col="#75708f", bored=True)
    # the visitor: seen from behind, big and low in the frame, under the caption line
    person(c, 400, 1640, 1.45, back=True, head=dict(hair="bowl", hair_col="brown"), body=dict(build="slim", cloth="#6b7a4c", clothing=[creases, belt("#4a3a2c", None, 384)]),
           arms=[dict(pts=A(-1, (-150, 240), (-150, 360)), hand="fist"), dict(pts=A(1, (130, 240), (150, 350)), hand="open")])
    grain(c); caption(c, ["the", "king", "trusted", "nobody"], hot=["nobody"])
    save(s, os.path.join(OUT_DIR, "test_1_throne.png"))

def f2():
    """close-up, three-quarter view: the food taster with the cup, a cellar kitchen out of focus behind (139)."""
    s, c = new_frame(); doodle.LIGHT[0] = (0.8, -1.0)
    def bg(k):
        room(k, vp=(300, 900), back=(-200, 200, 760, 1250), wall="#56606e", pattern="stone", floor="#8a7460", ceiling="#232630", wainscot=None); window(k, 60, 380, 260, 420, night=True); torch(k, 900, 600, 1.6); glow(k, 900, 540, 420, "#ffb060", 190)
        table(k, 560, 1300, 1300, 120, "#6b4a3a")
    soft_layer(c, bg, 12, dim=60); wash(c, "#2a2a4a", 36); glow(c, 1000, 520, 900, "#ffb060", 80); vignette(c, 120)
    person(c, 560, 640, 2.0, rot=-3, head_rot=7, head_dx=-10, head=dict(yaw=-28, pitch=10, eyes="wide", brows="sad", mouth="wavy", sweat=True, hair="fringe", hair_col="ginger", hat=felt_cap()), body=dict(build="mid", cloth="#a8563a", clothing=[creases, collar("#e4dcc8"), buttons(2, 180, 60)]),
           arms=[dict(pts=A(-1, (-150, 290), (-104, 236)), hand="grip", hand_ang=8, hold=lambda c, hx, hy, a: goblet(c, hx + 4, hy - 6, 1.3)), dict(pts=A(1, (150, 270), (64, 232)), hand="open", hand_ang=-62, flip_hand=True)])
    grain(c); caption(c, ["so", "he", "hired", "a", "taster"], hot=["taster"])
    save(s, os.path.join(OUT_DIR, "test_2_taster.png"))

def f3():
    """outdoors, two whole figures of different build: a messenger arrives at the city gate (95-110, 121-130)."""
    s, c = new_frame(); doodle.LIGHT[0] = (-0.6, -1.0)
    sky(c, "#3f8fdc", "#d4eefb", 1000); cloud(c, 250, 260, 1.3, seed=2); cloud(c, 860, 420, .9, seed=5); cloud(c, 620, 150, .6, seed=8)
    peaks(c, 860, "#8fa7c4", seed=3); hills(c, 900, "#6fae6a", 60, 4); hills(c, 960, "#4f9258", 40, 9)
    stone_wall(c, 0, 700, W, 1260, "#c2b8a6", 130, 62, 3, battlements=True)
    stone_wall(c, 600, 430, 1040, 1260, "#b3a996", 120, 60, 6, battlements=True); c.drawPath(rect(600, 430, 1040, 1260), strokep(INK, BG))
    c.drawRect(skia.Rect.MakeLTRB(900, 430, 1040, 1260), fillp(C("#2a1c30", 70)))                       # the tower's shadow side
    gate = union(rect(640, 930, 860, 1260), oval(750, 930, 110, 110)); box(c, gate, "#241a22", INK, BG * 1.4); c.save(); c.clipPath(gate, doAntiAlias=True)
    for x in range(662, 860, 40): c.drawLine(x, 800, x, 1260, strokep(C("#4a3a3c"), 10))
    for y in (930, 1040, 1150): c.drawLine(620, y, 880, y, strokep(C("#4a3a3c"), 10))
    c.restore(); banner(c, 950, 520, 110, 200, "#b8323c")
    ground(c, 1260, "#8ac46f", "#74b262"); path = poly([(640, 1260), (860, 1260), (1300, H), (200, H)]); box(c, path, "#d9c08f", dark("#d9c08f", .6))
    c.drawPath(poly([(0, 1260), (W, 1260), (W, 1330), (0, 1300)]), fillp(C("#1a2a20", 70)))                 # the wall's shadow on the ground
    grass_marks(c, 1320, H, n=46)
    for (x, y, k) in ((70, 1400, 1.3), (1020, 1520, 1.4), (980, 1330, .8)): tuft(c, x, y, k, "#2f6b4f")
    pine(c, 90, 1290, 1.7, "#24523f"); pine(c, 250, 1275, 1.1, "#2f6b4f")
    wash(c, "#ffe9b0", 34, skia.BlendMode.kSoftLight); glow(c, 120, 120, 900, "#fff2c0", 70); vignette(c, 80)
    # the guard: wide, bored, leaning on his spear
    person(c, 800, 850, 1.0, ground=True, flip=True, rot=-3, head_rot=9, head_dx=8, head=dict(yaw=30, eyes="half", brows="flat", mouth="flat", hat=helmet(), stubble=True), body=dict(build="wide", robe=False, cloth="#6c7f9c", clothing=[creases, belt("#3d3438"), collar("#8fa2bd")]),
           arms=[dict(pts=A(-1, (-190, 240), (-196, 320)), hand="fist"), dict(pts=A(1, (180, 220), (214, 280)), hand="grip", hold=lambda c, hx, hy, a: spear(c, hx, hy - 60, 800))])
    # the messenger: slim, out of breath, bent forward, holding up a letter
    person(c, 300, 900, 1.0, rot=7, head_rot=-10, head_dx=10, ground=True, head=dict(yaw=40, pitch=-6, eyes="closed", brows="sad", mouth="open", sweat=True, hair="fringe", hair_col="tan"), body=dict(build="slim", robe=False, cloth="#b65c3a", bend=.12, clothing=[creases, belt(), collar()]),
           arms=[dict(pts=A(-1, (-140, 240), (-130, 310)), hand="open", under=True), dict(pts=A(1, (150, 190), (220, 110)), hand="grip", hand_ang=20, hold=lambda c, hx, hy, a: scroll(c, hx + 30, hy - 110, 130, 150, 4))])
    for i, (dx, dy) in enumerate(((-190, 0), (-210, 80), (-190, 160))): ink_line(c, [(300 + dx - 70, 1040 + dy), (300 + dx, 1040 + dy)], 9, C("#ffffff"))
    # dark foreground leaves at the bottom corner, for depth
    for k, (x, y, r_) in enumerate(((-40, 1840, 200), (120, 1930, 170), (1000, 1900, 190), (1120, 1800, 150))): c.drawPath(oval(x, y, r_, r_ * .8, 20 * k), fillp(C("#1f3d30"))); c.drawPath(oval(x, y, r_, r_ * .8, 20 * k), strokep(INK, BG))
    grain(c); caption(c, ["the", "letter", "came", "too", "late"], hot=["late"])
    save(s, os.path.join(OUT_DIR, "test_3_gate.png"))

def f4():
    """low camera, over the shoulder: we stand behind a small farmer and look up at the lord on his wall (camera for power)."""
    s, c = new_frame(); doodle.LIGHT[0] = (0.7, -1.0)
    sky(c, "#2a2550", "#e58a5a", 1000); cloud(c, 200, 300, 1.2, "#f6b88a", "#b8607a", 2); cloud(c, 930, 520, .9, "#f6b88a", "#b8607a", 6)
    wash(c, "#4a2a6a", 30)
    person(c, 600, 330, 1.35, head_rot=-7, head_dy=14, head=dict(yaw=-10, pitch=20, eyes="angry", brows="angry", mouth="grit", hat=crown), body=dict(build="stout", cloth="#5a2f7a", clothing=[open_coat("#e9e2d2"), creases, mantle("#5a2f7a")]),
           arms=[dict(pts=A(1, (200, 210), (150, 290)), hand="fist"), dict(pts=A(-1, (-200, 160), (-270, 186)), hand="point", hand_ang=240, hand_scale=1.1)])
    stone_wall(c, 0, 800, W, H, "#8d8292", 170, 96, 4, battlements=True); c.drawLine(0, 800, W, 800, strokep(INK, BG))
    c.drawRect(skia.Rect.MakeLTRB(0, 730, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 730), (0, H)], colors=[C("#1a1028", 0), C("#1a1028", 170)])))
    torch(c, 130, 1000, 1.5); torch(c, 950, 1000, 1.5); glow(c, 130, 930, 360, "#ffb060", 210); glow(c, 950, 930, 360, "#ffb060", 210); vignette(c, 130)
    doodle.LIGHT[0] = (0.3, -1.0)
    person(c, 330, 1850, 1.85, back=True, head=dict(hat=wide_hat, hair="long", hair_col="brown"), body=dict(build="mid", cloth="#5c5a48", clothing=[creases, folds]), arms=[dict(pts=A(1, (150, 260), (170, 420)), hand=None)])
    grain(c); caption(c, [["pay", "the", "tax."], ["or", "else."]], big=True)
    save(s, os.path.join(OUT_DIR, "test_4_lowangle.png"))

GB = [(-5.7,50.05),(-5.2,49.96),(-4.2,50.35),(-3.6,50.2),(-3.4,50.6),(-2.45,50.52),(-1.3,50.6),(0.25,50.75),(0.97,50.9),(1.35,51.13),(1.43,51.38),(0.7,51.45),(0.95,51.78),(1.58,52.1),(1.75,52.48),(1.3,52.93),(0.5,52.95),(0.1,52.85),(0.35,53.15),(0.1,53.58),(-0.3,53.7),(-0.08,54.12),(-0.6,54.49),(-1.15,54.65),(-1.4,55.0),(-1.6,55.6),(-2.0,55.77),(-2.5,56.0),(-2.95,56.03),(-2.6,56.28),(-2.9,56.45),(-2.07,57.15),(-1.78,57.5),(-2.0,57.7),(-3.3,57.72),(-3.7,57.7),(-3.78,57.9),(-3.07,58.44),(-3.02,58.64),(-3.37,58.67),(-5.0,58.62),(-5.3,58.2),(-5.8,57.6),(-5.7,57.0),(-6.2,56.73),(-5.5,56.4),(-5.6,55.6),(-4.9,55.8),(-4.65,55.45),(-5.1,54.85),(-4.86,54.63),(-3.6,54.9),(-3.1,54.95),(-3.63,54.5),(-3.2,54.1),(-2.85,54.1),(-3.05,53.8),(-3.05,53.4),(-3.85,53.33),(-4.6,53.3),(-4.75,52.8),(-4.1,52.4),(-4.7,52.1),(-5.3,51.88),(-5.1,51.63),(-4.2,51.55),(-3.2,51.45),(-2.7,51.55),(-3.0,51.2),(-3.5,51.2),(-4.52,51.02),(-4.95,50.55)]
IRE = [(-7.4,55.38),(-6.15,55.22),(-5.6,54.65),(-5.5,54.3),(-6.2,54.0),(-6.1,53.35),(-6.2,52.6),(-6.36,52.17),(-7.6,52.0),(-8.3,51.8),(-9.82,51.45),(-10.45,52.1),(-9.7,52.6),(-9.0,53.2),(-10.2,53.4),(-10.1,54.0),(-8.6,54.3),(-8.2,54.6),(-8.3,55.15)]
FRA = [(-4.8,48.4),(-3.0,48.8),(-2.0,48.65),(-1.6,49.6),(-1.3,49.7),(-1.1,49.35),(0.1,49.5),(1.1,49.93),(1.58,50.73),(1.85,50.95),(2.6,51.1),(6,51.6),(6,46),(-4.8,46)]

def f5():
    """a map with faces: the lands are the characters (167-178)."""
    s, c = new_frame(); doodle.LIGHT[0] = (-0.6, -1.0); sea(c)
    P = dict(lon0=-3.2, lat0=54.3, k=150, ox=600, oy=770); gb = land(GB, **P); pr = lambda lo, la: project(lo, la, **P)
    country(c, land(IRE, **P), "#9fc79a"); country(c, land(FRA, **P), "#c9b7e2")
    scot = poly([pr(-9, 60), pr(2, 60), pr(2, 55.2), pr(-2.0, 55.8), pr(-3.05, 54.98), pr(-5.5, 54.5), pr(-9, 54.5)]); wales = poly([pr(-6, 53.6), pr(-3.0, 53.3), pr(-3.1, 52.6), pr(-2.95, 52.0), pr(-2.65, 51.6), pr(-3.0, 51.3), pr(-6, 51.3)])
    country(c, gb, "#e9b96a"); c.save(); c.clipPath(gb, doAntiAlias=True)
    c.drawPath(scot, fillp(C("#7fa6d9"))); c.drawPath(scot, strokep(INK, 8)); c.drawPath(wales, fillp(C("#e58a7a"))); c.drawPath(wales, strokep(INK, 8)); c.restore(); c.drawPath(gb, strokep(INK, 10))
    def face_on(lo, la, sc, **kw):
        x, y = pr(lo, la); c.save(); c.translate(x, y); c.scale(sc, sc); draw_face(c, 0, 0, kw.get("eyes", "dot"), kw.get("brows", "flat"), kw.get("mouth", "flat"), sweat=kw.get("sweat", False)); c.restore()
    face_on(-1.3, 52.9, 1.5, eyes="half", brows="flat", mouth="smirk"); face_on(-4.1, 56.95, 1.0, eyes="angry", brows="angry", mouth="grit"); face_on(-3.75, 52.45, .62, eyes="wide", brows="sad", mouth="wavy", sweat=True)
    x, y = pr(-1.3, 52.9); c.save(); c.translate(x, y - 20); c.scale(1.05, 1.05); g = Group(); crown(g); g.draw(c); c.restore()
    for (lo, la, t, sz) in ((-0.9, 51.85, "ENGLAND", 50), (-4.1, 55.95, "SCOTLAND", 44), (-7.9, 53.3, "IRELAND", 36), (-0.6, 48.75, "FRANCE", 44)): x, y = pr(lo, la); text(c, t, x, y, sz, sw=10, stroke="#0c090b", font="ARLRDBD.TTF")
    a0, a1 = pr(-1.6, 53.9), pr(-2.6, 55.3); ar = smooth([a0, ((a0[0] + a1[0]) / 2 + 50, (a0[1] + a1[1]) / 2), a1], False); c.drawPath(ar, strokep(INK, 44)); c.drawPath(ar, strokep(C("#e23b3b"), 26))
    hd = poly([(a1[0] - 52, a1[1] + 30), (a1[0] - 16, a1[1] - 62), (a1[0] + 40, a1[1] + 14)]); c.drawPath(hd, strokep(INK, 18)); c.drawPath(hd, fillp(C("#e23b3b")))
    vignette(c, 110, "#0a1c30"); grain(c)
    caption(c, ["england", "wanted", "the", "north"], hot=["north"])
    save(s, os.path.join(OUT_DIR, "test_5_map.png"))

def bubble(c, x1, y, lines, size=40, fill="#f1e3c0", ink="#3a2c30", tail=True):
    """a message bubble drawn on parchment, right edge at x1"""
    f = skia.Font(face("ARLRDBD.TTF"), size); w = max(f.measureText(t) for t in lines) + 56; h = len(lines) * size * 1.25 + 34; r = rect(x1 - w, y, x1, y + h, 26)
    if tail: r = union(r, poly([(x1 - 40, y + h - 6), (x1 + 16, y + h + 20), (x1 - 6, y + h - 34)]))
    c.drawPath(moved(r, 6, 9), fillp(C("#0c0812", 90))); c.drawPath(r, strokep(INK, 14)); c.drawPath(r, fillp(C(fill)))
    for i, t in enumerate(lines): c.drawString(t, x1 - w + 28, y + 26 + size * .78 + i * size * 1.25, f, fillp(C(ink)))
    return y + h

def f6():
    """a chat-screen device over a real place: the clerk's unanswered messages to the king, at night (179-192)."""
    s, c = new_frame(); doodle.LIGHT[0] = (0.8, -0.9)
    room(c, vp=(430, 980), back=(-80, 140, 900, 1180), wall="#3d4763", pattern="stone", floor="#5d4a44", ceiling="#161a28", wainscot=None, seed=4)
    window(c, 70, 330, 220, 470, night=True, frame="#2c3044")
    for y0 in (640, 800): box(c, rect(640, y0, 900, y0 + 24), "#5a3a34", INK); [box(c, rect(660 + k * 44, y0 - 86 + (k % 3) * 8, 696 + k * 44, y0), col, INK, BG * .7) for k, col in enumerate(("#7a2a36", "#31506b", "#8a6a2c", "#3f5d47", "#6a3a6a"))]
    wash(c, "#1a1a3a", 70); glow(c, 800, 1040, 520, "#ffb860", 170); vignette(c, 140)
    hd = dict(yaw=18, pitch=4, eyes="half", brows="flat", mouth="flat", hair="curls", hair_col="black")
    bd = dict(build="mid", cloth="#3f6a66", clothing=[creases, collar("#e4dcc8"), buttons(3, 150, 50)])
    person(c, 400, 880, 1.5, head_rot=5, head=hd, body=bd)
    table(c, 60, 1040, 1270, 150, "#7a5236", drop=700)
    box(c, poly([(250, 1180), (560, 1170), (590, 1250), (230, 1262)]), "#f1e3c0", INK, BG * .8)
    for k in range(4): c.drawLine(280 + k * 4, 1196 + k * 15, 520 - k * 30, 1190 + k * 15, strokep(C("#8a7a66"), 5))
    box(c, rect(790, 1090, 824, 1210), "#f4efe4", INK, BG * .8); f = smooth([(790, 1090), (807, 1016), (824, 1090), (807, 1104)]); c.drawPath(f, fillp(C("#ffb13a"))); c.drawPath(f, strokep(C("#a8431c"), 5)); box(c, oval(807, 1214, 44, 14), "#b9862f", INK, BG * .8)
    person(c, 400, 880, 1.5, head_rot=5, body_on=False, head=hd, body=dict(cloth="#3f6a66"),
           arms=[dict(pts=A(-1, (-170, 210), (-150, 250)), hand="open", hand_ang=20), dict(pts=A(1, (170, 210), (110, 246)), hand="grip", hand_ang=-30, hold=lambda c, hx, hy, a: (c.drawLine(hx - 6, hy + 34, hx + 44, hy - 130, strokep(INK, 13)), c.drawLine(hx - 6, hy + 34, hx + 44, hy - 130, strokep(C("#f4efe4"), 7))))])
    grain(c)
    # the chat screen: three messages sent, none answered
    text(c, "THE KING", 700, 268, 44, fill="#ffffff", stroke="#0c090b", sw=10, font="ARLRDBD.TTF"); c.drawCircle(540, 252, 26, strokep(INK, 14)); c.drawCircle(540, 252, 26, fillp(C("#f2cf6b")))
    y = bubble(c, 960, 310, ["MY LORD, THE", "GRAIN IS GONE"]); y = bubble(c, 960, y + 34, ["MY LORD?"]); y = bubble(c, 960, y + 34, ["...MY LORD"])
    text(c, "SEEN  3 WEEKS AGO", 800, y + 62, 30, fill="#cfd6ea", stroke="#0c090b", sw=7, font="ARLRDBD.TTF")
    caption(c, [["the", "king", "left", "him"], ["on", "read"]], hot=["read"])
    save(s, os.path.join(OUT_DIR, "test_6_chat.png"))

FR = {"1": f1, "2": f2, "3": f3, "4": f4, "5": f5, "6": f6}
if __name__ == "__main__":
    for k in (sys.argv[1:] or sorted(FR)): FR[k](); print("frame", k)
