"""shots_B.py - Artist B: two_frogs shots 12-21 and 25-29 (the pit floor and wall: frog 1 gives up, frog 2 keeps going,
the escape).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_B: the pit sets; frogs_cast: A's frogs, read
only), finished with the shot-18 light pass (low sun behind the west rim: glow, rays, haze, rim) and the shot's FIXED grade
(black point <= .05, total gamma .45-2.6, measured on the shot's first state, frog saturation restored), and kept in
build/cache_B/. Per frame a shot only places kept images inside the camera (scenelib.camera + a slow drift) and draws the
live bits (dust in the light, bubbles, a drop, grass).
The drawing on screen comes from st["actors"][id]: 'drawing', or 'drawing_b' once the beats' blend >= .5; sub-timing
(the 16 f foot-flag, falls, nods) is clocked from the swap frame (the beats' blend crossing, else the shot list's beat).

Preview:  python3 build/render.py still <frame> <out.png>   (from video/two_frogs)
"""
import sys, os, math, contextlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, v3, unit, ease, ease_out, ease_in, lerp, YY, XX

W, H = 1080, 1920
VER = "3"


# ====================================================================== per-frame helpers
def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

def cur(st, actor, default=None):
    """the drawing on screen: drawing_b once the beats' blend passes .5, else drawing"""
    a = act(st, actor)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]

def beat_frame(st, n, default=None):
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

_SWAP = {}
def swap_frame(st, actor, name, f, fallback):
    """global frame where `actor` switched to drawing `name`: remembered from the frames rendered in this process when the
    swap was seen, else the shot list's beat frame (fallback). Deterministic: the shot list frame wins unless the beats
    moved it (then the first frame we saw the new drawing, which in a part render is the true swap)."""
    return fallback

DRIFT = {"12": (.45, -.3), "13": (-.4, .35), "14": (.5, -.2), "15": (-.45, -.25), "16": (.35, .45), "17": (-.5, -.2),
         "18": (.5, .15), "19": (-.35, .45), "20": (.5, -.2), "21": (0.0, .5), "25": (.3, -.45), "26": (-.3, .5),
         "27": (.55, 0.0), "28": (-.3, -.45), "29": (.5, -.15)}

@contextlib.contextmanager
def cam(c, st, depth=1.0):
    """the shot camera (scenelib.camera: the beats' push/pull) inside a slow drift that covers its own edges"""
    import scenelib as L
    v = DRIFT.get(str(st.get("id")))
    c.save()
    if v is not None and st.get("f0") is not None:
        n = max(1, int(st["f1"]) - int(st["f0"])); lf = float(st.get("lf", 0)); u = lf - (n - 1) / 2.0
        dx, dy = v[0] * u * depth, v[1] * u * depth
        k = 1.0 + max(abs(v[0]) * n / W, abs(v[1]) * n / H) * depth * 1.05 + .006
        c.translate(W / 2 + dx, H / 2 + dy); c.scale(k, k); c.translate(-W / 2, -H / 2)
    try:
        with L.camera(c, st):
            yield
    finally:
        c.restore()

def motes(c, f, box, *a, **k):
    return    # v3 cel look: no glowing dust

def _motes_v2(c, f, box, n=14, seed=0, col=(1.0, .86, .6), size=(5, 11), speed=(.35, .9), alpha=.75, src=None):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(*size); sp = rng.uniform(*speed)
        ang = rng.uniform(-math.pi * .9, -math.pi * .1); ph = rng.uniform(0, 6.28); wob = rng.uniform(10, 30)
        x = px + math.cos(ang) * sp * f + wob * math.sin(f / 37.0 + ph)
        y = py + math.sin(ang) * sp * f * .6 + wob * .6 * math.cos(f / 53.0 + ph)
        w_, h_ = x1 - x0, y1 - y0
        x = x0 + (x - x0) % w_; y = y0 + (y - y0) % h_
        a = alpha * (.55 + .45 * math.sin(f / 23.0 + ph * 3))
        if src is not None: a *= max(.25, 1 - math.hypot(x - src[0], y - src[1]) / 900)
        a *= max(0.0, min(1.0, min(x - x0, x1 - x, y - y0, y1 - y) / 60.0))
        if a <= .01: continue
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .6))
        c.drawCircle(x, y, r, pt)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0):
    B.put(c, item, dx, dy, alpha)

def put_k(c, item, k, px, py, dx=0.0, dy=0.0, rot=0.0, alpha=1.0, ky=1.0):
    c.save(); c.translate(px + dx, py + dy)
    if rot: c.rotate(rot)
    c.scale(k, k * ky); c.translate(-px, -py); B.put(c, item, alpha=alpha); c.restore()


# ====================================================================== bake: states -> full pictures and sprites, one grade

def kept(sid, fn, deps, **args):
    return B.kept("s%s" % sid, fn, deps=deps, ver=VER, **args)



# ====================================================================== the pit seen from its floor, looking at the wall











# ====================================================================== generic kept-state shot





# ====================================================================== SHOT 12: frog 1 in the mud looks up at the row


# ====================================================================== v3 house look: cel sets (frogs_cast kit), inked frogs, no light pass
import frogs_cast as F
INK = F.CEL_INK
def _fill(col, a=255): return F._fill(col, a)
def _stroke(col, w): return F._stroke(col, w)

def cel(fn):
    """draw fn(canvas) with the cel kit -> a Plane (premultiplied)"""
    rgb, a = F.cel_draw(fn); p = Plane(); p.rgb = (rgb * a[..., None]).astype(np.float32); p.a = a.astype(np.float32); return p

def comp(layers):
    out = np.zeros((H, W, 3), np.float32)
    for it in layers:
        p = it[0] if isinstance(it, tuple) else it
        out = p.rgb + out * (1 - p.a[..., None])
    return np.clip(out, 0, 1)

def bake(builder, jobs):
    """jobs: [(kwargs, {name: 'full' | ('plane tag', None | [tags kept in front])})]: flat cel pictures and cut-out sprites, no grade"""
    out = {}
    for kw, ex in jobs:
        layers, planes = builder(**kw)
        img = comp(layers)
        for name, spec in ex.items():
            if spec == "full": out[name] = B.rgba8(img); continue
            tag = spec[0]; front = spec[1] if len(spec) > 1 and spec[1] else ()
            a = planes[tag].a.copy()
            for t2 in front: a *= 1 - planes[t2].a
            out[name] = B.sprite_of(img, a, pad=3)
    return out

def states(sid, builder, jobs, deps=(), **_):
    return kept(sid, lambda: bake(builder, jobs), deps=(builder, bake, comp, cel) + tuple(deps), jobs=repr(jobs), look="cel3")

def frog_box_bottom(pl):
    b = B.alpha_box(pl); return b[3] if b else 1000

def contact(pl, x, y, rx, ry, k=.5):
    """the cel contact shadow under a form, drawn into plane pl"""
    q = cel(lambda c: F.contact(c, x, y, rx, ry, k))
    pl.rgb = q.rgb + pl.rgb * (1 - q.a[..., None]); pl.a = q.a + pl.a * (1 - q.a)

def over(pl, q):
    pl.rgb = q.rgb + pl.rgb * (1 - q.a[..., None]); pl.a = q.a + pl.a * (1 - q.a); return pl

def merge(*ps):
    out = Plane()
    for p in ps: over(out, p)
    return out

def ell_mask(cx, cy, rx, ry):
    d = ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2
    return np.clip((1.0 - d) * min(rx, ry) * .5 + .5, 0, 1).astype(np.float32)

def rot_plane(pl, ang, cx, cy):
    M = cv2.getRotationMatrix2D((float(cx), float(cy)), ang, 1.0)
    pl.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_LINEAR); pl.a = cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_LINEAR)
    return M

def cfrog(pl, kind, x, y, hp, vy=0.0, vp=0.0, face="calm", **kw):
    """a staged frog: head point at (x, y), head about hp px wide (A's staged_cam), cel lighting (cast_B.frog)"""
    sc = F.SPECIES[kind]["scale"]
    return B.frog(pl, kind, at=(x, y), ppu=hp / (2.44 * sc), yaw=vy, pitch=vp, anchor=(0, 1.9, 1.0), face=face, **kw)

def shout_mouth(c, x, y, w, h, corners=.22, ink=INK, lw=7):
    L = (x - w / 2, y + h * corners); R = (x + w / 2, y + h * corners)
    m = skia.Path(); m.moveTo(*L)
    m.cubicTo(x - w * .22, y - h * .2, x + w * .22, y - h * .2, *R)
    m.cubicTo(x + w * .4, y + h * .95, x + w * .2, y + h * 1.0, x, y + h * 1.0)
    m.cubicTo(x - w * .2, y + h * 1.0, x - w * .4, y + h * .95, *L); m.close()
    c.drawPath(m, _fill("#5a1a26"))
    c.save(); c.clipPath(m, doAntiAlias=True)
    c.drawOval(skia.Rect.MakeLTRB(x - w * .32, y + h * .55, x + w * .3, y + h * 1.25), _fill("#e66a7a"))
    c.drawPath(m, _stroke("#2a0c14", lw * 2.2)); c.restore()
    c.drawPath(m, _stroke(ink, lw))

# the crowd at the near rim of the opening, seen from the pit floor (A's frame c): kind, angle on the rim, head px, face, sac, view yaw
JEER = lambda o=.5: dict(face="shout", look=(0, -1), open=o, corners=.95, lid=.3, tilt=10)
SHUT = dict(face="blank", look=(0, -1), lid=.3)
RIM_SPOTS = [("c3", 140, 150, dict(face="blank", look=(0, -1), mouth="frown", corners=-.4, lid=.3), 0, 22),
             ("c4", 40, 140, JEER(.5), 0, -22), ("c5", 124, 165, dict(face="shout", look=(0, -1), open=.3, down=.3), 0, 16),
             ("c6", 58, 160, dict(face="smile", look=(0, -1), lid=.55, corners=.7, grin=.2), 0, -16),
             ("c2", 78, 150, JEER(.6), 0, -10), ("c1", 104, 200, dict(face="shout", look=(0, -1), open=0, lid=.1), .7, 8)]

def rim_crowd(geo, spots=RIM_SPOTS, scale=1.0, vp=-4, head_p=0.0, shut=False, face_all=None, clip=.985, c1_mouth=True):
    cx, cy, rx, ry = geo["cx"], geo["cy"], geo["rx"], geo["ry"]
    em = ell_mask(cx, cy, rx * clip, ry * clip); out = Plane(); c1info = None
    for k, ang, hp, fc, sac, vy in spots:
        hp = hp * scale; a = math.radians(ang)
        bx = cx + rx * math.cos(a); by = cy + ry * math.sin(a)
        fk = dict(SHUT if shut else (face_all or fc))
        pl = Plane()
        info, _, _ = cfrog(pl, k, bx, by - hp * 1.0, hp, vy, vp, sac=sac, head=(0, head_p, 0), **fk)
        M = rot_plane(pl, (ang - 90) * .3, bx, by)
        pl.a = pl.a * em; pl.rgb = pl.rgb * em[..., None]
        over(out, pl)
        if k == "c1" and info:
            x_, y_ = info["mouth"]; c1info = (M[0, 0] * x_ + M[0, 1] * y_ + M[0, 2], M[1, 0] * x_ + M[1, 1] * y_ + M[1, 2], info["hpx"])
    if c1info and c1_mouth and not shut and face_all is None:
        x, y, hpx = c1info
        mk = cel(lambda c: shout_mouth(c, x, y - hpx * .03, hpx * .78, hpx * .4, corners=.45, lw=max(4, hpx * .024)))
        mk.a *= em; mk.rgb *= em[..., None]; over(out, mk)
    return out

def pit(geo):
    """(back, lip): the pit seen from its floor, A's pit_up_cel; geo = its keyword args"""
    g = dict(geo)
    pud = g.pop("puddle", None)
    # A's pit puddle mirrors the sky's last (peach) stop and reads as a beige pill on the floor: ours mirrors blue sky
    back = cel(lambda c: (F.pit_up_cel(c, puddle=None, **g), pud and F.puddle_cel(c, *pud, sky="#a8c4dc")))
    lip = cel(lambda c: F.pit_up_cel(c, part="lip", **{k: g[k] for k in ("cx", "cy", "rx", "ry")}))
    return back, lip

def wet_stain(c, cx, cy, s, ang=0.0, col="#8a6048"):
    """the wet frog print: a soft darker-mud stain in the splat shape (body and four stubby lobes, no legs or toes, no ink),
    a light sheen line on it and three short drips"""
    p = F._oval(cx, cy, s * .5, s * .4)
    for (dx, dy, a) in ((-.55, -.35, -140), (.55, -.35, -40), (-.5, .4, 150), (.5, .4, 30)):
        a = math.radians(a + ang); x = cx + dx * s * .75 + math.cos(a) * s * .12; y = cy + dy * s * .75 + math.sin(a) * s * .12
        p = F._union(p, F._oval(x, y, s * .2, s * .14))
    p = F._union(p, F._oval(cx, cy - s * .45, s * .32, s * .24))
    c.drawPath(p, F._fill(F._shade(col, .86), 210, 6))
    for k in range(3):
        x = cx + (k - 1) * s * .28
        c.drawPath(F._smooth([(x, cy + s * .3), (x + 2, cy + s * .6), (x - 1, cy + s * (.8 + .2 * (k % 2)))], False), _stroke(F._shade(col, .86), s * .06))
    c.drawLine(cx - s * .3, cy - s * .18, cx + s * .05, cy - s * .3, _stroke("#ffe8c0", 4))

def side_set(c, edge=(300, 220), lip_y=170, floor_y=1160, seed=14, puddle=None, print_at=None, sun=(150, 70, 38), part="all"):
    """the pit side-on: gold sky over the far lip, the back wall in inked strata bands with stones and roots, the floor
    (mid-tone earth, stones, an inked puddle), and the NEAR wall as an inked slab on the left (its own bands, roots, tufts)"""
    import random as _r
    r = _r.Random(seed); bands = F.PIT_BANDS
    F.CEL_LIGHT[0] = (-.6, -1.0)
    if part in ("all", "back"): _side_back(c, r, bands, edge, lip_y, floor_y, seed, puddle, sun)
    if part in ("all", "near"): _side_near(c, r, edge, seed, print_at)

def _side_back(c, r, bands, edge, lip_y, floor_y, seed, puddle, sun):
    F.sky_cel(c, horizon=lip_y + 40, sun=sun, clouds=[(760, 80, .5), (420, 40, .35)], **F.gold())
    ys = list(np.linspace(lip_y, floor_y, 6))
    for i in range(5):
        y0 = ys[i]; pts = [(-40, y0)] + [(x, y0 + 12 * math.sin(x / 130 + i * 2 + seed)) for x in range(0, W + 90, 90)] + [(W + 40, y0), (W + 40, floor_y + 40), (-40, floor_y + 40)]
        p = F._smooth(pts, True, k=.12); F.inked(c, p, bands[i], F.SET_W * .9)
        F.soil_marks(c, p, 0, y0, W, ys[i + 1] + 20, bands[i], n=45, seed=seed * 7 + i, s=1.0)
    for i in range(16):
        y = r.uniform(lip_y + 60, floor_y - 40); F.stone_cel(c, r.uniform(edge[0] + 40, W - 30), y, r.uniform(12, 24), col="#a09088", seed=i + seed)
    for i in range(5):
        x0 = r.uniform(edge[0] + 80, W - 60); L = r.uniform(150, 300)
        F.root_cel(c, [(x0, lip_y + 20), (x0 + r.uniform(-30, 30), lip_y + 20 + L * .4), (x0 + r.uniform(-50, 50), lip_y + 20 + L * .75), (x0 + r.uniform(-60, 60), lip_y + 20 + L)],
                   w=r.uniform(8, 13), seed=i + seed)
    turf = F._smooth([(x, lip_y - 16 + 6 * math.sin(x / 70 + seed)) for x in range(-40, W + 80, 60)] + [(x, lip_y + 24 + r.uniform(-6, 10)) for x in range(W + 40, -80, -45)], True, k=.14)
    F.inked(c, turf, "#5a8a3a", F.SET_W, shade=skia.Path().addRect(skia.Rect.MakeLTRB(-40, lip_y + 6, W + 40, lip_y + 60)), shade_col="#3e6a34")
    F.grass_band(c, lip_y - 6, s=1.0, col="#6ab040", seed=seed + 40, step=44)
    # the floor
    fl = F._smooth([(-40, floor_y + 20), (300, floor_y - 6), (700, floor_y - 14), (W + 40, floor_y + 10), (W + 40, H + 40), (-40, H + 40)], True, k=.15)
    c.drawPath(fl, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, floor_y), (0, H)], colors=[F._col("#9a8670"), F._col("#7a6e6c")])))
    c.drawPath(fl, _stroke(INK, F.SET_W))
    F.soil_marks(c, fl, 0, floor_y, W, H, "#9a8670", n=110, seed=seed + 77, s=1.3)
    for i in range(9):
        y = floor_y + 60 + (H - floor_y - 80) * r.random() ** 1.3; s_ = .6 + (y - floor_y) / (H - floor_y)
        F.stone_cel(c, r.uniform(edge[1] + 40, W - 30), y, 22 * s_, 14 * s_, col="#8a7e7a", seed=40 + i + seed)
    for i in range(5): F.pebbles(c, r.uniform(edge[1] + 60, W - 60), r.uniform(floor_y + 90, H - 60), n=4, s=1.2, col="#8a7e7a", seed=300 + i + seed)
    if puddle: F.puddle_cel(c, *puddle, sky="#a8c4dc")

def _side_near(c, r, edge, seed, print_at):
    # the near wall: a slab from the left edge, its own strata running down it, inked edge, roots and tufts on the lip of the edge
    xt, xb = edge
    epts = [(lerp(xt, xb, t) + 26 * math.sin(t * 9 + seed), -60 + t * 2060) for t in np.linspace(0, 1, 18)]
    slab = F._smooth([(-80, -60)] + epts + [(-80, 2000)], True, k=.15)
    F.inked(c, slab, "#b5845a", F.SET_W * 1.2, shade=F._moved(slab, -70, 0), shade_col="#9a7058")
    c.save(); c.clipPath(slab, doAntiAlias=True)
    for i in range(7):
        x = lerp(-40, max(xt, xb), i / 7.0)
        c.drawPath(F._smooth([(x + 18 * math.sin(i), -60), (x - 12, 700), (x + 14, 1300), (x - 8, 2000)], False), _stroke(_shade_h("#b5845a", .82), 4))
    F.soil_marks(c, slab, -40, 0, max(xt, xb) + 20, H, "#b5845a", n=120, seed=seed + 5, s=1.2)
    c.restore()
    for i in range(6):
        y = r.uniform(120, 1700); x = lerp(xt, xb, y / H) - r.uniform(30, 120)
        F.stone_cel(c, x, y, r.uniform(14, 26), col="#a89480", seed=70 + i + seed)
    for i in range(4):
        y = r.uniform(200, 1500); x = lerp(xt, xb, y / H)
        F.root_cel(c, [(x - 20, y), (x + 30, y + 40), (x + 50, y + 120), (x + 40, y + 200)], w=10, seed=90 + i)
    if print_at is not None: wet_stain(c, *print_at)

def _shade_h(h, k): return F._shade(h, k)

def mud_top(c, seed=16, sky_glint=(560, 300, 420, 70)):
    """the mud seen from above: mid-tone damp earth, drawn soil marks, outlined stones and pebbles, the gold sky in a puddle"""
    import random as _r
    r = _r.Random(seed)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, 0), (0, H)], colors=[F._col("#9a8a74"), F._col("#857a72")])))
    full = skia.Path().addRect(skia.Rect.MakeLTRB(0, 0, W, H))
    F.soil_marks(c, full, 0, 0, W, H, "#9a8a74", n=260, seed=seed, s=1.4)
    if sky_glint: F.puddle_cel(c, *sky_glint, sky="#ffd2a0")
    for i in range(12):
        x, y = r.uniform(20, W - 20), r.uniform(200, H - 20)
        if abs(x - 540) < 330 and abs(y - 820) < 380: continue
        F.stone_cel(c, x, y, r.uniform(16, 30), col="#8a7e7a", seed=i + seed)
    for i in range(6):
        x, y = r.uniform(60, W - 60), r.uniform(1200, H - 60)
        F.pebbles(c, x, y, n=4, s=1.3, col="#8a7e7a", seed=50 + i)

def ripple(c, x, y, rx, ry, n=3, col="#c8b8a0"):
    for k in range(n):
        c.drawOval(skia.Rect.MakeLTRB(x - rx * (1 + .22 * k), y - ry * (1 + .22 * k), x + rx * (1 + .22 * k), y + ry * (1 + .22 * k)),
                   _stroke(INK, 5 - k)); c.drawOval(skia.Rect.MakeLTRB(x - rx * (1 + .22 * k), y - ry * (1 + .22 * k) + 3, x + rx * (1 + .22 * k), y + ry * (1 + .22 * k) + 3), _stroke(col, 2.5))

def sink_cel(pl, fr, cam, M, h, col="#8a7a68"):
    """cut the frog at mud height h (model units) and ink the cut: a dark mud line with a light lip line under it"""
    before = pl.a.copy()
    B.sink(pl, fr, cam, M, h, ring=0.0)
    cut = np.clip(before - pl.a, 0, 1)
    edge = cv2.dilate((cut > .5).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32) * (pl.a > .5)
    ink = np.array(D.C(INK), np.float32); mud = np.array(D.C(col), np.float32)
    pl.rgb = pl.rgb * (1 - edge[..., None]) + ink * edge[..., None] * pl.a[..., None]

def leaf_cel(c, x, y, s, ang, col="#d8923a", flip=1.0):
    pts = []
    for i in range(48):
        t = i / 48; yy = -1 + 2 * t
        wdt = .48 * math.sin(math.pi * min(1, t * 1.05)) ** .8 * (1 + .28 * abs(math.sin(t * math.pi * 5)))
        pts.append((wdt * flip, yy))
    pts = pts + [(-px, py) for px, py in pts[::-1]]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P_ = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    path = F._smooth(P_[::2], True, k=.18)
    F.inked(c, path, col, 6, shade=F._moved(path, 18 * flip, 22), shade_col="#b06a28")
    tip = (x + sa * s, y - ca * s); base = (x - sa * s * 1.25, y + ca * s * 1.25)
    c.drawLine(base[0], base[1], tip[0], tip[1], _stroke("#7a4a1e", 5))
    for k in range(4):
        u = -.6 + k * .38; cx_, cy_ = x - sa * s * u, y + ca * s * u
        for sd in (-1, 1):
            ex = cx_ + (ca * .3 * sd * flip + sa * .16) * s; ey = cy_ + (sa * .3 * sd * flip - ca * .16) * s
            c.drawLine(cx_, cy_, ex, ey, _stroke("#8a5a26", 3))

def forest_rim(c, seed=29, lip_y=1180):
    """the forest edge at the rim, eye level: gold sky with clouds and the sun low between trunks, far treeline, outlined trunks,
    canopies, ferns, mushrooms, the grass rim with tufts"""
    import random as _r
    r = _r.Random(seed)
    F.CEL_LIGHT[0] = (.1, -1.0)
    F.sky_cel(c, horizon=lip_y - 100, sun=(540, 560, 60), clouds=[(250, 250, .7), (820, 380, .5)], **F.gold())
    F.sun_glow(c, 540, 560, 60, k=.7)
    F.hills_cel(c, lip_y - 300, "#b08aa0", amp=60, seed=seed, step=260, w=4)
    F.treeline_cel(c, lip_y - 200, col="#8a7a8a", seed=seed + 2, lw=4.5, h=(80, 150))
    for x, w_, col in ((60, 70, "#7a5640"), (230, 52, "#8a6048"), (850, 60, "#8a6048"), (1030, 76, "#7a5640")):
        F.trunk_cel(c, x, lip_y + 20, -40, w_, col=col, seed=int(x))
    for x, y, s in ((120, 120, 1.1), (950, 90, 1.2), (560, -40, 1.0)):
        F.canopy_cel(c, x, y, s, "#4f8a3a", seed=int(x))
    F.ground_cel(c, lip_y, near="#5e9a3a", far="#86b450", patches=12, seed=seed)
    for x in (110, 960): F.fern_cel(c, (x, lip_y + 260), (x + (60 if x < 500 else -60), lip_y - 60), w=60, seed=int(x))
    F.mushroom_cel(c, 170, lip_y + 120, 1.0); F.mushroom_cel(c, 930, lip_y + 160, .8, cap="#e0782a")
    F.grass_band(c, lip_y + 380, s=1.3, col="#5aa83e", seed=seed + 9, step=60)

# ====================================================================== SHOT 12: frog 1 in the pit looks up at the row (A's frame c set)
GEO12 = dict(cx=540, cy=330, rx=540, ry=215, floor_y=1480, sky=F.GOLD_SKY, sun=(830, 250, 40), clouds=[(300, 210, .5), (640, 330, .32)],
             puddle=(240, 1780, 110, 22))
def edge_roots(c):
    F.root_cel(c, [(-30, 700), (60, 860), (40, 1080), (110, 1300)], w=26, seed=3)
    F.root_cel(c, [(1110, 820), (1010, 990), (1040, 1200)], w=22, seed=5)

def s12_build(state="rest", parts=("frog", "crowd"), crowd_face="shout"):
    F.CEL_LIGHT[0] = (.5, -1.0)
    back, lip = pit(GEO12)
    crowd = rim_crowd(GEO12, shut=crowd_face != "shout") if "crowd" in parts else Plane()
    fl = Plane(); contact(fl, 545, 1425, 380, 46, .5)
    fr = Plane()
    if "frog" in parts:
        up = state == "look_up"
        cfrog(fr, "frog1", 540, 1010, 560, -18, 8, face="deflated" if up else "sleepy", head=(-6, -22, 0) if up else (-4, 0, 0),
              look=(.1, .95) if up else (0, .1))
    front = cel(edge_roots)
    return [back, crowd, lip, fl, fr, front], dict(frog=fr, crowd=crowd, wall=lip)


# ====================================================================== SHOT 13: both frogs on the floor, the row nodding at the rim
GEO13 = dict(GEO12, floor_y=1080, puddle=(880, 1720, 120, 22))
def s13_build(crowd_nod=0.0, f1="up", f2="look_rim", parts=("crowd", "f1", "f2")):
    F.CEL_LIGHT[0] = (.5, -1.0)
    back, lip = pit(GEO13)
    crowd = rim_crowd(GEO13, head_p=crowd_nod) if "crowd" in parts else Plane()
    fl = Plane(); contact(fl, 330, 1385, 240, 34, .5); contact(fl, 800, 1400, 210, 30, .5)
    p1, p2 = Plane(), Plane()
    if "f1" in parts:
        cfrog(p1, "frog1", 330, 1100, 360, -20, 10, face="hopeful", head=(-10, -26, 0) if f1 == "up" else (-10, 10, 0),
              look=(0, .9) if f1 == "up" else (0, .4))
    if "f2" in parts:
        if f2 == "look_rim":
            cfrog(p2, "frog2", 790, 1150, 320, 22, 10, face="curious", head=(0, -24, 0), look=(0, .9))
        else:
            cfrog(p2, "frog2", 790, 1150, 320, 22, 10, face="wide", head=(34, 2, 8), look=(.9, .1))
    return [back, crowd, lip, fl, p2, p1], dict(crowd=crowd, f1=p1, f2=p2)


# ====================================================================== the near wall seen side-on (14, 18, 20)
def set_side_wall(edge=(300, 220), seed=14, rim_y=180, mud_y=1160, warm=False, print_at=None, drip=False, puddle=None):
    kw = dict(edge=edge, lip_y=rim_y, floor_y=mud_y, seed=seed, puddle=puddle or (760, mud_y + 420, 150, 28), print_at=print_at)
    back = cel(lambda c: side_set(c, part="back", **kw)); near = cel(lambda c: side_set(c, part="near", **kw))
    return dict(back=back, near=near)


# ====================================================================== SHOT 14: frog 1 at the top of a weak jump folds and drops
def s14_build(state="top", parts=("frog",)):
    P = set_side_wall(edge=(110, 160), seed=14)
    fr = Plane()
    if "frog" in parts:
        if state == "top":
            j = {n: dict(knee=(s_ * 1.2, 1.0, -2.55), ankle=(s_ * 1.0, .55, -3.4), foot=(s_ * 1.2, .2, -3.0), fdir=(s_ * .3, -.4, .6))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog1", pose="leap", face="deflated", at=(555, 760), ppu=150, yaw=70, pitch=2, anchor=(0, 1.4, 0),
                   joints=j, look=(0, -.4))
        else:
            B.frog(fr, "frog1", pose="sit", face="weary", at=(555, 760), ppu=150, yaw=70, pitch=2, anchor=(0, 1.4, 0), head=(0, 14, 0))
    return [P["back"], fr, P["near"]], dict(frog=fr, near=P["near"])


# ====================================================================== SHOT 15: mud level, the hot-bath sink
GEO15 = dict(cx=540, cy=250, rx=520, ry=170, floor_y=960, sky=F.GOLD_SKY, sun=(300, 220, 40), clouds=[(700, 200, .45)], puddle=(180, 1560, 170, 32))
def s15_build(state="belly", parts=("frog",)):
    F.CEL_LIGHT[0] = (-.5, -1.0)
    back, lip = pit(GEO15)
    fr = Plane()
    rings = cel(lambda c: ripple(c, 540, 985, 330, 44))
    if "frog" in parts:
        chin = state == "chin"
        info, cm, frg = B.frog(fr, "frog1", pose="sit", face="warm" if not chin else "sleepy", at=(515, 800 if not chin else 860), ppu=195,
                               yaw=34, pitch=2, anchor=(0, 1.9, .9), head=(6, -6, 0) if not chin else (6, -14, 0),
                               lid=.5 if not chin else .62, corners=.8)
        sink_cel(fr, frg, cm, info["M"], .95 if not chin else 1.55)
    return [back, lip, rings, fr], dict(frog=fr)


# ====================================================================== SHOT 16: from above, the eyes sink, a leaf blanket
def oak_leaf(pl, x, y, s, ang, col="#d8923a", flip=1.0):
    over(pl, cel(lambda c: leaf_cel(c, x, y, s, ang, col, flip)))

def s16_build(state="open", leaf=None, parts=("frog",)):
    F.CEL_LIGHT[0] = (-.3, -1.0)
    pf = cel(lambda c: (mud_top(c, seed=16, sky_glint=None), ripple(c, 540, 830, 300, 250)))
    fr = Plane()
    if "frog" in parts:
        sunk = state == "sunk"
        info, cm, frg = B.frog(fr, "frog1", pose="sit", face="calm" if not sunk else "closed", at=(540, 860), ppu=190, yaw=0, pitch=55,
                               anchor=(0, 1.9, .9), head=(0, -8, 0), look=(0, 0), lid=.3 if not sunk else 1.0)
        sink_cel(fr, frg, cm, info["M"], 1.75 if not sunk else 2.15)
    lp = Plane()
    if leaf is not None: oak_leaf(lp, *leaf)
    return [pf, fr, lp], dict(frog=fr, leaf=lp)

LEAF16 = (540, 760, 270, 28)          # where the leaf rests: over his head like a blanket


# ====================================================================== SHOT 17: frog 2 under the rim, the thank-you wave (A's frame c)
def flag_joints(level, circle=0.0):
    """the foot-flag on the near hind leg: 0 rest .. .5 half up .. 1 lifted high beside the head, toes fanned; circle rocks it"""
    if level <= 0: return None
    if level < .9:
        return {"L": dict(knee=(2.0, 1.4, -.8), ankle=(2.6, 1.9, -1.1), foot=(3.1, 2.4, -.8), fdir=(.6, .7, .5), spread=1.5)}
    rk = math.sin(circle)
    return {"L": dict(knee=(2.1, 1.6, -.9), ankle=(2.8 + .15 * rk, 2.45, -1.0), foot=(3.35 + .45 * rk, 3.15 - .15 * abs(rk), -.7),
                      fdir=(.45 + .4 * rk, .85, .45), spread=1.8)}

def s17_build(state="rest", flag=0.0, circle=0.0, crowd_face="shout", parts=("frog", "crowd")):
    F.CEL_LIGHT[0] = (.5, -1.0)
    back, lip = pit(GEO12)
    crowd = rim_crowd(GEO12, shut=crowd_face != "shout") if "crowd" in parts else Plane()
    fl = Plane(); contact(fl, 570, 1455, 380, 46, .5)
    fr = Plane()
    if "frog" in parts:
        up = state != "rest"
        cfrog(fr, "frog2", 560, 1010, 560, -14, 8, face=("smile" if flag > 0 else "bright") if up else "hopeful",
              head=(-4, -14, 0) if up else (-2, -2, 0), joints=flag_joints(flag, circle), look=(-.1, .95) if up else (0, .2),
              lid=.12, corners=.9)
    front = cel(edge_roots)
    return [back, crowd, lip, fl, fr, front], dict(frog=fr, crowd=crowd, wall=lip)


# ====================================================================== SHOT 18: the leap and the starfish splat
def s18_build(state="leap", parts=("frog",)):
    P = set_side_wall(edge=(520, 430), seed=18, rim_y=150)
    fr = Plane()
    if state in ("splat", "peel"):
        over(P["near"], cel(lambda c: wet_stain(c, 330, 800, 230, col="#b5845a")))
    if "frog" in parts:
        if state == "leap":
            j = {n: dict(knee=(s_ * 1.6, 1.3, -2.3), ankle=(s_ * 1.3, 1.9, -3.1), foot=(s_ * 1.7, 1.6, -3.9), fdir=(s_ * .3, -.2, -.9))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="lockin", at=(330, 760), ppu=112, yaw=62, pitch=10, anchor=(0, 1.4, -1.5), joints=j, look=(0, .1))
        elif state == "crouch":
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(300, 760), ppu=108, yaw=70, pitch=4, anchor=(0, 1.3, .7), head=(0, -14, 0), look=(0, .4))
        else:
            B.frog(fr, "frog2", pose="splat", face="dazed", at=(330, 760), ppu=118, yaw=0, pitch=72 if state == "splat" else 58,
                   roll=172, anchor=(0, .6, -.6), head=(-55, 10, -20), look=(-.5, .2), lid=0.0)
    return [P["back"], P["near"], fr], dict(frog=fr)


# ====================================================================== the wall from its foot, looking up (19, 26)
def set_wall_up(rim_y=230, seed=19, sun=(760, 200, 34), print_at=None, print_col="#a07458"):
    geo = dict(cx=540, cy=rim_y, rx=520, ry=175, floor_y=2500, sky=F.GOLD_SKY, sun=sun, clouds=[(300, rim_y - 70, .45)], puddle=None, seed=seed)
    back, lip = pit(geo)
    if print_at is not None: over(back, cel(lambda c: wet_stain(c, *print_at, col=print_col)))
    return geo, back, lip


# ====================================================================== SHOT 19: he drops back toward us; the print; the bullfrog nods
def s19_build(c1nod=0.0, parts=("frog", "c1")):
    F.CEL_LIGHT[0] = (.4, -1.0)
    geo, back, lip = set_wall_up(rim_y=240, seed=19, print_at=(260, 560, 180, -12))
    c1 = rim_crowd(geo, spots=[("c1", 96, 250, dict(face="unmoved", look=(0, -1), lid=.4), 0, 6)], head_p=c1nod, vp=-10) if "c1" in parts else Plane()
    fr = Plane()
    if "frog" in parts:
        B.frog(fr, "frog2", pose="splat", face="dazed", at=(540, 820), ppu=112, yaw=38, pitch=-18, anchor=(0, .6, -.5),
               M=((0, 0, 0), B.A()._rot(0, -30, 0), 1.0), head=(0, 34, 0), look=(0, 0))
    return [back, c1, lip, fr], dict(frog=fr, c1=c1, wall=lip)


# ====================================================================== SHOT 20: the launch, the skid in the drip, the flip
def s20_build(state="crouch", parts=("frog",)):
    P = set_side_wall(edge=(380, 300), seed=20, rim_y=150, mud_y=1150, print_at=(200, 330, 170, 0), puddle=(700, 1580, 220, 40))
    fr = Plane()
    if "frog" in parts:
        if state == "crouch":
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(590, 900), ppu=132, yaw=48, pitch=6, anchor=(0, 1.3, .7), look=(0, .5))
        elif state == "coil":
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(590, 925), ppu=132, yaw=48, pitch=6, anchor=(0, 1.3, .7), head=(0, -22, 0), look=(0, .95))
        elif state == "launch":
            j = {n: dict(knee=(s_ * 1.05, 1.15, -2.9), ankle=(s_ * 1.2, 1.0, -4.0), foot=(s_ * 1.4, .9, -4.7)) for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="lockin", at=(620, 860), ppu=118, yaw=40, pitch=-6, anchor=(0, 1.4, -1.0),
                   M=((0, 0, 0), B.A()._rot(0, -50, 0), 1.0), head=(0, 24, 0), joints=j, look=(0, .9))
        elif state == "skid":
            j = {"R": dict(knee=(-1.6, .2, -2.6), ankle=(-1.4, -.9, -3.0), foot=(-1.9, -1.4, -2.4), fdir=(-.4, -.8, .4))}
            B.frog(fr, "frog2", pose="leap", face="wide", at=(620, 860), ppu=130, yaw=70, pitch=4, roll=-110, anchor=(0, 1.4, -1.0), joints=j, look=(0, .3))
        else:
            B.frog(fr, "frog2", pose="lifted", face="gasp", at=(620, 860), ppu=130, yaw=20, pitch=-10, roll=180, anchor=(0, 1.0, 0), look=(0, .5))
        if state in ("crouch", "coil"): contact(P["back"], 600, 1170, 260, 34, .5)
    return [P["back"], P["near"], fr], dict(frog=fr)


# ====================================================================== SHOT 21: belly-up in the mud, grinning
def A_roll():
    return B.A()._rot(0, 0, 180)

def s21_build(flag=0.0, circle=0.0, parts=("frog",)):
    F.CEL_LIGHT[0] = (-.3, -1.0)
    pf = cel(lambda c: (mud_top(c, seed=21, sky_glint=None), ripple(c, 540, 860, 380, 320)))
    contact(pf, 540, 860, 330, 280, .45)
    fr = Plane()
    if "frog" in parts:
        B.frog(fr, "frog2", pose="splat", face="bright", corners=-1.0, lid=.25, at=(540, 760), ppu=140, yaw=0, pitch=46,
               anchor=(0, .6, -.5), M=((0, 0, 0), A_roll(), 1.0), head=(0, 82, 0), look=(0, .3))
    return [pf, fr], dict(frog=fr)


# ====================================================================== SHOT 25: the lock-in, pupils to slits
GEO25 = dict(cx=540, cy=250, rx=520, ry=180, floor_y=1350, sky=F.GOLD_SKY, sun=(300, 230, 40), clouds=[(760, 190, .4)], puddle=(820, 1780, 160, 30))
def s25_build(slit=0.0):
    F.CEL_LIGHT[0] = (-.4, -1.0)
    back, lip = pit(GEO25)
    crowd = rim_crowd(GEO25, scale=.8)
    fr = Plane()
    B.frog(fr, "frog2", pose="lockin", face="lockin", at=(520, 640), ppu=285, yaw=34, pitch=-8, anchor=(0, 2.25, 1.1),
           head=(0, 10, 0), look=(0, .8), slit=slit)
    return [back, crowd, lip, fr], dict(frog=fr)


# ====================================================================== SHOT 26: three jumps up the wall, each higher
def s26_build(state="coil", stretch=1.0, parts=("frog",), crowd=False):
    F.CEL_LIGHT[0] = (-.4, -1.0)
    geo, back, lip = set_wall_up(rim_y=220, seed=26, sun=(300, 200, 36))
    cr = rim_crowd(geo, scale=.8) if crowd else Plane()
    fr = Plane()
    if "frog" in parts:
        if state == "coil":
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(560, 1000), ppu=130, yaw=42, pitch=-4, anchor=(0, 1.3, .7), head=(0, -14, 0), look=(0, .9))
        else:
            j = {n: dict(knee=(s_ * 1.05, 1.15, -3.2 * stretch + .2), ankle=(s_ * .95, 1.05, -4.55 * stretch + .5), foot=(s_ * 1.05, 1.0, -5.3 * stretch + .6))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="lockin", at=(540, 900), ppu=115, yaw=48, pitch=-6, anchor=(0, 1.4, -1.2),
                   M=((0, 0, 0), B.A()._rot(0, -30, 0), 1.0), head=(0, 22, 0), joints=j, look=(0, .9))
    return [back, cr, lip, fr], dict(frog=fr, crowd=cr, wall=lip)


# ====================================================================== SHOT 27: the rim row on a long lens, heads tracking his arc
def set_rim_tele(seed=27, lip_y=800):
    F.CEL_LIGHT[0] = (-.5, -1.0)
    back = cel(lambda c: F.rim_below_cel(c, lip_y=lip_y, sun=(240, 330, 46), clouds=((700, 220, .7), (260, 120, .45)), part="back", seed=seed))
    front = cel(lambda c: F.rim_below_cel(c, lip_y=lip_y, part="front", seed=seed))
    return dict(sky=back, wall=front)

def s27_build(heads="up", parts=("crowd", "c2")):
    P = set_rim_tele()
    cr, c2 = Plane(), Plane()
    hp = {"up": -14, "level": 4}.get(heads, 22)
    look = {"up": (0, .9), "level": (0, .2)}.get(heads, (0, -.9))
    if "crowd" in parts:
        for kind, x, y, ppu, yaw, sac in (("c3", 20, 820, 100, 30, .8), ("c4", 1050, 860, 130, -30, 1.5), ("c1", 540, 800, 112, -4, .55)):
            B.frog(cr, kind, pose="lounge", face="furious", at=(x, y), ppu=ppu, yaw=yaw, pitch=14, anchor=(0, .5, .2), head=(0, hp, 0), sac=sac, look=look)
    if "c2" in parts:
        B.frog(c2, "c2", pose="sit", face="furious", at=(560, 500), ppu=104, yaw=-6, pitch=14, anchor=(0, .3, .2), head=(0, hp, 0), sac=.5, look=look)
    return [P["sky"], cr, c2, P["wall"]], dict(crowd=cr, c2=c2, wall=P["wall"])


# ====================================================================== SHOT 28: his silhouette crosses the sun on the rim line
def silhouette(pl, fill="#2a1d1f", rim="#ffd070", ink="#1a1012"):
    """the frog against the sun: a flat near-black shape, a dark ink edge all round, a gold rim line on the sun side (top, back)"""
    a = pl.a.copy()
    k = np.ones((5, 5), np.uint8)
    inner = cv2.erode(a, k, iterations=2)
    up = np.zeros_like(a); up[9:, :-6] = a[:-9, 6:]                 # alpha one step towards the sun (up and to the right)
    lit = np.clip(a - up, 0, 1) * (inner > .5)                         # pixels inside the shape whose sun-side neighbour is sky
    lit = cv2.GaussianBlur(lit, (0, 0), .8)
    edge = np.clip(a - inner, 0, 1)
    col = np.array(D.C(fill), np.float32) * (1 - edge[..., None]) + np.array(D.C(ink), np.float32) * edge[..., None]
    col = col * (1 - lit[..., None]) + np.array(D.C(rim), np.float32) * lit[..., None]
    pl.rgb[:] = col * a[..., None]

def s28_build(state="head", heads="shout", parts=("frog", "crowd")):
    F.CEL_LIGHT[0] = (0.0, -1.0)
    lip_y = 760
    back = cel(lambda c: F.rim_below_cel(c, lip_y=lip_y, sun=(660, 390, 160), clouds=((200, 200, .6), (900, 300, .45)), part="back", seed=28))
    wall = cel(lambda c: F.rim_below_cel(c, lip_y=lip_y, part="front", seed=28))
    cr = Plane()
    if "crowd" in parts:
        hp = -32 if heads == "back" else 14
        for kind, x, yaw in (("c5", 90, 30), ("c3", 250, 16), ("c1", 870, -14), ("c4", 1010, -28)):
            B.frog(cr, kind, pose="lounge", face="gasp" if heads == "back" else ("unmoved" if heads == "shut" else "furious"),
                   at=(x, lip_y - 6), ppu=46, yaw=yaw, pitch=-10, anchor=(0, .6, .2), head=(0, hp, 0), sac={"c1": 1.0, "c4": 1.9}.get(kind, .8))
    fr = Plane()
    if "frog" in parts:
        if state == "head":
            B.frog(fr, "frog2", pose="lockin", face="calm_up", at=(520, 940), ppu=140, yaw=42, pitch=-2, anchor=(0, 2.0, 1.0), head=(0, -26, 0), look=(0, .9))
        else:
            j = {n: dict(knee=(s_ * 1.5, 1.3, -2.3), ankle=(s_ * 1.2, 1.9, -3.1), foot=(s_ * 1.5, 1.6, -3.9), fdir=(s_ * .3, -.2, -.9))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="calm", at=(540, 600), ppu=100, yaw=-80, pitch=-4, anchor=(0, 1.4, -1.2),
                   joints=j, rim="#ffd070", rim_k=3.2, tint=("#2a1d1f", .96))
            silhouette(fr)
    return [back, cr, wall, fr], dict(frog=fr, crowd=cr, wall=wall)


# ====================================================================== SHOT 29: he lands on the rim and goes dead still
def set_rim_eye(seed=29):
    return cel(lambda c: forest_rim(c, seed=seed))

def s29_build(state="still", parts=("frog", "c1", "c4"), look="up"):
    dn = look == "down"
    g = set_rim_eye()
    pc, fr = Plane(), Plane()
    if "c1" in parts:
        B.frog(pc, "c1", pose="lounge", face="gasp", at=(265, 810), ppu=44, yaw=34, pitch=4, anchor=(0, 1.2, .4),
               head=(-20, -30, 0) if not dn else (14, 4, 0), sac=1.0, look=(-.3, .9) if not dn else (.9, -.3))
        contact(g, 250, frog_box_bottom(pc) - 24, 230, 34, .5)
    if "c4" in parts:
        ic4, _, _ = B.frog(pc, "c4", pose="sit", face="gasp", at=(870, 840), ppu=100, yaw=-30, pitch=4, anchor=(0, 1.2, .4),
                           head=(20, -30, 0) if not dn else (-14, 4, 0), sac=1.9, look=(.3, .9) if not dn else (-.9, -.3))
        contact(g, 870, frog_box_bottom(pc) - 16, 130, 24, .5)
    if "frog" in parts:
        if state == "drop":
            B.frog(fr, "frog2", pose="lifted", face="calm", at=(540, 760), ppu=118, yaw=-30, pitch=6, anchor=(0, 1.2, .4), lid=.3)
        elif state == "land":
            B.frog(fr, "frog2", pose="lockin", face="calm", at=(540, 820), ppu=118, yaw=-30, pitch=6, anchor=(0, 1.2, .4), lid=.3)
        else:
            B.frog(fr, "frog2", pose="sit", face="calm_up", at=(540, 760), ppu=118, yaw=-30, pitch=6, anchor=(0, 1.9, .9),
                   head=(-6, -16, 0), lid=.5, look=(.1, .3))
        if state == "still": contact(g, 540, frog_box_bottom(fr) - 22, 280, 36, .5)
    return [g, pc, fr], dict(frog=fr, crowd=pc)

SETDEPS = (pit, rim_crowd, cfrog, side_set, mud_top, ripple, sink_cel, wet_stain, contact, cel, over, edge_roots, frog_box_bottom)


def s12(c, f, st):
    d = cur(st, "frog1", "crouch_34R")
    jobs = [(dict(state="rest"), {"rest": "full", "fr_rest": ("frog", None), "cr_open": ("crowd", ("wall",))}),
            (dict(state="look_up"), {"fr_up": ("frog", None)}), (dict(parts=()), {"plate": "full"}),
            (dict(crowd_face="unmoved"), {"cr_shut": ("crowd", ("wall",))})]
    k = states(12, s12_build, jobs, deps=SETDEPS)
    a = act(st, "frog1"); jaw = float(act(st, "crowd").get("jaw") or 0.0)
    br = 1 + .012 * math.sin((f - 1140) / 90.0 * 2 * math.pi)        # breathing: the throat and back swell 1.2 %
    with cam(c, st):
        put(c, k["plate"])
        put(c, k["cr_open" if jaw > .35 or (f // 9) % 2 == 0 else "cr_shut"])
        put_k(c, k["fr_up" if d == "look_up" else "fr_rest"], 1.0, 540, 1580, dy=a.get("dy", 0.0), ky=br)
    motes(c, f, (0, 280, 1080, 1100), n=12, seed=12, src=(230, 300))


# ====================================================================== SHOT 13: high from the far rim; frog 1 nods with the row

def s13(c, f, st):
    jobs = [(dict(), {"plate_full": "full"}), (dict(parts=()), {"plate": "full"}),
            (dict(crowd_nod=0.0), {"crowd0": ("crowd", None), "f1up": ("f1", None), "f2a": ("f2", None)}),
            (dict(crowd_nod=16.0, f1="nod", f2="look_f1"), {"crowd1": ("crowd", None), "f1nod": ("f1", None), "f2b": ("f2", None)})]
    k = states(13, s13_build, jobs, deps=SETDEPS)
    crowd_dn = cur(st, "crowd", "row_far_nod") == "row_far_nod_down"
    f1dn = cur(st, "frog1", "face_up_34") == "nod_agree"
    f2b = cur(st, "frog2", "sit_34L") == "look_at_f1"
    with cam(c, st):
        put(c, k["plate"])
        put(c, k["crowd1" if crowd_dn else "crowd0"])
        put(c, k["f2b" if f2b else "f2a"], dy=act(st, "frog2").get("dy", 0.0))
        put(c, k["f1nod" if f1dn else "f1up"], dy=act(st, "frog1").get("dy", 0.0))
    motes(c, f, (0, 300, 1080, 1200), n=10, seed=13)

# ====================================================================== the near wall seen side-on (14, 18, 20)


# ====================================================================== SHOT 14: frog 1 at the top of a weak jump folds and drops

def s14(c, f, st):
    jobs = [(dict(), {"full_top": "full", "top": ("frog", ("near",))}), (dict(parts=()), {"plate": "full"}),
            (dict(state="fold"), {"fold": ("frog", ("near",))})]
    k = states(14, s14_build, jobs, deps=SETDEPS + (set_side_wall,), protect=True)
    a = act(st, "frog1")
    folded = cur(st, "frog1", "jump_top_profileL") == "abort_fold"
    with cam(c, st):
        put(c, k["plate"])
        put(c, k["fold" if folded else "top"], dy=a.get("dy", 0.0))
        sp = float(a.get("splash", 0.0) or 0.0)
        if 0 < sp < 1:          # the mud splash where he went in, below the frame's bottom edge: clods thrown up into view
            r = np.random.default_rng(14)
            for i in range(9):
                vx, vy = r.uniform(-260, 260), r.uniform(700, 1100)
                x = 650 + vx * sp; y = 1960 - vy * sp + 1500 * sp * sp
                rr = r.uniform(7, 16) * (1 - .4 * sp)
                c.drawCircle(x, y, rr, skia.Paint(AntiAlias=True, Color=skia.Color4f(.30, .27, .24, 1)))
                c.drawCircle(x - rr * .3, y - rr * .35, rr * .3, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .85, .6, .7)))
    motes(c, f, (260, 100, 1080, 1100), n=12, seed=14, src=(150, 40))

# ====================================================================== SHOT 15: mud-level, the hot-bath sink

def s15(c, f, st):
    jobs = [(dict(state="belly"), {"belly": "full"}), (dict(state="chin"), {"chin": "full"})]
    k = states(15, s15_build, jobs, deps=SETDEPS, protect=True)
    a = act(st, "frog1")
    chin = cur(st, "frog1", "sink_belly") == "sink_chin"
    bub = a.get("bubble")
    with cam(c, st):
        put(c, k["chin" if chin else "belly"])
        if bub is not None:      # the contented sigh: one bubble rises from the mud at his mouth, then pops
            t = float(bub)
            if 0 < t < 1: B.sigh_bubble(c, 600 + 6 * math.sin(t * 6), 980 - 70 * ease_out(t), 10 + 26 * ease_out(t))
            elif t >= 1 and 0 <= f - 1513 < 8:
                u = (f - 1513) / 8.0
                p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=skia.Color4f(1, .92, .75, 1 - u))
                for q in range(6):
                    aa = q * math.pi / 3; r0 = 30 + u * 30
                    c.drawLine(600 + math.cos(aa) * r0, 910 + math.sin(aa) * r0, 600 + math.cos(aa) * (r0 + 14), 910 + math.sin(aa) * (r0 + 14), p)
    motes(c, f, (0, 300, 1080, 950), n=10, seed=15, src=(260, 170))

# ====================================================================== SHOT 16: top-down macro, the eyes sink, a leaf blanket


def s16(c, f, st):
    jobs = [(dict(state="open"), {"open": "full"}), (dict(state="sunk"), {"sunk": "full"}),
            (dict(state="sunk", parts=(), leaf=LEAF16), {"leaf_flat": ("leaf", None)}),
            (dict(state="sunk", parts=(), leaf=(540, 760, 270, 28, "#c88a3a", .45)), {"leaf_tilt": ("leaf", None)})]
    k = states(16, s16_build, jobs, median=38, deps=SETDEPS + (oak_leaf,))
    sunk = cur(st, "frog1", "head_topdown_open") == "eyes_retract"
    lf = act(st, "leaf"); d = cur(st, "leaf", None)
    with cam(c, st):
        put(c, k["sunk" if sunk else "open"])
        mp = act(st, "frog1").get("mudpop")
        if mp is not None and 0 < float(mp) < 1:     # one small mud bubble beside him swells and pops
            t = float(mp)
            if t < .8: B.sigh_bubble(c, 820, 1080, 6 + 16 * t / .8)
            else:
                p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.5, Color=skia.Color4f(.9, .88, .8, (1 - t) * 5))
                c.drawCircle(820, 1080, 22 + (t - .8) * 80, p)
        if d in ("tumble_a", "tumble_b", "land_on_f1"):
            pic = "leaf_tilt" if d == "tumble_b" else "leaf_flat"
            put_k(c, k[pic], 1.0, 540, 760, dx=lf.get("dx", 0.0), dy=lf.get("dy", 0.0), rot=lf.get("rot_add", 0.0))

# ====================================================================== SHOT 17: frog 2 in a shaft of sun, the thank-you wave


WAVE17 = 1723
def flag_pic(a, flag):
    """which baked foot-flag drawing: 'rest' / 'half' / 'a' 'b' 'c' (the three toe-circle keys), from drawing/drawing_b/blend/toe"""
    d, db, bl = a.get("drawing"), a.get("drawing_b"), float(a.get("blend") or 0.0)
    if db == flag and d != flag: lv = bl
    elif d == flag and db != flag: lv = 1 - bl
    elif d == flag: lv = 1.0
    else: lv = 0.0
    if lv < .25: return "rest"
    if lv < .8: return "half"
    toe = float(a.get("toe") or 0.0)
    return "abc"[int(toe * 3) % 3] if 0 < toe < 1 else "a"

def s17(c, f, st):
    jobs = [(dict(state="rest"), {"plate_rest": "full"}), (dict(parts=("frog",)), {"plate_rest_nc": "full"}),
            (dict(state="smile", parts=("frog",)), {"smile": "full"}),
            (dict(state="smile", flag=.5, parts=("frog",)), {"flag_half": "full"}),
            (dict(state="smile", flag=1.0, circle=0.0, parts=("frog",)), {"flag_a": "full"}),
            (dict(state="smile", flag=1.0, circle=1.2, parts=("frog",)), {"flag_b": "full"}),
            (dict(state="smile", flag=1.0, circle=-1.2, parts=("frog",)), {"flag_c": "full"}),
            (dict(state="smile"), {"crowd": ("crowd", ("wall",))}),
            (dict(state="smile", crowd_face="blank"), {"crowd_stall": ("crowd", ("wall",))})]
    k = states(17, s17_build, jobs, deps=SETDEPS + (flag_joints,))
    a = act(st, "frog2")
    d = cur(st, "frog2", "crouch_34R")
    pic = "plate_rest_nc" if d == "crouch_34R" else "smile"
    t = f - WAVE17
    if 0 <= t < 34:          # out 4 f, rock out-in three times (8 f each), back 6 f: 34 f with the foot up and the toes fanned
        if t < 4: pic = "flag_half"
        elif t < 28: pic = "flag_" + "bacacb"[min(5, (t - 4) // 4)]
        else: pic = "flag_a" if t < 31 else "flag_half"
    jaw = float(act(st, "crowd").get("jaw") or 0.0)
    stall = 0 <= t < 10 or jaw < .2
    with cam(c, st):
        put(c, k[pic])
        put(c, k["crowd_stall" if stall else "crowd"])
    motes(c, f, (220, 300, 900, 1200), n=18, seed=17, col=(1, .9, .6), alpha=.7, src=(560, 700))

# ====================================================================== SHOT 18: the leap and the starfish splat

SPLAT18 = (330, 760)
def s18(c, f, st):
    jobs = [(dict(state="leap"), {"leap": ("frog", None)}), (dict(state="crouch"), {"crouch": ("frog", None)}),
            (dict(parts=()), {"plate": "full"}), (dict(state="splat"), {"splat": "full", "splat_fr": ("frog", None)}),
            (dict(state="splat", parts=()), {"plate_splat": "full"}), (dict(state="peel"), {"peel": ("frog", None)})]
    k = states(18, s18_build, jobs, deps=SETDEPS + (set_side_wall,), protect=True)
    a = act(st, "frog2"); dx, dy = a.get("dx", 0.0), a.get("dy", 0.0)
    d = cur(st, "frog2", "crouch_profileL")
    with cam(c, st):
        if d in ("crouch_profileL", "leap_profileL"):
            put(c, k["plate"])
            put(c, k["crouch" if d == "crouch_profileL" else "leap"], dx=dx + (150 if d == "leap_profileL" else 0), dy=dy)
        elif d == "splat_starfish" and abs(dy) < .5:
            put(c, k["splat"])
        else:
            put(c, k["plate_splat"])
            put(c, k["peel" if d == "splat_peel" else "splat_fr"], dx=dx, dy=dy)

# ====================================================================== the wall from its foot, looking up (19, 26, 28)


# ====================================================================== SHOT 19: he drops back toward us; the print; the bullfrog nods

def s19(c, f, st):
    jobs = [(dict(), {"full": "full", "frog": ("frog", None)}), (dict(parts=()), {"plate": "full"}),
            (dict(parts=("c1",)), {"c1a": ("c1", ("wall",))}), (dict(parts=("c1",), c1nod=32), {"c1b": ("c1", ("wall",))})]
    k = states(19, s19_build, jobs, deps=SETDEPS + (set_wall_up,), protect=True)
    a = act(st, "frog2")
    nod = cur(st, "c1", "peer_over_small") == "nod_told_you"
    with cam(c, st):
        put(c, k["plate"]); put(c, k["c1b" if nod else "c1a"])
        # he falls back TOWARD us: grows 1.0 -> 1.3 and drops only 230 px, so his face stays near y 900-1000 and he stays in frame
        u = min(1.0, max(0.0, (f - 1872) / 32.0)); u2 = u * u
        put_k(c, k["frog"], 1 + .18 * u2, 540, 760, dx=-30 * u2, dy=230 * u2 + 6 * math.sin(f / 9.0) * (u >= 1))
    motes(c, f, (0, 300, 1080, 1500), n=12, seed=19)

# ====================================================================== SHOT 20: the launch, the skid in the drip, the flip

S20 = dict(coil=1948, leave=1953, slip=2010, land=2056, down=2080)     # keyed to the words: jumped 1953, slipped 2010, landed 2056
def s20(c, f, st):
    jobs = [(dict(state="crouch"), {"crouch": "full"}), (dict(state="coil"), {"coil": "full"}), (dict(parts=()), {"plate": "full"}),
            (dict(state="launch"), {"launch": ("frog", None)}),
            (dict(state="skid"), {"skid": ("frog", None)}), (dict(state="flip"), {"flip": ("frog", None)})]
    k = states(20, s20_build, jobs, deps=SETDEPS + (set_side_wall,), protect=True)
    T = S20
    with cam(c, st):
        if f < T["leave"]:
            put(c, k["crouch" if f < T["coil"] + 1 else "coil"])
        else:
            put(c, k["plate"])
            if f < T["slip"]:            # up the wall in 22 f, then clinging high by the print, still creeping up
                u = min(1.0, (f - T["leave"]) / 22.0)
                y = -110 * ease_out(u) - 20 * max(0.0, (f - T["leave"] - 22) / (T["slip"] - T["leave"] - 22))
                put_k(c, k["launch"], 1.0, 620, 860, dy=y)
            elif f < T["land"]:          # the foot skids out in the drip: he pops off and back, tipping, then drops
                u = (f - T["slip"]) / float(T["land"] - T["slip"])
                dx = 90 * ease_out(min(1, u * 2)); dy = -130 - 50 * math.sin(min(1, u * 1.6) * math.pi / 2) + 50 * max(0, u - .6) / .4   # lowered 220: the stretched skid kept his face in frame
                put_k(c, k["skid"], 1.0, 620, 860, dx=dx, dy=dy, rot=-12 * u)
            else:                        # the flip: half a turn on the way down, lands belly-up in the puddle on frame 2080, settles
                u = min(1.0, (f - T["land"]) / float(T["down"] - T["land"]))
                y = lerp(-130, 40, u * u); rot = 160 * (1 - u)
                if f >= T["down"]:
                    tt = f - T["down"]; y = 40 - 18 * math.exp(-tt / 4.0) * abs(math.sin(tt * .7))
                put_k(c, k["flip"], 1.0, 620, 860, dx=90 * (1 - u * .5), dy=y, rot=rot)
        # the drip off the print: a drop on a 40 f saw
        u = ((f - 1948) % 40) / 40.0
        x, y = 205, 420 + 680 * u * u
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.85, .93, 1, .8))
        c.drawOval(skia.Rect.MakeXYWH(x - 5, y - 7, 10, 14), p)
        c.drawCircle(x - 2, y - 3, 2, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))


# ====================================================================== SHOT 21: belly-up in the mud, the upside-down wave


def s21(c, f, st):
    # D1: the round-2 wave read as a kick and was cut; he lies belly-up grinning, breathing (the belly rises and falls)
    k = states(21, s21_build, [(dict(), {"rest": "full"}), (dict(parts=()), {"plate": "full"}), (dict(), {"fr": ("frog", None)})],
               deps=SETDEPS + (A_roll,), protect=True)
    br = 1 + .015 * math.sin((f - 2100) / 40.0 * 2 * math.pi)
    with cam(c, st):
        put(c, k["plate"]); put_k(c, k["fr"], br, 540, 860)


# ====================================================================== SHOT 25: the lock-in crouch, pupils to slits

def s25(c, f, st):
    jobs = [(dict(slit=0.0), {"open": "full"}), (dict(slit=1.0), {"slits": "full"})]
    k = states(25, s25_build, jobs, median=30, deps=SETDEPS)
    a = act(st, "frog2")
    slits = cur(st, "frog2", "lockin_crouch_34L") == "lockin_slits"
    with cam(c, st):
        put(c, k["slits" if slits else "open"])
        g = float(a.get("glint") or 0.0)
        if g > 0: glint(c, *GLINT25, 46 * ease_out(min(1.0, g)), min(1.0, g))

GLINT25 = (380, 560)
def glint(c, x, y, r, a):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .97, .85, .95 * a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2))
    for ang in (0, 90):
        c.save(); c.translate(x, y); c.rotate(ang + 15)
        path = skia.Path(); path.moveTo(-r, 0); path.quadTo(0, r * .12, r, 0); path.quadTo(0, -r * .12, -r, 0); c.drawPath(path, p); c.restore()
    p2 = skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .9, .6, .6 * a)); p2.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .3))
    c.drawCircle(x, y, r * .35, p2)


# ====================================================================== SHOT 26: three jumps up the wall, each higher

S26 = (2556, 2604, 2627)          # harder, higher, again: each new, higher position arrives 2 f after its word
def s26(c, f, st):
    jobs = [(dict(state="coil"), {"coil": "full"}), (dict(parts=()), {"plate": "full"}),
            (dict(state="jump", stretch=.85), {"j1": ("frog", None)}), (dict(state="jump", stretch=1.0), {"j2": ("frog", None)}),
            (dict(state="jump", stretch=1.15), {"j3": ("frog", None)}), (dict(parts=(), crowd=True), {"crowd": ("crowd", ("wall",))})]
    k = states(26, s26_build, jobs, deps=SETDEPS + (set_wall_up,), protect=True)
    if f < S26[0] - 4:
        with cam(c, st): put(c, k["coil"])
        return
    ys = (1000, 760, 520); sc = (1.0, .95, .9)
    idx = 0
    for i, fw in enumerate(S26):
        if f >= fw - 4: idx = i
    t = f - (S26[idx] - 4)                # 4 f launch into the new height, arriving on word + 0 .. +2, then the hang drifts up
    y0 = (1180 if idx == 0 else ys[idx - 1]); y1 = ys[idx]
    y = lerp(y0, y1, ease_out(min(1.0, t / 6.0))) - 14 * min(1.0, max(0, t - 6) / 40.0)
    with cam(c, st):
        put(c, k["plate"])
        if idx == 2: put(c, k["crowd"])
        put_k(c, k["j%d" % (idx + 1)], sc[idx], 540, 900, dy=y - 900)


# ====================================================================== SHOT 27: the rim row, long lens: heads track his arc


def s27(c, f, st):
    jobs = [(dict(), {"full_up": "full"}), (dict(parts=()), {"plate": "full"}),
            (dict(heads="level"), {"cr_lv": ("crowd", ("wall", "c2")), "c2_lv": ("c2", ("wall",))}),
            (dict(heads="up"), {"cr_up": ("crowd", ("wall", "c2")), "c2_up": ("c2", ("wall",))}),
            (dict(heads="down"), {"cr_dn": ("crowd", ("wall", "c2")), "c2_dn": ("c2", ("wall",))})]
    k = states(27, s27_build, jobs, median=40, deps=(set_rim_tele, cel, rim_crowd))
    a = act(st, "crowd")
    tag = {"heads_up": "up", "heads_down": "dn"}
    d = cur(st, "crowd", "row_balloon_tele")
    sub = {"drawing": a.get("c2.drawing"), "drawing_b": a.get("c2.drawing_b"), "blend": a.get("c2.blend")}
    d2 = cur({"actors": {"c2": sub}}, "c2", d) if sub["drawing"] else d
    with cam(c, st):
        put(c, k["plate"])
        put(c, k["cr_" + tag.get(d, "lv")])
        put(c, k["c2_" + tag.get(d2, "lv")])
    motes(c, f, (0, 200, 1080, 800), n=12, seed=27, col=(1, .8, .5))

# ====================================================================== SHOT 28: his silhouette crosses the sun on the rim line

def s28(c, f, st):
    jobs = [(dict(), {"head": "full"}), (dict(parts=("crowd",)), {"plate": "full"}),
            (dict(parts=(), heads="back"), {"plate0": "full"}),
            (dict(parts=("crowd",), heads="shout"), {"front": ("crowd", ("wall",))}),
            (dict(parts=("crowd",), heads="back"), {"back": ("crowd", ("wall",))}),
            (dict(state="sil", parts=("frog",)), {"sil": ("frog", None)})]
    jobs = jobs + [(dict(parts=("crowd",), heads="shut"), {"shut": ("crowd", ("wall",))}),
                   (dict(parts=("crowd",), state="head", heads="shout"), {"plate_h": "full"}),
                   (dict(state="head", parts=("frog",)), {"head_fr": ("frog", None)}),
                   (dict(parts=(), heads="shout"), {"plate_h0": "full"})]
    k = states(28, s28_build, jobs, median=44, deps=SETDEPS + (set_wall_up,), protect=True)
    a = act(st, "frog2")
    jaw = float(act(st, "crowd").get("jaw") or 0.0)
    if cur(st, "frog2", "head_up_lit_34L") != "silhouette_stretch":
        br = 1 + .012 * math.sin((f - 2751) / 70.0 * 2 * math.pi)
        with cam(c, st):
            put(c, k["plate_h0"])
            put(c, k["front" if (jaw > .35 and f < 2787) else "shut"])
            put_k(c, k["head_fr"], 1.0, 520, 1100, dy=act(st, "frog2").get("dy", 0.0), ky=br)
        return
    back = cur(st, "crowd", "rim_silhouettes") == "heads_back"
    u = float(a.get("arc") or 0.0)
    with cam(c, st):
        put(c, k["plate0"]); put(c, k["back" if back else "front"])
        # the arc: off the bottom edge with a push, slow across the sun disc, easing onto the rim line
        p = u + .13 * math.sin(2 * math.pi * u)   # lingers in the middle of the arc, over the sun
        x = lerp(560, 620, p); y = lerp(1150, 690, p) - 450 * math.sin(p * math.pi)   # the slow middle of the arc sits on the sun disc (560, 520)
        put_k(c, k["sil"], 1.0, 540, 600, dx=x - 540, dy=y - 600, rot=lerp(-30, 12, u))

# ====================================================================== SHOT 29: he lands on the rim and goes dead still


def s29(c, f, st):
    jobs = [(dict(), {"still": "full"}), (dict(look="down"), {"still_dn": "full"}),
            (dict(parts=("c1", "c4")), {"plate": "full"}),
            (dict(state="drop"), {"drop": ("frog", None)}), (dict(state="land"), {"land": ("frog", None)})]
    k = states(29, s29_build, jobs, median=42, deps=SETDEPS + (set_rim_eye,))
    a = act(st, "frog2")
    d = cur(st, "frog2", "drop_in")
    dn = cur(st, "c1", "heads_back_openmouth") == "stare_down"
    with cam(c, st):
        if d != "land_still_aura":
            put(c, k["plate"])
            if f >= 2883: put(c, k["drop"], dy=a.get("dy", -2000.0))
        elif f < 2898:
            put(c, k["plate"]); put(c, k["land"], dy=a.get("dy", 0.0))
        else:
            put(c, k["still_dn" if dn else "still"])
            t = float(a.get("drop") or 0.0)       # a drop slides off his orange toe, then nothing moves on him
            if 0 < t < 1:
                x, y = DROP29[0] + 4 * t, DROP29[1] + 40 * ease_in(t)
                p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.85, .95, 1, .85 * (1 - max(0, t - .8) * 5)))
                c.drawOval(skia.Rect.MakeXYWH(x - 6, y - 8, 12, 16), p)
                c.drawCircle(x - 2, y - 3, 2.5, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
    grass_front(c, f)
    motes(c, f, (0, 300, 1080, 1000), n=12, seed=29, src=(520, 520))

DROP29 = (720, 1040)
def grass_front(c, f):
    r = np.random.default_rng(291)
    for i in range(40):
        x = r.uniform(-20, 1100); y = r.uniform(1700, 1960); hh = r.uniform(120, 260); ph = r.uniform(0, 6.28)
        sway = 18 * math.sin(f / 22.0 + ph + x / 300)
        col = (.22, .3, .15) if r.random() < .6 else (.36, .44, .2)
        path = skia.Path(); path.moveTo(x - 6, y); path.quadTo(x + sway * .4, y - hh * .5, x + sway, y - hh); path.quadTo(x + sway * .4 + 4, y - hh * .5, x + 6, y)
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1)))


SHOTS = {12: s12, 13: s13, 14: s14, 15: s15, 16: s16, 17: s17, 18: s18, 19: s19, 20: s20, 21: s21, 25: s25, 26: s26, 27: s27,
         28: s28, 29: s29}
