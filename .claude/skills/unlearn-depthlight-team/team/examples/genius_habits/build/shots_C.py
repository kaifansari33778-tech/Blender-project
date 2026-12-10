"""shots_C.py - Artist C: genius_habits shots 28-41 (the quiet window, #1 the party and home, the outro). The end card is the
renderer default (scenelib.end_card, the crab_pulls UNLEARN card).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_C), finished with the light pass and the shot's
ONE fixed grade (measured on its first state), and kept in build/cache_C/. Per frame a shot only places kept images inside
the camera (scenelib.camera); source tags are drawn screen-fixed outside it. States come from st["actors"][id]["drawing"]
when the beats file names one, else from the shot list's beat frames (shot["beats"]).
Order per shot: plate -> moving sprites -> near figures -> screen-fixed overlays."""
import sys, os, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------------------------------------- helpers
def cam(c, st):
    import scenelib as L
    return L.camera(c, st)

def beat_frame(st, n, default):
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

def drawing_of(st, actor, default=None):
    a = (st.get("actors") or {}).get(actor) or {}
    return a.get("drawing", default)

def after(st, f, actor, names, frame):
    """True once the actor's swap has happened: the beats name one of `names`, or (no beats) f >= the shot list's frame"""
    d = drawing_of(st, actor)
    if st.get("beats") and d is not None:
        return any(n in str(d) for n in names) or f >= frame + 30
    return f >= frame

def bv(st, actor, name):
    """beats_full.json: how far the actor has swapped to the drawing `name` (0..1, the Choreographer's blend; 1 once it is
    the current drawing); None when the beats do not name it (then the shot-list frames are used)"""
    a = (st.get("actors") or {}).get(actor) or {}
    d, db = str(a.get("drawing") or ""), str(a.get("drawing_b") or "")
    if d == name and db in (name, ""): return 1.0
    if db == name: return max(0.0, min(1.0, float(a.get("blend") or 0.0)))
    if d == name: return 1.0 - max(0.0, min(1.0, float(a.get("blend") or 0.0))) if db and db != name else 1.0
    return None

def chan(st, actor, ch):
    a = (st.get("actors") or {}).get(actor) or {}
    v = a.get(ch); return None if v is None else float(v)

def ease_io(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def ease_in(t):
    t = min(1.0, max(0.0, t)); return t * t

def prog(f, start, n, fn=ease_io):
    return fn((f - start) / float(n))

def breath(f, amp=3.0, period=90.0, ph=0.0):
    return amp * math.sin(2 * math.pi * (f / period) + ph)

def blink_closed(f, starts, n=3):
    return any(s <= f < s + n for s in starts)

def step_states(name, builder, grid, deps, v=1, median=34.0):
    """grid: {key: kwargs}; one finished picture per key, the grade measured on the FIRST key and fixed for the rest"""
    def make():
        out = {}; prm = None
        for k, kw in grid.items():
            ly, Lp, oc = builder(**kw); img, p2 = C.finish(ly, Lp, prm, median=median, occl=oc)
            if prm is None: prm = p2
            out[k] = C.rgba8(img)
        return out
    return C.kept(name, make, deps=deps, v=v)

def sprite_states(name, builder, jobs, deps, v=1, median=34.0):
    """jobs: [(kwargs, {name: 'full' | plane_tag})]: one finished picture per job; sprites are cut from the finished picture
    by the plane's alpha (so they carry the shot's light and grade). The grade is measured on the first job."""
    def make():
        out = {}; prm = None
        for kw, ex in jobs:
            ly, Lp, oc, planes = builder(**kw); img, p2 = C.finish(ly, Lp, prm, median=median, occl=oc)
            if prm is None: prm = p2
            for nm, spec in ex.items():
                if spec == "full": out[nm] = C.rgba8(img)
                else: out[nm] = C.sprite_of(img, planes[spec].a, pad=3)
        return out
    return C.kept(name, make, deps=deps, v=v)

_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return _MEMO[k]

def source_tag(c, st, oid="tag_li", text="Li & Kanazawa, 2016", f=None):
    """the screen-fixed source plate (Artist A's genius_cast.source_tag) from its entrance on: slides in from the left 10 f eased"""
    o = (st.get("overlays") or {}).get(oid)
    shot = st["shot"]; p = None
    if o and o.get("on"):
        p = float(o.get("p", 1.0) or 0.0)
    elif not st.get("beats"):
        for ov in shot.get("overlays", []) or []:
            if ov.get("id") == oid or ov.get("kind") == "source_tag":
                at = ov.get("at_frame"); fc = ov.get("from_cut")
                if fc: p = 1.0
                elif at is not None and f is not None: p = prog(f, int(at), 10)
                text = ov.get("text", text)
    if p is None or p <= 0: return
    try:
        import genius_cast as G
        G.source_tag(c, text, p); return
    except Exception:
        pass
    # stand-in until genius_cast.source_tag exists: cream text on a dark rounded plate, cap 38 px, x 80 y 236
    fnt = K.font(52); tw = fnt.measureText(text)
    x = 80 - (1 - min(1.0, p)) * (tw + 160)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 22, 236 - 50, x + tw + 22, 236 + 18), 14, 14), skia.Paint(AntiAlias=True, Color=skia.Color4f(.1, .07, .09, .82)))
    c.drawString(text, x, 236, fnt, skia.Paint(AntiAlias=True, Color=skia.Color4f(.98, .93, .82, 1)))


# ============================================================================================== SHOT 31
# eye level in the party: the hero squeezed in the middle, cup at his chest; friend 1 laughs into his face on 'alone'
S31_LEAN = 3127
S31_POS = dict(friend3=(250, 460, 145, 28), friend2=(860, 520, 150, -64), hero=(610, 690, 188, -12), friend1=(170, 780, 198, 42),
               friend4=(905, 900, 172, -50))
S31_L, S31_RD, S31_RIM = (.15, -.35, .9), (0, -1, 0), "#ffc890"

def _s31_place():
    bg = Plane("#4a1a34")
    bulbs = C.party_wall(bg, seed=31, lights_y=(230, 310), window=(560, 330, 1100, 1000), lamp=(120, 900))
    return bg, bulbs

def _s31_build(lean=0.0, strain=0, chat=0):
    L, rd, rimc = S31_L, S31_RD, S31_RIM
    bg, bulbs = _memo("s31bg", _s31_place)
    back, mid, front = Plane(), Plane(), Plane()
    talk = ("talk", "flat")[chat % 2]
    # friend 3 (back left, high bun) chatting toward friend 2 across the back
    x, y, r, yaw = S31_POS["friend3"]
    C.dressed(back, "friend3", x, y, r, yaw, 2, dict(eyes="open", lid=.2, brows="up", mouth=talk if chat < 2 else "smile", look=(.6, 0), mouth_lat=-30), L, rd, rimc, ink=10, bottom=7)
    # friend 2 (back right, green beanie) in profile toward the group, cup raised
    x, y, r, yaw = S31_POS["friend2"]
    C.dressed(back, "friend2", x, y, r, yaw, 0, dict(eyes="open", lid=.15, brows="calm", mouth=("flat", "talk")[chat % 2], look=(-.6, 0), mouth_lat=-30), L, rd, rimc, ink=10, bottom=7)
    C.arm(back, (x - r * .7, y + r * 1.4), (x - r * 1.0, y + r * 2.15), C.CARDI, L, rd, rimc, r * .26, ink=10, bend=-.2)
    # the hero in the middle: cup held at the chest, polite tight smile, eyes a little too wide
    x, y, r, yaw = S31_POS["hero"]
    hs = dict(eyes="wide", lid=0, brows="up", mouth="smile" if not strain else "grit", look=(-.25, 0), mouth_lat=-30, mouth_w=.8 if not strain else 1.0,
              marks=("sweat",) if strain else (), sweat_lon=58)
    cx, cy = x + r * .32, y + r * 2.35
    cup = lambda pl, hd: C.red_cup(pl, hd[0] - r * .12, hd[1] + r * .32, r * .62, L, rd, rimc, ink=10)
    C.hero_fig(mid, x, y, r, yaw, 0, hs, L, rd, rimc, ink=12, bottom=7,
               arms=[dict(sh="near", hand=(cx + r * .2, cy - r * .02), bend=-.25, hr=r * .28, hold=None)])
    C.red_cup(mid, cx + r * .26, cy + r * .15, r * .72, L, rd, rimc, ink=10)
    C.ball_hand(mid, cx + r * .12, cy - r * .02, r * .27, L, rd, rimc, ink=11)
    # friend 1 (near left, curly red, coral shirt): laughing, leaning in toward his face on 'alone'
    x, y, r, yaw = S31_POS["friend1"]
    x += 40 * lean; y -= 10 * lean
    fs = dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30, marks=("blush",))
    tilt = Plane()
    C.dressed(tilt, "friend1", x, y, r, yaw, 4, fs, L, rd, rimc, ink=12, bottom=7)
    C.arm(tilt, (x + r * .95, y + r * 1.5), (x + r * .8, y + r * 3.85), C.CORAL, L, rd, rimc, r * .27, ink=11, bend=-.15)
    C.red_cup(tilt, x + r * .82, y + r * 4.0, r * .75, L, rd, rimc, ink=10, tilt=-4)
    C.ball_hand(tilt, x + r * .78, y + r * 3.85, r * .27, L, rd, rimc, ink=11)
    if lean > 0.01:
        M = cv2.getRotationMatrix2D((x, y + r * 5.0), -7 * lean, 1.0)        # the whole body leans in from the hips
        tilt.rgb = cv2.warpAffine(tilt.rgb, M, (W, H), flags=cv2.INTER_CUBIC); tilt.a = np.clip(cv2.warpAffine(tilt.a, M, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
    # friend 4 (near right, bald + beard, navy jacket): his near shoulder cut by the frame edge on purpose
    x, y, r, yaw = S31_POS["friend4"]
    C.dressed(front, "friend4", x, y, r, yaw, 2, dict(eyes="open", lid=.25, brows="calm", mouth=("smile", "talk")[chat % 2], look=(-.8, 0), mouth_lat=-30), L, rd, rimc, ink=12, bottom=7)
    C.arm(front, (x - r * .9, y + r * 1.5), (x - r * .95, y + r * 3.3), C.NAVY, L, rd, rimc, r * .27, ink=11, bend=.15)
    C.mug(front, x - r * .98, y + r * 3.45, r * .62, L, rd, rimc, col="#e8b84a")
    C.ball_hand(front, x - r * .95, y + r * 3.3, r * .27, L, rd, rimc, ink=11)
    for pl in (back, mid, tilt, front):
        D.silhouette_rim(pl, (0, -1), rimc, width=10, k=.7)
    occl = np.clip(back.a + mid.a + tilt.a + front.a, 0, 1)
    Lp = dict(sun=(820, 260), glow=C.bulb_glows(bulbs, 60, .22) + [(820, 420, 520, (1, .7, .55), .35, 1.4), (120, 760, 300, (1, .85, .6), .4, 1.6)],
              haze=[(0, 900, "#ffb890", .06)], motes=dict(box=(60, 120, 1020, 1200), n=40, seed=31, col="#ffe0c0"),
              bloom=(.78, .35, (1, .8, .6)), vig=.2)
    return [(bg, dict(blur=3.2)), (back, dict(blur=1.2)), (mid, {}), (tilt, {}), (front, dict(blur=1.0))], Lp, occl

def _s31_states():
    g = {}
    for ch in (0, 1):
        g["l0_c%d" % ch] = dict(lean=0.0, strain=0, chat=ch)
        for k in range(1, 5):
            g["l%d_c%d" % (k, ch)] = dict(lean=k / 4, strain=1, chat=ch)
    return step_states("s31", _s31_build, g, deps=(_s31_build, _s31_place), v=1)

def shot31(c, f, st):
    S = _s31_states()
    b = bv(st, "friend1", "lean_laugh")
    if b is not None:
        k = int(round(b * 4)) if b > .02 else 0
    else:
        t = prog(f, S31_LEAN, 12) if f >= S31_LEAN else 0.0
        k = 0 if f < S31_LEAN else max(1, int(round(t * 4)))
    ch = (f // 6) % 2
    with cam(c, st):
        C.put(c, S["l%d_c%d" % (k, ch)])


# ============================================================================================== SHOT 32
# close, low front three-quarter: 'Parties drain you' - he pulls the mustard drawstrings until the hood is a hole
S32_BEAT = 3225
S32_L, S32_RD, S32_RIM = (.25, -.2, .9), (-.2, -1, 0), "#ffc890"
S32_HEAD = (560, 690, 225)

def _s32_place():
    bg = Plane("#4a1a34")
    bulbs = C.party_wall(bg, seed=32, lights_y=(200, 290), window=(620, 300, 1120, 1100), lamp=(150, 860))
    soft = Plane(); L, rd, rimc = S31_L, S31_RD, S31_RIM
    # friends soft behind him: friend 2 and friend 3 chatting, friend 1's curls at the left edge, all well inside the frame
    C.dressed(soft, "friend3", 210, 560, 150, 35, 0, dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30), L, rd, rimc, ink=9, bottom=8)
    C.dressed(soft, "friend2", 900, 600, 150, -40, 0, dict(eyes="open", lid=.2, brows="up", mouth="talk", look=(-.7, 0), mouth_lat=-30), L, rd, rimc, ink=9, bottom=8)
    D.silhouette_rim(soft, (0, -1), rimc, width=8, k=.6)
    return bg, soft, bulbs

def _s32_build(stage="open"):
    L, rd, rimc = S32_L, S32_RD, S32_RIM
    bg, soft, bulbs = _memo("s32bg", _s32_place)
    fig = Plane(); hx, hy, r = S32_HEAD
    sp = dict(eyes="open", lid=.5, brows="sad", mouth="flat", look=(0, -.1), mouth_lat=-30)
    if stage == "half": sp.update(lid=.62, brows="sad", mouth="frown")
    C.dressed(fig, "hero", hx, hy, r, 12, -8, sp, L, rd, rimc, ink=13, bottom=7, head=False)
    hood = C.hero_hooded(fig, hx, hy, r, 12, -8, sp, L, rd, rimc, 13, stage)
    # the drawstrings out of the eyelets under the opening, down into the two ball hands pulling them
    pull = {"open": 0.0, "half": .55, "shut": 1.0}[stage]
    hands = [(hx - r * (.55 + .25 * pull), hy + r * (1.95 + .35 * pull)), (hx + r * (.62 + .25 * pull), hy + r * (1.9 + .35 * pull))]
    for (ex, ey), (hxx, hyy), sg in zip(hood["eyelets"], hands, (-1, 1)):
        sag = r * .18 * (1 - pull)
        pts = [(ex, ey), ((ex + hxx) / 2 + sg * sag * .3, (ey + hyy) / 2 + sag), (hxx, hyy - r * .1)]
        fig.stroke(pts, r * .07 + 3, r * .07 + 3, INK, taper=(0, 0)); fig.stroke(pts, r * .055, r * .055, C.MUSTARD, taper=(0, 0))
        fig.flat(ellipse(ex, ey, r * .05, r * .045), "#d8d0c0"); fig.ink(ellipse(ex, ey, r * .05, r * .045), 3, INK)
    for (hxx, hyy), sg in zip(hands, (-1, 1)):
        sh = (hx + sg * r * 1.15, hy + r * 1.55)
        C.arm(fig, sh, (hxx, hyy), C.TEAL, L, rd, rimc, r * .3, ink=12, bend=.22 * sg)
        C.ball_hand(fig, hxx, hyy, r * .3, L, rd, rimc, ink=12, knuckles=0)
        if pull > .3:     # the string ends pulled tight out of the fists
            fig.stroke([(hxx, hyy + r * .25), (hxx + sg * r * .06, hyy + r * .55)], r * .05, r * .05, C.MUSTARD, taper=(0, 0))
            form(fig, ellipse(hxx + sg * r * .07, hyy + r * .6, r * .04, r * .07), "#c8c2b4", light=L, shade="#6e6a64", spec=(.6, 8), ink=3, R=4)
    D.silhouette_rim(fig, (-.2, -1), rimc, width=12, k=.8)
    Lp = dict(sun=(560, 250), glow=C.bulb_glows(bulbs, 70, .3) + [(560, 330, 520, (1, .72, .55), .45, 1.3)],
              haze=[(0, 1000, "#ffb890", .08)], motes=dict(box=(60, 120, 1020, 1200), n=36, seed=32, col="#ffe0c0"),
              bloom=(.76, .4, (1, .8, .6)), vig=.22)
    return [(bg, dict(blur=7.0)), (soft, dict(blur=5.0)), (fig, {})], Lp, fig.a.copy()

def _s32_states():
    return step_states("s32", _s32_build, {k: dict(stage=k) for k in ("open", "half", "shut")}, deps=(_s32_build, _s32_place), v=1)

def shot32(c, f, st):
    S = _s32_states()
    bs, bh = bv(st, "hero", "hood_shut"), bv(st, "hero", "hood_half")
    if bs is not None and bs >= .5: key = "shut"
    elif (bh is not None and bh >= .5) or drawing_of(st, "hero") == "hood_half": key = "half"
    elif bh is not None or bs is not None or drawing_of(st, "hero") == "hood_open_close": key = "open"
    else: key = "open" if f < S32_BEAT else ("half" if f < S32_BEAT + 8 else "shut")
    with cam(c, st):
        C.put(c, S[key])


# ============================================================================================== SHOT 35
# eye level: friend 2 walks out past the lens (big, soft, waving); as she clears the frame his smile steps up a size
S35_BEAT = 3542
S35_EXIT = 30

def blur_plane(pl, sig):
    q = Plane(); q.rgb = cv2.GaussianBlur(pl.rgb, (0, 0), sig); q.a = np.clip(cv2.GaussianBlur(pl.a, (0, 0), sig), 0, 1); return q

def _s35_place():
    bg = Plane("#4a1a34")
    bulbs = C.party_wall(bg, seed=35, lights_y=(210, 300), window=(560, 340, 1100, 1060), lamp=None)
    back = Plane(); L, rd, rimc = S31_L, S31_RD, S31_RIM
    C.dressed(back, "friend3", 330, 600, 128, 40, 0, dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30), L, rd, rimc, ink=8, bottom=8)
    C.dressed(back, "friend1", 120, 640, 135, 60, 0, dict(eyes="open", lid=.2, brows="up", mouth="talk", look=(.7, 0), mouth_lat=-30), L, rd, rimc, ink=8, bottom=8)
    D.silhouette_rim(back, (0, -1), rimc, width=7, k=.6)
    return bg, back, bulbs

def _s35_build(smile=2, with_f2=False, hero_on=True):
    L, rd, rimc = (-.15, -.35, .9), (0, -1, 0), "#ffc890"
    bg, back, bulbs = _memo("s35bg", _s35_place)
    fig = Plane(); f2 = Plane()
    hx, hy, r = 690, 690, 205
    if hero_on:
        sp = C.smile_spec(smile, look=(-.55, 0), mouth_lat=-30)
        cx, cy = hx - r * .1, hy + r * 2.4
        C.hero_fig(fig, hx, hy, r, -32, 0, sp, L, rd, rimc, ink=12, bottom=7, arms=[dict(sh="near", hand=(cx - r * .15, cy), bend=.25, hr=r * .28)])
        C.red_cup(fig, cx - r * .3, cy + r * .32, r * .62, L, rd, rimc, ink=10)
        C.ball_hand(fig, cx - r * .12, cy, r * .27, L, rd, rimc, ink=11)
        D.silhouette_rim(fig, (0, -1), rimc, width=11, k=.75)
    if with_f2:     # friend 2 in profile walking out to screen left, close to the lens, waving back over her shoulder
        x, y, r2 = 300, 820, 330
        C.arm(f2, (x + r2 * .7, y + r2 * 1.4), (x + r2 * 1.05, y + r2 * .25), C.CARDI, L, rd, rimc, r2 * .26, ink=12, bend=-.2)
        C.ball_hand(f2, x + r2 * 1.05, y + r2 * .2, r2 * .26, L, rd, rimc, ink=12)
        C.dressed(f2, "friend2", x, y, r2, -78, 0, dict(eyes="happy", brows="up", mouth="smile", mouth_lat=-30, look=(-.5, 0)), L, rd, rimc, ink=14, bottom=5)
        D.silhouette_rim(f2, (0, -1), rimc, width=12, k=.5)
        f2 = blur_plane(f2, 7.0)
    Lp = dict(sun=(820, 260), glow=C.bulb_glows(bulbs, 60, .25) + [(830, 420, 520, (1, .72, .55), .38, 1.4)],
              haze=[(0, 900, "#ffb890", .06)], motes=dict(box=(60, 120, 1020, 1200), n=36, seed=35, col="#ffe0c0"),
              bloom=(.78, .35, (1, .8, .6)), vig=.2)
    layers = [(bg, dict(blur=3.6)), (back, dict(blur=2.4)), (fig, {})]
    if with_f2: layers.append((f2, {}))
    return layers, Lp, np.clip(fig.a + back.a, 0, 1), dict(fig=fig, f2=f2)

def _s35_states():
    jobs = [(dict(smile=2), {"s2": "full"}), (dict(smile=3), {"s3": "full"}), (dict(smile=2, with_f2=True), {"f2": "f2"})]
    return sprite_states("s35", _s35_build, jobs, deps=(_s35_build, _s35_place, blur_plane), v=1)

def shot35(c, f, st):
    S = _s35_states(); f0 = st["f0"]
    b = bv(st, "hero", "smile_3")
    big = (b >= .5) if b is not None else f >= S35_BEAT
    t = prog(f, f0, S35_EXIT, ease_in)
    with cam(c, st):
        C.put(c, S["s3" if big else "s2"])
        if t < 1:
            C.put(c, S["f2"], dx=-t * 900, dy=-abs(math.sin(f * math.pi / 14)) * 10)
    source_tag(c, st, f=f)            # on through the whole claim (Critic: no 1 s dropout in 35)


# ============================================================================================== SHOTS 34 and 36
# high wide from the bookshelf corner: the party (34), friend 4 waves and heads for the door on 'smarter'; the same camera
# empties (36): friends 1 and 3 walk out of the door on 'fewer', and on 'around' he beams alone with the cup raised
S34_WAVE = 3467
S36_EXIT, S36_BEAM = 3586, 3630
HW_L, HW_RD, HW_RIM = (-.2, -.3, .9), (.5, -1, 0), "#ffd0a0"
HW_R = 175                                    # the hero's head radius: the group fills the frame (lead, 2026-12-09)
# (x, foot y, yaw, head radius): back pair small and high, hero in the middle, front pair big and low at the sides; the door
# (upper left) stays clear
# friend 4 (who leaves on 'smarter') stands at the front right, big and readable (Critic GAG-C1); the front pair's faces end
# above y 1270 (caption band)
HW_POS = dict(hero=(560, 1540, 0, 180), friend1=(205, 1790, 40, 178), friend4=(885, 1800, -40, 178), friend3=(400, 1170, 30, 140),
              friend2=(800, 1180, -30, 145))
HW_DOOR_PT = (150, 760)                       # where the walkers vanish into the doorway

def _hw_place(gold):
    bg = Plane("#2a1418")
    bulbs = C.party_high_room(bg, gold=gold)
    jamb = Plane()                             # the near door jamb, drawn over the walkers as they pass into the hall
    x0, y0, x1, y1 = C.HW_DOOR
    form(jamb, poly([(x1 - 6, y0 - 10), (x1 + 22, y0 - 16), (x1 + 22, y1 - 110), (x1 - 6, y1 - 118)]), "#e8d8c0", light=HW_L, shade="#8a7a6a", ink=6, R=6)
    # the door leaf swung open into the room: wood with two raised panels and a brass knob (redrawn over the room's own)
    lf = poly([(x1 + 22, y0 - 16), (x1 + 120, y0 + 20), (x1 + 120, y1 - 80), (x1 + 22, y1 - 110)])
    form(jamb, lf, "#9a6a46", light=HW_L, shade="#3a2214", core=.15, grad=.6, rim=HW_RIM, rim_dir=(1, -.3, 0), rim_px=5, ink=7, R=30)
    for (ya, yb) in ((y0 + 40, y0 + 240), (y0 + 290, y1 - 150)):
        pn = poly([(x1 + 40, ya), (x1 + 104, ya + 22), (x1 + 104, yb + 16), (x1 + 40, yb)])
        form(jamb, pn, "#8a5a3a", light=HW_L, shade="#2a160c", core=.2, ink=4, R=10)
        jamb.stroke([(x1 + 40, ya), (x1 + 104, ya + 22)], 3, 3, "#d8a878", alpha=.7, taper=(0, 0))
    form(jamb, ellipse(x1 + 108, (y0 + y1) / 2 + 10, 9, 9), "#e8c060", light=HW_L, shade="#8a6020", spec=(.6, 6), ink=3, R=4)
    return bg, jamb, bulbs

def _hw_fig(p, who, x, yf, yaw, spec, legs="stand", wave=False, cup_up=False, r=None):
    r = r or HW_POS[who][3]; L, rd, rimc = HW_L, HW_RD, HW_RIM
    cup = lambda pl, hd: C.red_cup(pl, hd[0] - r * .1, hd[1] + r * .3, r * .62, L, rd, rimc, ink=6)
    if who == "hero":
        if cup_up: arms = [(1.0, 1.4, 1.35, -.4, -.2, cup)]
        else: arms = [(1.0, 1.4, .45, 2.35, -.25, cup)]
    elif wave: arms = [(-1.0, 1.4, -1.5, -.3, .2)]
    else: arms = [(.95, 1.4, .4, 2.35, -.25, cup)]
    C.person_high(p, who, x, yf, r, yaw, spec, L, rd, rimc, ink=max(9, r * .075), legs=legs, arms=arms)

def _hw_build(scene="34", f4="chat", walk=None, smile=1, chat=0, skip=(), cup_up=False):
    """scene '34': everyone; '36': friends 1 and 3 + the hero. walk: (who, legs) for a sprite job"""
    gold = 0.0 if scene == "34" else .6
    bg, jamb, bulbs = _memo("hw_bg_%s" % scene, lambda: _hw_place(gold))
    L, rd, rimc = HW_L, HW_RD, HW_RIM
    planes = {}
    talk = ("talk", "smile")[chat % 2]; talk2 = ("smile", "talk")[chat % 2]
    who_list = ["friend3", "friend4", "hero", "friend1", "friend2"] if scene == "34" else ["friend3", "hero", "friend1"]
    figs = Plane()
    for who in who_list:
        if who in skip: continue
        x, yf, yaw, _ = HW_POS[who]
        pl = Plane()
        if who == "hero":
            sp = C.smile_spec(smile, look=(0, -.5)) if smile < 4 else C.smile_spec(4)
            _hw_fig(pl, "hero", x, yf, yaw, sp, cup_up=cup_up)
        elif who == "friend4" and f4 == "wave":
            _hw_fig(pl, who, x, yf, -60, dict(eyes="happy", brows="up", mouth="open", mouth_lat=-30), wave=True)
        else:
            sp = dict(eyes="open", lid=.2, brows="up", mouth=talk if who in ("friend1", "friend4") else talk2, look=(0, -.4), mouth_lat=-30)
            if who == "friend3": sp.update(eyes="happy", mouth="laugh" if chat % 2 else "smile")
            _hw_fig(pl, who, x, yf, yaw, sp)
        planes[who] = pl
    for pl in planes.values(): D.silhouette_rim(pl, (.4, -1), rimc, width=9, k=.6)
    if walk is not None:          # one walker drawing alone (its own plane, cut as a sprite)
        who, legs, wave = walk
        wp = Plane(); _hw_fig(wp, who, HW_POS[who][0], HW_POS[who][1], -70 if who != "friend4" else -60, dict(eyes="happy", brows="up", mouth="smile", mouth_lat=-30), legs=legs, wave=wave)
        D.silhouette_rim(wp, (.4, -1), rimc, width=7, k=.6); planes["walk"] = wp
    Lp = dict(sun=(800, 200), glow=C.bulb_glows(bulbs, 45, .3) + [(800, 220, 420, (1, .74, .55), .4, 1.4), (140, 520, 260, (1, .86, .6), .45, 1.5)],
              haze=[(0, 700, "#ffb890" if scene == "34" else "#ffc880", .08)], motes=dict(box=(60, 80, 1020, 1200), n=40, seed=34, col="#ffe0c0"),
              bloom=(.78, .35, (1, .82, .6)), vig=.22, warm=.07)
    order = sorted(planes, key=lambda w: HW_POS[w][1] if w in HW_POS else 0)
    if "walk" in planes: order = [w for w in order if w != "walk"] + ["walk"]      # the walker last: its sprite is itself
    layers = [(bg, dict(blur=.8))] + [(planes[w], {}) for w in order]
    occl = np.clip(sum(pl.a for pl in planes.values()), 0, 1)
    planes["jamb"] = jamb
    return layers + [(jamb, {})], Lp, occl, planes

def _s34_states():
    jobs = []
    for ch in (0, 1):
        jobs.append((dict(scene="34", chat=ch), {"all_c%d" % ch: "full"}))
        jobs.append((dict(scene="34", chat=ch, skip=("friend4",)), {"no4_c%d" % ch: "full"}))
    jobs.append((dict(scene="34", f4="wave"), {"f4wave": "friend4", "f4wave_full": "full"}))
    for lg in ("walkA", "walkB"):
        jobs.append((dict(scene="34", skip=("friend4",), walk=("friend4", lg, True)), {"f4_" + lg: "walk"}))
    jobs.append((dict(scene="34"), {"jamb": "jamb"}))
    return sprite_states("s34", _hw_build, jobs, deps=(_hw_build, _hw_place, _hw_fig), v=1)

def _walker(c, S, f, start, n, x0y0, prefix, jamb, delay=10, s_end=.42, fade=4):
    """the walker: the wave drawing for `delay` frames, then steps (walkA / walkB on eights) along an eased path to the
    door, each step with a bob; smaller with distance; fades through the doorway in the last `fade` frames"""
    if f < start: return False
    if f < start + delay:
        C.put(c, S[prefix + "wave"]); return True
    t = (f - start - delay) / float(n)
    if t >= 1: return False
    x0, y0 = x0y0; tx, ty = HW_DOOR_PT
    e = ease_io(t)
    s = 1 - (1 - s_end) * e
    ph = (f - start - delay) / 8.0
    legs = "walkA" if int(ph) % 2 == 0 else "walkB"
    bob = -abs(math.sin(ph * math.pi)) * 14 * s
    a = 1.0 if t < 1 - fade / float(n) else max(0.0, (1 - t) * n / fade)
    C.put_scaled(c, S[prefix + legs], s, x0, y0, dx=(tx - x0) * e, dy=(ty - y0) * e + bob, alpha=a)
    return True

def shot34(c, f, st):
    S = _s34_states(); ch = (f // 9) % 2
    gone4 = after(st, f, "friend4", ("wave", "leave"), S34_WAVE)
    with cam(c, st):
        if not gone4:
            C.put(c, S["all_c%d" % ch])
        else:
            C.put(c, S["no4_c%d" % ch])
            x, yf = HW_POS["friend4"][:2]
            _walker(c, {"f4wave": S["f4wave"], "f4walkA": S["f4_walkA"], "f4walkB": S["f4_walkB"]}, f, S34_WAVE, 3509 - S34_WAVE - 18, (x, yf), "f4", None,
                    delay=18, s_end=.4)
            pass                       # friend 4 is the nearest figure: his walk passes in front of everyone
            C.put(c, S["jamb"])
    source_tag(c, st, f=f)

def _s36_states():
    jobs = []
    for ch in (0, 1):
        jobs.append((dict(scene="36", chat=ch, smile=3), {"all_c%d" % ch: "full"}))
    jobs.append((dict(scene="36", smile=3, skip=("friend1", "friend3")), {"alone3": "full", "h_alone3": "hero"}))
    jobs.append((dict(scene="36", smile=4, skip=("friend1", "friend3"), cup_up=True), {"beam": "full", "h_beam": "hero"}))
    for who in ("friend1", "friend3"):
        jobs.append((dict(scene="36", walk=(who, "stand", True), skip=("friend1", "friend3")), {who + "wave": "walk"}))
        for lg in ("walkA", "walkB"):
            jobs.append((dict(scene="36", walk=(who, lg, True), skip=("friend1", "friend3")), {who + lg: "walk"}))
    jobs.append((dict(scene="36"), {"jamb": "jamb"}))
    return sprite_states("s36", _hw_build, jobs, deps=(_hw_build, _hw_place, _hw_fig), v=1)

def shot36(c, f, st):
    S = _s36_states(); ch = (f // 9) % 2
    leaving = after(st, f, "friend1", ("exit", "door"), S36_EXIT)
    b = bv(st, "hero", "beam_cup_up")
    beam = (b >= .5) if b is not None else f >= S36_BEAM
    with cam(c, st):
        if not leaving:
            C.put(c, S["all_c%d" % ch])
        else:
            C.put(c, S["beam" if beam else "alone3"])
            # back to front: friend 3 (behind him), the hero again over her, friend 1 (in front of everyone)
            x, yf = HW_POS["friend3"][:2]
            _walker(c, S, f, 3590, 24, (x, yf), "friend3", None, delay=16, s_end=.6)
            C.put(c, S["h_beam" if beam else "h_alone3"])
            x, yf = HW_POS["friend1"][:2]
            _walker(c, S, f, 3586, 24, (x, yf), "friend1", None, delay=16, s_end=.42)
            C.put(c, S["jamb"])
    source_tag(c, st, f=f)


SHOTS = {31: shot31, 32: shot32, 34: shot34, 35: shot35, 36: shot36}
