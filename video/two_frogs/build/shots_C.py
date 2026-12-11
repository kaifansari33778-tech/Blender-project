"""shots_C.py v4 - Artist C: two_frogs shots 1-3, 30-38, 42-47 in the v4 look (drawn 2D frogs of lookdev/frogs_v4b, the 3D earthen pit
of lookdev/pit_v6), built on Artist A's shared kit build/kit_v4.py (read only). The people of the moral (42-47) are doodle.person +
figure_light, chest-up, set in the same pit at person scale. v3 is work/C/shots_C_v3.py."""
import sys, os, math, json, random
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import frogs_cast as F
from frogs_cast import Plane
import doodle
from doodle import person, arm as darm, creases, collar, buttons, flat_cap, fillet

W, H = 1080, 1920
INKC = F.CEL_INK

# ---------------------------------------------------------------------------------------------- timeline helpers
import contextlib
DRIFT_R, DRIFT_P = 12.0, 120.0      # a slow circular drift (0.63 px a frame, constant): held states must not read as still frames

@contextlib.contextmanager
def cam(c, st, drift=True, r=DRIFT_R):
    """scenelib.camera plus the drift: the picture over-scanned and moved on a circle (held states never freeze)"""
    import scenelib as L
    with L.camera(c, st):
        if drift:
            lf = float(st.get("lf", 0) or 0); a = 2 * math.pi * lf / DRIFT_P + int(st.get("f0", 0) or 0) * .7
            k = 1 + 2.6 * r / W
            c.save(); c.translate(W / 2 + r * math.cos(a), H / 2 + r * math.sin(a)); c.scale(k, k); c.translate(-W / 2, -H / 2)
        try:
            yield
        finally:
            if drift: c.restore()

def cur(st, actor):
    """the drawing on screen for an actor: drawing_b once blend >= .5, else drawing"""
    a = (st.get("actors") or {}).get(actor) or {}
    d, db = a.get("drawing"), a.get("drawing_b")
    if db and float(a.get("blend") or 0.0) >= .5: return str(db)
    return None if d is None else str(d)

def blend_to(st, actor, name):
    a = (st.get("actors") or {}).get(actor) or {}
    d, db = str(a.get("drawing") or ""), str(a.get("drawing_b") or "")
    bl = max(0.0, min(1.0, float(a.get("blend") or 0.0)))
    if d == name and (not db or db == name): return 1.0
    if db == name: return bl
    if d == name: return 1.0 if not db or db == name else 1.0 - bl
    return None

def swapped(st, actor, name, frame, f, others=()):
    d = cur(st, actor)
    if st.get("beats") and d is not None: return d == name or d in others
    return f >= frame

def chan(st, actor, ch, default=None):
    a = (st.get("actors") or {}).get(actor) or {}
    v = a.get(ch); return default if v is None else float(v)

def blink_on(st, actor):
    return bool(((st.get("actors") or {}).get(actor) or {}).get("blink"))

def ease_io(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)
def ease_in(t):
    t = min(1.0, max(0.0, t)); return t * t
def prog(f, start, n, fn=ease_io): return fn((f - start) / float(n))
def breath(f, amp=3.0, period=90.0, ph=0.0): return amp * math.sin(2 * math.pi * (f / period) + ph)
def blink_at(f, starts, n=3): return any(s <= f < s + n for s in starts)

# ---------------------------------------------------------------------------------------------- the cel kit (mine, on A's)
def compose(items):
    """back to front over transparent: (rgb, a) pairs or Planes -> straight rgb, alpha"""
    pre = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W), np.float32)
    for it in items:
        if it is None: continue
        if hasattr(it, "rgb"): rgb, a = it.rgb, np.clip(it.a, 0, 1)
        else: rgb, a = it
        pre = pre * (1 - a[..., None]) + rgb * a[..., None]; al = al * (1 - a) + a
    return pre / np.maximum(al, 1e-4)[..., None], al

def cel_states(name, builder, jobs, deps, v=1):
    """jobs: [(kwargs, {state_name: part_tag})]. builder(**kw) -> {part_tag: [layers]}. A part tagged 'full' (or any part that
    covers the frame) is kept opaque; any other is cut to a sprite by its alpha. One drawing per state, kept on disk."""
    def make():
        out = {}
        for kw, ex in jobs:
            parts = builder(**kw)
            for nm, tag in ex.items():
                rgb, a = compose(parts[tag])
                out[nm] = C.rgba8(rgb) if tag in ("full", "back") else C.sprite_of(rgb, a, pad=3)
        return out
    return C.kept(name, make, deps=deps, v=v)

def draw(fn): return F.cel_draw(fn)
def lit(layer, light=None, rim="#ffc878", ink_px=7, rim_px=5, grad=.24):
    return F.figure_light(layer[0], layer[1], light=light, rim_col=rim, rim_px=rim_px, ink_px=ink_px, grad=grad)

def set_light(x, y):
    F.CEL_LIGHT[0] = (x, y); doodle.LIGHT[0] = (x, y)

KEY = (-.35, .5, .8)             # the key light in a staged frog's frame (approved lookdev)
RIM = "#ffc878"

def staged_cam(kind, vy, vp, x, y, head_px, anchor=(0, 1.9, 1.0)):
    """a frog_cam putting the head point at (x, y) with the head about head_px wide (A's staging)"""
    sc = F.SPECIES[kind]["scale"]
    return F.frog_cam(vy, vp, x, y, head_px / (2.44 * sc), anchor=np.array(anchor) * sc)

def frog(kind, vy, vp, x, y, hp, face, pose="sit", head=(0, 0, 0), sac=0.0, rim=RIM, rim_k=1.4, key=KEY, fill_k=.5, **kw):
    """a restyled frog of A's, staged: its Plane, with .info (eyes, eye_r, head, mouth, hpx) and .fo = [Frog, cam]"""
    cm = staged_cam(kind, vy, vp, x, y, hp)
    fr = F.Frog(kind, pose, head=head, face=face, sac=sac, **kw)
    pl = Plane(); pl.frog = True
    info = fr.paint(pl, cm, ((0, 0, 0), np.eye(3), fr.P["scale"]), Lw=key, fill_k=fill_k, rim=rim, rim_k=rim_k, glow=("#ffd8a0", .15))
    pl.info = info or {}; pl.fo = [fr, cm]
    return pl

def FACE(name, **kw): return F.FACE(name, **kw)

def feet_shadows(c, fo, k=.42, body=.32, down=.35):
    """contact shadows cast from the model (lesson v2): every toe pad group resting on the ground gets a dark oval under it,
    projected through the frog's own camera, plus a soft footprint under the body; a lifted hand casts none"""
    fr, cm = fo
    pads = [(q["grp"], np.asarray(q["c"], float)) for q in fr.prims if q.get("part") == "pad"]
    if not pads: return
    gy = min(p[1] for _, p in pads)
    P = lambda x, z: cm.pt(fr.Wp((x, gy, z)))
    xs = [p[0] for _, p in pads]; zs = [p[2] for _, p in pads]
    cx_, cz_ = (max(xs) + min(xs)) / 2, (max(zs) + min(zs)) / 2
    rx_, rz_ = (max(xs) - min(xs)) / 2 * .8 + .2, (max(zs) - min(zs)) / 2 * .8 + .2
    pts = np.array([P(cx_ + rx_ * math.cos(t), cz_ + rz_ * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False)])
    (x0, y0), (x1, y1) = pts.min(0), pts.max(0)
    F.contact(c, (x0 + x1) / 2, (y0 + y1) / 2 + (y1 - y0) * down * .4, (x1 - x0) / 2, max(8, (y1 - y0) / 2), body)
    for grp in dict.fromkeys(g for g, _ in pads):
        cs = [p for g, p in pads if g == grp]
        if min(p[1] for p in cs) > gy + .25: continue
        q = np.array([P(p[0], p[2]) for p in cs])
        (a0, b0), (a1, b1) = q.min(0), q.max(0)
        rx = max(14, (a1 - a0) / 2 * 1.35); ry = max(7, (b1 - b0) / 2 * 1.35, rx * .22)
        F.contact(c, (a0 + a1) / 2, (b0 + b1) / 2 + ry * down, rx, ry, k)

def shadows_of(*frogs, k=.42, body=.32):
    return draw(lambda c: [feet_shadows(c, f.fo, k=k, body=body) for f in frogs if f is not None])

def flat_drum(pl, ring=.55):
    """the near tympanum as a frog's real eardrum (lesson v2): a FLAT disc of the lit skin's own colour flush with the head, one thin
    ink ring, no highlight, no inner ring; slid toward the eye if the outline would cut it; the toe (orange) stays on top"""
    fr, cm = pl.fo
    best = None
    for s_, c, nrm in fr.tymp:
        cw = fr.Wp(c); nw = fr.Rw @ nrm
        d = float(F.unit(nw) @ F.unit(cm.e - cw))
        if best is None or d > best[0]: best = (d, s_, c, nrm)
    _, s_, c, nrm = best
    r = .27 * fr.P["tymp"]; u1, u2 = F._perp(F.unit(nrm))
    pts0 = np.array([cm.pt(fr.Wp(c + (u1 * math.cos(t) + u2 * math.sin(t)) * r)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)])
    ctr0 = pts0.mean(0); rr = float(np.mean(np.hypot(*(pts0 - ctr0).T)))
    eye = [cm.pt(fr.Wp(ec)) for ss, ec in fr.eyes if ss == s_]
    tow = F.unit(np.array(eye[0]) - ctr0) if eye else np.array([0.0, 1.0])
    rgb = pl.rgb.copy()
    orange = (rgb[..., 0] > .55) & (rgb[..., 0] - rgb[..., 2] > .3) & (rgb[..., 1] < rgb[..., 0] * .85)
    body = cv2.erode(((pl.a > .9) | orange).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool) | orange
    def disc(p): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(p * 4).astype(np.int32)], 1, cv2.LINE_8, shift=2); return m.astype(bool)
    sh = 0.0
    for sh in np.linspace(0, 1.4 * rr, 15):
        d_ = disc(pts0 + tow * sh)
        if (d_ & ~body).sum() <= .01 * d_.sum(): break
    pts = pts0 + tow * sh; ctr = ctr0 + tow * sh
    ann = disc(ctr + (pts0 - ctr0) * 1.6) & ~disc(ctr + (pts0 - ctr0) * 1.15)
    lum = rgb.mean(-1)
    sel = ann & (pl.a > .95) & ~orange & (lum > .25)
    if sel.sum() > 20:
        px = rgb[sel]; l2 = px.mean(-1); skin = np.median(px[l2 >= np.percentile(l2, 50)], 0)
    else: skin = np.array(C.D.C(fr.P["back"]), np.float32)
    cover = (disc(ctr0 + (pts0 - ctr0) * 1.22) | disc(pts)) & body
    cover &= ~cv2.dilate(orange.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    m = cv2.GaussianBlur(cover.astype(np.float32), (0, 0), .8)
    pl.rgb = pl.rgb * (1 - m[..., None]) + skin[None, None] * m[..., None]
    rim = np.zeros((H, W), np.float32)
    cv2.polylines(rim, [np.round(pts * 4).astype(np.int32)], True, 1.0, max(3, int(rr * .07)), cv2.LINE_AA, shift=2)
    rim = rim * body * ~orange
    ink = np.array(C.D.C(INKC), np.float32)
    pl.rgb = pl.rgb * (1 - rim[..., None] * ring) + ink * rim[..., None] * ring
    return tuple(ctr), rr

def happy_eyes(pl, r=None, k=1.0, lift=.38):
    """the soft eyes of a sincere smile (lesson v2): the cheek pushes up into each eye (a skin crescent over the lower eye, clipped to the
    eye's own pixels, its top edge an upward ink arc) and a faint flush"""
    info = pl.info; rgb = pl.rgb; a8 = pl.a > .9
    for (ex, ey), er in zip(info.get("eyes", []), info.get("eye_r", [])):
        rr = r or er * 1.05
        y0, y1 = int(max(0, ey + rr * 1.1)), int(min(H, ey + rr * 1.9)); x0, x1 = int(max(0, ex - rr)), int(min(W, ex + rr))
        pat = rgb[y0:y1, x0:x1].reshape(-1, 3); ok = (pat.max(-1) > .3) & (pat[:, 1] > pat[:, 0]) & (pat[:, 1] > pat[:, 2])
        skin = np.median(pat[ok], 0) if ok.sum() > 20 else np.array((.35, .75, .3), np.float32)
        cy = ey + rr * (.62 + .23 - lift)
        yy, xx = np.mgrid[0:H, 0:W]
        near = (xx - ex) ** 2 + ((yy - ey) * 1.1) ** 2 < (rr * 1.35) ** 2
        gold = (rgb[..., 0] > .55) & (rgb[..., 1] > .38) & (rgb[..., 2] < .45) & (rgb[..., 0] - rgb[..., 2] > .3)
        dark = rgb.max(-1) < .16; white = rgb.min(-1) > .85
        eye = cv2.dilate(((gold | dark | white) & near & a8).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
        ch = np.zeros((H, W), np.float32); cv2.ellipse(ch, (int(ex), int(cy)), (int(rr * 1.25), int(rr * .62)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
        m = ch * eye
        pl.rgb = pl.rgb * (1 - m[..., None]) + skin[None, None] * m[..., None]
        arc = np.zeros((H, W), np.float32)
        cv2.ellipse(arc, (int(ex), int(cy)), (int(rr * 1.2), int(rr * .62)), 0, 200, 340, 1.0, max(4, int(rr * .14)), cv2.LINE_AA)
        arc *= a8
        ink = np.array(C.D.C(INKC), np.float32)
        pl.rgb = pl.rgb * (1 - arc[..., None]) + ink * arc[..., None]
    return pl

# ---------------------------------------------------------------------------------------------- skies of the story (the sun sinks shot by shot)
def sky_gold(**kw): return F.gold(**kw)
def sky_dusk(t=0.0, **kw):
    """after sunset: t 0 = rose afterglow at the horizon, t 1 = violet-blue dusk; outlined clouds lit pink from below"""
    top = F._mixh("#5a5a9a", "#34407a", t); mid = F._mixh("#a07ab0", "#6a64a4", t); bot = F._mixh("#f4a8a0", "#c890b0", t)
    d = dict(top=top, mid=mid, bottom=bot, sun=None, cloud_col=F._mixh("#a08ab8", "#7c78b0", t), cloud_under=F._mixh("#6c5a92", "#4c4a84", t),
             cloud_lit=F._mixh("#ffc0a8", "#e8a8c0", t))
    d.update(kw); return d
def sky_dawn(t=0.0, **kw):
    """first light: t 0 = pale cool dawn, t 1 = the sunrise gold"""
    top = F._mixh("#7e92c8", "#8c74a8", t); mid = F._mixh("#c8b8d8", "#f0a0a0", t); bot = F._mixh("#ffd8c0", "#ffcc88", t)
    d = dict(top=top, mid=mid, bottom=bot, sun_col="#fff2d8", cloud_col=F._mixh("#e8e0f0", "#b088b0", t), cloud_under=F._mixh("#a8a0c8", "#7a5a8c", t),
             cloud_lit=F._mixh("#fff0e0", "#ffd0a0", t))
    d.update(kw); return d

def sky(c, preset, horizon, sun=None, clouds=(), glow=None):
    p = dict(preset); p.pop("sun", None)
    F.sky_cel(c, horizon=horizon, sun=sun, clouds=clouds, **p)
    if glow: F.sun_glow(c, *glow)

# ---------------------------------------------------------------------------------------------- set pieces (illustrated, inked)
def meadow(c, y, near="#5a8a34", far="#9cb060", seed=1, tufts=16, stones=5, x0=-60, x1=W + 60, marks=True):
    """a mossy-grass ground from y down: gradient, drawn marks, tufts, outlined stones (never a leaf-litter carpet)"""
    p = skia.Path().addRect(skia.Rect.MakeLTRB(x0, y, x1, H + 40))
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, y), (0, H)], colors=[F._col(far), F._col(near)])))
    if marks: F.soil_marks(c, p, x0, y + 10, x1, H, F._mixh(near, far, .5), n=int((x1 - x0) / 7), seed=seed, s=1.2)
    c.drawLine(x0, y, x1, y, F._stroke(INKC, F.SET_W))
    F.grass_band(c, y + 10, x0=x0, x1=x1, s=.8, col=F._mixh(near, "#8ac050", .3), seed=seed + 3, step=60)
    r = random.Random(seed)
    for i in range(tufts):
        yy = y + 60 + (H - y - 80) * r.random() ** 1.2; s = .7 + 1.0 * (yy - y) / (H - y)
        F.tuft_cel(c, r.uniform(x0 + 40, x1 - 40), yy, s, F._mixh(near, "#7ac048", .5), seed=seed * 31 + i, n=5)
    for i in range(stones):
        yy = y + 80 + (H - y - 120) * r.random(); s = .6 + .9 * (yy - y) / (H - y)
        F.stone_cel(c, r.uniform(x0 + 60, x1 - 60), yy, 30 * s, 20 * s, col="#a89c94", seed=seed * 7 + i)

def far_land(c, y, hills="#b08aa0", trees="#8a7a8a", seed=3, hill_y=None):
    F.hills_cel(c, hill_y or y - 90, hills, amp=80, seed=seed, step=260, w=4)
    F.treeline_cel(c, y, col=trees, seed=seed + 1, lw=4.5, h=(80, 160))

def bank(c, pts, col="#7aa048", shade="#4e7a38", seed=5, tufts=True, base=None):
    """a grassy bank: a closed outlined shape whose TOP edge is pts (left to right), rim-lit lip, tufts along it.
    base=y makes it a mound sitting ON the meadow (its foot hidden by a row of tufts), never a slab with a straight cut edge"""
    yb = H + 60 if base is None else base
    p = F._smooth(list(pts) + [(pts[-1][0], yb), (pts[0][0], yb)], True, k=.14)
    lo = F._moved(p, 0, 70)
    F.inked(c, p, col, F.SET_W, shade=lo, shade_col=shade, soft=3.0)
    for i, (x, y) in enumerate(pts[1:-1]):
        F.tuft_cel(c, x, y + 8, 1.0, "#7ab848", seed=seed * 13 + i, n=5)
    if base is not None:
        for i, x in enumerate(np.linspace(pts[0][0] + 10, pts[-1][0], 9)):
            F.tuft_cel(c, x, base + 6, 1.1, "#5aa83e", seed=seed * 7 + i, n=6)

# ---------------------------------------------------------------------------------------------- people (doodle + figure_light)
def headband(color="#f08a2a"):
    """the climber's band, worn HIGH on the hair (lesson v3: doodle.fillet sits on the brows and reads as a blindfold)"""
    from doodle import inter, smooth, oval, shade_of
    def f(g, yaw=0, back=False):
        g.part(inter(smooth([(-130, -112), (0, -92), (130, -112), (130, -98), (0, -77), (-130, -98)], k=.16), oval(0, 0, 106, 103)),
               doodle.C(color), shade_of(color, .7), amount=5, soft=.8)
    return f
CLIMBER = dict(hair="bun", hair_col="brown", hat=headband("#f08a2a"))
CL_BODY = dict(build="slim", robe=False, cloth="#3f9a4a", clothing=[creases, collar("#e4dcc8")])
MAN = dict(hair="bald_sides", hair_col="black", hat=flat_cap, stubble=True)
MAN_BODY = dict(build="wide", robe=False, cloth="#7a6a40", clothing=[creases])
WOMAN = dict(hair="bun", hair_col="brown")
WOMAN_BODY = dict(build="slim", robe=False, cloth="#c8dc8a", clothing=[creases, buttons(3, 150, 56)])
GREY = dict(hair="short", hair_col="grey", moustache="grey", marks=("wrinkles_soft",))
GREY_BODY = dict(build="mid", robe=False, cloth="#8a8e9c", clothing=[creases, collar("#d8d8d8")])

def who(base, **kw): d = dict(base); d.update(kw); return d

def figure(fn, ink_px=9, rim_px=6, rim="#ffd8a8", grad=.24, light=None):
    return lit(draw(fn), light=light, rim=rim, ink_px=ink_px, rim_px=rim_px, grad=grad)


def rim_front(seed=1, left=True, right=True, band=True):
    """the near foreground over everything (frame-edge leaf sprays, a near grass band): depth by overlap, never by blur"""
    def fn(c):
        if left: F.leaves_cel(c, -40, 1980, 1.5, -58, "#2f6a2c", n=5, seed=seed)
        if right: F.leaves_cel(c, 1120, 1990, 1.4, -126, "#3a7a30", n=5, seed=seed + 4)
        if band: F.grass_band(c, 1910, s=1.7, col="#4f9a3a", seed=seed + 9, step=60)
    return draw(fn)


def _leaf(c, x, y, s=1.0, ang=-30):
    """one oak leaf: an inked lobed blade, a lighter half, a midrib"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    pts = []
    for t in np.linspace(0, 1, 13):
        w = 34 * math.sin(math.pi * t) * (1 + .22 * math.sin(t * 6 * math.pi))
        pts.append((-70 + 140 * t, -w))
    pts += [(70 - 140 * t, 34 * math.sin(math.pi * (1 - t)) * (1 + .22 * math.sin((1 - t) * 6 * math.pi))) for t in np.linspace(0, 1, 13)[1:-1]]
    p = F._smooth(pts, True, k=.18)
    F.inked(c, p, "#e8a03c", 4.5, shade=skia.Path().addRect(skia.Rect.MakeLTRB(-90, 0, 90, 60)), shade_col="#c8742a", soft=1.0)
    c.drawLine(-80, 0, 66, 0, F._stroke("#8a4a1c", 3.5))
    c.restore()

who_ = who


# ============================================================================================== v4: the shared kit
import kit_v4 as KV
D_, R_ = KV.D, KV.R
_IMG = {}

def memo(key, fn):
    if key not in _IMG: _IMG[key] = fn()
    return _IMG[key]

def snap(fn):
    """draw fn(c) on a transparent full frame -> skia Image"""
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(skia.Color(0, 0, 0, 0)); fn(c)
    return S.makeImageSnapshot()

def np_img(rgb, a):
    """straight rgb (0..1) + alpha -> skia Image (unpremultiplied)"""
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., :3] = (np.clip(rgb, 0, 1) * 255 + .5).astype(np.uint8); arr[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    return skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)

def blit(c, img, dx=0.0, dy=0.0, alpha=1.0):
    p = skia.Paint(AntiAlias=True)
    if alpha < 1: p.setAlphaf(max(0.0, alpha))
    c.drawImage(img, dx, dy, skia.SamplingOptions(skia.FilterMode.kLinear), p)

def person_img(fn, light=(0, -1), rim="#ffd8a8", ink_px=10, rim_px=7, grad=.26):
    """a doodle person drawn by fn(c), lit (figure_light: ink, one gradient, the hour's rim) -> skia Image"""
    rgb, a = lit(draw(fn), light=light, rim=rim, ink_px=ink_px, rim_px=rim_px, grad=grad)
    return np_img(rgb, a)

def plate_img(cm, sun, **kw):
    """the kit's pit plate (back + front) as a pair of images"""
    pl = KV.pit_plate(cm, sun, **kw)
    return pl

def shade_oval(c, x, y, rx, ry, a=120):
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), skia.Paint(AntiAlias=True, Color=skia.Color(14, 8, 18, int(a))))

def turf_dress(c, y0, seed=1, n=14, col="#7e8e36", stones=3, ferns=True):
    """inked tufts, stones and ferns over the kit's flat turf (below y0): the near ground drawn, not empty"""
    r = random.Random(seed)
    for i in range(n):
        y = y0 + 40 + (H - y0 - 60) * r.random() ** 1.1; s = .8 + 1.2 * (y - y0) / (H - y0)
        F.tuft_cel(c, r.uniform(20, W - 20), y, s, col, seed=seed * 31 + i, n=5)
    for i in range(stones):
        y = y0 + 80 + (H - y0 - 120) * r.random(); s = .7 + .9 * (y - y0) / (H - y0)
        F.stone_cel(c, r.uniform(80, W - 80), y, 34 * s, 22 * s, col="#a09488", seed=seed * 7 + i)
    if ferns:
        F.fern_cel(c, (-40, H - 60), (260, H - 330), w=110, col="#4e7a2c", seed=seed, lw=5.5)
        F.fern_cel(c, (W + 40, H - 40), (W - 240, H - 300), w=100, col="#56802e", seed=seed + 3, lw=5.5)

def ground_y(cm, x_screen, z_guess=None):
    return None

def face_band_ok(y):          # caption band y 1290-1440: no face inside it (checked by eye on the sheet)
    return not (1290 <= y <= 1440)

def actor(st, k): return (st.get("actors") or {}).get(k) or {}


# ============================================================================================== SHOT 1: the golden forest, hopping toward the pit
S1_SUN = 13

def _nocam_pan(st):
    """the camera without pan_x (shot 1 tracks by sliding its own layers)"""
    s2 = dict(st); cm = dict(st.get("camera") or {}); px = float(cm.pop("pan_x", 0.0) or 0.0); s2["camera"] = cm
    return s2, px

def _s1_plate():
    return snap(lambda c: KV.forest_floor(c, S1_SUN, horizon=860, sun_xy=(300, 430), seed=3, pit_at=(880, 1600, 640),
                                          clouds=((260, 190, 300, 3), (820, 120, 230, 4))))

def _s1_front():
    def fn(c):
        F.fern_cel(c, (-40, 1990), (300, 1700), w=120, col="#3f6a2a", seed=2, lw=5.5)
        F.leaves_cel(c, -30, 1960, 1.6, -60, "#2f5a2a", n=6, seed=2)
        F.fern_cel(c, (1500, 1990), (1180, 1690), w=120, col="#3f6a2a", seed=5, lw=5.5)
    return snap(fn)

def shot1(c, f, st):
    KV.set_time(S1_SUN)
    s2, px = _nocam_pan(st)
    if not st.get("beats"): px = 0.0
    plate = memo("s1plate", _s1_plate); front = memo("s1front", _s1_front)
    adv = min(px, 420.0) * .55             # the frogs travel toward the pit as the camera would have tracked
    with cam(c, s2):
        blit(c, plate)
        for kind, gx, gy, s_, yaw in (("frog1", 200, 1020, 165, 34), ("frog2", 470, 1280, 245, 30)):
            a = actor(st, kind)
            d = cur(st, kind) or ("land_34R" if 58 <= f < 104 else "hop_34R")
            dy = float(a.get("dy") or 0.0)
            land = d.startswith("land")
            k_ = max(.25, 1 - abs(dy) / 260.0)
            shade_oval(c, gx + adv, gy + 6, s_ * .95, s_ * .16, 110 * k_)
            if land:
                face = KV.face_of("calm_smile" if kind == "frog2" else "calm", look=(.6, 0), blink=blink_on(st, kind))
                KV.draw(c, gx + adv, gy + dy, s_, kind, pose="sit", yaw=yaw, pitch=8, face=face)
            else:
                KV.draw(c, gx + adv, gy + dy, s_, kind, pose="jump", yaw=70, pitch=6, face=KV.face_of("happy" if kind == "frog2" else "calm", look=(.8, 0)))
        blit(c, front, dx=-1.6 * adv)


# ============================================================================================== SHOT 2: hang-time over the pit
S2_CAM = dict(h=D_ + 2.5, dist=R_ + 1.0, f=700, look=(0, D_ - 2, None))
S2_LEAF = (880, 470)

def shot2(c, f, st):
    cm = KV.cam_rim_outside(**S2_CAM); pl = KV.pit_plate(cm, 13)
    def key(kind):
        d = cur(st, kind) or ""
        if "shrug" in d or "wide" in d: return "turn"
        if "lookdown" in d: return "down"
        if not st.get("beats"): return "turn" if f >= 228 else "down" if f >= 188 else "rest"
        return "rest"
    faces = dict(frog2=dict(rest=KV.face_of("calm", look=(.8, 0)), down=KV.face_of("wide", look=(0, -.9)), turn=KV.face_of("calm_smile", look=(-.8, .2))),
                 frog1=dict(rest=KV.face_of("calm", look=(.8, 0)), down=KV.face_of("wide", look=(0, -.9)), turn=KV.face_of("wide", look=(.8, -.1))))
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c)
        for kind, x, y, s_, ph in (("frog1", 360, 640, 190, 0.0), ("frog2", 650, 900, 230, 1.3)):
            k = key(kind)
            KV.draw(c, x, y + breath(f, 4, 70, ph), s_, kind, pose="jump", yaw=72, pitch=14 if k == "down" else 6, face=faces[kind][k])
        t = f - 155
        _leaf(c, S2_LEAF[0] + 14 * math.sin(t * .06), S2_LEAF[1] + t * .45, 1.2, -30 + 16 * math.sin(t * .05))


# ============================================================================================== SHOT 3: straight down into the pit (pit_v6 frame 3)
def shot3(c, f, st):
    cm = KV.cam_topdown(); pl = KV.pit_plate(cm, 12)
    fx, fy = cm.P((0, 0, .9))
    with cam(c, st, drift=False):
        pl.draw_back(c)
        for kind, x0, y0, s0, lag, yaw in (("frog1", 330, 1180, 210, 6, -20), ("frog2", 700, 620, 230, 0, 15)):
            d = chan(st, kind, "depth", None)
            if d is None: d = ease_in((f - 252 - lag) / 70.0)
            d = max(0.0, min(1.0, d))
            s_ = s0 * (1 - .82 * d)
            x = x0 + (fx + (-60 if kind == "frog1" else 60) - x0) * d; y = y0 + (fy - y0) * d
            KV.draw(c, x, y, s_, kind, pose="flat", yaw=yaw, pitch=80, face=KV.face_of("wide" if kind == "frog2" else "hopeless", look=(0, .9), open=.4))
        pl.draw_front(c)
        t = f - 252; dl = ease_in(t / 90.0); ang = t * 6.0; rr = 110 * (1 - .5 * dl)
        _leaf(c, 830 - 200 * dl + rr * math.cos(math.radians(ang)), 400 + 380 * dl + rr * .6 * math.sin(math.radians(ang)), 1.0 - .4 * dl, ang * 1.2)


# ============================================================================================== SHOTS 30-36: on the rim at dusk, the reveal
S30_DEF, S31_C6, S32_LEAN, S33_LEAN = 3020, 3151, 3233, 3294
S34_SMILE, S35_FOOT, S36_SHAKE = 3400, 3497, 3597
RIM_CAM = dict(h=D_ + 2.4, dist=R_ + 2.4, f=800, look=(0, D_ - 1.0, None), cy=640)   # far rim y~555, near rim y~980

def rim_plate(sun, seed, cam_kw=None, bridge=True):
    """the rim from outside at dusk (the kit's plate) with the near turf dressed (tufts, stones, ferns)"""
    cm = KV.cam_rim_outside(**dict(RIM_CAM, **(cam_kw or {})))
    pl = KV.pit_plate(cm, sun, bridge=bridge)
    dress = memo(("dress", seed), lambda: snap(lambda c: turf_dress(c, 1060, seed=seed)))
    return cm, pl, dress

def c2_on(c, sp, x, y, face, s_=80):
    inf = sp.at(x, y); hx, hy = inf["head"]; hr = inf["head_r"]
    KV.draw(c, hx + hr * .1, hy - hr * .45, s_, "c2", pose="sit", yaw=-10, pitch=8, face=face)

# ---------------------------------------------------------------- 30: the row deflates on the same frame
def shot30(c, f, st):
    cm, pl, dress = rim_plate(2.0, 30)
    a1 = actor(st, "c1")
    if st.get("beats") and a1.get("sac") is not None: sac = float(a1["sac"])
    else: sac = 2.0 if not swapped(st, "c1", "deflated", S30_DEF, f) else 0.0
    ball = sac > 1.0
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        for th, kind in ((-.35, "c5"), (.05, "c3"), (.45, "c4")):
            KV.on_rim_outside(c, cm, th, kind, KV.face_of("shout" if ball else "wide", open=.5 if ball else .2),
                              sac=(2.6 if kind == "c4" else 1.0) if ball else 0.0, dy=-30 if (kind == "c4" and ball) else 0, look_in=False)
        shade_oval(c, 330, 1640, 380, 52, 120)
        sp = KV.draw(c, 330, 1640 + breath(f, 2, 90), 470, "c1", pose="sit", yaw=28, pitch=6,
                     face=KV.face_of("shout" if ball else "wide", open=.25 if ball else .15), sac=min(2.0, sac))
        c2_on(c, sp, 330, 1640, KV.face_of("jeer" if ball else "wide"), s_=150)

# ---------------------------------------------------------------- 31: frog 2 sits at the rim, smiling; the double take
S31_F2 = (740, 1660, 500)
def shot31(c, f, st):
    cm, pl, dress = rim_plate(1.6, 31)
    c6 = cur(st, "c6") or ""
    hop = "hop" in c6 or (not st.get("beats") and S31_C6 - 20 <= f < S31_C6)
    look_pit = ("pit" in c6) or (not st.get("beats") and f >= S31_C6 and f < S31_C6 + 20)
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        KV.on_rim_outside(c, cm, -.75, "c1", KV.face_of("wide", look=(.6, -.2)), look_in=False)
        if hop:
            t = prog(f, S31_C6 - 20, 20)
            KV.draw(c, 380 + 120 * t, 640 - 140 * math.sin(math.pi * t), 110, "c6", pose="jump", yaw=60, pitch=6, face="wide")
        else:
            KV.draw(c, 500, 640, 110, "c6", pose="sit", yaw=-30 if look_pit else 40, pitch=8,
                    face=KV.face_of("wide", look=(-.8, -.4) if look_pit else (.8, -.2)))
        x, y, s_ = S31_F2
        shade_oval(c, x, y, s_ * .95, s_ * .16, 120)
        KV.draw(c, x, y + breath(f, 2, 100), s_, "frog2", pose="sit", yaw=-24, pitch=8,
                face=KV.face_of("calm_smile", look=(-.3, 0), blink=blink_on(st, "frog2")))

# ---------------------------------------------------------------- 32: C1 close, the question
S32_CAM = dict(h=D_ + 1.4, dist=R_ + 2.0, f=900, look=(0, D_ - .2, None), cy=600)
def shot32(c, f, st):
    cm, pl, dress = rim_plate(1.2, 32, cam_kw=S32_CAM)   # pushed in and lower than the shared rim camera
    lean = prog(f, S32_LEAN, 12) if not st.get("beats") else (chan(st, "c1", "lean", None) or prog(f, S32_LEAN, 12))
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        shade_oval(c, 620, 1900, 580, 70, 120)
        KV.draw(c, 610 + 40 * lean, 1900 + breath(f, 2, 90), 700, "c1", pose="lean" if lean > .5 else "sit", yaw=-22, pitch=-10,
                face=KV.face_of("wide", look=(-.2, -.1), blink=blink_on(st, "c1"), open=.15))

# ---------------------------------------------------------------- 33: the crowd above him on the far rim; he looks up, calm
def shot33(c, f, st):
    cm, pl, dress = rim_plate(1.0, 33)
    t = prog(f, 3290 if st.get("beats") else S33_LEAN, 12)
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        if t > 0:
            for th, kind, face in ((-.45, "c3", "jeer"), (.0, "c1", "shout"), (.4, "c4", "jeer")):
                KV.on_rim_outside(c, cm, th, kind, KV.face_of(face, look=(0, -.5)), sac=1.0 if kind == "c1" else 0, dy=(1 - ease_io(t)) * 80)
        shade_oval(c, 540, 1700, 480, 62, 120)
        KV.draw(c, 540, 1700, 560, "frog2", pose="sit", yaw=0, pitch=4,
                face=KV.face_of("look_up", look=(0, .9), blink=blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3306,)))))

# ---------------------------------------------------------------- 34: he just smiles, slow and warm
S34_CAM = dict(h=D_ + 2.0, dist=R_ + 1.8, f=1000, look=(0, D_ - 1.0, None), cy=520)
def shot34(c, f, st):
    cm, pl, dress = rim_plate(.8, 34, cam_kw=S34_CAM)    # the push: the smile is the frame
    b = blend_to(st, "frog2", "smile_warm")
    warm = (b is not None and b >= .5) if st.get("beats") else f >= S34_SMILE
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        KV.draw(c, 540, 1870 + breath(f, 2, 100), 780, "frog2", pose="sit", yaw=6, pitch=8,
                face=KV.face_of("calm_smile" if warm else "calm", look=(0, .1), blink=blink_on(st, "frog2")))

# ---------------------------------------------------------------- 35: to his ears: the hand to the eardrum, he is deaf
def _ear_hand(c, inf, side, lift):
    """the near hand raised to the eardrum: a green inked arm and the orange toe pads on the drum"""
    hx, hy = inf["head"]; hr = inf["head_r"]
    ex, ey = hx + side * hr * .55, hy + hr * .05                 # the eardrum, behind the eye
    sx, sy = hx + side * hr * .55, hy + hr * 1.35
    ex += side * hr * .12
    tx, ty = sx + (ex - sx) * lift, sy + (ey + hr * .02 - sy) * lift
    arm = skia.Path(); arm.moveTo(sx, sy); arm.quadTo(sx + side * hr * .45, (sy + ty) / 2, tx, ty)
    c.drawPath(arm, F._stroke(INKC, hr * .42)); c.drawPath(arm, F._stroke("#4fb33c", hr * .32))
    for i in (-1, 0, 1):
        x = tx + i * hr * .14; y = ty - hr * .2 - (1 - abs(i)) * hr * .06
        c.drawLine(tx, ty, x, y, F._stroke(INKC, hr * .12)); c.drawLine(tx, ty, x, y, F._stroke("#ff8f2e", hr * .07))
        c.drawCircle(x, y, hr * .08, F._fill(INKC)); c.drawCircle(x, y, hr * .06, F._fill("#ff8f2e"))

def shot35(c, f, st):
    cm, pl, dress = rim_plate(.6, 35)
    touch = swapped(st, "frog2", "foot_to_ear", S35_FOOT, f)
    lift = max(prog(f, S35_FOOT - 10, 10), 1.0 if touch else 0.0)
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        shade_oval(c, 540, 1730, 520, 66, 120)
        sp = KV.draw(c, 540, 1730 + breath(f, 2, 100), 620, "frog2", pose="sit", yaw=-62, pitch=4,
                     face=KV.face_of("calm_smile", look=(-.6, .1), blink=blink_on(st, "frog2")))
        if lift > .05: _ear_hand(c, sp.at(540, 1730), 1, lift)

# ---------------------------------------------------------------- 36: he was deaf: the slow head shake; C3 wonders behind
def shot36(c, f, st):
    cm, pl, dress = rim_plate(.3, 36)
    on = swapped(st, "frog2", "head_shake_warm", S36_SHAKE, f)
    yw = chan(st, "frog2", "head.yaw", None)
    if yw is None:
        k = (f - S36_SHAKE) // 10; yw = {0: -1, 1: 1, 2: -1}.get(k, 0) if on else 0
    won = swapped(st, "c3", "wonder", S36_SHAKE + 20, f)
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        KV.on_rim_outside(c, cm, -.3, "c3", KV.face_of("pity" if not won else "wide", look=(-.4, -.4)), look_in=False)
        shade_oval(c, 560, 1730, 520, 66, 120)
        KV.draw(c, 560, 1730 + breath(f, 2, 90), 600, "frog2", pose="sit", yaw=14 * yw, pitch=4,
                face=KV.face_of("calm_smile", look=(0, -.2), blink=blink_on(st, "frog2")))


# ============================================================================================== SHOT 37: the memory from the pit floor (gold, pit_v6 frame 2)
S37_BLINK, S38_SMILE = 3698, 3769
def _s37_crowd(jaw):
    mem = []
    for kind, x, face in (("c5", 205, "shout"), ("c3", 370, "jeer"), ("c1", 540, "shout"), ("c4", 710, "jeer"), ("c6", 875, "shout")):
        mem.append(dict(kind=kind, x=x, face=KV.face_of(face, look=(0, -.9), open=jaw), sac=1.2 if kind == "c1" else 0, up=1))
    return mem

def shaft37(c, t):
    """the gold shaft sliding across the lit wall below the opening: a sharp-edged flat warm band (never over the frog)"""
    if t <= 0 or t >= 1: return
    x = -300 + 1500 * t
    band = skia.Path(); band.moveTo(x - 60, 720); band.lineTo(x + 170, 720); band.lineTo(x - 40, 1700); band.lineTo(x - 300, 1700); band.close()
    a = .26 * math.sin(math.pi * t) ** .5
    c.drawPath(band, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color=skia.Color4f(1, .82, .48, a)))

def shot37(c, f, st):
    cm = KV.cam_lookup(); pl = KV.pit_plate(cm, 13)
    li = (st.get("light") or {}).get("shaft")
    t = float(li) if li is not None else prog(f, 3695, 40)
    shut = blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (S37_BLINK,)))
    jaw = .7 if (f // 10) % 2 == 0 else .3
    with cam(c, st):
        pl.draw_back(c)
        KV.crowd(c, pl, _s37_crowd(jaw))
        KV.draw(c, 600, 1290 + breath(f, 1.5, 100), 430, "frog2", pose="sit", yaw=-18, pitch=-14,
                face=KV.face_of("happy", look=(-.1, 1.0), blink=shut))


# ============================================================================================== SHOT 38: from the rim, straight down on him: the shine
def floor_lift38(c, cm):
    """lift the dark floor to a dusky violet-brown and put the warm gold bounce on the mud and the puddle (under the frog only)"""
    fx, fy = cm.P((.3, 0, .5))
    g = skia.GradientShader.MakeRadial((fx, fy), 820, [skia.Color4f(.22, .13, .19, 1), skia.Color4f(.20, .12, .17, 1), skia.Color4f(.2, .12, .17, 0)], [0, .55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g, BlendMode=skia.BlendMode.kScreen))
    px, py = cm.P((KV.PUDDLE[0], 0, KV.PUDDLE[1]))
    for r, a in ((820, .16), (480, .18), (240, .22)):
        g = skia.GradientShader.MakeRadial((px, py), r, [skia.Color4f(1, .78, .42, a), skia.Color4f(1, .7, .4, 0)])
        c.drawCircle(px, py, r, skia.Paint(AntiAlias=True, Shader=g, BlendMode=skia.BlendMode.kScreen))

def shot38(c, f, st):
    cm = KV.cam_topdown(f=3000, target=(.3, 0, .5)); pl = KV.pit_plate(cm, 13)
    b = blend_to(st, "frog2", "smile_shine")
    sm = (b if b is not None and st.get("beats") else prog(f, S38_SMILE, 12))
    sh = chan(st, "frog2", "shine", None)
    sh = sh if sh is not None else prog(f, 3777, 10)
    shut = blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3794,)))
    with cam(c, st):
        pl.draw_back(c)
        floor_lift38(c, cm)
        sp, x, y = KV.on_floor(c, cm, .3, .5, "frog2", KV.face_of("happy" if sm >= .5 else "calm_smile", look=(0, .9), blink=shut), k=KV.FROG_K * 2.0)
        if sp is not None and sm >= .5 and not shut and sh > 0:
            for (ex, ey), er in sp.at(x, y)["eyes"]:
                c.drawCircle(ex - er * .3, ey - er * .34, er * (.14 + .14 * sh), F._fill("#ffffff"))
                c.drawCircle(ex + er * .22, ey + er * .16, er * (.05 + .06 * sh), F._fill("#fff6e0"))
        pl.draw_front(c)


# ============================================================================================== SHOTS 42-47: the moral, people, in the same pit at person scale
S42_LEAN = dict(man=4149, woman=4184, grey=4188)
PEOPLE_X = dict(woman=330, man=545, grey=770)

def _rim_person(who, cm):
    """a person leaning over the far rim (the U of the opening), drawn big at person scale, clipped later to the sky"""
    x = PEOPLE_X[who]
    rx, ry = KV._rim_screen(cm, True); y = float(np.interp(x, rx, ry))
    hd = dict(man=who_(MAN, yaw=4, pitch=-14, eyes="down", brows="flat", mouth="smirk"),
              woman=who_(WOMAN, yaw=14, pitch=-12, eyes="down", brows="sad", mouth="frown"),
              grey=who_(GREY, yaw=-14, pitch=-12, eyes="half", brows="flat", mouth="flat"))[who]
    bd = dict(man=MAN_BODY, woman=WOMAN_BODY, grey=GREY_BODY)[who]
    sc = .78
    def fn(c):
        person(c, x, y - 120 * sc, sc, head=hd, body=bd, legs=(None, None),
               arms=[dict(pts=darm(-1, (-150, 230), (-175, 150)), hand="open"), dict(pts=darm(1, (150, 230), (175, 150)), hand="open")])
    return person_img(fn, light=(0, -1), rim="#ffd8b0", ink_px=7, rim_px=5, grad=.24)

def _climber42(blink):
    def fn(c):
        person(c, 700, 1080, 2.05, head_rot=-3, head=who_(CLIMBER, yaw=-10, pitch=-14, eyes="closed" if blink else "up", brows="sad", mouth="frown"),
               body=CL_BODY, arms=[dict(pts=darm(-1, (-170, 330), (-150, 470)), hand="open"), dict(pts=darm(1, (170, 330), (150, 470)), hand="open")])
    return person_img(fn, light=(0, -1), rim="#ffd8b0")

def shot42(c, f, st):
    cm = KV.cam_lookup(); pl = KV.pit_plate(cm, 4, bridge=False)
    with cam(c, st):
        pl.draw_back(c)
        c.saveLayer()
        for who in ("woman", "grey", "man"):
            t = chan(st, who, "lean", None) if st.get("beats") else None
            if t is None: t = prog(f, S42_LEAN[who], 12)
            t = ease_io(t)
            if t <= 0: continue
            blit(c, memo(("p42", who), lambda w=who: _rim_person(w, cm)), dy=(1 - t) * 420)
        c.drawImage(pl.skymask, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn))
        c.restore()
        pl.draw_front(c)
        bl = blink_on(st, "climber") or (not st.get("beats") and blink_at(f, (4163, 4228)))
        blit(c, memo(("cl42", bl), lambda: _climber42(bl)), dy=breath(f, 2.5, 110))


# ---------------------------------------------------------------- 43: the man at the rim, chin on his crossed arms ('too deep')
S43_DEEP = 4322
def _s43_lip_y(cm):
    rx, ry = KV._rim_screen(cm, True); return float(np.interp(540, rx, ry))

def _man43(cm, mouth, eyes):
    ly = _s43_lip_y(cm)
    hd = who_(MAN, yaw=22, pitch=-8, eyes=eyes, brows="flat", mouth=mouth)
    hy = ly - 290
    def body(c): person(c, 520, hy, 1.95, head=hd, body=MAN_BODY, arms=[], legs=(None, None))
    def arms(c):
        person(c, 520, hy, 1.95, head=hd, body=MAN_BODY, body_on=False,
               arms=[dict(pts=darm(-1, (-190, 150), (70, 112)), hand="fist", under=True), dict(pts=darm(1, (190, 165), (-70, 125)), hand="fist", under=True)])
    L = dict(light=(.2, -1), rim="#ffe0c0")
    return person_img(body, **L), person_img(arms, **L)

def shot43(c, f, st):
    cm = KV.cam_under_lip(th=0); pl = KV.pit_plate(cm, 4, bridge=False)
    m = actor(st, "man").get("mouth")
    if not st.get("beats"): m = "talk" if (4265 <= f < 4330 and (f // 8) % 2 == 0) else None
    late = f >= S43_DEEP
    mouth = "open" if m in ("talk", "open") else "o" if m == "o" else ("smirk" if late else "flat")
    lids = chan(st, "man", "lids", 0.0) or 0.0
    eyes = "closed" if (lids > .5 or blink_on(st, "man")) else "half"
    body, arms = memo(("m43", mouth, eyes), lambda: _man43(cm, mouth, eyes))
    with cam(c, st):
        pl.draw_back(c)
        c.saveLayer(); blit(c, body); c.drawImage(pl.skymask, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.restore()
        pl.draw_front(c)
        blit(c, arms)


# ---------------------------------------------------------------- 44: the woman near (pity), the grey man across the opening (eyes shut, the shake)
S44_SHAKE = 4422
S44_CAM = dict(th=math.pi + .5, h=D_ + 1.2, dist=R_ + 1.0, f=800, look=(None, D_ + .4, None))

def _grey44(cm, yaw):
    def fn(c):
        c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 860))
        person(c, 800, 560, 1.15, head=who_(GREY, yaw=yaw, pitch=4, eyes="closed", brows="flat", mouth="flat"), body=GREY_BODY, legs=(None, None),
               arms=[dict(pts=darm(-1, (-90, 300), (-40, 420)), hand="fist"), dict(pts=darm(1, (90, 300), (40, 420)), hand="fist")])
    return person_img(fn, light=(.25, -1), rim="#ffe0c0", ink_px=8, rim_px=5)

def _grey_bank():
    """a moss bank on the far turf hiding the grey man's hips (chest-up, never the whole bean)"""
    return snap(lambda c: bank(c, [(560, 860), (650, 790), (800, 770), (960, 780), (1140, 800)], col="#7a8a3a", shade="#5a6a2e", seed=441, base=930))

def _woman44(mouth, eyes):
    def fn(c):
        person(c, 320, 1000, 2.15, head_rot=14, head=who_(WOMAN, yaw=24, pitch=10, eyes=eyes, brows="sad", mouth=mouth),
               body=WOMAN_BODY, arms=[dict(pts=darm(-1, (-140, 330), (-20, 300)), hand="open"), dict(pts=darm(1, (150, 360), (120, 480)), hand="open")])
    return person_img(fn, light=(.25, -1), rim="#ffe0c0")

def shot44(c, f, st):
    cm = KV.cam_rim_outside(**S44_CAM); pl = KV.pit_plate(cm, 5)
    dress = memo(("dress", 44), lambda: snap(lambda c: turf_dress(c, 1100, seed=44)))
    shake = swapped(st, "grey", "shake_head", S44_SHAKE, f)
    yw = 0.0
    if shake:
        yw = chan(st, "grey", "head.yaw", None)
        if yw is None:
            k = (f - S44_SHAKE) // 12; yw = (-1, 1, -1, 0)[k] if 0 <= k < 4 else 0
    gyaw = -50 if yw < -.4 else 2 if yw > .4 else -26
    m = actor(st, "woman").get("mouth")
    mouth = "open" if m in ("talk", "open") else "o" if m == "o" else "frown"
    eyes = "closed" if (blink_on(st, "woman") and mouth == "frown") else "dot"
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c); blit(c, dress)
        blit(c, memo(("g44", gyaw), lambda: _grey44(cm, gyaw)), dy=breath(f, 1.5, 120))
        blit(c, memo("bank44", _grey_bank))
        blit(c, memo(("w44", mouth, eyes), lambda: _woman44(mouth, eyes)), dy=breath(f, 2.0, 100, 1.0))


# ---------------------------------------------------------------- 45: profile at the wall: eyes off the voices, to the wall, hands on it
S45_EYES, S45_HANDS = 4512, 4579
S45_CAM = dict(x=0.6, back=-0.4, yaw=-60, tilt=24, f=800)

def _heads45(cm, mouths):
    rx, ry = KV._rim_screen(cm, True)
    def fn(c):
        for i, (base, body, x, yaw) in enumerate(((MAN, MAN_BODY, 200, 10), (WOMAN, WOMAN_BODY, 330, -6), (GREY, GREY_BODY, 450, -14))):
            y = float(np.interp(x, rx, ry))
            person(c, x, y - 40, .42, head=who_(base, yaw=yaw, pitch=-20, eyes="down", brows="flat", mouth=("open", "flat")[(i + mouths) % 2]),
                   body=body, legs=(None, None))
    return person_img(fn, light=(-.4, -1), rim="#ffd8b0", ink_px=6, rim_px=4)

def _climber45(pose, blink):
    yaw, pitch, eyes, brows = {"up": (-40, -18, "up", "sad"), "wall": (-42, 4, "dot", "angry"), "hands": (-44, 6, "dot", "angry")}[pose]
    mouth = {"up": "frown", "wall": "flat", "hands": "smirk"}[pose]
    if blink: eyes = "closed"
    if pose == "hands":
        arms = [dict(pts=darm(-1, (-140, 200), (-150, 150)), hand="open"), dict(pts=darm(1, (-60, 330), (-150, 290)), hand="open")]
    else:
        arms = [dict(pts=darm(-1, (-80, 330), (-40, 470)), hand="fist"), dict(pts=darm(1, (60, 340), (-30, 480)), hand="fist")]
    def fn(c):
        person(c, 760, 840, 2.3, head=who_(CLIMBER, yaw=yaw, pitch=pitch, eyes=eyes, brows=brows, mouth=mouth), body=CL_BODY, arms=arms, legs=(None, None))
    return person_img(fn, light=(-.4, -1), rim="#ffd8a8")

def shot45(c, f, st):
    cm = KV.cam_floor(**S45_CAM); pl = KV.pit_plate(cm, 5, bridge=False)
    key = "up"
    if swapped(st, "climber", "eyes_to_wall", S45_EYES, f, others=("hands_on_wall",)): key = "wall"
    if swapped(st, "climber", "hands_on_wall", S45_HANDS, f): key = "hands"
    bl = blink_on(st, "climber")
    talk = int((f // 8) % 2 == 1 and (key != "hands" or f < S45_HANDS + 24))
    with cam(c, st):
        pl.draw_back(c)
        c.saveLayer(); blit(c, memo(("h45", talk), lambda: _heads45(cm, talk)))
        c.drawImage(pl.skymask, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.restore()
        pl.draw_front(c)
        blit(c, memo(("c45", key, bl), lambda: _climber45(key, bl)), dy=breath(f, 2.5, 120))


# ---------------------------------------------------------------- 46: the climb, from the rim straight down the wall; the sunrise line slides down
S46_CLIMB, S46_LINE = 4665, 4723
S46_CAMP = ((0, D_ + 1.2, 1.9), (0, 3.5, 3.0), 950)
S46_HEAD = (540, 760, 2.3)
S46_POSE = {1: dict(grip=(-1, (-215, 40), (-190, -185)), rest=(1, (215, 250), (235, 140)), yaw=6),
            2: dict(grip=(1, (215, 40), (190, -185)), rest=(-1, (-215, 250), (-235, 140)), yaw=-6)}

def _s46_hand_px(side, wrist):
    hx, hy, s_ = S46_HEAD
    sx, sy = (-62 if side < 0 else 62), 138
    return hx + s_ * (sx + .8 * (wrist[0] - sx)), hy + s_ * (sy + .8 * (wrist[1] - sy))

def _s46_fig(hold):
    P = S46_POSE[hold]; hx, hy, s_ = S46_HEAD
    gs, ge, gw = P["grip"]; rs, re_, rw = P["rest"]
    gx, gy = _s46_hand_px(gs, gw); rx, ry = _s46_hand_px(rs, rw)
    arms = sorted([(gs, dict(pts=darm(gs, ge, gw), hand="fist")), (rs, dict(pts=darm(rs, re_, rw), hand="open"))])
    def under(c):
        F.stone_cel(c, rx + (40 if rx > 540 else -40), ry + 80, 150, 84, col="#a89888", seed=46 + hold)
        F.root_cel(c, [(gx - 360, gy - 10), (gx - 140, gy - 30), (gx + 140, gy - 20), (gx + 380, gy + 10)], w=30, seed=12 + hold, twigs=2)
    def fn(c):
        person(c, hx, hy, s_, head=who_(CLIMBER, yaw=P["yaw"], pitch=-22, eyes="up", brows="angry", mouth="grit"),
               body=dict(CL_BODY), arms=[a for _, a in arms], legs=(None, None))
    def over(c):
        F.root_cel(c, [(gx - 95, gy - 12), (gx, gy - 26), (gx + 95, gy - 14)], w=30, seed=12 + hold, twigs=0)
        p = F._smooth([(-60, 1560), (200, 1500), (540, 1530), (880, 1490), (1140, 1540), (1140, H + 60), (-60, H + 60)], True, k=.14)
        F.inked(c, p, "#5a3a2a", F.SET_W + 1)
        F.soil_marks(c, p, 0, 1500, W, H, "#4a3024", n=60, seed=46, s=1.3)
        for i, (x, y, r) in enumerate(((180, 1600, 52), (760, 1620, 60), (980, 1820, 48), (420, 1830, 40))):
            F.stone_cel(c, x, y, r, r * .66, col="#a09488", seed=i + 90)
    return snap(under), person_img(fn, light=(0, -1), rim="#ffd8a8"), snap(over)

def _lit_copy(imgs):
    """the warm sunrise version of the figure and holds: a gentle warm lift (never an orange wash)"""
    out = []
    for im in imgs:
        a = im.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).astype(np.float32) / 255
        rgb = np.clip(a[..., :3] * np.array([1.08, 1.02, .9], np.float32) + np.array([.07, .04, 0], np.float32), 0, 1)
        out.append(np_img(rgb, a[..., 3]))
    return out

def shot46(c, f, st):
    pos, tgt, fl = S46_CAMP
    cm = KV.cam(pos, tgt, fl); pl = KV.pit_plate(cm, 6, bridge=False)
    up = swapped(st, "climber", "climb_2", S46_CLIMB, f)
    hold = 2 if up else 1
    li = (st.get("light") or {}).get("sunline")
    t = float(li) if (li is not None and st.get("beats")) else prog(f, S46_LINE, 16)
    dy = float(actor(st, "climber").get("dy") or 0.0)
    imgs = memo(("f46", hold), lambda: _s46_fig(hold))
    with cam(c, st):
        pl.draw_back(c); pl.draw_front(c)
        blit(c, imgs[0]); blit(c, imgs[1], dy=dy); blit(c, imgs[2])
        if t > 0 and up:
            y = -60 + t * 1060
            lit_imgs = memo(("f46lit", hold), lambda: _lit_copy(imgs))
            c.save(); c.clipRect(skia.Rect(0, -100, W, y))
            c.drawRect(skia.Rect(0, -100, W, y), skia.Paint(BlendMode=skia.BlendMode.kScreen, Color=skia.Color4f(1, .8, .45, .16)))
            blit(c, lit_imgs[1], dy=dy); c.restore()
            c.drawLine(-20, y, W + 20, y, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .86, .56, .6), StrokeWidth=4))


# ---------------------------------------------------------------- 47: she climbs out into the sunrise; frog 2 sits small and still on the rim
S47_PIT = (470, 1230, 760)

def _s47_plate():
    return snap(lambda c: KV.forest_floor(c, 10, horizon=860, sun_xy=(260, 420), seed=47, pit_at=S47_PIT,
                                          clouds=((700, 180, 280, 5), (300, 110, 220, 6))))

def _s47_front(plate):
    """the near lip: the plate itself below the pit's centre line, outside the hole (she rises from behind it)"""
    px, py, pw = S47_PIT
    def fn(c):
        p = skia.Path().addRect(skia.Rect.MakeLTRB(-10, py, W + 10, H + 10))
        hole = skia.Path().addOval(skia.Rect.MakeLTRB(px - pw / 2, py - pw * .16, px + pw / 2, py + pw * .16))
        p = skia.Op(p, hole, skia.PathOp.kDifference_PathOp)
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawImage(plate, 0, 0); c.restore()
        hl = skia.Path(); hl.addArc(skia.Rect.MakeLTRB(px - pw / 2, py - pw * .16, px + pw / 2, py + pw * .16), 0, 180)
        c.drawPath(hl, F._stroke(INKC, 6))
        turf_dress(c, py + 140, seed=47, n=10, stones=2)
    return snap(fn)

def _s47_fig(up):
    px, py, pw = S47_PIT
    if up:
        hx, hy, s_ = 470, 720, 1.8
        arms = [dict(pts=darm(-1, (-170, 300), (-210, 450)), hand="open"), dict(pts=darm(1, (170, 300), (210, 450)), hand="open")]
        hd = who_(CLIMBER, yaw=14, pitch=4, eyes="happy", brows="flat", mouth="smile")
    else:
        hx, hy, s_ = 470, py - 250, 1.8
        arms = [dict(pts=darm(-1, (-250, 110), (-90, 95)), hand="open"), dict(pts=darm(1, (250, 110), (90, 95)), hand="open")]
        hd = who_(CLIMBER, yaw=14, pitch=0, eyes="wide", brows="up", mouth="o")
    def body(c): person(c, hx, hy, s_, head=hd, body=CL_BODY, arms=[], legs=(None, None))
    def fore(c):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-10, -10, W + 10, py + 40))
        person(c, hx, hy, s_, head=hd, body=CL_BODY, arms=arms, body_on=False)
        c.restore()
    L = dict(light=(-.6, -.8), rim="#ffd8a0")
    return person_img(body, **L), person_img(fore, **L)

def shot47(c, f, st):
    KV.set_time(10)
    plate = memo("s47plate", _s47_plate); front = memo("s47front", lambda: _s47_front(plate))
    up = swapped(st, "climber", "rise_out", 4841, f)
    dy = float(actor(st, "climber").get("dy") or 0.0)
    lids = chan(st, "frog2", "lids", None)
    if lids is None: lids = math.sin(math.pi * min(1, max(0, (f - 4861) / 14.0))) if 4861 <= f < 4875 else 0.0
    body, fore = memo(("c47", up), lambda: _s47_fig(up))
    with cam(c, st):
        blit(c, plate)
        blit(c, body, dy=dy)
        blit(c, front)
        blit(c, fore, dy=dy)
        shade_oval(c, 905, 1262, 95, 16, 120)
        KV.draw(c, 905, 1260, 120, "frog2", pose="sit", yaw=-34, pitch=8, face=KV.face_of("calm_smile", look=(-.6, .2), lid=max(.0, min(1.0, lids))))


SHOTS = {1: shot1, 2: shot2, 3: shot3, 30: shot30, 31: shot31, 32: shot32, 33: shot33, 34: shot34, 35: shot35, 36: shot36, 37: shot37, 38: shot38,
         42: shot42, 43: shot43, 44: shot44, 45: shot45, 46: shot46, 47: shot47}
