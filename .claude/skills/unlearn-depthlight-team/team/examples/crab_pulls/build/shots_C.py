"""shots_C.py - Artist C: crab_pulls shots 21-33 (the people section).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_C / crab_cast), finished with the shot-18 light
pass and the shot's fixed grade, and kept in build/cache_C/. Per frame a shot only places kept images inside the camera
(scenelib.camera) and draws the spoken line screen-fixed. States are picked from st["actors"][id]["drawing"] when the beats
file names one, else from the shot list's beat frames (shot["beats"]).
Order per shot: background -> moving sprites (sign, ring) -> near figures -> patches (mouths) -> screen-fixed speech."""
import sys, os, math, json
import json, os
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
LOOKDEV = os.path.join(os.path.dirname(HERE), "lookdev")
if LOOKDEV not in sys.path: sys.path.append(LOOKDEV)
import cast_C as C
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)
_WORDS = None
def words():
    global _WORDS
    if _WORDS is None: _WORDS = json.load(open(os.path.join(ROOT, "words.json")))
    return _WORDS

def talk_mouth(f, f0, f1, cycle=("talk", "o", "talk", "flat"), step=5):
    """mouth drawing for frame f while a line is spoken between frames f0..f1: open shapes inside words, closed between"""
    if f < f0 or f >= f1: return "flat"
    for w in words():
        if w["f0"] <= f < w["f1"] and f0 <= w["f0"] < f1:
            k = (f - w["f0"]) // step
            return cycle[k % len(cycle)] if (w["f1"] - f) > 2 else "flat"
    return "flat"

def beat_frame(st, n, default):
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

def drawing_of(st, actor, default=None):
    a = (st.get("actors") or {}).get(actor) or {}
    return a.get("drawing", default)

_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return _MEMO[k]

def cam(c, st):
    import scenelib as L
    return L.camera(c, st)


# ====================================================================== SHOT 24: the gym two-shot, the friend's hand becomes the rust claw
S24_SUN = (975, 640)
def _rimdir(x, y, sun=S24_SUN):
    d = np.array([sun[0] - x, sun[1] - y], float); d /= np.linalg.norm(d) + 1e-9; return (d[0], d[1], 0)

def gym_hero(p, hx, hy, r, yaw=-14, pitch=-8, dip=0.0, spec=None, curl="up", rimc="#ffdca8"):
    """the hero mid-curl (teal tee), three-quarter left, the curl arm on the window side; returns the far sleeve hem point"""
    import frame4_gym as F4
    L = (.5, -.45, .4); rd = _rimdir(hx, hy)
    tor = spline([(hx - r * .5, hy + r * .8), (hx - r * 1.15, hy + r * 1.05), (hx - r * 1.3, hy + r * 1.6), (hx - r * 1.1, hy + r * 4.6),
                  (hx + r * 1.2, hy + r * 4.6), (hx + r * 1.35, hy + r * 1.6), (hx + r * 1.15, hy + r * 1.05), (hx + r * .5, hy + r * .82)], t=.8)
    tm = form(p, tor, C.TEE, light=L, shade=C.TEE_SH, core=.1, grad=.8, bounce="#6a5a6a", rim=rimc, rim_dir=(1, -.2, 0), rim_px=12,
              ink=12, ao=.6, ao_r=24, R=200).full()
    for sg in (-1, 1):
        p.stroke([(hx + sg * r * 1.2, hy + r * 1.9), (hx + sg * r * 1.12, hy + r * 4.5)], 3, 3, "#0a141a", alpha=.5, clip=tm)
    p.stroke([(hx - r * .5, hy + r * .9), (hx, hy + r * 1.12), (hx + r * .5, hy + r * .92)], 7, 7, "#22404e", clip=tm)
    ex, ey = hx + r * .1, hy + r * 2.45          # chest print: mountain (the climb)
    form(p, poly([(ex - 56, ey + 34), (ex - 14, ey - 30), (ex + 6, ey), (ex + 22, ey - 18), (ex + 58, ey + 34)]), "#d8a24a", light=L, shade="#7a5420", core=.1, ink=4, R=8)
    p.stroke([(ex - 62, ey + 46), (ex + 62, ey + 46)], 6, 6, "#d8a24a")
    p.multiply(ellipse(hx - r * .1, hy + r * 1.7, r * .55, r * .4), (.72, .74, .78), alpha=.8, blur=16, clip=tm)
    K.folds(p, tm, [[(hx - r * .7, hy + r * 3.0), (hx - r * .2, hy + r * 3.6)], [(hx + r * .8, hy + r * 3.2), (hx + r * .3, hy + r * 3.8)],
                    [(hx - r * .9, hy + r * 1.5), (hx - r * .55, hy + r * 1.9)]], w=34, dark="#000000", lit="#a8c8d0", a=.5, blur=8, light2=(1, -.3))
    # far arm (screen left): hand on the hip, elbow out toward the friend (the claw pinches this sleeve)
    far_sh = (hx - r * 1.1, hy + r * 1.28); far_hand = (hx - r * .95, hy + r * 2.75)
    K.arm(p, far_sh, far_hand, C.TEE, L, r * .3, rim_dir=(1, -.2, 0), ink=11, w=r * .42, bend=-.55, roll=.42)
    hem = (hx - r * 1.42, hy + r * 1.75)
    # near arm: the curl, the dumbbell up at the shoulder against the window
    cu = {"up": 1.0, "down": 0.0}.get(curl, curl)       # 0 = down, 1 = up; in-betweens travel on the forearm's arc
    a0, a1 = math.radians(100), math.radians(-62)       # forearm angle about the elbow
    elb = (hx + r * 1.2, hy + r * 2.0)
    ang = a0 + (a1 - a0) * cu; fl = r * 1.05
    hand = (elb[0] + 20 + math.cos(ang) * fl * .22, elb[1] + math.sin(ang) * fl + dip)
    K.arm(p, (hx + r * 1.15, hy + r * 1.3), hand, C.TEE, L, r * .3, rim_dir=(1, -.2, 0), ink=11, w=r * .5, bend=.25 + .55 * cu, roll=.38)
    form(p, poly([(hand[0] - 30, hand[1] + 30), (hand[0] + 26, hand[1] + 26), (hand[0] + 24, hand[1] + 46), (hand[0] - 28, hand[1] + 50)]),
         "#c84a3a", light=L, shade="#6a2018", core=.1, ink=5, R=6)
    F4.dumbbell(p, hand[0] + 2, hand[1] - 2, 100, s=r / 128, light=L, rd=(1, -.4, 0), ink=9)
    D.ball_hand(p, hand[0], hand[1], r * .32, col=K.SKIN, light=L, shade=K.SKIN_SH, rim=rimc, rim_dir=(1, -.2, 0), ink=11, knuckles=3, k_ang=180)
    spec = spec or dict(eyes="open", lid=.45, tilt=20, brows="angry", mouth="grit", marks=("sweat", "forehead"), look=(.5, -.2), mouth_lat=-36)
    C.hero_head(p, hx, hy, r, yaw, pitch, spec, L, _rimdir(hx, hy), ink=12, rim=rimc)
    return hem, hand

def bench_front(p):
    """the padded flat bench in front of the hero's hips (grounds him; legs stop above the caption band)"""
    L = (.5, -.45, .5); rc = "#ffdca8"
    top = spline([(560, 1168), (1090, 1160), (1100, 1196), (1090, 1226), (560, 1232), (546, 1200)], t=.5)
    form(p, top, "#2e2830", light=L, shade="#0e0a10", core=.2, grad=.6, rim=rc, rim_dir=(.3, -1, 0), rim_px=6, spec=(.25, 14), ink=9, R=30)
    p.stroke([(574, 1198), (1080, 1192)], 3, 3, "#4a4250", alpha=.6)
    for x in (640, 1000):
        form(p, poly([(x - 12, 1228), (x + 12, 1228), (x + 15, 1278), (x - 15, 1278)]), "#4a4650", light=L, shade="#1a1820", core=.2, ink=6, R=6)
    p.multiply(poly([(560, 1272), (1080, 1268), (1080, 1290), (550, 1290)]), (.4, .35, .4), alpha=.7, blur=6)

def gym_friend(p, state, mouth="flat", eyes=None, hand=None):
    """the friend near left, chest-up, three-quarter right (maroon hoodie, cap backwards). state: rest / lift / claw"""
    hx, hy, r = 296, 690, 205
    yaw, pitch = 38, -4
    L = (.6, -.4, .45); rd = _rimdir(hx, hy); RIMC = "#ffd8a8"; RD2 = (1, -.3, 0)
    # the hood bunched behind the neck (drawn before the torso and head)
    form(p, ellipse(hx - r * .25, hy + r * .78, r * 1.05, r * .42, -6), mix(C.HOOD, "#000000", .18), light=L, shade="#24121c", core=.15,
         rim=RIMC, rim_dir=RD2, rim_px=8, ink=12, R=40)
    bm, tor = C.torso(p, hx, hy, r, C.HOOD, C.HOOD_SH, L, RD2, ink=14, bottom=6.4, w=.98, rim_px=12, R=260, yaw_off=.1)
    K.mottle(p, bm, (0, hy, 760, 1920), "#3a1e2c", n=12, r=(50, 120), a=.25, seed=6)
    for sg in (-1, 1):   # raglan seams
        p.stroke([(hx + sg * r * .45, hy + r * .92), (hx + sg * r * .9, hy + r * 1.45), (hx + sg * r * 1.18, hy + r * 1.95)], 4, 4, "#2a1018", alpha=.7, clip=bm, taper=(0, 0))
    # ribbed neckline
    p.stroke([(hx - r * .62, hy + r * .86), (hx + r * .1, hy + r * 1.06), (hx + r * .7, hy + r * .9)], r * .1, r * .1, mix(C.HOOD, "#000000", .3), clip=bm, taper=(.2, .2))
    for sg, x in [(-1, hx + r * .06), (1, hx + r * .4)]:          # drawstrings with metal tips
        p.stroke([(x, hy + r * 1.05), (x + sg * 6, hy + r * 1.85)], 7, 7, "#e8dcd0")
        form(p, ellipse(x + sg * 6, hy + r * 1.9, 8, 13), "#b8b0a8", light=L, shade="#6a6460", spec=(.5, 4), ink=3, R=4)
    bx, by = hx + r * .7, hy + r * 1.7                              # chest badge (a wave)
    form(p, ellipse(bx, by, 42, 42), "#e8dccc", light=L, shade="#9a8c80", core=.1, ink=4, R=10, clip=bm)
    p.stroke([(bx - 28, by + 6), (bx - 12, by - 8), (bx + 4, by + 6), (bx + 20, by - 8), (bx + 30, by + 2)], 6, 6, C.HOOD, clip=bm)
    pk = spline([(hx - r * .7, hy + r * 2.95), (hx + r * .85, hy + r * 2.9), (hx + r * 1.02, hy + r * 3.65), (hx - r * .85, hy + r * 3.7)], t=.3)
    pkm = form(p, pk, mix(C.HOOD, "#000000", .05), light=L, shade=C.HOOD_SH, core=.1, ink=7, R=30, clip=bm).full()
    for (a, b) in [((hx - r * .6, hy + r * 3.02), (hx + r * .75, hy + r * 2.97)), ((hx - r * .66, hy + r * 3.06), (hx - r * .78, hy + r * 3.6))]:
        for j in range(14):
            t0, t1 = j / 14, (j + .5) / 14
            p.stroke([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)], 2.5, 2.5, "#c89aa8", alpha=.7, clip=pkm)
    K.folds(p, bm, [[(hx - r * .9, hy + r * 1.8), (hx - r * .5, hy + r * 2.3)], [(hx + r * .1, hy + r * 2.3), (hx + r * .45, hy + r * 2.65)],
                    [(hx - r * 1.1, hy + r * 3.9), (hx - r * .7, hy + r * 4.2)], [(hx + r * .2, hy + r * 4.4), (hx + r * .6, hy + r * 4.8)],
                    [(hx - r * .4, hy + r * 5.1), (hx, hy + r * 5.5)]], w=40, dark="#140810", lit="#e8b0c0", a=.5, blur=10, light2=(1, -.3))
    e = (0.0 if state == "rest" else 1.0) if eyes is None else eyes
    look = (.15 + .8 * e, -.05 - .1 * e)
    spec = dict(eyes="open", lid=.55, tilt=0, brows="calm", mouth=mouth, look=look, mouth_lat=-32,
                mouth_w=1.05, smirk_side=1)
    C.friend_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=14, rim=RIMC)
    sh = (hx + r * 1.02, hy + r * 1.42)
    if state != "claw":       # the ball hand: resting on his belly (h 0) -> lifted toward the hero's sleeve (h 1), on an arc
        h = (0.0 if state == "rest" else 1.0) if hand is None else hand
        a0, a1 = math.radians(86), math.radians(30); ang = a0 + (a1 - a0) * h; ln = r * (1.45 - .2 * h)
        hp = (sh[0] + math.cos(ang) * ln * .9, sh[1] + math.sin(ang) * ln)
        K.arm(p, sh, hp, C.HOOD, L, r * .27, rim_dir=RD2, ink=14, w=r * .42, bend=.08 - .5 * h, cuff=mix(C.HOOD, "#000000", .2))
        return None
    # claw: NEW DRAWING. The ball hand is now the puller's rust claw (bigger than the hand it replaces), pinching the teal sleeve.
    wrist = (hx + r * 1.42, hy + r * 1.3)
    C.sleeve(p, sh, wrist, C.HOOD, C.HOOD_SH, L, RD2, w=r * .42, bend=-.62, ink=14)
    tip = C.rust_claw(p, wrist, (.8, -.6, -.05), size=190, open_=9, up=(-.6, -.8, 0), L=L, rd=RD2, ink=12, k=1.15)
    return tip

S24_FACE = (330, 735, 545, 880)        # the friend's mouth box
S24_HHEAD = (640, 380, 960, 720)       # the hero's head box

def _s24_build(eyes=1.0, hand=0.0, claw=False, mouth="flat", curl=0.0, hface="lift", skip=()):
    import frame4_gym as F4
    bg, mid = _memo("gym", lambda: (F4.room(), F4.props()))
    bg, mid = bg.copy(), mid.copy()
    hero = Plane(); hero.ink_k = 1.05
    hspec = dict(eyes="open", lid=.45, tilt=20, brows="angry", mouth="grit", marks=("sweat", "forehead"), look=(.5, -.2), mouth_lat=-36)
    if hface == "claw":
        hspec = dict(eyes="open", lid=.35, tilt=10, brows="up", mouth="flat", marks=("sweat",), look=(-.8, .55), mouth_lat=-36)
    gym_hero(hero, 796, 552, 145, dip=0, spec=hspec, curl=curl)
    bench = Plane(); bench_front(bench)
    near = Plane(); near.ink_k = 1.12
    gym_friend(near, "claw" if claw else "side", mouth, eyes=eyes, hand=hand)
    D.silhouette_rim(hero, (1, -.15), "#ffe2b0", width=10, k=.75)
    D.silhouette_rim(near, (1, -.35), "#ffd8a8", width=9, k=.5)
    x0, y0, x1, y1 = F4.WIN
    m = np.zeros((H, W), np.float32); m[y0:y1, x0:W] = 1
    m *= np.clip((D.lum(bg.straight()) - .55) * 3, 0, 1)
    occl = np.clip(hero.a + near.a + mid.a + bench.a, 0, 1)
    Lp = dict(sun=S24_SUN, glow=[(S24_SUN[0], S24_SUN[1], 110, (1, .96, .84), .9, 1.4), (S24_SUN[0], S24_SUN[1], 560, (1, .76, .52), .28)],
              rays=dict(mask=m, k=.6, length=.95, tint=(1, .82, .58)), haze=[(300, 1200, "#f0b890", .07)],
              motes=dict(box=(380, 200, 1080, 1250), n=70, seed=5), bloom=(.8, .4, (1, .84, .62)), vig=.2)
    layers = [(bg, dict(blur=1.6, haze=.18, haze_col="#e8b898", desat=.08)), (mid, dict(blur=1.0, haze=.12, haze_col="#e8b898", desat=.05))]
    if "hero" not in skip: layers.append((hero, {}))
    layers.append((bench, {}))
    if "friend" not in skip: layers.append((near, {}))
    planes = dict(hero=hero, bench=bench, friend=near)
    return layers, Lp, occl, planes

def bake(builder, jobs, front=None):
    """render each job once; cut named sprites from it. jobs: [(kwargs, {name: 'full' | (plane, box or None)})].
    front: {plane: [planes kept in the plate that cover it]} (their alpha is cut out of the sprite, the plate shows them).
    The grade is measured on the first job (a whole picture) and fixed for the rest, so nothing flickers."""
    out = {}; prm = None; front = front or {}
    for kw, ex in jobs:
        layers, Lp, occl, planes = builder(**kw)
        img, prm2 = C.finish(layers, Lp, prm, occl=occl)
        if prm is None: prm = prm2
        for name, spec in ex.items():
            if spec == "full": out[name] = C.rgba8(img); continue
            tag, box = spec
            a = planes[tag].a.copy()
            for t2 in front.get(tag, ()): a *= 1 - planes[t2].a
            if box is not None:
                bm = np.zeros_like(a); x0, y0, x1, y1 = box; bm[y0:y1, x0:x1] = 1
                a *= cv2.GaussianBlur(bm, (0, 0), 6)
            out[name] = C.sprite_of(img, a, pad=3)
    return out

def qgrid(v, n, lo=-1, hi=None):
    """nearest step k of v on a grid of 1/n (k from lo to hi), for blends that run past 0..1 (wind-ups, settles)"""
    hi = n + 1 if hi is None else hi
    return int(min(hi, max(lo, round(v * n))))

def chan(A, part, a_id, b_id):
    """a part's blend as a number from drawing a_id -> b_id (the state names), extrapolated, never clamped"""
    pre = (part + ".") if part else ""
    d0, d1, bl = A.get(pre + "drawing"), A.get(pre + "drawing_b"), float(A.get(pre + "blend", 0.0) or 0.0)
    v0 = 1.0 if d0 == b_id else 0.0; v1 = 1.0 if d1 == b_id else 0.0
    return v0 + (v1 - v0) * bl

S24_N = 8
def _s24_states():
    def make():
        jobs = []
        # friend: eyes forward -> to the hero (hand down); then the hand lifting (eyes on the hero); then the claw
        fr = [("fe%d" % k, dict(eyes=k / 4, hand=0.0)) for k in range(0, 5)]
        fr += [("fh%d" % k, dict(eyes=1.0, hand=k / S24_N)) for k in range(-1, S24_N + 2)]
        fr += [("fclaw", dict(eyes=1.0, claw=True))]
        hr = [("hc%d" % k, k / S24_N) for k in range(-1, S24_N + 2)]
        for i in range(max(len(fr), len(hr))):
            kw = dict(fr[min(i, len(fr) - 1)][1]); ex = {}
            if i < len(fr): ex[fr[i][0]] = ("friend", None)
            kw["curl"] = hr[min(i, len(hr) - 1)][1]
            if i < len(hr): ex[hr[i][0]] = ("hero", None)
            if i == 0: ex["full0"] = "full"
            jobs.append((kw, ex))
        for mo in ("talk", "o", "open"):
            jobs.append((dict(eyes=1.0, hand=0.0, mouth=mo), {"m_" + mo: ("friend", S24_FACE)}))
        jobs.append((dict(eyes=1.0, claw=True, hface="claw"), {"hface_claw": ("hero", S24_HHEAD)}))
        jobs.append((dict(skip=("hero", "friend")), {"plate": "full"}))
        return bake(_s24_build, jobs, front={"hero": ["bench", "friend"]})
    return C.kept("s24", make, deps=(gym_hero, gym_friend, bench_front, _s24_build, _s24_states, bake), v=4)

def shot24(c, f, st):
    S = _s24_states(); A = st["actors"]
    fr = A.get("friend", {}); he = A.get("hero", {})
    with cam(c, st):
        C.put(c, S["plate"])
        hc = chan(he, "", "s24_hero_curl_far_down", "s24_hero_curl_far_up")
        hdy = float(he.get("dy", 0) or 0)
        C.put(c, S["hc%d" % qgrid(hc, S24_N)], dy=hdy)
        claw = fr.get("drawing") == "s24_friend_claw_pinch"
        if claw: C.put(c, S["hface_claw"], dy=hdy)
        fdy = float(fr.get("dy", 0) or 0)
        if claw:
            C.put(c, S["fclaw"], dy=fdy)
        else:
            e = chan(fr, "eyes", "s24_friend_eyes_fwd", "s24_friend_eyes_hero")
            h = chan(fr, "hand", "s24_friend_hand_down", "s24_friend_hand_lift")
            if abs(h) < 1e-3: C.put(c, S["fe%d" % qgrid(e, 4, 0, 4)], dy=fdy)
            else: C.put(c, S["fh%d" % qgrid(h, S24_N)], dy=fdy)
        mo = fr.get("mouth")
        if mo in ("talk", "o", "open"): C.put(c, S["m_" + mo], dy=fdy)
    C.put_pop(c, _speech(24), 1.0, 300, 300)

_SPEECH = {}
def _speech(sid):
    if sid not in _SPEECH:
        txt = {24: [("WHO ARE YOU", -20), ("TRYING TO IMPRESS?", 10)], 26: [("THAT NEVER", 0), ("WORKS.", 0)],
               28: [("BETTER THAN", 0), ("US NOW?", 0)]}[sid]
        at = {24: (350, 288), 26: (300, 262), 28: (820, 930)}[sid]   # 28: above the aunt, who says it
        _SPEECH[sid] = C.speech_sprite(txt, at[0], at[1], size=56)
    return _SPEECH[sid]



# ====================================================================== the stall at dusk (shots 25, 26)
def dusk_sky(p, sun, y1=1000, seed=21):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - sun[0]) ** 2 + ((yy - sun[1]) * 1.6) ** 2); t = np.clip(d / 1250, 0, 1)
    sky = D.ramp(t, [(0, "#fff0d6"), (.06, "#ffd6a0"), (.2, "#f6a086"), (.42, "#d0708a"), (.7, "#8e4a80"), (1, "#4a3060")])
    m = (yy < y1).astype(np.float32)
    p.rgb[:] = sky * m[..., None] + p.rgb * (1 - m[..., None]); p.a[:] = np.maximum(p.a, m)
    sk = Plane()
    K.cloud_sky(sk, sun, [(140, 60, 3, "#7a4a7e", "#e69aa0", "#583e6e"), (330, 52, 3, "#8e5486", "#f4ae9c", "#66447a"),
                          (520, 40, 3, "#a8608a", "#ffc2a0", "#7a4c80"), (680, 30, 2, "#bc7490", "#ffd4ae", "#946084")], seed=seed)
    p.rgb[:] = sk.rgb * m[..., None] + p.rgb * (1 - (sk.a * m)[..., None])

def street_far(p, ybase, seed=4, col="#8a5478", lit="#ffd890"):
    """a row of far shop-houses against the dusk (haze is added by the compose), lit windows, a lamp post"""
    r_ = np.random.default_rng(seed); x = -40
    while x < W + 40:
        w = r_.uniform(120, 220); hgt = r_.uniform(180, 380)
        top = ybase - hgt
        shp = poly([(x, ybase + 400), (x, top + 30), (x + w * .5, top - (40 if r_.random() < .4 else 0)), (x + w, top + 30), (x + w, ybase + 400)])
        cc = mix(col, "#2a1830", r_.uniform(0, .35))
        form(p, shp, cc, light=(.3, -.6, .6), shade=mix(cc, "#140a18", .5), core=-.4, grad=.4, ink=5, ink_col=mix(cc, "#000000", .55), R=40)
        for j in range(int(w // 46)):
            for k in range(int(hgt // 70)):
                if r_.random() < .45:
                    wx, wy = x + 18 + j * 46, top + 60 + k * 70
                    p.flat(poly([(wx, wy), (wx + 18, wy), (wx + 18, wy + 26), (wx, wy + 26)]), lit if r_.random() < .7 else mix(cc, "#000000", .3))
        x += w + r_.uniform(-10, 20)

def string_lights(p, pts, n=14, sag=50, col="#ffd890", seed=0):
    """a swag of bulbs between two points; returns the bulb positions (for glows)"""
    (x0, y0), (x1, y1) = pts; out = []
    wire = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, 30)]
    p.stroke(wire, 3, 3, "#1e1418", taper=(0, 0))
    r_ = np.random.default_rng(seed)
    for i in range(1, n):
        t = i / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        p.stroke([(x, y), (x, y + 10)], 3, 3, "#1e1418", taper=(0, 0))
        on = r_.random() > .08
        p.flat(ellipse(x, y + 18, 8, 10), col if on else "#a08060"); p.ink(ellipse(x, y + 18, 8, 10), 2, "#3a2a20")
        p.flat(ellipse(x - 2, y + 15, 3, 4), "#ffffff", alpha=.9 if on else .3)
        if on: out.append((x, y + 18))
    return out

def awning(p, y0, y1, x0=-20, x1=1100, stripes=("#c8484e", "#f2e2c8"), sw=90, valance=True, L=(.3, -.7, .5), rd=(0, -1, 0)):
    """the striped canvas awning seen from under its front edge: stripes, a scalloped valance with a hem, folds of the canvas"""
    shp = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); m = rast(shp).full()
    k = 0
    for x in np.arange(x0, x1, sw):
        col = stripes[k % 2]; k += 1
        form(p, poly([(x, y0), (x + sw, y0), (x + sw + 6, y1), (x + 6, y1)]), col, light=L, shade=mix(col, "#2a1420", .5), core=-.3, grad=.7, ink=0, R=60, clip=m)
    p.multiply(poly([(x0, y0), (x1, y0), (x1, y0 + (y1 - y0) * .5), (x0, y0 + (y1 - y0) * .5)]), (.55, .45, .55), alpha=.6, blur=30)
    if valance:
        sc = []
        n = int((x1 - x0) / 60)
        for i in range(n + 1):
            x = x0 + i * 60; sc += [(x, y1), (x + 30, y1 + 46)]
        val = poly([(x0, y1 - 4)] + sc + [(x1, y1 - 4)])
        for i in range(n):
            col = stripes[(i // 1) % 2 if sw <= 60 else int((x0 + i * 60 - x0) // sw) % 2]
        form(p, val, mix(stripes[0], "#000000", .05), light=L, shade=mix(stripes[0], "#2a1420", .5), core=-.2, ink=8, R=20)
        vm = rast(val).full()
        for x in np.arange(x0, x1, sw * 2):
            p.flat(poly([(x + sw, y1 - 4), (x + sw * 2, y1 - 4), (x + sw * 2, y1 + 60), (x + sw, y1 + 60)]), stripes[1], clip=vm)
        p.stroke([(x0, y1 + 6), (x1, y1 + 6)], 5, 5, "#3a1a20", alpha=.6, clip=vm, taper=(0, 0))
        p.ink(val, 8)
    p.stroke([(x0, y1 - 2), (x1, y1 - 2)], 10, 10, INK, taper=(0, 0))

def counter(p, x0, y0, x1, y1, L, rd, top_h=40):
    """the stall counter: a wooden top with a lit lip, the planked front (darker, its own grain), a cloth hanging over the front"""
    form(p, poly([(x0, y0 + top_h), (x1, y0 + top_h), (x1, y1), (x0, y1)]), "#6a4228", light=L, shade="#2a160e", core=-.5, grad=.6, ink=10, R=80)
    fm = rast(poly([(x0, y0 + top_h), (x1, y0 + top_h), (x1, y1), (x0, y1)])).full()
    for x in np.arange(x0 + 70, x1, 90):
        p.stroke([(x, y0 + top_h), (x + 2, y1)], 4, 4, "#1e0e08", alpha=.75, clip=fm, taper=(0, 0))
        p.stroke([(x + 5, y0 + top_h), (x + 7, y1)], 2, 2, "#a8784e", alpha=.35, clip=fm, taper=(0, 0))
    r_ = np.random.default_rng(8)
    for _ in range(40):
        x = r_.uniform(x0, x1); y = r_.uniform(y0 + top_h, y1); ln = r_.uniform(40, 140)
        p.stroke([(x, y), (x + r_.normal(0, 3), y + ln)], 2, 1, "#24120a", alpha=.35, clip=fm, taper=(.3, .3))
    form(p, poly([(x0 - 14, y0), (x1 + 14, y0), (x1 + 14, y0 + top_h), (x0 - 14, y0 + top_h)]), "#9a6a44", light=L, shade="#4a2a18", core=-.2,
         rim=K.RIM, rim_dir=rd, rim_px=5, spec=(.2, 12), ink=9, R=12)
    p.stroke([(x0 - 10, y0 + 4), (x1 + 10, y0 + 4)], 4, 4, "#ffd8a8", alpha=.6, taper=(.05, .05))

def counter_banner(p, x0, x1, y0, y1, text, L, col="#e8d8b0", ink_col="#3e6e5c", seed=0):
    """a cloth banner tied across the counter front: sagging top, scalloped bottom, painted name, folds"""
    n = 9; top = [(x0 + (x1 - x0) * t, y0 + 14 * math.sin(math.pi * t)) for t in np.linspace(0, 1, n)]
    bot = []
    for i in range(12, -1, -1):
        t = i / 12; x = x0 + (x1 - x0) * t; bot += [(x, y1 + 10 * math.sin(math.pi * t)), (x - (x1 - x0) / 24, y1 + 26 + 10 * math.sin(math.pi * t))]
    shp = poly(top + bot[:-1])
    m = form(p, shp, col, light=L, shade="#8a7a5a", core=-.1, grad=.6, ink=8, R=30).full()
    for t in (.18, .42, .66, .86):
        x = x0 + (x1 - x0) * t; p.stroke([(x, y0 + 10), (x + 8, y1 + 10)], 26, 10, "#6a5a3a", alpha=.25, clip=m, taper=(.4, .4), blur=8)
    p.stroke([(x0 + 10, y0 + 30), (x1 - 10, y0 + 30)], 5, 5, ink_col, alpha=.8, clip=m, taper=(0, 0))
    C.letters(p, text, 72, (x0 + x1) / 2, (y0 + y1) / 2 + 12, ink_col, "#f8f0dc", edge=2, sx=1.0, clip=m, seed=seed)
    for x in (x0 + 6, x1 - 6):   # rope ties
        p.stroke([(x, y0 - 4), (x + 4, y0 + 30), (x - 6, y0 + 60)], 6, 4, "#c8a870")

def chalkboard(p, x0, y0, x1, y1, lines, L):
    """an A-frame chalkboard leaning on the counter: wooden frame, slate, chalk words with a smudge, a chalk doodle"""
    form(p, poly([(x0, y0), (x1, y0 + 10), (x1 + 6, y1), (x0 - 6, y1)]), "#8a5a32", light=L, shade="#3a2010", core=.1, ink=9, R=14)
    sl = poly([(x0 + 22, y0 + 24), (x1 - 22, y0 + 32), (x1 - 18, y1 - 30), (x0 + 18, y1 - 30)])
    m = form(p, sl, "#2a3230", light=L, shade="#121816", core=-.3, grad=.5, ink=5, R=20).full()
    p.add(ellipse((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) * .4, (y1 - y0) * .3), "#e8e8e0", alpha=.06, blur=30, clip=m)
    for i, t in enumerate(lines):
        C.letters(p, t, 46 if i else 40, (x0 + x1) / 2, y0 + 90 + i * 90, "#ecece2", sx=.95, clip=m, seed=20 + i)
    cx_, cy_ = (x0 + x1) / 2, y1 - 110
    p.stroke([(cx_ - 50, cy_), (cx_ - 20, cy_ - 30), (cx_ + 30, cy_ - 24), (cx_ + 52, cy_ + 6), (cx_ + 10, cy_ + 26), (cx_ - 40, cy_ + 18), (cx_ - 50, cy_)],
             5, 5, "#f0c870", alpha=.85, clip=m, taper=(0, 0))
    p.stroke([(cx_ + 20, cy_ - 28), (cx_ + 30, cy_ - 50)], 4, 4, "#8ac870", alpha=.85, clip=m)

def jar(p, x, y, s, L, rd, col="#d88a2a", lid="#c8b09a"):
    body = spline([(x - 30 * s, y - 70 * s), (x + 30 * s, y - 70 * s), (x + 34 * s, y - 20 * s), (x + 32 * s, y), (x - 32 * s, y), (x - 34 * s, y - 20 * s)], t=.5)
    form(p, body, col, light=L, shade=mix(col, "#3a1a10", .55), core=.0, grad=.7, rim=K.RIM, rim_dir=rd, rim_px=4, spec=(.6, 30), ink=6, R=20 * s)
    form(p, poly([(x - 31 * s, y - 70 * s), (x + 31 * s, y - 70 * s), (x + 29 * s, y - 86 * s), (x - 29 * s, y - 86 * s)]), lid, light=L, shade=mix(lid, "#2a1a14", .5),
         core=.1, ink=5, R=6)
    form(p, poly([(x - 20 * s, y - 52 * s), (x + 20 * s, y - 52 * s), (x + 20 * s, y - 24 * s), (x - 20 * s, y - 24 * s)]), "#f2e6cc", light=L, shade="#a89a80", core=.1, ink=3, R=4)
    p.stroke([(x - 12 * s, y - 38 * s), (x + 12 * s, y - 38 * s)], 3, 3, "#8a5a3a", alpha=.7)
    p.stroke([(x + 16 * s, y - 64 * s), (x + 20 * s, y - 16 * s)], 5 * s, 2, "#fff6e0", alpha=.7, taper=(.3, .3))
    p.multiply(ellipse(x, y + 2, 36 * s, 6 * s), (.4, .3, .3), alpha=.7, blur=4)

def fruit_crate(p, x, y, w, L, rd, fruit="#f08a2a", seed=0):
    """a wooden crate heaped with oranges (top at y); returns nothing"""
    form(p, poly([(x, y + 30), (x + w, y + 30), (x + w - 8, y + 110), (x + 8, y + 110)]), "#a87a4a", light=L, shade="#5a3a20", core=-.2, grad=.6, rim=K.RIM, rim_dir=rd,
         rim_px=4, ink=7, R=20)
    for k in (55, 85):
        p.stroke([(x + 6, y + k), (x + w - 6, y + k)], 4, 4, "#4a2a14", alpha=.7, taper=(0, 0))
    r_ = np.random.default_rng(seed)
    for row, (yy, n) in enumerate([(y + 30, 6), (y + 6, 5), (y - 16, 3)]):
        for i in range(n):
            fx = x + w * (.5 + (i - (n - 1) / 2) * .17) + r_.normal(0, 3); rr = w * .09
            form(p, ellipse(fx, yy, rr, rr * .95), fruit, light=L, shade=mix(fruit, "#5a1a10", .55), core=.05, grad=.7, rim=K.RIM, rim_dir=rd, rim_px=3, spec=(.4, 20), ink=5, R=rr)
            p.flat(ellipse(fx - rr * .1, yy - rr * .85, rr * .18, rr * .1), "#4a6a2a")

def biz_hero(p, hx, hy, r, yaw, pitch, pose="hips", mouth="smile", brows="up", look=(0, 0), L=(.45, -.5, .5), rd=(1, -.3, 0), rimc="#ffd8b0",
             reach_to=None, lid=.12, tilt=0, hips_t=0.0):
    """the hero in the business costume: white shirt, blue tie, rolled cuffs; pose hips (hands on hips, elbows out) or reach (one arm up)"""
    bm, tor = C.torso(p, hx, hy, r, C.SHIRT, C.SHIRT_SH, L, rd, ink=12, bottom=4.4, w=1.0, rim_px=12, R=200, yaw_off=math.sin(math.radians(yaw)) * .3)
    K.mottle(p, bm, (hx - 2 * r, hy, hx + 2 * r, hy + 5 * r), "#b8b4c8", n=8, r=(30, 80), a=.2, seed=3)
    # collar + placket + buttons, the tie, a breast pocket with a pen
    cx = hx + math.sin(math.radians(yaw)) * r * .35
    for sg in (-1, 1):
        col = poly([(cx, hy + r * 1.02), (cx + sg * r * .5, hy + r * .78), (cx + sg * r * .62, hy + r * 1.0), (cx + sg * r * .16, hy + r * 1.25)])
        form(p, col, "#fbf8f2", light=L, shade="#a8a4b4", core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=7, R=10)
    tie = poly([(cx - r * .1, hy + r * 1.08), (cx + r * .1, hy + r * 1.08), (cx + r * .13, hy + r * 2.7), (cx, hy + r * 2.92), (cx - r * .13, hy + r * 2.7)])
    form(p, tie, C.TIE, light=L, shade="#14223a", core=.05, grad=.7, rim=rimc, rim_dir=rd, rim_px=4, spec=(.2, 20), ink=8, R=12)
    form(p, poly([(cx - r * .12, hy + r * 1.0), (cx + r * .12, hy + r * 1.0), (cx + r * .1, hy + r * 1.2), (cx - r * .1, hy + r * 1.2)]), C.TIE, light=L, shade="#14223a", core=.1, ink=6, R=6)
    for k in range(4): p.stroke([(cx - r * .08, hy + r * (1.4 + k * .35)), (cx + r * .08, hy + r * (1.55 + k * .35))], 3, 3, "#3a5a8e", alpha=.6)
    for k in range(3):
        bx_, by_ = cx + r * .2, hy + r * (2.2 + k * .55); form(p, ellipse(bx_, by_, 6, 6), "#e8e4dc", light=L, shade="#8a8694", core=.1, ink=2.5, R=3)
    pk = poly([(cx + r * .45, hy + r * 1.55), (cx + r * .95, hy + r * 1.5), (cx + r * .95, hy + r * 1.95), (cx + r * .48, hy + r * 1.98)])
    p.ink(pk, 3, "#8a86a0")
    p.stroke([(cx + r * .62, hy + r * 1.35), (cx + r * .62, hy + r * 1.62)], 8, 8, "#2a2a3a"); p.flat(ellipse(cx + r * .62, hy + r * 1.33, 5, 5), "#c8a040")
    K.folds(p, bm, [[(hx - r * .9, hy + r * 1.7), (hx - r * .4, hy + r * 2.2)], [(hx + r * .9, hy + r * 1.8), (hx + r * .45, hy + r * 2.3)],
                    [(hx - r * .6, hy + r * 3.2), (hx - r * .1, hy + r * 3.5)], [(hx + r * .7, hy + r * 3.1), (hx + r * .25, hy + r * 3.5)]],
            w=34, dark="#3a3450", lit="#ffffff", a=.45, blur=8, light2=(1, -.3))
    # arms
    shl, shr = (hx - r * 1.12, hy + r * 1.3), (hx + r * 1.12, hy + r * 1.3)
    for side, sh in (("L", shl), ("R", shr)):
        sg = -1 if side == "L" else 1
        if side == "L" and reach_to is not None and hips_t < .999:
            hip = (hx - r * 1.05, hy + r * 2.95); t = hips_t
            hp = (reach_to[0] + (hip[0] - reach_to[0]) * t - math.sin(math.pi * min(1, max(0, t))) * r * .35,
                  reach_to[1] + (hip[1] - reach_to[1]) * t)
            K.arm(p, sh, hp, C.SHIRT, L, r * .28, rim_dir=rd, ink=11, w=r * .4, bend=.12 + .43 * t, roll=.48)
        else:   # fist on the hip, elbow out
            hip = (hx + sg * r * 1.05, hy + r * 2.95)
            K.arm(p, sh, hip, C.SHIRT, L, r * .28, rim_dir=rd, ink=11, w=r * .4, bend=sg * -.55, roll=.5)
    spec = dict(eyes="closed" if lid >= 1 else "open", lid=lid, tilt=tilt, brows=brows, mouth=mouth, look=look, mouth_lat=-34, marks=())
    C.hero_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=12, rim=rimc)


# ====================================================================== SHOT 26: over the uncle's shoulder: eye stalks, the claw flips the sign
S26_SUN = (930, 860)
S26_SIGN = dict(cx=600, top=420, w=430, h=170)

def uncle_back(p, grow=0.0, claw=False, talk=False, L=(.45, -.55, .45), rd=(1, -.25, 0), rimc="#ffcfa0"):
    """the uncle near left from behind three-quarter (looking right at the hero), olive coat, flat cap.
    grow: the eye stalks (0..1); claw: his right arm raised, the rust claw at the sign"""
    hx, hy, r = 246, 772, 186
    yaw, pitch = 90, 2
    # coat: back three-quarter, the near shoulder high and big, a back seam, the turned-up collar
    tor = spline([(hx - r * .2, hy + r * .7), (hx + r * .55, hy + r * .78), (hx + r * 1.2, hy + r * 1.05), (hx + r * 1.5, hy + r * 1.55),
                  (hx + r * 1.62, hy + r * 3.2), (hx + r * 1.5, hy + r * 6.2), (hx - r * 1.8, hy + r * 6.2), (hx - r * 1.75, hy + r * 1.6),
                  (hx - r * 1.2, hy + r * .95)], t=.8)
    bm = form(p, tor, C.COAT, light=L, shade=C.COAT_SH, core=.05, grad=.8, bounce="#7a6a5a", rim=rimc, rim_dir=rd, rim_px=14, ink=15,
              ao=.6, ao_r=26, R=280).full()
    K.mottle(p, bm, (0, hy, 760, 1920), "#3a3418", n=14, r=(40, 110), a=.25, seed=12)
    r_ = np.random.default_rng(5)                       # tweed: short cross strokes
    for _ in range(700):
        x, y = r_.uniform(-20, 560), r_.uniform(hy + r * .8, 1920); a = r_.choice([35, -35]); l = r_.uniform(6, 12)
        p.stroke([(x, y), (x + l * math.cos(math.radians(a)), y + l * math.sin(math.radians(a)))], 2, 2, r_.choice(["#4a4428", "#a89a6a"]), alpha=.35, clip=bm, taper=(0, 0))
    p.stroke([(hx - r * .3, hy + r * 1.1), (hx - r * .45, hy + r * 3.5), (hx - r * .55, hy + r * 6.2)], 5, 5, "#2a2614", alpha=.7, clip=bm, taper=(0, 0))   # back seam
    p.stroke([(hx + r * .8, hy + r * .95), (hx + r * 1.25, hy + r * 1.25), (hx + r * 1.5, hy + r * 1.8)], 4, 4, "#2a2614", alpha=.6, clip=bm, taper=(0, 0))  # shoulder seam
    K.folds(p, bm, [[(hx + r * 1.0, hy + r * 2.0), (hx + r * .6, hy + r * 2.8)], [(hx - r * 1.2, hy + r * 2.2), (hx - r * .8, hy + r * 3.0)],
                    [(hx + r * .3, hy + r * 3.8), (hx + r * .9, hy + r * 4.4)], [(hx - r * .9, hy + r * 4.4), (hx - r * .4, hy + r * 5.0)]],
            w=44, dark="#14120a", lit="#e8d8a0", a=.55, blur=10, light2=(1, -.3))
    collar = spline([(hx - r * 1.05, hy + r * .62), (hx - r * .2, hy + r * .5), (hx + r * .62, hy + r * .62), (hx + r * .72, hy + r * 1.0),
                     (hx - r * .1, hy + r * 1.05), (hx - r * 1.1, hy + r * 1.0)], t=.7)
    form(p, collar, mix(C.COAT, "#000000", .15), light=L, shade=C.COAT_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=8, ink=12, R=30, ao=.6, ao_r=22)
    for k in range(9):   # corduroy ribs on the collar
        x = hx - r * .9 + k * r * .19
        p.stroke([(x, hy + r * .62), (x + 4, hy + r * .98)], 3, 3, "#2a2614", alpha=.5, taper=(.1, .1))
    spec = dict(eyes="open", lid=.55, tilt=0, brows="calm", mouth="flat", look=(.9, 0), mouth_lat=-32)
    pitch_m = pitch + (5 if talk else 0)
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=14, spec=spec, face=False)
    K.paint_hair(p, hx, hy, r, yaw, pitch, "#6a5a52", K.hair_region(26, -8, -52, 6), L, rim=rimc, rim_dir=rd, ink=10, vol=1.03, locks=4, seed=4)
    K.short_beard(p, hx, hy, r, yaw, pitch_m, C.MOUST, L, rim=rimc, rim_dir=rd, ink=11, top=-200, seed=4)
    K.draw_face(p, hx, hy, r, yaw, pitch, spec, 14)
    K.flat_cap(p, hx, hy, r, yaw, pitch, C.UNCLE_CAP, L, rim=rimc, rim_dir=rd, ink=14)
    C.stalks(p, hx, hy, r, yaw - 30, pitch, grow=grow, look=(.95, .1), lid=.55, L=L, rd=rd, ink=11, length=1.0, spread=34, base_lat=62, bulb=.25)
    if claw:   # NEW DRAWING: his right sleeve rises past his head; the rust claw pinches the sign's lower corner
        sh = (hx + r * 1.32, hy + r * 1.45); wrist = (hx + r * 1.42, hy - r * .05)
        C.sleeve(p, sh, wrist, C.COAT, C.COAT_SH, L, rd, w=r * .4, bend=.22, ink=14, cuff=False)
        C.rust_claw(p, wrist, (-.22, -.97, -.1), size=170, open_=6 if claw == "pinch" else 18, up=(-.97, .22, 0), L=L, rd=rd, ink=12, k=1.15)
    return (hx, hy, r)

def _s26_place():
    bg = Plane("#4a3060"); L = (.4, -.5, .6); rd = (1, -.2, 0)
    dusk_sky(bg, S26_SUN, y1=1100)
    street_far(bg, 1010, seed=4)
    mid = Plane()
    # the stall frame: two posts, the beam the sign hangs from, the awning above
    for x in (330, 1050):
        form(mid, poly([(x - 18, 260), (x + 18, 260), (x + 18, 1100), (x - 18, 1100)]), "#5a3a24", light=L, shade="#24140c", core=.1, rim=K.RIM, rim_dir=rd, rim_px=5, ink=8, R=10)
    awning(mid, -10, 230, x0=-20, x1=1100, sw=96)
    form(mid, poly([(-10, 268), (1100, 268), (1100, 296), (-10, 296)]), "#6a4428", light=L, shade="#2a160c", core=.1, rim=K.RIM, rim_dir=(0, -1, 0), rim_px=4, ink=8, R=8)
    bulbs = string_lights(mid, [(-20, 300), (560, 330)], n=8, sag=60, seed=1) + string_lights(mid, [(560, 330), (1100, 300)], n=8, sag=70, seed=2)
    return bg, mid, bulbs

def sign_side(spin):
    """spin 0..1 = 0..180 deg about the vertical axis, starting from side A -> (side index 0/1, turn deg for the drawing)"""
    t = spin * 180.0
    return (0, t) if t <= 90 else (1, t - 180)

S26_HOOK = (600, 290)
S26_FACE = (560, 640, 900, 900)       # the hero's face box
S26_MOUST = (360, 730, 480, 880)      # the uncle's moustache box

def _s26_build(grow=0.0, claw=False, talk=False, spin=0.0, face=0.0, skip=()):
    bg, mid, bulbs = _memo("stall26", _s26_place); bg, mid = bg.copy(), mid.copy()
    L = (.45, -.5, .5); rd = _rimdir(780, 760, S26_SUN)
    hero = Plane(); hero.ink_k = 1.0
    mouth = "smile" if face < .25 else ("flat" if face > .75 else "small")
    biz_hero(hero, 735, 762, 140, -22, -2, pose="hips", mouth="flat" if mouth == "small" else mouth, brows="up" if face < .75 else "sad",
             look=(-.5, 0) if face < .5 else (-.7, -.2), L=L, rd=rd, lid=.1 + .2 * min(1, face))
    front = Plane()
    counter(front, 400, 1150, 1100, 1960, L, (0, -1, 0))
    fruit_crate(front, 870, 1060, 210, L, rd, seed=3)
    for i, (x, cc) in enumerate([(560, "#d88a2a"), (628, "#b8402a"), (700, "#d8a82a")]):
        jar(front, x, 1152, .95, L, rd, col=cc)
    form(front, poly([(470, 1115), (540, 1115), (540, 1152), (470, 1152)]), "#4a6a7a", light=L, shade="#1a2a34", core=.1, spec=(.4, 10), ink=6, R=6)
    sg = Plane()
    side, turn = sign_side(spin)
    C.stall_sign(sg, S26_SIGN["cx"], S26_SIGN["top"], S26_SIGN["w"], S26_SIGN["h"], side=("OPEN", "CLOSED")[side], turn=turn,
                 hooks=[(S26_SIGN["cx"] - 155, 290), (S26_SIGN["cx"] + 155, 290)], L=(.4, -.5, .6), rd=_rimdir(600, 470, S26_SUN))
    near = Plane(); near.ink_k = 1.12
    uncle_back(near, grow=grow, claw=claw, talk=talk, rd=_rimdir(250, 700, S26_SUN))
    D.silhouette_rim(hero, (.9, .2), "#ffd8b0", width=10, k=.6)
    D.silhouette_rim(near, (1, -.1), "#ffcfa0", width=12, k=.6)
    sky_m = np.clip((D.lum(bg.straight()) - .5) * 2.5, 0, 1) * (np.arange(H)[:, None] < 1000)
    occl = np.clip(hero.a + near.a + mid.a + front.a + sg.a, 0, 1)
    Lp = dict(sun=S26_SUN, glow=[(S26_SUN[0], S26_SUN[1], 120, (1, .92, .8), .8, 1.4), (S26_SUN[0], S26_SUN[1], 600, (1, .66, .56), .3)] +
              [(x, y, 34, (1, .84, .5), .55, 2.0) for x, y in bulbs],
              rays=dict(mask=sky_m.astype(np.float32), k=.5, length=.8, tint=(1, .78, .62)), haze=[(600, 1100, "#e8a0a0", .08)],
              motes=dict(box=(500, 300, 1080, 1000), n=40, seed=7, col="#ffe0c0"), bloom=(.8, .4, (1, .8, .7)), vig=.22, sat=1.0)
    layers = [(bg, dict(blur=1.8, haze=.22, haze_col="#e0a0b0", desat=.05)), (mid, dict(blur=.6, haze=.06, haze_col="#e0a0b0"))]
    if "hero" not in skip: layers.append((hero, {}))
    layers.append((front, {}))
    if "sign" not in skip: layers.append((sg, {}))
    if "uncle" not in skip: layers.append((near, {}))
    return layers, Lp, occl, dict(hero=hero, front=front, sign=sg, uncle=near)

S26_N = 8; S26_SPIN = 12
def _s26_states():
    def make():
        un = [("ug%d" % k, dict(grow=max(0.0, k / S26_N))) for k in range(0, S26_N + 2)]
        un += [("uclaw", dict(grow=1.0, claw=True)), ("utalk", dict(grow=0.0, talk=True)), ("utalk_g", dict(grow=1.0, talk=True))]
        sgn = [("sp%d" % k, k / S26_SPIN) for k in range(-1, S26_SPIN + 2)]
        hf = [("hf0", 0.0), ("hf1", .5), ("hf2", 1.0)]
        jobs = []
        for i in range(max(len(un), len(sgn), len(hf))):
            kw = dict(un[min(i, len(un) - 1)][1]); ex = {}
            if i < len(un): ex[un[i][0]] = ("uncle", None if not un[i][0].startswith("utalk") else S26_MOUST)
            kw["spin"] = sgn[min(i, len(sgn) - 1)][1]
            if i < len(sgn): ex[sgn[i][0]] = ("sign", None)
            kw["face"] = hf[min(i, len(hf) - 1)][1]
            if i < len(hf): ex[hf[i][0]] = ("hero", None if i == 0 else S26_FACE)
            if i == 0: ex["full0"] = "full"
            jobs.append((kw, ex))
        jobs.append((dict(skip=("hero", "sign", "uncle")), {"plate": "full"}))
        return bake(_s26_build, jobs, front={"hero": ["front", "sign", "uncle"], "sign": ["uncle"]})
    return C.kept("s26", make, deps=(uncle_back, biz_hero, _s26_place, _s26_build, _s26_states, sign_side, bake, C.stall_sign, C.stalks,
                                     counter, jar, fruit_crate, awning, string_lights, street_far, dusk_sky), v=2)

def shot26(c, f, st):
    S = _s26_states(); A = st["actors"]
    un, he, sg = A.get("uncle", {}), A.get("hero", {}), A.get("sign", {})
    with cam(c, st):
        C.put(c, S["plate"])
        hdy = float(he.get("dy", 0) or 0)
        C.put(c, S["hf0"], dy=hdy)
        fb = chan(he, "face", "s26_hero_face_smile", "s26_hero_face_flat")
        if fb > .25: C.put(c, S["hf1" if fb < .75 else "hf2"], dy=hdy)
        sp = chan(sg, "", "s26_sign_open", "s26_sign_closed")
        C.put_rot(c, S["sp%d" % qgrid(sp, S26_SPIN)], float(sg.get("swing", 0) or 0), S26_HOOK[0], S26_HOOK[1])
        udy = float(un.get("dy", 0) or 0)
        g = chan(un, "stalks", "s26_uncle_stalks_none", "s26_uncle_stalks_up")
        if un.get("drawing") == "s26_uncle_claw_flip":
            C.put(c, S["uclaw"], dy=udy)
        else:
            C.put(c, S["ug%d" % qgrid(g, S26_N, 0, S26_N + 1)], dy=udy)
        if un.get("mouth") in ("talk", "o", "open"): C.put(c, S["utalk_g" if g > .5 else "utalk"], dy=udy)
    C.put_pop(c, _speech(26), 1.0, 300, 262)


# ====================================================================== SHOT 25: low, counter height: he flips the sign to OPEN, hands on hips
S25_SUN = (880, 760)
S25_SIGN = dict(cx=300, top=430, w=400, h=180)
S25_HOOK = (300, 268)

def _s25_place():
    bg = Plane("#4a3060"); L = (.4, -.5, .6); rd = (1, -.2, 0)
    dusk_sky(bg, S25_SUN, y1=1100, seed=33)
    street_far(bg, 1040, seed=9, col="#7e4c74")
    mid = Plane()
    for x in (40, 1010):
        form(mid, poly([(x - 20, 240), (x + 20, 240), (x + 20, 1100), (x - 20, 1100)]), "#5a3a24", light=L, shade="#24140c", core=.1, rim=K.RIM, rim_dir=rd, rim_px=5, ink=8, R=10)
    awning(mid, -10, 200, x0=-20, x1=1100, sw=110)
    form(mid, poly([(-10, 238), (1100, 238), (1100, 268), (-10, 268)]), "#6a4428", light=L, shade="#2a160c", core=.1, rim=K.RIM, rim_dir=(0, -1, 0), rim_px=4, ink=8, R=8)
    bulbs = string_lights(mid, [(-20, 272), (620, 312)], n=9, sag=70, seed=5) + string_lights(mid, [(620, 312), (1100, 280)], n=7, sag=50, seed=6)
    form(mid, poly([(560, 1000), (1100, 1000), (1100, 1022), (560, 1022)]), "#7a5232", light=L, shade="#2a160c", core=.1, ink=6, R=6)
    for i, x in enumerate(range(600, 1100, 70)):
        jar(mid, x, 1000, .8, L, rd, col=["#c87a2a", "#a8402a", "#d8a82a", "#6a8a3a"][i % 4])
    return bg, mid, bulbs

def _s25_build(hips=0.0, spin=0.0, blink=False, skip=()):
    bg, mid, bulbs = _memo("stall25", _s25_place); bg, mid = bg.copy(), mid.copy()
    L = (.45, -.5, .5); rd = _rimdir(640, 640, S25_SUN)
    hero = Plane(); hero.ink_k = 1.05
    proud = hips > .5
    biz_hero(hero, 640, 650, 188, -30 + 6 * min(1, max(0, hips)), -12, pose="hips", reach_to=(505, 596), hips_t=hips,
             mouth="smile" if proud else "open", brows="up", look=(-.3, -.1) if proud else (-.8, -.6), L=L, rd=rd,
             lid=1.0 if blink else (.15 if proud else .05), tilt=-6 if proud else 0)
    sg = Plane()
    side, turn = sign_side(spin)
    C.stall_sign(sg, S25_SIGN["cx"], S25_SIGN["top"], S25_SIGN["w"], S25_SIGN["h"], side=("CLOSED", "OPEN")[side], turn=turn,
                 hooks=[(S25_SIGN["cx"] - 150, 268), (S25_SIGN["cx"] + 150, 268)], L=(.4, -.5, .6), rd=_rimdir(300, 520, S25_SUN))
    front = Plane()
    counter(front, -20, 1060, 1100, 1960, L, (0, -1, 0))
    fruit_crate(front, 80, 960, 250, L, rd, seed=8)
    fruit_crate(front, 760, 975, 230, L, rd, fruit="#e8c43a", seed=9)
    for x, cc in [(420, "#c87a2a"), (500, "#a8402a")]:
        jar(front, x, 1062, 1.1, L, rd, col=cc)
    counter_banner(front, 90, 990, 1135, 1265, "FRESH FRUIT", L, seed=7)
    yy = np.arange(H, dtype=np.float32)
    shd = np.clip((yy - 1300) / 500, 0, 1)[:, None] * np.ones((1, W), np.float32) * .3
    front.rgb *= (1 - shd[..., None] * front.a[..., None] * .9)
    form(front, poly([(150, 900), (262, 892), (266, 952), (154, 960)]), "#f4ead2", light=L, shade="#a89a80", core=.1, ink=5, R=6)
    C.letters(front, "2 FOR 1", 26, 208, 926, "#8e2e2c", sx=.9, seed=4)
    chalkboard(front, 90, 1470, 470, 1900, ["TODAY:", "MANGOES", "50 / KG"], L)
    fruit_crate(front, 600, 1700, 330, L, rd, fruit="#e8902a", seed=12)
    D.silhouette_rim(hero, (.9, -.1), "#ffd8b0", width=12, k=.7)
    sky_m = np.clip((D.lum(bg.straight()) - .5) * 2.5, 0, 1) * (np.arange(H)[:, None] < 1040)
    occl = np.clip(hero.a + mid.a + front.a + sg.a, 0, 1)
    Lp = dict(sun=S25_SUN, glow=[(S25_SUN[0], S25_SUN[1], 130, (1, .92, .8), .9, 1.4), (S25_SUN[0], S25_SUN[1], 620, (1, .66, .56), .3)] +
              [(x, y, 34, (1, .84, .5), .55, 2.0) for x, y in bulbs],
              rays=dict(mask=sky_m.astype(np.float32), k=.55, length=.8, tint=(1, .78, .62)), haze=[(700, 1100, "#e8a0a0", .08)],
              motes=dict(box=(300, 300, 1080, 1000), n=40, seed=8, col="#ffe0c0"), bloom=(.8, .4, (1, .8, .7)), vig=.22, sat=1.0)
    layers = [(bg, dict(blur=1.8, haze=.22, haze_col="#e0a0b0", desat=.05)), (mid, dict(blur=.8, haze=.08, haze_col="#e0a0b0"))]
    if "hero" not in skip: layers.append((hero, {}))
    if "sign" not in skip: layers.append((sg, {}))
    layers.append((front, {}))
    return layers, Lp, occl, dict(hero=hero, sign=sg, front=front)

S25_N = 8; S25_SPIN = 12
S25_EYES = (470, 520, 860, 700)
def _s25_states():
    def make():
        hr = [("h%d" % k, dict(hips=k / S25_N)) for k in range(-1, S25_N + 2)]
        hr += [("blink0", dict(hips=0.0, blink=True)), ("blink1", dict(hips=1.0, blink=True))]
        sgn = [("sp%d" % k, k / S25_SPIN) for k in range(-1, S25_SPIN + 2)]
        jobs = []
        for i in range(max(len(hr), len(sgn))):
            kw = dict(hr[min(i, len(hr) - 1)][1]); ex = {}
            if i < len(hr): ex[hr[i][0]] = ("hero", S25_EYES if hr[i][0].startswith("blink") else None)
            kw["spin"] = sgn[min(i, len(sgn) - 1)][1]
            if i < len(sgn): ex[sgn[i][0]] = ("sign", None)
            if i == 0: ex["full0"] = "full"
            jobs.append((kw, ex))
        jobs.append((dict(skip=("hero", "sign")), {"plate": "full"}))
        return bake(_s25_build, jobs, front={"hero": ["front", "sign"], "sign": ["front"]})
    return C.kept("s25", make, deps=(chalkboard, counter_banner, biz_hero, _s25_place, _s25_build, _s25_states, sign_side, bake, C.stall_sign, counter,
                                     jar, fruit_crate, awning, string_lights, street_far, dusk_sky), v=2)

def shot25(c, f, st):
    S = _s25_states(); A = st["actors"]; he, sg = A.get("hero", {}), A.get("sign", {})
    with cam(c, st):
        C.put(c, S["plate"])
        hb = chan(he, "", "s25_hero_reach_sign", "s25_hero_hands_hips"); hdy = float(he.get("dy", 0) or 0)
        C.put(c, S["h%d" % qgrid(hb, S25_N)], dy=hdy)
        if he.get("blink"): C.put(c, S["blink1" if hb > .5 else "blink0"], dy=hdy)
        sp = chan(sg, "", "s25_sign_closed", "s25_sign_open")
        C.put_rot(c, S["sp%d" % qgrid(sp, S25_SPIN)], float(sg.get("swing", 0) or 0), S25_HOOK[0], S25_HOOK[1])


# ====================================================================== SHOT 21: top-down on the ring of four crabs (matched to the table in 22)
RING_C = (540, 800); RING_R = 320            # the match: ring centre and radius in px (the table in 22 uses the same)
RING_ORDER = [(180, "hero", 1), (270, "brown", 21), (0, "puller", 23), (90, "olive", 8)]   # clock angle (deg, 0 = 12 o'clock, cw) -> look

def _s21_cam():
    import shots_B as SB
    return K.Cam((0.0, 34.8, 0.0), (0.0, SB.WY, 0.001), up=(0, 0, 1), f=1000, cx=RING_C[0], cy=RING_C[1])

def _s21_build(skip=()):
    import shots_B as SB
    cam = _s21_cam()
    S = _memo("s21set", lambda: SB.bucket_set(cam, (900, -500), "rose", caustic=.35, bail=False, gulls=False, low_dark=.5, refl_k=.6,
                                               light_dir=(.35, .8, .6)))
    ring = Plane(); ring.ink_k = 1.0
    crabs = []
    pos = {}
    for ang, look, seed in RING_ORDER:
        a = math.radians(ang)
        pos[look] = (RING_C[0] + RING_R * math.sin(a), RING_C[1] - RING_R * math.cos(a))
    for i, (ang, look, seed) in enumerate(RING_ORDER):
        a = math.radians(ang)
        sx, sy = pos[look]
        x, z = SB.water_at_px(cam, sx, sy)
        # face along the ring, clockwise on screen: the next point a little further round
        a2 = a + math.radians(30)
        fx, fz = SB.water_at_px(cam, RING_C[0] + RING_R * math.sin(a2), RING_C[1] - RING_R * math.cos(a2))
        # eyes to the centre: the centre is on the crab's right (clockwise travel, centre inside)
        cxw, czw = SB.water_at_px(cam, *RING_C)
        c = SB.water_crab(x, z, 3.9, look, K.v3(fx, 0, fz), seed, sink=-.05,
                          eyes=dict(look=(0, 0), lid=.55 if look != "hero" else .3, tilt=0, size=1.25, stalk=(.55, .15)),
                          claws={"R": dict(hand=(.2, .1, 1.55), dir=(-.55, .05, 1), open=6, k=1.2),
                                 "L": dict(hand=(-.62, .0, 1.0), dir=(.55, .05, .8), open=14)})
        crabs.append(c)
    for c in sorted(crabs, key=lambda c: -cam.depth(c.O)):
        c.paint(ring, cam, S["Lw"], sun=S["sun_w"], ink=10, detail=1.0, shadow_plane=False)
    D.silhouette_rim(ring, (360, -1300), PAL_RIM, width=6, k=.55)
    # contact shadows on the water, turning with the ring
    sh = Plane()
    a = cv2.GaussianBlur(ring.a, (0, 0), 14)
    M = np.float32([[1, 0, -18], [0, 1, 26]]); a = cv2.warpAffine(a, M, (W, H))
    sh.rgb[:] = np.array(D.C("#1a1426"), np.float32)[None, None] * (a * .55)[..., None]; sh.a[:] = a * .55
    occl = np.clip(ring.a, 0, 1)
    sky_m = S["light_mask_fn"](occl)
    Lp = dict(sun=tuple(S["sun_s"]), glow=[(1000, 120, 520, (1, .8, .62), .22)], rays=dict(mask=sky_m, k=.4, length=.6, tint=(1, .8, .62)),
              motes=dict(box=(80, 200, 1000, 1300), n=40, seed=21, col="#ffe6c8"), bloom=(.82, .35, (1, .82, .66)), vig=.28)
    layers = list(S["bg"])
    if "ring" not in skip: layers += [(sh, {}), (ring, {})]
    return layers, Lp, occl, dict(ring=ring, shadow=sh)

PAL_RIM = "#ffcf9a"

def _s21_states():
    def make():
        out = {}
        layers, Lp, oc, pl = _s21_build()
        img, prm = C.finish(layers, Lp, occl=oc); out["full"] = C.rgba8(img)
        a = np.clip(pl["ring"].a + pl["shadow"].a, 0, 1)
        out["ring"] = C.sprite_of(img, a, pad=4)
        ly, Lp2, oc2, _ = _s21_build(skip=("ring",)); im2, _ = C.finish(ly, Lp2, prm, occl=oc2)
        out["plate"] = C.rgba8(im2)
        return out
    return C.kept("s21", make, deps=(_s21_cam, _s21_build, _s21_states), v=1)

def shot21(c, f, st):
    S = _s21_states(); A = st["actors"].get("ring4", {})
    with cam(c, st):
        C.put(c, S["plate"])
        tw = float(A.get("twitch", 0) or 0) if isinstance(A.get("twitch", 0), (int, float)) else 0.0
        C.put_rot(c, S["ring"], float(A.get("rot_add", 0) or 0), RING_C[0], RING_C[1], dy=tw * .6)
    _xfade(c, f, st, "xfade_next", 22, 2030)

_XF = {}
def _xfade(c, f, st, key, sid, frame):
    """the match dissolve: the other shot's picture at `frame`, at the overlay's mix"""
    ovs = st.get("overlays") or {}
    o = ovs.get(key) if isinstance(ovs, dict) else next((x for x in ovs if x.get("id") == key), None)
    if not o or not o.get("on") or float(o.get("mix", 0) or 0) <= 0: return
    if (sid, frame) not in _XF:
        import timeline as TLM
        st2 = dict(TLM.Timeline().state(frame)); st2["overlays"] = {}     # no dissolve inside the dissolve (they called each other forever)
        sf = skia.Surface(W, H); c2 = sf.getCanvas(); c2.clear(skia.ColorBLACK)
        SHOTS[sid](c2, frame, st2)
        _XF[(sid, frame)] = (sf.makeImageSnapshot(), (0, 0))
    C.put(c, _XF[(sid, frame)], alpha=float(o["mix"]))


# ====================================================================== SHOT 22: top-down on the dinner table (the ring's match), crane to high 3/4
def blob3d(cam, Cw, ax, n=14):
    """the screen outline (convex hull) of a world ellipsoid: centre Cw, three axis vectors ax -> poly"""
    Cw = np.asarray(Cw, float); A = [np.asarray(a, float) for a in ax]; pts = []
    for i in range(n):
        th = math.pi * (i + .5) / n
        for j in range(2 * n):
            ph = 2 * math.pi * j / (2 * n)
            P = Cw + A[0] * math.sin(th) * math.cos(ph) + A[1] * math.sin(th) * math.sin(ph) + A[2] * math.cos(th)
            pts.append(cam.pt(P))
    h = cv2.convexHull(np.float32(pts)).reshape(-1, 2)
    return spline([tuple(map(float, q)) for q in h[::max(1, len(h) // 28)]], t=.5)

def disc3d(cam, Cw, rad, n=72, y_axis=(0, 1, 0)):
    Cw = np.asarray(Cw, float)
    return poly([cam.pt(Cw + rad * np.array([math.cos(2 * math.pi * i / n), 0, math.sin(2 * math.pi * i / n)])) for i in range(n)])

def ring_line(cam, Cw, rad, n=72):
    Cw = np.asarray(Cw, float)
    return [cam.pt(Cw + rad * np.array([math.cos(2 * math.pi * i / n), 0, math.sin(2 * math.pi * i / n)])) for i in range(n + 1)]

S22_SEATS = [("hero", 90), ("aunt", 180), ("friend", 270), ("uncle", 0)]   # world angle (deg) of each seat: +z = 6 o'clock (near), x+ = 3 o'clock
S22_CLOTH = dict(hero=(C.TEE, C.TEE_SH), friend=(C.HOOD, C.HOOD_SH), uncle=(C.COAT, C.COAT_SH), aunt=(C.TOP_M, C.TOP_M_SH))
S22_HR, S22_HRAD, S22_HY = .29, .98, 1.32
TABLE_Y, TABLE_R = .75, .8

def _s22_cam(crane):
    t = crane; th = math.radians(56 * t)
    tgt = np.array([0, TABLE_Y + .1 * t, -.55 * t]); d = 3.47 - .1 * t
    eye = tgt + d * np.array([0, math.cos(th), math.sin(th)])
    up = (0, math.sin(th), -math.cos(th))
    return K.Cam(tuple(eye), tuple(tgt), up=up, f=1000, cx=540, cy=800 - 190 * t)

def _seat(ang):
    a = math.radians(ang); return np.array([math.cos(a), 0, math.sin(a)])

def _s22_build(crane=0.0, turn=None, skip=()):
    """turn: {name: 0..1} the doubters' heads turning from the plate to the hero"""
    turn = turn or {}
    cam = _s22_cam(crane)
    Lw = (0, 1, 0)                      # the lamp above the table
    lamp = np.array([0, 2.55, 0])
    bg = Plane("#2a1c16")
    # the back wall (seen once the camera tips): wallpaper stripes, a dado rail, a framed picture, a sideboard
    ZW = -2.6
    def wpt(x, y): return cam.pt((x, y, ZW))
    if crane > .05:
        wall = poly([wpt(-6, 0), wpt(6, 0), wpt(6, 5), wpt(-6, 5)])
        wm = form(bg, wall, "#34463c", light=(0, 0, 1), shade="#18221c", core=-.6, grad=.5, ink=0, R=200).full()
        for x in np.arange(-6, 6, .22):
            bg.stroke([wpt(x, 0), wpt(x, 5)], 6, 6, "#2a3830", alpha=.7, clip=wm, taper=(0, 0))
        form(bg, poly([wpt(-6, .9), wpt(6, .9), wpt(6, 1.0), wpt(-6, 1.0)]), "#4a3424", light=(0, -1, 1), shade="#1a100a", core=.2, ink=4, R=4)
        form(bg, poly([wpt(-1.6, 1.7), wpt(-.6, 1.7), wpt(-.6, 2.5), wpt(-1.6, 2.5)]), "#8a6a3a", light=(0, -1, 1), shade="#3a2a14", core=.1, ink=6, R=8)
        form(bg, poly([wpt(-1.5, 1.8), wpt(-.7, 1.8), wpt(-.7, 2.4), wpt(-1.5, 2.4)]), "#6a8a9a", light=(0, -1, 1), shade="#2a3a44", core=-.3, ink=3, R=8)   # a framed photo
        form(bg, poly([wpt(.4, 0), wpt(1.9, 0), wpt(1.9, .85), wpt(.4, .85)]), "#4a2e1c", light=(0, -1, 1), shade="#1a0e08", core=.1, ink=7, R=10)          # sideboard
        for k_ in range(3): bg.stroke([wpt(.45 + k_ * .5, .45), wpt(.85 + k_ * .5, .45)], 3, 3, "#c8a060", alpha=.7)
    for x in np.arange(-6, 6.01, .42):
        pts = [cam.pt((x, 0, z)) for z in np.linspace(ZW, min(6, cam.e[2] - .6), 30)]
        bg.stroke(pts, 4, 4, "#120a08", alpha=.75, taper=(0, 0))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    lc = cam.pt((0, 0, 0)); rr = cam.rad((0, 0, 0), 2.4)
    pool = np.exp(-(((xx - lc[0]) ** 2 + ((yy - lc[1]) * (1.0 + .6 * crane)) ** 2) / (rr * rr)))
    bg.rgb = np.clip(bg.rgb + (np.array(D.C("#5a3a26"), np.float32) * pool[..., None] * .45) * bg.a[..., None], 0, 1)
    form(bg, disc3d(cam, (0, .01, 0), 2.05), "#4a2a30", light=(0, -.2, 1), shade="#1a0c12", core=-.6, grad=.4, ink=6, R=80)
    for rad_, col in ((1.9, "#a8844a"), (1.75, "#2a141c"), (1.55, "#a8844a")):
        bg.stroke(ring_line(cam, (0, .012, 0), rad_), 6, 6, col, alpha=.6, taper=(0, 0))
    bg.multiply(disc3d(cam, (0, .01, 0), 1.2), (.6, .5, .55), alpha=.6, blur=40)
    L = (0, -.25, 1) if crane < .5 else cam.light((0, 1, .3))
    planes = {}
    # chairs + bodies (one Plane per person, back to front)
    order = sorted(S22_SEATS, key=lambda s_: -cam.depth(_seat(s_[1]) * S22_HRAD + np.array([0, S22_HY, 0])))
    table = Plane()
    tt = disc3d(cam, (0, TABLE_Y, 0), TABLE_R)
    form(table, disc3d(cam, (0, TABLE_Y - .06, 0), TABLE_R), "#3a2014", light=L, shade="#1a0c08", core=.1, ink=8, R=30)   # the edge thickness
    tm = form(table, tt, "#8a5a36", light=L, shade="#4a2a18", core=-.4, grad=.5, ink=9, R=60).full()
    for k in range(-5, 6):          # planks
        x = k * .15; a_ = cam.pt((x, TABLE_Y, -1)); b_ = cam.pt((x, TABLE_Y, 1))
        table.stroke([a_, b_], 3, 3, "#3a2014", alpha=.7, clip=tm, taper=(0, 0))
    r_ = np.random.default_rng(5)
    for _ in range(60):
        x = r_.uniform(-.8, .8); z = r_.uniform(-.8, .8); l_ = r_.uniform(.1, .3)
        table.stroke([cam.pt((x, TABLE_Y, z)), cam.pt((x + .005, TABLE_Y, z + l_))], 2, 1, "#5a3420", alpha=.4, clip=tm, taper=(.3, .3))
    # runner, dishes: a big pot in the middle, plates and cups at each seat
    form(table, blob3d(cam, (0, TABLE_Y + .02, 0), [(.85, 0, 0), (0, .005, 0), (0, 0, .16)]), "#e8d8b8", light=L, shade="#a89878", core=-.3, ink=5, R=20, clip=tm)
    form(table, disc3d(cam, (0, TABLE_Y + .02, 0), .26), "#b84a2a", light=L, shade="#5a1a10", core=.1, spec=(.4, 30), ink=7, R=20)
    form(table, disc3d(cam, (0, TABLE_Y + .14, 0), .2), "#e8a040", light=L, shade="#8a4a10", core=-.2, ink=5, R=20)        # curry in the pot
    for name, ang in S22_SEATS:
        d_ = _seat(ang); tg = np.array([-d_[2], 0, d_[0]])
        pc = d_ * .52 + np.array([0, TABLE_Y + .01, 0])
        form(table, disc3d(cam, pc, .17), "#f4f0e8", light=L, shade="#a8a49c", core=-.2, spec=(.5, 20), ink=5, R=16)
        form(table, disc3d(cam, pc + [0, .005, 0], .11), "#e8e2d6", light=L, shade="#b8b2a6", core=-.1, ink=2, R=10)
        form(table, blob3d(cam, pc + [0, .02, 0] + tg * .03, [(.06, 0, 0), (0, .02, 0), (0, 0, .06)]), "#e0a050", light=L, shade="#8a4a10", core=.1, ink=3, R=6)
        cp = d_ * .52 + tg * .26 + np.array([0, TABLE_Y + .06, 0])
        form(table, disc3d(cam, cp, .06), "#cfe2ea", light=L, shade="#6a8a9a", core=.1, spec=(.6, 8), ink=4, R=6)
    planes["table"] = table
    people = Plane(); people.ink_k = 1.0
    for name, ang in order:
        d_ = _seat(ang); tg = np.array([-d_[2], 0, d_[0]])
        col, shd = S22_CLOTH[name]
        rd = cam.sdir(d_ * S22_HRAD, np.zeros(3)) if hasattr(cam, "sdir") else (0, -1, 0)
        # chair back
        form(people, blob3d(cam, d_ * 1.42 + [0, 1.0, 0], [tg * .34, (0, .32, 0), d_ * .05]), "#3a2418", light=L, shade="#140a06", core=.1, ink=8, R=20)
        # body (shoulders and back)
        bc = d_ * 1.16 + [0, 1.0, 0]
        form(people, blob3d(cam, bc, [tg * .44, (0, .36, 0), d_ * .27]), col, light=L, shade=shd, core=.05, grad=.7, rim="#ffd8a8", rim_dir=rd, rim_px=8,
             ink=10, R=60, ao=.5, ao_r=20)
        # forearms resting on the table edge, ball hands by the plate
        for sg in (-1, 1):
            sh = d_ * 1.08 + tg * sg * .38 + [0, 1.02, 0]; hd = d_ * .72 + tg * sg * .22 + [0, TABLE_Y + .06, 0]
            mid = (sh + hd) / 2 + d_ * .06
            form(people, blob3d(cam, (sh + mid) / 2, [(sh - mid) / 2, (0, .09, 0), np.cross((sh - mid), (0, 1, 0)) / max(1e-6, np.linalg.norm(sh - mid)) * .1]),
                 col, light=L, shade=shd, core=.05, ink=9, R=20)
            form(people, blob3d(cam, (mid + hd) / 2, [(mid - hd) / 2, (0, .08, 0), np.cross((mid - hd), (0, 1, 0)) / max(1e-6, np.linalg.norm(mid - hd)) * .09]),
                 col, light=L, shade=shd, core=.05, ink=9, R=20)
            hx_, hy_ = cam.pt(hd); hr_ = cam.rad(hd, .085)
            form(people, ellipse(hx_, hy_, hr_, hr_), C.SKIN, light=L, shade=C.SKIN_SH, core=.1, ink=7, R=hr_)
        # the head: faces the table centre, then turns toward the hero
        P = d_ * S22_HRAD + [0, S22_HY, 0]
        F0 = -d_
        hero_p = _seat(90) * S22_HRAD + [0, S22_HY, 0]
        Fh = K.unit(np.array([hero_p[0] - P[0], 0, hero_p[2] - P[2]])) if name != "hero" else F0
        tv = float(turn.get(name, 0.0))
        a0 = math.atan2(F0[2], F0[0]); a1 = math.atan2(Fh[2], Fh[0])
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        aa = a0 + da * tv; F = np.array([math.cos(aa), -.25, math.sin(aa)])
        x, y, r, yaw, pitch, roll = C.head_view(cam, P, F, (0, 1, 0), S22_HR)
        hp = Plane(); hp.ink_k = 1.0
        Lh = C.unroll_light(L, roll)
        spec = dict(eyes="open", lid=.5 if name != "hero" else .3, tilt=0, brows="calm", mouth="flat", look=(0, -.2), mouth_lat=-32)
        C.HEADS[name](hp, x, y, r, yaw, pitch, spec, Lh, (0, -1, 0), ink=max(6, r * .09), rim="#ffd8a8")
        hp = C.roll_plane(hp, roll, x, y)
        people.rgb = hp.rgb + people.rgb * (1 - hp.a[..., None]); people.a = hp.a + people.a * (1 - hp.a)
    D.silhouette_rim(people, (0, 1), "#ffd0a0", width=6, k=.35)
    planes["people"] = people
    occl = np.clip(people.a + table.a, 0, 1)
    lp = cam.pt(lamp)
    Lp = dict(sun=lp, glow=[(lc[0], lc[1], cam.rad((0, TABLE_Y, 0), 1.2), (1, .82, .56), .35, 1.6)], haze=[],
              motes=dict(box=(200, 300, 900, 1300), n=30, seed=22, col="#ffe0b0"), bloom=(.8, .35, (1, .82, .6)), vig=.42, sat=1.0)
    if crane > .05:   # the pendant lamp comes into view as the camera tips
        lmp = Plane()
        form(lmp, blob3d(cam, lamp + [0, .06, 0], [(.2, 0, 0), (0, .12, 0), (0, 0, .2)]), "#2a4a3a", light=cam.light((0, 1, 0)), shade="#0a140e", core=.2,
             ink=7, R=20)
        a_, b_ = cam.pt(lamp + [0, .1, 0]), cam.pt(lamp + [0, 3, 0])
        lmp.stroke([a_, b_], 3, 3, "#0a0808", taper=(0, 0))
        form(lmp, ellipse(*cam.pt(lamp - [0, .05, 0]), cam.rad(lamp, .1), cam.rad(lamp, .05)), "#fff0c8", light=(0, 0, 1), shade="#ffd890", ink=0, R=6)
        planes["lamp"] = lmp
    layers = [(bg, dict(blur=1.2)), (table, {})]
    if "people" not in skip: layers.append((people, {}))
    if "lamp" in planes: layers.append((planes["lamp"], {}))
    return layers, Lp, occl, planes

def _s22_key(st):
    cr = float((st.get("camera") or {}).get("crane", 0) or 0)
    A = st["actors"]; tv = {}
    for n in ("friend", "uncle", "aunt"):
        tv[n] = round(chan(A.get(n, {}), "head", "s22_%s_head_plate" % n, "s22_%s_head_hero" % n), 2)
    return round(cr, 3), tv

def _s22_states():
    def make():
        import timeline as TLM
        tl = TLM.Timeline(); seen = {}; frames = {}
        for f in range(2030, 2133, 2):
            cr, tv = _s22_key(tl.state(f))
            k = "c%04d_%s" % (round(cr * 1000), "_".join("%03d" % round(tv[n] * 100) for n in ("friend", "uncle", "aunt")))
            frames[f] = k
            if k not in seen: seen[k] = (cr, tv)
        keys = sorted(seen, key=lambda k: -seen[k][0])        # the high 3/4 first: the grade is measured there
        jobs = [(dict(crane=seen[k][0], turn=seen[k][1]), {k: "full"}) for k in keys]
        out = bake(_s22_build, jobs)
        json.dump(frames, open(os.path.join(C.CACHE, "s22_frames.json"), "w"))
        return out
    return C.kept("s22", make, deps=(blob3d, disc3d, ring_line, _s22_cam, _seat, _s22_build, _s22_key, _s22_states, bake), v=1)

def shot22(c, f, st):
    S = _s22_states()
    fr = json.load(open(os.path.join(C.CACHE, "s22_frames.json")))
    ff = 2030 + 2 * ((min(max(f, 2030), 2132) - 2030) // 2)
    k = fr.get(str(ff))
    with cam(c, st):
        C.put(c, S[k])
    _xfade(c, f, st, "xfade_prev", 21, 2029)


# ====================================================================== SHOT 23: worm's-eye from the gym floor, the curl (rhymes 8)
S23_SUN = (540, 430)
S23_VP = (540, -2600)        # the window mullions converge up to here (we look up)

def _s23_place():
    import frame4_gym as F4
    bg = Plane("#3a2630"); L = (0, -.3, .9)
    dusk_sky(bg, S23_SUN, y1=1100, seed=41)
    # the steel window: mullions converging up, transoms bowing, the sill and the brick under it
    mid = Plane()
    def toward(x, y, t):   # a point from (x, y) toward the VP by t
        return (x + (S23_VP[0] - x) * t, y + (S23_VP[1] - y) * t)
    for xb in np.linspace(-300, 1380, 8):
        a = (xb, 1060); b = toward(xb, 1060, .6)
        mid.stroke([a, b], 30, 18, "#241a20", taper=(0, 0))
        mid.stroke([(a[0] + 9, a[1]), (b[0] + 6, b[1])], 4, 3, "#ffcf9a", alpha=.5, taper=(0, 0))
    for yb, bow in [(880, 30), (560, 44), (180, 60)]:
        pts = [(x, yb - bow * (1 - ((x - 540) / 700) ** 2)) for x in np.linspace(-40, 1120, 20)]
        mid.stroke(pts, 26, 26, "#241a20", taper=(0, 0))
    form(mid, poly([(-40, 1040), (1120, 1040), (1120, 1090), (-40, 1090)]), "#4a3a3a", light=L, shade="#1a1214", core=.1, rim=K.RIM, rim_dir=(0, -1, 0), rim_px=5, ink=7, R=8)
    form(mid, poly([(-40, 1090), (1120, 1090), (1120, 1200), (-40, 1200)]), "#5a3a32", light=L, shade="#24140e", core=-.4, ink=6, R=40)
    for yb in range(1100, 1200, 26):
        mid.stroke([(-40, yb), (1120, yb)], 3, 3, "#2a1810", alpha=.7, taper=(0, 0))
    # far dumbbell racks either side (small, low)
    for x0 in (20, 820):
        form(mid, poly([(x0, 1110), (x0 + 240, 1110), (x0 + 240, 1124), (x0, 1124)]), "#3a3640", light=L, shade="#121016", core=.1, ink=5, R=4)
        for k_ in range(4):
            F4.dumbbell(mid, x0 + 34 + k_ * 58, 1098, 0, s=.32, light=L, rd=(0, -1, 0), ink=4)
    # the rubber floor, the lens on it: tiles converge to a horizon at y 1190
    fl = Plane()
    form(fl, poly([(-40, 1190), (1120, 1190), (1120, 1960), (-40, 1960)]), "#5a4a50", light=(0, -1, .6), shade="#33282e", core=-.6, grad=.6, ink=0, R=200)
    fm = rast(poly([(-40, 1190), (1120, 1190), (1120, 1960), (-40, 1960)])).full()
    for xb in np.linspace(-3000, 4080, 40):
        fl.stroke([(540 + (xb - 540) * .02, 1190), (xb, 1960)], 3, 3, "#1a1418", alpha=.7, clip=fm, taper=(0, 0))
    for k_ in range(1, 12):
        y = 1190 + 770 * (k_ / 12) ** 2.2
        fl.stroke([(-40, y), (1120, y)], 3, 3, "#1a1418", alpha=.7, clip=fm, taper=(0, 0))
    fl.add(ellipse(540, 1240, 520, 60), "#ffb880", alpha=.35, blur=30, clip=fm)            # the window's light on the floor
    # the window panes thrown long across the rubber toward the lens (mullion shadows between them)
    for i_ in range(-3, 4):
        for j_ in range(3):
            y0 = 1210 + 120 * j_ ** 1.6; y1 = y0 + 70 + 60 * j_
            xa = 540 + i_ * 150 * (1 + .9 * j_); xb = 540 + (i_ + .8) * 150 * (1 + .9 * j_)
            xc = 540 + (i_ + .8) * 150 * (1 + .9 * (j_ + .7)); xd = 540 + i_ * 150 * (1 + .9 * (j_ + .7))
            fl.add(poly([(xa, y0), (xb, y0), (xc, y1), (xd, y1)]), "#ff9a68", alpha=.3 - .04 * j_, blur=6, clip=fm)
    rr_ = np.random.default_rng(23)        # rubber chips (gym flooring flecks), denser far, bigger near
    for k_ in range(900):
        y = 1195 + 765 * rr_.random() ** .7; x = rr_.uniform(-40, 1120); sz = 1 + 4 * (y - 1190) / 770
        fl.add(ellipse(x, y, sz * 1.4, sz * .7), ("#6a5a60", "#8a3a3a", "#4a6a8a", "#9a8a70")[k_ % 4], alpha=.55, clip=fm)
    Lf = (.2, -.6, .7)
    # near the lens: a water bottle lying on its side (left), a rolled towel and a phone playing the workout (right)
    bot = spline([(40, 1560), (360, 1500), (400, 1580), (80, 1660)], t=.5)
    form(fl, bot, "#3a7a9a", light=Lf, shade="#14303e", core=.05, grad=.7, rim="#ffd8b0", rim_dir=(.3, -1, 0), rim_px=6, spec=(.6, 40), ink=10, R=50)
    form(fl, poly([(360, 1500), (430, 1488), (446, 1570), (400, 1580)]), "#e8e4dc", light=Lf, shade="#8a8680", core=.1, ink=8, R=10)
    fl.stroke([(80, 1590), (340, 1540)], 10, 4, "#ffffff", alpha=.6, taper=(.2, .4))
    form(fl, poly([(150, 1540), (240, 1522), (256, 1600), (166, 1620)]), "#f4f0e6", light=Lf, shade="#9a968e", core=.1, ink=4, R=4)
    tw = spline([(700, 1600), (1040, 1560), (1100, 1640), (1080, 1720), (740, 1740), (680, 1680)], t=.6)
    tm = form(fl, tw, "#d86a4a", light=Lf, shade="#6a2418", core=0, grad=.6, rim="#ffd8b0", rim_dir=(.3, -1, 0), rim_px=5, ink=10, R=40).full()
    for k_ in range(5): fl.stroke([(720 + k_ * 80, 1590 - k_ * 6), (740 + k_ * 80, 1730 - k_ * 4)], 5, 5, "#f0e2cc", alpha=.8, clip=tm, taper=(0, 0))
    return bg, mid, fl

def worm_hero(p, curl=0.0, blink=False, L=(0, .2, .9), rd=(0, -1, 0), rimc="#ffd8a8"):
    """the hero from the floor: towering, shoes huge at the bottom, legs converging up, chin from below"""
    import frame4_gym as F4
    hx, hy, r = 540, 556, 150
    # torso: short (foreshortened from below), hips wider than the shoulders (the hips are nearer the lens)
    tor = spline([(hx - r * .6, hy + r * .78), (hx - r * 1.05, hy + r * .98), (hx - r * 1.22, hy + r * 1.45), (hx - r * 1.3, hy + r * 1.75),
                  (hx + r * 1.34, hy + r * 1.75), (hx + r * 1.26, hy + r * 1.45), (hx + r * 1.07, hy + r * .98), (hx + r * .6, hy + r * .78)], t=.8)
    bm = form(p, tor, C.TEE, light=L, shade=C.TEE_SH, core=-.1, grad=.7, bounce="#6a5a6a", rim=rimc, rim_dir=rd, rim_px=14, ink=12, R=200, ao=.5, ao_r=20).full()
    form(p, poly([(hx - 46, hy + r * 1.52), (hx - 6, hy + r * 1.22), (hx + 14, hy + r * 1.36), (hx + 30, hy + r * 1.26), (hx + 56, hy + r * 1.52)]), "#e8b040",
         light=L, shade="#8a5a10", ink=5, R=6, clip=bm)   # mountain print
    K.folds(p, bm, [[(hx - r * .9, hy + r * 1.2), (hx - r * .5, hy + r * 1.6)], [(hx + r * .6, hy + r * 1.65), (hx + r * 1.0, hy + r * 1.3)]],
            w=30, dark="#0a141a", lit="#a8d0e0", a=.5, blur=8, light2=(0, 1))
    # the legs converge down and out to the shoes (the shoes are nearest the lens, so biggest)
    feet = ((-1, (340, 1205)), (1, (745, 1215)))
    for sg, (fx, fy) in feet:
        kx = hx + sg * r * .7
        leg = poly([(kx - 46, hy + r * 2.15), (kx + 46, hy + r * 2.15), (fx + 62, fy - 150), (fx - 62, fy - 150)])
        lm = form(p, leg, "#3a3a46", light=L, shade="#121218", core=.05, grad=.6, rim=rimc, rim_dir=rd, rim_px=6, ink=10, R=40).full()   # joggers
        p.stroke([(kx + sg * 20, hy + r * 2.4), (fx + sg * 40, fy - 180)], 5, 5, "#5a7a8a", alpha=.8, clip=lm, taper=(0, 0))                       # side stripe
        K.folds(p, lm, [[(kx - 30, hy + r * 3.0), (kx + 10, hy + r * 3.1)], [(fx - 30, fy - 240), (fx + 20, fy - 230)]], w=20, dark="#08080c", lit="#8a8aa0", a=.5, blur=6)
        form(p, spline([(fx - 66, fy - 180), (fx + 66, fy - 182), (fx + 70, fy - 140), (fx - 70, fy - 138)], t=.4), "#2a2a34", light=L, shade="#0a0a0e", core=.05, ink=7, R=10)   # the cuff
        F4.sneaker(p, fx, fy, 1.75, 0, L, rd)
        k = 1.75
        for j in range(4):      # orange laces over the tongue
            yy = fy - (68 + j * 11) * k
            p.stroke([(fx - 18 * k, yy), (fx + 18 * k, yy - 6 * k)], 4.5 * k, 4.5 * k, C.LACE); p.stroke([(fx - 18 * k, yy - 6 * k), (fx + 18 * k, yy)], 4 * k, 4 * k, "#d8701a")
    # shorts over the tops of the legs
    sh = spline([(hx - r * 1.3, hy + r * 1.7), (hx + r * 1.34, hy + r * 1.7), (hx + r * 1.5, hy + r * 2.35), (hx + r * .15, hy + r * 2.45),
                 (hx - r * .1, hy + r * 2.45), (hx - r * 1.48, hy + r * 2.35)], t=.6)
    shm = form(p, sh, "#2e2e36", light=L, shade="#0e0e12", core=0, grad=.6, rim=rimc, rim_dir=rd, rim_px=8, ink=11, R=60).full()
    for sg in (-1, 1): p.stroke([(hx + sg * r * 1.42, hy + r * 1.9), (hx + sg * r * 1.46, hy + r * 2.3)], 6, 6, "#5a7a8a", clip=shm, taper=(0, 0))
    # far arm (screen left) hanging, near arm (screen right) curling the dumbbell
    K.arm(p, (hx - r * 1.08, hy + r * 1.1), (hx - r * 1.55, hy + r * 2.35), C.TEE, L, r * .3, rim_dir=rd, ink=11, w=r * .46, bend=-.2, roll=.4)
    elb = (hx + r * 1.55, hy + r * 1.75)
    a0, a1 = math.radians(92), math.radians(-100); ang = a0 + (a1 - a0) * curl
    hand = (elb[0] + math.cos(ang) * r * .95, elb[1] + math.sin(ang) * r * .95)
    K.arm(p, (hx + r * 1.12, hy + r * 1.15), hand, C.TEE, L, r * .3, rim_dir=rd, ink=11, w=r * .5, bend=-.2 - .6 * curl, roll=.38)
    F4.dumbbell(p, hand[0], hand[1], 90 - 8 * curl, s=r / 95, light=L, rd=rd, ink=9)
    D.ball_hand(p, hand[0], hand[1], r * .3, col=K.SKIN, light=L, shade=K.SKIN_SH, rim=rimc, rim_dir=rd, ink=11, knuckles=3, k_ang=180)
    spec = dict(eyes="closed" if blink else "open", lid=.45, tilt=20, brows="angry", mouth="grit", look=(0, -.6), mouth_lat=-34, marks=("sweat",))
    C.hero_head(p, hx, hy, r, -10, -34, spec, L, rd, ink=12, rim=rimc)
    return (hx, hy, r)

S23_N = 8
S23_EYES = (240, 400, 720, 680)
def warp_plane(pl, M):
    """an affine copy of a plane (zoom the set for a new framing)"""
    q = Plane(); q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    q.a = cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return q

S23_M = np.float32([[1.3, 0, -1.3 * 760 + 700], [0, 1.3, -1.3 * 520 + 470]])     # the gym set, zoomed on the window behind him
S23_SUN2 = (S23_M[0, 0] * 975 + S23_M[0, 2], S23_M[1, 1] * 640 + S23_M[1, 2])

def _s23_hero(p, curl, blink):
    """waist-up, low three-quarter: the hero big against the sunset window, curling; joggers to the frame bottom"""
    hx, hy, r = 470, 610, 248
    L = (.5, -.45, .4); rimc = "#ffdca8"
    legs = spline([(hx - r * 1.2, hy + r * 4.2), (hx + r * 1.25, hy + r * 4.2), (hx + r * 1.45, 1990), (hx - r * 1.4, 1990)], t=.3)
    lm = form(p, legs, "#2a2a34", light=L, shade="#0c0c12", core=.1, grad=.7, rim=rimc, rim_dir=(1, -.2, 0), rim_px=10, ink=12, R=120, ao=.5).full()
    p.stroke([(hx + r * .05, hy + r * 4.6), (hx + r * .1, 1990)], 4, 4, "#08080c", alpha=.8, clip=lm)
    p.stroke([(hx + r * 1.28, hy + r * 4.4), (hx + r * 1.42, 1990)], 6, 6, "#d8d8e0", alpha=.75, clip=lm)       # the jogger stripe
    form(p, poly([(hx - r * 1.22, hy + r * 4.15), (hx + r * 1.27, hy + r * 4.15), (hx + r * 1.29, hy + r * 4.5), (hx - r * 1.24, hy + r * 4.5)]), "#1a1a22",
         light=L, shade="#08080c", ink=10, R=10)                                                                         # waistband
    p.stroke([(hx - r * .1, hy + r * 4.3), (hx - r * .05, hy + r * 4.9)], 4, 3, "#e8e4dc"); p.stroke([(hx + r * .12, hy + r * 4.3), (hx + r * .18, hy + r * 4.85)], 4, 3, "#e8e4dc")
    K.folds(p, lm, [[(hx - r * .9, hy + r * 5.0), (hx - r * .3, hy + r * 5.5)], [(hx + r * .6, hy + r * 5.1), (hx + r * 1.0, hy + r * 5.6)]], w=30,
            dark="#000000", lit="#8a8aa0", a=.5, blur=8, light2=(1, -.3))
    spec = dict(eyes="closed" if blink else "open", lid=.45, tilt=20, brows="angry", mouth="grit", marks=("sweat", "forehead"), look=(.5, -.2), mouth_lat=-36)
    gym_hero(p, hx, hy, r, yaw=-18, pitch=-14, dip=0, spec=spec, curl=curl)

def _s23_build(curl=0.0, blink=False, skip=()):
    import frame4_gym as F4
    bg, mid = _memo("gym23b", lambda: (warp_plane(F4.room(), S23_M), warp_plane(F4.props(), S23_M)))
    bg, mid = bg.copy(), mid.copy()
    hero = Plane(); hero.ink_k = 1.05
    _s23_hero(hero, curl, blink)
    D.silhouette_rim(hero, (1, -.25), "#ffe2b0", width=12, k=.85)
    x0, y0, x1, y1 = F4.WIN
    m = np.zeros((H, W), np.float32); m[:int(S23_M[1, 1] * y1 + S23_M[1, 2]), int(S23_M[0, 0] * x0 + S23_M[0, 2]):] = 1
    m *= np.clip((D.lum(bg.straight()) - .55) * 3, 0, 1)
    sx, sy = S23_SUN2
    occl = np.clip(hero.a + mid.a, 0, 1)
    Lp = dict(sun=(sx, sy), glow=[(sx, sy, 140, (1, .96, .84), .9, 1.4), (sx, sy, 640, (1, .76, .52), .3)],
              rays=dict(mask=m, k=.6, length=.95, tint=(1, .82, .58)), haze=[(300, 1300, "#f0b890", .08)],
              motes=dict(box=(300, 100, 1080, 1250), n=70, seed=23), bloom=(.8, .4, (1, .84, .62)), vig=.2)
    layers = [(bg, dict(blur=2.4, haze=.22, haze_col="#e8b898", desat=.08)), (mid, dict(blur=1.8, haze=.15, haze_col="#e8b898", desat=.05))]
    if "hero" not in skip: layers.append((hero, {}))
    return layers, Lp, occl, dict(hero=hero)

def _s23_states():
    def make():
        jobs = [(dict(curl=k / S23_N), {"h%d" % k: ("hero", None)}) for k in range(-1, S23_N + 2)]
        jobs[0][1]["full0"] = "full"
        jobs.append((dict(curl=0.0, blink=True), {"blink": ("hero", S23_EYES)}))
        jobs.append((dict(skip=("hero",)), {"plate": "full"}))
        return bake(_s23_build, jobs)
    return C.kept("s23", make, deps=(_s23_hero, gym_hero, _s23_build, _s23_states, bake), v=2)

def shot23(c, f, st):
    S = _s23_states(); he = st["actors"].get("hero", {})
    cu = chan(he, "", "s23_hero_curl_down", "s23_hero_curl_up"); dy = float(he.get("dy", 0) or 0)
    with cam(c, st):
        C.put(c, S["plate"])
        C.put(c, S["h%d" % qgrid(cu, S23_N)], dy=dy)
        if he.get("blink"): C.put(c, S["blink"], dy=dy)


# ====================================================================== the living room inside the bucket (27-33)
ROOM = dict(wall="#7a8a6a", wall_sh="#2a3226", stripe="#6a7a5c", rivet="#8a9a7a", skirt="#4a3024", rug="#8a3a3a", rug2="#c89a4a", floor="#5a3a26")

def room_wall(p, y0, y1, oy=0, x0=-40, x1=1120, L=(.3, -.5, .7), rivets=True, seed=0, rows_at=(140, 420, 700, 980), pal=ROOM):
    """the round room's wall: wallpaper stripes, a dado rail, faint vertical rivet rows (it is a bucket) and the seam lines"""
    shp = poly([(x0, y0 + oy), (x1, y0 + oy), (x1, y1 + oy), (x0, y1 + oy)])
    m = form(p, shp, pal["wall"], light=L, shade=pal["wall_sh"], core=-.7, grad=.5, ink=0, R=300).full()
    for x in np.arange(x0, x1, 64):
        p.stroke([(x, y0 + oy), (x, y1 + oy)], 14, 14, pal["stripe"], alpha=.45, clip=m, taper=(0, 0))
        p.stroke([(x + 30, y0 + oy), (x + 30, y1 + oy)], 2, 2, mix(pal["stripe"], "#000000", .3), alpha=.5, clip=m, taper=(0, 0))
    if rivets:
        for xr in rows_at:
            for y in np.arange(y0, y1, 46):
                p.add(ellipse(xr, y + oy, 6, 6), pal["rivet"], alpha=.45, clip=m)
                p.add(ellipse(xr + 2, y + oy + 2, 6, 6), "#000000", alpha=.15, clip=m)
            p.stroke([(xr + 18, y0 + oy), (xr + 18, y1 + oy)], 3, 3, "#000000", alpha=.12, clip=m, taper=(0, 0))
    return m

def book(p, x, y, w, h, col, L, rd, spine_txt=None, seed=0, rimc="#ffd8a8", spine=None):
    """a hardback lying flat, seen from the side: either its spine (cloth colour, gold bands, a title block) or its page edge between the boards"""
    spine = (seed % 2 == 0) if spine is None else spine
    form(p, poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)]), col, light=L, shade=mix(col, "#100808", .6), core=.1, rim=rimc, rim_dir=rd,
         rim_px=4, ink=6, R=8)
    if spine:
        for xx in (x - w * .38, x + w * .38):
            p.stroke([(xx, y - h + 5), (xx, y - 5)], 5, 5, "#e8c060", alpha=.85, taper=(0, 0))
        form(p, poly([(x - w * .22, y - h * .72), (x + w * .22, y - h * .72), (x + w * .22, y - h * .28), (x - w * .22, y - h * .28)]), mix(col, "#000000", .35),
             light=L, shade=mix(col, "#000000", .7), core=.1, ink=2, R=4)
        p.stroke([(x - w * .16, y - h * .5), (x + w * .16, y - h * .5)], 3, 3, "#e8c060", alpha=.8)
    else:
        form(p, poly([(x - w / 2 + 10, y - h + 12), (x + w / 2 - 4, y - h + 12), (x + w / 2 - 4, y - 12), (x - w / 2 + 10, y - 12)]), "#f2e8d2", light=L, shade="#a89878",
             core=.1, ink=3, R=4)
        for k in range(3): p.stroke([(x - w / 2 + 14, y - h + 18 + k * (h - 36) / 2), (x + w / 2 - 8, y - h + 18 + k * (h - 36) / 2)], 1.5, 1.5, "#c8b898", alpha=.7)

BOOK_COLS = ["#3a5a8a", "#8a3a3a", "#5a7a4a", "#c8a040", "#6a4a7a", "#2a6a6a", "#9a5a2a", "#4a4a5a"]

def coin_jar(p, x, y, w, h, L, rd, fill=.5, lid=False, label="SAVINGS"):
    """a big glass jar of coins: the glass, coins inside to `fill`, a label, highlights"""
    g = spline([(x - w * .42, y - h), (x + w * .42, y - h), (x + w * .5, y - h * .85), (x + w * .5, y - 6), (x + w * .44, y), (x - w * .44, y), (x - w * .5, y - 6),
                (x - w * .5, y - h * .85)], t=.4)
    m = form(p, g, "#b8d0d4", light=L, shade="#4a6a70", core=-.4, grad=.4, ink=7, R=30).full()
    r_ = np.random.default_rng(3); top = y - h * fill
    for _ in range(int(80 * fill) + 10):
        cx_ = r_.uniform(x - w * .45, x + w * .45); cy_ = r_.uniform(top, y - 8)
        col = r_.choice(["#d8a83a", "#c8c8c0", "#b8884a"])
        form(p, ellipse(cx_, cy_, 13, 6, r_.uniform(-30, 30)), col, light=L, shade=mix(col, "#3a2a10", .5), core=.1, ink=2.5, R=4, clip=m)
    p.add(g, "#e8f4f4", alpha=.18, clip=m)
    form(p, poly([(x - w * .36, y - h * .62), (x + w * .36, y - h * .62), (x + w * .36, y - h * .36), (x - w * .36, y - h * .36)]), "#f2e8d0", light=L, shade="#a89878",
         core=.1, ink=4, R=4)
    C.letters(p, label, 22, x, y - h * .49, "#6a3a2a", sx=min(1.0, w * .62 / (len(label) * 15)), seed=5)
    p.stroke([(x + w * .3, y - h * .8), (x + w * .34, y - h * .2)], 8, 3, "#ffffff", alpha=.7, taper=(.3, .4))
    if lid:
        form(p, poly([(x - w * .46, y - h - 24), (x + w * .46, y - h - 24), (x + w * .46, y - h + 2), (x - w * .46, y - h + 2)]), "#c8a040", light=L, shade="#6a4a10",
             core=.1, spec=(.4, 12), ink=6, R=6)
    else:
        form(p, ellipse(x, y - h, w * .42, 10), "#6a8a90", light=L, shade="#2a3a40", core=.1, ink=4, R=4)

def prof_hero(p, pose, fx, fy, r=125, L=(.5, -.5, .5), rd=(1, -.3, 0), rimc="#ffd8a8", blink=False):
    """the hero in profile facing screen right (green jumper, jeans). pose: floor (standing, a book in hand), read (sitting, a book open),
    save (standing, the hand over the jar), tall (standing tall, chin up, new running shoes). (fx, fy) = the feet / the seat."""
    sit = pose == "read"
    if sit: hx, hy = fx - r * .15, fy - r * 2.55
    else: hx, hy = fx + r * .05, fy - r * 4.15
    pitch = -8 if pose == "tall" else (10 if pose in ("read", "save") else 0)
    # legs
    jeans, jeans_sh = "#3a4a6a", "#141c2c"
    shoe = "#e8e4dc" if pose != "tall" else "#e85a2a"
    if sit:
        hip = (hx, fy - 10)
        for k_, dx in ((0, 0), (1, 18)):
            knee = (hx + r * 1.15 + dx, fy - 4); foot = (hx + r * 1.25 + dx, fy + r * 1.05)
            form(p, poly([(hip[0] - r * .3, hip[1] - r * .3), (knee[0], knee[1] - r * .3), (knee[0] + r * .2, knee[1] + r * .1), (hip[0] - r * .3, hip[1] + r * .2)]),
                 jeans if k_ else mix(jeans, "#000000", .2), light=L, shade=jeans_sh, core=.05, rim=rimc, rim_dir=rd, rim_px=5, ink=9, R=20)
            form(p, poly([(knee[0] - r * .2, knee[1] - r * .05), (knee[0] + r * .2, knee[1] - r * .05), (foot[0] + r * .14, foot[1] - r * .25), (foot[0] - r * .2, foot[1] - r * .25)]),
                 jeans if k_ else mix(jeans, "#000000", .2), light=L, shade=jeans_sh, core=.05, rim=rimc, rim_dir=rd, rim_px=5, ink=9, R=16)
            form(p, spline([(foot[0] - r * .24, foot[1] - r * .26), (foot[0] + r * .34, foot[1] - r * .2), (foot[0] + r * .4, foot[1]), (foot[0] - r * .24, foot[1] + 2)], t=.5),
                 shoe, light=L, shade="#8a8680", core=.1, ink=8, R=10)
    else:
        for k_, dx in ((0, -r * .2), (1, r * .15)):
            top = (hx + dx, hy + r * 2.7); foot = (fx + dx, fy)
            col = jeans if k_ else mix(jeans, "#000000", .2)
            form(p, poly([(top[0] - r * .3, top[1]), (top[0] + r * .3, top[1]), (foot[0] + r * .22, foot[1] - r * .22), (foot[0] - r * .24, foot[1] - r * .22)]),
                 col, light=L, shade=jeans_sh, core=.05, rim=rimc, rim_dir=rd, rim_px=5, ink=9, R=20)
            sh_ = spline([(foot[0] - r * .3, foot[1] - r * .3), (foot[0] + r * .28, foot[1] - r * .28), (foot[0] + r * .55, foot[1] - r * .08), (foot[0] + r * .5, foot[1]),
                          (foot[0] - r * .32, foot[1])], t=.5)
            form(p, sh_, shoe, light=L, shade=mix(shoe, "#2a1a14", .55), core=.1, rim=rimc, rim_dir=rd, rim_px=3, spec=(.3, 10), ink=8, R=12)
            p.stroke([(foot[0] - r * .3, foot[1] - 6), (foot[0] + r * .5, foot[1] - 6)], 7, 7, "#f4f0ea" if pose == "tall" else "#c8c4bc", taper=(0, 0))
            if pose == "tall":
                for j in range(3): p.stroke([(foot[0] + j * 12 - 4, foot[1] - r * .3 + j * 6), (foot[0] + j * 12 + 10, foot[1] - r * .28 + j * 6)], 4, 4, C.LACE)
    # torso: the jumper (profile bean, a little belly forward)
    by = hy + r * (2.75 if not sit else 2.5)
    tor = spline([(hx - r * .35, hy + r * .8), (hx + r * .45, hy + r * .85), (hx + r * .9, hy + r * 1.4), (hx + r * .95, by - r * .3), (hx + r * .7, by),
                  (hx - r * .75, by), (hx - r * .95, by - r * .4), (hx - r * .85, hy + r * 1.2)], t=.8)
    bm = form(p, tor, C.JUMPER, light=L, shade=C.JUMPER_SH, core=.05, grad=.7, bounce="#6a5a4a", rim=rimc, rim_dir=rd, rim_px=10, ink=11, R=120, ao=.5, ao_r=20).full()
    K.knit(p, bm, (hx - r, hy + r * .8, hx + r, by), "#3a5034", step=22, a=.3)
    p.stroke([(hx - r * .8, by - r * .18), (hx + r * .8, by - r * .18)], r * .1, r * .1, mix(C.JUMPER, "#000000", .25), clip=bm, taper=(0, 0))       # ribbed hem
    # arm (the near arm) per pose
    sh = (hx + r * .05, hy + r * 1.15)
    if pose == "floor":
        hand = (hx + r * .55, hy + r * 2.6)
        K.arm(p, sh, hand, C.JUMPER, L, r * .28, rim=rimc, rim_dir=rd, ink=10, w=r * .42, bend=-.25)
        book(p, hand[0] + r * .1, hand[1] + r * .5, r * .8, r * .22, "#8a3a3a", L, rd)
    elif pose == "read":
        hand = (hx + r * 1.0, hy + r * 1.75)
        form(p, poly([(hand[0] - r * .15, hand[1] - r * .55), (hand[0] + r * .55, hand[1] - r * .75), (hand[0] + r * .62, hand[1] + r * .05), (hand[0] - r * .1, hand[1] + r * .22)]),
             "#f4ecd8", light=L, shade="#a89a7a", core=.1, ink=7, R=8)                               # the open book's pages
        p.stroke([(hand[0] + r * .2, hand[1] - r * .62), (hand[0] + r * .26, hand[1] + r * .15)], 3, 3, "#a89a7a")
        for j in range(4): p.stroke([(hand[0] + r * .3, hand[1] - r * .5 + j * r * .15), (hand[0] + r * .55, hand[1] - r * .55 + j * r * .15)], 2, 2, "#8a7a6a", alpha=.7)
        K.arm(p, sh, hand, C.JUMPER, L, r * .28, rim=rimc, rim_dir=rd, ink=10, w=r * .42, bend=.35)
    elif pose == "save":
        hand = (hx + r * 1.45, hy + r * 1.2)
        K.arm(p, sh, hand, C.JUMPER, L, r * .28, rim=rimc, rim_dir=rd, ink=10, w=r * .42, bend=.15)
    else:   # tall: the fist at the hip, chest out
        hand = (hx + r * .4, hy + r * 2.45)
        K.arm(p, sh, hand, C.JUMPER, L, r * .28, rim=rimc, rim_dir=rd, ink=10, w=r * .42, bend=-.5)
    spec = dict(eyes="closed" if blink else "open", lid=.3 if pose != "tall" else .2, tilt=6 if pose == "tall" else 0,
                brows="calm" if pose != "tall" else "up", mouth="smile" if pose == "tall" else "flat",
                look=(.8, .3) if pose in ("read", "save") else (.9, -.2), mouth_lat=-32)
    C.hero_head(p, hx, hy, r, 78, pitch, spec, L, rd, ink=11, rim=rimc)
    return hand

def stack_for(p, level, x, base, L, rd):
    """the stack at each level (books, then the jar, then the box); returns the top y"""
    n = (3, 6, 7, 7)[level]; y = base; r_ = np.random.default_rng(7)
    for i in range(n):
        h = 62 + (i * 7) % 12; w = 300 - (i * 23) % 50
        book(p, x + r_.uniform(-14, 14), y, w, h, BOOK_COLS[i % len(BOOK_COLS)], L, rd, seed=i); y -= h
    if level == 3:
        coin_jar(p, x, y, 170, 170, L, rd, fill=.85, lid=True); y -= 194
    return y

S27_OY = 600
def _s27_place(oy):
    bg = Plane("#2a2420"); L = (.4, -.5, .6)
    room_wall(bg, -700, 1180, oy=oy, rows_at=(120, 380, 760, 1000))
    # the high round skylight glow (the bucket mouth, read later)
    bg.add(ellipse(560, -380 + oy, 520, 200), "#ffe4b8", alpha=.55, blur=60)
    # a framed certificate and a shelf on the wall, the floor lamp at right, the sofa arm at left
    form(bg, poly([(130, 520 + oy), (330, 520 + oy), (330, 270 + oy), (130, 270 + oy)]), "#6a4a2a", light=L, shade="#2a1a0a", core=.1, ink=7, R=8)
    form(bg, poly([(150, 500 + oy), (310, 500 + oy), (310, 290 + oy), (150, 290 + oy)]), "#ece2c8", light=L, shade="#9a9070", core=-.2, ink=3, R=8)
    form(bg, poly([(720, 300 + oy), (1080, 300 + oy), (1080, 322 + oy), (720, 322 + oy)]), "#6a4428", light=L, shade="#2a160c", core=.1, ink=6, R=6)
    for i, x in enumerate(range(740, 1060, 44)):
        book(bg, x, 300 + oy, 36, 100 + (i * 13) % 40, BOOK_COLS[(i + 3) % 8], L, (1, -.2, 0))
    form(bg, poly([(940, 1180 + oy), (960, 1180 + oy), (960, 640 + oy), (940, 640 + oy)]), "#3a3030", light=L, shade="#100c0c", core=.1, ink=6, R=4)
    shade = poly([(870, 640 + oy), (1030, 640 + oy), (1000, 520 + oy), (900, 520 + oy)])
    form(bg, shade, "#f0d8a8", light=(0, 0, 1), shade="#c89a5a", core=-.4, ink=7, R=20)
    form(bg, spline([(-40, 1180 + oy), (-40, 900 + oy), (60, 870 + oy), (120, 920 + oy), (110, 1180 + oy)], t=.6), "#7a3a44", light=L, shade="#2a1018", core=.1, ink=9, R=40)
    # floor and rug
    form(bg, poly([(-40, 1180 + oy), (1120, 1180 + oy), (1120, 1960 + oy), (-40, 1960 + oy)]), ROOM["floor"], light=L, shade="#1a100a", core=-.5, ink=0, R=200)
    rug = spline([(40, 1196 + oy), (1060, 1190 + oy), (1120, 1300 + oy), (1120, 1960 + oy), (-40, 1960 + oy), (-40, 1300 + oy)], t=.5)
    rm = form(bg, rug, ROOM["rug"], light=L, shade="#3a1414", core=-.3, ink=8, R=60).full()
    for k_ in range(6): bg.stroke([(-40, 1230 + k_ * 120 + oy), (1120, 1226 + k_ * 120 + oy)], 10, 10, ROOM["rug2"], alpha=.6, clip=rm, taper=(0, 0))
    for row in range(5):                                  # diamonds between the bands
        for col_ in range(7):
            cx_, cy_ = 60 + col_ * 165 + (row % 2) * 82, 1290 + row * 120 + oy
            bg.stroke([(cx_ - 40, cy_), (cx_, cy_ - 34), (cx_ + 40, cy_), (cx_, cy_ + 34), (cx_ - 40, cy_)], 6, 6, "#e8c070" if row % 2 else "#2a3a5a", alpha=.55, clip=rm, taper=(0, 0))
    # a mug on the rug and a pair of slippers
    form(bg, spline([(780, 1500 + oy), (860, 1500 + oy), (864, 1600 + oy), (776, 1600 + oy)], t=.3), "#e8e0d0", light=L, shade="#8a8478", core=.1, rim=K.RIM, rim_dir=(1, -.3, 0), rim_px=3, ink=7, R=20)
    bg.stroke([(862, 1520 + oy), (900, 1530 + oy), (900, 1570 + oy), (862, 1580 + oy)], 9, 9, "#e8e0d0"); bg.ink(ellipse(820, 1502 + oy, 40, 8), 4)
    for dx in (0, 120):
        form(bg, spline([(120 + dx, 1700 + oy), (210 + dx, 1690 + oy), (230 + dx, 1720 + oy), (200 + dx, 1750 + oy), (110 + dx, 1745 + oy)], t=.6), "#5a6a8a", light=L,
             shade="#1a2234", core=.1, ink=7, R=20)
    lamp_pt = (950, 590 + oy)
    return bg, lamp_pt

S27_POS = {0: ("floor", 330), 1: ("read", None), 2: ("save", None), 3: ("tall", None)}
S27_X = 560; S27_BASE = 1196

def _s27_build(level=0, blink=False, oy=S27_OY, skip=()):
    bg, lamp_pt = _memo("room27_%d" % oy, lambda: _s27_place(oy)); bg = bg.copy()
    L = (.55, -.45, .5); rd = (1, -.3, 0)
    fig = Plane(); fig.ink_k = 1.0
    top = stack_for(fig, level, S27_X, S27_BASE + oy, L, rd)
    pose = S27_POS[level][0]
    if pose == "floor": hand = prof_hero(fig, pose, 330, S27_BASE + oy, L=L, rd=rd, blink=blink)
    elif pose == "read": hand = prof_hero(fig, pose, S27_X - 40, top, L=L, rd=rd, blink=blink)
    elif pose == "save":
        coin_jar(fig, S27_X + 120, top, 150, 160, L, rd, fill=.45)
        hand = prof_hero(fig, pose, S27_X - 90, top, r=118, L=L, rd=rd, blink=blink)
    else: hand = prof_hero(fig, pose, S27_X, top, r=118, L=L, rd=rd, blink=blink)
    D.silhouette_rim(fig, (1, -.4), "#ffd8a8", width=10, k=.6)
    occl = fig.a.copy()
    Lp = dict(sun=lamp_pt, glow=[(lamp_pt[0], lamp_pt[1], 140, (1, .86, .6), .8, 1.4), (lamp_pt[0], lamp_pt[1], 700, (1, .7, .45), .3), (560, -380 + oy, 500, (1, .9, .75), .3)],
              haze=[], motes=None, bloom=(.8, .35, (1, .84, .62)), vig=0.0)
    layers = [(bg, dict(blur=1.0))]
    if "fig" not in skip: layers.append((fig, {}))
    return layers, Lp, occl, dict(fig=fig, hand=hand)

def _s27_states():
    def make():
        out = {}; prm = None
        # the tall plate: world y from -S27_OY to 1920 (two renders stitched; no vignette in either, it is laid on screen-fixed)
        ly, Lp, oc, pl = _s27_build(level=3)
        img, prm = C.finish(ly, Lp, occl=oc)
        for lv in range(4):
            for bl in (False, True):
                ly, Lp2, oc, pl = _s27_build(level=lv, blink=bl)
                im, _ = C.finish(ly, Lp2, prm, occl=oc)
                out["lv%d%s" % (lv, "b" if bl else "")] = C.sprite_of(im, pl["fig"].a, pad=3)
                if lv == 2 and not bl: out["hand2"] = (np.zeros((1, 1, 4), np.uint8), tuple(int(v) for v in pl["hand"]))
        ly, Lp2, oc, _ = _s27_build(skip=("fig",)); top, _ = C.finish(ly, Lp2, prm, occl=oc)
        ly, Lp2, oc, _ = _s27_build(skip=("fig",), oy=0); low, _ = C.finish(ly, Lp2, prm, occl=oc)
        tall = np.concatenate([top[:S27_OY], low], axis=0)
        out["plate"] = (C.rgba8(tall), (0, 0))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
        va = np.clip((d - .55) / .6, 0, 1) ** 1.6 * .5
        out["vig"] = np.dstack([np.full((H, W, 3), (20, 12, 16), np.uint8), (va * 255).astype(np.uint8)])
        coin = Plane(); form(coin, ellipse(40, 40, 16, 16), "#e8b83a", light=(.4, -.6, .6), shade="#8a6010", core=.1, spec=(.5, 8), ink=4, R=8)
        out["coin"] = C.sprite_of(C.D.to8(coin.rgb).astype(np.float32) / 255 if False else coin.rgb, coin.a, pad=2)
        return out
    return C.kept("s27", make, deps=(room_wall, book, coin_jar, prof_hero, stack_for, _s27_place, _s27_build, _s27_states), v=1)

# ---- shot 27, restaged (lead review): chest-up and big, a new drawing per word: reading -> saving -> changing (taller each time)
S27_MED = 46.0
S27C = {0: (540, 980, 205), 1: (540, 860, 210), 2: (560, 730, 210), 3: (540, 600, 215)}    # head per level: he rises in frame
def _s27_bg():
    bg = Plane("#2a2420"); Lw = (.3, -.5, .7)
    room_wall(bg, -60, 1980, rows_at=(150, 930), seed=27)
    # the floor lamp behind him (left), its warm pool on the wall
    bg.flat(ellipse(220, 560, 520, 640), "#e8a860", alpha=.55, blur=120)
    bg.stroke([(200, 600), (200, 1960)], 9, 9, "#2a2020")
    form(bg, poly([(90, 600), (310, 600), (270, 430), (130, 430)]), "#f8e0b0", light=(0, 0, 1), shade="#e8b070", ink=8, R=8)
    # the pencil height marks on the door frame (right): his progress, one line per level, the latest highest
    form(bg, poly([(900, -40), (1000, -40), (1000, 1960), (900, 1960)]), "#e8dcc4", light=Lw, shade="#8a7c64", core=.1, ink=8, R=6)
    bg.stroke([(912, -40), (912, 1960)], 3, 3, "#8a7c64", alpha=.6)
    return bg

def _s27_marks(p, level):
    for k in range(level + 1):
        y = 1080 - k * 150
        p.stroke([(906, y), (968, y)], 5, 4, "#3a3040", taper=(.1, .3))
        p.stroke([(938, y - 10), (948, y - 26), (958, y - 10)], 3, 3, "#3a3040", alpha=.8) if k == level and level > 0 else None
        p.flat(ellipse(985, y - 2, 6, 6), "#c84030")

def _s27_build2(level=0, blink=False, skip=()):
    bg = _memo("s27bg2", _s27_bg).copy(); _s27_marks(bg, level)
    L = (.55, -.45, .45); rd = (-1, -.3, 0); rimc = "#ffd6a0"
    fig = Plane(); hx, hy, r = S27C[level]
    # the stack under him (front of frame, bottom) and the jar from level 2
    st_ = Plane(); n = (2, 4, 6, 8)[level]; base = 1960
    for i in range(n):
        h = 80; book(st_, 540 + ((i * 37) % 50 - 25), base - i * h, 620 - (i * 23) % 60, h, BOOK_COLS[i % 8], L, rd, seed=i, rimc=rimc)
    top = base - n * 80
    # body: the green jumper, chest-up
    tor = spline([(hx - r * .55, hy + r * .78), (hx - r * 1.2, hy + r * 1.05), (hx - r * 1.38, hy + r * 1.9), (hx - r * 1.3, hy + r * 4.4),
                  (hx + r * 1.3, hy + r * 4.4), (hx + r * 1.38, hy + r * 1.9), (hx + r * 1.2, hy + r * 1.05), (hx + r * .55, hy + r * .78)], t=.8)
    bm = form(fig, tor, C.JUMPER, light=L, shade=C.JUMPER_SH, core=.08, grad=.7, rim=rimc, rim_dir=rd, rim_px=12, ink=12, R=160, ao=.5, ao_r=20).full()
    K.knit(fig, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + 5 * r)), "#3a5034", step=int(r * .13), a=.35)
    fig.stroke([(hx - r * .6, hy + r * .86), (hx, hy + r * 1.08), (hx + r * .62, hy + r * .88)], r * .1, r * .1, mix(C.JUMPER, "#000000", .3), clip=bm, taper=(.2, .2))
    form(fig, poly([(hx - r * .32, hy + r * .9), (hx + r * .32, hy + r * .9), (hx, hy + r * 1.25)]), "#e8e4dc", light=L, shade="#9a968e", ink=6, R=6, clip=bm)  # shirt collar
    K.folds(fig, bm, [[(hx - r * 1.0, hy + r * 2.0), (hx - r * .5, hy + r * 2.6)], [(hx + r * .9, hy + r * 2.2), (hx + r * .4, hy + r * 2.8)]], w=r * .2,
            dark="#0a1408", lit="#c0e0a0", a=.45, blur=8, light2=(-1, -.3))
    pose = ("floor", "read", "save", "tall")[level]
    if pose in ("floor", "read"):      # the book held open in both ball hands (closed on the floor beat)
        bx, by = hx, hy + r * 2.0
        if pose == "read":
            for sg in (-1, 1):
                pg = poly([(bx, by - 10), (bx + sg * r * 1.05, by - 40), (bx + sg * r * 1.12, by + r * .85), (bx, by + r * .95)])
                form(fig, pg, "#f6f0e2", light=L, shade="#c8bca4", core=.1, ink=9, R=10)
                for k in range(7):
                    yy = by + 16 + k * r * .11
                    fig.stroke([(bx + sg * 22, yy - 4 * sg * 0), (bx + sg * r * (.92 - .05 * (k % 3)), yy - 30 + k * 2)], 3, 3, "#8a8070", alpha=.6)
            form(fig, poly([(bx - r * 1.14, by + r * .85), (bx + r * 1.14, by + r * .85), (bx + r * 1.1, by + r * .98), (bx - r * 1.1, by + r * .98)]), "#2a4a8a",
                 light=L, shade="#10203a", ink=8, R=4)
        else:
            form(fig, poly([(bx - r * .8, by), (bx + r * .8, by), (bx + r * .85, by + r * .5), (bx - r * .85, by + r * .5)]), "#2a4a8a", light=L, shade="#10203a", ink=9, R=8)
            fig.stroke([(bx - r * .5, by + r * .25), (bx + r * .5, by + r * .25)], 5, 5, "#e8c060")
        for sg in (-1, 1):
            hand = (bx + sg * r * 1.0, by + r * .55)
            K.arm(fig, (hx + sg * r * 1.05, hy + r * 1.35), hand, C.JUMPER, L, r * .3, rim=rimc, rim_dir=rd, ink=11, w=r * .34, bend=.12 * sg)
            D.ball_hand(fig, hand[0], hand[1], r * .3, col=K.SKIN, light=L, shade=K.SKIN_SH, rim=rimc, rim_dir=rd, ink=11, knuckles=3, k_ang=90 - 90 * sg)
        spec = dict(eyes="closed" if blink else "open", lid=.35, brows="calm", mouth="flat" if pose == "floor" else "smile", look=(0, .8), mouth_lat=-30)
    elif pose == "save":         # dropping a coin into the big jar on the books beside him
        jx, jy = 250, top + 30
        coin_jar(fig, jx, jy + 40, 300, 340, L, rd, fill=.55, lid=False, label="GOALS")
        hand = (jx + 40, jy - 360)
        K.arm(fig, (hx - r * 1.1, hy + r * 1.3), hand, C.JUMPER, L, r * .3, rim=rimc, rim_dir=rd, ink=11, w=r * .34, bend=-.2)
        D.ball_hand(fig, hand[0], hand[1], r * .3, col=K.SKIN, light=L, shade=K.SKIN_SH, rim=rimc, rim_dir=rd, ink=11, knuckles=3, k_ang=90)
        K.arm(fig, (hx + r * 1.15, hy + r * 1.3), (hx + r * 1.0, hy + r * 3.2), C.JUMPER, L, r * .3, rim=rimc, rim_dir=rd, ink=11, w=r * .34, bend=-.1)
        spec = dict(eyes="closed" if blink else "open", lid=.3, brows="calm", mouth="smile", look=(-.9, .4), mouth_lat=-30)
    else:                         # standing tall: chin up, new running shoes slung over his shoulder by the laces
        for sg in (-1, 1):
            K.arm(fig, (hx + sg * r * 1.15, hy + r * 1.3), (hx + sg * r * 1.25, hy + r * 3.4), C.JUMPER, L, r * .3, rim=rimc, rim_dir=rd, ink=11, w=r * .34, bend=.08 * sg)
        lx, ly = hx + r * .7, hy + r * .95
        fig.stroke([(lx, ly), (lx - 60, ly + 230)], 6, 6, C.LACE); fig.stroke([(lx, ly), (lx + 70, ly + 260)], 6, 6, C.LACE)
        for (sx_, sy_, ang) in ((lx - 70, ly + 300, 80), (lx + 90, ly + 330, 60)):
            sh_ = spline([(sx_ - 95, sy_ - 40), (sx_ + 60, sy_ - 70), (sx_ + 105, sy_ + 10), (sx_ + 80, sy_ + 66), (sx_ - 95, sy_ + 54)], t=.5)
            form(fig, sh_, "#f4f0ea", light=L, shade="#9a968e", core=.1, rim=rimc, rim_dir=rd, rim_px=5, ink=9, R=20)
            fig.stroke([(sx_ - 92, sy_ + 40), (sx_ + 82, sy_ + 54)], 14, 14, "#e85a2a")
            fig.stroke([(sx_ - 30, sy_ - 40), (sx_ + 40, sy_ - 28)], 6, 6, C.LACE); fig.stroke([(sx_ - 20, sy_ - 22), (sx_ + 46, sy_ - 10)], 6, 6, C.LACE)
            fig.stroke([(sx_ - 60, sy_ + 10), (sx_ - 10, sy_ - 6), (sx_ + 50, sy_ + 14)], 5, 4, "#3a7ab0")
        coin_jar(st_, 840 - 600 + 30, top + 10, 260, 300, L, rd, fill=.95, lid=True, label="GOALS")
        spec = dict(eyes="closed" if blink else "open", lid=.2, brows="up", mouth="smile", look=(.3, -.5), mouth_lat=-30)
    C.hero_head(fig, hx, hy, r, 12, -10 if pose == "tall" else 8, spec, L, rd, ink=12, rim=rimc)
    D.silhouette_rim(fig, (-1, -.3), rimc, width=11, k=.75)
    occl = np.clip(fig.a + st_.a, 0, 1)
    Lp = dict(sun=(200, 520), glow=[(200, 520, 200, (1, .9, .7), .7, 1.3), (200, 520, 600, (1, .74, .5), .28)], haze=[(0, 1000, "#f0c890", .05)],
              motes=dict(box=(60, 100, 1020, 1300), n=40, seed=27, col="#ffe6c0"), bloom=(.8, .38, (1, .84, .62)), vig=.22)
    layers = [(bg, dict(blur=2.6))]
    if "fig" not in skip: layers += [(fig, {}), (st_, {})]
    return layers, Lp, occl, dict(fig=fig)

def _s27_states2():
    g = {"lv%d" % k: dict(level=k) for k in range(4)}
    g.update({"lv%db" % k: dict(level=k, blink=True) for k in range(4)})
    return step_states("s27c", _s27_build2, g, deps=(_s27_build2, _s27_bg, _s27_marks, coin_jar, book, step_states), v=1, median=S27_MED)

def shot27(c, f, st):
    S = _s27_states2(); he = st["actors"].get("hero", {})
    lv = {"s27_hero_stack_floor": 0, "s27_hero_stack_read": 1, "s27_hero_stack_save": 2, "s27_hero_stack_tall": 3}.get(he.get("drawing"), 0)
    st2 = dict(st); st2["camera"] = dict(st.get("camera") or {}); st2["camera"]["pan_y"] = 0.0    # the rise is drawn (new drawings), not panned
    dy = float(he.get("dy", 0) or 0)
    with cam(c, st2):
        C.put(c, S["lv%d%s" % (lv, "b" if he.get("blink") else "")], dy=dy)
        cf = he.get("coin.fall")
        if lv == 2 and cf is not None and 0 < float(cf) < 1:      # the coin drops from his hand into the jar
            t = float(cf); x = 290; y0 = S27C[2][1] - 140; y = y0 + 260 * t * t
            pnt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.95, .75, .25, 1)); ink = skia.Paint(AntiAlias=True, Color=skia.Color4f(.12, .08, .06, 1))
            c.drawOval(skia.Rect(x - 26, y - 14, x + 26, y + 14), ink); c.drawOval(skia.Rect(x - 21, y - 10, x + 21, y + 10), pnt)

# ====================================================================== SHOT 28: 15's camera: behind/below the hero on the stack, three rust claws clamp his ankle
S28_FEET = {"L": (372, 830), "R": (708, 830)}       # the shoe heels on the stack top, from behind and below
S28_PIVOT = (540, 1340)          # the stack turns about its base
S28_HEADS = dict(friend=(225, 1120, 118, 20), uncle=(540, 1210, 124, 0), aunt=(855, 1120, 118, -20))
S28_CLAWS = {   # name: (shoulder beside the head, target, open-side) -- each arm traceable to its owner's head; the outer two cross in an X
    "friend": ((335, 1255), (712, 800), 1),
    "uncle": ((470, 1330), (402, 700), -1),
    "aunt": ((745, 1255), (368, 800), -1),
}

def back_hero(p, arms=None, L=(.3, .6, .6), rd=(0, -1, 0), rimc="#ffe0b0"):
    """the hero from behind and below, spread on the stack top like 15's crab: legs apart to the shoe heels, arms out and up
    against the wall. arms None = spread and gripping; else 0..1 windmilling (a: left up, b: right up)"""
    hx, hy, r = 540, 215, 108
    for sg, ft in ((-1, S28_FEET["L"]), (1, S28_FEET["R"])):
        hip = (hx + sg * 60, hy + r * 3.1); ank = (ft[0], ft[1] - 40)
        dxl, dyl = ank[0] - hip[0], ank[1] - hip[1]; nl = math.hypot(dxl, dyl); nx, ny = -dyl / nl, dxl / nl
        leg = spline([(hip[0] + nx * 60, hip[1] + ny * 60), (ank[0] + nx * 46, ank[1] + ny * 46), (ank[0] - nx * 46, ank[1] - ny * 46), (hip[0] - nx * 60, hip[1] - ny * 60)], t=.25)
        lm = form(p, leg, "#3a4a6a", light=L, shade="#141c2c", core=.05, grad=.6, rim=rimc, rim_dir=rd, rim_px=6, ink=11, R=30).full()
        K.folds(p, lm, [[(ank[0] - 24, ank[1] - 70), (ank[0] + 22, ank[1] - 58)], [(hip[0] - 14, hip[1] + 60), (hip[0] + 22, hip[1] + 84)],
                        [(ank[0] - 20, ank[1] - 20), (ank[0] + 24, ank[1] - 14)]], w=18, dark="#0a0e18", lit="#8aa0c8", a=.5, blur=5)
        p.stroke([(hip[0] + sg * 40, hip[1] + 10), (ank[0] + sg * 38, ank[1] - 10)], 3, 3, "#e8c890", alpha=.5, clip=lm)       # outseam
        heel = spline([(ft[0] - 54, ft[1] - 44), (ft[0] + 54, ft[1] - 44), (ft[0] + 60, ft[1]), (ft[0] - 60, ft[1])], t=.5)
        form(p, heel, "#e85a2a", light=L, shade="#6a1a0a", core=.1, rim=rimc, rim_dir=rd, rim_px=4, spec=(.3, 10), ink=9, R=14)
        sole = spline([(ft[0] - 64, ft[1] - 4), (ft[0] + 64, ft[1] - 4), (ft[0] + 58, ft[1] + 22), (ft[0] - 58, ft[1] + 22)], t=.5)
        form(p, sole, "#f4f0ea", light=L, shade="#9a968e", core=.1, ink=8, R=8)
        for j in range(5): p.stroke([(ft[0] - 46 + j * 23, ft[1] + 14), (ft[0] - 38 + j * 23, ft[1] + 20)], 3, 3, "#8a8680")
        p.stroke([(ft[0] - 18, ft[1] - 40), (ft[0] + 18, ft[1] - 40)], 7, 7, C.LACE)
    tor = spline([(hx - r * .6, hy + r * .78), (hx - r * 1.15, hy + r * 1.0), (hx - r * 1.35, hy + r * 2.2), (hx - r * 1.3, hy + r * 3.45),
                  (hx + r * 1.3, hy + r * 3.45), (hx + r * 1.35, hy + r * 2.2), (hx + r * 1.15, hy + r * 1.0), (hx + r * .6, hy + r * .78)], t=.8)
    bm = form(p, tor, C.JUMPER, light=L, shade=C.JUMPER_SH, core=.05, grad=.7, rim=rimc, rim_dir=rd, rim_px=10, ink=11, R=120, ao=.4, ao_r=16).full()
    K.knit(p, bm, (hx - 2 * r, hy, hx + 2 * r, hy + 4 * r), "#3a5034", step=22, a=.3)
    K.folds(p, bm, [[(hx - r * .9, hy + r * 2.6), (hx - r * .3, hy + r * 3.1)], [(hx + r * .9, hy + r * 2.4), (hx + r * .4, hy + r * 3.0)]], w=26,
            dark="#0a1408", lit="#c0e0a0", a=.45, blur=8, light2=(0, -1))
    p.stroke([(hx - r * 1.25, hy + r * 3.28), (hx + r * 1.25, hy + r * 3.28)], r * .12, r * .12, mix(C.JUMPER, "#000000", .25), clip=bm, taper=(0, 0))
    shl, shr = (hx - r * 1.0, hy + r * 1.2), (hx + r * 1.0, hy + r * 1.2)
    if arms is None:      # spread, ball hands flat on the wall above him
        hands = [(hx - r * 2.6, hy - r * .2), (hx + r * 2.6, hy - r * .4)]; bends = [-.2, .2]
    else:
        t = arms
        hands = [(hx - r * (2.5 - .4 * t), hy + r * (-.8 + 2.6 * t)), (hx + r * (2.1 + .4 * t), hy + r * (1.8 - 2.6 * t))]; bends = [-.3 + .6 * t, .3 - .6 * t]
    for sh, hd, bd in ((shl, hands[0], bends[0]), (shr, hands[1], bends[1])):
        K.arm(p, sh, hd, C.JUMPER, L, r * .32, rim=rimc, rim_dir=rd, ink=10, w=r * .44, bend=bd)
    K.head(p, hx, hy, r, 180, 6, light=L, rim=rimc, rim_dir=rd, ink=11, spec=dict(eyes="open"), face=False)
    K.paint_hair(p, hx, hy, r, 180, 6, C.HERO_HAIR, K.hair_region(36, -10, -62, 14), L, rim=rimc, rim_dir=rd, ink=9, vol=1.06, locks=7, seed=7)

def doubters_below(p, mouth="flat", L=(-.2, -.7, .7), rd=(0, -1, 0), rimc="#ffd8b0"):
    """the three from above-behind, faces turned up at the lens (deadpan); stalks on the uncle and the aunt; dressed"""
    up = dict(eyes="open", lid=.55, tilt=0, brows="calm", mouth="flat", look=(0, -.6), mouth_lat=-30)
    for name in ("friend", "aunt", "uncle"):
        hx, hy, r, yaw = S28_HEADS[name]
        sp = dict(up, mouth=mouth if name == "aunt" else "flat")
        p.multiply(ellipse(hx, hy + r * 4.7, r * 1.7, r * .45), (.35, .3, .35), alpha=.8, blur=18)      # contact shadow on the rug
        dressed(p, name, hx, hy, r, yaw, -18, sp, L, rd, rimc, ink=11, bottom=4.6, stalk=(1.0 if name in ("uncle", "aunt") else 0),
                stalk_kw=dict(look=(0, -.8), lid=.55, length=.95, spread=26))

def s28_claw(p, who, t, L=(-.2, -.7, .7), rd=(0, -1, 0)):
    """the doubter's sleeve and rust claw: t 0 = reaching (open, 90 px short of the target), 1 = clamped on it"""
    if who not in S28_CLAWS: return
    sh, tg, side = S28_CLAWS[who]; col, shd = S22_CLOTH[who]
    dx, dy = tg[0] - sh[0], tg[1] - sh[1]; n = math.hypot(dx, dy); d = (dx / n, dy / n)
    tgt = (tg[0] - d[0] * 90 * (1 - t), tg[1] - d[1] * 90 * (1 - t))
    size = 140; wrist = (tgt[0] - d[0] * size * .85, tgt[1] - d[1] * size * .85)
    C.sleeve(p, sh, wrist, col, shd, L, rd, w=40, bend=.06 * side, ink=11)
    C.rust_claw(p, wrist, (d[0], d[1], .05), size=size, open_=28 * (1 - t) + 3, up=(-d[1] * side, d[0] * side, 0), L=L, rd=rd, ink=10, k=1.1)

def _s28_place():
    bg = Plane("#2a2420"); L = (.3, -.5, .6)
    room_wall(bg, -60, 1980, rows_at=(90, 330, 750, 990))
    bg.flat(ellipse(540, -20, 640, 260), "#ffe8c0", alpha=.5, blur=80)          # the ring of light from above
    # the stack under him: hardbacks seen from below-behind (spines, page edges), widening toward the lens
    st_ = Plane(); y = 845; r_ = np.random.default_rng(11); i = 0
    while y < 1500:
        h = 58 + (i * 7) % 14 + (y - 845) * .03; w = 440 + (y - 845) * .25
        book(st_, 540 + r_.uniform(-14, 14), y + h, w - (i * 19) % 40, h, BOOK_COLS[i % 8], L, (0, -1, 0), seed=i, rimc="#ffe0b0"); y += h; i += 1
    st_.multiply(poly([(200, 900), (880, 900), (880, 1500), (200, 1500)]), (.55, .5, .55), alpha=.8, blur=80)
    fl = poly([(-40, 1480), (1120, 1480), (1120, 1960), (-40, 1960)])
    fm = form(bg, fl, ROOM["floor"], light=(0, -.3, 1), shade="#24140c", core=-.3, ink=0, R=60).full()
    for x in np.arange(-200, 1300, 90): bg.stroke([(540 + (x - 540) * .7, 1480), (x, 1960)], 3, 3, "#2a1810", alpha=.7, clip=fm, taper=(0, 0))
    rug = poly([(60, 1540), (1020, 1540), (1080, 1960), (0, 1960)])
    rm = form(bg, rug, ROOM["rug"], light=(0, -.3, 1), shade="#3a1414", core=-.2, ink=8, R=30).full()
    bg.stroke([(100, 1580), (980, 1580), (1030, 1940), (50, 1940), (100, 1580)], 10, 10, ROOM["rug2"], alpha=.85, clip=rm, taper=(0, 0))
    for k in range(-4, 5):
        cx_, cy_ = 540 + k * 120, 1760
        bg.flat(poly([(cx_, cy_ - 60), (cx_ + 40, cy_), (cx_, cy_ + 60), (cx_ - 40, cy_)]), ROOM["rug2"], alpha=.6, clip=rm)
    return bg, st_

def _s28_build(hero="top", arms=0.0, claws=None, mouth="flat", skip=()):
    claws = claws or {}
    bg, st_ = _memo("room28", _s28_place); bg = bg.copy()
    fig = Plane(); fig.ink_k = 1.0
    fig.rgb[:] = st_.rgb; fig.a[:] = st_.a
    back_hero(fig, arms=None if hero == "top" else arms)
    D.silhouette_rim(fig, (0, -1), "#ffe0b0", width=10, k=.7)
    sh_a = cv2.warpAffine(cv2.GaussianBlur(fig.a, (0, 0), 18), np.float32([[1.04, 0, 30], [0, 1.04, 40]]), (W, H))
    bg.rgb *= (1 - sh_a[..., None] * .45)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    bg.rgb = np.clip(bg.rgb + np.array(D.C("#5a3a1a"), np.float32) * (np.exp(-((xx - 1150) ** 2 + (yy - 500) ** 2) / 500 ** 2) * .6)[..., None], 0, 1)
    dbt = Plane(); doubters_below(dbt, mouth=mouth); D.silhouette_rim(dbt, (0, -1), "#ffd8b0", width=8, k=.5)
    cl = {}
    for who in ("friend", "uncle", "aunt"):
        q = Plane(); s28_claw(q, who, claws.get(who, 0.0)); cl[who] = q
    occl = np.clip(fig.a + dbt.a, 0, 1)
    Lp = dict(sun=(540, 40), glow=[(540, 40, 300, (1, .9, .72), .55, 1.4)], haze=[(0, 500, "#f0d0a0", .06)],
              motes=dict(box=(100, 0, 1000, 900), n=40, seed=28, col="#ffe6c0"), bloom=(.8, .35, (1, .84, .62)), vig=.25)
    layers = [(bg, dict(blur=1.2))]
    if "fig" not in skip: layers.append((fig, {}))
    if "dbt" not in skip: layers.append((dbt, {}))
    for who in ("uncle", "friend", "aunt"):
        if "claws" not in skip: layers.append((cl[who], {}))
    pl = dict(fig=fig, dbt=dbt, **{"c_" + w: q for w, q in cl.items()})
    return layers, Lp, occl, pl

S28_N = 4
S28_MOUTH = (770, 1110, 960, 1240)
def _s28_states():
    def make():
        jobs = []
        for k in range(0, S28_N + 1):
            t = k / S28_N; ex = {"c_%s_%d" % (w, k): ("c_" + w, None) for w in ("friend", "uncle", "aunt")}
            kw = dict(claws={w: t for w in ("friend", "uncle", "aunt")})
            if k == 0: ex.update({"full0": "full", "hero_top": ("fig", None), "dbt": ("dbt", None)})
            if k <= S28_N:
                kw.update(hero="wm", arms=k / S28_N); ex["hero_wm%d" % k] = ("fig", None)
                if k == 0: kw["hero"] = "top"; ex.pop("hero_wm0"); 
            jobs.append((kw, ex))
        jobs.append((dict(hero="wm", arms=0.0), {"hero_wm0": ("fig", None)}))
        for mo in ("talk", "o", "open"):
            jobs.append((dict(mouth=mo), {"m_" + mo: ("dbt", S28_MOUTH)}))
        jobs.append((dict(skip=("fig", "dbt", "claws")), {"plate": "full"}))
        return bake(_s28_build, jobs, front={"fig": ["dbt", "c_friend", "c_uncle", "c_aunt"], "dbt": ["c_friend", "c_uncle", "c_aunt"], "c_uncle": ["c_friend", "c_aunt"], "c_friend": ["c_aunt"]})
    return C.kept("s28", make, deps=(back_hero, doubters_below, s28_claw, _s28_place, _s28_build, _s28_states, bake, room_wall, book, dressed), v=2)

def shot28(c, f, st):
    S = _s28_states(); A = st["actors"]; he = A.get("hero", {}); db = A.get("doubters3", {})
    with cam(c, st):
        C.put(c, S["plate"])
        rot = float(he.get("stack.rot", 0) or 0); hdy = float(he.get("dy", 0) or 0)
        if he.get("drawing") == "s28_hero_windmill_back":
            ab = chan(he, "arms", "s28_arms_a", "s28_arms_b"); key = "hero_wm%d" % qgrid(ab, S28_N, 0, S28_N)
        else: key = "hero_top"
        C.put_rot(c, S[key], rot, S28_PIVOT[0], S28_PIVOT[1], dy=hdy)
        ddy = float(db.get("dy", 0) or 0)
        def claw(w):
            t = chan(db, "claw_" + w, "s28_claw_%s_reach" % w, "s28_claw_%s_clamp" % w)
            C.put(c, S["c_%s_%d" % (w, qgrid(t, S28_N, 0, S28_N))], dy=ddy)
        C.put(c, S["dbt"], dy=ddy)
        if db.get("mouth") in ("talk", "o", "open"): C.put(c, S["m_" + db["mouth"]], dy=ddy)
        claw("uncle"); claw("friend"); claw("aunt")
    C.put_pop(c, _speech(28), 1.0, 820, 930)


# ====================================================================== SHOT 30: crane up and back: the living room is the floor of a giant bucket
def _s30_cam(zs=1.0, piv=(540.0, 860.0)):
    """zs, piv: the same picture zoomed by zs about the screen point piv, rendered sharp (focal length, not pixels)"""
    import shots_B as SB
    return K.Cam((0.0, SB.HB + 9.0, -11.5), (0.0, 13.0, 9.0), f=318 * zs, cx=piv[0] + zs * (540 - piv[0]), cy=piv[1] + zs * (770 - piv[1]))

def _s30_build(skip=(), zs=1.0, piv=(540.0, 860.0)):
    import shots_B as SB, bucket_kit as BK
    cam = _s30_cam(zs, piv)
    mk_set = lambda: SB.bucket_set(cam, (540, 60), "rose", caustic=.0, bail=False, gulls=True, low_dark=.35, refl_k=.0, light_dir=(.1, .9, -.4))
    S = _memo("s30set", mk_set) if zs == 1.0 else mk_set()
    WYv = 21.0      # the room's floor raised inside the bucket (nearer the lens, so the room reads); it hides the wall below it
    room = Plane()
    Lr = cam.light((.2, 1, -.4))
    def P(x, y, z): return cam.pt((x, y, z))
    # the floor (boards) clipped to the bucket's floor circle, a rug, a sofa, a lamp, a coffee table: one little living room
    fl = poly([P(14.9 * math.sin(a), WYv, 14.9 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 90)])
    fm = form(room, fl, ROOM["floor"], light=Lr, shade="#24140c", core=-.4, ink=6, R=80).full()
    for x in np.arange(-15, 15, 1.1):
        room.stroke([P(x, WYv, -15), P(x, WYv, 15)], 3, 2, "#2a1810", alpha=.7, clip=fm, taper=(0, 0))
    rug = poly([P(6.2 * math.sin(a), WYv + .02, -4.5 + 4.6 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 60)])
    rm = form(room, rug, ROOM["rug"], light=Lr, shade="#3a1414", core=-.2, ink=4, R=30).full()
    room.stroke([P(5.4 * math.sin(a), WYv + .03, -4.5 + 3.9 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 60)], 5, 4, ROOM["rug2"], alpha=.8, clip=rm, taper=(0, 0))
    def box(c0, c1, col, shd):   # an axis box (x0,y0,z0)-(x1,y1,z1): draw its top and the faces toward the camera
        (x0, y0, z0), (x1, y1, z1) = c0, c1
        form(room, poly([P(x0, y0, z0), P(x1, y0, z0), P(x1, y1, z0), P(x0, y1, z0)]), shd, light=Lr, shade=mix(shd, "#000000", .5), core=.1, ink=4, R=8)
        form(room, poly([P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)]), col, light=Lr, shade=shd, core=-.2, ink=4, R=8)
    box((-10.5, WYv, -7.0), (-8.0, WYv + 1.3, -.5), "#8a4450", "#4a1a24")             # the sofa along the left wall: seat
    box((-11.6, WYv, -7.0), (-10.4, WYv + 2.8, -.5), "#9a5060", "#4a1a24")            # its back
    for zc in (-7.0, -1.0): box((-11.6, WYv, zc - .5), (-8.0, WYv + 2.0, zc + .5), "#9a5060", "#4a1a24")   # arms
    for k_, col_ in enumerate(("#d8a448", "#4a7aa8")):                                 # cushions
        zz = -5.4 + k_ * 2.6; box((-10.2, WYv + 1.3, zz), (-9.0, WYv + 2.4, zz + 1.8), col_, mix(col_, "#000000", .5))
    # the dinner table (22's table) on the right: round top, four chairs, plates and the teapot
    tcx, tcz, tr = 7.4, 1.5, 2.3
    for a_ in (0, 90, 180, 270):
        cx_, cz_ = tcx + 3.0 * math.sin(math.radians(a_)), tcz + 3.0 * math.cos(math.radians(a_))
        box((cx_ - .8, WYv, cz_ - .8), (cx_ + .8, WYv + 1.4, cz_ + .8), "#6a4428", "#3a2414")
    form(room, poly([P(tcx + tr * math.sin(a), WYv + 2.2, tcz + tr * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 60)]), "#a8743a", light=Lr, shade="#4a2a14",
         core=-.2, ink=4, R=20)
    for a_ in (45, 135, 225, 315):
        q = P(tcx + 1.5 * math.sin(math.radians(a_)), WYv + 2.25, tcz + 1.5 * math.cos(math.radians(a_)))
        form(room, ellipse(q[0], q[1], cam.rad((tcx, WYv + 2.2, tcz), .55), cam.rad((tcx, WYv + 2.2, tcz), .4)), "#f4f0e8", light=Lr, shade="#b8b0a0", ink=2, R=4)
    q = P(tcx, WYv + 2.6, tcz); form(room, ellipse(q[0], q[1], cam.rad((tcx, WYv + 2.6, tcz), .5), cam.rad((tcx, WYv + 2.6, tcz), .45)), "#c84a3a", light=Lr, shade="#5a1a10", ink=2, R=4)
    box((-1.6, WYv, -2.4), (1.6, WYv + .9, -1.0), "#6a4428", "#3a2414")                 # coffee table on the rug
    room.stroke([P(-6.5, WYv, 10.5), P(-6.5, WYv + 5.5, 10.5)], 3, 3, "#2a2020")       # floor lamp, lit
    q = P(-6.5, WYv + 5.7, 10.5); rr0 = cam.rad((-6.5, WYv + 5.7, 10.5), 1.0)
    room.flat(ellipse(q[0], q[1] + rr0, rr0 * 4, rr0 * 3), "#ffd890", alpha=.35, blur=20)
    form(room, ellipse(q[0], q[1], rr0, rr0 * .7), "#f8e0b0", light=(0, 0, 1), shade="#e8b070", ink=3, R=6)
    # the book tower up the far wall to near the rim, the hero on top (small, but a person: hair, arms, legs)
    tx, tz = 3.2, 12.6
    for i, y in enumerate(np.arange(WYv, 27.5, .55)):
        w = 1.25 - (i % 3) * .1
        form(room, poly([P(tx - w, y, tz), P(tx + w, y, tz), P(tx + w, y + .55, tz), P(tx - w, y + .55, tz)]), BOOK_COLS[i % 8], light=Lr, shade="#100808", core=.1, ink=2, R=3)
        room.stroke([P(tx - w * .7, y + .27, tz - .01), P(tx + w * .7, y + .27, tz - .01)], 1.5, 1.5, "#e8c060", alpha=.6)
    fig = Plane()
    def person(x, y, z, sc, col, shd, head_fn, yaw, pitch, arms_up=False, spec=None):
        q0 = P(x, y, z); rr = cam.rad((x, y + 2.0 * sc, z), .62 * sc)
        qh0 = P(x, y + 2.25 * sc, z)
        if not (-3 * rr < qh0[0] < W + 3 * rr and -3 * rr < qh0[1] < H + 3 * rr): return      # off the zoomed frame (empty hair masks crash)
        for sg in (-1, 1):   # legs
            fig.stroke([P(x + sg * .25 * sc, y + .9 * sc, z), P(x + sg * .35 * sc, y, z)], rr * .55, rr * .5, "#2a2a3a")
        form(fig, poly([P(x - .55 * sc, y + .8 * sc, z), P(x + .55 * sc, y + .8 * sc, z), P(x + .6 * sc, y + 1.75 * sc, z), P(x - .6 * sc, y + 1.75 * sc, z)]),
             col, light=Lr, shade=shd, core=.1, ink=2.5, R=4)
        for sg in (-1, 1):   # arms
            end = (x + sg * .9 * sc, y + (2.9 if arms_up else .9) * sc, z)
            fig.stroke([P(x + sg * .5 * sc, y + 1.6 * sc, z), P(*end)], rr * .45, rr * .4, col)
            qe = P(*end); fig.flat(ellipse(qe[0], qe[1], rr * .32, rr * .32), K.SKIN)
        qh = P(x, y + 2.25 * sc, z)
        try:
            head_fn(fig, qh[0], qh[1], rr, yaw, pitch, spec or dict(eyes="open", lid=.5, mouth="flat", look=(0, -.6), mouth_lat=-30), Lr, (0, -1, 0), ink=2.5, rim="#ffe0b0")
        except ValueError:      # the head's hair falls outside the zoomed frame (paint_hair finds an empty mask): its visible part is skipped
            pass
    person(tx, 27.5, tz, .9, C.JUMPER, C.JUMPER_SH, C.hero_head, 0, -10, arms_up=True, spec=dict(eyes="open", lid=.2, mouth="smile", look=(0, -.6), mouth_lat=-30))
    for (x, z, name, yw) in ((-2.4, -5.2, "friend", 20), (0, -6.4, "uncle", 0), (2.4, -5.0, "aunt", -20)):      # faces tipped up at the lens (deadpan, as in 28)
        col, shd = S22_CLOTH[name]
        person(x, WYv, z, 1.5, col, shd, C.HEADS[name], yw, -40, spec=dict(eyes="open", lid=.55, brows="calm", mouth="flat", look=(0, -.5), mouth_lat=-30))
        if name in ("uncle", "aunt"):
            qh = P(x, WYv + 3.3, z)
            if -200 < qh[0] < W + 200 and -200 < qh[1] < H + 200: C.stalks(fig, qh[0], qh[1], cam.rad((x, WYv + 3.3, z), .93), yw, -40, grow=1.0, ink=2, length=.9, spread=26, bulb=.3)
        q = P(x, WYv, z); fig.multiply(ellipse(q[0], q[1], 30, 12), (.4, .35, .4), alpha=.7, blur=6)
    # below the near rim: the bucket's outside and the pier boards (not sky)
    out = Plane(); B = S["B"]
    yy = np.arange(H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    below = (B.sky & (B.d[..., 1] < -.55)).astype(np.float32)
    below = cv2.GaussianBlur(below, (0, 0), 1.2)
    ramp = np.clip((yy - 1300) / 600, 0, 1)
    col = (1 - ramp)[..., None] * np.array(D.C("#5a4e62"), np.float32) + ramp[..., None] * np.array(D.C("#2a2230"), np.float32)
    out.rgb = col * below[..., None]; out.a = below
    rr_ = np.random.default_rng(30)
    for x in np.arange(-60, 1140, 70):
        out.stroke([(x, 1300), (x + (x - 540) * .3, 1960)], 3, 3, "#1a1420", alpha=.6, clip=below, taper=(0, 0))
        out.add(poly([(x + 6, 1300), (x + 64, 1300), (x + 64 + (x + 64 - 540) * .3, 1960), (x + 6 + (x + 6 - 540) * .3, 1960)]),
                ("#6a5a70", "#4a3e52", "#5a4a5e")[int(x) % 3], alpha=.35, clip=below)
        for g_ in range(5):     # wood grain
            gx = x + rr_.uniform(10, 60); gy = rr_.uniform(1300, 1900)
            out.stroke([(gx + (gx - 540) * .3 * (gy - 1300) / 660, gy), (gx + (gx - 540) * .3 * (gy + 120 - 1300) / 660 + rr_.uniform(-4, 4), gy + 120)],
                       2, 1, "#2a2030", alpha=.5, clip=below)
    out.add(ellipse(540, 1330, 620, 90), "#100a14", alpha=.7, blur=40, clip=below)        # the bucket's own shadow at its foot
    layers = []
    for pl_, kw in S["bg"]:
        if pl_ is S["water"]: layers.append((room, dict(blur=.4))); continue
        layers.append((pl_, kw))
        if pl_ is S["sky"]: layers.append((out, {}))
    if "fig" not in skip: layers.append((fig, {}))
    occl = np.clip(room.a + fig.a, 0, 1)
    Lp = dict(sun=tuple(S["sun_s"]), glow=[(S["sun_s"][0], S["sun_s"][1], 260, (1, .86, .72), .6, 1.4)], rays=dict(mask=S["light_mask_fn"](occl), k=.4, length=.6),
              motes=dict(box=(100, 300, 1000, 1500), n=30, seed=30), bloom=(.8, .35, (1, .84, .66)), vig=.2)
    marks = {n: [(tuple(map(float, q)), float(r)) for q, r in BK.mark_screen(cam, n)] for n in ("I", "II", "slide_a", "slide_b")}
    return layers, Lp, occl, dict(fig=fig, marks=marks)

S30_C0, S30_C1, S30_Z0, S30_HOLD = 2837, 2887, 5.0, 1.07     # the crane-out: from the room (people at shot 29's size) to the bucket, 50 f eased, then held
def _s30_room_pt():
    return tuple(float(v) for v in _s30_cam().pt((0.0, 22.5, -5.5)))     # the doubters on the rug, scale-1 screen point

def _s30_zoom(f):
    t = min(1.0, max(0.0, (f - S30_C0) / (S30_C1 - S30_C0))); e = t * t * (3 - 2 * t)
    e = e * e * (3 - 2 * e)                                                # a long ease in and out
    zs = math.exp(math.log(S30_Z0) + (math.log(S30_HOLD) - math.log(S30_Z0)) * e)
    rp = _s30_room_pt(); piv = (rp[0] + (540 - rp[0]) * e, rp[1] + (860 - rp[1]) * e)
    return zs, piv

def _s30_states():
    def make():
        ly, Lp, oc, pl = _s30_build(); img, prm = C.finish(ly, Lp, occl=oc)       # the grade is measured on the wide and fixed
        out = {"full": C.rgba8(img)}
        json.dump(pl["marks"], open(os.path.join(C.CACHE, "s30_marks.json"), "w"))
        for f in range(S30_C0, S30_C1):
            zs, piv = _s30_zoom(f)
            ly, Lp, oc, _ = _s30_build(zs=zs, piv=piv); img, _ = C.finish(ly, Lp, prm, occl=oc)
            out["z%d" % f] = C.rgba8(img); print("s30 crane", f, round(zs, 3), flush=True)
        return out
    return C.kept("s30", make, deps=(_s30_cam, _s30_build, _s30_states, _s30_zoom, _s30_room_pt), v=3)

def shot30(c, f, st):
    import bucket_kit as BK
    S = _s30_states()
    mk = json.load(open(os.path.join(C.CACHE, "s30_marks.json")))
    mk = {n: [(tuple(q), r) for q, r in v] for n, v in mk.items()}
    zs, piv = _s30_zoom(f)
    c.save(); c.translate(piv[0], piv[1]); c.scale(zs, zs); c.translate(-piv[0], -piv[1])     # marks (and the held wide) in the scale-1 frame
    if S30_C0 <= f < S30_C1:
        c.restore(); C.put(c, S["z%d" % f]); c.save(); c.translate(piv[0], piv[1]); c.scale(zs, zs); c.translate(-piv[0], -piv[1])
    else:
        C.put(c, S["full"])
    wk = (S30_HOLD / zs) ** .75          # gouge widths grow gently with the zoom, not 5x (fat bars on the close frames)
    BK.draw_marks(c, {n: v for n, v in mk.items() if n.startswith("slide")}, scale=1.2 * wk)
    # the tallies as thick bright gouges on the lit wall right of the stack: I, then II (critic: ~120 px tall at the wide)
    def stroke(x, y0, y1, k):
        return [((x + 1.5 * math.sin(i * .9 + k), y0 + (y1 - y0) * i / 11), 2.6) for i in range(12)]
    big = {"I": stroke(600, 560, 672, 0), "II": stroke(648, 562, 674, 1), "II_b": stroke(674, 564, 676, 2)}
    BK.draw_marks(c, big, scale=1.7 * wk)
    c.restore()


# ====================================================================== shared: the doubters dressed chest-up (costume detail, not beans)
def dressed(p, name, hx, hy, r, yaw, pitch, spec, L, rd, rimc="#ffd8b0", ink=12, bottom=6.5, head=True, stalk=0.0, stalk_kw=None, w=1.0):
    """chest-up body in its own costume: friend hoodie (hood, drawstrings, badge, pocket), uncle coat (lapels, shirt collar,
    buttons, pocket flap), aunt top under a knit shawl with a fringe. Returns the body mask."""
    col, shd = S22_CLOTH[name]; lat = 1 if yaw >= 0 else -1
    if name == "friend":   # hood bunched behind the neck
        form(p, ellipse(hx - lat * r * .2, hy + r * .78, r * 1.05, r * .42, -6 * lat), mix(C.HOOD, "#000000", .18), light=L, shade="#24121c", core=.15,
             rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=40)
    bm, tor = C.torso(p, hx, hy, r, col, shd, L, rd, ink=ink, bottom=bottom, w=w, rim_px=12, R=260, yaw_off=.12 * lat)
    K.mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), 1920), mix(shd, col, .4), n=10, r=(40, 110), a=.22, seed=len(name))
    fx = hx + lat * r * .18          # the front centre line turns with the head
    if name == "friend":
        for sg in (-1, 1):
            p.stroke([(hx + sg * r * .45, hy + r * .92), (hx + sg * r * .9, hy + r * 1.45), (hx + sg * r * 1.18, hy + r * 1.95)], 4, 4, "#2a1018", alpha=.7, clip=bm, taper=(0, 0))
        p.stroke([(hx - r * .62, hy + r * .86), (fx, hy + r * 1.06), (hx + r * .7, hy + r * .9)], r * .1, r * .1, mix(C.HOOD, "#000000", .3), clip=bm, taper=(.2, .2))
        for sg, x in [(-1, fx - r * .16), (1, fx + r * .16)]:
            p.stroke([(x, hy + r * 1.05), (x + sg * 6, hy + r * 1.85)], 7, 7, "#e8dcd0", clip=bm)
            form(p, ellipse(x + sg * 6, hy + r * 1.9, 8, 13), "#b8b0a8", light=L, shade="#6a6460", spec=(.5, 4), ink=3, R=4, clip=bm)
        bx, by = fx + lat * r * .6, hy + r * 1.7
        form(p, ellipse(bx, by, r * .2, r * .2), "#e8dccc", light=L, shade="#9a8c80", core=.1, ink=4, R=10, clip=bm)
        p.stroke([(bx - r * .13, by + 4), (bx - r * .06, by - 6), (bx + r * .02, by + 4), (bx + r * .1, by - 6)], 5, 5, C.HOOD, clip=bm)
        pk = spline([(fx - r * .75, hy + r * 2.95), (fx + r * .8, hy + r * 2.9), (fx + r * .95, hy + r * 3.65), (fx - r * .9, hy + r * 3.7)], t=.3)
        form(p, pk, mix(C.HOOD, "#000000", .05), light=L, shade=C.HOOD_SH, core=.1, ink=7, R=30, clip=bm)
        K.folds(p, bm, [[(hx - r * .9, hy + r * 1.8), (hx - r * .5, hy + r * 2.3)], [(hx + r * .1, hy + r * 2.3), (hx + r * .45, hy + r * 2.65)],
                        [(hx - r * 1.1, hy + r * 3.9), (hx - r * .7, hy + r * 4.2)], [(hx + r * .2, hy + r * 4.4), (hx + r * .6, hy + r * 4.8)]],
                w=r * .2, dark="#140810", lit="#e8b0c0", a=.5, blur=10, light2=(1, -.3))
    elif name == "uncle":
        # shirt V and collar, the coat's lapels folded back, three buttons, a breast pocket with a pen
        form(p, poly([(fx - r * .42, hy + r * .9), (fx + r * .42, hy + r * .9), (fx, hy + r * 2.2)]), "#d8d0c0", light=L, shade="#8a8270", core=.1, ink=6, R=10, clip=bm)
        p.stroke([(fx - r * .05, hy + r * 1.05), (fx, hy + r * 2.0)], 9, 6, "#5a2a2a", clip=bm)                              # a tie
        for sg in (-1, 1):
            lap = poly([(fx + sg * r * .45, hy + r * .86), (fx + sg * r * .9, hy + r * 1.1), (fx + sg * r * .62, hy + r * 1.6), (fx + sg * r * .1, hy + r * 2.35)])
            form(p, lap, mix(C.COAT, "#ffffff", .08), light=L, shade=C.COAT_SH, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=8, R=14, clip=bm)
            p.stroke([(fx + sg * r * .1, hy + r * 2.35), (fx + sg * r * .04, 1960)], 5, 5, mix(C.COAT_SH, "#000000", .3), alpha=.8, clip=bm, taper=(0, 0))
        for k in range(3):
            by = hy + r * (2.6 + .75 * k)
            form(p, ellipse(fx + r * .12, by, r * .07, r * .07), "#3a2a18", light=L, shade="#1a1208", spec=(.6, 6), ink=4, R=4, clip=bm)
        px_ = fx - lat * r * .7
        form(p, poly([(px_ - r * .25, hy + r * 1.9), (px_ + r * .25, hy + r * 1.86), (px_ + r * .27, hy + r * 2.05), (px_ - r * .23, hy + r * 2.1)]), mix(C.COAT, "#000000", .15),
             light=L, shade=C.COAT_SH, ink=5, R=6, clip=bm)
        p.stroke([(px_ + r * .05, hy + r * 1.72), (px_ + r * .06, hy + r * 1.92)], 7, 7, "#2a4a8a", clip=bm)
        K.folds(p, bm, [[(hx - r * 1.0, hy + r * 2.2), (hx - r * .6, hy + r * 2.9)], [(hx + r * .9, hy + r * 2.4), (hx + r * .5, hy + r * 3.1)],
                        [(hx - r * .9, hy + r * 4.0), (hx - r * .4, hy + r * 4.5)]], w=r * .22, dark="#100c04", lit="#f0e0a0", a=.45, blur=10, light2=(1, -.3))
    elif name == "aunt":
        p.stroke([(hx - r * .55, hy + r * .9), (fx, hy + r * 1.15), (hx + r * .6, hy + r * .9)], r * .08, r * .08, mix(C.TOP_M, "#000000", .3), clip=bm, taper=(.2, .2))
        form(p, ellipse(fx, hy + r * 1.25, r * .1, r * .1), "#f0e8d8", light=L, shade="#a89880", spec=(.7, 8), ink=4, R=4)   # a pearl at the neck
        # the shawl: over both shoulders, crossing in a V at the chest, cable knit, fringe on its edges
        # a triangle shawl: over both shoulders, its point hanging at the chest; ends over the upper arms
        V = (fx, hy + r * 2.75)
        sw = spline([(hx - r * 1.42, hy + r * 1.0), (hx - r * .55, hy + r * .78), (fx, hy + r * 1.2), (hx + r * .6, hy + r * .78), (hx + r * 1.45, hy + r * 1.0),
                     (hx + r * 1.42, hy + r * 2.1), V, (hx - r * 1.4, hy + r * 2.1)], t=.45)
        smk = form(p, sw, C.SHAWL, light=L, shade=C.SHAWL_SH, core=.08, grad=.6, rim=rimc, rim_dir=rd, rim_px=8, ink=ink - 2, R=60, ao=.4).full() * bm
        K.knit(p, smk, (int(hx - 1.6 * r), int(hy + .7 * r), int(hx + 1.6 * r), int(hy + 3.0 * r)), "#5a3a10", step=int(r * .14), a=.4)
        K.folds(p, smk, [[(hx - r * 1.1, hy + r * 1.2), (fx - r * .2, hy + r * 2.4)], [(hx + r * 1.1, hy + r * 1.2), (fx + r * .2, hy + r * 2.4)]], w=r * .16,
                dark="#3a2008", lit="#fff0c0", a=.45, blur=8, light2=(1, -.3))
        for side in (-1, 1):       # the fringe on both lower edges, hanging straight down
            a0 = (hx + side * r * 1.42, hy + r * 2.1)
            for k in range(14):
                t = k / 13; x = a0[0] + (V[0] - a0[0]) * t; y0 = a0[1] + (V[1] - a0[1]) * t - 4; ln = r * (.24 + .06 * math.sin(k * 1.7))
                p.stroke([(x, y0), (x + 2, y0 + ln)], 6, 3, C.SHAWL, clip=bm); p.stroke([(x + 2, y0 + 2), (x + 4, y0 + ln)], 1.5, 1, "#7a5420", alpha=.7, clip=bm)
        K.folds(p, bm, [[(hx - r * .9, hy + r * 3.6), (hx - r * .4, hy + r * 4.2)], [(hx + r * .8, hy + r * 3.8), (hx + r * .3, hy + r * 4.4)]],
                w=r * .22, dark="#14040c", lit="#f0b0d0", a=.45, blur=10, light2=(1, -.3))
    if head:
        C.HEADS[name](p, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink, rim=rimc)
        if stalk > 0: C.stalks(p, hx, hy, r, yaw, pitch, grow=stalk, L=L, rd=rd, ink=ink - 2, **(stalk_kw or {}))
    return bm

# ====================================================================== shared: step-baked shots (a new drawing per step, nearest step per frame)
def step_states(name, builder, grid, deps, v=1, median=34.0):
    """grid: {key: kwargs}; one full finished picture per key, the grade measured on the first and fixed"""
    def make():
        out = {}; prm = None
        for k, kw in grid.items():
            ly, Lp, oc, _ = builder(**kw); img, p2 = C.finish(ly, Lp, prm, median=median, occl=oc)
            if prm is None: prm = p2
            out[k] = C.rgba8(img)
        return out
    return C.kept(name, make, deps=deps, v=v)

def lamp_room_bg(p, warm="#ffd9a0", shelf=True, seed=0):
    """the living room wall behind chest-up figures: striped wall, a bookshelf, a lamp glow behind them"""
    room_wall(p, -60, 1980, rows_at=(160, 520, 900), seed=seed)
    if shelf:
        Lw = (.3, -.5, .7)
        for y in (420, 760):
            form(p, poly([(560, y), (1100, y), (1100, y + 26), (560, y + 26)]), "#5a3a24", light=Lw, shade="#2a1810", core=.1, ink=7, R=4)
            x = 580; i = 0; rr = np.random.default_rng(seed + y)
            while x < 1060:
                w = rr.integers(26, 44); h = rr.integers(120, 190)
                form(p, poly([(x, y - h), (x + w, y - h), (x + w, y), (x, y)]), BOOK_COLS[(i + y) % 8], light=Lw, shade="#100808", core=.1, ink=5, R=4)
                x += w + 3; i += 1
    p.add(ellipse(300, 420, 420, 360), warm, alpha=.45, blur=110)

def music_note(c, x, y, s, a, rot=0.0):
    pnt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.12, .08, .1, a))
    lit = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .95, .85, a))
    c.save(); c.translate(x, y); c.rotate(rot)
    for col, o in ((pnt, 4), (lit, 0)):
        c.save(); c.translate(-o * .3, -o * .3)
        c.drawOval(skia.Rect(-s * .55 - o, -s * .38 - o, s * .55 + o, s * .38 + o), col)
        c.drawRect(skia.Rect(s * .38 - o * .5, -s * 2.0 - o, s * .55 + o * .5, 0), col)
        c.drawRect(skia.Rect(s * .38 - o * .5, -s * 2.0 - o, s * 1.2 + o, -s * 1.6 + o), col)
        c.restore()
    c.restore()

# ====================================================================== SHOT 29: caught: claws up -> claws whipped behind backs, the aunt whistles
S29_POS = dict(friend=(860, 700, 195, -24), uncle=(600, 600, 215, -8), aunt=(390, 880, 262, 20))
S29_SWAP = 2786
def _s29_claws_up(p, name, hx, hy, r, L, rd):
    col, shd = S22_CLOTH[name]
    sides = (-1, 1) if name == "aunt" else ((1,) if name == "uncle" else (-1,))
    for side in sides:
        kx = 1.02 if name == "aunt" else 1.32
        sh = (hx + side * r * 1.05, hy + r * 1.5); wrist = (hx + side * r * kx, hy - r * .3)
        C.sleeve(p, sh, wrist, col, shd, L, rd, w=r * .4, bend=.1 * side, ink=11)
        C.rust_claw(p, wrist, (side * .12, -1, .05), size=r * (.85 if name == "aunt" else 1.0), open_=26, up=(side, 0, 0), L=L, rd=rd, ink=10, k=1.1)

def _s29_build(hidden=0, stalk=1.0, whip=False, skip=()):
    bg = _memo("s29bg", lambda: (lambda q: (lamp_room_bg(q, seed=29), q)[1])(Plane("#2a2420")))
    L = (-.45, -.45, .6); rd = (-1, -.3, 0); rimc = "#ffd8b0"
    fig = Plane()
    for name in ("friend", "uncle", "aunt"):          # back to front
        hx, hy, r, yaw = S29_POS[name]; col, shd = S22_CLOTH[name]
        if hidden:      # elbows bent back, the forearms gone behind the body (drawn before it)
            for side in (-1, 1):
                C.sleeve(fig, (hx + side * r * 1.1, hy + r * 1.45), (hx + side * r * 1.25, hy + r * 2.7), col, shd, L, rd, w=r * .42, bend=-.18 * side, ink=11)
        if hidden:
            sp = dict(eyes="open", lid=.5, brows="up", mouth="o" if name == "aunt" else "flat", look=(-.95 if name == "aunt" else .95 if name == "friend" else -.9, -.15),
                      mouth_lat=-30, marks=("sweat",) if name == "uncle" else ())
        else:
            sp = dict(eyes="open", lid=0, brows="up", mouth="open", look=(0, -.1), mouth_lat=-30)
        dressed(fig, name, hx, hy, r, yaw, 4, sp, L, rd, rimc, ink=12, bottom=7.5,
                stalk=(stalk if name == "uncle" else 0), stalk_kw=dict(look=(-.9, 0) if hidden else (0, 0), lid=.5 if hidden else 0, length=1.0, spread=26))
        if not hidden: _s29_claws_up(fig, name, hx, hy, r, L, rd)
    if whip:          # the claws whipped down behind the backs: three arcs of speed lines and the ghost of each claw
        for name in ("friend", "uncle", "aunt"):
            hx, hy, r, _ = S29_POS[name]
            for side in ((-1, 1) if name == "aunt" else ((1,) if name == "uncle" else (-1,))):
                cx_, cy_ = hx + side * r * 1.1, hy + r * 1.4
                for k in range(3):
                    rr_ = r * (1.3 + .18 * k)
                    pts = [(cx_ + side * rr_ * math.cos(a_), cy_ - rr_ * math.sin(a_)) for a_ in np.linspace(math.radians(95), math.radians(-10), 18)]
                    fig.stroke(pts, 9 - 2 * k, 2, "#fff4e0", alpha=.85 - .2 * k, taper=(.8, .1))
                g = Plane(); C.rust_claw(g, (cx_ + side * r * 1.35, cy_ - r * .2), (side, -.3, .05), size=r * .8, open_=10, up=(0, -1, 0), L=L, rd=rd, ink=6, k=1.0)
                fig.rgb = fig.rgb * (1 - g.a[..., None] * .45) + g.rgb * .45; fig.a = np.clip(fig.a + g.a * .45, 0, 1)
    D.silhouette_rim(fig, (-1, -.3), rimc, width=9, k=.65)
    occl = fig.a.copy()
    Lp = dict(sun=(300, 420), glow=[(300, 420, 320, (1, .86, .66), .55, 1.4)], haze=[(0, 900, "#f0c890", .05)],
              motes=dict(box=(60, 100, 1020, 1200), n=30, seed=29, col="#ffe6c0"), bloom=(.8, .35, (1, .84, .62)), vig=.22)
    layers = [(bg, dict(blur=3.0))]
    if "fig" not in skip: layers.append((fig, {}))
    return layers, Lp, occl, dict(fig=fig)

def _s29_states():
    return step_states("s29", _s29_build, {"up": dict(hidden=0), "whip": dict(hidden=1, whip=True), "hid_full": dict(hidden=1, stalk=1.0),
                                           "hid_mid": dict(hidden=1, stalk=.75), "hid_half": dict(hidden=1, stalk=.5)},
                       deps=(_s29_build, _s29_claws_up, dressed, lamp_room_bg, step_states, room_wall), v=2)

def shot29(c, f, st):
    S = _s29_states(); A = st["actors"].get("doubters3", {})
    hid = A.get("drawing") == "s29_doubters_claws_hidden" or (A.get("drawing_b") == "s29_doubters_claws_hidden" and float(A.get("blend", 0) or 0) >= .5)
    g = chan(A, "uncle_stalks", "s29_uncle_stalks_full", "s29_uncle_stalks_half")
    key = "up" if not hid else ("whip" if S29_SWAP <= f < S29_SWAP + 4 else "hid_full" if g < .33 else "hid_mid" if g < .66 else "hid_half")
    with cam(c, st):
        C.put(c, S[key], dy=float(A.get("dy", 0) or 0))
        hx, hy, r, _ = S29_POS["aunt"]
        for k, n in enumerate(("note1", "note2", "note3")):
            o = st["overlays"].get(n)
            if not o or not o.get("on"): continue
            a = float(o.get("alpha", 0) or 0); since = float(o.get("since_in", 0) or 0)
            music_note(c, hx - r * .2 - 40 - k * 70 + 12 * math.sin(since * .15), hy + r * .1 - 60 - since * 1.6 - k * 60, 34 - k * 3, a, rot=-12 + 10 * math.sin(since * .1 + k))

# ====================================================================== SHOT 31: from the rim straight down: his hand reaches the rim, they look up
def _s31_build(reach=0.0, heads=0.0, skip=()):
    L = (0, -.6, .7); rd = (0, -1, 0); rimc = "#ffd8b0"
    bg = _memo("s31bg2", _s31_place).copy()
    fig = Plane()
    hx, hy, r = 540, 640, 165
    C.torso(fig, hx, hy, r, C.JUMPER, C.JUMPER_SH, L, rd, ink=11, bottom=3.0, w=.95, ao=.1)
    bm = fig.a > .5
    K.knit(fig, bm.astype(np.float32), (hx - 2 * r, hy, hx + 2 * r, hy + 3 * r), "#3a5034", step=22, a=.3)
    K.folds(fig, bm, [[(hx - r * .7, hy + r * 1.5), (hx - r * .3, hy + r * 2.1)], [(hx + r * .6, hy + r * 1.6), (hx + r * .2, hy + r * 2.2)]],
            w=30, dark="#0a1408", lit="#ffffff", a=.35, blur=8, light2=(0, -1))
    # the left hand grips the top book's edge, the right arm reaches up to the rim
    D.ball_hand(fig, hx - r * 1.25, hy + r * 1.9, r * .34, col=K.SKIN, light=L, shade=K.SKIN_SH, rim=rimc, rim_dir=rd, ink=11, knuckles=3, k_ang=90)
    tip = (790 - 40 * reach, 470 - 170 * reach); sh = (hx + r * 1.0, hy + r * 1.2)
    C.sleeve(fig, sh, (tip[0] + 6, tip[1] + r * .32), C.JUMPER, C.JUMPER_SH, L, rd, w=r * .42, bend=-.12, ink=11)
    D.ball_hand(fig, tip[0], tip[1], r * .36, col=K.SKIN, light=L, shade=K.SKIN_SH, rim=rimc, rim_dir=rd, ink=11, knuckles=3 if reach > .8 else 0, k_ang=-90)
    C.hero_head(fig, hx, hy, r, 0, -48, dict(eyes="open", lid=0, brows="up", mouth="grit" if reach < .9 else "smile", look=(0, -.8), mouth_lat=-30), L, rd, ink=11, rim=rimc)
    D.silhouette_rim(fig, (0, -1), rimc, width=10, k=.7)
    # the three far below on the rug: faces turning up to him (pitch 45 -> 0 = full face to the lens)
    small = Plane()
    for (x, y, name) in ((430, 1600, "friend"), (540, 1640, "uncle"), (650, 1600, "aunt")):
        col, shd = S22_CLOTH[name]; rr = 46
        form(small, ellipse(x, y + rr * 1.3, rr * 1.35, rr * .95), col, light=L, shade=shd, ink=6, R=12)
        sp = dict(eyes="open", lid=.5, brows="calm", mouth="flat", look=(0, -.2), mouth_lat=-30)
        C.HEADS[name](small, x, y, rr, 0, 45 - 45 * heads, sp, L, rd, ink=5, rim=rimc)
        if name in ("uncle", "aunt"):
            C.stalks(small, x, y, rr, 0, 45 - 45 * heads, grow=1.0, look=(0, -.6), lid=.5, L=L, rd=rd, ink=4, length=.9, spread=26)
    occl = np.clip(fig.a + small.a, 0, 1)
    Lp = dict(sun=(540, -200), glow=[(540, 0, 360, (1, .82, .66), .28, 1.4)], haze=[(1150, 1920, "#3a2840", .18)],
              motes=dict(box=(100, 200, 1000, 1200), n=30, seed=31), bloom=(.8, .2, (1, .82, .66)), vig=.25)
    layers = [(bg, dict(blur=1.0))]
    if "fig" not in skip: layers += [(small, dict(blur=1.0)), (fig, {})]
    return layers, Lp, occl, dict(fig=fig)

def _s31_place():
    bg = Plane("#2a2230"); L = (0, -.6, .7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = 540, 1620                      # straight down the bucket: rings close on the lit floor far below
    rad = np.hypot((xx - cx), (yy - cy) / .78); t = np.clip(rad / 1300, 0, 1)
    bg.rgb = (1 - t)[..., None] * np.array(D.C("#7a5a6a"), np.float32) + t[..., None] * np.array(D.C("#c89aa4"), np.float32); bg.a[:] = 1
    for k, rr in enumerate((260, 420, 640, 920, 1260)):
        bg.stroke([(cx + rr * math.cos(a), cy + rr * .78 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 120)], 4, 4, "#3a2a38", alpha=.6, taper=(0, 0))
        for a in np.linspace(0, 2 * math.pi, 18 + 4 * k, endpoint=False):
            bg.flat(ellipse(cx + (rr + 14) * math.cos(a), cy + (rr + 14) * .78 * math.sin(a), 4 + k, 3 + k), "#2a1e28", alpha=.7)
    fm = form(bg, ellipse(cx, cy, 300, 230), ROOM["floor"], light=L, shade="#24140c", core=-.3, ink=5, R=40).full()
    for x in range(240, 860, 34): bg.stroke([(x, 1380), (x, 1860)], 2, 2, "#2a1810", alpha=.6, clip=fm, taper=(0, 0))
    rm = form(bg, ellipse(cx, cy + 20, 190, 130), ROOM["rug"], light=L, shade="#3a1414", ink=4, R=20, clip=fm).full()
    bg.stroke([(cx + 160 * math.cos(a), cy + 20 + 105 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 80)], 6, 6, ROOM["rug2"], alpha=.8, clip=rm, taper=(0, 0))
    # the book tower he is on, seen from above: each book's cover and, on the lens side, its spine (title marks) or page edges;
    # the far (lower) books smaller, drawn first
    rr_ = np.random.default_rng(31)
    for i in range(14, -1, -1):
        d = i / 14.0                                     # 0 near (top book, under him) .. 1 far (on the floor)
        w = 330 * (1 - .6 * d); h = 230 * (1 - .6 * d); x = cx + rr_.uniform(-30, 30) * (1 - d * .5); y = 880 + (1560 - 880) * d ** .9
        col = BOOK_COLS[i % 8]; ang = rr_.uniform(-.12, .12)
        def R_(u, v): return (x + u * math.cos(ang) - v * math.sin(ang), y + u * math.sin(ang) + v * math.cos(ang))
        cover = poly([R_(-w / 2, -h / 2), R_(w / 2, -h / 2), R_(w / 2, h / 2), R_(-w / 2, h / 2)])
        th = 34 * (1 - .6 * d)
        side = poly([R_(-w / 2, h / 2), R_(w / 2, h / 2), R_(w / 2, h / 2 + th), R_(-w / 2, h / 2 + th)])
        if i % 2 == 0:     # spine: cloth, gold bands, a title as dashes
            sm = form(bg, side, mix(col, "#000000", .25), light=L, shade=mix(col, "#000000", .6), ink=4, R=4).full()
            for u in (-w * .4, w * .4): bg.stroke([R_(u, h / 2 + 3), R_(u, h / 2 + th - 3)], 3, 3, "#e8c060", clip=sm)
            for k in range(4): bg.stroke([R_(-w * .22 + k * w * .12, h / 2 + th / 2), R_(-w * .22 + k * w * .12 + w * .08, h / 2 + th / 2)], 3, 3, "#f0d890", clip=sm)
        else:              # page edges
            sm = form(bg, side, "#f0e6d0", light=L, shade="#a89880", ink=4, R=4).full()
            for k in range(1, 5): bg.stroke([R_(-w / 2 + 6, h / 2 + th * k / 5), R_(w / 2 - 6, h / 2 + th * k / 5)], 1.2, 1.2, "#a89880", alpha=.8, clip=sm)
        cm = form(bg, cover, col, light=L, shade=mix(col, "#100808", .6), core=.1, rim="#ffd8b0", rim_dir=(0, -1, 0), rim_px=4, ink=6, R=8).full()
        bg.stroke([R_(-w * .3, -h * .1), R_(w * .3, -h * .1)], 5 * (1 - .5 * d), 5 * (1 - .5 * d), "#e8c060", alpha=.8, clip=cm)       # a title on the cover
        bg.stroke([R_(-w * .2, h * .08), R_(w * .2, h * .08)], 3 * (1 - .5 * d), 3 * (1 - .5 * d), "#e8c060", alpha=.6, clip=cm)
        bg.multiply(cover, (.75, .72, .78), alpha=d * .6)
    # the rim at the top, the warm rose sky past it (warm, never white)
    sky = poly([(-40, -40), (1120, -40), (1120, 310), (-40, 310)])
    bg.grad(sky, [(0, "#e89a88"), (.6, "#f4b49a"), (1, "#d88a80")], (540, -40), (540, 310))
    for (cx_, cy_, w_) in ((260, 120, 180), (760, 80, 220), (980, 200, 120)):
        bg.flat(ellipse(cx_ + 14, cy_ + 14, w_, w_ * .26), "#c87a78", alpha=.45, blur=10)
        bg.flat(ellipse(cx_, cy_, w_, w_ * .26), "#fbd0bc", alpha=.85, blur=6); bg.flat(ellipse(cx_ - w_ * .3, cy_ - w_ * .12, w_ * .45, w_ * .22), "#fde0d0", alpha=.8, blur=6)
    rim = spline([(-60, 320), (300, 290), (780, 290), (1140, 320), (1140, 380), (780, 350), (300, 350), (-60, 380)], t=.5)
    form(bg, rim, "#a8a4b0", light=L, shade="#4e4a58", core=.1, rim="#ffe8c0", rim_dir=(0, -1, 0), rim_px=8, spec=(.5, 20), ink=11, R=12)
    return bg

def _s31_states():
    g = {}
    for k in range(0, 7):
        g["r%d" % k] = dict(reach=k / 6, heads=0.0)
    for k in range(0, 5):
        g["h%d" % k] = dict(reach=1.0, heads=k / 4)
    return step_states("s31", _s31_build, g, deps=(_s31_build, _s31_place, step_states), v=2)

def shot31(c, f, st):
    S = _s31_states(); A = st["actors"]; he = A.get("hero", {}); db = A.get("doubters3", {})
    rc = chan(he, "", "s31_hero_climb_reach", "s31_hero_hand_rim"); hd = chan(db, "", "s31_doubters_heads_mid", "s31_doubters_heads_up")
    key = ("r%d" % qgrid(rc, 6, 0, 6)) if rc < .99 else ("h%d" % qgrid(hd, 4, 0, 4))
    with cam(c, st):
        C.put(c, S[key], dy=float(he.get("dy", 0) or 0))

# ====================================================================== SHOT 32: the uncle in profile, cool dusk: his claw, his stalks bend to look at it
S32_LAMP = (900, 760)
def _s32_build(claw=0.0, blink=False, lean=None, skip=()):
    # (stalks: lean z forward + droop down, so both bulbs hang over his brow and stare at the claw)
    L = (.55, -.35, .35); rd = (1, -.2, 0); rimc = "#ffcc88"
    bg = _memo("s32bg2", _s32_place).copy()
    fig = Plane(); hx, hy, r = 600, 720, 215
    t = min(1.0, max(0.0, claw)); tt = claw
    sp = dict(eyes="closed" if blink else "open", lid=.45, brows="calm" if t < .5 else "up", mouth="flat", look=(-.6, -.6 + 1.2 * t), mouth_lat=-30)
    dressed(fig, "uncle", hx, hy, r, -80, -4, sp, L, rd, rimc, ink=12, bottom=7.0, head=False)
    col, shd = S22_CLOTH["uncle"]
    wrist = (hx - r * .5 - r * .95 * tt, hy + r * 4.2 - r * 3.1 * tt)
    C.sleeve(fig, (hx - r * .35, hy + r * 1.7), wrist, col, shd, L, rd, w=r * .42, bend=.2, ink=12)
    C.rust_claw(fig, wrist, (-.15 - .2 * t, 1 - 2 * t, .05), size=190, open_=14 + 10 * t, up=(-1, 0, 0), L=L, rd=rd, ink=11, k=1.15)
    C.HEADS["uncle"](fig, hx, hy, r, -80, -4, sp, L, rd, ink=12, rim=rimc)
    # the stalks: up and searching (0) -> bent right over, both bulbs staring down at his own claw (1)
    ln = lean if lean is not None else (0, 100 * t)
    C.stalks(fig, hx, hy, r, -80, -4, grow=1.0, look=(-.4, -.6 + 1.6 * t), lid=.45, L=L, rd=rd, ink=10, length=1.15, spread=30, lean=ln, droop=2.0 * t)
    D.silhouette_rim(fig, (1, -.2), rimc, width=12, k=.85)
    Lp = dict(sun=S32_LAMP, glow=[(S32_LAMP[0], S32_LAMP[1], 120, (1, .9, .7), .9, 1.3), (S32_LAMP[0], S32_LAMP[1], 520, (1, .72, .45), .35)],
              haze=[(0, 1100, "#6a7aa8", .05)], motes=dict(box=(500, 300, 1080, 1200), n=30, seed=32, col="#ffe0b0"), bloom=(.8, .4, (1, .84, .6)), vig=.3)
    layers = [(bg, dict(blur=2.6))]
    if "fig" not in skip: layers.append((fig, {}))
    return layers, Lp, fig.a.copy(), dict(fig=fig)

def _s32_place():
    """the living room at dusk: cool window light on the left, a warm table lamp behind him on the right, a shelf, a photo"""
    bg = Plane("#1a2234"); Lw = (.5, -.4, .6)
    room_wall(bg, -60, 1980, rows_at=(140, 980), seed=32, pal=dict(ROOM, wall="#4e5a6e", wall_sh="#161c2a", stripe="#465266", rivet="#6a7890"))
    win = poly([(40, 150), (430, 150), (430, 1000), (40, 1000)])
    wm = form(bg, win, "#7a90c4", light=(0, 0, 1), shade="#4a5a8a", ink=10, R=6).full()
    bg.flat(ellipse(240, 900, 360, 170), "#e8a890", alpha=.6, blur=60, clip=wm)
    for (x0, y0, x1, y1) in ((50, 860, 180, 1000), (160, 900, 300, 1000), (290, 840, 430, 1000)):
        bg.flat(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), "#2a3050", clip=wm)
    bg.stroke([(235, 150), (235, 1000)], 14, 14, "#1a2030"); bg.stroke([(40, 560), (430, 560)], 14, 14, "#1a2030")
    for y in (150, 1000): bg.stroke([(20, y), (450, y)], 20, 20, "#3a2a2a")
    # the photo frame on the wall (a little family photo: three ball heads)
    form(bg, poly([(520, 260), (720, 260), (720, 480), (520, 480)]), "#6a4a2a", light=Lw, shade="#2a1a0a", core=.1, ink=8, R=6)
    pm = form(bg, poly([(540, 280), (700, 280), (700, 460), (540, 460)]), "#c8b8a0", light=Lw, shade="#8a7a60", ink=4, R=4).full()
    for (x, y, rr) in ((580, 370, 26), (620, 360, 30), (662, 372, 24)):
        bg.flat(ellipse(x, y + 50, rr * 1.2, rr * 1.1), "#6a5a4a", clip=pm); bg.flat(ellipse(x, y, rr, rr), "#f4f0e8", clip=pm)
        bg.flat(ellipse(x, y - rr * .5, rr, rr * .55), "#2a2020", clip=pm)
    # the shelf with books and a little plant
    form(bg, poly([(760, 470), (1100, 470), (1100, 496), (760, 496)]), "#5a3a24", light=Lw, shade="#2a1810", core=.1, ink=7, R=4)
    x = 780; rr_ = np.random.default_rng(32); i = 0
    while x < 1000:
        w = int(rr_.integers(24, 40)); h = int(rr_.integers(110, 170))
        form(bg, poly([(x, 470 - h), (x + w, 470 - h), (x + w, 470), (x, 470)]), BOOK_COLS[i % 8], light=Lw, shade="#100808", core=.1, ink=5, R=4)
        bg.stroke([(x + 4, 470 - h + 20), (x + w - 4, 470 - h + 20)], 3, 3, "#e8c060", alpha=.7); x += w + 3; i += 1
    form(bg, poly([(1010, 470), (1070, 470), (1062, 410), (1018, 410)]), "#a85a3a", light=Lw, shade="#4a2010", ink=6, R=6)
    for k in range(6): bg.stroke([(1040, 410), (1040 + 40 * math.cos(k), 330 + 20 * math.sin(k * 2))], 8, 3, "#4a7a3a")
    # the sideboard and the table lamp behind him (right), its warm pool on the wall
    form(bg, poly([(700, 1000), (1120, 1000), (1120, 1960), (700, 1960)]), "#4a3020", light=Lw, shade="#1a0e08", core=.1, ink=9, R=10)
    bg.stroke([(700, 1040), (1120, 1040)], 6, 6, "#2a1a10")
    bg.flat(ellipse(S32_LAMP[0], S32_LAMP[1], 380, 420), "#c88a50", alpha=.35, blur=90)
    form(bg, poly([(860, 990), (940, 990), (925, 870), (875, 870)]), "#8a6a4a", light=(0, 0, 1), shade="#3a2a1a", ink=7, R=6)       # lamp base
    form(bg, poly([(790, 860), (1010, 860), (960, 700), (840, 700)]), "#f8e0b0", light=(0, 0, 1), shade="#e8b070", ink=8, R=8)         # shade, lit
    return bg

def _s32_states():
    g = {"c%d" % k: dict(claw=k / 6) for k in range(-1, 8)}
    g["blink"] = dict(claw=1.0, blink=True)
    return step_states("s32", _s32_build, g, deps=(_s32_build, _s32_place, dressed, step_states), v=2)

def shot32(c, f, st):
    S = _s32_states(); U = st["actors"].get("uncle", {})
    t = chan(U, "", "s32_uncle_profile_lookup", "s32_uncle_claw_look")
    key = "blink" if (U.get("blink") and t > .9) else "c%d" % qgrid(t, 6, -1, 7)
    with cam(c, st):
        C.put(c, S[key], dy=float(U.get("dy", 0) or 0))

# ====================================================================== SHOT 33: floor level, the row with popcorn; his shadow slides up off their faces
S33_POS = dict(friend=(870, 640, 185, -26), uncle=(630, 540, 205, -10), aunt=(360, 690, 240, 22))
def popcorn_tub(p, tx, ty, w, h, L, rd, rimc):
    """a big striped cinema tub (red / white), popcorn heaped over the rim"""
    tub = poly([(tx - w / 2, ty), (tx + w / 2, ty), (tx + w * .38, ty + h), (tx - w * .38, ty + h)])
    tm = form(p, tub, "#f6eee2", light=L, shade="#c8b8a8", core=.1, rim=rimc, rim_dir=rd, rim_px=6, ink=11, R=12).full()
    for k in range(-4, 5):
        x0 = tx + k * w / 9
        p.flat(poly([(x0 - w / 36, ty), (x0 + w / 36, ty), (tx + (x0 - tx) * .76 + w / 46, ty + h), (tx + (x0 - tx) * .76 - w / 46, ty + h)]), "#d0242c", clip=tm)
    p.multiply(poly([(tx - w / 2, ty), (tx - w * .2, ty), (tx - w * .15, ty + h), (tx - w * .38, ty + h)]), (.7, .66, .7), alpha=.6, blur=14, clip=tm)
    form(p, ellipse(tx, ty, w * .5, w * .07), "#e8dcc8", light=L, shade="#a89880", ink=8, R=6)                       # rolled lip
    letters(p, "POP", int(h * .2), tx, ty + h * .5, "#ffffff", edge_col="#8a1018", edge=4) if False else None
    rr = np.random.default_rng(33)
    for k in range(46):
        a_ = rr.uniform(0, math.pi); rad = rr.uniform(0, 1) ** .6
        x = tx + math.cos(a_) * w * .46 * rad; y = ty - math.sin(a_) * w * .2 * rad - rr.uniform(0, 14)
        sz = w * rr.uniform(.05, .075)
        form(p, spline([(x - sz, y), (x - sz * .5, y - sz * .9), (x + sz * .4, y - sz), (x + sz, y - sz * .2), (x + sz * .6, y + sz * .7), (x - sz * .6, y + sz * .7)], t=.7),
             "#fff6dc", light=L, shade="#e0b060", core=.15, ink=5, R=8)
        if k % 4 == 0: p.add(ellipse(x + sz * .3, y + sz * .3, sz * .25, sz * .2), "#c88a2a", alpha=.6)
    return tm

def _s33_build(sour=0, tub=0.0, chew=0, skip=()):
    L = (.2, -.7, .6); rd = (0, -1, 0); rimc = "#ffd8b0"
    bg = _memo("s33bg", lambda: (lambda q: (lamp_room_bg(q, warm="#ffc890", seed=33), q)[1])(Plane("#2a2420"))).copy()
    fig = Plane()
    for name in ("friend", "uncle", "aunt"):
        hx, hy, r, yaw = S33_POS[name]
        if sour: sp = dict(eyes="open", lid=.62, brows="angry", mouth="flat", look=(0, -.35), mouth_lat=-30, tilt=-6)
        else: sp = dict(eyes="open", lid=.3, brows="calm", mouth="o" if (name == "uncle" and chew) else "flat", look=(0, -.75), mouth_lat=-30)
        dressed(fig, name, hx, hy, r, yaw, -16, sp, L, rd, rimc, ink=12, bottom=7.5,
                stalk=(1.0 if name in ("uncle", "aunt") else 0), stalk_kw=dict(look=(0, -.9), lid=sp["lid"], length=.95, spread=26))
        col, shd = S22_CLOTH[name]
        if name == "uncle":   # a kernel at his mouth in his claw
            wrist = (hx + r * .75, hy + r * 1.45)
            C.sleeve(fig, (hx + r * 1.1, hy + r * 2.0), wrist, col, shd, L, rd, w=r * .4, bend=-.1, ink=11)
            C.rust_claw(fig, wrist, (-.55, -1, .05), size=r * .8, open_=6, up=(-1, 0, 0), L=L, rd=rd, ink=10, k=1.0)
            if not chew: form(fig, ellipse(hx + r * .2, hy + r * .62, 22, 18), "#fff4d8", light=L, shade="#e0b060", ink=6, R=8)
        if name == "aunt":   # the big striped tub held in both claws: at her chest -> lowered to her lap
            tx = hx + 10; ty = hy + r * (1.0 + .5 * tub)          # chest -> lap; its bottom stays above y 1280 (the caption band)
            for side in (-1, 1):     # sleeves behind the tub
                C.sleeve(fig, (hx + side * r * 1.05, hy + r * 1.6), (tx + side * 172, ty + 110), col, shd, L, rd, w=r * .4, bend=.05 * side, ink=11)
            popcorn_tub(fig, tx, ty, 300, 220, L, rd, rimc)
            for side in (-1, 1):
                C.rust_claw(fig, (tx + side * 186, ty + 110), (-side, -.25, .05), size=r * .72, open_=8, up=(0, -1, 0), L=L, rd=rd, ink=10, k=1.0)
    D.silhouette_rim(fig, (0, -1), rimc, width=9, k=.55)
    Lp = dict(sun=(540, -100), glow=[(300, 420, 300, (1, .86, .66), .5, 1.4)], haze=[(0, 900, "#f0c890", .05)],
              motes=dict(box=(60, 100, 1020, 1200), n=30, seed=33, col="#ffe6c0"), bloom=(.8, .35, (1, .84, .62)), vig=.22)
    layers = [(bg, dict(blur=3.0))]
    if "fig" not in skip: layers.append((fig, {}))
    return layers, Lp, fig.a.copy(), dict(fig=fig)

def _s33_states():
    g = {}
    for so in (0, 1):
        for k in range(0, 5):
            g["s%d_t%d" % (so, k)] = dict(sour=so, tub=k / 4)
    g["s1_t4_chew"] = dict(sour=1, tub=1.0, chew=1)
    g["s0_t0_chew"] = dict(sour=0, tub=0.0, chew=1)
    return step_states("s33", _s33_build, g, deps=(_s33_build, popcorn_tub, dressed, lamp_room_bg, step_states), v=3)

def climber_shadow(c, cy, a):
    """the hero's shadow thrown down the wall from the light above: a climber, arms up, one knee raised"""
    pnt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.07, .04, .09, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    x = 560; s_ = 1.25
    path = skia.Path()
    path.addCircle(x, cy - 300 * s_, 95 * s_)                                                  # head
    path.addRRect(skia.RRect.MakeRectXY(skia.Rect(x - 120 * s_, cy - 220 * s_, x + 120 * s_, cy + 120 * s_), 70 * s_, 70 * s_))  # body
    for (ax, ay, bx, by) in ((-80, -170, -210, -520), (80, -170, 150, -600), (-60, 100, -120, 380), (60, 100, 190, 230), (190, 230, 170, 400)):
        p2 = skia.Path(); p2.moveTo(x + ax * s_, cy + ay * s_); p2.lineTo(x + bx * s_, cy + by * s_)
        c.drawPath(p2, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=70 * s_, StrokeCap=skia.Paint.kRound_Cap,
                                  Color=skia.Color4f(.07, .04, .09, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    for (hx_, hy_) in ((-210, -520), (150, -600)):
        path.addCircle(x + hx_ * s_, cy + hy_ * s_, 48 * s_)
    c.drawPath(path, pnt)

def shot33(c, f, st):
    S = _s33_states(); A = st["actors"].get("doubters3", {})
    so = 1 if chan(A, "", "s33_row_watching", "s33_row_sour") >= .5 else 0
    tk = qgrid(chan(A, "tub", "s33_tub_chest", "s33_tub_lap"), 4, 0, 4)
    key = "s%d_t%d" % (so, tk)
    if float(A.get("chew", 0) or 0) > .3 and key in ("s0_t0", "s1_t4"): key += "_chew"
    with cam(c, st):
        C.put(c, S[key])
        sh = float((st.get("light") or {}).get("shadow", 0) or 0)
        if sh > 0:      # his shadow over their faces, sliding up the wall and off them as he climbs away
            c.saveLayer(); climber_shadow(c, -620 + 1450 * sh, .62); c.restore()

SHOTS = {21: shot21, 22: shot22, 23: shot23, 24: shot24, 25: shot25, 26: shot26, 27: shot27, 28: shot28, 29: shot29, 30: shot30, 31: shot31, 32: shot32, 33: shot33}

