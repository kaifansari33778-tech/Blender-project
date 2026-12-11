"""kit_v4.py - the shared drawing kit for two_frogs v4 (Artist A; B and C import it read-only, ask A for changes). API: build/KIT_V4.md.

  the frogs   frog2d.py (approved v4b): drawn 2D cel frogs posed by a small 3D rig -> kept, lit, trimmed sprites (frog_sprite / put)
  the pit     pit_v6.py (approved): the ray-cast earthen cylinder R 3 x D 9 with its inked overlays -> kept plates (pit_plate)
  the hour    set_time(sun): the story sun (shot state "sun", 14 -> 0 degrees over the rim; "cold" / "gold" for 39 / 41) drives the
              sun direction in the pit, the key colour, the ambient, the sky palette and the frogs' rim and cool tint
  the forest  forest_floor(...): the forest-floor set in the same finish (sky, trunks, ferns, litter) for the non-pit shots
Everything is drawn once into a kept image and then only placed (memory cache per process; plates also on disk in build/cache_kit4)."""
import os, sys, math, random, hashlib, inspect
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import numpy as np, skia, cv2
import frog2d as G
import pit_v5 as V5
import pit_v6 as P6
from frog2d import fill, stroke, mix, INKP, ell_path, face_of, FACES, SP
from pit_v6 import R, D, Cam, wallp

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_kit4")
VER = "4.0"
FROG_K = .85                       # frog model units -> world units: the wall stands about 7 frog heights over a sitting frog
SIZE = {"c4": .7, "c2": .6}        # the small ones (true scale relative to the rest)
CAST = ("frog2", "frog1", "c1", "c2", "c3", "c4", "c5", "c6")

def _src_hash():
    h = hashlib.sha1()
    for m in ("frog2d.py", "pit_v5.py", "pit_v6.py", "kit_v4.py"):
        with open(os.path.join(HERE, m), "rb") as fh: h.update(fh.read())
    return h.hexdigest()[:12]
SRC = _src_hash()

# ====================================================================== the hour
def _mixc(a, b, t): return tuple(float(x) * (1 - t) + float(y) * t for x, y in zip(a, b))
def _hex(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def _tohex(c): return "#%02x%02x%02x" % tuple(int(round(max(0, min(1, v)) * 255)) for v in c)
SKY_DAY = ["#a86a8c", "#e08a6c", "#f6b46a", "#ffd88c"]
SKY_DUSK = ["#4e3868", "#a4486a", "#e8603e", "#ffa04a"]
SKY_COLD = ["#2e3446", "#4a5468", "#7a8496", "#a8b0bc"]
SKY_GOLD = ["#e8904a", "#f8b44c", "#ffd262", "#fff0a8"]
CLOUD_DAY = ["#f6c09a", "#c88496", "#9a6486"]
TOD = {}

def set_time(sun=12):
    """set the hour for everything drawn after it. sun: story degrees over the rim (14 high gold .. 0 on the rim), None = 12,
    "cold" (39: blue-grey, the gold gone) or "gold" (41: stadium gold with a bloom). Returns the TOD dict."""
    global TOD
    if sun is None: sun = 12
    if sun == "cold":
        T = dict(name="cold", elev=40, sky=SKY_COLD, clouds=["#b4bcc8", "#8a94a6", "#5e6880"], sun_col="#e8ecf0", glow=(220, 228, 240, 120),
                 warm=(.72, .8, .92), key=.55, amb=.92, cool=(.12, .14, .22), cool_k=.62, skyref=(.62, .7, .82), floor_lit=(.07, .08, .1),
                 rim=(200, 214, 236), rim_a=150, tint=(110, 130, 190), tint_a=90, desat=.55, bloom=0)
    elif sun == "gold":
        T = dict(name="gold", elev=50, sky=SKY_GOLD, clouds=["#fff0c0", "#f8c47a", "#e09a5a"], sun_col="#fffbe8", glow=(255, 240, 170, 250),
                 warm=(1.0, .82, .5), key=1.25, amb=1.1, cool=(.2, .15, .22), cool_k=.5, skyref=(1.0, .86, .5), floor_lit=(.26, .18, .08),
                 rim=(255, 224, 140), rim_a=235, tint=(150, 120, 170), tint_a=35, desat=0, bloom=1)
    else:
        s = float(sun); t = 1 - max(0.0, min(1.0, s / 14.0))
        T = dict(name="sun%g" % s, elev=14 + 38 * (1 - t), sky=[_tohex(_mixc(_hex(a), _hex(b), t)) for a, b in zip(SKY_DAY, SKY_DUSK)],
                 clouds=[_tohex(_mixc(_hex(a), _hex(b), t * .8)) for a, b in zip(CLOUD_DAY, ["#e88a6a", "#9a4a6a", "#5a3458"])],
                 sun_col=_tohex(_mixc(_hex("#fff4cc"), _hex("#ffb070"), t)), glow=(255, int(236 - 60 * t), int(170 - 70 * t), 230),
                 warm=_mixc((1.0, .74, .44), (1.0, .5, .3), t), key=1.05 - .1 * t, amb=1.0 - .18 * t, cool=(.16, .14, .26), cool_k=.62 + .1 * t,
                 skyref=_mixc((1.0, .78, .42), (1.0, .55, .32), t), floor_lit=_mixc((.22, .14, .08), (.2, .09, .05), t),
                 rim=tuple(int(v) for v in _mixc((255, 200, 120), (255, 140, 80), t)), rim_a=200 + int(30 * t), tint=(120, 130, 200), tint_a=55, desat=0,
                 bloom=0)
    T["sun"] = sun
    e = math.radians(T["elev"])
    P6.SUN = np.array([0.0, math.sin(e), -math.cos(e)])
    for k in ("warm", "key", "amb", "cool", "cool_k", "skyref", "floor_lit"): P6.LIGHT[k] = T[k]
    TOD = T
    return T
set_time(12)

def _lin(p0, p1, cols, pos=None): return V5.lin(p0, p1, cols, pos)
def sky(c, sun_xy=(620, 200), top=0, bottom=H, clouds=(), disc=True):
    """the sky of the hour (screen space): gradient, sun glow + inked disc, inked clouds (cx, cy, width, seed)"""
    T = TOD; c.drawRect(skia.Rect.MakeLTRB(0, top, W, bottom), V5.shp(_lin((0, top), (0, max(bottom, top + 600)), T["sky"], [0, .38, .72, 1])))
    if sun_xy is not None:
        g = T["glow"]; R0 = 420 if not T["bloom"] else 720
        c.drawCircle(*sun_xy, R0, V5.shp(V5.rad(sun_xy, R0, [skia.Color(*g), skia.Color(g[0], g[1], g[2], g[3] // 3), skia.Color(g[0], g[1], g[2], 0)], [0, .4, 1])))
        if disc:
            c.drawCircle(*sun_xy, 70, fill(T["sun_col"])); c.drawCircle(*sun_xy, 70, stroke(INKP, 5))
    for cx, cy, w, seed in clouds:
        rnd = random.Random(seed); p = skia.Path()
        for i in range(5):
            t = i / 4; p.addCircle(cx + w * (t - .5), cy - w * .1 * math.sin(t * math.pi) - rnd.uniform(0, w * .05), w * rnd.uniform(.13, .2))
        p.addRect(skia.Rect.MakeLTRB(cx - w * .5, cy - w * .04, cx + w * .5, cy + w * .08))
        p = skia.Op(p, skia.Path().addRect(skia.Rect.MakeLTRB(cx - w, cy + w * .08, cx + w, cy + w)), skia.PathOp.kDifference_PathOp)
        b = p.getBounds()
        c.drawPath(p, V5.shp(_lin((0, b.top()), (0, b.bottom()), T["clouds"], [0, .45, 1]))); c.drawPath(p, stroke(INKP, 5))

def desat_filter(k, tint=(.9, .95, 1.08)):
    """a colour filter: k of the way to grey, then a cool tint (39's re-grade)"""
    a = 1 - k; l = (.3 * k, .59 * k, .11 * k)
    m = []
    for i, tt in enumerate(tint):
        row = [l[0] * tt, l[1] * tt, l[2] * tt, 0, 0]; row[i] += a * tt; m += row
    m += [0, 0, 0, 1, 0]
    return skia.ColorFilters.Matrix(m)

# ====================================================================== cameras (world: pit axis = y, floor y 0, rim y D=9, radius R=3;
# the far wall is +z, the sun comes from behind the default cameras (-z) and lights the far wall)
def cam(pos, target, f, cx=W / 2, cy=H / 2):
    """any camera: position, the point it looks at, focal length in px"""
    return Cam(pos, target, f, cx, cy)
def cam_elev(pos, deg, f, cy=H / 2, yaw=0.0):
    """a camera at pos looking deg degrees up (negative = down), turned yaw degrees (0 = toward +z)"""
    return P6.elev_cam(pos, deg, f, cy, yaw)
def cam_floor(x=0.0, h=1.25, back=-2.45, tilt=17, f=700, yaw=0.0, cy=H * .5):
    """FLOOR VIEW (pit_v6 frame 1): from the mud near the back wall, the far wall rising, the opening at the top"""
    return P6.elev_cam((x, h, back), tilt, f, cy, yaw)
def cam_lookup(x=0.0, h=1.0, back=-2.6, tilt=42, f=1100, yaw=0.0, cy=H * .5):
    """LOOK UP FROM THE FLOOR (pit_v6 frame 2): against the near wall, so the far rim is a U with the crowd on it"""
    return P6.elev_cam((x, h, back), tilt, f, cy, yaw)
def cam_topdown(h=D + 7.5, back=-3.3, f=1180, cy=H * .44, target=(0, 0, .9)):
    """TOP-DOWN (pit_v6 frame 3): over the rim, looking down the shaft to the floor"""
    return Cam((0, h, back), target, f, cy=cy)
def cam_rim_outside(th=math.pi, dist=R + 2.2, h=D + 1.0, look=(0, D + .2, None), f=900, cy=H * .5):
    """RIM FROM OUTSIDE: standing on the forest floor beyond the rim at angle th (pi = the sun side, -z), looking across the opening
    to the far rim. look: the point looked at (None z = the far rim)."""
    p = np.array([dist * math.sin(th), h, dist * math.cos(th)])
    far = wallp(th + math.pi, look[1], R)
    tgt = np.array([look[0] if look[0] is not None else far[0], look[1], look[2] if look[2] is not None else far[2]])
    return Cam(p, tgt, f, cy=cy)
def cam_under_lip(th=0.0, h=D - 1.4, inset=1.3, tilt=24, f=1500, cy=H * .5):
    """JUST BELOW THE LIP: inside the shaft near the top, facing the wall at angle th and looking up at its rim (close crowd shots)"""
    p = np.array([(R - inset) * math.sin(th + math.pi), h, (R - inset) * math.cos(th + math.pi)])
    yaw = math.degrees(th)
    return P6.elev_cam(p, tilt, f, cy, yaw)

def rim_point(th, inside=True):
    """where a crowd frog's feet go: on the lip's front edge seen from inside, on the turf just outside seen from above"""
    return wallp(th, D + .05, R - P6.LIP_IN) if inside else wallp(th, D, R + .28)
def rim_th_at_x(cm, x, th0=-1.6, th1=1.6, inside=True):
    """the rim angle whose foot point lands at screen x (spread a crowd evenly in screen, at true world scale)"""
    ts = np.linspace(th0, th1, 400); xs = []
    for t in ts:
        p = cm.P(rim_point(t, inside)); xs.append(p[0] if p else np.nan)
    xs = np.array(xs); ok = ~np.isnan(xs)
    o = np.argsort(xs[ok]); return float(np.interp(x, xs[ok][o], ts[ok][o]))

# ====================================================================== the pit: canonical dressing (one pit for every shot, world placed)
STONES = ((-.95, 5.6, .42, 1), (.62, 3.3, .5, 2), (1.05, 6.6, .38, 3), (-.35, 2.1, .3, 4), (.2, 7.3, .32, 5), (2.2, 4.5, .45, 6),
          (-2.4, 6.2, .4, 7), (3.0, 2.8, .35, 8), (-2.0, 1.6, .3, 9), (2.7, 7.6, .3, 10), (-1.5, 3.6, .34, 11))
ROOTS = ((-.85, 2.2, 1), (-.25, 3.0, 2), (.45, 1.6, 3), (1.1, 2.6, 4), (2.3, 2.0, 5), (-2.2, 2.6, 6), (3.0, 1.8, 7), (-1.6, 1.4, 8))
PUDDLE = (.25, 1.05, .95, .45)
LEAVES = ((-1.6, 1.6, .4, "#d8842c"), (1.7, .9, -.7, "#c0602a"), (-.4, 2.3, 1.2, "#d6a83a"), (1.2, 2.2, .2, "#9a5a2a"), (-1.2, -.9, .9, "#c8782c"),
          (1.5, -1.3, -.3, "#d6a83a"))
PEBBLES = ((-2.0, 1.2, .14), (1.9, 1.7, .12), (.9, 2.5, .1), (-1.7, -1.1, .12), (2.1, -.6, .1))
BRIDGE = ((-R - .3, D + .05, 1.5), (R + .3, D + .05, 2.1), 1.2, .42)
WORM = (.62, 4.4)                  # the worm hole (shot 6): angle, height

def dress_wall(c, sc, worm=True):
    for th, y, r, sd in STONES: P6.on_wall(c, sc, th, y, r * 2, lambda k, sd=sd: V5.stone(k, 0, 0, 50, sd))
    P6.on_wall(c, sc, .32, 5.0, .45, lambda k: V5.snail(k, 0, 0, 50))
    P6.on_wall(c, sc, -.55, 4.1, .4, lambda k: V5.acorn(k, 0, 0, 50, -20))
    for th, y, sz, a in ((-.12, 2.7, 1.1, -8), (.78, 2.2, .9, 12), (2.5, 3.0, 1.0, 8), (-2.6, 2.4, .9, -10)):
        P6.on_wall(c, sc, th, y, sz, lambda k, a=a: V5.claw_marks(k, 0, 0, 100, a))
    for th, sd in ((-1.08, 5), (2.0, 6), (-2.7, 7)): P6.on_wall(c, sc, th, .05, .75, lambda k, sd=sd: V5.mushrooms(k, 0, 0, 60, sd))
    if worm:
        P6.on_wall(c, sc, WORM[0], WORM[1], .34, lambda k: (k.drawOval(skia.Rect.MakeLTRB(-50, -32, 50, 32), fill("#1e1418")),
                                                             k.drawOval(skia.Rect.MakeLTRB(-50, -32, 50, 32), stroke(INKP, 7))))
    trick = [wallp(.98 + .02 * math.sin(t * 9), 2.6 - t * 2.6, R - .02) for t in np.linspace(0, 1, 30)]
    for run in sc.runs(trick, .3):
        pth = V5.poly(run, close=False)
        c.drawPath(pth, stroke(INKP, 11)); c.drawPath(pth, stroke("#7eb0d8", 6)); c.drawPath(pth, stroke(skia.Color(235, 248, 255, 230), 2))
    for th, L, sd in ROOTS: P6.hang_root(c, sc, th, L, sd)

def dress_floor(c, sc):
    P6.floor_items(c, sc, PUDDLE, LEAVES, PEBBLES)

def ground_ring(c, cm, seed=61):
    """from above or outside: leaf litter on the forest floor, the moss band round the rim, ferns, mushrooms"""
    rnd = random.Random(seed)
    for i in range(110):
        x, z = rnd.uniform(-12, 12), rnd.uniform(-12, 14)
        if x * x + z * z < (R + .5) ** 2: continue
        P = np.array([x, D, z]); p = cm.P(P)
        if p is None or not (-40 < p[0] < W + 40 and -40 < p[1] < H + 40): continue
        sz = cm.scale(P) * .28
        if sz > 160: continue
        V5.falling_leaf(c, p[0], p[1], rnd.uniform(0, 360), sz, rnd.choice(["#c8782c", "#a85a2a", "#c89a3a", "#7a8a30"]), streak=False)
    ring = [cm.P(wallp(t, D, R)) for t in np.linspace(-math.pi, math.pi, 300)]
    run = [p for p in ring if p is not None]
    if len(run) > 2: c.drawPath(V5.poly(run, close=False), stroke(INKP, 6))
    P6.moss_band(c, cm, -math.pi, math.pi, D + .05, R + .16, seed, grass=True, lean=.35, maxs=260)
    for t, ang in ((-2.3, -100), (2.0, -60), (-1.0, -150), (2.8, 20)):
        P = wallp(t, D, R + .35); p = cm.P(P)
        if p: V5.fern(c, p[0], p[1], ang, min(260, cm.scale(P) * 1.6), int(t * 10))
    P = wallp(2.4, D, R + .6); m = cm.P(P)
    if m: V5.mushrooms(c, m[0], m[1], min(80, cm.scale(P) * .4), 56)

# ====================================================================== kept images
_MEM = {}
def _key(*parts): return hashlib.sha1(repr((VER, SRC) + parts).encode()).hexdigest()[:20]
def _to_arr(img): return img.toarray(colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
def _from_arr(a): return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
def _disk(key, names, make):
    """kept images on disk: make() -> {name: skia.Image}"""
    os.makedirs(CACHE, exist_ok=True)
    paths = {n: os.path.join(CACHE, "%s_%s.png" % (key, n)) for n in names}
    if all(os.path.exists(p) for p in paths.values()):
        try: return {n: _from_arr(cv2.imread(p, cv2.IMREAD_UNCHANGED)) for n, p in paths.items()}
        except Exception: pass
    ims = make()
    for n, p in paths.items():
        tmp = p + ".%d.tmp.png" % os.getpid(); cv2.imwrite(tmp, _to_arr(ims[n])); os.replace(tmp, p)
    return ims

class Plate:
    """a kept pit picture for one camera and hour: back (opaque), front (the lip and the bridge, transparent), sky (the opening's mask)"""
    def __init__(self, cm, ims, inside):
        self.cam, self.back, self.front, self.skymask, self.inside = cm, ims["back"], ims.get("front"), ims.get("sky"), inside
    def draw_back(self, c): c.drawImage(self.back, 0, 0)
    def draw_front(self, c):
        if self.front is not None: c.drawImage(self.front, 0, 0)

def _cam_sig(cm): return (tuple(np.round(cm.p, 4)), tuple(np.round(cm.M.ravel(), 5)), round(cm.f, 3), round(cm.cx, 2), round(cm.cy, 2))

def pit_plate(cm, sun=None, inside=None, sun_xy=(640, 170), clouds=((260, 120, 300, 11), (860, 210, 240, 12)), lip=True, bridge=True,
              worm=True, extra=None, tag=""):
    """the pit seen by camera cm at the hour `sun` -> Plate (kept on disk).
    inside: the camera is in the shaft (default: below the rim). lip: draw the soil lip ring (front layer). bridge: the root bridge.
    extra(c, scene, cam): an optional dressing function drawn on the back layer (its source is part of the key)."""
    if sun is not None or not TOD: set_time(sun)
    T = dict(TOD)
    if inside is None: inside = cm.p[1] < D and math.hypot(cm.p[0], cm.p[2]) < R
    ex = inspect.getsource(extra) if extra else ""
    key = _key("plate", _cam_sig(cm), T["name"], inside, sun_xy, clouds, lip, bridge, worm, ex, tag)
    mem = _MEM.get(key)
    if mem: return mem
    def make():
        set_time(T["sun"])
        if inside:
            S, c, sc, kind = P6.base_surface(cm, skyargs=None, puddle=PUDDLE)
            skyS = skia.Surface(W, H); sky(skyS.getCanvas(), sun_xy, 0, H, clouds)
            m = (kind == 0)
            out = S.makeImageSnapshot().toarray().copy(); sk = skyS.makeImageSnapshot().toarray()
            out[m] = sk[m]
            S = skia.Surface(W, H); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(out, colorType=skia.kBGRA_8888_ColorType), 0, 0)
        else:
            with np.errstate(all="ignore"): S, c, sc, kind = P6.base_surface(cm, outside=True, puddle=PUDDLE)
            m = (kind == 0)
            if m.any():
                skyS = skia.Surface(W, H); sky(skyS.getCanvas(), sun_xy, 0, H, clouds)
                out = S.makeImageSnapshot().toarray().copy(); sk = skyS.makeImageSnapshot().toarray(); out[m] = sk[m]
                S = skia.Surface(W, H); c = S.getCanvas(); c.drawImage(skia.Image.fromarray(out, colorType=skia.kBGRA_8888_ColorType), 0, 0)
        P6.strata_ink(c, sc)
        dress_wall(c, sc, worm)
        dress_floor(c, sc)
        P6.glints(c, sc, 3)
        if not inside: ground_ring(c, cm)
        if extra: extra(c, sc, cm)
        F = skia.Surface(W, H); fc = F.getCanvas(); fc.clear(skia.Color(0, 0, 0, 0))
        if inside and lip: P6.lip_ring(fc, cm, grass=True)
        if bridge:
            a, b, lift, w = BRIDGE
            P6.bridge3d(fc if inside else c, cm, a, b, lift, w)
        msk = np.zeros((H, W, 4), np.uint8); msk[..., 3] = (m * 255).astype(np.uint8); msk[..., :3] = 255
        return {"back": S.makeImageSnapshot(), "front": F.makeImageSnapshot(), "sky": _from_arr(msk)}
    ims = _disk(key, ("back", "front", "sky"), make)
    pl = Plate(cm, ims, inside); _MEM[key] = pl
    return pl

# ====================================================================== frogs: kept, lit sprites
class Sprite:
    """a trimmed frog picture; (ax, ay) = its ground point inside the image; info = frog2d's info relative to the ground point"""
    def __init__(self, img, ax, ay, info, s):
        self.img, self.ax, self.ay, self.info, self.s = img, ax, ay, info, s
    def at(self, x, y):
        """the info moved to a frog placed with its ground point at (x, y): head, head_r, eyes [((x, y), r)], mouth ..."""
        i = self.info; dx, dy = x, y
        out = dict(i)
        if "head" in i: out["head"] = (i["head"][0] + dx, i["head"][1] + dy)
        if "eyes" in i: out["eyes"] = [((e[0] + dx, e[1] + dy), r) for e, r in i["eyes"]]
        if "sac_c" in i: out["sac_c"] = (i["sac_c"][0] + dx, i["sac_c"][1] + dy, i["sac_c"][2])
        return out

def _q(v, st): return None if v is None else round(float(v) / st) * st
def _qface(f):
    if isinstance(f, str): f = face_of(f)
    f = dict(f)
    for k, st in (("lid", .05), ("tilt", 2), ("low", .05), ("open", .05), ("corners", .05)):
        if f.get(k) is not None: f[k] = _q(f[k], st)
    if "look" in f: f["look"] = (_q(f["look"][0], .05), _q(f["look"][1], .05))
    return f

def frog_sprite(kind, s, pose="sit", yaw=0.0, pitch=0.0, roll=0.0, face="calm", sac=0.0, lit=True, cool=None, rim=None, rim_a=None,
                desat=None, seed=None):
    """a kept frog sprite drawn at s px per model unit (head about 1.1 s wide; c1 1.45 s). lit: the hour's flat cool tint and the
    hard warm rim on the top edges (TOD); False = the plain cel frog. face: a FACES name or a dict (see face_of / beat_face)."""
    f = _qface(face)
    s = round(float(s) * 2) / 2; yaw, pitch, roll = _q(yaw, 1), _q(pitch, 1), _q(roll, 1); sac = _q(sac, .05)
    T = TOD
    cool = T["tint_a"] if cool is None else cool; rim = T["rim"] if rim is None else rim; rim_a = T["rim_a"] if rim_a is None else rim_a
    desat = T["desat"] if desat is None else desat
    key = ("frog", kind, s, pose, yaw, pitch, roll, sorted(f.items()), sac, lit, cool, tuple(rim), rim_a, T["tint"], desat, seed)
    k = _key(*key)
    if k in _MEM: return _MEM[k]
    w = int(s * 5.2 + 80); h = int(s * 5.0 + 80); gx, gy = w / 2, h * .74
    S = skia.Surface(w, h); c = S.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
    info = G.draw_frog(c, gx, gy, s, kind, pose, yaw=yaw, pitch=pitch, roll=roll, face=f, sac=sac, seed=seed)
    img = S.makeImageSnapshot()
    if lit:
        L = skia.Surface(w, h); k2 = L.getCanvas(); k2.clear(skia.Color(0, 0, 0, 0)); k2.drawImage(img, 0, 0)
        k2.drawPaint(skia.Paint(Color=skia.Color(*T["tint"], int(cool)), BlendMode=skia.BlendMode.kSrcATop))
        tinted = L.makeImageSnapshot()
        O = skia.Surface(w, h); oc = O.getCanvas(); oc.clear(skia.Color(0, 0, 0, 0))
        p = skia.Paint()
        if desat: p.setColorFilter(desat_filter(desat))
        oc.saveLayer(None, p)
        oc.drawImage(img, 0, 0); oc.drawImage(tinted, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kMultiply))
        Rr = skia.Surface(w, h); rk = Rr.getCanvas(); rk.clear(skia.Color(0, 0, 0, 0))
        rk.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*rim), skia.BlendMode.kSrcIn)))
        rk.drawImage(img, 0, max(3.0, s * .025), skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstOut))
        pr = skia.Paint(); pr.setAlphaf(rim_a / 255); oc.drawImage(Rr.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), pr)
        oc.restore()
        img = O.makeImageSnapshot()
    a = img.toarray()[..., 3]
    ys = np.where(a.max(1) > 0)[0]; xs = np.where(a.max(0) > 0)[0]
    if len(ys) == 0: x0, y0, x1, y1 = 0, 0, 1, 1
    else: x0, y0, x1, y1 = max(0, xs[0] - 2), max(0, ys[0] - 2), min(w, xs[-1] + 3), min(h, ys[-1] + 3)
    sub = img.makeSubset(skia.IRect.MakeLTRB(int(x0), int(y0), int(x1), int(y1)))
    if sub is None: sub = img; x0 = y0 = 0
    rel = dict(info)
    rel["head"] = (info["head"][0] - gx, info["head"][1] - gy)
    rel["eyes"] = [((e[0] - gx, e[1] - gy), r) for e, r in info.get("eyes", [])]
    for kk in ("mouth",):
        if kk in info and isinstance(info[kk], (tuple, list)) and len(info[kk]) == 2 and all(isinstance(v, (int, float)) for v in info[kk]):
            rel[kk] = (info[kk][0] - gx, info[kk][1] - gy)
    rel.pop("sac_at", None)
    if "sac_c" in info: rel["sac_c"] = (info["sac_c"][0] - gx, info["sac_c"][1] - gy, info["sac_c"][2])
    sp = Sprite(sub.withDefaultMipmaps() if hasattr(sub, "withDefaultMipmaps") else sub, gx - x0, gy - y0, rel, s)
    _MEM[k] = sp
    return sp

def put(c, sp, x, y, alpha=1.0, scale=1.0, flip=False):
    """place a sprite with its ground point at (x, y) (sub-pixel, linear filtering)"""
    c.save(); c.translate(x, y)
    if scale != 1.0 or flip: c.scale(-scale if flip else scale, scale)
    p = skia.Paint(AntiAlias=True)
    if alpha < 1: p.setAlphaf(max(0.0, alpha))
    c.drawImage(sp.img, -sp.ax, -sp.ay, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()

def draw(c, x, y, s, kind="frog2", **kw):
    """one-call: frog_sprite(kind, s, **kw) placed at (x, y); returns the sprite (sp.at(x, y) for the screen info)"""
    sp = frog_sprite(kind, s, **kw); put(c, sp, x, y); return sp

def orient(cm, P, facing):
    """yaw / pitch / roll for a frog standing at world point P, facing the world direction `facing` (horizontal), seen by camera cm"""
    v = cm.p - np.asarray(P, float); v /= np.linalg.norm(v)
    F = np.array([facing[0], 0, facing[2]], float); F /= np.linalg.norm(F)
    pitch = math.degrees(math.asin(max(-1, min(1, v[1]))))
    vh = np.array([v[0], 0, v[2]]); n = np.linalg.norm(vh)
    vh = vh / n if n > 1e-6 else -cm.M[2] * np.array([1, 0, 1])
    rt = cm.M[0] * np.array([1, 0, 1]); rt /= max(1e-6, np.linalg.norm(rt))
    yaw = math.degrees(math.atan2(float(F @ rt), float(F @ vh)))
    a = cm.P(P); b = cm.P(np.asarray(P, float) + np.array([0, .3, 0]))
    roll = math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1]))) if (a and b) else 0.0
    return yaw, pitch, roll

def shadow_on_floor(c, cm, x, z, r=.75, k=140):
    sh = cm.poly([np.array([x + r * math.cos(t), .005, z + r * .67 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 40)])
    if sh: c.drawPath(sh, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 16, k)))

def on_floor(c, cm, x, z, kind="frog2", face="calm", yaw=None, pitch=None, roll=None, k=FROG_K, pose="sit", sac=0.0, turn=0.0, dx=0.0, dy=0.0,
             shadow=True, **kw):
    """a frog sitting on the pit floor at world (x, z), true scale. yaw/pitch/roll default to facing the camera (turn: degrees off it)
    -> (sprite, x, y) with (x, y) its screen ground point"""
    P = np.array([x, 0, z]); p = cm.P(P)
    if p is None: return None, 0, 0
    s = cm.scale(P) * k * SIZE.get(kind, 1.0)
    if yaw is None or pitch is None or roll is None:
        tc = cm.p - P; tc[1] = 0; yy, pp, rr = orient(cm, P, tc)
        yaw = yy + turn if yaw is None else yaw; pitch = pp if pitch is None else pitch; roll = rr if roll is None else roll
    if shadow: shadow_on_floor(c, cm, x, z, .75 * k / FROG_K * SIZE.get(kind, 1.0))
    sp = frog_sprite(kind, s, pose=pose, yaw=yaw, pitch=pitch, roll=roll, face=face, sac=sac, **kw)
    put(c, sp, p[0] + dx, p[1] + dy)
    return sp, p[0] + dx, p[1] + dy

# ====================================================================== the crowd on the rim
def _rim_screen(cm, inside=True, th0=-1.7, th1=1.7):
    pts = [cm.P(rim_point(t, inside)) for t in np.linspace(th0, th1, 300)]
    pts = [p for p in pts if p is not None]
    rx = np.array([p[0] for p in pts]); ry = np.array([p[1] for p in pts]); o = np.argsort(rx)
    return rx[o], ry[o]

def crowd(c, plate, members, k=FROG_K * 1.25, pitch_k=.5, pitch_min=-35, grips="auto"):
    """draw the crowd on the rim of an INSIDE plate, then the plate's front (lip) layer, then the heads that lean over it.
    members: dicts with kind, th (rim angle; or x = screen x on the rim), face, sac (0..), up (0 = still below the rim .. 1 = popped up),
             yaw/pitch/roll (defaults: facing the pit centre, pitch scaled by pitch_k), dx, dy (px), k (scale factor), s (px per unit, overrides
             true scale for a close shot), pose ("lean"), grips (hands on the lip; default only for small frogs)
    -> list of (member, sprite, x, y). Call plate.draw_back(c) first (and anything else behind the crowd)."""
    cm = plate.cam; out = []
    rx, ry = _rim_screen(cm, plate.inside)
    for m in members:
        th = m.get("th")
        if th is None: th = rim_th_at_x(cm, m["x"], inside=plate.inside)
        P = rim_point(th, plate.inside); p = cm.P(P)
        if p is None: continue
        kind = m["kind"]; s = m["s"] if m.get("s") else cm.scale(P) * m.get("k", 1.0) * k * SIZE.get(kind, 1.0)
        yaw, pitch, roll = orient(cm, P, -np.array([math.sin(th), 0, math.cos(th)]))
        pitch = max(pitch_min, pitch * pitch_k)
        yaw = m.get("yaw", yaw * .6); pitch = m.get("pitch", pitch); roll = m.get("roll", roll * .5 if plate.inside else roll)
        sp = frog_sprite(kind, s, pose=m.get("pose", "lean"), yaw=yaw, pitch=pitch, roll=roll, face=m.get("face", "calm"), sac=m.get("sac", 0.0))
        up = float(m.get("up", 1.0))
        hh = sp.s * 2.2
        x = p[0] + m.get("dx", 0.0); y = p[1] + sp.s * .12 + m.get("dy", 0.0) + (1 - up) * hh
        out.append((m, sp, x, y, up))
    # bodies: only where the sky is (behind the rim), so a frog still rising stays hidden behind the lip
    for m, sp, x, y, up in out:
        if plate.skymask is not None and up < .999:
            c.saveLayer(); put(c, sp, x, y); c.drawImage(plate.skymask, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.restore()
        else:
            put(c, sp, x, y)
    plate.draw_front(c)
    for m, sp, x, y, up in out:
        if up < .8: continue
        inf = sp.at(x, y); hx, hy = inf["head"]; hr = inf["head_r"]
        heads = skia.Path(); heads.addOval(skia.Rect.MakeXYWH(hx - hr * 1.02, hy - hr * 1.3, hr * 2.04, hr * 2.0))
        for (ex, ey), er in inf["eyes"]: heads.addCircle(ex, ey, er * 1.3)
        if "sac_c" in inf: heads.addCircle(inf["sac_c"][0], inf["sac_c"][1], inf["sac_c"][2] * 1.08)
        c.save(); c.clipPath(heads, doAntiAlias=True); put(c, sp, x, y); c.restore()
        if m.get("grips", grips if grips != "auto" else sp.s < 110):
            rimy = lambda xx: float(np.interp(xx, rx, ry))
            for sd in (-1, 1):
                gx = hx + sd * hr * .95; V5.grip(c, gx, rimy(gx) - sp.s * .02, sp.s, m["kind"], sd)
    return out

def on_rim_outside(c, cm, th, kind="c1", face="calm", k=FROG_K * 1.25, look_in=True, pose="lean", sac=0.0, dx=0.0, dy=0.0, **kw):
    """a crowd frog on the turf just outside the rim, for cameras above or outside the pit (faces the pit centre by default)"""
    P = rim_point(th, False); p = cm.P(P)
    if p is None: return None
    s = cm.scale(P) * k * SIZE.get(kind, 1.0)
    fac = -np.array([math.sin(th), 0, math.cos(th)]) if look_in else (cm.p - P)
    yaw, pitch, roll = orient(cm, P, fac)
    yaw = kw.pop("yaw", yaw); pitch = kw.pop("pitch", pitch); roll = kw.pop("roll", roll)
    sp = frog_sprite(kind, s, pose=pose, yaw=yaw, pitch=pitch, roll=roll, face=face, sac=sac, **kw)
    put(c, sp, p[0] + dx, p[1] + dy); return sp, p[0] + dx, p[1] + dy

# ====================================================================== beats -> faces
def beat_face(base, a=None, **over):
    """a face from a FACES name (or dict) driven by a beats actor dict a: mouth (talk/open/o/shut), jaw (0..1 mouth open),
    lids (0 open .. 1 shut), blink (bool), eyes (look name: up/down/left/right/centre) -> face dict"""
    f = face_of(base) if isinstance(base, str) else dict(base)
    a = a or {}
    m = a.get("mouth")
    if m in ("talk", "open"): f["mouth"] = "open"; f["open"] = .45 if m == "talk" else .75
    elif m == "o": f["mouth"] = "o"; f["open"] = .5
    elif m in ("shut", "closed"): f["open"] = 0; f["mouth"] = "line" if f.get("mouth") in ("open", "o", "grit") else f.get("mouth")
    if a.get("jaw") is not None and f.get("mouth") in ("open", "o", "grit"): f["open"] = float(a["jaw"])
    if a.get("lids") is not None: f["lid"] = float(a["lids"])
    if a.get("blink"): f["blink"] = True
    e = a.get("eyes")
    if isinstance(e, str):
        f["look"] = {"up": (0, .9), "down": (0, -.9), "left": (-.8, 0), "right": (.8, 0), "centre": (0, 0), "center": (0, 0)}.get(e, f.get("look", (0, 0)))
    f.update(over)
    return f

# ====================================================================== the forest floor (non-pit shots), the same finish
def forest_floor(c, sun=None, horizon=820, sun_xy=(640, 330), seed=1, clouds=((240, 200, 300, 3), (860, 140, 230, 4)), trunks=True, near=True,
                 pit_at=None):
    """the forest floor at frog height: the sky of the hour, inked trunks in two depths with warm rims, fern and bracken banks,
    a turf ground with leaf litter and stones, light pooled toward the sun. pit_at=(x, y, w): an inked pit mouth in the ground."""
    if sun is not None: set_time(sun)
    T = TOD; rnd = random.Random(seed)
    sky(c, sun_xy, 0, horizon + 40, clouds)
    if trunks:
        for depth, n, col, sh, wk in ((0, 7, "#6a4a5e", "#4e3650", .55), (1, 5, "#5a3a36", "#3a2630", 1.0)):
            for i in range(n):
                x = rnd.uniform(-60, W + 60); w = rnd.uniform(60, 120) * wk
                if abs(x - sun_xy[0]) < 90 + w and depth == 1: x += 260
                top = -20; bot = horizon + 30 + depth * 40
                path = skia.Path(); path.moveTo(x - w / 2, bot); path.cubicTo(x - w * .42, (top + bot) / 2, x - w * .36, top + 200, x - w * .34, top)
                path.lineTo(x + w * .34, top); path.cubicTo(x + w * .36, top + 200, x + w * .42, (top + bot) / 2, x + w / 2, bot); path.close()
                c.drawPath(path, fill(col))
                c.save(); c.clipPath(path, doAntiAlias=True)
                sd = 1 if x < sun_xy[0] else -1
                c.drawRect(skia.Rect.MakeLTRB(x - sd * w * .1 - (w if sd > 0 else 0), top, x - sd * w * .1 + (0 if sd > 0 else w), bot), fill(sh))
                c.drawRect(skia.Rect.MakeLTRB(x + sd * w * .38 - 6, top, x + sd * w * .38 + 6, bot), fill(_tohex([v / 255 for v in T["rim"]]), 200))
                c.restore(); c.drawPath(path, stroke(INKP, 5))
    # ground: turf band with a warm pool toward the sun
    g = skia.Path(); g.moveTo(-20, horizon)
    for xx in np.linspace(-20, W + 20, 40): g.lineTo(xx, horizon + 14 * math.sin(xx * .012 + seed))
    g.lineTo(W + 20, H + 20); g.lineTo(-20, H + 20); g.close()
    c.drawPath(g, V5.shp(_lin((0, horizon), (0, H), ["#7a8a3a", "#5a6a2e", "#3e4a26"], [0, .4, 1])))
    c.drawPath(g, V5.shp(V5.rad((sun_xy[0], horizon + 80), 700, [skia.Color(255, 200, 110, 110), skia.Color(255, 180, 100, 0)])))
    c.drawPath(g, stroke(INKP, 5))
    if pit_at:
        px, py, pw = pit_at
        hole = ell_path(px, py, pw / 2, pw * .16, 0); c.drawPath(hole, fill("#1e1418"))
        c.save(); c.clipPath(hole, doAntiAlias=True); c.drawOval(skia.Rect.MakeLTRB(px - pw / 2, py - pw * .16, px + pw / 2, py + pw * .1), fill("#5a3a2a")); c.restore()
        c.drawPath(hole, stroke(INKP, 6))
        cm_ = None
        for i in range(int(pw / 18)):
            a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(.97, 1.08)
            x0, y0 = px + math.cos(a) * pw / 2 * r, py + math.sin(a) * pw * .16 * r; rr = rnd.uniform(8, 18) * pw / 500
            c.drawOval(skia.Rect.MakeXYWH(x0 - rr, y0 - rr * .6, 2 * rr, 1.2 * rr), fill(rnd.choice(P6.MOSS[1:3])))
    # banks of fern and bracken along the horizon, litter and stones on the ground
    for i in range(9):
        x = rnd.uniform(0, W); V5.fern(c, x, horizon + rnd.uniform(10, 60), rnd.uniform(-130, -50), rnd.uniform(160, 260), seed * 10 + i)
    for i in range(46):
        x = rnd.uniform(-20, W + 20); y = horizon + 60 + (H - horizon) * rnd.random() ** 1.3
        if pit_at and abs(x - pit_at[0]) < pit_at[2] * .6 and abs(y - pit_at[1]) < pit_at[2] * .25: continue
        L = 14 + (y - horizon) * .07
        V5.falling_leaf(c, x, y, rnd.uniform(0, 360), L, rnd.choice(["#c8782c", "#a85a2a", "#c89a3a", "#7a8a30"]), streak=False)
    if near:
        for i in range(4):
            x = rnd.uniform(40, W - 40); y = horizon + rnd.uniform(240, 700); V5.stone(c, x, y, rnd.uniform(24, 46), seed + i)
        V5.mushrooms(c, rnd.uniform(80, 300), horizon + rnd.uniform(150, 350), 60, seed + 9)

# ====================================================================== helpers for shot modules
def finish_cold(c, k=.55):
    """39's re-grade over everything drawn so far is better done with a saveLayer(desat_filter) around the drawing; this is the paint"""
    p = skia.Paint(); p.setColorFilter(desat_filter(k)); return p

def bloom(c, x, y, r=700, a=170):
    """41's stadium sun bloom (screen blend)"""
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen,
                                     Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [skia.Color(255, 230, 160, a), skia.Color(255, 200, 120, a // 3), skia.Color(255, 200, 120, 0)], [0, .4, 1])))

def sac_of(v, kind=""):
    """the beats' sac channel -> frog2d sac: 1 = the shout sac (about half the head), 2 = a balloon wider than the head,
    C4 2.6 = bigger than his whole body"""
    if v is None: return 0.0
    v = float(v)
    if v <= 1: return max(0.0, v)
    return 1 + (v - 1) * (2.8 if kind == "c4" else 1.9)

def cheer_arms(c, sp, x, y, kind, phase=0.0, ticks=True, reach=1.0):
    """front arms thrown up over the lip (a cheer): tube arms from the shoulders, round palms with finger pads, a few motion ticks.
    sp placed at (x, y); phase -1..1 swings the hands a little (alternate it on twos)"""
    P = SP[kind]; inf = sp.at(x, y); hx, hy = inf["head"]; hr = inf["head_r"]
    w = hr * .24; lw = max(3.0, sp.s * .017)
    for sd in (-1, 1):
        sh = (hx + sd * hr * .85, hy + hr * .75)
        el = (hx + sd * hr * 1.38, hy + hr * .35)
        hd = (hx + sd * hr * (1.28 + .08 * phase * sd), hy - hr * (.55 * reach + .1 * phase * sd))
        pth = skia.Path(); pth.moveTo(*sh); pth.quadTo(el[0], el[1], hd[0], hd[1])
        c.drawPath(pth, stroke(INKP, w + 2 * lw))
        c.drawPath(pth, stroke(P["skin"], w))
        sh2 = skia.Path(pth); sh2.offset(sd * w * .22, w * .12)
        c.drawPath(sh2, stroke(P["shade"], w * .38))
        pr = w * .62
        for i in range(4):
            a = math.radians(-90 + sd * (-50 + i * 33)); fx, fy = hd[0] + math.cos(a) * pr * 1.25, hd[1] + math.sin(a) * pr * 1.25
            c.drawLine(hd[0], hd[1], fx, fy, stroke(INKP, pr * .55 + lw * 1.6)); c.drawLine(hd[0], hd[1], fx, fy, stroke(P["toe"], pr * .55))
            c.drawCircle(fx, fy, pr * .42, fill(P["toe"])); c.drawCircle(fx, fy, pr * .42, stroke(INKP, lw * .7))
        c.drawCircle(hd[0], hd[1], pr, fill(P["toe"])); c.drawCircle(hd[0] + sd * pr * .2, hd[1] + pr * .25, pr * .55, fill(P["toe_sh"]))
        c.drawCircle(hd[0], hd[1], pr, stroke(INKP, lw))
        if ticks:
            for k in range(3):
                a = math.radians(-90 + sd * (25 + k * 28)); r0, r1 = pr * 2.3, pr * 3.2
                c.drawLine(hd[0] + math.cos(a) * r0, hd[1] + math.sin(a) * r0, hd[0] + math.cos(a) * r1, hd[1] + math.sin(a) * r1, stroke(INKP, lw * .9))

FACES_EXTRA = {
    "cheer_arcs": dict(lid=1.0, tilt=-14, low=.4, look=(0, 0), mouth="open", open=1.0, corners=1.0),        # happy closed-eye arcs, huge D-mouth
    "cheer_wide": dict(lid=0.0, tilt=-16, low=.25, look=(0, -.2), mouth="open", open=1.0, corners=1.0),     # wide bright eyes, huge D-mouth
}
FACES.update(FACES_EXTRA)

def hero_up(c, x=560, eye_y=1640, s=640, kind="frog2", yaw=-24, pitch=-18, face=None):
    """frog 2's head and eyes big at the bottom of a rim shot, three-quarter, looking UP at them (pit_v6 frame 2), bottom-cropped"""
    f = face if face is not None else face_of("look_up", look=(-.1, 1.0))
    sp = frog_sprite(kind, s, yaw=yaw, pitch=pitch, face=f)
    ey = np.mean([e[1] for e, r in sp.info["eyes"]]) if sp.info.get("eyes") else -s * 1.3
    put(c, sp, x, eye_y - ey); return sp
