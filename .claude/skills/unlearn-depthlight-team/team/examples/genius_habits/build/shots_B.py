"""shots_B.py - Artist B: genius_habits shots 14-27 and 42 (the mess floor and the push into the ear, the head-room, #3 night
and the owl, #2 overthinking and the ten clones, the cat payoff).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_B, genius_cast), finished with the shot-18 light
pass and the shot's FIXED grade (measured on its first job), and kept in build/cache_B/. Per frame a shot only places kept
images inside the camera (scenelib.camera) and draws screen-fixed overlays (source tag, time card) outside it.
States are picked from st["actors"][id]["drawing"] (the beats, or the shot list's own beat swaps), with the finer timing
(fades, pops, nods, head turns) clocked from the shot list's beat frames.

Preview:  python build/shots_B.py still <shot> [<local frame> ...]   -> work/B/s<shot>_<lf>.png (no caption, no grade)
"""
import sys, os, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_B as B
from cast_B import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Cam, v3, unit, ease, ease_out, ease_in, lerp, C3

W, H = 1080, 1920
ROOT = os.path.dirname(HERE)


def G():
    import genius_cast
    return genius_cast


# ====================================================================== shared per-frame helpers
def swapped(st, actor, f, default_frame):
    """True once the actor has moved to its B drawing: the beats' blend (>= .5, a cut) when the beats give one, else the shot-list frame"""
    a = act(st, actor)
    if a and a.get("drawing_b") and a.get("drawing_b") != a.get("drawing") and a.get("blend") is not None:
        return float(a["blend"]) >= .5
    return f >= default_frame

def cur_drawing(st, actor, default=None):
    """the drawing on screen: drawing_b once the beats' blend passes .5 (a cut at the midpoint), else drawing"""
    a = act(st, actor)
    if not a or not a.get("drawing"): return default
    if a.get("drawing_b") and a.get("blend") is not None and float(a["blend"]) >= .5: return a["drawing_b"]
    return a["drawing"]

def nod_amount(st, actor, names):
    """0..1 depth of a nod written in the beats as drawing -> nod (blend 0..1) then nod -> drawing (blend 0..1)"""
    a = act(st, actor)
    if not a or a.get("blend") is None: return None
    b = float(a["blend"])
    if a.get("drawing_b") in names and a.get("drawing") not in names: return ease(min(1, max(0, b)))
    if a.get("drawing") in names and a.get("drawing_b") not in names: return ease(min(1, max(0, 1 - b)))
    if a.get("drawing") in names: return 1.0
    return 0.0

def sub_drawing(st, actor, part, default=None):
    """a part's drawing from the beats ('eyes.drawing' -> 'eyes.drawing_b' at blend .5), else default"""
    a = act(st, actor)
    d = a.get(part + ".drawing")
    if not d: return default
    b = a.get(part + ".blend"); db = a.get(part + ".drawing_b")
    if db and b is not None and float(b) >= .5: return db
    return d

def chan(st, actor, name, default=None):
    a = act(st, actor)
    v = a.get(name) if a else None
    return default if v is None else v

def beat_frame(st, n, default):
    """global frame of the shot list's n-th beat (the Director's word frame + offset)"""
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

def drawing_of(st, actor, default=None):
    a = (st.get("actors") or {}).get(actor) or {}
    return a.get("drawing", default) or default

def act(st, actor):
    return (st.get("actors") or {}).get(actor) or {}

# ---- life in every hold (Critic MOT-B1): a slow camera drift that never stops inside a shot, plus dust in the light.
# The stillness test counts a frame as dead when under 0.15 % of a 180x320 copy changes by 12 levels; a drift of ~0.5 px a
# frame passes it, 0.35 does not (measured on the rendered parts). The picture is scaled just enough to keep the edges covered.
# DRIFT: (vx, vy) px per frame, chosen per shot toward what the shot is about.
DRIFT = {"14": (.5, -.15), "15": (-.4, -.35), "16": (.3, -.45), "17": (-.45, .2), "18": (.25, -.45), "19": (.6, -.45), "20": (-.5, .1),
         "21": (.45, -.25), "22": (-.5, -.1), "23": (-.4, .35), "24": (.5, .1), "25": (0, -.55), "26": (.4, .4), "27": (-.5, 0), "42": (.35, -.4)}
import contextlib
@contextlib.contextmanager
def cam(c, st, depth=1.0):
    import scenelib as L
    sid = str((st or {}).get("id")); v = DRIFT.get(sid)
    c.save()
    if v is not None and st.get("f0") is not None:
        n = max(1, int(st["f1"]) - int(st["f0"])); lf = float(st.get("lf", 0))
        u = lf - (n - 1) / 2.0
        dx, dy = v[0] * u * depth, v[1] * u * depth
        k = 1.0 + max(abs(v[0]) * n / W, abs(v[1]) * n / H) * depth + .004
        c.translate(W / 2 + dx, H / 2 + dy); c.scale(k, k); c.translate(-W / 2, -H / 2)
    try:
        with L.camera(c, st):
            yield
    finally:
        c.restore()

def drift_k(st):
    """the drift's cover scale for this shot (to keep things inside the frame: a point at x lands at 540 + (x-540)*k + dx)"""
    v = DRIFT.get(str(st.get("id")))
    if v is None: return 1.0
    n = max(1, int(st["f1"]) - int(st["f0"]))
    return 1.0 + max(abs(v[0]) * n / W, abs(v[1]) * n / H) + .004

_MOTE = {}
def motes(c, f, box, n=14, seed=0, col=(1.0, .86, .6), size=(3, 7), speed=(.25, .7), alpha=.55, src=None):
    """dust drifting in a light: n soft dots inside box (x0, y0, x1, y1), each on its own slow wandering path; brighter near src"""
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    key = (round(size[0], 2), round(size[1], 2))
    for i in range(n):
        px, py = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(*size); sp = rng.uniform(*speed)
        ang = rng.uniform(-math.pi * .9, -math.pi * .1); ph = rng.uniform(0, 6.28); wob = rng.uniform(10, 30)
        x = px + math.cos(ang) * sp * f + wob * math.sin(f / 37.0 + ph)
        y = py + math.sin(ang) * sp * f * .6 + wob * .6 * math.cos(f / 53.0 + ph)
        w_, h_ = x1 - x0, y1 - y0
        x = x0 + (x - x0) % w_; y = y0 + (y - y0) % h_
        a = alpha * (.55 + .45 * math.sin(f / 23.0 + ph * 3))
        if src is not None:
            a *= max(.25, 1 - math.hypot(x - src[0], y - src[1]) / 900)
        edge = min(x - x0, x1 - x, y - y0, y1 - y) / 60.0
        a *= max(0.0, min(1.0, edge))
        if a <= .01: continue
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * .6))
        c.drawCircle(x, y, r, pt)

def overlay_p(st, oid, f, at_frame=None, n=10):
    """entrance progress of a screen-fixed overlay: the beats' p when present, else an eased clock from at_frame"""
    ov = (st.get("overlays") or {})
    if oid in ov and ov[oid] is not None:
        o = ov[oid]
        if not o.get("on", True): return 0.0
        return float(o.get("p", 1.0))
    if at_frame is None: return 0.0
    return ease((f - at_frame) / n) if f >= at_frame else 0.0

def source_tag(c, st, oid, text, f, at_frame=None, carried=False):
    """the shared source plate (genius_cast.source_tag), screen-fixed, drawn outside the camera"""
    p = 1.0 if carried else overlay_p(st, oid, f, at_frame)
    if p <= 0: return
    try:
        G().source_tag(c, text, p)
    except AttributeError:
        pass

def breath(f, period=90, amp=3.0):
    return amp * math.sin(2 * math.pi * f / period)


# ====================================================================== SHOT 19: the apartment block from the alley, one window still lit
S19_MOON = (300, 236)

def _s19_cam():
    return Cam((0.0, 1.4, -2.0), (0.0, 7.0, 9.0), f=950.0)

S19 = dict(Zf=9.0, Wf=7.6, Hf=19.0, rows=(4.3, 7.7, 11.1, 14.5), cols=(-4.4, 0.0, 4.4), win=(2.2, 2.5), Ax=4.9, HL=13.0)
# NOTE: Cam's screen x runs along world -x (crab_cast convention): world +x is screen LEFT.
S19_HIS = (1, 2)          # (column, row) of his window: middle column, third row from the bottom
S19_OTHERS = [(0, 0), (2, 1), (0, 3)]     # lit at the cut; they go dark in this order

def _s19_rays(cam):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = (cam.fwd[None, None, :] + ((xx - cam.cx) / cam.f)[..., None] * cam.r[None, None, :] - ((yy - cam.cy) / cam.f)[..., None] * cam.u[None, None, :])
    return d / np.linalg.norm(d, axis=2, keepdims=True)

def _s19_set(cam):
    """ray cast: the facade (brick, grime, rain streaks), the near neighbour wall on the left (brick, a dark window cut by the
    frame edge, a drainpipe), the sky (indigo, moon). Returns (facade Plane, sky Plane, near wall Plane, masks)"""
    S = S19; e = cam.e; d = _s19_rays(cam)
    t_f = np.where(d[..., 2] > 1e-4, (S["Zf"] - e[2]) / np.maximum(d[..., 2], 1e-4), np.inf)
    Pf = e[None, None, :] + d * np.where(np.isfinite(t_f), t_f, 0)[..., None]
    on_f = (np.abs(Pf[..., 0]) < S["Wf"]) & (Pf[..., 1] > 0) & (Pf[..., 1] < S["Hf"])
    t_l = np.where(d[..., 0] > 1e-4, (S["Ax"] - e[0]) / np.maximum(d[..., 0], 1e-4), np.inf)
    Pl = e[None, None, :] + d * np.where(np.isfinite(t_l), t_l, 0)[..., None]
    on_l = (Pl[..., 2] > -3) & (Pl[..., 2] < S["Zf"] + 3) & (Pl[..., 1] < S["HL"]) & (t_l < t_f)
    r_ = np.random.default_rng(19)
    # --- facade bricks in world (x, y)
    fx, fy = Pf[..., 0], Pf[..., 1]
    bh, bw = .19, .5
    row = np.floor(fy / bh); off = (row % 2) * bw * .5
    col = np.floor((fx + off) / bw)
    u = (fx + off) / bw - col; v = fy / bh - row
    mortar = np.maximum(D.smoothstep(.1, .03, np.minimum(u, 1 - u) * bw / .5 * 5), D.smoothstep(.16, .06, np.minimum(v, 1 - v)))
    hsh = (np.sin(row * 12.9898 + col * 78.233) * 43758.5453) % 1.0
    base = np.array(D.C("#5a3a3e"), np.float32); alt = np.array(D.C("#6e4440"), np.float32); dk = np.array(D.C("#3e2a34"), np.float32)
    alb = base[None, None, :] * (1 - hsh[..., None]) + alt[None, None, :] * hsh[..., None]
    alb = np.where((hsh > .86)[..., None], dk[None, None, :], alb)
    alb = alb * (1 - .45 * mortar[..., None]) + np.array(D.C("#2a2230"), np.float32) * (.45 * mortar[..., None])
    # grime: darker toward the base and under every sill, rain streaks down from the sills
    nz = B._noise((H, W), (16, 9), 7, 3)
    alb = alb * (.82 + .3 * nz[..., None])
    # lit from the windows and the sky: the facade faces us and the moon is behind it -> cool sky fill, brighter higher up
    hgt = np.clip(fy / S["Hf"], 0, 1)
    fill = np.array([.5, .5, .7], np.float32) * (.8 + .35 * hgt[..., None])
    lamp = np.exp(-(((fx + 4.2) / 4.5) ** 2 + ((fy - 5.4) / 4.0) ** 2))[..., None] * np.array([1.0, .62, .32], np.float32) * 1.4
    fac = alb * (fill + lamp) * 1.7
    fac_p = Plane(); fac_p.rgb[:] = np.where(on_f[..., None], fac, 0); fac_p.a[:] = on_f.astype(np.float32)
    # --- the near wall (neighbour's building), seen at a grazing angle
    lz, ly = Pl[..., 2], Pl[..., 1]
    row2 = np.floor(ly / bh); off2 = (row2 % 2) * bw * .5; col2 = np.floor((lz + off2) / bw)
    u2 = (lz + off2) / bw - col2; v2 = ly / bh - row2
    mort2 = np.maximum(D.smoothstep(.1, .03, np.minimum(u2, 1 - u2)), D.smoothstep(.16, .06, np.minimum(v2, 1 - v2)))
    h2 = (np.sin(row2 * 12.9898 + col2 * 78.233) * 43758.5453) % 1.0
    alb2 = np.array(D.C("#4a3442"), np.float32)[None, None, :] * (1 - h2[..., None] * .3) + np.array(D.C("#5a3e46"), np.float32) * (h2[..., None] * .3)
    alb2 = alb2 * (1 - .5 * mort2[..., None]) + np.array(D.C("#1e1824"), np.float32) * (.5 * mort2[..., None])
    near_k = np.clip(1 - (lz + 3) / (S["Zf"] + 6), .2, 1)[..., None]
    wall_p = Plane(); wall_p.rgb[:] = np.where(on_l[..., None], alb2 * (.85 + .3 * near_k) * np.array([.8, .78, 1.05], np.float32), 0)
    wall_p.a[:] = on_l.astype(np.float32)
    # --- sky: indigo gradient, brighter round the moon
    sky = Plane()
    dist = np.hypot(np.arange(W)[None, :] - S19_MOON[0], (np.arange(H)[:, None] - S19_MOON[1]) * 1.1)
    sky.rgb[:] = D.ramp(np.clip(dist / 1500, 0, 1), [(0, "#d8e0f8"), (.08, "#9aa8dc"), (.25, "#5a5e9a"), (.55, "#3a3a6a"), (1, "#24223e")]); sky.a[:] = 1
    # --- the alley floor: wet setts, a puddle holding the warm window and the moon
    t_g = np.where(d[..., 1] < -1e-4, -e[1] / np.minimum(d[..., 1], -1e-4), np.inf)
    Pg = e[None, None, :] + d * np.where(np.isfinite(t_g), t_g, 0)[..., None]
    on_g = (t_g < t_f) & (t_g < t_l) & np.isfinite(t_g)
    gx, gz = Pg[..., 0], Pg[..., 2]
    sr = np.floor(gz / .28); so = (sr % 2) * .16; sc = np.floor((gx + so) / .32)
    su = (gx + so) / .32 - sc; sv = gz / .28 - sr
    sj = np.maximum(D.smoothstep(.12, .04, np.minimum(su, 1 - su)), D.smoothstep(.12, .04, np.minimum(sv, 1 - sv)))
    sh_ = (np.sin(sr * 12.9898 + sc * 78.233) * 43758.5453) % 1.0
    galb = np.array(D.C("#3a3a4e"), np.float32) * (.75 + .4 * sh_[..., None])
    galb = galb * (1 - .6 * sj[..., None]) + np.array(D.C("#141420"), np.float32) * (.6 * sj[..., None])
    pud = D.smoothstep(.2, .55, B._noise((H, W), (8, 6), 21, 6)) * D.smoothstep(2.5, 5.5, gz)
    refl = np.array(D.C("#6a74b0"), np.float32) * .8
    galb = galb * (1 - pud[..., None] * .8) + refl * (pud[..., None] * .8)
    glamp = np.exp(-(((gx + 4.0) / 3.8) ** 2 + ((gz - 7.0) / 4.5) ** 2))[..., None] * np.array([1.0, .62, .32], np.float32)
    gdoor = np.exp(-(((gx - 2.8) / 2.0) ** 2 + ((gz - 8.0) / 2.5) ** 2))[..., None] * np.array([1.0, .7, .4], np.float32)
    gr = Plane(); gr.rgb[:] = np.where(on_g[..., None], galb * (1.25 + 2.2 * glamp + 1.2 * gdoor), 0); gr.a[:] = on_g.astype(np.float32)
    return fac_p, wall_p, sky, dict(on_f=on_f, on_l=on_l, Pf=Pf, Pl=Pl, ground=gr, pud=(pud * on_g).astype(np.float32))

def _s19_window(p, cam, ci, rj, lit=0.0, his=False, eyes=False, seed=0, L=(.2, -.6, -.7)):
    """one window on the facade: stone surround, sill, lintel, the glass (dark with the sky in it, or lit amber with curtains;
    his: the bulb string, three lit, and his silhouette at the desk)"""
    S = S19; Z = S["Zf"] - .02
    cx, cy = S["cols"][ci], S["rows"][rj]; w, h = S["win"]
    P = lambda x, y, z=Z: cam.pt(v3(x, y, z))
    q = lambda x0, y0, x1, y1, z=Z: poly([P(x0, y0, z), P(x1, y0, z), P(x1, y1, z), P(x0, y1, z)])
    # surround
    form(p, q(cx - w / 2 - .22, cy - h / 2 - .1, cx + w / 2 + .22, cy + h / 2 + .32), "#6a5a64", light=L, shade="#3a3040", core=.0, grad=.5,
         rim="#a8b8e8", rim_dir=(-.5, -1, 0), rim_px=3, ink=5, R=10)
    glass = q(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    gm = rast(glass).full()
    (gx0, gy0), (gx1, gy1) = P(cx - w / 2, cy + h / 2), P(cx + w / 2, cy - h / 2)
    if lit > 0:
        p.grad(glass, [(0, "#ffd890"), (.55, "#f0a058"), (1, "#a8583a")], (0, gy0), (0, gy1))
        r_ = np.random.default_rng(seed)
        if not his:
            # curtains drawn half, a lampshade glow
            for sg in (-1, 1):
                cw = w * r_.uniform(.22, .34)
                x0 = cx + sg * (w / 2 - cw / 2)
                cur = q(x0 - cw / 2, cy - h / 2, x0 + cw / 2, cy + h / 2)
                p.flat(cur, "#b86a48", alpha=.85, clip=gm)
                for k in range(3):
                    xx = x0 - cw / 2 + cw * (k + .5) / 3
                    p.stroke([P(xx, cy + h / 2), P(xx + .02, cy - h / 2)], 3, 3, "#7a3a2a", alpha=.6, clip=gm)
            lx, ly = P(cx + r_.uniform(-.2, .2), cy - h * .15)
            p.flat(ellipse(lx, ly, 18, 12), "#fff0c0", alpha=.9, clip=gm, blur=4)
        else:
            # the bulb string across the back wall: five bulbs, three lit; his silhouette at the desk
            bx = [P(cx - w * .42 + w * .84 * k / 4, cy + h * .3 - .08 * math.sin(k / 4 * math.pi))[0] for k in range(5)]
            by = [P(cx - w * .42 + w * .84 * k / 4, cy + h * .3 - .08 * math.sin(k / 4 * math.pi))[1] for k in range(5)]
            p.stroke(list(zip(bx, by)), 2.5, 2.5, "#4a2a20", alpha=.8, clip=gm)
            for k in range(5):
                on = k < 3
                p.flat(ellipse(bx[k], by[k] + 6, 6, 8), "#fff2b0" if on else "#5a4a40", clip=gm)
                if on: p.flat(ellipse(bx[k], by[k] + 6, 16, 16), "#ffe090", alpha=.35, clip=gm, blur=5)
            hx, hy = P(cx + .05, cy - h * .02)
            sil = "#3a1e1c"
            body = spline([(hx - 46, gy1 + 4), (hx - 40, hy + 40), (hx - 20, hy + 24), (hx + 22, hy + 24), (hx + 42, hy + 42), (hx + 48, gy1 + 4)], t=.7)
            p.flat(body, sil, clip=gm)
            p.flat(ellipse(hx, hy, 27, 27), sil, clip=gm)
            for (a, b) in [((-8, -24), (-14, -44)), ((0, -26), (2, -48)), ((8, -24), (16, -40))]:     # the tuft
                p.stroke([(hx + a[0], hy + a[1]), (hx + b[0], hy + b[1])], 7, 1, sil, clip=gm)
            p.stroke([(hx - 30, hy - 6), (hx - 22, hy - 18)], 4, 4, "#f4c52e", clip=gm)                # pencil behind the ear
            # the desk lamp off; a notebook edge
            p.flat(q(cx - w * .48, cy - h / 2, cx + w * .48, cy - h / 2 + .22), "#5a2a22", clip=gm)
            if eyes:
                for sg in (-1, 1):
                    ex, ey = hx + sg * 9, hy - 2
                    p.flat(ellipse(ex, ey, 6, 7.5), "#fffaf0", clip=gm)
                    p.flat(ellipse(ex, ey, 14, 14), "#fff4d0", alpha=.5, clip=gm, blur=4)
    else:
        # dark glass: the sky reflected, a pale streak, curtains closed behind
        p.grad(glass, [(0, "#3e4a7a"), (.5, "#1e2240"), (1, "#141428")], (gx0, gy0), (gx1, gy1))
        p.stroke([P(cx - w * .3, cy + h * .45), P(cx + w * .1, cy - h * .45)], 9, 9, "#8a98cc", alpha=.25, clip=gm, blur=2)
        r_ = np.random.default_rng(seed + 40)
        if r_.random() < .6:
            for sg in (-1, 1):
                p.flat(q(cx + sg * w * .25 - w * .25, cy - h / 2, cx + sg * w * .25 + w * .25, cy + h / 2), "#2a2236", alpha=.5, clip=gm)
    # mullion cross
    p.stroke([P(cx, cy - h / 2), P(cx, cy + h / 2)], 7, 6, "#3a2e3a", clip=gm, taper=(0, 0))
    p.stroke([P(cx - w / 2, cy + h * .15), P(cx + w / 2, cy + h * .15)], 6, 6, "#3a2e3a", clip=gm, taper=(0, 0))
    p.ink(glass, 5, INK)
    # sill: a slab sticking out, its top lit by the sky, front edge dark
    s0, s1 = cy - h / 2 - .02, cy - h / 2 - .2
    top = poly([P(cx - w / 2 - .32, s0, Z), P(cx + w / 2 + .32, s0, Z), P(cx + w / 2 + .32, s0, Z - .34), P(cx - w / 2 - .32, s0, Z - .34)])
    front = poly([P(cx - w / 2 - .32, s0, Z - .34), P(cx + w / 2 + .32, s0, Z - .34), P(cx + w / 2 + .32, s1, Z - .34), P(cx - w / 2 - .32, s1, Z - .34)])
    form(p, front, "#5a4a58", light=L, shade="#2a2234", core=.2, ink=4, R=6)
    p.flat(top, "#9aa4d4" if lit <= 0 else "#f0b070"); p.ink(top, 3, INK)
    if lit > 0:     # warm spill on the sill and down the wall
        p.flat(ellipse((gx0 + gx1) / 2, P(cx, s1)[1] + 30, (gx1 - gx0) * .7, 40), "#ff9a50", alpha=.25 * lit, blur=18)
    # rain streaks under the sill
    r_ = np.random.default_rng(seed + 9)
    for k in range(5):
        x = cx + r_.uniform(-w / 2, w / 2)
        p.stroke([P(x, s1), P(x + r_.uniform(-.05, .05), s1 - r_.uniform(.8, 2.2))], 5, 1, "#1e1824", alpha=.35, taper=(.1, .6))

def _s19_props(p, cam, L=(.2, -.6, -.7)):
    """the roofline (cornice, a water tank, a chimney with a cowl, an aerial) against the moon; a drainpipe; the near
    neighbour's dark window cut by the left edge; fire-escape bars; bins and a puddle at the base"""
    S = S19; Z = S["Zf"]
    P = lambda x, y, z=Z: cam.pt(v3(x, y, z))
    # cornice band along the roof edge
    cor = poly([P(-S["Wf"], S["Hf"] - .55, Z - .25), P(S["Wf"], S["Hf"] - .55, Z - .25), P(S["Wf"], S["Hf"], Z - .25), P(-S["Wf"], S["Hf"], Z - .25)])
    form(p, cor, "#3e3246", light=L, shade="#1c1626", core=.1, grad=.5, rim="#d8e4ff", rim_dir=(0, -1, 0), rim_px=5, ink=6, R=10)
    for x in np.arange(-S["Wf"] + .3, S["Wf"], .6):
        p.flat(poly([P(x, S["Hf"] - .55, Z - .25), P(x + .3, S["Hf"] - .55, Z - .25), P(x + .3, S["Hf"] - .75, Z - .1), P(x, S["Hf"] - .75, Z - .1)]), "#2a2234")
    # water tank on legs and a chimney stack against the sky (they cut the moonlight into rays)
    tx, tz = -3.2, Z + 1.5; top = S["Hf"] + 3.4
    for lx in (-.9, .9):
        p.stroke([P(tx + lx, S["Hf"], tz), P(tx + lx * .8, top - 1.6, tz)], 8, 6, "#1a1424", taper=(0, 0))
    tank = poly([P(tx - 1.2, top - 1.6, tz), P(tx + 1.2, top - 1.6, tz), P(tx + 1.1, top, tz), P(tx - 1.1, top, tz)])
    form(p, tank, "#2a2232", light=L, shade="#120e1a", core=.1, rim="#e0eaff", rim_dir=(-.6, -1, 0), rim_px=7, ink=7, R=20)
    p.flat(poly([P(tx - 1.3, top, tz), P(tx + 1.3, top, tz), P(tx, top + .9, tz)]), "#1e1828"); p.ink(poly([P(tx - 1.3, top, tz), P(tx + 1.3, top, tz), P(tx, top + .9, tz)]), 6, INK)
    for yb in (top - 1.2, top - .6):
        p.stroke([P(tx - 1.15, yb, tz), P(tx + 1.15, yb, tz)], 4, 4, "#4a4058", alpha=.8)
    cx_ = 3.6
    ch = poly([P(cx_ - .5, S["Hf"], Z - .3), P(cx_ + .5, S["Hf"], Z - .3), P(cx_ + .5, S["Hf"] + 2.2, Z - .3), P(cx_ - .5, S["Hf"] + 2.2, Z - .3)])
    form(p, ch, "#3a2a34", light=L, shade="#1a1220", core=.1, rim="#e0eaff", rim_dir=(-1, -.5, 0), rim_px=6, ink=7, R=12)
    for k in range(5):
        yb = S["Hf"] + .4 * k
        p.stroke([P(cx_ - .5, yb, Z - .3), P(cx_ + .5, yb, Z - .3)], 2.5, 2.5, "#1a1220", alpha=.6)
    for sx in (-.25, .25):
        pot = poly([P(cx_ + sx - .14, S["Hf"] + 2.2, Z - .3), P(cx_ + sx + .14, S["Hf"] + 2.2, Z - .3), P(cx_ + sx + .1, S["Hf"] + 2.8, Z - .3), P(cx_ + sx - .1, S["Hf"] + 2.8, Z - .3)])
        form(p, pot, "#6a3a30", light=L, shade="#2a1418", core=.1, rim="#e0eaff", rim_dir=(-1, -.4, 0), rim_px=3, ink=4, R=5)
    a0 = P(1.2, S["Hf"], Z + .5); a1 = P(1.2, S["Hf"] + 3.2, Z + .5)
    p.stroke([a0, a1], 4, 3, "#120e1a", taper=(0, 0))
    for k, wd in enumerate((1.2, .9, .6)):
        yb = S["Hf"] + 1.6 + k * .55
        p.stroke([P(1.2 - wd, yb, Z + .5), P(1.2 + wd, yb, Z + .5)], 3.5, 3.5, "#120e1a", taper=(0, 0))
    # drainpipe down the facade with brackets
    dpx = -6.1
    pts = [P(dpx, y, Z - .18) for y in np.linspace(-1, S["Hf"] - .5, 30)]
    p.stroke(pts, 16, 12, "#2a2432", taper=(0, 0)); p.stroke([(x - 4, y) for x, y in pts], 4, 3, "#9aa8d8", alpha=.5, taper=(0, 0))
    for y in np.arange(1, S["Hf"], 2.4):
        a, b = P(dpx - .18, y, Z - .18), P(dpx + .18, y, Z - .18)
        p.stroke([a, b], 6, 6, "#1a1622", taper=(0, 0))
    # ground floor: a door with a fanlight, a step; bins at the base
    dx_ = 2.8
    door = poly([P(dx_ - .7, 0, Z - .01), P(dx_ + .7, 0, Z - .01), P(dx_ + .7, 2.4, Z - .01), P(dx_ - .7, 2.4, Z - .01)])
    form(p, door, "#2a3040", light=L, shade="#12141e", core=.1, ink=5, R=10)
    for yy in (.6, 1.5):
        p.ink(poly([P(dx_ - .5, yy, Z - .01), P(dx_ + .5, yy, Z - .01), P(dx_ + .5, yy + .7, Z - .01), P(dx_ - .5, yy + .7, Z - .01)]), 3, INK)
    fan = spline([P(dx_ - .7, 2.45, Z - .01), P(dx_, 3.1, Z - .01), P(dx_ + .7, 2.45, Z - .01)], closed=True, t=.6)
    p.flat(fan, "#7a6458"); p.ink(fan, 4, INK)          # unlit: a bright fanlight sat in the caption band (Critic)
    for bxw, bz, col in ((-2.0, Z - 1.0, "#3e4a44"), (-.9, Z - 1.1, "#4a3e3a")):
        rim_ = [P(bxw + .45 * math.cos(a), 1.15, bz + .45 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]
        body = poly([P(bxw - .45, 1.1, bz), P(bxw + .45, 1.1, bz), P(bxw + .4, 0, bz), P(bxw - .4, 0, bz)])
        form(p, body, col, light=L, shade="#141818", core=.1, grad=.6, rim="#b8c8f0", rim_dir=(0, -1, 0), rim_px=4, ink=6, R=14)
        for yy in (.35, .75): p.stroke([P(bxw - .43, yy, bz), P(bxw + .43, yy, bz)], 3, 3, "#141818", alpha=.6)
        lid = poly(rim_); form(p, lid, mix(col, "#8a98c8", .3), light=L, shade="#141818", core=.1, rim="#c8d8ff", rim_dir=(0, -1, 0), rim_px=3, ink=5, R=8)

def _s19_near_window(p, cam, L=(.2, -.6, -.7)):
    """the neighbour's dark window on the near left wall, big and cut by the frame edge on purpose"""
    S = S19; X = S["Ax"] - .01
    P = lambda y, z: cam.pt(v3(X, y, z))
    z0, z1, y0, y1 = .6, 2.0, 3.2, 5.4
    sur = poly([P(y0 - .2, z0 - .2), P(y0 - .2, z1 + .2), P(y1 + .25, z1 + .2), P(y1 + .25, z0 - .2)])
    form(p, sur, "#4a4054", light=L, shade="#221c2c", core=.1, rim="#a8b8e8", rim_dir=(1, -.3, 0), rim_px=4, ink=8, R=14)
    gl = poly([P(y0, z0), P(y0, z1), P(y1, z1), P(y1, z0)])
    p.grad(gl, [(0, "#1a1a30"), (1, "#2e3460")], P(y0, z0), P(y1, z1))
    gm = rast(gl).full()
    p.stroke([P(y0 + .3, z0 + .2), P(y1 - .3, z1 - .3)], 26, 26, "#6a78b0", alpha=.22, clip=gm, blur=6)
    p.stroke([P((y0 + y1) / 2, z0), P((y0 + y1) / 2, z1)], 12, 12, "#2a2232", clip=gm, taper=(0, 0))
    p.ink(gl, 8, INK)
    sl = poly([P(y0 - .05, z0 - .3), P(y0 - .05, z1 + .3), P(y0 - .3, z1 + .3), P(y0 - .3, z0 - .3)])
    form(p, sl, "#6a6078", light=L, shade="#2a2234", core=.1, rim="#c8d8ff", rim_dir=(1, -1, 0), rim_px=5, ink=7, R=8)
    # a fire-escape rail across the near wall
    for y in (5.9, 6.0):
        p.stroke([P(y, -2.0), P(y, 4.0)], 9, 6, "#141018", taper=(0, 0))
    for z in np.linspace(-2, 4, 9):
        p.stroke([P(5.9, z), P(6.9, z)], 5, 4, "#141018", taper=(0, 0))
    p.stroke([P(6.9, -2.0), P(6.9, 4.0)], 8, 6, "#141018", taper=(0, 0))

def _s19_build(lit_others=(True, True, True), eyes=False):
    camr = _s19_cam()
    fac, wall, sky, M = _s19_set(camr)
    L = (.25, -.55, -.75)
    win = Plane(); props = Plane(); near = Plane(); near.ink_k = 1.1
    for ci in range(3):
        for rj in range(4):
            his = (ci, rj) == S19_HIS
            lit = 1.0 if his else (1.0 if ((ci, rj) in S19_OTHERS and lit_others[S19_OTHERS.index((ci, rj))]) else 0.0)
            _s19_window(win, camr, ci, rj, lit=lit, his=his, eyes=eyes and his, seed=ci * 7 + rj, L=L)
    _s19_props(props, camr, L)
    _s19_near_window(near, camr, L)
    # a wall lamp on a curled bracket over the door (screen right): the warm second source low in the frame
    lx, ly = camr.pt(v3(-4.2, 5.4, S19["Zf"] - .7)); bx_, by_ = camr.pt(v3(-4.2, 5.6, S19["Zf"]))     # high on the wall: out of the caption band
    props.stroke([(bx_, by_), (bx_ - 10, ly - 30), (lx, ly - 18)], 8, 6, "#1a1420", taper=(0, 0))
    shade_ = poly([(lx - 26, ly - 14), (lx + 26, ly - 14), (lx + 16, ly - 30), (lx - 16, ly - 30)])
    form(props, shade_, "#2a2230", light=L, shade="#120e18", core=.1, rim="#ffd8a0", rim_dir=(0, 1, 0), rim_px=4, ink=5, R=6)
    props.flat(ellipse(lx, ly - 8, 15, 10), "#fff4d0")
    # the moon: a big pale disc with soft maria, partly behind the roofline (drawn on the sky)
    mx, my = S19_MOON
    sky.flat(ellipse(mx, my, 96, 96), "#f6f2e4")
    sm = rast(ellipse(mx, my, 96, 96)).full()
    for (dx, dy, rr) in ((-30, -20, 30), (24, 18, 22), (10, -40, 14), (-10, 34, 18)):
        sky.flat(ellipse(mx + dx, my + dy, rr, rr * .8), "#d8d4cc", alpha=.6, clip=sm, blur=4)
    r_ = np.random.default_rng(3)
    for _ in range(40):
        x, y = r_.uniform(0, W), r_.uniform(0, 700)
        if math.hypot(x - mx, y - my) < 200: continue
        sky.flat(ellipse(x, y, 1.6, 1.6), "#e8eeff", alpha=r_.uniform(.3, .8))
    Gm = G()
    for (cx, cy, w, h, sd) in ((760, 300, 420, 90, 3), (180, 520, 360, 70, 5), (920, 140, 300, 60, 8)):
        try:
            Gm.cloud2(sky, cx, cy, w, h, (mx, my), base="#3a3a6a", lit="#c8d0f0", shade="#22224a", rim="#eef2ff", seed=sd)
        except Exception:
            pass
    # warm spill under each lit window on the facade
    for ci in range(3):
        for rj in range(4):
            his = (ci, rj) == S19_HIS
            on = his or ((ci, rj) in S19_OTHERS and lit_others[S19_OTHERS.index((ci, rj))])
            if on:
                x, y = camr.pt(v3(S19["cols"][ci], S19["rows"][rj] - 1.2, S19["Zf"]))
                fac.add(ellipse(x, y, 150, 120), "#ff9a50", alpha=.35, blur=40)
    occl = np.clip(fac.a + wall.a + props.a, 0, 1)
    rm = np.zeros((H, W), np.float32); rm[:700] = 1; rm *= (1 - occl)
    glows = [(mx, my, 140, (.85, .9, 1.0), .7, 1.4), (mx, my, 620, (.45, .5, .85), .3)]
    glows.append((lx, ly - 8, 90, (1, .78, .45), .8)); glows.append((lx, ly + 300, 520, (1, .6, .3), .32))
    x, y = camr.pt(v3(S19["cols"][1], S19["rows"][2], S19["Zf"]))
    glows.append((x, y, 140, (1, .72, .4), .35))
    for ci, rj in S19_OTHERS:
        if lit_others[S19_OTHERS.index((ci, rj))]:
            x2, y2 = camr.pt(v3(S19["cols"][ci], S19["rows"][rj], S19["Zf"]))
            glows.append((x2, y2, 110, (1, .72, .4), .25))
    Lp = dict(sun=S19_MOON, glow=glows, rays=dict(mask=rm, k=.35, length=.75, tint=(.75, .82, 1.0), src=S19_MOON),
              haze=[(0, 900, "#5a64a0", .12)], bloom=(.82, .35, (.9, .92, 1.0)), vig=.22, vig_col=(.06, .05, .12), sat=.95)
    gr = M["ground"]
    x, y = camr.pt(v3(S19["cols"][1], 0.0, S19["Zf"] - 2.5))
    gr.add(ellipse(x, y + 140, 50, 150), "#ffb060", alpha=.5, blur=10, clip=M["pud"])
    for bxw, bz in ((-2.0, S19["Zf"] - 1.0), (-.9, S19["Zf"] - 1.1)):
        q = camr.pt(v3(bxw, 0, bz)); gr.multiply(ellipse(q[0], q[1] + 6, 70, 18), (.3, .28, .36), alpha=.8, blur=8)
    layers = [(sky, {}), (gr, {}), (fac, dict(haze=.06, haze_col="#4a5088")), (win, {}), (props, {}), (wall, {}), (near, {})]
    return layers, Lp, occl, dict(win=win)

def _s19_states():
    def make():
        jobs = [(dict(lit_others=(True, True, True)), {"l3": "full"}),
                (dict(lit_others=(False, True, True)), {"l2": "full"}),
                (dict(lit_others=(False, False, True)), {"l1": "full"}),
                (dict(lit_others=(False, False, False)), {"l0": "full"}),
                (dict(lit_others=(False, False, False), eyes=True), {"eyes": ("win", _s19_his_box())})]
        return B.bake(_s19_build, jobs, median=S19_MED, warm=.35)
    return B.kept("s19", make, deps=(_s19_build, _s19_window, _s19_props, _s19_near_window, _s19_set, _s19_cam, _s19_states), v=3)
S19_MED = 54.0

def _s19_his_box():
    camr = _s19_cam(); S = S19; cx, cy = S["cols"][1], S["rows"][2]; w, h = S["win"]
    (x0, y0), (x1, y1) = camr.pt(v3(cx - w / 2, cy + h / 2, S["Zf"])), camr.pt(v3(cx + w / 2, cy - h / 2, S["Zf"]))
    return (int(min(x0, x1)) - 4, int(min(y0, y1)) - 4, int(max(x0, x1)) + 4, int(max(y0, y1)) + 4)

def bats(c, f, n=4):
    """three bats flitting across the night sky (the only things awake out there): dark silhouettes, wings beating ~5 a second,
    each on its own wavy path; they keep the long block shot alive (the drift alone does not move a dark low-contrast facade)"""
    paths = [(-120.0, 210.0, 4.2, 40.0, 0.0, 1.5), (1180.0, 430.0, -3.6, 30.0, 2.0, 1.3), (-500.0, 560.0, 3.8, 50.0, 4.0, 1.15), (1500.0, 330.0, -4.0, 36.0, 5.0, 1.2)]
    for (x0, y0, vx, amp, ph, sz) in paths[:n]:
        x = x0 + vx * (f % 600); y = y0 + amp * math.sin(f / 11.0 + ph) + 14 * math.sin(f / 4.3 + ph * 2)
        if x < -80 or x > W + 80: continue
        k = 30 * sz; fl = math.sin(f * 1.9 + ph * 3)                 # wing beat
        d = 1 if vx > 0 else -1
        pth = skia.Path()
        pth.moveTo(x - k, y - k * .55 * fl); pth.quadTo(x - k * .55, y - k * .15, x - k * .45, y + k * .25 * (1 - fl))
        pth.quadTo(x - k * .25, y + k * .05, x, y + k * .18); pth.quadTo(x + k * .25, y + k * .05, x + k * .45, y + k * .25 * (1 - fl))
        pth.quadTo(x + k * .55, y - k * .15, x + k, y - k * .55 * fl); pth.quadTo(x + k * .5, y - k * .1, x, y - k * .12); pth.close()
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color=skia.Color4f(.07, .05, .1, 1)))
        c.drawOval(skia.Rect(x - k * .14, y - k * .2, x + k * .14, y + k * .22), skia.Paint(AntiAlias=True, Color=skia.Color4f(.07, .05, .1, 1)))
        for sg in (-1, 1):
            c.drawPath(skia.Path.Polygon([(x + sg * k * .05 + d * 2, y - k * .16), (x + sg * k * .12 + d * 2, y - k * .34), (x + sg * k * .14 + d * 2, y - k * .12)], True),
                       skia.Paint(AntiAlias=True, Color=skia.Color4f(.07, .05, .1, 1)))

def shot19(c, f, st):
    S = _s19_states()
    f_dark = beat_frame(st, 0, 1971); f_eyes = beat_frame(st, 1, 2050)
    names = ["l3", "l2", "l1", "l0"]
    a = act(st, "block")
    if a and a.get("win_a") is not None:
        # the beats' window channels (1 = lit -> 0), each an eased ramp: crossfade plate k -> k + 1
        off = 3.0 - sum(min(1.0, max(0.0, float(a.get(w, 1.0) or 0.0))) for w in ("win_a", "win_b", "win_c"))
        k = min(3, int(math.floor(off))); t_in = off - k
        eyes = float(a.get("eyes_on") or 0.0)
    else:
        k = 0; t_in = 0.0
        for i in range(3):
            t = (f - (f_dark + 4 * i)) / 6.0
            if t >= 1: k = i + 1
            elif t > 0: k = i; t_in = ease(t); break
        eyes = 1.0 if f >= f_eyes else 0.0
    with cam(c, st):
        B.put(c, S[names[k]])
        if t_in > 0 and k < 3: B.put(c, S[names[k + 1]], alpha=t_in)
        if eyes > 0: B.put(c, S["eyes"], alpha=min(1.0, eyes))
        motes(c, f, (0, 0, 1080, 760), n=10, seed=19, col=(.85, .9, 1.0), size=(2, 4), alpha=.45, src=S19_MOON)
        bats(c, f)


# ====================================================================== the room shots: A's Bedroom ray-traced as the plate,
# the hero / cat / props painted over it with depthlight forms, one light pass + fixed grade per shot
_ROOM = {}
def room_plane(cam, tod, n_lit=0, mess=0.0, chair=True, sofa=True, bulb_k=1.0, lamp=None):
    key = (tuple(np.round(cam.e, 4)), tuple(np.round(cam.fwd, 4)), cam.f, cam.cx, cam.cy, tod, n_lit, mess, chair, sofa, bulb_k, lamp)
    if key not in _ROOM:
        Gm = G(); R = Gm.Bedroom(chair=chair, mess=mess, sofa=sofa)
        if len(_ROOM) > 6: _ROOM.clear()
        _ROOM[key] = R.render(cam, tod, n_lit=n_lit, bulb_k=bulb_k, lamp=lamp)
    r = _ROOM[key]
    pl = Plane(); pl.rgb[:] = np.clip(r["img"], 0, 4).astype(np.float32); pl.a[:] = 1
    return pl, r

def night_tint(pl, amb=(.46, .44, .62), warm_src=None, warm=(1.0, .72, .42), warm_k=.55, warm_r=900.0, cool_src=None, cool=(.6, .75, 1.0), cool_k=.0, cool_r=400.0):
    """bring a painted plane into the room's night exposure: albedo x (cool ambient + warm falloff from the bulbs [+ a cool
    source such as a phone screen]). Without this the painted figures sit at day brightness and the median fit crushes the room."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    lit = np.ones((H, W, 3), np.float32) * np.array(amb, np.float32)
    if warm_src is not None:
        fall = np.exp(-((xx - warm_src[0]) ** 2 + (yy - warm_src[1]) ** 2) / (2 * warm_r ** 2))
        lit += fall[..., None] * np.array(warm, np.float32) * warm_k
    if cool_src is not None:
        fall = np.exp(-((xx - cool_src[0]) ** 2 + (yy - cool_src[1]) ** 2) / (2 * cool_r ** 2))
        lit += fall[..., None] * np.array(cool, np.float32) * cool_k
    pl.rgb *= lit

def cat_lit(cat, warm_src=(150, 300), warm_k=.5, amb=(.6, .54, .56)):
    """the cat stays ginger-and-white at night: a warm ambient + the bulbs' falloff (not the cool night ambient)"""
    night_tint(cat, amb=amb, warm_src=warm_src, warm_k=warm_k, warm_r=1100)
    return (cat.a > .5).astype(np.float32)

def floor_bounce(room, y0=1250, col=(1.0, .68, .38), k=.55, props=True, seed=0, L=(.3, -.6, .6)):
    """the dark lower third: warm bounce light rising off the floor/duvet and a few things lying there with contact shadows"""
    yy = np.arange(H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    xx = np.arange(W, dtype=np.float32)[None, :] * np.ones((H, 1), np.float32)
    g = np.clip((yy - y0) / 500.0, 0, 1) * (.65 + .35 * np.cos((xx - 540) / 700.0))
    room.rgb += (g * k)[..., None] * np.array(col, np.float32) * np.clip(room.rgb.mean(axis=2, keepdims=True) * 3 + .12, 0, 1)
    if not props: return
    r_ = np.random.default_rng(seed)
    pr = Plane()
    for i in range(3):
        x = 140 + i * 400 + r_.uniform(-60, 60); y = y0 + 330 + r_.uniform(0, 220)
        pr.multiply(ellipse(x + 8, y + 26, 120, 26), (.4, .32, .3), alpha=.8, blur=10)
        if i == 0: sock(pr, x, y, 190, r_.uniform(-30, 30), col="#e85a4a")
        elif i == 1: paper_sheet(pr, x, y, 200, 150, r_.uniform(-20, 20), seed=i)
        else: sock(pr, x, y, 170, r_.uniform(140, 200), col="#4a8ad8")
    night_tint(pr, amb=(.55, .5, .6), warm_src=(540, 1900), warm_k=.6, warm_r=600)
    room.rgb[:] = pr.rgb + room.rgb * (1 - pr.a[..., None])

def garments(p, cx, cy, w, h, seed=0, L=(.3, -.6, .6)):
    """clothes that read as clothes on a heap: a sleeve with its rib cuff, a T-shirt collar, a striped top, a jeans leg with its
    seam and pocket, a towel with fringe, each with a fold line"""
    r_ = np.random.default_rng(seed)
    kinds = ["sleeve", "jeans", "stripe", "collar", "towel", "sleeve"]
    for i, kd in enumerate(kinds):
        x = cx + r_.uniform(-w / 2, w / 2) * .8; y = cy + r_.uniform(-h / 2, h / 2) * .8
        ang = r_.uniform(-40, 40); ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        Q = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
        sz = r_.uniform(.8, 1.15) * min(w, 520) * .22
        if kd == "sleeve":
            col = ["#c8463a", "#3a7ac8", "#e8b23a"][i % 3]
            tube = spline([Q(-sz, -sz * .22), Q(sz * .8, -sz * .18), Q(sz * .8, sz * .18), Q(-sz, sz * .26)], closed=True, t=.4)
            form(p, tube, col, light=L, shade=mix(col, "#1a1010", .55), core=.35, rim="#ffe8c8", rim_dir=(0, -1, 0), rim_px=3, ink=6, R=sz * .2)
            cuff = poly([Q(sz * .8, -sz * .19), Q(sz * 1.0, -sz * .17), Q(sz * 1.0, sz * .17), Q(sz * .8, sz * .19)])
            form(p, cuff, mix(col, "#ffffff", .15), light=L, shade=mix(col, "#1a1010", .5), core=.2, ink=5, R=3)
            for t in (.84, .9, .96): p.stroke([Q(sz * t, -sz * .16), Q(sz * t, sz * .16)], 2, 2, mix(col, "#1a1010", .5), taper=(0, 0))
            p.stroke([Q(-sz * .6, 0), Q(sz * .2, sz * .05)], 4, 1, mix(col, "#1a1010", .6), alpha=.7)
        elif kd == "jeans":
            leg = spline([Q(-sz * 1.1, -sz * .3), Q(sz, -sz * .26), Q(sz, sz * .26), Q(-sz * 1.1, sz * .34)], closed=True, t=.3)
            form(p, leg, "#3a5a8a", light=L, shade="#16243a", core=.35, rim="#c8d8ff", rim_dir=(0, -1, 0), rim_px=3, ink=6, R=sz * .2)
            p.stroke([Q(-sz, 0), Q(sz * .95, 0)], 3, 3, "#e8b23a", alpha=.8, taper=(0, 0))
            p.ink(poly([Q(-sz * .8, -sz * .25), Q(-sz * .4, -sz * .25), Q(-sz * .4, -sz * .02), Q(-sz * .8, -sz * .02)]), 3, "#e8b23a")
        elif kd == "stripe":
            top = spline([Q(-sz, -sz * .5), Q(sz, -sz * .45), Q(sz * .9, sz * .5), Q(-sz, sz * .45)], closed=True, t=.5)
            form(p, top, "#f2ece0", light=L, shade="#8a8090", core=.3, ink=6, R=sz * .2)
            m = rast(top).full()
            for k in range(-3, 4): p.stroke([Q(-sz, k * sz * .14), Q(sz, k * sz * .14 + sz * .05)], sz * .06, sz * .06, "#2a4a8a", clip=m, taper=(0, 0))
        elif kd == "collar":
            tee = spline([Q(-sz, -sz * .45), Q(sz, -sz * .45), Q(sz * .95, sz * .5), Q(-sz * .95, sz * .5)], closed=True, t=.5)
            form(p, tee, "#7ab87a", light=L, shade="#2a5a2a", core=.3, ink=6, R=sz * .2)
            p.stroke([Q(-sz * .3, -sz * .45), Q(0, -sz * .15), Q(sz * .3, -sz * .45)], sz * .09, sz * .09, "#5a9a5a")
            p.stroke([Q(-sz * .3, -sz * .45), Q(0, -sz * .15), Q(sz * .3, -sz * .45)], 3, 3, INK, alpha=.8)
        else:
            tw = spline([Q(-sz, -sz * .4), Q(sz, -sz * .35), Q(sz, sz * .4), Q(-sz, sz * .35)], closed=True, t=.4)
            form(p, tw, "#e88aa0", light=L, shade="#7a3a4a", core=.3, ink=6, R=sz * .2)
            for t in np.linspace(-.35, .35, 8): p.stroke([Q(sz, sz * t), Q(sz * 1.12, sz * t)], 2.5, 2, "#e88aa0", taper=(0, 0))

def bulb_glows(glows, col=(1, .74, .42), k=.55):
    out = []
    for g in glows or ():
        x, y, rr = g[0], g[1], g[2]; kk = g[3] if len(g) > 3 else 1.0
        out.append((x, y, rr * 1.6, col, k * kk))
    return out

def phone(p, cx, cy, w, h, ang=0.0, side="back", glow=1.0, L=(.3, -.5, .7), buzz=0.0):
    """a phone: side 'back' (dark case, camera bump, a lit edge), 'screen' (cold lit glass, a chat bubble), 'edge'"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R(x, y): return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    body = spline([R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)], closed=True, t=.0)
    rr = min(w, h) * .16
    def rrect(x0, y0, x1, y1, r_):
        pts = []
        for (qx, qy, a0) in ((x1 - r_, y0 + r_, -90), (x1 - r_, y1 - r_, 0), (x0 + r_, y1 - r_, 90), (x0 + r_, y0 + r_, 180)):
            for t in np.linspace(0, 90, 5): pts.append(R(qx + r_ * math.cos(math.radians(a0 + t)), qy + r_ * math.sin(math.radians(a0 + t))))
        return poly(pts)
    body = rrect(-w / 2, -h / 2, w / 2, h / 2, rr)
    if side == "screen":
        form(p, body, "#1e1e2a", light=L, shade="#0e0e16", core=.1, ink=6, R=8)
        gl = rrect(-w / 2 + w * .07, -h / 2 + w * .07, w / 2 - w * .07, h / 2 - w * .07, rr * .7)
        p.grad(gl, [(0, "#cfe4ff"), (1, "#8fb4f0")], R(0, -h / 2), R(0, h / 2))
        gm = rast(gl).full()
        for k, (bx, by, bw_, col) in enumerate(((-.12, -.28, .55, "#ffffff"), (.12, -.08, .5, "#5ab0ff"), (-.1, .14, .4, "#ffffff"))):
            p.flat(rrect(w * (bx - bw_ / 2), h * by - h * .05, w * (bx + bw_ / 2), h * by + h * .05, h * .04), col, clip=gm)
    else:
        form(p, body, "#2a2836", light=L, shade="#121018", core=.25, grad=.5, rim="#c8d4ff", rim_dir=(-.5, -1, 0), rim_px=4, ink=6, R=10)
        bump = rrect(-w / 2 + w * .1, -h / 2 + w * .1, -w / 2 + w * .48, -h / 2 + w * .5, w * .1)
        form(p, bump, "#3a3846", light=L, shade="#16141e", core=.2, ink=4, R=4)
        for (ox, oy) in ((.2, .2), (.38, .2), (.2, .38)):
            q = R(-w / 2 + w * ox, -h / 2 + w * oy); p.flat(ellipse(q[0], q[1], w * .06, w * .06), "#0a0a10")
        if glow > 0:
            p.stroke([R(-w / 2, -h / 2 + rr), R(-w / 2, h / 2 - rr)], 4, 4, "#a8d0ff", alpha=.7 * glow, blur=2)
    if buzz > 0:
        for sg in (-1, 1):
            for k in range(3):
                x0 = sg * (w / 2 + 14 + k * 12)
                p.stroke([R(x0, -h * .18 + k * 4), R(x0 + sg * 4, 0), R(x0, h * .18 - k * 4)], 5, 5, "#fff0d0", alpha=buzz * (1 - k * .25), taper=(.3, .3))
    return body

def duvet(p, pts, col="#d8b25a", shade="#7a5a3a", L=(.3, -.6, .7), folds=(), seed=0, rim="#ffd8a0", rim_dir=(0, -1, 0)):
    m = spline(pts, closed=True, t=.55)
    form(p, m, col, light=L, shade=shade, core=.35, grad=.5, bounce="#a06a40", rim=rim, rim_dir=rim_dir, rim_px=6, ink=10, R=60)
    mm = rast(m).full()
    for f_ in folds:
        p.stroke(f_, 9, 2, shade, alpha=.55, clip=mm, taper=(.2, .8), blur=2)
        p.stroke([(x + 5, y - 5) for x, y in f_], 4, 1, "#fff0c0", alpha=.35, clip=mm, taper=(.2, .8), blur=1)
    # the quilt: wide soft stripes, stitched squares (wavy, so it reads as cloth), mottling, the lit crest along the top edge
    x0, y0, x1, y1 = [int(v) for v in (min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts))]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    wob = 14 * np.sin(yy / 90.0 + seed) + 10 * np.sin(xx / 130.0)
    stripe = (np.sin((xx + wob * .8 + yy * .25) / 38.0) > .35).astype(np.float32)
    stripe = cv2.GaussianBlur(stripe, (0, 0), 3)
    p.rgb += (stripe * mm)[..., None] * (np.array(D.C("#fff0b0"), np.float32) - p.rgb) * .18 * p.a[..., None]
    ux = (xx + wob) % 260; uy = (yy + wob * .6) % 230
    lx_ = D.smoothstep(4.0, 0.0, np.minimum(ux, 260 - ux)); ly_ = D.smoothstep(4.0, 0.0, np.minimum(uy, 230 - uy))
    stitch = np.maximum(lx_, ly_) * mm * (.6 + .4 * (np.sin((xx + yy) / 6.0) > 0))
    p.rgb *= (1 - .16 * stitch)[..., None]
    nz = B._noise((H, W), (10, 14), seed + 31, 3)
    p.rgb *= (.9 + .2 * nz * mm)[..., None] + (1 - mm)[..., None] * 0
    top = np.zeros((H, W), np.float32)
    cv2.polylines(top, [np.array(spline(pts[:max(2, len(pts) // 2)], t=.55).points if hasattr(spline(pts[:2]), "points") else np.array(pts[:max(2, len(pts) // 2)], np.int32)).astype(np.int32)], False, 1.0, 22)
    top = cv2.GaussianBlur(top, (0, 0), 10) * mm
    p.rgb += top[..., None] * np.array(D.C(rim), np.float32) * .35 * p.a[..., None]
    return m

def cat_draw(p, pose, view_yaw, view_pitch, cx, cy, ppu, anchor=(0, 2.0, 0), L=(-.45, -.55, .7), rd=(1, -.4, 0), night=True, **kw):
    Gm = G(); camc = Gm.cat_cam(view_yaw, view_pitch, cx, cy, ppu, anchor=anchor)
    Gm.Cat(pose, **kw).paint(p, camc, L=L, rd=rd, ink=10, night=night)

# ---------------------------------------------------------------------- SHOT 18: 1:07 AM, both awake
def _bed_cam18():
    return Cam((0.72, 2.35, 0.55), (0.72, 0.55, 3.25), f=1150.0, cx=540, cy=700)

def _s18_build(n_lit=2, hero_blink=False, cat_blink=False):
    """1:07 AM, both wide awake: him on his back (left), the cat sitting up on the duvet beside him (right), both faces lit
    by the phone between them. The pillow is a blue-grey case, darker than his face and running off to the LEFT only
    (one long shape, never two white lobes round his head = 'ears', Critic GAG-B1)."""
    Gm = G(); camr = _bed_cam18()
    room, r = room_plane(camr, "night_bulbs", n_lit=n_lit, bulb_k=1.5)
    room.rgb *= 3.2
    bl = Plane(); glows = Gm.bulbs(bl, camr, n_lit=n_lit, L=(-.4, -.5, .7))
    L = (.35, -.75, .55); rd = (-.6, -1, 0)
    hero = Plane(); hero.ink_k = 1.1
    hx, hy, hr = 400, 650, 190
    # the pillow: one long rounded slab from off the left edge to just past his right ear, blue-grey case with fine stripes
    pm = spline([(-80, hy - 190), (hx + 120, hy - 215), (hx + 250, hy - 150), (hx + 265, hy + 40), (hx + 150, hy + 120), (-80, hy + 130)], closed=True, t=.5)
    form(hero, pm, "#8e9ab8", light=L, shade="#3e4462", core=.3, grad=.6, rim="#ffd8a0", rim_dir=(0, -1, 0), rim_px=5, ink=10, R=50)
    pmm = rast(pm).full()
    for k in range(-14, 6):
        hero.stroke([(hx + k * 34, hy - 260), (hx + k * 34 + 60, hy + 160)], 5, 5, "#6a7698", alpha=.45, clip=pmm, taper=(0, 0))
    hero.stroke([(hx - 330, hy - 60), (hx - 200, hy - 20), (hx - 90, hy - 70)], 6, 2, "#3e4462", alpha=.5, clip=pmm)
    hero.multiply(ellipse(hx + 20, hy + 40, 230, 120), (.5, .48, .62), alpha=.75, blur=26, clip=pmm)
    Gm.hero_head(hero, hx, hy, hr, 0.0, -6.0, Gm.HSPEC(eyes="closed" if hero_blink else "wide", look=(.35, -.55), mouth="flat", brows="calm", lid=0.0), L, rd, ink=13, pencil=False)
    # the duvet up to the chin, filling the frame to the bottom edge
    dv = duvet(hero, [(-120, hy + 165), (hx - 120, hy + 150), (hx + 200, hy + 160), (1200, hy + 200), (1200, 2100), (-120, 2100)],
          folds=[[(hx - 230, hy + 300), (hx - 90, hy + 520), (hx - 60, hy + 760)], [(hx + 300, hy + 280), (hx + 230, hy + 600)],
                 [(hx + 40, hy + 230), (hx + 110, hy + 360)], [(hx + 460, hy + 820), (hx + 380, hy + 1150)], [(hx - 300, hy + 880), (hx - 230, hy + 1180)],
                 [(150, 1700), (330, 1880)], [(700, 1620), (860, 1860)]],
          L=L, rim_dir=(0, -1, 0))
    dm = rast(dv).full()
    for k in range(-6, 9):                                    # the quilt's stripes running down the bed (fan out toward us)
        hero.stroke([(hx + k * 60, hy + 170), (hx + k * 125, 1980)], 16, 30, "#f0cc70", alpha=.28, clip=dm, taper=(0, 0))
    # the near end of the bed: a paperback face down, the charger cable snaking to the phone, his feet as two bumps
    book = poly([(150, 1560), (420, 1500), (450, 1640), (180, 1710)])
    hero.multiply(ellipse(300, 1690, 170, 40), (.45, .36, .36), alpha=.8, blur=14)
    form(hero, book, "#c8463a", light=L, shade="#5a1a1a", core=.25, rim="#ffe0b0", rim_dir=(0, -1, 0), rim_px=4, ink=8, R=8)
    hero.flat(poly([(175, 1580), (420, 1522), (425, 1545), (180, 1603)]), "#f4ecd8")
    hero.stroke([(240, 1620), (390, 1585)], 7, 7, "#f4c52e", alpha=.9, taper=(0, 0))
    hero.stroke([(hx + 40, hy + 380), (hx + 140, 1250), (hx + 60, 1420), (hx + 260, 1560), (1100, 1500)], 7, 7, "#f2f2f2", alpha=.95, taper=(0, 0))
    hero.stroke([(hx + 40, hy + 380), (hx + 140, 1250), (hx + 60, 1420), (hx + 260, 1560), (1100, 1500)], 2, 2, INK, alpha=.5, taper=(0, 0))
    for (fx, fy) in ((620, 1820), (820, 1790)):
        hero.add(ellipse(fx - 20, fy - 30, 110, 60), "#fff0c0", alpha=.25, blur=20, clip=dm)
        hero.multiply(ellipse(fx + 30, fy + 40, 120, 50), (.6, .5, .5), alpha=.6, blur=20, clip=dm)
    # the phone held over his chest (its back to us), the two ball hands on its sides
    for sg in (-1, 1):
        Gm.harm(hero, (hx + sg * 150, hy + 420), (hx + sg * 92, hy + 265), L, rd, 36, ink=11, w=44, bend=.15 * sg)
    phone(hero, hx, hy + 250, 128, 215, ang=0, side="back", glow=1.0, L=L)
    hero.add(ellipse(hx, hy + 60, 190, 150), "#9cc4ff", alpha=.3, blur=30)
    hero.add(ellipse(hx, hy + 170, 120, 40), "#9cc4ff", alpha=.35, blur=14)
    # the cat sitting up on the duvet at his side, A's model front on, wide eyes and huge round pupils on the phone
    cat = Plane(); cat.ink_k = 1.05
    ccx, ccy = 790, 905
    cat.multiply(ellipse(ccx + 10, ccy + 175, 200, 46), (.4, .32, .36), alpha=.85, blur=16)
    cat_draw(cat, "sit", -14, 16, ccx, ccy, 92, L=(-.25, -.45, .75), rd=(-.6, -1, 0), night=False, head_yaw=-16, head_pitch=-12,
             pupils="round", eyes="closed" if cat_blink else "wide", ears="forward", look=(-.35, .05))
    night_tint(hero, amb=(.62, .58, .72), warm_src=(950, 250), warm_k=.75, cool_src=(hx, hy + 120), cool_k=.6, cool_r=300)
    cm = cat_lit(cat, warm_src=(950, 250), warm_k=.45, amb=(.7, .58, .52))
    cat.rgb += (np.exp(-((np.mgrid[0:H, 0:W][1] - (hx + 120)) ** 2 + (np.mgrid[0:H, 0:W][0] - (hy + 200)) ** 2) / (2 * 380.0 ** 2)).astype(np.float32)[..., None]
                * np.array((.35, .45, .6), np.float32) * cat.rgb * cat.a[..., None])
    floor_bounce(room, 1300, props=False)
    occl = np.clip(hero.a + cat.a, 0, 1)
    gl = bulb_glows(glows, k=.75) + [(hx, hy + 250, 300, (.62, .78, 1.0), .45), (950, 250, 700, (1, .72, .42), .25)]
    Lp = dict(sun=(hx, hy + 250), glow=gl, haze=[(0, 520, "#4a3a6a", .06)], bloom=(.8, .35, (1, .84, .62)), vig=.16, vig_col=(.08, .05, .12), sat=.97,
              sat_masks=[(cm, .25)])
    layers = [(room, {}), (bl, {}), (hero, {}), (cat, {})]
    return layers, Lp, occl, dict(hero=hero, cat=cat, bulbs=bl)

S18_MED = 46.0
def _s18_states():
    def make():
        jobs = [(dict(n_lit=2), {"lit2": "full"}), (dict(n_lit=3), {"lit3": "full"}), (dict(n_lit=2, hero_blink=True), {"lit2_hb": "full"}),
                (dict(n_lit=3, hero_blink=True), {"lit3_hb": "full"}), (dict(n_lit=3, cat_blink=True), {"lit3_cb": "full"})]
        return B.bake(_s18_build, jobs, median=S18_MED, warm=.5)
    return B.kept("s18", make, deps=(_s18_build, _bed_cam18, room_plane, phone, duvet, cat_draw, bulb_glows, _s18_states, cat_lit, night_tint), v=8)

def blink_on(lf, starts, dur=5):
    return any(t <= lf < t + dur for t in starts)

def shot18(c, f, st):
    S = _s18_states()
    f_lit = beat_frame(st, 0, 1798)
    lf = f - st["f0"]
    lit = "lit3" if swapped(st, "bulbs", f, f_lit) else "lit2"
    k = lit
    if blink_on(lf, (40, 128)): k = lit + "_hb"
    elif lit == "lit3" and blink_on(lf, (86,), 6): k = "lit3_cb"
    with cam(c, st):
        B.put(c, S[k])
        motes(c, f, (480, 60, 1080, 900), n=14, seed=18, src=(950, 250))
    # the time card: pop in at its beat, out 8 f before the cut
    f_tc = beat_frame(st, 1, 1875)
    if f >= f_tc and f < st["f1"] - 8:
        spr = _tc()
        B.put_scaled(c, spr, B.pop_k(f, f_tc, 6), 830, 425)

_TC = {}
def _tc():
    if "tc" not in _TC: _TC["tc"] = B.time_card_sprite("1:07 AM", 830, 425)
    return _TC["tc"]


# ---------------------------------------------------------------------- shared props for the night bed shots
def notebook_hold(ang=-12, w=150, h=190, open_=True):
    def f_(p, hand):
        x, y = hand; ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
        L = (.3, -.6, .7)
        cover = poly([R(-w, -h * .55), R(w * .1, -h * .62), R(w * .1, h * .4), R(-w, h * .48)])
        form(p, cover, "#c8463a", light=L, shade="#6a1e1a", core=.2, ink=7, R=8)
        pg = poly([R(-w * .92, -h * .5), R(w * .02, -h * .56), R(w * .02, h * .34), R(-w * .92, h * .42)])
        form(p, pg, "#f6f0e2", light=L, shade="#b8a890", core=.15, ink=5, R=6)
        pm = rast(pg).full()
        for k in range(7):
            v = -h * .4 + k * h * .11
            p.stroke([R(-w * .85, v), R(-w * .05, v - 8)], 3, 3, "#9ab0d8", alpha=.7, clip=pm, taper=(0, 0))
        p.stroke([R(-w * .8, -h * .3), R(-w * .5, -h * .38), R(-w * .3, -h * .2), R(-w * .12, -h * .32)], 5, 3, "#2a3a6a", clip=pm)
        p.stroke([R(-w * .78, -h * .02), R(-w * .4, -h * .06), R(-w * .2, h * .04)], 5, 3, "#2a3a6a", clip=pm)
        p.flat(ellipse(*R(-w * .45, h * .2), 18, 18), "#f4c52e", clip=pm); p.ink(ellipse(*R(-w * .45, h * .2), 18, 18), 3, INK)
    return f_

def phone_hold(ang=0, w=96, h=165, side="back"):
    def f_(p, hand):
        phone(p, hand[0], hand[1] - h * .3, w, h, ang=ang, side=side)
    return f_

def bake_full(name, builder, kws, median=34.0, warm=.5, deps=(), v=1):
    """one full-frame image per drawing; kws: {key: builder kwargs}. The grade is measured on the FIRST key."""
    keys = list(kws.keys())
    def make():
        return B.bake(builder, [(kws[k], {k: "full"}) for k in keys], median=median, warm=warm)
    return B.kept(name, make, deps=tuple(deps) + (builder, room_plane, phone, duvet, cat_draw, night_tint, bulb_glows, notebook_hold, phone_hold, bake_full), v=v)

# ---------------------------------------------------------------------- SHOT 20: bolt upright + the cat's zoomie
def _cam20():
    return Cam((0.95, 0.62, 1.25), (0.6, 1.25, 3.7), f=900.0, cx=540, cy=760)

S20_CAT = [(250, 930), (470, 890), (700, 950)]          # the leap's three drawings, left to right
S20_TUFT = [1.4, .88, 1.22, .94, 1.08, 1.0]

def _s20_build(k=5, cat_on=False):
    Gm = G(); camr = _cam20()
    room, r = room_plane(camr, "night_bulbs", n_lit=3, bulb_k=1.6); room.rgb *= 3.0
    bl = Plane(); glows = Gm.bulbs(bl, camr, n_lit=3)
    L = (-.25, -.55, .6); rd = (.3, -1, 0)
    hero = Plane(); hero.ink_k = 1.1
    hx, hy, hr = 600, 620, 215
    Gm.hero(hero, hx, hy, hr, 28, -4, Gm.HSPEC(eyes="wide", look=(.15, -.1), mouth="o", brows="raised", lid=0.0), L, rd, ink=13,
            bottom=5.2, tuft=S20_TUFT[k], arms=[dict(sh="near", hand=(hx - 250, hy + 230), bend=-.25, hold=notebook_hold(-18, 170, 215)),
                                                dict(sh="far", hand=(hx + 210, hy + 520), bend=.2)])
    for (ex, ey) in ((hx + 40, hy - 18), (hx + 150, hy - 12)):         # the glint in both eyes
        hero.flat(ellipse(ex, ey, 9, 9), "#ffffff"); hero.add(ellipse(ex, ey, 24, 24), "#fff4c0", alpha=.6, blur=6)
    # duvet heaped near the lens, quilted, with things that fell off when he sat up: a pen, a sock, a sheet of notes
    dv = duvet(hero, [(-120, 1080), (300, 1010), (640, 1060), (1200, 990), (1200, 2000), (-120, 2000)],
          folds=[[(160, 1150), (330, 1400)], [(700, 1120), (600, 1500)], [(900, 1200), (1000, 1600)], [(300, 1550), (420, 1900)], [(760, 1600), (700, 1950)]],
          L=L, rim_dir=(.3, -1, 0))
    dm = rast(dv).full()
    for j in range(-6, 9):
        hero.stroke([(80 + j * 110, 1040), (j * 175 - 40, 1990)], 14, 28, "#f0cc70", alpha=.25, clip=dm, taper=(0, 0))
    hero.add(ellipse(520, 1250, 460, 120), "#fff0c0", alpha=.2, blur=30, clip=dm)
    sock(hero, 260, 1640, 210, 25, col="#4a8ad8"); hero.multiply(ellipse(270, 1690, 120, 24), (.45, .35, .35), alpha=.7, blur=10)
    paper_sheet(hero, 800, 1560, 250, 190, -14, seed=20)
    hero.stroke([(560, 1760), (700, 1700)], 14, 14, "#f4c52e", taper=(0, 0)); hero.stroke([(700, 1700), (720, 1692)], 10, 4, "#3a2a1a", taper=(0, 0))
    hero.ink(spline([(560, 1760), (700, 1700)], closed=False), 3, INK)
    cat = Plane(); cat.ink_k = 1.1
    if cat_on:
        cx_, cy_ = S20_CAT[1]
        cat_draw(cat, "leap", -88, 4, cx_, cy_, 72, L=(-.3, -.6, .6), rd=(.3, -1, 0), night=False, eyes="wide", pupils="huge", ears="back")
        for j in range(3):          # speed lines behind it
            y = cy_ - 40 + j * 40; cat.stroke([(cx_ - 260 - j * 30, y), (cx_ - 140, y)], 6, 1, "#fff0d0", alpha=.55, taper=(.9, .1))
    night_tint(hero, amb=(.6, .56, .7), warm_src=(760, 200), warm_k=.85); cm = cat_lit(cat, warm_src=(760, 200), amb=(.72, .62, .58))
    occl = np.clip(hero.a + cat.a, 0, 1)
    Lp = dict(sun=(760, 200), glow=bulb_glows(glows, k=.8), haze=[(0, 700, "#5a4070", .06)], bloom=(.78, .38, (1, .84, .62)), vig=.16, vig_col=(.08, .05, .12),
              sat_masks=[(cm, .25)])
    return [(room, {}), (bl, {}), (hero, {}), (cat, {})], Lp, occl, dict(hero=hero, cat=cat)

S20_MED = 46.0
def _s20_states():
    def make():
        jobs = [(dict(k=5), {"d5": "full"})] + [(dict(k=k), {"d%d" % k: "full"}) for k in (0, 1, 2, 3, 4)]
        jobs.append((dict(k=5, cat_on=True), {"cat": ("cat", None)}))
        return B.bake(_s20_build, jobs, median=S20_MED, warm=.5)
    return B.kept("s20", make, deps=(_s20_build, _cam20, room_plane, cat_draw, cat_lit, duvet, sock, paper_sheet, notebook_hold, _s20_states), v=3)

def shot20(c, f, st):
    S = _s20_states()
    lf = f - st["f0"]
    if lf < 12:
        k = min(5, lf // 2)                                  # the jolt: six tuft drawings on twos
    else:
        tr = float(chan(st, "hero", "tuft.rot", 0.0) or 0.0)  # then the tuft keeps quivering with the beats' loop
        k = 2 if tr > 3 else (3 if tr < -3 else 5)
    fly = chan(st, "cat", "fly", None)
    u = float(fly) if fly is not None else min(1.0, .3 + .7 * lf / 34.0)
    with cam(c, st):
        B.put(c, S["d%d" % k])
        if u < 1.0:
            # the zoomie: across the bed on an arc, nose up then down (the cat sprite was drawn at S20_CAT[1])
            x = lerp(-260.0, 1340.0, u); y = 960.0 - 170.0 * math.sin(math.pi * u)
            c.save(); c.translate(x - S20_CAT[1][0], y - S20_CAT[1][1])
            B.put_rot(c, S["cat"], -16.0 * math.cos(math.pi * u), S20_CAT[1][0], S20_CAT[1][1])
            c.restore()
        motes(c, f, (300, 0, 1080, 900), n=12, seed=20, src=(760, 200))

# ---------------------------------------------------------------------- SHOT 24: phone hover, the cat still stuck in the doorway
def _cam24():
    return Cam((0.35, 1.05, 3.45), (4.2, 1.15, 0.9), f=1500.0, cx=207, cy=560)

S24_LOOK = {"phone": (-.45, .55), "left": (-.85, .05), "right": (.85, .05)}
def _s24_build(dart=False, eyes="phone", blink=False):
    Gm = G(); camr = _cam24()
    room, r = room_plane(camr, "night_bulbs", n_lit=4, bulb_k=1.6); room.rgb *= 3.0
    L = (.35, -.5, .65); rd = (-.4, -1, 0)
    hall = Plane()
    P_ = lambda y, z: camr.pt(v3(4.15, y, z))
    dw = poly([P_(0, .6), P_(0, 1.42), P_(2.02, 1.42), P_(2.02, .6)])
    hall.grad(dw, [(0, "#ffe0a8"), (1, "#c8804a")], P_(2.0, 1.0), P_(0, 1.0)); hall.ink(dw, 8, INK)
    # the hall light spilling across the bedroom floor in front of the door (the floor the cat stands on reads)
    hall.flat(poly([P_(0, .6), P_(0, 1.42), camr.pt(v3(3.0, 0, 1.75)), camr.pt(v3(3.0, 0, .25))]), "#ffcf90", alpha=.4, blur=12)
    room.rgb[:] = hall.rgb + room.rgb * (1 - hall.a[..., None])
    # the cat still frozen half through the doorway (the same drawing as 23, smaller), cut by the near jamb, on the lit floor
    cat, cs, cm = doorway_cat(camr, 64, warm_src=(150, 300))
    hero = Plane(); hero.ink_k = 1.1
    hx, hy, hr = 640, 700, 215
    look = S24_LOOK[eyes]
    Gm.hero(hero, hx, hy, hr, -26, 8, Gm.HSPEC(eyes="closed" if blink else "open", look=look, mouth="flat", brows="sad" if not dart else "raised", lid=.15), L, rd, ink=13,
            bottom=5.6, arms=[dict(sh="far", hand=(hx - 70, hy + 400), bend=.1, hold=phone_hold(-8, 110, 190)),
                              dict(sh="near", hand=(hx + 60 if not dart else hx + 10, hy + 250), bend=-.2)])
    hero.add(ellipse(hx - 40, hy + 80, 200, 170), "#9cc4ff", alpha=.28, blur=30)
    dv = duvet(hero, [(-100, 1240), (400, 1200), (800, 1225), (1200, 1190), (1200, 2000), (-100, 2000)],
          folds=[[(200, 1300), (330, 1600)], [(760, 1290), (680, 1660)], [(480, 1500), (560, 1880)], [(980, 1420), (900, 1800)]], L=L)
    dm = rast(dv).full()
    for k in range(-5, 9):
        hero.stroke([(80 + k * 110, 1230), (k * 170 - 60, 1990)], 14, 26, "#f0cc70", alpha=.25, clip=dm, taper=(0, 0))
    # the far end of the duvet: his knees as a lit ridge, a sock and the notebook lying on it
    hero.add(ellipse(560, 1560, 380, 90), "#fff0c0", alpha=.22, blur=30, clip=dm)
    hero.multiply(ellipse(600, 1680, 420, 80), (.6, .5, .5), alpha=.45, blur=30, clip=dm)
    sock(hero, 250, 1700, 200, -20, col="#e85a4a"); hero.multiply(ellipse(260, 1740, 110, 22), (.45, .35, .35), alpha=.7, blur=10)
    paper_sheet(hero, 860, 1640, 230, 170, 12, seed=24)
    night_tint(hero, amb=(.6, .56, .7), warm_src=(150, 300), warm_k=.8, cool_src=(hx - 60, hy + 200), cool_k=.45, cool_r=280)
    floor_bounce(hero, 1500, props=False, k=.45)
    occl = np.clip(hero.a + cat.a + cs.a, 0, 1)
    Lp = dict(sun=(150, 300), glow=[(150, 300, 620, (1, .72, .42), .42), (hx - 70, hy + 300, 260, (.62, .78, 1.0), .32)],
              haze=[(0, 900, "#5a4070", .05)], bloom=(.78, .38, (1, .84, .62)), vig=.16, vig_col=(.08, .05, .12), sat_masks=[(cm, .25)])
    return [(room, {}), (cat, {}), (cs, {}), (hero, {})], Lp, occl, dict(hero=hero, cat=cat)

S24_MED = 48.0
def shot24(c, f, st):
    kws = {"hover": dict(dart=False), "blink": dict(blink=True)}
    for e in ("left", "right"): kws["h_" + e] = dict(eyes=e)
    for e in ("phone", "left", "right"): kws["d_" + e] = dict(dart=True, eyes=e)
    S = bake_full("s24", _s24_build, kws, median=S24_MED, deps=(_cam24, cat_lit, floor_bounce, doorway_cat, sock, paper_sheet), v=4)
    f_d = beat_frame(st, 0, 2510)
    cd = cur_drawing(st, "hero", None)
    dart = (cd == "phone_hover_dart") if cd else f >= f_d
    eyes = sub_drawing(st, "hero", "eyes", None)
    e = {"eyes_left": "left", "eyes_right": "right"}.get(eyes, "phone") if eyes else ("right" if dart and ((f - f_d) // 10) % 2 == 0 else "phone")
    if act(st, "hero").get("blink"): k = "blink"
    elif dart: k = "d_" + e
    else: k = "hover" if e == "phone" else "h_" + e
    with cam(c, st):
        B.put(c, S[k])
        motes(c, f, (0, 100, 700, 1100), n=12, seed=24, src=(150, 300))

# ---------------------------------------------------------------------- SHOT 25: send -> regret, close, lit from below
def _cam25():
    return Cam((2.2, 1.0, 2.6), (0.2, 1.7, 3.4), f=700.0, cx=540, cy=760)

def _s25_build(regret=False):
    # NOTE (2026-12-10): brighter (Critic LOOK-B1): room x2.6, warmer ambient, the screen light pooling on the hoodie
    Gm = G(); camr = _cam25()
    room, r = room_plane(camr, "night_bulbs", n_lit=4, bulb_k=1.7); room.rgb *= 2.6
    room.rgb[:] = cv2.GaussianBlur(room.rgb, (0, 0), 7)         # the room soft behind the close-up
    L = (.2, .7, .7); rd = (-.4, -1, 0)                          # lit from BELOW by the screen
    hero = Plane(); hero.ink_k = 1.15
    hx, hy, hr = 540, 700, 300
    spec = Gm.HSPEC(eyes="open", look=(.2, .7), mouth="grit", brows="angry", lid=.25) if not regret else \
           Gm.HSPEC(eyes="wide", look=(.0, .85), mouth="open", brows="sad", lid=0.0, mouth_w=1.4)
    hand = (hx + 170, 1160) if not regret else (hx + 200, 1210)
    Gm.hero(hero, hx, hy, hr, 24, 12 if not regret else 18, spec, L, rd, ink=14, bottom=7.0,
            arms=[dict(sh="near", hand=hand, bend=-.15)])
    phone(hero, hx - 20, 1215, 520, 200, ang=-4, side="edge", L=(.2, -.6, .7))
    hero.add(ellipse(hx, hy + 200, 300, 200), "#a8ccff", alpha=.35, blur=40)
    if regret:          # the 'sent' tick flying off the top of the phone
        for j in range(3): hero.stroke([(hx + 160 + j * 22, 1180 - j * 10), (hx + 190 + j * 22, 1140 - j * 10)], 6, 6, "#cfe4ff", alpha=.8)
    # the screen light pooling on the hoodie below the phone (the lower third is lit, not a flat dark slab)
    hero.add(ellipse(hx, 1480, 420, 260), "#a8ccff", alpha=.28, blur=50, clip=hero.a)
    for (x0_, y0_, x1_, y1_) in ((hx - 260, 1400, hx - 200, 1880), (hx + 190, 1420, hx + 250, 1880), (hx - 60, 1500, hx - 10, 1900)):
        hero.stroke([(x0_, y0_), (x1_, y1_)], 10, 4, "#1a2a3a", alpha=.35, clip=hero.a, taper=(.2, .4))
    night_tint(hero, amb=(.52, .5, .66), warm_src=(160, 360), warm_k=.75, cool_src=(hx, hy + 300), cool_k=.75, cool_r=480)
    Lp = dict(sun=(hx, 1300), glow=[(hx, 1300, 520, (.62, .78, 1.0), .5), (160, 360, 600, (1, .72, .42), .4)],
              bloom=(.78, .38, (1, .84, .62)), vig=.16, vig_col=(.08, .05, .12))
    return [(room, {}), (hero, {})], Lp, hero.a.copy(), dict(hero=hero)

S25_MED = 46.0
def sweat_drop(c, x, y, s, a):
    """a cartoon sweat drop sliding down the temple (drawn per frame inside the camera)"""
    if a <= .01: return
    pth = skia.Path(); pth.moveTo(x, y - s * 1.4); pth.cubicTo(x + s * .9, y - s * .2, x + s * .8, y + s * .9, x, y + s * .9)
    pth.cubicTo(x - s * .8, y + s * .9, x - s * .9, y - s * .2, x, y - s * 1.4); pth.close()
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color=skia.Color4f(.72, .88, 1.0, a)))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=s * .22, Color=skia.Color4f(.16, .12, .16, a)))
    c.drawCircle(x - s * .25, y + s * .1, s * .2, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, a)))

def shot25(c, f, st):
    S = bake_full("s25", _s25_build, {"send": dict(regret=False), "regret": dict(regret=True)}, median=S25_MED, deps=(_cam25,), v=2)
    sw = float(chan(st, "hero", "sweat", 0.0) or 0.0)
    with cam(c, st):
        B.put(c, S["regret" if swapped(st, "hero", f, beat_frame(st, 0, 2596)) else "send"])
        sweat_drop(c, 300, 470 + 40 * sw, 26, min(1.0, sw * 1.5))
        motes(c, f, (60, 900, 1020, 1500), n=12, seed=25, col=(.75, .85, 1.0), src=(540, 1215))

# ---------------------------------------------------------------------- SHOT 27: face-down in the pillow, the phone buzzing
def _cam27():
    return Cam((1.9, .75, 3.1), (0.2, .9, 3.3), f=800.0, cx=540, cy=760)

def _s27_build(buzz=0.0):
    Gm = G(); camr = _cam27()
    room, r = room_plane(camr, "night_bulbs", n_lit=4, bulb_k=1.5); room.rgb *= 2.0
    room.rgb[:] = cv2.GaussianBlur(room.rgb, (0, 0), 4)
    L0 = (-.25, -.65, .6); rd = (-.3, -1, 0)
    pl = Plane(); pl.ink_k = 1.1
    # the pillow: a big soft slab across the frame
    pil = spline([(-60, 900), (300, 800), (760, 820), (1140, 880), (1140, 1240), (-60, 1240)], closed=True, t=.6)
    form(pl, pil, "#efe8de", light=L0, shade="#8a7a90", core=.3, rim="#ffd8a0", rim_dir=(0, -1, 0), rim_px=6, ink=12, R=70)
    # the back and shoulder, three-quarter from his side, running off the right edge under the duvet
    back = spline([(560, 860), (720, 700), (1000, 660), (1180, 700), (1180, 1240), (600, 1240)], closed=True, t=.6)
    form(pl, back, Gm.TEAL, light=L0, shade=Gm.TEAL_SH, core=.35, grad=.5, rim="#ffd8a0", rim_dir=(-.3, -1, 0), rim_px=7, ink=13, R=70)
    pl.stroke([(700, 760), (760, 900), (740, 1060)], 8, 2, Gm.TEAL_SH, alpha=.6)
    # the head: three-quarter, cheek squashed into the pillow (rolled 62 deg), one eye and brow showing, sad and spent
    hp = Plane(); hp.ink_k = 1.1
    hx, hy, hr = 430, 830, 225
    Gm.hero_head(hp, hx, hy, hr, -38, 8, Gm.HSPEC(eyes="half", lid=.55, look=(0, .3), mouth="frown", brows="sad"), Gm.unroll_light(L0, 62), rd, ink=14, pencil=True)
    hp.rgb[:, :, :] *= 1; hp = Gm.roll_plane(hp, 62, hx, hy)
    sq = (np.arange(H, dtype=np.float32)[:, None] > 940).astype(np.float32) * np.ones((1, W), np.float32)
    lip = spline([(-60, 960), (250, 930), (560, 960), (700, 1010), (700, 1240), (-60, 1240)], closed=True, t=.6)
    lp = Plane(); form(lp, lip, "#f2ece2", light=L0, shade="#8a7a90", core=.3, rim="#ffe0b0", rim_dir=(0, -1, 0), rim_px=5, ink=12, R=60)
    lp.multiply(ellipse(430, 960, 260, 50), (.7, .62, .7), alpha=.7, blur=18)
    # the phone on the pillow beside his face, screen up and lit, buzzing
    ph = Plane()
    phone(ph, 860, 905, 150, 250, ang=-62, side="screen", L=L0, buzz=buzz)
    ph.add(ellipse(860, 905, 220, 180), "#9cc4ff", alpha=.3, blur=30)
    if buzz:
        for j in range(3):
            ph.stroke([(990 + j * 22, 800 - j * 10), (1010 + j * 22, 830 - j * 10), (990 + j * 22, 860 - j * 10)], 7, 5, "#fff0d0", alpha=.9 - j * .2)
            ph.stroke([(730 - j * 22, 960 + j * 10), (710 - j * 22, 990 + j * 10), (730 - j * 22, 1020 + j * 10)], 7, 5, "#fff0d0", alpha=.9 - j * .2)
    dv = Plane()
    duvet(dv, [(-80, 1180), (400, 1140), (800, 1170), (1180, 1120), (1180, 2000), (-80, 2000)], folds=[[(300, 1300), (420, 1650)], [(800, 1260), (700, 1700)]], L=L0)
    pl_all = Plane()
    for q in (pl, hp, lp, ph, dv):
        pl_all.rgb = q.rgb + pl_all.rgb * (1 - q.a[..., None]); pl_all.a = q.a + pl_all.a * (1 - q.a)
    night_tint(pl_all, warm_src=(200, 300), warm_k=.85, cool_src=(860, 905), cool_k=.6, cool_r=260)
    floor_bounce(pl_all, 1350, props=False, k=.35)
    Lp = dict(sun=(200, 300), glow=[(200, 300, 600, (1, .72, .42), .4), (860, 905, 260, (.62, .78, 1.0), .45)], bloom=(.78, .38, (1, .84, .62)),
              vig=.22, vig_col=(.08, .05, .12))
    return [(room, {}), (pl_all, {})], Lp, pl_all.a.copy(), dict(hero=pl_all)

def shot27(c, f, st):
    S = bake_full("s27", _s27_build, {"still": dict(buzz=0.0), "buzz": dict(buzz=1.0)}, median=34.0, deps=(_cam27, floor_bounce, duvet, phone), v=2)
    f_b = beat_frame(st, 0, 2789)
    bz = chan(st, "phone", "buzz", None)
    on = (float(bz) > .5) if bz is not None else (f_b <= f < f_b + 12)
    with cam(c, st):
        B.put(c, S["buzz" if on else "still"])
        motes(c, f, (0, 100, 900, 900), n=12, seed=27, src=(200, 300))


# ---------------------------------------------------------------------- the window from outside (21) and the cut through it (22)
def brick_wall(p, box, hole=None, L=(.3, -.5, .7), base="#6a4440", seed=5, lit=None, cool=(.55, .58, .85)):
    """a lit brick wall filling box (screen x0,y0,x1,y1) with an optional rectangular hole; lit: [(x, y, r, col, k)] warm spill"""
    x0, y0, x1, y1 = box
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    m = ((xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)).astype(np.float32)
    if hole is not None:
        hx0, hy0, hx1, hy1 = hole; m *= 1 - ((xx >= hx0) & (xx < hx1) & (yy >= hy0) & (yy < hy1)).astype(np.float32)
    bh, bw = 46.0, 128.0
    row = np.floor(yy / bh); off = (row % 2) * bw * .5; col = np.floor((xx + off) / bw)
    u = (xx + off) / bw - col; v = yy / bh - row
    mort = np.maximum(D.smoothstep(.05, .015, np.minimum(u, 1 - u)), D.smoothstep(.12, .04, np.minimum(v, 1 - v)))
    hsh = (np.sin(row * 12.9898 + col * 78.233 + seed) * 43758.5453) % 1.0
    alb = np.array(D.C(base), np.float32) * (.78 + .38 * hsh[..., None])
    alb = alb * (1 - .55 * mort[..., None]) + np.array(D.C("#2a2228"), np.float32) * (.55 * mort[..., None])
    # each brick slightly domed: lit top edge, dark under-edge
    alb *= (1 + .18 * D.smoothstep(.35, .1, v) - .2 * D.smoothstep(.65, .9, v))[..., None]
    alb *= (.85 + .25 * B._noise((H, W), (12, 20), seed, 3))[..., None]
    light = np.ones((H, W, 3), np.float32) * np.array(cool, np.float32)
    for (lx, ly, lr, col_, k) in (lit or ()):
        fall = np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * lr ** 2))
        light += fall[..., None] * np.array(col_, np.float32) * k
    p.rgb[:] = p.rgb * (1 - m[..., None]) + alb * light * m[..., None]; p.a[:] = np.maximum(p.a, m)
    return m

def puzzle_page(p, cx, cy, w, h, ang=-6, L=(.3, -.5, .7)):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda u, v: (cx + u * ca - v * sa, cy + u * sa + v * ca)
    pg = poly([R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)])
    form(p, pg, "#f6f0e2", light=L, shade="#b8a890", core=.15, rim="#fff4d8", rim_dir=(0, -1, 0), rim_px=3, ink=6, R=6)
    pm = rast(pg).full(); n = 6; g = w * .7
    for k in range(n + 1):
        t = -g / 2 + g * k / n
        p.stroke([R(-g / 2, t - h * .08), R(g / 2, t - h * .08)], 3, 3, "#3a3a4a", clip=pm, taper=(0, 0))
        p.stroke([R(t, -g / 2 - h * .08), R(t, g / 2 - h * .08)], 3, 3, "#3a3a4a", clip=pm, taper=(0, 0))
    r_ = np.random.default_rng(4)
    for i in range(n):
        for j in range(n):
            if r_.random() < .2:
                p.flat(poly([R(-g / 2 + g * i / n, -g / 2 - h * .08 + g * j / n), R(-g / 2 + g * (i + 1) / n, -g / 2 - h * .08 + g * j / n),
                             R(-g / 2 + g * (i + 1) / n, -g / 2 - h * .08 + g * (j + 1) / n), R(-g / 2 + g * i / n, -g / 2 - h * .08 + g * (j + 1) / n)]), "#2a2a36", clip=pm)
            else:
                q = R(-g / 2 + g * (i + .5) / n, -g / 2 - h * .08 + g * (j + .5) / n)
                if (i + j) % 2: p.stroke([(q[0] - 4, q[1] - 5), (q[0] + 1, q[1] - 8), (q[0] + 1, q[1] + 8)], 3, 2.5, "#2a4a9a", clip=pm, taper=(0, 0))
                else: p.stroke([(q[0] - 5, q[1] - 7), (q[0] + 5, q[1] - 7), (q[0] - 1, q[1] + 8)], 3, 2.5, "#2a4a9a", clip=pm, taper=(0, 0))
    # the big red tick
    q0 = R(g * .1, h * .36); p.stroke([(q0[0] - 40, q0[1] - 10), (q0[0] - 10, q0[1] + 20), (q0[0] + 50, q0[1] - 40)], 13, 9, "#d8342a", clip=pm)
    return pg

def _cam21_in():
    return Cam((2.35, 1.15, 4.36), (1.2, 1.1, 2.6), f=700.0, cx=620, cy=760)

S21_HOLE = (330, 330, 1000, 1180)
S21_OWL_X = 420          # inside the frame even with the landing wings open

def _s21_build(owl_state="perched", f_tag=0, hero_blink=False):
    Gm = G(); camr = _cam21_in()
    room, r = room_plane(camr, "night_bulbs", n_lit=3, bulb_k=1.5); room.rgb *= 2.0
    L_in = (-.3, -.5, .7); rd = (.3, -1, 0)
    hero = Plane(); hero.ink_k = 1.1
    hx, hy, hr = 640, 700, 190
    Gm.hero(hero, hx, hy, hr, -22, -12, Gm.HSPEC(eyes="closed" if hero_blink else "open", look=(-.55, .45), mouth="o", brows="raised"), L_in, rd, ink=12, bottom=4.5,
            arms=[dict(sh="near", hand=(hx - 170, hy + 330), bend=.2, hold=notebook_hold(8, 150, 180))])
    night_tint(hero, warm_src=(900, 300), warm_k=.8)
    hole = S21_HOLE
    # outside: the brick wall around the window hole, the moon past the building's corner upper left
    sky = Plane(); yy = np.arange(H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
    sky.rgb[:] = D.ramp(np.clip(np.hypot(np.arange(W)[None, :] - 150, yy - 760) / 1200, 0, 1), [(0, "#dfe6ff"), (.08, "#8a98d0"), (.3, "#3a3e78"), (1, "#141230")]); sky.a[:] = 1
    sky.flat(ellipse(150, 760, 92, 92), "#f6f2e4")
    wall = Plane()
    corner = spline([(250, -10), (1100, -10), (1100, 1930), (250, 1930)], closed=True)
    wm = brick_wall(wall, (250, 0, W, H), hole=hole, lit=[(665, 760, 380, (1.0, .7, .4), 1.1), (150, 760, 500, (.8, .85, 1.0), .35),
                                                          (665, 1450, 520, (1.0, .7, .42), .8), (900, 1800, 420, (1.0, .66, .38), .55)], cool=(.5, .5, .72))
    wall.stroke([(252, 0), (252, H)], 14, 14, "#d8e0ff", alpha=.5, blur=3)            # the moonlit corner edge
    # the window: frame inside the hole, glass reflection streaks, the stone sill the owl stands on
    gl = Plane()
    hx0, hy0, hx1, hy1 = hole
    for (a_, b_) in (((hx0, hy0), (hx1, hy0 + 48)), ((hx0, hy1 - 48), (hx1, hy1)), ((hx0, hy0), (hx0 + 48, hy1)), ((hx1 - 48, hy0), (hx1, hy1)), ((hx0, hy0 + 250), (hx1, hy0 + 280))):
        q = poly([a_, (b_[0], a_[1]), b_, (a_[0], b_[1])])
        form(gl, q, "#efe6d8", light=(.3, -.5, .7), shade="#6a6080", core=.15, rim="#ffd8a0", rim_dir=(0, 1, 0), rim_px=4, ink=7, R=6)
    gm = np.zeros((H, W), np.float32); gm[hy0 + 34:hy1 - 34, hx0 + 34:hx1 - 34] = 1
    for (sx, w_) in ((-120, 60), (80, 26), (220, 40)):
        gl.stroke([(hx0 + 200 + sx, hy1), (hx0 + 420 + sx, hy0)], w_, w_, "#c8d4ff", alpha=.16, clip=gm, blur=5)
    sill = poly([(hx0 - 60, hy1), (hx1 + 60, hy1), (hx1 + 90, hy1 + 70), (hx0 - 90, hy1 + 70)])
    form(gl, sill, "#8a7e86", light=(.3, -.7, .5), shade="#3a3040", core=.2, rim="#ffd8a0", rim_dir=(0, -1, 0), rim_px=6, ink=9, R=12)
    front = poly([(hx0 - 90, hy1 + 70), (hx1 + 90, hy1 + 70), (hx1 + 90, hy1 + 130), (hx0 - 90, hy1 + 130)])
    form(gl, front, "#5a4e5a", light=(.3, -.5, .7), shade="#2a2030", core=.2, ink=9, R=8)
    # the owl on the sill, near the left end, its back three-quarter to us, head turned to look in
    ow = Plane(); ow.ink_k = 1.1
    # its head turned back over its shoulder (owls do), the round facial disc and both eyes toward us: it reads as an owl
    wg = "folded" if owl_state == "perched" else (float(owl_state[1:]) / 100.0 if owl_state != "none" else None)
    if wg is not None: B.owl(ow, S21_OWL_X, hy1 + 8, 430, view="rear34", face=1, head=dict(yaw=34, pitch=-4, look=(.35, 0)), wings=wg, L=(.5, -.4, .5), rim="#dfe8ff", rim_dir=(-1, -.6, 0))
    if wg is not None: ow.multiply(ellipse(S21_OWL_X + 10, hy1 + 14, 150, 18), (.35, .3, .4), alpha=.8, blur=8)
    night_tint(ow, amb=(.85, .85, 1.05), warm_src=(665, 700), warm_k=.6, warm_r=400)
    for q in (gl,): night_tint(q, amb=(.62, .6, .8), warm_src=(665, 760), warm_k=.55, warm_r=420)
    occl = np.clip(ow.a + gl.a + wall.a, 0, 1)
    Lp = dict(sun=(150, 760), glow=[(150, 760, 160, (.85, .9, 1.0), .7, 1.4), (150, 760, 600, (.45, .5, .85), .3), (665, 700, 420, (1, .72, .42), .3)],
              bloom=(.8, .35, (.95, .9, 1.0)), vig=.2, vig_col=(.06, .05, .12))
    return [(sky, {}), (room, {}), (hero, {}), (wall, {}), (gl, {}), (ow, {})], Lp, occl, dict(owl=ow)

S21_WINGS = ["w85", "w62", "w42", "w26", "w12", "perched"]       # the landing folds over 6 drawings (the beats' blend ramp, 12 f eased)
S21_MED = 48.0
def _s21_states():
    def make():
        jobs = [(dict(owl_state="none"), {"plate": "full"}), (dict(owl_state="none", hero_blink=True), {"plate_hb": "full"})]
        for k in S21_WINGS: jobs.append((dict(owl_state=k), {k: ("owl", None)}))
        return B.bake(_s21_build, jobs, median=S21_MED, warm=.5)
    return B.kept("s21", make, deps=(_s21_build, _cam21_in, brick_wall, B.owl, B.owl_wing_open, room_plane, night_tint, _s21_states), v=4)

def shot21(c, f, st):
    S = _s21_states()
    f_p = beat_frame(st, 1, 2186)
    a = act(st, "owl")
    if a and a.get("drawing_b") == "perched_rear34" and a.get("blend") is not None:
        u = min(1.0, max(0.0, float(a["blend"])))                 # the beats' fold ramp (2178 -> 2190)
    elif a and a.get("drawing") == "perched_rear34":
        u = 1.0
    else:
        t = (f - (f_p - 6)) / 12.0; u = 0.0 if t <= 0 else (1.0 if t >= 1 else ease(t))
    i = int(round(u * (len(S21_WINGS) - 1)))
    dy = float(chan(st, "owl", "dy", 0.0) or 0.0)
    fe = float(chan(st, "owl", "feathers", 0.0) or 0.0)          # the ruffle after the fold: a small swell of the body
    hb = bool(act(st, "hero").get("blink"))
    with cam(c, st):
        B.put(c, S["plate_hb" if hb else "plate"])
        ox, oy = S21_OWL_X, S21_HOLE[3] + 8
        B.put_scaled(c, S[S21_WINGS[i]], 1.0 + .012 * fe, ox, oy, dy=dy)
        motes(c, f, (300, 300, 1000, 1200), n=12, seed=21, src=(665, 700))
    source_tag(c, st, "tag", "Kanazawa & Perina, 2009", f, at_frame=beat_frame(st, 0, 2162))

# --- 22: the cut through the window: owl outside (left), him inside (right), the window post between
def _cam22():
    return Cam((2.9, 1.25, 3.0), (0.0, 1.45, 3.4), f=760.0, cx=760, cy=760)

S22_POST = (470, 540)
S22_NOD = [0, 4, 8, 12, 16, 20]
S22_TILT = [0, 45, 90, 135, 170]

def _s22_build(hero_p=0, owl_p=0, tilt=0, page=0, part="all", blink=False):
    Gm = G(); camr = _cam22()
    room, r = room_plane(camr, "night_bulbs", n_lit=3, bulb_k=1.5); room.rgb *= 2.0
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # outside (left of the post): sky with the moon, far rooftops, chimney pots; the wall face below the sill
    out = Plane()
    out.rgb[:] = D.ramp(np.clip(np.hypot(xx - 170, yy - 380) / 1100, 0, 1), [(0, "#e8ecff"), (.07, "#9aa6d8"), (.28, "#3e4280"), (1, "#16142e")]); out.a[:] = (xx < S22_POST[0]).astype(np.float32)
    out.flat(ellipse(170, 380, 84, 84), "#f6f2e4")
    roofs = [(-20, 1060), (60, 1000), (140, 1010), (140, 940), (230, 940), (230, 990), (330, 1000), (330, 900), (360, 900), (360, 1000), (470, 980), (470, 1400), (-20, 1400)]
    out.flat(poly(roofs), "#1c1a30")
    for (x, y) in ((90, 1030), (290, 960)):
        out.flat(poly([(x - 16, y), (x + 16, y), (x + 16, y + 30), (x - 16, y + 30)]), "#ffcf80")
    sill_y = 1000
    wall = Plane(); brick_wall(wall, (0, sill_y + 70, S22_POST[0], H), lit=[(300, 1100, 300, (1, .7, .4), .7), (170, 380, 700, (.8, .85, 1.0), .4),
                                                                         (240, 1650, 420, (1, .68, .4), .6)], cool=(.7, .7, .92))
    gl = Plane()
    post = spline([(S22_POST[0], 0), (S22_POST[1], 0), (S22_POST[1], H), (S22_POST[0], H)], closed=True)
    form(gl, post, "#efe6d8", light=(.5, -.4, .6), shade="#5a5070", core=.2, rim="#ffd8a0", rim_dir=(1, 0, 0), rim_px=5, ink=9, R=10)
    sill = spline([(-20, sill_y), (S22_POST[0], sill_y), (S22_POST[0], sill_y + 70), (-20, sill_y + 70)], closed=True)
    form(gl, sill, "#8a7e86", light=(.3, -.7, .5), shade="#3a3040", core=.2, rim="#e0e8ff", rim_dir=(0, -1, 0), rim_px=6, ink=9, R=10)
    dk = Plane(); dk.ink_k = 1.0
    form(dk, poly([(S22_POST[1], 1090), (W + 20, 1090), (W + 20, 1150), (S22_POST[1], 1150)]), "#b88a5a", light=(-.3, -.7, .5), shade="#5a3a22",
         core=.1, rim="#ffd8a0", rim_dir=(0, -1, 0), rim_px=6, ink=9, R=6)
    form(dk, poly([(S22_POST[1], 1150), (W + 20, 1150), (W + 20, H + 10), (S22_POST[1], H + 10)]), "#8a5e3e", light=(-.3, -.5, .7), shade="#3a2212",
         core=.3, grad=.6, ink=9, R=6)
    for k in range(3):
        y = 1230 + k * 230; form(dk, poly([(S22_POST[1] + 60, y), (W - 60, y), (W - 60, y + 190), (S22_POST[1] + 60, y + 190)]), "#946848",
                                 light=(-.3, -.5, .7), shade="#4a2a1a", core=.2, ink=6, R=6)
        dk.flat(ellipse((S22_POST[1] + W) / 2, y + 95, 40, 12), "#d8b070"); dk.ink(ellipse((S22_POST[1] + W) / 2, y + 95, 40, 12), 4, INK)
    gm = (xx < S22_POST[0]).astype(np.float32) * (yy < sill_y)
    for (sx, w_) in ((60, 50), (250, 24)):
        gl.stroke([(sx, sill_y), (sx + 200, 0)], w_, w_, "#c8d4ff", alpha=.12, clip=gm, blur=5)
    hero = Plane(); hero.ink_k = 1.1; ow = Plane(); ow.ink_k = 1.1
    L_in = (-.4, -.5, .6); rd = (-1, -.3, 0)
    hx, hy, hr = 770, 660, 190
    if part in ("all", "hero"):
        arms = [dict(sh="near", hand=(hx - 120, hy + 400), bend=.2)]
        if page:
            arms = [dict(sh="near", hand=(hx - 160, hy + 360), bend=-.3, before_head=False)]
        Gm.hero(hero, hx, hy, hr, -90, S22_NOD[hero_p], Gm.HSPEC(eyes="closed" if blink else "open", look=(-.2, 0), mouth="flat" if not page else "smile", brows="calm"),
                L_in, rd, ink=12, bottom=7.0, arms=arms)
        if page: puzzle_page(hero, 610, 960, 250, 310, ang=-8)
        night_tint(hero, warm_src=(1000, 250), warm_k=.8)
    if part in ("all", "owl"):
        B.owl(ow, 260, sill_y + 6, 400, view="profile", face=1, head=dict(yaw=90 if not tilt else 50, pitch=0, nod=S22_NOD[owl_p] / 20.0, tilt=tilt),
              wings="folded", L=(.6, -.4, .5), rim="#e8eeff", rim_dir=(-1, -.5, 0))
        ow.multiply(ellipse(270, sill_y + 12, 140, 16), (.35, .3, .4), alpha=.8, blur=8)
        night_tint(ow, amb=(.85, .85, 1.05), warm_src=(520, 700), warm_k=.5, warm_r=300)
    night_tint(gl, amb=(.6, .58, .78), warm_src=(800, 500), warm_k=.5, warm_r=600)
    occl = np.clip(ow.a + gl.a + wall.a + hero.a, 0, 1)
    Lp = dict(sun=(170, 380), glow=[(170, 380, 150, (.85, .9, 1.0), .7, 1.4), (170, 380, 520, (.45, .5, .85), .3)] + [(1000, 250, 520, (1, .72, .42), .35)],
              bloom=(.8, .35, (.95, .9, 1.0)), vig=.2, vig_col=(.06, .05, .12))
    night_tint(dk, amb=(.75, .7, .82), warm_src=(900, 900), warm_k=.9, warm_r=800)
    occl = np.clip(occl + dk.a, 0, 1)
    if part == "hero":       # the desk is in front of him: cut it out of his sprite
        hero.a *= 1 - dk.a; hero.rgb *= (1 - dk.a)[..., None]
    return [(room, {}), (out, {}), (wall, {}), (gl, {}), (hero, {}), (dk, {}), (ow, {})], Lp, occl, dict(owl=ow, hero=hero)

def _s22_states():
    def make():
        jobs = [(dict(part="none"), {"plate": "full"})]
        for k in range(len(S22_NOD)): jobs.append((dict(hero_p=k, part="hero"), {"h%d" % k: ("hero", None)}))
        jobs.append((dict(page=1, part="hero"), {"hpage": ("hero", None)}))
        jobs.append((dict(hero_p=0, part="hero", blink=True), {"h0b": ("hero", None)}))
        for k in range(len(S22_NOD)): jobs.append((dict(owl_p=k, part="owl"), {"o%d" % k: ("owl", None)}))
        for k, t in enumerate(S22_TILT[1:]): jobs.append((dict(tilt=t, part="owl"), {"t%d" % (k + 1): ("owl", None)}))
        return B.bake(_s22_build, jobs, median=S22_MED, warm=.5)
    return B.kept("s22", make, deps=(_s22_build, _cam22, room_plane, brick_wall, puzzle_page, night_tint, _s22_states, B.owl), v=4)
S22_MED = 44.0

def _nod_k(f, f_n, n=14):
    """0 -> peak -> 0 over 2n frames, eased, as an index into S22_NOD"""
    t = f - f_n
    if t <= 0 or t >= 2 * n: return 0
    u = ease(t / n) if t < n else ease((2 * n - t) / n)
    return int(round(u * (len(S22_NOD) - 1)))

def shot22(c, f, st):
    S = _s22_states()
    f_n = beat_frame(st, 0, 2261); f_pg = beat_frame(st, 1, 2298); f_t = beat_frame(st, 2, 2328)
    with cam(c, st):
        B.put(c, S["plate"])
        nmax = len(S22_NOD) - 1
        on_ = nod_amount(st, "owl", ("owl_nod",)); hn_ = nod_amount(st, "hero", ("nod",))
        ok_ = _nod_k(f, f_n + 2) if on_ is None else int(round(on_ * nmax))
        hk_ = _nod_k(f, f_n) if hn_ is None else int(round(hn_ * nmax))
        cd = cur_drawing(st, "hero", None)
        page = (cd == "page_up" or (act(st, "hero").get("drawing_b") == "page_up" and float(act(st, "hero").get("blend") or 0) >= .5)) if cd else f >= f_pg
        ody = float(chan(st, "owl", "dy", 0.0) or 0.0)
        hb_ = act(st, "owl").get("head.blend"); hd_ = act(st, "owl").get("head.drawing_b")
        if hd_ == "head_170" and hb_ is not None:          # the beats' head turn ramp (2330 -> 2340)
            u = min(1.0, max(0.0, float(hb_))); i = int(round(u * 4))
            B.put(c, S["t%d" % i] if i > 0 else S["o0"], dy=ody)
        elif f >= f_t and hd_ is None:
            i = min(4, (f - f_t) // 2 + 1); B.put(c, S["t%d" % i], dy=ody)
        else:
            B.put(c, S["o%d" % ok_], dy=ody)
        blink = bool(act(st, "hero").get("blink")) and not page and hk_ == 0
        B.put(c, S["hpage"] if page else (S["h0b"] if blink else S["h%d" % hk_]))
        motes(c, f, (560, 120, 1080, 1000), n=12, seed=22, src=(1000, 250))
    source_tag(c, st, "tag", "Kanazawa & Perina, 2009", f, carried=True)

# ---------------------------------------------------------------------- SHOT 23: bulb 4 flickers; the cat stuck in the doorway
def _cam23():
    """close and low on the doorway (the door now fills the frame height) so the frozen cat reads big and the jamb cuts it"""
    e, t = (2.9, 1.0, 2.3), (4.2, 0.45, 1.05)
    c0 = Cam(e, t, f=820.0, cx=540, cy=960)
    x, y = c0.pt(v3(4.15, 0.0, 1.0))
    return Cam(e, t, f=820.0, cx=540 + 520 - float(x), cy=960 + 1150 - float(y))

def doorway_cat(camr, ppu, L=(.3, -.6, .6), warm_src=None, look=(-.6, .1), shadow=True, blink=False):
    """the cat frozen half through the doorway: A's model (frozen = standing, the near front paw lifted), its face three-quarter
    to us, its rear half behind the wall past the near jamb (z = 1.42), cut by the door casing painted over it.
    Returns (cat plane, casing plane, sat mask)."""
    P_ = lambda y, z: camr.pt(v3(4.15, y, z))
    jb, jt = P_(0.0, 1.42), P_(2.02, 1.42)
    fx, fy = P_(0.0, 1.30)                                  # where its front paws stand: on the threshold, just inside the opening
    cat = Plane(); cat.ink_k = 1.05
    if shadow:
        cat.multiply(ellipse(float(fx) - .4 * ppu, float(fy) + 4, 1.9 * ppu, .32 * ppu), (.32, .26, .3), alpha=.85, blur=10)
    cat_draw(cat, "frozen", 48, 10, float(fx) - .2 * ppu, float(fy) - 2.0 * ppu, ppu, L=L, rd=(-.3, -1, 0), night=False,
             eyes="closed" if blink else "wide", pupils="huge", head_yaw=22, head_pitch=4, ears="forward", look=look)
    # behind the wall: everything on the far side of the jamb line goes (colour AND alpha: premultiplied)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    x0, y0, x1, y1 = float(jb[0]), float(jb[1]), float(jt[0]), float(jt[1])
    side = (xx - x0) * (y1 - y0) - (yy - y0) * (x1 - x0)
    s_ref = (W - x0) * (y1 - y0) - (y0 - y0) * (x1 - x0)
    keep = D.smoothstep(1.5, -1.5, side * np.sign(s_ref) / max(1.0, math.hypot(x1 - x0, y1 - y0)))
    cat.a *= keep; cat.rgb *= keep[..., None]
    # the door casing over the cut: a painted wood strip along the near jamb, lit on its edge by the hall
    cs = Plane(); cs.ink_k = 1.0
    nx_, ny_ = (y1 - y0), -(x1 - x0); ln = math.hypot(nx_, ny_); nx_, ny_ = nx_ / ln * np.sign(s_ref), ny_ / ln * np.sign(s_ref)
    wpx = .16 * ppu
    strip = poly([(x0 - nx_ * 6, y0 + 40), (x1 - nx_ * 6, y1 - 40), (x1 + nx_ * wpx, y1 - 40), (x0 + nx_ * wpx, y0 + 40)])
    form(cs, strip, "#d8c8b0", light=(-.6, -.3, .7), shade="#6a5a5a", core=.2, rim="#ffd8a0", rim_dir=(-1, 0, 0), rim_px=5, ink=8, R=6)
    cm = cat_lit(cat, warm_src=warm_src or (float(fx) - 200, float(fy) - 500), warm_k=.7, amb=(.85, .78, .76))
    return cat, cs, cm

def big_bulb(p, cx, cy, s, lit=True, L=(.3, -.5, .7)):
    """one fairy-light bulb seen close: a teardrop of glass with a filament, a green plastic socket clipped to the wire"""
    sock = spline([(cx - .2 * s, cy - .62 * s), (cx + .2 * s, cy - .62 * s), (cx + .17 * s, cy - .3 * s), (cx - .17 * s, cy - .3 * s)], closed=True)
    glass = spline([(cx, cy - .32 * s), (cx + .24 * s, cy - .22 * s), (cx + .3 * s, cy + .12 * s), (cx + .12 * s, cy + .5 * s), (cx, cy + .58 * s),
                    (cx - .12 * s, cy + .5 * s), (cx - .3 * s, cy + .12 * s), (cx - .24 * s, cy - .22 * s)], closed=True, t=.55)
    if lit:
        p.grad(glass, [(0, "#fffbe8"), (.5, "#ffd070"), (1, "#f08a30")], (cx, cy - .3 * s), (cx, cy + .58 * s))
        p.flat(ellipse(cx, cy + .08 * s, .12 * s, .2 * s), "#ffffff", blur=8)
    else:
        form(p, glass, "#5a5260", light=L, shade="#24202c", core=.2, spec=.6, ink=0, R=s * .2)
        p.stroke([(cx - .1 * s, cy - .05 * s), (cx - .03 * s, cy + .15 * s), (cx + .04 * s, cy - .05 * s), (cx + .1 * s, cy + .15 * s)], 5, 4, "#8a7a6a")
    p.stroke([(cx - .14 * s, cy - .14 * s), (cx - .2 * s, cy + .12 * s)], .06 * s, .02 * s, "#ffffff", alpha=.6, blur=2)
    p.ink(glass, 7, INK)
    form(p, sock, "#2f5a3a", light=L, shade="#12241a", core=.3, rim="#a8e0b0", rim_dir=(-1, -1, 0), rim_px=4, ink=7, R=8)

def _s23_build(on=True, blink=False):
    Gm = G(); camr = _cam23()
    room, r = room_plane(camr, "night_bulbs", n_lit=4 if on else 3, bulb_k=1.4); room.rgb *= 2.2
    fg = Plane(); fg.ink_k = 1.1
    # the wire across the top: bulbs 1-3 soft and out of focus at the left, bulb 4 huge at the right
    wire = [(-40, 250), (200, 300), (450, 300), (700, 250), (900, 190), (1120, 150)]
    fg.stroke(wire, 9, 9, "#1e1a1e", taper=(0, 0))
    soft = Plane()
    for (x, y) in ((60, 330), (300, 360), (520, 345)):
        big_bulb(soft, x, y + 40, 150, lit=True)
    soft.rgb[:] = cv2.GaussianBlur(soft.rgb, (0, 0), 7); soft.a[:] = cv2.GaussianBlur(soft.a, (0, 0), 7)
    big_bulb(fg, 800, 330, 300, lit=on)
    # the door stands open onto the lit hallway: a warm doorway rectangle, its light wedge across the floor
    hall = Plane()
    P_ = lambda y, z: camr.pt(v3(4.15, y, z))
    dw = poly([P_(0, .6), P_(0, 1.42), P_(2.02, 1.42), P_(2.02, .6)])
    hall.grad(dw, [(0, "#ffe0a8"), (1, "#c8804a")], P_(2.0, 1.0), P_(0, 1.0))
    hall.flat(poly([P_(0, .6), P_(0, 1.42), camr.pt(v3(2.6, 0, 1.9)), camr.pt(v3(2.6, 0, .3))]), "#ffcf90", alpha=.35, blur=14)
    hall.ink(dw, 8, INK)
    # the cat frozen half through the doorway, cut by the near jamb
    cat, cs, cm = doorway_cat(camr, 88, blink=blink)
    floor_bounce(room, 1300, col=(1.0, .72, .42), k=.6, seed=23)
    occl = np.clip(fg.a + cat.a + soft.a + cs.a, 0, 1)
    gl = [(780, 360, 300, (1, .78, .45), .8), (780, 360, 900, (1, .62, .32), .3)] if on else []
    gl += [(x, y + 40, 200, (1, .72, .4), .35) for (x, y) in ((60, 330), (300, 360), (520, 345))]
    Lp = dict(sun=(780, 360), glow=gl, haze=[(0, 800, "#6a4a70", .06)], bloom=(.78, .4, (1, .84, .62)), vig=.2, vig_col=(.08, .05, .12))
    Lp["glow"].append((float(P_(1.0, 1.0)[0]), float(P_(1.0, 1.0)[1]), 420, (1, .78, .5), .45)); Lp["sat_masks"] = [(cm, .25)]
    return [(room, {}), (hall, {}), (cat, {}), (cs, {}), (soft, {}), (fg, {})], Lp, occl, dict(cat=cat)

S23_MED = 58.0
def shot23(c, f, st):
    S = bake_full("s23", _s23_build, {"on": dict(on=True), "off": dict(on=False), "on_b": dict(on=True, blink=True)}, median=S23_MED,
                  deps=(_cam23, big_bulb, cat_lit, floor_bounce, doorway_cat), v=5)
    f_l = beat_frame(st, 0, 2404)
    t = f - f_l
    cd = cur_drawing(st, "bulbs", None)
    on = (cd == "lit_4_flicker") if cd else (t >= 0 and not (6 <= t < 12))
    blink = on and 8 <= st["lf"] < 12                       # one frozen blink before the flicker starts
    with cam(c, st):
        B.put(c, S["on_b" if blink else ("on" if on else "off")])
        motes(c, f, (300, 400, 1080, 1250), n=12, seed=23, src=(780, 360))

# ---------------------------------------------------------------------- SHOT 42: the cat on the clothes throne, the owl outside
def _cam42():
    """low at the chair seat, less ceiling; cx/cy solved so the clothes summit lands at (480, 940)"""
    c0 = Cam((2.35, 0.75, 2.2), (2.9, 1.0, 4.4), f=820.0, cx=540, cy=960)
    sx, sy = c0.pt(v3(3.53, .5 + 1.2, 4.03))
    return Cam((2.35, 0.75, 2.2), (2.9, 1.0, 4.4), f=820.0, cx=540 + 470 - float(sx), cy=960 + 1060 - float(sy))

def _s42_build(state="chat_a"):
    Gm = G(); camr = _cam42()
    room, r = room_plane(camr, "night_moon", n_lit=5, chair=True, bulb_k=1.4); room.rgb *= 1.7
    L = (.45, -.5, .6); rd = (-.6, -.8, 0)          # warm bulb fill from the left front, the moon rims from behind
    mt = Plane(); mt.ink_k = 1.1
    summit = Gm.clothes_mountain(mt, camr, height=1.2, L=L, rd=rd)
    sx, sy = camr.pt(v3(*summit)); sx, sy = float(sx), float(sy)
    bx_, by_ = camr.pt(v3(3.53, .5, 4.03))
    garments(mt, float(bx_), (sy + float(by_)) / 2 + 60, 420, float(by_) - sy, seed=42)
    garments(mt, float(bx_) - 40, sy + 120, 300, 160, seed=43)
    # the owl outside the window on the sill, small, front three-quarter, lit by the moon from behind
    x0, x1, y0, y1 = Gm.WIN
    ox, oy = camr.pt(v3(x0 + .35 * (x1 - x0), y0 + .02, Gm.RZ + .3))
    ow = Plane(); ow.ink_k = 1.0
    q0, q1 = camr.pt(v3(x0, y0, Gm.RZ)), camr.pt(v3(x1, y1, Gm.RZ))
    gx0, gx1 = sorted((float(q0[0]), float(q1[0]))); gy0, gy1 = sorted((float(q0[1]), float(q1[1])))
    sc = (gy1 - gy0) * .62
    B.owl(ow, (gx0 + gx1) / 2 - (gx1 - gx0) * .12, gy1 - 6, sc, view="front34", face=-1, head=dict(yaw=-24, pitch=4), wings="folded", L=(.3, -.5, .6),
          rim="#eef2ff", rim_dir=(0, -1, 0), ink=7)
    gm = np.zeros((H, W), np.float32); gm[int(gy0) + 8:int(gy1) - 4, int(gx0) + 8:int(gx1) - 8] = 1
    ow.a *= gm; ow.rgb *= gm[..., None]
    night_tint(ow, amb=(.8, .84, 1.05))
    for (sx_, w_) in ((.15, 26), (.55, 12)):            # the glass between us and it
        ow.stroke([(gx0 + (gx1 - gx0) * sx_, gy1), (gx0 + (gx1 - gx0) * (sx_ + .3), gy0)], w_, w_, "#c8d4ff", alpha=.18, blur=4)
    # the cat: A's model, big, three-quarter; chattering it looks across at the owl (screen right), then turns to the lens
    cat = Plane(); cat.ink_k = 1.05
    cat.multiply(ellipse(sx + 10, sy + 12, 230, 40), (.35, .28, .32), alpha=.8, blur=12)
    CL = (-.2, -.45, .75)
    if state.startswith("chat"):
        cat_draw(cat, "chatter", -26, 4, sx, sy - 2.0 * 128, 128, anchor=(0, 2.0, 0), L=CL, rd=(-.5, -.8, 0), night=False, head_yaw=34, head_pitch=-6,
                 mouth="chatter" if state == "chat_b" else "open", eyes="wide", pupils="huge", ears="forward", look=(.7, -.1))
    elif state == "turn":
        cat_draw(cat, "sit", -18, 4, sx, sy - 2.0 * 128, 128, anchor=(0, 2.0, 0), L=CL, rd=(-.5, -.8, 0), night=False, head_yaw=10, head_pitch=-4,
                 eyes="open", pupils="round", ears="up", look=(.2, 0))
    else:
        eyes = {"lens_open": "open", "lens_half": "half", "lens_closed": "closed"}[state]
        cat_draw(cat, "sit", -16, 4, sx, sy - 2.0 * 128, 128, anchor=(0, 2.0, 0), L=CL, rd=(-.5, -.8, 0), night=False, head_yaw=-14, head_pitch=-2,
                 eyes=eyes, pupils="round", ears="up", look=(0, 0))
    cm = cat_lit(cat, warm_src=(-100, 600), warm_k=.5, amb=(.72, .62, .58))
    night_tint(mt, amb=(.7, .64, .72), warm_src=(-100, 600), warm_k=.9, warm_r=1000)
    floor_bounce(room, 1300, k=.6, seed=42)
    # break up the ceiling: the near end of the fairy-light string hangs across the top, soft
    soft = Plane()
    wire = [(-40, 150), (260, 230), (560, 250), (860, 210), (1120, 130)]
    soft.stroke(wire, 8, 8, "#1e1a1e", taper=(0, 0))
    for (x, y) in ((140, 215), (420, 262), (700, 252), (960, 190)):
        big_bulb(soft, x, y + 55, 120, lit=True)
    soft.rgb[:] = cv2.GaussianBlur(soft.rgb, (0, 0), 4); soft.a[:] = cv2.GaussianBlur(soft.a, (0, 0), 4)
    mx_, my_ = camr.pt(v3(x0 + .8 * (x1 - x0), y1 - .25, Gm.RZ + 6))
    occl = np.clip(mt.a + cat.a + soft.a, 0, 1)
    gl = [(x, y + 55, 160, (1, .74, .42), .45) for (x, y) in ((140, 215), (420, 262), (700, 252), (960, 190))]
    Lp = dict(sun=(mx_, my_), glow=[(mx_, my_, 150, (.85, .9, 1.0), .5, 1.4), (sx - 200, sy - 300, 700, (1, .72, .42), .3)] + gl,
              bloom=(.8, .35, (1, .88, .7)), vig=.2, vig_col=(.08, .05, .1), sat_masks=[(cm, .3)])
    return [(room, {}), (ow, {}), (mt, {}), (cat, {}), (soft, {})], Lp, occl, dict(cat=cat)

S42_MED = 46.0
def shot42(c, f, st):
    S = bake_full("s42", _s42_build, {k: dict(state=k) for k in ("chat_a", "chat_b", "turn", "lens_open", "lens_half", "lens_closed")}, median=S42_MED,
                  deps=(_cam42, cat_lit, garments, floor_bounce, big_bulb), v=4)
    f_b = beat_frame(st, 0, 4178)
    lids = chan(st, "cat", "lids", None)
    a = act(st, "cat"); bl = a.get("blend")
    if a.get("drawing_b") == "eyes_lens_blink" and bl is not None and float(bl) < 1.0:
        u = float(bl)                                     # the head turn to the lens: chatter -> in-between -> lens (the beats' ramp)
        k = ("chat_b" if ((f - st["f0"]) // 3) % 2 else "chat_a") if u < .3 else ("turn" if u < .7 else "lens_open")
    elif not swapped(st, "cat", f, f_b):
        k = "chat_b" if ((f - st["f0"]) // 3) % 2 else "chat_a"
    elif lids is not None:
        lv = float(lids); k = "lens_open" if lv < .3 else ("lens_half" if lv < .75 else "lens_closed")
    else:
        t = f - f_b - 10
        k = "lens_open" if t < 0 else ("lens_half" if t < 3 else "lens_closed" if t < 8 else "lens_half" if t < 11 else "lens_open")
    with cam(c, st):
        B.put(c, S[k])
        motes(c, f, (0, 200, 900, 1250), n=12, seed=42, src=(140, 270))

def sock(p, x, y, s, ang=0.0, col="#e85a4a", stripe="#f4e6d0", L=(.3, -.6, .7)):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    sh = spline([R(-.5, -.14), R(.2, -.14), R(.36, -.1), R(.5, .05), R(.46, .2), R(.22, .18), R(.1, .1), R(-.5, .1)], closed=True, t=.55)
    form(p, sh, col, light=L, shade=mix(col, "#2a1018", .55), core=.3, rim="#fff0d8", rim_dir=(0, -1, 0), rim_px=3, ink=6, R=s * .1)
    m = rast(sh).full()
    for u in (-.42, -.34, -.26):
        p.stroke([R(u, -.15), R(u, .12)], .05 * s, .05 * s, stripe, clip=m, taper=(0, 0))
    return sh

def paper_sheet(p, x, y, w, h, ang, seed=0, L=(.3, -.6, .7), doodle=True):
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    R = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    pg = poly([R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2)])
    p.multiply(poly([(q[0] + 7, q[1] + 11) for q in (R(-w / 2, -h / 2), R(w / 2, -h / 2), R(w / 2, h / 2), R(-w / 2, h / 2))]), (.35, .3, .3), alpha=.75, blur=7)
    form(p, pg, "#f6f0e2", light=L, shade="#b0a088", core=.15, rim="#ffffff", rim_dir=(0, -1, 0), rim_px=2, ink=5, R=4)
    if doodle:
        m = rast(pg).full(); r_ = np.random.default_rng(seed)
        for k in range(3):
            pts = [R(r_.uniform(-w * .35, w * .35), r_.uniform(-h * .35, h * .35)) for _ in range(4)]
            p.stroke(pts, 3.5, 2, "#2a3a6a", clip=m, alpha=.85)
        q = R(r_.uniform(-w * .2, w * .2), r_.uniform(-h * .2, h * .2))
        p.flat(ellipse(q[0], q[1], w * .09, w * .09), "#f4c52e", clip=m)
    return pg

def heaps(pl, camr, bases, L, rd):
    Gm = G(); out = []
    for i, (b, hgt) in enumerate(bases):
        out.append(Gm.clothes_mountain(pl, camr, base=b, height=hgt, L=L, rd=rd, seed=7 + i, sock_flag=False))
        bx, by = camr.pt(v3(b[0], 0, b[2])); tx, ty = camr.pt(v3(*out[-1]))
        hh = max(60.0, float(by - ty)); ww = hh * 1.6
        garments(pl, float(bx), float((by + ty) / 2), ww, hh * .8, seed=31 + i, L=(.3, -.6, .6))
    return out

def _cam14():
    return Cam((2.0, 0.85, 1.35), (2.4, 0.55, 4.4), f=760.0, cx=560, cy=760)

def _s14_build(k=0, sock_state="pile", blink=False):
    Gm = G(); camr = _cam14()
    room, r = room_plane(camr, "overcast", n_lit=2, bulb_k=.8); room.rgb *= .72
    L = (.35, -.55, .65); rd = (.2, -1, 0)              # soft front key (the room's own overcast fill); the window rims from behind
    back = Plane(); back.ink_k = 1.0
    tops = heaps(back, camr, [((1.0, 0, 3.6), .75), ((3.4, 0, 3.2), .9), ((2.9, 0, 4.0), .55)], L, rd)
    hero = Plane(); hero.ink_k = 1.1
    hx, hy, hr = 380, 700, 200
    px, py = 660, 930
    hand = (px - 10 + (14 if k % 2 else -8), py - 40 + (6 if k % 2 else -4))
    if sock_state == "flick":
        hand = (px + 120, py - 150)
    Gm.hero(hero, hx, hy, hr, 48, 22, Gm.HSPEC(eyes="closed" if blink else "open", look=(.6, .8), mouth="smile", brows="calm", lid=.3), L, rd, ink=12, bottom=6.5,
            arms=[dict(sh="far", hand=(px - 150, py + 60), bend=.15), dict(sh="near", hand=hand, bend=-.2)])
    pad = poly([(px - 190, py - 70), (px + 150, py - 120), (px + 190, py + 110), (px - 150, py + 150)])
    form(hero, pad, "#f4eee0", light=(.2, -.7, .6), shade="#b0a088", core=.15, rim="#ffffff", rim_dir=(0, -1, 0), rim_px=3, ink=8, R=8)
    pm = rast(pad).full()
    for j in range(4):
        hero.stroke([(px - 140 + j * 20, py - 40 + j * 40), (px - 40, py - 70 + j * 38), (px + 40 + (k % 2) * 10, py - 20 + j * 34), (px + 120, py - 80 + j * 40)], 4, 2, "#2a3a6a", clip=pm, alpha=.9)
    hero.flat(ellipse(px - 70, py + 60, 26, 26), "#f4c52e", clip=pm)
    hero.stroke([hand, (hand[0] + 40, hand[1] - 70)], 12, 9, "#f4c52e", taper=(0, 0)); hero.flat(ellipse(hand[0] + 40, hand[1] - 70, 6, 6), "#f4a0a0")
    # the heap he sits in, near the lens (y 1000-1290 and on down), socks cut by the bottom edge
    fr = Plane(); fr.ink_k = 1.1
    heaps(fr, camr, [((1.35, 0, 2.0), .5), ((2.65, 0, 1.95), .45), ((2.0, 0, 1.75), .32)], L, rd)
    sock(fr, 180, 1820, 230, -20); sock(fr, 900, 1700, 200, 160, col="#4a8ad8"); paper_sheet(fr, 560, 1640, 220, 280, 12, seed=2)
    paper_sheet(fr, 820, 1260, 160, 210, -18, seed=5); paper_sheet(fr, 150, 1300, 160, 210, 25, seed=6)
    sk = Plane()
    if sock_state == "pile":
        tx, ty = camr.pt(v3(*tops[1])); sock(sk, tx, ty - 20, 170, 20)
    elif sock_state == "pad": sock(sk, px + 30, py - 30, 170, -10)
    else:
        sock(sk, 1010, 420, 170, -60)
        for j in range(3): sk.stroke([(860 - j * 20, 640 - j * 30), (960, 470)], 6, 1, "#ffffff", alpha=.6, taper=(.9, .1))
    occl = np.clip(hero.a + fr.a + back.a, 0, 1)
    wx, wy = camr.pt(v3(2.35, 1.6, 4.4))
    Lp = dict(sun=(wx, wy), glow=[(wx, wy, 420, (1.0, .96, .9), .45)], haze=[(0, 900, "#dfe6e4", .06)],
              bloom=(.84, .3, (1, .96, .9)), vig=.16, vig_col=(.12, .1, .12))
    return [(room, {}), (back, {}), (hero, {}), (sk, {}), (fr, {})], Lp, occl, dict(hero=hero)

def shot14(c, f, st):
    S = bake_full("s14", _s14_build, {"a": dict(k=0), "b": dict(k=1), "pad_a": dict(k=0, sock_state="pad"), "pad_b": dict(k=1, sock_state="pad"),
                                      "flick": dict(k=0, sock_state="flick"), "blink": dict(k=0, blink=True)}, median=56.0, warm=.35, deps=(_cam14, sock, paper_sheet, heaps, garments), v=4)
    f_s = beat_frame(st, 1, 1425) - 14                      # the sock lands 14 f before the flick
    f_fl = beat_frame(st, 1, 1425)
    tw = ((f - st["f0"]) // 2) % 2
    k = ("flick" if swapped(st, "hero", f, f_fl) else ("pad_b" if tw else "pad_a") if f >= f_s else ("b" if tw else "a"))
    if act(st, "hero").get("blink") and k in ("a", "b"): k = "blink"
    with cam(c, st):
        B.put(c, S[k])
        motes(c, f, (380, 0, 1080, 900), n=12, seed=14, col=(1, .97, .9), src=(760, 300))
    source_tag(c, st, "tag", "Vohs et al., 2013", f, at_frame=beat_frame(st, 0, 1370))

# --- 15: over the shoulder from above: the stack of finished pages grows taller than his head
def _cam15():
    return Cam((1.4, 2.1, 1.6), (2.4, 0.3, 3.2), f=700.0, cx=540, cy=820)

def page_stack(p, x, y_base, w, n, seed=3, L=(.4, -.6, .6)):
    r_ = np.random.default_rng(seed); y = y_base
    for i in range(n):
        dx = r_.uniform(-14, 14); ang = r_.uniform(-6, 6); th = r_.uniform(9, 14)
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        R = lambda u, v: (x + dx + u * ca - v * sa, y + u * sa + v * ca)
        top = poly([R(-w / 2, -th * 1.6), R(w / 2, -th * 1.6), R(w / 2 + 8, 0), R(-w / 2 - 8, 0)])
        p.flat(top, "#f6f0e2" if i % 5 else "#fff6dc"); p.stroke([R(-w / 2 - 8, 0), R(w / 2 + 8, 0)], 3, 3, "#b0a088", taper=(0, 0))
        if i % 3 == 0:
            q = R(r_.uniform(-w * .3, w * .3), -th * .8); p.flat(ellipse(q[0], q[1], 9, 4), "#f4c52e")
        y -= th
    return y

def _s15_build(tall=False):
    Gm = G(); camr = _cam15()
    room, r = room_plane(camr, "overcast", n_lit=2, bulb_k=.8); room.rgb *= .72
    L = (.35, -.6, .6); rd = (.3, -1, 0)
    back = Plane(); heaps(back, camr, [((3.0, 0, 3.6), .7), ((1.2, 0, 3.4), .5), ((3.6, 0, 2.4), .6)], L, rd)
    st_ = Plane(); st_.ink_k = 1.0
    top = page_stack(st_, 770, 1060, 230, 46 if tall else 24, seed=3)
    st_.multiply(ellipse(770, 1066, 150, 22), (.45, .4, .4), alpha=.8, blur=8)
    for j in range(3): st_.stroke([(770 - 130 - j * 8, top + 60 + j * 70), (770 - 130 - j * 8, top + 120 + j * 70)], 6, 1, "#ffffff", alpha=.0)
    hero = Plane(); hero.ink_k = 1.1
    hx, hy, hr = 380, 760, 180
    Gm.hero(hero, hx, hy, hr, -32, 34, Gm.HSPEC(eyes="open", look=(.2, .85), mouth="smile", brows="calm", lid=.25), L, rd, ink=12, bottom=7.5,
            arms=[dict(sh="near", hand=(hx + 170, hy + 330), bend=-.2), dict(sh="far", hand=(hx - 60, hy + 360), bend=.2)])
    paper_sheet(hero, hx + 80, hy + 420, 300, 220, -12, seed=9)
    fr = Plane(); sock(fr, 140, 1300, 190, 20, col="#4a8ad8"); paper_sheet(fr, 940, 1380, 200, 260, 30, seed=11); sock(fr, 620, 1500, 170, -150)
    occl = np.clip(hero.a + st_.a + fr.a, 0, 1)
    wx, wy = camr.pt(v3(2.35, 1.6, 4.4))
    Lp = dict(sun=(wx, wy), glow=[(wx, wy, 420, (1.0, .96, .9), .4)], bloom=(.84, .3, (1, .96, .9)), vig=.16, vig_col=(.12, .1, .12))
    return [(room, {}), (back, {}), (st_, {}), (hero, {}), (fr, {})], Lp, occl, dict(hero=hero)

def shot15(c, f, st):
    S = bake_full("s15", _s15_build, {"mid": dict(tall=False), "tall": dict(tall=True)}, median=56.0, warm=.35, deps=(_cam15, page_stack, sock, paper_sheet, heaps, garments), v=3)
    with cam(c, st):
        B.put(c, S["tall" if swapped(st, "stack", f, beat_frame(st, 0, 1524)) else "mid"])
        motes(c, f, (300, 0, 1080, 900), n=12, seed=15, col=(1, .97, .9), src=(760, 200))
    source_tag(c, st, "tag", "Vohs et al., 2013", f, carried=True)

# --- 16: the calm face in the flying mess; push into the ear
S16_EAR = (700, 740)

def _cam16():
    return Cam((2.2, 1.0, 1.9), (2.4, 1.2, 4.4), f=640.0, cx=470, cy=700)

S16_AIR = []          # (x, y) of each flying thing, filled by _s16_air_spots()
def _s16_air_spots():
    r_ = np.random.default_rng(16); out = []
    for i in range(9):
        x, y = r_.uniform(40, 1040), r_.uniform(150, 1250)
        ang = r_.uniform(0, 360) if i % 2 else r_.uniform(-40, 40)
        if 300 < x < 820 and 380 < y < 1100: continue
        out.append((i, x, y, ang))
    return out

def _s16_build(close=False, air="all"):
    """air: 'all' (every flying thing in the plate), 'none' (plate without them), or an index (that one thing alone, for its sprite)"""
    Gm = G(); camr = _cam16()
    room, r = room_plane(camr, "overcast", n_lit=2, bulb_k=.8)
    room.rgb[:] = cv2.GaussianBlur(room.rgb, (0, 0), 5)
    L = (.3, -.55, .7); rd = (.4, -1, 0)
    k = 2.5 if close else 1.0
    ex, ey = S16_EAR
    def Z(x, y): return (ex + (x - ex) * k, ey + (y - ey) * k)
    airp = Plane(); airp.ink_k = 1.0
    for (i, x, y, ang) in _s16_air_spots():            # the chaos outside: socks and pages flying round him (they drift and spin per frame)
        if air == "none" or (air != "all" and air != i): continue
        X, Y = Z(x, y)
        if i % 2: sock(airp, X, Y, 150 * k, ang, col=["#e85a4a", "#4a8ad8", "#8ac850"][i % 3])
        else: paper_sheet(airp, X, Y, 120 * k, 160 * k, ang, seed=i)
        airp.stroke([(X - 120 * k, Y + 40 * k), (X - 40 * k, Y + 10 * k)], 6, 1, "#ffffff", alpha=.5, taper=(.9, .1))
    hero = Plane(); hero.ink_k = 1.1
    hx, hy = Z(520, 720); hr = 250 * k
    Gm.hero(hero, hx, hy, hr, -48, 2, Gm.HSPEC(eyes="closed", mouth="smile", brows="calm"), L, rd, ink=13 * (1.6 if close else 1), bottom=7.0)
    sock(hero, *Z(470, 455), 150 * k, -18, col="#e85a4a")            # the sock sitting on his tuft
    occl = np.clip(hero.a + airp.a, 0, 1)
    wx, wy = 940, 170
    Lp = dict(sun=(wx, wy), glow=[(wx, wy, 500, (1.0, .96, .9), .5)], bloom=(.84, .3, (1, .96, .9)), vig=.16, vig_col=(.12, .1, .12))
    return [(room, {}), (hero, {}), (airp, {})], Lp, occl, dict(hero=hero, air=airp)

def _s16_states():
    def make():
        jobs = [(dict(close=False, air="none"), {"far": "full"}), (dict(close=True), {"close": "full"})]
        for (i, x, y, ang) in _s16_air_spots(): jobs.append((dict(close=False, air=i), {"air%d" % i: ("air", None)}))
        return B.bake(_s16_build, jobs, median=56.0, warm=.35)
    return B.kept("s16", make, deps=(_s16_build, _cam16, sock, paper_sheet, _s16_air_spots, _s16_states), v=3)

def shot16(c, f, st):
    S = _s16_states()
    f_p = beat_frame(st, 0, 1682)
    t = ease_in(min(1.0, max(0.0, (f - f_p) / 20.0)))
    z = 1 + 5 * t
    ex, ey = S16_EAR
    lf = f - st["f0"]
    with cam(c, st):
        c.save(); c.translate(ex, ey); c.scale(z, z) if z < 2.5 else c.scale(z / 2.5, z / 2.5); c.translate(-ex, -ey)
        if z < 2.5:
            B.put(c, S["far"])
            # the mess keeps flying: each thing drifts on its own slow path and turns (never frozen in the air)
            for (i, x, y, ang) in _s16_air_spots():
                r_ = np.random.default_rng(100 + i)
                vx, vy, w_ = r_.uniform(-1.3, 1.3), r_.uniform(-1.0, .6), r_.uniform(-1.6, 1.6)
                dx = vx * lf + 6 * math.sin(lf / 17.0 + i); dy = vy * lf + 5 * math.cos(lf / 13.0 + i)
                c.save(); c.translate(dx, dy)
                B.put_rot(c, S["air%d" % i], w_ * lf * .6, x, y)
                c.restore()
        else:
            B.put(c, S["close"])
        c.restore()
    if t > .55:                       # into the dark of the ear
        a = min(1.0, (t - .55) / .45); c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=skia.Color4f(.07, .04, .06, a)))

# ---------------------------------------------------------------------- SHOT 17: the head-room, spotless, a tiny calm him and a tiny cat
S17_WIN = (700, 300, 150)

def _s17_build():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    L = (.25, -.55, .7); rd = (0, -1, 0)
    bg = Plane()
    # back wall (warm cream, a dado rail), side walls in perspective, a plank floor to a vanishing point
    vx, vy = 540, 640
    bg.rgb[:] = np.array(D.C("#efe2c8"), np.float32); bg.a[:] = 1
    bg.flat(poly([(0, 0), (150, 120), (150, 860), (0, 1080)]), "#e2d0b0")
    bg.flat(poly([(W, 0), (930, 120), (930, 860), (W, 1080)]), "#dcc8a6")
    bg.flat(poly([(150, 120), (930, 120), (930, 860), (150, 860)]), "#f2e6cc")
    fl = poly([(150, 860), (930, 860), (W + 400, H), (-400, H)])
    bg.grad(fl, [(0, "#c89a64"), (1, "#a87444")], (0, 860), (0, H))
    flm = rast(fl).full()
    for k in range(-14, 15):
        bg.stroke([(540 + k * 52, 860), (540 + k * 190, H + 200)], 4, 4, "#8a5a34", alpha=.5, clip=flm, taper=(0, 0))
    for yv in (920, 1010, 1130, 1300, 1530, 1830):
        bg.stroke([(-400, yv), (W + 400, yv)], 2.5, 2.5, "#8a5a34", alpha=.25, clip=flm, taper=(0, 0))
    bg.stroke([(150, 640), (930, 640)], 10, 10, "#c8a878", taper=(0, 0)); bg.stroke([(150, 652), (930, 652)], 3, 3, "#8a6a48", taper=(0, 0))
    # the round window, its light pouring in as a soft shaft onto the floor
    wx, wy, wr = S17_WIN
    bg.flat(ellipse(wx, wy, wr + 26, wr + 26), "#a8805a"); bg.ink(ellipse(wx, wy, wr + 26, wr + 26), 8, INK)
    bg.grad(ellipse(wx, wy, wr, wr), [(0, "#fffaf0"), (1, "#ffe6b0")], (wx, wy - wr), (wx, wy + wr))
    bg.stroke([(wx - wr, wy), (wx + wr, wy)], 12, 12, "#a8805a", taper=(0, 0)); bg.stroke([(wx, wy - wr), (wx, wy + wr)], 12, 12, "#a8805a", taper=(0, 0))
    shaft = poly([(wx - wr * .8, wy + wr * .4), (wx + wr * .8, wy + wr * .4), (wx + 120, 1250), (wx - 420, 1250)])
    bg.add(shaft, "#fff0c8", alpha=.22, blur=30)
    # the labelled shelves on the left wall section, neat boxes
    sh = Plane(); sh.ink_k = 1.0
    labels = [("IDEAS", "#e8b23a"), ("LATER", "#6a9ad8"), ("MAYBE", "#d86a5a"), ("SNACKS", "#7ab87a"), ("CAT", "#e48c3e"), ("DREAMS", "#a07ad0")]
    for row in range(3):
        y = 260 + row * 170
        form(sh, poly([(170, y + 100), (470, y + 100), (470, y + 118), (170, y + 118)]), "#a8805a", light=L, shade="#5a3a22", core=.2, ink=6, R=4)
        for j in range(2):
            lab, col = labels[row * 2 + j]; bx = 190 + j * 140
            box = poly([(bx, y + 18), (bx + 125, y + 18), (bx + 125, y + 100), (bx, y + 100)])
            form(sh, box, col, light=L, shade=mix(col, "#2a1a1a", .5), core=.25, rim="#fff4d8", rim_dir=(0, -1, 0), rim_px=3, ink=6, R=6)
            sh.flat(poly([(bx + 16, y + 44), (bx + 110, y + 44), (bx + 110, y + 76), (bx + 16, y + 76)]), "#fbf6ea")
            try:
                Gm = G(); f_ = Gm.font(19, "bold") if hasattr(Gm, "font") else None
            except Exception:
                f_ = None
            sh.text = getattr(sh, "text", [])
            sh.text.append((lab, bx + 63, y + 67))
    # the desk and the tiny him writing, the tiny cat loafing on the rug
    rug = ellipse(620, 1360, 420, 110)
    form(sh, rug, "#c85a4a", light=(0, -1, .3), shade="#7a2a2a", core=.1, ink=6, R=20)
    sh.stroke([(170, 1080), (770, 1080)], 0, 0, "#c85a4a")
    sh.ink(ellipse(620, 1360, 370, 86), 4, "#f0c080")
    Gm = G()
    hero = Plane(); hero.ink_k = .9
    Gm.hero(hero, 600, 700, 130, 26, 16, Gm.HSPEC(eyes="open", look=(.2, .75), mouth="smile", lid=.2), (.2, -.6, .6), (0, -1, 0), ink=11, bottom=3.4,
            arms=[])
    fr = Plane(); fr.ink_k = 1.0
    desk = poly([(300, 930), (900, 930), (940, 1010), (260, 1010)])
    form(fr, desk, "#a87a52", light=L, shade="#5a3a22", core=.2, rim="#ffe8c0", rim_dir=(0, -1, 0), rim_px=4, ink=9, R=8)
    form(fr, poly([(260, 1010), (940, 1010), (940, 1110), (260, 1110)]), "#946848", light=L, shade="#4a2a1a", core=.2, ink=9, R=6)
    for x in (280, 900): form(fr, poly([(x, 1110), (x + 26, 1110), (x + 26, 1250), (x, 1250)]), "#8a5a34", light=L, shade="#4a2a1a", core=.2, ink=7, R=4)
    paper_sheet(fr, 600, 965, 230, 70, -3, doodle=False)
    Gm.harm(fr, (700, 860), (690, 960), L, (0, -1, 0), 30, ink=9, w=48, bend=-.2)
    fr.stroke([(690, 960), (735, 905)], 10, 6, "#f4c52e", taper=(0, 0))
    form(fr, poly([(800, 900), (860, 900), (854, 950), (806, 950)]), "#f4eee0", light=L, shade="#a09080", core=.1, ink=6, R=4)   # a tidy mug
    for k, col in enumerate(("#6a9ad8", "#e8b23a")):
        form(fr, poly([(330, 950 - k * 22), (450, 950 - k * 22), (450, 970 - k * 22), (330, 970 - k * 22)]), col, light=L, shade=mix(col, "#1a1010", .5), core=.2, ink=5, R=3)
    # the low frame: a potted plant left, the EMPTY worries bin right, a neat stack of books, the floor lamp's pool
    pot = poly([(90, 1560), (250, 1560), (230, 1720), (110, 1720)])
    for k, (a_, l_) in enumerate(((-.9, 300), (-.5, 360), (-.1, 330), (.3, 300), (.7, 250), (-1.2, 220))):
        tip = (170 + l_ * math.sin(a_), 1560 - l_ * math.cos(a_))
        leaf = spline([(170, 1560), (170 + (tip[0] - 170) * .5 - 40, (1560 + tip[1]) / 2), tip, (170 + (tip[0] - 170) * .5 + 40, (1560 + tip[1]) / 2)], closed=True, t=.6)
        form(fr, leaf, "#5a9a4a", light=L, shade="#24502a", core=.3, rim="#e8ffd0", rim_dir=(.3, -1, 0), rim_px=3, ink=6, R=20)
        fr.stroke([(170, 1560), tip], 3, 1, "#2a5a2a", alpha=.7)
    form(fr, pot, "#c8643a", light=L, shade="#6a2a14", core=.3, rim="#ffd8a0", rim_dir=(0, -1, 0), rim_px=4, ink=8, R=12)
    bin_ = poly([(780, 1480), (1000, 1480), (980, 1740), (800, 1740)])
    form(fr, bin_, "#7a8aa8", light=L, shade="#2a3248", core=.3, rim="#e8f0ff", rim_dir=(0, -1, 0), rim_px=4, ink=8, R=14)
    fr.flat(ellipse(890, 1480, 110, 26), "#2a2a3a"); fr.ink(ellipse(890, 1480, 110, 26), 6, INK)
    fr.flat(poly([(820, 1560), (960, 1560), (958, 1620), (822, 1620)]), "#fbf6ea"); fr.ink(poly([(820, 1560), (960, 1560), (958, 1620), (822, 1620)]), 3, INK)
    for k, col in enumerate(("#d86a5a", "#e8b23a", "#6a9ad8", "#7ab87a")):
        bk = poly([(430 + k * 6, 1700 - k * 46), (650 - k * 4, 1700 - k * 46), (650 - k * 4, 1740 - k * 46), (430 + k * 6, 1740 - k * 46)])
        form(fr, bk, col, light=L, shade=mix(col, "#2a1a1a", .5), core=.2, ink=6, R=4)
    fr.multiply(ellipse(540, 1760, 260, 34), (.5, .4, .38), alpha=.7, blur=12)
    fr.multiply(ellipse(170, 1730, 110, 20), (.5, .4, .38), alpha=.7, blur=8); fr.multiply(ellipse(890, 1750, 120, 20), (.5, .4, .38), alpha=.7, blur=8)
    cat = Plane(); cat.ink_k = 1.0
    cat_draw(cat, "loaf", 80, 12, 600, 1320, 62, L=(.3, -.6, .6), rd=(0, -1, 0), night=False, eyes="half")
    cat.multiply(ellipse(600, 1390, 190, 30), (.5, .4, .4), alpha=.8, blur=8)
    occl = np.clip(sh.a + hero.a + cat.a + fr.a, 0, 1)
    Lp = dict(sun=(wx, wy), glow=[(wx, wy, wr * 1.3, (1, .95, .8), .7, 1.4), (wx, wy, 700, (1, .86, .6), .3)],
              rays=dict(mask=rast(ellipse(wx, wy, wr, wr)).full(), k=.4, length=.6, tint=(1, .9, .7), src=(wx, wy)),
              motes=dict(box=(300, 300, 900, 1200), n=50, seed=3), bloom=(.84, .35, (1, .9, .7)), vig=.18, vig_col=(.14, .08, .08))
    return [(bg, {}), (sh, {}), (cat, {}), (hero, {}), (fr, {})], Lp, occl, dict(hero=hero, sh=sh)

def shot17(c, f, st):
    def make():
        out = B.bake(_s17_build, [(dict(), {"full": "full"})], median=58.0, warm=.3)
        return out
    S = B.kept("s17", make, deps=(_s17_build, cat_draw, paper_sheet), v=3)
    with cam(c, st):
        B.put(c, S["full"])
        motes(c, f, (450, 100, 1000, 800), n=10, seed=17, col=(1, .95, .8), src=S17_WIN[:2])
        f_ = _font(20)
        labels = [("IDEAS", 0, 0), ("LATER", 0, 1), ("MAYBE", 1, 0), ("SNACKS", 1, 1), ("CAT", 2, 0), ("DREAMS", 2, 1)]
        pt = skia.Paint(Color=skia.Color(58, 40, 30), AntiAlias=True)
        w_ = f_.measureText("WORRIES"); c.drawString("WORRIES", 890 - w_ / 2, 1588, f_, pt)
        f2 = _font(15); w_ = f2.measureText("(empty)"); c.drawString("(empty)", 890 - w_ / 2, 1610, f2, pt)
        for lab, row, j in labels:
            bx = 190 + j * 140; y = 260 + row * 170
            w_ = f_.measureText(lab); c.drawString(lab, bx + 63 - w_ / 2, y + 68, f_, pt)

_FONTS = {}
def _font(sz):
    if sz not in _FONTS:
        try:
            _FONTS[sz] = G().font(sz)
        except Exception:
            _FONTS[sz] = skia.Font(skia.Typeface("Arial", skia.FontStyle.Bold()), sz)
    return _FONTS[sz]

# ---------------------------------------------------------------------- SHOT 26: ten endings around the bed, from above
def _cam26():
    return Cam((0.85, 2.15, 1.05), (0.75, 0.25, 2.6), f=620.0, cx=540, cy=820)

# the ring, all ten INSIDE the frame (Critic 2026-12-10): three over the bed, two pairs down the sides, the bottom row below the
# caption band (fills the lower third), the skeleton biggest at the bottom right, nothing overlapping it
S26_POS = {1: (540, 270), 2: (215, 335), 3: (865, 335), 6: (170, 690), 4: (910, 690), 7: (175, 1005), 5: (895, 1005),
           8: (250, 1525), 9: (545, 1560), 10: (835, 1525)}
S26_K = {10: 86}
S26_R = 66

def skull_head(p, x, y, r, L=(.3, -.6, .6)):
    form(p, ellipse(x, y, r, r * 1.02), "#efe8d8", light=L, shade="#9a9080", core=.3, rim="#ffffff", rim_dir=(0, -1, 0), rim_px=3, ink=7, R=r * .3)
    for sg in (-1, 1): p.flat(ellipse(x + sg * r * .36, y + r * .05, r * .24, r * .27), "#1a1418")
    p.flat(poly([(x - r * .08, y + r * .38), (x + r * .08, y + r * .38), (x, y + r * .24)]), "#1a1418")
    for k in range(-3, 4): p.stroke([(x + k * r * .1, y + r * .58), (x + k * r * .1, y + r * .76)], 3, 3, "#1a1418", taper=(0, 0))
    p.stroke([(x - r * .38, y + r * .67), (x + r * .38, y + r * .67)], 3, 3, "#1a1418", taper=(0, 0))

def _clone(p, n, x, y, L, rd):
    Gm = G(); r = 52; pit = 30
    p.multiply(ellipse(x, y + r * 4.1, r * 1.7, r * .42), (.35, .3, .32), alpha=.85, blur=10)       # grounded: its shadow on the floor
    sp = Gm.HSPEC
    arms = []; spec = sp(); yaw = 0; extra = None
    if n == 1:
        spec = sp(eyes="happy", mouth="laugh"); arms = [dict(sh="near", hand=(x + 40, y + 110), hold=phone_hold(0, 40, 70, "screen"))]
    elif n == 2:
        spec = sp(eyes="open", mouth="flat", brows="raised"); arms = [dict(sh="near", hand=(x + 105, y + 40), bend=-.4), dict(sh="far", hand=(x - 105, y + 40), bend=.4)]
    elif n == 3:
        spec = sp(eyes="squint", mouth="frown", brows="angry"); arms = [dict(sh="near", hand=(x + 10, y + 40), hold=phone_hold(0, 46, 78, "screen"))]
    elif n == 4:
        spec = sp(eyes="closed", mouth="open", brows="sad"); arms = [dict(sh="near", hand=(x + 50, y + 80)), dict(sh="far", hand=(x - 50, y + 80))]
    elif n == 5:
        spec = sp(eyes="closed", mouth="grit", brows="angry"); arms = [dict(sh="near", hand=(x + 80, y - 60), bend=-.3)]
    elif n == 6:
        spec = sp(eyes="open", mouth="flat", look=(0, .8)); arms = [dict(sh="near", hand=(x + 70, y + 120)), dict(sh="far", hand=(x - 40, y + 125))]
    elif n == 7:
        spec = sp(eyes="open", mouth="smirk", look=(.7, 0)); yaw = 40; arms = [dict(sh="near", hand=(x + 80, y + 130))]
    elif n == 8:
        spec = sp(eyes="half" if False else "open", mouth="flat", lid=.5); arms = []
    elif n == 9:
        spec = sp(eyes="squint", mouth="flat", brows="sad"); arms = [dict(sh="near", hand=(x + 30, y + 60), hold=phone_hold(0, 40, 70, "screen")), dict(sh="far", hand=(x - 70, y + 140))]
    if n == 8:              # the laundry rock under him
        form(p, spline([(x - 120, y + 230), (x - 90, y + 110), (x, y + 80), (x + 100, y + 110), (x + 130, y + 230)], closed=True, t=.6), "#8a7a8a",
             light=L, shade="#3a3040", core=.3, ink=8, R=30)
        for j in range(4): sock(p, x - 80 + j * 50, y + 160 + (j % 2) * 30, 60, j * 50, col=["#e85a4a", "#4a8ad8", "#f4f0e0", "#8ac850"][j])
    if n == 6:
        sc = poly([(x - 110, y + 150), (x + 110, y + 150), (x + 120, y + 240), (x - 120, y + 240)])
        form(p, sc, "#5a3a7a", light=L, shade="#2a1a3a", core=.3, ink=8, R=10)
        for j in range(3): sock(p, x - 60 + j * 55, y + 195, 55, j * 40, col=["#e85a4a", "#f4f0e0", "#4a8ad8"][j])
    if n == 10:
        Gm.hero(p, x, y, r, 0, pit, sp(), L, rd, ink=7, bottom=4.2, head=False, arms=[dict(sh="near", hand=(x + 20, y + 110), hold=phone_hold(0, 40, 70, "screen"))])
        skull_head(p, x, y, r)
        for j in range(4): p.stroke([(x - 90, y - 70 + j * 18), (x - 40 + j * 6, y - 100)], 2, 2, "#e8e8f0", alpha=.55, taper=(0, 0))
        for j in range(4):                      # a cobweb from the skull to the hood, dust on the shoulders: he has waited a long time
            p.stroke([(x + 40, y - 40), (x + 95 + j * 6, y + 30 + j * 22)], 1.5, 1.5, "#e8e8f0", alpha=.6, taper=(0, 0))
        p.stroke([(x + 70, y - 10), (x + 85, y + 20), (x + 100, y + 50)], 1.5, 1.5, "#e8e8f0", alpha=.6, taper=(0, 0))
        p.flat(ellipse(x - 70, y + 70, 40, 10), "#d8d0c8", alpha=.6, blur=3); p.flat(ellipse(x + 70, y + 70, 40, 10), "#d8d0c8", alpha=.6, blur=3)
        return
    Gm.hero(p, x, y, r, yaw, pit, spec, L, rd, ink=7, bottom=4.2, arms=arms)
    if n == 1:
        p.flat(spline([(x + 50, y - 120), (x + 170, y - 120), (x + 170, y - 60), (x + 80, y - 60), (x + 60, y - 40), (x + 62, y - 60), (x + 50, y - 60)], closed=True), "#ffffff")
        p.ink(spline([(x + 50, y - 120), (x + 170, y - 120), (x + 170, y - 60), (x + 80, y - 60), (x + 60, y - 40), (x + 62, y - 60), (x + 50, y - 60)], closed=True), 5, INK)
    if n == 4:
        form(p, spline([(x - 70, y + 40), (x + 70, y + 40), (x + 80, y + 130), (x - 80, y + 130)], closed=True, t=.6), "#f0e8dc", light=L, shade="#9a8a90", core=.3, ink=7, R=20)
        for sg in (-1, 1): p.stroke([(x + sg * 22, y + 8), (x + sg * 30, y + 40)], 7, 4, "#8ac8ff", alpha=.9)
    if n == 5:
        phone(p, x + 95, y - 140, 40, 70, ang=40, side="screen")
        for j in range(3): p.stroke([(x + 50 - j * 10, y - 80 + j * 12), (x + 80, y - 115)], 4, 1, "#ffffff", alpha=.7, taper=(.9, .1))
    if n == 7:
        p.stroke([(x - 24, y + 8), (x - 6, y + 2), (x + 6, y + 2), (x + 24, y + 8)], 12, 8, "#2a1a14")
        sc = poly([(x + 60, y + 120), (x + 150, y + 120), (x + 150, y + 220), (x + 60, y + 220)])
        form(p, sc, "#a85a3a", light=L, shade="#4a2414", core=.3, ink=7, R=8)
    if n == 8:
        bd = spline([(x - 38, y + 26), (x + 38, y + 26), (x + 30, y + 100), (x, y + 130), (x - 30, y + 100)], closed=True, t=.6)
        form(p, bd, "#8a7a6a", light=L, shade="#3a2e26", core=.3, ink=5, R=10)
    if n == 9:
        p.flat(ellipse(x, y - 30, 50, 24), "#d8d8e0", alpha=.9)
        p.stroke([(x - 70, y + 140), (x - 80, y + 250)], 9, 9, "#7a5434", taper=(0, 0))

def _s26_build(part="plate"):
    Gm = G(); camr = _cam26()
    room, r = room_plane(camr, "night_bulbs", n_lit=4, bulb_k=1.6); room.rgb *= 2.3
    L = (.3, -.6, .65); rd = (-.3, -1, 0)
    hero = Plane(); hero.ink_k = 1.0
    hero.multiply(ellipse(540, 1130, 260, 60), (.4, .32, .34), alpha=.8, blur=14)
    Gm.hero(hero, 540, 730, 130, 0, 36, Gm.HSPEC(eyes="open", look=(0, .9), mouth="flat", brows="sad"), L, rd, ink=11, bottom=3.2,
            arms=[dict(sh="near", hand=(600, 960), hold=phone_hold(0, 90, 150, "back")), dict(sh="far", hand=(480, 970))])
    duvet(hero, [(330, 1000), (540, 960), (760, 1000), (800, 1130), (540, 1180), (280, 1130)], folds=[[(400, 1050), (480, 1120)]], L=L)
    night_tint(hero, warm_src=(150, 300), warm_k=.7)
    floor_bounce(room, 1150, k=.6, props=False)
    planes = dict(hero=hero)
    layers = [(room, {}), (hero, {})]
    for n in range(1, 11):
        q = Plane(); q.ink_k = .95
        if part == "clones":
            x, y = S26_POS[n]; _clone(q, n, x, y, L, rd)
            k_ = S26_K.get(n, S26_R) / 52.0           # props were drawn for 52 px heads: scale the whole drawing about its spot
            M_ = np.float32([[k_, 0, x * (1 - k_)], [0, k_, (y + 100) * (1 - k_)]])
            q.rgb[:] = cv2.warpAffine(q.rgb, M_, (W, H), flags=cv2.INTER_CUBIC); q.a[:] = np.clip(cv2.warpAffine(q.a, M_, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
            q.multiply(ellipse(x, y + 210, 100, 22), (.4, .35, .45), alpha=.0)
            night_tint(q, warm_src=(150, 300), warm_k=.7)
        planes["c%d" % n] = q; layers.append((q, {}))
    occl = np.clip(sum(q.a for q, _ in layers[1:]), 0, 1)
    Lp = dict(sun=(150, 300), glow=[(150, 300, 520, (1, .72, .42), .4), (580, 860, 160, (.62, .78, 1.0), .3)],
              bloom=(.78, .38, (1, .84, .62)), vig=.2, vig_col=(.08, .05, .12))
    return layers, Lp, occl, planes

S26_MED = 57.0
def shot26(c, f, st):
    def make():
        ex = {"c%d" % n: ("c%d" % n, None) for n in range(1, 11)}
        return B.bake(_s26_build, [(dict(part="plate"), {"plate": "full"}), (dict(part="clones"), ex)], median=S26_MED, warm=.5)
    S = B.kept("s26", make, deps=(_s26_build, _clone, skull_head, _cam26, room_plane, phone, phone_hold, sock, night_tint, floor_bounce, duvet), v=6)
    f_c = beat_frame(st, 0, 2676); f_sk = beat_frame(st, 1, 2713)
    with cam(c, st):
        B.put(c, S["plate"])
        for n in range(1, 11):
            k = chan(st, "clones", "c%d" % n, None)            # beats_full: a fade + 14 px rise per clone, no size pops
            if k is None:
                st_f = f_c + 4 * (n - 1) if n < 10 else f_sk
                k = ease(min(1.0, max(0.0, (f - st_f) / 6.0)))
            k = float(k)
            if k > .002:
                x, y = S26_POS[n]; B.put(c, S["c%d" % n], dy=14 * (1 - k), alpha=k)
                if n == 1 and k >= .99:
                    f_ = _font(34); pt = skia.Paint(Color=skia.Color(40, 30, 30), AntiAlias=True)
                    w_ = f_.measureText("haha"); c.drawString("haha", x + 140 - w_ / 2, y - 128, f_, pt)
        motes(c, f, (0, 150, 800, 1250), n=12, seed=26, src=(150, 300))


SHOTS = {"14": shot14, "15": shot15, "16": shot16, "17": shot17, "18": shot18, "19": shot19, "20": shot20, "21": shot21, "22": shot22,
         "23": shot23, "24": shot24, "25": shot25, "26": shot26, "27": shot27, "42": shot42}


# ====================================================================== preview
if __name__ == "__main__":
    import argparse
    sys.path.insert(0, HERE)
    if sys.argv[1] == "still":
        sid = sys.argv[2]; lfs = [int(x) for x in sys.argv[3:]] or [0]
        sh = json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))
        shot = [s for s in sh["shots"] if str(s["id"]) == sid][0]
        os.makedirs(os.path.join(ROOT, "work", "B"), exist_ok=True)
        for lf in lfs:
            f = shot["f0"] + lf
            st = dict(id=shot["id"], lf=lf, f0=shot["f0"], f1=shot["f1"], shot=shot, beats=False, end_card=False,
                      camera=dict(scale=1.0, cx=540, cy=960, rot=0), shake=(0, 0), actors={}, overlays={})
            sf = skia.Surface(W, H); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
            SHOTS[sid](c, f, st)
            sf.makeImageSnapshot().save(os.path.join(ROOT, "work", "B", "s%s_%03d.png" % (sid, lf)), skia.kPNG)
            print("saved", lf)
