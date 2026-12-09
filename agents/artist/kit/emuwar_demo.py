"""The Great Emu War: model sheet and four sample frames (1080 x 1920, graded with the approved grade.py, captions after the grade).
Run: python emuwar_demo.py [sheet f1 f2 f3 f4 contact]   (no argument = everything). Output: agents/artist/work/emuwar/"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from emuwar import *
from mithridates import foreground
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "emuwar"); os.makedirs(OUT, exist_ok=True)
out = lambda n: os.path.join(OUT, n)
GR.SHOT.update({"emu1": dict(GR.WARM, gamma=.9), "emu2": dict(GR.WARM), "emu3": dict(GR.WARM), "emu4": dict(GR.WARM, gamma=.9)})

def frame(sid, draw, cap, hot=()):
    buf = np.zeros((H, W, 4), np.uint8); surf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); c = surf.getCanvas()
    c.clear(C("#000000")); draw(c); grain(c, 6); surf.flushAndSubmit() if hasattr(surf, "flushAndSubmit") else None
    GR.apply(buf, sid); caption(c, cap, hot=hot)
    bgr = cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR); return bgr

# ------------------------------------------------------------ frame 1: the opening. A thousand emus walk toward the Lewis gun; low, from behind the prone gunner
def f1(c):
    """the planned shot: LOW ANGLE FROM BEHIND the prone gunner. His boot soles nearest us, the gun pointing into the picture, and the emus walking at it."""
    HZ = 760; P = farm_dam(c, light=(0.5, -1.0), horizon=HZ, water=(300, HZ + 34, 250, 22))
    glow(c, 820, 330, 700, "#fff0c8", 110)
    r = random.Random(4); birds = []
    for k in range(260):                                                   # the far flock streaming in off the scrub line: tiny birds, thick relative line
        y = HZ + 2 + r.random() ** 1.6 * 60; x = r.uniform(-30, 1110); birds.append(dict(x=x, y=y, s=.04 + (y - HZ) / 60 * .07, view=r.choice(("front", "front", "34")), face=r.choice((1, -1)), pose="walk", step=r.random(), tone=r.uniform(-.5, .4), seed=k, line=3.2, shadow=False))
    for k in range(70):                                                    # the middle of the flock: mostly walking straight at the gun
        y = HZ + 60 + r.random() ** 1.3 * 150; x = r.uniform(-40, 1120); sz = .11 + (y - HZ - 60) / 150 * .32
        birds.append(dict(x=x, y=y, s=sz, view=r.choice(("front", "front", "front", "34")), face=1 if x < 560 else -1, pose=r.choice(("walk", "walk", "walk", "stand")), step=r.random(), tone=r.uniform(-.5, .3), seed=300 + k))
    for (x, y, sz, v, f, st) in ((70, 1010, .78, "front", 1, .25), (1010, 1000, .74, "34", -1, .7), (230, 950, .55, "34", 1, .1), (880, 935, .5, "front", 1, .6), (420, 905, .42, "front", 1, .8), (700, 900, .4, "front", -1, .35)):
        birds.append(dict(x=x, y=y, s=sz, view=v, face=f, pose="walk", step=st, seed=int(x)))
    flock(c, birds)
    glow(c, 690, 820, 300, "#fff4d6", 120)                                 # dust and glare behind the gun so its dark shroud stands off the dark flock
    vignette(c, 50, "#2a1a10")
    gunner_prone_rear(c, 560, 1060, .85, expr="stern")

# ------------------------------------------------------------ frame 2: emus eat the wheat and break the rabbit fence; rabbits follow; the farmer in front
def f2(c):
    P = wheat_farm(c, light=(-0.6, -1.0), horizon=780)
    pts = P["posts"]; g0, g1 = pts[1], pts[2]; gx, gy = (g0[0] + g1[0]) / 2, (g0[1] + g1[1]) / 2
    glow(c, 300, 200, 700, "#fff0c8", 100)
    flock(c, flock_spec(380, 1060, 830, 930, 22, .2, .08, seed=3, poses=("eat", "walk", "peck", "stand"), views=("side", "34"), groups=4, face=-1))
    flock(c, [dict(x=650, y=1010, s=.4, view="side", face=-1, pose="eat", hold="wheat", seed=2, tone=-.2),
              dict(x=900, y=980, s=.34, view="34", face=-1, pose="walk", step=.6, seed=7, tone=.2)])
    fence(c, (1200, 1250), (-100, 860), n=7, ha=380, hb=60, broken=(1, .9)) if False else None
    flock(c, [dict(x=gx - 10, y=gy + 40, s=.5, view="34", face=-1, pose="walk", step=.15, seed=4, tone=0)])
    for i, (dx, dy, k) in enumerate(((150, 70, .5), (60, 52, .44), (-30, 36, .4))): rabbit(c, gx + dx, gy + dy, k, face=-1, pose="hop")
    vignette(c, 40, "#2a1a10")
    actor(c, "farmer", 250, 650, 1.95, view="34", face=1, pose="stand", expr="deadpan", stance="weight")
    P["front"](c)

# ------------------------------------------------------------ frame 3: the gun bolted onto the truck; the emus outrun it (no flash, no shake)
def f3(c):
    P = dirt_track(c, light=(-0.6, -1.0), horizon=820, vp=(900, 820))
    glow(c, 260, 260, 700, "#fff0c8", 100)
    flock(c, [dict(x=x, y=y, s=s, view="side", face=1, pose="run", step=st, seed=i, tone=t) for i, (x, y, s, st, t) in enumerate(((820, 836, .1, .2, .3), (900, 830, .08, .7, -.3), (960, 840, .09, .3, 0), (870, 870, .14, .6, -.2), (1010, 930, .26, .1, .2), (930, 980, .3, .7, -.4), (1060, 990, .28, .4, .1)))])
    tx, ty, ts = 80, 1260, 1.04
    ford_truck(c, tx, ty, ts, gun=False, dust=True)
    c.save(); c.clipPath(rect(tx + 326 * ts, ty - 352 * ts, tx + 446 * ts, ty - 248 * ts, 8 * ts), doAntiAlias=True); head_of(c, "sergeant", tx + 396 * ts, ty - 286 * ts, .34, yaw=55, expr="stern"); c.restore()
    box(c, rect(tx + 150 * ts, ty - 330 * ts, tx + 172 * ts, ty - 180 * ts, 3), STEEL, INK, 6)
    actor(c, "gunner", tx + 70 * ts, ty - 180 * ts - 364 * .5, .5, view="side", face=1, pose="hold", expr="worried", stance="sit", seat=150)
    lewis_gun(c, tx + 162 * ts, ty - 350 * ts, .58 * ts, 1, ang=-4, bipod=False)
    gags.speed_lines(c) if False else None
    vignette(c, 40, "#2a1a10")
    for i, (x, h) in enumerate(((70, 1700), (1000, 1640))): box(c, poly([(x - 26, 1920), (x + 26, 1920), (x + 20, h), (x - 22, h - 6)]), "#8a6a48", dark("#8a6a48", .45), 9)
    c.drawLine(-20, 1730, 1100, 1660, strokep(C("#5d5a58"), 5)); c.drawLine(-20, 1800, 1100, 1730, strokep(C("#5d5a58"), 5))
    foreground(c, "grass", col="#4a3622", seed=6, h=.9)

# ------------------------------------------------------------ frame 4 (gag): the telegrams bury the Minister for Defence; his hand comes out and signs
def f4(c):
    P = minister_office(c, light=(0.6, -1.0), desk_y=1120)
    candlestick_phone(c, 900, 1060, .8)
    c.save(); c.translate(150, 1000); c.rotate(-6); box(c, rect(-70, -40, 70, 40, 8), "#2a262c", INK, 5); c.drawCircle(-30, -10, 14, fillp(C("#3a5a8a"))); c.restore()
    form = poly([(620, 1070), (900, 1090), (884, 1230), (600, 1210)]); c.drawPath(moved(form, 6, 10), fillp(C("#000000", 70), 4)); box(c, form, "#f6f1e2", INK, 5)
    for k in range(4): ink_line(c, [(640, 1100 + k * 24), (840 - k * 30, 1116 + k * 24)], 4, C("#8a8070"))
    glow(c, 830, 500, 650, "#fff0c8", 90)
    r = random.Random(8)
    for i in range(16): telegram(c, r.uniform(-40, 1120), 1460 + r.random() ** .7 * 420, r.uniform(.9, 1.25), rot=r.uniform(-60, 60), word=r.random() < .6, seed=200 + i)
    bk = poly([(820, 1500), (1020, 1500), (995, 1780), (845, 1780)]); box(c, bk, "#9a7040", INK, 6)
    for k in range(6): c.drawLine(830 + k * 36, 1504, 850 + k * 30, 1776, strokep(C("#6a4a2a"), 4))
    for i in range(5): telegram(c, 870 + i * 28, 1490 - (i % 2) * 30, .8, rot=-30 + i * 15, word=False, seed=300 + i)
    minister_buried(c, 430, 880, .95, n=74, seed=5, sign=(770, 1150))
    vignette(c, 50, "#2a1a10")

FRAMES = {"f1": ("emu1", f1, ["A", "THOUSAND", "EMUS"], ["THOUSAND"]), "f2": ("emu2", f2, ["AND", "BROKE", "THE", "RABBIT", "FENCES"], []),
          "f3": ("emu3", f3, ["THE", "EMUS", "OUTRAN", "IT"], []), "f4": ("emu4", f4, ["SO", "THE", "GUNS", "WENT", "BACK"], [])}

# ------------------------------------------------------------ the model sheet
def label(c, s, x, y, size=30): text(c, s, x, y, size, fill="#ffffff", sw=6, shadow=False)
def model_sheet():
    SW, SH = 3000, 4900; s, c = new_frame(SW, SH); c.clear(C("#8d9aa0")); doodle.LIGHT[0] = (-0.5, -1.0)
    label(c, "THE GREAT EMU WAR (1932): MODEL SHEET", SW / 2, 80, 56)
    label(c, "THE EMU: a real bird, two legs, three toes, no arms. Shaggy grey-brown body, bare blue-grey neck, small dark-capped head, orange-brown eye", SW / 2, 150, 32)
    E = [("side", "stand", {}), ("34", "stand", {}), ("front", "stand", {}), ("back", "stand", {}), ("side", "walk", dict(step=.25, eye="deadpan")),
         ("side", "run", {}), ("front", "tilt", dict(eye="wide")), ("side", "eat", dict(hold="wheat")), ("side", "peck", {}), ("side", "drink", {})]
    for i, (v, p, kw) in enumerate(E):
        x = 230 + (i % 5) * 600; y = 760 + (i // 5) * 680
        emu(c, x, y, .82, view=v, pose=p, seed=3, **kw); label(c, {"34": "three-quarter"}.get(v, v) + ", " + {"tilt": "head tilt", "eat": "pulling wheat", "peck": "pecking", "drink": "drinking", "walk": "walk, deadpan eye"}.get(p, p), x + 80, y + 64, 30)
    # the flock: overlapping groups on a strip of ground
    c.save(); c.clipRect(skia.Rect.MakeLTRB(60, 1560, SW - 60, 2160)); vgrad(c, (60, 1560, SW - 60, 1800), SKY_T, SKY_B); vgrad(c, (60, 1800, SW - 60, 2160), STUBBLE, WHEAT_D); scrub_line(c, 1800, 60, SW - 60, 60)
    b = flock_spec(140, 2860, 1830, 2120, 60, .34, .1, seed=12, groups=6, spread=1.4); flock(c, b); c.restore(); c.drawRect(skia.Rect.MakeLTRB(60, 1560, SW - 60, 2160), strokep(INK, 6))
    label(c, "the flock: overlapping groups, sizes and tones varied, mixed views and poses, never one bird pasted in a grid", SW / 2, 2210, 30)
    # the cast
    cast = [("meredith", "Major Meredith, RAA", dict(pose="point", expr="stern")), ("sergeant", "Sergeant McMurray", dict(pose="hips", expr="smug")), ("gunner", "Gunner O'Halloran", dict(pose="cower", expr="worried")),
            ("cameraman", "the newsreel cameraman", dict(pose="shrug", expr="talk")), ("farmer", "the farmer (veteran), 1932", dict(pose="hips", expr="deadpan")), ("pearce", "Sir George Pearce, Defence", dict(pose="read", expr="tired", hold="scroll")),
            ("mp", "MP who asks", dict(pose="point", expr="shout")), ("mp", "MP, the interjector", dict(pose="shrug", expr="grin", opt=dict(n=1)))]
    for i, (who, name, act) in enumerate(cast):
        x0 = 120 + (i % 4) * 720; yf = 2760 + (i // 4) * 640; opt = act.pop("opt", None)
        for j, (v, f) in enumerate((("front", 1), ("34", 1), ("back", 1))): actor(c, who, x0 + j * 165, yf, .44, view=v, face=f, at="feet", opt=opt)
        a = dict(act); actor(c, who, x0 + 3 * 165 + 20, yf, .44, view="34", face=-1, at="feet", opt=opt, **a); label(c, name, x0 + 260, yf + 50, 28)
    # props and the big-change drawings
    Y = 3560; label(c, "1932 KIT: Lewis gun (drum on top, cooling shroud), Ford AA truck, hand-crank newsreel camera, brass tally counter, telegrams, real rabbits", SW / 2, Y, 30)
    lewis_gun(c, 330, Y + 200, .62); ford_truck(c, 1000, Y + 450, .55, gun=True); newsreel_camera(c, 1800, Y + 640, .5, crank=40); tally_counter(c, 2160, Y + 250, .9, badge="999+")
    for i in range(4): telegram(c, 2120 + i * 40, Y + 530 - i * 30, .55, rot=-10 + i * 8, seed=i)
    rabbit(c, 250, Y + 500, .6); rabbit(c, 470, Y + 500, .6, pose="sit", face=-1)
    for k, age in enumerate((0, 1, 2)): actor(c, "farmer", 2570 + k * 150, Y + 560, .44, view="34", face=-1, at="feet", opt=dict(age=age), expr="tired")
    label(c, "farmer 1932 / 1943 / 1948", 2720, Y + 605, 24)
    Y2 = 4280; label(c, "BIG CHANGES ARE NEW DRAWINGS (not the rig bent): Meredith prone with binoculars, the gunner prone behind the gun, the Minister under the telegrams", SW / 2, Y2 - 70, 30)
    meredith_prone(c, 600, Y2 + 380, .55); prone_side(c, "gunner", 1330, Y2 + 420, .42, face=-1, look="gun", expr="stern")
    gunner_prone_rear(c, 1880, Y2 + 190, .38); label(c, "from low behind", 1880, Y2 + 590, 24)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(2160, Y2 - 40, SW - 60, SH - 20)); minister_buried(c, 2560, Y2 + 390, .42, n=40, sign=(2730, Y2 + 470)); c.restore()
    save(s, out("model_sheet.png")); img = cv2.imread(out("model_sheet.png")); cv2.imwrite(out("model_sheet.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 90]); os.remove(out("model_sheet.png"))

def places_strip():
    """the five places drawn tall, as thumbnails (used on the contact sheet)"""
    thumbs = []
    for fn in (lambda c: wheat_farm(c), lambda c: farm_dam(c), lambda c: dirt_track(c), lambda c: parliament(c), lambda c: minister_office(c)):
        s, c = new_frame(); P = fn(c)
        if "rows" in P:
            for i, y in enumerate(P["rows"][:5]):
                for k in range(5): actor(c, "mp", 110 + k * 210 + (i % 2) * 90, y + 30, .4, view="front" if (k + i) % 3 else "34", face=1 if k % 2 else -1, at="feet", stance="sit_front", opt=dict(n=k + i), expr="neutral")
        if P.get("front"): P["front"](c)
        a = cv2.cvtColor(np.ascontiguousarray(s.makeImageSnapshot().toarray(colorType=skia.ColorType.kBGRA_8888_ColorType)), cv2.COLOR_BGRA2BGR)
        thumbs.append(a)
    return thumbs

def contact():
    ms = cv2.imread(out("model_sheet.jpg")); fr = [cv2.imread(out(f"frame_{i}.jpg")) for i in range(1, 5)]
    th = places_strip(); cv2.imwrite(out("places_strip.jpg"), np.hstack([cv2.resize(t, (540, 960)) for t in th]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    Hh = 1920; ms_r = cv2.resize(ms, (int(ms.shape[1] * Hh / ms.shape[0]), Hh), interpolation=cv2.INTER_AREA)
    gap = np.full((Hh, 30, 3), 40, np.uint8); row = [ms_r]
    for f in fr: row += [gap, f]
    top = np.hstack(row)
    tw = 540; pl = [cv2.resize(t, (tw, 960), interpolation=cv2.INTER_AREA) for t in th]; g2 = np.full((960, 30, 3), 40, np.uint8)
    pl = np.hstack(sum([[t, g2] for t in pl], [])[:-1]); pad = top.shape[1] - pl.shape[1]
    pl = np.hstack([np.full((960, pad // 2, 3), 40, np.uint8), pl, np.full((960, pad - pad // 2, 3), 40, np.uint8)])
    sheet = np.vstack([top, np.full((30, top.shape[1], 3), 40, np.uint8), pl])
    cv2.imwrite(out("samples_sheet.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
    k = 1560 / sheet.shape[0]; ph = cv2.resize(sheet, (int(sheet.shape[1] * k), 1560), interpolation=cv2.INTER_AREA)
    cv2.imwrite(out("samples_sheet_phone.jpg"), ph, [cv2.IMWRITE_JPEG_QUALITY, 85])

if __name__ == "__main__":
    want = sys.argv[1:] or ["sheet", "f1", "f2", "f3", "f4", "contact"]
    for i, k in enumerate(("f1", "f2", "f3", "f4")):
        if k in want:
            t = time.time(); sid, fn, cap, hot = FRAMES[k]; img = frame(sid, fn, cap, hot); cv2.imwrite(out(f"frame_{i + 1}.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(k, round(time.time() - t, 1), "s")
    if "sheet" in want: model_sheet(); print("sheet")
    if "contact" in want: contact(); print("contact")
