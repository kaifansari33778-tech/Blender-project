"""Model sheets, props sheet, place frames and four sample story frames for "Mithridates, the Poison King".
Run: python mithridates_demo.py [cast props places frames phone]   (no argument = everything)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
import doodle
from mithridates import *
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "mithridates"); os.makedirs(OUT_DIR, exist_ok=True)
out = lambda n: os.path.join(OUT_DIR, n)
def label(c, s, x, y, size=30, **kw): text(c, s, x, y, size, fill="#ffffff", sw=6, shadow=False, **kw)
VIEWS4 = (("front", 1), ("34", 1), ("side", -1), ("back", 1))

def block(c, who, x0, yf, name, acts=(), s=.56, dx=250, opt=None):
    """one character: front, three-quarter, profile and back, then acting poses. yf = the ground line."""
    doodle.LIGHT[0] = (-0.5, -1.0)
    for i, (v, f) in enumerate(VIEWS4): actor(c, who, x0 + i * dx, yf, s, view=v, face=f, at="feet", opt=opt)
    for j, a in enumerate(acts): a = dict(a); a.setdefault("view", "34"); actor(c, who, x0 + (4 + j) * dx, yf, s, at="feet", opt={**(opt or {}), **a.pop("opt", {})}, **a)
    label(c, name, x0 + 1.5 * dx, yf + 52, 32)
    for i, n in enumerate(("front", "3/4", "profile", "back")): label(c, n, x0 + i * dx, yf + 88, 20)

def cast_1():
    s, c = new_frame(2760, 2560); c.clear(C("#7f93a8")); label(c, "MITHRIDATES at three ages: the same mane, brows, mole and purple", 1380, 60, 40)
    block(c, "mith_boy", 170, 640, "the boy, about 13", s=.66, dx=290, acts=[dict(pose="cower", expr="scared", face=-1), dict(pose="think", expr="suspicious"), dict(pose="point", expr="shout", view="side"), dict(pose="spear", expr="stern", hold="staff", opt=dict(wild=True), face=-1), dict(pose="up", expr="happy", view="front")])
    block(c, "mith_king", 170, 1420, "the king in his prime", s=.66, dx=290, acts=[dict(pose="drink", expr="smug", hold="poison_drink"), dict(pose="hips", expr="grin", view="front"), dict(pose="point", expr="angry", face=-1), dict(pose="read", expr="talk", hold="scroll", view="side"), dict(pose="fist", expr="shout")])
    block(c, "mith_old", 170, 2200, "the old king, about 70", s=.66, dx=290, acts=[dict(pose="hold", expr="tired", hold="poison_bowl"), dict(pose="shrug", expr="wait", view="front"), dict(pose="offer", expr="sad", hold="vial", face=-1), dict(pose="sword_low", expr="grief", hold="sword_down", view="side"), dict(pose="think", expr="worried")])
    exps = ["neutral", "smug", "suspicious", "angry", "shout", "scared", "shocked", "tired", "grief", "sick", "wait", "grin"]
    for i, e in enumerate(exps):
        x = 150 + i * 224; c.save(); c.translate(x, 2400); c.scale(.62, .62); hd = dict(CAST["mith_old" if i >= 7 else "mith_king"]("34", 1)["head"]); hd.update(EXPR[e]); draw_head(c, yaw=(i % 3 - 1) * 30, **hd); c.restore(); label(c, e, x, 2520, 22)
    save(s, out("cast_1.png"))

def cast_2():
    s, c = new_frame(2760, 3000); c.clear(C("#7f93a8")); label(c, "THE COURT OF PONTUS", 1380, 56, 40); W2 = 1380
    rows = [("father", "the father (murdered king)", [dict(pose="hold", expr="happy", hold="bowl")], None), ("mother", "the mother, regent", [dict(pose="point", expr="stern", face=-1)], None),
            ("mother", "the mother, jailed", [dict(pose="cower", expr="sad")], dict(jailed=True)), ("guardian1", "guardian 1", [dict(pose="offer", expr="grin", hold="poison_bowl")], None),
            ("guardian2", "guardian 2", [dict(pose="think", expr="suspicious", face=-1)], None), ("pharnaces", "Pharnaces, the son", [dict(pose="hold", expr="smug", hold="diadem", opt=dict(crowned=False))], None),
            ("daughter1", "daughter 1", [dict(pose="hold", expr="sad", hold="bowl")], None), ("daughter2", "daughter 2", [dict(pose="plead", expr="worried", face=-1)], None),
            ("bituitus", "Bituitus, Gaulish officer", [dict(pose="sword_low", expr="stern", hold="celtic_down", opt=dict(sword_out=True))], None), ("taster", "the taster", [dict(pose="hold", expr="scared", hold="cup")], None)]
    for i, (who, name, acts, opt) in enumerate(rows): block(c, who, 150 + (i % 2) * W2, 520 + (i // 2) * 580, name, acts, s=.56, dx=250, opt=opt)
    save(s, out("cast_2.png"))

def cast_3():
    s, c = new_frame(2760, 3000); c.clear(C("#7f93a8")); label(c, "ROME, late Republic", 1380, 56, 40); W2 = 1380
    rows = [("sulla", "general 1: Sulla", [dict(pose="point", expr="angry")], None), ("lucullus", "general 2: Lucullus", [dict(pose="hips", expr="smug", face=-1)], None),
            ("pompey", "general 3: Pompey", [dict(pose="sword_up", expr="grin", hold="gladius")], None), ("legionary", "legionary", [dict(pose="spear", expr="stern", hold="pilum", face=-1)], None),
            ("roman_man", "Roman citizen", [dict(pose="wave", expr="smile")], None), ("roman_man", "older Roman", [dict(pose="read", expr="talk", hold="scroll")], dict(n=1)),
            ("roman_woman", "Roman woman", [dict(pose="hold", expr="smile", hold="cup", face=-1)], None), ("roman_child", "child", [dict(pose="up", expr="happy")], None),
            ("merchant", "Italian merchant", [dict(pose="shrug", expr="worried")], None), ("legionary", "second legionary", [dict(pose="fist", expr="shout")], dict(n=1, shield=False))]
    for i, (who, name, acts, opt) in enumerate(rows): block(c, who, 150 + (i % 2) * W2, 520 + (i // 2) * 580, name, acts, s=.56 if who != "roman_child" else .56, dx=250, opt=opt)
    save(s, out("cast_3.png"))

def cast_4():
    s, c = new_frame(2760, 3160); c.clear(C("#7f93a8")); label(c, "GUARDS, COURT PEOPLE, THE HORSE, and the outline test", 1380, 56, 40); W2 = 1380
    rows = [("guard", "palace guard", [dict(pose="spear", expr="stern", hold="spear")], None), ("guard", "second guard", [dict(pose="spear", expr="tired", hold="spear", face=-1)], dict(n=1)),
            ("soldier", "Pontic soldier", [dict(pose="spear", expr="worried", hold="spear")], None), ("interpreter", "the interpreter", [dict(pose="shrug", expr="shocked", face=-1)], None),
            ("courtier", "courtier (Greek)", [dict(pose="think", expr="suspicious")], dict(n=0)), ("courtier", "courtier (Persian)", [dict(pose="hips", expr="smug", face=-1)], dict(n=1)),
            ("courtier", "court lady", [dict(pose="cower", expr="shocked")], dict(n=2)), ("courtier", "old courtier", [dict(pose="point", expr="talk", face=-1)], dict(n=3))]
    for i, (who, name, acts, opt) in enumerate(rows): block(c, who, 150 + (i % 2) * W2, 520 + (i // 2) * 580, name, acts, s=.56, dx=250, opt=opt)
    doodle.LIGHT[0] = (-0.5, -1.0); horse(c, 380, 3060, .62, "rear"); horse(c, 960, 3060, .62, "stand", flip=True); horse(c, 1500, 3060, .62, "stamp"); actor(c, "mith_boy", 1880, 3060, .62, view="side", face=-1, pose="cower", expr="scared", at="feet"); label(c, "the dangerous horse: rear, stand, stamp (boy for scale)", 1100, 3110, 26)
    # outline test: the main cast as flat dark shapes
    lay = skia.Paint(ColorFilter=skia.ColorFilters.Blend(C("#1c1620"), skia.BlendMode.kSrcIn)); c.saveLayer(None, lay)
    for i, (who, o) in enumerate((("mith_boy", None), ("mith_king", None), ("mith_old", None), ("father", None), ("mother", None), ("pharnaces", None), ("bituitus", None), ("sulla", None), ("lucullus", None), ("pompey", None), ("legionary", None), ("guard", None))):
        actor(c, who, 2060 + (i % 6) * 118, 2800 + (i // 6) * 290, .26, view="34" if i % 2 else "front", at="feet", ground=False, opt=o)
    c.restore(); label(c, "outline test", 2360, 2560, 22)
    save(s, out("cast_4.png"))

def props():
    s, c = new_frame(3000, 2260); c.clear(C("#7f93a8")); doodle.LIGHT[0] = (-0.5, -1.0); label(c, "PROPS", 1500, 56, 40)
    items = [("phiale: wine", lambda x, y: phiale(c, x, y - 50, 1.6)), ("phiale: the dose", lambda x, y: phiale(c, x, y - 50, 1.6, liquid=POISON)), ("phiale: empty", lambda x, y: phiale(c, x, y - 50, 1.6, liquid=None)), ("kylix", lambda x, y: kylix(c, x, y, 1.5)),
             ("poison bottles: stone, clay, lead", lambda x, y: (bottle(c, x - 80, y, 1.5), bottle(c, x + 10, y, 1.5, liquid=None, kind="clay"), bottle(c, x + 90, y, 1.5, kind="lead"))), ("jars", lambda x, y: (jar(c, x - 90, y, 1.3), jar(c, x, y, 1.3, "#c8683c", "aryballos"), jar(c, x + 90, y, 1.0, "#9a8a78", "amphora"))),
             ("mortar and pestle", lambda x, y: mortar(c, x, y, 1.5)), ("herbs", lambda x, y: herbs(c, x - 60, y - 60, 1.1)),
             ("diadem", lambda x, y: diadem_prop(c, x + 40, y - 60, 1.2)), ("xiphos (the king's)", lambda x, y: blade(c, x, y - 20, 0, .8, "xiphos")), ("Gaulish sword", lambda x, y: blade(c, x, y - 20, 0, .68, "celtic")), ("gladius", lambda x, y: blade(c, x, y - 20, 0, .8, "gladius")),
             ("Roman shield, pilum", lambda x, y: (pilum(c, x + 130, y - 150, 520, 8, .8), oval_shield(c, x - 20, y - 170, .9))), ("Pontic shield, spear", lambda x, y: (spear(c, x + 140, y - 160, 520, 8, .8), round_shield(c, x - 20, y - 130, .95))),
             ("standards", lambda x, y: (standard(c, x - 70, y, .52), standard(c, x + 80, y, .52, pontic=True))), ("lamp, fire tripod", lambda x, y: (oil_lamp(c, x - 90, y, 1.2, stand=170), brazier(c, x + 70, y, .9))),
             ("royal star", lambda x, y: star_crescent(c, x, y - 110, 100)), ("couch", lambda x, y: kline(c, x - 170, x + 150, y, cloth=PURPLE)), ("low table: cup beside the sword", lambda x, y: (lambda ty: (blade(c, x - 20, ty - 6, 80, .62, "xiphos"), phiale(c, x + 50, ty - 30, .9, liquid=None)))(small_table(c, x, y, 260)))]
    for i, (n, f) in enumerate(items):
        x = 230 + (i % 5) * 430; y = 470 + (i // 5) * 460; f(x, y); label(c, n, x, y + 56, 24)
    recipe_scroll(c, 2760, 200, 330, 1280, 36); label(c, "the recipe: 36 items", 2760, 1560, 24)
    recipe_scroll(c, 2620, 1700, 600, 420, 36, cols=2); label(c, "the same, two columns of 18", 2620, 2200, 24)
    save(s, out("props.png"))

def places():
    for n, fn in (("place_1_throne_hall", throne_hall), ("place_2_night_hills", night_hills), ("place_3_prison_cell", prison_cell), ("place_4_poison_workshop", poison_workshop), ("place_5_battlefield", battlefield),
                  ("place_7_fortress_room", fortress_room), ("place_8_limbo", limbo)):
        s, c = new_frame(); P = fn(c)
        if P.get("front"): P["front"](c)
        finish(c); save(s, out(n + ".png"))
    for n, kw in (("place_6_map_wide", dict(view="wide")), ("place_6_map_tall", dict(view="tall", pontus="peak")), ("place_6_map_sea", dict(view="sea", pontus="peak")), ("place_6_map_crimea", dict(view="crimea", pontus="crimea", dots=("fort",)))):
        s, c = new_frame(); P = black_sea_map(c, **kw)
        if n.endswith("wide"): P["front"](c)
        finish(c); save(s, out(n + ".png"))

def frame_a():
    """MEDIUM. "This king is said to have drunk poison every morning": the king close and cut by the frame, leaning back to drink; the taster recoils behind him; a guard stands by the throne."""
    s, c = new_frame(); P = throne_hall(c)
    actor(c, "guard", 960, 1236, .62, view="34", face=-1, pose="spear", stance="weight", expr="tired", hold="spear", at="feet", opt=dict(n=1))
    actor(c, "taster", 770, 1290, .9, view="34", face=-1, pose="cower", stance="recoil", expr="scared", at="feet")
    P["front"](c)
    actor(c, "mith_king", 400, 760, 2.1, view="34", face=1, pose="drink", stance="proud", expr="smug", hold="poison_drink", eyes=("half", "dot"), ground=False)
    finish(c); caption(c, [["is", "said", "to", "have"], ["drunk", "poison"]], hot=["poison"]); save(s, out("frame_a_king_drinks.png"))

def frame_b():
    """WIDE. "slept outdoors for seven years": the boy asleep on his side on a pale fleece by the fire, a real lying body; the hunting spear beside him; dark grass and a trunk close to us."""
    s, c = new_frame(); P = night_hills(c, fire=(900, 1200)); doodle.LIGHT[0] = (0.9, -0.5)
    fl = smooth([(150, 1250), (200, 1190), (360, 1170), (640, 1176), (790, 1200), (820, 1252), (740, 1286), (430, 1296), (220, 1288)], k=.2); c.drawPath(moved(fl, 6, 12), fillp(C("#06101c", 120))); box(c, fl, "#c9bfa6", dark("#c9bfa6", .4), BG * 1.2)   # a pale fleece: he must stand off the dark ground in grey
    actor(c, "mith_boy", 470, 1268, 1.3, face=-1, stance="lie_side", pose="sleep", expr="sleep", at="feet", opt=dict(wild=True))
    for i, (x, y, sz) in enumerate(((700, 1010, 44), (740, 940, 58), (790, 860, 74))): text(c, "Z", x, y, sz, fill="#dfe8ff", stroke="#0c1030", sw=sz * .2, rot=-12 + i * 5)
    c.save(); c.translate(150, 1330); c.rotate(-4); c.drawLine(0, 0, 420, 0, strokep(INK, 22)); c.drawLine(0, 0, 420, 0, strokep(C("#7a5a3c"), 11)); sp = poly([(420, -18), (492, 0), (420, 18)]); c.drawPath(sp, strokep(INK, 9)); c.drawPath(sp, fillp(C("#aab0b8"))); c.restore()   # his hunting spear
    P["front"](c); foreground(c, "grass", "#081620", 6, side=1, h=1.15)
    finish(c); caption(c, [["slept", "outdoors"], ["for", "seven", "years"]]); save(s, out("frame_b_boy_night.png"))

def frame_c():
    """MEDIUM. "named Bituitus to use his sword": the old king slumped on the couch, the empty bowl in his hand; the Gaul leans in over him, big and cut by the frame, hand on the long sword."""
    s, c = new_frame(); P = fortress_room(c)
    P["front"](c)
    actor(c, "mith_old", 215, 1236, 1.3, view="34", face=1, stance="sit", seat=117, pose="offer", expr="tired", hold="bowl_empty", at="feet", head_rot=8, lean=7, opt=dict(cloak=False))
    actor(c, "bituitus", 840, 580, 1.86, view="34", face=-1, pose="sword_low", stance="lean_in", expr="worried", hold="celtic_down", ground=False, opt=dict(sword_out=True))
    finish(c); caption(c, [["named", "Bituitus"], ["to", "use", "his", "sword"]]); save(s, out("frame_c_old_king_cup.png"))

def frame_d():
    """LOW CAMERA by placing, size and a foreground shape (no stretching): we stand among the Pontic line and look up at Pompey on his horse against the sky; his men lower and smaller behind him."""
    s, c = new_frame(); doodle.LIGHT[0] = (-0.7, -1.0); vgrad(c, (0, 0, W, H), "#3f7f96", "#f2deb0")
    for (x, y, s_, sd) in ((230, 330, 1.5, 2), (900, 520, 1.1, 5), (160, 900, 1.2, 9)): cloud(c, x, y, s_, "#fbf3dc", "#cdbfb4", sd)
    for (x, wd, hg, sd) in ((90, 110, 900, 1), (1010, 90, 700, 2)):
        r = random.Random(sd); p = skia.Path()
        for i in range(9): t_ = i / 8; p = union(p, oval(x + 70 * t_ * t_ + r.uniform(-20, 20), 1300 - hg * t_, wd * (.35 + .9 * t_), wd * (.3 + .6 * t_)))
        c.drawPath(p, fillp(C("#6d6470"))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, -24, -30), fillp(C("#8a8088"))); c.restore()
    wash(c, "#ffdfa0", 40, skia.BlendMode.kSoftLight); glow(c, 540, 500, 900, "#fff0c0", 80)
    hill = smooth([(-40, 1560), (160, 1450), (420, 1380), (700, 1372), (930, 1440), (1120, 1540), (1120, H + 40), (-40, H + 40)], k=.2)
    for i, (x, y, k_, f, n, st) in enumerate(((130, 1470, .5, 1, 1, "weight"), (300, 1420, .54, 1, 0, "stand"), (905, 1450, .5, -1, 1, "proud"))):   # his men: lower on the slope and smaller, each with his own stance
        if i in (0, 2): standard(c, x + (70 if i == 0 else -90), y + 30, .9)
        actor(c, "legionary", x, y, k_, view="34", face=f, pose="spear", stance=st, expr="stern", hold="pilum", pitch=-8, opt=dict(n=n), at="feet", ground=False)
    box(c, hill, "#9a8250", dark("#9a8250", .4), BG * 1.4)
    c.save(); c.clipPath(hill, doAntiAlias=True); c.drawPath(moved(hill, 0, 120), fillp(dark("#9a8250", .78))); c.drawPath(moved(hill, 0, 330), fillp(dark("#9a8250", .56))); grass_marks(c, 1400, H, "#c9ae7a", 26, 5); c.restore()
    rider(c, "pompey", 640, 1420, 1.12, 1.42, "stamp", face=-1, view="34", pose="point", expr="grin", pitch=-10, col="#e8e2d6", mane="#8a8088")
    vignette(c, 110, "#2a1c20"); foreground(c, "spears", "#1c1420", 4, side=0, h=1.0)
    finish(c); caption(c, [["the", "third", "one"], ["broke", "his", "army"]]); save(s, out("frame_d_general_low.png"))

def poses():
    """the model sheet for bodies that act: sitting, kneeling, lying, riding; the standing stances; the hands. Each with its black-fill silhouette at 270 px to prove the limbs read."""
    cw, ch = 560, 760; rows_ = [
        ("BODIES: sit, kneel, lie, ride", [("sit (side)", dict(who="mith_king", stance="sit", view="side")), ("sit (3/4)", dict(who="mother", stance="sit", view="34", face=-1)), ("sit, front", dict(who="father", stance="sit_front", view="front")), ("sit on the ground", dict(who="mith_boy", stance="sit_ground", view="34", opt=dict(wild=True))),
            ("kneel, one knee", dict(who="legionary", stance="kneel", view="34", opt=dict(shield=False))), ("kneel, both", dict(who="mith_old", stance="kneel2", view="34", pose="plead", expr="grief"))]),
        ("", [("lie on the side, asleep", dict(who="mith_boy", stance="lie_side", pose="sleep", expr="sleep", face=-1, opt=dict(wild=True))), ("lie on the back, dead still", dict(who="daughter1", stance="lie_back", expr="sleep", mouth="flat")), ("lie on the back", dict(who="legionary", stance="lie_back", expr="sleep", opt=dict(shield=False))),
            ("mounted", dict(fn=lambda c, x, y: rider(c, "sulla", x - 30, y, .62, .72, "stand", pose="point", expr="stern"))), ("mounted, horse rearing", dict(fn=lambda c, x, y: rider(c, "mith_boy", x + 40, y, .7, .72, "rear", face=-1, pose="up", expr="scared"))), ("mounted, sword up", dict(fn=lambda c, x, y: rider(c, "pompey", x - 20, y, .62, .72, "stamp", view="34", face=-1, pose="sword_up", hold="gladius", expr="shout")))]),
        ("STANCES: the king", [(st, dict(who="mith_king", stance=st, pose=p, expr=e, hold=h)) for st, p, e, h in (("lean_in", "point", "angry", None), ("recoil", "cower", "scared", None), ("slump", "stand", "tired", None), ("stride", "fist", "shout", None), ("proud", "hips", "smug", None), ("stagger", "hold", "sick", "bowl_empty"))]),
        ("STANCES: the boy, a soldier, the Gaul", [("lean_in", dict(who="mith_boy", stance="lean_in", pose="pinch", hold="herbs", expr="suspicious")), ("recoil", dict(who="mith_boy", stance="recoil", pose="cower", expr="scared", face=-1)), ("slump", dict(who="legionary", stance="slump", expr="tired", opt=dict(shield=False))), ("stride", dict(who="legionary", stance="stride", pose="spear", hold="pilum", expr="angry", opt=dict(shield=False), view="side")),
            ("crouch", dict(who="bituitus", stance="crouch", pose="sword_low", hold="celtic_down", expr="worried", opt=dict(sword_out=True))), ("weight on one leg", dict(who="pharnaces", stance="weight", pose="think", expr="smug"))]),
        ("HANDS: props pass between thumb and fingers", [("cup: bowl on the palm", dict(who="mith_king", pose="offer", hold="poison_bowl", zoom=1)), ("grip: a shaft", dict(who="guard", pose="spear", hold="spear", opt=dict(shield=False), zoom=1)), ("grip: a hilt", dict(who="bituitus", pose="sword_up", hold="celtic", opt=dict(sword_out=True), zoom=1)), ("pinch: a bottle", dict(who="mith_boy", pose="pinch", hold="bottle", zoom=1)),
            ("fist, and open (a mitten)", dict(who="mith_old", pose="wave", zoom=1)), ("point", dict(who="sulla", pose="point", zoom=1))]),
    ]
    s, c = new_frame(cw * 6, ch * len(rows_) + 80); c.clear(C("#7f93a8")); doodle.LIGHT[0] = (-0.5, -1.0); sil = skia.Paint(ColorFilter=skia.ColorFilters.Blend(C("#141018"), skia.BlendMode.kSrcIn))
    for r, (title, items) in enumerate(rows_):
        y0 = 80 + r * ch
        if title: label(c, title, 30 + len(title) * 9, y0 + 30, 30)
        for i, (lab_, kw) in enumerate(items):
            kw = dict(kw); x = i * cw + cw * .4; y = y0 + ch - 120; fn = kw.pop("fn", None); zoom = kw.pop("zoom", 0)
            def draw(c, sc, x, y):
                if fn: c.save(); c.translate(x, y); c.scale(sc / .72, sc / .72); fn(c, 0, 0); c.restore()
                elif zoom: c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 215, y - 560, x + 330, y + 30)); actor(c, kw.get("who"), x - 30, y + 440, sc * 1.75, at="feet", ground=False, **{k: v for k, v in kw.items() if k != "who"}); c.restore()
                else: actor(c, kw.get("who"), x, y, sc, at="feet", **{k: v for k, v in kw.items() if k != "who"})
            draw(c, .72, x, y); label(c, lab_, x, y + 62, 22)
            lying = str(kw.get("stance", "")).startswith("lie")
            if not zoom: c.saveLayer(None, sil); draw(c, .2, x + (0 if lying else cw * .44), y - (330 if lying else 0)); c.restore()      # the same figure, black, about 270 px high on the full sheet's scale
    save(s, out("poses.png"))

def samples():
    """the four sample frames side by side"""
    names = ["frame_a_king_drinks.png", "frame_b_boy_night.png", "frame_c_old_king_cup.png", "frame_d_general_low.png"]; s, c = new_frame(2160, 960); c.clear(C("#101014"))
    for i, n in enumerate(names): c.drawImageRect(skia.Image.open(out(n)), skia.Rect.MakeXYWH(i * 540, 0, 536, 954), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    s.makeImageSnapshot().save(out("samples_sheet_r5.jpg"), skia.kJPEG, 92)

def phone():
    """contact sheets at phone size (270 x 480 each) for the first-view check"""
    names = sorted(f for f in os.listdir(OUT_DIR) if (f.startswith("frame_") or f.startswith("place_")) and f.endswith(".png")); n = len(names); cols = 7; rows = (n + cols - 1) // cols
    s = skia.Surface(cols * 280 + 10, rows * 490 + 10); c = s.getCanvas(); c.clear(C("#202028"))
    for i, f in enumerate(names): im = skia.Image.open(out(f)); c.drawImageRect(im, skia.Rect.MakeXYWH(10 + (i % cols) * 280, 10 + (i // cols) * 490, 270, 480), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    s.makeImageSnapshot().save(out("_phone_check.png"), skia.kPNG)

JOBS = {"cast": lambda: (cast_1(), cast_2(), cast_3(), cast_4()), "cast1": cast_1, "cast2": cast_2, "cast3": cast_3, "cast4": cast_4, "props": props, "places": places, "frames": lambda: (frame_a(), frame_b(), frame_c(), frame_d(), samples()),
        "a": frame_a, "b": frame_b, "c": frame_c, "d": frame_d, "phone": phone, "poses": poses, "samples": samples}
if __name__ == "__main__":
    for k in (sys.argv[1:] or ["cast", "poses", "props", "places", "frames", "phone"]): JOBS[k](); print("done", k)
