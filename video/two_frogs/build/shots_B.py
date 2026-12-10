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
VER = "1"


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

def motes(c, f, box, n=14, seed=0, col=(1.0, .86, .6), size=(5, 11), speed=(.35, .9), alpha=.75, src=None):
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
def bake(builder, jobs, median=36.0, warm=.5, protect=False):
    """jobs: [(kwargs, {name: 'full' | ('plane tag', None) | ('plane tag', 'cut': [tags kept in front])})].
    The grade is measured on the FIRST job and fixed for every job (one grade per shot)."""
    out = {}; prm = None
    for kw, ex in jobs:
        layers, Lp, occl, planes = builder(**kw)
        if protect and "frog" in planes and planes["frog"].a.max() > 0:
            pa = planes["frog"].a.copy()
            for t2 in ("near",):
                if t2 in planes: pa *= 1 - planes[t2].a
            Lp["protect"] = pa
        img, prm2 = B.finish(layers, Lp, prm, median=median, occl=occl, warm=warm)
        if prm is None: prm = prm2
        for name, spec in ex.items():
            if spec == "full": out[name] = B.rgba8(img); continue
            tag = spec[0]; front = spec[1] if len(spec) > 1 and spec[1] else ()
            a = planes[tag].a.copy()
            for t2 in front: a *= 1 - planes[t2].a
            out[name] = B.sprite_of(img, a, pad=3)
    return out

def kept(sid, fn, deps, **args):
    return B.kept("s%s" % sid, fn, deps=deps, ver=VER, **args)

def sat_mask(*pls, k=.55):
    a = np.zeros((H, W), np.float32)
    for p in pls: a = np.maximum(a, p.a)
    return (a, k)


# ====================================================================== the pit seen from its floor, looking at the wall
def rim_fn(rim_y, bow=260.0):
    return lambda x: rim_y - bow * ((np.asarray(x, np.float32) - 540) / 700.0) ** 2
def foot_fn(foot_y, bow=80.0):
    return lambda x: foot_y + bow * ((np.asarray(x, np.float32) - 540) / 700.0) ** 2

def set_floor_up(rim_y=400, foot_y=1000, bow=260, fbow=80, seed=1, stops=None, sky_cols=("#f8dc98", "#f6bc66", "#ec9a5a"),
                 mud_stops=None, puddles=(), shaft=None, roots_n=12, sun=None, mud_on=True, wall_v_pow=1.0):
    """sky above a bowed rim (the far rim of a round pit, seen from inside), the wall in strata down to its foot, the mud floor.
    Returns planes dict (sky, wall, floor) and the sky mask."""
    rf, ff = rim_fn(rim_y, bow), foot_fn(foot_y, fbow)
    R_ = rf(XX); F_ = ff(XX)
    sky_a = np.clip((R_ - YY) + .5, 0, 1)
    wall_a = np.clip(YY - R_ + .5, 0, 1) * (np.clip(F_ - YY + .5, 0, 1) if mud_on else 1)
    floor_a = np.clip(YY - F_ + .5, 0, 1) if mud_on else np.zeros_like(YY)
    psky, pw, pf = Plane(), Plane(), Plane()
    B.sky(psky, sky_a, *sky_cols, y0=0, y1=float(rim_y) + 40, seed=seed)
    treeline(psky, rf, sky_a, seed=seed)
    v = np.clip((YY - R_) / np.maximum(F_ - R_, 1), 0, 1) ** wall_v_pow
    xu = XX / W
    B.earth(pw, wall_a, v, xu, stops=stops or B.WALL, seed=seed + 2, strata=10, stones=70, moss_top=.06)
    if shaft is not None:
        # the warm sun shaft slanting down the wall from the top left (x at the rim, width, x at the foot)
        xa, wa, xb, wb = shaft
        sp = Plane(); q = [(xa - wa / 2, rim_y - 400), (xa + wa / 2, rim_y - 400), (xb + wb / 2, foot_y + 300), (xb - wb / 2, foot_y + 300)]
        pw.add(poly(q), "#ffcf7a", alpha=.55, blur=40, clip=wall_a)
    if mud_on:
        B.mud(pf, floor_a, float(foot_y), seed=seed + 4, stops=mud_stops or B.MUD, puddles=puddles)
    B.grass_lip(pw, rf, seed=seed + 5, sun_x=sun[0] if sun else 200)
    r = np.random.default_rng(seed + 9)
    B.roots(pw, [(x, float(rf(x)) + r.uniform(6, 30), r.uniform(60, 190)) for x in r.uniform(-20, 1100, roots_n)], w=9, seed=seed)
    return dict(sky=psky, wall=pw, floor=pf), sky_a, rf, ff


def treeline(pl, rf, clip, seed=0, col="#6a5a4a", haze="#d8a070"):
    """treetop silhouettes in haze standing behind the rim (lead gate: the opening needs the forest against the sky)"""
    r = np.random.default_rng(seed + 40); tp = Plane()
    for i in range(16):
        x = r.uniform(-80, 1160); base = float(rf(x)) + 10; hh = r.uniform(80, 220); w_ = r.uniform(120, 260)
        tp.flat(poly([(x - 8, base), (x + 8, base), (x + 6, base - hh * .5), (x - 6, base - hh * .5)]), col)
        for k in range(4):
            cx = x + r.uniform(-.35, .35) * w_; cy = base - hh * r.uniform(.5, 1.0)
            tp.flat(ellipse(cx, cy, w_ * r.uniform(.25, .4), hh * r.uniform(.22, .35)), col, blur=2)
    a = tp.a * clip * .55
    rgb = np.array(D.C(col), np.float32) * .6 + np.array(D.C(haze), np.float32) * .4
    pl.rgb[:] = rgb * a[..., None] + pl.rgb * (1 - a[..., None])


def crowd_row(xs, rf, ppu=28.0, kinds=("c5", "c3", "c1", "c4", "c6", "c2"), face="shout", sacs=None, pitch=-28.0,
              head=(0, 0, 0), dy=0.0, nod=0.0, tint=("#8a6a70", .12), yaws=None, rim_k=1.5):
    """the hecklers small along the far rim, seen from below and back-lit: one Plane. nod: head pitch down (deg)."""
    pl = Plane()
    sacs = sacs or {}
    for i, (x, kind) in enumerate(zip(xs, kinds)):
        y = float(rf(x)) + dy
        sac = sacs.get(kind, .55)
        yaw = (yaws[i] if yaws else (x - 540) / 540 * -22)
        if kind == "c2": continue
        hd = (head[0], head[1] + nod, head[2])
        B.frog(pl, kind, pose="lounge", face=face if kind != "c5" else "weary", at=(x, y), ppu=ppu, yaw=yaw, pitch=pitch,
               anchor=(0, .6, .2), head=hd, sac=sac, tint=tint, rim_k=rim_k, up=.4, back=1.0, fill_k=.55)
        if kind == "c1" and "c2" in kinds:     # the Reply Guy rides on the bullfrog's head
            B.frog(pl, "c2", pose="sit", face=face, at=(x, y - ppu * 3.0), ppu=ppu, yaw=yaw, pitch=pitch, anchor=(0, .3, .2),
                   head=hd, sac=sacs.get("c2", .4), tint=tint, rim_k=rim_k, up=.4, fill_k=.55)
    return pl


def light_up(sun, sky_a, rays_k=.5, glow_k=.55, haze=(), motes=None, bloom=(.82, .32, (1, .84, .62)), vig=.16, sat=.97):
    return dict(sun=sun, glow=[(sun[0], sun[1], 520, (1, .78, .45), glow_k, 1.6), (sun[0], sun[1], 160, (1, .9, .7), .6, 2.0)],
                rays=dict(mask=sky_a, src=sun, k=rays_k, length=.75, tint=(1, .8, .55)), haze=list(haze), motes=motes,
                bloom=bloom, vig=vig, sat=sat)




# ====================================================================== generic kept-state shot
def frog_box_bottom(pl):
    b = B.alpha_box(pl); return b[3] if b else 1000

def contact(pl, x, y, rx, ry, k=.5):
    pl.multiply(ellipse(x, y, rx, ry), (k, k * .95, k * 1.0), blur=max(6, ry * .4))

def states(sid, builder, jobs, median=40.0, warm=.35, deps=(), protect=False):
    """bake jobs once (one fixed grade, measured on the first job) and keep them; protect: the hero frog stays opaque
    (no glow / rays / haze / bloom over him)"""
    return kept(sid, lambda: bake(builder, jobs, median=median, warm=warm, protect=protect), deps=(builder, bake) + tuple(deps),
                jobs=repr(jobs), median=median, protect=protect)

SETDEPS = (set_floor_up, crowd_row, light_up, frog_box_bottom, contact)


# ====================================================================== SHOT 12: frog 1 in the mud looks up at the row
def s12_build(state="rest", parts=("frog", "crowd"), crowd_face="shout"):
    P, sky_a, rf, ff = set_floor_up(rim_y=400, foot_y=850, seed=12, puddles=[(180, 1130, 150, 22), (240, 1600, 230, 52), (880, 1760, 190, 44), (930, 1240, 110, 18)],
                                    sun=(200, 250))
    pf = P["floor"]
    B.pebbles(pf, (0, 1120, 1080, 1900), 26, seed=3)
    for (x, y, s_, a) in ((120, 1240, 60, 30), (930, 1180, 48, -50), (700, 1780, 80, 70)):
        B.dead_leaf(pf, x, y, s_, a)
    crowd = crowd_row([130, 315, 520, 735, 920, 1010], rf, ppu=40, dy=-8, face=crowd_face) if "crowd" in parts else Plane()
    fr = Plane()
    look_up = state == "look_up"
    B.frog(fr, "frog1", pose="sit", face="deflated" if look_up else "sleepy", at=(520, 760), ppu=118, yaw=-34, pitch=6,
           anchor=(0, 1.9, .9), head=(-8, -24, 0) if look_up else (-4, 0, 0), up=.9, back=.7, side=-.3, fill_k=.9,
           look=(.1, .95) if look_up else (0, .1))
    yb = frog_box_bottom(fr)
    contact(pf, 520, yb - 18, 330, 50, .45)
    if "frog" not in parts: fr = Plane()
    pf.add(ellipse(520, yb - 14, 360, 30), "#e8c890", alpha=.2, blur=6)
    fg = Plane(); B.fg_mounds(fg, [(-60, 1900, 330, 170), (1150, 1840, 300, 200), (80, 1650, 120, 60)], seed=12)
    layers = [(P["sky"], {}), (crowd, dict(blur=.6, haze=.08, haze_col=(.95, .75, .55))), (P["wall"], {}), (pf, {}), (fr, {}), (fg, dict(blur=9))]
    sun = (230, 300)
    L = light_up(sun, sky_a, haze=[(380, 520, (.95, .78, .58), .22), (800, 900, (.62, .7, .76), .2)],
                 motes=dict(box=(0, 300, 1080, 1100), n=40, seed=12, col="#fff0c8", k=.5))
    L["sat_masks"] = [sat_mask(fr, k=.4)]
    return layers, L, np.maximum(crowd.a, P["wall"].a), dict(frog=fr, crowd=crowd, wall=P["wall"])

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
        put_k(c, k["fr_up" if d == "look_up" else "fr_rest"], 1.0, 520, 860, dy=a.get("dy", 0.0), ky=br)
    motes(c, f, (0, 280, 1080, 1100), n=12, seed=12, src=(230, 300))


# ====================================================================== SHOT 13: high from the far rim; frog 1 nods with the row
def s13_build(crowd_nod=0.0, f1="up", f2="look_rim", parts=("crowd", "f1", "f2")):
    P, sky_a, rf, ff = set_floor_up(rim_y=390, bow=-70, foot_y=650, fbow=-90, seed=13, roots_n=10, sun=(300, 120),
                                    puddles=[(160, 1180, 170, 40), (870, 1400, 190, 50), (520, 1700, 240, 60), (930, 1010, 90, 18)])
    pf = P["floor"]; B.pebbles(pf, (0, 700, 1080, 1900), 34, seed=13, yscale=.75)
    for (x, y, s_, a) in ((200, 860, 44, 20), (980, 1200, 50, -60), (330, 1520, 70, 120), (800, 1820, 76, 40)):
        B.dead_leaf(pf, x, y, s_, a)
    crowd = Plane()
    if "crowd" in parts:
        crowd = crowd_row([110, 290, 470, 660, 850, 1000], rf, ppu=40, pitch=-6, dy=6, head=(0, 18, 0), nod=crowd_nod,
                          yaws=[25, 12, 4, -6, -14, -24])
    p1, p2 = Plane(), Plane()
    if "f1" in parts:
        hd = (-10, -30, 0) if f1 == "up" else (-10, 6, 0)
        B.frog(p1, "frog1", pose="sit", face="hopeful", at=(460, 820), ppu=90, yaw=-24, pitch=42, anchor=(0, 1.9, .9),
               head=hd, up=.6, back=.5, fill_k=.9, look=(0, .9) if f1 == "up" else (0, .5))
        contact(pf, 470, frog_box_bottom(p1) - 30, 230, 60, .5)
    if "f2" in parts:
        if f2 == "look_rim":
            B.frog(p2, "frog2", pose="sit", face="curious", at=(770, 900), ppu=78, yaw=40, pitch=42, anchor=(0, 1.9, .9),
                   head=(0, -26, 0), up=.6, back=.5, fill_k=.9, look=(0, .9))
        else:
            B.frog(p2, "frog2", pose="sit", face="wide", at=(770, 900), ppu=78, yaw=40, pitch=42, anchor=(0, 1.9, .9),
                   head=(38, 4, 10), up=.6, back=.5, fill_k=.9, look=(.9, .1))
        contact(pf, 770, frog_box_bottom(p2) - 26, 200, 50, .5)
    layers = [(P["sky"], {}), (P["wall"], {}), (crowd, dict(blur=.4)), (pf, {}), (p1, {}), (p2, {})]
    L = light_up((300, 60), sky_a, rays_k=.35, haze=[(560, 680, (.7, .74, .78), .2)], motes=dict(box=(0, 300, 1080, 1300), n=40, seed=13, k=.4))
    L["sat_masks"] = [sat_mask(p1, p2, crowd, k=.4)]
    return layers, L, np.maximum(crowd.a, P["wall"].a), dict(crowd=crowd, f1=p1, f2=p2)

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
def set_side_wall(edge=(300, 220), seed=14, rim_y=180, mud_y=1160, warm=False, print_at=None, drip=False, puddle=None):
    """the far pit behind (soft), the near wall panel on the left (x < edge at the top .. edge at the bottom), the mud"""
    P, sky_a, rf, ff = set_floor_up(rim_y=rim_y, bow=120, foot_y=mud_y - 120, fbow=40, seed=seed, roots_n=8, sun=(150, 60),
                                    stops=[(0, "#b08a5a"), (.4, "#8a7458"), (1, "#5e6a6a")],
                                    puddles=[(760, mud_y + 140, 170, 26), (980, mud_y + 420, 140, 34)])
    far = P["wall"]; pf = P["floor"]
    B.pebbles(pf, (300, mud_y, 1080, 1900), 22, seed=seed)
    near = Plane()
    xt, xb = edge
    r0 = np.random.default_rng(seed + 1)
    edge_pts = [(lerp(xt, xb, t) + 38 * math.sin(t * 9 + seed) + r0.uniform(-14, 14), -60 + t * 2050) for t in np.linspace(0, 1, 26)]
    shape = D.spline([(-80, -60)] + edge_pts + [(-80, 1990)], t=.8)
    a = rast(shape).full()
    v = np.clip(YY / H, 0, 1)
    xu = np.clip(XX / max(1, xt), 0, 1)
    B.earth(near, a, v * .8 + .1, xu, stops=B.WALL_WARM if warm else B.WALL, seed=seed + 20, strata=6, stones=40, scale=1.6, wet=.8)
    # the lit edge of the wall (the face toward the light)
    # form: the wall bulges toward us (dark at the back, a lit lip at the edge facing the light) + a warm rim and the ink
    dx = np.clip(XX / np.maximum(1, xt), 0, 1)
    near.multiply(rast(shape), (.7, .66, .66), alpha=1.0)
    near.rgb *= (.75 + .45 * dx[..., None]) ** 1.0 * np.where(a[..., None] > 0, 1, 1)
    near.stroke(edge_pts, 30, 30, col="#e8b070", alpha=.45, taper=(0, 0), clip=a)
    near.ink(D.spline(edge_pts, closed=False), 7, col=(.2, .15, .12), alpha=.8)
    for (x, y) in edge_pts[2:-2:3]:             # moss clumps and grass on the ledges of the edge
        B.grass_lip(near, lambda q, y=y: y, x0=x - 50, x1=x + 30, n=12, h=(14, 34), seed=int(y), sun_x=0)
    r = np.random.default_rng(seed)
    B.roots(near, [(r.uniform(20, xt), r.uniform(60, 900), r.uniform(80, 200)) for _ in range(6)], w=12, seed=seed + 3)
    if print_at is not None:
        B.wet_print(near, *print_at, seed=seed)
    if drip and print_at is not None:
        x, y, s_ = print_at[:3]
        for k_ in range(3):
            xx = x + (k_ - 1) * s_ * .25
            near.multiply(D.taper_poly([(xx, y + s_ * .5), (xx + 6, y + s_ * 1.5), (xx + 20, mud_y + 40)], 16, 8, (0, .05)), (.45, .4, .38), alpha=.9)
            near.add(D.taper_poly([(xx - 3, y + s_ * .5), (xx + 3, y + s_ * 1.5), (xx + 17, mud_y + 40)], 4, 3, (0, .05)), "#ffe0b0", alpha=.5)
    if puddle is not None:
        B.mud(pf, np.zeros((H, W), np.float32), mud_y, puddles=[puddle])
    return dict(sky=P["sky"], far=far, floor=pf, near=near), sky_a


# ====================================================================== SHOT 14: frog 1 at the top of a weak jump folds and drops
def s14_build(state="top", parts=("frog",)):
    P, sky_a = set_side_wall(edge=(110, 160), seed=14)
    fr = Plane()
    if "frog" in parts:
        if state == "top":
            j = {n: dict(knee=(s_ * 1.2, 1.0, -2.55), ankle=(s_ * 1.0, .55, -3.4), foot=(s_ * 1.2, .2, -3.0), fdir=(s_ * .3, -.4, .6))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog1", pose="leap", face="deflated", at=(555, 760), ppu=150, yaw=70, pitch=2, anchor=(0, 1.4, 0),
                   joints=j, up=.8, back=.6, fill_k=.9, look=(0, -.4))
        else:
            B.frog(fr, "frog1", pose="sit", face="weary", at=(555, 760), ppu=150, yaw=70, pitch=2, anchor=(0, 1.4, 0),
                   head=(0, 14, 0), up=.8, back=.6, fill_k=.9)
    layers = [(P["sky"], dict(blur=2)), (P["far"], dict(blur=2.5, haze=.25, haze_col=(.8, .76, .7))), (P["floor"], dict(blur=1.5)),
              (fr, {}), (P["near"], {})]
    L = light_up((150, 40), sky_a, rays_k=.45, haze=[(200, 500, (.96, .8, .6), .18)], motes=dict(box=(250, 100, 1080, 1100), n=40, seed=14, k=.45))
    L["sat_masks"] = [sat_mask(fr, k=.4)]
    return layers, L, P["near"].a, dict(frog=fr, near=P["near"])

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
def s15_build(state="belly", parts=("frog",)):
    P, sky_a, rf, ff = set_floor_up(rim_y=330, bow=200, foot_y=960, fbow=20, seed=15, roots_n=8, sun=(260, 160),
                                    puddles=[(160, 1500, 200, 40), (900, 1700, 200, 46)])
    pf = P["floor"]
    for (x, y, s_, a) in ((90, 1180, 50, 40), (960, 1260, 56, -30), (620, 1820, 80, 10)):
        B.dead_leaf(pf, x, y, s_, a)
    B.pebbles(pf, (0, 1000, 1080, 1900), 18, seed=15)
    fr = Plane()
    if "frog" in parts:
        chin = state == "chin"
        info, cm, frg = B.frog(fr, "frog1", pose="sit", face="warm" if not chin else "sleepy", at=(515, 800 if not chin else 860), ppu=195,
                               yaw=34, pitch=2, anchor=(0, 1.9, .9), head=(6, -6, 0) if not chin else (6, -14, 0), up=.9, back=.6,
                               fill_k=.95, lid=.5 if not chin else .62, corners=.8)
        B.sink(fr, frg, cm, info["M"], .95 if not chin else 1.55)
        # rings in the mud round him
        for k_, (rx, ry) in enumerate(((330, 44), (420, 58), (520, 72))):
            pf.ink(ellipse(540, 960 + k_ * 10, rx, ry), 3, col="#c8c0a8", alpha=.35 - k_ * .08)
        contact(pf, 540, 965, 300, 30, .55)
    layers = [(P["sky"], {}), (P["wall"], dict(blur=1.0)), (pf, {}), (fr, {})]
    L = light_up((260, 170), sky_a, rays_k=.4, haze=[(880, 1000, (.72, .76, .8), .25)], motes=dict(box=(0, 300, 1080, 950), n=30, seed=15, k=.4))
    L["sat_masks"] = [sat_mask(fr, k=.4)]
    return layers, L, P["wall"].a, dict(frog=fr)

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
def oak_leaf(pl, x, y, s, ang, col="#c88a3a", flip=1.0):
    """the oak leaf (lobed, midrib, veins), seen flat; flip < 1 squashes it across (tumbling)"""
    lobes = 5; pts = []
    for i in range(60):
        t = i / 60
        yy = -1 + 2 * t
        wdt = .48 * math.sin(math.pi * min(1, t * 1.05)) ** .8 * (1 + .28 * abs(math.sin(t * math.pi * lobes)))
        pts.append((wdt * flip, yy))
    pts = pts + [(-px, py) for px, py in pts[::-1]]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P_ = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    form(pl, D.spline(P_[::2]), col, light=(-.4, -.6, .6), ink=max(3, s * .04), ink_col=(.22, .13, .07), grad=.55, core=.2,
         rim="#ffe0a0", rim_k=.5, rim_dir=(-.4, -1, 0))
    tip = (x - sa * s * -1.0, y + ca * s * -1.0)
    base = (x + sa * s * 1.0, y - ca * s * 1.0)
    stem = (x + sa * s * 1.25, y - ca * s * 1.25)
    pl.stroke([stem, base, (x, y), tip], max(3, s * .045), max(1.5, s * .02), col="#7a4a1e", taper=(0, .4))
    for k in range(4):
        u = -.6 + k * .38
        cx, cy = x - sa * s * u * -1 * -1, y + ca * s * u
        for sd in (-1, 1):
            ex = cx + (ca * .34 * sd * flip - sa * .18) * s; ey = cy + (sa * .34 * sd * flip + ca * .18) * s
            pl.stroke([(cx, cy), (ex, ey)], max(1.5, s * .02), 1, col="#8a5a26", alpha=.7, taper=(0, .5))

def s16_build(state="open", leaf=None, parts=("frog",)):
    pf = Plane(); full = np.ones((H, W), np.float32)
    B.mud(pf, full, 0, seed=16, top_down=True, stops=[(0, "#8c969c"), (.5, "#646e76"), (1, "#4c545e")])
    # the sky slit mirrored in the wet mud at the top of the frame
    pf.add(D.path_union(ellipse(560, 330, 640, 120)), "#e8d0a0", alpha=.55, blur=50)
    pf.add(ellipse(500, 300, 360, 46), "#fff0c8", alpha=.35, blur=24)
    B.pebbles(pf, (0, 1100, 1080, 1900), 16, seed=16, yscale=.85)
    for (x, y, s_, a) in ((150, 1500, 60, 30), (950, 1300, 52, -70)):
        B.dead_leaf(pf, x, y, s_, a)
    for k_, rr in enumerate((330, 400, 470)):
        pf.ink(ellipse(540, 830, rr, rr * .9), 3, col="#c8c4b0", alpha=.3 - k_ * .07)
    fr = Plane()
    if "frog" in parts:
        sunk = state == "sunk"
        info, cm, frg = B.frog(fr, "frog1", pose="sit", face="calm" if not sunk else "closed", at=(540, 860), ppu=190, yaw=0, pitch=55,
                               anchor=(0, 1.9, .9), head=(0, -8, 0), up=1.0, back=.3, side=-.2, fill_k=.9, look=(0, 0), lid=.3 if not sunk else 1.0)
        B.sink(fr, frg, cm, info["M"], 1.75 if not sunk else 2.15)
        contact(pf, 540, 830, 230, 200, .6)
    lp = Plane()
    if leaf is not None:
        oak_leaf(lp, *leaf)
    layers = [(pf, {}), (fr, {}), (lp, {})]
    L = dict(glow=[(520, 300, 600, (.9, .85, .7), .25, 1.6)], haze=[], bloom=(.85, .25, (1, .88, .7)), vig=.18, sat=1.0,
             motes=dict(box=(0, 200, 1080, 1300), n=25, seed=16, col="#e8f0ff", k=.35))
    L["sat_masks"] = [sat_mask(fr, lp, k=.4)]
    return layers, L, None, dict(frog=fr, leaf=lp)

LEAF16 = (540, 760, 270, 28)          # where the leaf rests: over his head like a blanket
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
def flag_joints(level, circle=0.0):
    """the foot-flag on the near (right) hind leg: 0 rest .. .5 half out .. 1 straight out sideways, circle turns the foot"""
    if level <= 0: return None
    if level < .9:
        return {"L": dict(knee=(2.0, 1.4, -.8), ankle=(2.6, 1.9, -1.1), foot=(3.1, 2.4, -.8), fdir=(.6, .7, .5), spread=1.5)}
    rk = math.sin(circle)          # the rock: the raised foot tips out and back
    return {"L": dict(knee=(2.1, 1.6, -.9), ankle=(2.8 + .15 * rk, 2.45, -1.0), foot=(3.35 + .45 * rk, 3.15 - .15 * abs(rk), -.7),
                      fdir=(.45 + .4 * rk, .85, .45), spread=1.8)}

def s17_build(state="rest", flag=0.0, circle=0.0, crowd_face="shout", parts=("frog", "crowd")):
    P, sky_a, rf, ff = set_floor_up(rim_y=400, foot_y=850, seed=17, puddles=[(200, 1180, 150, 22), (240, 1640, 230, 52), (900, 1780, 170, 40)],
                                    sun=(200, 250), shaft=(240, 260, 600, 520), stops=B.WALL_WARM)
    pf = P["floor"]; B.pebbles(pf, (0, 1120, 1080, 1900), 24, seed=17)
    pf.add(poly([(260, 800), (900, 800), (1100, 1300), (100, 1300)]), "#ffc870", alpha=.35, blur=60)
    crowd = Plane()
    if "crowd" in parts:
        crowd = crowd_row([130, 315, 520, 735, 920, 1010], rf, ppu=40, dy=-8, face=crowd_face)
    fr = Plane()
    if "frog" in parts:
        up = state != "rest"
        B.frog(fr, "frog2", pose="sit", face=("smile" if flag > 0 else "bright") if up else "hopeful", at=(560, 760), ppu=132, yaw=-34, pitch=6,
               anchor=(0, 1.9, .9), head=(-6, -22, 0) if up else (-4, -4, 0), joints=flag_joints(flag, circle), up=.9, back=.6, side=-.35,
               fill_k=1.0, rim="#ffe0a0", rim_k=1.4, look=(.1, .9) if up else (0, .2))
        contact(pf, 560, frog_box_bottom(fr) - 22, 340, 50, .45)
    fg = Plane(); B.fg_mounds(fg, [(-60, 1900, 330, 170), (1150, 1860, 300, 200)], seed=17)
    layers = [(P["sky"], {}), (crowd, dict(blur=.6)), (P["wall"], {}), (pf, {}), (fr, {}), (fg, dict(blur=9))]
    sun = (230, 300)
    shaft = np.clip(rast(poly([(110, 300), (370, 300), (860, 1300), (340, 1300)])).full(), 0, 1)
    L = light_up(sun, sky_a, rays_k=.55, haze=[(380, 520, (1, .8, .55), .25)], motes=dict(box=(200, 300, 900, 1200), n=60, seed=17, col="#ffe8b0", k=.7))
    L["glow"].append((560, 700, 520, (1, .72, .38), .35, 1.4))
    L["rays"] = dict(mask=np.maximum(sky_a, shaft * .25), src=sun, k=.55, length=.8, tint=(1, .78, .5))
    L["sat_masks"] = [sat_mask(fr, k=.6)]
    return layers, L, np.maximum(crowd.a, P["wall"].a), dict(frog=fr, crowd=crowd, wall=P["wall"])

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
def s18_build(state="leap", parts=("frog",)):
    P, sky_a = set_side_wall(edge=(520, 430), seed=18, warm=True, rim_y=150)
    fr = Plane()
    if "frog" in parts:
        if state == "leap":
            j = {n: dict(knee=(s_ * 1.6, 1.3, -2.3), ankle=(s_ * 1.3, 1.9, -3.1), foot=(s_ * 1.7, 1.6, -3.9), fdir=(s_ * .3, -.2, -.9))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="lockin", at=(330, 760), ppu=112, yaw=62, pitch=10, anchor=(0, 1.4, -1.5), joints=j,
                   up=.8, back=.7, fill_k=1.0, rim_k=1.4, look=(0, .1))
        elif state == "crouch":         # crouched at the wall foot, profile left, eyes on the wall (placed by the beats' dx 380, dy 180)
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(300, 760), ppu=108, yaw=70, pitch=4, anchor=(0, 1.3, .7),
                   head=(0, -14, 0), up=.8, back=.7, fill_k=1.0, rim_k=1.4, look=(0, .4))
        else:
            # flat on the wall: the splat pose seen square on its back, head turned to us, cheek squashed; peel = belly lifting off
            B.frog(fr, "frog2", pose="splat", face="dazed", at=(330, 760), ppu=118, yaw=0, pitch=72 if state == "splat" else 58,
                   roll=172, anchor=(0, .6, -.6), head=(-55, 10, -20), up=.8, back=.4, fill_k=1.0, rim_k=1.2, look=(-.5, .2), lid=0.0)
    if state in ("splat", "peel"):
        P["near"].multiply(B.ellipse(330, 800, 300, 260), (.72, .64, .6), blur=30)      # the soaked shadow round him
    layers = [(P["sky"], dict(blur=2)), (P["far"], dict(blur=2.5, haze=.25, haze_col=(.85, .75, .6))), (P["floor"], dict(blur=1.5)),
              (P["near"], {}), (fr, {})]
    L = light_up((140, 40), sky_a, rays_k=.5, haze=[(150, 450, (1, .82, .58), .2)], motes=dict(box=(500, 100, 1080, 1100), n=40, seed=18, k=.5))
    L["sat_masks"] = [sat_mask(fr, k=.6)]
    return layers, L, P["near"].a, dict(frog=fr)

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
def set_wall_up(rim_y=300, bow=160, seed=19, sky_cols=("#f8dc98", "#f6bc66", "#ec9a5a"), stops=None, print_at=None, sun=(300, 150)):
    P, sky_a, rf, ff = set_floor_up(rim_y=rim_y, bow=bow, foot_y=2400, fbow=0, seed=seed, mud_on=False, sky_cols=sky_cols,
                                    stops=stops or B.WALL_WARM, roots_n=16, sun=sun, wall_v_pow=.55)
    if print_at is not None: B.wet_print(P["wall"], *print_at, seed=seed)
    # warm bounce off the wet pit floor behind the camera: the foot of the wall is never a black hole
    P["wall"].add(ellipse(540, 1820, 1000, 520), "#e0a46a", alpha=.6, blur=140, clip=P["wall"].a)
    P["wall"].add(ellipse(300, 1500, 500, 260), "#e8b880", alpha=.18, blur=90, clip=P["wall"].a)
    return P, sky_a, rf


# ====================================================================== SHOT 19: he drops back toward us; the print; the bullfrog nods
def s19_build(c1nod=0.0, parts=("frog", "c1")):
    P, sky_a, rf = set_wall_up(rim_y=330, seed=19, print_at=(250, 470, 170, -12))
    c1 = Plane(); fr = Plane()
    if "c1" in parts:
        B.frog(c1, "c1", pose="lounge", face="unmoved", at=(560, float(rf(560)) - 8), ppu=84, yaw=-4, pitch=-48, anchor=(0, .7, .9),
               head=(0, 26 + c1nod, 0), up=.4, back=1.0, fill_k=.6, rim_k=1.5, tint=("#8a6a70", .15), look=(0, -.9))
    if "frog" in parts:
        B.frog(fr, "frog2", pose="splat", face="dazed", at=(540, 820), ppu=112, yaw=38, pitch=-18, anchor=(0, .6, -.5),
               M=((0, 0, 0), B.A()._rot(0, -30, 0), 1.0), head=(0, 34, 0), up=.7, back=.6, fill_k=.75, rim="#ffd27a", rim_k=1.8,
               look=(0, 0))
    layers = [(P["sky"], {}), (c1, dict(blur=.5)), (P["wall"], {}), (fr, {})]
    L = light_up((380, 160), sky_a, rays_k=.5, haze=[(260, 420, (1, .82, .6), .22)], motes=dict(box=(0, 300, 1080, 1500), n=40, seed=19, k=.5))
    L["sat_masks"] = [sat_mask(fr, c1, k=.6)]
    return layers, L, np.maximum(c1.a, P["wall"].a), dict(frog=fr, c1=c1, wall=P["wall"])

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
def s20_build(state="crouch", parts=("frog",)):
    P, sky_a = set_side_wall(edge=(380, 300), seed=20, warm=True, rim_y=150, mud_y=1150, print_at=(200, 330, 170, 0), drip=True,
                             puddle=(330, 1215, 260, 50))
    fr = Plane()
    if "frog" in parts:
        if state == "crouch":
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(590, 900), ppu=132, yaw=48, pitch=6, anchor=(0, 1.3, .7),
                   up=.8, back=.6, fill_k=1.0, rim_k=1.4, look=(0, .5))
        elif state == "coil":        # coiled deep: haunches up, chin up, eyes on the top of the wall
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(590, 925), ppu=132, yaw=48, pitch=6, anchor=(0, 1.3, .7),
                   head=(0, -22, 0), up=.8, back=.6, fill_k=1.0, rim_k=1.4, look=(0, .95))
        elif state == "launch":       # leaving the puddle up the wall: stretched, face to us three-quarter
            j = {n: dict(knee=(s_ * 1.05, 1.15, -2.9), ankle=(s_ * 1.2, 1.0, -4.0), foot=(s_ * 1.4, .9, -4.7)) for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="lockin", at=(620, 860), ppu=118, yaw=40, pitch=-6, anchor=(0, 1.4, -1.0),
                   M=((0, 0, 0), B.A()._rot(0, -50, 0), 1.0), head=(0, 24, 0), joints=j, up=.8, back=.6, fill_k=.9, rim="#ffd27a",
                   rim_k=1.6, look=(0, .9))
        elif state == "skid":
            j = {"R": dict(knee=(-1.6, .2, -2.6), ankle=(-1.4, -.9, -3.0), foot=(-1.9, -1.4, -2.4), fdir=(-.4, -.8, .4))}
            B.frog(fr, "frog2", pose="leap", face="wide", at=(620, 860), ppu=130, yaw=70, pitch=4, roll=-110, anchor=(0, 1.4, -1.0),
                   joints=j, up=.8, back=.6, fill_k=1.0, rim_k=1.4, look=(0, .3))
        else:
            B.frog(fr, "frog2", pose="lifted", face="gasp", at=(620, 860), ppu=130, yaw=20, pitch=-10, roll=180, anchor=(0, 1.0, 0),
                   paddle=.6 if False else 0.0, up=.8, back=.6, fill_k=1.0, rim_k=1.4, look=(0, .5))
    layers = [(P["sky"], dict(blur=2)), (P["far"], dict(blur=2.5, haze=.25, haze_col=(.85, .75, .6))), (P["floor"], dict(blur=1.0)),
              (P["near"], {}), (fr, {})]
    L = light_up((140, 40), sky_a, rays_k=.5, haze=[(150, 450, (1, .82, .58), .2)], motes=dict(box=(380, 100, 1080, 1100), n=40, seed=20, k=.5))
    L["sat_masks"] = [sat_mask(fr, k=.6)]
    return layers, L, P["near"].a, dict(frog=fr)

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
                y = -330 * ease_out(u) - 20 * max(0.0, (f - T["leave"] - 22) / (T["slip"] - T["leave"] - 22))
                put_k(c, k["launch"], 1.0, 620, 860, dy=y)
            elif f < T["land"]:          # the foot skids out in the drip: he pops off and back, tipping, then drops
                u = (f - T["slip"]) / float(T["land"] - T["slip"])
                dx = 90 * ease_out(min(1, u * 2)); dy = -350 - 70 * math.sin(min(1, u * 1.6) * math.pi / 2) + 160 * max(0, u - .6) / .4
                put_k(c, k["skid"], 1.0, 620, 860, dx=dx, dy=dy, rot=-12 * u)
            else:                        # the flip: half a turn on the way down, lands belly-up in the puddle on frame 2080, settles
                u = min(1.0, (f - T["land"]) / float(T["down"] - T["land"]))
                y = lerp(-250, 40, u * u); rot = 160 * (1 - u)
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
def s21_build(flag=0.0, circle=0.0, parts=("frog",)):
    pf = Plane(); full = np.ones((H, W), np.float32)
    B.mud(pf, full, 0, seed=21, top_down=True, stops=[(0, "#9a8e78"), (.5, "#76705e"), (1, "#5c5648")])
    pf.add(ellipse(540, 230, 700, 150), "#ffd890", alpha=.5, blur=60)          # the sky behind the camera's top edge, mirrored
    for k_, rr in enumerate((360, 430, 500)):
        pf.ink(ellipse(540, 860, rr, rr * .85), 4, col="#e8d8b0", alpha=.35 - k_ * .08)
    B.pebbles(pf, (0, 1180, 1080, 1900), 16, seed=21, yscale=.85)
    for (x, y, s_, a) in ((150, 380, 54, 20), (930, 1500, 60, -60), (160, 1640, 66, 100)):
        B.dead_leaf(pf, x, y, s_, a)
    fr = Plane()
    if "frog" in parts:
        j = None
        if flag > 0:
            lvl = flag; ca, sa = math.cos(circle), math.sin(circle)
            j = {"L": dict(knee=(2.4, .6 + .3 * lvl, -1.4), ankle=(3.2 + .5 * lvl, .9 + .4 * lvl + .2 * sa, -1.9 + .3 * ca),
                           foot=(3.9 + .7 * lvl, 1.2 + .5 * lvl + .3 * sa, -1.7 + .35 * ca), fdir=(.9, .3 + .2 * sa, .2 * ca), spread=1.45)}
        info, cm, frg = B.frog(fr, "frog2", pose="splat", face="bright", corners=-1.0, lid=.25, at=(540, 760), ppu=140, yaw=0, pitch=46,
                               anchor=(0, .6, -.5), M=((0, 0, 0), A_roll(), 1.0), head=(0, 82, 0), joints=j, up=.6, back=0.2, side=-.2,
                               fill_k=.6, rim="#ffd27a", rim_k=1.6, look=(0, .3), tint=("#c0a080", .15))
    contact(pf, 540, 860, 330, 300, .6)
    layers = [(pf, {}), (fr, {})]
    L = dict(glow=[(540, 240, 600, (1, .8, .5), .35, 1.6)], haze=[], bloom=(.82, .3, (1, .86, .62)), vig=.16, sat=1.0,
             motes=dict(box=(0, 200, 1080, 1300), n=25, seed=21, k=.4))
    L["sat_masks"] = [sat_mask(fr, k=.6)]
    return layers, L, None, dict(frog=fr)

def A_roll():
    """the frog frame turned belly-up (rolled 180 about its own length)"""
    return B.A()._rot(0, 0, 180)

def s21(c, f, st):
    # D1: the round-2 wave read as a kick and was cut; he lies belly-up grinning, breathing (the belly rises and falls)
    k = states(21, s21_build, [(dict(), {"rest": "full"}), (dict(parts=()), {"plate": "full"}), (dict(), {"fr": ("frog", None)})],
               deps=SETDEPS + (A_roll,), protect=True)
    br = 1 + .015 * math.sin((f - 2100) / 40.0 * 2 * math.pi)
    with cam(c, st):
        put(c, k["plate"]); put_k(c, k["fr"], br, 540, 860)


# ====================================================================== SHOT 25: the lock-in crouch, pupils to slits
def s25_build(slit=0.0):
    P, sky_a, rf, ff = set_floor_up(rim_y=380, foot_y=900, seed=25, stops=[(0, "#5a4a3a"), (.5, "#3a3a3c"), (1, "#2a3036")],
                                    sky_cols=("#f8c070", "#e8803a", "#c04a2a"), sun=(300, 250),
                                    puddles=[(200, 1450, 240, 50), (860, 1640, 260, 60), (520, 1840, 200, 40)])
    B.pebbles(P["floor"], (0, 1250, 1080, 1900), 22, seed=25)
    crowd = crowd_row([150, 340, 540, 740, 930], rf, ppu=42, dy=-8, kinds=("c5", "c3", "c1", "c4", "c6"),
                      sacs={"c1": 1.0, "c3": 1.0, "c4": 1.9, "c5": .8, "c6": .9}, tint=("#c06040", .35))
    fr = Plane()
    B.frog(fr, "frog2", pose="lockin", face="lockin", at=(520, 640), ppu=285, yaw=34, pitch=-8, anchor=(0, 2.25, 1.1),
           head=(0, 10, 0), up=1.0, back=.8, side=-.2, fill_k=.55, rim="#ffd890", rim_k=1.6, look=(0, .8), slit=slit)
    layers = [(P["sky"], dict(blur=10)), (crowd, dict(blur=8)), (P["wall"], dict(blur=12, haze=.15, haze_col=(.3, .32, .36))),
              (P["floor"], dict(blur=3.5)), (fr, {})]
    L = dict(sun=(300, 250), glow=[(300, 250, 500, (1, .6, .3), .4, 1.6)], haze=[], bloom=(.8, .35, (1, .8, .55)), vig=.22, sat=1.0,
             vig_col=(.05, .05, .08))
    L["sat_masks"] = [sat_mask(fr, k=.5)]
    return layers, L, None, dict(frog=fr)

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
def s26_build(state="coil", stretch=1.0, parts=("frog",), crowd=False):
    P, sky_a, rf = set_wall_up(rim_y=330, bow=180, seed=26, sky_cols=("#f8c878", "#f0904a", "#d0583a"), sun=(300, 180))
    cr = Plane()
    if crowd:
        cr = crowd_row([140, 330, 540, 750, 940], rf, ppu=44, dy=-6, pitch=-50, kinds=("c5", "c3", "c1", "c4", "c6"),
                       sacs={"c1": 1.0, "c3": 1.0, "c4": 1.9, "c5": .8, "c6": .9}, head=(0, 22, 0), face="furious")
    fr = Plane()
    if "frog" in parts:
        if state == "coil":
            B.frog(fr, "frog2", pose="lockin", face="lockin", at=(560, 1000), ppu=130, yaw=42, pitch=-4, anchor=(0, 1.3, .7),
                   head=(0, -14, 0), up=.8, back=.6, fill_k=.85, rim="#ffd27a", rim_k=1.8, look=(0, .9))
        else:
            j = {n: dict(knee=(s_ * 1.05, 1.15, -3.2 * stretch + .2), ankle=(s_ * .95, 1.05, -4.55 * stretch + .5), foot=(s_ * 1.05, 1.0, -5.3 * stretch + .6))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="lockin", at=(540, 900), ppu=115, yaw=48, pitch=-6, anchor=(0, 1.4, -1.2),
                   M=((0, 0, 0), B.A()._rot(0, -30, 0), 1.0), head=(0, 22, 0),
                   joints=j, up=.8, back=.6, fill_k=.7, rim="#ffd27a", rim_k=2.0, look=(0, .9))
    layers = [(P["sky"], {}), (cr, dict(blur=.5)), (P["wall"], {}), (fr, {})]
    L = light_up((300, 180), sky_a, rays_k=.55, haze=[(250, 420, (1, .7, .45), .22)], motes=dict(box=(0, 300, 1080, 1500), n=40, seed=26, k=.5))
    L["sat_masks"] = [sat_mask(fr, cr, k=.6)]
    return layers, L, np.maximum(cr.a, P["wall"].a), dict(frog=fr, crowd=cr, wall=P["wall"])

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
def set_rim_tele(seed=27, lip_y=800, sky_cols=("#f8b870", "#e8743a", "#b8402a")):
    psky, pw = Plane(), Plane()
    sky_a = np.clip(lip_y + 20 - YY, 0, 1)
    B.sky(psky, np.ones((H, W), np.float32), *sky_cols, y0=0, y1=lip_y, seed=seed)
    wall_a = np.clip(YY - lip_y + .5, 0, 1)
    v = np.clip((YY - lip_y) / (H - lip_y), 0, 1)
    B.earth(pw, wall_a, v * .9, XX / W, stops=[(0, "#8a6440"), (.4, "#7a5c40"), (1, "#5a5048")], seed=seed, strata=5, stones=50, scale=2.0, moss_top=.12)
    pw.add(ellipse(300, lip_y + 260, 700, 300), "#ffa860", alpha=.3, blur=80, clip=wall_a)
    B.grass_lip(pw, lambda x: lip_y + 4 * np.sin(np.asarray(x) / 90), seed=seed, sun_x=300, h=(30, 90), n=200, k=1.6)
    r = np.random.default_rng(seed)
    B.roots(pw, [(x, lip_y + r.uniform(10, 60), r.uniform(150, 420)) for x in r.uniform(0, 1080, 14)], w=16, seed=seed)
    return dict(sky=psky, wall=pw), sky_a

def s27_build(heads="up", parts=("crowd", "c2")):
    P, sky_a = set_rim_tele()
    cr, c2 = Plane(), Plane()
    hp = {"up": -14, "level": 4}.get(heads, 22)
    look = {"up": (0, .9), "level": (0, .2)}.get(heads, (0, -.9))
    if "crowd" in parts:
        for kind, x, y, ppu, yaw, sac in (("c3", 20, 820, 100, 30, .8), ("c4", 1050, 860, 130, -30, 1.5), ("c1", 540, 800, 112, -4, .55)):
            B.frog(cr, kind, pose="lounge", face="furious", at=(x, y), ppu=ppu, yaw=yaw, pitch=14, anchor=(0, .5, .2), head=(0, hp, 0),
                   sac=sac, up=.35, back=1.0, fill_k=.85, rim_k=1.6, rim="#ffb070", look=look)
    if "c2" in parts:
        B.frog(c2, "c2", pose="sit", face="furious", at=(560, 500), ppu=104, yaw=-6, pitch=14, anchor=(0, .3, .2), head=(0, hp, 0),
               sac=.5, up=.35, back=1.0, fill_k=.85, rim_k=1.6, rim="#ffb070", look=look)
    layers = [(P["sky"], {}), (cr, {}), (c2, {}), (P["wall"], {})]
    L = light_up((240, 330), sky_a, rays_k=.4, glow_k=.6, haze=[(600, 800, (1, .6, .35), .2)], motes=dict(box=(0, 200, 1080, 800), n=40, seed=27, k=.5))
    L["sat_masks"] = [sat_mask(cr, c2, k=.6)]
    return layers, L, np.maximum(np.maximum(cr.a, c2.a), P["wall"].a), dict(crowd=cr, c2=c2, wall=P["wall"])

def s27(c, f, st):
    jobs = [(dict(), {"full_up": "full"}), (dict(parts=()), {"plate": "full"}),
            (dict(heads="level"), {"cr_lv": ("crowd", ("wall", "c2")), "c2_lv": ("c2", ("wall",))}),
            (dict(heads="up"), {"cr_up": ("crowd", ("wall", "c2")), "c2_up": ("c2", ("wall",))}),
            (dict(heads="down"), {"cr_dn": ("crowd", ("wall", "c2")), "c2_dn": ("c2", ("wall",))})]
    k = states(27, s27_build, jobs, median=40, deps=(set_rim_tele, light_up, sat_mask))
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
def s28_build(state="head", heads="shout", parts=("frog", "crowd")):
    P, sky_a, rf = set_wall_up(rim_y=760, bow=120, seed=28, sky_cols=("#ffe0a0", "#ffb050", "#f07a3a"), sun=(560, 520))
    sun_p = Plane()
    sun_p.flat(ellipse(560, 520, 260, 260), "#fff6dc"); sun_p.add(ellipse(560, 520, 300, 300), "#fff0c0", alpha=.6, blur=30)
    cr = Plane()
    if "crowd" in parts:
        hp = -32 if heads == "back" else 14
        for kind, x, yaw in (("c5", 90, 30), ("c3", 250, 16), ("c1", 870, -14), ("c4", 1010, -28)):
            B.frog(cr, kind, pose="lounge", face="gasp" if heads == "back" else ("unmoved" if heads == "shut" else "furious"), at=(x, float(rf(x)) - 6), ppu=46, yaw=yaw,
                   pitch=-30, anchor=(0, .6, .2), head=(0, hp, 0), sac={"c1": 1.0, "c4": 1.9}.get(kind, .8), up=.3, back=1.0,
                   fill_k=.3, rim_k=2.0, rim="#fff0c0", tint=("#4a2a30", .55))
    fr = Plane()
    if "frog" in parts:
        if state == "head":
            B.frog(fr, "frog2", pose="lockin", face="calm_up", at=(520, 940), ppu=140, yaw=42, pitch=-2, anchor=(0, 2.0, 1.0),
                   head=(0, -26, 0), up=.6, back=.4, side=0, fill_k=.75, rim="#fff0b0", rim_k=1.8, look=(0, .9))
        else:
            j = {n: dict(knee=(s_ * 1.5, 1.3, -2.3), ankle=(s_ * 1.2, 1.9, -3.1), foot=(s_ * 1.5, 1.6, -3.9), fdir=(s_ * .3, -.2, -.9))
                 for n, s_ in (("L", 1), ("R", -1))}
            B.frog(fr, "frog2", pose="leap", face="calm", at=(540, 600), ppu=100, yaw=-80, pitch=-4, anchor=(0, 1.4, -1.2),
                   joints=j, up=.2, back=1.0, fill_k=.12, rim="#ffe08a", rim_k=2.6, tint=("#2a1e1e", .72))
    layers = [(P["sky"], {}), (sun_p, {}), (cr, {}), (P["wall"], {}), (fr, {})]
    L = light_up((560, 520), np.maximum(sky_a, sun_p.a), rays_k=.75, glow_k=.8, haze=[(600, 860, (1, .8, .5), .3)],
                 motes=dict(box=(0, 300, 1080, 1500), n=60, seed=28, k=.6), bloom=(.78, .45, (1, .85, .6)))
    L["sat_masks"] = [sat_mask(fr, k=.6)]
    return layers, L, np.maximum(cr.a, np.maximum(P["wall"].a, fr.a)), dict(frog=fr, crowd=cr, wall=P["wall"])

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
        x = lerp(300, 760, u); y = lerp(1500, 690, u) - 420 * math.sin(u * math.pi)
        put_k(c, k["sil"], 1.0, 540, 600, dx=x - 540, dy=y - 600, rot=lerp(-30, 12, u))

# ====================================================================== SHOT 29: he lands on the rim and goes dead still
def set_rim_eye(seed=29):
    psky, pfo, pg = Plane(), Plane(), Plane()
    B.sky(psky, np.ones((H, W), np.float32), "#ffd890", "#f4a85a", "#e08a50", y0=0, y1=900, seed=seed)
    # the forest edge behind them: trunks and back-lit foliage
    r = np.random.default_rng(seed)
    for i in range(9):
        x = r.uniform(-40, 1120); wdt = r.uniform(30, 70)
        if 360 < x < 700: continue
        pfo.flat(poly([(x - wdt / 2, 200), (x + wdt / 2, 200), (x + wdt * .6, 900), (x - wdt * .6, 900)]), mix("#4a3a34", "#6a5040", r.random()))
    for i in range(26):
        x = r.uniform(-80, 1160); y = r.uniform(260, 700); rr = r.uniform(80, 170)
        if 380 < x < 680 and y < 560: continue
        D.cloud(pfo, x, y, rr * 2, rr * .8, "#55603a", "#9aa050", "#3e4a2e", seed=seed + i, light=(-.6, -.5, .5), soft=3, alpha=.95)
    # the moss rim, eye level, toward the camera
    ga = np.clip(YY - 860 - 10 * np.sin(XX / 120) + .5, 0, 1)
    t = np.clip((YY - 860) / 1060, 0, 1)
    n1 = B.fbm(H, W, seed + 3, (10, 30, 70, 150))
    rgb = B.rampc(t + (n1 - .5) * .2, [(0, "#9aa04e"), (.3, "#6e8a3c"), (1, "#3e5a2e")]) * (.85 + .3 * n1[..., None])
    B.paint_arr(pg, rgb, ga)
    B.grass_lip(pg, lambda x: 868 + 10 * np.sin(np.asarray(x) / 120), seed=seed, sun_x=200, n=300, h=(20, 60), col="#3e4e26")
    for i in range(60):           # grass tufts and tiny flowers on the moss
        x = r.uniform(0, 1080); y = r.uniform(960, 1900); s_ = .6 + (y - 900) / 1000
        for b in range(5):
            a = math.radians(-90 + r.uniform(-30, 30)); hh = r.uniform(20, 50) * s_
            pg.stroke([(x, y), (x + math.cos(a) * hh * .5, y + math.sin(a) * hh * .5), (x + math.cos(a) * hh, y + math.sin(a) * hh)],
                      4 * s_, .5, col=mix("#3e5a2a", "#a8b860", r.random() * .5), taper=(0, .9))
        if r.random() < .3:
            form(pg, ellipse(x + 8, y - 20 * s_, 6 * s_, 6 * s_), "#f4e8b0", ink=1.5, light=(-.4, -.6, .6))
    return dict(sky=psky, forest=pfo, ground=pg), np.clip(1 - pfo.a, 0, 1) * np.clip(870 - YY, 0, 1)

def s29_build(state="still", parts=("frog", "c1", "c4"), look="up"):
    dn = look == "down"
    P, sky_a = set_rim_eye()
    pc, fr = Plane(), Plane()
    if "c1" in parts:
        B.frog(pc, "c1", pose="lounge", face="gasp", at=(265, 810), ppu=44, yaw=34, pitch=4, anchor=(0, 1.2, .4),
               head=(-20, -30, 0) if not dn else (14, 4, 0), sac=1.0, up=.6, back=1.0, side=-.5, fill_k=.9, rim_k=1.6,
               look=(-.3, .9) if not dn else (.9, -.3))
        contact(P["ground"], 210, frog_box_bottom(pc) - 24, 260, 40, .55)
    if "c4" in parts:
        ic4, _, _ = B.frog(pc, "c4", pose="sit", face="gasp", at=(870, 840), ppu=100, yaw=-30, pitch=4, anchor=(0, 1.2, .4),
               head=(20, -30, 0) if not dn else (-14, 4, 0), sac=1.9, up=.9, back=.45, side=-.5, fill_k=1.3, rim_k=1.6,
               look=(.3, .9) if not dn else (-.9, -.3))
        if ic4.get("sac"):            # the balloon sac lit like A's shot 22: a soft sky sheen and a sharp window highlight
            sx, sy, sr = ic4["sac"]
            pc.add(ellipse(sx - sr * .2, sy - sr * .25, sr * .75, sr * .6), "#9ab8ff", alpha=.35, blur=sr * .25)
            pc.add(ellipse(sx - sr * .38, sy - sr * .42, sr * .24, sr * .16, -30), "#ffffff", alpha=.9, blur=2)
            pc.add(ellipse(sx + sr * .35, sy + sr * .3, sr * .5, sr * .35), "#ffd890", alpha=.3, blur=sr * .2)
        contact(P["ground"], 870, frog_box_bottom(pc) - 16, 130, 24, .55)
    if "frog" in parts:
        if state == "drop":         # falling in from above, legs reaching down for the rim
            B.frog(fr, "frog2", pose="lifted", face="calm", at=(540, 760), ppu=118, yaw=-30, pitch=6, anchor=(0, 1.2, .4),
                   up=.6, back=.9, side=-.5, fill_k=1.0, rim_k=1.6, lid=.3)
        elif state == "land":
            B.frog(fr, "frog2", pose="lockin", face="calm", at=(540, 820), ppu=118, yaw=-30, pitch=6, anchor=(0, 1.2, .4),
                   up=.6, back=.9, side=-.5, fill_k=1.0, rim_k=1.6, lid=.3)
        else:
            B.frog(fr, "frog2", pose="sit", face="calm_up", at=(540, 760), ppu=118, yaw=-30, pitch=6, anchor=(0, 1.9, .9),
                   head=(-6, -16, 0), up=.6, back=.9, side=-.5, fill_k=1.0, rim_k=1.6, lid=.5, look=(.1, .3))
        contact(P["ground"], 540, frog_box_bottom(fr) - 22, 300, 40, .5)
    layers = [(P["sky"], {}), (P["forest"], dict(blur=2.5, haze=.3, haze_col=(1, .75, .5))), (P["ground"], {}), (pc, {}), (fr, {})]
    L = light_up((520, 520), sky_a, rays_k=.6, glow_k=.6, haze=[(700, 900, (1, .78, .5), .3)], motes=dict(box=(0, 300, 1080, 1000), n=50, seed=29, k=.55))
    L["sat_masks"] = [sat_mask(fr, pc, k=.6)]
    return layers, L, np.maximum(P["forest"].a, np.maximum(pc.a, fr.a)), dict(frog=fr, crowd=pc)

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
