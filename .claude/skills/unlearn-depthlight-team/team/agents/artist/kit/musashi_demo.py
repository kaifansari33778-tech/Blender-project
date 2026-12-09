"""Miyamoto Musashi: model sheet and six sample frames (1080 x 1920, graded with the story grade, no grain, captions after the grade).
Run: python musashi_demo.py [sheet f1 f2 f3 f4 f5 f6 contact]   (no argument = everything). Output: agents/artist/work/musashi/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from musashi import *
import random
import musashi_grade as GR
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "musashi"); os.makedirs(OUT, exist_ok=True)
out = lambda n: os.path.join(OUT, n)

def frame(sid, draw, cap, hot=()):
    buf = np.zeros((H, W, 4), np.uint8); surf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); c = surf.getCanvas()
    c.clear(C("#000000")); draw(c)
    GR.apply(buf, sid); caption(c, cap, hot=hot)
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)
def save(name, img): cv2.imwrite(out(name), img, [cv2.IMWRITE_JPEG_QUALITY, 93])

# ---------------------------------------------------------------- 1 the hook: the boy with a stick and the grown samurai. Low camera on the samurai.
def f1(c):
    P = village(c)
    notice_board(c, 160, 1010, .7)
    actor(c, "villager", 560, 960, .3, view="34", face=-1, expr="shock", opt=dict(n=0)); actor(c, "villager", 470, 965, .28, view="front", face=-1, expr="shock", opt=dict(n=2))
    actor(c, "musashi_boy", 200, 880, 1.05, view="34", face=1, pose="stick_up", stance="lean_in", expr="angry", hold=wield("stick", -86, 470))
    ground_shadow(c, 210, 1300, 150)
    actor(c, "arima", 790, 480, 1.7, view="34", face=-1, pose="_hilt", stance="proud", expr="smug", pitch=8, hold=hilt_hold())
    P["front"](c)
def f2(c):
    P = dojo(c)
    for k in range(4): actor(c, "yoshioka", 400 + k * 80, 700 + (k % 2) * 8, .42, view="34", face=1, stance="kneel2", pose="stand", expr="shock", opt=dict(n=k % 3, swords=False))
    actor(c, "denshichiro", 340, 620, .92, view="34", face=1, pose="hands_up", expr="shock", stance="recoil", opt=dict(swords=False))
    actor(c, "seijuro", 330, 1230, .82, view="side", face=1, stance="lie_back", expr="dazed", at="feet")
    actor(c, "musashi", 820, 560, 1.22, view="34", face=-1, pose="sword_low", expr="stern", hold=wield("bokken", 112, 420))
    gags.reaction_fx(c, 100, 1185, .8, "dazed"); broken_bokken(c, 520, 1270, .9)
    dark_actor(c, "yoshioka", 150, 1730, 1.0, k=.42, tint=(60, 36, 20), view="back", face=1, rim="#ffc070", pose="stand", opt=dict(n=1, swords=False, young=True))
    dark_actor(c, "yoshioka", 950, 1760, 1.0, k=.42, tint=(60, 36, 20), view="back", face=-1, rim="#ffc070", pose="stand", opt=dict(n=2, swords=False, young=True))
def f3(c):
    P = pine_dawn(c)
    r = random.Random(3)
    for k in range(16):                                                  # the far rows of the school's men: dozens, small, shocked or still facing the wrong way
        x_ = 380 + (k % 8) * 92 + r.uniform(-20, 20); y_ = 760 + (k // 8) * 40 + r.uniform(-8, 8)
        dark_actor(c, "yoshioka", x_, y_, .26 + (k // 8) * .04, k=.55, tint=(40, 24, 60), view=r.choice(("34", "front", "back")), face=r.choice((1, -1)), pose="spear", hold="spear", expr="shock", opt=dict(n=k % 3, young=k % 2 == 0))
    nobori(c, 900, 1000, .62)
    for k, (x_, y_, s_, f_) in enumerate(((560, 840, .5, -1), (1010, 850, .5, -1), (480, 920, .6, 1), (1030, 940, .62, -1))):
        actor(c, "yoshioka", x_, y_, s_, view="34", face=f_, pose="spear", hold="spear", expr="shock", opt=dict(n=k % 3))
    actor(c, "yoshioka", 790, 770, .8, view="34", face=-1, pose="hands_up", expr="shock", stance="recoil", opt=dict(n=1, young=True, swords=True))
    actor(c, "musashi", 300, 700, 1.0, view="34", face=1, pose="lunge", stance="stride", expr="angry", hold=wield("katana", -4, 420), lean=14)
    for k, (x_, s_, f_) in enumerate(((120, 1.0, 1), (980, 1.05, -1))):
        dark_actor(c, "yoshioka", x_, 1700, s_, rim="#ff9a62", view="back", face=f_, pose="spear", hold="spear", opt=dict(n=k, young=True))
    P["front"](c)
def f4(c):
    P = island_sea(c)
    actor(c, "kojiro", 760, 528, .12, view="front", face=-1, pose="fists_up", expr="angry"); anger_mark(c, 790, 480, .8)
    BY = 1120
    boat_inside(c, 540, BY, 1.0, 1)
    actor(c, "boatman", 130, BY - 40, .85, view="34", face=1, pose="row", stance="lean_in", expr="neutral", at="feet", hold=wield("bokken", 120, 700))
    actor(c, "musashi", 520, BY - 60, 1.1, view="34", face=1, pose="carve", stance="sit_ground", expr="smug", hold=wield("oar", -8, 520), hold_b=wield("knife", 200, 70), opt=dict(band="#8a3a2a"), at="feet")
    shavings(c, 760, 860, 1.2)
    boat(c, 540, BY, 1.0, 1)
KX, KY, MY, OA, OL = 820, 1000, 390, 5, 175
SX, SY = 715, 880                                                        # F5: the oar lands on the top of Kojiro's head; the star bursts BEHIND the contact so it stays seen
def f5(c):
    strike_bg(c); speed_lines(c, SX, SY); impact_star(c, SX + 10, SY - 30, 210)
    sw = smooth([(1000, 1180), (600, 1260), (160, 1250)], False); c.drawPath(sw, strokep(C("#ffffff", 200), 40))
    actor(c, "kojiro", KX, KY, 1.15, view="34", face=-1, pose="strike", stance="lean_in", expr="shocked", eyes="x", hold=wield("nodachi", 12, 300), opt=dict(sword="drawn"))
    actor(c, "musashi", 250, MY, 1.15, view="34", face=1, pose="strike", stance="stride", expr="angry", hold=wield("oar", OA, OL), rot=14, ground=False, opt=dict(band="#8a3a2a"))
    for (x_, y_, a_) in ((140, 300, -30), (90, 380, 20)): c.save(); c.translate(x_, y_); c.rotate(a_); box(c, rect(-50, -9, 50, 9, 6), "#8a3a2a", INKB, 6); c.restore()
    blood_splash(c, SX + 90, SY - 30, 1.4, -25, seed=7); blood_splash(c, SX - 10, SY - 70, .6, -110, seed=2)
def f6(c):
    P = cave(c)
    low_desk(c, 760, 1200, 460, 1.0); paper_sheet(c, 730, 1094, 320, 110); book_five_rings(c, 900, 1030, .55, -8); oil_lamp(c, 990, 1070, 1.2)
    at_head(c, "musashi_old", 430, 720, 1.15, view="34", face=1, pose="write", stance="kneel2", expr="calm", hold=wield("brush", 92, 120, 24, -6))      # the brush points DOWN and its tip sits on the paper
    P["front"](c)

# ---------------------------------------------------------------- model sheet: turnarounds, the cast, the hand set, the big-pose drawings
def model_sheet():
    SW, SH = 2400, 2860
    surf = skia.Surface(SW, SH); c = surf.getCanvas(); c.clear(C("#efe9dc"))
    def lab(t, x, y, sz=34): text(c, t, x, y, sz, fill="#2a2030", stroke="#efe9dc", sw=0, shadow=False)
    def row(t, y): c.drawPath(rect(40, y - 52, SW - 40, y - 46), fillp(C("#c9bfae"))); text(c, t, 60, y - 66, 44, fill="#2a2030", stroke="#efe9dc", sw=0, shadow=False, align="l")
    text(c, "MIYAMOTO MUSASHI - MODEL SHEET", SW / 2, 90, 64, fill="#2a2030", stroke="#efe9dc", sw=0, shadow=False)
    def fig(who, x, hy, s, name, **kw):
        y0 = hy + s * 590
        if who != "musashi_boy" and kw.get("stance", "stand") in ("stand", "proud", "weight"): ground_shadow(c, x, y0, 150 * s / .5 * .55)
        actor(c, who, x, hy, s, **kw); lab(name, x, y0 + 50)
    # 1 Musashi turnaround
    Y = 260; row("MUSASHI (ADULT): FRONT, 3/4, PROFILE, BACK", Y)
    for k, (v, f, n) in enumerate((("front", 1, "front"), ("34", 1, "3/4"), ("side", 1, "profile"), ("34", -1, "3/4 other side"), ("back", 1, "back"))):
        fig("musashi", 260 + k * 470, Y + 90, .5, n, view=v, face=f, expr="stern")
    Y = 820; row("SASAKI KOJIRO: FRONT, 3/4, PROFILE, BACK (NODACHI 'DRYING POLE' ON THE BACK)", Y)
    for k, (v, f, n) in enumerate((("front", 1, "front"), ("34", 1, "3/4"), ("side", 1, "profile"), ("34", -1, "3/4 other side"), ("back", 1, "back"))):
        fig("kojiro", 260 + k * 470, Y + 90, .5, n, view=v, face=f, expr="smug")
    Y = 1380; row("THE CAST (3/4)", Y)
    cast = (("musashi_boy", "Musashi at 13", {}), ("musashi_old", "Musashi old", {}), ("arima", "Arima Kihei", {}), ("seijuro", "Yoshioka Seijuro", {}),
            ("denshichiro", "Denshichiro", {}), ("yoshioka", "Yoshioka man", dict(n=0)), ("yoshioka", "Yoshioka (young)", dict(n=1, young=True)), ("boatman", "boatman", {}))
    for k, (w, n, o) in enumerate(cast): fig(w, 160 + k * 297, Y + 110, .4, n, view="34", face=1, expr="neutral", opt=o or None)
    Y = 1900; row("HANDS: 4-FINGER GLOVES, ~30% OF HEAD HEIGHT, ONE DRAWING PER POSE", Y)
    for k, kind in enumerate(("open", "fist", "grip", "point", "thumb", "pinch", "brush", "flat")):
        x = 170 + k * 290; draw_hand(c, x, Y + 110, 0, kind, scale=1.6); lab(kind, x, Y + 215)
    Y = 2300; row("BIG POSES: EACH ITS OWN DRAWING", Y)
    big = (("musashi", "strike", dict(view="34", face=1, pose="strike", stance="lean_in", expr="angry", hold=wield("oar", 35, 300), opt=dict(band="#8a3a2a"))),
           ("musashi", "lunge", dict(view="34", face=1, pose="lunge", stance="stride", expr="angry", hold=wield("katana", -4, 420), lean=14)),
           ("kojiro", "Kojiro hit", dict(view="34", face=-1, pose="strike", stance="lean_in", expr="shocked", eyes="x", hold=wield("nodachi", 12, 460), opt=dict(sword="drawn"))),
           ("musashi_boy", "boy, stick up", dict(view="34", face=1, pose="stick_up", stance="lean_in", expr="angry", hold=wield("stick", -86, 470))),
           ("musashi", "carving (seated)", dict(view="34", face=1, pose="carve", stance="sit_ground", expr="stern", hold=wield("oar", 20, 300), hold_b=wield("knife", 0, 60))))
    for k, (w, n, kw) in enumerate(big):
        x = (230, 600, 1000, 1290, 1580)[k]
        try: at_head(c, w, x, Y + 110, .36, **kw)
        except Exception as e: print("big", n, e)
        lab(n, x, Y + 500)
    try: actor(c, "seijuro", 1880, Y + 420, .34, view="side", face=1, stance="lie_back", expr="dazed", at="feet"); lab("Seijuro beaten", 1900, Y + 500)
    except Exception as e: print("lie", e)
    try: at_head(c, "musashi_old", 2240, Y + 120, .34, view="34", face=1, pose="write", stance="kneel2", expr="calm", hold=wield("brush", -70, 150)); lab("writing", 2260, Y + 500)
    except Exception as e: print("write", e)
    return np.ascontiguousarray(surf.makeImageSnapshot().toarray()[:, :, :3])      # N32 on Windows is BGRA, so this is already BGR
def sheets():
    fr = [cv2.imread(out("frame_%d.jpg" % k)) for k in range(1, 7)]
    g = 24; w, h = 1080, 1920
    S = np.full((2 * h + 3 * g, 3 * w + 4 * g, 3), 30, np.uint8)
    for k, f in enumerate(fr): x = g + (k % 3) * (w + g); y = g + (k // 3) * (h + g); S[y:y + h, x:x + w] = f
    save("samples_sheet.jpg", S)
    sc = 1560 / S.shape[0]; save("samples_sheet_phone.jpg", cv2.resize(S, (int(S.shape[1] * sc), 1560), interpolation=cv2.INTER_AREA))
    R = os.path.join(OUT, "ref")
    pairs = ((fr[0], cv2.imread(os.path.join(R, "v_1.jpg")), "MINE: F1 LOW ANGLE", "REFERENCE (SUIYANG): LOW ANGLE"), (fr[4], cv2.imread(os.path.join(R, "v_90.jpg")), "MINE: F5 THE STRIKE", "REFERENCE (SUIYANG): FIGHT"))
    V = np.full((h + 140, 4 * w + 5 * g, 3), 30, np.uint8)
    for k, (a, b, ta, tb) in enumerate(pairs):
        for j, (im, t) in enumerate(((a, ta), (b, tb))):
            x = g + (2 * k + j) * (w + g); V[120:120 + h, x:x + w] = im
            cv2.putText(V, t, (x + 10, 80), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 255), 3, cv2.LINE_AA)
    save("vs_reference.jpg", V)

FR = {1: (f1, "village", ["HE", "WAS", "13"], ["13"]), 2: (f2, "dojo", ["HE", "BEAT", "THEIR", "MASTER"], []), 3: (f3, "dawn", [["CUT", "STRAIGHT", "THROUGH"], ["TO", "THE", "LEADER"]], []),
      4: (f4, "sea", [["HE'D", "CARVED", "ONE", "OUT"], ["OF", "A", "WOODEN", "OAR"]], []), 5: (f5, "strike", ["MUSASHI", "HIT", "HIM", "ONCE"], ["ONCE"]), 6: (f6, "cave", [["THE", "BOOK", "OF"], ["FIVE", "RINGS"]], [])}
if __name__ == "__main__":
    args = sys.argv[1:] or ["f%d" % k for k in range(1, 7)] + ["sheet", "contact"]
    for a in args:
        if a.startswith("f"):
            k = int(a[1:]); fn, sid, cap, hot = FR[k]; save("frame_%d.jpg" % k, frame(sid, fn, cap, hot)); print("frame", k)
        elif a == "sheet": save("model_sheet.jpg", model_sheet()); print("sheet")
        elif a == "contact": sheets(); print("contact")
