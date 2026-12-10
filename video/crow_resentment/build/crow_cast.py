"""crow_cast.py - THE SHARED CAST FILE of crow_resentment. OWNER: Artist A. B and C import it READ-ONLY (import crow_cast as CC) and ask A
for changes. Built on agents/artist/kit/depthlight.py; the helpers in the first part are COPIED from video/genius_habits/build/genius_cast.py
(Cam, form_m, the ball head and face, hair on the ball, beanie, arms, folds, Keeper, put, grade_params / finish, clouds), never imported.

CAST_READY = True below means the crow and the boy are usable and the API is frozen (only additions from now on).

API (all painters draw into a depthlight Plane `p`; L = light direction TO the key (x right, y down, z toward the viewer);
rd = 2D screen direction toward the back light, i.e. the rim side; ink in px):
  PAL                         the ONE shared yard palette (sky, lawn, snow, fence, door, window, wall, stone, crow, boy) - never pick by eye
  Crow(pose, cond, head_yaw, head_pitch, head_roll, crest, brow, eyes, membrane, beak, snow_cap, frost, wing, seed, catch, look)
        .paint(p, cam, L, rd, ink=9, rim=RIM_GOLD, M=None, rim_px=None, rim_k=1, detail=1)  -> self (.head_px, .eye_xy, .eye_r, .beak_tip, .mask)
      pose  perch | hunch (stake-out) | lockon (sleek, crest up, glare brow; turn the head with head_yaw/head_roll so ONE eye faces the
            target) | dive | fly | flare (scold: beak=1) | lying (Artist C: pass M=(origin, heading, scale, roll=90) and cond='dead')
      cond  sleek | hunched | puffed | thin | frost_thin | dead ;  brow flat | glare | soft ;  eyes open | half | closed
      crow units: head radius 1, perch top at y 0, the crow ~6 units tall.  crow_cam(view_yaw, view_pitch, cx, cy, px_per_unit,
      anchor=(0, 3, 0)) puts the anchor at screen (cx, cy) (view_yaw 0 = in front, 90 = its left side -> profile facing screen LEFT,
      -90 -> facing RIGHT, 180 = behind; view_pitch + = from above). RIM_GOLD (autumn) / RIM_SILVER (winter, from shot 26).
  BSPEC(**face)               the boy's face spec: eyes open|wide|closed|happy|squint, lid, brows calm|angry|sad|up|raised, mouth smile|flat|
                              frown|open|o|grit|laugh|talk, look (x, y)
  boy(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, bottom=6.5, arms=[dict(sh='near'|'far'|'left'|'right'|(x,y), hand=(x,y), bend,
      hold=fn(p, hand), hand_under=fn(p, hand), front, before_head, hr)], legs=None | dict(hem, ground, stance, tiptoe, bend), cap=True,
      bobble_dx, bobble_dy, head=True)  -> anchors.  Chest-up: keep hy + r*bottom > 1920.  yaw + turns him to screen RIGHT; at
      |yaw| > 120 the cap, ear and nape carry the rear view (never a blank egg).
  boy_head(...), bobble_cap(...), bobble(p, x, y, r, L, rd)   (the cap flying off: bobble_cap(..., on_head=False) / your own)
  coat_arm(p, sh, hand, L, rd, hr, ...)  a raincoat sleeve + ball hand on its own
  stone(p, x, y, rx, L, rd, ink, rot, band, dust, view='side'|'top')   the flat warm-grey pebble with the pale band
  stone_smear(p, x0, y0, x1, y1, w, L)  the thrown stone with its streak
  source_tag(c, text, p)      the screen-fixed source plate (cream on dark, cap 38 px, x 80 y 236); draw OUTSIDE scenelib.camera
  Keeper(folder, version), put(c, item, ...), grade_params(img, median), finish(img, L, prm, occl, chroma), light_pass(...)
        the kept-picture cache and the depthlight finish with ONE fixed grade per shot (black point <= .05)
  restore(img, mask, sat=1.6)  give a character's region its saturation back after the grade (the crow's sheen, the red cap)
  Yard(), Yard.cam(name), Yard.render(cam, season, tod, stone, feeder, ...)   the yard as ONE 3D layout (see its docstring)
  Crow(..., species='crow'|'jay'|'sparrow', hold=None|'acorn'|'feather'|'worm')   other birds share the crow's build and paint;
      jay(**kw) = Crow(species='jay', crest=.3) (paint with M scale ~.85 of a crow), sparrow(**kw) (M scale ~.45), roost_crow(**kw) (pose fly).
      A sparrow's head in a nest-box hole: paint it and clip/cover with your hole (the head is at Crow.hc, Crow.hpt(...)).
  worm(p, pts, w, L, rd, ink, rim, lift=0..1, phase=0..1)   a pink segmented earthworm along a 2D spine (head end first, no eyes)
  snail(p, x, y, s, L, rd, ink, rim, facing=+1|-1, stretch, eyes)   a small amber-shelled garden snail, side view, foot on y
  boy(..., jumper=True, cap=False)   the boy in his mustard knit jumper (B 25); coat_arm(..., jumper=True) for the sleeves
  Yard.crow_anchor(cam, P=None) -> dict(feet, ppu, M)   where a crow on the post lands in a yard camera (Crow.paint(..., M=M))
Change log (announce every change here):
  2026-12-10  first release (crow, boy, stone, source_tag); Yard and the other animals follow, under these names.
  2026-12-10  + species/hold on Crow, jay, sparrow, roost_crow, worm, snail, boy(jumper=), Yard.crow_anchor. No existing signature changed.
              coat_arm: the sleeve now ends one hand radius short of the hand (no gap between cuff and ball on long arms).
  2026-12-10b (lead gate) Crow pose 'lying' now has its own build (feet forward, toes curled, head dropped, wing loose) and paint() rolls
              it 90 deg when M has no roll; snow_cap sits on the crown (no gap); sparrow beak short, conical, brown-grey; hold='feather'
              is a real vane hanging from the beak; boy(jumper=True) has shoulder seams, a ribbed hem at the hip and navy trousers below.
              No signature changed. snow_cap is now a soft pad on the crown (lower and wider), not a tall egg.
              `crest` is a float: the beats' lock-on channel 0 -> 1.08 -> 1 can be passed straight in.
No grain anywhere."""
CAST_READY = True
import sys, math, os
import numpy as np, cv2, skia

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = D.W, D.H
INK = (0.20, 0.15, 0.17)          # warm tinted ink: after the bucket tone curve it lands near the reference line (33,26,29)
PUPIL = D.INK
RIM = "#ffcf8a"


# ====================================================================== small helpers
def v3(*a): return np.array(a, np.float64)
def unit(v):
    v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def rotv(v, axis, deg):
    """rotate vector v about axis (Rodrigues)"""
    k = unit(axis); a = math.radians(deg); v = np.asarray(v, float)
    return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * (k @ v) * (1 - math.cos(a))

def hull(pts):
    pts = np.asarray(pts, np.float32)
    h = cv2.convexHull(pts.reshape(-1, 1, 2)).reshape(-1, 2)
    return poly([tuple(map(float, p)) for p in h])

def mask_path(a, x0=0, y0=0, thr=.5):
    """raster alpha -> skia path (outer contours + holes)"""
    m = (a > thr).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for c in cs:
        c = c.reshape(-1, 2)
        if len(c) < 3: continue
        c = cv2.approxPolyDP(c.reshape(-1, 1, 2).astype(np.float32), .6, True).reshape(-1, 2)
        if len(c) < 3: continue
        p.moveTo(float(c[0][0] + x0 + .5), float(c[0][1] + y0 + .5))
        for q in c[1:]: p.lineTo(float(q[0] + x0 + .5), float(q[1] + y0 + .5))
        p.close()
    return p

def full_mask(a):
    """a full-frame alpha as a Mask"""
    return Mask(a.astype(np.float32), 0, 0)

def form_m(pl, m, col, light=(-.5, -.6, .65), shade=None, core=.08, core_soft=1.2, grad=.55, bounce=None, bounce_k=.35,
           rim=None, rim_k=1.0, rim_dir=None, rim_px=10, spec=None, env=None, ink=12, ink_col=INK, ao=0.0, ao_r=18,
           ao_col=(.35, .28, .32), R=None, smooth=.22, normals=None, alpha=1.0):
    """depthlight.form() for a Mask (built per pixel). normals: optional (h,w,3) array in the mask's box."""
    if ao:
        o = cv2.GaussianBlur(m.a, (0, 0), ao_r * .5)
        pl.multiply(Mask(np.clip(o * 1.6, 0, 1) * ao, m.x0, m.y0), ao_col)
    n = normals if normals is not None else D.dome(m, R, smooth)
    L = D.norm3(light)
    ndl = n[..., 0] * L[0] + n[..., 1] * L[1] + n[..., 2] * L[2]
    base = np.array(D.C(col), np.float32)
    sh = np.array(D.C(shade) if shade is not None else D.mul(col, (.58, .52, .64)), np.float32)
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = base * (1 - grad * 0.32 + grad * 0.5 * s)
    if env is not None:
        e = D.ramp(np.clip(n[..., 1] * .5 + .5, 0, 1), [(0, env[0]), (.55, env[1]), (1, env[2])])
        lit = lit * .45 + e * .55
    if core is not None:
        hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
        shadow = sh * (0.85 + 0.25 * s)
        if bounce is not None:
            bb = np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
            shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
        out = shadow * (1 - hard) + lit * hard
    else:
        out = lit
    if spec is not None:
        k, p_ = spec if isinstance(spec, tuple) else (spec, 30)
        Hh = D.norm3(L + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-L[0], -L[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a * alpha)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def ink_mask(pl, m, w, col=INK, alpha=1.0):
    p = mask_path(m.a, m.x0, m.y0)
    if not p.isEmpty(): pl.ink(p, w, col, alpha=alpha)

def path_mask(path):
    return rast(path)

def shadow_on(pl, shape, alpha=.6, blur=8, col=(.45, .36, .42)):
    """soft contact / cast shadow multiplied onto what is already painted"""
    pl.multiply(shape, col, alpha=alpha, blur=blur)


# ====================================================================== camera
class Cam:
    """pinhole camera. world: x right, y up, z forward. screen y down."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        self.e = v3(*eye); self.fwd = unit(v3(*target) - self.e)
        r = unit(np.cross(self.fwd, up)); u = np.cross(r, self.fwd)
        if roll: r, u = rotv(r, self.fwd, roll), rotv(u, self.fwd, roll)
        self.r, self.u, self.f, self.cx, self.cy = r, u, f, cx, cy
    def cam(self, P):
        d = np.asarray(P, float) - self.e
        return np.array([d @ self.r, d @ self.u, d @ self.fwd])
    def pt(self, P):
        c = self.cam(P); z = max(c[2], 1e-3)
        return (float(self.cx + self.f * c[0] / z), float(self.cy - self.f * c[1] / z))
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return float(self.f * r / max(self.depth(P), 1e-3))
    def light(self, Lw):
        """world direction TO the light -> depthlight light (x right, y down, z toward the viewer)"""
        L = unit(Lw); return (float(L @ self.r), float(-(L @ self.u)), float(-(L @ self.fwd)))
    def sdir(self, P, Q):
        """screen direction from P to Q (both world)"""
        a, b = np.array(self.pt(P)), np.array(self.pt(Q)); d = b - a
        return tuple(d / (np.linalg.norm(d) + 1e-9))
    def facing(self, P, n):
        return float(unit(n) @ unit(self.e - np.asarray(P, float)))


# ====================================================================== the crab
def ik2(B, T, a, b, hint):
    B, T = np.asarray(B, float), np.asarray(T, float)
    d = T - B; L = np.linalg.norm(d); dirn = d / (L + 1e-9)
    L = min(max(L, abs(a - b) + 1e-4), a + b - 1e-4)
    T2 = B + dirn * L
    along = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - along * along))
    hv = np.asarray(hint, float); perp = unit(hv - (hv @ dirn) * dirn)
    return B + dirn * along + perp * h, T2

def tube_path(cam, A, B, ra, rb, n=20):
    pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B))
    sa, sb = cam.rad(A, ra), cam.rad(B, rb)
    pts = [pa + sa * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    pts += [pb + sb * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return hull(pts)

def ellipsoid_path(cam, C, axes, n=14):
    """axes: three world vectors (semi-axes)"""
    pts = []
    for th in np.linspace(0, math.pi, n):
        for ph in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            P = C + axes[0] * math.cos(th) + axes[1] * math.sin(th) * math.cos(ph) + axes[2] * math.sin(th) * math.sin(ph)
            pts.append(cam.pt(P))
    return hull(pts)



# ====================================================================== the house head on the ball
def sphere_grid(hx, hy, r, yaw=0.0, pitch=0.0, scale=1.0, pad=4):
    """per-pixel sphere of radius r*scale at (hx,hy). Returns (x0,y0, inside, lon, lat, n(camera, y down)) in a box.
    yaw + turns the face toward screen RIGHT; pitch + tips the face DOWN (we see the crown)."""
    R = r * scale
    x0, y0 = int(math.floor(hx - R - pad)), int(math.floor(hy - R - pad))
    x1, y1 = int(math.ceil(hx + R + pad)), int(math.ceil(hy + R + pad))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    u = (xx + .5 - hx) / R; v = (yy + .5 - hy) / R
    rr = u * u + v * v
    ins = np.clip((1 - np.sqrt(rr)) * R + .5, 0, 1)
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    X, Y, Z = u, -v, z
    p, a = math.radians(pitch), math.radians(yaw)
    # camera = Rx(p) Ry(a) head  (pitch + tips the face down); invert: pitch first, then yaw
    Yp = Y * math.cos(p) + Z * math.sin(p)
    Zp = -Y * math.sin(p) + Z * math.cos(p)
    Xh = X * math.cos(a) - Zp * math.sin(a)
    Zh = X * math.sin(a) + Zp * math.cos(a)
    lon = np.degrees(np.arctan2(Xh, Zh)); lat = np.degrees(np.arcsin(np.clip(Yp, -1, 1)))
    n = np.dstack([u, v, z]).astype(np.float32)
    return x0, y0, ins.astype(np.float32), lon.astype(np.float32), lat.astype(np.float32), n

def on_ball(hx, hy, r, lon, lat, yaw=0.0, pitch=0.0):
    """head-surface point (lon,lat deg; lon 0 = face centre, + toward the head's left = screen right at yaw 0)
    -> screen (x, y, facing z)"""
    la, lo = math.radians(lat), math.radians(lon)
    X, Y, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2

def _check_ball():
    # consistency: a face point projected by on_ball must come back with the same lon/lat from sphere_grid
    hx, hy, r = 200, 200, 100
    for yaw, pitch in [(0, 0), (30, 0), (-40, 15), (60, -20)]:
        x, y, z = on_ball(hx, hy, r, 20, 10, yaw, pitch)
        g = sphere_grid(hx, hy, r, yaw, pitch)
        j, i = int(x - g[0]), int(y - g[1])
        assert abs(g[3][i, j] - 20) < 3 and abs(g[4][i, j] - 10) < 3, (yaw, pitch, g[3][i, j], g[4][i, j])


SKIN, SKIN_SH = "#f4ede6", "#bba7a8"

def region_mask(g, fn, scale_from=None):
    x0, y0, ins, lon, lat, n = g
    a = ins * fn(lon, lat).astype(np.float32)
    return Mask(a, x0, y0)

def head(pl, hx, hy, r, yaw=0.0, pitch=0.0, light=(.5, -.6, .6), rim=RIM, rim_dir=None, ink=12.0, spec=None, skin=SKIN,
         shade=SKIN_SH, ao=.6, under=None, over=None, face=True):
    """the white ball head. spec: dict(eyes=..., brows=..., mouth=..., marks=...). under(pl, g) draws behind the ball
    (hat backs, hair volume behind), over(pl, g) draws on/over it (hair, hats, beards) before the face if face_first False.
    Returns a dict of useful points."""
    spec = spec or {}
    m = form(pl, ellipse(hx, hy, r, r * .985), skin, light=light, shade=shade, core=.2, grad=.75, bounce="#dcb49a",
             bounce_k=.5, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .06), ink=ink, ao=ao, ao_r=max(8, r * .13))
    out = dict(m=m, hx=hx, hy=hy, r=r, yaw=yaw, pitch=pitch)
    if face: draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin)
    return out

def draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin=SKIN):
    hm = rast(ellipse(hx, hy, r - ink * .3, r - ink * .3)).full()
    ex_lon, e_lat = spec.get("eye_lon", 26), spec.get("eye_lat", -2)
    mood = spec.get("eyes", "open")
    iris = spec.get("iris", "#5a3a26")
    look = spec.get("look", (0, 0))
    detailed = r >= 60 and mood not in ("closed", "happy", "squint")
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat, yaw, pitch)
        if z < .12: continue
        sq = max(.25, z)
        rx, ry = r * .115 * sq ** .8, r * .16
        if mood in ("closed", "happy", "squint"):
            bend = -1 if mood == "happy" else (1 if mood == "closed" else 0)
            pts = [(x - rx * 1.2, y + bend * ry * .25), (x, y - bend * ry * .35), (x + rx * 1.2, y + bend * ry * .25)]
            pl.stroke(pts, max(3, r * .045), max(3, r * .045), INK, clip=hm, taper=(.25, .25))
            continue
        lid = spec.get("lid", .12); tilt = spec.get("tilt", 0)
        # + tilt = inner end down (angry/determined); inner end is toward the face centre
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat, yaw, pitch)
        t_ = tilt * (1 if x < cxs else -1)
        if mood == "wide": rx, ry, lid = rx * 1.12, ry * 1.12, 0
        if detailed:
            D.eye(pl, x, y, rx, ry, iris=iris, look=look, lid=lid, lid_tilt=t_, skin=mix(skin, "#d8c8c4", .25), lw=max(3, r * .035))
        else:
            pl.flat(ellipse(x + look[0] * rx * .2, y, rx * .8, ry * .9), PUPIL, clip=hm)
    # brows
    bmood = spec.get("brows", "calm")
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat + 20, yaw, pitch)
        if z < .1: continue
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat + 20, yaw, pitch)
        inner = 1 if x < cxs else -1        # +1: inner end is to the right
        w = r * .17 * max(.3, z)
        dy_in = {"calm": 0, "angry": r * .11, "sad": -r * .07, "up": -r * .05, "smug": r * .02, "raised": -r * .09}.get(bmood, 0)
        dy_out = {"raised": -r * .05, "smug": -r * .04}.get(bmood, 0)
        if bmood == "skeptic" and sg == 1: dy_in, dy_out = -r * .08, -r * .05
        if bmood == "skeptic" and sg == -1: dy_in, dy_out = r * .03, 0
        pts = [(x - inner * w, y + dy_out), (x, y - r * .025 + (dy_in + dy_out) * .5), (x + inner * w, y + dy_in)]
        pl.stroke(pts, max(3, r * .05), max(2.5, r * .035), spec.get("brow_col", INK), clip=hm, taper=(.3, .25))
    # mouth
    mt = spec.get("mouth", "smile")
    mx, my, mz = on_ball(hx, hy, r, spec.get("mouth_lon", 0), spec.get("mouth_lat", -32), yaw, pitch)
    if mz > .05:
        w = r * .2 * max(.35, mz) * spec.get("mouth_w", 1.0)
        lw = max(3, r * .04)
        if mt == "smile":
            pl.stroke([(mx - w, my - r * .03), (mx, my + r * .04), (mx + w, my - r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "smirk":   # knowing: one corner up, tick
            sgn = spec.get("smirk_side", 1)
            pl.stroke([(mx - w, my + r * .0 * sgn), (mx - w * .1, my + r * .035), (mx + w * .9, my - r * .05)][::sgn], lw, lw * .8, INK, clip=hm, taper=(.3, .3))
            tx = mx + sgn * w * .95
            pl.stroke([(tx - sgn * r * .01, my - r * .08), (tx + sgn * r * .02, my - r * .02)], lw * .7, lw * .4, INK, clip=hm, taper=(.1, .5))
        elif mt == "flat":
            pl.stroke([(mx - w * .8, my), (mx + w * .8, my + r * .01)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "frown":
            pl.stroke([(mx - w * .8, my + r * .03), (mx, my - r * .02), (mx + w * .8, my + r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt in ("open", "talk", "laugh", "o", "grit"):
            hh = {"open": .12, "talk": .09, "laugh": .16, "o": .1, "grit": .085}[mt] * r
            ww = w * {"open": .85, "talk": .8, "laugh": 1.15, "o": .45, "grit": 1.35}[mt]
            if mt == "grit":   # clenched: a wide flat box with rounded ends
                shp = spline([(mx - ww, my - hh * .7), (mx + ww, my - hh * .9), (mx + ww * 1.05, my + hh * .6), (mx - ww * .95, my + hh * .8)], t=.35)
            elif mt == "laugh":
                shp = spline([(mx - ww, my - hh * .3), (mx + ww, my - hh * .3), (mx + ww * .6, my + hh * .55), (mx, my + hh * .8), (mx - ww * .6, my + hh * .55)], t=.7)
            else:
                shp = ellipse(mx, my, ww, hh)
            pl.flat(shp, "#5a2a30", clip=hm)
            sm = rast(shp).full() * hm
            if mt != "grit":
                pl.flat(ellipse(mx + ww * .1, my + hh * .55, ww * .6, hh * .45), "#d98a8a", clip=sm)
            if mt in ("laugh", "grit", "open"):
                pl.flat(poly([(mx - ww, my - hh * 1.2), (mx + ww, my - hh * 1.2), (mx + ww, my - hh * (.35 if mt != "grit" else -.2)), (mx - ww, my - hh * (.35 if mt != "grit" else -.2))]), "#fbf6ee", clip=sm)
            if mt == "grit":
                pl.flat(shp, "#fbf6ee", clip=hm)
                pl.stroke([(mx - ww * .95, my), (mx + ww, my - hh * .1)], lw * .6, lw * .6, INK, clip=sm, taper=(0, 0))
                for t in (-.5, 0, .5):
                    pl.stroke([(mx + ww * t, my - hh * .8), (mx + ww * t, my + hh * .7)], lw * .45, lw * .45, INK, alpha=.8, clip=sm, taper=(0, 0))
            pl.ink(shp, lw, INK)
    # ear on a turned head: shaded skin, an open C rim and an inner fold (never a closed oval: it reads as an eye)
    if spec.get("ears", True):
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 96, -6, yaw, pitch)
            if -.05 < z < .995:
                cxs = on_ball(hx, hy, r, 0, -6, yaw, pitch)[0]; out = 1 if x > cxs else (-1 if x < cxs - 1e-6 else (1 if yaw > 0 else -1))
                ew, eh = r * .13 * (1 - z * .3), r * .2
                ex_ = x + out * ew * .2
                pl.flat(ellipse(ex_, y, ew, eh), mix(skin, "#c8b0ac", .35))
                pl.stroke([(ex_ - out * ew * .2, y - eh * .95), (ex_ + out * ew * 1.0, y - eh * .3), (ex_ + out * ew * .7, y + eh * .7), (ex_ - out * ew * .1, y + eh * .95)],
                          max(3, r * .035), max(2, r * .025), INK, taper=(.2, .3))
                pl.stroke([(ex_ + out * ew * .1, y - eh * .4), (ex_ + out * ew * .45, y), (ex_ + out * ew * .1, y + eh * .35)], max(2, r * .022), 1.5, "#8a6a6a", alpha=.8, taper=(.3, .3))
    # marks: blush, sweat, wrinkles, crow's feet
    marks = spec.get("marks", ())
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * 40, -20, yaw, pitch)
        if "blush" in marks and z > .2:
            pl.flat(ellipse(x, y, r * .1 * z, r * .055), "#e8a39a", alpha=.55, clip=hm, blur=r * .02)
        x, y, z = on_ball(hx, hy, r, sg * (ex_lon + 21), e_lat + 1, yaw, pitch)
        if "crow" in marks and z > .15:
            cxs = on_ball(hx, hy, r, 0, 0, yaw, pitch)[0]; out = 1 if x > cxs else -1
            for k in (-1, 0, 1):
                pl.stroke([(x, y + k * r * .045), (x + out * r * .07 * z, y + k * r * .07)], max(2, r * .022), 1, "#7a6670", alpha=.8, clip=hm, taper=(0, .6))
        x, y, z = on_ball(hx, hy, r, sg * 36, -12, yaw, pitch)
        if "cheekline" in marks and z > .2:
            pl.stroke([(x, y - r * .06), (x + sg * r * .015, y + r * .06)], max(2, r * .022), 1, "#8a7680", alpha=.6, clip=hm, taper=(.3, .5))
    if "sweat" in marks:
        x, y, z = on_ball(hx, hy, r, spec.get("sweat_lon", 55), 35, yaw, pitch)
        dr = r * .07
        drop = spline([(x, y - dr * 2.2), (x + dr, y), (x, y + dr), (x - dr, y)], t=.8)
        pl.flat(drop, "#bfe2f0"); pl.flat(ellipse(x - dr * .3, y - dr * .1, dr * .25, dr * .4), "#ffffff", alpha=.9); pl.ink(drop, max(2, r * .025), "#2a4a5a")
    if "forehead" in marks:
        for k in range(2):
            pts = [on_ball(hx, hy, r, l, 34 + k * 7, yaw, pitch)[:2] for l in (-22, 0, 22)]
            pl.stroke(pts, max(2, r * .022), max(2, r * .022), "#8a7680", alpha=.6, clip=hm, taper=(.3, .3))


# ---------------------------------------------------------------- hair, hats, beards on the ball
def hair_region(hl_front=34, hl_side=8, hl_back=-48, temple=12, part=None):
    """hairline latitude as a function of lon (deg). returns fn(lon, lat)->mask"""
    def fn(lon, lat):
        a = np.abs(lon)
        hl = np.where(a < 40, hl_front - (hl_front - temple) * (a / 40) ** 2,
             np.where(a < 100, temple + (hl_side - temple) * (a - 40) / 60, hl_side + (hl_back - hl_side) * np.clip((a - 100) / 60, 0, 1)))
        return D.smoothstep(-1.5, 1.5, lat - hl)
    return fn

def paint_hair(pl, hx, hy, r, yaw, pitch, col, fn, light, rim=RIM, rim_dir=None, ink=12, vol=1.07, quiff=None, locks=6,
               seed=0, shade=None):
    """hair as a volume over the ball: the region fn on a sphere of radius r*vol, with a soft dome, shadow shape,
    a light streak and tapered locks."""
    g = sphere_grid(hx, hy, r, yaw, pitch, vol)
    m = region_mask(g, fn)
    if quiff is not None:   # a lock rising above the brow, drawn as an extra shape unioned in
        qx, qy, qz = on_ball(hx, hy, r * vol, quiff[0], quiff[1], yaw, pitch)
        q = rast(spline([(qx - r * .35, qy + r * .12), (qx - r * .2, qy - r * .2), (qx + r * .15, qy - r * .28), (qx + r * .42, qy - r * .1), (qx + r * .25, qy + r * .12)], t=.8))
        a = m.a.copy(); qq = q.crop_of(np.zeros((H, W), np.float32)) * 0
        full = np.maximum(m.full(), q.full())
        ys, xs = np.nonzero(full > .01)
        x0, y0 = xs.min() - 4, ys.min() - 4
        m = Mask(full[y0:ys.max() + 5, x0:xs.max() + 5].copy(), x0, y0)
    sh = shade or mix(col, "#1a1020", .5)
    form_m(pl, m, col, light=light, shade=sh, core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05), spec=(.25, 18),
           ink=ink, R=r * .35, smooth=.3)
    mm = m.full(); r_ = np.random.default_rng(seed)
    for i in range(locks):
        lo = r_.uniform(-80, 80); la = r_.uniform(30, 70)
        p0 = on_ball(hx, hy, r * vol, lo, la + 12, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + r_.uniform(-12, 12), la - 18, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], ((p0[0] + p1[0]) / 2 + r * .03, (p0[1] + p1[1]) / 2), p1[:2]], r * .035, 1.2, mix(col, "#120a14", .55), alpha=.7, clip=mm, taper=(.2, .6))
    for i in range(max(2, locks // 3)):
        lo = r_.uniform(-50, 30); p0 = on_ball(hx, hy, r * vol, lo, 62, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + 18, 44, yaw, pitch)
        if p0[2] > .2:
            pl.stroke([p0[:2], p1[:2]], r * .05, 1.5, mix(col, "#ffe6c8", .45), alpha=.55, clip=mm, taper=(.3, .6))
    return m

def beanie(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12, cuff_lo=26, cuff_hi=46, seed=0):
    """knitted watch cap: a ribbed folded cuff and a soft crown, sitting a little proud of the ball"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.08)
    crown = region_mask(g, lambda lo, la: D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo))))
    # crown bulge: a little higher than the ball
    form_m(pl, crown, mix(col, "#ffffff", .04), light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim,
           rim_dir=rim_dir, rim_px=max(4, r * .05), ink=ink, R=r * .45, smooth=.35)
    cm = crown.full()
    for lo in range(-170, 180, 14):   # knit ribs on the crown converge to the top
        pts = [on_ball(hx, hy, r * 1.08, lo, la, yaw, pitch) for la in (cuff_hi + 2, 70, 86)]
        if pts[0][2] < .05: continue
        pl.stroke([p[:2] for p in pts], max(2, r * .03), 1, mix(col, "#0a0610", .55), alpha=.45, clip=cm, taper=(0, .7))
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.12)
    cuff = region_mask(g2, lambda lo, la: D.smoothstep(cuff_lo - 1.5, cuff_lo + 1.5, la + 1.5 * np.cos(np.radians(lo))) *
                       (1 - D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo)))))
    form_m(pl, cuff, col, light=light, shade=mix(col, "#140c18", .5), core=.1, grad=.8, rim=rim, rim_dir=rim_dir,
           rim_px=max(4, r * .05), ink=ink, R=r * .12, smooth=.3)
    km = cuff.full()
    for lo in range(-176, 180, 8):    # vertical ribs on the cuff
        a = on_ball(hx, hy, r * 1.12, lo, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo, cuff_hi - 1, yaw, pitch)
        if a[2] < .05: continue
        pl.stroke([a[:2], b[:2]], max(2, r * .022), max(2, r * .022), mix(col, "#0a0610", .55), alpha=.55, clip=km, taper=(0, 0))
        a = on_ball(hx, hy, r * 1.12, lo + 4, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo + 4, cuff_hi - 1, yaw, pitch)
        pl.stroke([a[:2], b[:2]], max(1.5, r * .015), 1, mix(col, "#fff0d8", .35), alpha=.35, clip=km, taper=(0, 0))
    # brim shadow on the brow
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(cuff_lo - 9, cuff_lo - 3, la) * (np.abs(lo) < 100))
    pl.multiply(sh, (.62, .55, .62), alpha=.7, blur=2)
    return cuff

def short_beard(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=10, top=-40, moustache=True, seed=0, mcol=None):
    """trimmed beard on the jaw and chin, rising to sideburns at the ears; the mouth stays on bare skin above it.
    White beards on a white head need a grey body, ink and strands (army lesson)."""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.035)
    def fn(lo, la):
        a = np.abs(lo)
        lim = np.minimum(top + 30 * (a / 72) ** 2, -8)
        lim = np.where(a > 78, -8 - (a - 78) * 2.6, lim)      # the jaw line curves back down under the ear
        # scalloped lower edge is the ball's own edge; small wavy top
        lim = lim + 1.8 * np.sin(np.radians(lo) * 9)
        return (D.smoothstep(lim + 1.5, lim - 1.5, la) * D.smoothstep(104, 96, a)).astype(np.float32)
    m = region_mask(g, fn) if top > -90 else None          # top <= -90: moustache only
    if m is not None and m.a.max() < .1: m = None
    if m is None:
        top = -200
    else:
      form_m(pl, m, col, light=light, shade=mix(col, "#3a3040", .42), core=.12, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(3, r * .04),
           ink=ink, R=r * .18)
    mm = m.full() if m is not None else None; r_ = np.random.default_rng(seed)
    for i in range(26 if m is not None else 0):
        lo = r_.uniform(-88, 88); la = r_.uniform(-80, top + 30 * (abs(lo) / 72) ** 2 - 4)
        p0 = on_ball(hx, hy, r * 1.035, lo, la + 7, yaw, pitch); p1 = on_ball(hx, hy, r * 1.035, lo * .93, la - 9, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], p1[:2]], max(2, r * .022), 1, mix(col, "#3a3040", .6), alpha=.6, clip=mm, taper=(.2, .6))
    if moustache:
        mc = mcol or mix(col, "#ffffff", .08)
        for sg in (-1, 1):
            pts = [on_ball(hx, hy, r * 1.04, sg * l, la, yaw, pitch) for l, la in ((1, -22), (12, -21), (24, -25), (32, -32), (26, -33), (13, -28), (1, -27))]
            if min(p[2] for p in pts) < .05: continue
            shp = spline([p[:2] for p in pts], t=.8)
            form(pl, shp, mc, light=light, shade=mix(col, "#3a3040", .42), core=.15, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .8, R=r * .05)
    return m

def flat_cap(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    """newsboy cap: crown on the top of the ball + a short peak toward the face"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(26, 30, la + 10 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    cm = crown.full()
    for lo in (-60, -20, 20, 60):
        pts = [on_ball(hx, hy, r * 1.06, lo, la, yaw, pitch) for la in (40, 60, 80)]
        if pts[0][2] > .05: pl.stroke([p[:2] for p in pts], max(2, r * .025), 1, mix(col, "#0a0610", .5), alpha=.5, clip=cm, taper=(0, .5))
    # peak
    pts = [on_ball(hx, hy, r * 1.08, l, 36, yaw, pitch) for l in range(-55, 56, 10)]
    tip = [on_ball(hx, hy, r * 1.32, l * .8, 26, yaw, pitch) for l in range(55, -56, -10)]
    if np.mean([p[2] for p in pts]) > -.2:
        shp = poly([p[:2] for p in pts] + [p[:2] for p in tip])
        form(pl, shp, mix(col, "#000000", .15), light=light, shade=mix(col, "#0a0610", .55), core=.2, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .9, R=r * .08)
        sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(22, 30, la) * (np.abs(lo) < 70))
        pl.multiply(sh, (.6, .52, .6), alpha=.65, blur=3)

def cap_backwards(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(30, 34, la + 6 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    b = on_ball(hx, hy, r * 1.06, 0, 92, yaw, pitch)
    pl.flat(ellipse(b[0], b[1], r * .06, r * .04), mix(col, "#000000", .3))
    # strap opening at the front (cap turned back): small arch
    a = on_ball(hx, hy, r * 1.06, 0, 36, yaw, pitch)
    if a[2] > .1:
        pl.flat(spline([(a[0] - r * .12, a[1] + 2), (a[0], a[1] - r * .1), (a[0] + r * .12, a[1] + 2)], t=.8), mix(SKIN, "#c8b0a8", .3))


# ====================================================================== bodies
def bean(pl, cx, top, w, h, yaw, col, light, rim=RIM, rim_dir=None, ink=12, belly=1.0, shoulder=.72, depth=.8, R=None):
    """the house pear/bean torso seen at a yaw. top = shoulder line y, h = height to the hem, w = belly half-width.
    returns (path, dict of anchor points)"""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    for t in np.linspace(0, 1, 14):
        # front half-width and depth along the height: narrow shoulders, belly widest at .7
        wf = w * (shoulder + (belly - shoulder) * math.sin(min(1, t / .72) * math.pi / 2)) * (1 - .06 * max(0, t - .85) / .15)
        wd = wf * depth
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        bulge = (wd * .18 * math.sin(t * math.pi) ** 2) * math.sin(a)
        y = top + h * t
        pts_l.append((cx + bulge - hw, y)); pts_r.append((cx + bulge + hw, y))
    tp = top - w * .12
    shp = spline([(cx, tp)] + pts_r + [(cx + (pts_r[-1][0] - cx) * .6, top + h + w * .05)] + [(cx + (pts_l[-1][0] - cx) * .6, top + h + w * .05)] + pts_l[::-1], t=.85)
    return shp, dict(sh_l=pts_l[1], sh_r=pts_r[1], hip_l=pts_l[-1], hip_r=pts_r[-1], mid=(cx + w * math.sin(a) * depth, top + h * .5))

def arm(pl, sh, hand, col, light, hr, rim=RIM, rim_dir=None, ink=12, w=None, bend=.18, roll=None, skin=SKIN, cuff=None,
        sleeve_end=1.0, hand_col=None):
    """the arm as ONE silhouette: sleeve tube from the shoulder, bending smoothly, and the ball hand.
    roll: fraction along the arm where a rolled sleeve ends (bare white forearm after it). hr: hand radius."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    d = hand - sh; L = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (L + 1e-9)
    el = sh + d * .5 + nrm * L * bend
    w = w or hr * 1.25
    pts = [tuple(sh), tuple(el), tuple(hand)]
    sp = D.sample_spline(pts, 30)
    cloth_to = roll if roll is not None else sleeve_end
    k = max(2, int(len(sp) * cloth_to))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sleeve = D.taper_poly(cp if len(cp) > 2 else pts[:2], w * 2, w * 1.7, taper=(0, 0))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    if roll is not None:
        fp = [(x, y) for x, y, _, _ in sp[k - 2:]]
        forearm = D.taper_poly(fp, w * 1.45, w * 1.2, taper=(0, 0))
        skin_shape = D.path_union(forearm, ball)
        form(pl, skin_shape, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=hr)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=w)
        # the roll: a fat band
        x, y, tx, ty = sp[k - 1]
        nx, ny = -ty, tx
        band = D.taper_poly([(x - nx * w * 1.1 - tx * 4, y - ny * w * 1.1 - ty * 4), (x + tx * 3, y + ty * 3), (x + nx * w * 1.1 - tx * 4, y + ny * w * 1.1 - ty * 4)], w * .75, w * .75, taper=(.1, .1))
        form(pl, band, mix(col, "#ffffff", .1), light=light, shade=mix(col, "#140c18", .45), core=.12, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink * .8, R=w * .3)
    else:
        shp = D.path_union(sleeve, ball)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=0, R=w)
        form(pl, ball, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=0, R=hr)
        pl.ink(shp, ink)
        # sleeve mouth line where the hand comes out
        x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
        pl.stroke([(x - nx * w * .95, y - ny * w * .95), (x + tx * w * .15, y + ty * w * .15), (x + nx * w * .95, y + ny * w * .95)], ink * .5, ink * .5, INK, taper=(.1, .1))
    # elbow crease on the inside of the bend
    if bend and abs(bend) > .05:
        x, y, tx, ty = sp[len(sp) // 2]; nx, ny = -ty, tx
        sgn = 1 if bend > 0 else -1
        bx, by = x + nx * w * .9 * sgn, y + ny * w * .9 * sgn
        pl.stroke([(bx, by), (bx - nx * sgn * w * .5 - tx * w * .3, by - ny * sgn * w * .5 - ty * w * .3)], ink * .55, 1, INK, alpha=.85, taper=(0, .6))
    return el

def folds(pl, clip, lines, w=30, dark="#000000", lit="#ffffff", a=.5, blur=8, light2=(1, -1)):
    """cloth folds: a dark multiply trough plus a lit ridge offset toward the light"""
    for pts in lines:
        pl.stroke(pts, w * .25, w, dark, alpha=a, blur=blur, clip=clip, taper=(.4, .3))
        lx, ly = light2; n = math.hypot(lx, ly)
        pl.stroke([(x + lx / n * w * .45, y + ly / n * w * .45) for x, y in pts], w * .12, w * .45, lit, alpha=a * .6, blur=blur * .8, clip=clip, taper=(.4, .4))

def mottle(pl, clip, box, col, n=10, r=(30, 90), a=.18, seed=0):
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, rr = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(*r)
        pl.multiply(ellipse(x, y, rr, rr * r_.uniform(.5, 1)), D.C(col), alpha=a, blur=rr * .5, clip=clip)

def knit(pl, clip, box, col, step=26, a=.22):
    """cable-knit sweater texture: soft vertical cable chevrons"""
    x0, y0, x1, y1 = box
    for x in np.arange(x0, x1, step * 2):
        for y in np.arange(y0, y1, step):
            pl.stroke([(x - step * .4, y), (x, y + step * .55), (x + step * .4, y)], step * .22, step * .22, col, alpha=a, clip=clip, taper=(.2, .2))



# ====================================================================== lettering
_FONTS = {}
def font(size, name="ARLRDBD.TTF"):
    k = (name, size)
    if k not in _FONTS:
        if name.lower().endswith((".ttf", ".otf")):        # a font file from the kit's font folder (the caption font)
            import doodle; tf = doodle.face(name)
        else:
            tf = skia.Typeface(name) or skia.Typeface("Segoe UI")
        _FONTS[k] = skia.Font(tf, size)
    return _FONTS[k]

CAPTION_FONT = "ARLRDBD.TTF"      # the caption font of the army build (doodle.CAPTION_FONT)
def speech_line(img, text, x, y, size=58, col=(1, 1, 1), edge=9, anchor="center", name=CAPTION_FONT):
    """the spoken line beside the speaker: heavy caps, solid dark edge, soft glow. Drawn on the finished frame (RGB float)."""
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    f = font(size, name)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        wdt = f.measureText(ln)
        xx = x - wdt / 2 if anchor == "center" else (x if anchor == "left" else x - wdt)
        yy = y + i * size * 1.08
        blob = skia.TextBlob(ln, f)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawTextBlob(blob, xx, yy + 6, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.06, .05, .07, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=edge * 2,
                       StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, xx, yy, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1))
        c.drawTextBlob(blob, xx, yy, p)
    a = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    al = a[..., 3:4]; rgb = a[..., :3]
    return rgb + img * (1 - al)


# ====================================================================== the bucket from inside (ray cast)


def Lstar(img):
    lab = cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    return lab[..., 0].astype(np.float32) * 100 / 255

def grade18(img, median=34.0, p5=3.0, keep_white=.985):
    """measured on lookdev shot 18: L p5 ~2.4, median ~32, p95 ~94. Black point first, then one gamma that puts the median
    at the target; pure highlights stay (sun, glints)."""
    L = Lstar(img)
    b = np.percentile(img.max(axis=2), 1.0) * .9
    x = np.clip((img - b) / (1 - b), 0, 1)
    for _ in range(3):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3))
        g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]
        y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
        if abs(np.median(Lstar(x)) - median) < 1.5: break
    return x


# ------------------------------------------------------------------ clouds (shot-18 recipe, better)
def _c3(c): return np.array(D.C(c) if hasattr(D, "C") else D.hex2rgb(c), np.float32)

def cloud2(pl, cx, cy, w, h, sun, base="#a87088", lit="#ffd6a2", shade="#7e5a78", rim="#fff0cc", seed=0, n=16,
           soft=5.0, alpha=1.0, rim_k=1.0, flat_base=True):
    """a cloud bank shaded as ONE form (shot-18 recipe): union of lumps -> soft height field (distance, blurred) ->
    normals; diffuse toward the sun as a soft gradient over a firmer core, a back-light rim on the edge facing the sun,
    muted toward the base colour, soft feathered edge, flat feathered base, no ink. sun = (x, y) on screen."""
    rng = np.random.default_rng(seed)
    x0, x1 = int(max(0, cx - w / 2 - h)), int(min(W, cx + w / 2 + h))
    y0, y1 = int(max(0, cy - h * 1.6)), int(min(H, cy + h * .5))
    if x1 - x0 < 8 or y1 - y0 < 8: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for i in range(n):
        u = rng.random()
        r = h * (.3 + .6 * math.sin(u * math.pi)) * rng.uniform(.6, 1.1)
        x = cx - w / 2 + w * (.04 + .92 * u); y = cy - r * rng.uniform(.15, .45)
        m = np.maximum(m, (((xx - x) / (r * 1.25)) ** 2 + ((yy - y) / (r * .8)) ** 2 < 1).astype(np.float32))
    m8 = (m > .5).astype(np.uint8)
    dist = cv2.distanceTransform(m8, cv2.DIST_L2, 5).astype(np.float32)
    hgt = np.sqrt(np.clip(dist / (h * .55), 0, 1))
    hgt = cv2.GaussianBlur(hgt, (0, 0), max(2, h * .12))
    gy, gx = np.gradient(hgt)
    k = h * .5
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(gx)
    nn = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nn, ny / nn, nz / nn
    sx, sy = sun[0] - cx, sun[1] - (cy - h * .3); sl = math.hypot(sx, sy) + 1e-6; sx, sy = sx / sl, sy / sl
    ndl = nx * sx * .9 + ny * sy * .9 + nz * .25
    t = D.smoothstep(-.1, .55, ndl) * .75 + D.smoothstep(.08, .16, ndl) * .25
    # the side toward the sun also gets lighter overall (the bank's own gradient)
    side = np.clip(((xx - cx) * sx + (yy - cy) * sy) / (w * .5 + 1) * .5 + .5, 0, 1)
    t = np.clip(t * .8 + side * .3, 0, 1)
    cb, cl, cs, cr = _c3(base), _c3(lit), _c3(shade), _c3(rim)
    col = cs * (1 - t[..., None]) + cl * t[..., None]
    col = col * .72 + cb * .28
    a = cv2.GaussianBlur(m, (0, 0), soft)
    edge = np.clip(a * (1 - cv2.GaussianBlur(m, (0, 0), soft * .5) ** 4) * 2.5, 0, 1)    # thin band at the silhouette
    face = np.clip(-(gx * sx + gy * sy) * h * .8, 0, 1)                                     # ...on the sun side
    if flat_base:
        fb = D.smoothstep(cy + h * .3, cy - h * .1, yy); a = a * fb
        edge = edge * D.smoothstep(cy + h * .05, cy - h * .25, yy)
    col = col + cr * (edge * face * .55 * rim_k)[..., None]
    a = a * alpha
    pl.rgb[y0:y1, x0:x1] = col * a[..., None] + pl.rgb[y0:y1, x0:x1] * (1 - a[..., None])
    pl.a[y0:y1, x0:x1] = a + pl.a[y0:y1, x0:x1] * (1 - a)


def cloud_sky(pl, sun, bands, seed=0, tint=1.0):
    """a sky of layered banks like shot 18: bands = [(cy, h, count, base, lit, shade)] far (high, small) to near."""
    rng = np.random.default_rng(seed)
    for bi, (cy, h, count, base, lit, shade) in enumerate(bands):
        for k in range(count):
            w = rng.uniform(4, 9) * h
            cx = rng.uniform(-60, W + 60)
            if abs(cx - sun[0]) < h * 1.2 and abs(cy - sun[1]) < h * 2: cx += h * 3     # keep the sun disc clear
            cloud2(pl, cx, cy + rng.uniform(-h * .4, h * .4), w, h * rng.uniform(.75, 1.2), sun, base, lit, shade,
                   seed=seed * 100 + bi * 10 + k, n=int(10 + w / h * 2))

# ============================================================================================================================
# ====================================================================== GENIUS CAST (Artist A)
# ============================================================================================================================
import hashlib, inspect, glob, json

LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
INK_W = (0.22, 0.16, 0.17)           # warm ink for characters (crab lesson: never near-black after the grade)




# ====================================================================== kept pictures (each artist passes its own folder)
def _deep_src(fn, seen=None):
    seen = set() if seen is None else seen
    if fn in seen: return ""
    seen.add(fn)
    try: src = inspect.getsource(fn)
    except Exception: return getattr(fn, "__name__", "")
    g = getattr(fn, "__globals__", {}); mod = getattr(fn, "__module__", None)
    names = list(fn.__code__.co_names)
    stack = list(fn.__code__.co_consts)
    while stack:
        k = stack.pop()
        if inspect.iscode(k): names += list(k.co_names); stack += list(k.co_consts)
    for n in names:
        o = g.get(n)
        if inspect.isfunction(o) and o.__module__ == mod: src += _deep_src(o, seen)
        elif inspect.isclass(o) and o.__module__ == mod and o not in seen:
            seen.add(o)
            try: src += inspect.getsource(o)
            except Exception: pass
    return src

def _filehash(*paths):
    h = hashlib.sha1()
    for f in paths:
        if os.path.exists(f): h.update(open(f, "rb").read())
    return h.hexdigest()[:10]

def to_skia(rgb, a=None):
    h, w = rgb.shape[:2]
    if a is None: a = np.ones((h, w), np.float32)
    pm = np.clip(rgb, 0, 1) * a[..., None]
    out = np.empty((h, w, 4), np.uint8)
    out[..., :3] = (pm[..., ::-1] * 255 + .5).astype(np.uint8)
    out[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    return im.makeRasterImage() if hasattr(im, "makeRasterImage") else im

class Keeper:
    """kept(name, fn, *extra): fn() -> rgb (H,W,3) or (rgb, alpha) [or a smaller array: (rgb, alpha, (x0, y0))];
    kept as a premultiplied skia image in memory and as PNG in `folder`, keyed on fn's source (deep, same module),
    crow_cast.py, depthlight.py and `extra`. Returns (image, (x0, y0))."""
    def __init__(self, folder, version="1"):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__) + version
    def kept(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        if key in self.mem: return self.mem[key]
        path = os.path.join(self.folder, "%s__%s.png" % (name, key)); meta = path[:-4] + ".json"
        item = None
        if os.path.exists(path):
            try:
                img = skia.Image.open(path); img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
                xy = tuple(json.load(open(meta))) if os.path.exists(meta) else (0, 0)
                item = (img, xy)
            except Exception: item = None
        if item is None:
            r = fn()
            if isinstance(r, tuple):
                rgb, a = r[0], r[1]; xy = tuple(int(v) for v in r[2]) if len(r) > 2 else (0, 0)
            else: rgb, a, xy = r, None, (0, 0)
            img = to_skia(rgb, a)
            for old in glob.glob(os.path.join(self.folder, "%s__*.png" % name)) + glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp.png" % os.getpid(); img.save(tmp, skia.kPNG); os.replace(tmp, path)
            json.dump(list(xy), open(meta, "w"))
            item = (img, xy)
        self.mem[key] = item
        return item
    def json(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        k2 = ("json", key)
        if k2 in self.mem: return self.mem[k2]
        path = os.path.join(self.folder, "%s__%s.json" % (name, key))
        if os.path.exists(path): v = json.load(open(path))
        else:
            v = fn()
            for old in glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp" % os.getpid(); json.dump(v, open(tmp, "w")); os.replace(tmp, path)
        self.mem[k2] = v; return v


def sprite_of(rgb, a, pad=4):
    """trim a full-frame picture to its alpha box -> (rgb, a, (x0, y0)) for Keeper.kept"""
    ys, xs = np.nonzero(a > .003)
    if not len(xs): return np.zeros((2, 2, 3), np.float32), np.zeros((2, 2), np.float32), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgb[y0:y1, x0:x1], a[y0:y1, x0:x1], (x0, y0)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    """draw a kept item at its offset (+dx, dy), optionally scaled / turned about a screen point"""
    img, (x0, y0) = item
    if alpha <= .002: return
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha) if alpha < .999 else None)
    c.restore()


# ====================================================================== the finish: the shot-18 light pass + one fixed grade
def grade_params(img, median=36.0):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [min(b, .05), float(min(max(g_tot, .75), 1.8))]     # never crush: a tone fit, not a re-light

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: pull the shadows warm (crab lesson: the fit alone leaves them blue-violet)"""
    l = D.lum(img)[..., None]; t = np.clip(1 - l / .35, 0, 1) * k
    return np.clip(img + t * np.array([.55, .25, -.15], np.float32) * .5, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(glow=[(x, y, r, col, k[, falloff])], core=[(x, y, r, col, k)] (masked by occl), rays=dict(src, mask, k, length, tint),
    haze=[(y0, y1, col, k)], motes=dict(box, n, seed, col), bloom=(thr, k, tint), vig=k, sat=s, pools=[(x, y, rx, ry, col, k)])"""
    occl = np.zeros((H, W), np.float32) if occl is None else np.clip(occl, 0, 1)
    for g in L.get("core", ()):
        x, y, r, col, k = g[:5]
        cg = D.glow(np.zeros_like(img), x, y, r, col, k=k, falloff=1.5)
        img = img + cg * (1 - .85 * occl[..., None])
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32) * (1 - occl)
        img = D.rays(img, rs["src"], m, k=rs.get("k", .45), length=rs.get("length", .7), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 50)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(1.6, 3.4)
            mot.add(ellipse(x, y, rr, rr), mo.get("col", "#fff0d0"), alpha=r_.uniform(.35, .85), blur=1)
        img = img + mot.rgb * mo.get("k", .7)
    bl = L.get("bloom", (.8, .35, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .16), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return np.clip(img, 0, 1)

def finish(img, L, prm, occl=None, chroma=.9):
    """light pass, the shot's FIXED grade prm (grade_params of its reference state), warm darks, less chroma, soften"""
    img = light_pass(img, L, occl)
    img = grade_fixed(img, prm)
    img = warm_darks(img)
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    return D.soften(img, .3, 1.0)


# ====================================================================== shading helpers
def form_alb(pl, m, alb, light=(-.5, -.6, .65), shade_mul=(.56, .5, .66), core=.08, core_soft=1.2, grad=.6, rim=None, rim_k=1.0,
             rim_dir=None, rim_px=10, ink=12, ink_col=INK_W, R=None, smooth=.22, normals=None, bounce=None, bounce_k=.3, spec=None):
    """form_m with a PER-PIXEL albedo (alb: (h, w, 3) in the mask's box): markings, stripes and patches shade with the form"""
    n = normals if normals is not None else D.dome(m, R, smooth)
    Lv = D.norm3(light)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = alb * (1 - grad * 0.32 + grad * 0.5 * s)
    hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
    shadow = alb * np.array(shade_mul, np.float32) * (0.85 + 0.25 * s)
    if bounce is not None:
        bb = np.clip(-(n[..., 0] * Lv[0] + n[..., 1] * Lv[1]) / (np.hypot(Lv[0], Lv[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
        shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
    out = shadow * (1 - hard) + lit * hard
    if spec is not None:
        k, p_ = spec
        Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def mask_of(shape, pad=8):
    return rast(shape, pad=pad)

def union_mask(shapes, pad=8):
    return rast(D.path_union(*shapes), pad=pad)

def alb_of(m, base):
    """an albedo canvas (Plane) for a mask: filled with base; paint markings on it, then form_alb(pl, m, alb_crop(m, plane))"""
    a = Plane(); a.rgb[:] = D.C(base); a.a[:] = 1; return a

def alb_crop(m, aplane):
    return m.crop_of(aplane.rgb)

def roll_plane(pl, ang, cx, cy):
    """turn a whole Plane's raster about (cx, cy) by ang degrees (clockwise on screen)"""
    if abs(ang) < .01: return pl
    M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0)
    q = Plane()
    q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    q.a = np.clip(cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)
    q.rgb = np.clip(q.rgb, 0, q.a[..., None]); q.ink_k = pl.ink_k; return q

def unroll_light(L, ang):
    a = math.radians(-ang); x, y = L[0] * math.cos(a) - L[1] * math.sin(a), L[0] * math.sin(a) + L[1] * math.cos(a)
    return (x, y, L[2])

def over(dst, src):
    """composite Plane src over Plane dst (premultiplied)"""
    a = src.a[..., None]
    dst.rgb[:] = src.rgb + dst.rgb * (1 - a); dst.a[:] = src.a + dst.a * (1 - src.a)
    return dst

def contact(pl, x, y, rx, ry, alpha=.75, blur=10, col=(.38, .28, .32)):
    """a soft contact shadow multiplied into what is already painted in this plane"""
    pl.multiply(ellipse(x, y, rx, ry), col, alpha=alpha, blur=blur)

def _rx(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c])
def _ry(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c])
def _rz(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]])

def head_pt(hx, hy, r, X, Y, Z, yaw, pitch):
    """a head-local point (X toward the head's LEFT = screen right at yaw 0, Y up, Z out of the face; units of r) -> screen x, y, z"""
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2


# ============================================================================================================================
# ====================================================================== CROW CAST (Artist A, crow_resentment)
# ============================================================================================================================
import doodle

# ONE palette for the shared yard across all artists (Director, artist_requests.md SHARED). Import PAL; never pick yard colours by eye.
PAL = dict(
    sky_day="#9fc4c2", sky_winter="#5d7c8f", sky_night="#1d2b45",
    lawn_gold="#c9a24a", snow="#e8eef2", snow_shadow="#a9bccb",
    fence_wood="#8a6a4e", door_green="#2f6b4f", brass="#c79a3a", window_warm="#ffb85c", house_wall="#e6d6b8",
    stone="#8f8578", stone_band="#cfc6b6",
    crow_black="#15161c", crow_sheen="#3b3f7a", crow_rim_gold="#f2c46a", crow_rim_silver="#cfd8e6",
    boy_cap_red="#c8312b", boy_mustard="#d9a227",
    ink="#2a1d17",
)
SEASONS = ("autumn", "late_autumn", "first_snow", "winter", "winter_night", "frozen_morning")

# crow colours (derived from PAL: black with a blue-violet sheen, gold rim from the back light)
CROW_BASE = "#17171e"          # the lit black (the grade keeps it above the black point)
CROW_SH = "#0b0b10"            # its core shadow
CROW_SHEEN = PAL["crow_sheen"]
CROW_GLINT = "#8e96d8"         # the narrow blue-white gloss on the sheen band
CROW_FEATHER = "#3a3e5c"       # feather edges (scallops) - lighter blue-grey
CROW_LEG, CROW_LEG_SH = "#33333c", "#121218"
CROW_EYE = "#160c0a"
CROW_BEAK, CROW_BEAK_SH = "#1d1d24", "#08080b"
RIM_GOLD = PAL["crow_rim_gold"]
RIM_SILVER = PAL["crow_rim_silver"]


def crow_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 3.0, 0), f=2400.0, roll=0.0):
    """a camera on the crow (crow units: head radius 1; crow frame x = the crow's LEFT, y up from the perch, z = where its body faces)
    from view_yaw (0 = in front of it, 90 = at its left side: profile facing screen LEFT, -90: profile facing screen RIGHT,
    180 = behind) and view_pitch (+ = from above), with the anchor at screen (cx, cy) at px_per_unit pixels per unit."""
    a, p = math.radians(view_yaw), math.radians(view_pitch)
    d = f / px_per_unit
    A = np.array(anchor, float)
    eye = A + d * np.array([math.sin(a) * math.cos(p), math.sin(p), math.cos(a) * math.cos(p)])
    up = (0, 1, 0) if abs(view_pitch) < 89 else (0, 0, -1 if view_pitch > 0 else 1)
    return Cam(tuple(eye), tuple(A), up=up, f=f, cx=cx, cy=cy, roll=roll)


def gloss_form(pl, m, base=CROW_BASE, shade=CROW_SH, sheen=CROW_SHEEN, glint=CROW_GLINT, light=(-.3, -.5, .8), rim=RIM_GOLD,
               rim_dir=None, rim_px=10, rim_k=1.0, ink=8, ink_col=INK_W, R=None, smooth=.25, sheen_k=.75, normals=None, alb=None,
               fill=(1.0, .78, .52), fill_k=.10):
    """black glossy plumage: soft dark gradient, one core shadow, a broad blue-violet sheen band and a narrow blue-white glint
    toward the key, a warm front fill, the gold back-light rim eating the outline, warm ink. alb: optional per-pixel albedo."""
    n = normals if normals is not None else D.dome(m, R, smooth)
    Lv = D.norm3(light)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-.7, 1.0, ndl)[..., None]
    b = np.array(D.C(base), np.float32) if alb is None else alb
    lit = b * (.72 + .5 * s)
    hard = D.smoothstep(.0, .06, ndl)[..., None]
    out = np.array(D.C(shade), np.float32) * (.8 + .3 * s) * (1 - hard) + lit * hard
    Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
    nh = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1)
    band = D.smoothstep(.25, .85, nh ** 9)[..., None] * sheen_k
    out = out + (np.array(D.C(sheen), np.float32) - out) * np.clip(band, 0, 1) * .7
    gl = D.smoothstep(.5, .8, nh ** 40)[..., None]
    out = out + (np.array(D.C(glint), np.float32) - out) * gl * .35 * sheen_k
    # warm front fill on the faces toward the lens
    out = out + np.array(fill, np.float32) * (np.clip(n[..., 2], 0, 1) ** 3)[..., None] * fill_k * .25
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        bandr = np.exp(-(np.maximum(0, dd - (ink or 0) * .45) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.1, .7, side) * bandr)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m


def _scallops(pl, clip, cam, W_, centre, u_axis, v_axis, rows, cols, size, col, alpha, ink_px, facing_fn=None, seed=0, lit=None):
    """rows of feather tips (small U arcs) laid on a surface patch: centre + u*i + v*j (crow-frame vectors)"""
    r_ = np.random.default_rng(seed)
    for i in range(rows):
        for j in range(cols):
            off = (j + (.5 if i % 2 else 0) - (cols - 1) / 2)
            P = np.array(centre, float) + np.array(u_axis, float) * off + np.array(v_axis, float) * (i - (rows - 1) / 2)
            if facing_fn is not None and facing_fn(P) < .05: continue
            q = cam.pt(W_(P)); qa = cam.pt(W_(P + np.array(u_axis, float) * .45)); qb = cam.pt(W_(P - np.array(v_axis, float) * .5))
            du = np.array(qa) - np.array(q); dv = np.array(qb) - np.array(q)
            jit = r_.uniform(.85, 1.15)
            pts = [tuple(np.array(q) - du * jit), tuple(np.array(q) - dv * .9 * jit), tuple(np.array(q) + du * jit)]
            pl.stroke(pts, size, size * .5, col, alpha=alpha * r_.uniform(.7, 1.0), clip=clip, taper=(.35, .35))
            if lit is not None:
                pl.stroke([tuple(np.array(p_) + dv * .18) for p_ in pts], size * .5, size * .3, lit, alpha=alpha * .55, clip=clip, taper=(.4, .4))


SPECIES = {
    "jay": dict(base="#b48c7c", shade="#5a3a34", sheen="#d6b0a0", glint="#f4e0d4", feather="#d8bcae", eye="#b8cad8", beak="#2a2a30", beak_sh="#0c0c10",
                wing="#a8846e", tail="#16161a", sheen_k=.18, eye_ring="#6a5048", brow="#a07e6e", bristle="#16161a", bl=.82, bd=.85, leg="#9a7e72", leg_sh="#4a3630"),
    "sparrow": dict(base="#a08466", shade="#4a3626", sheen="#c8b49a", glint="#f0e4d0", feather="#cbbba6", eye="#120c08", beak="#6a5a4e", beak_sh="#2a2220",
                    wing="#8a5e3a", tail="#5a4430", sheen_k=.12, eye_ring="#3a2a20", brow="#8c8a90", bristle="#3a3028", bl=.38, bd=.85, leg="#a08070", leg_sh="#4a3428"),
}


class Crow:
    """THE CROW: a real carrion/American-type crow built in 3D (ellipsoids + beak sections + folded or spread wings + tail + scaly
    legs) and painted for any camera in the depthlight look (black gloss, blue-violet sheen, gold rim, warm ink).
    pose: 'perch' (upright, calm) | 'hunch' (the stake-out hunch: shoulders up, head low, leaning) | 'lockon' (perch body, sleeked,
          crest up, head tilted so one eye faces the target) | 'dive' (stoop: wings swept back, feet tucked) | 'flare' (braking:
          wings spread, feet forward, scolding) | 'fly' (wings spread level) | 'lying' (dead in the snow, on its side; Artist C)
    cond: 'sleek' | 'hunched' | 'puffed' | 'thin' | 'frost_thin' | 'dead'
    head_yaw (+ turns its face to ITS left), head_pitch (+ beak down), head_roll (+ tilts its crown to ITS right),
    crest 0..1 (crown feathers raised), brow 'flat' | 'glare' | 'soft', eyes 'open' | 'closed' | 'half', membrane 0..1 (third eyelid,
    front to back), beak 0..1 (open, scolding), snow_cap 0..1 (puffed snow on the back/head, B), frost 0..1 (frost specks, silver rim)."""
    def __init__(self, pose="perch", cond="sleek", head_yaw=0.0, head_pitch=0.0, head_roll=0.0, crest=0.0, brow="flat", eyes="open",
                 membrane=0.0, beak=0.0, snow_cap=0.0, frost=0.0, wing=0.0, seed=0, catch=1.0, look=(0, 0), species="crow", hold=None):
        self.pose, self.cond = pose, cond
        self.species = species; self.hold = hold
        self.hy_, self.hp_, self.hr_ = head_yaw, head_pitch, head_roll
        self.crest, self.brow, self.eyes, self.membrane, self.beak = crest, brow, eyes, membrane, beak
        self.snow_cap, self.frost, self.wing, self.seed, self.catch, self.look = snow_cap, frost, wing, seed, catch, look
        self.col = dict(base=CROW_BASE, shade=CROW_SH, sheen=CROW_SHEEN, glint=CROW_GLINT, feather=CROW_FEATHER, eye=CROW_EYE,
                        beak=CROW_BEAK, beak_sh=CROW_BEAK_SH, wing=mix(CROW_BASE, CROW_SHEEN, .12), tail=mix(CROW_BASE, CROW_SHEEN, .08),
                        sheen_k=.75, eye_ring="#262632", brow="#1c1c25", bristle="#22232e", bl=1.0, bd=1.0,
                        leg=CROW_LEG, leg_sh=CROW_LEG_SH)
        if species in SPECIES: self.col.update(SPECIES[species])
        if pose == "lockon":
            self.crest = max(self.crest, .9); self.brow = "glare" if brow == "flat" else brow
        if cond == "frost_thin": self.frost = max(self.frost, .7)
        if cond == "dead": self.eyes = "closed"
        self.build()

    # ---------------------------------------------------------------- the model
    def build(self):
        P, cond = self.pose, self.cond
        k_w = {"sleek": .94, "hunched": 1.0, "puffed": 1.2, "thin": .84, "frost_thin": .86, "dead": .86}.get(cond, 1.0)
        if P == "lockon": k_w *= .92
        self.k_w = k_w
        self.spread = None
        self.legs_on = True
        self.tuck = False
        if P in ("perch", "lockon", "lying"):
            self.blobs = [((0, 2.3, -.15), (1.25 * k_w, 1.5 * k_w, 2.3), -50), ((0, 3.15, .72), (1.12 * k_w, 1.18 * k_w, 1.02 * k_w), 0)]
            nk = 1.0 if cond not in ("thin", "frost_thin", "dead") else .7
            self.neck = ((0, 4.15, .95), (.86 * nk * k_w, .95, .85 * nk * k_w))
            self.hc = np.array([0, 4.95 + (.25 if nk < 1 else 0), 1.2]); self.hr = (.95, .93, 1.06)
            self.tail = [(0, 1.55, -1.5), (0, .45, -2.55), (0, -.55, -3.4)]
            self.tail_w = (.55, .75, .9)
            self.wing_pts = [(1.02, 3.75, .55), (1.18, 3.0, .95), (1.16, 1.95, .35), (.9, .9, -1.2), (.42, -.2, -3.0), (.55, .6, -1.9), (.78, 2.6, -1.25), (.8, 3.55, -.35)]
            self.legs = [((.42, 1.0, .45), (.42, .08, .6)), ((-.42, 1.0, .45), (-.42, .08, .6))]
        elif P == "hunch":
            puff = 1.12 if cond == "puffed" else 1.0
            self.blobs = [((0, 2.3, -.05), (1.32 * k_w * puff, 1.55 * k_w * puff, 2.3), -30), ((0, 2.9, .95), (1.22 * k_w * puff, 1.28 * k_w * puff, 1.05 * k_w)),
                          ((.75, 3.25, .25), (.7 * k_w, .62, 1.0)), ((-.75, 3.25, .25), (.7 * k_w, .62, 1.0))]
            self.blobs = [(c, a, t if len(b) > 2 else 0) for b in self.blobs for (c, a, t) in [(b[0], b[1], b[2] if len(b) > 2 else 0)]]
            self.neck = ((0, 3.5, 1.2), (1.05 * k_w, .9, .92))
            self.hc = np.array([0, 3.98, 1.62]); self.hr = (.95, .93, 1.06)
            self.tail = [(0, 1.85, -1.55), (0, 1.1, -2.65), (0, .35, -3.6)]
            self.tail_w = (.55, .75, .9)
            self.wing_pts = [(1.05, 3.45, .95), (1.25, 2.75, 1.15), (1.22, 1.8, .5), (1.0, 1.15, -1.0), (.42, .55, -3.15), (.55, 1.25, -2.0), (.8, 2.85, -1.1), (.85, 3.5, .1)]
            self.legs = [((.42, 1.05, .55), (.42, .08, .7)), ((-.42, 1.05, .55), (-.42, .08, .7))]
        elif P in ("dive", "fly", "flare"):
            # body along +z (forward), the camera decides; wings spread from the shoulders
            self.blobs = [((0, 0, 0), (1.15, 1.2, 2.3), 0), ((0, .1, 1.3), (1.0, 1.05, 1.0), 0)]
            self.neck = ((0, .25, 2.05), (.8, .82, .8))
            self.hc = np.array([0, .45, 2.75]); self.hr = (.95, .93, 1.06)
            self.tail = [(0, .1, -1.8), (0, .05, -3.0), (0, 0, -4.0)]
            self.tail_w = (.55, .95, 1.35) if P != "dive" else (.45, .55, .62)
            self.wing_pts = None
            # spread: per side, the leading edge from shoulder to wrist to tip and the trailing edge back
            sweep = {"dive": .85, "fly": .15, "flare": -.2}[P]
            up = {"dive": .35, "fly": .3, "flare": .9}[P]
            self.spread = dict(sweep=sweep, up=up + .3 * self.wing)
            self.legs_on = P == "flare"
            self.tuck = P == "dive"
            self.legs = [((.4, -.7, .3), (.45, -1.4, 1.6)), ((-.4, -.7, .3), (-.45, -1.4, 1.6))]
        else:
            raise ValueError(P)
        if P == "lockon":
            self.hc = self.hc + np.array([0, .15, -.05])
        if P == "lying":
            # dead on its side (paint() rolls it 90 deg unless M gives a roll): feet stuck forward with the toes curled,
            # the neck slack and the head dropped, the far wing a little loose
            self.legs = [((.42, 1.0, .45), (.55, .95, 1.45)), ((-.42, 1.0, .45), (-.25, 1.25, 1.35))]
            self.hc = self.hc + np.array([0, -.35, .25])
            self.hp_ = self.hp_ - 32.0
            self.wing_pts = [(x * (1.12 if z < 0 else 1.0), y, z) for (x, y, z) in self.wing_pts]
            self.tail = [(0, 1.55, -1.5), (0, .55, -2.6), (0, -.25, -3.45)]

    # ---------------------------------------------------------------- head frame
    def hrot(self, v):
        v = _rz(np.asarray(v, float), self.hr_)
        v = _rx(v, self.hp_)
        return _ry(v, self.hy_)

    def hpt(self, X, Y, Z, rad=1.0):
        ax, ay, az = self.hr
        return self.hc + self.hrot(np.array([X * ax, Y * ay, Z * az]) * rad)

    def hdir(self, X, Y, Z):
        return self.hrot(np.array([X, Y, Z], float))

    # ---------------------------------------------------------------- paint
    def paint(self, pl, cam, L=(-.3, -.5, .8), rd=(0, -1, 0), ink=9, rim=RIM_GOLD, M=None, rim_px=None, rim_k=1.0, detail=1.0,
              perch=None):
        """M: (origin, heading deg, scale[, roll deg]) placing the crow in a world (default: crow frame = world).
        rd: the 2D direction TOWARD the back light on screen (rim side). Returns self (head_px, eye_xy, beak_tip_xy, mask)."""
        if M is None: M = ((0, 0, 0), 0.0, 1.0)
        O, hd, sc = np.array(M[0], float), M[1], M[2]
        roll = M[3] if len(M) > 3 else (90.0 if self.pose == "lying" else 0.0)
        def W_(p): return O + _ry(_rz(np.asarray(p, float), roll), hd) * sc
        self._W = W_; self.cam = cam; self.sc = sc
        if self.frost > .3 and rim == RIM_GOLD: rim = mix(RIM_GOLD, RIM_SILVER, min(1, self.frost))
        px = cam.rad(W_(self.hc), sc)            # pixels per crow unit at the head
        self.head_px = px
        rim_px = rim_px or max(4.0, px * .13)
        ink = ink if px > 40 else ink * max(.45, px / 40)
        self.ink_px = ink
        def depth(p): return cam.depth(W_(p))
        items = []
        if self.tail: items.append((depth(self.tail[1]), "tail", None))
        items.append((np.mean([depth(c) for c, _, _ in self.blobs]), "body", None))
        if self.wing_pts is not None:
            for sg in (-1, 1):
                wp = [np.array([sg * x, y, z]) for x, y, z in self.wing_pts]
                vis = self._facing(np.array([sg * 1.0, .1, -.1]), np.array([sg * 1.1, 2.5, 0]))
                items.append((np.mean([depth(q) for q in wp]) - (.4 if vis > -.15 else -1.6), "wing", sg))
        if self.spread is not None:
            for sg in (-1, 1):
                sh = np.array([sg * .9, .45, .7])
                items.append((depth(sh) + .01 * sg, "swing", sg))
        if self.legs_on:
            for i, lg in enumerate(self.legs):
                items.append((depth(lg[1]) + (.8 if self.spread is None else -.5), "leg", i))
        items.sort(key=lambda t: -t[0])
        head_done = False
        for _, kind, k in items:
            if kind == "tail": self._tail(pl, cam, L, rd, ink, rim, rim_px, rim_k)
            elif kind == "body": self._body(pl, cam, L, rd, ink, rim, rim_px, rim_k, detail)
            elif kind == "wing": self._wing(pl, cam, L, rd, ink, rim, rim_px, rim_k, k)
            elif kind == "swing": self._spread_wing(pl, cam, L, rd, ink, rim, rim_px, rim_k, k)
            elif kind == "leg": self._leg(pl, cam, L, rd, ink, rim, self.legs[k], k)
        self._head_details(pl, cam, L, rd, ink, rim, rim_px, rim_k, detail)
        if self.snow_cap > 0: self._snow(pl, cam, L)
        if self.hold: self._held(pl, cam, L, rd, ink, rim)
        return self

    def _held(self, pl, cam, L, rd, ink, rim):
        """something in the beak: 'acorn' (the jay's fat acorn), 'feather' (a white feather), 'worm'"""
        S = lambda p: cam.pt(self._W(p))
        k = self.head_px
        mid = S(self.hpt(0, -.15 * self.col['bl'], .82 + .9 * self.col['bl']))
        if self.hold == "acorn":
            x, y = mid[0], mid[1] + k * .12
            form(pl, ellipse(x, y + k * .18, k * .3, k * .4), "#b07a34", light=L, shade="#4a2a10", core=.12, spec=(.3, 12), rim=rim, rim_dir=rd,
                 rim_px=max(2, k * .04), ink=ink * .6, R=k * .3)
            cup = spline([(x - k * .34, y), (x, y - k * .2), (x + k * .34, y), (x + k * .3, y + k * .12), (x - k * .3, y + k * .12)], t=.6)
            m = form(pl, cup, "#7a5a32", light=L, shade="#2e1e10", core=.1, ink=ink * .6, R=k * .15)
            for i in range(5): pl.flat(ellipse(x - k * .24 + i * k * .12, y + k * .02, k * .04, k * .03), "#3a2812", alpha=.7, clip=m.full())
        elif self.hold == "feather":
            a = (mid[0] + k * .35, mid[1] + k * 1.25); c_ = ((mid[0] + a[0]) / 2 + k * .25, (mid[1] + a[1]) / 2)
            vane = spline([mid, (c_[0] + k * .22, c_[1] - k * .1), a, (c_[0] - k * .12, c_[1] + k * .1)], t=.6)
            form(pl, vane, "#f4f2ee", light=L, shade="#a8a8b4", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=max(1.5, ink * .35), R=k * .15)
            pl.stroke([mid, c_, a], max(1.2, k * .035), 1, "#9a9690", alpha=.9, taper=(0, .6))
            for t_ in (.3, .5, .7):
                q_ = (mid[0] + (a[0] - mid[0]) * t_ + k * .1, mid[1] + (a[1] - mid[1]) * t_)
                pl.stroke([q_, (q_[0] + k * .18, q_[1] - k * .08)], 1.2, 1, "#c8c8d0", alpha=.8, taper=(0, .5))
        elif self.hold == "worm":
            tip = self.beak_tip
            pl.stroke([mid, (tip[0], tip[1] + k * .5), (tip[0] - k * .3, tip[1] + k * .9)], k * .1, k * .07, "#d88a84", taper=(0, .3))

    def _facing(self, n_local, p_local):
        """how much a crow-frame normal at a crow-frame point faces the lens (-1..1)"""
        Pw = self._W(p_local); nw = self._W(np.asarray(p_local) + np.asarray(n_local)) - Pw
        return float(unit(nw) @ unit(self.cam.e - Pw))

    def _ell(self, cam, C, axes, tilt=0.0, rot=None):
        W_ = self._W
        ax = [_rx(np.array(v, float), tilt) for v in ((axes[0], 0, 0), (0, axes[1], 0), (0, 0, axes[2]))]
        if rot is not None: ax = [rot(a) for a in ax]
        Cw = W_(C); axw = [(W_(np.array(C) + a) - Cw) for a in ax]
        return ellipsoid_path(cam, Cw, axw, n=12)

    def _silhouette(self, cam):
        """body + neck + head (+ crest and throat hackles) as ONE silhouette"""
        shapes = [self._ell(cam, c, a, t) for c, a, t in self.blobs]
        shapes.append(self._ell(cam, self.neck[0], self.neck[1], 0))
        ax, ay, az = self.hr
        shapes.append(self._ell(cam, tuple(self.hc), (ax, ay, az), 0, rot=lambda v: self.hrot(v)))
        S = lambda p: cam.pt(self._W(p))
        # crown feathers: low bumps when calm, pointed crest when raised
        cr = self.crest
        for i, (z0, h) in enumerate(((.55, .18), (.2, .3), (-.15, .34), (-.5, .26), (-.8, .16))):
            base_a = self.hpt(0, math.sqrt(max(0, 1 - z0 * z0)) * .95, z0 - .14)
            base_b = self.hpt(0, math.sqrt(max(0, 1 - z0 * z0)) * .95, z0 + .14)
            tip = self.hpt(0, math.sqrt(max(0, 1 - z0 * z0)) * .95 + .08 + h * (.25 + 1.6 * cr), z0 - .12 - .25 * cr)
            sa, sb, st = S(base_a), S(base_b), S(tip)
            wpx = max(2.0, np.hypot(sb[0] - sa[0], sb[1] - sa[1]))
            if wpx < cam.rad(self._W(self.hc), .14 * self.sc):       # seen head-on: give the tuft width on screen
                d = np.array(st) - np.array(sa); d = d / (np.linalg.norm(d) + 1e-9); nn = np.array([-d[1], d[0]]) * cam.rad(self._W(self.hc), .14 * self.sc)
                sa, sb = tuple(np.array(sa) - nn), tuple(np.array(sa) + nn)
            shapes.append(spline([sa, ((sa[0] + st[0]) / 2, (sa[1] + st[1]) / 2 - 1), st, ((sb[0] + st[0]) / 2, (sb[1] + st[1]) / 2), sb], t=.5))
        # throat hackles: shaggy points under the beak
        for (x, y, z) in ((0, -.78, .55), (.25, -.85, .3), (-.25, -.85, .3), (0, -.95, .05)):
            b1 = self.hpt(x - .18, y + .15, z); b2 = self.hpt(x + .18, y + .15, z); t = self.hpt(x * 1.2, y - .38, z + .12)
            shapes.append(poly([S(b1), S(t), S(b2), S(self.hpt(x, y + .3, z - .1))]))
        # puffed: ragged feather edge round the body
        if self.cond == "puffed" or self.cond == "frost_thin":
            r_ = np.random.default_rng(self.seed + 7)
            c, a, t = self.blobs[0]
            for k in range(16):
                th = k / 16 * 2 * math.pi
                q = np.array([math.cos(th) * a[0] * 1.02, math.sin(th) * a[1] * 1.02, r_.uniform(-.5, .5)])
                q = _rx(q, t) + np.array(c)
                qq = S(q); cc = S(c); d = np.array(qq) - np.array(cc); d /= (np.linalg.norm(d) + 1e-9)
                sz = cam.rad(self._W(q), .28 * self.sc)
                shapes.append(poly([tuple(np.array(qq) + np.array([-d[1], d[0]]) * sz), tuple(np.array(qq) + d * sz * 1.1), tuple(np.array(qq) - np.array([-d[1], d[0]]) * sz)]))
        return D.path_union(*shapes)

    def _body(self, pl, cam, L, rd, ink, rim, rim_px, rim_k, detail):
        W_ = self._W
        # the beak goes behind the head when the crow faces away
        beak_behind = self._facing(self.hdir(0, -.1, 1), self.hpt(0, 0, 1)) < -.25
        if beak_behind: self._beak(pl, cam, L, rd, ink, rim, rim_px, rim_k)
        path = self._silhouette(cam)
        m = rast(path, pad=10)
        self.mask = m
        gloss_form(pl, m, base=self.col['base'], shade=self.col['shade'], sheen=self.col['sheen'], glint=self.col['glint'], sheen_k=self.col['sheen_k'],
                   light=L, rim=rim, rim_dir=rd, rim_px=rim_px, rim_k=rim_k, ink=ink, R=None, smooth=.22)
        self._body_marks(pl, cam, m)
        mm = m.full()
        S = lambda p: cam.pt(W_(p))
        sz = max(1.5, self.head_px * .07)
        # breast and belly feather tips (small scallops, lighter blue-grey)
        c, a, t = self.blobs[min(1, len(self.blobs) - 1)]
        fac = lambda P: self._facing(np.asarray(P) - np.array(c), P)
        if detail > .4 and self.head_px > 18:
            _scallops(pl, mm, cam, W_, (c[0], c[1] - .15, c[2] + a[2] * .78), (.5, 0, 0), (0, -.5, -.12), 4, 4, sz * 1.3, self.col['feather'], .3, ink, fac, self.seed + 1)
            c0, a0, t0 = self.blobs[0]
            _scallops(pl, mm, cam, W_, (0, c0[1] + .4, c0[2] - .2), (.45, 0, 0), _rx(np.array([0, -.45, 0]), t0), 4, 5, sz, self.col['feather'], .32, ink,
                      lambda P: self._facing(np.asarray(P) - np.array(c0), P), self.seed + 2)
        # frost: white specks and a pale crust along the top (frost_thin)
        if self.frost > 0:
            r_ = np.random.default_rng(self.seed + 11)
            ys, xs = np.nonzero(mm > .5)
            if len(xs):
                top = np.percentile(ys, 2); bot = np.percentile(ys, 98)
                for _ in range(int(90 * self.frost * detail)):
                    i = r_.integers(len(xs)); x_, y_ = xs[i], ys[i]
                    if r_.random() > 1.25 - (y_ - top) / (bot - top + 1): continue
                    rr = r_.uniform(.3, .8) * sz * .7
                    pl.flat(ellipse(x_, y_, rr * 1.4, rr), "#dfe8f2", alpha=r_.uniform(.4, .85) * self.frost, clip=mm)
                # frost crust riding the top edge (where the snow-light hits)
                pl.add(m, "#c8d8ea", alpha=.0)
        if not beak_behind: self._beak(pl, cam, L, rd, ink, rim, rim_px, rim_k)

    def _beak(self, pl, cam, L, rd, ink, rim, rim_px, rim_k):
        """the heavy crow beak: sections along the bill, upper and lower mandible (open by self.beak), the nasal-bristle tuft"""
        S = lambda p: cam.pt(self._W(p))
        def sec(t, lower=False):
            bl_, bd_ = self.col['bl'], self.col['bd']
            yc = (.0 - .12 * t - .26 * t * t) * bl_; z = .82 + 1.32 * t * bl_
            w = .42 * (1 - t) ** .7 * bd_ + .02; ht = .5 * (1 - t) ** .85 * bd_ + .02; hb = .4 * (1 - t) ** 1.05 * bd_ + .02
            if not lower:
                return [(0, yc + ht, z), (w, yc + .02, z), (-w, yc + .02, z), (w * .8, yc + ht * .6, z), (-w * .8, yc + ht * .6, z)]
            ang = math.radians(28 * self.beak)
            pts = [(0, yc - hb, z), (w * .95, yc - .02, z), (-w * .95, yc - .02, z)]
            out = []
            for (x, y, zz) in pts:        # hinge at the base
                dy, dz = y - .0, zz - .86
                out.append((x, dy * math.cos(ang) - dz * math.sin(ang), .86 + dy * math.sin(ang) + dz * math.cos(ang)))
            return out
        ts = np.linspace(0, 1, 9)
        up_pts = [S(self.hpt(*p)) for t in ts for p in sec(t)]
        lo_pts = [S(self.hpt(*p)) for t in ts for p in sec(t, True)]
        tip_u = S(self.hpt(0, (-.12 - .26 - .04) * self.col['bl'], .82 + 1.35 * self.col['bl'])); tip_l = S(self.hpt(*sec(1.0, True)[0]))
        upper = hull(up_pts + [tip_u]); lower = hull(lo_pts + [tip_l])
        lr = D.norm3(L)
        pl_l = form(pl, lower, self.col['beak'], light=L, shade=self.col['beak_sh'], core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=rim_px * .5, rim_k=rim_k * .6,
                    spec=(.12, 14), ink=ink * .8, ink_col=INK_W, R=None)
        if self.beak > .05:      # the mouth inside
            mo = hull([S(self.hpt(0, -.02, .9)), tip_u, tip_l, S(self.hpt(0, -.18, 1.0))])
            pl.flat(mo, "#3a1c24", clip=None)
        pl_u = form(pl, upper, self.col['beak'], light=L, shade=self.col['beak_sh'], core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=rim_px * .6, rim_k=rim_k,
                    spec=(.2, 16), ink=ink * .85, ink_col=INK_W, R=None)
        # the culmen ridge glint
        ridge = [S(self.hpt(0, (-.12 * t - .26 * t * t) * self.col['bl'] + .5 * (1 - t) ** .85 * self.col['bd'] + .01, .82 + 1.32 * t * self.col['bl'])) for t in (.08, .4, .75, .95)]
        pl.stroke(ridge, max(1.5, self.head_px * .045), 1, mix(CROW_GLINT, RIM_GOLD, .5), alpha=.6, clip=pl_u.full(), taper=(.2, .6))
        # the gape line (where the mandibles meet) on a shut beak
        if self.beak <= .05:
            gp = [S(self.hpt(sg_ * .38, -.04, .9)) for sg_ in (1,)] + [S(self.hpt(0, .02 - .16 * t - .22 * t * t, .86 + 1.7 * t)) for t in (.4, .8, 1.0)]
            for sg_ in (-1, 1):
                if self._facing(self.hdir(sg_, 0, 0), self.hpt(sg_ * .4, 0, 1.0)) > -.1:
                    gp = [S(self.hpt(sg_ * .38, -.03, .86)), S(self.hpt(sg_ * .22, -.1, 1.35)), S(self.hpt(sg_ * .08, -.25, 1.85)), tip_u]
                    pl.stroke(gp, max(2, ink * .45), 1, INK_W, alpha=.95, taper=(.1, .5))
        # nostril under the bristles + the nasal-bristle tuft (feathers lying forward over the beak base)
        for sg_ in ((-1, 1) if self.species == "crow" else ()):
            if self._facing(self.hdir(sg_, .3, .3), self.hpt(sg_ * .3, .2, 1.0)) < -.05: continue
            b0, b1, b2 = S(self.hpt(sg_ * .3, .4, .72)), S(self.hpt(sg_ * .2, .28, 1.32)), S(self.hpt(sg_ * .38, .05, .8))
            tuft = spline([b0, ((b0[0] + b1[0]) / 2, (b0[1] + b1[1]) / 2 - 1), b1, ((b1[0] + b2[0]) / 2, (b1[1] + b2[1]) / 2 + 1), b2], t=.6)
            tm = form(pl, tuft, self.col['bristle'], light=L, shade=CROW_SH, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=rim_px * .4, rim_k=rim_k * .7, ink=0)
            for k in range(4):
                u = .2 + .2 * k
                a_ = (b0[0] * (1 - u) + b2[0] * u, b0[1] * (1 - u) + b2[1] * u)
                pl.stroke([a_, (a_[0] * .35 + b1[0] * .65, a_[1] * .35 + b1[1] * .65)], max(1.2, self.head_px * .03), .8, self.col['feather'], alpha=.8, clip=tm.full(), taper=(.1, .6))
        self.beak_tip = tip_u

    def _head_details(self, pl, cam, L, rd, ink, rim, rim_px, rim_k, detail):
        S = lambda p: cam.pt(self._W(p))
        px = self.head_px
        self.eye_xy = None
        hm = self.mask.full() if hasattr(self, "mask") else None
        for sg in (-1, 1):
            ev = (sg * .74, .2, .62)
            f = self._facing(self.hdir(*ev), self.hpt(*ev))
            if f < .05: continue
            ex, ey = S(self.hpt(*ev, rad=1.01))
            # eye shape: a round eye foreshortened toward the lens
            ring = [S(self.hpt(*(np.array(ev) + .2 * (math.cos(t) * np.array(self._tan1(ev)) + math.sin(t) * np.array(self._tan2(ev)))), rad=1.01))
                    for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)]
            eye = spline(ring, t=.8)
            er = max(2.0, max(np.ptp([q[0] for q in ring]), np.ptp([q[1] for q in ring])) / 2)
            ringo = [S(self.hpt(*(np.array(ev) + .28 * (math.cos(t) * np.array(self._tan1(ev)) + math.sin(t) * np.array(self._tan2(ev)))), rad=1.005))
                     for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)]
            pl.flat(spline(ringo, t=.8), self.col['eye_ring'], alpha=.9, clip=hm)          # the bare eye ring, a shade lighter than the feathers
            if self.eyes == "closed":
                lp = [S(self.hpt(*(np.array(ev) + .26 * u * np.array(self._tan1(ev)) - .05 * (1 - u * u) * np.array(self._tan2(ev))), rad=1.02)) for u in (-1, -.5, 0, .5, 1)]
                pl.flat(eye, "#2a2a36")
                pl.stroke(lp, max(2, px * .05), max(1.5, px * .03), mix(CROW_FEATHER, "#9aa4c8", .4), taper=(.2, .2))
                pl.stroke(lp, max(2, px * .03), 1, INK_W, taper=(.2, .2))
                continue
            em = rast(eye).full()
            pl.flat(eye, self.col['eye'])
            if self.col['eye'] == CROW_EYE:
                pl.grad(eye, [(0, "#24140c"), (.6, CROW_EYE), (1, "#040202")], (ex - er, ey + er), (ex + er * .4, ey - er * .6), clip=em)
            else:
                pl.flat(ellipse(ex, ey, er * .45, er * .45), "#0a0608", clip=em)
            # the catchlight: one crisp white spot, upper-front (toward the beak)
            fwd = np.array(S(self.hpt(ev[0], ev[1], ev[2] + .3))) - np.array((ex, ey)); fwd /= (np.linalg.norm(fwd) + 1e-9)
            cl = (ex + fwd[0] * er * .32 + self.look[0] * er * .1, ey - er * .38 + fwd[1] * er * .2)
            cr_ = er * .3 * (.6 + .4 * self.catch)
            pl.flat(ellipse(cl[0], cl[1], cr_, cr_ * .9), "#ffffff", alpha=.95 * min(1, self.catch + .3), clip=em)
            pl.flat(ellipse(ex - fwd[0] * er * .35, ey + er * .4, er * .1, er * .08), "#d8c8b8", alpha=.5, clip=em)
            # lids
            lid = {"open": 0.0, "half": .5}.get(self.eyes, 0.0)
            if lid > 0:
                pl.flat(poly([(ex - er * 2, ey - er * 2), (ex + er * 2, ey - er * 2), (ex + er * 2, ey - er + 2 * er * lid), (ex - er * 2, ey - er + 2 * er * lid)]), "#24242e", clip=em)
            # the third eyelid (nictitating membrane): a pale grey-blue film sweeping from the front corner to the back
            if self.membrane > 0:
                ff = fwd; front_x = ex + ff[0] * er; edge = front_x - ff[0] * 2 * er * min(1, self.membrane)
                film = poly([(ex + ff[0] * er * 1.6 - ff[1] * er * 1.6, ey + ff[1] * er * 1.6 + ff[0] * er * 1.6),
                             (ex + ff[0] * er * 1.6 + ff[1] * er * 1.6, ey + ff[1] * er * 1.6 - ff[0] * er * 1.6),
                             (ex + ff[0] * er * (1 - 2.2 * self.membrane) + ff[1] * er * 1.6, ey + ff[1] * er * (1 - 2.2 * self.membrane) - ff[0] * er * 1.6),
                             (ex + ff[0] * er * (1 - 2.2 * self.membrane) - ff[1] * er * 1.6, ey + ff[1] * er * (1 - 2.2 * self.membrane) + ff[0] * er * 1.6)])
                pl.flat(film, "#9fb0c8", alpha=.78, clip=em)
                pl.stroke([(ex + ff[0] * er * (1 - 2.2 * self.membrane) + ff[1] * er, ey + ff[1] * er * (1 - 2.2 * self.membrane) - ff[0] * er),
                           (ex + ff[0] * er * (1 - 2.2 * self.membrane) - ff[1] * er, ey + ff[1] * er * (1 - 2.2 * self.membrane) + ff[0] * er)],
                          max(1.5, er * .12), max(1.5, er * .12), "#dfe8f4", alpha=.8, clip=em, taper=(0, 0))
            pl.ink(eye, max(1.5, px * .035), "#08080c")
            # the feather ridge above the eye = the brow (lit by the rim). glare: its front end pressed down over the eye
            g = {"flat": 0.0, "glare": 1.0, "soft": -.5}.get(self.brow, 0.0)
            T1, T2, E = np.array(self._tan1(ev)), np.array(self._tan2(ev)), np.array(ev)
            top_pts, bot_pts = [], []
            for u in np.linspace(-1, 1, 9):          # u: -1 back .. +1 front
                drop = g * (.08 + .16 * max(0, u)) - (.06 * (u + 1) / 2 if g < 0 else 0)
                bot_pts.append(E + u * .3 * T1 + (.22 - drop) * T2)
                top_pts.append(E + u * .34 * T1 + (.36 - drop * .6 + .04 * (1 - u * u)) * T2)
            ridge = [S(self.hpt(*q, rad=1.015)) for q in bot_pts] + [S(self.hpt(*q, rad=1.03)) for q in top_pts[::-1]]
            rshape = spline(ridge, t=.4)
            if self.species != "crow":
                if self.eye_xy is None or f > self._eye_f: self.eye_xy, self._eye_f, self.eye_r = (ex, ey), f, er
                continue
            form(pl, rshape, self.col['brow'], light=L, shade=CROW_SH, core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=max(2, px * .05), rim_k=rim_k,
                 ink=max(1.5, px * .03), ink_col="#08080c", R=None)
            pl.stroke([S(self.hpt(*q, rad=1.03)) for q in top_pts[1:-1]], max(1.5, px * .045), 1, rim, alpha=.8 * rim_k, taper=(.3, .4))
            if self.eye_xy is None or f > self._eye_f: self.eye_xy, self._eye_f, self.eye_r = (ex, ey), f, er
        # ear coverts: a soft lighter patch behind the eye (reads the head shape on black)
        return self

    def _hstroke(self, pl, cam, pts, w0, w1, col, alpha, mm, side=None, blur=None, taper=(.15, .15)):
        """a stroke through head-frame points (drawn only when that side of the head faces the lens)"""
        if side is not None and self._facing(self.hdir(side, 0, .2), self.hpt(side * .9, 0, .2)) < -.05: return
        S = lambda p: cam.pt(self._W(self.hpt(*p)))
        k = self.head_px
        pl.stroke([S(p) for p in pts], max(1.0, w0 * k), max(1.0, w1 * k), col, alpha=alpha, clip=mm, taper=taper, blur=blur if blur else k * .03)

    def _body_marks(self, pl, cam, m):
        """species markings on the body silhouette (none on the crow)"""
        sp = self.species
        if sp == "crow": return
        mm = m.full()
        if sp == "jay":
            # whitish throat, black moustache, streaked pale crown, pinkish breast lighter
            self._hstroke(pl, cam, [(0, -.75, .62), (0, -1.05, .35), (0, -1.4, .0)], .6, .45, "#efe6dc", .8, mm, taper=(.5, .5), blur=self.head_px * .08)
            for sg in (-1, 1):
                self._hstroke(pl, cam, [(sg * .36, -.22, .84), (sg * .5, -.5, .62), (sg * .56, -.78, .4)], .16, .08, "#101014", .95, mm, side=sg)
            for x in (-.3, -.1, .1, .3):
                self._hstroke(pl, cam, [(x, .88, .55), (x * 1.1, .97, .1), (x * 1.2, .9, -.35)], .14, .08, "#e8ddd4", .8, mm)
                self._hstroke(pl, cam, [(x + .06, .9, .45), (x * 1.1 + .06, .98, 0)], .05, .03, "#141418", .85, mm)
        elif sp == "sparrow":
            self._hstroke(pl, cam, [(0, .9, .62), (0, .98, .1), (0, .82, -.5)], .9, .7, "#8c8a90", .9, mm)           # grey crown
            for sg in (-1, 1):
                self._hstroke(pl, cam, [(sg * .72, .38, .55), (sg * .84, .3, -.1), (sg * .7, .05, -.7)], .32, .3, "#8a4a26", .95, mm, side=sg)   # chestnut
                self._hstroke(pl, cam, [(sg * .85, -.25, .35), (sg * .88, -.35, -.05)], .4, .3, "#d8d0c4", .8, mm, side=sg, taper=(.5, .5), blur=self.head_px * .06)      # pale cheek
                self._hstroke(pl, cam, [(sg * .5, .05, .82), (sg * .76, .2, .55)], .12, .1, "#141210", .9, mm, side=sg)          # lore
            self._hstroke(pl, cam, [(0, -.6, .75), (0, -1.0, .55), (0, -1.55, .3)], .5, .65, "#16130f", .92, mm, taper=(.35, .5), blur=self.head_px * .04)                  # black bib

    def _wing_marks(self, pl, cam, m, wp):
        sp = self.species
        if sp == "crow": return
        mm = m.full(); S = lambda p: cam.pt(self._W(p)); k = self.head_px
        sh, wr, bl, kn, tip = [np.array(q) for q in wp[:5]]
        if sp == "jay":
            pl.flat(spline([S(q) for q in (kn, tip, wp[5], wp[6])], t=.5), "#121216", alpha=.92, clip=mm)     # black flight feathers
            a0 = sh * .55 + bl * .45; a1 = sh * .3 + np.array(wp[7]) * .7
            for u in np.linspace(0, 1, 6):                                                                      # the blue barred patch
                P = a0 * (1 - u) + a1 * u
                pl.stroke([S(P), S(P + (bl - sh) * .22)], max(1.5, k * .14), max(1.5, k * .12), "#3a74d8" if int(u * 5) % 2 == 0 else "#101830",
                          alpha=.95, clip=mm, taper=(0, 0))
            P = bl * .6 + kn * .4
            pl.flat(ellipse(*S(P), k * .22, k * .16), "#f2eee8", alpha=.9, clip=mm)                              # white patch
        elif sp == "sparrow":
            for u in np.linspace(.15, .85, 5):
                P = sh * (1 - u) + kn * u + np.array([0, .1, 0])
                pl.stroke([S(P), S(P + (tip - kn) * .5)], max(1.2, k * .08), 1, "#1e140c", alpha=.75, clip=mm, taper=(.2, .6))
            pl.stroke([S(sh * .6 + bl * .4), S(np.array(wp[7]) * .6 + bl * .4)], max(1.5, k * .1), max(1.5, k * .1), "#f0ece4", alpha=.9, clip=mm, taper=(.2, .2))

    def _tan1(self, ev):
        """unit head-frame tangent at ev pointing FORWARD (toward the beak) along the head surface"""
        n = np.array(ev, float); n /= np.linalg.norm(n); f = np.array([0, 0, 1.0]); t = f - n * (f @ n); return tuple(t / (np.linalg.norm(t) + 1e-9))

    def _tan2(self, ev):
        """unit head-frame tangent at ev pointing UP"""
        n = np.array(ev, float); n /= np.linalg.norm(n); u = np.array([0, 1.0, 0]); t = u - n * (u @ n)
        t = t - np.array(self._tan1(ev)) * (t @ np.array(self._tan1(ev))); return tuple(t / (np.linalg.norm(t) + 1e-9))

    def _wing(self, pl, cam, L, rd, ink, rim, rim_px, rim_k, sg):
        """the folded wing on side sg: coverts, secondaries, the long primaries crossing over the tail"""
        S = lambda p: cam.pt(self._W(p))
        wp = [(sg * x, y, z) for x, y, z in self.wing_pts]
        pts = [S(q) for q in wp]
        shp = spline(pts, t=.55)
        m = rast(shp, pad=8)
        n_side = self._facing(np.array([sg, .15, 0]), np.array(wp[1]))
        gloss_form(pl, m, base=self.col['wing'], shade=self.col['shade'], sheen=self.col['sheen'], glint=self.col['glint'], light=L, rim=rim, rim_dir=rd, rim_px=rim_px * .8, rim_k=rim_k, ink=ink * .9,
                   R=None, smooth=.3, sheen_k=self.col['sheen_k'] * 1.1)
        self._wing_marks(pl, cam, m, wp)
        mm = m.full()
        px = self.head_px
        sz = max(1.5, px * .065)
        if n_side > -.2 and px > 14:
            # rows of covert scallops near the shoulder
            for i, (a, b) in enumerate(((0, 1), (7, 2))):
                pass
            sh, wr, bl, kn, tip = np.array(wp[0]), np.array(wp[1]), np.array(wp[2]), np.array(wp[3]), np.array(wp[4])
            for row in range(3):
                for j in range(5):
                    u = j / 4
                    P = sh * (1 - u) + np.array(wp[7]) * u
                    P = P + (bl - sh) * (.15 + .2 * row) + (np.array([0, 0, -.3]) * row)
                    q = S(P); q2 = S(P + (bl - sh) * .14); qs = S(P + np.array([0, 0, .25])); qe = S(P - np.array([0, 0, .25]))
                    pl.stroke([qs, q2, qe], sz, sz * .5, self.col['feather'], alpha=.5, clip=mm, taper=(.35, .35))
            # long flight feathers: lines from the covert edge to the tip, edged with sheen
            for j in range(5):
                u = j / 4
                a_ = bl * (1 - u) + np.array(wp[6]) * u
                a_ = a_ + (kn - bl) * .15
                b_ = tip * .75 + kn * .25 + (np.array(wp[5]) - kn) * u * .6
                pl.stroke([S(a_), S((a_ + b_) / 2 + np.array([sg * .03, 0, 0])), S(b_)], max(1.5, px * .04), 1, "#07070a", alpha=.7, clip=mm, taper=(.1, .5))
                pl.stroke([S(a_ + np.array([0, .08, 0])), S(b_ + np.array([0, .08, 0]))], max(1.2, px * .03), 1, mix(self.col['sheen'], self.col['glint'], .4), alpha=.55 if self.species == 'crow' else .2, clip=mm, taper=(.2, .6))
        return m

    def _spread_wing(self, pl, cam, L, rd, ink, rim, rim_px, rim_k, sg):
        """an open wing (fly / flare / dive): shoulder -> wrist -> fingered primaries; secondaries trailing edge scalloped"""
        sw, up = self.spread["sweep"], self.spread["up"]
        S = lambda p: cam.pt(self._W(p))
        sh = np.array([sg * .85, .45, .85])
        wrist = sh + np.array([sg * 2.4 * (1 - .45 * sw), 1.0 * up, -1.2 * sw])
        tipd = np.array([sg * (2.6 * (1 - .7 * sw)), 1.2 * up - .1, -2.3 * sw - .4])
        lead = [sh, wrist, wrist + tipd * .55]
        fingers = []
        for k in range(6):          # the primaries: separated finger tips
            a = .0 + k * .18
            base = wrist + np.array([0, -.05 * k, -.35 * k])
            tip = base + tipd * (1.0 - .1 * k) + np.array([0, 0, -.45 * k]) + np.array([0, -.08 * k, 0])
            fingers.append((base, tip))
        trail = [fingers[-1][1] + np.array([-sg * .2, 0, -.3])]
        for k in range(5):           # the secondaries' trailing edge back to the body
            u = (k + 1) / 6
            trail.append(wrist * (1 - u) + sh * u + np.array([0, -.1, -1.7 + .3 * u]))
        trail.append(np.array([sg * .55, .25, -.6]))
        outline = [S(q) for q in lead] + [S(t) for _, t in fingers] + [S(q) for q in trail]
        shp = hull([S(q) for q in lead[:2]] + [S(q) for q in trail]) if False else None
        # build the wing as the union of the arm part and each finger (keeps the slots)
        arm_poly = poly([S(sh), S(wrist), S(fingers[0][0]), S(fingers[-1][0])] + [S(q) for q in trail])
        parts = [arm_poly]
        for base, tip in fingers:
            b = S(base); t = S(tip); d = np.array(t) - np.array(b); Ld = np.linalg.norm(d) + 1e-9; nn = np.array([-d[1], d[0]]) / Ld
            wpx = max(3, cam.rad(self._W(base), .26 * self.sc))
            parts.append(spline([tuple(np.array(b) + nn * wpx), tuple(np.array(b) + d * .6 + nn * wpx * .9), t, tuple(np.array(b) + d * .6 - nn * wpx * .8), tuple(np.array(b) - nn * wpx)], t=.5))
        wing = D.path_union(*parts)
        m = rast(wing, pad=8)
        gloss_form(pl, m, base=self.col['wing'], shade=self.col['shade'], sheen=self.col['sheen'], glint=self.col['glint'], light=L, rim=rim, rim_dir=rd, rim_px=rim_px, rim_k=rim_k, ink=ink * .9, smooth=.18, sheen_k=self.col['sheen_k'] * 1.2)
        mm = m.full(); px = self.head_px
        # covert rows and feather lines
        for row in range(3):
            for j in range(6):
                u = j / 5
                P = sh * (1 - u) + wrist * u + np.array([0, -.04, -.35 - .35 * row])
                q = S(P); qa = S(P + np.array([sg * .22, 0, 0])); qb = S(P - np.array([sg * .22, 0, 0])); qd = S(P + np.array([0, 0, -.2]))
                pl.stroke([qa, qd, qb], max(1.5, px * .06), max(1, px * .03), self.col['feather'], alpha=.5, clip=mm, taper=(.35, .35))
        for k in range(5):
            u = (k + .5) / 5
            a = wrist * (1 - u) + sh * u + np.array([0, -.03, -.8])
            b = trail[k + 1] if k + 1 < len(trail) else trail[-1]
            pl.stroke([S(a), S(b)], max(1.2, px * .035), 1, "#07070a", alpha=.65, clip=mm, taper=(.2, .4))
        for base, tip in fingers:
            pl.stroke([S(base + (tip - base) * .15), S(tip - (tip - base) * .08)], max(1.2, px * .035), 1, mix(CROW_SHEEN, CROW_GLINT, .4), alpha=.6, clip=mm, taper=(.2, .5))

    def _tail(self, pl, cam, L, rd, ink, rim, rim_px, rim_k):
        S = lambda p: cam.pt(self._W(p))
        pts = [np.array(q, float) for q in self.tail]
        side_l, side_r = [], []
        allp = []
        for i_, (q, w) in enumerate(zip(pts, self.tail_w)):
            th = .32 * (1 - i_ / max(1, len(pts) - 1)) + .06
            for sx_ in (-1, 1):
                for sy_ in (-1, 1):
                    allp.append(S(q + np.array([sx_ * w, sy_ * th, 0])))
        tip = pts[-1]; tw = self.tail_w[-1]
        allp += [S(tip + np.array([tw * u, 0, -.25 * (1 - u * u)])) for u in np.linspace(1, -1, 7)]
        shp = hull(allp)
        m = rast(shp, pad=8)
        gloss_form(pl, m, base=self.col['tail'], shade=self.col['shade'], sheen=self.col['sheen'], glint=self.col['glint'], sheen_k=self.col['sheen_k'], light=L, rim=rim, rim_dir=rd, rim_px=rim_px * .8, rim_k=rim_k, ink=ink * .85, smooth=.3)
        mm = m.full()
        for u in np.linspace(-.7, .7, 5):
            a = S(pts[0] + np.array([self.tail_w[0] * u * .8, 0, 0])); b = S(tip + np.array([tw * u, 0, -.2]))
            pl.stroke([a, b], max(1.2, self.head_px * .035), 1, "#07070a", alpha=.6, clip=mm, taper=(.3, .3))

    def _leg(self, pl, cam, L, rd, ink, rim, lg, i):
        S = lambda p: cam.pt(self._W(p))
        top, foot = np.array(lg[0], float), np.array(lg[1], float)
        px = self.head_px
        wt = max(2.5, cam.rad(self._W(top), .17 * self.sc))
        if self.tuck:
            return
        tars = D.taper_poly([S(top), S((top + foot) / 2), S(foot)], wt * 2, wt * 1.7, taper=(0, 0))
        m = form(pl, tars, self.col['leg'], light=L, shade=self.col['leg_sh'], core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=max(2, wt * .35), rim_k=.45, ink=ink * .7, R=wt)
        # the scutes: short bands down the front of the tarsus
        if px > 25:
            for t in np.linspace(.15, .85, 6):
                q = top * (1 - t) + foot * t; a = S(q + np.array([.12, 0, .05])); b = S(q + np.array([-.12, 0, .05]))
                pl.stroke([a, b], max(1, wt * .15), max(1, wt * .15), "#0c0c10", alpha=.6, clip=m.full(), taper=(.1, .1))
        # toes: three forward, one back, gripping the perch top, curved claws
        sg = 1 if foot[0] > 0 else -1
        toes = [(sg * .3, -.05, .8), (0, -.05, .92), (-sg * .22, -.05, .76), (0, -.05, -.6)]
        if self.pose == "flare": toes = [(.25, -.15, .8), (0, -.25, .95), (-.25, -.15, .8), (0, .1, -.6)]
        if self.pose == "lying": toes = [(sg * .18, .25, .45), (0, .3, .5), (-sg * .14, .25, .42), (0, .25, -.35)]      # curled in
        for tx, ty, tz in toes:
            end = foot + np.array([tx, ty, tz])
            midp = foot + np.array([tx, ty, tz]) * .55 + np.array([0, .06, 0])
            tw = max(2, wt * .55)
            toe = D.taper_poly([S(foot), S(midp), S(end)], tw * 2, tw * 1.4, taper=(0, .2))
            tm = form(pl, toe, self.col['leg'], light=L, shade=self.col['leg_sh'], core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=max(2, tw * .35), rim_k=.4, ink=ink * .55, R=tw)
            cdir = np.array([tx, 0, tz]); cdir = cdir / (np.linalg.norm(cdir) + 1e-9)
            claw_end = end + cdir * .22 + np.array([0, -.2, 0])
            pl.stroke([S(end), S(end + cdir * .18 + np.array([0, -.05, 0])), S(claw_end)], tw * 1.1, 1, "#0a0a0e", taper=(0, .8))

    def _snow(self, pl, cam, L):
        """a puffed cap of snow on the crown and the back (B's rule of three: snow_cap 0..1 grows the cap)"""
        S = lambda p: cam.pt(self._W(p))
        k = self.snow_cap
        top = self.hpt(0, .78, -.05); tp = S(top)          # sunk into the crown: the cap sits ON the head, its rim wraps down
        r = cam.rad(self._W(top), (.6 + .45 * k) * self.sc)
        h = cam.rad(self._W(top), (.2 + .5 * k) * self.sc)          # a soft pad of snow, not a tall egg
        cap = spline([(tp[0] - r * 1.05, tp[1] + r * .3), (tp[0] - r * .8, tp[1] - h * .5), (tp[0] - r * .2, tp[1] - h), (tp[0] + r * .4, tp[1] - h * .9),
                      (tp[0] + r * .95, tp[1] - h * .35), (tp[0] + r * 1.05, tp[1] + r * .3), (tp[0] + r * .5, tp[1] + r * .42), (tp[0] - r * .5, tp[1] + r * .42)], t=.7)
        form(pl, cap, PAL["snow"], light=L, shade=PAL["snow_shadow"], core=.05, grad=.6, rim="#ffffff", rim_px=4, ink=max(2, self.ink_px * .6), R=r * .5)
        back = self.blobs[0][0]; bp = S((0, back[1] + self.blobs[0][1][1] * .7, back[2] - .4))
        if self._facing((0, .6, -.8), (0, back[1] + self.blobs[0][1][1] * .7, back[2] - .4)) < .05: return      # the back is hidden: no snow over the face
        rb = cam.rad(self._W(back), (.9 + .3 * k) * self.sc)
        sb = spline([(bp[0] - rb, bp[1]), (bp[0] - rb * .4, bp[1] - rb * .3 * (.5 + k)), (bp[0] + rb * .5, bp[1] - rb * .25 * (.5 + k)), (bp[0] + rb, bp[1]), (bp[0], bp[1] + rb * .2)], t=.7)
        form(pl, sb, PAL["snow"], light=L, shade=PAL["snow_shadow"], core=.05, grad=.6, rim="#ffffff", rim_px=4, ink=max(2, self.ink_px * .6), R=rb * .4)


# ====================================================================== THE BOY (ball head, RED bobble cap, mustard raincoat)
CAP_RED, CAP_RED_SH = PAL["boy_cap_red"], "#5e1014"
COAT, COAT_SH, COAT_DK = PAL["boy_mustard"], "#7a4a10", "#b07a18"
TROUSER, TROUSER_SH = "#34405e", "#141a2c"
BOOT, BOOT_SH = "#2f6b4f", "#10281c"          # green wellies (the door green, a family thing)
SNAP = "#5a3e1c"

def BSPEC(**kw):
    """the boy's face spec (draw_face): eyes open|wide|closed|happy|squint|half (lid), brows calm|angry|sad|up|raised, mouth smile|flat|
    frown|open|o|grit|laugh|talk, look (x, y)"""
    s = dict(eyes="open", iris="#3a2618", lid=.08, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-4)
    s.update(kw); return s

def bobble_cap(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, bobble_dx=0.0, bobble_dy=0.0, on_head=True):
    """the red knit bobble cap on the ball: a tall soft crown (an ellipsoid dome over the skull), a ribbed turned-up cuff low on the
    brow, knit ribs converging to the top and the bobble. bobble_dx/dy: the bobble swinging (px). Returns the bobble's screen centre."""
    CL, CH = 12, 34                                   # cuff latitudes (deg) at the front
    def P(X, Y, Z): return head_pt(hx, hy, r, X, Y, Z, yaw, pitch)
    pts = []
    for ph in np.linspace(0, math.pi / 2, 7):
        for th in np.linspace(0, 2 * math.pi, 24, endpoint=False):
            pts.append(P(1.1 * math.cos(ph) * math.sin(th), .34 + .86 * math.sin(ph), 1.1 * math.cos(ph) * math.cos(th))[:2])
    crown = hull(pts)
    cm = form(p, crown, mix(CAP_RED, "#ffffff", .04), light=L, shade=CAP_RED_SH, core=.12, grad=.8, rim=rim, rim_dir=rd,
              rim_px=max(4, r * .05), ink=ink, R=r * .55, smooth=.35).full()
    top = P(0, 1.22, 0)
    for lo in range(-170, 180, 15):                    # knit ribs converging to the top
        a = math.radians(lo)
        base = P(1.12 * math.sin(a), .42, 1.12 * math.cos(a)); mid = P(.85 * math.sin(a), .95, .85 * math.cos(a))
        if mid[2] < .0: continue
        p.stroke([base[:2], mid[:2], top[:2]], max(2, r * .03), 1, mix(CAP_RED_SH, "#000000", .3), alpha=.45, clip=cm, taper=(0, .7))
        b2 = P(1.12 * math.sin(a + .1), .42, 1.12 * math.cos(a + .1)); m2 = P(.85 * math.sin(a + .1), .95, .85 * math.cos(a + .1))
        p.stroke([b2[:2], m2[:2]], max(1.5, r * .02), 1, "#ff9a80", alpha=.3, clip=cm, taper=(0, .7))
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.13)
    cuff = region_mask(g2, lambda lo, la: D.smoothstep(CL - 1.5, CL + 1.5, la + 1.5 * np.cos(np.radians(lo))) *
                       (1 - D.smoothstep(CH - 1.5, CH + 1.5, la + 2 * np.cos(np.radians(lo)))))
    form_m(p, cuff, CAP_RED, light=L, shade=CAP_RED_SH, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=max(4, r * .05), ink=ink, R=r * .12, smooth=.3)
    km = cuff.full()
    for lo in range(-176, 180, 8):
        a_ = on_ball(hx, hy, r * 1.13, lo, CL + 1, yaw, pitch); b_ = on_ball(hx, hy, r * 1.13, lo, CH - 1, yaw, pitch)
        if a_[2] < .05: continue
        p.stroke([a_[:2], b_[:2]], max(2, r * .022), max(2, r * .022), mix(CAP_RED, "#0a0610", .55), alpha=.55, clip=km, taper=(0, 0))
        a_ = on_ball(hx, hy, r * 1.13, lo + 4, CL + 1, yaw, pitch); b_ = on_ball(hx, hy, r * 1.13, lo + 4, CH - 1, yaw, pitch)
        p.stroke([a_[:2], b_[:2]], max(1.5, r * .015), 1, "#ffd0b8", alpha=.35, clip=km, taper=(0, 0))
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(CL - 10, CL - 3, la) * (np.abs(lo) < 100))
    p.multiply(sh, (.62, .55, .62), alpha=.7, blur=2)
    bx, by = top[0] + bobble_dx, top[1] + bobble_dy
    br = r * .3
    if on_head: bobble(p, bx, by - br * .3, br, L, rd, ink, rim)
    return (bx, by - br * .3)

def bobble(p, bx, by, br, L, rd, ink=12, rim=RIM, col=None, seed=4):
    """the fluffy knit pompom: a lumpy ball (tufts round its edge), shaded as one form, yarn strokes"""
    col = col or mix(CAP_RED, "#ffffff", .06)
    r_ = np.random.default_rng(seed)
    lumps = [ellipse(bx, by, br, br * .95)]
    for k in range(11):
        a = k / 11 * 2 * math.pi + r_.uniform(-.2, .2)
        lumps.append(ellipse(bx + math.cos(a) * br * .82, by + math.sin(a) * br * .8, br * .28, br * .26))
    shp = D.path_union(*lumps)
    m = form(p, shp, col, light=L, shade=CAP_RED_SH, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=max(3, br * .14), ink=ink * .8, R=br * .8)
    mm = m.full()
    for k in range(14):
        a = r_.uniform(0, 2 * math.pi); d0 = r_.uniform(.1, .6)
        x0, y0 = bx + math.cos(a) * br * d0, by + math.sin(a) * br * d0
        p.stroke([(x0, y0), (x0 + math.cos(a) * br * .35, y0 + math.sin(a) * br * .35)], max(1.5, br * .07), 1, mix(CAP_RED_SH, "#000000", .2), alpha=.5, clip=mm, taper=(.2, .6))
    return m

def boy_head(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, cap=True, bobble_dx=0.0, bobble_dy=0.0):
    """the boy's head at any yaw/pitch: the white ball, his face, ears, the red bobble cap (or a messy brown crop without it)"""
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec, face=False)
    out = dict(hx=hx, hy=hy, r=r)
    if cap:
        # a few brown locks peeping under the cuff at the nape and over the ears
        paint_hair(p, hx, hy, r, yaw, pitch, "#6a4128", hair_region(hl_front=18, hl_side=4, hl_back=-8, temple=7), L, rim=rim, rim_dir=rd,
                   ink=ink * .6, vol=1.03, locks=0, seed=5, shade="#2e1a10")
        out["bobble"] = bobble_cap(p, hx, hy, r, yaw, pitch, L, rd, ink, rim, bobble_dx, bobble_dy)
    else:
        paint_hair(p, hx, hy, r, yaw, pitch, "#6a4128", hair_region(hl_front=38, hl_side=6, hl_back=-44, temple=14), L, rim=rim, rim_dir=rd,
                   ink=ink * .8, vol=1.06, locks=7, seed=5, shade="#2e1a10")
    draw_face(p, hx, hy, r, yaw, pitch, spec, ink)
    return out

JUMPER = "#d8a32a"; JUMPER_SH = "#7a4a12"

def coat_torso(p, hx, hy, r, yaw, L, rd, ink=13, bottom=6.5, w=1.0, lean=0.0, rim=RIM, child=True, jumper=False):
    """the mustard raincoat body under a head at yaw (a pear seen at a yaw; runs off the frame for chest-up)"""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    top = hy + r * .72
    for t in np.linspace(0, 1, 16):
        y = top + (hy + r * bottom - top) * t
        wf = r * w * (.66 + .6 * math.sin(min(1, t / .3) * math.pi / 2) + .16 * min(1, t / .8))
        wd = wf * .82
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, t * 3) + lean * t
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + pts_l[::-1], t=.8)
    m = form(p, shp, JUMPER if jumper else COAT, light=L, shade=JUMPER_SH if jumper else COAT_SH, core=.1, grad=.8, bounce="#9a7a5a", bounce_k=.3,
             rim=rim, rim_dir=rd, rim_px=12, spec=None if jumper else (.06, 26), ink=ink, ao=.5, ao_r=24, R=r * 1.6)
    return m.full(), shp, dict(sh_l=pts_l[3], sh_r=pts_r[3], a=a, pts_l=pts_l, pts_r=pts_r)

def coat_hood(p, hx, hy, r, yaw, L, rd, ink=13, rim=RIM):
    """the raincoat's hood down, bunched behind the neck"""
    a = math.radians(yaw); s = math.sin(a); cb = math.cos(a)
    cx = hx - s * r * .55; cy = hy + r * (.95 - .25 * max(0, -cb))
    rx = r * (1.0 + .1 * abs(s)); ry = r * (.45 + .22 * max(0, -cb))
    shp = spline([(cx - rx, cy + ry * .2), (cx - rx * .7, cy - ry * .8), (cx, cy - ry * 1.05), (cx + rx * .7, cy - ry * .8), (cx + rx, cy + ry * .2),
                  (cx + rx * .6, cy + ry * .95), (cx - rx * .6, cy + ry * .95)], t=.8)
    m = form(p, shp, mix(COAT, "#000000", .05), light=L, shade=COAT_SH, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=8, spec=(.1, 20), ink=ink, R=r * .45)
    if cb < .2:
        mm = m.full()
        p.stroke([(cx - rx * .75, cy - ry * .45), (cx, cy - ry * .75), (cx + rx * .75, cy - ry * .45)], ink * .6, ink * .6, INK_W, clip=mm)
        p.stroke([(cx - rx * .7, cy - ry * .3), (cx, cy - ry * .55), (cx + rx * .7, cy - ry * .3)], r * .12, r * .12, COAT_SH, alpha=.55, clip=mm, blur=3)
        p.stroke([(cx, cy - ry * .2), (cx + s * r * .1, cy + ry * .8)], ink * .5, 1, INK_W, alpha=.8, clip=mm, taper=(.2, .5))
    return m

def coat_front(p, bm, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, bottom=6.5, pockets=True):
    """the raincoat front: stand collar with points, the placket with brass snaps, flap pockets, yoke seam, folds, a faint wet sheen"""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    fx = hx + s * r * .45
    if cb > -.25:
        k = max(.25, cb)
        # collar: two pointed flaps meeting under the chin
        for sg in (-1, 1):
            if cb < .35 and sg * s < 0: continue
            c0 = (fx + sg * r * .68 * k, hy + r * .72); c1 = (fx + sg * r * .05, hy + r * 1.02); c2 = (fx + sg * r * .5 * k, hy + r * 1.32)
            flap = spline([c0, (fx + sg * r * .3 * k, hy + r * .78), c1, c2], t=.4)
            form(p, flap, mix(COAT, "#ffffff", .08), light=L, shade=COAT_SH, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=ink * .7, R=r * .12, clip=bm)
        # placket line and snaps down the front
        p.stroke([(fx + r * .02, hy + r * 1.05), (fx + r * .06 * s, hy + r * bottom)], r * .05, r * .05, COAT_SH, alpha=.55, clip=bm, taper=(0, 0))
        p.stroke([(fx + r * .1, hy + r * 1.05), (fx + r * .1 + r * .06 * s, hy + r * bottom)], 3, 3, INK_W, alpha=.7, clip=bm, taper=(0, 0))
        for i in range(5):
            y_ = hy + r * (1.55 + i * .9)
            if y_ > hy + r * bottom - r * .2: break
            sn = ellipse(fx + r * .2 + r * .05 * s, y_, r * .085 * max(.5, k), r * .08)
            form(p, sn, "#b08a3a", light=L, shade=SNAP, core=.1, spec=(.6, 10), ink=3, R=r * .05, clip=bm)
        if pockets and cb > .1:
            for sg in (-1, 1):
                if cb < .45 and sg * s < 0: continue
                px_ = fx + sg * r * .78 * k; py_ = hy + r * 3.3
                fl = spline([(px_ - r * .42 * k, py_), (px_ + r * .42 * k, py_ - r * .03), (px_ + r * .45 * k, py_ + r * .3), (px_ - r * .42 * k, py_ + r * .33)], t=.25)
                form(p, fl, mix(COAT, "#000000", .03), light=L, shade=COAT_SH, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .55, R=r * .12, clip=bm)
                form(p, ellipse(px_, py_ + r * .2, r * .06, r * .055), "#b08a3a", light=L, shade=SNAP, core=.1, spec=(.5, 10), ink=2.5, R=r * .04, clip=bm)
                p.stroke([(px_ - r * .4 * k, py_ + r * .34), (px_ - r * .42 * k, py_ + r * 1.0)], 3, 3, COAT_SH, alpha=.5, clip=bm, taper=(0, 0))
        # yoke seam across the chest (the raincoat's cape-back), stitched
        p.stroke([(hx - r * 1.1, hy + r * 1.55), (fx, hy + r * 1.75), (hx + r * 1.1, hy + r * 1.55)], 3, 3, COAT_SH, alpha=.6, clip=bm, taper=(0, 0))
    else:
        # back: the yoke and a centre vent
        p.stroke([(hx - r * 1.1, hy + r * 1.5), (hx, hy + r * 1.62), (hx + r * 1.1, hy + r * 1.5)], 3, 3, COAT_SH, alpha=.6, clip=bm, taper=(0, 0))
        p.stroke([(hx - s * r * .2, hy + r * 3.6), (hx - s * r * .25, hy + r * bottom)], 3, 3, INK_W, alpha=.6, clip=bm, taper=(0, 0))
    folds(p, bm, [[(hx - r * .95, hy + r * 1.9), (hx - r * .55, hy + r * 2.5)], [(hx + r * .9, hy + r * 2.1), (hx + r * .55, hy + r * 2.7)],
                  [(hx - r * .6, hy + r * 4.4), (hx - r * .2, hy + r * 4.9)], [(hx + r * .3, hy + r * 4.3), (hx + r * .8, hy + r * 4.8)]],
          w=r * .2, dark="#3a2206", lit="#fff0b0", a=.42, blur=r * .06, light2=(-L[0], -L[1]))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), COAT_DK, n=9, r=(r * .3, r * .8), a=.16, seed=int(abs(yaw)) + 5)

def jumper_knit(p, bm, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, bottom=6.5, info=None):
    """the mustard knit jumper (cap off, shot 25): ribbed crew neck, vertical cable ribs, a soft hem rib, no sheen"""
    a = math.radians(yaw); s = math.sin(a); cb = math.cos(a)
    fx = hx + s * r * .45
    neck = ellipse(fx - s * r * .2, hy + r * .9, r * .62 * max(.5, abs(cb)) + r * .1, r * .2)
    form(p, neck, mix(JUMPER, "#ffffff", .06), light=L, shade=JUMPER_SH, core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .6, R=r * .15, clip=bm)
    for k in range(-6, 7):
        x0 = fx + k * r * .22 * max(.4, abs(cb))
        p.stroke([(x0, hy + r * 1.15), (x0 + s * r * .05, hy + r * min(bottom, 4.0))], r * .05, r * .05, JUMPER_SH, alpha=.28, clip=bm, taper=(0, 0))
    for k in (-1, 1):
        x0 = fx + k * r * .45 * max(.4, abs(cb))
        pts = [(x0 + r * .07 * math.sin(t * 2.2), hy + r * (1.4 + t * .45)) for t in range(12)]
        p.stroke(pts, r * .12, r * .12, mix(JUMPER, "#ffffff", .12), alpha=.5, clip=bm, taper=(0, 0))
    mottle(p, bm, (int(hx - 2 * r), int(hy), int(hx + 2 * r), int(hy + r * bottom)), JUMPER_SH, n=7, r=(r * .3, r * .8), a=.12, seed=9)
    # shoulder seams (set-in sleeves) so it reads as a jumper, not a dress
    for sg in (-1, 1):
        sx = hx + sg * r * 1.0 * max(.45, abs(cb)) - s * r * .15
        p.stroke([(sx - sg * r * .05, hy + r * 1.05), (sx + sg * r * .12, hy + r * 1.7), (sx + sg * r * .1, hy + r * 2.4)], 3, 3, JUMPER_SH, alpha=.7, clip=bm, taper=(.1, .1))
    # the ribbed hem at the hip and the navy trousers below it
    hem = hy + r * 4.2
    if hy + r * bottom > hem + r * .3:
        tro = poly([(hx - r * 2.5, hem + r * .25), (hx + r * 2.5, hem + r * .25), (hx + r * 2.5, hy + r * bottom + r), (hx - r * 2.5, hy + r * bottom + r)])
        form(p, tro, TROUSER, light=L, shade=TROUSER_SH, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=0, R=r * .6, clip=bm)
        p.stroke([(fx + s * r * .1, hem + r * .5), (fx + s * r * .15, hy + r * bottom)], 3, 3, INK_W, alpha=.7, clip=bm, taper=(0, 0))
        band = poly([(hx - r * 2.5, hem - r * .2), (hx + r * 2.5, hem - r * .2), (hx + r * 2.5, hem + r * .28), (hx - r * 2.5, hem + r * .28)])
        form(p, band, mix(JUMPER, "#000000", .06), light=L, shade=JUMPER_SH, core=.1, ink=0, R=r * .2, clip=bm)
        for k in range(-14, 15):
            x0 = hx + k * r * .13
            p.stroke([(x0, hem - r * .18), (x0, hem + r * .26)], 2, 2, JUMPER_SH, alpha=.45, clip=bm, taper=(0, 0))
        p.stroke([(hx - r * 2.5, hem + r * .28), (hx + r * 2.5, hem + r * .28)], ink * .6, ink * .6, INK_W, clip=bm, taper=(0, 0))

def coat_arm(p, sh, hand, L, rd, hr, ink=13, w=None, bend=.18, rim=RIM, hold=None, dark=0.0, hand_under=None, jumper=False):
    """a raincoat sleeve as ONE tube from the shoulder + a darker cuff band + the round ball hand. hold(p, hand): a prop drawn after the
    ball so it sinks into the grip. hand_under(p, hand): drawn before the ball (a prop behind the hand)."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    col = mix(JUMPER if jumper else COAT, "#000000", dark)
    d = hand - sh; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh + d * .5 + nrm * Ln * bend
    w = w or hr * 1.2
    sp = D.sample_spline([tuple(sh), tuple(el), tuple(hand)], 30)
    # the sleeve ends one hand-radius short of the hand centre (the ball sits IN the cuff, never floats past it)
    seg = np.hypot(np.diff([q[0] for q in sp]), np.diff([q[1] for q in sp])); cum = np.concatenate([[0], np.cumsum(seg)])
    k = max(3, int(np.searchsorted(cum, max(cum[-1] * .5, cum[-1] - hr * .95))))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sleeve = D.taper_poly(cp, w * 2.1, w * 1.85, taper=(0, 0))
    sm = form(p, sleeve, col, light=L, shade=mix(JUMPER_SH if jumper else COAT_SH, "#000000", dark), core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7,
              spec=None if jumper else (.1, 20), ink=ink, R=w)
    if jumper:
        for u in np.linspace(.1, .8, 8):
            x_, y_, tx_, ty_ = sp[int(u * (k - 1))]
            p.stroke([(x_ - ty_ * w * .9, y_ + tx_ * w * .9), (x_ + ty_ * w * .9, y_ - tx_ * w * .9)], 2, 2, JUMPER_SH, alpha=.35, clip=sm.full(), taper=(.3, .3))
    x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
    cb = D.taper_poly([(x - tx * w * .5, y - ty * w * .5), (x, y)], w * 1.9, w * 1.9, taper=(0, 0))
    form(p, cb, mix(col, "#000000", .12), light=L, shade=mix(COAT_SH, "#000000", .2), core=.1, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .4)
    if hand_under: hand_under(p, tuple(hand))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    form(p, ball, SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold: hold(p, tuple(hand))
    if bend and abs(bend) > .05:
        x2, y2, tx2, ty2 = sp[len(sp) // 2]; nx2, ny2 = -ty2, tx2; sg = 1 if bend > 0 else -1
        bx, by = x2 + nx2 * w * .95 * sg, y2 + ny2 * w * .95 * sg
        p.stroke([(bx, by), (bx - nx2 * sg * w * .55 - tx2 * w * .3, by - ny2 * sg * w * .55 - ty2 * w * .3)], ink * .5, 1, INK_W, alpha=.85, taper=(0, .6))
    return tuple(el)

def boy_legs(p, hx, hy, r, yaw, L, rd, ink=13, rim=RIM, hem=3.6, ground=5.6, stance=0.0, tiptoe=0.0, bend=0.0):
    """short wide chibi legs in navy trousers and green wellies, from under the coat hem (hy + r*hem) to the ground (hy + r*ground).
    stance: feet apart; tiptoe 0..1 lifts the heels; bend 0..1 crouches (knees forward)."""
    a = math.radians(yaw); s = math.sin(a)
    feet = []
    for sg in (-1, 1):
        x0 = hx + sg * r * .42 + s * r * .1
        x1 = x0 + sg * r * (.1 + stance * .3) + s * r * .25
        top = (x0, hy + r * hem - r * .2); knee = (x0 * .5 + x1 * .5 + s * r * .25 * bend, hy + r * (hem + ground) / 2 - r * .1 * bend)
        boot_top = (x1, hy + r * ground - r * .75)
        leg = D.taper_poly([top, knee, boot_top], r * .62, r * .55, taper=(0, 0))
        form(p, leg, TROUSER, light=L, shade=TROUSER_SH, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=r * .3)
        # the welly: shaft + foot pointing the way he faces
        fx_ = x1 + s * r * .35; gy = hy + r * ground
        heel = gy - r * .22 * tiptoe
        boot = spline([(x1 - r * .3, boot_top[1] - r * .05), (x1 + r * .3, boot_top[1] - r * .05), (x1 + r * .3, heel - r * .2),
                       (fx_ + r * .45 + abs(s) * r * .2, gy - r * .12), (fx_ + r * .4 + abs(s) * r * .2, gy), (x1 - r * .32, heel)], t=.35)
        if s < 0: boot = spline([(x1 + r * .3, boot_top[1] - r * .05), (x1 - r * .3, boot_top[1] - r * .05), (x1 - r * .3, heel - r * .2),
                                 (fx_ - r * .45 - abs(s) * r * .2, gy - r * .12), (fx_ - r * .4 - abs(s) * r * .2, gy), (x1 + r * .32, heel)], t=.35)
        form(p, boot, BOOT, light=L, shade=BOOT_SH, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=5, spec=(.35, 18), ink=ink, R=r * .25)
        p.stroke([(x1 - r * .3, boot_top[1] + r * .05), (x1 + r * .3, boot_top[1] + r * .05)], r * .08, r * .08, mix(BOOT, "#000000", .35), alpha=.8, taper=(0, 0))
        feet.append((fx_, gy))
    return feet

def boy(p, hx, hy, r, yaw, pitch, spec, L, rd, ink=13, rim=RIM, bottom=6.5, arms=(), w=1.0, lean=0.0, head=True, cap=True,
        legs=None, bobble_dx=0.0, bobble_dy=0.0, pockets=True, head_dx=0.0, head_dy=0.0, jumper=False):
    """THE BOY chest-up (or to `bottom` head radii; legs=dict(...) for boy_legs on a full figure) at yaw/pitch.
    arms: list of dict(sh='near'|'far'|'left'|'right'|(x, y), hand=(x, y), bend, hold, hand_under, front=True, before_head=True, hr, dark).
    Returns anchors (near, far, left, right shoulders; bobble)."""
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    shy = hy + r * 1.38
    anchors = dict(near=(hx + math.copysign(r * 1.02, s if abs(s) > .02 else 1) * max(.35, abs(cb)) + s * r * .1, shy),
                   far=(hx - math.copysign(r * 1.02, s if abs(s) > .02 else 1) * max(.35, abs(cb)) - s * r * .35, shy),
                   left=(hx - r * 1.1 * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.1 * max(.4, abs(cb)) - s * r * .2, shy))
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        coat_arm(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w"), bend=ar.get("bend", .18), rim=rim,
                 hold=ar.get("hold"), dark=ar.get("dark", 0.0), hand_under=ar.get("hand_under"), jumper=jumper)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    if legs is not None: boy_legs(p, hx, hy, r, yaw, L, rd, ink, rim, **legs)
    if cb > -.2 and not jumper: coat_hood(p, hx, hy, r, yaw, L, rd, ink, rim)
    bm, shp, info = coat_torso(p, hx, hy, r, yaw, L, rd, ink, bottom, w, lean, rim, jumper=jumper)
    if jumper: jumper_knit(p, bm, hx, hy, r, yaw, L, rd, ink, rim, bottom, info=info)
    else: coat_front(p, bm, hx, hy, r, yaw, L, rd, ink, rim, bottom, pockets)
    if cb <= -.2 and not jumper: coat_hood(p, hx, hy, r, yaw, L, rd, ink, rim)
    p.multiply(ellipse(hx + s * r * .1, hy + r * .95, r * .75, r * .3), (.55, .5, .58), alpha=.6, blur=r * .08, clip=bm)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    out = dict(bm=bm, torso=shp, **anchors)
    if head:
        out.update(boy_head(p, hx + head_dx, hy + head_dy, r, yaw, pitch, spec, L, rd, ink=ink, rim=rim, cap=cap, bobble_dx=bobble_dx, bobble_dy=bobble_dy))
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    return out


# ====================================================================== THE STONE
def stone(p, x, y, rx, L, rd=None, ink=6, rot=0.0, rim=RIM, band=True, dust=0.0, ry=None, view="side"):
    """the flat warm-grey pebble with a pale band. view 'side' (seen edge-on-ish: a flat lozenge) | 'top' (from above: an oval with the
    band across). dust 0..1 greys it (C 39). Returns the mask."""
    ry = ry or (rx * (.52 if view == "side" else .78))
    shp = ellipse(x, y, rx, ry, rot=rot)
    col = mix(PAL["stone"], "#b8b0a4", dust * .6)
    m = form(p, shp, col, light=L, shade=mix(col, "#3a3036", .55), core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=max(2, rx * .08), spec=(.08, 12),
             ink=ink, R=rx * .5)
    mm = m.full()
    if band:
        a = math.radians(rot)
        c, s_ = math.cos(a), math.sin(a)
        def R_(u, v): return (x + u * c - v * s_, y + u * s_ + v * c)
        pts = [R_(-rx * .25 + rx * .15 * math.sin(t * 3), ry * t) for t in np.linspace(-1.1, 1.1, 7)]
        p.stroke(pts, rx * .2, rx * .17, mix(PAL["stone_band"], "#b8b0a4", dust * .5), alpha=.95, clip=mm, taper=(0, 0))
        p.stroke([(q[0] + rx * .07, q[1]) for q in pts], rx * .05, rx * .04, "#8a8070", alpha=.5, clip=mm, taper=(0, 0))
    for k in range(4):     # a few speckles
        r_ = np.random.default_rng(k + 3)
        qx, qy = x + r_.uniform(-.6, .6) * rx, y + r_.uniform(-.4, .4) * ry
        p.flat(ellipse(qx, qy, rx * .03 + 1, rx * .03 + 1), "#5a5048", alpha=.6, clip=mm)
    if dust > 0:
        p.flat(ellipse(x - rx * .1, y - ry * .3, rx * .8, ry * .5), "#d8d0c4", alpha=.5 * dust, clip=mm, blur=rx * .1)
    return m

def stone_smear(p, x0, y0, x1, y1, w, L, ink=5):
    """the thrown stone as a short grey smear (motion streak tapering behind it) with the stone at the head end (x1, y1)"""
    p.stroke([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2), (x1, y1)], w * .2, w * .9, "#c8c0b4", alpha=.55, taper=(.9, 0), blur=2)
    p.stroke([(x0 * .4 + x1 * .6, y0 * .4 + y1 * .6), (x1, y1)], w * .3, w * .8, "#a89e92", alpha=.7, taper=(.9, 0), blur=1)
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return stone(p, x1, y1, w * .6, L, ink=ink, rot=ang)


# ====================================================================== the source-tag plate (screen-fixed)
_TAGS = {}
def _tag_img(text, cap=38):
    k = (text, cap)
    if k in _TAGS: return _TAGS[k]
    f = font(cap / .72)
    tw = f.measureText(text)
    w, h = int(tw + 64), int(cap * 1.7)
    sf = skia.Surface(w + 16, h + 16); c = sf.getCanvas(); c.clear(0)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 11, w, h), 16, 16), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 8, w, h), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.11, .09, .12, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(9.5, 9.5, w - 3, h - 3), 14.5, 14.5),
                skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .9, .78, .35), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    c.drawString(text, 8 + 32, 8 + h / 2 + cap / 2, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .92, .84, 1)))
    _TAGS[k] = sf.makeImageSnapshot()
    return _TAGS[k]

def source_tag(c, text, p=1.0, x=80, y=236, cap=38):
    """the source plate: cream text (cap 38 px) on a dark rounded plate; its left edge at x, its middle at y. p: 0..1 slide-in
    progress from the left edge (eased here), >= 1 resting. Draw it OUTSIDE scenelib.camera (screen-fixed)."""
    if p <= 0: return
    img = _tag_img(text, cap)
    t = min(1.0, p); t = 1 - (1 - t) ** 3
    dx = -(img.width() + x) * (1 - t)
    c.drawImage(img, x - 8 + dx, y - img.height() / 2, LIN)


# ====================================================================== restore saturation inside a character after the grade
def restore(img, mask, sat=1.6, val=1.0):
    """give a region (alpha mask, full frame) its saturation back after the grade (the crow's blue-violet sheen, the boy's red cap)"""
    hsv = cv2.cvtColor(np.clip(img, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    m = np.clip(mask, 0, 1).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (sat - 1) * m), 0, 1)
    if val != 1.0: hsv[..., 2] = np.clip(hsv[..., 2] * (1 + (val - 1) * m), 0, 1)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)


# ====================================================================== THE YARD (one 3D layout, painted per camera)
# world: metres. x east (the house door at x 1.1), y up, z north (the street fence at z 1, the house front at z 14).
# The LOW SUN is in the north behind the house (the back light of every yard shot looking north).
# The crow's post = the gate post left of the path, top at POST_TOP; the stone lies at STONE (house side of the post foot).
HOUSE_Z = 14.0
DOOR = (.6, 1.6, .2, 2.3)              # x0, x1, y0, y1 on the house front
WINDOW = (2.6, 4.4, .95, 2.3)          # the ground-floor window right of the door (curtain, warm light)
UP_WINDOWS = [(-1.6, -.2, 3.3, 4.55), (2.8, 4.2, 3.3, 4.55)]
EAVES_Y, RIDGE_Y, RIDGE_Z = 5.5, 8.3, 18.5
HOUSE_X = (-4.0, 8.5)
FENCE_Z = 1.0
POST = (-.2, FENCE_Z)                  # the crow's post (x, z): 0.16 square, 1.45 tall, a flat cap
POST_H, POST_W = 1.45, .16
POST_TOP = (-.2, POST_H + .05, FENCE_Z)
POST2 = (1.9, FENCE_Z)
STONE = (.02, 0.0, 1.32)
NESTBOX = (-2.6, 4.75, HOUSE_Z - .12)
FEEDER = (4.75, 2.55, HOUSE_Z - .45)   # the feeder hook on its bracket beside the window
OAK = (7.6, 9.0)
SUN_W = (.22, .26, 1.0)                # world direction TO the low sun (north, a little east, low)
CROW_SCALE = .066                      # metres per crow unit (a perched crow ~ .4 m)

SEASON = {
    #           sky top, sky low,   lawn,        lawn dark,  roof,      oak leaves (main, lit, shade), snow 0..1, ambient, sun col, sun k
    "autumn":       dict(sky=("#6aa4b2", "#f4d6a0"), lawn=PAL["lawn_gold"], lawn_dk="#8a6a2a", roof="#5a3a36", leaves=("#c8602a", "#f2a040", "#7a3018"), leaf_n=1.0, snow=0.0, amb=(.86, .8, .8), sun=(1.0, .78, .48), sun_k=1.0),
    "late_autumn":  dict(sky=("#7a9ea8", "#e8c89a"), lawn=mix(PAL["lawn_gold"], "#7a6a48", .4), lawn_dk="#5a4a2a", roof="#56393a", leaves=("#a8502a", "#d88a40", "#5a2818"), leaf_n=.4, snow=0.0, amb=(.82, .78, .8), sun=(1.0, .76, .5), sun_k=.9),
    "first_snow":   dict(sky=(PAL["sky_winter"], "#c8d4dc"), lawn=mix(PAL["lawn_gold"], "#6a6a5a", .5), lawn_dk="#4a4a3a", roof="#4e3a3a", leaves=("#8a5a3a", "#b88a5a", "#4a2a1a"), leaf_n=.1, snow=.45, amb=(.74, .78, .86), sun=(.95, .85, .7), sun_k=.6),
    "winter":       dict(sky=(PAL["sky_winter"], "#b8c8d4"), lawn=PAL["snow"], lawn_dk=PAL["snow_shadow"], roof="#4e3a3a", leaves=None, leaf_n=0, snow=1.0, amb=(.74, .78, .88), sun=(.95, .88, .78), sun_k=.55),
    "winter_night": dict(sky=(PAL["sky_night"], "#3a4a6e"), lawn=PAL["snow"], lawn_dk=PAL["snow_shadow"], roof="#3a2e36", leaves=None, leaf_n=0, snow=1.0, amb=(.34, .4, .62), sun=(.7, .78, 1.0), sun_k=.35),
    "frozen_morning": dict(sky=("#8aa4c0", "#f4d8c8"), lawn="#f2f4f6", lawn_dk="#b4c4d4", roof="#4e3a3a", leaves=None, leaf_n=0, snow=1.0, amb=(.8, .82, .9), sun=(1.0, .86, .74), sun_k=.8),
}

def _clip_near(cpts, near=.05):
    """Sutherland-Hodgman clip of a camera-space polygon at z = near"""
    out = []
    n = len(cpts)
    for i in range(n):
        a, b = cpts[i], cpts[(i + 1) % n]
        ia, ib = a[2] >= near, b[2] >= near
        if ia: out.append(a)
        if ia != ib:
            t = (near - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
    return out

def _noise2(x, z, seed=0, scale=1.0):
    """smooth value noise on the world plane (numpy arrays)"""
    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    x = x / scale; z = z / scale
    i, j = np.floor(x), np.floor(z); fx, fz = x - i, z - j
    ux, uz = fx * fx * (3 - 2 * fx), fz * fz * (3 - 2 * fz)
    a, b, c, d = h(i, j), h(i + 1, j), h(i, j + 1), h(i + 1, j + 1)
    return a + (b - a) * ux + (c - a) * uz + (a - b - c + d) * ux * uz


class YCam(Cam):
    """the yard's camera: like Cam, but world +x is screen RIGHT when looking north (+z). Use Yard.cam(name) or Yard.cam_at(eye, target, f)
    for anything placed in the yard's world (Cam itself mirrors x)."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        super().__init__(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll)
        self.r = -self.r


class Yard:
    """the yard as ONE 3D layout. Yard.cam(name) -> Cam for the named cameras; Yard().render(cam, season, ...) -> dict(img (H, W, 3) float
    linear-ish RGB before the light pass, occl (H, W) alpha of everything that is not sky (for core glows), sun (x, y) screen point of the
    sun (may be off-frame), pts {name: (x, y)} screen points (post_top, stone, door, window, feeder, nestbox), Lw world sun direction).
    seasons: autumn, late_autumn, first_snow, winter, winter_night, frozen_morning. tod: None (the season's own) | 'overcast' | 'dusk'.
    stone: 'visible' | 'under_snow' | 'revealed' | None.  feeder: False | True (hung at FEEDER).  door: 0..1 open.  skip: names of parts
    not to draw ('post', 'fence', 'stone', 'house', 'oak') - e.g. skip the post when a shot paints its own close post."""
    CAMS = {
        # name: (eye, target, f). Every camera looks north into the back light unless named otherwise.
        "STAKEOUT_CAM": ((.62, 2.02, -.92), (1.25, .95, 14.0), 1050.0),     # behind the crow's post, a little high: crow near left, door + window beyond
        "OAK_HIGH":     ((6.4, 6.6, 7.2), (-.2, .4, 1.4), 820.0),           # from the oak, high, down over the white yard to the post
        "LAWN_LOW":     ((6.2, .55, 4.6), (-1.0, 1.9, 6.4), 700.0),         # low on the lawn by the oak: the post back-left, the house far right
        "POST_TOP":     ((-.95, 1.62, .15), (1.1, 1.3, 14.0), 1000.0),      # beside the post top at crow height, looking at the door
        "DOORSTEP":     ((1.5, 1.0, 9.8), (1.1, 1.3, 14.0), 950.0),         # from the path at a child's height, the door ahead
        "LANE_NIGHT":   ((3.2, 1.6, -9.5), (1.2, 2.0, 14.0), 1500.0),       # across the lane at night: the house, one warm window, the fence
    }

    @staticmethod
    def cam(name, cx=540.0, cy=960.0):
        e, t, f = Yard.CAMS[name]
        return YCam(e, t, f=f, cx=cx, cy=cy)

    @staticmethod
    def cam_at(eye, target, f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        return YCam(eye, target, f=f, cx=cx, cy=cy, roll=roll)

    def __init__(self, seed=3):
        self.seed = seed

    # ---------------------------------------------------------------- helpers
    def _poly(self, cam, P):
        cp = [cam.cam(q) for q in P]
        cp = _clip_near(cp)
        if len(cp) < 3: return None
        return [(float(cam.cx + cam.f * c[0] / c[2]), float(cam.cy - cam.f * c[1] / c[2])) for c in cp]

    def _face(self, pl, cam, P, col, n, ink=3.0, alpha=1.0, lit_k=None, clip=None, tex=None):
        """a flat face with normal n: lit by the sun (back light: most fronts are in shade) + ambient; inked edges"""
        q = self._poly(cam, P)
        if q is None: return None
        e = cam.e; c0 = np.mean(np.array(P, float), axis=0)
        if np.dot(np.array(n, float), e - c0) <= 0: return None          # back face
        S = self.S
        sun = max(0.0, float(np.dot(unit(n), unit(SUN_W)))) * S["sun_k"]
        k = np.array(S["amb"], np.float32) * .95 + np.array(S["sun"], np.float32) * sun * (1.1 if lit_k is None else lit_k)
        colv = np.clip(np.array(D.C(col), np.float32) * k, 0, 1)
        shp = poly(q)
        m = pl.flat(shp, tuple(colv), alpha=alpha, clip=clip)
        if tex is not None: tex(pl, cam, P, m)
        if ink: pl.ink(shp, ink, mix(col, "#1a1014", .78), alpha=.9 * alpha, clip=clip)
        return m

    def _box(self, pl, cam, x0, x1, y0, y1, z0, z1, col, ink=3.0, top=None, lit_k=None):
        faces = [([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], (0, 0, -1)),
                 ([(x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1)], (0, 0, 1)),
                 ([(x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)], (-1, 0, 0)),
                 ([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], (1, 0, 0)),
                 ([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (0, 1, 0))]
        e = cam.e
        faces.sort(key=lambda f_: -np.linalg.norm(np.mean(np.array(f_[0]), axis=0) - e))
        for P, n in faces:
            self._face(pl, cam, P, top if (n[1] == 1 and top is not None) else col, n, ink=ink, lit_k=lit_k)

    def pt(self, cam, P): return cam.pt(P)

    @staticmethod
    def crow_anchor(cam, P=None, scale=None):
        """where a crow standing on the fence post lands in this camera: dict(feet=(x, y) px, ppu=px per crow unit at the feet,
        M=(origin, heading, scale) for Crow.paint(..., M=M) with the crow facing the house (+z). P: world point of its feet (default the post top)."""
        P = np.array(P if P is not None else POST_TOP, float); sc = scale or CROW_SCALE
        return dict(feet=cam.pt(P), ppu=cam.rad(P, sc), M=(tuple(P), 0.0, sc))

    # ---------------------------------------------------------------- render
    def render(self, cam, season="autumn", tod=None, stone="visible", feeder=False, door=0.0, skip=(), leaves_path=True, window_k=1.0,
               porch=None, curtain=0.0, fog=None):
        S = dict(SEASON[season]); self.S = S; self.season = season
        night = season == "winter_night"
        if tod == "overcast":
            S.update(sky=("#8a9aa8", "#c8ccd0"), sun_k=.15, amb=(.78, .8, .86), sun=(.85, .9, 1.0))
        elif tod == "dusk":
            S.update(sky=("#4a5a86", "#e8a07a"), sun_k=.5, amb=(.55, .52, .62))
        e = cam.e
        img = np.zeros((H, W, 3), np.float32)
        occl = np.zeros((H, W), np.float32)
        # ---- per-pixel rays
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        dirs = cam.fwd[None, None, :] + cam.r[None, None, :] * dx[..., None] + cam.u[None, None, :] * dy[..., None]
        dirs = dirs / np.linalg.norm(dirs, axis=2, keepdims=True)
        # ---- sky: gradient by elevation, the sun's glow, clouds
        el = np.clip(dirs[..., 1], -.2, 1)
        t = np.clip(el / .45, 0, 1) ** .7
        top, low = np.array(D.C(S["sky"][0]), np.float32), np.array(D.C(S["sky"][1]), np.float32)
        sky = low * (1 - t[..., None]) + top * t[..., None]
        sunv = unit(SUN_W)
        cs = np.clip(dirs @ sunv, -1, 1)
        if not night:
            sky = sky + np.array(S["sun"], np.float32) * (np.clip(cs, 0, 1) ** 40 * .55 + np.clip(cs, 0, 1) ** 6 * .18)[..., None] * (S["sun_k"] + .2)
        img[:] = sky
        sun_xy = cam.pt(e + sunv * 1000) if cam.depth(e + sunv * 1000) > 0 else (cam.cx, -2000)
        self.sun_xy = sun_xy
        sk = Plane()
        if not night:
            if tod == "overcast":
                cloud_sky(sk, sun_xy, [(int(cam.cy - cam.f * .55), 60, 5, "#9aa4b0", "#d8dce0", "#7a8492"), (int(cam.cy - cam.f * .3), 90, 4, "#8a94a2", "#c8ccd2", "#6a7482")], seed=self.seed)
            else:
                cloud_sky(sk, sun_xy, [(int(cam.cy - cam.f * .7), 40, 3, "#b8c4c8", "#fff0d0", "#8a9aa8"), (int(cam.cy - cam.f * .45), 64, 3, "#c8b8a8", "#ffe0b0", "#9a8a90")], seed=self.seed)
        else:
            # stars and the moon
            r_ = np.random.default_rng(5)
            for _ in range(140):
                x, y = r_.uniform(0, W), r_.uniform(0, H * .55); s_ = r_.uniform(.8, 2.2)
                sk.add(ellipse(x, y, s_, s_), "#f0f4ff", alpha=r_.uniform(.3, .9), blur=.6)
            mv = unit((-.35, .45, 1.0)); mp = cam.pt(e + mv * 1000)
            if cam.depth(e + mv * 1000) > 0:
                sk.flat(ellipse(mp[0], mp[1], 46, 46), "#f4f0dc"); sk.flat(ellipse(mp[0] + 12, mp[1] - 8, 10, 8), "#d8d2bc", alpha=.6)
                sk.flat(ellipse(mp[0] - 14, mp[1] + 10, 7, 6), "#d8d2bc", alpha=.5)
            self.moon_xy = mp
        img = D.compose([(sk, {})], base=img)
        # ---- the ground plane (lawn / snow) with long shadows toward the lens
        gd = dirs[..., 1] < -1e-4
        tt = np.where(gd, -e[1] / np.where(gd, dirs[..., 1], -1), 1e9)
        Px = e[0] + dirs[..., 0] * tt; Pz = e[2] + dirs[..., 2] * tt
        dist = np.where(gd, tt, 1e9)
        n1 = _noise2(Px, Pz, 1, 1.3); n2 = _noise2(Px, Pz, 2, .35); n3 = _noise2(Px, Pz, 3, 4.0)
        lawn = np.array(D.C(S["lawn"]), np.float32); lawn_dk = np.array(D.C(S["lawn_dk"]), np.float32)
        gk = np.clip(.55 + .35 * n1 + .2 * n2 - .1 * n3, 0, 1)
        g = lawn_dk * (1 - gk[..., None]) + lawn * gk[..., None]
        if S["snow"] > 0 and season == "first_snow":
            sn = D.smoothstep(.55, .62, n1 * .6 + n2 * .25 + .25 * n3)
            g = g * (1 - sn[..., None]) + np.array(D.C(PAL["snow"]), np.float32) * sn[..., None]
        if S["snow"] >= 1:
            g = np.array(D.C(PAL["snow"]), np.float32) * (1 - (.18 * n1 + .1 * n3)[..., None]) + np.array(D.C(PAL["snow_shadow"]), np.float32) * (.18 * n1 + .1 * n3)[..., None]
            if season == "frozen_morning":   # frost glitter
                sp = (n2 > .93) & gd
                g = np.where(sp[..., None], np.array([1.0, 1.0, 1.0], np.float32), g)
        # mown stripes on grass
        if S["snow"] < 1:
            g = g * (1 + .035 * np.sin(Px * 1.6)[..., None])
        # the path (paving slabs) from the gate to the step
        onpath = (Px > .5) & (Px < 1.7) & (Pz > FENCE_Z) & (Pz < HOUSE_Z - .4)
        slab = (np.abs(((Pz - FENCE_Z) % .62) - .31) > .28) | (np.abs(Px - 1.1) < .01)
        pathc = np.array(D.C("#a8988a" if S["snow"] < 1 else "#d8dee4"), np.float32) * (.9 + .12 * n2[..., None])
        if S["snow"] >= 1: pathc = np.array(D.C(PAL["snow"]), np.float32) * (.92 + .06 * n2[..., None])
        g = np.where(onpath[..., None], np.where(slab[..., None], pathc * .72, pathc), g)
        # flower bed along the house base
        bed = (Pz > HOUSE_Z - 1.0) & (Pz < HOUSE_Z) & ~((Px > .3) & (Px < 1.9)) & (S["snow"] < 1)
        g = np.where(bed[..., None], np.array(D.C("#5a3e2a"), np.float32) * (.8 + .3 * n2[..., None]), g)
        # light: ambient + low sun from behind (the ground is lit at a grazing angle) + the house's long shadow band
        shade = np.array(S["amb"], np.float32) * .9 + np.array(S["sun"], np.float32) * (.28 * S["sun_k"])
        house_sh = D.smoothstep(HOUSE_Z - 7.0, HOUSE_Z - 1.0, Pz) * (Px > HOUSE_X[0]) * (Px < HOUSE_X[1])
        g = g * shade * (1 - .35 * house_sh[..., None])
        # distance haze toward the sky's low colour
        hz = np.clip(1 - np.exp(-np.maximum(dist - 6, 0) / 40), 0, .55)[..., None]
        g = g * (1 - hz) + low * hz
        img = np.where(gd[..., None], g, img)
        occl = np.maximum(occl, gd.astype(np.float32))
        self.ground = dict(Px=Px, Pz=Pz, gd=gd)
        # ---- long shadows of the fence posts toward the lens (sun behind): multiplied on the ground
        shp = Plane(); shp.rgb[:] = 0; shp.a[:] = 0
        sdir = -unit(np.array([SUN_W[0], 0, SUN_W[2]]))
        Lsh = 1.45 / math.tan(math.atan2(SUN_W[1], math.hypot(SUN_W[0], SUN_W[2])))
        # ---- back to front: the far scene, the house, the oak, the fence, the post
        far, house, mid, near = Plane(), Plane(), Plane(), Plane()
        far.ink_k = .5; house.ink_k = .7; mid.ink_k = .85; near.ink_k = 1.0
        self._far(far, cam, night)
        if "house" not in skip: self._house(house, cam, night, door, feeder, window_k, porch, curtain)
        if "oak" not in skip: self._oak(mid, cam, season)
        if "hedge" not in skip: self._hedges(mid, cam)
        if S["leaf_n"] > 0 and "leaves" not in skip: self._leaves(near, cam)
        if "fence" not in skip: self._fence(near, cam, skip)
        if "stone" not in skip and stone: self._stone(near, cam, stone)
        # fence shadows on the ground (posts + pickets as long soft bars)
        if S["snow"] >= 0 and not night:
            for x in self._fence_xs():
                a = np.array([x, 0, FENCE_Z]); b = a + sdir * Lsh * .9
                pa, pb = cam.pt(a), cam.pt(b)
                if cam.depth(a) > .2 and cam.depth(b) > .2:
                    shp.stroke([pa, pb], max(2, cam.rad(a, .12)), max(2, cam.rad(b, .2)), (0, 0, 0), alpha=.32 * S["sun_k"], blur=3, taper=(0, .4))
            img = img * (1 - shp.a[..., None] * np.where(gd, 1, 0)[..., None] * .9) + img * shp.a[..., None] * np.where(gd, 1, 0)[..., None] * .9 * np.array((.55, .52, .68), np.float32)
        hazec = tuple(np.clip(low * .9 + .1, 0, 1))
        planes = [(far, dict(blur=1.6, haze=.38, haze_col=hazec)), (house, dict(blur=.8, haze=.16, haze_col=hazec)),
                  (mid, dict(blur=.6, haze=.12, haze_col=hazec)), (near, {})]
        img = D.compose(planes, base=img)
        for pl_ in (far, house, mid, near): occl = np.maximum(occl, pl_.a)
        pts = dict(post_top=cam.pt(POST_TOP), stone=cam.pt(STONE), door=cam.pt(((DOOR[0] + DOOR[1]) / 2, (DOOR[2] + DOOR[3]) / 2, HOUSE_Z)),
                   window=cam.pt(((WINDOW[0] + WINDOW[1]) / 2, (WINDOW[2] + WINDOW[3]) / 2, HOUSE_Z)), feeder=cam.pt(FEEDER), nestbox=cam.pt(NESTBOX),
                   handle=cam.pt((DOOR[1] - .14, 1.05, HOUSE_Z - .05)), sun=sun_xy)
        return dict(img=np.clip(img, 0, 1.5), occl=occl, sun=sun_xy, pts=pts, Lw=SUN_W, night=night)

    def _fence_xs(self):
        xs = list(np.arange(-9.0, -.2, 1.8)) + [POST[0], POST2[0]] + list(np.arange(3.7, 11, 1.8))
        return xs

    def _far(self, pl, cam, night):
        """neighbours' roofs and trees beyond the house, low contrast"""
        r_ = np.random.default_rng(11)
        col = "#6a7a86" if not night else "#1a2238"
        tc = "#5a6a5a" if self.S["snow"] < 1 else "#8a9aaa"
        if night: tc = "#141c30"
        for x0, w, h in ((-22, 9, 6.5), (12, 10, 7.2), (-34, 8, 5.5), (24, 9, 6.0)):
            P = [(x0, 0, 26), (x0 + w, 0, 26), (x0 + w, h, 26), (x0 + w / 2, h + 2.4, 26), (x0, h, 26)]
            q = self._poly(cam, P)
            if q: pl.flat(poly(q), col)
        for k in range(14):
            x = r_.uniform(-40, 40); z = r_.uniform(28, 40); h = r_.uniform(5, 9)
            c = cam.pt((x, h * .6, z))
            if cam.depth((x, h * .6, z)) < 1: continue
            rr = cam.rad((x, h * .6, z), h * .45)
            pl.flat(ellipse(c[0], c[1], rr * 1.1, rr), tc, alpha=.9)

    def _house(self, pl, cam, night, door_open, feeder, window_k, porch, curtain):
        S = self.S
        x0, x1 = HOUSE_X; z = HOUSE_Z
        wall = PAL["house_wall"]
        # side wall going back (visible from the cameras east or west of the house)
        self._face(pl, cam, [(x1, 0, z), (x1, 0, z + 8), (x1, EAVES_Y, z + 8), (x1, EAVES_Y, z)], mix(wall, "#8a7a6a", .2), (1, 0, 0), ink=3)
        self._face(pl, cam, [(x0, 0, z + 8), (x0, 0, z), (x0, EAVES_Y, z), (x0, EAVES_Y, z + 8)], mix(wall, "#8a7a6a", .2), (-1, 0, 0), ink=3)
        # roof: the front slope (seen from low it is a thin band; from high a big plane), tile rows
        roof = S["roof"] if S["snow"] < .4 else "#e8eef4"
        rp = [(x0 - .3, EAVES_Y - .1, z - .4), (x1 + .3, EAVES_Y - .1, z - .4), (x1 + .3, RIDGE_Y, RIDGE_Z), (x0 - .3, RIDGE_Y, RIDGE_Z)]
        m = self._face(pl, cam, rp, roof, (0, .85, -.53), ink=4, lit_k=.4)
        if m is not None:
            mm = m.full()
            for k in range(1, 9):
                t = k / 9
                a = np.array(rp[0]) * (1 - t) + np.array(rp[3]) * t; b = np.array(rp[1]) * (1 - t) + np.array(rp[2]) * t
                qa, qb = cam.pt(a), cam.pt(b)
                pl.stroke([qa, qb], max(1, cam.rad(a, .03)), max(1, cam.rad(b, .03)), mix(roof, "#000000", .35), alpha=.6, clip=mm, taper=(0, 0))
            if S["snow"] >= .4:
                pl.stroke([cam.pt(rp[0]), cam.pt(rp[1])], 3, 3, "#b8c8d8", alpha=.8, clip=mm, taper=(0, 0))
        # chimney
        self._box(pl, cam, 5.6, 6.4, 6.4, 9.4, 16.2, 16.9, "#8a5a4a", ink=3, top="#4a3a36")
        # the front wall
        fw = [(x0, 0, z), (x1, 0, z), (x1, EAVES_Y, z), (x0, EAVES_Y, z)]
        m = self._face(pl, cam, fw, wall, (0, 0, -1), ink=4)
        if m is not None:
            mm = m.full()
            # render texture: soft mottle, a plinth band, quoins
            for k in range(14):
                r_ = np.random.default_rng(k)
                a = (r_.uniform(x0, x1), r_.uniform(.3, EAVES_Y - .3), z)
                c = cam.pt(a); rr = cam.rad(a, r_.uniform(.4, 1.0))
                pl.multiply(ellipse(c[0], c[1], rr * 1.6, rr), (.9, .87, .86), alpha=.5, blur=rr * .4, clip=mm)
            q = self._poly(cam, [(x0, 0, z - .01), (x1, 0, z - .01), (x1, .38, z - .01), (x0, .38, z - .01)])
            if q: pl.flat(poly(q), mix(wall, "#5a4a40", .45), clip=mm)
            for xq in (x0, x1 - .35):
                for k in range(8):
                    yq = .4 + k * .62
                    q = self._poly(cam, [(xq, yq, z - .01), (xq + .35, yq, z - .01), (xq + .35, yq + .5, z - .01), (xq, yq + .5, z - .01)])
                    if q: pl.flat(poly(q), mix(wall, "#ffffff", .25), clip=mm); pl.ink(poly(q), 1.5, mix(wall, "#3a2a20", .6), alpha=.5)
            # gutter
            self._box(pl, cam, x0 - .3, x1 + .3, EAVES_Y - .16, EAVES_Y, z - .45, z - .3, "#3a3436", ink=2)
            # downpipe
            self._box(pl, cam, x1 - .55, x1 - .45, 0, EAVES_Y - .1, z - .12, z - .02, "#3a3436", ink=2)
        # windows upstairs (dim) and the main window (warm, curtains)
        for (wx0, wx1, wy0, wy1) in UP_WINDOWS:
            self._window(pl, cam, wx0, wx1, wy0, wy1, lit=.25 if not night else .0, curtain=.5)
        self._window(pl, cam, *WINDOW, lit=(1.0 if night else .55) * window_k, curtain=curtain, main=True)
        # the door (green, four panels, brass knob and letterbox) on its stone step, in a cream frame
        dx0, dx1, dy0, dy1 = DOOR
        self._box(pl, cam, dx0 - .3, dx1 + .3, 0, dy0, z - .5, z, "#b8aa98" if S["snow"] < 1 else "#e8eef2", ink=3, top=("#c8baa8" if S["snow"] < 1 else "#f0f4f8"))
        q = self._poly(cam, [(dx0 - .12, dy0, z - .02), (dx1 + .12, dy0, z - .02), (dx1 + .12, dy1 + .12, z - .02), (dx0 - .12, dy1 + .12, z - .02)])
        if q: pl.flat(poly(q), "#e8e0d0"); pl.ink(poly(q), 3, "#3a2a20")
        if door_open > 0:
            # the dark warm hall behind
            q = self._poly(cam, [(dx0, dy0, z), (dx1, dy0, z), (dx1, dy1, z), (dx0, dy1, z)])
            if q: pl.flat(poly(q), "#e0a868"); pl.multiply(poly(q), (.7, .55, .45), alpha=.6)
            ang = math.radians(100 * door_open)
            hinge = dx0
            P = [(hinge, dy0, z), (hinge + (dx1 - dx0) * math.cos(ang), dy0, z - (dx1 - dx0) * math.sin(ang)),
                 (hinge + (dx1 - dx0) * math.cos(ang), dy1, z - (dx1 - dx0) * math.sin(ang)), (hinge, dy1, z)]
            self._face(pl, cam, P, PAL["door_green"], (math.sin(ang), 0, -math.cos(ang)) if True else (0, 0, -1), ink=3, lit_k=.6)
        else:
            P = [(dx0, dy0, z - .03), (dx1, dy0, z - .03), (dx1, dy1, z - .03), (dx0, dy1, z - .03)]
            m = self._face(pl, cam, P, PAL["door_green"], (0, 0, -1), ink=3)
            if m is not None:
                mm = m.full()
                for (u0, u1, v0, v1) in ((.12, .44, .55, .9), (.56, .88, .55, .9), (.12, .44, .1, .45), (.56, .88, .1, .45)):
                    pp = [(dx0 + (dx1 - dx0) * u, dy0 + (dy1 - dy0) * v, z - .04) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
                    qq = self._poly(cam, pp)
                    if qq:
                        pl.multiply(poly(qq), (.78, .82, .8), clip=mm)
                        pl.stroke([qq[3], qq[2], qq[1]], 2.5, 2.5, "#8ac0a0", alpha=.5, clip=mm, taper=(0, 0))
                        pl.ink(poly(qq), 1.8, "#10281c", alpha=.8)
                hx_, hy_ = cam.pt((dx1 - .14, 1.05, z - .08)); hr_ = max(2, cam.rad((dx1 - .14, 1.05, z), .055))
                form(pl, ellipse(hx_, hy_, hr_, hr_), PAL["brass"], light=(-.3, -.5, .8), shade="#6a4a1a", core=.1, spec=(.6, 12), ink=1.5, R=hr_)
                lb = self._poly(cam, [(dx0 + .32, 1.32, z - .05), (dx1 - .32, 1.32, z - .05), (dx1 - .32, 1.4, z - .05), (dx0 + .32, 1.4, z - .05)])
                if lb: pl.flat(poly(lb), PAL["brass"]); pl.ink(poly(lb), 1.5, "#4a3010")
        # porch lamp beside the door
        lp = cam.pt((dx1 + .45, 2.05, z - .1)); lr = max(2, cam.rad((dx1 + .45, 2.05, z), .1))
        pl.flat(ellipse(lp[0], lp[1], lr, lr * 1.3), "#ffd890" if (night or porch) else "#d8c8a0"); pl.ink(ellipse(lp[0], lp[1], lr, lr * 1.3), 2, "#2a2020")
        # plant pots by the door
        for px_ in (dx0 - .55, dx1 + .55):
            self._box(pl, cam, px_ - .18, px_ + .18, 0, .36, z - .5, z - .14, "#a8583a", ink=2)
            c = cam.pt((px_, .55, z - .32)); rr = cam.rad((px_, .55, z - .32), .26)
            pl.flat(ellipse(c[0], c[1], rr, rr * .8), "#3a5a2a" if self.S["snow"] < 1 else "#e8eef2")
            if self.S["snow"] < 1 and rr > 3:
                for k in range(5):
                    pl.flat(ellipse(c[0] + (k - 2) * rr * .35, c[1] - rr * .3 + (k % 2) * rr * .3, rr * .18, rr * .18), "#e8803a")
        # the nest box under the eaves
        nx, ny, nz = NESTBOX
        self._box(pl, cam, nx - .14, nx + .14, ny - .2, ny + .16, nz - .26, nz, "#7a5a3a", ink=2, top="#5a3a2a")
        c = cam.pt((nx, ny + .02, nz - .27)); rr = max(1.5, cam.rad((nx, ny, nz - .27), .04))
        pl.flat(ellipse(c[0], c[1], rr, rr), "#1a1210")
        if feeder:
            fx, fy, fz = FEEDER
            self._box(pl, cam, fx - .03, fx + .03, fy, fy + .55, fz + .35, fz + .42, "#3a3436", ink=1.5)
            a = cam.pt((fx, fy + .5, fz + .38)); b = cam.pt((fx, fy + .5, fz))
            pl.stroke([a, b], 3, 3, "#3a3436", taper=(0, 0))

    def _window(self, pl, cam, x0, x1, y0, y1, lit=.5, curtain=0.0, main=False):
        z = HOUSE_Z
        night = self.season == "winter_night"
        q = self._poly(cam, [(x0 - .1, y0 - .1, z - .02), (x1 + .1, y0 - .1, z - .02), (x1 + .1, y1 + .1, z - .02), (x0 - .1, y1 + .1, z - .02)])
        if q is None: return
        pl.flat(poly(q), "#ece4d4"); pl.ink(poly(q), 2.5, "#3a2a20")
        gq = self._poly(cam, [(x0, y0, z - .03), (x1, y0, z - .03), (x1, y1, z - .03), (x0, y1, z - .03)])
        if gq is None or len(gq) < 4 or cam.depth((x0, y0, z)) < .3 or cam.depth((x1, y1, z)) < .3: return
        warm = np.array(D.C(PAL["window_warm"]), np.float32); dark = np.array(D.C("#2a3444" if not night else "#141a2a"), np.float32)
        col = tuple(dark * (1 - lit) + warm * lit)
        gm = pl.grad(poly(gq), [(0, tuple(np.array(col) * .85)), (1, col)], gq[3], gq[0])
        gmm = gm.full()
        # curtains: cream drapes at both sides, (curtain = how far the right one is drawn across: 0 open .. 1 shut)
        cw = .28 + (.5 * curtain if main else 0)
        for side, w_ in ((0, .28), (1, cw)):
            if side == 0: P = [(x0, y0, z - .04), (x0 + (x1 - x0) * w_, y0, z - .04), (x0 + (x1 - x0) * w_ * .8, y1, z - .04), (x0, y1, z - .04)]
            else: P = [(x1 - (x1 - x0) * w_, y0, z - .04), (x1, y0, z - .04), (x1, y1, z - .04), (x1 - (x1 - x0) * w_ * .8, y1, z - .04)]
            cq = self._poly(cam, P)
            if cq:
                cc = mix("#e8dcc0", PAL["window_warm"], .35 * lit)
                pl.flat(poly(cq), cc, clip=gmm)
                for k in range(1, 4):
                    t = k / 4
                    a = (cq[0][0] * (1 - t) + cq[1][0] * t, cq[0][1] * (1 - t) + cq[1][1] * t); b = (cq[3][0] * (1 - t) + cq[2][0] * t, cq[3][1] * (1 - t) + cq[2][1] * t)
                    pl.stroke([a, b], 2.5, 1.5, mix(cc, "#6a4a30", .4), alpha=.6, clip=gmm, taper=(0, 0))
        # glazing bars and a sky reflection streak
        mx = (x0 + x1) / 2
        a, b = cam.pt((mx, y0, z - .05)), cam.pt((mx, y1, z - .05)); pl.stroke([a, b], max(2, cam.rad((mx, y0, z), .05)), max(2, cam.rad((mx, y1, z), .05)), "#ece4d4", taper=(0, 0))
        my = y0 + (y1 - y0) * .62
        a, b = cam.pt((x0, my, z - .05)), cam.pt((x1, my, z - .05)); pl.stroke([a, b], max(2, cam.rad((x0, my, z), .04)), max(2, cam.rad((x1, my, z), .04)), "#ece4d4", taper=(0, 0))
        if not night:
            a, b = cam.pt((x0 + .15, y1 - .1, z - .05)), cam.pt((x0 + .55, y0 + .2, z - .05))
            pl.stroke([a, b], max(2, cam.rad((x0, y1, z), .09)), max(2, cam.rad((x0, y0, z), .05)), "#ffffff", alpha=.25, clip=gmm, taper=(.2, .2))
        # sill
        self._box(pl, cam, x0 - .16, x1 + .16, y0 - .16, y0 - .06, z - .2, z, "#e8e0d0" if self.S["snow"] < 1 else "#f4f8fa", ink=2)
        if main: self.win_mask = gmm

    def _oak(self, pl, cam, season):
        S = self.S
        ox, oz = OAK
        base = (ox, 0, oz)
        if cam.depth(base) < .5: return
        # trunk and main limbs (tapered strokes in perspective)
        bark, bark_sh = "#5a4636", "#2a1e18"
        def br(a, b, w0, w1):
            pa, pb = cam.pt(a), cam.pt(b)
            if cam.depth(a) < .3 or cam.depth(b) < .3: return
            shp = D.taper_poly([pa, ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2), pb], cam.rad(a, w0) * 2, cam.rad(b, w1) * 2, taper=(0, .3))
            form(pl, shp, bark, light=(.3, -.4, .6), shade=bark_sh, core=.1, grad=.6, rim=RIM_GOLD if S["snow"] < 1 else "#e8f0f8", rim_dir=(.3, -1),
                 rim_px=3, ink=2.5, R=cam.rad(a, w0))
            if S["snow"] >= .4:
                pl.stroke([pa, pb], max(1, cam.rad(a, w0) * .5), max(1, cam.rad(b, w1) * .5), "#f0f4f8", alpha=.85, taper=(.1, .3))
        r_ = np.random.default_rng(7)
        br((ox, 0, oz), (ox + .2, 3.2, oz), .45, .32)
        limbs = []
        for k in range(7):
            a0 = r_.uniform(-1.3, 1.3); h0 = r_.uniform(2.4, 3.4)
            tip = (ox + .2 + math.sin(a0) * r_.uniform(2.2, 4.2), h0 + r_.uniform(2.0, 4.0), oz + math.cos(a0 * 2) * r_.uniform(-1.5, 1.5))
            br((ox + .2, h0, oz), tip, .22, .08); limbs.append(tip)
            for j in range(3):
                t2 = (tip[0] + r_.uniform(-1.4, 1.4), tip[1] + r_.uniform(.2, 1.4), tip[2] + r_.uniform(-.8, .8))
                br(tip, t2, .08, .025); limbs.append(t2)
        if S["leaves"] is not None and S["leaf_n"] > 0:
            main, lit, sh = S["leaves"]
            n = int(14 * S["leaf_n"]) + 3
            for k in range(n):
                c3 = limbs[k % len(limbs)]
                c3 = (c3[0] + r_.uniform(-.8, .8), c3[1] + r_.uniform(-.4, .6), c3[2] + r_.uniform(-.6, .6))
                if cam.depth(c3) < .5: continue
                cp = cam.pt(c3); rr = cam.rad(c3, r_.uniform(1.0, 1.8) * (.6 + .4 * S["leaf_n"]))
                cloud2(pl, cp[0], cp[1] + rr * .3, rr * 2.2, rr, self.sun_xy, base=main, lit=lit, shade=sh, rim="#ffe0a0", seed=k + 30, n=10, soft=2.0)

    def _hedges(self, pl, cam):
        """beech/privet hedges down both sides of the yard (they close the yard so no empty plain shows)"""
        S = self.S
        if S["snow"] >= 1: base, lit, sh = "#c8d4de", "#f4f8fa", "#8a9aaa"
        elif S["leaf_n"] >= .9: base, lit, sh = "#6a6a32", "#c8a050", "#2e3418"
        else: base, lit, sh = "#6a5232", "#b0884a", "#33261a"
        if self.season == "winter_night": base, lit, sh = "#5a6a8a", "#9aaad0", "#2a3450"
        for x in (-9.2, 10.2):
            for z in np.arange(16.5, 1.4, -1.3):
                P = (x, 1.0, z)
                if cam.depth(P) < .6: continue
                c = cam.pt(P); rr = cam.rad(P, 1.0)
                if c[0] < -rr * 3 or c[0] > W + rr * 3: continue
                cloud2(pl, c[0], c[1] + rr * .5, rr * 2.4, rr * 1.15, self.sun_xy, base=base, lit=lit, shade=sh, rim="#ffe8b0", seed=int(z * 10 + x), n=9, soft=1.5, flat_base=True)

    def _leaves(self, pl, cam):
        """fallen leaves on the lawn and path (autumn): small curled ovals in world space, sized by distance"""
        r_ = np.random.default_rng(21)
        cols = ["#c8602a", "#e09040", "#a8401e", "#d8a040", "#8a4a20"]
        n = int(420 * self.S["leaf_n"])
        for k in range(n):
            x, z = r_.uniform(-8.5, 9.5), r_.uniform(1.3, 13.5)
            if k % 3 == 0: x, z = 7.6 + r_.normal(0, 2.0), 9.0 + r_.normal(0, 2.0)     # heaped under the oak
            P = (x, .01, z)
            d = cam.depth(P)
            if d < .4: continue
            c = cam.pt(P); rr = cam.rad(P, .06)
            if rr < .8 or not (-20 < c[0] < W + 20 and -20 < c[1] < H + 20): continue
            ry = rr * max(.25, abs(cam.u @ np.array([0, 1.0, 0])) * .0 + abs((cam.e[1]) / max(d, .1)) * 1.2)
            ang = r_.uniform(0, 180)
            col = cols[k % len(cols)]
            pl.flat(ellipse(c[0], c[1], rr * 1.3, min(rr, ry + rr * .2), rot=ang), col, alpha=.95)
            if rr > 4:
                pl.stroke([(c[0] - rr * math.cos(math.radians(ang)), c[1] - rr * math.sin(math.radians(ang))), (c[0] + rr * math.cos(math.radians(ang)), c[1] + rr * math.sin(math.radians(ang)))],
                          max(1, rr * .12), 1, mix(col, "#2a1408", .6), alpha=.7, taper=(.1, .4))

    def _fence(self, pl, cam, skip):
        S = self.S
        wood = PAL["fence_wood"]
        snow = S["snow"]
        items = []
        def picket(x, z, h=1.05, w=.09):
            return ("picket", x, z, h, w)
        for x in np.arange(-9.0, -.2, 1.8):
            items.append(("post", x, FENCE_Z, 1.25, .12))
        for x in np.arange(3.7, 11, 1.8):
            items.append(("post", x, FENCE_Z, 1.25, .12))
        if "post" not in skip: items.append(("crowpost", POST[0], FENCE_Z, POST_H, POST_W))
        items.append(("crowpost", POST2[0], FENCE_Z, POST_H, POST_W))
        for x0, x1 in ((-9.0, POST[0] - .1), (POST2[0] + .1, 11.0)):
            for x in np.arange(x0 + .1, x1 - .05, .16):
                items.append(picket(x, FENCE_Z + .07))
            items.append(("rail", x0, x1, .35)); items.append(("rail", x0, x1, .85))
        def dep(it):
            if it[0] == "rail": return cam.depth(((it[1] + it[2]) / 2, it[3], FENCE_Z + .1)) + 2.0
            return cam.depth((it[1], .6, it[2]))
        items.sort(key=lambda it: -dep(it))
        for it in items:
            if it[0] == "rail":
                _, x0, x1, y = it
                self._box(pl, cam, x0, x1, y, y + .09, FENCE_Z + .1, FENCE_Z + .15, wood, ink=2, top=(PAL["snow"] if snow >= .4 else None), lit_k=.7)
            elif it[0] == "picket":
                _, x, z, h, w = it
                P = [(x - w / 2, .05, z), (x + w / 2, .05, z), (x + w / 2, h, z), (x, h + .08, z), (x - w / 2, h, z)]
                nz = -1 if cam.e[2] < z else 1
                if nz == 1: P = P[::-1]
                m = self._face(pl, cam, P, mix(wood, "#c8b090", .25), (0, 0, nz), ink=1.8)
                if m is not None and snow >= .4:
                    tp = cam.pt((x, h + .1, z)); tr = cam.rad((x, h, z), .06)
                    pl.flat(ellipse(tp[0], tp[1], tr * 1.2, tr * .7), PAL["snow"])
            else:
                kind, x, z, h, w = it
                self._box(pl, cam, x - w / 2, x + w / 2, 0, h, z - w / 2, z + w / 2, wood, ink=2.5, lit_k=.7)
                cw = w * 1.45
                self._box(pl, cam, x - cw / 2, x + cw / 2, h, h + .05, z - cw / 2, z + cw / 2, mix(wood, "#2a1a10", .2), ink=2.5,
                          top=(PAL["snow"] if snow >= .4 else mix(wood, "#e0c8a0", .2)), lit_k=.7)
                # gold rim on the post's top edge (the sun behind)
                if snow < 1:
                    a, b = cam.pt((x - cw / 2, h + .05, z - cw / 2)), cam.pt((x + cw / 2, h + .05, z - cw / 2))
                    pl.stroke([a, b], 2.5, 2.5, RIM_GOLD, alpha=.7, taper=(.1, .1))

    def _stone(self, pl, cam, state):
        sx, sy, sz = STONE
        if cam.depth(STONE) < .2: return
        c = cam.pt((sx, .025, sz)); rx = cam.rad(STONE, .05)
        if state == "under_snow":
            pl.flat(ellipse(c[0], c[1] - rx * .2, rx * 1.4, rx * .6), PAL["snow"]); pl.multiply(ellipse(c[0], c[1] + rx * .1, rx * 1.2, rx * .3), (.85, .9, .96), blur=2)
            return
        pl.multiply(ellipse(c[0], c[1] + rx * .25, rx * 1.2, rx * .35), (.6, .55, .6), blur=max(1, rx * .2))
        stone(pl, c[0], c[1], rx, (-.2, -.6, .7), rd=(0, -1), ink=max(1, rx * .08), rot=-8, view="side")


# ====================================================================== SMALL ANIMALS (worm, snail) and the other birds
WORM = "#d98c86"; WORM_SH = "#7a3a3e"

def worm(p, pts, w, L, rd=None, ink=6, rim=RIM_GOLD, lift=0.0, phase=0.0):
    """an earthworm along the 2D spine pts (head end first, no eyes): a segmented pink tube, the saddle band, lifted head end
    (lift 0..1 raises the front third and points it up), phase 0..1 = the crawl wave (squeeze travelling down the body)."""
    sp = D.sample_spline([tuple(q) for q in pts], 40)
    cp = []
    n = len(sp)
    for i, (x, y, tx, ty) in enumerate(sp):
        u = i / (n - 1)
        if lift > 0 and u < .3:
            k = (1 - u / .3) ** 2 * lift
            y -= k * w * 3.2
        cp.append((x, y))
    # width wave
    def wid(u): return w * (.72 + .28 * math.sin(math.pi * min(1, u * 1.1))) * (1 + .12 * math.sin((u * 5 - phase) * 2 * math.pi))
    left, right = [], []
    for i in range(n):
        u = i / (n - 1)
        a = np.array(cp[max(0, i - 1)]); b = np.array(cp[min(n - 1, i + 1)]); d = b - a; d /= (np.linalg.norm(d) + 1e-9)
        nn = np.array([-d[1], d[0]]); ww = wid(u) * .5
        left.append(tuple(np.array(cp[i]) + nn * ww)); right.append(tuple(np.array(cp[i]) - nn * ww))
    shp = spline(left + right[::-1], t=.6)
    m = form(p, shp, WORM, light=L, shade=WORM_SH, core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=max(2, w * .25), spec=(.35, 10), ink=ink, R=w * .5)
    mm = m.full()
    for i in range(2, n - 1, 2):     # segment rings
        p.stroke([left[i], cp[i], right[i]], max(1, w * .07), max(1, w * .07), WORM_SH, alpha=.45, clip=mm, taper=(0, 0))
    i0, i1 = int(n * .28), int(n * .38)
    p.stroke(cp[i0:i1], w * 1.05, w * 1.05, "#e8a49a", alpha=.75, clip=mm, taper=(.1, .1))
    p.stroke(cp[:int(n * .9)], max(1, w * .12), max(1, w * .08), "#fff0ea", alpha=.45, clip=mm, taper=(.2, .3),
             blur=w * .1)
    return m

SNAIL_SHELL = "#c8862e"; SNAIL_BODY = "#a49a8a"

def snail(p, x, y, s, L, rd=None, ink=5, rim=RIM_GOLD, facing=1, stretch=0.0, eyes=1.0):
    """a small garden snail in side view, foot on the line y, front toward facing (+1 right / -1 left), shell height ~2 s.
    stretch 0..1 lengthens the foot (crawl), eyes 0..1 the stalks out."""
    f = facing
    L0 = s * (2.6 + .6 * stretch)
    foot = spline([(x - f * L0 * .55, y), (x - f * L0 * .2, y - s * .35), (x + f * L0 * .35, y - s * .5), (x + f * L0 * .55, y - s * .9),
                   (x + f * L0 * .6, y - s * .45), (x + f * L0 * .5, y)], t=.5)
    mb = form(p, foot, SNAIL_BODY, light=L, shade="#4a4038", core=.1, spec=(.35, 10), rim=rim, rim_dir=rd, rim_px=2, ink=ink * .8, R=s * .4)
    hx, hy = x + f * L0 * .5, y - s * .8
    for k, (dx, ln) in enumerate(((.05, 1.0), (-.15, .8))):
        tip = (hx + f * s * (.3 + dx) * eyes + f * s * .2, hy - s * 1.1 * ln * eyes)
        p.stroke([(hx, hy), tip], s * .14, s * .09, mix(SNAIL_BODY, "#000000", .15 * k), taper=(0, 0))
        p.flat(ellipse(tip[0], tip[1], s * .12, s * .12), "#2a2420")
    cx, cy = x - f * s * .15, y - s * 1.05
    shell = ellipse(cx, cy, s * 1.05, s * 1.0)
    ms = form(p, shell, SNAIL_SHELL, light=L, shade="#5a2e0e", core=.12, grad=.7, spec=(.5, 14), rim=rim, rim_dir=rd, rim_px=max(2, s * .12), ink=ink, R=s)
    sp = [(cx + f * math.cos(t) * s * (1 - t / 14) * .95, cy + math.sin(t) * s * (1 - t / 14) * .9) for t in np.linspace(0, 12, 40)]
    p.stroke(sp, s * .1, s * .05, "#4a240a", alpha=.85, clip=ms.full(), taper=(0, .4))
    p.stroke(sp[2:30], s * .07, s * .04, "#f0c070", alpha=.5, clip=ms.full(), taper=(.2, .4))
    return ms

def jay(**kw):
    """a Eurasian jay: Crow(species='jay', ...) (pinkish-brown, blue wing patch, black moustache, pale eye). paint with M scale ~.85 of a crow"""
    kw.setdefault("crest", .3)
    return Crow(species="jay", **kw)

def sparrow(**kw):
    """a house sparrow: Crow(species='sparrow', ...) (grey crown, chestnut nape, black bib). paint with M scale ~.45 of a crow"""
    return Crow(species="sparrow", **kw)

def roost_crow(**kw):
    """a crow of the roost (shot 20 flock, C's friends): an ordinary Crow, calm"""
    kw.setdefault("pose", "fly")
    return Crow(**kw)
