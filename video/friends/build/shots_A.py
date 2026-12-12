"""shots_A.py - Artist A: friends shots 1-4 (the hook: the heroic line, the slip, the let-go ripple, the stop-dead), 24 (Soon never
came: cobwebs, the light swings, snow, ducklings), 25-26 (THE MAIN TURN: Theo revealed at the far end, then down the empty rope) and
45-52 (the lesson: the slack rope, Theo holds, the catch, the knot REVEAL and the LAST FRAME on frame 1's lens).

Every shot = a few kept pictures (one per drawing state): the RopeWorld render (friends_cast, ONE 3D layout, named camera, golden light)
+ figures and the rope painted from friends_cast, the depthlight light pass and ONE fixed grade per shot (measured on its reference
state, clamped), each layer finished over the bg and cut to its own alpha, so moves are placed per frame. Drawings come from
beats_full.json (latched swaps, U.latched); eased channels are read per frame; the camera is the beats' own (scenelib.camera).
grade.SHOT_FRIENDS[shot] is None (baked here). The red words (LET GO 3, SOON 24, WON'T 51) sit on the bank's cool shade / dark jeans."""
import os, sys, math, json, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import friends_cast as FC
from friends_cast import D, Plane, ellipse, spline, poly, mix, INK_W, W, H, LIN, HSPEC, PAL
from depthlight import form
import scenelib as SL
import shotutil as U

KP = FC.Keeper(os.path.join(HERE, "cache_A"), "A1", files=(os.path.abspath(__file__),))
RW = FC.RopeWorld()
def THEO(*a, **k):
    """FC.theo with his belt carabiner off (under a chest-up framing the belt is in the caption band; 51 draws the key itself)"""
    k.setdefault("carab", False); return FC.theo(*a, **k)
LF = (-.3, -.45, .84)            # the figures' key: a soft warm front fill (the low sun behind gives the rim)
_layer_v = "1"

# ====================================================================== beats helpers
def act(st, aid): return (st.get("actors") or {}).get(aid) or {}
def ch(st, aid, name, default=0.0):
    v = act(st, aid).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default
def light_ch(st, name, default=0.0):
    v = (st.get("light") or {}).get(name)
    try: return default if v is None else float(v)
    except (TypeError, ValueError): return default
def pop(st, aid):
    b = ch(st, aid, "blend", 1.0); return 1.0 + max(0.0, b - 1.0) * .6
def lerp(a, b, t): return a + (b - a) * t
def clamp01(x): return max(0.0, min(1.0, x))
def blink(st, aid): return bool(act(st, aid).get("blink"))
def swap(st, aid, name, frame, f): return U.latched(st, aid, [name], frame, f)
def rd_to(a, b):
    d = np.array(b, float) - np.array(a, float); n = np.linalg.norm(d)
    return (float(d[0] / n), float(d[1] / n)) if n > 1e-6 else (1.0, -.3)
def loopv(st, aid, name="dy"):
    return ch(st, aid, name, 0.0)

# ====================================================================== the RopeWorld plate, kept
def rw_plate(name, camfn, tod="golden", **kw):
    """the RopeWorld render for a camera fn, kept: img, occl, mat (bank / water mask), front plane; meta: pts, L, sun, horizon"""
    def mk():
        r = RW.render(camfn(), tod, **kw)
        bank = ((r["mat"] == 1) | (r["mat"] == 3)).astype(np.float32)
        fr, fa = r["front"]
        return np.concatenate([r["img"], r["occl"][..., None], bank[..., None], fr, fa[..., None]], axis=2)
    def mkm():
        r = RW.render(camfn(), tod, **kw)
        return dict(pts={k: list(map(float, v)) for k, v in r["pts"].items()}, L=json.loads(json.dumps(r["L"], default=lambda o: np.asarray(o).tolist() if hasattr(o, "shape") and o.size < 64 else None)),
                    sun=list(map(float, r["sun_xy"])), horizon=float(r["horizon"]))
    ex = (repr(sorted(kw.items())), tod, FC._deep_src(camfn), U.consts_key(globals()))
    a = U.arr_cache(KP, "rw_" + name, mk, *ex)
    m = KP.json("rw_%s_meta" % name, mkm, *ex)
    L = dict(m["L"]); L.pop("rays", None)
    return dict(img=a[..., :3], occl=a[..., 3], bank=a[..., 4], front=(a[..., 5:8], a[..., 8]), pts=m["pts"], L=L, sun=m["sun"], horizon=m["horizon"])

def rays_of(pl, k=.3):
    """the god-ray pass from the low sun through the sky (masked by the plate's occl)"""
    sx, sy = pl["sun"]
    if not (-300 < sx < W + 300 and -300 < sy < H + 300): return None
    return dict(src=(sx, sy), mask=np.clip(1 - pl["occl"], 0, 1), k=k, length=.55, tint=(1, .82, .55))

# ====================================================================== the Shot (one fixed grade, kept layers)
def toe_curve(img, toe):
    """part of the shot's ONE baked grade: a smooth toe on luminance below `knee` -> deep NEUTRAL darks; a floor keeps them off black"""
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .85
    out = out * (1 - n) + (out * .35 + y[..., None] * .65) * n
    return np.clip(out, 0, 1).astype(np.float32)

class Shot:
    """bg(): raw float rgb. layers: name -> fn(state) -> list of Planes. L: light-pass dict or fn. ref: {layer: state} the reference
    picture the ONE grade is measured on (clamped). keep: {layer: k} painted colours mixed back inside the layer's mask."""
    def __init__(self, n, bg, layers, L, ref, median=40.0, chroma=.92, keep=None, toe=(.42, 4.0, .03)):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.chroma = n, bg, layers, L, ref, median, chroma
        self.keep = keep or {}; self.toe = toe
        self._bg = None; self._prm = None; self._occl = None
        self.src = FC._deep_src(bg) + "".join(FC._deep_src(f) for f in layers.values()) + (FC._deep_src(L) if callable(L) else repr(L))[:4000]
        self.src += U.consts_key(globals())
    def raw_bg(self):
        if self._bg is None: self._bg = U.arr_cache(KP, "bg%s" % self.n, self.bgfn, hashlib.sha1(self.src.encode()).hexdigest())
        return self._bg
    def occl(self):
        if self._occl is None:
            def mk():
                a = np.zeros((H, W), np.float32)
                for nm, stt in self.ref.items():
                    for p in self.layers[nm](stt): a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                return cv2.GaussianBlur(a, (0, 0), 6)
            self._occl = U.arr_cache(KP, "occl%s" % self.n, mk, hashlib.sha1(self.src.encode()).hexdigest(), repr(self.ref))
        return self._occl
    def L_of(self): return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return FC.grade_clamp(FC.grade_params(FC.light_pass(img, self.L_of(), self.occl()), self.median))
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return U.neutral_darks(toe_curve(FC.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma), self.toe), .22, .9)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm(), repr(self.toe))
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            if getattr(self.layers[nm], "raw", False):
                # a lens-foreground silhouette: in FRONT of the light pass and the grade (true near-black, the frame's blacks)
                a = np.zeros((H, W), np.float32)
                for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
                img = D.compose([(p, {}) for p in pls], base=np.zeros((H, W, 3), np.float32))
                return FC.sprite_of(np.clip(img / np.clip(a, 1e-3, None)[..., None], 0, 1), a)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = FC.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            if nm in self.keep: fin = FC.keep_mix(fin, img, a, keep=self.keep[nm], prm=self.prm())
            fin = U.neutral_darks(toe_curve(fin, self.toe), .22, .9)     # dog_farmer: tinted floors fail; every dark goes to its own grey
            return FC.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt),
                       repr(self.keep.get(nm)), repr(self.toe), _layer_v)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    return FC.put(c, item, dx, dy, alpha, scale, about, rot)

def frame(c, st, S, items, after=None, bgs=None):
    """the finished bg under the beats' camera (bgs: [(Shot, alpha)] extra finished bgs over it: a light change), then items"""
    with SL.camera(c, st):
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)
        c.drawImage(img, 0, 0, LIN)
        for S2, a in bgs or ():
            if a > .002: c.drawImage(S2.bg()[0], 0, 0, LIN, skia.Paint(Alphaf=float(min(1, a))))
        for it in items:
            if it is None: continue
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            put(c, S.layer(nm, stt), **kw)
        if after: after(c)

def wash(c, col, k, mode=skia.BlendMode.kMultiply):
    if k <= .003: return
    pt = skia.Paint(AntiAlias=True, BlendMode=mode)
    cc = [1 - (1 - v) * k for v in col] if mode == skia.BlendMode.kMultiply else [v * k for v in col]
    pt.setColor4f(skia.Color4f(cc[0], cc[1], cc[2], 1))
    c.drawRect(skia.Rect.MakeLTRB(-60, -60, W + 60, H + 60), pt)

def clip_plane(p, m):
    """cut a plane by (1 - m): the bank in front of a figure standing on the bank top"""
    k = np.clip(1 - m, 0, 1); p.rgb *= k[..., None]; p.a *= k; return p

# ====================================================================== the line of seven on R_CAM (1, 4, 24, 45, 52)
def camR(): return RW.cam("R_CAM")
# grips on the rope, head radius per station (FRIENDS order then Theo): the rope rises from the lip up-left through the line to the willow
LINE_R = (96, 76, 62, 51, 43, 37, 33)
LINE_GRIP = ((610, 520), (470, 468), (362, 430), (280, 402), (214, 381), (160, 364), (104, 350))
LIP_R = (640, 588)                 # where the rope comes over the bank lip
MAXR = (330, 705, 150)             # Max's head on R_CAM (hanging): the hem at the band top, dark jeans through the band
MAX_HANDS = ((560, 585), (300, 560))
ROPE_TAIL = ((60, 352), (-40, 346))
MAX_ANKLE = 1560                   # hanging: the ankles; the trainers' toes about y 1700, the water a hand below them
DUCK_R = (840, 1188, 250)

def line_head(i):
    gx, gy = LINE_GRIP[i]; r = LINE_R[i]
    return gx + .55 * r, gy - 2.05 * r, r

def plR(tod="golden", **kw): return rw_plate("R_" + tod, camR, tod, **kw)

def R_L(tod="golden"):
    pl = plR(tod); L = dict(pl["L"]); L["rays"] = rays_of(pl, .28)
    L["haze"] = list(L.get("haze", [])) + [[1180, 1920, [.10, .2, .24], .25]]
    L["vig"] = .18; L["motes"] = dict(box=(0, 150, 1080, 900), n=40, seed=3, col="#fff0d0", k=.6)
    return L

def tug_arms(i, lean=0.0):
    gx, gy = LINE_GRIP[i]; r = LINE_R[i]
    return [dict(sh="near", hand=(gx + .25 * r, gy - .05 * r), hr=r * .3, bend=-.25, front=True),
            dict(sh="far", hand=(gx - .65 * r, gy + .2 * r), hr=r * .28, bend=.15, front=False)]

def line_hands(i):
    gx, gy = LINE_GRIP[i]; r = LINE_R[i]
    return [(gx + .25 * r, gy - .05 * r, r * .3)]

FRIEND_EXIT = {   # the let-go drawings on R_CAM (shot 4): hand OFF the rope, the excuse prop held UP over the lip, the body turned away
    "gym": dict(pose="cheer", yaw=70, spec=dict(eyes="closed", mouth="smile"), extra=dict(prop=False), hold=("shaker", 1.6)),
    "selfie": dict(pose="phone", yaw=-95, spec=dict(eyes="happy", mouth="smirk"), extra={}, hold=("ringlight_phone", 1.5)),
    "suit": dict(pose="phone_ear", yaw=-100, spec=dict(eyes="half", mouth="talk"), extra={}),
    "boba": dict(pose="phone", yaw=-35, spec=dict(eyes="happy", mouth="purse"), extra={}, hold=("boba", 3.2, .7)),
    "gamer": dict(pose="phone", yaw=-95, spec=dict(eyes="squint", mouth="grit", look=(0, .8)), extra=dict(prop=False), hold=("console", 3.0, .7)),
    "beats": dict(pose="cheer", yaw=0, spec=dict(eyes="closed", mouth="laugh"), extra=dict(phones_on=True)),
}

def draw_friend(p, i, kind, state, rd, peak=False, hat=False, slack=False):
    hx, hy, r = line_head(i)
    if state == "tug":
        lean = -.12 if peak else -.06
        a = FC.friend(kind, p, hx - (6 if peak else 0) * r / 50, hy + (3 if peak else 0), r, yaw=38, pitch=-8,
                      spec=HSPEC(eyes="squint", mouth="grit", brows="angry") if kind == "gym" else HSPEC(eyes="open", mouth="grit", brows="angry"),
                      L=LF, rd=rd, arms=tug_arms(i), lean=lean, bottom=14.0, hat=hat)
    elif state == "slack":
        a = FC.friend(kind, p, hx, hy - .4 * r, r, yaw=15, pitch=-8, spec=HSPEC(eyes="happy", mouth="smile"), L=LF, rd=rd, pose="hold", bottom=14.0)
    else:
        d = FRIEND_EXIT[kind]; kw = dict(d["extra"])
        if "hold" in d: kw["holds"] = (FC.prop_hold(d["hold"][0], 0, -r * (d["hold"][2] if len(d["hold"]) > 2 else .2), r * d["hold"][1] * .5), None)
        a = FC.friend(kind, p, hx, hy + d.get("dy", 0) * r, r, yaw=d["yaw"], pitch=-6, spec=HSPEC(**d["spec"]), L=LF, rd=rd, pose=d["pose"],
                      bottom=14.0, **kw)
    return a

def line_layer_R(stt):
    """the line on the bank top behind the lip (cut by the bank): stt = (tuple of friend states (tug|exit|gone|slack), peak, theo_state)"""
    states, peak, theo_st = stt
    pl = plR(); out = []
    for i in range(6, -1, -1):
        p = Plane()
        hx, hy, r = line_head(i)
        rd = rd_to((hx, hy), pl["sun"])
        if i == 6:
            if theo_st == "hidden":
                THEO(p, hx, hy, r, yaw=40, pitch=-8, spec=HSPEC(eyes="half", mouth="flat"), L=LF, rd=rd, arms=tug_arms(6), bottom=14.0)
                for k in range(7):     # the willow branch over his face
                    x0 = hx - r * 1.3 + k * r * .4
                    p.stroke([(x0, hy - r * 1.6), (x0 + r * .2, hy), (x0 + r * .1, hy + r * 1.4)], r * .14, r * .05, mix(PAL["willow"], "#d8d070", .3 + .05 * k), taper=(.05, .5))
                    p.stroke([(x0 - 2, hy - r * 1.6), (x0 + r * .2 - 2, hy), (x0 + r * .1 - 2, hy + r * 1.4)], r * .05, r * .02, PAL["willow_sh"], taper=(.05, .5))
            elif theo_st == "none":
                continue
        else:
            s = states[i]
            if s == "gone": continue
            draw_friend(p, i, FC.FRIENDS[i], s, rd, peak=peak)
        clip_plane(p, cv2.GaussianBlur(pl["bank"], (0, 0), 1.2))
        out.append(p)
    return out

def line_grips_R(stt):
    """the hands that still hold, drawn over the rope"""
    states, peak, theo_st = stt
    pl = plR(); p = Plane(); hands = []
    for i in range(7):
        if i < 6 and states[i] != "tug": continue
        if i == 6 and theo_st == "none": continue
        hands += line_hands(i)
    for x, y, hr in hands:
        D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), pl["sun"]), ink=max(4, hr * .16))
    return [p]

def rope_path_R(slip=0.0):
    pts = [(MAX_HANDS[1][0] - 70, MAX_HANDS[1][1] + 70), MAX_HANDS[1], MAX_HANDS[0], LIP_R] + [LINE_GRIP[i] for i in range(7)] + list(ROPE_TAIL)
    return pts

def tufts_R():
    """tuft fractions where each friend held (FRIENDS order): nearest path fraction to each grip, a little toward the lip"""
    pts = D.sample_spline(rope_path_R(), 400, closed=False)
    xy = np.array([(q[0], q[1]) for q in pts]); seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))]; seg /= seg[-1]
    out = []
    for i in range(6):
        gx, gy = LINE_GRIP[i]; j = int(np.argmin(np.linalg.norm(xy - (gx + 30, gy + 8), axis=1)))
        out.append(float(seg[j]))
    return tuple(out)

def rope_layer_R(stt):
    """stt = (frays, cobwebs, snow)"""
    frays, cw, snow = stt
    pl = plR(); p = Plane()
    FC.rope(p, rope_path_R(), 34, LF, rd_to(LIP_R, pl["sun"]), state=FC.rope_state(frays, cw, False, snow), w1=12, tufts=tufts_R(), tuft_px=62, seed=7,
            end="fray", spider=True)
    return [p]


def dangle_legs(q, hx, hy, r, yaw, rd, ankle_y, swing=0.0, shoes=None):
    """Max's legs HANGING (not standing): knees a little bent toward the lens side, one foot higher, the trainers toes-down
    (drawn side-on, then turned about the ankle), so they read as feet in the air above the water"""
    col = PAL["max_jeans"]; shade = FC._sh(col, .45); s_ = math.sin(math.radians(yaw)); hip = hy + r * 3.9; out = []
    for k, dx, kb, dl, ang in ((-1, -.42, .16, 0.0, -58), (1, .40, .24, -.22, -66)):
        x = hx + dx * r - s_ * r * .2 + swing * r * .1
        ay = ankle_y + dl * r
        knee = (x + kb * r, hip + (ay - hip) * .48); ank = (x + .04 * r + swing * r * .12, ay)
        form(q, D.taper_poly([(x, hip - r * .1), knee, ank], r * 1.0, r * .56, taper=(0, 0)), col, light=LF, shade=shade, core=.1, grad=.7,
             rim=FC.RIM, rim_dir=rd, rim_px=6, ink=12, ink_col=INK_W, R=r * .5)
        q.stroke([(knee[0] - r * .25, knee[1] - r * .1), (knee[0] + r * .15, knee[1] + r * .05)], 6, 1, mix(shade, "#1a1420", .3), alpha=.6, taper=(.1, .7))
        sp = Plane(); FC.shoe(sp, ank[0] + r * .25, ank[1] + r * .42, r * .95, toe=1, kind="trainer", L=LF, rd=rd, ink=12, rim=FC.RIM)
        M = cv2.getRotationMatrix2D((float(ank[0]), float(ank[1])), ang, 1.0)
        sa = cv2.warpAffine(sp.a, M, (W, H)); sr = cv2.warpAffine(sp.rgb, M, (W, H))
        tg = shoes if shoes is not None else q
        tg.rgb = sr + tg.rgb * (1 - sa[..., None]); tg.a = sa + tg.a * (1 - sa)
        ys, xs = np.nonzero(sa > .5); out.append((float(xs.mean()), float(ys.max()), float(xs.max() - xs.min())))
    return out          # per trainer: centre x, lowest y, width (for the reflection and the gap)

def reflect_R(feet, water_gap=52):
    """the trainers' soft reflection on the water under them, a hand's width below their toes (the gap says: in the air)"""
    p = Plane()
    for (x, yb, w) in feet:
        yw = yb + water_gap
        p.flat(ellipse(x, yw + 30, w * .38, 34), "#eef2ee", alpha=.5, blur=4)
        p.flat(ellipse(x, yw + 10, w * .55, 7), "#13202a", alpha=.35, blur=3)
        for k in range(2): p.ink(ellipse(x, yw + 6 + 10 * k, w * (.6 + .25 * k), 5 + 3 * k), 2.5, "#d8eef0", alpha=.45 - .15 * k)
    return p

def max_hang_R(stt):
    """Max hanging on the bank face below the lip, chest-up big lower left: stt = (drawing, blinkd)"""
    dr, bl = stt
    hx, hy, r = MAXR; pl = plR(); p = Plane()
    rd = rd_to((hx, hy), pl["sun"])
    spec = {"brace": HSPEC(mouth="smile", eyes="open", look=(.3, -.7)), "grin": HSPEC(mouth="laugh", eyes="happy", look=(.3, -.7)),
            "oh": HSPEC(mouth="o", eyes="wide", brows="up", look=(.4, -.9)), "calm": HSPEC(mouth="smile", eyes="half", lid=.25, look=(.3, -.7))}[dr]
    if bl: spec = dict(spec, eyes="closed")
    arms = [dict(sh="near", hand=MAX_HANDS[0], hr=r * .3, bend=-.2), dict(sh="far", hand=MAX_HANDS[1], hr=r * .28, bend=-.2, front=False)]
    q = Plane(); sh = Plane(); feet = dangle_legs(q, hx, hy, r, 28, rd, MAX_ANKLE, shoes=sh)   # hanging: legs in the air, trainers toes-down
    FC.max_hero(p, hx, hy, r, yaw=28, pitch=-14, spec=spec, L=LF, rd=rd, look="warm", arms=arms, bottom=4.0)
    for pl_ in (q, p):
        bank_shade(pl_, 640, 1150, .75)
        bank_shade(pl_, 1180, 1320, .45, col=(.34, .44, .62))   # the hem goes cool before the band (red_field r - b)
    yy = np.arange(H, dtype=np.float32)[:, None]               # the jeans deep in the bank's shadow (the frame's true blacks) ...
    t = np.clip((yy - 1300) / 200.0, 0, 1) * np.clip((min(f[1] for f in feet) - 150 - yy) / 60.0, 0, 1) * .62
    q.rgb *= 1 - t[..., None] * (1 - np.array((.3, .3, .31), np.float32))   # ... the trainers stay white
    sh.rgb *= np.array((.86, .88, .92), np.float32)            # the trainers in the bank's shade, still the whitest thing down there
    return [reflect_R(feet), q, sh, p]

def bank_shade(p, y0, y1, k, col=(.42, .6, .74)):
    """the bank's cool shadow over a figure below the lip (the low sun is behind the bank): a multiply ramp from y0 (0) to y1 (k)"""
    yy = np.arange(H, dtype=np.float32)[:, None]
    t = np.clip((yy - y0) / max(1, y1 - y0), 0, 1) * k
    m = 1 - t[..., None] * (1 - np.array(col, np.float32))
    p.rgb *= m

def duck_R(stt):
    look = stt; pl = plR(); p = Plane(); x, y, s = DUCK_R
    FC.duck(p, x, y, s, LF, rd_to((x, y), pl["sun"]), look=look, facing=-1)
    return [p]

def fg_R(stt):
    """near reeds at the frame edges (lens foreground) and the front plane of the layout"""
    p = Plane(); r_ = np.random.default_rng(5)
    for k in range(9):
        x0 = 1040 + r_.uniform(-30, 60); top = r_.uniform(700, 1050)
        pts = [(x0, 1960), (x0 - r_.uniform(10, 60), (top + 1960) / 2), (x0 - r_.uniform(20, 120), top)]
        p.stroke(pts, r_.uniform(16, 26), 3, mix(PAL["reeds"], "#1a2010", .55), taper=(0, .7))
        p.stroke([(x + 3, y) for x, y in pts], r_.uniform(10, 16), 2, mix(PAL["reeds"], "#d8c060", r_.uniform(0, .3)), taper=(0, .7))
    return [p]


# ---------------------------------------------------------------- the frame's true blacks: lens-foreground silhouettes against the low sun
SIL_COL = (.026, .024, .022)
def sil_reeds(sides=("l", "r"), top=(1080, 1380), seed=7, n=34):
    """backlit reeds and grass right at the lens, near black, a thin gold rim on the sun side: the frame's 2 % of true black
    (blacks gate: luma p0.5 <= 13, each channel's darkest 2 % < 20) and a frame edge for the eye"""
    def fn(stt):
        p = Plane(); r_ = np.random.default_rng(seed)
        for sd in sides:
            for k in range(n):
                u = r_.random() ** 1.4; x0 = (u * 250 - 20) if sd == "l" else (W + 20 - u * 250)
                tp = r_.uniform(*top) + u * 260; lean = r_.uniform(-50, 90) * (1 if sd == "l" else -1)
                pts = [(x0, H + 40), (x0 + lean * .4, (tp + H) / 2), (x0 + lean, tp)]
                w = r_.uniform(26, 50) * (1.15 - .5 * u)
                g = r_.uniform(.018, .075); p.stroke(pts, w, w * .3, (g, g * .93, g * .86), taper=(0, .5))
                p.stroke([(x + w * .22, y) for x, y in pts], w * .18, 0, "#b08a50", alpha=.45, taper=(.3, .9))
                if r_.random() < .18:
                    cx, cy = pts[-1]; p.flat(ellipse(cx, cy + 40, w * .45, 60), (g * .8, g * .75, g * .7))
            # a ground clump that fills the corner
            cx = 60 if sd == "l" else W - 60
            for k in range(16):      # a ground tuft filling the corner: short wide blades, each its own near-black
                bx = cx + r_.uniform(-200, 200); tp = H - r_.uniform(280, 560) + abs(bx - cx) * .5; ln = r_.uniform(-90, 90)
                g = r_.uniform(.015, .07)
                p.stroke([(bx, H + 40), (bx + ln * .3, (tp + H) / 2), (bx + ln, tp)], r_.uniform(60, 110), 6, (g, g * .93, g * .86), taper=(0, .6))
        return [p]
    fn.raw = True
    return fn

def sil_willow(x0=600, x1=W + 40, seed=9, n=38):
    """the willow's hanging strands right over the lens, near black against the sky: for the high lenses with no ground at the lens"""
    def fn(stt):
        p = Plane(); r_ = np.random.default_rng(seed)
        for k in range(n):
            x = r_.uniform(x0, x1); y1 = r_.uniform(380, 900) * (1 - .35 * (x1 - x) / (x1 - x0)); sw = r_.uniform(-40, 40)
            pts = [(x, -30), (x + sw * .5, y1 * .5), (x + sw, y1)]
            g = r_.uniform(.02, .08); gc = (g * .85, g, g * .8); p.stroke(pts, r_.uniform(7, 12), 2, gc, taper=(0, .6))
            for t in np.linspace(.1, .97, 11):
                bx = x + sw * t; by = -30 + (y1 + 30) * t; a = r_.uniform(-.6, .6)
                q = g * r_.uniform(.7, 1.3); p.flat(spline([(bx, by), (bx + 22 * math.sin(a) + 9, by + 30), (bx + 4 * math.sin(a), by + 70), (bx - 9, by + 30)], t=.8), (q * .85, q, q * .8))
        return [p]
    fn.raw = True
    return fn

def shade_low(y0=1040, y1=1300, k=.62, col=(.05, .08, .11)):
    """the willow's cool shadow over the sunny grass behind a red word (red_field: luma < 90, r - b <= 10)"""
    def fn(stt):
        p = Plane(); yy = np.arange(H, dtype=np.float32)[:, None]
        a = np.clip((yy - y0) / max(1, y1 - y0), 0, 1) * k * np.ones((1, W), np.float32)
        p.a[:] = a; p.rgb[:] = a[..., None] * np.array(col, np.float32); return [p]
    return fn


# shot 4 is the friends' beat: the same R_CAM plate, the line drawn BIGGER and receding (near faces 110+ px), Max lower and smaller
GEOM = {
    "std": dict(LINE_R=LINE_R, LINE_GRIP=LINE_GRIP, LIP_R=LIP_R, MAXR=MAXR, MAX_HANDS=MAX_HANDS, MAX_ANKLE=MAX_ANKLE, ROPE_TAIL=((60, 352), (-40, 346))),
    "big": dict(LINE_R=(112, 94, 80, 68, 58, 50, 44),
                LINE_GRIP=((740, 556), (578, 506), (431, 432), (313, 374), (218, 332), (140, 300), (76, 277)),
                LIP_R=(690, 578), MAXR=(300, 830, 118), MAX_HANDS=((484, 736), (276, 716)), MAX_ANKLE=1590, ROPE_TAIL=((30, 270), (-60, 262))),
}
from contextlib import contextmanager
@contextmanager
def use_geom(name):
    old = {k: globals()[k] for k in GEOM["std"] if k in globals()}
    globals().update(GEOM[name])
    try: yield
    finally: globals().update(old)

def geom_layer(fn, n):
    """a layer fn whose state may carry a geometry name as element n ("std" when absent)"""
    def w(stt):
        g = stt[n] if len(stt) > n else "std"
        with use_geom(g): return fn(tuple(stt[:n]))
    w.__name__ = fn.__name__; w.__doc__ = fn.__doc__
    return w

line_layer_R = geom_layer(line_layer_R, 3); line_grips_R = geom_layer(line_grips_R, 3)
rope_layer_R = geom_layer(rope_layer_R, 3); max_hang_R = geom_layer(max_hang_R, 2)

def s1_bg(): return plR()["img"]
S1 = Shot(1, s1_bg, dict(line=line_layer_R, grips=line_grips_R, rope=rope_layer_R, max=max_hang_R, duck=duck_R, fg=fg_R), lambda: R_L(),
          dict(line=(("tug",) * 6, False, "hidden"), rope=(0, 0, 0.0), max=("brace", False), duck="down"), median=58, keep=dict(max=.5, line=.4))

def shot1(c, f, st):
    peak = swap(st, "line", "tug_peak", 81, f)
    grin = swap(st, "max", "hang_grin_34FR_low", 84, f)
    lstt = (("tug",) * 6, peak, "hidden")
    sc = pop(st, "line")
    items = [("line", lstt, dict(dy=loopv(st, "line"), scale=sc, about=(400, 600))), ("rope", (0, 0, 0.0)),
             ("grips", lstt, dict(dy=loopv(st, "line"), scale=sc, about=(400, 600))),
             ("duck", "down", dict(dy=ch(st, "duck", "dabble") * 3)),
             ("max", ("grin" if grin else "brace", blink(st, "max")), dict(dy=loopv(st, "max"))), ("fg", 0)]
    frame(c, st, S1, items)

# ---------------------------------------------------------------- SHOT 4: R_CAM, the ripple of exits, then the rope stops dead
EXIT4 = (("selfie", 328), ("suit", 340), ("boba", 354), ("gamer", 370), ("beats", 386))
NAMES4 = dict(selfie="selfie_turn", suit="call_walk", boba="crouch_cup", gamer="console", beats="dance")
S4 = Shot(4, s1_bg, dict(line=line_layer_R, grips=line_grips_R, rope=rope_layer_R, max=max_hang_R, duck=duck_R, fg=fg_R), lambda: R_L(),
          dict(line=(("gone", "tug", "tug", "tug", "tug", "tug"), False, "hidden", "big"), rope=(1, 0, 0.0, "big"), max=("brace", False, "big"), duck="up"),
          median=58, keep=dict(max=.5, line=.4))

def shot4(c, f, st):
    states = ["gone"] + ["tug"] * 5; fr = 1          # GYM already walked off with his shaker (3): the near place is the selfie's
    for kind, fr_ in EXIT4:
        if swap(st, kind, NAMES4[kind], fr_, f): states[FC.FRIENDS.index(kind)] = "exit"; fr += 1
    oh = swap(st, "max", "drop_oh", 402, f)
    lstt = (tuple(states), False, "hidden", "big")
    items = [("line", lstt), ("rope", (fr, 0, 0.0, "big"), dict(dx=ch(st, "rope", "dx"))), ("grips", lstt),
             ("duck", "up"), ("max", ("oh" if oh else "brace", blink(st, "max"), "big"), dict(dy=loopv(st, "max"))), ("fg", 0)]
    frame(c, st, S4, items)

SHOTS = {"1": shot1, "4": shot4}
# ---------------------------------------------------------------- SHOT 24: R_CAM time-lapse: cobwebs, the light swings once, snow, ducklings
def ducklings_R(stt):
    look = stt; pl = plR(); p = Plane()
    for k, (x, y, s) in enumerate(((760, 1300, 92), (850, 1322, 84), (930, 1296, 88))):
        FC.duckling(p, x, y, s, LF, rd_to((x, y), pl["sun"]), look=look, facing=-1)
    return [p]

def snowcap_R(stt):
    """snow on the bank lip, the grass and the reed heads (24: it begins to settle); the falling flakes are drawn per frame"""
    pl = plR(); p = Plane(); r_ = np.random.default_rng(24)
    bank = pl["bank"]; top = np.argmax(bank > .5, axis=0)
    for x in range(-10, W + 10, 14):
        y = top[min(W - 1, max(0, x))]
        if y <= 0: continue
        p.flat(ellipse(x + r_.uniform(-4, 4), y + r_.uniform(-2, 4), r_.uniform(10, 18), r_.uniform(3, 6)), PAL["snow"], alpha=.9)
    for k in range(40):
        x, y = r_.uniform(0, W), r_.uniform(1060, 1900)
        p.flat(ellipse(x, y, r_.uniform(6, 16), r_.uniform(1.5, 3)), "#c8d4e0", alpha=.5)
    return [p]

def flakes(c, f, k, seed=7, n=90):
    """falling snow, screen space: deterministic per frame"""
    if k <= .01: return
    r_ = np.random.default_rng(seed); pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.93, .95, 1, min(1, .9 * k / .4)))
    for i in range(n):
        x0, y0, sp, ph, sz = r_.uniform(0, W), r_.uniform(0, H), r_.uniform(2.0, 4.5), r_.uniform(0, 6.3), r_.uniform(2.5, 6)
        y = (y0 + f * sp) % (H + 40) - 20; x = x0 + 18 * math.sin(f * .04 + ph)
        c.drawCircle(x, y, sz, pt)

S24 = Shot(24, s1_bg, dict(line=line_layer_R, rope=rope_layer_R, max=max_hang_R, duck=duck_R, ducklings=ducklings_R, snowcap=snowcap_R, fg=fg_R),
           lambda: R_L(), dict(line=(("gone",) * 6, False, "hidden"), rope=(6, 3, 0.0), max=("calm", False), duck="up"), median=56, keep=dict(max=.5))
CW24 = (("cobweb1", 2160, 1), ("cobweb2", 2166, 2), ("cobwebs", 2172, 3))

S24.layers["shade"] = shade_low(1150, 1300, .5, (.03, .06, .09))

WEBS24 = ((610, 515, 130), (430, 515, 115), (770, 548, 120))     # on the near hand and the rope, between the hands, on the rope past the lip
def webs_R(stt):
    """24's cobwebs, BIG and bright (critic: invisible at phone size): stage k shows k webs, thick white silk with a dark edge, spokes +
    sagging rings + anchor threads to the rope and the hands; a spider on the last stage. In front of the grade (raw)."""
    k = stt; p = Plane(); r_ = np.random.default_rng(24)
    for j, (cx, cy, R) in enumerate(WEBS24[:k]):
        n = 9; ang = [2 * math.pi * i / n + r_.uniform(-.15, .15) + j for i in range(n)]
        rad = [R * r_.uniform(.8, 1.1) for i in range(n)]
        tips = [(cx + math.cos(a) * rr, cy + math.sin(a) * rr * .8) for a, rr in zip(ang, rad)]
        lines = [[(cx, cy), t] for t in tips]
        for ring in (.28, .48, .68, .88):
            pts = [(cx + (t[0] - cx) * ring, cy + (t[1] - cy) * ring) for t in tips]
            for i in range(n):
                a_, b_ = pts[i], pts[(i + 1) % n]; m = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
                m = (m[0] + (cx - m[0]) * .12, m[1] + (cy - m[1]) * .12)          # the silk sags toward the hub
                lines.append([a_, m, b_])
        for ln in lines: p.stroke(ln, 9, 9, "#1c1a1e", alpha=.55, taper=(0, 0))
        for ln in lines: p.stroke(ln, 4.5, 4.5, "#f6f6f2", taper=(0, 0))
        p.flat(ellipse(cx, cy, 9, 8), "#f6f6f2")
    if k >= 3:
        cx, cy, R = WEBS24[0]; sx, sy = cx + R * .35, cy - R * .2
        for a in (-.9, -.5, -.1, .3):
            for sd in (-1, 1): p.stroke([(sx, sy), (sx + sd * 22, sy + 18 * a - 8), (sx + sd * 34, sy + 18 * a + 10)], 4, 3, "#111014", taper=(0, 0))
        p.flat(ellipse(sx, sy, 15, 12), "#111014"); p.flat(ellipse(sx, sy - 16, 9, 8), "#111014")
    return [p]
webs_R.raw = True

S24.layers["webs"] = webs_R
def shot24(c, f, st):
    cw = 0
    for nm, fr_, k in CW24:
        if swap(st, "rope", nm, fr_, f): cw = k
    lapse = light_ch(st, "lapse", 0.0); snow = light_ch(st, "snow", 0.0)
    snow_q = .4 if f >= 2202 else (.2 if f >= 2192 else 0.0)        # the snow on the rope settles in two latched steps
    lstt = (("gone",) * 6, False, "hidden")
    items = [("line", lstt), ("snowcap", 0, dict(alpha=clamp01(snow / .4))), ("rope", (6, cw, snow_q)), ("duck", "up"),
             ("max", ("calm", blink(st, "max")), dict(dy=loopv(st, "max"))), ("webs", cw) if cw else None, ("fg", 0)]
    if swap(st, "ducklings", "look_up", 2196, f) or f >= 2176:
        t = clamp01((f - 2176) / 20.0); t = 1 - (1 - t) ** 3
        items.insert(3, ("ducklings", "up" if swap(st, "ducklings", "look_up", 2196, f) else "down", dict(dx=(1 - t) * 420, dy=loopv(st, "ducklings"))))
    def after(c_):
        k = math.sin(math.pi * clamp01(lapse))          # day - dusk - day: never under 45 % of golden (linear light)
        wash(c_, (.5, .56, .82), .42 * k)
        flakes(c_, f, snow)
    frame(c, st, S24, [("shade", 0)] + items, after=after)

# ---------------------------------------------------------------- the near bank (45, 52): Max standing DRY on the bank top in the same screen spot
def prom_R(stt):
    """a near grassy spit of the bank in front of the lens (its lip at y ~1060): Max (and Theo) stand on it, dry; mud face, roots, the
    waterline below; the cool shade under its lip"""
    pl = plR(); p = Plane(); r_ = np.random.default_rng(45)
    top = [(-60, 1040), (120, 1052), (300, 1046), (480, 1060), (640, 1072), (780, 1096), (900, 1140), (960, 1200), (900, 1236), (-60, 1236)]
    face = poly([(-60, 1050), (960, 1050), (980, 1260), (-60, 1270)])
    shp = spline(top, t=.6)
    form(p, shp, PAL["bank_mud"], light=(0, -.3, .9), shade="#2a1e16", core=.0, grad=.6, ink=6, ink_col=INK_W, R=60)
    for k in range(60):        # strata and roots
        x = r_.uniform(-40, 920); y = r_.uniform(1080, 1220)
        p.stroke([(x, y), (x + r_.uniform(30, 90), y + r_.uniform(-6, 6))], 3, 2, "#3a2a1e", alpha=.5, taper=(.2, .2))
        if k % 3 == 0:
            p.stroke([(x, 1060), (x + r_.uniform(-12, 12), 1060 + r_.uniform(30, 90))], 4, 1.5, "#2a1c14", alpha=.7, taper=(0, .8))
    grass = spline([(-60, 1060), (-60, 1000), (200, 1004), (480, 1018), (700, 1040), (860, 1080), (930, 1130), (960, 1200), (900, 1150), (640, 1086), (300, 1074)], t=.5)
    form(p, grass, PAL["grass_gold"], light=(0, -.8, .5), shade=PAL["grass_sh"], core=.1, grad=.7, rim=PAL["sky_gold"], rim_dir=(0, -1), rim_px=6, ink=5, ink_col=INK_W, R=30)
    for k in range(220):       # blades along the lip, back-lit tips
        x = r_.uniform(-40, 930); y0 = 1012 + (x / 930) ** 2 * 120 + r_.uniform(-6, 10)
        h_ = r_.uniform(26, 70); lean = r_.uniform(-14, 14)
        col = mix(PAL["grass_sh"], PAL["grass_gold"], r_.uniform(.2, .9))
        p.stroke([(x, y0), (x + lean * .5, y0 - h_ * .5), (x + lean, y0 - h_)], 7, 1.5, mix(col, "#1a2010", .5), taper=(0, .8))
        p.stroke([(x, y0), (x + lean * .5, y0 - h_ * .5), (x + lean, y0 - h_)], 4.5, 1, col, taper=(0, .8))
    p.ink(ellipse(500, 1262, 520, 14), 3, "#d8eef0", alpha=.35)
    return [p]

def prom_cut():
    """everything below the near spit's grass lip (and the water below its foot): a figure standing on the spit is cut there"""
    def mk():
        a = prom_R(0)[0].a > .5
        cut = np.maximum.accumulate(a, axis=0).astype(np.float32)
        cut[1236:] = 1.0
        return cv2.GaussianBlur(cut, (0, 0), 1.5)
    return U.arr_cache(KP, "prom_cut", mk, FC._deep_src(prom_R))

def max_stand_R(stt):
    """Max standing dry on the near bank, chest-up in the frame-1 spot: stt = (drawing, lift)"""
    dr, lift, bl = stt
    hx, hy, r = MAXR; pl = plR(); p = Plane(); rd = rd_to((hx, hy), pl["sun"])
    if dr == "stand":
        spec = HSPEC(mouth="smile", eyes="happy")
        FC.max_hero(p, hx, hy - 40, r, yaw=22, pitch=-6, spec=spec, L=LF, rd=rd, look="warm", pose="hips", bottom=U.chest_up(hy, r))
    else:     # offer the rope's end to the lens
        spec = HSPEC(mouth="smile", eyes="open", look=(.2, .2))
        if bl: spec = dict(spec, eyes="closed")
        hand = (640 - 30 * (1 - lift), 940 + 50 * (1 - lift))
        FC.max_hero(p, 400, 640, 160, yaw=18, pitch=-4, spec=spec, L=LF, rd=rd, look="warm", bottom=U.chest_up(640, 160),
                    arms=[dict(sh="near", hand=hand, hr=52, bend=-.25, front=True), dict(sh="far", hand=(250, 950), hr=48, bend=.1, front=False)])
    clip_plane(p, prom_cut())          # he stands ON the spit: nothing of him below its lip (45/52 read as standing in the water)
    return [p]

def rope_end_R(stt):
    """the rope's end in Max's hand, held out to the lens (52): the frayed end toward the lens, the rope running back to Theo's knot"""
    lift = stt; pl = plR(); p = Plane()
    hand = (640 - 30 * (1 - lift), 980 + 60 * (1 - lift))
    FC.rope(p, [(900, 1150), (840, 1080), (760, 1030), (hand[0] + 20, hand[1] + 10), (hand[0] - 60, hand[1] + 40)], 40, LF, rd_to(hand, pl["sun"]),
            state=FC.rope_state(0), w1=46, end="fray", seed=52)
    D.ball_hand(p, hand[0], hand[1], 52, light=LF, rim=FC.RIM, rim_dir=rd_to(hand, pl["sun"]), ink=8)
    return [p]

def theo_stand_R(stt):
    rest = stt; pl = plR(); p = Plane(); hx, hy, r = 790, 560, 132
    rd = rd_to((hx, hy), pl["sun"])
    THEO(p, hx, hy, r, yaw=-24, pitch=-4, spec=HSPEC(mouth="smile", eyes="open", brows="calm"), L=LF, rd=rd, knot=True,
            bottom=U.chest_up(hy, r), arms=[dict(sh="far", hand=(600 + 20 * rest, 900 - 40 * rest), hr=40, bend=.2, front=False),
                                            dict(sh="near", hand=(905, 1010), hr=40, bend=.15)])
    clip_plane(p, prom_cut())
    return [p]

def line_slack_R(stt):
    """the six standing, smiling for a photo, holding the slack rope (45): cut by the bank like the line of 1"""
    lift = stt; pl = plR(); out = []
    for i in range(5, -1, -1):
        p = Plane(); hx, hy, r = line_head(i); rd = rd_to((hx, hy), pl["sun"])
        FC.friend(FC.FRIENDS[i], p, hx + r * .3, hy - r * .5, r, yaw=12, pitch=-6, spec=HSPEC(eyes="happy", mouth="laugh" if i % 2 else "smile"),
                  L=LF, rd=rd, pose="hold", bottom=14.0)
        clip_plane(p, cv2.GaussianBlur(pl["bank"], (0, 0), 1.2)); out.append(p)
    return out

def rope_slack_R(stt):
    """the slack rope: from the six's hands it sags in loose loops down over the bank lip and lies across the near bank"""
    lift = stt; pl = plR(); p = Plane()
    pts = []
    for i in range(5, -1, -1):
        hx, hy, r = line_head(i); gx, gy = hx + r * .3, hy - r * .5 + 3.0 * r - lift * 8
        pts.append((gx, gy))
        if i > 0:
            nx, ny, nr = line_head(i - 1); pts.append(((gx + nx + nr * .3) / 2, (gy + ny - nr * .5 + 3.0 * nr) / 2 + r * .7))
    pts += [(690, 600), (720, 700), (650, 820), (560, 960), (500, 1060)]
    FC.rope(p, pts, 14, LF, rd_to((600, 600), pl["sun"]), state=FC.rope_state(6, 0, True), w1=30, tufts=(), seed=45)
    return [p]

S45 = Shot(45, s1_bg, dict(line=line_slack_R, rope=rope_slack_R, prom=prom_R, max=max_stand_R, duck=duck_R, fg=fg_R), lambda: R_L(),
           dict(line=0.0, rope=0.0, prom=0, max=("stand", 0.0, False)), median=56, keep=dict(max=.5, line=.4))

S45.layers["sil"] = sil_reeds(("l", "r"), top=(960, 1250), seed=45, n=30)
def shot45(c, f, st):
    lift = clamp01(ch(st, "six", "lift", 0.0))
    lq = round(lift * 4) / 4.0
    items = [("line", lq, dict(dy=loopv(st, "six"))), ("rope", lq), ("duck", "down"),
             ("max", ("stand", 0.0, blink(st, "max")), dict(dy=loopv(st, "max"))), ("prom", 0), ("fg", 0)]
    frame(c, st, S45, items + [("sil", 0)])

S52 = Shot(52, s1_bg, dict(line=line_layer_R, prom=prom_R, max=max_stand_R, rope=rope_end_R, theo=theo_stand_R, duck=duck_R, fg=fg_R),
           lambda: R_L(), dict(prom=0, max=("offer", 1.0, False), rope=1.0, theo=0.0), median=56, keep=dict(max=.5, theo=.5))

S52.layers["sil"] = sil_reeds(("l", "r"), top=(1150, 1380), seed=52)
def shot52(c, f, st):
    lift = clamp01(ch(st, "max", "arm.lift", 0.0)); lq = round(lift * 6) / 6.0
    rest = clamp01(ch(st, "theo", "hand.rest", 0.0)); rq = round(rest * 4) / 4.0
    items = [("duck", "down"), ("theo", rq, dict(dy=loopv(st, "theo"))),
             ("max", ("offer", lq, blink(st, "max")), dict(dy=loopv(st, "max"))), ("prom", 0), ("rope", lq, dict(dy=loopv(st, "max"))), ("fg", 0)]
    frame(c, st, S52, items + [("sil", 0)])

SHOTS.update({"24": shot24, "45": shot45, "52": shot52})


# ---------------------------------------------------------------- SHOT 2: TOE CAM: the trainers braced on the bank face skid off and dangle
def camT(): return RW.cam("TOE_CAM")
SUN_HIGH = (-.25, .5, .83)        # the low lenses (toe cam, low water): the sun lifted above the bank top, still behind it
def plT(): return rw_plate("T", camT, "golden", sun=SUN_HIGH)
def T_L():
    pl = plT(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .25); L["vig"] = .2
    L["haze"] = list(L.get("haze", [])) + [[1150, 1920, [.1, .2, .24], .22]]; return L

def feet_T(stt):
    """Max's dark jeans and white trainers from above the frame: braced flat on the mud face, or dangling toes down 20 cm over the water"""
    dr = stt; pl = plT(); p = Plane(); r = 210; rd = rd_to((540, 640), pl["sun"])
    if dr == "braced":
        FC.legs(p, 540, -820, r, 0, LF, rd, pose="stand", ground=700, feet="trainer", spread=.3)
    else:
        FC.legs(p, 520, -900, r, 0, LF, rd, pose="stand", ground=950, feet="trainer", spread=.14)   # slid off the lip: hanging in front of the mud face
    bank_shade(p, 0, 900, .45)
    return [p]

def wet_T(stt):
    """the deep darks of the toe cam: the shadow under the grass overhang and the wet black mud at the waterline (blacks gate: 2 % under 20)"""
    p = Plane(); bank = RW.render(camT(), "golden", sun=SUN_HIGH)["mat"] == 3      # the mud face only (the plate's bank mask holds the water too)
    yy = np.arange(H, dtype=np.float32)[:, None]
    has = bank.any(axis=0); top = np.where(has, bank.argmax(axis=0), H); bot = np.where(has, H - 1 - bank[::-1].argmax(axis=0), 0)
    a = np.clip((110 - (yy - top[None, :])) / 60.0, 0, 1) * (yy >= top[None, :]) + np.clip((170 - (bot[None, :] - yy)) / 80.0, 0, 1) * (yy <= bot[None, :])
    a = cv2.GaussianBlur((np.clip(a, 0, 1) * bank).astype(np.float32), (0, 0), 3)
    p.a[:] = a; p.rgb[:] = a[..., None] * np.array((.035, .032, .03), np.float32)
    return [p]

def ropeshadow_T(stt):
    p = Plane(); p.stroke([(-40, 300), (400, 330), (1120, 360)], 40, 40, "#1c140e", alpha=.5, taper=(0, 0), blur=8); return [p]

def duck_T(stt):
    look = stt; pl = plT(); p = Plane(); x, y, s = 935, 1205, 300
    FC.duck(p, x, y, s, LF, rd_to((x, y), pl["sun"]), look=look, facing=-1); return [p]

def mud_T(stt):
    p = Plane(); r_ = np.random.default_rng(2)
    form(p, spline([(-30, 0), (0, -26), (28, -8), (24, 22), (-18, 26)], t=.8), "#5a4030", light=LF, shade="#2a1c12", ink=4, ink_col=INK_W, R=12)
    p.translate = None
    return [p]

def mud_sprite():
    p = Plane()
    form(p, spline([(510, 690), (540, 664), (568, 682), (564, 712), (522, 716)], t=.8), "#5a4030", light=LF, shade="#2a1c12", ink=4, ink_col=INK_W, R=12)
    return [p]

def splash_T(stt):
    p = Plane()
    for k in range(3): p.ink(ellipse(540, 1150, 40 + 30 * k, 8 + 5 * k), 3, "#e0f0f4", alpha=.7 - .2 * k)
    return [p]

def s2_bg(): return plT()["img"]
S2 = Shot(2, s2_bg, dict(wet=wet_T, feet=feet_T, shadow=ropeshadow_T, duck=duck_T, mud=lambda stt: mud_sprite(), splash=splash_T, fg=fg_R), T_L,
          dict(feet="braced", duck="down"), median=44, keep=dict(feet=.5, duck=.5))

def shot2(c, f, st):
    dang = swap(st, "feet", "dangle", 185, f)
    up = swap(st, "duck", "look_up", 188, f)
    sc = pop(st, "feet")
    items = [("wet", 0), ("feet", "dangle" if dang else "braced", dict(dy=loopv(st, "feet"), scale=sc, about=(540, 640))),
             ("duck", "up" if up else "down", dict(dy=ch(st, "duck", "dabble") * 3))]
    if ch(st, "mud", "on", 1.0 if dang else 0.0) > .5 and dang:
        t = clamp01(ch(st, "mud", "fall", clamp01((f - 185) / 14.0)))
        if t < 1: items.append(("mud", 0, dict(dy=t * t * 460, dx=-10 * t)))
    if dang and f >= 199 and f < 215: items.append(("splash", 0, dict(alpha=1 - (f - 199) / 16.0)))
    frame(c, st, S2, items)

# ---------------------------------------------------------------- SHOT 3: LINE FRONT: GYM lets go to shake his shaker; the first tuft
def camLF(): return RW.cam("LINE_FRONT")
def plLF(): return rw_plate("LF", camLF, "golden")
def LF_L():
    pl = plLF(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .3); L["vig"] = .2; return L
GYM3 = (640, 600, 145)
SELF3 = (300, 560, 98)
ROPE3 = [(-60, 930), (200, 880), (470, 840), (760, 820), (1140, 800)]

def willow_shade(p, y0=900, k=.7):
    """the willow's cool shade across the chests (the caption field under LET GO: luma under 90)"""
    yy = np.arange(H, dtype=np.float32)[:, None]; t = np.clip((yy - y0) / 300.0, 0, 1) * k
    p.rgb *= (1 - t[..., None] * (1 - np.array((.38, .5, .62), np.float32)))
    # leaf dapple: cool sky light through the willow, soft blobs, so the dark legs and aprons are never one flat field
    n = cv2.resize(np.random.default_rng(31).random((24, 14)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    n = (cv2.GaussianBlur(n, (0, 0), 30) - .5) * 2.2 * np.clip((yy - y0) / 300.0, 0, 1)
    p.rgb = np.maximum(p.rgb + (p.a * n)[..., None] * np.array((.035, .05, .07), np.float32), 0)

def selfie3(stt):
    pl = plLF(); p = Plane(); hx, hy, r = SELF3; rd = rd_to((hx, hy), pl["sun"])
    FC.friend("selfie", p, hx, hy, r, yaw=-25, pitch=0, spec=HSPEC(eyes="open", mouth="grit", look=(.6, .1)), L=LF, rd=rd, bottom=U.chest_up(hy, r),
              arms=[dict(sh="near", hand=(380, 856), hr=30, bend=-.2), dict(sh="far", hand=(250, 872), hr=28, bend=.2, front=False)])
    # her black leggings: a cool sheen down the left (sky) side and a fall-off to the right, so the black is a form, not a hole
    lum = (p.rgb @ np.float32([.3, .59, .11])) / np.clip(p.a, 1e-3, None)
    dark = np.clip((.2 - lum) / .08, 0, 1) * (np.arange(H)[:, None] > 900)
    xx = np.arange(W, dtype=np.float32)[None, :]; sheen = np.clip(1 - (xx - 120) / 260.0, .15, 1) * .7
    p.rgb += (p.a * dark * sheen)[..., None] * np.array((.08, .09, .12), np.float32)
    willow_shade(p); return [p]

def gym3(stt):
    dr = stt; pl = plLF(); p = Plane(); hx, hy, r = GYM3; rd = rd_to((hx, hy), pl["sun"])
    if dr == "tug":
        FC.friend("gym", p, hx, hy, r, yaw=-28, pitch=0, spec=HSPEC(eyes="squint", mouth="grit", brows="angry"), L=LF, rd=rd, bottom=U.chest_up(hy, r),
                  arms=[dict(sh="near", hand=(760, 818), hr=44, bend=-.2), dict(sh="far", hand=(560, 836), hr=42, bend=.2)])
    else:
        hold = lambda p_, hand: FC.shaker(p_, hand[0] - 30, hand[1] - 70, 190, ang=-15, L=LF, rd=rd)
        FC.friend("gym", p, hx, hy + 6, r, yaw=-20, pitch=-4, spec=HSPEC(eyes="closed", mouth="smile"), L=LF, rd=rd, bottom=U.chest_up(hy, r),
                  prop=False, arms=[dict(sh="near", hand=(860, 560), hr=44, bend=-.35, hold=hold), dict(sh="far", hand=(800, 520), hr=42, bend=.3)])
    willow_shade(p); return [p]

def rope3(stt):
    frays = stt; pl = plLF(); p = Plane()
    FC.rope(p, ROPE3, 30, LF, rd_to((600, 800), pl["sun"]), state=FC.rope_state(frays), w1=36, tufts=(.78,), tuft_px=80, seed=3)
    return [p]

def grips3(stt):
    dr = stt; pl = plLF(); p = Plane()
    hands = [(380, 856, 30)] + ([(760, 818, 44), (560, 836, 42)] if dr == "tug" else [])
    for x, y, hr in hands: D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), pl["sun"]), ink=max(4, hr * .16))
    willow_shade(p); return [p]

def leaves3(stt):
    """the willow's frond curtain over the top band, soft (lens foreground)"""
    p = Plane(); r_ = np.random.default_rng(33)
    for k in range(70):
        x0 = r_.uniform(-40, 1120); y0 = r_.uniform(-60, 40); ln = r_.uniform(180, 420); sw = r_.uniform(-30, 30)
        col = mix(PAL["willow"], "#e0d878" if r_.random() < .3 else PAL["willow_sh"], r_.uniform(.2, .6))
        pts = [(x0, y0), (x0 + sw * .4, y0 + ln * .5), (x0 + sw, y0 + ln)]
        p.stroke(pts, r_.uniform(9, 16), 3, mix(col, "#1a2010", .5), taper=(.05, .6)); p.stroke(pts, r_.uniform(5, 10), 2, col, taper=(.05, .6))
    return [p]

def s3_bg(): return plLF()["img"]
S3 = Shot(3, s3_bg, dict(selfie=selfie3, gym=gym3, rope=rope3, grips=grips3, leaves=leaves3), LF_L,
          dict(selfie=0, gym="tug", rope=0, grips="tug"), median=64, keep=dict(gym=.5, selfie=.5), toe=(.2, 1.5, .02))   # a soft toe: the default floors the dark legs into one flat field

def shot3(c, f, st):
    go = swap(st, "gym", "shake_shaker", 245, f)
    fr = 1 if swap(st, "rope", "frays1", 245, f) else 0
    sc = pop(st, "gym"); dr = "shake" if go else "tug"
    shake = ch(st, "gym", "shake", 0.0) if go else 0.0
    items = [("selfie", 0, dict(dy=loopv(st, "selfie"))), ("gym", dr, dict(dy=loopv(st, "gym"), scale=sc, about=(640, 900), rot=shake * 3)),
             ("rope", fr, dict(dx=ch(st, "rope", "dx"))), ("grips", dr, dict(dx=0)), ("leaves", 0)]
    frame(c, st, S3, items)

# ---------------------------------------------------------------- SHOT 25 / 47: FAR END LOW: Theo braced at the far end, the rope over his shoulder
def camFE(): return RW.cam("FAR_END")
def plFE(snow): return rw_plate("FE_snow" if snow else "FE", camFE, "golden_snow" if snow else "golden")
def FE_L(snow):
    pl = plFE(snow); L = dict(pl["L"]); L["rays"] = rays_of(pl, .3); L["vig"] = .22
    L["haze"] = list(L.get("haze", [])) + [[1100, 1920, [.12, .16, .2], .25]]; return L
THEO_FE = (520, 700, 150)

def theo_FE(stt):
    """Theo braced, three-quarter front-left from low, the rope over his near shoulder, both hands on it; the waist (the knot) below frame"""
    dr, snow, bl, gold = stt
    pl = plFE(snow); p = Plane(); hx, hy, r = THEO_FE; rd = rd_to((hx, hy), pl["sun"])
    spec = dict(eyes="open", mouth="flat", brows="calm", look=(-.3, -.1))
    if dr == "light": spec.update(look=(.3, -.25), mouth="smile")
    if dr == "deep": spec.update(eyes="squint", mouth="grit")
    if bl: spec["eyes"] = "closed"
    lean = {"brace": 0.0, "light": 0.0, "deep": -.14}[dr]
    THEO(p, hx + (12 if dr == "deep" else 0), hy + (6 if dr == "deep" else 0), r, yaw=-32 if dr != "light" else -16, pitch=-10, spec=HSPEC(**spec),
            L=LF, rd=rd, winter=bool(snow), snow=.5 if snow else 0.0, lean=lean, bottom=U.chest_up(hy, r),
            arms=[dict(sh="near", hand=(300, 952), hr=46, bend=.25), dict(sh="far", hand=(410, 905), hr=44, bend=-.1, front=True)])   # = the grips: two hands
    if gold > 0:     # the gold light finds his face
        p.add(ellipse(hx + 40, hy - 10, r * 1.0, r * 1.0), "#ffc878", alpha=.3 * gold, blur=r * .4)
    return [p]

def rope_FE(stt):
    snow = stt; pl = plFE(snow); p = Plane()
    FC.rope(p, [(-60, 1060), (120, 1000), (300, 950), (420, 900), (560, 840), (640, 820)], 40, LF, rd_to((400, 900), pl["sun"]),
            state=FC.rope_state(0, 0, False, .5 if snow else 0.0), w1=34, seed=25)
    return [p]

def grips_FE(stt):
    snow = stt; pl = plFE(snow); p = Plane()
    for x, y, hr in ((300, 952, 46), (410, 905, 44)): D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), pl["sun"]), ink=7)
    return [p]

def branch_FE(stt):
    """the willow branch: over his face, two swing drawings, then aside"""
    k = stt; p = Plane(); r_ = np.random.default_rng(250)
    ang = {0: 0, 1: 28, 2: 55, 3: 80}[k]
    for j in range(16):
        x0 = 330 + j * 22; a = math.radians(ang * (1 - j / 40))
        L_ = 820 + r_.uniform(-80, 60)
        pts = [(x0, -40), (x0 + math.sin(a) * L_ * .5 + 10, -40 + math.cos(a) * L_ * .5), (x0 + math.sin(a) * L_, -40 + math.cos(a) * L_)]
        col = mix(PAL["willow"], "#e0d878" if j % 3 == 0 else PAL["willow_sh"], .4)
        p.stroke(pts, 16, 4, mix(col, "#1a2010", .5), taper=(.05, .6)); p.stroke(pts, 10, 3, col, taper=(.05, .6))
    return [p]

def fe_bg(snow): return (lambda: plFE(snow)["img"]) if False else None
def s25_bg(): return plFE(True)["img"]
def s47_bg(): return plFE(False)["img"]
S25 = Shot(25, s25_bg, dict(theo=theo_FE, rope=rope_FE, grips=grips_FE, branch=branch_FE), lambda: FE_L(True),
           dict(theo=("light", True, False, 1.0), rope=True, grips=True), median=50, keep=dict(theo=.5))
BR25 = (("swing1", 2309, 1), ("swing2", 2313, 2), ("aside", 2317, 3))

S25.layers["sil"] = sil_reeds(("l", "r"), seed=25)
def shot25(c, f, st):
    b = 0
    for nm, fr_, k in BR25:
        if swap(st, "branch", nm, fr_, f): b = k
    light = swap(st, "theo", "brace_face_light", 2368, f)
    gold = round(clamp01(light_ch(st, "face_gold", 0.0)) * 5) / 5.0
    items = [("rope", True), ("theo", ("light" if light else "brace", True, blink(st, "theo"), gold), dict(dy=loopv(st, "theo"))),
             ("grips", True, dict(dy=loopv(st, "theo"))), ("branch", b)]
    frame(c, st, S25, items + [("sil", 0)], after=lambda c_: flakes(c_, f, .4, seed=25, n=60))

S47 = Shot(47, s47_bg, dict(theo=theo_FE, rope=rope_FE, grips=grips_FE), lambda: FE_L(False),
           dict(theo=("brace", False, False, 0.0), rope=False, grips=False), median=50, keep=dict(theo=.5))

S47.layers["sil"] = sil_reeds(("l", "r"), seed=47)
def shot47(c, f, st):
    deep = swap(st, "theo", "brace_deep", 4508, f)
    dx = ch(st, "theo", "dx")
    items = [("rope", False, dict(dx=dx * .3)), ("theo", ("deep" if deep else "brace", False, blink(st, "theo"), 0.0), dict(dx=dx, dy=loopv(st, "theo"))),
             ("grips", False, dict(dx=dx, dy=loopv(st, "theo")))]
    frame(c, st, S47, items + [("sil", 0)])

SHOTS.update({"2": shot2, "3": shot3, "25": shot25, "47": shot47})


# ---------------------------------------------------------------- SHOT 26: FAR OTS HIGH: over Theo's shoulder down the empty rope (snow)
def camOT(): return RW.cam("FAR_OTS")
def plOT(): return rw_plate("OT", camOT, "golden_snow", footprints=6)
def OT_L():
    pl = plOT(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .1); L["vig"] = .3; L["bloom"] = (.94, .1, (1, .86, .66))
    # the critic: 12-15 % of the frame clipped white; the sun's glow and core at a third, so the snow sky keeps its gradient
    L["glow"] = [list(g[:4]) + [g[4] * .3] + list(g[5:]) for g in L.get("glow", [])]
    L["core"] = [list(g[:4]) + [g[4] * .3] for g in L.get("core", [])]
    return L

def world_rope(cam, hand_h=1.0, near=None, far_end=None):
    """the rope's screen path through the stations at hand height, from Theo's end to the lip and down to Max"""
    pts = []
    if near: pts.append(near)
    for i in range(6, -1, -1):
        pts.append(RW.pt(cam, FC.station(i) + FC.v3(0, hand_h, 0)))
    pts.append(RW.pt(cam, FC.LIP + FC.v3(0, .05, 0)))
    if far_end: pts.append(far_end)
    return pts

def tufts_of(pts):
    """fractions along the path at each of the six stations (FRIENDS order: GYM nearest the lip)"""
    sp = D.sample_spline(pts, 600, closed=False)
    xy = np.array([(q[0], q[1]) for q in sp]); seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))]; seg /= seg[-1]
    out = []
    for j in range(6):
        tx, ty = pts[(len(pts) - 2) - j - 1] if False else pts[-3 - j]
        out.append(float(seg[int(np.argmin(np.linalg.norm(xy - (tx, ty), axis=1)))]))
    return tuple(out)

def rope_OT(stt):
    snow = stt; cm = camOT(); pl = plOT(); p = Plane()
    mx = RW.pt(cm, FC.MAX_HEAD + FC.v3(0, .45, 0))
    pts = world_rope(cm, near=(300, 1980), far_end=mx)
    pts = pts[:1] + pts[2:]          # Theo's own station is under the lens: his hands hold it at the bottom
    FC.rope(p, pts, 46, LF, rd_to((540, 900), pl["sun"]), state=FC.rope_state(6, 3, False, snow), w1=7, tufts=tufts_of(pts), tuft_px=70, seed=26)
    return [p]

def max_far_OT(stt):
    """far_head_hands: Max small at the far edge, his head and two hands at the lip"""
    cm = camOT(); pl = plOT(); p = Plane(); x, y = RW.pt(cm, FC.MAX_HEAD + FC.v3(0, .3, 0)); r = 34
    FC.max_head(p, x, y, r, yaw=-20, pitch=-20, spec=HSPEC(mouth="smile", eyes="open"), L=LF, rd=rd_to((x, y), pl["sun"]), ink=3)
    for dx in (-38, 34): D.ball_hand(p, x + dx, y - 44, 12, light=LF, ink=3)
    return [p]

def theo_OT(stt):
    """over Theo's shoulder: cheek, ear and beanie big at the lower left, his ball hands on the rope at the bottom"""
    dr = stt; pl = plOT(); p = Plane(); hx, hy, r = 250, 1600, 240; rd = rd_to((hx, hy), pl["sun"])
    hands = [(400, 1800), (580, 1850)] if dr == "hold" else [(420, 1770), (540, 1880)]
    THEO(p, hx, hy, r, yaw=-72, pitch=10, spec=HSPEC(eyes="open", mouth="flat"), L=LF, rd=rd, winter=True, snow=.6, bottom=U.chest_up(hy, r),
            arms=[dict(sh="near", hand=hands[0], hr=70, bend=.2), dict(sh="far", hand=hands[1], hr=66, bend=-.2)])
    # the critic: the hair read as a bob fringe; a lighter forest-green beanie over it, the cuff pulled lower with its knit line
    FC.beanie(p, hx, hy, r, -72, 10, "#3f7a52", LF, rim_dir=rd, ink=13, cuff_lo=13, cuff_hi=36, seed=3)
    return [p]

def s26_bg():
    """the snow plate with a soft shoulder on its highlights (critic: 12-15 % clipped white): the sky keeps a gradient to the sun"""
    img = plOT()["img"]; return np.where(img > .62, .62 + (img - .62) * .3, img).astype(np.float32)
S26 = Shot(26, s26_bg, dict(rope=rope_OT, maxf=max_far_OT, theo=theo_OT), OT_L, dict(rope=.4, theo="hold"), median=60, keep=dict(theo=.7), toe=(.22, 2.0, .04))   # snow: a soft toe, or the dark beanie and hair go to one black disc

S26.layers["sil"] = sil_reeds(("r",), top=(980, 1260), seed=26, n=42)
def shot26(c, f, st):
    rg = swap(st, "theo", "ots_regrip", 2492, f)
    sl = clamp01(ch(st, "rope", "snow.slide", 0.0))
    snow = .4 if sl < .25 else (.25 if sl < .6 else (.1 if sl < .9 else 0.0))
    items = [("rope", snow), ("maxf", 0, dict(dy=loopv(st, "max"))), ("theo", "regrip" if rg else "hold", dict(dy=loopv(st, "theo")))]
    frame(c, st, S26, items + [("sil", 0)], after=lambda c_: flakes(c_, f, .35, seed=26, n=70))

# ---------------------------------------------------------------- SHOT 46: BANK HIGH: the slack rope in S-curves, the six smiling near, Max far
def camBH():
    """my own lens for 46: from the grass inland, a little high, across the six to the pond; the group and Max drawn in SCREEN space
    (the lead: push in, Max chest-up big on one side, the six a tight photo group with 90 px+ faces, the slack S on the grass)"""
    return RW.cam_at(tuple(FC.station(2) + FC.N_IN * 4.0 + FC.v3(0, 1.9, 0)), tuple(FC.station(2) + FC.v3(0, .9, 0) - FC.N_IN * 1.0), f=900)
def plBH(): return rw_plate("BH2", camBH, "golden")
def BH_L():
    pl = plBH(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .18); L["vig"] = .22; return L

# the photo group: back row (suit, boba, gamer), front row (gym, selfie, beats): (friend index, head x, head y, r)
SIX46 = ((2, 175, 815, 50), (3, 300, 800, 50), (4, 425, 815, 50), (0, 225, 950, 60), (1, 375, 945, 58), (5, 520, 960, 56))
MAX46 = (840, 960, 150)
def six_hands46():
    return [(x - .45 * r, y + 2.35 * r) for (i, x, y, r) in SIX46[3:]] + [(x + .45 * r, y + 2.35 * r) for (i, x, y, r) in SIX46[3:]]

def rope_path46(lift):
    hx, hy, r = MAX46; mh = (hx - r * 1.15, hy + r * (3.4 - 1.0 * lift))
    fr = sorted(six_hands46())
    return [(fr[0][0] - 60, fr[0][1] + 40)] + fr + [(fr[-1][0] + 40, fr[-1][1] + 120), (600, 1500), (440, 1620), (400, 1740), (560, 1800),
                                                     (700, 1740), (mh[0] - 30, mh[1] + 120), mh]

def rope_BH(stt):
    lift = stt; pl = plBH(); p = Plane()
    FC.rope(p, rope_path46(lift), 30, LF, rd_to((540, 900), pl["sun"]), state=FC.rope_state(6, 0, True), w1=26, seed=46, shadow=(10, 14, .45))
    return [p]

def six_BH(stt):
    pl = plBH(); out = []
    for (i, x, y, r) in SIX46:
        p = Plane()
        FC.friend(FC.FRIENDS[i], p, x, y, r, yaw=12 - 8 * (i % 3), pitch=-4, spec=HSPEC(eyes="happy", mouth="laugh" if i % 2 else "smile"), L=LF,
                  rd=rd_to((x, y), pl["sun"]), pose="hold", legs="stand", ground=y + 6.4 * r)
        out.append(p)
    return out

def max_BH(stt):
    lift = stt; pl = plBH(); p = Plane(); x, y, r = MAX46
    arms = [dict(sh="far", hand=(x - r * 1.15, y + r * (3.4 - 1.0 * lift)), hr=r * .3, bend=.3), dict(sh="near", hand=(x + r * 1.0, y + r * 3.6), hr=r * .28, front=False)]
    FC.max_hero(p, x, y, r, yaw=-28, pitch=-4, spec=HSPEC(mouth="smile", eyes="happy"), L=LF, rd=rd_to((x, y), pl["sun"]), look="warm", arms=arms,
                bottom=U.chest_up(y, r))
    return [p]

def s46_bg(): return plBH()["img"]
S46 = Shot(46, s46_bg, dict(rope=rope_BH, six=six_BH, max=max_BH), BH_L, dict(rope=0.0, six=0, max=0.0), median=58, keep=dict(six=.6, max=.5), toe=(.3, 2.5, .035))

def shot46(c, f, st):
    lift = round(clamp01(ch(st, "max", "hand.lift", 0.0)) * 5) / 5.0
    items = [("six", 0, dict(dy=loopv(st, "six"))), ("rope", lift), ("max", lift, dict(dy=loopv(st, "max")))]
    frame(c, st, S46, items)

# ---------------------------------------------------------------- SHOT 48: LOW WATER: Max slips a hand's width and the rope catches him
def camLW(): return RW.cam("LOW_WATER")
def plLW(): return rw_plate("LW", camLW, "golden", sun=SUN_HIGH)
def LW_L():
    pl = plLW(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .25); L["vig"] = .2
    L["haze"] = list(L.get("haze", [])) + [[1200, 1920, [.1, .2, .24], .22]]; return L
MAX_LW = (560, 760, 140)
LW_HANDS = ((300, 612), (822, 560))    # both hands on the rope BESIDE the head (critic: not out of the top of it)

def max_LW(stt):
    """Max from below at the bank face, three-quarter front-left, both hands up on the taut rope; slip_drop: eyes wide; caught: relief"""
    dr, bl = stt; pl = plLW(); p = Plane(); hx, hy, r = MAX_LW; rd = rd_to((hx, hy), pl["sun"])
    spec = {"hang": dict(mouth="smile", eyes="open", look=(-.2, -.6)), "slip": dict(mouth="o", eyes="wide", brows="up", look=(0, -.8)),
            "caught": dict(mouth="smile", eyes="happy", look=(-.2, -.6))}[dr]
    if bl and dr != "slip": spec["eyes"] = "closed"
    arms = [dict(sh="near", hand=LW_HANDS[0], hr=42, bend=.25), dict(sh="far", hand=LW_HANDS[1], hr=40, bend=-.25, front=False)]   # beside the head
    FC.max_hero(p, hx, hy, r, yaw=-26, pitch=-20, spec=HSPEC(**spec), L=LF, rd=rd, look="warm", arms=arms, legs="dangle", ground=1230)
    bank_shade(p, 800, 1300, .55)
    return [p]

def rope_LW(stt):
    pl = plLW(); p = Plane()
    FC.rope(p, [(870, -60), (845, 250), LW_HANDS[1], (560, 588), LW_HANDS[0], (282, 760), (276, 900)], 40, LF, rd_to((540, 300), pl["sun"]), state=FC.rope_state(0), w1=34, seed=48)
    return [p]

def grips_LW(stt):
    pl = plLW(); p = Plane()
    for x, y, hr in ((LW_HANDS[0][0], LW_HANDS[0][1], 42), (LW_HANDS[1][0], LW_HANDS[1][1], 40)): D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), pl["sun"]), ink=7)
    return [p]

def duck_LW(stt):
    look = stt; pl = plLW(); p = Plane(); x, y, s = 860, 1330, 300
    FC.duck(p, x, y, s, LF, rd_to((x, y), pl["sun"]), look=look, facing=-1); return [p]

def s48_bg(): return plLW()["img"]
S48 = Shot(48, s48_bg, dict(max=max_LW, rope=rope_LW, grips=grips_LW, duck=duck_LW, fg=fg_R), LW_L, dict(max=("hang", False), duck="down"),
           median=52, keep=dict(max=.5))

def shot48(c, f, st):
    slip = swap(st, "max", "slip_drop", 4553, f); caught = swap(st, "max", "caught", 4559, f)
    up = swap(st, "duck", "look_up", 4563, f)
    dr = "caught" if caught else ("slip" if slip else "hang")
    if slip and not caught: dy = 40 * clamp01((f - 4553) / 6.0) ** 2
    elif caught: dy = 40.0
    else: dy = 0.0
    dy += loopv(st, "max")
    items = [("duck", "up" if up else "down"), ("rope", 0, dict(dy=dy * .6)), ("max", (dr, blink(st, "max")), dict(dy=dy)), ("grips", 0, dict(dy=dy)), ("fg", 0)]
    frame(c, st, S48, items)

# ---------------------------------------------------------------- SHOT 49: ROPE HIGH: the whole rope from Theo near to Max far; Dunbar, 2018
def camRH(): return RW.cam("ROPE_HIGH")
def plRH(): return rw_plate("RH", camRH, "golden", footprints=6)
def RH_L():
    pl = plRH(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .22); L["vig"] = .2; return L

def rope_RH(stt):
    cm = camRH(); pl = plRH(); p = Plane()
    mx = RW.pt(cm, FC.MAX_HEAD + FC.v3(0, .45, 0))
    t6 = RW.pt(cm, FC.station(6) + FC.v3(0, 1.1, 0))
    pts = world_rope(cm, far_end=mx)
    FC.rope(p, pts, 30, LF, rd_to((540, 900), pl["sun"]), state=FC.rope_state(6), w1=8, tufts=tufts_of(pts), tuft_px=60, seed=49)
    return [p]

def theo_RH(stt):
    cm = camRH(); pl = plRH(); p = Plane(); P = FC.station(6) + FC.v3(0, 1.65, 0); x, y = RW.pt(cm, P); r = max(60, cm.rad(P, .14) * 1.3)
    THEO(p, x, y, r, yaw=-40, pitch=-30, spec=HSPEC(eyes="open", mouth="flat", brows="calm"), L=LF, rd=rd_to((x, y), pl["sun"]), lean=-.1,
            pose="tug", bottom=U.chest_up(y, r))
    return [p]

def max_RH(stt):
    cm = camRH(); pl = plRH(); p = Plane(); x, y = RW.pt(cm, FC.MAX_HEAD); r = max(12, cm.rad(FC.MAX_HEAD, .14) * 1.2)
    FC.max_head(p, x, y, r, yaw=0, pitch=-30, spec=HSPEC(mouth="smile", eyes="open"), L=LF, rd=rd_to((x, y), pl["sun"]), ink=2.5)
    return [p]

def s49_bg(): return plRH()["img"]
S49 = Shot(49, s49_bg, dict(rope=rope_RH, theo=theo_RH, max=max_RH), RH_L, dict(rope=0, theo=0), median=58, keep=dict(theo=.5))

S49.layers["sil"] = sil_willow()
def shot49(c, f, st):
    items = [("max", 0, dict(dy=loopv(st, "max") * .3)), ("rope", 0), ("theo", 0, dict(dy=loopv(st, "theo")))]
    frame(c, st, S49, items + [("sil", 0)])
    U.tag(c, st, f, "tag_dunbar")

# ---------------------------------------------------------------- SHOT 50: THEO LOW: chest-up against the gold sky, the rope over his shoulder
def camTL(): return RW.cam("THEO_LOW")
def plTL(): return rw_plate("TL", camTL, "golden")
def TL_L():
    pl = plTL(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .35); L["vig"] = .22; return L
THEO_TL = (560, 700, 170)

def theo_TL(stt):
    dr, bl = stt; pl = plTL(); p = Plane(); hx, hy, r = THEO_TL; rd = rd_to((hx, hy), pl["sun"])
    spec = dict(eyes="open", mouth="flat", brows="calm", look=(.4, -.1))
    if dr == "plant": spec.update(eyes="squint", mouth="grit")
    if bl: spec["eyes"] = "closed"
    THEO(p, hx - (18 if dr == "plant" else 0), hy + (8 if dr == "plant" else 0), r, yaw=30, pitch=-16, spec=HSPEC(**spec), L=LF, rd=rd,
            lean=-.12 if dr == "plant" else 0.0, bottom=U.chest_up(hy, r),
            arms=[dict(sh="near", hand=(760, 1060), hr=50, bend=-.25), dict(sh="far", hand=(650, 980), hr=48, bend=.2)])
    return [p]

def rope_TL(stt):
    pl = plTL(); p = Plane()
    FC.rope(p, [(420, 880), (560, 930), (650, 980), (760, 1060), (900, 1170), (1140, 1330)], 40, LF, rd_to((700, 1000), pl["sun"]),
            state=FC.rope_state(0), w1=46, seed=50)
    return [p]

def grips_TL(stt):
    pl = plTL(); p = Plane()
    for x, y, hr in ((760, 1060, 50), (650, 980, 48)): D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), pl["sun"]), ink=8)
    return [p]

def s50_bg(): return plTL()["img"]
S50 = Shot(50, s50_bg, dict(theo=theo_TL, rope=rope_TL, grips=grips_TL), TL_L, dict(theo=("brace", False)), median=60, keep=dict(theo=.5))

def shot50(c, f, st):
    pl_ = swap(st, "theo", "plant_lean", 4746, f)
    items = [("rope", 0), ("theo", ("plant" if pl_ else "brace", blink(st, "theo")), dict(dy=loopv(st, "theo"))), ("grips", 0, dict(dy=loopv(st, "theo")))]
    frame(c, st, S50, items)

# ---------------------------------------------------------------- SHOT 51: KNOT CLOSE: the REVEAL: the rope tied round Theo's waist; his key
def camKC(): return RW.cam("KNOT_CLOSE")
def plKC(): return rw_plate("KC", camKC, "golden")
def KC_L():
    pl = plKC(); L = dict(pl["L"]); L["rays"] = rays_of(pl, .25); L["vig"] = .24
    L["haze"] = list(L.get("haze", [])) + [[1250, 1920, [.06, .08, .12], .3]]; return L
THEO_KC = (540, 300, 150)     # his face in the top band (y 220-480)
KNOT_KC = (520, 1000, 640)    # the knot's centre and the waist width (60 % of the frame)
CARAB_KC = (820, 1010, 120)

def theo_KC(stt):
    """Theo from the waist up, the face in the top band; the KNOT round his waist; his hands: by his sides | patting the knot | hauling"""
    dr, cinched, bl = stt; pl = plKC(); p = Plane(); hx, hy, r = THEO_KC; rd = rd_to((hx, hy), pl["sun"])
    spec = dict(eyes="open", mouth="smile", brows="calm", look=(0, .5))
    if dr == "haul": spec.update(eyes="squint", mouth="grit")
    if bl: spec["eyes"] = "closed"
    if dr == "idle": arms = [dict(sh="near", hand=(220, 920), hr=52, bend=.2, front=False), dict(sh="far", hand=(860, 900), hr=50, bend=-.2, front=False)]
    elif dr == "pat": arms = [dict(sh="near", hand=(380, 960), hr=54, bend=.25), dict(sh="far", hand=(860, 900), hr=50, bend=-.2, front=False)]
    else: arms = [dict(sh="near", hand=(250, 780), hr=54, bend=.3), dict(sh="far", hand=(150, 820), hr=52, bend=.2)]
    kx, ky, kw = KNOT_KC
    THEO(p, hx, hy, r, yaw=-14, pitch=12, spec=HSPEC(**spec), L=LF, rd=rd, bottom=U.chest_up(hy, r), arms=arms, knot=True,
            knot_kw=dict(x=kx, y=ky, w=kw, cinched=cinched, out=(-80, 700) if dr == "haul" else None), carab=None)
    return [p]

def haul_rope_KC(stt):
    """the standing part of the rope running up and away from the knot (over his far shoulder when he hauls)"""
    dr = stt; pl = plKC(); p = Plane()
    if dr == "haul":
        FC.rope(p, [(470, 940), (330, 860), (220, 790), (120, 740), (-80, 680)], 52, LF, rd_to((300, 800), pl["sun"]), state=FC.rope_state(0), w1=44, seed=51)
        for x, y, hr in ((250, 780, 54), (150, 820, 52)): D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), pl["sun"]), ink=8)
    return [p]

def key_KC(stt):
    """the carabiner + his own key on the rope-cord loop: drawn once, swung per frame about the carabiner's pin"""
    pl = plKC(); p = Plane(); x, y, s = CARAB_KC
    FC.carabiner(p, x, y, s, LF, rd_to((x, y), pl["sun"]), keys=True, swing=0.0, ink=6)
    return [p]

def s51_bg(): return plKC()["img"]
S51 = Shot(51, s51_bg, dict(theo=theo_KC, rope=haul_rope_KC, key=key_KC), KC_L, dict(theo=("idle", False, False)), median=46, keep=dict(theo=.55))

S51.layers["shade"] = shade_low(1000, 1260, .85, (.03, .06, .11))
def shot51(c, f, st):
    pat = swap(st, "theo", "pat_knot", 4809, f + 2); haul = swap(st, "theo", "haul", 4825, f)   # critic: the pat 2 frames earlier, on its vowel
    cinched = swap(st, "knot", "cinched", 4825, f)
    dr = "haul" if haul else ("pat" if pat else "idle")
    # the key: a damped pendulum keyed every frame (starts on the haul), about the carabiner's top
    sw = ch(st, "key", "swing", None)
    if sw is None:
        t = (f - 4825) / 60.0
        sw = 0.0 if t < 0 else 22.0 * math.exp(-t * 1.6) * math.sin(t * 2 * math.pi * 1.1)
    x, y, s = CARAB_KC
    items = [("theo", (dr, cinched, blink(st, "theo")), dict(dy=loopv(st, "theo"))), ("rope", dr if dr == "haul" else "none"),
             ("key", 0, dict(rot=sw, about=(x, y)))]
    frame(c, st, S51, [("shade", 0)] + items)

SHOTS.update({"26": shot26, "46": shot46, "48": shot48, "49": shot49, "50": shot50, "51": shot51})

from placeholder import shots_for as _ph
for _k, _v in _ph("A").items():
    SHOTS.setdefault(str(_k), _v)
