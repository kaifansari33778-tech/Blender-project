"""shots_C.py v3 - Artist C: two_frogs shots 1-3 (the fall in the forest), 30-38 (the rim after the escape, the reveal, the memory),
42-47 (the moral with people at dawn), redrawn in the APPROVED HOUSE LOOK (video/two_frogs/LOOK_FIX.md, lookdev/a..d):
thick warm ink on every shape, flat cel colour with one soft gradient and one core shadow, SHARP (no blur, no haze, no glow over
figures), outlined clouds, illustrated sets. The cel set kit and the restyled frogs are Artist A's (build/frogs_cast.py, read only);
people are doodle.person + figure_light, chest-up and big.

Every drawing (state) of a shot is drawn once (cel layers composed back to front) and kept in build/cache_C/. Per frame a shot only
places kept images inside the camera (scenelib.camera + a slow drift). Swaps follow beats_full.json: drawing -> drawing_b with
blend (blend >= .5: drawing_b is on screen); without a beats entry, the shot list's beat frames. The v2 file is work/C/shots_C_v2.py."""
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


# ============================================================================================== SHOTS 30-36: the rim after the escape, the sun has set
# the story sun sinks shot by shot: 30 the last rose afterglow at the horizon -> 36 violet-blue dusk
DUSK_RIM = "#ffc0a8"
S30_DEF, S31_C6, S32_LEAN, S33_LEAN = 3020, 3151, 3233, 3294
S34_SMILE, S35_FOOT, S36_SHAKE = 3400, 3497, 3597

def rim_place(c, t, horizon, seed, clouds, glow=None, ground=("#4f8a3c", "#8aa868"), tufts=16, stones=5):
    """the rim at dusk: sky (outlined clouds), the far hills and treeline, the mossy-grass ledge with tufts and stones"""
    set_light(.15, -1.0)
    sky(c, sky_dusk(t), horizon + 40, clouds=clouds, glow=glow)
    far_land(c, horizon, hills=F._mixh("#a88aa8", "#7c74a4", t), trees=F._mixh("#56706a", "#4a5a70", t), seed=seed)
    meadow(c, horizon + 30, near=ground[0], far=ground[1], seed=seed, tufts=tufts, stones=stones)

def rim_front(seed=1, left=True, right=True, band=True):
    """the near foreground over everything (frame-edge leaf sprays, a near grass band): depth by overlap, never by blur"""
    def fn(c):
        if left: F.leaves_cel(c, -40, 1980, 1.5, -58, "#2f6a2c", n=5, seed=seed)
        if right: F.leaves_cel(c, 1120, 1990, 1.4, -126, "#3a7a30", n=5, seed=seed + 4)
        if band: F.grass_band(c, 1910, s=1.7, col="#4f9a3a", seed=seed + 9, step=60)
    return draw(fn)

def pit_mouth(c, cx, cy, rx, ry, seed=7):
    """the pit's mouth seen from the rim: an outlined hole with strata bands down its far wall, cool and deep but never black"""
    hole = F._smooth([(cx + rx * math.cos(a) * (1 + .05 * math.sin(3 * a + seed)), cy + ry * math.sin(a)) for a in np.linspace(0, 6.283, 25)[:-1]], True, k=.17)
    c.save(); c.clipPath(hole, doAntiAlias=True)
    bands = ["#9a7458", "#86685c", "#706070", "#5a5a78", "#4a5272"]
    for i, col in enumerate(bands):
        y0 = cy - ry + i * ry * .42
        p = F._smooth([(cx - rx * 1.2, y0)] + [(cx + rx * (-1 + 2 * k / 8), y0 + 12 * math.sin(k * 1.3 + i)) for k in range(9)] + [(cx + rx * 1.2, y0), (cx + rx * 1.2, cy + ry * 2), (cx - rx * 1.2, cy + ry * 2)], True, k=.12)
        F.inked(c, p, col, 3.5, grad=0)
    r = random.Random(seed)
    for i in range(5):
        x0 = cx + r.uniform(-.7, .7) * rx; y0 = cy - ry * .9
        F.root_cel(c, [(x0, y0), (x0 + r.uniform(-20, 20), y0 + 50), (x0 + r.uniform(-30, 30), y0 + 110)], w=8, seed=i, lw=3.5, twigs=1)
    c.restore()
    c.drawPath(hole, F._stroke(INKC, F.SET_W + 1))
    lip = [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(math.pi * 1.05, math.pi * 1.95, 9)]
    for i, (x, y) in enumerate(lip): F.tuft_cel(c, x, y + 6, 1.0, "#6ab040", seed=seed * 5 + i, n=5)

# ---------------------------------------------------------------- 30: the row deflates on the same frame
def _s30_build(deflated=False):
    bg = draw(lambda c: rim_place(c, 0.0, 600, 30, [(230, 260, .8), (820, 190, .6)], glow=(860, 640, 46, "#ffd8b8", .8)))
    row = []
    spec = (("c5", 150, 470, 118, -8), ("c3", 290, 490, 140, 0), ("c4", 440, 500, 190, 0))
    for kind, x, y, hp, _ in spec:
        lift = 26 if (kind == "c4" and not deflated) else 0
        face = FACE("deflated") if deflated else FACE("blank", look=(.4, 0))
        q = frog(kind, 62, 6, x, y - lift, hp, face, sac=0.0 if deflated else (1.25 if kind == "c4" else .8), rim=DUSK_RIM)
        row.append(q)
    c1 = frog("c1", 48, 4, 520, 720, 400, FACE("deflated") if deflated else FACE("blank", look=(.5, 0), lid=.35),
              sac=0.0 if deflated else 1.0, sac_empty=deflated, rim=DUSK_RIM)
    hx, hy = c1.info["head"]
    c2 = frog("c2", 40, 4, hx - 10, hy - 150, 150, FACE("speak", open=.5) if deflated else FACE("blank", look=(.4, 0)), rim=DUSK_RIM)
    sh = shadows_of(*row, c1)
    return {"full": [bg, sh] + row + [c1, c2, rim_front(30)]}

def _s30_states():
    return cel_states("s30v3", _s30_build, [(dict(), {"ball": "full"}), (dict(deflated=True), {"def": "full"})],
                      deps=(_s30_build, rim_front, rim_place, meadow, far_land, frog, feet_shadows, sky_dusk), v=1)

def shot30(c, f, st):
    S = _s30_states()
    d = swapped(st, "crowd", "deflate", S30_DEF, f) or swapped(st, "c1", "empty_bag", S30_DEF, f)
    with cam(c, st, r=20):
        C.put(c, S["def" if d else "ball"], dy=0 if d else breath(f, 1.5, 70))

# ---------------------------------------------------------------- 31: nobody waves back; the latecomer's double take
S31_F2 = (700, 960, 470)
def _s31_build(c6=None):
    bg = draw(lambda c: (rim_place(c, .25, 560, 31, [(260, 240, .75), (780, 150, .5)], glow=(160, 600, 40, "#ffd0c0", .55)),
                         pit_mouth(c, 250, 1640, 430, 190, seed=31)))
    c1 = frog("c1", 38, 6, 250, 760, 300, FACE("gasp", open=.4, look=(.5, 0)), sac_empty=True, rim=DUSK_RIM)
    x, y, hp = S31_F2
    f2 = frog("frog2", -30, 6, x, y, hp, FACE("smile", lid=.22, corners=1.8, grin=.12, look=(-.4, 0)), rim=DUSK_RIM)
    parts = {}
    q = None
    if c6 == "hop":
        q = frog("c6", -50, 6, 480, 560, 170, FACE("wide"), pose="leap", rim=DUSK_RIM)
        parts["c6"] = [q]
    elif c6 is not None:
        hd, fc = {"pit": ((-10, 26, 0), FACE("wide", look=(0, -.9))), "frog": ((40, 4, 0), FACE("wide", look=(.8, 0), open=.3))}[c6]
        q = frog("c6", -10, 6, 480, 560, 170, fc, head=hd, rim=DUSK_RIM)
    sh = shadows_of(c1, f2, q if c6 not in (None, "hop") else None)
    parts["full"] = [bg, sh, c1] + ([q] if (q is not None and c6 != "hop") else []) + [f2, rim_front(31, left=False)]
    return parts

def _s31_states():
    jobs = [(dict(), {"rest": "full"}), (dict(c6="hop"), {"c6hop": "c6"}),
            (dict(c6="pit"), {"rest_pit": "full"}), (dict(c6="frog"), {"rest_frog": "full"})]
    return cel_states("s31v3", _s31_build, jobs, deps=(_s31_build, rim_front, rim_place, pit_mouth, meadow, frog, feet_shadows), v=1)

def shot31(c, f, st):
    S = _s31_states()
    d6 = cur(st, "c6") or ("hop_in" if f < 3107 else "double_take_f2" if 3151 <= f < 3161 else "double_take")
    a6 = (st.get("actors") or {}).get("c6") or {}
    with cam(c, st, r=20):
        if d6 == "hop_in":
            C.put(c, S["rest"], dy=breath(f, 1.5, 80))
            C.put(c, S["c6hop"], dx=float(a6.get("dx") or -320), dy=float(a6.get("dy") or -80))
        else:
            C.put(c, S["rest_frog" if d6 == "double_take_f2" else "rest_pit"], dy=breath(f, 1.5, 80))

# ---------------------------------------------------------------- 32: the top comment just asks
def _s32_build(lean=False, blink=False):
    bg = draw(lambda c: rim_place(c, .4, 640, 32, [(300, 230, .8), (860, 330, .5)]))
    face = FACE("closed") if blink else FACE("curious", lid=0.0, open=.2, look=(.5, .1), brow=-18)
    c1 = frog("c1", -34, 14, 480 + (30 if lean else 0), 760 + (12 if lean else 0), 560, face, head=(-10, 8 if lean else 0, 0),
              sac_empty=True, rim=DUSK_RIM)
    return {"full": [bg, shadows_of(c1), c1, rim_front(32)]}

def _s32_states():
    return cel_states("s32v3", _s32_build, [(dict(), {"rest": "full"}), (dict(lean=True), {"lean": "full"}), (dict(blink=True), {"blink": "full"})],
                      deps=(_s32_build, rim_front, rim_place, meadow, frog, feet_shadows), v=1)

def shot32(c, f, st):
    S = _s32_states()
    lean = swapped(st, "c1", "lean_in", S32_LEAN, f)
    key = "lean" if lean else "rest"
    if not lean and blink_on(st, "c1"): key = "blink"
    with cam(c, st, r=20):
        C.put(c, S[key])

# ---------------------------------------------------------------- 33: the faces lean in over the bank; he looks up, calm
S33_BANK = 520
def _s33_build(blink=False):
    t = .5
    back = draw(lambda c: (set_light(.15, -1.0), sky(c, sky_dusk(t), 700, clouds=[(260, 200, .7), (820, 120, .5)])))
    crowd = []
    for kind, x, y, hp, vy in (("c3", 190, 420, 230, 22), ("c4", 950, 470, 250, -26), ("c1", 560, 400, 280, 0)):
        crowd.append(frog(kind, vy, -14, x, y, hp, FACE("curious", look=(0, -.6), lid=0), head=(0, 20, 0), sac_empty=(kind == "c1"), rim=DUSK_RIM))
    hx, hy = crowd[-1].info["head"]
    crowd.append(frog("c2", 0, -14, hx, hy - 120, 120, FACE("curious", look=(0, -.6)), head=(0, 20, 0), rim=DUSK_RIM))
    top = [(-60, S33_BANK + 10)] + [(x, S33_BANK + 18 * math.sin(x / 130 + .6)) for x in range(0, W + 1, 120)] + [(W + 60, S33_BANK + 10)]
    def front(c):
        set_light(.15, -1.0)
        bank(c, top, col="#6a9a48", shade="#4a7440", seed=33)
        meadow(c, 1000, near="#4f8a3c", far="#7aa060", seed=33, tufts=12, stones=4)
    fr = draw(front)
    f2 = frog("frog2", -24, 2, 500, 860, 520, FACE("closed") if blink else FACE("calm_up", look=(0, .9), lid=.1, corners=.8), head=(0, -6, 0), rim=DUSK_RIM)
    return {"back": [back], "crowd": crowd, "front": [fr, shadows_of(f2), f2, rim_front(33)]}

def _s33_states():
    jobs = [(dict(), {"back": "back", "crowd": "crowd", "front": "front"}), (dict(blink=True), {"front_b": "front"})]
    return cel_states("s33v3", _s33_build, jobs, deps=(_s33_build, rim_front, bank, meadow, frog, feet_shadows, sky_dusk), v=2)

def shot33(c, f, st):
    S = _s33_states()
    t = prog(f, 3290 if st.get("beats") else S33_LEAN, 12)
    shut = blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3306,)))
    with cam(c, st):
        C.put(c, S["back"])
        if t > 0: C.put(c, S["crowd"], dy=(1 - t) * 330)
        C.put(c, S["front_b" if shut else "front"], dy=breath(f, 1.5, 90) * 0)

# ---------------------------------------------------------------- 34: he just smiles, slow and warm
WARM = dict(lid=.2, corners=2.2, grin=.2, brow=-12, look=(0, -.1))
def _s34_build(face="calm", blink=False):
    bg = draw(lambda c: rim_place(c, .55, 900, 34, [(220, 260, .7), (860, 180, .55)], glow=(540, 760, 60, "#ffc8b0", .9)))
    fc = FACE("closed") if blink else (FACE("warm", **WARM) if face == "warm" else FACE("calm", look=(0, .1), lid=.2))
    f2 = frog("frog2", -12, 6, 540, 820, 600, fc, rim="#ffd0b8")
    if face == "warm" and not blink: happy_eyes(f2)
    return {"full": [bg, shadows_of(f2), f2, rim_front(34)]}

def _s34_states():
    jobs = [(dict(face="calm"), {"calm": "full"}), (dict(face="warm"), {"warm": "full"}), (dict(face="calm", blink=True), {"blink": "full"})]
    return cel_states("s34v3", _s34_build, jobs, deps=(_s34_build, rim_front, rim_place, frog, feet_shadows, happy_eyes), v=1)

def shot34(c, f, st):
    S = _s34_states()
    key = "warm" if swapped(st, "frog2", "smile_warm", S34_SMILE, f) else "calm"
    if key == "calm" and (blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3375,)))): key = "blink"
    with cam(c, st, r=20):
        C.put(c, S[key], dy=breath(f, 2.0, 80))

# ---------------------------------------------------------------- 35: the toe rests on the round, flat eardrum
def _s35_build(foot="lift"):
    bg = draw(lambda c: rim_place(c, .65, 940, 35, [(240, 300, .7), (840, 200, .5)], glow=(860, 820, 50, "#ffc8b0", .8)))
    j = {"lift": {"armL": dict(el=(1.45, .9, .9), wr=(1.2, 1.2, .35), hdir=(-.05, 1.0, .1))},
         "touch": {"armL": dict(el=(1.5, .95, .7), wr=(1.22, 1.45, .0), hdir=(-.05, 1.0, .3))}}[foot]
    fc = FACE("warm", lid=.18, look=(.3, .1), corners=2.2, grin=.16) if foot == "touch" else FACE("smile", lid=.1, look=(.3, .15), corners=1.4)
    f2 = frog("frog2", 64, 14, 500, 800, 600, fc, head=(0, -16, 0), joints=j, rim="#ffd0b8")
    flat_drum(f2)
    return {"full": [bg, shadows_of(f2), f2, rim_front(35, right=False)]}

def _s35_states():
    return cel_states("s35v3", _s35_build, [(dict(foot="lift"), {"lift": "full"}), (dict(foot="touch"), {"touch": "full"})],
                      deps=(_s35_build, rim_front, rim_place, frog, feet_shadows, flat_drum), v=1)

def shot35(c, f, st):
    S = _s35_states()
    key = "touch" if swapped(st, "frog2", "foot_to_tympanum", S35_FOOT, f) else "lift"
    with cam(c, st):
        C.put(c, S[key], dy=breath(f, 2.0, 84))

# ---------------------------------------------------------------- 36: he was deaf - the small warm shake; C3's pity turns to wonder
def _s36_build(hy=0, c3="pity"):
    def place(c):
        rim_place(c, .8, 720, 36, [(250, 230, .7), (800, 150, .5)], glow=(620, 680, 44, "#f0b8c0", .7))
        bank(c, [(560, 770), (680, 690), (820, 660), (960, 670), (1140, 700)], col="#74a454", shade="#5a8a48", seed=36, base=800)
    bg = draw(place)
    back = frog("c3", 24, 6, 830, 560, 170, FACE("pity", look=(-.3, -.3)) if c3 == "pity" else FACE("curious", look=(-.3, -.3), brow=-20),
                head=(0, 0, 16 if c3 == "pity" else 0), rim="#fff0d0")
    f2 = frog("frog2", 26, 20, 460, 860, 540, FACE("warm", look=(0, .5), lid=.2, corners=2.0, grin=.14), head=(hy, -14, 0), rim="#ffd0b8")
    return {"full": [bg, shadows_of(back), back, shadows_of(f2), f2, rim_front(36)]}

def _s36_states():
    jobs = [(dict(), {"rest": "full"}),
            (dict(c3="curious"), {"won": "full"}), (dict(hy=-14, c3="curious"), {"won_sl": "full"}), (dict(hy=14, c3="curious"), {"won_sr": "full"}),
            (dict(hy=-14), {"rest_sl": "full"}), (dict(hy=14), {"rest_sr": "full"})]
    return cel_states("s36v3", _s36_build, jobs, deps=(_s36_build, rim_front, rim_place, bank, frog, feet_shadows), v=1)

def shot36(c, f, st):
    S = _s36_states()
    on = swapped(st, "frog2", "head_shake_warm", S36_SHAKE, f)
    yw = chan(st, "frog2", "head.yaw", None)
    if yw is None:
        k = (f - S36_SHAKE) // 10; yw = {0: -1, 1: 1, 2: -1}.get(k, 0) if on else 0
    won = swapped(st, "c3", "wonder", S36_SHAKE + 20, f)
    key = ("won" if won else "rest") + ("_sl" if yw < -.4 else "_sr" if yw > .4 else "")
    with cam(c, st):
        C.put(c, S[key], dy=breath(f, 2.0, 84))


# ============================================================================================== SHOT 37: the memory from the pit floor (gold)
# the row on the rim shouting down (only the jaws move), frog 2 big at the lower right smiling up; a sharp gold shaft slides across the wall
S37_BLINK, S38_SMILE = 3698, 3769
S37_GEO = dict(cx=540, cy=330, rx=540, ry=215, floor_y=1480, sky=F.GOLD_SKY, sun=(830, 250, 40),
               clouds=[(300, 210, .5), (640, 330, .32)], puddle=None)

def ell_mask(cx, cy, rx, ry):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    return np.clip((1.0 - d) * min(rx, ry) * .5 + .5, 0, 1)

def rot_plane(pl, ang, cx, cy):
    M = cv2.getRotationMatrix2D((float(cx), float(cy)), ang, 1.0)
    pl.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    pl.a = cv2.warpAffine(pl.a.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    return pl, M

def rim_crowd(geo, spots, vp=-4, clip=.985):
    """frogs leaning in over the near rim of the opening, upright in the sky disc, feet behind the lip (A's lookdev c)"""
    cx, cy, rx, ry = geo["cx"], geo["cy"], geo["rx"], geo["ry"]
    em = ell_mask(cx, cy, rx * clip, ry * clip)
    out = []
    for k, ang, hp, face, sac, vy in spots:
        a = math.radians(ang); bx = cx + rx * math.cos(a); by = cy + ry * math.sin(a)
        pl = frog(k, vy, vp, bx, by - hp * 1.0, hp, face, sac=sac)
        pl, M = rot_plane(pl, (ang - 90) * .3, bx, by)
        tr = lambda p: (M[0, 0] * p[0] + M[0, 1] * p[1] + M[0, 2], M[1, 0] * p[0] + M[1, 1] * p[1] + M[1, 2])
        for key in ("mouth", "head"):
            if key in pl.info: pl.info[key] = tr(pl.info[key])
        pl.info["eyes"] = [tr(e) for e in pl.info.get("eyes", [])]
        pl.a = pl.a * em
        out.append(pl)
    return out

def shout_mouth(c, x, y, w, h, corners=.22, ink=INKC, lw=7):
    """A's clear shouting mouth: arched top lip with the corners down, a deep bowl, dark throat, pink tongue"""
    L = (x - w / 2, y + h * corners); R = (x + w / 2, y + h * corners)
    m = skia.Path(); m.moveTo(*L)
    m.cubicTo(x - w * .22, y - h * .2, x + w * .22, y - h * .2, *R)
    m.cubicTo(x + w * .4, y + h * .95, x + w * .2, y + h * 1.0, x, y + h * 1.0)
    m.cubicTo(x - w * .2, y + h * 1.0, x - w * .4, y + h * .95, *L); m.close()
    c.drawPath(m, F._fill("#5a1a26"))
    c.save(); c.clipPath(m, doAntiAlias=True)
    c.drawOval(skia.Rect.MakeLTRB(x - w * .32, y + h * .55, x + w * .3, y + h * 1.25), F._fill("#e66a7a"))
    c.drawPath(m, F._stroke("#2a0c14", lw * 2.2))
    c.restore()
    c.drawPath(m, F._stroke(ink, lw))

def sad_brows(c, info, col=INKC):
    E = sorted(zip(info["eyes"], info["eye_r"]), key=lambda e: e[0][0]); r = max(e[1] for e in E)
    for (ex, ey), s in ((E[0][0], -1), (E[1][0], 1)):
        inner = (ex - s * r * .7, ey - r * 1.3); outer = (ex + s * r * .9, ey - r * .85)
        p = skia.Path(); p.moveTo(*outer); p.quadTo((inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - r * .15, *inner)
        c.drawPath(p, F._stroke(col, max(5, r * .26)))

def _s37_build(jaw=.55, blink=False):
    set_light(.5, -1.0)
    g = S37_GEO
    bg = draw(lambda c: F.pit_up_cel(c, **g))
    jeer = lambda o, lx=0: FACE("shout", look=(lx, -1), open=o, corners=.95, lid=.3, tilt=10)
    spots = [("c3", 140, 150, FACE("shout", look=(0, -1), open=jaw * .6, down=.3), 0, 22),
             ("c4", 40, 140, jeer(jaw), 0, -22),
             ("c5", 124, 165, FACE("shout", look=(0, -1), open=jaw * .7, lid=1.0), 0, 16),
             ("c6", 58, 160, jeer(jaw * .9), 0, -16),
             ("c2", 78, 150, jeer(jaw), .5, -10),
             ("c1", 104, 200, FACE("shout", look=(0, -1), open=0, lid=.1), .7, 8)]
    crowd = rim_crowd(g, spots)
    i1 = crowd[-1].info
    em = ell_mask(g["cx"], g["cy"], g["rx"] * .985, g["ry"] * .985)
    mk = draw(lambda c: shout_mouth(c, i1["mouth"][0], i1["mouth"][1] - i1["hpx"] * .03, i1["hpx"] * .78, i1["hpx"] * .4 * (jaw / .55),
                                    corners=.45, lw=max(4, i1["hpx"] * .024)))
    mk = (mk[0], mk[1] * em)
    lip = draw(lambda c: F.pit_up_cel(c, part="lip", **{k: g[k] for k in ("cx", "cy", "rx", "ry")}))
    def front(c):
        F.root_cel(c, [(-30, 700), (60, 860), (40, 1080), (110, 1300)], w=26, seed=3)
        F.root_cel(c, [(1110, 820), (1010, 990), (1040, 1200)], w=22, seed=5)
        F.pebbles(c, 120, 1820, 5, 1.8, col="#8a7e7a", seed=8); F.pebbles(c, 960, 1860, 4, 1.6, col="#8a7e7a", seed=9)
        F.puddle_cel(c, 160, 1700, 110, 22, sky="#a8c4dc")         # small, blue, away from the feet (lesson: a peach puddle reads as a pill)
    hero = frog("frog2", -14, 8, 600, 1250, 620, FACE("closed") if blink else FACE("bright", look=(-.1, .95), lid=.12, corners=.9, grin=.15))
    sh = draw(lambda c: F.contact(c, 610, 1790, 400, 50, .5))
    return {"plate": [bg] + crowd + [mk, lip], "hero": [sh, hero, draw(front)]}

def _s37_states():
    jobs = [(dict(), {"pA": "plate", "hero": "hero"}), (dict(jaw=.25), {"pB": "plate"}), (dict(blink=True), {"hero_b": "hero"})]
    def make():
        out = {}
        for kw, ex in jobs:
            parts = _s37_build(**kw)
            for nm, tag in ex.items():
                rgb, a = compose(parts[tag])
                out[nm] = C.rgba8(rgb) if tag == "plate" else C.sprite_of(rgb, a, pad=3)
        return out
    return C.kept("s37v3", make, deps=(_s37_build, rim_crowd, shout_mouth, frog, ell_mask), v=1)

def shaft37(c, t):
    """the gold shaft sliding across the wall behind him: a SHARP-edged flat band of warm light on the wall only (never over the sky,
    the row or the frog); live from st['light']['shaft'] 0..1"""
    if t <= 0 or t >= 1: return
    g = S37_GEO
    x = -300 + 1500 * t
    band = skia.Path(); band.moveTo(x - 60, 300); band.lineTo(x + 170, 300); band.lineTo(x - 40, 1700); band.lineTo(x - 300, 1700); band.close()
    a = .30 * math.sin(math.pi * t) ** .5
    c.save()
    c.clipPath(skia.Path().addOval(skia.Rect.MakeLTRB(g["cx"] - g["rx"], g["cy"] - g["ry"], g["cx"] + g["rx"], g["cy"] + g["ry"])), skia.ClipOp.kDifference, True)
    c.drawPath(band, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color=skia.Color4f(1, .82, .48, a)))
    c.drawPath(band, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color=skia.Color4f(1, .9, .62, a * 1.4)))
    c.restore()

def shot37(c, f, st):
    S = _s37_states()
    li = (st.get("light") or {}).get("shaft")
    t = float(li) if li is not None else prog(f, 3695, 40)
    shut = blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (S37_BLINK,)))
    with cam(c, st):
        C.put(c, S["pB" if (f // 10) % 2 else "pA"])
        shaft37(c, t)
        C.put(c, S["hero_b" if shut else "hero"], dy=breath(f, 1.5, 100))


# ============================================================================================== SHOT 38: from the rim, straight down on him: the shine
def pit_floor_down(c, seed=38):
    """looking straight down into the pit: the floor a mid-tone damp earth (never near-black) with a puddle, stones and pebbles; the
    walls' feet as inked strata rings at the frame edges; the sun's gold patch a flat cel light shape"""
    set_light(.3, -1.0)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), F._fill("#6e6270"))
    rings = ["#5a5a74", "#6a6070", "#7a6a64", "#8a7460", "#9a7e5e"]
    for i, col in enumerate(rings):        # outer (nearest the lens: the wall's top) to inner (the wall's foot)
        k = 1.0 - i * .1
        p = F._smooth([(540 + 760 * k * math.cos(a) * (1 + .04 * math.sin(5 * a + i)), 960 + 1180 * k * math.sin(a) * (1 + .03 * math.sin(7 * a + i)))
                       for a in np.linspace(0, 6.283, 41)[:-1]], True, k=.17)
        F.inked(c, p, rings[-1 - i] if i else rings[0], F.SET_W)
        F.soil_marks(c, p, 0, 0, W, H, rings[-1 - i], n=40, seed=seed + i, s=1.0)
    fl = F._smooth([(540 + 470 * math.cos(a) * (1 + .05 * math.sin(4 * a)), 940 + 690 * math.sin(a) * (1 + .04 * math.sin(6 * a)))
                    for a in np.linspace(0, 6.283, 33)[:-1]], True, k=.17)
    c.save(); c.clipPath(fl, doAntiAlias=True)
    c.drawPath(fl, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((540, 900), 700, [F._col("#a08a6c"), F._col("#7a6c6c")], [0, 1])))
    F.soil_marks(c, fl, 0, 0, W, H, "#8a7462", n=180, seed=seed, s=1.3)
    c.drawOval(skia.Rect.MakeLTRB(160, 420, 940, 1420), F._fill("#d8b47c", 120))           # the sun's patch: a flat lighter shape
    c.restore()
    c.drawPath(fl, F._stroke(INKC, F.SET_W))
    F.puddle_cel(c, 840, 1440, 120, 46, sky="#a8c4dc")
    for i, (x, y, r) in enumerate(((230, 1460, 46), (880, 560, 40), (300, 520, 32), (700, 1560, 30), (160, 1000, 36), (930, 1060, 34))):
        F.stone_cel(c, x, y, r, r * .7, col="#a89c94", seed=seed + i)
    F.pebbles(c, 420, 1500, 5, 1.4, seed=3); F.pebbles(c, 760, 440, 4, 1.3, seed=4)
    F.root_cel(c, [(-30, 300), (120, 380), (200, 520)], w=22, seed=6)
    F.root_cel(c, [(1110, 1500), (980, 1560), (900, 1700)], w=20, seed=7)

def _s38_build(face="smile", shine=0.0, blink=False):
    bg = draw(pit_floor_down)
    fkw = dict(look=(0, .35), lid=.2 if face == "smile" else .1, corners=1.0 if face == "smile" else 1.1, grin=.12)
    if face == "bright": fkw.update(brow=-10)
    f2 = frog("frog2", -24, 36, 540, 880, 560, FACE("closed") if blink else FACE(face if face != "smile" else "bright", **fkw),
              pose="lookup", head=(0, -26, 0), rim="#ffe6a8")
    sh = shadows_of(f2)
    marks = None
    if shine > 0 and not blink:
        def cl(c):
            for (ex, ey), er in zip(f2.info.get("eyes", []), f2.info.get("eye_r", [])):
                c.drawCircle(ex - er * .28, ey - er * .32, er * (.16 + .14 * shine), F._fill("#ffffff"))
                c.drawCircle(ex + er * .22, ey + er * .14, er * (.06 + .06 * shine), F._fill("#fff6e0"))
        marks = draw(cl)
    return {"full": [bg, sh, f2, marks]}

def _s38_states():
    jobs = [(dict(), {"rest": "full"}), (dict(face="bright", shine=.5), {"s1": "full"}), (dict(face="bright", shine=1.0), {"s2": "full"}),
            (dict(face="bright", shine=1.0, blink=True), {"blink": "full"})]
    return cel_states("s38v3", _s38_build, jobs, deps=(_s38_build, pit_floor_down, frog, feet_shadows), v=1)

def shot38(c, f, st):
    S = _s38_states()
    b = blend_to(st, "frog2", "smile_shine")
    sm = (b if b is not None and st.get("beats") else prog(f, S38_SMILE, 12))
    sh = chan(st, "frog2", "shine", None)
    sh = sh if sh is not None else prog(f, 3777, 10)
    key = "rest" if sm < .5 else ("s1" if sh < .6 else "s2")
    if blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3794,))): key = "blink"
    with cam(c, st):
        C.put(c, S[key], dy=breath(f, 1.5, 96))


# ============================================================================================== SHOT 1: the golden forest, hopping toward the pit (lookdev a)
S1_HOR = 1000
S1_HOLE = (1460, 1260, 360, 105)        # the pit's mouth in WORLD x (cx, cy, rx, ry): it slides in from the right as the camera tracks
S1_POS = dict(frog2=(650, 800, 380, 1120), frog1=(360, 1080, 430, 1430))     # head x, head y, head px, ground y (at rest)

def _s1_back(c):
    set_light(.6, -.8)
    F.sky_cel(c, horizon=S1_HOR - 20, sun=(860, 700, 48), clouds=[(230, 220, .8), (780, 140, .55), (560, 430, .45)], **F.gold())
    F.sun_glow(c, 860, 700, 48)
    F.hills_cel(c, 840, "#b08aa0", amp=90, seed=3, step=260, w=4)
    F.treeline_cel(c, 920, col="#8a8a78", seed=4, lw=4.5, h=(90, 170))

def _s1_tile(ox):
    """the world from x = ox to ox + 1080: far trunks, the floor (moss and grass, not litter), the log, mushrooms, tufts, the pit's
    mouth, the big near trunks and canopies at the frame edges"""
    def fn(c):
        set_light(.6, -.8)
        for wx, w_, cl in ((170, 60, "#a88a7a"), (930, 70, "#a88a7a"), (640, 46, "#b0907a"), (1380, 64, "#a88a7a"), (1820, 54, "#b0907a")):
            if -200 < wx - ox < W + 200: F.trunk_cel(c, wx - ox, S1_HOR + 10, -40, w_, col=cl, seed=int(wx), lw=4.5)
        F.ground_cel(c, S1_HOR, near="#5a8a34", far="#a0b060", patches=0, seed=1 + int(ox))
        F.soil_marks(c, skia.Path().addRect(skia.Rect.MakeLTRB(0, S1_HOR, W, H)), 0, S1_HOR + 10, W, H, "#7a9a44", n=160, seed=4 + int(ox), s=1.3)
        F.grass_band(c, S1_HOR + 12, s=.8, col="#6a9a40", seed=3 + int(ox), step=60)
        hx, hy, rx, ry = S1_HOLE
        if -rx - 100 < hx - ox < W + rx + 100: pit_mouth(c, hx - ox, hy, rx, ry, seed=11)
        if -400 < 560 - ox < W + 400: F.log_cel(c, 330 - ox, 1170, 800 - ox, 1135, r=56)
        for x, y, s_, cap in ((820, 1160, .9, "#d8483a"), (880, 1172, .6, "#e8a03c"), (180, 1230, .75, "#d8483a"), (230, 1250, .5, "#e8a03c"),
                              (1900, 1130, .8, "#d8483a"), (1950, 1150, .55, "#e8a03c")):
            if -100 < x - ox < W + 100: F.mushroom_cel(c, x - ox, y, s_, cap=cap)
        r = random.Random(7)
        for i in range(30):
            x = r.uniform(0, 2160); y = 1290 + r.random() * 560; s_ = 1.0 + (y - 1290) / 600
            if abs(x - hx) < rx + 60 and abs(y - hy) < ry + 60: continue
            if -60 < x - ox < W + 60: F.tuft_cel(c, x - ox, y, s_, "#5aa83e", seed=i + 2, n=5)
        for x, y, n, s_ in ((900, 1330, 4, 1.4), (150, 1520, 3, 1.3), (1250, 1600, 4, 1.4), (2000, 1450, 3, 1.3)):
            if -100 < x - ox < W + 100: F.pebbles(c, x - ox, y, n, s_, seed=x)
        for wx, yb, w_ in ((30, 1300, 170), (1060, 1220, 140), (2050, 1260, 160)):
            if -300 < wx - ox < W + 300: F.trunk_cel(c, wx - ox, yb, -60, w_, col="#7a5440", seed=wx)
        for wx, y, s_, col in ((990, -10, 2.1, "#3f7a34"), (70, -40, 2.0, "#468036"), (2000, -30, 2.0, "#3f7a34")):
            if -500 < wx - ox < W + 500: F.canopy_cel(c, wx - ox, y, s_, col, seed=wx)
    return draw(fn)

def _s1_front(ox):
    def fn(c):
        for wx, kind in ((-30, "L"), (1110, "R"), (1900, "L"), (2700, "R")):
            x = wx - ox
            if not -400 < x < W + 400: continue
            if kind == "L":
                F.leaves_cel(c, x, 1960, 1.6, -60, "#2f6a2c", n=6, seed=wx % 7 + 2)
                F.fern_cel(c, (x - 10, 1700), (x + 330, 1500), w=110, col="#3f8a34", seed=2, lw=5.5)
            else: F.leaves_cel(c, x, 1980, 1.5, -125, "#3a7a30", n=6, seed=5)
        F.grass_band(c, 1905, s=1.8, col="#4f9a3a", seed=9 + int(ox), step=60)
    return draw(fn)

def _s1_frog(kind, pose, blink=False):
    x, y, hp, gy = S1_POS[kind]
    if kind == "frog2":
        face = FACE("closed") if blink else FACE("bright", look=(1, .1), corners=.9, grin=.12)
        return frog("frog2", -40, 12, x, y - (60 if pose == "leap" else 0), hp, face, pose=pose)
    face = FACE("closed") if blink else FACE("calm", look=(1, .15), lid=.05, corners=.7, brow=-6)
    return frog("frog1", -50, 12, x, y - (60 if pose == "leap" else 0), hp, face, pose=pose)

def _s1_build(part="frogs", pose="sit", blink=False, ox=0):
    if part == "back": return {"full": [draw(_s1_back)]}
    if part == "tile": return {"t": [_s1_tile(ox)]}
    if part == "front": return {"t": [_s1_front(ox)]}
    f2p = "leap" if pose == "leap" else "sit"; f1p = "leap" if pose == "leap" else "lockin"
    return {"f2": [_s1_frog("frog2", f2p, blink == "frog2")], "f1": [_s1_frog("frog1", f1p, blink == "frog1")]}

def _s1_states():
    jobs = [(dict(part="back"), {"back": "full"}), (dict(part="tile", ox=0), {"tileA": "t"}), (dict(part="tile", ox=1080), {"tileB": "t"}),
            (dict(part="front", ox=0), {"frontA": "t"}), (dict(part="front", ox=1080), {"frontB": "t"}),
            (dict(pose="leap"), {"f2_hop": "f2", "f1_hop": "f1"}), (dict(pose="sit"), {"f2_land": "f2", "f1_land": "f1"}),
            (dict(pose="sit", blink="frog2"), {"f2_blink": "f2"}), (dict(pose="sit", blink="frog1"), {"f1_blink": "f1"})]
    def make():
        out = {}
        for kw, ex in jobs:
            parts = _s1_build(**kw)
            for nm, tag in ex.items():
                rgb, a = compose(parts[tag])
                out[nm] = C.rgba8(rgb) if tag == "full" else C.sprite_of(rgb, a, pad=3)
        return out
    return C.kept("s1v3", make, deps=(_s1_build, _s1_back, _s1_tile, _s1_front, _s1_frog, pit_mouth, frog), v=1)

def _contact_sprite(rx, ry, k=.5):
    def mk():
        rgb, a = draw(lambda c: F.contact(c, 540, 960, rx, ry, k))
        return {"sh": C.sprite_of(rgb, a, pad=3)}
    return C.kept("contactv3_%d_%d_%d" % (rx, ry, int(k * 100)), mk, v=1)["sh"]

def _nocam_pan(st):
    """the camera without pan_x (shot 1 tracks by sliding its own layers)"""
    s2 = dict(st); cm = dict(st.get("camera") or {}); px = float(cm.pop("pan_x", 0.0) or 0.0); s2["camera"] = cm
    return s2, px

def shot1(c, f, st):
    S = _s1_states()
    s2, px = _nocam_pan(st)
    if not st.get("beats"): px = 0.0
    with cam(c, s2):
        C.put(c, S["back"])
        C.put(c, S["tileA"], dx=-px); C.put(c, S["tileB"], dx=1080 - px)
        for kind, sk in (("frog2", "f2"), ("frog1", "f1")):
            a = (st.get("actors") or {}).get(kind) or {}
            d = cur(st, kind) or ("land_34R" if 58 <= f < 104 else "hop_34R")
            dy = float(a.get("dy") or 0.0)
            land = d.startswith("land")
            key = sk + ("_land" if land else "_hop")
            if land and blink_on(st, kind): key = sk + "_blink"
            x, y, hp, gy = S1_POS[kind]
            k_ = max(.25, 1 - abs(dy) / 260.0)
            C.put(c, _contact_sprite(int(hp * .72), int(hp * .09), .5), dx=x + 10 - 540, dy=gy - 960, alpha=k_)
            C.put(c, S[key], dy=dy)
        C.put(c, S["frontA"], dx=-1.6 * px); C.put(c, S["frontB"], dx=1080 - 1.6 * px)


# ============================================================================================== SHOT 2: hang-time over the pit (side view at the lip)
S2_LEAF = (880, 470)

def _s2_place(c):
    """side view across the pit: gold sky, the far rim (treeline, moss lip with tufts), the far wall falling in inked strata bands
    with roots and stones (warm at the top, teal-violet lower, never black); the near lip and its cut earth face at the left"""
    set_light(-.6, -.8)
    F.sky_cel(c, horizon=640, sun=(230, 380, 46), clouds=[(700, 160, .7), (300, 120, .45)], **F.gold())
    F.sun_glow(c, 230, 380, 46)
    F.hills_cel(c, 560, "#b08aa0", amp=70, seed=21, step=240, w=4)
    F.treeline_cel(c, 630, col="#8a8a78", seed=22, lw=4.5, h=(70, 140))
    lip = [(-60, 660), (300, 650), (700, 656), (1140, 648)]
    bands = F.PIT_BANDS
    for i, col in enumerate(bands):
        y0 = 690 + i * 170
        p = F._smooth([(-60, y0 + 10 * math.sin(i))] + [(x, y0 + 14 * math.sin(x / 120 + i)) for x in np.linspace(60, 1020, 8)] + [(1140, y0), (1140, H + 60), (-60, H + 60)], True, k=.12)
        F.inked(c, p, col, F.SET_W, shade=F._moved(p, 0, 120), shade_col=F._shade(col, .82), soft=2.0)
        F.soil_marks(c, p, 0, y0, W, y0 + 170, F._shade(col, .9), n=50, seed=20 + i, s=1.0)
    r = random.Random(2)
    for i in range(9):
        x = r.uniform(380, 1060); y0 = 700 + r.uniform(0, 160)
        F.root_cel(c, [(x, y0), (x + r.uniform(-40, 40), y0 + 120), (x + r.uniform(-60, 60), y0 + 260)], w=12, seed=i, lw=4, twigs=2)
    for i in range(14):
        F.stone_cel(c, r.uniform(380, 1060), r.uniform(900, 1800), r.uniform(18, 34), None, col="#a89c94", seed=i)
    top = F._smooth(lip + [(1140, 700), (-60, 700)], True, k=.15)
    F.inked(c, top, "#6aa040", F.SET_W)
    for i, x in enumerate(np.linspace(-20, 1100, 16)): F.tuft_cel(c, x, 662, .9, "#5aa83e", seed=200 + i, n=5)
    near = F._smooth([(-60, 1310), (140, 1302), (220, 1312), (262, 1350), (272, 1560), (250, 1800), (236, H + 60), (-60, H + 60)], True, k=.14)
    F.inked(c, near, "#9a7458", F.SET_W + 1, shade=F._moved(near, 40, 0), shade_col="#7a5c4c", soft=2.0)
    F.soil_marks(c, near, -60, 1310, 272, H, "#7a5c4c", n=40, seed=8, s=1.2)
    turf = F._smooth([(-60, 1275), (140, 1268), (240, 1285), (272, 1330), (260, 1360), (-60, 1352)], True, k=.15)
    F.inked(c, turf, "#6aa040", F.SET_W)
    for i, x in enumerate(np.linspace(-20, 250, 5)): F.tuft_cel(c, x, 1285 + (x > 200) * 20, 1.2, "#5aa83e", seed=300 + i, n=6)
    F.root_cel(c, [(250, 1380), (310, 1480), (290, 1620)], w=18, seed=4)

def _leap_legs():
    j = {}
    for k, sg, dy in (("L", 1, .9), ("R", -1, -.7)):
        j[k] = dict(knee=(sg * 1.7, 1.3 + dy * .5, -2.1), ankle=(sg * 1.3, 1.1 + dy, -3.1), foot=(sg * 1.7, 1.0 + dy * 1.3, -4.0),
                    fdir=(sg * .5, dy * .3, -1.0), spread=1.4)
    return j

def _s2_frog(kind, st_):
    if kind == "frog2":
        face, head = {"rest": (FACE("calm", lid=.2, look=(1, 0)), (0, 0, 0)), "down": (FACE("wide", lid=0, look=(0, -.6), open=0), (0, 10, 0)),
                      "turn": (FACE("smile", lid=.2, corners=.9, look=(-.6, .3), grin=.1), (-10, -4, 4))}[st_]
        return frog("frog2", -40, 8, 680, 960, 400, face, pose="leap", head=head, joints=_leap_legs())
    face, head = {"rest": (FACE("calm", lid=.08, look=(1, 0)), (0, 0, 0)), "down": (FACE("wide", lid=0, look=(0, -.6), open=0), (0, 10, 0)),
                  "turn": (FACE("wide", look=(.6, -.3)), (10, 6, 0))}[st_]
    return frog("frog1", -36, 8, 420, 620, 360, face, pose="leap", head=head, joints=_leap_legs())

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

def _s2_build(f2="rest", f1="rest", part="frogs"):
    if part == "plate": return {"full": [draw(_s2_place)]}
    if part == "leaf": return {"t": [draw(lambda c: _leaf(c, 540, 960, 1.4))]}
    return {"f2": [_s2_frog("frog2", f2)], "f1": [_s2_frog("frog1", f1)]}

def _s2_states():
    jobs = [(dict(part="plate"), {"plate": "full"}), (dict(), {"f2_rest": "f2", "f1_rest": "f1"}),
            (dict(f2="down", f1="down"), {"f2_down": "f2", "f1_down": "f1"}), (dict(f2="turn", f1="turn"), {"f2_turn": "f2", "f1_turn": "f1"}),
            (dict(part="leaf"), {"leaf": "t"})]
    return cel_states("s2v3", _s2_build, jobs, deps=(_s2_build, _s2_place, _s2_frog, _leap_legs, _leaf, frog), v=1)

def _leaf_put(c, item, x, y, rot, s=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(-540, -960); C.put(c, item); c.restore()

def shot2(c, f, st):
    S = _s2_states()
    def key(kind, sk):
        d = cur(st, kind) or ""
        if "shrug" in d or "wide" in d: return sk + "_turn"
        if "lookdown" in d: return sk + "_down"
        if not st.get("beats"): return sk + ("_turn" if f >= 228 else "_down" if f >= 188 else "_rest")
        return sk + "_rest"
    with cam(c, st):
        C.put(c, S["plate"])
        C.put(c, S[key("frog1", "f1")], dy=breath(f, 4, 70)); C.put(c, S[key("frog2", "f2")], dy=breath(f, 4, 70, 1.3))
        t = f - 155
        _leaf_put(c, S["leaf"], S2_LEAF[0] + 14 * math.sin(t * .06), S2_LEAF[1] + t * .45, -30 + 16 * math.sin(t * .05))


# ============================================================================================== SHOT 3: straight down into the pit, they fall away
S3_C = (540, 900)

def _s3_place(c):
    """top-down into the pit: concentric inked strata rings (warm at the rim to teal-violet deep, the centre a mid-tone violet, never
    black), roots and stones on the wall, the moss rim with ferns and tufts at the frame edge"""
    set_light(-.6, -.8)
    cx, cy = S3_C
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), F._fill("#6aa040"))
    F.soil_marks(c, skia.Path().addRect(skia.Rect.MakeLTRB(0, 0, W, H)), 0, 0, W, H, "#5a9038", n=160, seed=3, s=1.4)
    bands = list(F.PIT_BANDS) + ["#3f4c62"]
    for i, col in enumerate(bands):
        k = 1.0 - i / len(bands) * .92
        rx, ry = 620 * k, 760 * k
        p = F._smooth([(cx + rx * math.cos(a) * (1 + .05 * math.sin(5 * a + i)), cy + ry * math.sin(a) * (1 + .04 * math.sin(7 * a + i * 2)))
                       for a in np.linspace(0, 6.283, 41)[:-1]], True, k=.17)
        F.inked(c, p, col, F.SET_W if i < 6 else 3.5)
        if i < 6: F.soil_marks(c, p, cx - rx, cy - ry, cx + rx, cy + ry, F._shade(col, .9), n=30, seed=30 + i, s=1.0)
    r = random.Random(3)
    for i in range(10):
        a = r.uniform(0, 6.283); R0, R1 = .95, .62
        F.root_cel(c, [(cx + 620 * R0 * math.cos(a), cy + 760 * R0 * math.sin(a)), (cx + 620 * .78 * math.cos(a + .08), cy + 760 * .78 * math.sin(a + .08)),
                       (cx + 620 * R1 * math.cos(a + .02), cy + 760 * R1 * math.sin(a + .02))], w=14, seed=i, lw=4, twigs=1)
    for i in range(14):
        a = r.uniform(0, 6.283); k = r.uniform(.45, .9)
        F.stone_cel(c, cx + 620 * k * math.cos(a), cy + 760 * k * math.sin(a), 26 * k, 18 * k, col="#a89c94", seed=i)
    for i in range(16):
        a = i / 16 * 6.283 + .2
        bx, by = cx + 760 * math.cos(a), cy + 980 * math.sin(a); tx, ty = cx + 560 * math.cos(a + .1), cy + 720 * math.sin(a + .1)
        F.fern_cel(c, (bx, by), (tx, ty), w=70, col=F._mixh("#3f8a34", "#7ab848", (i % 3) / 3), seed=i, lw=4.5)
    for i in range(18):
        a = i / 18 * 6.283
        F.tuft_cel(c, cx + 640 * math.cos(a), cy + 790 * math.sin(a), 1.2, "#5aa83e", seed=400 + i, n=6)

def _s3_build(part="frogs"):
    if part == "plate": return {"full": [draw(_s3_place)]}
    f2 = frog("frog2", 0, 62, 700, 600, 300, FACE("wide", look=(0, .5), corners=.4, open=.25), pose="splat", head=(0, -30, 0))
    f1 = frog("frog1", 18, 62, 330, 1200, 280, FACE("gasp", look=(0, .5)), pose="splat", head=(0, -30, 0))
    return {"f2": [f2], "f1": [f1], "leaf": [draw(lambda c: _leaf(c, 540, 960, 1.0))]}

def _s3_states():
    return cel_states("s3v3", _s3_build, [(dict(part="plate"), {"plate": "full"}), (dict(), {"f1": "f1", "f2": "f2", "leaf": "leaf"})],
                      deps=(_s3_build, _s3_place, _leaf, frog), v=1)

def shot3(c, f, st):
    S = _s3_states()
    with cam(c, st, drift=False):
        C.put(c, S["plate"])
        for kind, sk, x0, y0, x1, y1, lag in (("frog1", "f1", 330, 1200, 470, 980, 6), ("frog2", "f2", 700, 600, 590, 840, 0)):
            d = chan(st, kind, "depth", None)
            if d is None: d = ease_in((f - 252 - lag) / 70.0)
            d = max(0.0, min(1.0, d))
            C.put_scaled(c, S[sk], 1.0 - .55 * d, x0, y0, dx=(x1 - x0) * d, dy=(y1 - y0) * d)
        t = f - 252; dl = ease_in(t / 90.0)
        ang = t * 6.0; rr = 110 * (1 - .5 * dl)
        lx, ly = 830 - 200 * dl + rr * math.cos(math.radians(ang)), 400 + 380 * dl + rr * .6 * math.sin(math.radians(ang))
        c.save(); c.translate(lx, ly); c.rotate(ang * 1.2); c.scale(1 - .35 * dl, 1 - .35 * dl); c.translate(-540, -960); C.put(c, S["leaf"]); c.restore()


# ============================================================================================== SHOTS 42-47: the moral, people, dawn -> sunrise
DAWN_SKY = ("#8a9ad0", "#d8b8d8", "#ffe0c8")
DAWN_CLOUD = ("#c8c0e0", "#9a90c0", "#fff0e0")
S42_GEO = dict(cx=540, cy=340, rx=540, ry=225, floor_y=1500, sky=DAWN_SKY, sun=None, clouds=[(330, 200, .5), (800, 150, .4)], cloud=DAWN_CLOUD, puddle=None)
S42_PPL = dict(man=(545, 96, 1.02), woman=(290, 140, .92), grey=(800, 42, .9))      # head x, rim angle, scale
S42_LEAN = dict(man=4149, woman=4184, grey=4188)

def _s42_person(who, op):
    x, ang, sc = S42_PPL[who]
    g = S42_GEO
    a = math.radians(ang); by = g["cy"] + g["ry"] * math.sin(a)
    hd = dict(man=who_(MAN, yaw=4, pitch=-14, eyes="down", brows="flat", mouth="smirk"),
              woman=who_(WOMAN, yaw=18, pitch=-12, eyes="down", brows="sad", mouth="frown"),
              grey=who_(GREY, yaw=-16, pitch=-12, eyes="half", brows="flat", mouth="flat"))[who]
    bd = dict(man=MAN_BODY, woman=WOMAN_BODY, grey=GREY_BODY)[who]
    def fn(c):
        c.save(); c.clipPath(op, doAntiAlias=True)
        person(c, x, by - 150 * sc, sc, rot=-(ang - 90) * .3, head=hd, body=bd,
               arms=[dict(pts=darm(-1, (-150, 230), (-175, 150)), hand="open"), dict(pts=darm(1, (150, 230), (175, 150)), hand="open")])
        c.restore()
    return lit(draw(fn), light=(0, -1), rim="#fff0e0", ink_px=6, rim_px=4)

def who_(base, **kw): d = dict(base); d.update(kw); return d

def _s42_climber(blink=False):
    def fn(c):
        person(c, 700, 1080, 2.05, head_rot=-3, head=who_(CLIMBER, yaw=-10, pitch=-14, eyes="closed" if blink else "up", brows="sad", mouth="frown"),
               body=CL_BODY, arms=[dict(pts=darm(-1, (-170, 330), (-150, 470)), hand="open"), dict(pts=darm(1, (170, 330), (150, 470)), hand="open")])
    return lit(draw(fn), light=(0, -1), rim="#fff0e0", ink_px=10, rim_px=7, grad=.26)

def _s42_build(part="sky", blink=False):
    set_light(0, -1.0)
    g = S42_GEO
    op = skia.Path().addOval(skia.Rect.MakeLTRB(g["cx"] - g["rx"], g["cy"] - g["ry"], g["cx"] + g["rx"], g["cy"] + g["ry"]))
    if part == "sky": return {"full": [draw(lambda c: F.pit_up_cel(c, **g))]}
    if part == "wall":
        rgb, a = draw(lambda c: F.pit_up_cel(c, **g))
        a = a * (1 - ell_mask(g["cx"], g["cy"], g["rx"] * .985, g["ry"] * .985))
        lip = draw(lambda c: F.pit_up_cel(c, part="lip", **{k: g[k] for k in ("cx", "cy", "rx", "ry")}))
        def front(c):
            F.root_cel(c, [(-30, 760), (70, 930), (40, 1160)], w=26, seed=3)
            F.root_cel(c, [(1110, 880), (1010, 1050), (1050, 1240)], w=22, seed=5)
            F.puddle_cel(c, 200, 1720, 110, 22, sky="#a8c4dc")
        return {"t": [(rgb, a), lip, draw(front)]}
    if part == "climber": return {"t": [_s42_climber(blink)]}
    return {"t": [_s42_person(part, op)]}

def _s42_states():
    jobs = [(dict(part="sky"), {"sky": "full"}), (dict(part="wall"), {"wall": "t"}), (dict(part="climber"), {"cl": "t"}),
            (dict(part="climber", blink=True), {"cl_blink": "t"}), (dict(part="man"), {"man": "t"}), (dict(part="woman"), {"woman": "t"}),
            (dict(part="grey"), {"grey": "t"})]
    return cel_states("s42v3", _s42_build, jobs, deps=(_s42_build, _s42_person, _s42_climber, figure, lit, headband), v=2)

def shot42(c, f, st):
    S = _s42_states()
    with cam(c, st):
        C.put(c, S["sky"])
        for who in ("woman", "grey", "man"):
            t = chan(st, who, "lean", None) if st.get("beats") else None
            if t is None: t = prog(f, S42_LEAN[who], 12)
            t = ease_io(t)
            if t <= 0: continue
            C.put(c, S[who], dy=(1 - t) * 420)
        C.put(c, S["wall"])
        bl = blink_on(st, "climber") or (not st.get("beats") and blink_at(f, (4163, 4228)))
        C.put(c, S["cl_blink" if bl else "cl"], dy=breath(f, 2.5, 110))


# ---------------------------------------------------------------- 43: the man at the rim, chin on his crossed arms ('too deep')
S43_DEEP = 4322

def _s43_place(c):
    set_light(.2, -1.0)
    sky(c, sky_dawn(.1), 1000, clouds=[(250, 260, .8), (820, 170, .55), (600, 520, .4)])
    far_land(c, 960, hills="#a8a0c0", trees="#7a7a98", seed=43)

S43_LIPY = 1150
def _s43_lip(c):
    lip = [(x, S43_LIPY + 18 * math.sin(x / 90) + 10 * math.sin(x / 37)) for x in np.linspace(-60, 1140, 30)]
    p = F._smooth(lip + [(1140, H + 60), (-60, H + 60)], True, k=.12)
    bands = F.PIT_BANDS
    c.save(); c.clipPath(p, doAntiAlias=True)
    for i, col in enumerate(bands[:6]):
        y0 = S43_LIPY + 40 + i * 130
        q = F._smooth([(-60, y0)] + [(x, y0 + 14 * math.sin(x / 110 + i)) for x in np.linspace(60, 1020, 8)] + [(1140, y0), (1140, H + 60), (-60, H + 60)], True, k=.12)
        F.inked(c, q, col, F.SET_W)
        F.soil_marks(c, q, 0, y0, W, y0 + 130, F._shade(col, .9), n=40, seed=430 + i, s=1.1)
    for i, x in enumerate((140, 420, 760, 980)):
        F.root_cel(c, [(x, S43_LIPY + 20), (x + 30, S43_LIPY + 180), (x - 10, S43_LIPY + 360)], w=16, seed=i, lw=4.5, twigs=2)
    for i, (x, y) in enumerate(((240, 1560), (620, 1480), (900, 1700), (100, 1800), (520, 1820))):
        F.stone_cel(c, x, y, 40, 28, col="#a89c94", seed=i + 40)
    c.restore()
    c.drawPath(p, F._stroke(INKC, F.SET_W + 1))
    turf = F._smooth([(x, y - 26) for x, y in lip] + [(x, y + 18) for x, y in lip[::-1]], True, k=.12)
    F.inked(c, turf, "#6aa040", F.SET_W)
    for i, (x, y) in enumerate(lip[::2]): F.tuft_cel(c, x, y - 18, 1.3, "#5aa83e", seed=500 + i, n=6)

def _s43_build(mouth="flat", eyes="half", brows="flat"):
    bg = draw(_s43_place)
    hd = who_(MAN, yaw=22, pitch=-8, eyes=eyes, brows=brows, mouth=mouth)
    def man(c): person(c, 520, 860, 1.95, head=hd, body=MAN_BODY, arms=[])
    def arms(c):      # the crossed forearms lying ON the lip, the chin resting on them (drawn over the turf)
        person(c, 520, 860, 1.95, head=hd, body=MAN_BODY, body_on=False,
               arms=[dict(pts=darm(-1, (-190, 150), (70, 112)), hand="fist", under=True), dict(pts=darm(1, (190, 165), (-70, 125)), hand="fist", under=True)])
    L = dict(light=(.2, -1), rim="#fff0e0", ink_px=10, rim_px=7, grad=.26)
    return {"full": [bg, lit(draw(man), **L), draw(_s43_lip), lit(draw(arms), **L)]}

def _s43_states():
    jobs = [(dict(), {"rest": "full"}), (dict(eyes="closed"), {"blink": "full"}), (dict(mouth="o"), {"say_o": "full"}),
            (dict(mouth="open"), {"say_t": "full"}), (dict(mouth="smirk", brows="flat", eyes="half"), {"after": "full"}),
            (dict(mouth="smirk", eyes="closed"), {"after_blink": "full"})]
    return cel_states("s43v3", _s43_build, jobs, deps=(_s43_build, _s43_place, _s43_lip, lit), v=1)

def shot43(c, f, st):
    S = _s43_states()
    m = ((st.get("actors") or {}).get("man") or {}).get("mouth")
    if not st.get("beats"): m = "talk" if (4265 <= f < 4330 and (f // 8) % 2 == 0) else None
    late = f >= S43_DEEP
    if m in ("talk", "open"): key = "say_t"
    elif m == "o": key = "say_o"
    else: key = "after" if late else "rest"
    lids = chan(st, "man", "lids", 0.0) or 0.0
    if (lids > .5 or blink_on(st, "man")) and key in ("rest", "after"): key = key.replace("rest", "blink").replace("after", "after_blink")
    with cam(c, st):
        C.put(c, S[key])


# ---------------------------------------------------------------- 44: the woman near (pity), the grey man along the rim (eyes shut, the shake)
S44_SHAKE = 4422

def _s44_place(c):
    set_light(.25, -1.0)
    sky(c, sky_dawn(.25), 900, clouds=[(260, 250, .7), (820, 180, .5)])
    far_land(c, 860, hills="#a8a0c0", trees="#6a7890", seed=44)
    meadow(c, 890, near="#4f8a3c", far="#8aa868", seed=44, tufts=14, stones=4)
    pit_mouth(c, 780, 1420, 360, 170, seed=44)

def _s44_grey(yaw=-26):
    def fn(c):
        person(c, 800, 600, 1.3, head=who_(GREY, yaw=yaw, pitch=4, eyes="closed", brows="flat", mouth="flat"), body=GREY_BODY, legs=(None, None),
               arms=[dict(pts=darm(-1, (-90, 300), (-40, 420)), hand="fist"), dict(pts=darm(1, (90, 300), (40, 420)), hand="fist")])
        bank(c, [(540, 1060), (640, 960), (800, 935), (960, 945), (1140, 975)], col="#74a454", shade="#5a8a48", seed=441, base=1230)
    return lit(draw(fn), light=(.25, -1), rim="#fff0e0", ink_px=7, rim_px=5)

def _s44_woman(mouth="frown", eyes="dot"):
    def fn(c):
        person(c, 320, 940, 2.15, head_rot=14, head=who_(WOMAN, yaw=24, pitch=10, eyes=eyes, brows="sad", mouth=mouth),
               body=WOMAN_BODY, arms=[dict(pts=darm(-1, (-140, 330), (-20, 300)), hand="open"), dict(pts=darm(1, (150, 360), (120, 480)), hand="open")])
    return lit(draw(fn), light=(.25, -1), rim="#fff0e0", ink_px=10, rim_px=7, grad=.26)

def _s44_build(part="plate", yaw=-26, mouth="frown", eyes="dot"):
    if part == "plate": return {"full": [draw(_s44_place), rim_front(44, left=False)]}
    if part == "grey": return {"t": [_s44_grey(yaw)]}
    return {"t": [_s44_woman(mouth, eyes)]}

def _s44_states():
    jobs = [(dict(), {"plate": "full"}), (dict(part="grey", yaw=-26), {"gm": "t"}), (dict(part="grey", yaw=-50), {"gl": "t"}),
            (dict(part="grey", yaw=2), {"gr": "t"}), (dict(part="woman"), {"w": "t"}), (dict(part="woman", mouth="open"), {"w_t": "t"}),
            (dict(part="woman", mouth="o"), {"w_o": "t"}), (dict(part="woman", eyes="closed"), {"w_b": "t"})]
    return cel_states("s44v3", _s44_build, jobs, deps=(_s44_build, _s44_place, _s44_grey, _s44_woman, pit_mouth, rim_front, lit), v=1)

def shot44(c, f, st):
    S = _s44_states()
    shake = swapped(st, "grey", "shake_head", S44_SHAKE, f)
    yw = 0.0
    if shake:
        yw = chan(st, "grey", "head.yaw", None)
        if yw is None:
            k = (f - S44_SHAKE) // 12; yw = (-1, 1, -1, 0)[k] if 0 <= k < 4 else 0
    m = ((st.get("actors") or {}).get("woman") or {}).get("mouth")
    wk = "w_t" if m in ("talk", "open") else "w_o" if m == "o" else "w"
    if blink_on(st, "woman") and wk == "w": wk = "w_b"
    with cam(c, st):
        C.put(c, S["plate"])
        C.put(c, S["gl" if yw < -.4 else "gr" if yw > .4 else "gm"], dy=breath(f, 1.5, 120))
        C.put(c, S[wk], dy=breath(f, 2.0, 100, 1.0))


# ---------------------------------------------------------------- 45: profile at the wall: eyes off the voices, to the wall, hands on it
S45_EYES, S45_HANDS = 4512, 4579

def _s45_back(mouths=0):
    def fn(c):
        set_light(-.4, -1.0)
        sky(c, sky_dawn(.45), 420, clouds=[(800, 120, .5)], glow=(160, 400, 34, "#fff0d0", .8))
        for i, (base, x, y, s_, yaw) in enumerate(((MAN, 520, 250, .6, 10), (WOMAN, 700, 270, .54, -6), (GREY, 880, 262, .54, -14))):
            mo = ("open", "flat")[(i + mouths) % 2]
            person(c, x, y, s_, head=who_(base, yaw=yaw, pitch=-20, eyes="down", brows="flat", mouth=mo),
                   body=dict(MAN_BODY if base is MAN else WOMAN_BODY if base is WOMAN else GREY_BODY))
        lip = [(x, 370 - 30 * (x / 1080) + 8 * math.sin(x / 45)) for x in np.linspace(-60, 1140, 26)]
        p = F._smooth(lip + [(1140, H + 60), (-60, H + 60)], True, k=.12)
        c.save(); c.clipPath(p, doAntiAlias=True)
        for i, col in enumerate(F.PIT_BANDS):
            q = F._smooth([(-60, 390 + i * 200)] + [(x, 390 + i * 200 + 14 * math.sin(x / 110 + i)) for x in np.linspace(60, 1020, 8)] + [(1140, 390 + i * 200), (1140, H + 60), (-60, H + 60)], True, k=.12)
            F.inked(c, q, col, F.SET_W)
            F.soil_marks(c, q, 0, 390 + i * 200, W, 590 + i * 200, F._shade(col, .9), n=30, seed=450 + i, s=1.0)
        for i, x in enumerate((560, 760, 960)):
            F.root_cel(c, [(x, 380), (x + 20, 520), (x - 10, 660)], w=12, seed=i + 7, lw=4, twigs=2)
        c.drawPath(skia.Path().addRect(skia.Rect.MakeLTRB(-60, 360, 1140, 430)), F._fill("#ffb860", 90))      # the first sunrise line on the far wall
        c.restore()
        c.drawPath(p, F._stroke(INKC, F.SET_W))
        turf = F._smooth([(x, y - 22) for x, y in lip] + [(x, y + 14) for x, y in lip[::-1]], True, k=.12)
        F.inked(c, turf, "#6aa040", F.SET_W)
        for i, (x, y) in enumerate(lip[::2]): F.tuft_cel(c, x, y - 16, 1.0, "#5aa83e", seed=600 + i, n=5)
    return draw(fn)

def _s45_wall():
    def fn(c):
        set_light(-.4, -1.0)
        edge = [(450, -60), (480, 600), (460, 1200), (410, H + 60)]
        p = F._smooth(edge + [(-60, H + 60), (-60, -60)], True, k=.12)
        c.save(); c.clipPath(p, doAntiAlias=True)
        for i, col in enumerate(F.PIT_BANDS):
            q = F._smooth([(-60, -60 + i * 260)] + [(x, -60 + i * 260 + 30 * math.sin(x / 90 + i)) for x in np.linspace(0, 480, 6)] + [(560, -60 + i * 260), (560, H + 60), (-60, H + 60)], True, k=.12)
            F.inked(c, q, col, F.SET_W, shade=F._moved(q, 120, 0), shade_col=F._shade(col, .85), soft=2.0)
            F.soil_marks(c, q, -60, -60 + i * 260, 480, 200 + i * 260, F._shade(col, .9), n=30, seed=460 + i, s=1.3)
        for i, (x, y) in enumerate(((200, 500), (330, 1300), (120, 1600), (380, 900))):
            F.stone_cel(c, x, y, 46, 32, col="#a89c94", seed=i + 70)
        F.root_cel(c, [(-30, 700), (180, 760), (380, 820)], w=24, seed=8)
        c.drawPath(skia.Path().addRect(skia.Rect.MakeLTRB(-60, -60, 600, 330)), F._fill("#ffb860", 80))
        c.restore()
        c.drawPath(p, F._stroke(INKC, F.SET_W + 2))
    return draw(fn)

def _s45_fig(pose="up", blink=False):
    yaw, pitch, eyes, brows = {"up": (-40, -18, "up", "sad"), "wall": (-42, 4, "dot", "angry"), "hands": (-44, 6, "dot", "angry")}[pose]
    mouth = {"up": "frown", "wall": "flat", "hands": "smirk"}[pose]
    if blink: eyes = "closed"
    if pose == "hands":
        arms = [dict(pts=darm(-1, (-140, 200), (-150, 150)), hand="open"), dict(pts=darm(1, (-60, 330), (-150, 290)), hand="open")]
    else:
        arms = [dict(pts=darm(-1, (-80, 330), (-40, 470)), hand="fist"), dict(pts=darm(1, (60, 340), (-30, 480)), hand="fist")]
    def fn(c):
        person(c, 760, 820, 2.4, head=who_(CLIMBER, yaw=yaw, pitch=pitch, eyes=eyes, brows=brows, mouth=mouth), body=CL_BODY, arms=arms)
    return lit(draw(fn), light=(-.4, -1), rim="#ffd8a8", ink_px=10, rim_px=7, grad=.26)

def _s45_build(part="back", pose="up", mouths=0, blink=False):
    if part == "back": return {"full": [_s45_back(mouths)]}
    if part == "wall": return {"t": [_s45_wall()]}
    if part == "front":
        def fn(c):        # the pit floor's near edge: stones and roots over her hips (chest-up, never the whole bean)
            p = F._smooth([(-60, 1760), (300, 1730), (700, 1750), (1140, 1720), (1140, H + 60), (-60, H + 60)], True, k=.14)
            F.inked(c, p, "#7a6c6c", F.SET_W, grad=0)
            F.soil_marks(c, p, 0, 1720, W, H, "#6a5c60", n=40, seed=45, s=1.2)
            for i, (x, y, r) in enumerate(((560, 1790, 70), (840, 1770, 56), (1000, 1820, 60), (330, 1800, 48))):
                F.stone_cel(c, x, y, r, r * .62, col="#a89c94", seed=i + 90)
            F.root_cel(c, [(1110, 1600), (980, 1700), (900, 1800)], w=20, seed=12)
        return {"t": [draw(fn)]}
    return {"t": [_s45_fig(pose, blink)]}

def _s45_states():
    jobs = [(dict(), {"backA": "full"}), (dict(mouths=1), {"backB": "full"}), (dict(part="wall"), {"wall": "t"}), (dict(part="front"), {"front": "t"})]
    for p in ("up", "wall", "hands"):
        jobs += [(dict(part="fig", pose=p), {p: "t"}), (dict(part="fig", pose=p, blink=True), {p + "_b": "t"})]
    return cel_states("s45v3", _s45_build, jobs, deps=(_s45_build, _s45_back, _s45_wall, _s45_fig, lit, headband), v=2)

def shot45(c, f, st):
    S = _s45_states()
    key = "up"
    if swapped(st, "climber", "eyes_to_wall", S45_EYES, f, others=("hands_on_wall",)): key = "wall"
    if swapped(st, "climber", "hands_on_wall", S45_HANDS, f): key = "hands"
    if blink_on(st, "climber"): key += "_b"
    talk = (f // 8) % 2 and (key[:5] != "hands" or f < S45_HANDS + 24)
    with cam(c, st):
        C.put(c, S["backB" if talk else "backA"])
        C.put(c, S["wall"])
        C.put(c, S[key], dy=breath(f, 2.5, 120))
        C.put(c, S["front"])


# ---------------------------------------------------------------- 46: the climb, from the rim straight down the wall; the sunrise line slides down
S46_CLIMB, S46_LINE = 4665, 4723
S46_HEAD = (540, 760, 2.3)
# hold k: (gripping side, its elbow, its wrist), (resting side, elbow, wrist) in doodle body units; the gripping hand is high on a root,
# the resting hand flat on a stone at shoulder height; the two alternate on the beats
S46_POSE = {1: dict(grip=(-1, (-215, 40), (-190, -185)), rest=(1, (215, 250), (235, 140)), yaw=6),
            2: dict(grip=(1, (215, 40), (190, -185)), rest=(-1, (-215, 250), (-235, 140)), yaw=-6)}

def _s46_hand_px(side, wrist):
    """screen position of a doodle wrist (reach .8 from the shoulder) for the climber's head and scale"""
    hx, hy, s_ = S46_HEAD
    sx, sy = (-62 if side < 0 else 62), 138
    return hx + s_ * (sx + .8 * (wrist[0] - sx)), hy + s_ * (sy + .8 * (wrist[1] - sy))

def _s46_wall(c):
    set_light(0, -1.0)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), F._fill(F.PIT_BANDS[0]))
    for i, col in enumerate(F.PIT_BANDS):
        y0 = 120 + i * 235
        q = F._smooth([(-60, y0)] + [(x, y0 + 20 * math.sin(x / 130 + i * 1.7)) for x in np.linspace(60, 1020, 8)] + [(1140, y0), (1140, H + 60), (-60, H + 60)], True, k=.12)
        F.inked(c, q, col, F.SET_W)
        F.soil_marks(c, q, 0, y0, W, y0 + 235, F._shade(col, .9), n=50, seed=470 + i, s=1.2)
    for i, (x, y, r) in enumerate(((150, 980, 40), (640, 260, 30), (960, 1500, 44))):
        F.stone_cel(c, x, y, r, r * .7, col="#a89c94", seed=i + 80)
    F.root_cel(c, [(-30, 200), (160, 150), (330, 190)], w=22, seed=11)
    lip = [(x, 110 + 12 * math.sin(x / 70)) for x in np.linspace(-60, 1140, 28)]
    turf = F._smooth(lip + [(1140, -60), (-60, -60)], True, k=.12)
    F.inked(c, turf, "#6aa040", F.SET_W)
    for i, (x, y) in enumerate(lip[::2]): F.tuft_cel(c, x, y + 20, 1.4, "#5aa83e", seed=700 + i, n=6, lean=0)

def _s46_holds(hold, part):
    """part 'under': the resting hand's stone and the grip root's ends (under the figure); 'over': the root band across the
    gripping fist's fingers (the hand closes round it)"""
    P = S46_POSE[hold]
    gx, gy = _s46_hand_px(P["grip"][0], P["grip"][2]); rx, ry = _s46_hand_px(P["rest"][0], P["rest"][2])
    def fn(c):
        if part == "under":
            F.stone_cel(c, rx + (40 if rx > 540 else -40), ry + 80, 150, 84, col="#b0a294", seed=46 + hold)
            F.root_cel(c, [(gx - 360, gy - 10), (gx - 140, gy - 30), (gx + 140, gy - 20), (gx + 380, gy + 10)], w=30, seed=12 + hold, twigs=2)
        else:
            F.root_cel(c, [(gx - 95, gy - 12), (gx, gy - 26), (gx + 95, gy - 14)], w=30, seed=12 + hold, twigs=0)
    return draw(fn)

def _s46_fig(hold=1):
    P = S46_POSE[hold]; hx, hy, s_ = S46_HEAD
    gs, ge, gw = P["grip"]; rs, re_, rw = P["rest"]
    arms = sorted([(gs, dict(pts=darm(gs, ge, gw), hand="fist")), (rs, dict(pts=darm(rs, re_, rw), hand="open"))])
    def fn(c):
        person(c, hx, hy, s_, head=who_(CLIMBER, yaw=P["yaw"], pitch=-22, eyes="up", brows="angry", mouth="grit"),
               body=dict(CL_BODY), arms=[a for _, a in arms], legs=(None, None))
    return lit(draw(fn), light=(0, -1), rim="#ffd8a8", ink_px=10, rim_px=7, grad=.26)

def _s46_front(c):
    """the wall in front of her lower body (she is flat against it; the strata bulge out below her chest)"""
    p = F._smooth([(-60, 1560), (200, 1500), (540, 1530), (880, 1490), (1140, 1540), (1140, H + 60), (-60, H + 60)], True, k=.14)
    F.inked(c, p, F.PIT_BANDS[5], F.SET_W + 1)
    q = F._smooth([(-60, 1700), (300, 1680), (700, 1720), (1140, 1690), (1140, H + 60), (-60, H + 60)], True, k=.14)
    F.inked(c, q, F.PIT_BANDS[6], F.SET_W)
    F.soil_marks(c, p, 0, 1500, W, H, F._shade(F.PIT_BANDS[5], .9), n=60, seed=46, s=1.3)
    for i, (x, y, r) in enumerate(((180, 1600, 52), (760, 1620, 60), (980, 1820, 48), (420, 1830, 40))):
        F.stone_cel(c, x, y, r, r * .66, col="#a89c94", seed=i + 90)
    F.root_cel(c, [(-30, 1560), (160, 1640), (300, 1780)], w=20, seed=13)

def _s46_build(hold=1, lit_=False):
    wall = draw(_s46_wall)
    fig = _s46_fig(hold)
    sh = cv2.GaussianBlur(np.roll(np.roll(fig[1], 22, 0), 14, 1), (0, 0), 2) * .3
    shadow = (np.zeros((H, W, 3), np.float32) + np.array([.2, .14, .26], np.float32), sh)
    items = [wall, _s46_holds(hold, "under"), shadow, fig, _s46_holds(hold, "over"), draw(_s46_front)]
    if lit_:          # the sunrise: warm light on what it touches (the wall top, her face, the high hand): a gentle warm lift, not an orange wash
        rgb, a = compose(items)
        rgb = np.clip(rgb * np.array([1.08, 1.02, .9], np.float32) + np.array([.07, .04, .0], np.float32), 0, 1)
        return {"full": [(rgb, a)]}
    return {"full": items}

def _s46_states():
    jobs = [(dict(hold=1), {"h1": "full"}), (dict(hold=2), {"h2": "full"}), (dict(hold=2, lit_=True), {"h2_lit": "full"})]
    return cel_states("s46v3", _s46_build, jobs, deps=(_s46_build, _s46_wall, _s46_fig, _s46_holds, _s46_front, _s46_hand_px, headband, lit), v=2)

def shot46(c, f, st):
    S = _s46_states()
    up = swapped(st, "climber", "climb_2", S46_CLIMB, f)
    a = (st.get("actors") or {}).get("climber") or {}
    li = (st.get("light") or {}).get("sunline")
    t = float(li) if (li is not None and st.get("beats")) else prog(f, S46_LINE, 16)
    with cam(c, st):
        C.put(c, S["h2" if up else "h1"])
        if t > 0 and up:
            y = -60 + t * 1060           # the sunrise band slides down to just under her chin: the wall top, the high hand, her face
            c.save(); c.clipRect(skia.Rect(0, -100, W, y)); C.put(c, S["h2_lit"]); c.restore()
            c.drawLine(-20, y, W + 20, y, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, .86, .56, .6), StrokeWidth=4))


# ---------------------------------------------------------------- 47: she climbs out into the sunrise; frog 2 small on the moss, watching
S47_LIP = 1170

def _s47_back(c):
    set_light(-.6, -.8)
    F.sky_cel(c, horizon=860, sun=(260, 380, 52), clouds=[(700, 180, .7), (300, 120, .45)], **sky_dawn(1.0, sun_col="#fff2c8"))
    F.sun_glow(c, 260, 380, 52, col="#fff0c8")
    F.hills_cel(c, 760, "#c8a0a0", amp=80, seed=47, step=260, w=4)
    F.treeline_cel(c, 830, col="#8a8070", seed=48, lw=4.5, h=(80, 150))
    for x, w_, cl in ((140, 56, "#a88a7a"), (960, 66, "#a88a7a")):
        F.trunk_cel(c, x, 880, -40, w_, col=cl, seed=x, lw=4.5)
    meadow(c, 860, near="#5a8a34", far="#a8b468", seed=47, tufts=6, stones=2)
    pit_mouth(c, 520, 1060, 620, 120, seed=47)
    F.trunk_cel(c, 1050, 1000, -60, 130, col="#7a5440", seed=21)
    F.canopy_cel(c, 1000, -20, 2.0, "#3f7a34", seed=22); F.canopy_cel(c, 40, -40, 1.9, "#468036", seed=23)

def _s47_front(c):
    lip = [(x, S47_LIP + 10 * math.sin(x / 90.0)) for x in np.linspace(-60, 1140, 30)]
    p = F._smooth(lip + [(1140, H + 60), (-60, H + 60)], True, k=.12)
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, S47_LIP), (0, H)], colors=[F._col("#a8b468"), F._col("#4f8a34")])))
    F.soil_marks(c, p, -60, S47_LIP, 1140, H, "#7a9a44", n=140, seed=47, s=1.3)
    c.drawPath(p, F._stroke(INKC, F.SET_W + 1))
    F.grass_band(c, S47_LIP + 8, s=1.0, col="#6a9a40", seed=471, step=56)
    r = random.Random(47)
    for i in range(12):
        y = S47_LIP + 120 + r.random() * 600; F.tuft_cel(c, r.uniform(0, W), y, 1.0 + (y - S47_LIP) / 500, "#5aa83e", seed=800 + i, n=6)
    for x, y, s_, cap in ((900, 1300, .8, "#d8483a"), (950, 1320, .55, "#e8a03c")): F.mushroom_cel(c, x, y, s_, cap=cap)
    F.stone_cel(c, 160, 1500, 50, 34, col="#a89c94", seed=3)
    F.leaves_cel(c, -30, 1960, 1.6, -60, "#2f6a2c", n=6, seed=2); F.leaves_cel(c, 1110, 1980, 1.5, -125, "#3a7a30", n=6, seed=5)
    F.fern_cel(c, (-40, 1700), (300, 1500), w=110, col="#3f8a34", seed=2, lw=5.5)
    F.grass_band(c, 1905, s=1.8, col="#4f9a3a", seed=9, step=60)

def _s47_fig(up=False):
    if up:
        hx, hy, s_ = 470, 720, 1.8
        arms = [dict(pts=darm(-1, (-170, 300), (-210, 450)), hand="open"), dict(pts=darm(1, (170, 300), (210, 450)), hand="open")]
        hd = who_(CLIMBER, yaw=14, pitch=4, eyes="happy", brows="flat", mouth="smile")
    else:
        hx, hy, s_ = 470, 980, 1.8
        arms = [dict(pts=darm(-1, (-250, 110), (-90, 95)), hand="open"), dict(pts=darm(1, (250, 110), (90, 95)), hand="open")]
        hd = who_(CLIMBER, yaw=14, pitch=0, eyes="wide", brows="up", mouth="o")
    def body(c):
        person(c, hx, hy, s_, head=hd, body=CL_BODY, arms=[])
    def fore(c):       # only what lies ON the lip and above it (the long hair behind the lip stays in the body layer)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-10, -10, W + 10, S47_LIP + 70))
        person(c, hx, hy, s_, head=hd, body=CL_BODY, arms=arms, body_on=False)
        c.restore()
    return lit(draw(body), light=(-.6, -.8), rim="#ffd8a0", ink_px=10, rim_px=7, grad=.26), lit(draw(fore), light=(-.6, -.8), rim="#ffd8a0", ink_px=10, rim_px=7, grad=.26)

def _s47_build(part="fig", up=False, lids=0.0):
    if part == "set": return {"back": [draw(_s47_back)], "front": [draw(_s47_front)]}
    if part == "frog":
        face = FACE("closed") if lids > .8 else FACE("watch", lid=.25 + .6 * lids, look=(-.4, .2), corners=.6)
        f2 = frog("frog2", 34, -2, 880, 1060, 150, face, rim="#ffd890")
        return {"t": [shadows_of(f2), f2]}
    body, fore = _s47_fig(up)
    return {"body": [body], "fore": [fore]}

def _s47_states():
    jobs = [(dict(part="set"), {"back": "back", "front": "front"}), (dict(), {"b0": "body", "a0": "fore"}), (dict(up=True), {"b1": "body", "a1": "fore"}),
            (dict(part="frog"), {"f2": "t"}), (dict(part="frog", lids=.5), {"f2_half": "t"}), (dict(part="frog", lids=1.0), {"f2_shut": "t"})]
    def make():
        out = {}
        for kw, ex in jobs:
            parts = _s47_build(**kw)
            for nm, tag in ex.items():
                rgb, a = compose(parts[tag])
                out[nm] = C.rgba8(rgb) if tag == "back" else C.sprite_of(rgb, a, pad=3)
        return out
    return C.kept("s47v3", make, deps=(_s47_build, _s47_back, _s47_front, _s47_fig, frog, feet_shadows, pit_mouth, meadow, lit, headband), v=2)

def shot47(c, f, st):
    S = _s47_states()
    up = swapped(st, "climber", "rise_out", 4841, f)
    a = (st.get("actors") or {}).get("climber") or {}
    dy = float(a.get("dy") or 0.0)
    lids = chan(st, "frog2", "lids", None)
    if lids is None: lids = math.sin(math.pi * min(1, max(0, (f - 4861) / 14.0))) if 4861 <= f < 4875 else 0.0
    k = "1" if up else "0"
    with cam(c, st):
        C.put(c, S["back"])
        C.put(c, S["b" + k], dy=dy)
        C.put(c, S["front"])
        C.put(c, S["a" + k], dy=dy)
        C.put(c, S["f2_shut" if lids > .8 else "f2_half" if lids > .35 else "f2"])


SHOTS = {1: shot1, 2: shot2, 3: shot3, 30: shot30, 31: shot31, 32: shot32, 33: shot33, 34: shot34, 35: shot35, 36: shot36, 37: shot37, 38: shot38,
         42: shot42, 43: shot43, 44: shot44, 45: shot45, 46: shot46, 47: shot47}
