"""Mithridates, the Poison King: the cast, the props and the places.
Hellenistic Pontus on the Black Sea, about 120 to 63 BC. Greek-Persian court, late-Republic Romans, one Gaul. Nothing medieval.

The story's colours: Black Sea teal, Pontic purple and gold for the court, Roman red, and one sickly green kept for poison only.

How to use (see mithridates_demo.py for worked frames):
    P = throne_hall(c)                      # a place draws itself and its light, and returns anchors and sometimes P["front"]
    actor(c, "mith_king", 560, 700, .8, view="34", face=1, pose="drink", expr="smug", hold="poison_drink")
    P["front"](c)                           # foreground pieces of the place, if it has any
    finish(c); caption(c, [...], hot=[...])
Every character goes through actor(); CAST lists the names. Views: "front", "34", "side", "back". face: 1 looks right, -1 looks left."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
import doodle
from doodle import *
from places import *

TEAL, TEAL_D, PURPLE, PURPLE_D, GOLD, RED, RED_D, POISON, CREAM, BRONZE, LEATHER = "#2f8a98", "#1f5f74", "#6a3a92", "#4b2a73", "#e9c65a", "#b8323c", "#8f1f2c", "#a8e04a", "#efe9dc", "#c9a24a", "#6b4a3a"
HERB = "#74864a"                                                          # plants are a dull olive, so the poison green stays the only bright green

# ------------------------------------------------------------ faces and poses
EXPR = {
    "neutral": dict(eyes="dot", brows="flat", mouth="flat"), "smug": dict(eyes="half", brows="flat", mouth="smirk"), "happy": dict(eyes="happy", brows="up", mouth="open"),
    "smile": dict(eyes="dot", brows="up", mouth="smile"), "angry": dict(eyes="angry", brows="angry", mouth="grit"), "stern": dict(eyes="dot", brows="angry", mouth="flat"),
    "sad": dict(eyes="closed", brows="sad", mouth="frown"), "scared": dict(eyes="wide", brows="sad", mouth="wavy", sweat=True), "shocked": dict(eyes="wide", brows="up", mouth="o"),
    "suspicious": dict(eyes=("half", "dot"), brows=("angry", "up"), mouth="flat"), "tired": dict(eyes="half", brows="sad", mouth="flat"), "sleep": dict(eyes="closed", brows="flat", mouth="o"),
    "shout": dict(eyes="angry", brows="angry", mouth="shout"), "wait": dict(eyes="dot", brows="up", mouth="flat"), "grief": dict(eyes="closed", brows="sad", mouth="frown", tear=True),
    "sick": dict(eyes="half", brows="sad", mouth="wavy", skin="#e3f0c8", tint="#b4c79a"), "calm": dict(eyes="closed", brows="flat", mouth="smile"), "talk": dict(eyes="dot", brows="up", mouth="open"),
    "grin": dict(eyes="half", brows="angry", mouth="grin"), "worried": dict(eyes="dot", brows="sad", mouth="wavy"),
    "dying": dict(eyes="drowsy", brows="sad", mouth="flat"), "dead": dict(eyes="shut", brows="flat", mouth="flat"),     # dead: straight shut lids, flat mouth; never the curved lids or open "o" of "sleep"
}
VIEW_YAW = {"front": 10, "34": 35, "side": 66, "back": 0}

def _poses(o):
    """arm poses for a figure that looks right. Each arm: (elbow, wrist, hand) as offsets from its shoulder. a = the leading arm, b = the other. o = how far the belly sticks out."""
    ha = ((o, 86), (o + 2, 164), "open"); hb = ((-o, 84), (-o - 6, 158), "fist")
    return {
        "stand": dict(a=ha, b=hb), "hips": dict(a=((o + 50, 70), (o - 6, 148), "fist"), b=((-o - 50, 74), (-o + 10, 150), "fist")),
        "point": dict(a=((76, 12), (156, -20), "point"), b=hb, rot=3), "drink": dict(a=((84, 50), (50, -40), "cup"), b=hb, head_rot=-8, rot=-2),
        "hold": dict(a=((o, 80), (8, 116), "grip"), b=hb), "pinch": dict(a=((o + 30, 60), (o + 60, -10), "pinch"), b=hb, head_rot=4), "carry": dict(a=((o + 20, 70), (o + 70, 60), "cup"), b=((-o - 10, 70), (-o + 60, 80), "cup")), "offer": dict(a=((70, 56), (150, 34), "cup"), b=hb, rot=2),
        "think": dict(a=((o - 4, 66), (-10, -20), "fist"), b=((-o, 90), (10, 132), "fist"), head_rot=6),
        "up": dict(a=((86, -28), (114, -118), "open"), b=((-82, -18), (-122, -102), "open")), "shrug": dict(a=((o + 22, 60), (o + 88, 22), "open"), b=((-o - 22, 64), (-o - 82, 30), "open"), head_rot=8),
        "fist": dict(a=((82, 8), (74, -88), "fist"), b=hb, rot=2), "spear": dict(a=((o + 8, 74), (o + 36, 128), "grip"), b=hb), "sword_up": dict(a=((84, -8), (124, -92), "grip"), b=hb, rot=3),
        "sword_low": dict(a=((o + 8, 78), (o + 44, 146), "grip"), b=hb), "cower": dict(a=((o, 48), (34, -28), "open"), b=((-o, 50), (-34, -32), "open"), rot=-6, head_rot=-6),
        "mix": dict(a=((o - 8, 92), (8, 150), "grip"), b=((-o + 10, 92), (-34, 158), "open"), head_rot=8), "read": dict(a=((o, 72), (44, 100), "grip"), b=((-o, 72), (-44, 100), "grip"), head_rot=6),
        "wave": dict(a=((92, -8), (132, -88), "open"), b=hb), "plead": dict(a=((70, 60), (130, 10), "open"), b=((-40, 80), (60, 40), "open"), rot=5), "shield": dict(a=((o + 8, 74), (o + 36, 128), "grip"), b=None),
        "sleep": dict(a=((o - 20, 90), (10, 150), "open"), b=hb),
        "limp": dict(a=((o - 2, 90), (o + 8, 168), "open"), b=((-o + 2, 90), (-o - 8, 168), "open")),
        "_crown": dict(a=((100, -70), (34, -176), "grip"), b=((-100, -66), (-34, -172), "grip")),                    # both hands at the temples, tying a band round the head (the in-between of a diadem going from hand to head)                    # both arms loose and hanging, mirror images (a dying or dead body); a hand that holds something keeps its grip
        "raise": dict(a=((o + 14, 36), (o + 56, -58), "cup"), b=((-o + 24, 80), (22, 108), "open"), head_rot=5),          # a bowl held up at eye level, arm out; the other hand on the lap (seated: keeps it above the caption)
        "lap": dict(a=((o, 76), (o + 40, 104), "cup"), b=((-o + 24, 80), (22, 108), "open")),                              # both hands in front at the lap: a seated figure cut by the frame "back_hands": dict(a=((o - 10, 90), (o - 50, 150), None), b=((-o + 10, 90), (-o + 50, 150), None)),
    }
POSES = sorted(_poses(70))

# ------------------------------------------------------------ small things held in the hand: f(c, hx, hy, hand angle, d)
def _held(name):
    return {
        "bowl": lambda c, x, y, a, d: phiale(c, x - d * 4, y - 40, 1.0), "poison_bowl": lambda c, x, y, a, d: phiale(c, x - d * 4, y - 40, 1.0, liquid=POISON),
        "bowl_drink": lambda c, x, y, a, d: phiale(c, x - d * 30, y - 30, 1.0, tilt=-24 * d), "poison_drink": lambda c, x, y, a, d: phiale(c, x - d * 30, y - 30, 1.0, liquid=POISON, tilt=-24 * d),
        "cup": lambda c, x, y, a, d: kylix(c, x, y + 26, .9), "bowl_empty": lambda c, x, y, a, d: phiale(c, x - d * 4, y - 40, 1.0, liquid=None, tilt=20 * d), "vial": lambda c, x, y, a, d: bottle(c, x, y + 30, 1.1), "bottle": lambda c, x, y, a, d: bottle(c, x, y + 30, 1.1), "clay_bottle": lambda c, x, y, a, d: bottle(c, x, y + 30, 1.1, kind="clay"), "herbs": lambda c, x, y, a, d: herbs(c, x, y - 30, .8), "sword": lambda c, x, y, a, d: blade(c, x, y - 4, 12 * d, .9, "xiphos"),
        "sword_down": lambda c, x, y, a, d: blade(c, x, y - 4, 180 - 28 * d, .9, "xiphos"), "celtic": lambda c, x, y, a, d: blade(c, x, y - 4, 14 * d, 1.0, "celtic"),
        "celtic_down": lambda c, x, y, a, d: blade(c, x, y - 4, 180 - 20 * d, 1.0, "celtic"), "gladius": lambda c, x, y, a, d: blade(c, x, y - 4, 20 * d, .9, "gladius"),
        "spear": lambda c, x, y, a, d: spear(c, x, y - 40, 760, ang=3 * d), "pilum": lambda c, x, y, a, d: pilum(c, x, y - 30, 700, ang=4 * d), "scroll": lambda c, x, y, a, d: scroll(c, x + d * 6, y - 76, 120, 150, 5, seal=False),
        "pestle": lambda c, x, y, a, d: (c.drawLine(x, y - 30, x - d * 26, y + 70, strokep(INK, 30)), c.drawLine(x, y - 30, x - d * 26, y + 70, strokep(C("#b9b2a6"), 18))),
        "bowl_empty_down": lambda c, x, y, a, d: phiale(c, x + d * 40, y - 10, 1.0, liquid=None, tilt=118 * d), "ticket_crushed": lambda c, x, y, a, d: ticket_crushed(c, x, y - 40, .9, "3"),
        "seal": lambda c, x, y, a, d: seal_stamp(c, x, y - 10, 1.0),
        "diadem": lambda c, x, y, a, d: diadem_prop(c, x, y - 20, .8), "standard": lambda c, x, y, a, d: standard(c, x, y + 250, 1.0), "staff": lambda c, x, y, a, d: (c.drawLine(x, y - 190, x + d * 8, y + 330, strokep(INK, 26)), c.drawLine(x, y - 190, x + d * 8, y + 330, strokep(C("#8c5c40"), 14))),
    }[name]
HELD = ["bowl_empty", "bowl_empty_down", "ticket_crushed", "seal", "bottle", "clay_bottle", "herbs", "bowl", "poison_bowl", "bowl_drink", "poison_drink", "cup", "vial", "sword", "sword_down", "celtic", "celtic_down", "gladius", "spear", "pilum", "scroll", "pestle", "diadem", "standard", "staff"]

# ------------------------------------------------------------ the cast: each spec(view, d, **options) returns what person() needs
def front_only(f): return lambda c, i: None if i["back"] else f(c, i)
def _tf(*a, **k): return front_only(trim_front(*a, **k))
def S(head, body, arm=None, cloak=None, scale=1.0, behind=None, front=None): return dict(head=head, body=body, arm=arm or {}, cloak=cloak, scale=scale, behind=behind, front=front)
BARE = dict(bare=True, short=True)

def _mith(age):
    def spec(view, d, crowned=None, wild=False, cloak=True):
        """Mithridates. Same marks at every age: the lion's mane of hair swept up from the brow, heavy brows, a mole under his left eye, purple. crowned: wears the diadem (default: not as a boy)."""
        old = age == "old"; crowned = (age != "boy") if crowned is None else crowned
        head = dict(hair="wild", hair_col="silver" if old else "brown", seed=4, marks=("mole", "wrinkles") if old else ("mole",), brow_w=1.45, hat=diadem(wind=d) if crowned else None)
        if age == "boy":
            cl = "#7d6a9a" if wild else "#8a5fb4"
            body = dict(build="slim", robe=False, skirt=True, length=392, foot=516, cloth=cl, legs=None, shoe="sandal", shoes=LEATHER, clothing=([pelt()] if wild else [hem(GOLD, 14)]) + [girdle(LEATHER if wild else GOLD, 306, 10)])
            return S(head, body, BARE, scale=.8)
        if old:
            body = dict(build="stout", cloth="#6a4590", clothing=[pleats(4, 340), _tf("#cfae52", 5), hem("#cfae52", 20, "#3d2460"), girdle("#cfae52", 348), chlamys("#3d2460", "#cfae52", side=-1)])
            return S(head, body, dict(cuff="#cfae52"), dict(color="#3d2460", trim="#cfae52", lining="#2e1a4a") if cloak else None, scale=.97)
        body = dict(build="mid", cloth="#7a46a8", clothing=[pleats(4, 340), _tf(GOLD, 5), hem(GOLD, 22, PURPLE_D), girdle(GOLD, 344), chlamys(PURPLE_D, GOLD, side=-1)])
        return S(head, body, dict(cuff=GOLD), dict(color=PURPLE_D, trim=GOLD, lining="#3a2060") if cloak else None)
    return spec

def _father(view, d):
    """Mithridates V, the murdered king: diadem, dark curled hair and a full beard, gold-ochre robe under a wine cloak."""
    return S(dict(hair="curls", hair_col="brown", beard="brown", hat=diadem(wind=d)), dict(build="stout", cloth="#7a2030", clothing=[pleats(4, 340), hem(GOLD, 20, "#7a2030"), wrap("#d9a83a", "#7a2030", side=-1)]), BARE)
def _mother(view, d, jailed=False):
    """Laodice, the regent: a rose mantle drawn over the head, a gold crescent diadem. jailed=True: the same woman in grey, no gold."""
    v, cl, tr = ("#8d8794", "#a79aa6", "#77717e") if jailed else ("#b0527a", "#dc9ab2", "#b0527a")
    return S(dict(hair="bun", hair_col="black", hat=veil(v, None if jailed else GOLD)), dict(build="mid", cloth=cl, clothing=[pleats(5, 310), overfold(cl, 300, trim=tr, pins=None if jailed else GOLD), hem(tr, 16)]), BARE, scale=.96)
def _guardian(n):
    def spec(view, d):
        """the two guardians. 1: a lean Persian courtier in a rust cap and trousers. 2: a broad old Greek in a slate wrap."""
        if n == 1: return S(dict(hat=kyrbasia("#a8563a", GOLD), beard="black"), dict(build="slim", robe=False, skirt=True, length=470, cloth="#a8563a", legs="#3f5a6a", leg_fx=leg_zigzag(GOLD), shoe="boot", shoes="#5a3a34",
                                 clothing=[_tf(GOLD, 4), zigzag(GOLD, 416, 10, 6), belt("#3d3438", GOLD, 336)]), dict(cuff=GOLD), scale=1.04)
        return S(dict(hair="bald_sides", hair_col="grey", beard="grey"), dict(build="wide", cloth="#5a6a7c", clothing=[pleats(4, 340), wrap("#aab4c2", None, side=1)]), BARE, scale=.94)
    return spec
def _pharnaces(view, d, crowned=False):
    """the son who took what was left: black cropped hair, Black Sea teal, gold trim. crowned=True once he has the diadem."""
    return S(dict(hair="short", hair_col="black", hat=diadem(wind=d) if crowned else None), dict(build="mid", robe=False, skirt=True, length=452, cloth=TEAL, legs="#27505c", shoe="boot", shoes="#3d3438", clothing=[_tf(GOLD, 4), girdle(GOLD, 336)]),
             dict(cuff=GOLD), dict(color=TEAL_D, trim=GOLD, length=474, spread=30), scale=.98)
def _daughter(n):
    def spec(view, d):
        """the two daughters (Appian: Mithridatis and Nyssa). 1: lilac peplos, hair in a knot. 2: younger, peach peplos, long black hair."""
        if n == 1: return S(dict(hair="bun", hair_col="brown", hat=fillet(GOLD)), dict(build="slim", cloth="#b9a0dc", clothing=[pleats(5, 300), overfold("#cbb8e8", 292, trim=PURPLE), hem(PURPLE, 14)]), BARE, scale=.9)
        return S(dict(hair="long", hair_col="black", hat=fillet("#f0bfa4")), dict(build="slim", cloth="#e8a98a", clothing=[pleats(5, 300), overfold("#f0bfa4", 292, trim="#b8554a"), hem("#b8554a", 14)]), BARE, scale=.82)
    return spec
def _scabbard(c, view, d, kind="celtic"):
    if view == "back": return
    c.save(); c.translate(-d * 118, 352); c.rotate(d * 24); g = Group(out=7, inn=4); g.part(rect(-14, 0, 14, 250, 8), C("#5a3a34"), shade_of("#5a3a34"), amount=7); g.part(rect(-16, 226, 16, 256, 8), C(GOLD), shade_of(GOLD, .7), amount=5)
    g.part(rect(-9, -64, 9, 4, 5), C("#8c5c40"), None); g.part(rect(-30, -8, 30, 8, 6), C(GOLD), shade_of(GOLD, .7), amount=4); g.part(oval(0, -70, 14, 12), C(GOLD), None); g.draw(c); c.restore()
def _bituitus(view, d, sword_out=False):
    """the Gaulish officer: long heavy straw hair swept back and falling to the shoulders, a drooping two-ended moustache, a gold torc, a blue tunic, checked trousers, a long sword.
    sword_out=True leaves the scabbard off (he holds the sword). (Critic ART-01: the old spiky gold hair read as a crown and the moustache as a beak.)"""
    return S(dict(hair="gaul_long", hair_col="flax", moustache="flax", seed=3), dict(build="stout", robe=False, skirt=True, length=440, cloth="#3f5fa8", legs="#b0905e", leg_fx=leg_checks("#7a2e2e"), shoe="boot", shoes="#5a3a34",
             clothing=[creases, baldric("#5a3a34", side=1), belt("#5a3a34", GOLD, 356), torc()]), {}, dict(color="#8a6a48", length=484, spread=34), scale=1.1, behind=None if sword_out else _scabbard)
def _shield_front(kind):
    def f(c, view, d, pose):
        if pose == "_none": return
        if view == "back": return
        c.save()
        if view == "side": c.translate(d * 74, 330); c.scale(.42, 1)
        else: c.translate(-d * 104, 336)
        (oval_shield if kind == "oval" else round_shield)(c, 0, 0, 1.0); c.restore()
    f.kind = kind
    return f
def _guard(view, d, n=0, shield=True):
    """a Pontic palace guard: bronze helmet with the forward-curling top, linen cuirass, a round shield with the royal star. n = 0, 1, 2 gives three unlike men."""
    return S(dict(hat=phrygian_helmet(("#c9a24a", "#b78f42", "#d2b060")[n % 3]), stubble=n % 3 == 1), dict(build=("mid", "stout", "slim")[n % 3], robe=False, skirt=True, length=452, cloth=("#4a3f6a", "#3f4a6a", "#5a3f62")[n % 3], legs=None, shoe="boot", shoes="#5a3a34",
             clothing=[pteruges("#e8dcc0", PURPLE), cuirass("#e6dccb")]), BARE, scale=(1.0, .96, 1.04)[n % 3], front=_shield_front("round") if shield else None)
def _soldier(view, d, n=0):
    """a Pontic soldier of the line: soft cap, sleeved tunic and patterned trousers"""
    return S(dict(hat=kyrbasia((TEAL_D, "#5a3f62")[n % 2])), dict(build=("mid", "slim")[n % 2], robe=False, skirt=True, length=456, cloth=("#5a3f62", TEAL_D)[n % 2], legs="#8a7a5a", leg_fx=leg_zigzag("#5a3f62"), shoe="boot", shoes="#5a3a34",
             clothing=[creases, belt("#3d3438", GOLD, 350)]), {})
def _interpreter(view, d):
    """the court interpreter: bald on top, an orange tunic under a pale wrap, usually a scroll in his hand"""
    return S(dict(hair="bald_sides", hair_col="brown"), dict(build="slim", cloth="#c9783a", clothing=[pleats(4, 340), wrap("#ead9b4", "#8a5a2c", side=1)]), BARE, scale=.95)
def _courtier(view, d, n=0):
    """generic court people. 0 Greek man in a blue wrap, 1 Persian in a grey cap, 2 a lady in a sand mantle, 3 an old man with a white beard"""
    n %= 4
    if n == 0: return S(dict(hair="short", hair_col="black"), dict(build="mid", cloth="#e2d6bd", clothing=[pleats(4, 340), wrap("#6f86a8", None, side=1)]), BARE)
    if n == 1: return S(dict(hat=kyrbasia("#7f7f96"), beard="brown"), dict(build="stout", robe=False, skirt=True, length=470, cloth="#b89a6a", legs="#5d5a7a", leg_fx=leg_zigzag("#b89a6a"), shoe="boot", clothing=[_tf("#7a2030", 4), belt("#3d3438", GOLD, 340)]), dict(cuff="#7a2030"))
    if n == 2: return S(dict(hair="bun", hair_col="brown", hat=veil("#c9b48a")), dict(build="slim", cloth="#8a6a8f", clothing=[pleats(5, 310), overfold("#8a6a8f", 300, trim="#c9b48a")]), BARE, scale=.93)
    return S(dict(hair="bald_sides", hair_col="white", beard="white", marks=("wrinkles",)), dict(build="wide", cloth="#8a6a55", clothing=[pleats(4, 340), wrap("#d9c9a8", None, side=-1)]), BARE, scale=.92)
def _taster(view, d):
    """the food taster (in the picture only, never in the words): a bald young servant in a short cream tunic with a cloth over his shoulder"""
    return S(dict(), dict(build="slim", robe=False, skirt=True, length=430, cloth="#d8cdb4", legs=None, shoe="sandal", shoes=LEATHER, clothing=[baldric("#f4efe4", side=-1, w=30), girdle("#8a5a2c", 336, 10)]), BARE, scale=.9)
def _roman(kind):
    def spec(view, d, n=0):
        """Roman and Italian civilians of the province: "man" in a toga (n=0 with a red border, n=1 older and plain), "woman" in a red-brown dress and a cream wrap, "child", "merchant"."""
        if kind == "man": return S(dict(hair=("short", "bald_sides")[n % 2], hair_col=("brown", "grey")[n % 2]), dict(build=("mid", "stout")[n % 2], cloth="#e9e1d0", clothing=[clavi(RED), pleats(3, 380), wrap("#f6f1e4", None, side=-1, curved=True, stripe=RED if n % 2 == 0 else None)]), BARE)
        if kind == "woman": return S(dict(hair="bun", hair_col="brown"), dict(build="mid", cloth="#b8554a", clothing=[pleats(5, 310), girdle(CREAM, 304, 9, knot=False), wrap("#ead9b8", None, side=1)]), BARE, scale=.94)
        if kind == "child": return S(dict(hair="tuft", hair_col="brown", seed=2), dict(build="slim", robe=False, skirt=True, length=380, foot=500, cloth="#e9e1d0", legs=None, shoe="sandal", shoes=LEATHER, clothing=[clavi(RED, 9, 30), girdle(LEATHER, 300, 8, knot=False)]), BARE, scale=.7)
        return S(dict(hair="short", hair_col="black", stubble=True), dict(build="wide", robe=False, skirt=True, length=452, cloth="#9a4a3a", legs=None, shoe="sandal", shoes=LEATHER, clothing=[creases, belt("#5a3a34", GOLD, 356)]), BARE)
    return spec
def _general(who):
    def spec(view, d, cloak=True):
        """the three generals, told apart in outline. Sulla: bare ginger head, lean, dark iron cuirass. Lucullus: broad, gold cuirass, a black crest running front to back.
        Pompey: silver cuirass, a red crest running ear to ear."""
        if who == "sulla": head, build, met, tun, ck = dict(hair="fringe", hair_col="ginger", seed=5), "slim", "#7c828c", RED_D, RED_D
        elif who == "lucullus": head, build, met, tun, ck = dict(hat=crest_helmet("#d9b24a", "#3a2c30", "fore"), stubble=True), "wide", "#d9b24a", RED, RED
        else: head, build, met, tun, ck = dict(hat=crest_helmet("#c9cfd6", RED, "cross")), "stout", "#c9cfd6", RED, RED
        body = dict(build=build, robe=False, skirt=True, length=456, cloth=tun, legs=None, shoe="boot", shoes="#6b4a3a", clothing=[pteruges("#e8dcc0", tun), cuirass(met), sash("#f1ebdd" if who == "sulla" else GOLD, 300, False)])
        return S(head, body, BARE, dict(color=ck, length=500, spread=40) if cloak else None, scale=dict(sulla=1.02, lucullus=.98, pompey=1.0)[who])
    return spec
def _legionary(view, d, shield=True, n=0):
    """a late-Republic legionary: bronze Montefortino helmet, mail shirt, red tunic, oval shield, pilum. Not the later plate armour or the rectangular shield."""
    return S(dict(hat=montefortino(("#c9a24a", "#b78f42")[n % 2]), stubble=n % 2 == 1), dict(build=("mid", "stout")[n % 2], robe=False, skirt=True, length=456, cloth=RED, legs=None, shoe="boot", shoes="#6b4a3a", clothing=[mail(), belt("#6b4a3a", GOLD, 372)]), BARE,
             front=_shield_front("oval") if shield else None)

CAST = {"mith_boy": _mith("boy"), "mith_king": _mith("king"), "mith_old": _mith("old"), "father": _father, "mother": _mother, "guardian1": _guardian(1), "guardian2": _guardian(2), "pharnaces": _pharnaces,
        "daughter1": _daughter(1), "daughter2": _daughter(2), "bituitus": _bituitus, "guard": _guard, "soldier": _soldier, "interpreter": _interpreter, "courtier": _courtier, "taster": _taster,
        "roman_man": _roman("man"), "roman_woman": _roman("woman"), "roman_child": _roman("child"), "merchant": _roman("merchant"), "sulla": _general("sulla"), "lucullus": _general("lucullus"), "pompey": _general("pompey"), "legionary": _legionary}

def _stances(d, robe):
    """whole-body attitudes. lean: spine off vertical in degrees (+ = toward where the figure faces). hip: hips pushed sideways. drop: hips lowered, in leg lengths.
    legs = (front leg, back leg), each dict(K=knee, A=ankle) in leg lengths from the standing hip, x toward where the figure faces. bend: the belly curve."""
    F = lambda K, A, **k: dict(K=(K[0] * d, K[1]), A=(A[0] * d, A[1]), **k); st = dict(K=(0, .5), A=(0, 1.0))
    if robe: Z = 2.4; F = lambda K, A, **k: dict(K=(K[0] * d * Z, 1 - (1 - K[1]) * .5), A=(A[0] * d * Z, A[1]), **k)       # under a long robe only the feet move, and they move wider
    return {
        "stand": {}, "weight": dict(lean=2, hip=-13, legs=(F((.2, .5), (.3, 1.0)), F((-.04, .5), (-.06, 1.0))), head_rot=-3),
        "lean_in": dict(lean=15, hip=-10, legs=(F((.3, .52), (.26, 1.0)), F((-.2, .5), (-.42, 1.0))), bend=.1, head_rot=3),
        "recoil": dict(lean=-16, hip=8, legs=(F((.2, .48), (.42, 1.0), toe=d), F((-.28, .56), (-.22, 1.0))), bend=-.12, head_rot=-6),
        "slump": dict(lean=9, drop=.14, legs=(F((.2, .58), (.06, 1.0)), F((.06, .6), (-.1, 1.0))), bend=.22, head_rot=12, head_dy=16),
        "stride": dict(lean=9, legs=(F((.4, .5), (.5, .98), toe=d), F((-.12, .55), (-.5, .97), toe=d)), head_rot=2),
        "proud": dict(lean=-5, hip=5, legs=(F((.1, .5), (.2, 1.0)), F((-.1, .5), (-.14, 1.0))), bend=-.1, head_rot=-5),
        "crouch": dict(lean=14, drop=.3, legs=(F((.4, .62), (.2, 1.0)), F((.1, .68), (-.24, 1.0))), bend=.2, head_rot=-6),
        "stagger": dict(lean=-8, hip=14, drop=.06, legs=(F((.34, .5), (.3, 1.0)), F((-.3, .55), (-.5, .98), toe=-d)), bend=.16, head_rot=14),
        "tiptoe": dict(lean=5, legs=(F((.06, .5), (.1, .97)), F((-.02, .5), (-.1, .97))), head_rot=-8),
        "_buckle": dict(lean=-5, drop=.22, legs=(F((.34, .56), (.1, 1.0)), F((.14, .62), (-.12, 1.0))), bend=.16, head_rot=14, head_dy=8),   # in a fall only: the knees give way
    }
STANCES = sorted(n for n in _stances(1, False) if not n.startswith("_")) + ["sit", "sit_front", "sit_ground", "kneel", "kneel2", "lie_back", "lie_side", "ride"]

def _actor_plain(c, who, x, y, s=1.0, view="34", face=1, pose="stand", expr="neutral", hold=None, at="head", rot=0, ground=True, halo=None, pitch=0, head_rot=0, opt=None, mouth=None, eyes=None, keystone=0,
          stance="stand", lean=0, hip=0, drop=0, legs=None, seat=150, hold_b=None):
    """Draw one of the cast. (x, y) = centre of the head (at="head") or the ground under the feet (at="feet"; for the lying stances: the ground under the middle of the body).
    s = 1 gives a 200 px head on an adult. view: "front", "34", "side", "back". face: 1 looks right, -1 looks left. pose: the arms, one of POSES. expr: one of EXPR.
    mouth / eyes: override the expression for speech and blinks (mouth: "flat" closed, "open", "shout" wide, "o", "smile", "grin", "grit", "frown", "wavy", "smirk"; eyes: "closed" for a blink).
    hold: what the leading hand holds, one of HELD or a function(c, hx, hy, angle, d); hold_b: the same for the other hand.
    stance: the whole body, one of STANCES -
      standing: "stand", "weight" (on one leg), "lean_in", "recoil", "slump", "stride", "proud", "crouch", "stagger", "tiptoe";
      "sit" (on a seat `seat` body units high, seen from the side or three-quarter), "sit_front", "sit_ground", "kneel" (one knee), "kneel2" (both knees),
      "lie_back" (flat on the back, seen from the side, face up), "lie_side" (asleep on the side, face to us), "ride" (astride; use rider()).
    lean / hip / drop / legs: added to the stance, so the build can vary every figure (lean in degrees toward where the figure faces, hip in body units, drop in leg lengths,
      legs = (front leg, back leg) dicts as in _stances).
    opt: options of that character (see its spec, e.g. dict(crowned=True), dict(jailed=True), dict(n=1)). keystone is no longer used: a low camera is made by placing and size (see ARTIST.md).
    Deterministic: the same call always draws the same picture. Returns dict(x, y, k, foot, hand): head centre, real scale, ground line."""
    d = 1 if face >= 0 else -1
    lying = stance in ("lie_back", "lie_side")
    if stance == "lie_back": view = "side"
    if stance == "lie_side" and view in ("side", "back"): view = "34"
    spec = CAST[who](view, d, **(opt or {})); k = s * spec["scale"]; back = view == "back"; side = view == "side"
    body = dict(spec["body"]); sh, be, _ = BUILD[body.get("build", "mid")]; FT = body.get("foot") or FOOT; robe = body.get("robe", True)
    L0 = body.get("length") or (578 if robe else 446); head_dy = 0
    # ---- the whole-body stance
    if stance in ("sit", "sit_front", "sit_ground", "kneel", "kneel2", "ride") or lying:
        if robe: body["length"] = L0 = min(L0, 404)                       # a long robe folds at the hip: the lap and shins are drawn as cloth round each leg
        hy0 = L0 - 40; LL = FT - 24 - hy0; G = lambda K, A, **kw: dict(K=(K[0] * d, K[1]), A=(A[0] * d, A[1]), **kw); gy = 1.0
        if stance == "sit": dr = (FT - seat - hy0) / LL; ky = dr - .06; ST = dict(drop=dr, lean=-3, legs=(G((.62, ky), (.66, gy), toe=d), G((.5, ky + .03), (.44, gy), toe=d)))
        elif stance == "sit_front": dr = (FT - seat - hy0) / LL; ST = dict(drop=dr, legs=(dict(K=(d * .1, dr + .1), A=(d * .16, gy)), dict(K=(-d * .1, dr + .1), A=(-d * .16, gy))))
        elif stance == "sit_ground": dr = (FT - 24 - 36 - hy0) / LL; ST = dict(drop=dr, lean=-8, legs=(G((.62, dr - .5), (1.0, gy), toe=d), G((.7, gy - .12), (1.28, gy - .04), toe=d)), bend=.1)
        elif stance == "kneel": dr = .46; ST = dict(drop=dr, lean=4, legs=(G((.62, dr + .02), (.6, gy), toe=d), G((.1, gy - .02), (-.62, gy + .04))))
        elif stance == "kneel2": dr = .5; ST = dict(drop=dr, lean=8, legs=(G((.42, gy - .04), (-.3, gy + .04)), G((.3, gy - .02), (-.46, gy + .04))), bend=.1)
        elif stance == "ride": ST = dict(lean=-4, legs=((G((.44, .56), (.1, 1.12), toe=d), None) if view != "back" else (dict(K=(.3, .5), A=(.34, .98)), dict(K=(-.3, .5), A=(-.34, .98)))))
        elif stance == "lie_back": ST = dict(legs=(G((.03, .5), (.0, 1.0), toe=d), G((.1, .5), (.14, .96), toe=d)))
        else: ST = dict(legs=(G((.42, .42), (.0, .82)), G((.5, .56), (.16, .98))), bend=.12, head_rot=d * 22 / 1)
    else:
        ST = dict(_stances(d, robe)[stance])
        if robe and ST.get("drop"): body["length"] = L0 = L0 - ST["drop"] * 130; ST["drop"] = ST["drop"] * 130 / 38
        hy0 = L0 - 40; LL = FT - 24 - hy0
    lg = legs if legs is not None else ST.get("legs")
    if robe and lg is not None and (lying or stance in ("sit", "sit_front", "sit_ground", "kneel", "kneel2", "ride")): lg = tuple(None if q is None else dict(q, wrap=True) for q in lg)
    if lg is not None: lg = (lg[1], lg[0]) if d > 0 else (lg[0], lg[1])                 # (front, back) -> (screen left, screen right)
    if legs is not None: lg = tuple(None if q is None else dict(q, **{kk: (q[kk][0] * d, q[kk][1]) for kk in ("K", "A", "knee", "foot") if kk in q}) for q in lg)
    t_lean = (ST.get("lean", 0) + lean) * d; t_hip = (ST.get("hip", 0) + hip) * d; t_drop = (ST.get("drop", 0) + drop) * LL
    if ST.get("bend") and not back: body["bend"] = body.get("bend", 0) + ST["bend"] * d
    head_dy = ST.get("head_dy", 0); st_hrot = ST.get("head_rot", 0) * (1 if lying else d)
    # ---- where it stands
    if lying:
        rot = rot - 90 * d; ground = False
        if at == "feet": x, y = x - d * 300 * k, y - (104 if stance == "lie_back" else be * .92) * k
        c.drawPath(oval(x + d * 300 * k, y + (104 if stance == "lie_back" else be * .92) * k + 4, 420 * k, 26 * k), fillp(C("#1a1020", 105), 1.5))
    elif at == "feet": y = y - FT * k - t_drop * k
    else: y = y                                                           # at="head": the head centre is where the STANDING head would be; a drop lowers it
    if at == "head" and not lying: y = y - t_drop * k
    head = dict(spec["head"]); head.update(EXPR[expr]); head["yaw"] = 0 if back else VIEW_YAW[view] * d; head["pitch"] = pitch
    if mouth: head["mouth"] = mouth
    if eyes: head["eyes"] = eyes
    P = _poses(be - sh + 6)[pose]; A = dict(spec["arm"]); A.setdefault("reach", 1.0); A.setdefault("w", 50); arms, far = [], []; hands = {}
    for key in ("b", "a"):
        if P.get(key) is None: continue
        e, w, hand = P[key]; lead = key == "a"; hang = w[1] >= 130
        if pose == "limp" and (hold if lead else hold_b): hand = "grip"           # a loose arm still grips what it holds
        if side: shx = d * 12 if lead else -d * 20; fx = (lambda dx: d * dx * (.22 if hang else 1)) if lead else (lambda dx: -d * abs(dx) * .3 if hang else d * abs(dx) * .8)
        else: shx = (d if lead else -d) * (sh + 2); fx = lambda dx: d * dx
        a = dict(pts=[(shx, 138), (shx + fx(e[0]), 138 + e[1]), (shx + fx(w[0]), 138 + w[1])], hand=hand, **A)
        if len(P[key]) > 3: a.update(P[key][3])
        hh = hold if lead else hold_b
        if hh: hf = _held(hh) if isinstance(hh, str) else hh; a["hold"] = lambda c, hx, hy, ang, hf=hf: hf(c, hx, hy, ang, d)
        if back and hand and hang: a["hand"] = "fist"
        (far if (side and not lead) else arms).append(a)
    ck = spec["cloak"]; cp = cape(wind=-d * (50 if side else 16 if view == "34" else 0), **ck) if (ck and not lying and stance not in ("sit", "sit_front", "sit_ground", "kneel2")) else None; gb, gf = spec["behind"], spec["front"]
    def behind(c):
        if cp and not back: cp(c)
        if gb and not lying: gb(c, view, d)
    person(c, x, y + t_drop * k, k, rot=rot + P.get("rot", 0) * d, head=head, head_rot=head_rot + P.get("head_rot", 0) * d + st_hrot, head_dy=head_dy, body=body, arms=arms, arms_behind=far, back=back, ground=ground, halo=halo,
           behind=behind, over=(lambda c: cp(c, True)) if (cp and back) else None, front=(lambda c: gf(c, view, d, pose)) if (gf and not lying) else None, lean=t_lean, hip=t_hip, drop=t_drop, legs=lg)
    if lying and gf is not None: _floor_shield(c, gf, *_shield_floor_at(x, y, k, d, stance, be))       # a shield-bearer lying down: his shield lies flat on the floor in front of him
    return dict(x=x, y=y + t_drop * k, k=k, foot=y + FT * k)

# ------------------------------------------------------------ in-betweens: any point between two poses or two stances, and a fall to the floor
LYING = ("lie_back", "lie_side")
SEATED = ("sit", "sit_front", "sit_ground", "kneel", "kneel2", "ride", "_slump_sit", "_floor", "_kneel_sym")
_NO_CLOAK = ("sit", "sit_front", "sit_ground", "kneel2", "_slump_sit", "_floor", "_kneel_sym")
FALL_SLIDE = 230                                                          # a seated figure slides this far forward off the seat (body units) before it reaches the floor

def actor(c, who, x, y, s=1.0, view="34", face=1, pose="stand", expr="neutral", hold=None, at="head", rot=0, ground=True, halo=None, pitch=0, head_rot=0, opt=None, mouth=None, eyes=None, keystone=0,
          stance="stand", lean=0, hip=0, drop=0, legs=None, seat=150, hold_b=None, pose_b=None, stance_b=None, blend=0.0, expr_b=None, fall_from=None, fall_dir=None, fall_to=None, face_b=None, view_b=None, legs_b=None,
          hold_to=None, hold_b_to=None, opt_b=None):
    """Draw one of the cast (see _actor_plain for every argument), or an in-between of two drawings.

    In-betweens (all new arguments optional; without them the drawing is the plain one):
      pose_b, stance_b, expr_b: the drawing to move toward; blend 0..1 how far (0 = pose/stance/expr exactly, 1 = pose_b/stance_b/expr_b exactly).
        Each arm's elbow and wrist travel on arcs round the shoulder and elbow (angle and length interpolate), the hand a little ahead of the elbow;
        the pose's and stance's numbers (lean, hip, drop, legs, bend, head turn, pose rot) interpolate; hand kind, expression, cloak and robe-over-lap switch at 0.5.
        Held props are drawn by the hand at every step, so they stay in it. stance_b may be any standing, sitting or kneeling stance (a body that bends and lowers),
        or "lie_back" / "lie_side" (the body goes down to the floor like a fall, but with no death face).
      stance="fall" with blend: a death. fall_from: the stance he falls from (a standing one or "sit"); fall_dir: 1 the head ends to the right of the screen, -1 to the left
        (default: backward, away from where he faces). Backward falls end in "lie_back", forward falls (fall_dir == face) go down on the knees, turn to us and end in
        "lie_side"; fall_to overrides. Eyes close during the fall, the mouth goes flat, the arms go loose; blend 1 is exactly the plain lying drawing with expr "dead"
        and pose "limp" (pose_b / expr_b override). A shield-bearer's shield leaves his arm and ends flat on the floor.
    Anchors: (x, y) means the same body point at every blend: at="head" the STANDING head of the first drawing (as in the plain kit), at="feet" the ground under its feet.
    Give blend linear in time for a fall (the gravity is built in); for pose and stance blends give it eased (in_out).
      hold_to, hold_b_to, opt_b: what the lead hand, the other hand and the costume options become at the end of the move ("-" = an empty hand / no options; None = unchanged).
        Nothing switches in one frame: everything that cannot interpolate (props, hand kinds, expression, costume, cloak) cross-dissolves between the two drawings over
        blend 0.2-0.8, on the same moving body. A diadem going from the hand onto the head (hold "diadem" -> empty, opt_b crowned) is carried by both hands to the temples
        (pose "_crown", blend 0-0.4), let go there and dissolves into the band on the head (0.3-0.5) before the arms go on to the new pose."""
    kw = dict(view=view, face=face, pose=pose, expr=expr, hold=hold, at=at, rot=rot, ground=ground, halo=halo, pitch=pitch, head_rot=head_rot, opt=opt, mouth=mouth, eyes=eyes,
              stance=stance, lean=lean, hip=hip, drop=drop, legs=legs, seat=seat, hold_b=hold_b)
    blend = float(blend or 0); un = lambda v: None if v == "-" else v
    ends = dict(hold=hold if hold_to is None else un(hold_to), hold_b=hold_b if hold_b_to is None else un(hold_b_to), opt=opt if opt_b is None else un(opt_b))
    if stance in LYING and fall_from and stance_b is None:                  # the body after a fall: the fall's last drawing, at the fall's anchor (so it does not jump)
        return _actor_fall(c, who, x, y, s, kw, 1.0, fall_from, fall_dir, stance, True, None, None)
    if stance == "fall" or (stance_b in LYING and stance not in LYING):
        death = stance == "fall"
        return _actor_fall(c, who, x, y, s, kw, max(0.0, min(1.0, blend)), fall_from if death else stance, fall_dir, (fall_to or stance_b) if death else stance_b, death,
                           None if death else pose_b, None if death else expr_b)      # a death always ends limp with the dead face, whatever the target fields say
    moving = pose_b is not None or stance_b is not None or (face_b is not None and face_b != face) or (view_b is not None and view_b != view) or legs_b is not None \
        or any(ends[k] != kw[k] for k in ("hold", "hold_b", "opt"))
    if not moving or blend <= 0: return _actor_plain(c, who, x, y, s, **kw)
    if blend >= 1 and (stance_b is None or stance_b == stance):
        kw.update(pose=pose_b or pose, expr=expr_b or expr, face=face if face_b is None else face_b, view=view_b or view, legs=legs if legs_b is None else legs_b, **ends); return _actor_plain(c, who, x, y, s, **kw)
    return _actor_blend(c, who, x, y, s, kw, min(1.0, blend), pose_b or pose, stance_b or stance, expr_b or expr, face_b, view_b, legs_b, ends)

def _legs_abs(lg, robe, he, be, L0, FT, hip, drop):
    """legs (screen left, screen right) as knee and ankle points in body units, so legs of two stances with different hips can be mixed"""
    hy0 = L0 - 40; LL = FT - 24 - hy0; out = []
    for i, sd in enumerate((-1, 1)):
        P = doodle.STAND_LEG if lg is None else lg[i]
        if P is None: out.append(None); continue
        hx0 = sd * (he if robe else be) * .36; hx = hx0 + hip; hy = hy0 + drop
        ax, ay = (hx0 + P["A"][0] * LL, hy0 + P["A"][1] * LL) if "A" in P else (hx0 + P["foot"][0] * LL, hy0 + P["foot"][1] * LL)
        kx, ky = (hx0 + P["K"][0] * LL, hy0 + P["K"][1] * LL) if "K" in P else ((hx + ax) / 2 + P["knee"][0] * LL, (hy + ay) / 2 + P["knee"][1] * LL)
        out.append(dict(K=(kx, ky), A=(ax, ay), toe=P.get("toe"), wrap=bool(P.get("wrap")), cloth=bool(P.get("cloth"))))
    return out

def _legs_rel(la, robe, he, be, L0, FT):
    hy0 = L0 - 40; LL = FT - 24 - hy0; out = []
    for i, sd in enumerate((-1, 1)):
        q = la[i]
        if q is None: out.append(None); continue
        hx0 = sd * (he if robe else be) * .36; r = dict(K=((q["K"][0] - hx0) / LL, (q["K"][1] - hy0) / LL), A=((q["A"][0] - hx0) / LL, (q["A"][1] - hy0) / LL))
        if q.get("toe") is not None: r["toe"] = q["toe"]
        if q.get("wrap"): r["wrap"] = True
        if q.get("cloth"): r["cloth"] = True
        out.append(r)
    return tuple(out)

def _cfg(who, view, d, stance, pose, opt=None, legs=None, lean=0, hip=0, drop=0, seat=150, s=1.0, hold=None, hold_b=None):
    """every number of one plain drawing (the same arithmetic as _actor_plain), so two drawings can be mixed"""
    lying = stance in LYING
    if stance == "lie_back": view = "side"
    if stance == "lie_side" and view in ("side", "back"): view = "34"
    if stance == "_kneel_sym": view = "front"
    spec = CAST[who](view, d, **(opt or {})); k = s * spec["scale"]; back = view == "back"; side = view == "side"
    body = dict(spec["body"]); sh, be, he = BUILD[body.get("build", "mid")]; FT = body.get("foot") or FOOT; robe = body.get("robe", True)
    L0 = body.get("length") or (578 if robe else 446); seated = stance in SEATED or lying
    if seated:
        if robe: L0 = min(L0, 404)
        hy0 = L0 - 40; LL = FT - 24 - hy0; G = lambda K, A, **kw: dict(K=(K[0] * d, K[1]), A=(A[0] * d, A[1]), **kw); gy = 1.0
        if stance == "sit": dr = (FT - seat - hy0) / LL; ky = dr - .06; ST = dict(drop=dr, lean=-3, legs=(G((.62, ky), (.66, gy), toe=d), G((.5, ky + .03), (.44, gy), toe=d)))
        elif stance == "_slump_sit": dr = (FT - seat - hy0) / LL; ky = dr - .05; ST = dict(drop=dr + .04, lean=17, legs=(G((.66, ky), (.7, gy), toe=d), G((.54, ky + .03), (.5, gy), toe=d)), bend=.24, head_rot=20, head_dy=10)
        elif stance == "sit_front": dr = (FT - seat - hy0) / LL; ST = dict(drop=dr, legs=(dict(K=(d * .1, dr + .1), A=(d * .16, gy)), dict(K=(-d * .1, dr + .1), A=(-d * .16, gy))))
        elif stance == "sit_ground": dr = (FT - 24 - 36 - hy0) / LL; ST = dict(drop=dr, lean=-8, legs=(G((.62, dr - .5), (1.0, gy), toe=d), G((.7, gy - .12), (1.28, gy - .04), toe=d)), bend=.1)
        elif stance == "_floor": dr = (FT - 24 - 36 - hy0) / LL; ST = dict(drop=dr, lean=-16, legs=(G((.6, dr - .34), (1.08, gy), toe=d), G((.74, gy - .1), (1.24, gy - .02), toe=d)), bend=.06, head_rot=12)
        elif stance == "kneel": dr = .46; ST = dict(drop=dr, lean=4, legs=(G((.62, dr + .02), (.6, gy), toe=d), G((.1, gy - .02), (-.62, gy + .04))))
        elif stance == "kneel2": dr = .5; ST = dict(drop=dr, lean=8, legs=(G((.42, gy - .04), (-.3, gy + .04)), G((.3, gy - .02), (-.46, gy + .04))), bend=.1)
        elif stance == "_kneel_sym": dr = .52; ST = dict(drop=dr, legs=(G((.06, gy - .05), (.06, gy - .01)), G((-.06, gy - .05), (-.06, gy - .01))))   # on both knees facing us: a mirror image of itself
        elif stance == "ride": ST = dict(lean=-4, legs=((G((.44, .56), (.1, 1.12), toe=d), None) if view != "back" else (dict(K=(.3, .5), A=(.34, .98)), dict(K=(-.3, .5), A=(-.34, .98)))))
        elif stance == "lie_back": ST = dict(legs=(G((.03, .5), (.0, 1.0), toe=d), G((.1, .5), (.14, .96), toe=d)))
        else: ST = dict(legs=(G((.42, .42), (.0, .82)), G((.5, .56), (.16, .98))), bend=.12, head_rot=d * 22 / 1)
    else:
        ST = dict(_stances(d, robe)[stance])
        if robe and ST.get("drop"): L0 = L0 - ST["drop"] * 130; ST["drop"] = ST["drop"] * 130 / 38
        hy0 = L0 - 40; LL = FT - 24 - hy0
    lg = legs if legs is not None else ST.get("legs")
    if robe and lg is not None and seated: lg = tuple(None if q is None else dict(q, wrap=True) for q in lg)
    if lg is not None: lg = (lg[1], lg[0]) if d > 0 else (lg[0], lg[1])
    if legs is not None: lg = tuple(None if q is None else dict(q, **{kk: (q[kk][0] * d, q[kk][1]) for kk in ("K", "A", "knee", "foot") if kk in q}) for q in lg)
    t_lean = (ST.get("lean", 0) + lean) * d; t_hip = (ST.get("hip", 0) + hip) * d; t_drop = (ST.get("drop", 0) + drop) * LL
    bend = body.get("bend", 0) + (ST["bend"] * d if ST.get("bend") and not back else 0)
    P = _poses(be - sh + 6)[pose]; arms = {}
    for key in ("b", "a"):
        if P.get(key) is None: arms[key] = None; continue
        e, w, hand = P[key][:3]; lead = key == "a"; hang = w[1] >= 130; hh = hold if lead else hold_b
        if pose == "limp" and hh: hand = "grip"
        if back and hand and hang: hand = "fist"
        shx = (d * 12 if lead else -d * 20) if side else (d if lead else -d) * (sh + 2)
        arms[key] = dict(e=e, w=w, hand=hand, lead=lead, hang=hang, shx=shx, side=side, d=d, far=side and not lead, hold=hh, extra=P[key][3] if len(P[key]) > 3 else None)
    wrap = bool(lg) and any(q and q.get("wrap") for q in lg)
    return dict(who=who, view=view, d=d, k=k, back=back, side=side, lying=lying, stance=stance, spec=spec, FT=FT, robe=robe, L0=L0, he=he, be=be, sh=sh,
                legs=_legs_abs(lg, robe, he, be, L0, FT, t_hip, t_drop), lean=t_lean, hip=t_hip, drop=t_drop, bend=bend, head_dy=ST.get("head_dy", 0),
                st_hrot=ST.get("head_rot", 0) * (1 if lying else d), prot=P.get("rot", 0) * d, phrot=P.get("head_rot", 0) * d, arms=arms, pose=pose,
                cloak=bool(spec["cloak"]) and not lying and stance not in _NO_CLOAK, piv=FT if (robe and not wrap) else L0 - 40,
                yaw=0 if (back or stance == "_kneel_sym") else VIEW_YAW[view] * d, off=(104 if stance == "lie_back" else be * .92))

def _fxv(a, dx):
    if a["side"]:
        if a["lead"]: return a["d"] * dx * (.22 if a["hang"] else 1)
        return -a["d"] * abs(dx) * .3 if a["hang"] else a["d"] * abs(dx) * .8
    return a["d"] * dx
def _arm_pts(a, e=None, w=None):
    e = a["e"] if e is None else e; w = a["w"] if w is None else w; sx = a["shx"]
    return [(sx, 138), (sx + _fxv(a, e[0]), 138 + e[1]), (sx + _fxv(a, w[0]), 138 + w[1])]
def _ang_to(a, b, t): return a + ((b - a + math.pi) % (2 * math.pi) - math.pi) * t
def _ang_route(a, b, t):
    """like _ang_to, but a swing of more than 120 degrees goes the way that passes lower (through the arm hanging down), never up across the chest and face:
    up -> hips took the short way and the fists crossed the chest in two frames (shot 14)"""
    sh = (b - a + math.pi) % (2 * math.pi) - math.pi
    if abs(sh) > math.radians(120):
        lg = sh - math.copysign(2 * math.pi, sh)
        if abs(lg) < math.radians(290) and math.sin(a + lg / 2) > math.sin(a + sh / 2): sh = lg
    return a + sh * t
def _arm_mix(aa, ab, t):
    """elbow on an arc round the shoulder, wrist on an arc round the elbow (angle and length interpolate); the hand leads the elbow a little"""
    te = max(0.0, min(1.0, (t - .08) / .92)); tw = max(0.0, min(1.0, t / .9))
    (ex0, ey0), (wx0, wy0), (ex1, ey1), (wx1, wy1) = aa["e"], aa["w"], ab["e"], ab["w"]
    r = ex0 * 0 + math.hypot(ex0, ey0) * (1 - te) + math.hypot(ex1, ey1) * te; an = _ang_route(math.atan2(ey0, ex0), math.atan2(ey1, ex1), te); e = (r * math.cos(an), r * math.sin(an))
    f0, f1 = (wx0 - ex0, wy0 - ey0), (wx1 - ex1, wy1 - ey1); rf = math.hypot(*f0) * (1 - tw) + math.hypot(*f1) * tw; af = _ang_route(math.atan2(f0[1], f0[0]), math.atan2(f1[1], f1[0]), tw)
    w = (e[0] + rf * math.cos(af), e[1] + rf * math.sin(af))
    pa, pb = _arm_pts(aa, e, w), _arm_pts(ab, e, w); u = t
    return [(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u) for p, q in zip(pa, pb)]

def _mix(A, B, t, disc=None):
    """a drawing part way from A to B. Numbers interpolate; things that cannot (hand kind, held prop, costume, view, which arm is behind) come from the nearer one,
    or from disc (a config) when given: the cross-dissolve draws the same moving body twice, once with each end's discrete things"""
    t = max(0.0, min(1.0, t)); N = disc if disc is not None else (B if t >= .5 else A); m = dict(N); L = lambda a, b: a + (b - a) * t
    for key in ("L0", "lean", "hip", "drop", "bend", "head_dy", "st_hrot", "prot", "phrot", "yaw", "piv", "off"): m[key] = L(A[key], B[key])
    legs = []
    for la, lb in zip(A["legs"], B["legs"]):
        if la is None or lb is None: legs.append(lb if t >= .5 else la); continue
        q = dict(K=(L(la["K"][0], lb["K"][0]), L(la["K"][1], lb["K"][1])), A=(L(la["A"][0], lb["A"][0]), L(la["A"][1], lb["A"][1])), toe=(lb if t >= .5 else la)["toe"])
        if (la if t < .5 else lb)["wrap"]: q["wrap"] = True                                                   # the robe goes over the lap at the same step the cloak goes
        elif (la["wrap"] or lb["wrap"] or la["cloth"] or lb["cloth"]) and A["robe"]: q["cloth"] = True          # robe legs half way between standing and sitting: cloth legs under the robe
        legs.append(q)
    if A["cloak"] != B["cloak"]:                                           # a cloak taken off or put on (sitting down, lying down) fades instead of popping
        u = max(0.0, min(1.0, (t - .25) / .5)); u = u * u * (3 - 2 * u); m["cloak_a"] = (1 - u) if A["cloak"] else u
        m["cloak"] = m["cloak_a"] > .02
        if disc is None: m["spec"] = A["spec"] if A["cloak"] else B["spec"]
    m["legs"] = legs; arms = {}
    for key in ("b", "a"):
        aa, ab = A["arms"][key], B["arms"][key]
        if aa is None or ab is None: n = ab if t >= .5 else aa; arms[key] = None if n is None else dict(n, pts=_arm_pts(n)); continue
        n = ab if t >= .5 else aa
        if disc is not None and disc["arms"][key] is not None: n = disc["arms"][key]
        arms[key] = dict(n, pts=_arm_mix(aa, ab, t))
    m["arms"] = arms; return m

def _head(cfg, expr, pitch, mouth=None, eyes=None):
    head = dict(cfg["spec"]["head"]); head.update(EXPR[expr]); head["yaw"] = cfg["yaw"]; head["pitch"] = pitch
    if mouth: head["mouth"] = mouth
    if eyes: head["eyes"] = eyes
    return head

def _render(c, m, ox, oy, rot, head, head_rot, ground, halo, front_mode="on", rec=None):
    """draw a (mixed) configuration with its person origin (the standing head) at (ox, oy). front_mode "on" draws a shield on the arm, "rec" only records where it would be"""
    d, k, spec, view, back, side = m["d"], m["k"], m["spec"], m["view"], m["back"], m["side"]
    body = dict(spec["body"]); body["length"] = m["L0"]
    if m["bend"]: body["bend"] = m["bend"]
    AR = dict(spec["arm"]); AR.setdefault("reach", 1.0); AR.setdefault("w", 50); arms, far = [], []
    for key in ("b", "a"):
        ar = m["arms"][key]
        if ar is None: continue
        a = dict(pts=ar["pts"], hand=ar["hand"], **AR)
        if ar.get("extra"): a.update(ar["extra"])
        if ar["hold"]: hf = _held(ar["hold"]) if isinstance(ar["hold"], str) else ar["hold"]; a["hold"] = lambda c, hx, hy, ang, hf=hf, d=d: hf(c, hx, hy, ang, d)
        (far if ar["far"] else arms).append(a)
    ck = spec["cloak"]; cp = cape(wind=-d * (50 if side else 16 if view == "34" else 0), **ck) if (ck and m["cloak"]) else None; gb, gf = spec["behind"], spec["front"]
    def behind(c):
        if cp and not back:
            if m.get("cloak_a", 1) < 1: c.saveLayerAlpha(None, int(255 * m["cloak_a"])); cp(c); c.restore()
            else: cp(c)
        if gb and not m["lying"]: gb(c, view, d)
    def front(c):
        if rec is not None: rec["M"] = c.getTotalMatrix()
        if front_mode == "on": gf(c, view, d, m["pose"])
    person(c, ox, oy, k, rot=rot, head=head, head_rot=head_rot, head_dy=m["head_dy"], body=body, arms=arms, arms_behind=far, back=back, ground=ground, halo=halo,
           behind=behind, over=(lambda c: cp(c, True)) if (cp and back) else None, front=front if (gf and (front_mode != "on" or not m["lying"])) else None,
           lean=m["lean"], hip=m["hip"], drop=m["drop"], legs=_legs_rel(m["legs"], m["robe"], m["he"], m["be"], m["L0"], m["FT"]), piv=m["piv"])

_TURN_MID = {"sit": "sit_front", "sit_front": "sit_front", "_slump_sit": "sit_front", "kneel": "_kneel_sym", "kneel2": "_kneel_sym", "_kneel_sym": "_kneel_sym"}
def _disc_sig(cf, expr, opt):
    """everything of a drawing that cannot interpolate: if two ends differ in any of it, the move cross-dissolves"""
    return repr((expr, cf["view"], cf["cloak"], repr(sorted((opt or {}).items())), [(a and (a["hand"], repr(a["hold"]), a["far"])) for a in (cf["arms"]["a"], cf["arms"]["b"])]))
def _xdraw(c, a, draw_a, draw_b):
    """a cross-dissolve of two drawings of the same body: A at (1 - a), B added at a. Where both are the same the picture does not change at all."""
    if a <= 0: return draw_a()
    if a >= 1: return draw_b()
    c.saveLayer(None, None); c.saveLayerAlpha(None, int(round(255 * (1 - a)))); r = draw_a(); c.restore()
    c.saveLayer(None, skia.Paint(Alphaf=a, BlendMode=skia.BlendMode.kPlus)); draw_b(); c.restore(); c.restore(); return r
def _sstep(t, a0, a1): u = max(0.0, min(1.0, (t - a0) / (a1 - a0))); return u * u * (3 - 2 * u)
def _actor_blend(c, who, x, y, s, kw, t, pose_b, stance_b, expr_b, face_b=None, view_b=None, legs_b=None, ends=None):
    ends = ends or dict(hold=kw["hold"], hold_b=kw["hold_b"], opt=kw["opt"])
    d0 = 1 if kw["face"] >= 0 else -1; d1 = d0 if face_b is None else (1 if face_b >= 0 else -1)
    g = lambda stance, pose, d, view, legs, h=kw["hold"], hb=kw["hold_b"], op=kw["opt"]: _cfg(who, view, d, stance, pose, op, legs, kw["lean"], kw["hip"], kw["drop"], kw["seat"], s, h, hb)
    A = g(kw["stance"], kw["pose"], d0, kw["view"], kw["legs"]); B = g(stance_b, pose_b, d1, view_b or kw["view"], kw["legs"] if legs_b is None else legs_b, ends["hold"], ends["hold_b"], ends["opt"])
    mid = _TURN_MID.get(kw["stance"] if t < .5 else stance_b, "stand" if (kw["stance"] if t < .5 else stance_b) in _stances(1, False) else None)
    crown = kw["hold"] == "diadem" and ends["hold"] is None and bool((ends["opt"] or {}).get("crowned")) and not (kw["opt"] or {}).get("crowned") and d1 == d0
    carry = None
    if d1 != d0 and mid:                                                    # a turn to face the other way passes through the front view, arms loose, a mirror image of itself
        S = g(mid, "limp", d0 if t < .5 else d1, "front", None); S["yaw"] = 0.0
        if t < .5: u = t / .5; mA = _mix(A, S, u, A); mB = _mix(A, S, u, S); xa = _sstep(t, .1, .4); eA = eB = kw["expr"]
        else: u = (t - .5) / .5; mA = _mix(S, B, u, S); mB = _mix(S, B, u, B); xa = _sstep(t, .6, .9); eA, eB = kw["expr"], expr_b
    elif crown:                                                             # hand -> temples (carrying the band) -> let go -> on to pose_b
        H = g(kw["stance"], "_crown", d0, kw["view"], kw["legs"])               # the old stance throughout, so the body does not jump at 0.4
        if t < .4: mA = _mix(A, H, t / .4, A); mB = _mix(A, H, t / .4, B)
        else: mA = _mix(H, B, (t - .4) / .6, A); mB = _mix(H, B, (t - .4) / .6, B)
        xa = _sstep(t, .3, .5); carry = _sstep(t, 0, .4); eA, eB = kw["expr"], expr_b
    else:
        mA = _mix(A, B, t, A); mB = _mix(A, B, t, B); eA, eB = kw["expr"], expr_b
        xa = _sstep(t, .2, .8) if _disc_sig(A, kw["expr"], kw["opt"]) != _disc_sig(B, expr_b, ends["opt"]) else (1.0 if t >= .5 else 0.0)
    k = mA["k"]; oy = y - mA["FT"] * k if kw["at"] == "feet" else y
    if carry is not None and mA["arms"]["a"] is not None:                   # the band leaves the hand's grip and settles round the brow as the hands reach the temples
        def band(c, hx, hy, ang, d, u=carry): c.save(); c.translate(hx + (0 - hx) * u, hy - 20 + (-44 - (hy - 20)) * u); s_ = .8 + .3 * u; diadem_prop(c, 0, 0, s_); c.restore()
        mA["arms"]["a"] = dict(mA["arms"]["a"], hold=band)
    hd = lambda m, ex: _head(m, ex, kw["pitch"], kw["mouth"], kw["eyes"])
    dr = lambda m, ex: (lambda: _render(c, m, x, oy, kw["rot"] + m["prot"], hd(m, ex), kw["head_rot"] + m["phrot"] + m["st_hrot"], kw["ground"], kw["halo"]))
    _xdraw(c, xa, dr(mA, eA), dr(mB, eB))
    return dict(x=x, y=oy + mA["drop"] * k, k=k, foot=oy + mA["FT"] * k)

def _rotv(deg, px, py):
    r = math.radians(deg); return (px * math.cos(r) - py * math.sin(r), px * math.sin(r) + py * math.cos(r))

def _shield_floor_at(x, y, k, d, stance, be):
    """a dropped shield for a lying figure whose head (person origin) is at (x, y): flat on the floor in front of his knees"""
    gy = y + (104 if stance == "lie_back" else be * .92) * k
    return x + d * 400 * k, gy + 22 * k, k
def _floor_shield(c, gf, sx, sy, k, u=1.0, ang0=0.0, xs0=1.0):
    """the shield gf (a _shield_front) drawn at (sx, sy), u = 0 upright (turned ang0, squeezed xs0) .. 1 lying flat on the floor"""
    kind = getattr(gf, "kind", "round"); flat = 90 if kind == "oval" else 0
    c.save(); c.translate(sx, sy); c.rotate(ang0 + (flat - ang0) * u); c.scale(xs0 + (1 - xs0) * u, 1 - .66 * u)
    (oval_shield if kind == "oval" else round_shield)(c, 0, 0, k); c.restore()

def _actor_fall(c, who, x, y, s, kw, t, fall_from, fall_dir, end, death, pose_end, expr_end):
    """a body going down to the floor: knees give way (or the seated body slumps and slides off the seat), then it topples about the feet (or the hip) and lies still.
    Key drawings are mixed piecewise; the turn and the path of the body are worked out so blend 1 lands exactly on the plain lying drawing."""
    d0 = 1 if kw["face"] >= 0 else -1; fdir = fall_dir if fall_dir in (1, -1) else -d0
    if fall_from in ("sit_ground", "kneel", "kneel2", "_floor", "_kneel_sym") and fdir == d0 and end in (None, "lie_side"): fdir = -d0     # a body already on the floor cannot fall over its own legs: it sinks sideways, head to the back (a mirrored end drawing swung the legs through and lifted her, shot 15)
    fwd = fdir == d0; d1 = -fdir
    fall_from = fall_from or "stand"; seated = fall_from in SEATED; end = end or ("lie_side" if fwd else "lie_back")
    if t <= 0: return _actor_plain(c, who, x, y, s, **dict(kw, stance=fall_from))
    hold, hold_b = kw["hold"], kw["hold_b"]; hA, hB = (hold_b, hold) if fwd else (hold, hold_b)           # a forward fall turns the body through the front view: the prop stays in the same hand on screen, which is then the other arm
    pe = pose_end or "limp"; ee = expr_end or ("dead" if death else kw["expr"]); v, opt, seat = kw["view"], kw["opt"], kw["seat"]
    g = lambda st, pose, d, h=hold, hb=hold_b, ln=0, hp=0, dr=0: _cfg(who, v, d, st, pose, opt, None, ln, hp, dr, seat, s, h, hb)
    A = g(fall_from, kw["pose"], d0, ln=kw["lean"], hp=kw["hip"], dr=kw["drop"]); E = g(end, pe, d1, hA, hB); k, FT = A["k"], A["FT"]
    oA = (x, y - FT * k if kw["at"] == "feet" else y); gy = oA[1] + FT * k
    hipb = lambda m: (m["hip"], m["L0"] - 40 + m["drop"])
    if not seated:
        PsA = (oA[0], gy); feet = (0.0, FT)
        if fwd: K0, K1 = g("_kneel_sym", "limp", d0), g("_kneel_sym", "limp", d1, hA, hB); keys = [(0, A, feet, PsA), (.45, K0, feet, PsA), (.45, K1, feet, PsA)]; tr = .45; PbE = feet
        else: M = g("_buckle", "limp", d0); keys = [(0, A, feet, PsA), (.4, M, feet, PsA)]; tr = .12; PbE = feet
    elif fall_from in ("sit_ground", "kneel", "kneel2", "_floor", "_kneel_sym"):     # already low: the body tips over about the hip
        hA_ = hipb(A); PsA = (oA[0] + hA_[0] * k, oA[1] + hA_[1] * k); keys = [(0, A, hA_, PsA)]; tr = .0; PbE = hipb(E)
    else:
        hA_ = hipb(A); PsA = (oA[0] + hA_[0] * k, oA[1] + hA_[1] * k); S = g("_slump_sit", "limp", d0); keys = [(0, A, hA_, PsA), (.25, S, hipb(S), PsA)]
        if fwd:
            K0, K1 = g("_kneel_sym", "limp", d0), g("_kneel_sym", "limp", d1, hA, hB); Ps = (PsA[0] + d0 * FALL_SLIDE * .8 * k, gy)
            keys += [(.55, K0, (0.0, FT), Ps), (.55, K1, (0.0, FT), Ps)]; tr = .55; PbE = (0.0, FT)
        else:
            F = g("_floor", "limp", d0); hF = hipb(F); keys += [(.6, F, hF, (PsA[0] + d0 * FALL_SLIDE * k, gy - (FT - hF[1]) * k))]; tr = .6; PbE = hipb(E)
    phiE = -90 * d1; Psl = keys[-1][3]
    oE = (Psl[0] - d1 * PbE[1] * k, gy - E["off"] * k); PsE = (oE[0] + _rotv(phiE, *PbE)[0] * k, oE[1] + _rotv(phiE, *PbE)[1] * k); keys.append((1.0, E, PbE, PsE))
    ex = dict(kw, stance=end, pose=pe, face=d1, hold=hA, hold_b=hB, expr=ee, at="head", lean=0, hip=0, drop=0, legs=None)
    if death or t >= .5: ex.update(mouth=None, eyes=None)
    if t >= 1: return _actor_plain(c, who, oE[0], oE[1], s, **ex)
    i = max(j for j in range(len(keys) - 1) if keys[j][0] <= t and keys[j + 1][0] > keys[j][0])
    (t0, C0, Pb0, Ps0), (t1, C1, Pb1, Ps1) = keys[i], keys[i + 1]; u = (t - t0) / (t1 - t0)
    low = fall_from in ("sit_ground", "kneel", "kneel2", "_floor", "_kneel_sym")     # from the floor she sinks sideways at once: the legs stay folded and straighten only as she lands (shot 15 rose first)
    ub = u * u if low else u
    m = _mix(C0, C1, ub); Pb = (Pb0[0] + (Pb1[0] - Pb0[0]) * ub, Pb0[1] + (Pb1[1] - Pb0[1]) * ub)
    us = (1 - (1 - u) ** 2, u * u) if (seated and C1["stance"] in ("_floor", "_kneel_sym")) else (u, u)            # sliding off a seat: forward first, then down
    Ps = (Ps0[0] + (Ps1[0] - Ps0[0]) * us[0], Ps0[1] + (Ps1[1] - Ps0[1]) * us[1])
    phi = phiE * max(0.0, (t - tr) / (1 - tr)) ** (1.1 if low else 1.6) if t > tr else 0.0
    rv = _rotv(phi, *Pb); o = (Ps[0] - rv[0] * k, Ps[1] - rv[1] * k)
    if death: exn = kw["expr"] if t < .3 else ("dying" if t < .62 else ee); mo, ey = (kw["mouth"], kw["eyes"]) if t < .3 else (None, None)
    else: exn = kw["expr"] if t < .5 else ee; mo, ey = (kw["mouth"], kw["eyes"]) if t < .5 else (None, None)
    w = abs(phi) / 90; mid = _rotv(phi, 0, 300); c.drawPath(oval(o[0] + mid[0] * k, gy + 4, (190 + 230 * w) * k, 26 * k), fillp(C("#1a1020", 105), 1.5))   # the shadow on the floor stretches as the body goes down
    gf = m["spec"]["front"] or A["spec"]["front"]; rec = {}
    us_ = max(0.0, min(1.0, (t - .1) / .32)) if fwd else max(0.0, min(1.0, (t - .34) / .56)); us_ = us_ * us_ * (3 - 2 * us_)
    _render(c, m, o[0], o[1], kw["rot"] + m["prot"] + phi, _head(m, exn, kw["pitch"], mo, ey), kw["head_rot"] + m["phrot"] + m["st_hrot"], False, kw["halo"],
            front_mode="on" if us_ <= 0 else "rec", rec=rec)
    if gf is not None and us_ > 0 and "M" in rec:                          # the shield leaves the arm and lands flat on the floor
        M0 = c.getTotalMatrix(); Mf = rec["M"]; sidev = m["side"]; ap = (m["d"] * 74, 330) if sidev else (-m["d"] * 104, 336)
        p0 = Mf.mapXY(*ap); ang0 = math.degrees(math.atan2(Mf.getSkewY(), Mf.getScaleX())); sc = math.hypot(Mf.getScaleX(), Mf.getSkewY())
        fx_, fy_, _ = _shield_floor_at(oE[0], oE[1], k, d1, end, E["be"]); p1 = M0.mapXY(fx_, fy_); m0s = math.hypot(M0.getScaleX(), M0.getSkewY())
        px, py = p0.x() + (p1.x() - p0.x()) * us_, p0.y() + (p1.y() - p0.y()) * us_
        c.save(); c.resetMatrix(); _floor_shield(c, gf, px, py, sc + (k * m0s - sc) * us_, us_, ang0, .42 if sidev else 1.0); c.restore()
    return dict(x=o[0], y=o[1], k=k, foot=gy)


_SPRITES = {}
def actor_cached(c, who, x, y, s=1.0, at="head", fn=None, **kw):
    """the same picture as actor() (or rider() with fn=rider), drawn once and kept: the build should use this for every held pose, since a fresh actor() costs 0.1 to 1.4 s
    and a kept one about 2 ms. Key = every argument but x and y, and the light direction. hold must be a name from HELD (a function cannot be a key). Returns (x, y) as given."""
    import numpy as np
    key = (who, s, at, fn.__name__ if fn else "", repr(sorted(kw.items())), tuple(doodle.LIGHT[0]))
    if key not in _SPRITES:
        half = int(1150 * s * (1.5 if fn else 1.0)) + 40; sf = skia.Surface(half * 2, half * 2); cc = sf.getCanvas(); cc.clear(0)
        (fn or actor)(cc, who, half, half, s, **(kw if fn else dict(kw, at=at)))
        arr = np.frombuffer(sf.makeImageSnapshot().tobytes(), dtype=np.uint8).reshape(half * 2, half * 2, 4)[:, :, 3]; ys = np.where(arr.any(axis=1))[0]; xs = np.where(arr.any(axis=0))[0]
        l, t, r, b = (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1) if len(xs) else (0, 0, 1, 1)
        _SPRITES[key] = (sf.makeImageSnapshot(skia.IRect.MakeLTRB(l, t, r, b)), l - half, t - half)
    im, ox, oy = _SPRITES[key]; c.drawImage(im, x + ox, y + oy); return x, y

def rider(c, who, x, y, s=1.0, hs=1.0, horse_pose="stand", face=1, view="34", col="#6b4636", mane="#2a2026", horse_pose_b=None, horse_blend=0.0, **kw):
    """a figure astride a horse. (x, y) = the ground under the horse; s = the rider's scale, hs = the horse's. The horse is drawn, then the rider on its back with the near leg down its flank.
    Other arguments go to actor() (pose, expr, hold, opt...). Returns the actor's dict."""
    hb = horse_blend if (horse_pose_b and horse_pose_b != horse_pose) else 0.0
    horse(c, x, y, hs, horse_pose, flip=face < 0, col=col, mane=mane, pose_b=horse_pose_b, blend=hb); d = 1 if face >= 0 else -1
    seat_ = lambda hp: ((-150, -404) if hp == "rear" else (-30, -418), -36 if hp == "rear" else 0)          # the seat is IN the back, not on it (RR-13: the rider was perched on top)
    (sx, sy), ang = seat_(horse_pose)
    if hb: (sx1, sy1), ang1 = seat_(horse_pose_b); sx, sy, ang = sx + (sx1 - sx) * hb, sy + (sy1 - sy) * hb, ang + (ang1 - ang) * hb
    if ang: r = math.radians(ang); px, py = -165, -330; sx, sy = px + (sx - px) * math.cos(r) - (sy - py) * math.sin(r), py + (sx - px) * math.sin(r) + (sy - py) * math.cos(r)
    spec = CAST[who](view, d, **(kw.get("opt") or {})); k = s * spec["scale"]; b = spec["body"]; L0 = min(b.get("length") or 578, 404) if b.get("robe", True) else (b.get("length") or 446)
    hx, hy = x + d * sx * hs, y + sy * hs; lean_ = ang * .55
    return actor(c, who, hx - d * math.sin(math.radians(-lean_)) * 0, hy - (L0 - 58) * k, s, view=view, face=face, stance="ride", rot=d * lean_, ground=False, **kw)

# ------------------------------------------------------------ the dangerous horse: a real horse on four legs
# Redrawn 2026-12-04 after the Critic's RR-13 ("side-view head on a front-facing body, rider perched on top, legs as posts"): ONE side view for the whole animal -
# a long barrel (about 2.3 times as long as it is deep), a thick neck rising from the shoulders, a long wedge head, legs with forearm, knee, cannon, fetlock and
# pastern in front and gaskin, hock, cannon behind; the far legs darker. Same arguments, same poses, same ground point as before.
def _horse_legs(pose):
    """the four legs as joint chains (top, knee or hock, fetlock, hoof), in horse units, ground at y 0, facing right: hind near, hind far, fore near, fore far"""
    if pose == "rear": return ([(-176, -322), (-224, -190), (-170, -70), (-176, -10)], [(-140, -318), (-180, -186), (-112, -76), (-112, -10)],
                               [(132, -318), (226, -282), (214, -176), (246, -150)], [(160, -326), (256, -344), (300, -258), (322, -236)])
    hn, hf = [(-182, -322), (-224, -178), (-196, -56), (-188, -10)], [(-140, -318), (-178, -176), (-150, -56), (-140, -10)]
    fn = [(132, -316), (138, -172), (132, -56), (146, -10)]
    ff = [(164, -320), (238, -226), (204, -150), (226, -126)] if pose == "stamp" else [(166, -320), (176, -172), (168, -56), (182, -10)]
    return hn, hf, fn, ff
def _four(p): return p if len(p) == 4 else [p[0], ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2), p[1], p[2]]
def _horse_leg_path(pts, hind):
    """a horse leg with joints: wide at the top (forearm / gaskin), narrow cannon, a knob at the knee or hock and at the fetlock, a short pastern"""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    up = limb([(x0, y0), (x1, y1)], 74 if hind else 60, 38); cn = limb([(x1, y1), (x2, y2)], 34, 28); ps = limb([(x2, y2), (x3, y3)], 34, 30)
    knob = oval(x1 + (-8 if hind else 0), y1, 23, 23); fet = oval(x2, y2, 20, 19)
    return union(up, cn, ps, knob, fet)
def horse(c, x, y, s=1.0, pose="rear", flip=False, col="#6b4636", mane="#2a2026", pose_b=None, blend=0.0):
    """(x, y) = the ground under the horse. It faces right unless flip. pose: "rear" (up on its hind legs, forelegs striking), "stand", "stamp" (one foreleg up).
    s = 1 gives a horse about 470 px high at the shoulder: draw it bigger than the boy."""
    """pose_b, blend: an in-between of two horse poses (the legs and the body's tilt interpolate)."""
    hb = blend if (pose_b and pose_b != pose) else 0.0; A0 = -36 if pose == "rear" else 0
    ang = A0 + ((-36 if pose_b == "rear" else 0) - A0) * hb if hb else A0
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); px, py = -165, -330; T = lambda p: turned(p, ang, px, py) if ang else p
    dkc = shade_of(col, .7); far = shade_of(col, .62); hoof = C("#2a2026")
    def leg(g, pts, colr, hind, rot_=True):
        t = _horse_leg_path(pts, hind); hx, hy = pts[-1]; (ux, uy) = (pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1]); L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L
        hf = poly([(hx - uy * 21 - ux * 4, hy + ux * 21 - uy * 4), (hx - uy * 17 - ux * 26, hy + ux * 17 - uy * 26), (hx + uy * 19 - ux * 26, hy - ux * 19 - uy * 26), (hx + uy * 25 - ux * 2, hy - ux * 25 - uy * 2)])
        g.part(T(t) if rot_ else t, colr, shade_of(col, .5), amount=9, soft=.8); g.part(T(hf) if rot_ else hf, hoof, None)
    hind_n, hind_f, fore_n, fore_f = _horse_legs(pose)
    if hb: hind_n, hind_f, fore_n, fore_f = [[(p[0] + (q[0] - p[0]) * hb, p[1] + (q[1] - p[1]) * hb) for p, q in zip(_four(a), _four(b))] for a, b in zip((hind_n, hind_f, fore_n, fore_f), _horse_legs(pose_b))]
    c.drawPath(oval(-20, 4, 320, 30), fillp(C("#1a1020", 95), 1.5))
    tail = smooth([(-236, -452), (-282, -444), (-318, -380), (-330, -270), (-318, -186), (-296, -236), (-290, -330), (-262, -396)], k=.2)
    g = Group(); leg(g, hind_f, far, True, rot_=False); leg(g, fore_f, far, False)
    g.part(T(tail), C(mane), shade_of(mane, .6), amount=10, soft=.8); g.draw(c)
    g = Group(); leg(g, hind_n, C(col), True, rot_=False); leg(g, fore_n, C(col), False)          # the near legs go in under the body: the barrel covers their tops
    body = smooth([(214, -360), (208, -424), (128, -474), (40, -452), (-60, -456), (-176, -478), (-248, -442), (-266, -376), (-232, -318), (-160, -292), (-40, -266), (90, -270), (168, -296)], k=.2)
    neck = smooth([(96, -460), (168, -560), (236, -654), (286, -664), (300, -616), (284, -546), (246, -468), (206, -420), (150, -400)], k=.2)
    head = smooth([(262, -676), (300, -694), (338, -672), (404, -592), (436, -548), (432, -514), (402, -500), (360, -514), (318, -548), (274, -566), (250, -612)], k=.2)
    ear = poly([(272, -680), (262, -742), (296, -690)])
    mn = union(*[poly([(250 - 160 * t, -668 + 214 * t), (250 - 160 * (t + .17), -668 + 214 * (t + .17)), (250 - 160 * (t + .1) - 40, -668 + 214 * (t + .1) - 4 + 16 * math.sin(t * 9))]) for t in (0, .14, .28, .42, .56, .7, .83)],
               poly([(262, -680), (300, -686), (318, -652), (290, -660)]))
    def face(c):
        c.save(); c.rotate(ang, px, py); c.drawPath(oval(320, -634, 13, 15), fillp(C("#ffffff"))); c.drawPath(oval(324, -632, 7.5, 9.5), fillp(INK)); ink_line(c, [(300, -660), (322, -656), (344, -642)], 8)   # a wild white-rimmed eye under a hard brow
        c.drawPath(oval(414, -548, 7, 10, 20), fillp(INK)); m = poly([(430, -514), (386, -524), (392, -506)]); c.drawPath(m, fillp(C("#70303a"))); c.drawPath(m, strokep(INK, 4))
        ink_line(c, [(296, -560), (330, -590), (338, -620)], 5, shade_of(col, .5)); c.restore()                              # the cheek (jowl) line
    def muscles(c):                                                        # shoulder and hip as one line each; the ribs; the elbow and stifle shadows
        c.save(); c.rotate(ang, px, py); m_ = shade_of(col, .5)
        ink_line(c, [(150, -446), (116, -382), (124, -306)], 6, m_); ink_line(c, [(-140, -460), (-196, -392), (-184, -320)], 6, m_); ink_line(c, [(-20, -330), (40, -322), (80, -336)], 4, m_)
        c.restore()
    g.part(T(ear), C(col), dkc, amount=6); g.part(T(union(body, neck)), C(col), dkc, amount=44, soft=.9, grad=skia.Color(30, 16, 40, 70), after=muscles)          # body and neck are one coat: no line at the join
    g.part(T(head), C(col), dkc, amount=18, soft=.9, after=face); g.part(T(mn), C(mane), shade_of(mane, .6), amount=8, soft=.8); g.draw(c)
    c.save(); c.rotate(ang, px, py)
    for (qx, qy, r_) in ((462, -534, 20), (496, -552, 26), (530, -528, 17)): c.drawCircle(qx, qy, r_, fillp(C("#ffffff", 150)))                                          # breath from the nostril
    c.restore(); c.restore()

# ------------------------------------------------------------ props
def phiale(c, x, y, s=1.0, col=GOLD, liquid="#7a1f33", tilt=0):
    """the Greek drinking and offering bowl: wide, shallow, no stem. (x, y) = centre of the rim. liquid=POISON for the dose, None for empty."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); g = Group(out=7, inn=4)
    bowl = smooth([(-64, -2), (-58, 16), (-34, 33), (0, 39), (34, 33), (58, 16), (64, -2), (0, 12)], k=.2)
    g.part(bowl, C(col), dark(col, .66), amount=11, after=lambda c: [ink_line(c, [(k_, 16 - abs(k_) * .1), (k_ * .78, 33 - abs(k_) * .28)], 3.6, dark(col, .5)) for k_ in (-38, -13, 13, 38)])
    g.part(oval(0, -2, 64, 13), dark(col, .8), None, after=lambda c: (c.drawPath(oval(0, 1, 55, 9.5), fillp(C(liquid) if liquid else dark(col, .45))), c.drawPath(oval(-20, -1, 15, 3), fillp(C("#ffffff", 130))) if liquid else None))
    g.draw(c); c.drawPath(poly([(-50, 10), (-42, 8), (-30, 26), (-36, 27)]), fillp(C("#ffffff", 150))); c.restore()
    if liquid == POISON: glow(c, x, y - 6 * s, 90 * s, POISON, 120)
def kylix(c, x, y, s=1.0, col="#c8683c", band="#2c2228", liquid="#7a1f33"):
    """the Greek wine cup: a shallow bowl on a short stem with two side handles. (x, y) = under the foot."""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=7, inn=4)
    for q in (-1, 1): hp = skia.Path(); strokep(INK, 10).getFillPath(smooth([(q * 58, -74), (q * 92, -84), (q * 96, -66), (q * 62, -62)], False), hp); g.part(hp, C(col), None)
    g.part(rect(-8, -52, 8, -6, 3), C(col), dark(col, .7), amount=4); g.part(oval(0, -4, 34, 9), C(col), dark(col, .7), amount=4)
    g.part(smooth([(-70, -84), (-60, -64), (-30, -50), (0, -46), (30, -50), (60, -64), (70, -84), (0, -74)], k=.2), C(col), dark(col, .68), amount=10, after=lambda c: c.drawRect(skia.Rect.MakeLTRB(-90, -74, 90, -62), fillp(C(band))))
    g.part(oval(0, -84, 70, 12), dark(col, .8), None, after=lambda c: c.drawPath(oval(0, -82, 60, 8.5), fillp(C(liquid) if liquid else dark(col, .45)))); g.draw(c); c.restore()
def bottle(c, x, y, s=1.0, col=None, liquid=POISON, stopper="#8c5c40", kind="alabastron"):
    """a small poison bottle of the time. No clear glass and no cork: "alabastron" (a long pale stone bottle with a flat lip, banded), "clay" (a squat clay bottle with a narrow neck
    and a wax plug), "lead" (a small dull lead pot with a lid). (x, y) = under the base. What is inside cannot be seen: liquid=POISON shows as a green drip at the lip and a faint glow."""
    col = col or dict(alabastron="#e6dcc6", clay="#b0704a", lead="#8e939c")[kind]
    if liquid == POISON: glow(c, x, y - 60 * s, 60 * s, POISON, 90)
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=6.5, inn=4)
    if kind == "alabastron":
        bd = smooth([(-9, -92), (-11, -70), (-20, -40), (-21, -16), (-10, -1), (10, -1), (21, -16), (20, -40), (11, -70), (9, -92)], k=.2)
        def det(c):
            for yy, w_ in ((-58, 5), (-34, 4), (-22, 3)): c.drawPath(smooth([(-26, yy - 2), (0, yy + 3), (26, yy - 2)], False), strokep(dark(col, .7), w_))
            c.drawPath(poly([(-13, -52), (-8, -54), (-9, -14), (-14, -14)]), fillp(C("#ffffff", 130)))
        g.part(bd, C(col), dark(col, .74), amount=7, after=det); g.part(oval(0, -95, 17, 6), C(col), dark(col, .7), amount=3)
        if liquid: c2 = liquid
    elif kind == "clay":
        bd = union(smooth([(-9, -66), (-12, -52), (-29, -32), (-27, -8), (0, 0), (27, -8), (29, -32), (12, -52), (9, -66)], k=.2), rect(-9, -84, 9, -60, 3))
        def det(c): c.drawPath(smooth([(-30, -26), (0, -20), (30, -26)], False), strokep(dark(col, .45), 6)); c.drawPath(smooth([(-24, -40), (0, -35), (24, -40)], False), strokep(dark(col, .6), 3))
        g.part(bd, C(col), dark(col, .7), amount=8, after=det); g.part(rect(-14, -92, 14, -82, 4), C(col), dark(col, .7), amount=3); g.part(oval(0, -95, 9, 7), C("#d9c9a0"), None)
    else:
        g.part(smooth([(-24, -44), (-27, -10), (-18, 0), (18, 0), (27, -10), (24, -44)], k=.12), C(col), dark(col, .68), amount=8); g.part(rect(-28, -54, 28, -42, 4), C(col), dark(col, .7), amount=3); g.part(oval(0, -59, 8, 7), C(col), None)
    g.draw(c)
    if liquid and kind != "lead":
        ly = -95 if kind == "alabastron" else -90; c.drawPath(union(oval(12, ly + 4, 6, 5), capsule(15, ly + 4, 16, ly + 26, 7)), strokep(INK, 4)); c.drawPath(union(oval(12, ly + 4, 6, 5), capsule(15, ly + 4, 16, ly + 26, 7)), fillp(C(liquid)))
    c.restore()
def vial(c, x, y, s=1.0, col=None, liquid=POISON, stopper=None, kind="alabastron"):
    """old name, kept so old calls work: it now draws bottle() - never a clear glass flask with a cork"""
    bottle(c, x, y, s, col, liquid, kind=kind)
def jar(c, x, y, s=1.0, col="#b0704a", kind="pyxis", band="#2c2228"):
    """shelf jars. kind: "pyxis" (a lidded box), "aryballos" (a round oil flask), "amphora" (two handles, narrow foot). (x, y) = under the base."""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=6.5, inn=4)
    if kind == "pyxis":
        g.part(rect(-36, -64, 36, 0, 8), C(col), dark(col, .7), amount=9, after=lambda c: (c.drawRect(skia.Rect.MakeLTRB(-40, -40, 40, -28), fillp(C(band))), c.drawPath(poly([(-28, -58), (-22, -58), (-22, -8), (-28, -8)]), fillp(C("#ffffff", 90)))))
        g.part(rect(-40, -78, 40, -62, 6), C(col), dark(col, .7), amount=5); g.part(oval(0, -86, 11, 9), C(col), None)
    elif kind == "aryballos":
        g.part(oval(0, -34, 36, 34), C(col), dark(col, .7), amount=10, after=lambda c: (c.drawRect(skia.Rect.MakeLTRB(-40, -40, 40, -30), fillp(C(band))), c.drawPath(oval(-16, -48, 6, 10, 20), fillp(C("#ffffff", 110)))))
        g.part(rect(-9, -80, 9, -62, 3), C(col), None); g.part(oval(0, -82, 20, 7), C(col), dark(col, .7), amount=3)
    else:
        for q in (-1, 1): hp = skia.Path(); strokep(INK, 9).getFillPath(smooth([(q * 14, -146), (q * 44, -140), (q * 40, -104)], False), hp); g.part(hp, C(col), None)
        g.part(smooth([(-14, -150), (-16, -118), (-44, -92), (-40, -40), (-12, -4), (12, -4), (40, -40), (44, -92), (16, -118), (14, -150)], k=.18), C(col), dark(col, .7), amount=11, after=lambda c: (c.drawRect(skia.Rect.MakeLTRB(-50, -96, 50, -84), fillp(C(band))), c.drawPath(poly([(-30, -80), (-24, -80), (-22, -30), (-28, -34)]), fillp(C("#ffffff", 90)))))
        g.part(oval(0, -152, 20, 7), C(col), dark(col, .7), amount=3); g.part(rect(-13, -6, 13, 2, 3), C(col), None)
    g.draw(c); c.restore()
def herbs(c, x, y, s=1.0, col=HERB, hang=False, seed=1):
    """a bundle of sprigs tied with a cord: lying (stems to the left) or hanging head-down from a beam (hang=True, (x, y) = the cord)"""
    r = random.Random(seed); c.save(); c.translate(x, y); c.rotate(90 if hang else 0); c.scale(s, s)
    for i in range(5):
        a = -24 + i * 12 + r.uniform(-4, 4); ex, ey = 150 * math.cos(math.radians(a)), 150 * math.sin(math.radians(a)); c.drawLine(-40, 0, ex, ey, strokep(dark(col, .5), 6))
        for t in (.45, .62, .8, .97):
            for q in (-1, 1): lx, ly = ex * t - 40 * (1 - t), ey * t; lf = oval(lx - q * 6 * math.sin(math.radians(a)), ly + q * 13, 17, 8, a + q * 38); c.drawPath(lf, fillp(C(col) if (i + q) % 2 else dark(col, .8))); c.drawPath(lf, strokep(dark(col, .42), 3))
    c.drawLine(-12, -15, -12, 15, strokep(INK, 13)); c.drawLine(-12, -15, -12, 15, strokep(C("#d9c08f"), 7)); c.restore()
def mortar(c, x, y, s=1.0, col="#a9a4ad", paste=POISON, pestle=True):
    """a stone mortar with its pestle and a green paste. (x, y) = under the base."""
    if paste == POISON: glow(c, x, y - 70 * s, 100 * s, POISON, 110)
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=7, inn=4)
    if pestle: g.part(turned(rect(-11, -190, 11, -70, 10), 24, 0, -70), C("#cfc9c2"), dark("#cfc9c2", .7), amount=6)
    g.part(smooth([(-70, -84), (-64, -40), (-44, -8), (0, 0), (44, -8), (64, -40), (70, -84), (0, -70)], k=.18), C(col), dark(col, .68), amount=13, after=lambda c: c.drawPath(poly([(-56, -70), (-48, -70), (-38, -18), (-46, -20)]), fillp(C("#ffffff", 100))))
    g.part(oval(0, -84, 70, 15), dark(col, .82), None, after=lambda c: c.drawPath(oval(0, -80, 58, 10), fillp(C(paste) if paste else dark(col, .5)))); g.part(rect(-40, -6, 40, 6, 5), C(col), dark(col, .7), amount=4); g.draw(c); c.restore()
def recipe_scroll(c, x, y, w=300, h=900, n=36, cols=1, roll_bottom=True, ink="#5a4a40"):
    """the antidote recipe: a long papyrus with exactly n items (36 in Celsus' version), each a tick box, a line of writing and a dot of its colour. (x, y) = top centre under the upper roller."""
    r = random.Random(36); g = Group(out=7, inn=4); rows = math.ceil(n / cols); dy = (h - 70) / rows; cw = (w - 40) / cols
    def lines(c):
        for i in range(n):
            col_, row = i // rows, i % rows; lx = x - w / 2 + 24 + col_ * cw; ly = y + 44 + row * dy; bh = min(dy * .5, 15)
            c.drawRect(skia.Rect.MakeLTRB(lx, ly - bh / 2, lx + bh, ly + bh / 2), strokep(C(ink), 2.6)); ink_line(c, [(lx + 2, ly), (lx + bh * .4, ly + bh * .4), (lx + bh + 3, ly - bh * .6)], 3.4, C("#7a2030"))
            x0 = lx + bh + 12; x1 = lx + cw - 34 - r.uniform(0, cw * .25); xx = x0; pts = []
            while xx < x1: pts.append((xx, ly + r.uniform(-bh * .42, bh * .42))); xx += r.uniform(5, 11)
            if len(pts) > 1: c.drawPath(poly(pts, False), strokep(C(ink), 2.4))
            c.drawCircle(lx + cw - 22, ly, min(5.5, bh * .45), fillp(C((HERB, "#8a5a2c", "#7a2030", "#c9973a", HERB, "#6f86a8")[i % 6])))
    g.part(rect(x - w / 2, y, x + w / 2, y + h), C("#f1e3c0"), C("#cdb890"), amount=14, after=lines); g.part(rect(x - w / 2 - 20, y - 22, x + w / 2 + 20, y + 14, 17), C("#e3cf9f"), C("#b99f6c"), amount=7)
    if roll_bottom: g.part(rect(x - w / 2 - 20, y + h - 14, x + w / 2 + 20, y + h + 22, 17), C("#e3cf9f"), C("#b99f6c"), amount=7)
    g.draw(c)
    for q in (-1, 1): c.drawCircle(x + q * (w / 2 + 22), y - 4, 11, strokep(INK, 4)); c.drawCircle(x + q * (w / 2 + 22), y - 4, 11, fillp(C("#8c5c40")))
def diadem_prop(c, x, y, s=1.0, col="#fbf7ee"):
    """the diadem as an object: a loop of white cloth band with its knot and two ends"""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=7, inn=4); sd = shade_of(col, .78)
    for tp in ([(-96, 4), (-128, 40), (-120, 92), (-150, 130)], [(-96, 4), (-146, 12), (-176, 52), (-214, 60)]): g.part(tube(tp, 22), C(col), sd, amount=6, soft=.8)
    ring = minus(oval(0, 0, 100, 40), oval(0, -7, 80, 23)); g.part(ring, C(col), sd, amount=9, soft=.8); g.part(oval(-98, 4, 16, 18), C(col), sd, amount=5, soft=.8); g.draw(c); c.restore()
def ticket_crushed(c, x, y, s=1.0, num="3", col="#f3e6c4"):
    """a queue ticket squeezed into a ball of paper: jagged outline, crease shadows, a piece of the red number still showing. (x, y) = its centre."""
    c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(3); n = 13
    pts = [((58 if i % 2 == 0 else 40) * r.uniform(.85, 1.1) * math.cos(i * 2 * math.pi / n), (50 if i % 2 == 0 else 34) * r.uniform(.85, 1.1) * math.sin(i * 2 * math.pi / n)) for i in range(n)]
    p = poly(pts); g = Group(out=7, inn=4)
    def det(c):
        for (a_, b_) in (((-40, -10), (6, 4)), ((6, 4), (30, -30)), ((6, 4), (14, 40)), ((-20, 30), (6, 4))): ink_line(c, [a_, b_], 3.4, dark(col, .55))
        c.drawPath(poly([(6, 4), (30, -30), (52, -6), (40, 22)]), fillp(dark(col, .8))); c.drawPath(poly([(-40, -10), (6, 4), (-20, 30), (-50, 14)]), fillp(dark(col, .88)))
        c.save(); c.rotate(-14); c.scale(.8, 1.0); text(c, num, -6, 22, 64, fill="#d0282e", stroke="#5a1418", sw=6, shadow=False); c.restore()
    g.part(p, C(col), dark(col, .7), amount=12, after=det); g.draw(c); c.restore()
def seal_stamp(c, x, y, s=1.0, col="#c9a24a", handle="#6b4a3a"):
    """the royal signet: a short turned wooden handle on a round bronze seal face, held upright, face down. (x, y) = where the hand grips it."""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=7, inn=4)
    g.part(smooth([(-16, -70), (-22, -40), (-14, 0), (-18, 40), (18, 40), (14, 0), (22, -40), (16, -70)], k=.2), C(handle), dark(handle, .7), amount=8)
    g.part(oval(0, -74, 20, 14), C(handle), dark(handle, .7), amount=5); g.part(rect(-38, 40, 38, 64, 8), C(col), dark(col, .66), amount=8, hi=C("#ffffff", 90)); g.part(oval(0, 66, 38, 9), dark(col, .8), None)
    g.draw(c); c.restore()
def blade(c, x, y, ang=0, s=1.0, kind="xiphos"):
    """swords of the period, grip at (x, y), point up before turning by ang. "xiphos": the short Greek leaf blade (the king's). "gladius": the Roman one. "celtic": the long Gaulish slashing sword (Bituitus)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); g = Group(out=7, inn=4); bl = "#d5dbe3"
    if kind == "celtic": bp = poly([(-14, -36), (-14, -400), (0, -440), (14, -400), (14, -36)]); tip = -420
    elif kind == "gladius": bp = poly([(-19, -36), (-19, -230), (0, -286), (19, -230), (19, -36)]); tip = -270
    else: bp = smooth([(-13, -36), (-11, -120), (-22, -200), (-12, -262), (0, -292), (12, -262), (22, -200), (11, -120), (13, -36)], k=.14); tip = -280
    g.part(bp, C(bl), dark(bl, .76), amount=10, after=lambda c: (c.drawLine(0, -44, 0, tip, strokep(dark(bl, .62), 3.4)), c.drawPath(poly([(-9, -60), (-4, -60), (-4, tip + 40), (-9, tip + 60)]), fillp(C("#ffffff", 150)))))
    g.part(rect(-12, -40, 12, 40, 6), C("#6b4a3a"), None)
    if kind == "celtic": g.part(smooth([(-34, -50), (0, -34), (34, -50), (26, -30), (0, -22), (-26, -30)], k=.2), C(GOLD), dark(GOLD, .7), amount=5); g.part(smooth([(-30, 60), (0, 40), (30, 60), (20, 44), (0, 34), (-20, 44)], k=.2), C(GOLD), dark(GOLD, .7), amount=5); g.part(oval(0, 62, 11, 11), C(GOLD), None)
    else: g.part(rect(-36 if kind == "gladius" else -44, -48, 36 if kind == "gladius" else 44, -30, 8), C(GOLD), dark(GOLD, .7), amount=5); g.part(oval(0, 50, 17, 15), C(GOLD), dark(GOLD, .7), amount=4)
    g.draw(c); c.restore()
def pilum(c, x, y, length=700, ang=0, s=1.0):
    """the legionary's heavy javelin: wooden shaft, a block, a long thin iron shank and a small point. Grip at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); g = Group(out=7, inn=4); t = -length * .6
    g.part(rect(-4, t - 150, 4, t + 10, 3), C("#aab0b8"), None); g.part(poly([(-11, t - 150), (0, t - 190), (11, t - 150), (0, t - 136)]), C("#d5dbe3"), dark("#d5dbe3", .75), amount=4)
    g.part(rect(-9, t, 9, length * .4, 4), C("#8c5c40"), dark("#8c5c40", .7), amount=5); g.part(rect(-14, t - 6, 14, t + 36, 4), C("#7a5236"), dark("#7a5236", .7), amount=4); g.draw(c); c.restore()
def oval_shield(c, x, y, s=1.0, col=RED, trim=GOLD):
    """the Republican legionary's shield: a tall oval with a wooden spine and a metal boss (not the later rectangle). (x, y) = centre."""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=8, inn=4.5); p = oval(0, 0, 96, 170)
    def det(c):
        c.drawPath(oval(0, 0, 82, 154), strokep(C(trim), 6)); sp = smooth([(-9, -150), (-13, 0), (-9, 150), (9, 150), (13, 0), (9, -150)], k=.1); c.drawPath(sp, fillp(dark(col, .78))); c.drawPath(sp, strokep(dark(col, .45), 4))
        for q in (-1, 1): ink_line(c, [(q * 20, -30), (q * 56, -62), (q * 70, -34)], 7, C(trim)); ink_line(c, [(q * 20, 30), (q * 56, 62), (q * 70, 34)], 7, C(trim))
    g.part(p, C(col), dark(col, .68), amount=30, soft=.9, after=det); g.part(oval(0, 0, 30, 38), C("#c9cfd6"), dark("#c9cfd6", .7), amount=9, hi=C("#ffffff", 140)); g.draw(c); c.restore()
def star_crescent(c, x, y, r=40, col=GOLD, line=True):
    """the badge of the Pontic kings: an eight-rayed star over a crescent"""
    st = poly([(x + (r * .62 if i % 2 == 0 else r * .22) * math.cos(math.radians(i * 22.5 - 90)), y - r * .34 + (r * .62 if i % 2 == 0 else r * .22) * math.sin(math.radians(i * 22.5 - 90))) for i in range(16)])
    cr = minus(oval(x, y + r * .3, r, r * .78), oval(x, y - r * .02, r * .96, r * .7))
    for p in (cr, st):
        if line: c.drawPath(p, strokep(dark(col, .42), max(3, r * .12)))
        c.drawPath(p, fillp(C(col)))
def round_shield(c, x, y, s=1.0, col=BRONZE, sign=PURPLE):
    """a Hellenistic round bronze shield with the royal star. (x, y) = centre."""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=8, inn=4.5)
    g.part(oval(0, 0, 112, 116), C(col), dark(col, .66), amount=30, soft=.9, hi=C("#ffffff", 70), after=lambda c: (c.drawPath(oval(0, 0, 90, 94), fillp(C(sign))), c.drawPath(oval(0, 0, 90, 94), strokep(dark(col, .45), 5)), star_crescent(c, 0, 8, 58, col))); g.draw(c); c.restore()
def standard(c, x, y, s=1.0, col=RED, pontic=False):
    """a military standard on a pole: a square cloth with a fringe under a crossbar ((x, y) = the foot of the pole). pontic=True: purple with the star."""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=7, inn=4); col_ = PURPLE if pontic else col
    g.part(rect(-8, -620, 8, 0, 4), C("#8c5c40"), dark("#8c5c40", .7), amount=5); g.part(rect(-84, -560, 84, -544, 6), C("#8c5c40"), dark("#8c5c40", .7), amount=4)
    def det(c):
        for k_ in range(-3, 4): c.drawLine(k_ * 22, -398, k_ * 22, -376, strokep(C(GOLD), 7))
        if pontic: star_crescent(c, 0, -470, 44)
        else: c.drawCircle(0, -474, 34, strokep(C(GOLD), 8)); c.drawCircle(0, -474, 12, fillp(C(GOLD)))
    g.part(smooth([(-76, -548), (76, -548), (72, -380), (0, -372), (-72, -380)], k=.06), C(col_), dark(col_, .7), amount=14, after=det); g.part(oval(0, -636, 20, 22), C(GOLD), dark(GOLD, .7), amount=6, hi=C("#ffffff", 120)); g.draw(c); c.restore()
def oil_lamp(c, x, y, s=1.0, col="#b0704a", lit=True, stand=0):
    """a clay oil lamp with a small flame; stand > 0 puts it on a thin bronze lampstand that tall. (x, y) = under the lamp or the stand."""
    if stand: box(c, rect(x - 5 * s, y - stand, x + 5 * s, y), "#8a7038", INK, 5); box(c, poly([(x - 40 * s, y), (x, y - 26 * s), (x + 40 * s, y)]), "#8a7038", INK, 5); box(c, oval(x, y - stand, 34 * s, 8 * s), "#8a7038", INK, 5); y -= stand + 4 * s
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=6, inn=4); g.part(smooth([(-40, -22), (-34, -4), (0, 0), (34, -4), (62, -20), (40, -30), (0, -34)], k=.2), C(col), dark(col, .68), amount=8); hp = skia.Path(); strokep(INK, 8).getFillPath(smooth([(-38, -26), (-62, -30), (-58, -10), (-38, -12)], False), hp); g.part(hp, C(col), None); g.draw(c)
    if lit: f = smooth([(50, -22), (46, -44), (58, -74), (68, -44), (66, -22)], k=.2); c.drawPath(f, fillp(C("#ffb13a"))); c.drawPath(smooth([(54, -24), (53, -38), (58, -54), (63, -38), (62, -24)], k=.2), fillp(C("#fff0a0"))); c.drawPath(f, strokep(C("#a8431c"), 4))
    c.restore()
def brazier(c, x, y, s=1.0, col="#8a7038"):
    """a bronze tripod fire bowl. (x, y) = the floor under it."""
    g = Group(out=7 * s, inn=4 * s)
    for q in (-1, 0, 1): g.part(poly([(x + q * 20 * s - 7 * s, y - 150 * s), (x + q * 20 * s + 7 * s, y - 150 * s), (x + q * 56 * s + 9 * s, y), (x + q * 56 * s - 9 * s, y)]), C(col), dark(col, .7), amount=4 * s)
    g.part(smooth([(x - 74 * s, y - 196 * s), (x - 60 * s, y - 160 * s), (x, y - 144 * s), (x + 60 * s, y - 160 * s), (x + 74 * s, y - 196 * s), (x, y - 186 * s)], k=.2), C(col), dark(col, .66), amount=10 * s, hi=C("#ffffff", 60)); g.draw(c)
    f = smooth([(x - 54 * s, y - 196 * s), (x - 44 * s, y - 250 * s), (x - 16 * s, y - 276 * s), (x - 4 * s, y - 340 * s), (x + 22 * s, y - 280 * s), (x + 44 * s, y - 244 * s), (x + 54 * s, y - 196 * s), (x, y - 186 * s)], k=.2)
    c.drawPath(f, fillp(C("#ff8a2e"))); c.drawPath(smooth([(x - 26 * s, y - 196 * s), (x - 14 * s, y - 236 * s), (x + 2 * s, y - 280 * s), (x + 22 * s, y - 234 * s), (x + 26 * s, y - 196 * s), (x, y - 190 * s)], k=.2), fillp(C("#ffe27a"))); c.drawPath(f, strokep(C("#a8431c"), BG * .8))
def kline(c, x0, x1, y, col="#7a5236", cloth=PURPLE, flip=False):
    """a Greek couch seen from the side: turned legs, a mattress, a cushion and a headrest. y = the floor; the top of the mattress is about 150 above it."""
    hx = x0 if flip else x1; q = -1 if flip else 1
    for lx in (x0 + 24, x1 - 24): box(c, rect(lx - 16, y - 96, lx + 16, y, 5), col, dark(col, .4), BG); box(c, rect(lx - 24, y - 62, lx + 24, y - 44, 6), lite(col, .12), dark(col, .4), BG * .9); box(c, rect(lx - 22, y - 16, lx + 22, y, 4), lite(col, .12), dark(col, .4), BG * .9)
    box(c, rect(x0 - 10, y - 112, x1 + 10, y - 84, 8), col, dark(col, .4), BG * 1.1); m = rect(x0, y - 152, x1, y - 106, 20); box(c, m, cloth, dark(cloth, .42), BG * 1.1); c.save(); c.clipPath(m, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x0, y - 124, x1, y - 100), fillp(dark(cloth, .74)))
    for k_ in range(1, 6): xx = x0 + (x1 - x0) * k_ / 6; c.drawLine(xx, y - 152, xx, y - 100, strokep(C(GOLD), 6))
    c.restore(); hr = smooth([(hx - q * 10, y - 108), (hx + q * 26, y - 150), (hx + q * 30, y - 230), (hx + q * 6, y - 246), (hx - q * 20, y - 180)], k=.2); box(c, hr, col, dark(col, .4), BG * 1.1); cu = oval(hx - q * 70, y - 172, 66, 32, -q * 10); box(c, cu, lite(cloth, .3), dark(cloth, .42), BG)
def small_table(c, x, y, w=220, col="#7a5236"):
    """a low three-legged Greek table seen a little from above. (x, y) = the floor under its middle; the top is about 120 above."""
    for lx in (x - w * .36, x + w * .36, x): box(c, poly([(lx - 9, y - 112), (lx + 9, y - 112), (lx + 14, y - (0 if lx != x else 12)), (lx - 4, y - (0 if lx != x else 12))]), dark(col, .8), dark(col, .4), BG * .9)
    box(c, rect(x - w / 2, y - 122, x + w / 2, y - 104, 6), dark(col, .82), dark(col, .4), BG); box(c, oval(x, y - 126, w / 2, 24), col, dark(col, .4), BG * 1.1); c.drawPath(oval(x - 10, y - 130, w * .36, 12), fillp(lite(col, .12)))
    return y - 128

# ------------------------------------------------------------ places. Each draws the place and its own light, and returns anchors. Draw the figures after it, then P["front"](c) if present, then finish(c).
def finish(c, a=7): grain(c, a)
def _lit(light): doodle.LIGHT[0] = light

LIMBO = dict(teal=TEAL, sea=TEAL_D, wine="#7a2433", ochre="#b98a3a", olive="#5f6f3a", slate="#4a5a70", night="#1d2c50", sand="#c9b48a")
def limbo(c, col="teal", light=(-0.5, -1.0), pattern="star", floor=True):
    """the plain background for jokes and close-ups: never a flat card, and NEVER purple or violet (the lead's rule). col: a name in LIMBO (teal is the default: the Black Sea) or a hex colour;
    a purple or violet hex is turned to teal. A lit centre falling off to dark corners, a faint repeat of the royal star (or "wave", "dots", None), and a floor of shadow."""
    col = LIMBO.get(col, col); cc = C(col); r_, g_, b_ = skia.ColorGetR(cc) / 255, skia.ColorGetG(cc) / 255, skia.ColorGetB(cc) / 255
    import colorsys; hue = colorsys.rgb_to_hsv(r_, g_, b_)[0] * 360
    if 250 <= hue <= 330 and max(r_, g_, b_) - min(r_, g_, b_) > .08: col = TEAL
    _lit(light); c.drawRect(skia.Rect.MakeWH(W, H), fillp(dark(col, .5)))
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(W * .5, H * .36), radius=H * .62, colors=[lite(col, .16), C(col), dark(col, .5)], positions=[0, .5, 1])))
    r = random.Random(5); pc = lite(col, .1); row = 0; y = 60
    while pattern and y < H:
        x = 60 + (95 if row % 2 else 0)
        while x < W + 60:
            if pattern == "star": c.save(); c.translate(x, y); c.rotate(r.uniform(-8, 8)); p = poly([((26 if i % 2 == 0 else 9) * math.cos(math.radians(i * 22.5)), (26 if i % 2 == 0 else 9) * math.sin(math.radians(i * 22.5))) for i in range(16)]); c.drawPath(p, skia.Paint(AntiAlias=True, Color=pc, Alphaf=.5)); c.restore()
            elif pattern == "wave": c.drawPath(smooth([(x - 40, y), (x - 14, y - 12), (x + 14, y + 8), (x + 40, y - 4)], False), skia.Paint(AntiAlias=True, Color=pc, Alphaf=.5, Style=skia.Paint.kStroke_Style, StrokeWidth=8, StrokeCap=skia.Paint.kRound_Cap))
            else: c.drawPath(poly([(x, y - 15), (x + 11, y), (x, y + 15), (x - 11, y)]), skia.Paint(AntiAlias=True, Color=pc, Alphaf=.5))
            x += 190
        y += 150; row += 1
    if floor: c.drawRect(skia.Rect.MakeLTRB(0, 1500, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 1500), (0, H)], colors=[C("#081418", 0), C("#081418", 130)])))
    vignette(c, 120); return dict(floor=1560)

def foreground(c, kind="grass", col="#141018", seed=1, side=0, h=1.0):
    """a dark shape close to the camera along the bottom edge (and one side), drawn over the figures, so the lowest fifth of the tall frame is never empty (MS-04).
    kind: "grass" (tufts), "rocks", "spears" (helmet tops and spear points of men standing in front of us), "bars" (cell bars close up), "drape" (a curtain edge down one side), "jars".
    side: -1 puts the weight on the left, 1 on the right, 0 across."""
    r = random.Random(seed); cc = C(col); sh = skia.Paint(AntiAlias=True, Color=cc); base = H + 10
    wgt = lambda x: 1.0 if side == 0 else (.45 + .75 * (x / W if side > 0 else 1 - x / W))
    if kind == "grass":
        x = -40
        while x < W + 40:
            hh = r.uniform(120, 250) * h * wgt(x); n = r.randint(4, 6)
            for i in range(n): lean = r.uniform(-60, 60); wd = r.uniform(16, 30); c.drawPath(smooth([(x - wd, base), (x + lean * .4 - wd * .3, base - hh * .6), (x + lean, base - hh * r.uniform(.7, 1.0)), (x + lean * .5 + wd * .4, base - hh * .5), (x + wd, base)], k=.2), sh)
            x += r.uniform(70, 150)
        c.drawRect(skia.Rect.MakeLTRB(0, H - 60 * h, W, H), sh)
    elif kind == "rocks":
        x = -80
        while x < W + 80: wd = r.uniform(190, 330); hh = r.uniform(110, 240) * h * wgt(x + wd / 2); c.drawPath(smooth([(x, base), (x + wd * .1, base - hh * .7), (x + wd * .4, base - hh), (x + wd * .78, base - hh * .8), (x + wd, base)], k=.12), sh); x += wd * r.uniform(.6, .85)
    elif kind == "spears":
        x = -30
        while x < W + 60:
            hh = r.uniform(300, 420) * h * wgt(x); tp = base - hh; c.drawPath(union(oval(x, tp + 80, 80, 82), smooth([(x - 84, tp + 70), (x - 60, tp + 6), (x - 6, tp - 44), (x + 44, tp - 62), (x + 66, tp - 34), (x + 40, tp - 22), (x + 70, tp + 20), (x + 84, tp + 70)], k=.2), poly([(x - 84, tp + 60), (x - 100, tp + 150), (x - 60, tp + 150)]), poly([(x + 84, tp + 60), (x + 100, tp + 150), (x + 60, tp + 150)]), smooth([(x - 170, base), (x - 150, tp + 215), (x - 60, tp + 160), (x + 60, tp + 160), (x + 150, tp + 215), (x + 170, base)], k=.15)), sh)
            sx_ = x + r.uniform(170, 200); top = base - hh - r.uniform(160, 380); c.drawLine(sx_, base, sx_ + 8, top, skia.Paint(AntiAlias=True, Color=cc, StrokeWidth=15, Style=skia.Paint.kStroke_Style)); c.drawPath(poly([(sx_ - 8, top + 4), (sx_ + 10, top - 76), (sx_ + 26, top + 6)]), sh)
            x += r.uniform(330, 420)
    elif kind == "bars":
        for x in range(-20, W + 80, 190):
            if side == 0 or (side < 0 and x < 340) or (side > 0 and x > W - 380): c.drawRect(skia.Rect.MakeLTRB(x, -10, x + 46, H + 10), sh)
        c.drawRect(skia.Rect.MakeLTRB(0, H - 150, W, H - 80), sh)
    elif kind == "drape":
        q = 1 if side >= 0 else -1; x0 = W if q > 0 else 0; c.drawPath(smooth([(x0 + q * 40, -20), (x0 - q * 190, -20), (x0 - q * 150, 500), (x0 - q * 230, 1100), (x0 - q * 170, 1600), (x0 - q * 300, H + 20), (x0 + q * 40, H + 20)], k=.15), sh)
    elif kind == "jars":
        x = -20 if side <= 0 else W * .45
        for i in range(4 if side == 0 else 3): wd = r.uniform(150, 230); hh = r.uniform(170, 300) * h; cx = x + wd / 2; c.drawPath(union(oval(cx, base - hh * .45, wd / 2, hh * .5), rect(cx - wd * .2, base - hh - 30, cx + wd * .2, base - hh * .7, 8), oval(cx, base - hh - 30, wd * .28, 12)), sh); x += wd + r.uniform(30, (W - 800) if side == 0 else 60)

def pontic_throne(c, x, y, s=1.0, col=GOLD, cushion=PURPLE):
    """a Hellenistic throne: a tall straight back under a small gable with the star, turned legs, arm rests ending in knobs, a footstool. (x, y) = the floor under it. Not the round-topped medieval chair."""
    ln = dark(col, .42); L = lambda *a: rect(x + a[0] * s, y + a[1] * s, x + a[2] * s, y + a[3] * s, (a[4] if len(a) > 4 else 6) * s)
    for q in (-1, 1): box(c, L(q * 150 - 20, -250, q * 150 + 20, 0, 8), dark(col, .86), ln, BG * 1.3); box(c, L(q * 150 - 28, -70, q * 150 + 28, -44), col, ln, BG * 1.1); box(c, L(q * 150 - 26, -20, q * 150 + 26, 0, 4), col, ln, BG * 1.1)
    back = L(-140, -590, 140, -200, 4); box(c, back, col, ln, BG * 1.5); gab = poly([(x - 170 * s, y - 590 * s), (x, y - 690 * s), (x + 170 * s, y - 590 * s)]); box(c, gab, col, ln, BG * 1.5)
    c.save(); c.clipPath(union(back, gab), doAntiAlias=True); q = 1 if doodle.LIGHT[0][0] <= 0 else -1; c.drawRect(skia.Rect.MakeLTRB(x + (60 * s if q > 0 else -300 * s), y - 720 * s, x + (300 * s if q > 0 else -60 * s), y), fillp(dark(col, .78))); c.restore()
    box(c, L(-106, -560, 106, -230, 10), cushion, dark(cushion, .45), BG * 1.1); star_crescent(c, x, y - 626 * s, 34 * s, "#f8eab4")
    for q in (-1, 1): box(c, L(q * 172 - 24, -330, q * 172 + 24, -286, 12), col, ln, BG * 1.2); box(c, oval(x + q * 172 * s, y - 596 * s, 20 * s, 22 * s), col, ln, BG * 1.2); box(c, oval(x + q * 196 * s, y - 308 * s, 26 * s, 26 * s), lite(col, .2), ln, BG * 1.2)
    box(c, L(-176, -256, 176, -206, 10), col, ln, BG * 1.4); box(c, L(-150, -280, 150, -246, 14), cushion, dark(cushion, .45), BG * 1.1)
    box(c, L(-96, -44, 96, 0, 8), dark(col, .9), ln, BG * 1.2); box(c, L(-84, -62, 84, -40, 8), cushion, dark(cushion, .45), BG)

def throne_hall(c, light=(-0.7, -1.0), people=False):
    """the Pontic throne hall, seen a little off-centre: sea-teal painted wall over a purple dado, a gold key band, engaged columns, a purple hanging with the royal star behind the throne
    on a stepped platform, a tall doorway open to the Black Sea, two fire tripods. Returns anchors: throne (floor point), king (head centre for a king before the throne, s about .8),
    floor (y for standing figures near the back), and front(c) = the dark foreground column."""
    _lit(light); vp = (420, 940); l, t, r, b = 150, 300, 940, 1120
    R_ = room(c, vp=vp, back=(l, t, r, b), wall="#2c6f7a", side="#27616b", floor="#d2ba90", floor_kind="tiles", floor2="#a98660", ceiling="#2a2030", pattern="none", wainscot=None, seed=2); ray = R_["ray"]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(l, t, r, b))
    for (x0, x1) in ((230, 400), (720, 900)):                              # painted panels with a thin gold frame and a garland
        box(c, rect(x0, 400, x1, 800, 4), "#34808c", False)
        for (a_, b_) in (((x0, 400), (x1, 400)), ((x1, 400), (x1, 800)), ((x1, 800), (x0, 800)), ((x0, 800), (x0, 400))): hand_line(c, *a_, *b_, C(GOLD), 6)
        ink_line(c, [(x0 + 16, 450), ((x0 + x1) / 2, 520), (x1 - 16, 450)], 9, C("#b0527a"))
    dy0 = 870; c.drawRect(skia.Rect.MakeLTRB(l, dy0, r, b), fillp(C("#4b2a5c")))                                    # the dado
    for x in range(l + 40, r, 132): hand_line(c, x, dy0 + 30, x + 4, b - 12, dark("#4b2a5c", .55), BG * .8); c.drawPath(rect(x + 22, dy0 + 60, x + 100, b - 40, 6), fillp(C("#5a3570")))
    c.drawRect(skia.Rect.MakeLTRB(l, dy0 - 62, r, dy0), fillp(C("#1f4f58"))); meander(c, l - 10, r + 40, dy0 - 48, 30, GOLD, 6); hand_line(c, l, dy0, r, dy0, dark("#4b2a5c", .5), BG * 1.2); hand_line(c, l, dy0 - 62, r, dy0 - 62, dark("#1f4f58", .6), BG)
    c.drawRect(skia.Rect.MakeLTRB(l, t, r, t + 64), fillp(C("#e2d6bd")))
    for x in range(l + 12, r, 44): c.drawRect(skia.Rect.MakeLTRB(x, t + 30, x + 22, t + 64), fillp(dark("#e2d6bd", .7)))
    hand_line(c, l, t + 64, r, t + 64, dark("#e2d6bd", .42), BG * 1.2)
    c.drawRect(skia.Rect.MakeLTRB(l, t, r, t + 190), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, t), (0, t + 190)], colors=[C("#0c0814", 150), C("#0c0814", 0)])))
    # the doorway to the sea
    dx0, dx1, dyt = 742, 892, 430; c.drawRect(skia.Rect.MakeLTRB(dx0, dyt, dx1, b), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, dyt), (0, 900)], colors=[C("#6fb3d6"), C("#e9f1e4")])))
    cloud(c, dx0 + 90, 560, .36, seed=3); c.drawRect(skia.Rect.MakeLTRB(dx0, 860, dx1, 1010), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 860), (0, 1010)], colors=[C("#3fa0a8"), C(TEAL_D)])))
    c.drawPath(smooth([(dx0, 866), (dx0 + 50, 836), (dx0 + 100, 852), (dx1, 830), (dx1, 872), (dx0, 872)], k=.2), fillp(C("#7d9a86")))
    for (wx, wy) in ((770, 900), (830, 930), (800, 968), (862, 890)): ink_line(c, [(wx - 16, wy), (wx, wy - 5), (wx + 16, wy)], 4, C("#bfe6e8"))
    box(c, rect(dx0 - 6, 1010, dx1 + 6, b, 0), "#cfc3ad", dark("#cfc3ad", .42), BG)
    for x in range(dx0 + 14, dx1, 30): box(c, rect(x, 1022, x + 12, b - 8, 5), "#a89c88", False)
    c.drawRect(skia.Rect.MakeLTRB(dx0, dyt, dx0 + 20, 1010), fillp(C("#1a1020", 80))); c.drawRect(skia.Rect.MakeLTRB(dx0 - 22, dyt - 24, dx1 + 22, dyt), fillp(C("#e2d6bd"))); c.drawRect(skia.Rect.MakeLTRB(dx0 - 22, dyt - 24, dx1 + 22, dyt), strokep(dark("#e2d6bd", .42), BG))
    for x in (dx0, dx1): hand_line(c, x, dyt, x, b, dark("#2c6f7a", .4), BG * 1.3)
    # the hanging behind the throne
    hg = smooth([(456, 372), (684, 372), (690, 800), (654, 826), (612, 800), (570, 828), (528, 800), (486, 826), (450, 800)], k=.06); c.drawPath(moved(hg, 12, 10), fillp(C("#0c0814", 90))); box(c, hg, PURPLE_D, dark(PURPLE_D, .4), BG * 1.2)
    c.save(); c.clipPath(hg, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(620, 372, 700, 840), fillp(dark(PURPLE_D, .74))); c.drawRect(skia.Rect.MakeLTRB(440, 372, 700, 400), fillp(C(GOLD)))
    for x in (500, 560, 640): ink_line(c, [(x, 404), (x + 4, 600), (x - 2, 800)], 6, dark(PURPLE_D, .6))
    c.restore(); star_crescent(c, 570, 520, 74); c.drawLine(440, 372, 700, 372, strokep(dark("#8c5c40", .6), 14))
    c.restore()
    for i, x in enumerate((l + 34, 430, 708, r - 26)): column(c, x, t + 60, b, 62, "#e6dccb", 3, seed=i + 1)
    # the platform, the throne, the runner and the fires
    for (x0, x1, x2, x3, y0, y1, hh) in ((372, 768, 800, 344, b, 1176, 30), (322, 822, 850, 296, 1206, 1250, 30)):
        box(c, poly([(x0, y0), (x1, y0), (x2, y1), (x3, y1)]), "#e2d6bd", dark("#e2d6bd", .42), BG * 1.2); box(c, rect(x3, y1, x2, y1 + hh), "#b3a58c", dark("#e2d6bd", .42), BG * 1.2)
    rn = poly([(500, 1280), (650, 1280), (ray(650, 1280, H), H), (ray(500, 1280, H), H)]); box(c, rn, PURPLE, dark(PURPLE, .42), BG * 1.2); c.save(); c.clipPath(rn, doAntiAlias=True)
    for kx in (514, 636): c.drawLine(kx, 1280, ray(kx, 1280, H), H, strokep(C(GOLD), 10))
    c.restore(); pontic_throne(c, 570, 1160, .9)
    brazier(c, 270, 1250, 1.05); brazier(c, 905, 1262, 1.0)
    beam(c, [(dx0, dyt), (dx1, dyt), (760, 1700), (330, 1700)], "#e9f6ff", 34, 24); wash(c, "#2a2050", 52); glow(c, 270, 990, 330, "#ffb060", 190); glow(c, 905, 1010, 310, "#ffb060", 170); glow(c, 570, 700, 620, "#ffe0b0", 70); vignette(c, 140)
    def front(c):                                                         # a dark column close to us on the left edge, for depth
        column(c, 4, -80, H + 80, 210, "#4a4058", 4, capital=False, base=False, seed=9)
    return dict(vp=vp, throne=(570, 1160), king=(570, 690), floor=1250, ray=ray, front=front)

def night_hills(c, light=(0.6, -1.0), fire=(700, 1210)):
    """the wild Pontic hills at night, where the boy slept outdoors: a deep blue-teal sky, a big moon, stars, ridge behind ridge, dark broad trees, a small fire (fire=None for none),
    eyes in the wood. Returns ground (y of the clearing), fire, and front(c) = a dark trunk and branch at the left edge."""
    _lit(light); vgrad(c, (0, 0, W, 1000), "#0e1838", "#2f6f86"); stars(c, 760, 80, 3); moon(c, 800, 330, 98, phase=0)
    for (cx, cy, s_, sd) in ((300, 470, 1.0, 2), (930, 620, .7, 6)): cloud(c, cx, cy, s_, "#35557a", "#22395c", sd)
    peaks(c, 900, "#27466a", "#4f79a0", 3, 300); hills(c, 930, "#1f4a5c", 80, 4); hills(c, 1010, "#1a3d4c", 60, 9)
    for (x, y, s_, sd) in ((150, 1040, .5, 1), (330, 1056, .62, 2), (560, 1040, .46, 3), (760, 1060, .66, 4), (960, 1046, .56, 5)): tree(c, x, y, s_, "#173a40", "#14262e", sd)
    for (x, y) in ((230, 980), (640, 992), (905, 1000)):                   # watchers in the wood
        for q in (-9, 9): c.drawPath(oval(x + q, y, 5, 3.6), fillp(C("#f6e27a")))
    ground(c, 1060, "#1f5a56", "#1a4a4c"); hills(c, 1120, "#22605a", 26, 12, step=260); grass_marks(c, 1140, H, "#3f8a7a", 46, 3)
    for (x, y, k_) in ((120, 1300, 1.3), (980, 1260, 1.2), (860, 1560, 1.6), (420, 1500, 1.4), (240, 1700, 1.8)): tuft(c, x, y, k_, "#123a3a")
    rock(c, 250, 1230, 1.1, "#4a6478", 2); rock(c, 930, 1330, .8, "#3f586c", 5)
    wash(c, "#0e1a4a", 60); glow(c, 800, 330, 900, "#9fc0ff", 60)
    if fire: campfire(c, fire[0], fire[1], 1.0); glow(c, fire[0], fire[1] - 50, 420, "#ff9a40", 200); glow(c, fire[0], fire[1] - 40, 150, "#ffe08a", 160)
    vignette(c, 150, "#060a1c")
    def front(c):
        tr = union(tube([(40, H + 40), (70, 1300), (30, 700), (90, 200), (60, -40)], 190), tube([(60, 620), (300, 430), (560, 400)], 70), tube([(300, 430), (420, 300)], 40)); c.drawPath(tr, fillp(C("#0b1a26"))); c.drawPath(tr, strokep(C("#060d16"), BG))
        for (lx, ly, r_) in ((560, 390, 120), (430, 280, 110), (660, 330, 90), (300, 330, 100), (760, 420, 60)): c.drawPath(oval(lx, ly, r_, r_ * .62, -12), fillp(C("#0b1a26")))
    return dict(ground=1160, fire=fire, front=front)

def prison_cell(c, light=(-0.5, -1.0)):
    """a stone cell: one small barred window high in the wall with a shaft of cold light, a plain plank door in a square frame with a wooden bar, a plank bed, straw. Returns floor (y) and bed (head position for someone sitting on it)."""
    _lit(light); l, t, r, b = 130, 380, 900, 1150
    R_ = room(c, vp=(610, 900), back=(l, t, r, b), wall="#5d5a72", side="#4d4a60", floor="#6f6468", floor_kind="tiles", floor2="#625759", ceiling="#1c1a26", pattern="stone", wainscot=None, seed=5)
    wx0, wy0, wx1, wy1 = 290, 470, 450, 610; box(c, rect(wx0 - 22, wy0 - 22, wx1 + 22, wy1 + 22, 6), "#77748c", dark("#5d5a72", .4), BG * 1.2); c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, wy0), (0, wy1)], colors=[C("#27408a"), C("#6f9ad0")])))
    c.drawCircle(wx0 + 104, wy0 + 44, 22, fillp(C("#f6f1cf")))
    for x in (wx0 + 40, wx0 + 80, wx0 + 120): c.drawLine(x, wy0, x, wy1, strokep(C("#1c1a26"), 13))
    c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), strokep(dark("#5d5a72", .35), BG)); c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy0 + 16), fillp(C("#0c0814", 120)))
    dx0, dx1, dy = 650, 830, 690; box(c, rect(dx0 - 20, dy - 20, dx1 + 20, b), "#77748c", dark("#5d5a72", .4), BG * 1.3)        # a plain plank door in a square stone frame: no arch, no iron, no hatch
    dr = rect(dx0, dy, dx1, b); box(c, dr, "#5a4034", INK, BG * 1.4); c.save(); c.clipPath(dr, doAntiAlias=True)
    for x in range(dx0 + 45, dx1, 45): hand_line(c, x, dy - 20, x + 2, b, dark("#5a4034", .5), BG * .8)
    for y in (dy + 70, b - 90): c.drawRect(skia.Rect.MakeLTRB(dx0, y, dx1, y + 26), fillp(dark("#5a4034", .82))); hand_line(c, dx0, y, dx1, y, dark("#5a4034", .5), BG * .7); hand_line(c, dx0, y + 26, dx1, y + 26, dark("#5a4034", .5), BG * .7)
    c.restore(); box(c, rect(dx0 - 34, dy + 210, dx0 + 60, dy + 236, 6), "#6b4a3a", INK, BG)                                     # a wooden bar across it
    bed = poly([(170, 1170), (520, 1170), (560, 1250), (150, 1250)]); box(c, bed, "#6b4a3a", dark("#6b4a3a", .4), BG * 1.2); box(c, rect(150, 1250, 560, 1282), "#5a3d30", dark("#6b4a3a", .4), BG * 1.2)
    for lx in (170, 520): box(c, rect(lx, 1282, lx + 26, 1350), "#4a3228", dark("#6b4a3a", .4), BG)
    r_ = random.Random(4)
    for i in range(46): sx_, sy_ = r_.uniform(700, 1010), r_.uniform(1230, 1340); a = r_.uniform(-.6, .6); ink_line(c, [(sx_, sy_), (sx_ + 60 * math.cos(a), sy_ + 60 * math.sin(a) * .4)], 6, C("#c9a85a") if i % 3 else C("#9a7a3a"))
    jar(c, 960, 1240, 1.0, "#8a6a55", "aryballos", "#5a4034")
    wash(c, "#141a3a", 96); beam(c, [(wx0, wy0), (wx1, wy0), (760, 1560), (360, 1560)], "#cfe0ff", 70, 16); c.drawPath(oval(560, 1470, 250, 70), skia.Paint(AntiAlias=True, Color=C("#cfe0ff", 46), BlendMode=skia.BlendMode.kScreen, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
    glow(c, 370, 540, 300, "#9fc0ff", 90); vignette(c, 170, "#06060f"); return dict(floor=1200, bed=(350, 870), seat=(350, 1210), front=lambda c, side=-1: foreground(c, "bars", "#0c0a14", 2, side))

def poison_workshop(c, light=(0.7, -1.0)):
    """the king's poison room at night: shelves of jars and flasks (a few glow poison green), dried plants hanging from a beam, one lamp. Returns floor, stand (head centre for a figure working
    behind the bench, s about 1.2), table (y of the bench top) and front(c) = the work bench with mortar, flasks, bowl, herbs and the open recipe, drawn over the figures."""
    _lit(light); l, t, r, b = 110, 320, 970, 1090
    room(c, vp=(520, 880), back=(l, t, r, b), wall="#5c4a56", side="#4e3f4a", floor="#6a5346", floor_kind="planks", ceiling="#241c24", pattern="none", wainscot=None, seed=6)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(l, t, r, b)); rn = random.Random(11)
    for i in range(30): x, y = rn.uniform(l, r), rn.uniform(t, b); c.drawPath(oval(x, y, rn.uniform(20, 60), rn.uniform(8, 20), rn.uniform(-20, 20)), fillp(dark("#5c4a56", .93) if i % 2 else lite("#5c4a56", .05)))     # patchy plaster
    box(c, rect(l - 20, t + 46, r + 20, t + 84, 4), "#4a3228", dark("#4a3228", .45), BG * 1.2)
    for i, x in enumerate((200, 330, 470, 640, 790, 900)):
        c.drawLine(x, t + 84, x, t + 120, strokep(C("#d9c08f"), 5))
        if i == 3: ink_line(c, [(x, t + 120), (x + 14, t + 170), (x - 12, t + 210), (x + 10, t + 250), (x - 4, t + 290)], 13, C("#8a7a5a"))                       # a dried snake skin
        else: herbs(c, x, t + 150, .62 + .1 * (i % 2), HERB if i % 2 else "#8a7a4a", hang=True, seed=i)
    kinds = ("pyxis", "vial", "aryballos", "amphora", "vial", "pyxis", "aryballos", "vial"); cols = ("#b0704a", "#8a6a55", "#c8683c", "#9a8a78", "#6f86a8", "#b89a6a")
    for row, sy_ in enumerate((640, 800, 960)):
        box(c, rect(l + 50, sy_, r - 50, sy_ + 22, 3), "#6b4a3a", dark("#6b4a3a", .4), BG * 1.1); c.drawRect(skia.Rect.MakeLTRB(l + 50, sy_ + 22, r - 50, sy_ + 40), fillp(C("#140a1c", 70)))
        for bx in (l + 90, r - 90): box(c, poly([(bx - 8, sy_ + 22), (bx + 8, sy_ + 22), (bx + 8, sy_ + 70), (bx - 8, sy_ + 50)]), "#5a3d30", dark("#6b4a3a", .4), BG * .8)
        x = l + 130
        while x < r - 110:
            kd = kinds[rn.randrange(len(kinds))]; sc = rn.uniform(.62, .8)
            if kd == "vial": bottle(c, x, sy_, sc * 1.1, liquid=POISON if rn.random() < .3 else None, kind=("alabastron", "clay", "lead")[rn.randrange(3)])
            else: jar(c, x, sy_, sc if kd != "amphora" else sc * .7, cols[rn.randrange(len(cols))], kd)
            x += rn.uniform(84, 120)
    c.restore(); wash(c, "#1a1430", 84); glow(c, 930, 1060, 420, "#ffb060", 200); glow(c, 520, 1150, 420, POISON, 70); vignette(c, 150)
    ty = 1150
    def front(c):
        table(c, 60, 1040, ty + 110, 110, "#7a5236", drop=720); mortar(c, 300, ty + 80, 1.15); herbs(c, 150, ty + 86, .7, seed=3)
        for i, (x, lq) in enumerate(((470, POISON), (540, "#7a2030"), (604, POISON))): bottle(c, x, ty + 56 + (i % 2) * 22, .95, liquid=lq if lq == POISON else None, kind=("alabastron", "clay", "alabastron")[i])
        phiale(c, 730, ty + 56, 1.05, liquid=POISON); oil_lamp(c, 930, ty + 60, 1.2)
        sc = poly([(600, ty + 84), (880, ty + 74), (900, ty + 106), (590, ty + 108)]); box(c, sc, "#f1e3c0", INK, BG * .8)
        for k_ in range(5): c.drawLine(630 + k_ * 3, ty + 86 + k_ * 4.4, 850 - k_ * 12, ty + 80 + k_ * 5, strokep(C("#8a7a66"), 3))
    return dict(floor=1200, stand=(520, 760), table=ty, front=front)

def _far_army(c, x0, x1, y, n, col, seed=1, s=1.0, pole=None):
    """a line of soldiers far away: small white heads on coloured bodies, spears up, no faces (33, 34)"""
    r = random.Random(seed)
    for row in (1, 0):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + (.5 if row else 0)) / n + r.uniform(-4, 4); yy = y - row * 20 * s + r.uniform(-3, 3); cc = dark(col, .8) if row else C(col)
            c.drawLine(x + 11 * s, yy - 70 * s, x + 11 * s, yy + 6 * s, strokep(C("#3a2c30"), 3.4 * s)); bd = rect(x - 10 * s, yy - 14 * s, x + 10 * s, yy + 22 * s, 7 * s); c.drawPath(bd, strokep(INK, 5 * s)); c.drawPath(bd, fillp(cc))
            c.drawCircle(x, yy - 24 * s, 11 * s, strokep(INK, 5 * s)); c.drawCircle(x, yy - 24 * s, 11 * s, fillp(C("#f4f1f6") if not row else C("#d9d4e0")))
    if pole is not None: standard(c, pole, y + 16 * s, .26 * s, col, pontic=(col != RED))

def battlefield(c, light=(-0.6, -1.0), armies=True):
    """a dry plain after the fight: a hazy sky with columns of smoke, low hills, two far lines of soldiers (Pontic purple on the left, Roman red on the right), and on the trampled ground
    only things: broken spears, a dropped shield, a helmet, arrows. No bodies. Returns horizon (y) and ground (y to stand figures on)."""
    _lit(light); vgrad(c, (0, 0, W, 1120), "#5f97a8", "#f3deae")
    for (x, y, s_, sd) in ((230, 300, 1.2, 2), (870, 200, .9, 5)): cloud(c, x, y, s_, "#fbf3dc", "#d9c8b4", sd)
    for (x, wd, hg, sd) in ((330, 120, 760, 1), (760, 90, 560, 2), (980, 70, 420, 3)):                  # smoke
        r = random.Random(sd); p = skia.Path()
        for i in range(9): t_ = i / 8; p = union(p, oval(x + 90 * t_ * t_ + r.uniform(-20, 20), 1080 - hg * t_, wd * (.35 + .9 * t_), wd * (.3 + .6 * t_)))
        c.drawPath(p, fillp(C("#6d6470"))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, -24, -30), fillp(C("#8a8088"))); c.restore()
    peaks(c, 1060, "#a9a08c", "#d9d0b8", 7, 200); hills(c, 1090, "#b8a274", 46, 3); hills(c, 1130, "#a8905e", 30, 8)
    if armies: _far_army(c, 40, 430, 1104, 12, PURPLE, 2, 1.0, pole=110); _far_army(c, 640, 1050, 1096, 13, RED, 4, 1.0, pole=980)
    ground(c, 1150, "#b79a66", "#c9ae7a")
    for i, (x0, y0, x1, y1) in enumerate(((0, 1260, 600, 1190), (300, 1500, 1080, 1330), (0, 1700, 800, 1560))): hand_line(c, x0, y0, x1, y1, dark("#b79a66", .78), 14, i)
    grass_marks(c, 1180, H, "#d9c08f", 30, 4)
    for (x, y, k_) in ((90, 1420, 1.3), (1010, 1500, 1.5), (560, 1620, 1.6), (300, 1260, .9)): tuft(c, x, y, k_, "#7a6a3c")
    for (x, y, a, ln, s_) in ((180, 1270, -22, 300, .7), (900, 1240, 16, 260, .6)): spear(c, x, y, ln, a, s_)
    c.save(); c.translate(820, 1560); c.rotate(-64); c.scale(1.0, .5); oval_shield(c, 0, 0, 1.1); c.restore()
    c.save(); c.translate(230, 1560); g = Group(out=7, inn=4); g.part(smooth([(-70, 0), (-66, -50), (-30, -88), (30, -88), (66, -50), (70, 0)], k=.2), C(BRONZE), dark(BRONZE, .66), amount=14, hi=C("#ffffff", 90)); g.part(oval(0, 0, 84, 13), C(BRONZE), dark(BRONZE, .66), amount=5); g.draw(c); c.restore()
    for (x, y, a) in ((470, 1330, 14), (520, 1350, -8), (660, 1290, 22)):
        c.save(); c.translate(x, y); c.rotate(a); c.drawLine(0, 0, 0, -120, strokep(INK, 9)); c.drawLine(0, 0, 0, -120, strokep(C("#8c5c40"), 4))
        for q in (-1, 1): c.drawPath(poly([(0, -120), (q * 14, -128), (q * 14, -98), (0, -92)]), fillp(C("#efe9dc"))); c.drawPath(poly([(0, -120), (q * 14, -128), (q * 14, -98), (0, -92)]), strokep(INK, 2.5))
        c.restore()
    wash(c, "#ffdfa0", 50, skia.BlendMode.kSoftLight); glow(c, 540, 1080, 900, "#fff0c0", 70); vignette(c, 100, "#2a1c20"); return dict(horizon=1150, ground=1300, front=lambda c, side=0: foreground(c, "spears", "#2a1c22", 4, side))

def fortress_room(c, light=(0.7, -1.0), fires=True):
    """a room in the fortress of Panticapaeum (Kerch, eastern Crimea), high above the sea at dusk: cold stone, a wide opening on the strait with the besiegers' fires on the shore below,
    a couch, and in front(c) a low table and a lamp (draw figures that stand behind the table first). Returns floor, table (x, top y) for the cup, the flask and the sword, window (its rectangle)."""
    _lit(light); l, t, r, b = 40, 300, 770, 1130                             # seen from the left: the vanishing point sits far left and the right wall runs deep (MS-09)
    room(c, vp=(250, 900), back=(l, t, r, b), wall="#6f7389", side="#5c6076", floor="#7d6d62", floor_kind="tiles", floor2="#6c5d55", ceiling="#23212e", pattern="stone", wainscot=None, seed=8)
    wx0, wy0, wx1, wy1 = 330, 430, 700, 900; box(c, rect(wx0 - 30, wy0 - 30, wx1 + 30, wy1 + 34, 4), "#8b8fa6", dark("#6f7389", .38), BG * 1.4)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1)); c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, wy0), (0, 720)], colors=[C("#2a2f66"), C("#8a5f8a"), C("#f0a06a")], positions=[0, .6, 1])))
    for (cx, cy, s_, sd) in ((450, 520, .6, 3), (630, 610, .42, 7)): cloud(c, cx, cy, s_, "#f2b08a", "#8a5a86", sd)
    c.drawRect(skia.Rect.MakeLTRB(wx0, 720, wx1, wy1), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 720), (0, 830)], colors=[C("#5fb0b0"), C(TEAL_D)])))
    c.drawPath(smooth([(wx0, 726), (410, 700), (500, 716), (560, 724), (wx0, 730)], k=.2), fillp(C("#4a4a70")))                    # the far shore of the strait
    for (x, y) in ((400, 752), (480, 770), (580, 748), (660, 778), (530, 800)): ink_line(c, [(x - 20, y), (x, y - 5), (x + 20, y)], 4, C("#f6c9a0"))
    sh = smooth([(wx0, 842), (440, 816), (590, 836), (wx1, 812), (wx1, wy1), (wx0, wy1)], k=.2); c.drawPath(sh, fillp(C("#2c2a44")))
    if fires:
        for (x, y) in ((370, 866), (440, 850), (520, 872), (600, 858), (670, 846), (400, 886), (570, 884)): glow(c, x, y, 26, "#ffb060", 230); c.drawCircle(x, y, 4, fillp(C("#ffe08a")))
    c.restore(); c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1), strokep(dark("#6f7389", .35), BG * 1.2)); c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx0 + 26, wy1), fillp(C("#0c0814", 110))); c.drawRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy0 + 20), fillp(C("#0c0814", 110)))
    box(c, rect(wx0 - 44, wy1, wx1 + 44, wy1 + 34, 5), "#9a9eb4", dark("#6f7389", .38), BG * 1.3)
    c.save(); c.translate(180, 640); round_shield(c, 0, 0, .7); c.restore(); spear(c, 140, 770, 520, -14, .8); spear(c, 220, 770, 520, 14, .8); c.save(); c.translate(180, 640); round_shield(c, 0, 0, .7); c.restore()
    sw = poly([(900, 520), (1000, 470), (1000, 1010), (900, 960)]); box(c, sw, "#2a2c40", dark("#5c6076", .38), BG * 1.3); c.drawPath(poly([(900, 520), (924, 530), (924, 950), (900, 960)]), fillp(C("#8b8fa6")))      # a dark doorway in the deep right wall
    kline(c, 90, 440, 1210, cloth=TEAL_D, flip=True); ty = 1250 - 128
    wash(c, "#1c2046", 78); glow(c, 515, 700, 520, "#ffa070", 110); glow(c, 955, ty - 60, 300, "#ffb060", 190); beam(c, [(wx0, wy0), (wx1, wy0), (900, 1700), (300, 1700)], "#ffc8a0", 26, 26); vignette(c, 150, "#0a0a1c")
    def front(c): small_table(c, 820, 1250, 240); oil_lamp(c, 900, ty - 2, 1.0); glow(c, 955, ty - 60, 120, "#ffd08a", 150)
    return dict(floor=1230, table=(800, ty), window=(wx0, wy0, wx1, wy1), couch=(265, 1210 - 96), front=front)

# ------------------------------------------------------------ the map: the Black Sea with Pontus, Rome and Crimea (Kerch) in their real places
BLACK_SEA = [(29.1,41.2),(30.2,41.15),(31.4,41.3),(32.3,41.75),(33.3,42.0),(34.2,41.95),(35.15,42.08),(35.9,41.7),(36.35,41.3),(37.1,41.15),(38.4,40.95),(39.7,41.0),(40.6,41.1),(41.5,41.5),(41.65,42.2),(41.0,42.95),(40.2,43.35),(39.6,43.7),(38.5,44.3),(37.8,44.7),(37.3,45.0),(36.75,45.12),
             (36.45,45.05),(35.4,45.02),(35.0,44.8),(34.4,44.55),(33.75,44.4),(33.4,44.6),(33.55,45.0),(33.3,45.2),(32.5,45.38),(32.9,45.8),(33.6,46.1),(32.8,46.1),(32.0,46.25),(31.5,46.6),(30.75,46.5),(30.2,45.85),(29.7,45.2),(28.7,44.3),(28.6,43.5),(27.95,43.2),(27.7,42.7),(27.5,42.5),(28.0,42.0),(28.1,41.6)]
AZOV = [(36.6,45.42),(37.3,45.35),(37.7,45.7),(38.1,46.05),(38.3,46.4),(38.2,46.75),(38.9,47.15),(39.3,47.1),(38.4,47.12),(37.5,47.05),(36.8,46.75),(35.9,46.62),(35.3,46.3),(34.95,46.15),(35.15,45.6),(35.4,45.3),(36.0,45.42),(36.45,45.45)]
MED = [(3,43.3),(4,43.5),(5.3,43.3),(6.2,43.1),(7.4,43.75),(8.9,44.4),(10.1,44.0),(10.3,43.5),(11.1,42.4),(11.8,42.1),(12.3,41.75),(13.0,41.25),(13.7,41.25),(14.25,40.85),(14.9,40.25),(15.6,40.05),(15.85,39.5),(16.1,38.75),(15.65,38.0),(16.1,37.95),(16.55,38.4),(17.1,38.9),(17.15,39.4),(16.5,39.75),(16.9,40.45),(17.3,40.4),(17.9,40.25),(18.1,39.85),(18.5,40.1),(18.0,40.65),(17.0,41.1),(16.0,41.45),(16.2,41.9),(15.3,41.9),(14.7,42.2),(13.9,42.9),(13.5,43.6),(12.6,44.0),(12.3,44.6),(12.4,45.4),(13.6,45.75),(13.6,45.1),(13.9,44.8),(14.5,45.3),(15.2,44.2),(16.4,43.5),(17.5,43.0),(18.1,42.65),(19.1,42.0),(19.5,41.3),(19.4,40.4),(20.0,39.7),(20.7,39.0),(21.1,38.35),(21.7,38.2),(21.3,37.7),(21.6,36.9),(22.4,36.5),(23.1,36.45),(22.8,37.5),(23.3,37.5),(24.05,37.65),(24.0,38.2),(23.3,38.9),(22.9,39.3),(22.7,40.0),(22.9,40.6),(23.4,40.25),(23.9,39.95),(24.3,40.15),(23.9,40.7),(24.4,40.9),(25.9,40.85),(26.1,40.6),(26.2,40.05),
       (26.1,39.5),(26.9,39.4),(26.8,38.9),(26.4,38.3),(27.1,38.4),(27.0,37.7),(27.4,37.0),(28.3,36.8),(29.1,36.6),(29.6,36.15),(30.5,36.3),(30.7,36.85),(32.0,36.5),(32.8,36.05),(33.9,36.25),(34.6,36.8),(35.6,36.6),(36.2,36.85),(35.9,36.3),(35.8,35.5),(35.85,34.4),(35.5,33.9),(35.0,32.8),(34.5,31.5),(33.8,31.1),(32.3,31.3),(31.0,31.6),(29.9,31.2),(27.2,31.35),(25.1,31.6),(23.9,32.1),(23.1,32.6),(21.7,32.9),(20.1,32.1),(20.0,30.8),(19.2,30.3),(17.5,30.9),(16.6,31.2),(15.2,32.3),(13.2,32.9),(11.1,33.2),(10.1,33.9),(10.8,34.7),(11.1,35.5),(10.6,36.45),(11.1,37.05),(10.3,36.8),(9.8,37.3),(8.0,36.9),(5.0,36.8),(3,36.8)]
MARMARA = [(26.7,40.42),(27.5,40.98),(28.9,41.0),(29.9,40.75),(29.0,40.4),(27.8,40.35)]
RED_SEA = [(32.55,29.95),(33.9,27.7),(34.3,27.85),(34.95,29.5),(35.3,28.0),(37.2,25.0),(38.5,22.6),(39.2,21.4),(41.0,19.0),(42.6,16.5),(43.3,13.0),(46,12.5),(46,10),(43.5,11.4),(42.7,13.4),(41.2,14.8),(39.6,15.6),(38.6,18.0),(37.3,19.6),(37.0,21.6),(35.7,23.9),(34.3,26.1),(33.6,27.7)]
ISLANDS = {"sicily": [(12.45,37.95),(13.35,38.2),(15.55,38.28),(15.1,37.3),(15.1,36.7),(14.4,36.8),(12.9,37.55)], "sardinia": [(8.2,41.0),(9.5,41.2),(9.7,40.0),(9.5,39.2),(8.5,38.95),(8.4,40.0)], "corsica": [(8.6,42.4),(9.4,43.0),(9.5,42.0),(9.2,41.4),(8.7,41.7)],
           "crete": [(23.55,35.55),(24.1,35.58),(25.1,35.35),(26.3,35.3),(26.1,35.0),(24.7,34.95),(23.55,35.25)], "cyprus": [(32.3,35.05),(32.9,35.2),(33.6,35.35),(34.55,35.65),(33.95,35.05),(33.6,34.85),(32.95,34.6),(32.4,34.75)],
           "rhodes": [(27.75,36.2),(28.2,36.45),(28.1,36.05),(27.8,35.9)], "euboea": [(23.0,38.95),(23.6,38.75),(24.5,38.15),(24.3,38.0),(23.5,38.5)], "lesbos": [(25.9,39.3),(26.5,39.35),(26.55,39.05),(26.0,39.05)]}
RIVERS = [[(10,48.4),(13,48.5),(16.4,48.2),(19,47.6),(19,45.5),(20.5,44.8),(22.5,44.6),(24,43.7),(27,44.1),(28,45.2),(29.6,45.2)], [(30.5,50.4),(32,49),(35,48.4),(35.1,47.8),(33.5,47),(32.6,46.6),(31.7,46.5)], [(39.5,51),(40.5,50),(42,49),(43.4,48.6),(42,47.6),(40.3,47.3),(39.3,47.15)],
          [(31.2,30.1),(31,27),(32.6,25.7),(32.9,24),(31.3,22),(30.5,19.5),(33,18),(32.5,15.6)], [(39.3,38.9),(38.3,36.9),(40,35.5),(42,34),(44.3,32.6)], [(35.9,41.7),(35.2,40.9),(34.0,40.2),(35.5,39.4),(38.0,39.7)]]
PLACES = {"rome": (12.5, 41.9), "sinope": (35.15, 42.02), "fort": (36.47, 45.35), "kerch": (36.47, 45.35), "athens": (23.72, 37.98), "ephesus": (27.34, 37.94), "pergamon": (27.18, 39.12)}
MAP_VIEWS = {"wide": dict(lon0=24.6, lat0=42.2, k=46.0, ox=530, oy=800, tilt=38), "tall": dict(lon0=25.0, lat0=41.4, k=74.0, ox=540, oy=900, tilt=62), "flat": dict(lon0=26.4, lat0=42.0, k=44.0, ox=540, oy=560), "sea": dict(lon0=35.0, lat0=43.2, k=104.0, ox=540, oy=760), "pontus": dict(lon0=36.4, lat0=42.3, k=150.0, ox=540, oy=800), "crimea": dict(lon0=35.4, lat0=45.0, k=210.0, ox=540, oy=760)}

def black_sea_map(c, view="wide", pontus="core", rome=True, labels=True, dots=("rome", "sinope", "fort"), light=(-0.6, -1.0), P=None):
    """The map. view: "wide" (Rome, Pontus and Crimea all in the frame, the whole Mediterranean below), "sea" (the Black Sea fills the width), "pontus", "crimea"; or give P = dict(lon0, lat0, k, ox, oy).
    pontus: "core" (the kingdom on the south shore), "peak" (88 BC: all Anatolia, Colchis and the Crimean Bosporus), "crimea" (63 BC: only the Bosporus is left), None.
    rome: tint the lands Rome held about 90 BC in red. Returns pr(lon, lat) -> (x, y), so arrows, armies and faces can be put on it, and the dict of place points."""
    _lit(light); P = dict(P or MAP_VIEWS[view]); tilt = P.pop("tilt", 0); z = P["k"] / 44.0; M = skia.Matrix(); M.setRotate(-tilt, P["ox"], P["oy"])       # tilt turns the map so the long way from Rome to Crimea climbs the tall frame
    def pr(lo, la): q = M.mapXY(*project(lo, la, **P)); return q.x(), q.y()
    def L_(pts): p = skia.Path(land(pts, **P)); p.transform(M); return p
    sea(c, "#3f9aa6", "#1f6276"); seas = union(L_(MED), L_(BLACK_SEA), L_(AZOV), L_(MARMARA), L_(RED_SEA))
    for (a_, b_, w_) in (((26.2, 40.03), (26.75, 40.42), 9), ((29.0, 41.0), (29.12, 41.22), 8), ((36.55, 45.1), (36.62, 45.44), 9)): st = skia.Path(); strokep(INK, max(5, w_ * z)).getFillPath(poly([pr(*a_), pr(*b_)], False), st); seas = union(seas, st)     # the straits
    ld = minus(rect(-1400, -1400, W + 1400, H + 1400), seas)
    for pts in ISLANDS.values(): ld = union(ld, L_(pts))
    country(c, ld, "#d8c79c", line=dark("#d8c79c", .36), w=7)
    c.save(); c.clipPath(ld, doAntiAlias=True)
    box_ = lambda lo0, la0, lo1, la1: poly([pr(lo0, la1), pr(lo1, la1), pr(lo1, la0), pr(lo0, la0)])
    if rome:
        sm = lambda pts: smooth([pr(*p) for p in pts], k=.2)
        rm = union(sm([(6.6, 43.6), (7.2, 45.6), (10, 46.4), (13.6, 46.2), (14.2, 45.2), (19.3, 40.2), (18.8, 38.6), (15.6, 36.2), (12, 36.4), (7.6, 38.6), (7.8, 41.6)]), sm([(19.3, 42.0), (22, 42.3), (26.1, 41.5), (26.1, 40.2), (25.2, 36.2), (21.2, 36.2), (19.3, 39.6)]), sm([(26.2, 40.4), (29.6, 40.5), (30.6, 38.5), (30.0, 36.5), (26.2, 36.5)]), sm([(8.2, 37.6), (11.4, 37.4), (11.4, 34.6), (9.2, 34.2), (7.8, 36)]))
        c.drawPath(rm, fillp(C("#c9584e"))); c.drawPath(rm, strokep(dark(RED, .5), 5))
    if pontus:
        core = smooth([pr(34.3, 42.3), pr(36.5, 41.9), pr(39.5, 41.4), pr(41.8, 41.8), pr(41.6, 40.6), pr(39.0, 39.9), pr(36.6, 40.0), pr(34.5, 40.6)], k=.2); bos = union(box_(32.3, 44.2, 36.6, 46.04), smooth([pr(36.6, 45.5), pr(38.0, 45.7), pr(38.5, 44.9), pr(37.4, 44.5), pr(36.6, 44.9)], k=.2)); colchis = smooth([pr(41.2, 41.4), pr(41.2, 43.4), pr(43.2, 42.8), pr(43.4, 41.6)], k=.2)
        pk = union(core, bos, colchis, smooth([pr(25.8, 40.8), pr(34.5, 42.6), pr(41.9, 41.9), pr(42.2, 39.0), pr(37.0, 36.4), pr(30.0, 35.8), pr(25.8, 36.3)], k=.16))
        pp = dict(core=core, peak=pk, crimea=bos)[pontus]
        if pontus == "peak": c.drawPath(pp, fillp(C("#9a78c2"))); c.drawPath(core, fillp(C(PURPLE)))
        else: c.drawPath(pp, fillp(C(PURPLE)))
        c.drawPath(pp, strokep(dark(PURPLE, .5), 5))
    for rv in RIVERS: c.drawPath(smooth([pr(*p) for p in rv], False), strokep(C("#3f9aa6"), max(3, 4.5 * z ** .5)))
    r_ = random.Random(8)
    for (lo0, la0, lo1, la1, n) in ((38.5, 43.7, 46, 42.2, 9), (7, 46.6, 14, 46.9, 7), (30, 37.2, 36.5, 37.6, 6), (22.5, 47.8, 26, 45.6, 6), (36.5, 39.6, 41.5, 39.9, 5)):       # Caucasus, Alps, Taurus, Carpathians, the Pontic range
        for i in range(n):
            x, y = pr(lo0 + (lo1 - lo0) * i / max(1, n - 1), la0 + (la1 - la0) * i / max(1, n - 1)); y += r_.uniform(-8, 8) * z; h_ = (17 + r_.uniform(0, 8)) * z ** .6
            mt = poly([(x - h_, y + h_ * .6), (x, y - h_), (x + h_, y + h_ * .6)]); c.drawPath(mt, fillp(C("#b9a67a"))); c.drawPath(poly([(x, y - h_), (x + h_, y + h_ * .6), (x + h_ * .2, y + h_ * .6)]), fillp(C("#8f7d58"))); c.drawPath(mt, strokep(dark("#b9a67a", .4), 3))
    c.restore(); c.drawPath(ld, strokep(dark("#d8c79c", .3), 7))
    pts = {k_: pr(*v) for k_, v in PLACES.items()}
    for k_ in dots: x, y = pts[k_]; c.drawCircle(x, y, 13, strokep(C("#ffffff"), 9)); c.drawCircle(x, y, 13, fillp(C(RED if k_ == "rome" else PURPLE_D))); c.drawCircle(x, y, 13, strokep(INK, 4))
    if labels:
        lab = lambda s_, lo, la, sz, dy=0, **kw: text(c, s_, max(70 + len(s_) * sz * .36, min(950 - len(s_) * sz * .36, pr(lo, la)[0])), pr(lo, la)[1] + dy, sz, sw=sz * .22, stroke="#0c090b", **kw)     # every label stays inside the safe box x 60 to 960
        big = view in ("wide", "tall", "flat"); k_ = 1.25 if view == "tall" else 1.0
        if big:
            lab("BLACK SEA", 32.6, 43.5, 40 * k_, fill="#d8f2f2"); lab("PONTUS", 39.6, 39.4, 56 * k_, 84 * k_)
            if rome: lab("ROME", 12.5, 41.9, 64 * k_, -50 * k_)
            if pontus in ("peak", "crimea") or "fort" in dots or "kerch" in dots: lab("CRIMEA", 33.6, 46.2, 42 * k_, 0)
        else:
            lab("BLACK SEA", 33.6, 43.3, 30 * z ** .6, fill="#d8f2f2")
            if pontus != "crimea": lab("PONTUS", 37.8, 40.65, 26 * z ** .7)
            if view not in ("pontus", "crimea"): lab("CRIMEA", 34.3, 45.3, 22 * z ** .7)
            if view == "crimea": lab("CRIMEA", 34.3, 45.15, 60)
    if tilt:                                                              # north, since the map is turned
        nx, ny = (150 if view == "wide" else 920), 1500; c.save(); c.translate(nx, ny); c.rotate(-tilt); c.drawPath(poly([(0, -70), (22, 20), (0, 4), (-22, 20)]), strokep(C("#0c090b"), 10)); c.drawPath(poly([(0, -70), (22, 20), (0, 4), (-22, 20)]), fillp(C("#f4efe4"))); c.restore(); text(c, "N", nx - 62 * math.sin(math.radians(tilt)) * 1.5, ny - 62 * math.cos(math.radians(tilt)) * 1.5 + 14, 34, sw=8, stroke="#0c090b")
    vignette(c, 110, "#06202c")
    def front(c):                                                         # the map lies on the king's table: its near edge, a cup and a dagger fill the lowest part of the tall frame
        c.drawRect(skia.Rect.MakeLTRB(0, 1640, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 1640), (0, 1720)], colors=[C("#0c0814", 0), C("#0c0814", 150)])))
        box(c, poly([(-20, 1716), (W + 20, 1700), (W + 20, H + 20), (-20, H + 20)]), "#6b4a3a", INK, BG * 1.6); hand_line(c, 0, 1790, W, 1776, dark("#6b4a3a", .5), BG); hand_line(c, 0, 1868, W, 1858, dark("#6b4a3a", .5), BG)
        kylix(c, 860, 1850, 1.5); blade(c, 250, 1700, 164, 1.3, "xiphos"); diadem_prop(c, 520, 1840, 1.2)
    return dict(pr=pr, front=front, **pts)
