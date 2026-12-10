"""shots_A.py - Artist A: the pier (crab_pulls shots 1-7, 17, 19, 20, 38).

Every shot = a few kept pictures (one per drawing state, built in the approved lookdev-frame-1 look by cast_A and kept in
build/cache_A) placed under the camera, plus a few small per-frame sprites (the lid in flight, the falling crab, the walk,
steam) and the spoken-line text (screen-fixed, outside the camera). The state for a frame comes from the beats file when it has
the actor's "drawing" key, else from the shot list's own beat frames (the defaults below), so the stills work before beats exist.
"""
import os, sys, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_A as A
from cast_A import K, D, Plane, form, ellipse, spline, poly, rast, mix, v3, unit, INK, W, H, LIN
import scenelib as SL
LD = os.path.join(os.path.dirname(HERE), "lookdev")
if LD not in sys.path: sys.path.insert(0, LD)
import frame1_fisherman as F1

_WORDS = None
def words():
    global _WORDS
    if _WORDS is None:
        _WORDS = json.load(open(os.path.join(os.path.dirname(HERE), "words.json"), encoding="utf-8"))
    return _WORDS

def talk_mouth(f, i0, i1, shapes=("talk", "open", "o", "talk"), closed="flat", step=4):
    """the mouth drawing for frame f while words i0..i1 (0-based) are spoken: a new mouth every `step` frames inside a word,
    closed between words. Returns a mouth id."""
    for w in words()[i0:i1 + 1]:
        if w["f0"] <= f < w["f1"]:
            k = (f - w["f0"]) // step
            if (w["f1"] - w["f0"]) > 6 and f >= w["f1"] - 3: return closed
            return shapes[(k + w["i"]) % len(shapes)]
    return closed

def drawing(st, actor, default):
    a = (st.get("actors") or {}).get(actor) or {}
    d = a.get("drawing")
    return d if isinstance(d, str) and d else default

def put(c, st, img, dx=0.0, dy=0.0, alpha=1.0, bleed=True):
    cam = (st or {}).get("camera") or {}
    py_, px_ = float(cam.get("pan_y") or 0.0), float(cam.get("pan_x") or 0.0)
    with SL.camera(c, st):
        if bleed:
            c.drawImageRect(img, skia.Rect.MakeLTRB(-60 + dx, -100 + dy, W + 60 + dx, H + 100 + dy), LIN)
            # over-scan for whips and tilts (FILE-01): the picture's edge strips stretched past the frame, so a pan never shows black
            if py_ < -1: c.drawImageRect(img, skia.Rect.MakeLTRB(0, H - 420, W, H), skia.Rect.MakeLTRB(-60 + dx, H - 20 + dy, W + 60 + dx, H + abs(py_) + 200 + dy), LIN)
            if py_ > 1: c.drawImageRect(img, skia.Rect.MakeLTRB(0, 0, W, 420), skia.Rect.MakeLTRB(-60 + dx, -py_ - 200 + dy, W + 60 + dx, 20 + dy), LIN)
            if px_ < -1: c.drawImageRect(img, skia.Rect.MakeLTRB(W - 300, 0, W, H), skia.Rect.MakeLTRB(W - 20 + dx, -100 + dy, W + abs(px_) + 200 + dx, H + 100 + dy), LIN)
            if px_ > 1: c.drawImageRect(img, skia.Rect.MakeLTRB(0, 0, 300, H), skia.Rect.MakeLTRB(-px_ - 200 + dx, -100 + dy, 20 + dx, H + 100 + dy), LIN)
        c.drawImage(img, dx, dy, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None)

_TXT = {}
def speech(c, text, x, y, size=58, lines=None, alpha=1.0, pop=1.0):
    """the spoken line beside the speaker (caption font, dark edge, glow), screen-fixed; kept as a sprite"""
    key = (text, x, y, size)
    if key not in _TXT:
        rgb = np.zeros((H, W, 3), np.float32)
        out = rgb.copy()
        ls = text.split("\n")
        for i, ln in enumerate(ls):
            out = K.speech_line(out, ln, x, y + i * size * 1.1, size=size)
        # alpha from a render over black and over white
        o2 = np.ones((H, W, 3), np.float32)
        for i, ln in enumerate(ls):
            o2 = K.speech_line(o2, ln, x, y + i * size * 1.1, size=size)
        a = np.clip(1 - (o2 - out).mean(axis=2), 0, 1)
        st = out / np.maximum(a[..., None], 1e-4)
        _TXT[key] = A.to_skia(st, a)
    img = _TXT[key]
    if pop != 1.0:
        c.save(); c.translate(x, y); c.scale(pop, pop); c.translate(-x, -y)
    c.drawImage(img, 0, 0, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None)
    if pop != 1.0: c.restore()

def pop_scale(lf_since, n=6):
    if lf_since < 0: return 0.0
    if lf_since >= n: return 1.0
    t = lf_since / n
    return 1.10 * min(1, t / .667) if t < .667 else 1.10 - .10 * (t - .667) / .333


# =====================================================================================================================
# SHOT 1 (f0-85): LOW THREE-QUARTER under the held crab: he climbs the air.  Also the base of SHOT 38 (same camera, dawn).
# =====================================================================================================================
S1_SUN, S1_HOR = (222, 818), 905
S1_CRAB = (700, 560)

def s1_cam():
    return K.Cam((2.4, -5.2, 6.9), (0, 0, 0), f=1420, cx=S1_CRAB[0], cy=S1_CRAB[1])

def s1_world(dawn=False):
    sun, hor = S1_SUN, S1_HOR
    sk = A.sky_plane(sun, dawn=dawn, clouds=True, seed=7 if not dawn else 8)
    A.gulls(sk, [(820, 300, 1.0), (900, 340, .7), (330, 470, .55)], col="#4a3448" if not dawn else "#5a5068")
    fa = Plane()
    A.headland(fa, hor, x0=600, x1=1100, h=110, lx=930)
    A.far_shore(fa, hor, -20, 330, 30)
    se = A.sea_plane(sun, hor, bottom=1500, depth=460, dawn=dawn)
    A.boats(se, hor, [(110, 36, 100, .9), (720, 26, 80, .75), (840, 16, 50, .55)])
    pr = Plane()
    A.pier_deck(pr, hor, (640, hor), rail_side=-1, sun=sun, dawn=dawn)
    return sk, fa, se, pr

def s1_bucket(hero, dawn=False):
    cx, top, rx, ry, h = 210, 1500, 170, 52, 210
    hero.multiply(ellipse(cx + 20, top + h + 10, rx * 1.35, 30), (.4, .3, .35), alpha=.9, blur=10)
    B = K.bucket_outside(hero, cx, top, rx, ry, h, light=(-.5, -.5, .7), rim_dir=(-.8, -.5, 0), ink=13, sun_side=-1)
    F1.bucket_crabs(hero, B, cx, top, rx, ry)
    front_lip = D.path_diff(ellipse(cx, top, rx * 1.04, ry * 1.08), ellipse(cx, top - ry * .35, rx * 1.1, ry * 1.0))
    form(hero, front_lip, "#c4c8cc", light=(-.5, -.5, .7), shade="#6a6874", env=("#fff0d0", "#c8b6b0", "#6a5e68"), core=.0,
         rim="#fff0c8", rim_dir=(-.8, -.5, 0), rim_px=4, spec=(.7, 26), ink=10, R=10)
    K.bail(hero, cx, top, rx, 120, light=(-.5, -.5, .7), up=False, ink=10, rim_dir=(-.8, -.5, 0))

def deck_props(p, x, y, s=1.0, L=(-.5, -.5, .7), float_=True):
    """a coil of wet rope and a cork float on the boards: breaks the empty deck"""
    p.multiply(ellipse(x + 20 * s, y + 18 * s, 230 * s, 60 * s), (.45, .35, .4), alpha=.8, blur=14 * s)
    for k in range(6):
        rr = 200 * s - k * 30 * s
        pts = [(x + rr * math.cos(a), y + rr * .32 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)]
        p.stroke(pts, 34 * s, 34 * s, INK, taper=(0, 0))
        p.stroke(pts, 24 * s, 24 * s, "#9a7a54" if k % 2 else "#86663e", taper=(0, 0))
        p.stroke([(px, py - 6 * s) for px, py in pts[30:48]], 7 * s, 7 * s, "#f0c890", alpha=.6, taper=(.2, .2))
        for a in np.linspace(0, 2 * math.pi, 26)[::2]:
            px, py = x + rr * math.cos(a), y + rr * .32 * math.sin(a)
            p.stroke([(px - 6 * s, py - 6 * s), (px + 5 * s, py + 7 * s)], 3 * s, 3 * s, "#4a3420", alpha=.55)
    p.stroke([(x + 200 * s, y), (x + 260 * s, y + 70 * s), (x + 420 * s, y + 110 * s)], 34 * s, 30 * s, INK, taper=(0, 0))
    p.stroke([(x + 200 * s, y), (x + 260 * s, y + 70 * s), (x + 420 * s, y + 110 * s)], 24 * s, 20 * s, "#8a6a42", taper=(0, 0))
    if float_:
        fx, fy = x - 150 * s, y - 70 * s
        form(p, ellipse(fx, fy, 70 * s, 44 * s, -15), "#d8603a", light=L, shade="#7a2a24", core=.1, rim=RIMC2, rim_dir=(-1, -.3, 0), rim_px=6, spec=(.3, 20), ink=9 * s, R=40 * s)
        p.stroke([(fx - 66 * s, fy + 14 * s), (fx + 66 * s, fy - 16 * s)], 12 * s, 12 * s, "#f4ece0", alpha=.95, clip=rast(ellipse(fx, fy, 70 * s, 44 * s, -15)).full())

RIMC2 = "#ffcf8a"

def s1_fisherman(p, grip, blink=False):
    """waist-up from hip height, three-quarter, chin and beard underside showing; his arm up to the crab's shell"""
    hx, hy, r = 330, 900, 140
    yaw, pitch = -14, -16
    L = (-.45, -.55, .7)
    tor = [(hx - r * .5, hy + r * .78), (hx - r * 1.05, hy + r * 1.0), (hx - r * 1.3, hy + r * 1.55), (hx - r * 1.4, hy + r * 3.0),
           (hx - r * 1.45, 2000), (hx + r * 1.7, 2000), (hx + r * 1.62, hy + r * 3.0), (hx + r * 1.45, hy + r * 1.45),
           (hx + r * 1.12, hy + r * .98), (hx + r * .55, hy + r * .8)]
    bm = A.sweater_torso(p, tor, L, knit_box=(hx - 260, hy + 100, 1080, 1920), R=260)
    p.multiply(ellipse(hx - 10, hy + r * 1.1, r * 1.1, r * .45), (.55, .5, .6), alpha=.8, blur=26, clip=bm)
    fc = hx - r * .2
    A.bib_front(p, bm, fc, hy + r * 1.95, r * 1.05, L, ink=11)
    A.strap(p, bm, (fc - r * .55, hy + r * 1.95), (hx - r * .9, hy + r * .98), L, w=40, ink=9)
    A.strap(p, bm, (fc + r * .78, hy + r * 1.92), (hx + r * 1.0, hy + r * .95), L, w=40, ink=9)
    A.roll_collar(p, hx, hy, r, L, ink=11)
    # the near arm up to the crab: sleeve rolled, the bare forearm to the wrist, the ball hand over the back of the shell
    sh = (hx + r * 1.15, hy + r * 1.35)
    K.arm(p, sh, (grip[0] - 2, grip[1] + 40), A.NAVY, L, 46, rim_dir=(-1, -.3, 0), ink=12, w=50, bend=-.14, roll=.5)
    # calm, knowing half-smile (lead review): one corner up, lids half down, the near brow a touch raised
    spec = A.FSPEC(lid=.5 if not blink else 1.0, eyes="closed" if blink else "open", brows="smug", mouth="smirk", smirk_side=1, look=(.8, -.6),
                   tilt=-4, mouth_w=1.1)
    A.fish_head(p, hx, hy, r, yaw, pitch, L, (-1, -.15, 0), 12, spec)

def s1_crab(p, cam, phase, claw, eyes, step=0):
    """held: legs running in the air, claws reaching up and forward; eyes up (determined) / mid / down to the bucket"""
    ey = unit((0, 1, -.32)); ex = (1, 0, 0); ez = unit(np.cross(ex, ey))
    reach = [dict(R=dict(hand=(1.0, .55, 1.25), dir=(.25, .75, .6), open=42, k=1.08), L=dict(hand=(-.95, .35, 1.3), dir=(-.2, .6, .75), open=30, k=1.0)),
             dict(R=dict(hand=(.9, .3, 1.35), dir=(.2, .55, .8), open=30, k=1.08), L=dict(hand=(-1.0, .6, 1.2), dir=(-.25, .8, .55), open=44, k=1.0))][claw]
    stalk = {"up": (0, 1.0), "mid": (0, .1), "down": (0, -.8)}[eyes]
    look = {"up": (0, -1), "mid": (0, 0), "down": (-.2, .9)}[eyes]
    c = A.CrabA((0, 0, 0), ex=ex, ey=ey, ez=ez, s=1.0, look="hero", seed=3, legs=A.air_legs(phase, kick=.85, hang=-.62),
                claws=reach, eyes=dict(look=look, lid=.36, tilt=26, size=1.35, stalk=stalk))
    c.paint(p, cam, (-.35, -.2, .9), sun=(-30, 6, -40), ink=11, detail=.9, shadow_plane=False)
    return c

def s1_base(dawn=False):
    sk, fa, se, pr = s1_world(dawn)
    hz = A.haze_ramp(S1_HOR)
    img = D.compose([(sk, {}), (fa, dict(blur=1.8, haze=.42, haze_col="#f2c4a2" if not dawn else "#f8e0c0", desat=.15)),
                     (se, dict(blur=1.0, haze=hz, haze_col="#f2c4a2" if not dawn else "#f8e0c0", desat=.08)),
                     (pr, dict(blur=.8, haze=np.clip(.32 - (np.arange(H)[:, None] * np.ones((1, W)) - S1_HOR) / 1200, 0, .32).astype(np.float32), haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa)

def s1_picture(phase, claw, eyes, blink):
    base, info = A.base("s1", lambda: s1_base(False))
    cam = s1_cam()
    cp = Plane(); cp.ink_k = 1.3
    s1_crab(cp, cam, phase, claw, eyes)
    grip = cam.pt(v3(.0, -.12, -.9))     # the rear edge of the shell: the ball hand clutches it, the wrist below
    fish = Plane(); fish.ink_k = 1.35
    s1_fisherman(fish, grip, blink)
    A.hand(cp, grip[0], grip[1] + 6, 50, (-.45, -.55, .7), rd=(-1, -.3, 0), ink=12)
    hero = Plane()
    deck_props(hero, 800, 1720, .8)
    D.silhouette_rim(fish, (-1, -.15), "#ffd29a", width=8, k=.55)
    D.silhouette_rim(cp, (-1, .1), "#ffd29a", width=7, k=.6)
    D.silhouette_rim(hero, (-1, -.3), "#ffd29a", width=7, k=.45)
    img = D.compose([(fish, dict(blur=1.4, haze=.08, haze_col="#f0c09c")), (hero, dict(blur=.6)), (cp, {})], base=base)
    occ = np.clip(fish.a + cp.a + hero.a + info["fa"].a, 0, 1)
    return A.finish(img, "s1", S1_SUN, occ=occ, sky=info["sky"], hor=S1_HOR, haze_y=S1_HOR)

_S1_LEGS = {"s01_legs_a": 0, "s01_legs_pass1": 1, "s01_legs_b": 2, "s01_legs_pass2": 3}
def s1_state(lf, st):
    """read the beats (legs cycle drawing, claws blend, eyes blend up<->down, fisherman blink); own timing if absent"""
    h = _act(st, "hero_crab"); fm = _act(st, "fisherman")
    if h:
        phase = _S1_LEGS.get(h.get("legs.drawing"), (lf // 2) % 4)
        claw = 1 if _num(h.get("claws.blend"), 0) >= .5 else 0
        if h.get("claws.drawing") == "s01_claws_reach_b": claw = 1 - claw
        a, b, t = h.get("eyes.drawing"), h.get("eyes.drawing_b"), _num(h.get("eyes.blend"), 0)
        down = (1 - t) if a == "s01_stalks_down" else (t if b == "s01_stalks_down" else 0.0)
        if a == "s01_stalks_down" and b == "s01_stalks_down": down = 1.0
        eyes = "up" if down < .3 else ("mid" if down < .75 else "down")
        blink = bool(fm.get("blink"))
        return phase, claw, eyes, blink
    phase = (lf // 2) % 4
    claw = (lf // 8 + 1) % 2
    eyes = "up" if lf < 55 else "mid" if lf < 59 else "down" if lf < 73 else "mid" if lf < 77 else "up"
    return phase, claw, eyes, 28 <= lf < 31

def shot1(c, f, st):
    lf = st.get("lf", f)
    s = s1_state(lf, st)
    img = A.kept("s1_%d%d%s%d" % (s[0], s[1], s[2], s[3]), lambda: s1_picture(*s))
    put(c, st, img)
    SL.finish(c, vignette=0)


# =====================================================================================================================
# SHOT 38 (f3759-3845): frame 1's camera at DAWN: the hero crab free on the bucket's rim, then stepping over. Sincere.
# =====================================================================================================================
S38_RR, S38_H, S38_ANG = 1.5, 2.55, 108.0
def s38_cam():
    return K.Cam((1.1, -5.0, 7.4), (0, 0, 0), f=1560, cx=S1_CRAB[0], cy=S1_CRAB[1] + 20)


def s38_base():
    sk, fa, se, pr = s1_world(dawn=True)
    img = D.compose([(sk, {}), (fa, dict(blur=1.8, haze=.45, haze_col="#f8e0c0", desat=.15)),
                     (se, dict(blur=1.0, haze=A.haze_ramp(S1_HOR), haze_col="#f8e0c0", desat=.08)),
                     (pr, dict(blur=.8, haze=np.clip(.32 - (np.arange(H)[:, None] * np.ones((1, W)) - S1_HOR) / 1200, 0, .32).astype(np.float32), haze_col="#f6dcbc"))])
    return img, dict(sky=sk, fa=fa)

def s38_crate(p):
    """the empty fish crate behind, on the left, where the fisherman stood: open top, a coil of rope in it"""
    x0, y0, x1, y1 = 40, 1060, 330, 1300
    L = (-.5, -.5, .7)
    top = poly([(x0 + 30, y0 - 50), (x1 + 20, y0 - 46), (x1, y0), (x0, y0)])
    form(p, top, "#3a2a2a", light=L, shade="#1a1214", core=.3, ink=7, R=10)
    for k in range(4):
        ya, yb = y0 + k * (y1 - y0) / 4 + 3, y0 + (k + 1) * (y1 - y0) / 4 - 3
        form(p, poly([(x0, ya), (x1, ya), (x1, yb), (x0, yb)]), ["#8a6a52", "#7e5e48", "#86664e", "#7a5a44"][k], light=L, shade="#3e2a28",
             core=.15, grad=.5, rim=RIMC2, rim_dir=(-.7, -.7, 0), rim_px=4, ink=7, R=18)
    form(p, poly([(x1, y0), (x1 + 20, y0 - 46), (x1 + 20, y1 - 40), (x1, y1)]), "#5a4234", light=L, shade="#2e2020", core=.3, ink=7, R=10)
    p.multiply(poly([(x0, y1), (x1 + 20, y1 - 30), (x1 + 160, y1 + 10), (x0 + 60, y1 + 30)]), (.45, .35, .4), alpha=.8, blur=10)

def ground_shade(img, shape, col, alpha, blur, fade=None):
    """multiply a soft shadow shape into a finished numpy picture (premultiplied rgb), returns a copy"""
    m = np.zeros((H, W), np.float32)
    if shape[0] == "ell":
        _, x, y, rx, ry = shape; cv2.ellipse(m, (int(x), int(y)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    else:
        cv2.fillPoly(m, [np.array(shape, np.int32)], 1.0, cv2.LINE_AA)
    if blur: m = cv2.GaussianBlur(m, (0, 0), blur)
    if fade:     # strongest at fade[0], gone by fade[1]
        yy = np.arange(H, dtype=np.float32)[:, None]
        m = m * np.clip(1 - (yy - fade[0]) / (fade[1] - fade[0]), .15, 1)
    k = 1 - alpha * m[..., None] * (1 - np.array(col, np.float32))
    return img * k

def s38_picture(step, eyes):
    base, info = A.base("s38", s38_base)
    cam = s38_cam()
    a = math.radians(S38_ANG)
    C = v3(-S38_RR * math.cos(a), -.42, -S38_RR * math.sin(a))
    bp = Plane(); bp.ink_k = 1.3
    gp = Plane()     # on the boards, under the bucket: the long shadow toward us (sun behind), the wet ring, the contact
    bx = None
    top, bot = A.bucket_low(bp, cam, C, S38_RR, S38_H, sun_side=-1)
    bx = [p[0] for p in bot]; by = max(p[1] for p in bot); bc = (min(bx) + max(bx)) / 2; bw = (max(bx) - min(bx)) / 2
    base = ground_shade(base, [(bc - bw * .95, by - 10), (bc + bw * .95, by - 10), (bc + bw * 2.1, 1900), (bc - bw * .1, 1900)], (.62, .5, .56), .42, 30,
                        fade=(by, 1900))
    # the shadow broken up: board seams catching light, wet glints, the ramp of the fade (flat gate)
    r_ = np.random.default_rng(38)
    for k in range(9):
        y = by + 40 + k * (1900 - by) / 9 * (1 + .15 * k) * .55
        if y > 1880: break
        x0 = bc - bw * .2 + (y - by) * .25; x1 = bc + bw * 1.0 + (y - by) * .6
        gp.stroke([(x0, y), (x1, y + 6)], 3 + k * .5, 3 + k * .5, "#1e1418", alpha=.45, taper=(.2, .2))
        gp.stroke([(x0, y - 3 - k * .3), (x1, y + 3 - k * .3)], 1.5 + k * .3, 1.5 + k * .3, "#ffd8a8", alpha=.3, taper=(.2, .2))
    for _ in range(14):
        y = r_.uniform(by + 60, 1850); x = bc + r_.uniform(-.2, 1.4) * bw + (y - by) * .3
        w = 10 + (y - by) * .05
        gp.add(ellipse(x, y, w * 2.2, w * .3), "#ffe6c0", alpha=.35, blur=w * .25)
    base = ground_shade(base, ("ell", bc, by + 2, bw * 1.25, 34), (.4, .32, .36), .85, 12)
    gp.stroke([(bc - bw * 1.2, by + 18), (bc + bw * 1.15, by + 22)], 6, 4, "#ffe2b0", alpha=.35, blur=3, taper=(.3, .3))
    # the base ring: a dark band where the wall turns under
    bm_ = [(x, y) for x, y in bot]
    bp.stroke(bm_[6:-6], 16, 16, "#2e2a34", alpha=.8, taper=(.05, .05))
    bp.multiply(ellipse(bc, by + 4, bw * .98, 20), (.2, .16, .2), alpha=.95, blur=4)
    s38_bucket_detail(bp, cam, C, top)
    deck_props(bp, 900, 1760, .7, float_=False)
    cp = Plane()
    def snap(T):
        d = np.array([T[0] - C[0], 0, T[2] - C[2]]); n = np.linalg.norm(d) + 1e-9
        return np.array([C[0] + d[0] / n * S38_RR, -.42 + .1, C[2] + d[2] / n * S38_RR])
    if step == 0:      # standing on the rim, claws lowered and open, stalks up toward the sun
        ex, ey = (1, 0, 0), (0, 1, 0)
        legs = [(x * 1.05, -.42, z) for x, _, z in K.Crab.default_legs(spread=1.05)]
        claws = dict(R=dict(hand=(.75, -.05, 1.05), dir=(-.4, -.1, .9), open=26, k=1.05), L=dict(hand=(-.75, -.05, 1.02), dir=(.4, -.1, .9), open=22, k=1.0))
        c = A.CrabA((0, 0, 0), ex=ex, ey=ey, ez=None, s=1.0, look="hero", seed=3, legs=legs, claws=claws,
                    eyes=dict(look=(-.75, -.2), lid=.12, tilt=0, size=1.35, stalk=(0, 1.0)))
        c.snap = snap
    else:              # stepping over: the body tips forward, the front legs reach down the outside of the rim
        # a real step: the body tilted forward over the rim, the front TWO leg pairs over and down the outside wall,
        # the rear pairs still gripping the rim behind
        ey = unit((0, 1, .95)); ex = (1, 0, 0)
        legs = [(1.35, -1.6, 1.0), (1.75, -1.25, .45), (1.7, -.1, -.55), (1.1, .05, -1.05), (-1.35, -1.65, .95), (-1.75, -1.2, .4), (-1.7, -.1, -.55), (-1.1, .05, -1.05)]
        claws = dict(R=dict(hand=(.75, -.7, 1.0), dir=(-.2, -.8, .6), open=14, k=1.05), L=dict(hand=(-.75, -.7, .98), dir=(.2, -.8, .6), open=12, k=1.0))
        c = A.CrabA((0, .12, .4), ex=ex, ey=ey, ez=None, s=1.0, look="hero", seed=3, legs=legs, claws=claws,
                    eyes=dict(look=(-.7, -.1), lid=.15, tilt=0, size=1.35, stalk=(0, .9)))
    c.paint(cp, cam, (-.35, -.2, .9), sun=(-30, 6, -40), ink=11, detail=.9, shadow_plane=False)
    # contact shadows of the feet on the rim
    for i in range(8):
        P = cam.pt(c.joints[i][-1])
        bp.multiply(ellipse(P[0], P[1] + 6, 18, 7), (.35, .3, .35), alpha=.7, blur=4)
    D.silhouette_rim(cp, (-1, .1), "#fff0c8", width=8, k=.7)
    D.silhouette_rim(bp, (-1, -.2), "#ffe4b0", width=7, k=.45)
    img = D.compose([(gp, dict(blur=.6)), (bp, dict(blur=.4)), (cp, {})], base=base)
    occ = np.clip(bp.a + cp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s38", S1_SUN, occ=occ, sky=info["sky"], hor=S1_HOR, haze_y=S1_HOR, dawn=True, median=GRADE38)

GRADE38 = 42.0

def s38_bucket_detail(p, cam, C, top):
    """rivets under the rim, rust streaks running from them, a wet bright line on the rolled rim, and the tally scratches I II"""
    RR, Hh = S38_RR, S38_H
    def P(a, y, rr=1.0): return cam.pt(C + np.array([RR * rr * math.cos(a), y, RR * rr * math.sin(a)]))
    r_ = np.random.default_rng(3)
    for a in np.linspace(.35, math.pi - .35, 9):
        x, y = P(a, -.28, 1.002)
        form(p, ellipse(float(x), float(y), 7, 7), "#c8ccd2", light=(-.5, -.4, .7), shade="#5a5864", core=.1, spec=(.6, 6), ink=3, R=5)
        if r_.random() < .6:
            L = r_.uniform(.25, .7)
            x2, y2 = P(a + r_.normal(0, .01), -.28 - L * Hh * .6, .99)
            p.stroke([(float(x), float(y) + 6), (float(x2), float(y2))], 8, 2, "#8a4a26", alpha=.55, blur=1.5, taper=(.1, .7))
            p.stroke([(float(x) + 3, float(y) + 6), (float(x2) + 3, float(y2))], 3, 1, "#c27a3a", alpha=.4, taper=(.1, .8))
    # wet line along the rim's top
    p.stroke([(x, y - 9) for x, y in top[8:-8]], 4, 4, "#ffffff", alpha=.55, taper=(.2, .2))
    # the tally on the wall, front right: a bold gouge I and II (dark groove, scraped bright lip)
    for k, a in enumerate((1.05, 1.18, 1.26)):
        x0, y0 = P(a, -.85, 1.001); x1, y1 = P(a + .02, -1.45, 1.001)
        p.stroke([(float(x0), float(y0)), (float(x1), float(y1))], 9, 7, "#2a2630", alpha=.9, taper=(.15, .3))
        p.stroke([(float(x0) - 4, float(y0)), (float(x1) - 4, float(y1))], 3, 3, "#fff4e0", alpha=.8, taper=(.2, .3))

def shot38(c, f, st):
    lf = st.get("lf", f - 3759)
    d = drawing(st, "hero_crab", "")
    step = 1 if (d in ("rim_step_over", "s38_hero_rim_step_over") or (not d and f >= 3797)) else 0
    img = A.kept("s38_%d" % step, lambda: s38_picture(step, "up"))
    put(c, st, img)


# =====================================================================================================================
# SHOT 4 (f232-301): TOP-DOWN straight into the open bucket: the rim empty, the hero's stalks up at the lens
# =====================================================================================================================
S4_R, S4_HB, S4_WY = 15.0, 30.0, 1.6

def s4_cam():
    return K.Cam((0, S4_HB + 40, 0.0), (0, 0, 0), up=(0, 0, -1), f=1387, cx=540, cy=750)

def s4_crab_at(sx, sy, cam, yaw, look, seed, eyes, s=3.2, claws=None, legs=None):
    d = cam.e[1] - 1.0
    x = (sx - cam.cx) / cam.f * d; z = (sy - cam.cy) / cam.f * d
    a = math.radians(yaw)
    ez = v3(math.sin(a), 0, -math.cos(a)); ex = unit(np.cross((0, 1, 0), ez)) * -1
    return A.CrabA((x, 1.35, z), ex=ex, ey=(0, 1, 0), ez=ez, s=s, look=look, seed=seed, eyes=eyes, claws=claws, legs=legs)

def s4_picture(blink=False):
    cam = s4_cam()
    BV = A.BucketView(cam, R=S4_R, Hb=S4_HB, Wy=S4_WY, sun=(-.55, .62, -.55))
    deck = BV.paint_deck(); rim = BV.paint_rim(); wall, wat = BV.paint_inside(caustic=.9, lit_col="#e6c294", shadow="#7a6a78")
    crabs = Plane(); crabs.ink_k = .9
    Lw = (-.3, 1.0, -.3); sunw = (-60, 80, -60)
    specs = [(375, 640, 150, "olive", 11, dict(look=(.5, .5), lid=.35, tilt=8, size=1.4)),
             (715, 625, 215, "brown", 12, dict(look=(-.5, .5), lid=.4, tilt=6, size=1.4)),
             (370, 1000, 30, "green", 13, dict(look=(.4, -.5), lid=.3, tilt=4, size=1.4)),
             (770, 1040, -40, "puller", 14, dict(look=(-.6, -.3), lid=.55, tilt=0, size=1.45))]
    for sx, sy, yaw, look, sd, eyes in specs:
        c = s4_crab_at(sx, sy, cam, yaw, look, sd, eyes, s=3.9 if look != "puller" else 4.2)
        c.paint(crabs, cam, Lw, sun=sunw, ink=8, detail=.7, shadow_plane=True)
    hero = Plane(); hero.ink_k = 1.3
    c = s4_crab_at(540, 830, cam, 0, "hero", 3, dict(look=(0, 0), lid=1.0 if blink else .3, tilt=22, size=1.9, stalk=(0, 2.2)), s=4.5,
                   claws=dict(R=dict(hand=(.7, .1, 1.1), dir=(-.3, .3, .9), open=30), L=dict(hand=(-.7, .1, 1.05), dir=(.3, .3, .9), open=26)))
    c.paint(hero, cam, Lw, sun=sunw, ink=10, detail=1.0, shadow_plane=True)
    # ripples round every crab in the shallow water
    rp = Plane()
    for sx, sy in [(x, y) for x, y, *_ in specs] + [(540, 830)]:
        for k, rr in enumerate((125, 165)):
            pts = [(sx + rr * math.cos(t), sy + rr * .92 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)]
            rp.stroke(pts, 4, 4, "#ffe6c0", alpha=.35 - k * .12, blur=1.5, taper=(0, 0))
    m = (BV.inside & BV.BI.water).astype(np.float32)
    rp.rgb *= m[..., None]; rp.a *= m
    D.silhouette_rim(hero, (-1, -1), "#ffd29a", width=7, k=.6)
    D.silhouette_rim(crabs, (-1, -1), "#ffd29a", width=6, k=.45)
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    img = D.compose([(deck, dict(blur=.6)), (wall, dict(blur=.6, haze=.08, haze_col="#f0c6a0")), (wat, dict(blur=.8)), (rp, {}),
                     (crabs, dict(blur=.5, haze=.06, haze_col="#c8a8a8")), (hero, {}), (rim, dict(blur=.3))])
    occ = np.clip(hero.a + crabs.a, 0, 1)
    return A.finish(img, "s4", (540, 760), occ=occ, glow_k=.35, sun_r=260, wide=520, wide_k=.14, rays_k=0, bloom_k=.3, vig=.2, core_occ=.9)

def shot4(c, f, st):
    blink = bool(_act(st, "hero_crab").get("blink")) if _act(st, "hero_crab") else (30 <= st.get("lf", f - 232) < 33)
    img = A.kept("s4_%d" % blink, lambda: s4_picture(blink))
    put(c, st, img)


# ----------------------------------------------------------------------------- sprites (things that move every frame)
_SPR = {}
def sprite(name, fn, gkey=None):
    """fn() -> Plane; kept as a trimmed premultiplied image + its top-left offset. gkey: graded with that shot's fixed grade"""
    def build():
        pl = fn()
        rgb, a = A.compose_rgba([(pl, {})])
        if gkey: rgb = A.grade_fixed(rgb, gkey)
        return rgb, a
    img = A.kept("spr_" + name, build)
    if name not in _SPR: _SPR[name] = SL.trim(img)
    return _SPR[name]

def draw_sprite(c, spr, ax, ay, x, y, s=1.0, rot=0.0, alpha=1.0):
    """draw a trimmed sprite so that its frame point (ax, ay) lands on (x, y), scaled by s about that point"""
    img, (ox, oy) = spr
    if img is None: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(-ax, -ay)
    c.drawImage(img, ox, oy, LIN, skia.Paint(Alphaf=alpha) if alpha < 1 else None)
    c.restore()


# =====================================================================================================================
# SHOT 2 (f86-152): HIGH over the bucket rim: the hand lets go from the top edge; the crab drops into the crowd
# =====================================================================================================================
S2_R, S2_HB, S2_WY = 15.0, 30.0, 10.0
S2_SUN = (70, 40)

def s2_cam():
    T = v3(0, 9, 0); a = math.radians(60)
    return K.Cam(T + 64 * v3(0, math.sin(a), math.cos(a)), T, f=1500, cx=540, cy=900)

S2_HAND = (548, 250)
def _ray(cam, x, y, t):
    d = unit(cam.fwd + (x - cam.cx) / cam.f * cam.r - (y - cam.cy) / cam.f * cam.u)
    return cam.e + d * t
S2_START = _ray(s2_cam(), 552, 400, 34.0)        # the crab's centre held under the hand (world)
S2_END = v3(0.5, 10.5, -.5)     # in the water among the crowd

def s2_base():
    cam = s2_cam()
    BV = A.BucketView(cam, R=S2_R, Hb=S2_HB, Wy=S2_WY, sun=(-.5, .55, -.65))
    deck = BV.paint_deck(); rim = BV.paint_rim(); outer = BV.paint_outer(); wall, wat = BV.paint_inside(caustic=.9, lit_col="#e6c294", shadow="#7a6a78")
    crabs = Plane(); crabs.ink_k = .85
    Lw = (-.3, 1.0, .4); sunw = (-80, 60, -90)
    for x, z, yaw, look, sd in [(-7.5, -3, 160, "olive", 11), (7.0, -2.5, 200, "brown", 12), (-6.0, 6.0, 30, "green", 13), (6.5, 6.5, -20, "puller", 14), (.5, -8.5, 180, "rust", 15)]:
        a = math.radians(yaw); ez = v3(math.sin(a), 0, math.cos(a)); ex = unit(np.cross((0, 1, 0), ez))
        c = A.CrabA((x, S2_WY + .5, z), ex=ex, ey=(0, 1, 0), ez=ez, s=3.3, look=look, seed=sd,
                    eyes=dict(look=(0, -.8), lid=.3, tilt=0, size=1.4, stalk=(0, 1.6)),
                    claws=dict(R=dict(hand=(.8, .5, 1.0), dir=(.1, .9, .4), open=30), L=dict(hand=(-.8, .5, 1.0), dir=(-.1, .9, .4), open=26)))
        c.paint(crabs, cam, Lw, sun=sunw, ink=7, detail=.6, shadow_plane=True)
    m = BV.inside.astype(np.float32); crabs.rgb *= m[..., None]; crabs.a *= m
    D.silhouette_rim(crabs, (-1, -1), "#ffd29a", width=5, k=.4)
    img = D.compose([(deck, dict(blur=.7)), (outer, dict(blur=.4)), (wall, dict(blur=.6, haze=.1, haze_col="#f0c6a0")), (wat, dict(blur=.8)),
                     (crabs, dict(blur=.6, haze=.1, haze_col="#9aa8b0")), (rim, dict(blur=.3))])
    return img, dict(BV=BV)

def s2_arm(p, opened):
    """the fisherman's sleeve from the top edge and his ball hand, foreshortened toward us (the hand bigger than the sleeve)"""
    L = (-.5, -.6, .6); rd = (-.7, -.7, 0)
    hx, hy = S2_HAND
    sl = D.taper_poly([(hx - 70, -40), (hx - 35, 90), (hx - 8, 190)], 120, 150, taper=(0, 0))
    m = form(p, sl, A.NAVY, light=L, shade="#1c2232", core=.05, grad=.8, bounce="#6a5a6a", rim=RIMC2, rim_dir=rd, rim_px=10, ink=13, R=70).full()
    K.knit(p, m, (hx - 160, -40, hx + 100, 220), "#0e1424", step=26, a=.35)
    # rolled cuff, then the hand
    cuff = D.taper_poly([(hx - 80, 160), (hx - 6, 186), (hx + 72, 176)], 46, 46, taper=(.15, .15))
    form(p, cuff, "#3c5070", light=L, shade="#1c2232", core=.1, rim=RIMC2, rim_dir=rd, rim_px=6, ink=11, R=20)
    if opened:   # released: the hand lifts and turns, the shell gone
        A.hand(p, hx + 6, hy - 14, 84, L, rd=rd, ink=13)
        for k, (dx, dy) in enumerate([(-70, 90), (0, 106), (70, 90)]):
            p.stroke([(hx + dx * .8, hy + dy * .8), (hx + dx, hy + dy)], 7, 3, INK, alpha=.8, taper=(.1, .6))
    else:
        A.hand(p, hx, hy, 84, L, rd=rd, ink=13)

def s2_picture(opened):
    base, info = A.base("s2", s2_base)
    arm = Plane(); arm.ink_k = 1.35
    s2_arm(arm, opened)
    D.silhouette_rim(arm, (-.7, -.7), "#ffd29a", width=8, k=.6)
    img = D.compose([(arm, {})], base=base)
    return A.finish(img, "s2", S2_SUN, occ=arm.a, glow_k=.0, sun_r=200, wide=900, wide_k=.3, rays_k=0, bloom_k=.32, vig=.18)

def s2_crab(k):
    """the hero from the back (we look down on his shell), legs flailing: 2 drawings"""
    def fn():
        cam = s2_cam()
        p = Plane()
        legs = [(x * (1.1 if k else .95), -.2 + (.25 if (i + k) % 2 else -.35), zz * (1.15 if k else .9)) for i, (x, _, zz) in enumerate(K.Crab.default_legs(1.1))]
        c = A.CrabA(tuple(S2_START), ex=(1, 0, 0), ey=unit((0, 1, .25)), ez=None, s=2.9, look="hero", seed=3, legs=legs,
                    claws=dict(R=dict(hand=(1.0, .4, .9), dir=(.6, .5, .5), open=40 if k else 25), L=dict(hand=(-1.0, .3, .95), dir=(-.6, .4, .5), open=25 if k else 42)),
                    eyes=dict(look=(0, .5), lid=0, tilt=-10, size=1.5, stalk=(0, -.3), wide=True))
        c.paint(p, cam, (-.3, 1, .4), sun=(-80, 60, -90), ink=10, detail=.9, shadow_plane=False)
        D.silhouette_rim(p, (-.7, -.7), "#ffd29a", width=6, k=.55)
        return p
    return fn

def _act(st, aid):
    return (st.get("actors") or {}).get(aid) or {}

def _num(v, d=0.0):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else d

def shot2(c, f, st):
    lf = st.get("lf", f - 86)
    hand = _act(st, "fisherman_hand"); hero = _act(st, "hero_crab")
    hb = _num(hand.get("blend"), 0.0) if hand.get("drawing_b") == "s02_hand_release" else (1.0 if hand.get("drawing") == "s02_hand_release" else 0.0)
    if not hand: hb = 1.0 if lf >= 41 else 0.0
    opened = hb >= .5
    falling = hero.get("drawing") == "s02_hero_back_fall" if hero else lf >= 48
    img = A.kept("s2_%d" % opened, lambda: s2_picture(opened))
    cam = s2_cam()
    P0 = cam.pt(S2_START); r0 = cam.rad(S2_START, 1)
    with SL.camera(c, st):
        c.drawImageRect(img, skia.Rect.MakeLTRB(-60, -100, W + 60, H + 100), LIN)
        c.drawImage(img, 0, 0, LIN)
        dy = _num(hero.get("dy"), 0.0) if hero else (min(1, max(0, (lf - 48) / 18.0)) ** 2 * 560)
        t = min(1.0, max(0.0, dy / 560.0)) if falling else 0.0
        if t < .97:
            P = S2_START + (S2_END - S2_START) * t
            q = cam.pt(P); sc = cam.rad(P, 1) / r0
            kk = (lf // 6) % 2
            spr = sprite("s2crab%d" % kk, s2_crab(kk), gkey="s2")
            draw_sprite(c, spr, P0[0], P0[1], q[0], q[1], sc, rot=t * 40.0)
        if falling and t >= .97:   # the splash (only in the shot's last frames)
            q = cam.pt(S2_END)
            p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .97, .9, .9))
            pk = skia.Paint(AntiAlias=True, Color=skia.Color4f(.2, .14, .18, .9), Style=skia.Paint.kStroke_Style, StrokeWidth=3)
            rr = 40
            c.drawOval(skia.Rect.MakeXYWH(q[0] - rr * 1.6, q[1] - rr * .5, rr * 3.2, rr), pk)
            for i in range(9):
                a = math.pi * (.1 + .8 * i / 8)
                x = q[0] - math.cos(a) * rr * 1.5; y = q[1] - math.sin(a) * rr * 1.7
                c.drawCircle(x, y, 7, pk); c.drawCircle(x, y, 7, p)
        if not opened:
            hold = sprite("s2hand", lambda: (lambda pl: (s2_arm(pl, False), pl)[1])(Plane()), gkey="s2")
            draw_sprite(c, hold, 0, 0, 0, 0, 1.0)


# =====================================================================================================================
# SHOT 3 (f153-231): WAIST-HEIGHT 3/4 REAR from the sea side: the fisherman's back against the sun, lid at the hip, the flick
# =====================================================================================================================
S3_SUN, S3_HOR = (300, 860), 1180
S3_HEAD = (610, 600, 195)
S3_L = (-.55, -.35, .35); S3_RD = (-1, .05, 0)
S3_LF = (-.45, -.3, .75)     # round 2: he faces us, so more front fill on the figure (the back light stays in the rim)

def s3_base():
    """LOW angle from the sea side: big sky, the sun low beside his shoulder, the pier running away under him"""
    sun, hor = S3_SUN, S3_HOR
    sk = A.sky_plane(sun, clouds=True, seed=11)
    A.gulls(sk, [(160, 380, .8), (240, 420, .55), (930, 300, .6)])
    fa = Plane()
    A.headland(fa, hor, x0=-20, x1=560, h=130, lx=130, side=-1)
    A.far_shore(fa, hor, 640, 1100, 40)
    se = A.sea_plane(sun, hor, bottom=1500, depth=300)
    A.boats(se, hor, [(900, 26, 80, .7)])
    pr = Plane()
    A.pier_deck(pr, hor, (520, hor), rail_side=1, sun=sun, width=260, top_w=(40, 50), posts=5)
    hz = A.haze_ramp(hor)
    img = D.compose([(sk, {}), (fa, dict(blur=1.8, haze=.45, haze_col="#f2c4a2", desat=.15)), (se, dict(blur=1.0, haze=hz, haze_col="#f2c4a2", desat=.08)),
                     (pr, dict(blur=1.2, haze=.1, haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa)

# round 2: 3/4 FRONT, face toward camera-left. The screen-left hand: lid at the near hip, drawn ACROSS the body past the far
# hip (a backhand wind-up), then the flick out high to the left. He never looks at the lid (eyes on the bucket, off frame right).
def s3_hand(state):
    hx, hy, r = S3_HEAD
    return {"hip": (hx - r * 1.35, hy + r * 3.05), "windup": (hx + r * 1.3, hy + r * 2.85), "flick": (hx - r * 2.55, hy + r * 1.1)}[state]

def s3_lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

def s3_figure(p, pose, t):
    """waist-up, low, 3/4 front. Wind-up: shoulders coil toward the far hip, the body leans right; flick: they open and lean left.
    Careless half-smile, lids low, eyes on the bucket (off right), not on the lid."""
    hx, hy, r = S3_HEAD
    a, b = pose
    P = s3_lerp(s3_hand(a), s3_hand(b), t)
    if (a, b) == ("hip", "windup"):
        P = (P[0], P[1] + math.sin(math.pi * min(1, max(0, t))) * r * .35)     # under the belly: a low arc
        coil = min(1.0, max(-.1, t))
    else:
        P = (P[0], P[1] - math.sin(math.pi * min(1, max(0, t))) * r * .9)      # the flick: a high arc out to the left
        coil = 1.0 - min(1.0, max(0.0, t)) * 1.6
    lean = r * .3 * coil
    has_lid = not (a == "windup" and b == "flick" and t > .35)
    hdx = lean * .3
    sh = (hx + hdx - r * 1.0 + lean * .3, hy + r * 1.3)
    arm = dict(sh=sh, hand=P, bend=.28 if P[0] > hx - r * .6 else -.2, roll=.55, hr=r * .28, w=r * .34)
    def lid_at(pp, bm):
        if not has_lid: return
        if P[0] > hx - r * .6: A.lid(pp, P[0] + r * .32, P[1] - r * .05, r * .4, r * .66, rot=14, L=S3_L, rd=S3_RD, ink=12, inside=False, handle=False)
        else: A.lid(pp, P[0] - r * .42, P[1] + r * .02, r * .4, r * .7, rot=-14, L=S3_L, rd=S3_RD, ink=12, inside=True, handle=False)
    spec = A.FSPEC(lid=.6, brows="smug", mouth="smirk", smirk_side=1, look=(.55, .35), tilt=-3 + 6 * coil, marks=("crow",), mouth_w=1.5)
    far = dict(sh=(hx + hdx + r * 1.1, hy + r * 1.3), hand=(hx + hdx + r * 1.55 + lean * .2, hy + r * 3.1), hr=r * .27, w=r * .33, bend=.15, roll=.6)
    A.fisher_fig(p, hx + hdx, hy, r, -34 + 8 * coil, 6, S3_LF, S3_RD, spec, ink=14, view="front", arms_back=[far], arms_front=[arm], bottom=2000,
                 wide=1.06, lean=lean, between=lid_at, tex=True)
    if (a, b) == ("windup", "flick") and .15 < t < .9:      # the flick's arc: two swept trails behind the hand
        W0 = s3_hand("windup")
        for k, off in enumerate((0, r * .18)):
            pts = []
            for u in np.linspace(max(0, t - .55), t, 14):
                q = s3_lerp(W0, s3_hand("flick"), u); pts.append((q[0], q[1] - math.sin(math.pi * u) * r * .9 + off))
            p.stroke(pts, 2, r * .12 - k * r * .04, "#fff2d8", alpha=.75 - k * .3, taper=(1.0, .1), blur=2)

def s3_picture(pose, tq):
    base, info = A.base("s3", s3_base)
    fp = Plane(); fp.ink_k = 1.35
    s3_figure(fp, pose, tq)
    D.silhouette_rim(fp, (-1, .05), "#ffd8a0", width=12, k=.9)
    img = D.compose([(fp, {})], base=base)
    occ = np.clip(fp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s3", S3_SUN, occ=occ, sky=info["sky"], hor=S3_HOR, haze_y=S3_HOR, core_occ=.85)

def s3_lid_sprite(k):
    def fn():
        pl = Plane(); pl.ink_k = 1.3
        A.lid_spin(pl, 200, 200, 120, k, L=S3_L, rd=S3_RD, ink=11)
        D.silhouette_rim(pl, (-1, .05), "#ffd8a0", width=7, k=.7)
        return pl
    return fn

def shot3(c, f, st):
    lf = st.get("lf", f - 153)
    fm = _act(st, "fisherman"); ld = _act(st, "lid")
    a = {"s03_fish_lid_hip": "hip", "s03_fish_windup": "windup", "s03_fish_flick": "flick"}
    if fm:
        da, db = a.get(fm.get("drawing"), "hip"), a.get(fm.get("drawing_b") or fm.get("drawing"), "hip")
        t = _num(fm.get("blend"), 0.0)
        if da == db:
            pose, t = (("windup", "flick"), 0.0) if da == "windup" else ((("windup", "flick"), 1.0) if da == "flick" else (("hip", "windup"), 0.0))
        else: pose = (da, db)
    else:
        if lf < 32: pose, t = ("hip", "windup"), 0.0
        elif lf < 44: pose, t = ("hip", "windup"), min(1, (lf - 32) / 10)
        else: pose, t = ("windup", "flick"), min(1.0, (lf - 44) / 8)
    tq = round(t * 12) / 12.0
    img = A.kept("s3_%s%s%.3f" % (pose[0], pose[1], tq), lambda: s3_picture(pose, tq))
    put(c, st, img)
    # the lid in flight. (The beats' `fly` channel is not 0 at the release - it reads .58 while still attached - so the arc runs
    # on its own clock: released on f201, off frame left on f217, as the timing table says.)
    attached = 1.0 if lf < 48 else 0.0
    fly = min(1, max(0, (lf - 48) / 16))
    if attached < .5 and fly < 1.0:
        r = S3_HEAD[2]
        P0 = s3_lerp(s3_hand("windup"), s3_hand("flick"), .7); P0 = (P0[0] - r * .45, P0[1] - math.sin(math.pi * .7) * r * .9)
        P2 = (-260, P0[1] - 380); Pm = ((P0[0] + P2[0]) / 2 - 40, (P0[1] + P2[1]) / 2 - 260)
        u = fly
        x = (1 - u) ** 2 * P0[0] + 2 * (1 - u) * u * Pm[0] + u * u * P2[0]
        y = (1 - u) ** 2 * P0[1] + 2 * (1 - u) * u * Pm[1] + u * u * P2[1]
        k = {"s03_lid_spin_a": 0, "s03_lid_spin_b": 1, "s03_lid_spin_c": 2, "s03_lid_spin_d": 3}.get(ld.get("drawing") if ld else None, lf % 4)
        spr = sprite("s3lid%d" % k, s3_lid_sprite(k), gkey="s3")
        with SL.camera(c, st):
            if fly < .2:
                for j in range(1, 4): draw_sprite(c, spr, 200, 200, x + j * 22, y + j * 10, 1.0, alpha=.22)
            draw_sprite(c, spr, 200, 200, x, y, 1.0)


# =====================================================================================================================
# SHOT 5 (f302-414): OVER THE FISHERMAN'S SHOULDER toward the land end: the passer-by walks in, the lid rolls to his feet
# =====================================================================================================================
S5_SUN, S5_HOR = (250, 640), 860
S5_PB = (430, 1262, 108)          # passer-by resting x, ground y, head r
S5_L = (-.5, -.5, .6); S5_RD = (-1, -.2, 0)

def s5_base():
    sun, hor = S5_SUN, S5_HOR
    sk = A.sky_plane(sun, clouds=True, seed=12)
    A.gulls(sk, [(720, 330, .8), (800, 370, .55)])
    fa = Plane()
    A.headland(fa, hor, x0=-20, x1=470, h=110, lx=110, side=-1)
    # the land end: a row of harbour sheds and a lamp post at the far end of the pier
    for k, (x, w, h, col) in enumerate([(560, 120, 70, "#9a7488"), (690, 160, 92, "#8a6a7e"), (860, 140, 64, "#a07a8c"), (990, 140, 84, "#8e6e82")]):
        shp = poly([(x - w / 2, hor + 2), (x - w / 2, hor - h), (x, hor - h - 34), (x + w / 2, hor - h), (x + w / 2, hor + 2)])
        fa.flat(shp, col); fa.ink(shp, 3, "#6a4a62", alpha=.6)
        for j in range(2): fa.flat(poly([(x - w * .3 + j * w * .35, hor - h * .6), (x - w * .15 + j * w * .35, hor - h * .6), (x - w * .15 + j * w * .35, hor - h * .3), (x - w * .3 + j * w * .35, hor - h * .3)]), "#ffd8a0", alpha=.8)
    A.far_shore(fa, hor, 420, 1100, 20)
    se = A.sea_plane(sun, hor, bottom=1500, depth=460)
    A.boats(se, hor, [(150, 40, 100, .85)])
    pr = Plane()
    A.pier_deck(pr, hor, (470, hor), rail_side=1, sun=sun, width=120, top_w=(28, 36))
    deck_props(pr, 180, 1250, .55)
    hz = A.haze_ramp(hor)
    img = D.compose([(sk, {}), (fa, dict(blur=1.8, haze=.45, haze_col="#f2c4a2", desat=.15)), (se, dict(blur=1.0, haze=hz, haze_col="#f2c4a2", desat=.08)),
                     (pr, dict(blur=.8, haze=np.clip(.3 - (np.arange(H)[:, None] * np.ones((1, W)) - hor) / 1200, 0, .3).astype(np.float32), haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa)

def s5_fisher(p):
    """near shape: the back of his beanie, his ear and the shoulder in the sweater, lower right"""
    hx, hy, r = 905, 1105, 185
    A.fisher_fig(p, hx, hy, r, -128, 10, S5_L, S5_RD, None, ink=16, view="back", bottom=2000, wide=1.1)

def s5_picture():
    base, info = A.base("s5", s5_base)
    fp = Plane(); fp.ink_k = 1.35
    s5_fisher(fp)
    fp.rgb *= .85
    D.silhouette_rim(fp, (-1, -.2), "#ffd8a0", width=12, k=.8)
    img = D.compose([(fp, dict(blur=2.2))], base=base)       # near and soft: the focus is on the passer-by
    occ = np.clip(fp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s5", S5_SUN, occ=occ, sky=info["sky"], hor=S5_HOR, haze_y=S5_HOR, wide_k=.3)

S5_DRAW = {"s05_pb_walk_a": ("walk", 0), "s05_pb_walk_pass1": ("walk", 1), "s05_pb_walk_b": ("walk", 2), "s05_pb_walk_pass2": ("walk", 3),
           "s05_pb_stop": ("stand", 0), "s05_pb_bend_1": ("bend", 20), "s05_pb_bend_2": ("bend", 45), "s05_pb_bend_pick": ("pick", 62)}

def s5_pb_sprite(name):
    kind, v = S5_DRAW[name]
    def fn():
        pl = Plane(); pl.ink_k = 1.3
        x, g, r = S5_PB
        spec = A.PSPEC(look=(.3, .3), brows="calm", mouth="flat", lid=.1)
        if kind == "walk":
            sw = [-.45, 0, .45, 0][v]
            A.pb_full(pl, x, g, r, S5_L, S5_RD, spec, yaw=40, legs=("walk", v), bend=5,
                      arms=dict(near=(x + r * (1.25 + sw * 1.4), g - r * 3.3), far=(x - r * (1.0 + sw * 1.2), g - r * 3.35)))
        elif kind == "stand":
            A.pb_full(pl, x, g, r, S5_L, S5_RD, A.PSPEC(look=(.4, .8), brows="raised", mouth="o"), yaw=40)
        elif kind == "bend":
            A.pb_full(pl, x, g, r, S5_L, S5_RD, A.PSPEC(look=(.4, .9), brows="raised", mouth="o"), yaw=40, bend=v,
                      arms=dict(near=(x + r * (1.4 + v / 40), g - r * (3.0 - v / 25)), far=(x + r * (.4 + v / 45), g - r * (3.0 - v / 25))))
        else:
            lx, ly = x + r * 1.5, g - r * .3
            A.pb_full(pl, x, g, r, S5_L, S5_RD, A.PSPEC(look=(.5, 1.0), brows="raised", mouth="o"), yaw=40, bend=v,
                      arms=dict(near=(lx + r * .55, ly - r * .1), far=(lx - r * .45, ly - r * .15)), lid_at=(lx, ly))
        D.silhouette_rim(pl, (-1, -.2), "#ffd8a0", width=5, k=.6)
        return pl
    return fn

def s5_lid_sprite(k):
    def fn():
        pl = Plane()
        x, g, r = S5_PB
        cx, cy = x + r * 1.5, g - r * .55
        A.lid(pl, cx, cy, r * .22, r * .55, rot=(-8 if k == 0 else 8), L=S5_L, rd=S5_RD, ink=8, inside=False, handle=False)
        pl.multiply(ellipse(cx + 8, g - r * .02, r * .5, r * .1), (.45, .35, .4), alpha=.7, blur=4)
        D.silhouette_rim(pl, (-1, -.2), "#ffd8a0", width=4, k=.6)
        return pl
    return fn

def shot5(c, f, st):
    lf = st.get("lf", f - 302)
    img = A.kept("s5", s5_picture)
    pb = _act(st, "passerby"); ld = _act(st, "lid")
    name = pb.get("drawing") if pb.get("drawing") in S5_DRAW else ("s05_pb_walk_a" if lf < 40 else "s05_pb_bend_pick")
    dx = _num(pb.get("dx"), 0.0); dy = _num(pb.get("dy"), 0.0)
    with SL.camera(c, st):
        c.drawImageRect(img, skia.Rect.MakeLTRB(-60, -100, W + 60, H + 100), LIN)
        c.drawImage(img, 0, 0, LIN)
        if ld.get("visible", True) and not name.endswith("pick"):
            k = (lf // 4) % 2 if _num(ld.get("dx"), 0) < -1 else 0
            spr = sprite("s5lid%d" % k, s5_lid_sprite(k), gkey="s5")
            draw_sprite(c, spr, 0, 0, _num(ld.get("dx"), 0.0), 0, 1.0)
        spr = sprite("s5_" + name, s5_pb_sprite(name), gkey="s5")
        draw_sprite(c, spr, 0, 0, dx, dy, 1.0)
        # the near fisherman stays on top (drawn again from the picture's near layer would need a mask: he is kept clear of the walk path)


def frac(act, prefix, b_name):
    """how far the part (prefix '' for the body, 'eyes.' ...) is toward the state b_name: 0..1 (with wind-up/settle overshoot)"""
    a = act.get(prefix + "drawing"); b = act.get(prefix + "drawing_b") or a; t = _num(act.get(prefix + "blend"), 0.0)
    if a == b: return 1.0 if a == b_name else 0.0
    if b == b_name: return t
    if a == b_name: return 1.0 - t
    return 0.0

def mouth_of(act, closed="flat"):
    m = act.get("mouth")
    return m if m in ("talk", "open", "o") else closed


# =====================================================================================================================
# SHOT 6 (f415-521): HIGH 3/4 on the worried man: the lid at his chest, he leans back and offers it; eyes dart to the bucket
# =====================================================================================================================
S6_HEAD = (420, 610, 175)
S6_L = (-.55, -.5, .55); S6_RD = (-1, -.45, 0)

def s6_base():
    pr = Plane()
    A.pier_deck(pr, -1400, (700, -1400), rail_side=1, posts=0, width=150, top_w=(30, 40), sun=(-200, 200))
    # the bucket below right, seen from above: crabs crowd the bottom
    bk = Plane()
    cx, top, rx, ry, h = 860, 1540, 165, 80, 170
    bk.multiply(ellipse(cx + 50, top + h + 20, rx * 1.4, 50), (.4, .3, .35), alpha=.9, blur=14)
    B = K.bucket_outside(bk, cx, top, rx, ry, h, light=S6_L, rim_dir=(-.9, -.4, 0), ink=11, sun_side=-1)
    F1.bucket_crabs(bk, B, cx, top, rx, ry)
    front_lip = D.path_diff(ellipse(cx, top, rx * 1.04, ry * 1.08), ellipse(cx, top - ry * .35, rx * 1.1, ry * 1.0))
    form(bk, front_lip, "#c4c8cc", light=S6_L, shade="#6a6874", env=("#fff0d0", "#c8b6b0", "#6a5e68"), core=.0, rim="#fff0c8",
         rim_dir=(-.8, -.5, 0), rim_px=4, spec=(.7, 26), ink=9, R=10)
    deck_props(pr, 210, 1640, .6, float_=False)
    # the passer-by's long shadow on the boards toward lower right
    pr.multiply(poly([(330, 1100), (620, 1080), (1100, 1500), (900, 1600)]), (.5, .38, .42), alpha=.7, blur=40)
    img = D.compose([(pr, dict(blur=.8)), (bk, dict(blur=.6))])
    return img, dict(bk=bk)

def s6_figure(p, lean, eyes_down, mouth):
    hx, hy, r = S6_HEAD
    hip = (hx + 40, hy + r * 4.3)
    ang = -8.0 * lean                     # leaning back = away from the fisherman (screen right)
    H_ = A._rot((hx, hy), hip, ang)
    sh_n = A._rot((hx + r * 1.0, hy + r * 1.3), hip, ang); sh_f = A._rot((hx - r * .95, hy + r * 1.3), hip, ang)
    # the lid: at the chest (t=0) -> out at arm's length toward the fisherman (t=1)
    c0 = A._rot((hx + r * .25, hy + r * 2.05), hip, ang); c1 = (hx + r * 2.75, hy + r * 1.75)
    lc = (c0[0] + (c1[0] - c0[0]) * lean, c0[1] + (c1[1] - c0[1]) * lean - math.sin(math.pi * min(1, max(0, lean))) * r * .25)
    lrx = r * (.78 - .3 * lean); lry = r * (.55 + .12 * lean)
    hands = ((lc[0] - lrx * .95, lc[1] + lry * .1), (lc[0] + lrx * .95, lc[1] + lry * .05))
    spec = A.PSPEC(look=(.55 - .25 * eyes_down, .05 + .95 * eyes_down), lid=0, brows="raised", mouth=mouth, mouth_w=1.0)
    def between(pp, m):
        A.lid(pp, lc[0], lc[1], lrx, lry, rot=-6 + 10 * lean, L=S6_L, rd=S6_RD, ink=11, inside=False, handle=True)
    # seen from high: the body tapers away from us to the hips; short legs and shoes on the boards (foreshortened)
    gy = hy + r * 5.55
    p.multiply(ellipse(hx + r * .9, gy + 8, r * 1.5, r * .3), (.42, .32, .38), alpha=.8, blur=8)
    A.legs_walk(p, [(hx - r * .3, hy + r * 4.1), (hx + r * .45, hy + r * 4.1)], [(hx - r * .45, gy - 6, 1), (hx + r * .55, gy, 1)], r * .55, S6_L, S6_RD, ink=11)
    pts = [(hx - r * .5, hy + r * .78), (hx - r * 1.08, hy + r * 1.0), (hx - r * 1.3, hy + r * 1.6), (hx - r * 1.12, hy + r * 3.2), (hx - r * .82, hy + r * 4.4),
           (hx + r * .98, hy + r * 4.4), (hx + r * 1.3, hy + r * 3.2), (hx + r * 1.42, hy + r * 1.55), (hx + r * 1.15, hy + r * .98), (hx + r * .5, hy + r * .8)]
    pts = [A._rot(q, hip, ang) for q in pts]
    m = A.coat_torso(p, pts, S6_L, S6_RD, ink=13, R=r * 1.2, hem=[A._rot((hx - r * .9, hy + r * 4.2), hip, ang), A._rot((hx + r * 1.05, hy + r * 4.2), hip, ang)],
                     folds_=[[A._rot((hx - r * .5, hy + r * 1.7), hip, ang), A._rot((hx - r * .7, hy + r * 3.5), hip, ang)],
                             [A._rot((hx + r * .8, hy + r * 1.6), hip, ang), A._rot((hx + r * .9, hy + r * 3.2), hip, ang)]],
                     zip_=[A._rot((hx + r * .4, hy + r * 1.05), hip, ang), A._rot((hx + r * .45, hy + r * 4.35), hip, ang)])
    for sg in (-1, 1):
        lap = poly([A._rot(q, hip, ang) for q in [(hx + sg * r * .15 + r * .1, hy + r * .92), (hx + sg * r * .75, hy + r * .78), (hx + sg * r * .8, hy + r * 1.1), (hx + sg * r * .25 + r * .1, hy + r * 1.25)]])
        form(p, lap, mix(A.COAT, "#ffffff", .08), light=S6_L, shade=A.COAT_SH, core=.1, rim=A.RIMC, rim_dir=S6_RD, rim_px=5, ink=10, R=20)
    p.multiply(ellipse(H_[0], H_[1] + r * 1.05, r * .9, r * .35), (.6, .52, .55), alpha=.7, blur=r * .1, clip=m)
    between(p, m)
    K.arm(p, sh_f, hands[0], mix(A.COAT, "#000000", .1), S6_L, r * .27, rim=A.RIMC, rim_dir=S6_RD, ink=13, w=r * .33, bend=-.2)
    K.arm(p, sh_n, hands[1], A.COAT, S6_L, r * .27, rim=A.RIMC, rim_dir=S6_RD, ink=13, w=r * .34, bend=.12 + .1 * lean)
    A.pb_head(p, H_[0], H_[1], r, 30, 12 - 6 * lean, S6_L, S6_RD, 13, spec)
    return H_

def s6_picture(lean, eyes_down, mouth):
    base, info = A.base("s6", s6_base)
    fp = Plane(); fp.ink_k = 1.35
    s6_figure(fp, lean, eyes_down, mouth)
    D.silhouette_rim(fp, (-1, -.45), "#ffd8a0", width=9, k=.7)
    img = D.compose([(fp, {})], base=base)
    occ = np.clip(fp.a + info["bk"].a, 0, 1)
    return A.finish(img, "s6", (-150, 120), occ=occ, glow_k=.0, wide=900, wide_k=.35, rays_k=0, bloom_k=.3, vig=.2)

def shot6(c, f, st):
    lf = st.get("lf", f - 415)
    pb = _act(st, "passerby")
    if pb:
        lean = frac(pb, "", "s06_pb_lean_offer"); ed = frac(pb, "eyes.", "s06_pb_eyes_down"); mo = mouth_of(pb, "o")
    else:
        lean = min(1, max(0, (lf - 19) / 12)); ed = min(1, max(0, (lf - 47) / 10)); mo = talk_mouth(f, 20, 25, closed="o")
    lq = round(lean * 12) / 12.0; eq = round(ed * 2) / 2.0
    img = A.kept("s6_%.3f_%.1f_%s" % (lq, eq, mo), lambda: s6_picture(lq, eq, mo))
    put(c, st, img)
    sw = (st.get("overlays") or {}).get("sweat") or {}
    if sw.get("on") and _num(sw.get("alpha"), 0) > 0:
        hx, hy, r = S6_HEAD
        H_ = A._rot((hx, hy), (hx + 40, hy + r * 4.2), -8.0 * lean)
        spr = sprite("s6sweat", lambda: (lambda pl: (A.sweat_drop(pl, 300, 300, 1.6), pl)[1])(Plane()), gkey="s6")
        with SL.camera(c, st):
            draw_sprite(c, spr, 300, 300, H_[0] - r * .95, H_[1] - r * .45 + _num(sw.get("dy"), 0), 1.0, alpha=_num(sw.get("alpha"), 1))
    speech(c, "AREN'T YOU SCARED?", 640, 300)


# =====================================================================================================================
# SHOT 7 (f522-697): LOW 3/4 on the crate: arms folded, smirk; on JUST WATCH he turns to the lens. Passer-by soft behind, right.
# =====================================================================================================================
S7_SUN, S7_HOR = (170, 1010), 1150
S7_HEAD = (440, 700, 190)
S7_L = (-.6, -.35, .6); S7_RD = (-1, .1, 0)

def s7_base():
    sun, hor = S7_SUN, S7_HOR
    sk = A.sky_plane(sun, clouds=True, seed=14)
    A.gulls(sk, [(820, 380, .9), (900, 430, .6), (760, 470, .45)])
    fa = Plane()
    A.headland(fa, hor, x0=560, x1=1100, h=95, lx=960)
    se = A.sea_plane(sun, hor, bottom=1500, depth=300)
    pr = Plane()
    A.pier_deck(pr, hor, (760, hor), rail_side=1, sun=sun, width=200, top_w=(40, 60), posts=6)
    # the passer-by, soft behind on the right, still holding the lid out toward the fisherman
    pb = Plane(); pb.ink_k = .8
    x, g, r = 940, 1395, 62
    A.pb_full(pb, x, g, r, S7_L, S7_RD, A.PSPEC(look=(-.6, 0), brows="raised", mouth="o"), yaw=-35,
              arms=dict(near=(x - r * 1.75, g - r * 3.95), far=(x - r * 1.1, g - r * 4.0)), lid_at=None)
    A.lid(pb, x - r * 1.45, g - r * 4.0, r * .34, r * .62, rot=8, L=S7_L, rd=S7_RD, ink=6)
    D.silhouette_rim(pb, (-1, .1), "#ffd8a0", width=5, k=.6)
    hz = A.haze_ramp(hor)
    img = D.compose([(sk, {}), (fa, dict(blur=2.0, haze=.45, haze_col="#f2c4a2", desat=.15)), (se, dict(blur=1.4, haze=hz, haze_col="#f2c4a2", desat=.08)),
                     (pr, dict(blur=1.6, haze=.12, haze_col="#f0c09c")), (pb, dict(blur=3.2, haze=.18, haze_col="#f0c4a0"))])
    return img, dict(sky=sk, fa=fa, pb=pb)

def s7_body(p):
    """chest-up, leaning back on the crate, arms folded high over the bib"""
    hx, hy, r = S7_HEAD
    L, rd = S7_L, S7_RD
    def folded(pp, bm):
        ay = hy + r * 2.55
        e_l, e_r = (hx - r * 1.25, ay + r * .25), (hx + r * 1.45, ay + r * .2)
        for sh, el in [((hx - r * 1.12, hy + r * 1.25), e_l), ((hx + r * 1.2, hy + r * 1.2), e_r)]:
            up = D.taper_poly([sh, ((sh[0] + el[0]) / 2 + (8 if el[0] > hx else -8), (sh[1] + el[1]) / 2), el], r * .6, r * .56, taper=(0, 0))
            form(pp, up, A.NAVY, light=L, shade="#1c2232", core=.1, grad=.8, bounce="#6a5a6a", rim=A.RIMC, rim_dir=rd, rim_px=8, ink=13, R=r * .3)
        # far forearm (from his right elbow, screen right, across to the left), its hand tucked under the near upper arm
        fa_ = D.taper_poly([e_r, (hx + r * .2, ay - r * .02), (hx - r * 1.0, ay - r * .12)], r * .56, r * .5, taper=(.0, .0))
        form(pp, fa_, mix(A.NAVY, "#000000", .1), light=L, shade="#141a28", core=.1, rim=A.RIMC, rim_dir=rd, rim_px=6, ink=13, R=r * .25)
        A.hand(pp, hx - r * 1.12, ay - r * .2, r * .26, L, rd=rd, ink=12)
        # near forearm on top: from the left elbow across to the right, the rolled cuff, the hand tucked at the right upper arm
        na = D.taper_poly([e_l, (hx - r * .1, ay + r * .32), (hx + r * 1.15, ay + r * .18)], r * .6, r * .54, taper=(0, 0))
        form(pp, na, A.NAVY, light=L, shade="#1c2232", core=.1, grad=.8, rim=A.RIMC, rim_dir=rd, rim_px=8, ink=14, R=r * .3)
        K.knit(pp, rast(na).full(), (hx - r * 1.5, ay - r * .4, hx + r * 1.5, ay + r * .7), "#0e1424", step=24, a=.3)
        cuff = D.taper_poly([(hx + r * .78, ay - r * .08), (hx + r * .84, ay + r * .5)], r * .3, r * .3, taper=(.1, .1))
        form(pp, cuff, "#3c5070", light=L, shade="#1c2232", core=.1, rim=A.RIMC, rim_dir=rd, rim_px=5, ink=11, R=12)
        A.hand(pp, hx + r * 1.15, ay + r * .18, r * .27, L, rd=rd, ink=12)
    A.fisher_fig(p, hx, hy, r, 24, -8, L, rd, A.FSPEC(), ink=15, view="front", bottom=2000, wide=1.08, between=folded,
                 arms_front=())

def s7_head(p, yaw, face, eyes_lens, mouth):
    hx, hy, r = S7_HEAD
    # eyes: toward the passer-by (screen right) or to the lens; relative to the head's own yaw
    lx = (.45 if not eyes_lens else -.9 * yaw / 30.0)
    spec = A.FSPEC(lid={"flat": .55, "smirk": .5, "knowing": .5}[face], brows={"flat": "calm", "smirk": "calm", "knowing": "skeptic"}[face],
                   mouth=mouth if mouth != "closed" else ("flat" if face == "flat" else "smirk"), smirk_side=1, look=(lx, -.1), tilt=-4,
                   marks=("crow", "forehead") if face == "knowing" else ("crow",))
    # the neck-and-beard shadow on the collar, then the head
    A.fish_head(p, hx, hy, r, yaw, -6, S7_L, S7_RD, 15, spec)

def s7_picture(yaw, face, eyes_lens, mouth):
    base, info = A.base("s7", s7_base)
    bp = Plane(); bp.ink_k = 1.35
    s7_body(bp)
    hp = Plane(); hp.ink_k = 1.35
    s7_head(hp, yaw, face, eyes_lens, mouth)
    D.silhouette_rim(bp, (-1, .1), "#ffd8a0", width=10, k=.75)
    D.silhouette_rim(hp, (-1, .1), "#ffd8a0", width=10, k=.75)
    img = D.compose([(bp, {}), (hp, {})], base=base)
    occ = np.clip(bp.a + hp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s7", S7_SUN, occ=occ, sky=info["sky"], hor=S7_HOR, haze_y=S7_HOR)

def shot7(c, f, st):
    lf = st.get("lf", f - 522)
    fm = _act(st, "fisherman")
    if fm:
        hd = fm.get("head.drawing") or "s07_head_y30"
        yaw = int(hd.split("_y")[-1]) if "_y" in hd else 30
        kn = frac(fm, "face.", "s07_face_knowing"); sm = frac(fm, "face.", "s07_face_smirk")
        face = "knowing" if kn >= .5 else ("smirk" if (sm >= .5 or fm.get("face.drawing") == "s07_face_smirk") else "flat")
        el = frac(fm, "eyes.", "s07_eyes_lens") >= .5
        mo = mouth_of(fm, "closed")
    else:
        yaw = 30 if f < 616 else max(0, 30 - (f - 616) // 2 * 5)
        face = "flat" if f < 561 else ("smirk" if f < 624 else "knowing"); el = f >= 618; mo = talk_mouth(f, 26, 27, closed="closed")
    img = A.kept("s7_%d%s%d%s" % (yaw, face, el, mo), lambda: s7_picture(yaw, face, el, mo))
    # house style: no whip out of shot 7. The beats' pan_y ramp on 692-697 is ignored; a gentle 0-24 px ease, then shot 8 hard-cuts at 698
    if f >= 692:
        cam = dict(st.get("camera") or {}); u = min(1, (f - 691) / 6.0)
        cam["pan_y"] = -24 * u * u * (3 - 2 * u); cam["blur"] = 0
        st = dict(st); st["camera"] = cam
    put(c, st, img)
    ln = (st.get("overlays") or {}).get("line") or {}
    if ln.get("on") or (not ln and f >= 614):
        pop = _num(ln.get("p"), 1.0) if ln else pop_scale(f - 614)
        if pop > 0: speech(c, "JUST WATCH.", 760, 330, pop=pop)


# =====================================================================================================================
# SHOT 17 (f1536-1631): HIGH THREE-QUARTER from behind the bucket: crab eyes on the rim; tea, the lid still held out; one claw tip
# =====================================================================================================================
# round 2: HIGH THREE-QUARTER, about 35 deg down, from just behind the bucket. Foreground: the bucket's rim with the crabs'
# eyes peeking over the far side; middle: the passer-by holding the lid out, the fisherman on his crate sipping, faces readable.
S17_SUN, S17_HOR = (230, 150), 250
S17_VP = (560, 250)
S17_RIM = (560, 1690, 440, 185)     # the bucket rim ellipse (cx, cy, rx, ry): its far edge is where the claw comes over
S17_L = (-.5, -.45, .65); S17_RD = (-1, -.3, 0)
S17_PB = (310, 1235, 74)            # passer-by: x, ground, head r
S17_FM = (775, 905, 86)             # fisherman: head x, y, r (sitting on the crate)

def _deck_y(z):
    return S17_HOR + 1670.0 / z

def _deck_x(u, y):
    """u = across the pier (-1 left edge .. 1 right edge) at screen row y"""
    k = (y - S17_HOR) / (1920 - S17_HOR)
    return S17_VP[0] + u * 760 * k

def s17_base():
    sun, hor = S17_SUN, S17_HOR
    sk = A.sky_plane(sun, clouds=True, seed=17, ybands=(60, 120, 170, 210, 235))
    A.gulls(sk, [(760, 110, .7), (840, 140, .5)])
    fa = Plane(); A.far_shore(fa, hor, 620, 1100, 40); A.far_shore(fa, hor, -20, 300, 22)
    se = A.sea_plane(sun, hor, bottom=1920, depth=1100, n=420, seed=17)
    pr = Plane()
    deck = poly([(S17_VP[0] - 1, hor + 30), (S17_VP[0] + 1, hor + 30), (_deck_x(1, 1960), 1960), (_deck_x(-1, 1960), 1960)])
    dm0 = rast(deck)
    pr.grad(deck, [(0, "#8e6a5e"), (.35, "#a47a62"), (1, "#7a5446")], (0, hor + 30), (0, 1920))
    dm = dm0.full()
    # planks run along the pier (lines to the vanishing point), with butt joints across
    for i, u in enumerate(np.linspace(-1, 1, 15)):
        pr.stroke([(_deck_x(u, hor + 30), hor + 30), (_deck_x(u, 1960), 1960)], 1, 7, "#3e2622", alpha=.65, clip=dm, taper=(0, 0))
        pr.stroke([(_deck_x(u + .02, hor + 30), hor + 30), (_deck_x(u + .02, 1960), 1960)], .5, 3, "#ffd8a8", alpha=.28, clip=dm, taper=(0, 0))
    rg = np.random.default_rng(171)
    for z in np.arange(1.0, 9.0, .18):
        y = _deck_y(z)
        if y < hor + 40: break
        for j in range(14):
            if rg.random() < .35:
                u0 = -1 + j / 7.0; u1 = u0 + 1 / 7.0
                pr.stroke([(_deck_x(u0, y), y), (_deck_x(u1, y), y)], 2, 2, "#3e2622", alpha=.55, clip=dm, taper=(0, 0))
                for uu in (u0 + .02, u1 - .02):
                    pr.flat(ellipse(_deck_x(uu, y), y + 4, 3 * (y - hor) / 900 + 1, 2 * (y - hor) / 900 + 1), "#2a1a18", alpha=.8, clip=dm)
    for _ in range(80):                       # grain streaks and wet patches
        y = rg.uniform(hor + 80, 1920); u = rg.uniform(-1, 1); L_ = (y - hor) * .12
        pr.stroke([(_deck_x(u, y), y), (_deck_x(u, y - L_), y - L_)], 1, 3, "#5a3a30", alpha=.35, clip=dm, taper=(.3, .3))
    for u, y, w in [(-.3, 1450, 140), (.4, 1080, 90), (-.1, 760, 60), (.2, 560, 40)]:
        pr.add(ellipse(_deck_x(u, y), y, w, w * .3), "#ffd6a0", alpha=.28, blur=w * .2, clip=dm)
    # rails and posts on both edges
    for side in (-1, 1):
        for z in np.arange(1.0, 9.0, .9):
            y = _deck_y(z); x = _deck_x(side * 1.0, y); hh = (y - hor) * .28
            pr.stroke([(x, y), (x, y - hh)], max(3, hh * .1), max(3, hh * .1), "#4a3030", taper=(0, 0))
        top = [(_deck_x(side, y), y - (y - hor) * .28) for y in (hor + 30, 1960)]
        pr.stroke(top, 3, 26, "#4a3030", taper=(0, 0))
        pr.stroke([(x_ - side * 3, y_ - 4) for x_, y_ in top], 1, 7, "#ffd8a0", alpha=.6, taper=(0, 0))
    pr.ink(deck, 7, "#2e1c24")
    img = D.compose([(sk, {}), (fa, dict(blur=2.0, haze=.5, haze_col="#f2c4a2", desat=.15)), (se, dict(blur=.8, haze=A.haze_ramp(hor), haze_col="#f2c4a2", desat=.06)),
                     (pr, dict(blur=.6, haze=.06, haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa, deck=pr)

def s17_shadow(img, pts, w, alpha=.5):
    """long shadows toward the lower right, multiplied into the finished base (a shadow on an empty plane does nothing)"""
    pl = Plane()
    pl.stroke(pts, w, w * .5, "#000000", taper=(0, .4), blur=8)
    a = pl.a[..., None] * alpha
    return img * (1 - a) + img * np.array([.45, .36, .44]) * a

def s17_people(p):
    L, rd = S17_L, S17_RD
    # the crate, seen from above: lid planks, front face
    fx, fy, r = S17_FM
    cx0, cy0 = fx + r * .05, fy + r * 3.15
    top = poly([(cx0 - r * 1.55, cy0 - r * .35), (cx0 + r * 1.45, cy0 - r * .4), (cx0 + r * 1.6, cy0 + r * .55), (cx0 - r * 1.65, cy0 + r * .6)])
    front = poly([(cx0 - r * 1.65, cy0 + r * .6), (cx0 + r * 1.6, cy0 + r * .55), (cx0 + r * 1.55, cy0 + r * 1.75), (cx0 - r * 1.6, cy0 + r * 1.8)])
    form(p, front, "#7a5a44", light=L, shade="#3e2a22", core=.1, ink=9, R=20)
    fm_ = rast(front).full()
    for j in (1, 2): p.stroke([(cx0 - r * 1.62, cy0 + r * (.6 + .4 * j)), (cx0 + r * 1.57, cy0 + r * (.55 + .4 * j))], 3, 3, "#2a1a14", alpha=.7, clip=fm_)
    form(p, top, "#a88064", light=L, shade="#5a3e30", core=.0, ink=9, R=20)
    # the fisherman sitting: knees forward, boots on the deck; sipping, eyes shut happy
    for sg, kx in ((-1, -.55), (1, .55)):
        th = D.taper_poly([(fx + kx * r, cy0 - r * .1), (fx + kx * r * 1.1 + sg * r * .1, cy0 + r * .85)], r * .62, r * .58, taper=(0, 0))
        form(p, th, A.BIB, light=L, shade="#6a4a26", core=.05, rim="#ffd890", rim_dir=rd, rim_px=5, ink=10, R=r * .4)
        sh_ = D.taper_poly([(fx + kx * r * 1.1 + sg * r * .1, cy0 + r * .95), (fx + kx * r * 1.15 + sg * r * .15, cy0 + r * 2.05)], r * .52, r * .5, taper=(0, 0))
        form(p, sh_, mix(A.BIB, "#000000", .15), light=L, shade="#5a3a1a", core=.05, ink=10, R=r * .4)
        form(p, ellipse(fx + kx * r * 1.15 + sg * r * .2, cy0 + r * 2.15, r * .42, r * .26), "#2a2428", light=L, shade="#100c10", spec=(.4, 8), ink=9, R=12)
        form(p, ellipse(fx + kx * r * 1.1 + sg * r * .1, cy0 + r * .85, r * .34, r * .28), mix(A.BIB, "#ffffff", .1), light=L, shade="#6a4a26", core=.05, ink=9, R=r * .3)
    mug_c = (fx - r * .62, fy + r * .82)
    spec = A.FSPEC(eyes="closed", lid=0, brows="calm", mouth="flat", marks=("crow", "blush"), look=(0, 0))
    A.fisher_fig(p, fx, fy, r, -30, 22, L, rd, spec, ink=11, view="front", bottom=cy0 + r * .1, wide=.95,
                 arms_back=[dict(sh=(fx + r * 1.1, fy + r * 1.3), hand=(fx + r * 1.0, cy0 + r * .55), hr=r * .27, w=r * .34, bend=.2, roll=.55)])
    K.arm(p, (fx - r * 1.0, fy + r * 1.3), (mug_c[0] + r * .12, mug_c[1] + r * .45), A.NAVY, L, r * .27, rim=A.RIMC, rim_dir=rd, ink=11, w=r * .36, bend=-.35, roll=.55)
    A.mug(p, mug_c[0], mug_c[1], r / 170, L, rd=rd, ink=8)
    A.steam(p, mug_c[0] - r * .1, mug_c[1] - r * .55, .45, k=1, a=.55)
    # the passer-by, lid held out to him, looking at him; eyebrows up (he still thinks it matters)
    x, g, pr_ = S17_PB
    lidc = (x + pr_ * 2.55, g - pr_ * 3.85)
    A.pb_full(p, x, g, pr_, L, rd, A.PSPEC(look=(.7, .1), brows="raised", mouth="o", lid=.1), yaw=38, bend=8, pitch=22, legk=.82, ink=10,
              arms=dict(near=(lidc[0] - pr_ * .55, lidc[1] + pr_ * .25), far=(lidc[0] - pr_ * .7, lidc[1] - pr_ * .1)), lid_at=None)
    A.lid(p, lidc[0], lidc[1], pr_ * .75, pr_ * .5, rot=-6, L=L, rd=rd, ink=9, handle=True)
    A.hand(p, lidc[0] - pr_ * .6, lidc[1] + pr_ * .2, pr_ * .27, L, rd=rd, ink=9)

def s17_bucket(p):
    """the foreground bucket from above and behind: the rolled rim, the inner wall, dark water; the crabs' eyes on stalks peeking
    over the FAR rim at the two men; one claw hooked on it"""
    cx, cy, rx, ry = S17_RIM
    L, rd = S17_L, S17_RD
    outer = ellipse(cx, cy, rx, ry)
    # the outside wall below the near rim (runs off the bottom: a prop, not a figure)
    wall = poly([(cx - rx, cy)] + [(cx - rx * math.cos(t), cy + ry * math.sin(t)) for t in np.linspace(0, math.pi, 40)] + [(cx + rx * .97, 2000), (cx - rx * .97, 2000)])
    form(p, wall, "#b8bcc4", light=L, shade="#5e5c68", env=("#fde8c4", "#b9a6a4", "#5c5058"), core=-.1, grad=.6, spec=(.4, 30), ink=12, R=rx * .5)
    wm = rast(wall).full()
    for k in (1, 2):    # pressed ribs and rust
        p.stroke([(cx - rx * .99 + t, cy + ry * .0 + k * 70 + ry * math.sin(math.pi * t / (2 * rx))) for t in np.linspace(0, 2 * rx * .99, 30)], 6, 6, "#4a4852", alpha=.45, clip=wm)
    for xx in (cx - rx * .6, cx + rx * .35, cx + rx * .7):
        p.stroke([(xx, cy + ry * .8), (xx + 4, cy + ry * .8 + 120)], 8, 2, "#8a4a2a", alpha=.5, clip=wm, taper=(.1, .9), blur=3)
    form(p, outer, "#a6aab2", light=L, shade="#5e5c68", env=("#fde8c4", "#b9a6a4", "#5c5058"), core=0, ink=12, R=rx * .4)
    inner = ellipse(cx, cy + 4, rx * .93, ry * .88)
    form(p, inner, "#6e727c", light=(.5, .45, .6), shade="#2e2c36", core=.1, grad=.9, ink=8, R=rx * .4)
    im_ = rast(inner).full()
    water = ellipse(cx, cy + ry * .38, rx * .86, ry * .58)
    form(p, water, "#2e4a52", light=L, shade="#142226", core=0, spec=(.3, 30), ink=0, R=rx * .4, clip=im_)
    wa = rast(water).full() * im_
    p.add(ellipse(cx - rx * .3, cy + ry * .25, rx * .3, ry * .12), "#ffe0b0", alpha=.35, blur=14, clip=wa)
    # the crabs climbing the far inner wall: legs splayed on the metal, claws up toward the rim (the blue one is our hero)
    crabs = [(-.52, "#a05a32"), (-.15, "#4a7a9a"), (.22, "#6e7a3a"), (.56, "#b04a32")]
    for u, col in crabs:
        x = cx + u * rx * .8; yr = cy - ry * math.sqrt(max(0, 1 - (u * .8) ** 2)); y = yr + 62
        dk = mix(col, "#000000", .5)
        for sg in (-1, 1):
            for j in range(3):
                kx, ky = x + sg * (40 + j * 6), y - 4 + j * 14
                p.stroke([(x + sg * 20, y + j * 8), (kx, ky - 12), (kx + sg * 18, ky + 18)], 9, 6, INK, clip=im_, taper=(0, .3))
                p.stroke([(x + sg * 20, y + j * 8), (kx, ky - 12), (kx + sg * 18, ky + 18)], 5, 3, col, clip=im_, taper=(0, .3))
        form(p, ellipse(x, y + 6, 46, 30), col, light=L, shade=dk, core=.1, spec=(.5, 10), ink=7, R=24, clip=im_)
        p.stroke([(x - 26, y - 4), (x, y - 12), (x + 26, y - 4)], 3, 3, dk, alpha=.7, clip=im_)
    # the rolled rim: a bright tube all round
    p.stroke([(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], 20, 20, "#d6dae2", taper=(0, 0))
    p.stroke([(cx + rx * math.cos(t), cy + ry * math.sin(t) - 5) for t in np.linspace(math.pi * 1.05, math.pi * 1.6, 40)], 5, 5, "#fff6e0", alpha=.9, taper=(.2, .2))
    p.stroke([(cx + (rx + 10) * math.cos(t), cy + (ry + 10) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], 6, 6, INK, taper=(0, 0))
    p.stroke([(cx + (rx - 10) * math.cos(t), cy + (ry - 10) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 120)], 4, 4, INK, alpha=.8, taper=(0, 0))
    for t in np.linspace(0, 2 * math.pi, 18, endpoint=False):
        p.flat(ellipse(cx + rx * math.cos(t), cy + ry * math.sin(t), 5, 4), "#6a6874")
    # eyes on stalks over the far rim, looking at the men (pupils up and forward)
    for u, col in crabs:
        x = cx + u * rx * .8; y = cy - ry * math.sqrt(max(0, 1 - (u * .8) ** 2))
        for sg in (-1, 1):
            sx, sy = x + sg * 12, y + 46
            ex, ey = sx + sg * 8, y - 42
            p.stroke([(sx, sy + 20), (ex, ey)], 12, 9, INK, taper=(0, 0))
            p.stroke([(sx, sy + 20), (ex, ey)], 7, 5, mix(col, "#000000", .2), taper=(0, 0))
            form(p, ellipse(ex, ey - 8, 15, 15), "#fbf6ee", light=L, shade="#b9a6a4", core=.1, ink=5, R=10)
            look = (-.2 if u > 0 else .3) * 7
            p.flat(ellipse(ex + look, ey - 15, 7, 7), INK)
            p.flat(ellipse(ex + look - 2, ey - 17, 2.2, 2.2), "#ffffff")
    # one claw already hooked on the far rim (right)
    x = cx + rx * .55; y = cy - ry * .82
    form(p, spline([(x - 22, y + 10), (x - 26, y - 14), (x - 6, y - 34), (x + 14, y - 22), (x + 6, y - 6), (x + 22, y - 12), (x + 26, y + 10)], t=.6),
         "#b04a32", light=L, shade="#5a1e14", core=.1, rim="#ffe0b0", rim_dir=rd, rim_px=3, spec=(.4, 8), ink=7, R=14)

def s17_picture():
    base, info = A.base("s17", s17_base)
    fx, fy, r = S17_FM; x, g, pr_ = S17_PB
    img = base
    img = s17_shadow(img, [(x + 10, g), (x + 260, g + 90)], 95, .55)
    img = s17_shadow(img, [(fx + 40, fy + r * 5.2), (fx + 330, fy + r * 5.2 + 110)], 150, .55)
    pp = Plane(); pp.ink_k = 1.15
    s17_people(pp)
    D.silhouette_rim(pp, (-1, -.3), "#ffd8a0", width=6, k=.8)
    bp = Plane(); bp.ink_k = 1.2
    s17_bucket(bp)
    D.silhouette_rim(bp, (-1, -.3), "#ffd8a0", width=8, k=.6)
    img = D.compose([(pp, dict(haze=.06, haze_col="#f0c4a0")), (bp, {})], base=img)
    occ = np.clip(pp.a + bp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s17", S17_SUN, occ=occ, sky=info["sky"], hor=S17_HOR, haze_y=S17_HOR)

def s17_claw():
    pl = Plane()
    x, y = 300, 300
    form(pl, spline([(x - 18, y + 30), (x - 22, y - 20), (x - 4, y - 50), (x + 10, y - 34), (x + 20, y - 46), (x + 24, y + 30)], t=.6), "#4a7a9a",
         light=(-.5, -.5, .7), shade="#1e3a4a", core=.1, rim="#ffe0b0", rim_dir=(-1, -.5, 0), rim_px=3, spec=(.4, 8), ink=7, R=14)
    return pl

def shot17(c, f, st):
    lf = st.get("lf", f - 1536)
    img = A.kept("s17", s17_picture)
    put(c, st, img)
    ov = (st.get("overlays") or {}).get("claw_tip") or {}
    rise = _num(ov.get("rise"), 0.0) if ov else (min(1, max(0, (f - 1587) / 6)) if f < 1597 else max(0, 1 - (f - 1597) / 8))
    if ov and not ov.get("on", True): rise = 0
    if rise > 0:
        cx, cy, rx, ry = S17_RIM
        bx, rim_y = cx - rx * .12 + 62, cy - ry * .99
        spr = sprite("s17claw2", s17_claw, gkey="s17")
        with SL.camera(c, st):
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, rim_y - 8))
            draw_sprite(c, spr, 300, 330, bx, rim_y + 40 - 70 * rise, 1.4)
            c.restore()


# =====================================================================================================================
# SHOT 19 (f1768-1864): LOW TWO-SHOT from the sea side: he takes the offered lid and makes it a tea tray
# =====================================================================================================================
S19_SUN, S19_HOR = (930, 860), 1150
S19_PB = (300, 1000, 225)        # the passer-by's head from behind, big and soft in the foreground (left)
S19_FM = (735, 560, 190)         # the fisherman chest-up, big, facing him (and us, three-quarter)
S19_L = (.45, -.45, .6); S19_RDL = (1, -.2, 0); S19_RDR = (1, -.2, 0)    # sun behind the fisherman's left shoulder (screen right)
S19_LID0 = (630, 850)          # GAG-03: the held-out lid clear of his head, the clearest thing in the frame

def s19_base():
    sun, hor = S19_SUN, S19_HOR
    sk = A.sky_plane(sun, clouds=True, seed=19)
    A.gulls(sk, [(300, 330, .7), (380, 360, .5)])
    fa = Plane(); A.headland(fa, hor, x0=560, x1=1100, h=100, lx=1000); A.far_shore(fa, hor, -20, 500, 34)
    se = A.sea_plane(sun, hor, bottom=1500, depth=300)
    A.boats(se, hor, [(200, 16, 60, .55)])
    pr = Plane(); A.pier_deck(pr, hor, (600, hor), rail_side=1, sun=sun, width=240, top_w=(50, 60), posts=5)
    img = D.compose([(sk, {}), (fa, dict(blur=2.2, haze=.45, haze_col="#f2c4a2", desat=.15)), (se, dict(blur=1.6, haze=A.haze_ramp(hor), haze_col="#f2c4a2", desat=.08)),
                     (pr, dict(blur=2.0, haze=.1, haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa)

def s19_pb(p, has_lid):
    """over the passer-by's shoulder: the back of his head (hair, the arm of his glasses, ear), his coat shoulder, and his
    near arm reaching out with the lid (shot 6's offer, seen from behind)"""
    hx, hy, r = S19_PB
    lx, ly = S19_LID0
    hand = (lx - r * .42, ly + r * .22) if has_lid else (lx - r * .95, ly + r * .95)      # let go: the empty hand drops, clear of the lid
    pts = [(hx - r * .5, hy + r * .75), (hx - r * 1.2, hy + r * .95), (hx - r * 1.45, hy + r * 1.6), (hx - r * 1.5, 2000), (hx + r * 1.55, 2000),
           (hx + r * 1.5, hy + r * 1.5), (hx + r * 1.15, hy + r * .9), (hx + r * .5, hy + r * .78)]
    A.coat_torso(p, pts, S19_L, S19_RDL, ink=14, R=r * 1.2, folds_=[[(hx + r * .9, hy + r * 1.2), (hx + r * 1.3, hy + r * 2.2)]],
                 hem=None)
    # round 2: the coat must not be one flat tan block. A big fold shadow from the reaching shoulder down across the back,
    # a seam down the back, crumples under the arm, wool mottle and scuffs (all survive the 3.5 px blur)
    cm = rast(spline(pts, t=.8)).full()
    K.folds(p, cm, [[(hx + r * 1.05, hy + r * 1.05), (hx + r * .35, hy + r * 1.9), (hx - r * .2, hy + r * 3.4)],
                    [(hx - r * 1.2, hy + r * 1.3), (hx - r * .8, hy + r * 2.3), (hx - r * .95, hy + r * 3.6)],
                    [(hx + r * 1.4, hy + r * 1.55), (hx + r * .9, hy + r * 2.0)], [(hx + r * 1.45, hy + r * 1.85), (hx + r * 1.0, hy + r * 2.35)]],
            w=r * .5, dark="#4a3622", lit="#f6e2bc", a=.7, blur=16, light2=(1, -.3))
    p.multiply(spline([(hx + r * 1.0, hy + r * 1.0), (hx + r * 1.5, hy + r * 1.4), (hx + r * 1.5, 2000), (hx + r * .5, 2000), (hx + r * .25, hy + r * 2.4)], t=.7),
               (.62, .52, .5), alpha=.75, blur=r * .15, clip=cm)
    p.stroke([(hx + r * .05, hy + r * 1.05), (hx + r * .1, hy + r * 2.6), (hx + r * .05, 2000)], 4, 4, "#5a4430", alpha=.6, clip=cm, taper=(0, 0))
    A.cloth_tex(p, cm, (hx - r * 1.6, hy + r * .8, hx + r * 1.6, 1920), seed=19, dark="#9a8262", lit="#fff0d0", scale=r / 150)
    K.arm(p, (hx + r * 1.05, hy + r * 1.15), hand, A.COAT, S19_L, r * .2, rim=A.RIMC, rim_dir=S19_RDL, ink=14, w=r * .26, bend=.18)
    # collar standing behind the neck
    col = spline([(hx - r * .7, hy + r * .62), (hx, hy + r * .9), (hx + r * .7, hy + r * .62), (hx + r * .75, hy + r * .95), (hx, hy + r * 1.15), (hx - r * .75, hy + r * .95)], t=.8)
    form(p, col, mix(A.COAT, "#ffffff", .08), light=S19_L, shade=A.COAT_SH, core=.1, rim=A.RIMC, rim_dir=S19_RDL, rim_px=6, ink=12, R=30)
    A.pb_head(p, hx, hy, r, 140, 6, S19_L, S19_RDL, 14, A.PSPEC(), glasses=True)

def s19_fm(p, state, t, mouth):
    """chest-up, three-quarter toward the passer-by. Mug in his far (screen-right) hand; the near arm takes the lid and
    turns it over into a tray at his chest. Acting: the near brow up, the half-smile."""
    hx, hy, r = S19_FM
    near_sh = (hx - r * 1.05, hy + r * 1.3)
    rest = (hx - r * .9, hy + r * 3.0)
    take = (S19_LID0[0] + r * .15, S19_LID0[1] - r * .05)
    tray = (hx - r * .3, hy + r * 2.45)
    mug_hold = (hx + r * 1.0, hy + r * 2.15)
    a, b = state
    if (a, b) == ("mug", "take"):
        P = (rest[0] + (take[0] - rest[0]) * t, rest[1] + (take[1] - rest[1]) * t - math.sin(math.pi * min(1, max(0, t))) * r * .3)
        lid_ang = 0.0; has_lid = t >= 1.0; mug_on_tray = False
    else:
        P = (take[0] + (tray[0] - take[0]) * t, take[1] + (tray[1] - take[1]) * t - math.sin(math.pi * min(1, max(0, t))) * r * .35)
        lid_ang = min(1, max(0, t)); has_lid = True; mug_on_tray = t >= .65
    spec = A.FSPEC(lid=.45, brows="skeptic", mouth=mouth if mouth != "closed" else "smirk", look=(-.55, .15), smirk_side=-1,
                   marks=("crow", "forehead"))
    far_hand = mug_hold if not mug_on_tray else (P[0] + r * .55, P[1] - r * .45)
    A.fisher_fig(p, hx, hy, r, -28, 4, S19_L, S19_RDR, spec, ink=15, view="front", bottom=2000,
                 arms_front=[dict(sh=(hx + r * 1.15, hy + r * 1.3), hand=far_hand, hr=r * .27, w=r * .34, bend=.3, roll=.55)])
    if not mug_on_tray:
        A.mug(p, mug_hold[0] - r * .32, mug_hold[1] - r * .1, r / 170, S19_L, rd=S19_RDR, ink=9)
    if has_lid:
        ry = r * (.5 - .3 * lid_ang); rx = r * (.62 + .18 * lid_ang)
        cx, cy = (P[0] + rx * .8 * (1 - lid_ang) - r * .05 * lid_ang, P[1] - r * .05 - r * .1 * lid_ang)     # the hand on its rim, the disc clear of the hand
        A.lid(p, cx, cy, rx, ry, rot=-10 + 10 * lid_ang, L=S19_L, rd=S19_RDR, ink=13, inside=lid_ang > .5, handle=lid_ang <= .5)
        if mug_on_tray: A.mug(p, cx, cy - r * .32, r / 170, S19_L, rd=S19_RDR, ink=9)
    K.arm(p, near_sh, P, A.NAVY, S19_L, r * .27, rim=A.RIMC, rim_dir=S19_RDR, ink=15, w=r * .34, bend=-.2, roll=.55)

def s19_picture(state, t, mouth, pb_lid):
    base, info = A.base("s19", s19_base)
    pp = Plane(); pp.ink_k = 1.2; fp = Plane(); fp.ink_k = 1.35
    s19_pb(pp, pb_lid)
    s19_fm(fp, state, t, mouth)
    if pb_lid:      # the same galvanised lid as shot 5 (ring handle up), big and sharp, held out in his hand
        lx, ly = S19_LID0; r = S19_PB[2]
        A.lid(fp, lx, ly, r * .52, r * .4, rot=-10, L=S19_L, rd=S19_RDR, ink=13, inside=False, handle=True)
        A.hand(fp, lx - r * .42, ly + r * .22, r * .2, S19_L, rd=S19_RDL, ink=12)
    D.silhouette_rim(pp, (1, -.2), "#ffd8a0", width=10, k=.6)
    D.silhouette_rim(fp, (1, -.2), "#ffd8a0", width=10, k=.8)
    img = D.compose([(fp, {}), (pp, dict(blur=3.5))], base=base)
    occ = np.clip(pp.a + fp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s19", S19_SUN, occ=occ, sky=info["sky"], hor=S19_HOR, haze_y=S19_HOR, sun_r=80)

def s19_mug_top(state, tq):
    hx, hy, r = S19_FM
    if state == ("take", "tray") and tq >= .65:
        take = (S19_LID0[0] + r * .15, S19_LID0[1] - r * .05); tray = (hx - r * .3, hy + r * 2.45)
        Px = take[0] + (tray[0] - take[0]) * tq; Py = take[1] + (tray[1] - take[1]) * tq - math.sin(math.pi * min(1, tq)) * r * .35
        return Px - r * .05, Py - r * .25 + r * .2 - r * .32 - 80 * r / 170
    return hx + r * 1.0 - r * .32, hy + r * 2.15 - r * .1 - 80 * r / 170

def steam_sprite(name, k, gkey, s=1.0):
    def fn():
        pl = Plane(); A.steam(pl, 300, 400, s, k=k * 1.6, a=.6); return pl
    return sprite("%s_steam%d" % (name, k), fn, gkey=gkey)

def shot19(c, f, st):
    lf = st.get("lf", f - 1768)
    fm = _act(st, "fisherman"); pb = _act(st, "passerby")
    # GAG-03: the take lands ON "lid" (word frame 1830), not 45 frames early: reach 1814-1826 (eased), hold it out, then
    # turn it into a tray 1836-1848. Own clock; the beats' earlier take is overridden.
    def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
    if f < 1826: state, t = ("mug", "take"), ease((f - 1814) / 12)
    else: state, t = ("take", "tray"), ease((f - 1836) / 12)
    if state == ("mug", "take") and t < 1: t = min(t, .99)
    pb_lid = f < 1826
    mo = mouth_of(fm, "closed") if fm else talk_mouth(f, 80, 86, closed="closed")
    ph = _num(fm.get("steam.phase"), 0.0) if fm else (lf % 36) / 36
    tq = round(t * 12) / 12.0
    img = A.kept("s19_%s%s%.3f%s%d" % (state[0], state[1], tq, mo, pb_lid), lambda: s19_picture(state, tq, mo, pb_lid))
    put(c, st, img)
    with SL.camera(c, st):
        mx, my = s19_mug_top(state, tq)
        draw_sprite(c, steam_sprite("s19", int(ph * 4) % 4, "s19", s=.8), 300, 400, mx, my, 1.0)
    speech(c, "THAT'S WHY\nI DON'T NEED A LID.", 560, 200)


# =====================================================================================================================
# SHOT 20 (f1865-1935): PROFILE at the crate: the sip, eyes shut happy; behind him the passer-by's empty hands slowly lower
# =====================================================================================================================
S20_SUN, S20_HOR = (880, 1000), 1140
S20_FM = (400, 700, 200)
S20_L = (.6, -.4, .5); S20_RD = (1, -.15, 0)

def s20_base():
    sun, hor = S20_SUN, S20_HOR
    sk = A.sky_plane(sun, clouds=True, seed=20)
    A.gulls(sk, [(700, 320, .8), (780, 350, .55)])
    fa = Plane(); A.headland(fa, hor, x0=560, x1=1100, h=90, lx=1000); A.far_shore(fa, hor, -20, 500, 30)
    se = A.sea_plane(sun, hor, bottom=1500, depth=300)
    pr = Plane(); A.pier_deck(pr, hor, (700, hor), rail_side=1, sun=sun, width=200, top_w=(40, 50), posts=5)
    img = D.compose([(sk, {}), (fa, dict(blur=2.0, haze=.45, haze_col="#f2c4a2", desat=.15)), (se, dict(blur=1.2, haze=A.haze_ramp(hor), haze_col="#f2c4a2", desat=.08)),
                     (pr, dict(blur=1.6, haze=.1, haze_col="#f0c09c"))])
    return img, dict(sky=sk, fa=fa)

def s20_pb(p, down):
    """soft behind at right, facing the fisherman (screen left): empty hands up -> lowered to his sides"""
    x, g, r = 830, 1390, 66
    up_n, up_f = (x - r * 1.7, g - r * 4.0), (x - r * 1.1, g - r * 4.05)
    dn_n, dn_f = (x - r * .9, g - r * 2.55), (x + r * .9, g - r * 2.6)
    near = (up_n[0] + (dn_n[0] - up_n[0]) * down, up_n[1] + (dn_n[1] - up_n[1]) * down)
    far = (up_f[0] + (dn_f[0] - up_f[0]) * down, up_f[1] + (dn_f[1] - up_f[1]) * down)
    A.pb_full(p, x, g, r, S20_L, S20_RD, A.PSPEC(look=(-.6, 0), brows="raised" if down < .5 else "calm", mouth="flat", lid=.1 + .3 * down), yaw=-35,
              arms=dict(near=near, far=far))

def s20_mug_at(lift):
    hx, hy, r = S20_FM
    tray_c = (hx + r * 1.0, hy + r * 2.05)
    on = (tray_c[0] + r * .05, tray_c[1] - r * .55)
    lips = (hx + r * 1.12, hy + r * .78)
    u = lift * lift * (3 - 2 * lift)
    return (on[0] + (lips[0] - on[0]) * u, on[1] + (lips[1] - on[1]) * u - math.sin(math.pi * u) * r * .12), tray_c

def s20_fm(p, lift):
    """GAG-03: the lid-tray in his far hand at chest height, big, the ring handle hanging underneath (it is THE lid); the
    mug sits on it, then lifts to his lips (lift 0..1) for the sip"""
    hx, hy, r = S20_FM
    L, rd = S20_L, S20_RD
    mug_c, tray_c = s20_mug_at(lift)
    eyes = "closed" if lift > .6 else "open"
    spec = A.FSPEC(eyes=eyes, lid=.55 if lift <= .6 else 0, brows="calm", mouth="smirk" if lift <= .6 else "flat", look=(.6, .4), marks=("crow", "blush"))
    A.fisher_fig(p, hx, hy, r, 62, -10, L, rd, spec, ink=15, view="front", bottom=2000, wide=.95,
                 arms_back=[dict(sh=(hx - r * .2, hy + r * 1.3), hand=(tray_c[0] - r * .5, tray_c[1] + r * .2), hr=r * .26, w=r * .34, bend=.25, roll=.55)])
    # the ring handle under the upturned lid, then the lid: wide, rolled rim with a bright highlight
    hh = r * .26
    ring = [(tray_c[0] + r * .3 - hh, tray_c[1] + r * .12), (tray_c[0] + r * .3, tray_c[1] + r * .55), (tray_c[0] + r * .3 + hh, tray_c[1] + r * .12)]
    p.stroke(ring, 20, 20, INK, taper=(0, 0)); p.stroke(ring, 12, 12, "#c6c8cc", taper=(0, 0))
    p.stroke([(x - 3, y - 2) for x, y in ring], 3, 3, "#fff6e0", alpha=.8, taper=(.1, .1))
    A.lid(p, tray_c[0], tray_c[1], r * .9, r * .3, rot=-4, L=L, rd=rd, ink=12, inside=True, handle=False)
    p.stroke([(tray_c[0] - r * .7, tray_c[1] - r * .17), (tray_c[0] + r * .2, tray_c[1] - r * .23)], 6, 3, "#fff6e0", alpha=.9, taper=(.2, .4))
    # the near arm to the mug (on the tray, or up at his lips)
    K.arm(p, (hx + r * .35, hy + r * 1.3), (mug_c[0] - r * .2, mug_c[1] + r * .5), A.NAVY, L, r * .27, rim=A.RIMC, rim_dir=rd, ink=15, w=r * .36,
          bend=.35 * lift + .1, roll=.55)
    if lift < .05: p.multiply(ellipse(mug_c[0], tray_c[1] - r * .1, r * .4, r * .08), (.4, .35, .4), alpha=.7, blur=6)
    A.mug(p, mug_c[0], mug_c[1], r / 190, L, rd=rd, ink=10)
    return mug_c

def s20_picture(down, lift=1.0):
    base, info = A.base("s20", s20_base)
    pb = Plane(); pb.ink_k = .8
    s20_pb(pb, down)
    D.silhouette_rim(pb, (1, -.15), "#ffd8a0", width=5, k=.6)
    fp = Plane(); fp.ink_k = 1.35
    s20_fm(fp, lift)
    D.silhouette_rim(fp, (1, -.15), "#ffd8a0", width=10, k=.8)
    img = D.compose([(pb, dict(blur=3.0, haze=.18, haze_col="#f0c4a0")), (fp, {})], base=base)
    occ = np.clip(pb.a + fp.a + info["fa"].a, 0, 1)
    return A.finish(img, "s20", S20_SUN, occ=occ, sky=info["sky"], hor=S20_HOR, haze_y=S20_HOR)

def shot20(c, f, st):
    lf = st.get("lf", f - 1865)
    pb = _act(st, "passerby"); fm = _act(st, "fisherman")
    down = frac(pb, "", "s20_pb_hands_down") if pb else min(1, max(0, (lf - 24) / 14))
    dq = round(min(1, max(0, down)) * 7) / 7.0
    lift = min(1, max(0, (f - 1884) / 12)); lq = round(lift * 12) / 12.0
    img = A.kept("s20_%.3f_%.3f" % (dq, lq), lambda: s20_picture(dq, lq))
    put(c, st, img)
    ph = _num(fm.get("steam.phase"), (lf % 36) / 36) if fm else (lf % 36) / 36
    hx, hy, r = S20_FM
    (mx, my), _ = s20_mug_at(lq)
    with SL.camera(c, st):
        draw_sprite(c, steam_sprite("s20", int(ph * 4) % 4, "s20", s=.9), 300, 400, mx, my - 80 * r / 190, 1.0)


SHOTS = {1: shot1, 2: shot2, 3: shot3, 4: shot4, 5: shot5, 6: shot6, 7: shot7, 17: shot17, 19: shot19, 20: shot20, 38: shot38}
