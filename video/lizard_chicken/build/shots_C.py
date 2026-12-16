"""shots_C.py - Artist C, lizard_chicken: shots 33-52 (frames 3100-4935).
33-34 and 44-52 at the new bend (A's RiverWorld site 'new', A's lizard, hens and gate, read-only); 35-43 the people at a distance in C's own
places (cast_C.py: the street, the home, the office, the building) with A's person() and lizard_shadow() (read-only).
Tone: sincere from 'Psychologists' (35) on, no gags; G6b (the scan in 34) is cold, not funny.
Method (friends C): every drawing state is one finished picture (set planes + figure planes + the set's light pass + ONE fixed grade per
shot fitted on its reference state; neutral darks; one per-channel black level measured where the camera shows; edge rows lifted in the
shot's own shade colour), kept in build/cache_C/ (cutil_C.ShotBake). Per frame: the state from a LATCHED ladder (never a pop-back, never a
dissolve), whole sprites moved on eased paths, live rain inside the camera, the shot camera with a slow drift, the source tag outside it."""
import sys, os, math
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as LC
import shotutil as U
import cast_C as C
import cutil_C as CU
from lizard_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
PAL = LC.PAL


# ====================================================================================== shared helpers
_SETS = {}
def set_of(fn, *a, **k):
    key = (fn.__name__, a, tuple(sorted(k.items())))
    if key not in _SETS: _SETS[key] = fn(*a, **k)
    return _SETS[key]

def fig(fn):
    p = Plane(); p.ink_k = 1.2; a = fn(p) or {}
    return p, a

def layers_of(*items):
    out = []
    for it in items:
        if it is None: continue
        if isinstance(it, list): out += it
        elif isinstance(it, tuple): out.append(it)
        else: out.append((it, {}))
    return out

def build(layers, L, figs=(), occl_extra=None, keep=None, lift=None, shade=None, cut=None, expo=None):
    occ = np.zeros((H, W), np.float32)
    for p in figs: occ = np.maximum(occ, p.a)
    occ = cv2.GaussianBlur(occ, (0, 0), 6)
    if occl_extra is not None: occ = np.maximum(occ, occl_extra)
    return dict(layers=layers, L=L, occl=occ, keep=keep, lift=lift, shade=shade, cut=cut, expo=expo)

def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def ladder(f, steps, first):
    """the state at frame f: steps = [(frame, state)] in order; latched (held from its frame on, never back)"""
    cur = first
    for fr, s in steps:
        if f >= fr: cur = s
    return cur

def blinking(f, starts):
    return any(s <= f < s + 3 for s in starts)

def tag(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag": U.tag(c, st, f, ov["id"])

def rain(c, f, n=110, seed=0, box=(-40, -40, W + 40, H + 40), speed=(34, 52), ln=(26, 48), alpha=.42, ang=.1, col=(.8, .86, .96)):
    """live falling rain inside the camera: streaks on fixed paths (never grain), the same streak never jumps back"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box; hh = y1 - y0
    for k in range(n):
        x, yo, v, l, w = r_.uniform(x0, x1), r_.uniform(0, hh), r_.uniform(*speed), r_.uniform(*ln), r_.uniform(1.6, 3.0)
        y = y0 + (yo + v * f) % hh; xx = x - ang * (y - y0)
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], alpha * r_.uniform(.5, 1)), StrokeWidth=w,
                        StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(xx, y, xx - ang * l, y + l, pt)

def bg_draw(c, st, item, drift=(0, -3)):
    with U.cam(c, st, drift):
        LC.put(c, item)


# ====================================================================================== 35-43: the people (C's places, A's people)
HS = LC.HSPEC
SWAP = dict(s36_lean=3465, s38_tuck=3650, s39_tail=3744, s40_lower=3814, s41_lamp=3918, s43_flood=4076, s35_lamp=3351)
COOL_BAND = (1250, 1480, (.5, .54, .72), .55, .5)

def person(p, s, role, x, y, r, yaw=0.0, pose="stand", eyes="open", mouth=None, look=(0, 0), pitch=0.0, umbrella=False, step=0.0, tint=None):
    sp = HS(eyes=eyes, mouth=mouth or ("smile" if role == "protector" else "soft_smile"), look=look, brows="calm", lid=.15)
    if sp["mouth"] == "soft_smile": sp["mouth"] = "smile"
    return LC.person(p, x, y, r, yaw=yaw, L=s["fig_L"], rd=s["rd"](x, y), pose=pose, role=role, umbrella=umbrella, spec=sp, pitch=pitch,
                     rim=s["rim"], step=step)

def shadow_plane(quad, alpha=.62, blur=5.0, head_down=0.0, pose="rock_sit", yaw=-90.0, clip=None, col=(.07, .06, .1)):
    q = Plane(); m = LC.lizard_shadow(q, None, quad, None, col=col, alpha=alpha, pose=pose, yaw=yaw, blur=blur, head_down=head_down)
    if clip is not None: q.rgb *= clip[..., None]; q.a *= clip
    return q

def flip_quad(q):
    """a figure's own shadow on the ground: its silhouette mask warped to a quad (tl, tr, br, bl) = (head-left, head-right, feet-right, feet-left)"""
    return np.float32(q)

def fig_shadow(alpha_mask, quad, alpha=.55, blur=4.0, col=(.07, .06, .1)):
    ys, xs = np.nonzero(alpha_mask > .05)
    src = np.float32([[xs.min(), ys.min()], [xs.max(), ys.min()], [xs.max(), ys.max()], [xs.min(), ys.max()]])
    M = cv2.getPerspectiveTransform(src, np.float32(quad))
    m = cv2.GaussianBlur(cv2.warpPerspective(alpha_mask.astype(np.float32), M, (W, H)), (0, 0), blur) * alpha
    q = Plane(); q.rgb[:] = np.array(col, np.float32) * m[..., None]; q.a = m.astype(np.float32); return q

class Shot:
    """states {name: builder() -> build dict}; pick(f, st) -> name; a full-frame picture per state, one grade per shot (ref state).
    life: the figures (the build's keep mask) are also kept as a sprite cut from the SAME finished picture and redrawn over it with a
    small vertical stretch about their feet from the actors' dy (breath, bobs) and pulse channels: the stretch is never below 1, so the
    sprite always covers the figure it was cut from (no double edge)."""
    def __init__(self, name, states, ref, pick, fixed=None, median=34.0, live=None, drift=(0, -3), life=True, amp=8.0, pulse_px=14.0,
                 box=(70, 230, 1010, 1580)):
        self.B = CU.ShotBake(name, states, ref=ref, fixed=fixed, median=median, box=box)
        self.pick, self.live, self.drift, self.life, self.amp, self.pulse_px = pick, live, drift, life, amp, pulse_px
        self.name, self.sprites, self._st = name, {}, {}
    def _built(self, state):
        if state not in self._st: self._st[state] = self.B.b[state]()
        return self._st[state]
    def item(self, state):
        if state in self.B.items: return self.B.items[state]
        B = self.B; prm, bk = B.cal(); bl = [float(x) for x in bk]
        def make():
            return CU.finish_state(self._built(state), prm, bk, B.keep, B.knee)
        it = CU.KP.kept("%s_%s" % (B.name, state), make, B.v, list(prm), bl, B._src(), repr(B.extra)); B.items[state] = it
        if self.life:
            def cut():
                st_ = self._built(state); img = CU.finish_state(st_, prm, bk, B.keep, B.knee)
                m = np.clip(np.asarray(st_.get("keep"), np.float32), 0, 1); m = cv2.GaussianBlur(m, (0, 0), .8)
                return LC.sprite_of(img, m, pad=3)
            self.sprites[state] = CU.KP.kept("%s_%s_life" % (B.name, state), cut, B.v, list(prm), bl, B._src(), repr(B.extra), "life1")
        self._st.pop(state, None)
        return it
    def stretch(self, st):
        acts = (st.get("actors") or {}).values()
        dys = [float(a.get("dy") or 0.0) for a in acts if a.get("dy")]
        dy = dys[0] if dys else 0.0
        pl = max([float(a.get("pulse") or 0.0) for a in acts] + [0.0])
        return max(0.0, self.amp + max(-self.amp, min(self.amp, dy))) + self.pulse_px * pl
    def __call__(self, c, f, st):
        s = self.pick(f, st); A = st.get("actors") or {}
        tg = int(round(float((A.get("lizard") or {}).get("tongue") or 0)))
        if tg and "%s_t%d" % (s, min(tg, 2)) in self.B.b: s = "%s_t%d" % (s, min(tg, 2))
        for an, a in A.items():
            if a.get("blink") and "%s_bl_%s" % (s, an) in self.B.b: s = "%s_bl_%s" % (s, an)
        with U.cam(c, st, self.drift):
            LC.put(c, self.item(s))
            if self.life and s in self.sprites and st.get("actors"):
                img, (x0, y0) = self.sprites[s]; h = float(img.height()); px = self.stretch(st)
                if h > 8 and px > .25:
                    yb = y0 + h; c.save(); c.translate(0, yb); c.scale(1.0, (h + px) / h); c.translate(0, -yb)
                    c.drawImage(img, x0, y0, LC.LIN); c.restore()
            if self.live: self.live(c, f, st)
        tag(c, st, f)

def _rain(n, seed, **k):
    return lambda c, f, st: rain(c, f, n, seed=seed, **k)

# ---------------------------------------------------------------------------------------- 35 WALL_TWO (dusk, the lamp comes on on 'name')
def s35(lamp, bp=False, by=False):
    s = set_of(C.street_wall, lamp=lamp)
    pf, pa = fig(lambda p: person(p, s, "protector", 735, 1000 - 2.78 * 98, 98, yaw=-38, pose="sit", pitch=-8,
                                     eyes="closed" if bp else "open", look=(-.35, .35)))
    yf, ya = fig(lambda p: person(p, s, "you", 330, 905, 102, yaw=62, pose="look_up", eyes="closed" if by else "open", look=(.45, -.5)))
    return build(layers_of(s["back"], s["front"], pf, yf), s["L"], figs=[pf, yf], keep=np.maximum(pf.a, yf.a), shade=COOL_BAND)
S35 = Shot("s35", {"off": lambda: s35(False), "off_bp": lambda: s35(False, bp=True), "on": lambda: s35(True), "on_by": lambda: s35(True, by=True),
            "on_bl_protector": lambda: s35(True, bp=True)},
           "on", lambda f, st: ("on" if f >= SWAP["s35_lamp"] else "off") + ("_bp" if 3331 <= f < 3334 else "_by" if 3361 <= f < 3364 else ""))

# ---------------------------------------------------------------------------------------- 36 WALL_SHADOW (BETRAYAL / BLINDNESS, the lizard on the wall)
def s36(lean=False):
    s = set_of(C.wall_lit)
    sh = shadow_plane([(250, 150), (1180, 150), (1180, 1000), (250, 1000)], alpha=.7, blur=4, clip=s["wall_mask"])
    pr = 112; yr = 102
    if lean:   # both faces to the lens: he looks down at her (three-quarter front), her cheek on his shoulder, eyes shut, content
        pf, pa = fig(lambda p: person(p, s, "protector", 700, 1180 - 2.78 * pr, pr, yaw=-18, pose="sit", look=(-.45, .55), pitch=14))
        yf, ya = fig(lambda p: person(p, s, "you", 515, 1180 - 2.78 * yr + 50, yr * .94, yaw=22, pose="sit", eyes="closed", mouth="smile", pitch=4))
    else: pf, pa = fig(lambda p: person(p, s, "protector", 700, 1180 - 2.78 * pr, pr, yaw=-30, pose="sit", look=(-.3, .3)))
    if not lean: yf, ya = fig(lambda p: person(p, s, "you", 420, 1180 - 2.78 * yr, yr, yaw=45, pose="sit", look=(.6, -.4)))
    L36 = dict(s["L"]); L36["glow"] = [(g[0], min(g[1], 720)) + tuple(g[2:]) for g in s["L"]["glow"]]   # the lamp's glow off the red band
    return build(layers_of(s["back"], (sh, {}), s["front"], pf, yf), L36, figs=[pf, yf], keep=np.maximum(pf.a, yf.a),
                 shade=(1240, 1510, (.18, .24, .6), .97, 1.0))
S36 = Shot("s36", {"look": lambda: s36(), "lean": lambda: s36(True)}, "look", lambda f, st: "lean" if f >= SWAP["s36_lean"] else "look")

# ---------------------------------------------------------------------------------------- 37 STREET_WALK (wet night street, her hand on his sleeve)
def s37():
    s = set_of(C.rain_street); gy = 1150; r = 96
    pf, pa = fig(lambda p: person(p, s, "protector", 430, gy - 6.2 * r, r, yaw=-40, pose="walk", step=.5))
    yf, ya = fig(lambda p: person(p, s, "you", 640, gy - 6.2 * r * .95 + 3, r * .95, yaw=-28, pose="hold_sleeve", look=(-.5, -.5), step=-.4))
    return build(layers_of(s["back"], pf, yf, s["front"]), s["L"], figs=[pf, yf], keep=np.maximum(pf.a, yf.a))
S37 = Shot("s37", {"walk": s37}, "walk", lambda f, st: "walk", live=_rain(130, 37))

# ---------------------------------------------------------------------------------------- 38 UMBRELLA (she tucks closer on 'safe')
def s38(tuck=False):
    s = set_of(C.umbrella_ground)
    yx, yy = (470, 800) if tuck else (400, 815)
    yf, ya = fig(lambda p: person(p, s, "you", yx, yy, 122, yaw=48, pose="look_up", eyes="happy" if tuck else "open", look=(.5, -.6), pitch=-12))
    pf, pa = fig(lambda p: person(p, s, "protector", 680, 700, 128, yaw=-35, pose="stand", umbrella=True, look=(-.4, .4), pitch=-12))
    return build(layers_of(s["back"], yf, pf), s["L"], figs=[pf, yf], keep=np.maximum(pf.a, yf.a), shade=COOL_BAND)
S38 = Shot("s38", {"under": lambda: s38(), "tuck": lambda: s38(True)}, "under", lambda f, st: "tuck" if f >= SWAP["s38_tuck"] else "under",
           live=_rain(120, 38))
# ---------------------------------------------------------------------------------------- 39 FACE_UMBRELLA (the tail slides past behind her on 'see')
def canopy(p, s):
    """the dark umbrella's rim across the top of the frame, held from the right (his hand off frame): ribs, a lit edge, drips"""
    L = s["fig_L"]; rd = s["rd"](540, 300)
    sh = spline([(-120, 470), (200, 380), (540, 345), (880, 380), (1200, 470), (1200, -80), (-120, -80)], t=.6)
    form(p, sh, "#2a3040", light=L, shade="#141822", core=.1, rim="#ffc890", rim_dir=rd, rim_px=5, ink=7, ink_col=LC.INK_W, R=500)
    for x in (-40, 250, 540, 830, 1120):
        p.stroke([(540, -60), (x, 440 - abs(x - 540) * .1)], 5, 3, "#3e4860", alpha=.8)
    def drips(c):
        for x in range(-20, 1100, 96):
            y = 470 - 125 * (1 - ((x - 540) / 660) ** 2) + 12
            c.drawCircle(x, y + 10, 6, C.skp("#c8d8f0", .7)); c.drawCircle(x - 2, y + 7, 2, C.skp("#ffffff", .9))
    C.sk(p, drips)
    p.stroke([(1110, 1990), (1080, 900), (1060, 250)], 14, 14, "#1e1a20", taper=(0, 0))

def s39(part):
    s = set_of(C.rain_wall)
    yf, ya = fig(lambda p: person(p, s, "you", 520, 640, 200, yaw=35, pose="look_up", look=(.55, -.55)))
    cp, _ = fig(lambda p: canopy(p, s))
    if part == "bg": return build(layers_of(s["back"]), s["L"], shade=COOL_BAND)
    return build(layers_of(s["back"], yf, cp), s["L"], figs=[yf, cp], keep=yf.a, shade=COOL_BAND, cut=np.maximum(yf.a, cp.a) if part == "fg" else None)
_S39 = {}
def s39_tail():
    """the tail shadow as a dark sprite (the lizard's silhouette, big, its body off frame left: only the tail crosses the wall)"""
    if "img" not in _S39:
        m = LC.lizard_shadow(Plane(), None, [(-1700, 120), (900, 120), (900, 900), (-1700, 900)], None, alpha=1.0, blur=5)
        a = (m * .62).astype(np.float32); rgb = np.zeros((H, W, 3), np.float32) + np.array([.08, .06, .1], np.float32)
        _S39["img"] = LC.to_skia(rgb, a)
    return _S39["img"]
B39 = CU.ShotBake("s39", {"bg": lambda: s39("bg"), "fg": lambda: s39("fg"), "ref": lambda: s39("ref")}, ref="ref")
def shot39(c, f, st):
    with U.cam(c, st, (0, -3)):
        LC.put(c, B39.item("bg"))
        if f >= SWAP["s39_tail"]:
            t = ease((f - SWAP["s39_tail"]) / 30.0)
            c.drawImage(s39_tail(), -560 + 600 * t, 300 - 40 * t)
        LC.put(c, B39.item("fg"))
        rain(c, f, 90, seed=39)
    tag(c, st, f)

# ---------------------------------------------------------------------------------------- 40 STREET_SHADOW (high: his shadow is the lizard; on 'hurting' its head lowers)
def s40(lower=False):
    s = set_of(C.rain_wall)
    yf, ya = fig(lambda p: person(p, s, "you", 640, 800, 105, yaw=40, pose="look_up", look=(.5, -.5)))
    pf, pa = fig(lambda p: person(p, s, "protector", 830, 700, 112, yaw=-30, pose="stand", umbrella=True, look=(-.4, .4)))
    ysh = fig_shadow(yf.a, [(150, 520), (430, 520), (440, 1280), (140, 1280)], alpha=.62, blur=3)
    lsh = shadow_plane([(-40, 120), (700, 120), (700, 760), (-40, 760)] if not lower else [(-60, 300), (680, 300), (680, 940), (-60, 940)],
                       alpha=.66, blur=3, head_down=1.0 if lower else 0.0, clip=s["wall_mask"])
    return build(layers_of(s["back"], (ysh, {}), (lsh, {}), yf, pf), s["L"], figs=[pf, yf], keep=np.maximum(pf.a, yf.a), shade=COOL_BAND)
S40 = Shot("s40", {"up": lambda: s40(), "lower": lambda: s40(True)}, "up", lambda f, st: "lower" if f >= SWAP["s40_lower"] else "up",
           live=_rain(110, 40))

# ---------------------------------------------------------------------------------------- 41 HOME (the lamp comes on; the shadow lands on the curtain)
def s41(lamp=False):
    s = set_of(C.home, lamp=lamp)
    yf, ya = fig(lambda p: person(p, s, "you", 400, 905, 106, yaw=32, pose="look_up", look=(.55, -.5)))
    mid = s["mid"]
    if lamp:
        cm = s["curtain_mask"]
        sh = shadow_plane([(560, 500), (1260, 500), (1260, 1150), (560, 1150)], alpha=.6, blur=6, clip=cm, yaw=-90)
        mid = mid + [(sh, {})]
    return build(layers_of(s["back"], yf, mid, s["front"]), s["L"], figs=[yf], keep=yf.a, shade=COOL_BAND)
S41 = Shot("s41", {"off": lambda: s41(), "on": lambda: s41(True)}, "on", lambda f, st: "on" if f >= SWAP["s41_lamp"] else "off")

# ---------------------------------------------------------------------------------------- 42 OFFICE (the frosted door; the shadow on the glass)
def s42():
    s = set_of(C.office)
    yf, ya = fig(lambda p: person(p, s, "you", 465, 735, 105, yaw=28, pose="look_up", look=(.4, -.55)))
    sh = shadow_plane([(500, 420), (1000, 420), (1000, 1140), (500, 1140)], alpha=.42, blur=14, clip=s["glass_mask"], yaw=-90)
    return build(layers_of(s["back"], yf, s["mid"], (sh, {}), s["front"]), s["L"], figs=[yf], keep=yf.a)
S42 = Shot("s42", {"door": s42}, "door", lambda f, st: "door")

# ---------------------------------------------------------------------------------------- 43 BUILDING (floodlights; the shadow climbs the columns)
CROWD43 = [(170, 1100, 34, 20), (420, 1085, 32, 12), (680, 1090, 33, -15), (900, 1105, 35, -22), (300, 1190, 40, 10), (790, 1195, 40, -12)]
def s43(flood=False):
    s = set_of(C.building, flood=flood)
    def crowd(p):
        for x, y, r, yaw in CROWD43:   # contact shadows on the treads: they stand ON the steps (and give the pushed frame its darkest darks)
            p.flat(ellipse(x + r * .5, y + 4, r * 1.9, r * .45), "#08080a")
        for i, (x, y, r, yaw) in enumerate(CROWD43):
            person(p, s, "plain", x, y - 6.2 * r + 2.2 * r, r, yaw=yaw, pose="look_up", look=(0, -.7), pitch=15)
    cf, _ = fig(crowd)
    lay = [s["back"]]
    if flood: lay.append((shadow_plane([(120, 280), (960, 280), (960, 1050), (120, 1050)], alpha=.6, blur=5, pose="climb", yaw=-90,
                                       clip=fullm_box(70, 300, 1010, 1050)), {}))
    L43 = dict(s["L"]); L43["glow"] = [((g[0], 860, 560) if g[2] > 500 else (g[0], min(g[1], 980), g[2])) + tuple(g[3:]) for g in s["L"].get("glow", [])]   # the flood glow off the caption treads
    L43["vig"] = .34
    L43["haze"] = [(700, 1000) + tuple(h[2:]) for h in s["L"].get("haze", [])]
    L43["core"] = [(g[0], min(g[1], 980)) + tuple(g[2:]) for g in s["L"].get("core", [])]
    return build(layers_of(*lay, s["front"], cf), L43, figs=[cf], keep=cf.a, shade=(1110, 1530, (.3, .32, .44), .9, .5))   # pale treads (the band at the end of the push) under the caption: a dark cool band
def fullm_box(x0, y0, x1, y1):
    m = np.zeros((H, W), np.float32); m[y0:y1, x0:x1] = 1; return m
S43 = Shot("s43", {"dusk": lambda: s43(), "flood": lambda: s43(True)}, "flood", lambda f, st: "flood" if f >= SWAP["s43_flood"] else "dusk")

# ====================================================================================== 33-34, 44-52: the new bend (A's RiverWorld site 'new')
RW = LC.RiverWorld()
_PLATE = {}
def plate(name, tod, cy=960.0, zoom=1.0, cx=540.0, **opt):
    key = (name, tod, cy, zoom, cx, repr(sorted(opt.items())))
    if key not in _PLATE: _PLATE[key] = RW.render(RW.cam(name, cx=cx, cy=cy, zoom=zoom), tod, **opt)
    return _PLATE[key]

FILL_L = (-.35, -.55, .76)
def rd_of(R):
    try:
        Lc = R["cam"].light(LC.unit(LC.v3(*R["S"]["sun"]))); return (float(Lc[0]), float(Lc[1]))
    except Exception: return (1.0, -.3)

def tint(pl, R, k=1.0):
    t = np.array(R.get("tint", (1, 1, 1)), np.float32); t = 1 - (1 - t) * k
    pl.rgb *= t[None, None, :]; return pl

def back_plane(R):
    q = Plane(); q.rgb[:] = R["img"]; q.a[:] = 1; return q

def water_on(q, R, seed, n=120):
    wm = R.get("water_mask")
    if wm is None: return
    wm = np.asarray(wm, np.float32); ys = np.nonzero(wm.max(axis=1) > .5)[0]
    if not len(ys): return
    base = q.rgb[min(H - 1, int(np.median(ys))), W // 2]
    C.ripples(q, (0, ys.min(), W, ys.max()), n, tuple(float(v) for v in np.clip(base * 1.5 + .06, 0, 1)), seed=seed, clip=wm)
    C.ripples(q, (0, ys.min(), W, ys.max()), n // 2, tuple(float(v) for v in np.clip(base * .55, 0, 1)), seed=seed + 1, clip=wm)

def scene(R, figs, extra_back=None, glows=(), core=(), shade=None, lift=None, seed=0, keep=None):
    back = back_plane(R); water_on(back, R, seed)
    if extra_back: extra_back(back)
    Lp = dict(R["L"]); Lp["glow"] = list(Lp.get("glow", [])) + list(glows); Lp["core"] = list(Lp.get("core", [])) + list(core)
    occl = np.array(R.get("occl"), np.float32) if R.get("occl") is not None else None
    ex = None
    for pl_ in figs: ex = pl_.a if ex is None else np.maximum(ex, pl_.a)
    b = build(layers_of((back, {}), *[(pl_, {}) for pl_ in figs]), Lp, figs=figs, occl_extra=occl, keep=keep if keep is not None else ex,
              shade=shade, lift=lift)
    return b

def rock_detail(R, y0=1000, seed=0):
    """drawn cracks, lichen rings and pits on the near rock face in shade (it was one dark field: the 4 % gate)"""
    def ex(q):
        img = R["img"]; l = img @ np.array([.2126, .7152, .0722], np.float32)
        wm = np.asarray(R.get("water_mask"), np.float32) if R.get("water_mask") is not None else 0
        m = ((l < .35) & (np.arange(H)[:, None] > y0)).astype(np.float32) * (1 - wm)
        m = cv2.GaussianBlur(m, (0, 0), 3)
        r_ = np.random.default_rng(seed)
        def dr(c):
            for k in range(64):
                x, y = r_.uniform(0, W), r_.uniform(y0, H); pts = [(x, y)]
                for j in range(5): x += r_.uniform(-60, 60); y += r_.uniform(10, 70); pts.append((x, y))
                pa = skia.Path(); pa.moveTo(*pts[0]); [pa.lineTo(*p_) for p_ in pts[1:]]
                c.drawPath(pa, C.skp("#0c0e14", .7, stroke=r_.uniform(3, 6)))
                c.drawPath(pa, C.skp("#5a6478", .35, stroke=2))
            for k in range(70):                                   # lichen crusts: flat irregular patches, a pale edge
                x, y, rr = r_.uniform(0, W), r_.uniform(y0, H), r_.uniform(14, 40)
                c.drawOval(skia.Rect(x - rr, y - rr * .45, x + rr, y + rr * .45), C.skp(["#4a5a4a", "#5a6656"][k % 2], .6))
                c.drawOval(skia.Rect(x - rr, y - rr * .45, x + rr, y + rr * .45), C.skp("#8a9480", .45, stroke=2.5))
        C.sk(q, dr, clip=m)
    return ex

def ground_tufts(y0, seed=0, n=220, cols=("#8a7a5a", "#5a6a3a", "#3a3428")):
    """drawn grass blades and stones on the near bank (the dark foreground was one field: the 4 % gate)"""
    def ex(q):
        r_ = np.random.default_rng(seed)
        def dr(c):
            for k in range(n):
                x, y = r_.uniform(-20, W + 20), y0 + (H - y0) * r_.uniform(0, 1) ** .8; sc = .6 + (y - y0) / 500
                if k % 4: c.drawLine(x, y, x + r_.uniform(-12, 12) * sc, y - r_.uniform(18, 42) * sc, C.skp(cols[k % 3], .8, stroke=3.5 * sc))
                else: c.drawOval(skia.Rect(x - 16 * sc, y - 7 * sc, x + 16 * sc, y + 7 * sc), C.skp("#6a6458", .85))
        C.sk(q, dr)
    return ex

def liz(R, x, y, s, k=.6, **kw):
    """the lizard on a plate: the front fill, the plate's rim direction, a bright rim (lead: never a dark blob), half the night tint"""
    kw.setdefault("rim", "#fff0c8")
    def fn(p):
        a = LC.lizard(p, x, y, s, L=FILL_L, rd=rd_of(R), **kw); tint(p, R, k); return a
    return fig(fn)

def hens(R, items, k=1.0):
    """items: [(kind, x, y, s, yaw, pose, face, extra kw)] back to front, on one plane"""
    def fn(p):
        out = []
        for it in items:
            kind, x, y, s_, yaw, pose, face = it[:7]; kw = it[7] if len(it) > 7 else {}
            out.append(LC.hen(kind, p, x, y, s_, yaw=yaw, L=FILL_L, rd=rd_of(R), pose=pose, face=face, **kw))
        tint(p, R, k); return out
    return fig(fn)

def flock_pl(R, n, region, pose="peck", seed=0, s_far=50.0, s_near=120.0, face="calm", k=1.0):
    def fn(p):
        a = LC.flock(p, n, region, L=FILL_L, rd=rd_of(R), seed=seed, golden=False, pose=pose, face=face, s_far=s_far, s_near=s_near)
        tint(p, R, k); return a
    return fig(fn)

NEWROW = ["brown", "red", "speckle", "black", "white", "brown", "gold", "red", "brown", "black", "speckle", "brown"]

# ---------------------------------------------------------------------------------------- 33 NEW_ARRIVE (a new bend, a new flock; one new hen admires him)
OLIVE = np.array([1.32, 1.38, 1.12], np.float32)   # morning plates: lift his skin to the olive brown-grey of 44-52
def s33(admire=False):
    R = plate("NEW_ARRIVE", "morning", cy=880)
    fl, _ = flock_pl(R, 14, (40, 930, 1040, 1230), pose="peck", seed=33, s_far=60, s_near=120)
    lz, _ = liz(R, 610, 620, 330, k=.25, pose="rock_sit", yaw=-25, face="public", garland="dead", belly=2)
    lz.rgb *= OLIVE   # the same target look as 34 and 44-52
    hn, _ = hens(R, [("speckle", 200, 1110, 250, 50, "stand", "awed", dict(look=(.6, -.9)))] if admire else
                    [("speckle", 200, 1160, 250, 60, "peck", "calm")])
    return scene(R, [fl, lz, hn], seed=33, core=[(610, 620, 420, "#fff0d0", .12)], shade=(1250, 1500, (.6, .64, .78), .5, .3))
S33 = Shot("s33", {"peck": lambda: s33(), "admire": lambda: s33(True)}, "peck", lambda f, st: "admire" if f >= 3150 else "peck")

# ---------------------------------------------------------------------------------------- 34 SCAN (the lifeguard scan; cold, not funny)
SCAN34 = [i / 4.0 for i in range(-4, 5)]   # the head_yaw channel (-1 left .. 1 right) latched in quarter drawings; the body never moves
def yaw34(v): return -25.0 + v * 85.0
def s34(v=0.0):
    hy = yaw34(v)
    R = plate("SCAN", "morning", cy=700)
    lz, _ = liz(R, 680, 660, 340, k=.25, pose="rock_sit", yaw=35, head_yaw=hy, face="scan" if v else "public", garland="dead", belly=2)
    lz.rgb *= OLIVE   # the olive-and-rings target look (as 44-52): a fuller front fill, never a black blob on the black rock
    hn, _ = hens(R, [("speckle", 190, 1170, 280, 150, "stand", "look_up", dict(look=(.4, -.9)))])
    return scene(R, [lz, hn], extra_back=rock_detail(R, 900, 34), seed=34, core=[(680, 660, 460, "#fff0d0", .16)], shade=(1250, 1500, (.6, .64, .78), .5, .3))
def pick34(f, st):
    v = float(((st.get("actors") or {}).get("lizard") or {}).get("head_yaw") or 0.0)
    return "h%+d" % int(round(max(-1, min(1, v)) * 4))
S34 = Shot("s34", {"h%+d" % int(v * 4): (lambda v=v: s34(v)) for v in SCAN34}, "h+0", pick34)

# ---------------------------------------------------------------------------------------- 44 STILL_LOW (he never moves; one slow blink)
def s44(shut=False):
    R = plate("STILL_LOW", "dusk", cy=820)
    lz, _ = liz(R, 600, 700, 380, pose="rock_bask", yaw=30, face="shut" if shut else "public", garland="fresh2", belly=1)
    fl, _ = flock_pl(R, 6, (40, 1020, 1040, 1240), pose="peck", seed=44, s_far=170, s_near=240)
    return scene(R, [lz, fl], seed=44, shade=(1250, 1500, (.55, .58, .76), .55, .3))
S44 = Shot("s44", {"open": lambda: s44(), "shut": lambda: s44(True)}, "open", lambda f, st: "shut" if 4198 <= f < 4201 else "open")

# ---------------------------------------------------------------------------------------- 45 ROOST_FOOT (they bed down round the rock; one tucks against his tail)
def s45(tuck=False, tongue=0):
    R = plate("STILL_LOW", "late_dusk", cy=780)
    lz, la = liz(R, 560, 660, 330, pose="rock_bask", yaw=25, face="public", garland="fresh2", belly=1, tongue=tongue)
    ring = [(NEWROW[i], x, y, 210, -60 if x > 540 else 60, "sit", "sleep" if i % 2 else "calm")
            for i, (x, y) in enumerate([(120, 1060), (330, 1100), (560, 1120), (790, 1100), (980, 1060)])]
    if tuck: ring.append(("red", 930, 880, 190, -70, "sit", "sleep"))
    hn, _ = hens(R, ring)
    return scene(R, [lz, hn], extra_back=ground_tufts(1150, 45), seed=45, core=[(560, 660, 420, "#ffe0c0", .1)], shade=(1250, 1500, (.5, .54, .74), .55, .3))
S45 = Shot("s45", {"ring": lambda: s45(), "tuck": lambda: s45(True), "ring_t1": lambda: s45(False, 1), "ring_t2": lambda: s45(False, 2),
                   "tuck_t1": lambda: s45(True, 1), "tuck_t2": lambda: s45(True, 2)}, "ring", lambda f, st: "tuck" if f >= 4322 else "ring")

# ---------------------------------------------------------------------------------------- 46 MOON_GUARD (PROTECTING: the guardian against the moon)
def s46(tongue=0):
    R = plate("MOON_GUARD", "night", cy=780)
    sky = (np.asarray(R.get("mat"), np.float32) == 0).astype(np.float32) if R.get("mat") is not None else None
    tp = R["pts"].get("new_top", (585, 897))
    lz, _ = liz(R, float(tp[0]) - 40, float(tp[1]) - 250, 250, pose="rock_sit", yaw=-20, pitch=-6, head_pitch=-12, face="public", garland="fresh2", belly=1, tongue=tongue)
    heap = [(NEWROW[i], 120 + i * 120, 1210 + (i % 2) * 70, 190, 60 if i % 2 else -60, "sit", "sleep") for i in range(8)]
    hn, _ = hens(R, heap, k=1.15)
    return scene(R, [lz, hn], extra_back=lambda q: C.moon_disc(q, float(tp[0]) - 20, float(tp[1]) - 300, 165, clip=sky),
                 glows=[(float(tp[0]) - 20, float(tp[1]) - 300, 520, "#c8d8f8", .35, 1.6)],
                 seed=46, shade=(1150, 1560, (.2, .22, .42), .95, .8))   # the pushed band (scale 1.14) and the frame's darkest darks
S46 = Shot("s46", {"guard": s46, "guard_t1": lambda: s46(1), "guard_t2": lambda: s46(2)}, "guard", lambda f, st: "guard")

# ---------------------------------------------------------------------------------------- 47 / 50 NR_CAM (A's frozen lens: the new rock's back)
def nr(tod, new_pile, eye="public"):
    R = plate("NR_CAM", tod, new_pile=new_pile, row=NEWROW, row_pose="asleep" if tod == "night" else "river")
    tp = R["pts"].get("new_top", (588, 792))
    kw = dict(face="public", garland="fresh2", belly=1)
    if eye == "half": kw.update(lid=.5)
    if eye == "slide": kw.update(lid=.45, look=(-.7, 0))
    lz, _ = liz(R, float(tp[0]) - 120, float(tp[1]) - 150, 190, pose="rock_sit", yaw=-120, head_yaw=-30, **kw)
    return scene(R, [lz], seed=47, shade=(1240, 1500, (.42, .46, .66), .7, .5))
FEATHER47 = (4487, 4507)
_F47 = {}
def feather47():
    if "s" not in _F47:
        q = Plane(); LC.feather(q, 540, 400, 90, ang=20, col="rusty_red", L=FILL_L, rd=(1, -.3))
        R = plate("NR_CAM", "night", new_pile=0, row=NEWROW, row_pose="asleep"); tint(q, R)
        _F47["s"] = LC.Keeper(CU.CACHE, "l1").kept("feather47", lambda: LC.sprite_of(q.straight(), q.a))
    return _F47["s"]
S47b = Shot("s47", {"p0": lambda: nr("night", 0), "p1": lambda: nr("night", 1)}, "p1", lambda f, st: "p1" if f >= FEATHER47[1] else "p0")
def shot47(c, f, st):
    st = dict(st, camera=dict(st.get("camera") or {}, scale=1.0, cx=540, cy=960))          # NR_CAM is locked (contract 8)
    S47b(c, f, st)
    if FEATHER47[0] <= f < FEATHER47[1]:
        t = (f - FEATHER47[0]) / float(FEATHER47[1] - FEATHER47[0]); R = plate("NR_CAM", "night", new_pile=1, row=NEWROW, row_pose="asleep")
        hx, hy = R["pts"].get("hollow", (420, 1150))[:2] if "hollow" in R["pts"] else (420, 1150)
        x = lerp(700, float(hx), t) + 40 * math.sin(t * 7); y = lerp(250, float(hy) - 30, ease(t) ** 1.2)
        with U.cam(c, st, (0, 0)):
            LC.put(c, feather47(), dx=x - 540, dy=y - 400, rot=25 * math.sin(t * 6))
S50 = Shot("s50", {"half": lambda: nr("bluehour", 2, "half"), "slide": lambda: nr("bluehour", 2, "slide")}, "half",
           lambda f, st: "slide" if f >= 4730 else "half")
def shot50(c, f, st):
    S50(c, f, dict(st, camera=dict(st.get("camera") or {}, scale=1.0, cx=540, cy=960)))

# ---------------------------------------------------------------------------------------- 48 GATE (the gate swings shut by itself)
def s48(t=0.0):
    R = plate("GATE", "night", cy=960)
    hn, _ = hens(R, [("speckle", 560, 760, 300, -20, "stand", "calm", dict(look=(0, .2)))], k=.6)
    gt, _ = fig(lambda p: (LC.gate(p, 250, 1330, 560, t, FILL_L, rd_of(R)), tint(p, R, .8)))
    def slats(q):
        def dr(c):
            r_ = np.random.default_rng(48)
            for x in range(-20, 1100, 26):
                c.drawLine(x, 0, x + r_.uniform(-4, 4), 1080, C.skp("#1a1c22" if (x // 26) % 2 else "#5a5c58", .5, stroke=4))
            for y in range(120, 1080, 210):
                c.drawLine(0, y, 1080, y + r_.uniform(-8, 8), C.skp("#6a6a5a", .55, stroke=9))
            for k in range(280):                                   # the yard under the stilts: scattered straw and a few stones
                x, y = r_.uniform(-40, 1120), 1080 + 860 * r_.uniform(0, 1) ** .7; sc = .6 + (y - 1080) / 600
                a_ = r_.uniform(-.5, .5); l_ = r_.uniform(30, 80) * sc
                c.drawLine(x, y, x + math.cos(a_) * l_, y + math.sin(a_) * l_ * .4, C.skp("#c8b07a" if k % 3 else "#6a5a3a", .8, stroke=5.5 * sc))
                if k % 9 == 0: c.drawOval(skia.Rect(x - 14 * sc, y - 7 * sc, x + 14 * sc, y + 7 * sc), C.skp("#8a8478", .9))
        m = (np.asarray(R["mat"]) != 0).astype(np.float32) if R.get("mat") is not None else None
        C.sk(q, dr)
    return scene(R, [hn, gt], extra_back=slats, seed=48, keep=hn.a, shade=(1250, 1500, (.42, .46, .66), .7, .5))
S48 = Shot("s48", {"ajar": lambda: s48(0.0), "swing": lambda: s48(.55), "shut": lambda: s48(1.0)}, "ajar",
           lambda f, st: "shut" if f >= 4565 else "swing" if f >= 4561 else "ajar", drift=(0, 0))
def shot48(c, f, st):
    S48(c, f, dict(st, camera=dict(st.get("camera") or {}, scale=1.0, cx=540, cy=960)))   # held still: the straw shimmered under the push

# ---------------------------------------------------------------------------------------- 49 REFLECT (her reflection breaks and is gone; she still drinks)
def s49(state="clear", blink=False):
    R = plate("REFLECT", "night", cy=820)
    wl = 905                                                         # the waterline under her beak
    hp, ha = hens(R, [("red", 520, wl - 140, 330, -90, "peck", "sleep" if blink else "calm")])
    refl = Plane()
    if state != "gone":
        m = np.flipud(hp.a)[None, ...][0]; rgb = np.flipud(hp.rgb)
        sh = int(2 * wl - H)
        m = np.roll(m, sh, axis=0); rgb = np.roll(rgb, sh, axis=0)
        if sh > 0: m[:sh] = 0
        if state == "broken":
            for y in range(0, H, 18):
                dx = int(18 * math.sin(y * .07)); m[y:y + 18] = np.roll(m[y:y + 18], dx, axis=1); rgb[y:y + 18] = np.roll(rgb[y:y + 18], dx, axis=1)
                if (y // 18) % 3 == 0: m[y:y + 6] = 0
        k = .55 if state == "clear" else .4
        refl.rgb = rgb * np.array([.55, .62, .85], np.float32) * k; refl.a = m * k
    def ex(q):
        C.ripples(q, (0, wl + 20, W, 1700), 60 if state == "clear" else 160, "#9ab0d8", seed=49 + len(state), clip=np.asarray(R["water_mask"], np.float32) if R.get("water_mask") is not None else None)
        if state != "clear":
            C.splash.__globals__  # noqa
            def rings(c):
                for i, rr in enumerate((60, 120, 190)):
                    c.drawOval(skia.Rect(460 - rr, wl + 30 - rr * .2, 460 + rr, wl + 30 + rr * .2), C.skp("#c8d8f0", .55 - i * .12, stroke=4))
            C.sk(q, rings)
    return scene(R, [refl, hp], extra_back=ex, seed=49, keep=hp.a, shade=(1250, 1500, (.42, .46, .66), .7, .5))
S49 = Shot("s49", {"clear": lambda: s49("clear"), "broken": lambda: s49("broken"), "gone": lambda: s49("gone"),
                   "gone_bl_newhen2": lambda: s49("gone", True), "broken_bl_newhen2": lambda: s49("broken", True)}, "clear",
           lambda f, st: "gone" if f >= 4634 else "broken" if f >= 4620 else "clear")

# ---------------------------------------------------------------------------------------- 51 REEDS_RUN (a fish jumps; she runs to the rock)
def s51(run=False):
    R = plate("REEDS_RUN", "bluehour", cy=900)
    def ex(q):
        C.splash(q, 760, 560, 120, seed=51)
        if not run: C.fish(q, 760, 470, 70, ang=-35, L=FILL_L, rd=rd_of(R))
    hn, _ = hens(R, [("speckle", 560 if run else 470, 820, 380, 85 if run else 40, "run" if run else "stand", "panic", dict(look=(.6, -.3)))])
    return scene(R, [hn], extra_back=ex, seed=51, shade=(1250, 1500, (.42, .46, .66), .7, .5))
S51 = Shot("s51", {"startle": lambda: s51(), "run": lambda: s51(True)}, "startle", lambda f, st: "run" if f >= 4813 else "startle")

# ---------------------------------------------------------------------------------------- 52 CHIN_TUCK (she tucks under his chin; he lifts it over her)
def s52(up=False, tongue=0):
    R = plate("CHIN_TUCK", "bluehour", cy=700)
    lz, _ = liz(R, 600, 640, 300, pose="chin_tuck", yaw=30, face="public", garland="fresh2", belly=1, tongue=tongue,
                **(dict(head_pitch=-22, lid=.45) if up else {}))
    hn, _ = hens(R, [("speckle", 470, 940, 270, 40, "sit", "relief")])
    return scene(R, [lz, hn], extra_back=rock_detail(R, 820, 52), seed=52, shade=(1250, 1500, (.42, .46, .66), .7, .5))
S52 = Shot("s52", {"tuck": lambda: s52(), "up": lambda: s52(True), "tuck_t1": lambda: s52(False, 1), "tuck_t2": lambda: s52(False, 2),
                   "up_t1": lambda: s52(True, 1), "up_t2": lambda: s52(True, 2)}, "tuck", lambda f, st: "up" if f >= 4872 else "tuck")

SHOTS = {33: S33, 34: S34, 35: S35, 36: S36, 37: S37, 38: S38, 39: shot39, 40: S40, 41: S41, 42: S42, 43: S43, 44: S44, 45: S45,
         46: S46, 47: shot47, 48: shot48, 49: S49, 50: shot50, 51: S51, 52: S52}

# shots not drawn yet keep the Director's card (never ships: a part for export stops on it)
import placeholder as _PH
for _k, _v in _PH.shots_for("C").items():
    SHOTS.setdefault(int(_k) if str(_k).isdigit() else _k, _v)
