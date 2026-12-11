"""shots_A.py v4 - Artist A: two_frogs shots 4-11, 22-24, 39-41 redrawn with the approved v4 kit (build/kit_v4.py: the v4b drawn frogs,
the pit_v6 ray-cast pit, the story sun).

Every frame: the hour (KV.set_time from the shot's state sun), the kept pit plate for the shot's camera, the figures as kept lit sprites
(beats: drawing / blend >= .5 -> drawing_b, sac, jaw, mouth, lids, blink, cN.up, head.yaw, dx, dy), the lip layer over the crowd's bodies,
the heads that lean over it. No blur, no haze on figures, the grade baked here (grade.py leaves 1-47 alone). 11 = 39 = 41: one function,
three hours (gold sun 9, cold re-grade, stadium gold with cheer faces)."""
import os, sys, math
import numpy as np, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import kit_v4 as KV
import scenelib as SL
from kit_v4 import W, H, D, R

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}
def cur(st, aid, default=None):
    a = act(st, aid)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]
def ch(st, aid, k, default=None):
    v = act(st, aid).get(k); return default if v is None else v
def clamp01(x): return max(0.0, min(1.0, float(x)))
def prog(st, aid, name):
    """0..1 toward drawing_b `name` (1 once it is the held drawing)"""
    a = act(st, aid)
    if a.get("drawing") == name: return 1.0
    if a.get("drawing_b") != name or a.get("blend") is None: return 0.0
    return clamp01(a["blend"])
def lf(st): return float(st.get("f0", 0)) + float(st.get("lf", 0))
def sun_of(st, default=12):
    s = (st.get("shot") or {}).get("state") or {}
    v = s.get("sun"); return default if v is None else v

class view:
    """the shot camera (beats zoom, never below 1.0 so no edge shows; pan handled by the shot itself where it is a real move)"""
    def __init__(self, c, st, pan=False):
        self.c = c; s = dict(st); cam = dict(st.get("camera") or {})
        cam["scale"] = max(1.0, float(cam.get("scale", 1.0)))
        if not pan: cam["pan_x"] = 0.0; cam["pan_y"] = 0.0
        s["camera"] = cam; self.cm = SL.camera(c, s)
    def __enter__(self): return self.cm.__enter__()
    def __exit__(self, *a): return self.cm.__exit__(*a)

def face(base, a=None, **kw):
    f = KV.beat_face(base, a); f.update(kw); return f

def c2_on(c, entry, s_c2, face_, sac=0.0, yaw=-10, pitch=None, roll=0.0, nod=0.0):
    """the Reply Guy crouched on top of C1's head"""
    m, sp, x, y = entry[:4]
    inf = sp.at(x, y); hx, hy = inf["head"]; hr = inf["head_r"]
    p = pitch if pitch is not None else -8
    s2 = KV.frog_sprite("c2", s_c2, pose="sit", yaw=yaw, pitch=p + nod, roll=roll, face=face_, sac=sac)
    KV.put(c, s2, hx + hr * .08, hy - hr * .55)
    return s2

# ====================================================================== the rim row from the floor (5, 11 = 39 = 41, 22)
ROW_CAM = dict(pos=(0, 1.0, -2.4), f=1700, cy=700)
def row_cam(f=1400, cy=900, x=0.0, h=D - 3.5, back=-2.6):
    """from inside the shaft against the near wall, about 30 degrees up at the far rim: the rim is a gentle arc across the frame"""
    return KV.cam((x, h, back), (0, D + .06, R - .3), f, cy=cy)

def row_layout(names, xs, ss):
    """the crowd by screen x and size (s = px per model unit; face width: c1 1.44 s, c5 1.32 s, c6 1.2 s, c3 / c4 / c2 1.0 s)"""
    return [dict(kind=k, x=x, s=sz) for k, x, sz in zip(names, xs, ss)]

def rim_row(c, st, hour, faces, sacs, layout, cm, sun_xy=(560, 330), clouds=((150, 230, 240, 11), (930, 170, 200, 12)), c2=None, lifts=None,
            extra_back=None, hero=None, cheer=False, order=None):
    """the row on the rim, tight (lip about y 1000, faces 300-420 px), and frog 2's head big at the bottom looking up at them"""
    plate = KV.pit_plate(cm, hour, sun_xy=sun_xy, clouds=clouds, bridge=False)
    KV.set_time(hour)
    plate.draw_back(c)
    if extra_back: extra_back(c)
    mem = []
    for m in layout:
        m = dict(m); k = m["kind"]
        m["face"] = faces.get(k, "calm"); m["sac"] = sacs.get(k, 0.0)
        if lifts and k in lifts: m["dy"] = m.get("dy", 0.0) + lifts[k]
        mem.append(m)
    if order: mem.sort(key=lambda m: order.index(m["kind"]))
    out = KV.crowd(c, plate, mem)
    if cheer:
        ph = 1.0 if int(lf(st) / 8) % 2 else -1.0
        for e in out: KV.cheer_arms(c, e[1], e[2], e[3], e[0]["kind"], phase=ph)
    if c2:
        for e in out:
            if e[0]["kind"] == "c1":
                kw = dict(c2); kw["s_c2"] = e[1].s * .45; c2_on(c, e, **kw)
    if hero is not None:
        KV.hero_up(c, **hero)
    return out

def hero(st, base="look_up", **kw):
    """frog 2 at the bottom of a row shot: three-quarter, eyes up at them, his eyes about y 1640 (below the caption band)"""
    f = face(base, look=(-.15, 1.0), lid=kw.pop("lid", .08), blink=bool(ch(st, "frog2", "blink", False)), **kw)
    return dict(x=660, eye_y=1650, s=600, yaw=-26, pitch=-20, face=f)

# ====================================================================== 4: worm's-eye from the mud, heads pop over the rim
def shot4(c, f, st):
    hour = sun_of(st, 12)
    with view(c, st):
        cm = KV.cam_floor(tilt=26, f=720, h=1.0, back=-2.5)
        plate = KV.pit_plate(cm, hour, sun_xy=(640, 200), clouds=((330, 190, 220, 21), (800, 260, 180, 22)), bridge=False)
        KV.set_time(hour); plate.draw_back(c)
        a = act(st, "crowd")
        def up(k): return float(a.get(k + ".up", 0.0 if a else 1.0))
        cw = face("calm", look=(0, -.8), lid=.15)
        mem = [dict(kind="c5", th=-.62, face=face("weary", lid=.55, look=(0, -.8)), up=up("c5"), k=2.0),
               dict(kind="c3", th=-.3, face=cw, up=up("c3"), k=2.0),
               dict(kind="c1", th=.02, face=face("calm", lid=.5, look=(0, -.8)), up=up("c1"), k=1.9),
               dict(kind="c4", th=.36, face=face("wide", open=0, mouth="line", look=(0, -.8)), up=up("c4"), k=2.2)]
        out = KV.crowd(c, plate, mem)
        if up("c2") > .05:
            for e in out:
                if e[0]["kind"] == "c1" and e[4] > .8:
                    c.save(); c.translate(0, (1 - min(1.0, up("c2"))) * 40)
                    c2_on(c, e, e[1].s * .5, face("wide", open=0, mouth="smile", look=(0, -.7)), yaw=-15)
                    c.restore()
        # the two frogs on the mud: frog 1 flat and dazed at the left, frog 2 near, three-quarter front-left, chin lifted
        b1 = bool(ch(st, "frog1", "blink", False)); b2 = bool(ch(st, "frog2", "blink", False))
        KV.on_floor(c, cm, -1.05, .6, "frog1", face("tired", lid=.62, look=(.2, .4), blink=b1, mouth="frown"), pose="flat", turn=22, k=KV.FROG_K * .95)
        KV.on_floor(c, cm, .6, -.05, "frog2", face("look_up", look=(-.05, 1.0), blink=b2), turn=-28, pitch=-6, k=KV.FROG_K)

# ====================================================================== 5: the long lens on the row, every pupil drops
def shot5(c, f, st):
    hour = sun_of(st, 12)
    with view(c, st):
        cm = row_cam(f=2000, cy=1000)
        down = prog(st, "crowd", "pupils_down")
        lk = (0, -.15 - .8 * (1 if down >= .5 else 0))
        faces = {"c5": face("weary", look=lk), "c3": face("calm", look=lk, lid=0, mouth="o", open=.15),
                 "c1": face("calm", look=lk, lid=.42), "c4": face("wide", look=lk, mouth="line", open=0)}
        a6 = act(st, "c6"); gasp = (a6.get("drawing") == "gasping")
        faces["c6"] = face("wide", look=(0, -.9) if gasp else (-.6, -.2), open=.6 if gasp else .3)
        lay = row_layout(("c3", "c5", "c1", "c4", "c6"), (120, 320, 545, 770, 965), (300, 235, 285, 255, 250))
        lay[4]["dx"] = float(a6.get("dx") or 0); lay[4]["dy"] = float(a6.get("dy") or 0)
        sacs = {"c6": KV.sac_of(a6.get("sac") or 0) * .6}
        rim_row(c, st, hour, faces, sacs, lay, cm, sun_xy=(830, 330), c2=dict(face_=face("happy", look=lk, open=.3)),
                order=("c3", "c5", "c4", "c6", "c1"), hero=hero(st, "look_up"))

# ====================================================================== 6: the crane up the wall
def crane_cam(p):
    e = p * p * (3 - 2 * p)
    h = 1.0 + (D - 2.2 - 1.0) * e; tilt = 14 + 22 * e; z = -1.6 + .2 * e
    return KV.cam_elev((0, h, z), tilt, 980, cy=H * .5)

def worm(c, x, y, s, out_=1.0):
    """a pink worm leaning out of its hole (out_ 1 out .. 0 pulled in)"""
    if out_ <= .02: return
    L = s * 1.1 * out_
    p = skia.Path(); p.moveTo(x - s * .12, y); p.cubicTo(x - s * .2, y - L * .5, x + s * .25, y - L * .7, x + s * .1, y - L)
    pa = KV.stroke("#2a1d1f", s * .3 + 7); c.drawPath(p, pa)
    c.drawPath(p, KV.stroke("#ec8a9a", s * .3)); c.drawPath(p, KV.stroke("#ffc0c8", s * .08))
    if out_ > .6:
        hx, hy = x + s * .1, y - L
        c.drawCircle(hx - s * .05, hy + s * .02, s * .05, KV.fill("#ffffff")); c.drawCircle(hx + s * .07, hy + s * .02, s * .05, KV.fill("#ffffff"))
        c.drawCircle(hx - s * .05, hy + s * .02, s * .025, KV.fill("#1a1014")); c.drawCircle(hx + s * .07, hy + s * .02, s * .025, KV.fill("#1a1014"))

def shot6(c, f, st):
    hour = sun_of(st, 12)
    cam = st.get("camera") or {}
    p = clamp01(-float(cam.get("pan_y") or 0.0) / 2600.0)
    pq = round(p * 48) / 48
    with view(c, st):
        cm = crane_cam(pq)
        plate = KV.pit_plate(cm, hour, sun_xy=(560, 230), clouds=((200, 260, 260, 31), (900, 200, 220, 32)), bridge=False, tag="crane")
        KV.set_time(hour); plate.draw_back(c)
        # the worm in its hole on the wall
        wp = cm.P(KV.wallp(KV.WORM[0], KV.WORM[1], R - .02))
        if wp:
            wi = prog(st, "worm", "in")
            worm(c, wp[0], wp[1], cm.scale(KV.wallp(KV.WORM[0], KV.WORM[1])) * .55, 1 - wi)
        # the crowd on the rim, eyes wide at the end
        wide = prog(st, "crowd", "eyes_wide") >= .5
        fc = (lambda b: face("wide", look=(0, -.9), open=.25 if wide else 0, mouth="o" if wide else "line", lid=0)) if True else None
        mem = [dict(kind="c3", th=-.8, face=fc(0), k=1.1), dict(kind="c5", th=-.4, face=face("weary", look=(0, -.9), lid=.3 if wide else .55), k=1.1),
               dict(kind="c1", th=0.0, face=face("calm", lid=.1 if wide else .4, look=(0, -.9)), k=1.1),
               dict(kind="c4", th=.4, face=fc(0), k=1.2), dict(kind="c6", th=.8, face=fc(0), k=1.05)]
        out = KV.crowd(c, plate, mem)
        for e in out:
            if e[0]["kind"] == "c1": c2_on(c, e, e[1].s * .5, face("wide", look=(0, -.9), open=.2))
        # the two frogs at the foot of the wall, looking up
        gulp = prog(st, "frog1", "sit_lookup_gulp") >= .5
        b1 = bool(ch(st, "frog1", "blink", False)); b2 = bool(ch(st, "frog2", "blink", False))
        KV.on_floor(c, cm, .55, 1.0, "frog2", face("look_up", look=(-.1, 1.0), blink=b2), turn=-30, pitch=None)
        KV.on_floor(c, cm, -.75, 1.25, "frog1", face("tired", look=(.1, .9), lid=.3, mouth="o" if gulp else "frown", open=.3 if gulp else 0, blink=b1), turn=30)

# ====================================================================== 7: across the pit at rim height, the sun behind the row
def shot7(c, f, st):
    hour = sun_of(st, 11)
    with view(c, st):
        a = act(st, "crowd")
        sh = prog(st, "crowd", "shout_round1") >= .5
        sac = KV.sac_of(a.get("sac") or 0); jaw = float(a.get("jaw") or (.6 if sh else 0))
        def fc(kind):
            if not sh: return face("calm", look=(0, -.6), lid=.3 if kind != "c5" else .6)
            if kind in ("c5", "c6"): return face("shout", lid=1.0, open=max(.6, jaw + .25))
            return face("shout", look=(0, -.6), open=max(.6, jaw + .25))
        faces = {k: fc(k) for k in ("c3", "c5", "c1", "c4", "c6")}
        sacs = {"c1": sac * 1.4}                     # only the loudest blows his sac on the first shout
        lay = row_layout(("c3", "c5", "c1", "c4", "c6"), (110, 315, 540, 770, 970), (295, 230, 280, 250, 255))
        rim_row(c, st, hour, faces, sacs, lay, row_cam(f=1900, cy=1000, h=D - 2.6), sun_xy=(540, 360),
                clouds=((150, 250, 240, 41), (930, 200, 210, 42)),
                c2=dict(face_=face("shout", open=max(.6, jaw + .25), look=(0, -.6)) if sh else face("calm", look=(0, -.5))),
                order=("c3", "c5", "c4", "c6", "c1"), hero=hero(st, "look_up" if not sh else "calm", mouth="line"))

# ====================================================================== 8 / 23: just under the lip, C1's chin on the moss with C2 on his head
def lip_cam(): return KV.cam((0, D - 1.25, .2), (0, D + .1, R - .3), 1500, cy=1190)

def c1_close(c, st, hour, c1_face, c1_sac, c2_face, c2_sac, c2_nod=0.0, c2_look_down=False, c6=None, sun_xy=(330, 300)):
    cm = lip_cam()
    plate = KV.pit_plate(cm, hour, sun_xy=sun_xy, clouds=((780, 250, 300, 51),), bridge=False)
    KV.set_time(hour); plate.draw_back(c)
    mem = [dict(kind="c1", x=520, face=c1_face, sac=c1_sac, s=470, pitch=-2, yaw=-16, up=.99, dy=170)]
    if c6: mem.insert(0, dict(kind="c6", x=930, face=c6["face"], s=150, dx=c6["dx"], dy=c6["dy"], up=1.0, pitch=-12, yaw=-24))
    out = KV.crowd(c, plate, mem)
    for e in out:
        if e[0]["kind"] == "c1":
            c2_on(c, e, 175, c2_face, sac=c2_sac, yaw=-12 if not c2_look_down else -4,
                  pitch=-8 + (34 if c2_look_down else 0) + c2_nod, roll=-8 if c2_look_down else 0)

def shot8(c, f, st):
    hour = sun_of(st, 11)
    with view(c, st):
        a1 = act(st, "c1"); smug = prog(st, "c1", "speak_sac_swell") >= .5
        c1f = face("smug" if smug else "calm", lid=.62 if smug else .5, look=(.1, -.6), mouth="smile" if smug else "line", corners=.3 if smug else 0)
        nod = 8 if (cur(st, "c2") == "nod" and int(lf(st) / 8) % 2 == 0) else 0
        a6 = act(st, "c6"); c6 = None
        if a6:
            c6 = dict(face=face("shout", lid=1.0, open=.8), dx=float(a6.get("dx") or 0), dy=float(a6.get("dy") or 0))
            if c6["dx"] >= 319: c6 = None
        c1_close(c, st, hour, c1f, min(.8, .6 * KV.sac_of(a1.get("sac") or 0, "c1")), face("happy", look=(0, -.5), open=.35), 0.0, c2_nod=nod, c6=c6)

def shot23(c, f, st):
    hour = sun_of(st, 6)
    with view(c, st):
        a2 = act(st, "c2"); dn = prog(st, "c2", "look_down_c1") >= .5 or cur(st, "c2") == "sac_deflate_slow"
        defl = cur(st, "c2") == "sac_deflate_slow"
        if dn: f2 = face("look_up", look=(.2, -1.0), lid=.1, mouth="smile" if not defl else "frown", corners=.4 if not defl else -.5, open=0)
        else: f2 = face("shout", a2, look=(0, -.4))
        if not dn and a2.get("mouth") in (None,): f2["open"] = .55
        c1_close(c, st, hour, face("weary", lid=.55, look=(0, -.5), mouth="line", corners=-.1), 0.0, f2, KV.sac_of(a2.get("sac") or 0), c2_look_down=dn,
                 sun_xy=(300, 260))

# ====================================================================== 9: the Concern Troll at the crowd's own height
def shot9(c, f, st):
    hour = sun_of(st, 10)
    with view(c, st):
        cm = KV.cam((-.4, D - 1.4, -.2), (.5, D + .1, R - .3), 1350, cy=1170)
        plate = KV.pit_plate(cm, hour, sun_xy=(760, 300), clouds=((260, 260, 260, 61),), bridge=False)
        KV.set_time(hour); plate.draw_back(c)
        nod = 6 if (cur(st, "crowd_bg") == "nod" and int(lf(st) / 10) % 2 == 0) else 0
        a3 = act(st, "c3"); pity = prog(st, "c3", "tilt_pity")
        f3 = face("pity" if pity >= .5 else "calm", a3, look=(.3, -.8))
        if a3.get("mouth") is None: f3["mouth"] = "frown" if pity >= .5 else "line"; f3["open"] = 0
        if a3.get("lids") is not None: f3["lid"] = max(.15, float(a3["lids"]))
        mem = [dict(kind="c5", x=760, s=150, face=face("weary", lid=.6, look=(-.2, -.7)), pitch=-14 + nod, yaw=-10),
               dict(kind="c1", x=945, s=150, face=face("smug", look=(-.3, -.7)), pitch=-14 + nod, yaw=-18),
               dict(kind="c3", x=420, s=540, face=f3, pitch=-12, yaw=26, roll=12 if pity >= .5 else 0, dy=30)]
        KV.crowd(c, plate, mem)

# ====================================================================== 10: the old toad, eyes shut, the slow head shake
def shot10(c, f, st):
    hour = sun_of(st, 10)
    with view(c, st):
        cm = KV.cam((.2, D - 1.5, -.3), (0, D + .1, R - .3), 1350, cy=1180)
        plate = KV.pit_plate(cm, hour, sun_xy=(720, 330), clouds=((250, 250, 260, 71),), bridge=False)
        KV.set_time(hour); plate.draw_back(c)
        a = act(st, "c5")
        yaw = float(a.get("head.yaw") or 0) * 14
        f5 = face("weary", a, lid=1.0)
        if a.get("mouth") is None: f5["mouth"] = "frown"; f5["open"] = 0
        KV.crowd(c, plate, [dict(kind="c5", x=540, s=460, face=f5, sac=KV.sac_of(a.get("sac") or 0) * .6, pitch=-6, yaw=yaw, up=.99, dy=80)])

# ====================================================================== 11 / 39 / 41: the low row, the tiniest frog centred
ROW11 = (("c5", "c3", "c1", "c4", "c6"), (55, 200, 345, 575, 850), (235, 300, 285, 265, 260))
def row11(c, st, mode="live"):
    """mode: 'live' (shot 11 driven by its beats), 'cold' (39, the same frame re-graded), 'cheer' (41, the same frame, cheer faces)"""
    a = act(st, "crowd"); a4 = act(st, "c4")
    jaw = float(a.get("jaw") if a.get("jaw") is not None else .625)
    s4 = KV.sac_of(a4.get("sac") if a4.get("sac") is not None else 1.0, "c4")
    cheer = mode == "cheer"
    nod = (cur(st, "crowd") == "nod_once")
    lk = (0, -.75)
    faces = {}
    if cheer:
        for k in ("c5", "c1", "c6"): faces[k] = face("cheer_arcs")
        for k in ("c3", "c4"): faces[k] = face("cheer_wide", look=lk)
    else:
        for k in ("c5", "c3", "c1", "c6"):
            fcx = face("shout", look=lk, open=max(.55, jaw + .25))
            if k == "c5": fcx.update(lid=1.0)
            faces[k] = fcx
        f4 = face("shout", a4, look=lk); f4["open"] = max(.6, float(a4.get("jaw") or .75)) if a4.get("mouth") is None else max(.45, f4.get("open", .6))
        if a4.get("blink"): f4["blink"] = True
        faces["c4"] = f4
    sacs = {"c4": min(s4, 2.5)}                    # only the tiny frog blows his sac, at about the size of his head
    lay = row_layout(*ROW11)
    if nod and not cheer:
        for m in lay: m["dy"] = 8
    hour = {"live": sun_of(st, 9), "cold": "cold", "cheer": "gold"}[mode]
    def back(cc):
        if cheer: KV.bloom(cc, 575, 420, 820, 210)
    cm = row_cam(f=2000, cy=1000)
    hf = hero(st, "calm_smile", lid=.0, corners=.9) if cheer else hero(st, "look_up")
    rim_row(c, st, hour, faces, sacs, lay, cm, sun_xy=(575, 330), extra_back=back, cheer=cheer, order=("c5", "c3", "c6", "c1", "c4"),
            c2=dict(face_=face("cheer_arcs") if cheer else face("shout", look=lk, open=.7)), hero=hf)
    if cheer:   # a few motion ticks round the row
        for x, y, a_ in ((90, 470, -150), (990, 470, -30), (470, 380, -100), (700, 380, -80)):
            for k in (-1, 0, 1):
                aa = math.radians(a_ + k * 18); c.drawLine(x, y, x + math.cos(aa) * 46, y + math.sin(aa) * 46, KV.stroke("#2a1d1f", 6))

def shot11(c, f, st):
    with view(c, st): row11(c, st, "live")

def shot39(c, f, st):
    with view(c, st):
        p = skia.Paint(); p.setColorFilter(KV.desat_filter(.45, (.88, .95, 1.12)))
        c.saveLayer(None, p); row11(c, st, "cold"); c.restore()

def shot41(c, f, st):
    with view(c, st): row11(c, st, "cheer")

# ====================================================================== 22: the whole rim, the sun lower and redder: C1 balloons, C4's sac lifts him
def shot22(c, f, st):
    hour = sun_of(st, 6)
    with view(c, st):
        a = act(st, "crowd"); a4 = act(st, "c4")
        jaw = float(a.get("jaw") if a.get("jaw") is not None else .625)
        sv = a.get("sac") if a.get("sac") is not None else 1.0
        s4 = KV.sac_of(a4.get("sac") if a4.get("sac") is not None else 1.0, "c4")
        faces = {k: face("shout", look=(0, -.7), tilt=30, open=max(.6, jaw + .25)) for k in ("c5", "c3", "c1", "c6")}
        faces["c5"].update(lid=1.0)
        lifted = cur(st, "c4") in ("lifted", "lifted_b") or (isinstance(a4.get("drawing"), str) and a4.get("drawing", "").startswith("lifted"))
        faces["c4"] = face("strained" if lifted else "shout", look=(0, -.7), open=.7)
        lay = row_layout(("c5", "c3", "c1", "c4", "c6"), (90, 280, 490, 740, 960), (230, 285, 280, 250, 250))
        dy4 = float(a4.get("dy") or 0.0)
        if lifted:
            dy4 += -60 * clamp01((s4 - 3.0) / 3.0)
            lay[3]["dx"] = 6 if cur(st, "c4") == "lifted_b" else -6
        lay[3]["dy"] = dy4
        sacs = {"c1": KV.sac_of(sv) if float(sv) > 1.05 else 0.0, "c4": s4}
        rim_row(c, st, hour, faces, sacs, lay, row_cam(f=1900, cy=1000), sun_xy=(620, 330),
                clouds=((150, 230, 240, 81), (930, 170, 200, 82)), c2=dict(face_=face("shout", look=(0, -.7), open=.7)),
                order=("c5", "c3", "c6", "c1", "c4"), hero=hero(st, "calm"))

# ====================================================================== 24: high over the centre: the rim leans in, one small calm frog below
def shot24(c, f, st):
    hour = sun_of(st, 5)
    with view(c, st):
        cm = KV.cam((0, D + 4.2, -2.6), (0, 0, 1.2), 1050, cy=1180)
        plate = KV.pit_plate(cm, hour, sun_xy=None, bridge=False)
        KV.set_time(hour); plate.draw_back(c)
        a = act(st, "crowd"); a2 = act(st, "frog2")
        jaw = float(a.get("jaw") if a.get("jaw") is not None else .75)
        sac = KV.sac_of(a.get("sac") if a.get("sac") is not None else 2.0)
        lean = prog(st, "crowd", "lean_in")
        look = prog(st, "frog2", "look_up_calm") >= .5
        KV.on_floor(c, cm, 0, .5, "frog2", face("calm_smile" if look else "calm", look=(0, 1.0) if look else (0, .3), lid=.2), turn=-25, k=KV.FROG_K * 2.4)
        for k, th in (("c5", -1.45), ("c3", -.85), ("c1", -.25), ("c4", .3), ("c6", .85), ("c3", 1.4)):
            P = KV.rim_point(th, False); p0 = cm.P(P); cen = cm.P(np.array([0, D, 0]))
            dx = dy = 0.0
            if p0 and cen and lean > 0:
                v = np.array(cen) - np.array(p0); v /= np.linalg.norm(v); dx, dy = v * 26 * lean
            KV.on_rim_outside(c, cm, th, k, face("shout", look=(0, -.9), tilt=30, open=max(.5, jaw + .2)), sac=sac * (1.3 if k == "c4" else 1.0),
                              dx=dx, dy=dy, k=KV.FROG_K * 1.4, pitch=40)

# ====================================================================== 40: low close on frog 2 in the same cold
def shot40(c, f, st):
    with view(c, st):
        p = skia.Paint(); p.setColorFilter(KV.desat_filter(.35, (.9, .96, 1.1)))
        c.saveLayer(None, p)
        cm = KV.cam((.3, .9, -1.8), (0, 4.5, R), 760, cy=1100)
        plate = KV.pit_plate(cm, "cold", sun_xy=None, clouds=(), bridge=False)
        KV.set_time("cold"); plate.draw_back(c); plate.draw_front(c)
        b = bool(ch(st, "frog2", "blink", False))
        t = clamp01((lf(st) - 3926) / 40.0)
        KV.draw(c, 540, 1265, 505, "frog2", yaw=30, pitch=-10, face=face("look_up", look=(-.25, 1.0), lid=0, corners=.3 + .5 * t, blink=b))
        c.restore()

SHOTS = {4: shot4, 5: shot5, 6: shot6, 7: shot7, 8: shot8, 9: shot9, 10: shot10, 11: shot11, 22: shot22, 23: shot23, 24: shot24,
         39: shot39, 40: shot40, 41: shot41}
