"""friends_cast.py - THE SHARED CAST FILE of friends (UNLEARN, 'Only One Didn't Let Go', a modern parable). OWNER: Artist A.
B and C import it READ-ONLY (import friends_cast as FC) and ask A for changes in build/requests_to_A.md. Built on
agents/artist/kit/depthlight.py. The helpers in the first part are COPIED from video/old_mountain/build/mountain_cast.py by the Director
on 2026-12-11 (unchanged; they came from dog_farmer's dog_cast.py): Cam, form_m, the ball head and face (draw_face, incl. the 'hum' mouth),
hair on the ball, beanie, short beard, flat cap, bean, arms, folds, mottle, knit, fonts (doodle.face, no Windows paths), clouds, Keeper
(kept-picture cache keyed on THIS file's hash + depthlight.py + the caller's own files = THE CAST-HASH BAKE KEY), sprite_of, put,
grade_params / grade_fixed / finish / light_pass (one fixed grade per shot), the source-tag plate, restore(), grade_clamp() (black point
<= .05, gamma .45-2.6), keep_mix() (mix painted colours back inside a mask after the warm grade), HSPEC and ball().

STATUS: DELIVERED by A 2026-12-11. CAST_READY = ROPE_READY = SETS_READY = True. The API is now FROZEN (dog_farmer lesson): additions
only, every change logged below, because each edit changes this file's hash and re-bakes B's and C's kept pictures. Ask A in
build/requests_to_A.md for anything missing. Quick start (B, C):
    import friends_cast as FC
    p = FC.Plane(); a = FC.max_hero(p, 540, 700, 150, L=cam.light(sun), rd=(1, -.3), **FC.drawing("max", "orange_hold"))
    R = FC.NewFlat().render(FC.NewFlat().cam("KITCHEN_WIDE"), "summer_gold")   # -> img, occl, depth, pts, L, cam, ids, window_mask
    img = FC.D.compose([(p, {})], base=R["img"]); out = FC.finish(img, R["L"], prm, R["occl"])
Layout cameras take zoom= and cx/cy; every layout also has cam_at(eye, target, f) for a lens of your own; render(cam, tod, **opts) opts:
  Bistro: candles (cake_dim), candle;  Car: clock (club_night interior), exterior (CURB_LOW);  MaxFlat: phase 0..1 (winter_day_to_night),
  door 0..1 (STEPS_OUT); TheoFlat: lamp 0..1 (lamp_night), phase 0..3 (cycle3), draw_lamp; NewFlat: draw_bowl; RopeWorld: see its doc.
The world points of each layout are in R['pts'] (screen) and in spec()['pts'] (world metres, y up, Cam: +x is screen LEFT looking +z).

CHANGES (newest last):
  Director 2026-12-11  stub: helpers (from mountain_cast.py), PAL, SECTION_BG, switches (MAX_LOOK, SEASONS, KEY_STATES, FRIENDS,
                       FRIEND_MARKS), the rope (FRAYS_MAX, rope_state(), ROPE_MIN_PX, GREEN_STRAND_MIN_PX), the layouts' camera and
                       light-state names (ROPE_CAMS / ROPE_TOD, BISTRO_CAMS, CAR_CAMS, MAXFLAT_CAMS, THEOFLAT_CAMS, NEWFLAT_CAMS).
  A 2026-12-11         THE CAST: torso/sleeve/legs/shoe/person, POSES + pose_arms (23 presets), hair and hats, max_head/max_hero (4 looks),
                       theo_head/theo + carabiner, SIX + six_head/friend, party_hat; THE ROPE: rope, fray_tuft, rope_end, web, knot,
                       key_loop, rope_state(cobwebs 0..3 stages; True = 3), ROPE_DRAWINGS (taut_f0, frays1-6, cobweb1, cobweb2, cobwebs);
                       phone, bubble, smartwatch, duck, duckling; PROPS + prop() + prop_hold (incl. orange, fruit_bowl, dash_clock);
                       key_hold('in_palm'|'closed'|'turned'); DRAWINGS + drawing(actor, name) for every named drawing in beats_full.json
                       that B and C need; THE LAYOUTS: RopeWorld (one 3D pond/bank/willow, 10 cameras, golden | golden_snow | timelapse)
                       and the _Box engine with Bistro, Car (interior + CURB_LOW exterior), MaxFlat (+ STEPS_OUT), TheoFlat, NewFlat
                       (+ STEPS_LOW / DOOR_KEY). draw_face: spec eye_k scales the eyes. PAL beats_sequin #c8ccd4 -> #9ea4b4 (never
                       near-white cloth under a white caption). CAST_READY / ROPE_READY / SETS_READY = True. FROZEN from here.
  A 2026-12-11 (after) RopeWorld only (A's own set): the willow redrawn (crown higher, frond curtain), bank face strata/roots/stones and
                       the grass overhang along the lip, calmer grass noise, THEO_LOW / KNOT_CLOSE / ROPE_HIGH lenses moved, WILLOW moved
                       back. No change to any people, prop, rope or box-room output.

API TO BUILD (A; names fixed by the shot list, ../shotlist_full.json + ../artist_requests.md):
  max_hero(p, hx, hy, r, yaw, pitch, spec, L, rd, look='warm', pose=..., arms=[...], hood=False, holds=None, keyring=None, **hooks)
       -> anchors (head (hx, hy, r), eyes, chest, hands [(x, y, hr)], mask)
       MAX, about 30, tall, a little broad, open posture; white ball head, flat face, big open smile, round eyes with catchlights, brows
       that lift easily; TWO FIXED WARM PINK CHEEK MARKS (design marks, never a reaction tint); CURLY BROWN HAIR, a soft mop. His colour is
       CORAL RED (the quilted coral jacket): nobody else wears coral or red.
       look in MAX_LOOK = warm (coral quilted jacket open over a CHARCOAL hoodie, dark jeans, white trainers) | pyjamas (pale blue cloud
       pyjamas, sleep mask pushed up on the forehead, bedhead curls, the coral jacket thrown over: shots 7-8 only) | worn (the same coral
       jacket scuffed and zipped to the chin, hood up in the snow, a duffel strap across the chest, stubble dots, small under-eye curves,
       heavier lids, shoulders dropped; cheek marks a little smaller) | feet (back on his feet: the coral jacket clean over a DARK NAVY
       shirt, a plain lanyard with a BLANK card, upright, sleeves pushed up; his key ring carries THEO'S ROPE-LOOP KEY).
       The under-layer is dark on purpose (charcoal, navy): white captions never sit on white cloth (old_mountain lesson).
  theo(p, hx, hy, r, yaw, pitch, spec, L, rd, pose=..., arms=[...], winter=False, snow=0.0, knot=False, **hooks) -> anchors
       THEO, about 30, medium height, STURDY and SQUARE, always planted (feet apart, weight low); small calm eyes, STRAIGHT LEVEL BROWS,
       a small closed smile at most; short dark hair under a DARK FOREST-GREEN KNIT BEANIE (his hat, always on); a plain FOREST-GREEN
       crewneck sweater (his colour), dark jeans, worn brown work boots; winter=True adds a plain grey canvas jacket; a STEEL CARABINER
       on his belt loop holding his own keys (his own key is on the same tan-and-green rope-cord loop as the spare he gives Max).
       knot=True: the rope's end tied round his waist in a big knot (only from the payoff, shot 51; hidden before it).
  friend(kind, p, hx, hy, r, yaw, pitch, spec, L, rd, pose=..., arms=[...], hat=False, prop=True, **hooks) -> anchors
       kind in FRIENDS; each has ONE colour mark + ONE excuse prop, the same in every shot (FRIEND_MARKS). Selfish, never cruel.
       hat=True: the party hat in its party colour (G5, shots 39-41).
  rope(p, path_pts, w, L, rd, state=rope_state(...), held=[(x, y)], **hooks) -> anchors (points along the rope, tuft centres)
       THE ROPE (running device): a thick three-strand hemp rope in NATURAL TAN with ONE FOREST-GREEN TRACER STRAND; a thick warm-ink
       outline; at least ROPE_MIN_PX thick where it passes Max and the green strand at least GREEN_STRAND_MIN_PX at 1080. frays 0..6 =
       FAT FRAY TUFTS (bursts of loose tan fibres, 40 px+, a short ink tick each) where each friend let go; cobwebs=True strings cobwebs
       between the tufts (one small spider on GYM's tuft); slack=True lays it in loose S-curves on the grass; snow 0..1. TEST AT 270x480
       BEFORE ANY RENDER (old_mountain lesson): the exit frame (4), the cobweb frame (24), the knot frame (51).
  knot(p, x, y, w, L, rd, **hooks)   the big knot round Theo's waist (60 %+ of the frame width in its close-up, 51).
  key_loop(p, x, y, w, ang, L, rd, **hooks)   the spare key on a short loop of the SAME tan-and-green rope cord, tied in a small knot;
       a plain key, no tag, no letters (29, 36, 51).
  phone(p, x, y, w, ang, L, rd, face='down'|'up', glow=0..1, cobweb=False, dust=0..1, **hooks)   a generic phone, no logo, the screen a
       BLANK GLOW (no app, no bubbles, no names); the screen light on the face is part of the light state.
  bubble(p, x, y, w, L, rd, text=None, kind='plain'|'blank'|'heart'|'seen')   'plain' = THE ONE message bubble with the text "I'm not okay"
       exactly as spoken (shot 18 only, the only readable story text); 'blank' = a small grey reply bubble with no words (the three identical
       replies, 23); 'heart' = a small heart icon (21); 'seen' = a small blank glance icon on SUIT's watch (19). Plain cartoon shapes, no app look.
  duck(p, x, y, s, L, rd, look='down'|'up', **hooks), duckling(...)   a mallard drawn as an animal, standing ANKLE-DEEP; three ducklings (24).
  props: shaker, ring-light phone, smartwatch, bubble tea, console, headphones (the six's), bill folder, Max's blank card, travel mug,
       grocery bags (bread, oranges, milk), duffel, office box (mug, small plant, no logos), wallet, coffee cup, party hats x6,
       party blowers x6, confetti popper, birthday cake with candles, tissue box, ice cream tub + two spoons, sofa end, pot plant,
       wall calendar (pages only, NO numerals), job printouts, blanket, lamp, borrowed tie, folder.
  RopeWorld()  ONE 3D layout: a park duck pond at golden hour; a LOW grassy bank (about 1 m) with a willow at the back, reeds, lily pads,
       knee-deep water with ONE mallard standing ANKLE-DEEP; the rope runs from the bank edge along the bank in a diagonal through the
       seven. NEVER height, drops, clouds below, bridges, rooftops, windows, tracks or deep water. The water under the bank is always in
       the bank's COOL SHADOW (the caption field under LET GO, SOON, WON'T). cam(name) for ROPE_CAMS; render(cam, tod) for ROPE_TOD.
  Bistro(), Car(), MaxFlat(), TheoFlat(), NewFlat()   the other shared sets, one 3D layout each with named cameras and light states
       (see the *_CAMS / *_TOD tuples); every artist renders them read-only.
No grain anywhere. Readable text in pictures: only the bubble "I'm not okay" (18), the in-world dashboard clock "4:00" (8), the two
source tags; no logos, brands, app screens, names or numerals anywhere else."""
CAST_READY = True
ROPE_READY = True
SETS_READY = True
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
        if z < .12 or mood in ("none", "swirl"): continue
        sq = max(.25, z)
        ek = spec.get("eye_k", 1.0)
        rx, ry = r * .115 * sq ** .8 * ek, r * .16 * ek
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
    for sg in ((-1, 1) if bmood != "none" else ()):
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
        bw = spec.get("brow_w", 1.0)
        pl.stroke(pts, max(3, r * .05) * bw, max(2.5, r * .035) * bw, spec.get("brow_col", INK), clip=hm, taper=(.3, .25))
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
        elif mt == "purse":   # pursed to blow: a small tight round o with pucker ticks
            pe = ellipse(mx, my, w * .28, r * .05)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .9, INK)
            for sg2 in (-1, 1):
                pl.stroke([(mx + sg2 * w * .42, my - r * .02), (mx + sg2 * w * .58, my)], lw * .6, lw * .3, INK, alpha=.8, clip=hm, taper=(.1, .5))
        elif mt == "hum":   # a small content hum: a little round o
            pe = ellipse(mx, my, w * .22, r * .045)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .8, INK)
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
        x0, y0 = max(0, xs.min() - 4), max(0, ys.min() - 4)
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
    tip = [on_ball(hx, hy, r * 1.36, l * .82, 19, yaw, pitch) for l in range(55, -56, -10)]
    if np.mean([p[2] for p in pts]) > -.2:
        shp = poly([p[:2] for p in pts] + [p[:2] for p in tip])
        form(pl, shp, mix(col, "#000000", .08), light=light, shade=mix(col, "#0a0610", .45), core=.2, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .6, R=r * .08)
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
    friends_cast.py, depthlight.py, any `files` and `extra`. Returns (image, (x0, y0)).
    THE CAST-HASH BAKE KEY (fish lesson): the key holds the hash of THIS shared cast file (and depthlight.py), so every edit A makes to
    friends_cast.py re-bakes every kept picture of every artist. B and C pass files=[their own cast/helper files] so their own edits re-bake
    too. Never key on modification times (a copy keeps stale bakes)."""
    def __init__(self, folder, version="1", files=()):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__, *files) + version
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


# ====================================================================== Director additions (crow_resentment lessons)
def grade_clamp(prm):
    """one fixed grade per shot, clamped (crow lesson): black point <= .05, gamma .45-2.6. Use on grade_params() before grade_fixed()."""
    b, g = prm[0], prm[1]
    return [min(float(b), .05), float(min(max(g, .45), 2.6))]

def keep_mix(img, painted, mask, keep=.8, blur=1.5, prm=None):
    """after the warm light pass and grade: mix the character's PAINTED colours (the raw composed layers, under the same fixed grade prm,
    WITHOUT the warm light pass / warm darks) back in inside its mask, so dark or warm objects (the assistants' black uniforms, the dog,
    the mustard hoodie, the kraft notebook, the black elastic) never go brown. keep .7-.85; only where nothing covers the character."""
    true = painted if prm is None else D.soften(grade_fixed(np.clip(painted, 0, 1), prm), .3, 1.0)
    am = cv2.GaussianBlur(np.clip(mask, 0, 1).astype(np.float32), (0, 0), blur)[..., None] * keep
    return np.clip(img * (1 - am) + true * am, 0, 1)


# ====================================================================== the shared palette (Director; A refines the values once, then frozen)
# ONE palette per shared place across all artists. Everyone imports PAL; nobody picks these colours by eye.
PAL = dict(
    # Max (coral is his alone)
    max_coral="#e0614f", max_coral_sh="#93362f", max_hoodie="#3b3d44", max_jeans="#2f3b55", trainer_white="#eeeae4", max_hair="#6b4329",
    cheek_pink="#f2a6a6", pyjama_blue="#a9c3e0", pyjama_cloud="#f3f6fa", sleep_mask="#5a6b8c", navy_shirt="#26304a", lanyard="#3a4a6a",
    card_blank="#d9dde2", duffel="#4e5a4a",
    # Theo (forest green is his alone)
    theo_green="#2f5d3a", theo_green_sh="#183322", beanie="#24482d", theo_jeans="#2c3446", boots="#6a4a2e", canvas_grey="#8a8c86",
    carabiner="#b8bcc0", theo_hair="#2a211d",
    # the six: one mark each (constant), party hat colour (G5)
    gym_hoodie="#9a9ca0", gym_band="#28b8c8", hat_gym="#28b8c8", shaker="#e8e8ea",
    selfie_hat="#b8d84a", selfie_puffer="#c4b0de", ringlight="#f6f4ff", hat_selfie="#f2d04a",
    suit_navy="#26324e", earbud="#f4f4f6", watch_glow="#8fd8ff", hat_suit="#3c6ee0",
    boba_cardigan="#d8c8a8", boba_glasses="#7a5a3a", boba_tea="#c8a078", hat_boba="#f0a0c0",
    gamer_purple="#6a4aa0", gamer_headset="#2a2a30", console="#3a3a44", hat_gamer="#9a6ad8",
    beats_sequin="#9ea4b4", beats_phones="#f2f2f4", hat_beats="#f09a3a",
    # the rope (running device)
    rope_tan="#c9a66b", rope_tan_sh="#8a6a3e", rope_green="#2f6a3e", fray="#e0c890", cobweb="#e8ecf0", knot_tan="#c09a60",
    # the rope world (golden hour; the water under the bank always in cool shade)
    sky_gold="#f2c27a", sky_low="#f6dca8", willow="#6f8a3e", willow_sh="#3e5430", grass_gold="#a8b850", grass_sh="#56703a",
    bank_mud="#6a5236", water_shade="#2c4a54", water_lit="#7ea8a8", reeds="#7a8a40", lily="#5a8a4a", duck_green="#2e6a4a",
    duck_brown="#8a6a4a", duck_bill="#e0b030",
    # good days (warm)
    bistro_wall="#8a4a32", bistro_wood="#6a3e24", candle="#ffc870", plate="#f2ece2", club_pink="#d04aa0", club_purple="#5a3a8a",
    car_body="#5a7a8a", car_dash="#22262c", dash_clock="#8fe0ff", stair_wall="#c8a880", kitchen_1am="#3a3a4a", fridge_light="#f2e6c8",
    # winter (cold blue-grey)
    snow="#e6ecf2", night_blue="#1e2a3c", street_grey="#5a6470", shelter_glass="#4a5a68", shelter_lamp="#c8d8f0", office_cool="#8a96a6",
    apt_grey="#7c8494", phone_glow="#a8c8ff",
    # the friends' own places (each a little cosy: the light irony)
    gym_blue="#4a6a8a", dance_magenta="#a03a8a", cafe_amber="#c88a4a", mirror_white="#e8e4f0", gamer_rgb="#4a3a8a", suit_office="#56606e",
    # Theo (the first warm light: the lamp)
    lamp_warm="#ffb860", couch_green="#4a6a4a", theo_wall="#b8a070", printout="#f0ece4", calendar_paper="#efe8da",
    # summer gold (back on his feet)
    summer_sky="#f6d890", summer_wall="#f0dcb0", kitchen_tile="#e8d8b8", window_frame="#f4f0e6", fruit_bowl="#c8803a",
)
# section backdrops for the Director's placeholder cards only (placeholder.py)
SECTION_BG = {
    "Hook": ("sky_gold", "water_shade"), "Good days": ("candle", "bistro_wall"), "Winter": ("office_cool", "night_blue"),
    "The silence": ("night_blue", "gamer_rgb"), "Theo": ("lamp_warm", "night_blue"), "Back on his feet": ("summer_sky", "kitchen_tile"),
    "The lesson": ("sky_gold", "water_shade"),
}

# ====================================================================== continuity switches (only through these arguments; never improvised)
MAX_LOOK = ("warm", "pyjamas", "worn", "feet")          # story order: warm (1-11, rope world always), pyjamas (7-8), worn (12-34), feet (35-41)
SEASONS = ("good", "winter", "summer")                  # real-world story time; the rope world is outside it (always golden hour)
KEY_STATES = ("theo_only", "given")                     # the spare key on its rope-cord loop: Theo's alone until 'key' (29), then Max has it too
FRIENDS = ("gym", "selfie", "suit", "boba", "gamer", "beats")    # also the order on the rope, edge to back, and the release order
FRIEND_MARKS = dict(
    gym=dict(mark="CYAN SWEATBAND (grey sleeveless hoodie, big arms)", prop="huge shaker bottle on a shoulder strap", hat="hat_gym"),
    selfie=dict(mark="LIME BUCKET HAT (lilac cropped puffer)", prop="phone in a sparkly case with a clip-on ring light", hat="hat_selfie"),
    suit=dict(mark="WHITE EARBUD (navy suit)", prop="glowing smartwatch", hat="hat_suit"),
    boba=dict(mark="ROUND TINTED GLASSES (oversized oatmeal cardigan)", prop="bubble tea with a fat straw", hat="hat_boba"),
    gamer=dict(mark="HEADSET WITH A MIC ARM (purple hoodie)", prop="handheld console on a lanyard", hat="hat_gamer"),
    beats=dict(mark="BIG WHITE OVER-EAR HEADPHONES round the neck (silver sequin bomber)", prop="the headphones", hat="hat_beats"),
)

# ====================================================================== the rope (running device): states set by the shot list
FRAYS_MAX = 6
ROPE_MIN_PX = 27              # 2.5 % of 1080 where it passes Max (meme plan)
GREEN_STRAND_MIN_PX = 6       # the green tracer strand at 1080 (lead decision 8)
def rope_state(frays=0, cobwebs=False, slack=False, snow=0.0, knot=False):
    """frays 0..6 (one fat tuft per friend who let go, in FRIENDS order), cobwebs between the tufts, slack on the grass, snow 0..1,
    knot = the end tied round Theo's waist is in frame"""
    assert 0 <= frays <= FRAYS_MAX and 0.0 <= snow <= 1.0
    cw = 3 if cobwebs is True else int(cobwebs or 0)      # cobweb stages: 1 = webs on the first two tufts (cobweb1), 2 = a web on every
    assert 0 <= cw <= 3                                   # tuft (cobweb2), 3 or True = webs + the sagging threads between them (cobwebs)
    return dict(frays=frays, cobwebs=cw, slack=bool(slack), snow=float(snow), knot=bool(knot))
ROPE_DRAWINGS = dict(taut_f0=rope_state(0), frays1=rope_state(1), frays2=rope_state(2), frays3=rope_state(3), frays4=rope_state(4),
                     frays5=rope_state(5), frays6=rope_state(6), cobweb1=rope_state(6, 1), cobweb2=rope_state(6, 2), cobwebs=rope_state(6, 3))

# ====================================================================== the shared layouts: camera and light-state names (A builds them)
ROPE_CAMS = ("R_CAM", "TOE_CAM", "LINE_FRONT", "FAR_END", "FAR_OTS", "BANK_HIGH", "LOW_WATER", "ROPE_HIGH", "THEO_LOW", "KNOT_CLOSE")
ROPE_TOD = ("golden", "golden_snow", "timelapse")       # timelapse: 24 only (one swing, never under 45 % of golden in linear light)
BISTRO_CAMS = ("BOOTH_EYE", "TABLE_HIGH", "CAKE_SIDE", "CAKE_REVERSE")
BISTRO_TOD = ("candle", "cake_dim")
CAR_CAMS = ("CURB_LOW", "PASSENGER_SIDE", "DRIVER_SWAP", "THEO_PROFILE", "WALLET_CLOSE")
CAR_TOD = ("club_night", "winter_day")
MAXFLAT_CAMS = ("BOX_SIT", "STEPS_OUT")
MAXFLAT_TOD = ("winter_day_to_night", "snow_dusk")
THEOFLAT_CAMS = ("COUCH_LAMP", "COUCH_HIGH")
THEOFLAT_TOD = ("lamp_night", "cycle3")                 # cycle3: day-night x3 in a fixed frame (31)
NEWFLAT_CAMS = ("STEPS_LOW", "DOOR_KEY", "COUNTER_LOW", "KITCHEN_WIDE", "SMILE_CLOSE", "TURN_WALK")
NEWFLAT_TOD = ("summer_gold",)


# ============================================================================================================================
# ====================================================================== THE CAST (Artist A builds from here)
# ============================================================================================================================
ball_head = head

def HSPEC(**kw):
    """a face spec for the ball heads (draw_face): eyes open|half|closed|happy|squint|wide|swirl|none, lid, brows calm|angry|sad|up|raised|
    smug|skeptic|none, brow_w (x thickness), brow_col, mouth smile|smirk|flat|frown|open|talk|laugh|o|grit|purse|hum, look (x, y), marks"""
    s = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

def _sh(col, k=.5): return mix(col, "#140c18", k)

def ball(p, x, y, hr, L, rd=None, ink=12, rim=RIM, col=None):
    """a lone round ball hand (no digits): for a hand drawn OVER a prop whose sleeve was drawn under it"""
    form(p, ellipse(x, y, hr, hr * .97), col or SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
         rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)



# ====================================================================== bodies (the old_mountain torso and sleeve, kept on-model, plus the chest-up bell)
def torso(p, hx, hy, r, yaw, L, rd, col, shade, ink=13, bottom=6.5, w=1.0, lean=0.0, rim=RIM, R=None, bounce="#5a6a7a", shrug=0.0,
          hunch=0.0, top_k=.72, flare=None):
    """the pear torso under a head at yaw; bottom in head radii (chest-up: shotutil.chest_up). A chest-up body (bottom > 5.5) widens below
    the chest into a bell (flare, default .42: a straight body run to the frame bottom reads as a tube). Returns (full mask, path, info)."""
    a = math.radians(yaw)
    if flare is None: flare = .42 if bottom > 5.5 else 0.0
    pts_l, pts_r = [], []
    top = hy + r * (top_k - .32 * shrug)
    D_ = (0.0, .22, .5, .85, 1.3, 2.2, 3.4, 4.4, 5.4, 9.0)
    HW = (.5, .8, 1.1, 1.27, 1.28, 1.16, .98, .92, .98, 1.02)
    span = (hy + r * bottom - top) / r
    for t in np.linspace(0, 1, 28):
        y = top + (hy + r * bottom - top) * t
        dd = t * span
        wf = r * w * float(np.interp(dd, D_, HW)) * (1 + .1 * shrug * max(0.0, 1 - dd / 2.5))
        wf *= 1 + flare * min(1.0, max(0.0, dd - 1.8) / 5.0)
        wd = wf * .82
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        off = -math.sin(a) * r * .22 * min(1, dd / 1.2) + lean * t + hunch * r * max(0.0, 1 - dd / 2.2) * math.copysign(1, math.sin(a) if abs(math.sin(a)) > .05 else 1)
        pts_l.append((hx + off - hw, y)); pts_r.append((hx + off + hw, y))
    shp = spline([(hx - math.sin(a) * r * .1, top - r * .06)] + pts_r + pts_l[::-1], t=.6)
    m = form(p, shp, col, light=L, shade=shade, core=.1, grad=.8, bounce=bounce, bounce_k=.3, rim=rim, rim_dir=rd, rim_px=12,
             ink=ink, ao=.5, ao_r=24, R=R or r * 1.6)
    i_sh = int(np.argmin([abs(pp[1] - (top + r * .85)) for pp in pts_l]))
    return m.full(), shp, dict(sh_l=pts_l[i_sh], sh_r=pts_r[i_sh], fx=hx + math.sin(a) * r * .33, a=a, top=top, pts_l=pts_l, pts_r=pts_r)

def coat_falloff(p, bm, hx, hy, r, L, bottom=6.5, k=.35):
    """a garment is not flat: darker downward and away from the light, a warm lift on the lit shoulder"""
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    t = np.clip((yy * H - hy - r * 1.5) / (r * max(.5, bottom - 1.5)), 0, 1)
    p.multiply(Mask((bm * t * k).astype(np.float32), 0, 0), (.62, .58, .7))
    p.add(ellipse(hx + (r * .7 if L[0] > 0 else -r * .7), hy + r * 1.5, r * .9, r * .55), (.22, .14, .05), alpha=.5, blur=r * .3, clip=bm)

def sleeve(p, sh, hand, L, rd, hr, ink=13, w=None, bend=.18, col="#f1ece2", shade="#b9b4b8", rim=RIM, hold=None, hand_under=None,
           wide=1.0, mouth=True, skin=SKIN, glove=None, cuff=None, quilt=False, seed=0, bare_from=None):
    """a modern sleeve as ONE tube from the shoulder to the wrist (no line at the shoulder), a cuff band (cuff colour) or a dark sleeve
    mouth, and the round ball hand (no digits). hold(p, hand): drawn after the ball so a prop sinks into the grip; hand_under before it.
    quilt=True: puffer stitch rings; bare_from=t: a bare forearm (white skin) from t of the length (sleeveless / pushed-up sleeves)."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    d = hand - sh; Ln = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (Ln + 1e-9)
    el = sh + d * .5 + nrm * Ln * bend
    w = w or hr * 1.0
    sp = D.sample_spline([tuple(sh), tuple(el), tuple(hand)], 30)
    end = max(.3, 1 - (hr * .8) / max(Ln, 1))
    k = max(3, int(len(sp) * end))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    if bare_from is not None:
        kb = max(2, int(len(sp) * bare_from))
        fp = [(x, y) for x, y, _, _ in sp[max(0, kb - 2):k]]
        if len(fp) >= 2:
            form(p, D.taper_poly(fp, w * 1.55, w * 1.3, taper=(0, 0)), skin, light=L, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rd,
                 rim_px=5, ink=ink, R=w * .8, bounce="#dcb49a", bounce_k=.35)
        cp = cp[:kb]
    sm = None
    if len(cp) >= 2:
        sl = D.path_union(D.taper_poly(cp, w * 2.0, w * 2.0 * wide, taper=(0, 0)), ellipse(cp[0][0] + (cp[1][0] - cp[0][0]) * .6, cp[0][1] + w * .45, w * 1.02, w * 1.02))
        sm = form(p, sl, col, light=L, shade=shade, core=.12, grad=.75, rim=rim, rim_dir=rd, rim_px=7, ink=ink, R=w, bounce="#8a96b0", bounce_k=.25)
        smf = sm.full()
        kk = len(cp)
        for j, t0 in enumerate((.35, .62)):
            x, y, tx, ty = sp[min(kk - 1, int(kk * t0))]; nx, ny = -ty, tx
            p.stroke([(x + nx * w * .7, y + ny * w * .7), (x + tx * w * .5 - nx * w * .1, y + ty * w * .5 - ny * w * .1)], ink * .45, 1, mix(shade, "#2a2030", .35),
                     alpha=.6, clip=smf, taper=(.1, .7))
        if quilt:
            for t0 in np.arange(.18, .95, .2):
                x, y, tx, ty = sp[min(kk - 1, int(kk * t0))]; nx, ny = -ty, tx
                p.stroke([(x - nx * w * 1.05, y - ny * w * 1.05), (x + tx * w * .18, y + ty * w * .18), (x + nx * w * 1.05, y + ny * w * 1.05)], ink * .4, ink * .4,
                         mix(shade, "#1a1018", .45), alpha=.7, clip=smf, taper=(.15, .15))
        x, y, tx, ty = sp[kk - 1]; nx, ny = -ty, tx
        if bare_from is not None:
            p.stroke([(x - nx * w * 1.0, y - ny * w * 1.0), (x + tx * w * .2, y + ty * w * .2), (x + nx * w * 1.0, y + ny * w * 1.0)], w * .5, w * .5, mix(col, "#ffffff", .08), taper=(.1, .1))
        elif cuff:
            band = D.taper_poly([(x - tx * w * .35, y - ty * w * .35), (x + tx * w * .1, y + ty * w * .1)], w * 2.05 * wide, w * 2.05 * wide, taper=(0, 0))
            form(p, band, cuff, light=L, shade=_sh(cuff, .45), core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=w * .3)
        elif mouth:
            p.flat(ellipse(x + tx * w * .05, y + ty * w * .05, w * .85 * wide, w * .34, rot=math.degrees(math.atan2(ny, nx))), "#1a1014", alpha=.6)
    if hand_under: hand_under(p, tuple(hand))
    bl = ellipse(hand[0], hand[1], hr, hr * .97)
    if glove:
        form(p, bl, glove, light=L, shade=mix(glove, "#000000", .45), core=.15, grad=.7, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    else:
        form(p, bl, skin, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)
    if hold: hold(p, tuple(hand))
    return dict(el=tuple(el), hand=tuple(hand), path=[(q_[0], q_[1]) for q_ in sp], hr=hr)

def _anchors(hx, hy, r, yaw, shrug=0.0):
    a = math.radians(yaw); cb = math.cos(a); s = math.sin(a)
    shy = hy + r * (1.35 - .35 * shrug)
    sg = math.copysign(1, s) if abs(s) > .02 else 1
    return dict(near=(hx + sg * r * 1.05 * max(.35, abs(cb)) + s * r * .1, shy), far=(hx - sg * r * 1.05 * max(.35, abs(cb)) - s * r * .35, shy),
                left=(hx - r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy), right=(hx + r * 1.12 * max(.4, abs(cb)) - s * r * .2, shy))

def _yx(hx, r, yaw, u):
    """screen x of a body-front point u (head radii, + = screen right at yaw 0) at a yaw"""
    a = math.radians(yaw); return hx + u * r * math.cos(a) + math.sin(a) * r * .55

def _front(yaw): return abs(yaw) < 110

def shoe(p, x, y, r, toe=1, kind="trainer", L=(-.4, -.5, .75), rd=(1, -.3), ink=12, rim=RIM, front=False, col=None, sole=None):
    """a modern shoe seen from the side (toe = +1 right / -1 left) or front=True from the toe: trainer (white, grey sole stripe, laces),
    boot (brown work boot, thick sole), shoe (plain dark), heel. y = the ground under it; r = the owner's head radius."""
    col = col or {"trainer": PAL["trainer_white"], "boot": PAL["boots"], "shoe": "#2e2a2c", "heel": "#2a2228"}[kind]
    sole = sole or {"trainer": "#b8b4b4", "boot": "#3a2a20", "shoe": "#1a1416", "heel": "#1a1416"}[kind]
    if front:
        up = ellipse(x, y - r * .26, r * .4, r * .3)
        m = form(p, up, col, light=L, shade=_sh(col, .35), core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, R=r * .3)
        p.flat(poly([(x - r * .44, y - r * .12), (x + r * .44, y - r * .12), (x + r * .42, y), (x - r * .42, y)]), sole)
        p.ink(poly([(x - r * .44, y - r * .12), (x + r * .44, y - r * .12), (x + r * .42, y), (x - r * .42, y)]), ink * .5, INK_W)
        if kind == "trainer":
            for j in range(3): p.stroke([(x - r * .12, y - r * (.42 - j * .08)), (x + r * .12, y - r * (.42 - j * .08))], max(1.5, r * .03), max(1.5, r * .03), "#8a8a90", taper=(0, 0))
        return m
    t = toe
    up = spline([(x - r * .5 * t, y - r * .14), (x - r * .48 * t, y - r * (.55 if kind == "boot" else .4)), (x - r * .05 * t, y - r * (.5 if kind == "boot" else .38)),
                 (x + r * .35 * t, y - r * .3), (x + r * .66 * t, y - r * .16), (x + r * .68 * t, y - r * .06)], t=.5, closed=True)
    m = form(p, up, col, light=L, shade=_sh(col, .35), core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .25)
    sl = poly([(x - r * .52 * t, y - r * .14), (x + r * .7 * t, y - r * .1), (x + r * .66 * t, y), (x - r * .5 * t, y)])
    p.flat(sl, sole); p.ink(sl, ink * .55, INK_W)
    if kind == "trainer":
        p.stroke([(x - r * .35 * t, y - r * .22), (x + r * .3 * t, y - r * .2)], max(2, r * .05), max(2, r * .05), "#9aa4b0", alpha=.8, clip=m.full(), taper=(.1, .3))
        for j in range(3): p.stroke([(x - r * (.02 - j * .1) * t, y - r * .38 + j * r * .02), (x + r * (.06 + j * .1) * t, y - r * .3)], max(1.5, r * .025), 1.5, "#8a8a90", clip=m.full(), taper=(0, 0))
    return m

def legs(p, hx, hy, r, yaw, L, rd, pose="stand", col=None, shade=None, ink=12, rim=RIM, ground=None, feet="trainer", spread=0.0, step=0.0):
    """jeans (or trousers in col) from the hip, with the shoes (shoe() kind). pose: stand | walk (step -1..1 = which leg forward) |
    sit (on a seat, knees toward the lens) | sit_side (seated, thighs toward the yaw side) | crouch | cross (cross-legged on the floor) |
    dangle (hanging feet, toes down). Drawn BEFORE the torso. ground = the y the feet stand on."""
    col = col or PAL["max_jeans"]; shade = shade or _sh(col, .45)
    a = math.radians(yaw); s = math.sin(a); sg = 1 if s >= 0 else -1
    gy = ground if ground is not None else hy + r * 6.6
    hip = hy + r * 3.9
    def leg(pts, w0, w1):
        sh_ = D.taper_poly(pts, w0, w1, taper=(0, 0))
        m = form(p, sh_, col, light=L, shade=shade, core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=w0 * .5, bounce="#8a96b0", bounce_k=.25)
        x, y = pts[len(pts) // 2]
        p.stroke([(x - w0 * .3, y - w0 * .3), (x + w0 * .1, y + w0 * .2)], ink * .5, 1, mix(shade, "#1a1420", .3), alpha=.6, clip=m.full(), taper=(.1, .7))
        x2, y2 = pts[0][0] * .3 + pts[1][0] * .7, pts[0][1] * .3 + pts[1][1] * .7
        p.stroke([(x2 + w0 * .25, y2 - w0 * .2), (x2 - w0 * .05, y2 + w0 * .15)], ink * .45, 1, mix(col, "#ffffff", .25), alpha=.35, clip=m.full(), taper=(.1, .7))
        return m
    if pose in ("stand", "walk"):
        for k_, dx in ((-1, -.5 - spread), (1, .5 + spread)):
            x = hx + dx * r - s * r * .2
            fwd = step * k_ if pose == "walk" else 0.0
            ft = (x + k_ * r * .02 + sg * fwd * r * .8 * abs(s), gy - r * .45 + (r * .25 if fwd < 0 else 0))
            leg([(x, hip), (x + k_ * r * .1 + sg * fwd * r * .3 * abs(s), hip + (ft[1] - hip) * .55), ft], r * 1.0, r * .6)
            shoe(p, ft[0], ft[1] + r * .45, r * .95, toe=sg if abs(s) > .25 else 1, kind=feet, L=L, rd=rd, ink=ink, rim=rim, front=abs(s) <= .25)
        contact(p, hx - s * r * .2, gy, r * 1.5, r * .22, alpha=.55, blur=r * .15)
    elif pose == "sit":
        gy = ground if ground is not None else hy + r * 5.8
        hip = hy + r * 3.0
        for k_, dx in ((-1, -.55), (1, .55)):
            x = hx + dx * r * max(.5, abs(math.cos(a))); knee = (x + k_ * r * .25, hip + r * .55)
            leg([(x, hip - r * .1), knee, (knee[0] + k_ * r * .05, gy - r * .4)], r * 1.1, r * .6)
            p.add(ellipse(knee[0], knee[1] - r * .1, r * .35, r * .22), "#ffffff", alpha=.16, blur=r * .1)
            shoe(p, knee[0] + k_ * r * .05, gy, r * .95, kind=feet, L=L, rd=rd, ink=ink, rim=rim, front=True)
        contact(p, hx, gy, r * 1.8, r * .25, alpha=.5, blur=r * .15)
    elif pose == "sit_side":
        seat = hip - r * .2
        for j, dx in enumerate((-.35, .35)):
            x = hx + dx * r * max(.4, abs(math.cos(a)))
            knee = (x + sg * r * 1.7, seat - r * (.1 if j else 0)); ft = (knee[0] + sg * r * .15, (ground if ground is not None else seat + r * 2.2) - r * .45)
            leg([(x, seat), knee, ft], r * 1.08, r * .6)
            shoe(p, ft[0] + sg * r * .1, ft[1] + r * .45, r * .95, toe=sg, kind=feet, L=L, rd=rd, ink=ink, rim=rim)
    elif pose == "crouch":
        for k_, dx in ((-1, -.6), (1, .6)):
            x = hx + dx * r; knee = (x + k_ * r * .6 + sg * r * .4, hip - r * .6)
            leg([(x, hip), knee, (knee[0] - k_ * r * .1, gy - r * .45)], r * 1.1, r * .62)
            shoe(p, knee[0] - k_ * r * .1, gy, r * .95, toe=sg if abs(s) > .25 else 1, kind=feet, L=L, rd=rd, ink=ink, rim=rim, front=abs(s) <= .25)
        contact(p, hx, gy, r * 1.9, r * .25, alpha=.55, blur=r * .15)
    elif pose == "cross":
        seat = hip + r * .2
        for sgx in (-1, 1):
            knee = (hx + sgx * r * 1.7, seat + r * .1); ft = (hx - sgx * r * .4, seat + r * .55)
            leg([(hx + sgx * r * .3, seat - r * .2), knee, ft], r * 1.05, r * .6)
            shoe(p, ft[0], ft[1] + r * .3, r * .7, toe=-sgx, kind=feet, L=L, rd=rd, ink=ink, rim=rim)
    elif pose == "dangle":
        for k_, dx in ((-1, -.45 - spread), (1, .45 + spread)):
            x = hx + dx * r - s * r * .2
            ft = (x + k_ * r * .15, gy - r * .3)
            leg([(x, hip), (x + k_ * r * .08, hip + (ft[1] - hip) * .55), ft], r * 1.0, r * .6)
            m = shoe(p, ft[0], ft[1] + r * .5, r * .95, toe=sg, kind=feet, L=L, rd=rd, ink=ink, rim=rim)

def _bell(hx, hy, r, yaw, u0, u1, y0, y1, bottom):
    """a front panel between body-front u0..u1 from y0 to y1 (head radii), widened like the bell"""
    X = lambda u: _yx(hx, r, yaw, u)
    out = []
    for t in np.linspace(0, 1, 8):
        y = hy + r * (y0 + (y1 - y0) * t); dd = y0 + (y1 - y0) * t - .7
        k = 1 + .42 * min(1.0, max(0.0, dd - 1.8) / 5.0) if bottom > 5.5 else 1.0
        out.append((X(u0 * k), y))
    for t in np.linspace(1, 0, 8):
        y = hy + r * (y0 + (y1 - y0) * t); dd = y0 + (y1 - y0) * t - .7
        k = 1 + .42 * min(1.0, max(0.0, dd - 1.8) / 5.0) if bottom > 5.5 else 1.0
        out.append((X(u1 * k), y))
    return poly(out)

def person(p, hx, hy, r, yaw, pitch, L, rd, head_fn, top, top_sh, arms=(), bottom=6.5, w=1.0, hunch=0.0, shrug=0.0, lean=0.0, ink=13, rim=RIM,
           legs_pose=None, leg_col=None, leg_sh=None, ground=None, feet="trainer", back_fn=None, front_fn=None, seed=0, sleeve_kw=None, spread=0.0,
           step=0.0, flare=None):
    """the shared modern body: legs (optional) -> back items -> far arms -> torso -> clothing details (front_fn(p, bm)) -> near arms ->
    head (head_fn(p, hx2, hy2) -> anchors). arms: [dict(sh='near'|'far'|'left'|'right'|(x,y), hand=(x,y), hr, bend, hold, hand_under,
    front=True, before_head=True, w, col, shade, cuff, quilt, bare_from)]."""
    a = math.radians(yaw); s = math.sin(a)
    anchors = _anchors(hx, hy, r * w, yaw, shrug)
    arm_out = []
    skw = dict(sleeve_kw or {})
    def do_arm(ar):
        shp = ar.get("sh", "near"); shp = anchors[shp] if isinstance(shp, str) else shp
        kw = dict(skw); kw.update({k: ar[k] for k in ("cuff", "quilt", "bare_from", "glove") if k in ar})
        info = sleeve(p, shp, ar["hand"], L, rd, ar.get("hr", r * .3), ink=ink, w=ar.get("w", r * .32), bend=ar.get("bend", .18), rim=rim,
                      col=ar.get("col", top), shade=ar.get("shade", top_sh), hold=ar.get("hold"), hand_under=ar.get("hand_under"),
                      wide=ar.get("wide", 1.0), seed=seed + len(arm_out), **kw)
        arm_out.append(info)
    if legs_pose: legs(p, hx, hy, r, yaw, L, rd, legs_pose, leg_col, leg_sh, ink, rim, ground, feet, spread=spread, step=step)
    if back_fn: back_fn(p)
    for ar in arms:
        if not ar.get("front", True): do_arm(ar)
    bm, shp, info = torso(p, hx, hy, r, yaw, L, rd, top, top_sh, ink, bottom, w, lean, rim, shrug=shrug, hunch=hunch, bounce="#8a96b0", flare=flare)
    coat_falloff(p, bm, hx, hy, r, L, bottom, k=.22)
    if front_fn: front_fn(p, bm)
    p.multiply(ellipse(hx + s * r * .1, hy + r * (.95 - .3 * shrug), r * .75, r * .3), (.55, .5, .62), alpha=.55, blur=r * .08, clip=bm)
    for ar in arms:
        if ar.get("front", True) and ar.get("before_head", True): do_arm(ar)
    hx2 = hx + s * r * hunch * .35; hy2 = hy + r * hunch * .1
    out = dict(bm=bm, torso=shp, info=info, **anchors)
    if head_fn: out.update(head_fn(p, hx2, hy2) or {})
    for ar in arms:
        if ar.get("front", True) and not ar.get("before_head", True): do_arm(ar)
    out.update(head=(hx2, hy2, r), chest=(hx, hy + r * 1.9), arms=arm_out, mask=p.a.copy(),
               hands=[(float(a_["hand"][0]), float(a_["hand"][1]), float(a_["hr"])) for a_ in arm_out])
    return out

POSES = ("stand", "hang", "tug", "hold", "phone", "phone_ear", "wave", "offer", "shade", "shrug", "wide", "carry", "mug", "hips", "point", "cheer",
         "wheel", "pocket", "palm", "regrip", "haul", "pat", "blow")
def pose_arms(pose, hx, hy, r, yaw=0.0, hr=None, hold=None, hold2=None):
    """preset arm dicts for person() (near arm first). pose in POSES. hold / hold2: the near / far hand's hold(p, hand) callables.
    Every preset keeps the hands above hy + 4.2 r (out of a caption band under a chest-up figure at hy <= 760, r <= 150): check yours."""
    hr = hr or r * .3; s = math.sin(math.radians(yaw)); sg = 1 if s >= 0 else -1
    N = lambda dx, dy: (hx + sg * dx * r, hy + dy * r)
    F = lambda dx, dy: (hx - sg * dx * r, hy + dy * r)
    P = {"stand":  [(N(1.25, 3.6), .12, True), (F(1.2, 3.55), .12, False)],
         "hang":   [(N(.95, -1.65), -.12, True), (F(-.55, -1.55), -.1, True)],
         "tug":    [(N(1.6, 2.1), -.2, True), (F(-.6, 2.25), .15, True)],
         "hold":   [(N(.45, 3.0), .25, True), (F(.35, 3.05), .25, True)],
         "phone":  [(N(.55, 2.35), .35, True), (F(1.15, 3.5), .12, False)],
         "phone_ear": [(N(.95, .2), .45, False), (F(1.15, 3.5), .12, False)],
         "wave":   [(N(1.9, -.2), -.3, True), (F(1.15, 3.5), .12, False)],
         "offer":  [(N(1.35, 2.4), -.25, True), (F(1.15, 3.5), .12, False)],
         "shade":  [(N(.35, -.55), .5, False), (F(1.15, 3.5), .12, False)],
         "shrug":  [(N(1.9, 1.9), -.35, True), (F(1.9, 1.9), -.35, True)],
         "wide":   [(N(2.4, .9), -.3, True), (F(2.4, .9), -.3, True)],
         "carry":  [(N(.95, 2.7), .2, True), (F(.95, 2.75), .2, True)],
         "mug":    [(N(.6, 2.2), .45, True), (F(1.15, 3.5), .12, False)],
         "hips":   [(N(1.45, 3.2), -.45, True), (F(1.45, 3.2), -.45, False)],
         "point":  [(N(2.3, 1.4), -.1, True), (F(1.15, 3.5), .12, False)],
         "cheer":  [(N(1.4, -1.6), -.2, True), (F(1.4, -1.6), -.2, True)],
         "wheel":  [(N(1.05, 2.15), .3, True), (F(.15, 2.2), .3, True)],          # both hands forward on a steering wheel at chest height
         "pocket": [(N(1.3, 3.75), .05, False), (F(1.15, 3.5), .12, False)],      # the near hand sliding the phone into the hip pocket
         "palm":   [(N(.75, 2.85), .4, True), (F(1.15, 3.5), .12, False)],        # the near hand forward, open (palm up: hold draws on it)
         "regrip": [(N(.6, .55), .55, True), (F(-.35, 1.3), .2, True)],           # both hands high at the near shoulder (a rope over it)
         "haul":   [(N(.85, 1.6), -.1, True), (F(-.25, 1.75), .05, True)],        # both hands pulled in to the chest on a rope, elbows back
         "pat":    [(N(.55, 4.05), .2, True), (F(1.15, 3.5), .12, False)],        # the near hand low at the waist (pat the knot)
         "blow":   [(N(.25, .7), .4, True), (F(1.15, 3.5), .12, False)]}           # the near hand at the mouth (a party blower)
    if pose not in P: raise KeyError("pose_arms: unknown pose %r (one of %s)" % (pose, ", ".join(P)))
    out = []
    for i, (hand, bend, front) in enumerate(P[pose]):
        d = dict(sh="near" if i == 0 else "far", hand=hand, hr=hr, bend=bend * sg, front=front)
        h_ = hold if i == 0 else hold2
        if h_: d["hold"] = h_
        out.append(d)
    return out


# ====================================================================== heads: hair, hats, marks
def curly_hair(p, hx, hy, r, yaw, pitch, col, L, rd, ink=12, rim=RIM, hl=34, vol=1.1, seed=0, bed=0.0):
    """a soft CURLY MOP: the hair volume plus round curl lumps along its outline and C-shaped curl strokes inside; bed > 0 = bedhead
    (lumps stick out further, a few loose tufts)"""
    fn = hair_region(hl_front=hl, hl_side=6, hl_back=-46, temple=12)
    m = paint_hair(p, hx, hy, r, yaw, pitch, col, fn, L, rim=rim, rim_dir=rd, ink=ink, vol=vol, locks=0, seed=seed)
    sh = mix(col, "#140c18", .5); lit = mix(col, "#ffd6a8", .35)
    r_ = np.random.default_rng(seed + 3)
    bumps = []
    for la in (hl + 8, 50, 66, 82):
        for lo in np.arange(-180, 180, 24 if la < 70 else 40):
            lo2 = lo + r_.uniform(-6, 6) + (12 if la == 66 else 0)
            q = on_ball(hx, hy, r * (vol + .02 + bed * .08), lo2, la + r_.uniform(-3, 3), yaw, pitch)
            if la <= hl + 8 and abs(lo2) > 100: continue
            bumps.append((q[2], q[0], q[1], r * r_.uniform(.15, .2) * (1 + bed * .25)))
    bumps.sort()
    hm = None
    for z, x, y, br in bumps:
        if z < -.45: continue
        shp = ellipse(x, y, br, br * .92, rot=r_.uniform(0, 180))
        form(p, shp, col, light=L, shade=sh, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=max(3, r * .04), ink=ink * .75, R=br, spec=(.18, 14))
        if z > .2:
            p.stroke([(x + br * .35, y - br * .45), (x - br * .3, y - br * .2), (x - br * .2, y + br * .35), (x + br * .3, y + br * .25)], max(2, r * .025), 1.2,
                     mix(col, "#120a14", .55), alpha=.75, taper=(.2, .5))
            p.stroke([(x - br * .25, y - br * .5), (x + br * .2, y - br * .55)], max(2, r * .03), 1, lit, alpha=.55, taper=(.3, .5))
    if bed > 0:
        for lo in (-30, 15, 60):
            q = on_ball(hx, hy, r * vol, lo, 80, yaw, pitch)
            p.stroke([(q[0], q[1]), (q[0] + r * .15, q[1] - r * .3 * bed), (q[0] + r * .32, q[1] - r * .22 * bed)], r * .09, 2, col, taper=(.1, .7))
            p.ink(D.taper_poly([(q[0], q[1]), (q[0] + r * .15, q[1] - r * .3 * bed), (q[0] + r * .32, q[1] - r * .22 * bed)], r * .09, 2, (.1, .7)), ink * .5, INK_W)
    return m

def short_hair(p, hx, hy, r, yaw, pitch, col, L, rd, ink=12, rim=RIM, hl=34, vol=1.05, part=None, locks=5, seed=0, quiff=None):
    fn = hair_region(hl_front=hl, hl_side=8, hl_back=-44, temple=10)
    return paint_hair(p, hx, hy, r, yaw, pitch, col, fn, L, rim=rim, rim_dir=rd, ink=ink, vol=vol, locks=locks, seed=seed, quiff=quiff)

def bob_hair(p, hx, hy, r, yaw, pitch, col, L, rd, ink=12, rim=RIM, seed=0, fringe=30, length=-38, vol=1.1):
    """a chin-length bob (behind the ball first: hair_back_bob; this is the cap over the crown and the sides down past the ears)"""
    fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - np.where(np.abs(lon) < 55, fringe + 4 - np.abs(lon) * .05,
                                                              np.where(np.abs(lon) < 100, fringe - (np.abs(lon) - 55) * (fringe - length) / 45, length)))
    return paint_hair(p, hx, hy, r, yaw, pitch, col, fn, L, rim=rim, rim_dir=rd, ink=ink, vol=vol, locks=6, seed=seed)

def hair_back(p, hx, hy, r, yaw, pitch, col, L, rd, ink=12, rim=RIM, kind="bob", seed=0):
    """hair BEHIND the ball (drawn before the head): bob (to the jaw), long (past the shoulders), puff (a high bun behind), pony"""
    a = math.radians(yaw); s = math.sin(a)
    sh = mix(col, "#140c18", .5)
    if kind == "bob":
        shp = spline([(hx - r * 1.12, hy - r * .2), (hx - r * 1.05, hy + r * .75), (hx - r * .5, hy + r * .95), (hx + r * .5, hy + r * .95), (hx + r * 1.05, hy + r * .75), (hx + r * 1.12, hy - r * .2), (hx, hy - r * 1.1)], t=.7)
    elif kind == "long":
        shp = spline([(hx - r * 1.15, hy - r * .2), (hx - r * 1.25, hy + r * 1.9), (hx - r * .4, hy + r * 2.2), (hx + r * .4, hy + r * 2.2), (hx + r * 1.25, hy + r * 1.9), (hx + r * 1.15, hy - r * .2), (hx, hy - r * 1.1)], t=.7)
    elif kind == "puff":
        c = head_pt(hx, hy, r, 0, .75, -.6, yaw, pitch)
        shp = ellipse(c[0], c[1], r * .55, r * .5)
    else:
        c = head_pt(hx, hy, r, 0, .3, -1.05, yaw, pitch)
        shp = D.taper_poly([(c[0], c[1]), (c[0] - s * r * .3 + r * .1, c[1] + r * .7), (c[0] - s * r * .2, c[1] + r * 1.4)], r * .45, r * .12, taper=(0, .4))
    form(p, shp, col, light=L, shade=sh, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=max(3, r * .04), ink=ink, R=r * .4)

def cheek_marks(p, hx, hy, r, yaw, pitch, k=1.0, col=None):
    """Max's TWO FIXED WARM PINK CHEEK MARKS (design marks, never a reaction tint)"""
    hm = rast(ellipse(hx, hy, r * .97, r * .97)).full()
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * 42, -19, yaw, pitch)
        if z < .2: continue
        p.flat(ellipse(x, y, r * .12 * k * max(.35, z), r * .075 * k), col or PAL["cheek_pink"], alpha=.9, clip=hm)
        p.flat(ellipse(x - r * .03, y - r * .02, r * .03 * k, r * .018 * k), "#ffe4e4", alpha=.7, clip=hm)

def stubble(p, hx, hy, r, yaw, pitch, col="#6b5a50", seed=0):
    hm = rast(ellipse(hx, hy, r * .96, r * .96)).full(); r_ = np.random.default_rng(seed)
    for _ in range(46):
        lo = r_.uniform(-80, 80); la = r_.uniform(-78, -42 + 18 * (abs(lo) / 80) ** 2)
        x, y, z = on_ball(hx, hy, r, lo, la, yaw, pitch)
        if z < .15: continue
        p.flat(ellipse(x, y, r * .012, r * .012), col, alpha=.55, clip=hm)

def under_eyes(p, hx, hy, r, yaw, pitch, spec):
    hm = rast(ellipse(hx, hy, r * .96, r * .96)).full()
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * spec.get("eye_lon", 26), spec.get("eye_lat", -2) - 14, yaw, pitch)
        if z < .2: continue
        p.stroke([(x - r * .08 * z, y - r * .01), (x, y + r * .025), (x + r * .08 * z, y - r * .01)], max(2, r * .022), max(1.5, r * .015), "#8a7080", alpha=.7, clip=hm, taper=(.3, .3))

def sleep_mask(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM):
    """the sleep mask pushed up on the forehead: a band round the head and the padded mask over the hairline"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.13)
    band = region_mask(g, lambda lo, la: D.smoothstep(38, 40, la + 3 * np.cos(np.radians(lo))) * (1 - D.smoothstep(44, 46, la + 3 * np.cos(np.radians(lo)))))
    form_m(p, band, PAL["sleep_mask"], light=L, shade=_sh(PAL["sleep_mask"], .45), core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .05)
    pts = [on_ball(hx, hy, r * 1.16, lo, la, yaw, pitch) for lo, la in ((-46, 40), (-20, 52), (0, 50), (20, 52), (46, 40), (40, 28), (0, 33), (-40, 28))]
    if np.mean([q[2] for q in pts]) > .05:
        shp = spline([q[:2] for q in pts], t=.7)
        form(p, shp, PAL["sleep_mask"], light=L, shade=_sh(PAL["sleep_mask"], .45), core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .1)

def bucket_hat(p, hx, hy, r, yaw, pitch, col, L, rd, ink=12, rim=RIM):
    """SELFIE's lime bucket hat: a soft crown and a short brim angled down all round"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.1)
    crown = region_mask(g, lambda lo, la: D.smoothstep(26, 30, la + 4 * np.cos(np.radians(lo))))
    form_m(p, crown, col, light=L, shade=_sh(col, .45), core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=max(4, r * .05), ink=ink, R=r * .4)
    top = [on_ball(hx, hy, r * 1.12, lo, 26, yaw, pitch) for lo in range(-180, 181, 15)]
    bot = [on_ball(hx, hy, r * 1.42, lo, 8, yaw, pitch) for lo in range(180, -181, -15)]
    # the brim: the band between the crown base ring and a wider lower ring; draw the far half first (behind), near half over
    ring_t = np.array([q[:2] for q in top]); ring_b = np.array([q[:2] for q in bot][::-1])
    zz = np.array([q[2] for q in top])
    for half in (False, True):
        pts = [(tuple(ring_t[i]), tuple(ring_b[i])) for i in range(len(top)) if (zz[i] > -.05) == half]
        if len(pts) < 2: continue
        idx = [i for i in range(len(top)) if (zz[i] > -.05) == half]
        segs = []
        cur = [idx[0]]
        for i in idx[1:]:
            if i == cur[-1] + 1: cur.append(i)
            else: segs.append(cur); cur = [i]
        segs.append(cur)
        for sgm in segs:
            if len(sgm) < 2: continue
            shp = poly([tuple(ring_t[i]) for i in sgm] + [tuple(ring_b[i]) for i in sgm[::-1]])
            form(p, shp, mix(col, "#ffffff", .05) if half else _sh(col, .3), light=L, shade=_sh(col, .5), core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .1)
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(4, 16, la) * (np.abs(lo) < 100))
    p.multiply(sh, (.6, .55, .62), alpha=.6, blur=2)

def sweatband(p, hx, hy, r, yaw, pitch, col, L, rd, ink=12, rim=RIM):
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.07)
    band = region_mask(g, lambda lo, la: D.smoothstep(26, 28, la + 2 * np.cos(np.radians(lo))) * (1 - D.smoothstep(40, 42, la + 2 * np.cos(np.radians(lo)))))
    form_m(p, band, col, light=L, shade=_sh(col, .45), core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .08)
    bm = band.full()
    for lo in range(-170, 180, 12):
        a_ = on_ball(hx, hy, r * 1.07, lo, 29, yaw, pitch); b_ = on_ball(hx, hy, r * 1.07, lo, 39, yaw, pitch)
        if a_[2] > .05: p.stroke([a_[:2], b_[:2]], max(1.5, r * .016), max(1.5, r * .016), _sh(col, .35), alpha=.4, clip=bm, taper=(0, 0))

def earbud(p, hx, hy, r, yaw, pitch, side=1, ink=10):
    x, y, z = on_ball(hx, hy, r * 1.02, side * 96, -8, yaw, pitch)
    if z < -.35: return
    p.flat(ellipse(x, y, r * .08, r * .08), PAL["earbud"]); p.ink(ellipse(x, y, r * .08, r * .08), max(2, ink * .4), INK_W)
    p.stroke([(x, y + r * .04), (x + side * r * .01, y + r * .2)], r * .05, r * .04, PAL["earbud"], taper=(0, .2))

def round_glasses(p, hx, hy, r, yaw, pitch, ink=10, tint="#7a5a3a"):
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.02, sg * 26, -2, yaw, pitch)
        if z < .1: continue
        e = ellipse(x, y, r * .21 * max(.4, z), r * .2)
        p.flat(e, tint, alpha=.35); p.ink(e, max(3, r * .035), PAL["boba_glasses"])
        p.stroke([(x - r * .09 * z, y - r * .1), (x - r * .02, y - r * .14)], max(2, r * .025), 1, "#ffffff", alpha=.6, taper=(.2, .5))
    a = on_ball(hx, hy, r * 1.02, -10, 0, yaw, pitch); b = on_ball(hx, hy, r * 1.02, 10, 0, yaw, pitch)
    if a[2] > .2 and b[2] > .2: p.stroke([a[:2], b[:2]], max(2, r * .03), max(2, r * .03), PAL["boba_glasses"], taper=(0, 0))

def headset(p, hx, hy, r, yaw, pitch, L, rd, ink=12, rim=RIM, mic=True):
    """GAMER's headset: a band over the crown, two ear cups, a mic arm to the mouth (mark)"""
    pts = [on_ball(hx, hy, r * 1.14, lo, la, yaw, pitch) for lo, la in ((-92, -5), (-80, 40), (-40, 76), (0, 86), (40, 76), (80, 40), (92, -5))]
    vis = [q[:2] for q in pts]
    p.stroke(vis, r * .13, r * .13, PAL["gamer_headset"], taper=(0, 0))
    p.ink(D.taper_poly(vis, r * .13, r * .13, (0, 0)), ink * .5, INK_W)
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r * 1.05, sg * 94, -8, yaw, pitch)
        if z < -.5: continue
        cup = ellipse(x, y, r * .2 * (1 - abs(z) * .4), r * .27)
        form(p, cup, PAL["gamer_headset"], light=L, shade="#141418", core=.15, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=r * .12, spec=(.2, 20))
        p.flat(ellipse(x, y, r * .08 * (1 - abs(z) * .4), r * .1), PAL["gamer_purple"], alpha=.9)
        if mic and z > -.2 and ((sg == 1) == (yaw >= 0) or abs(yaw) < 15):
            m0 = on_ball(hx, hy, r * 1.06, sg * 70, -40, yaw, pitch); m1 = on_ball(hx, hy, r * 1.03, sg * 22, -36, yaw, pitch)
            p.stroke([(x, y + r * .15), m0[:2], m1[:2]], r * .05, r * .04, "#2a2a30", taper=(0, 0))
            p.flat(ellipse(m1[0], m1[1], r * .07, r * .06), "#3a3a44"); p.ink(ellipse(m1[0], m1[1], r * .07, r * .06), ink * .4, INK_W)

def over_ear_phones(p, x, y, r, L, rd, ink=12, rim=RIM, on_head=None, yaw=0.0, pitch=0.0):
    """BEATS' BIG WHITE OVER-EAR HEADPHONES: round the neck (x, y = the front of the neck) or on_head=(hx, hy, r) worn over the ears"""
    col = PAL["beats_phones"]; sh = "#a8acb8"
    if on_head is not None:
        hx, hy, hr = on_head
        pts = [on_ball(hx, hy, hr * 1.16, lo, la, yaw, pitch) for lo, la in ((-95, 0), (-80, 45), (-40, 80), (0, 88), (40, 80), (80, 45), (95, 0))]
        p.stroke([q[:2] for q in pts], hr * .14, hr * .14, col, taper=(0, 0)); p.ink(D.taper_poly([q[:2] for q in pts], hr * .14, hr * .14, (0, 0)), ink * .5, INK_W)
        for sg in (-1, 1):
            cx, cy, z = on_ball(hx, hy, hr * 1.08, sg * 95, -4, yaw, pitch)
            if z < -.5: continue
            form(p, ellipse(cx, cy, hr * .27 * (1 - abs(z) * .3), hr * .34), col, light=L, shade=sh, core=.15, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, R=hr * .15)
        return
    p.stroke([(x - r * 1.0, y - r * .1), (x, y + r * .35), (x + r * 1.0, y - r * .1)], r * .14, r * .14, col, taper=(0, 0))
    p.ink(D.taper_poly([(x - r * 1.0, y - r * .1), (x, y + r * .35), (x + r * 1.0, y - r * .1)], r * .14, r * .14, (0, 0)), ink * .5, INK_W)
    for sg in (-1, 1):
        c = (x + sg * r * .78, y + r * .18)
        e = ellipse(c[0], c[1], r * .42, r * .36, rot=sg * 25)
        form(p, e, col, light=L, shade=sh, core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink * 1.1, R=r * .15, spec=(.15, 20))
        p.flat(ellipse(c[0], c[1], r * .18, r * .15, rot=sg * 25), "#d8dce4")

def snow_cap(p, pts_top, r, k=1.0, seed=0):
    """snow resting on a top edge (a beanie, shoulders): soft white lumps along the given points"""
    if k <= 0: return
    r_ = np.random.default_rng(seed)
    for (x, y) in pts_top:
        rr = r * r_.uniform(.06, .11) * k
        e = ellipse(x + r_.uniform(-3, 3), y - rr * .3, rr * 1.4, rr)
        p.flat(e, PAL["snow"]); p.ink(e, max(1.5, r * .015), "#7a8aa0", alpha=.6)
        p.flat(ellipse(x - rr * .3, y - rr * .6, rr * .5, rr * .3), "#ffffff", alpha=.9)


# ====================================================================== MAX
MAX_COL = dict(warm=(PAL["max_coral"], PAL["max_coral_sh"]), pyjamas=(PAL["max_coral"], PAL["max_coral_sh"]),
               worn=(mix(PAL["max_coral"], "#7a6a6a", .18), mix(PAL["max_coral_sh"], "#3a3038", .2)), feet=(PAL["max_coral"], PAL["max_coral_sh"]))

def max_head(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), look="warm", hood=False, ink=13, rim=RIM):
    """Max's head alone: white ball, flat face (big open smile by default), round eyes with catchlights, brows that lift, the two pink cheek
    marks, the CURLY BROWN MOP. worn: stubble, under-eye curves, heavier lids, smaller cheek marks. pyjamas: bedhead and the sleep mask up.
    hood=True (worn, snow): the jacket hood up round the head."""
    base = dict(mouth="smile", lid=.32 if look == "worn" else .05, eye_k=1.05); base.update(spec or {})
    sp = HSPEC(**base)
    coral, coral_sh = MAX_COL.get(look, MAX_COL["warm"])
    if hood:
        hood_b = ellipse(hx - math.sin(math.radians(yaw)) * r * .12, hy - r * .06, r * 1.3, r * 1.3)
        form(p, hood_b, coral, light=L, shade=coral_sh, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=r * .7)
        p.multiply(ellipse(hx, hy + r * .05, r * 1.05, r * 1.1), (.3, .22, .26), alpha=.85, blur=r * .05)
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
    if not hood:
        curly_hair(p, hx, hy, r, yaw, pitch, PAL["max_hair"], L, rd, ink=ink, rim=rim, seed=5, bed=.8 if look == "pyjamas" else 0.0)
        if look == "pyjamas": sleep_mask(p, hx, hy, r, yaw, pitch, L, rd, ink, rim)
    else:
        for lo in (-22, 0, 22):            # curls peeking under the hood
            q = on_ball(hx, hy, r * 1.04, lo, 40, yaw, pitch)
            if q[2] > .2:
                form(p, ellipse(q[0], q[1], r * .13, r * .11), PAL["max_hair"], light=L, shade=_sh(PAL["max_hair"], .5), core=.15, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .1)
    draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    cheek_marks(p, hx, hy, r, yaw, pitch, k=.8 if look == "worn" else 1.0)
    if look == "worn":
        stubble(p, hx, hy, r, yaw, pitch, seed=4); under_eyes(p, hx, hy, r, yaw, pitch, sp)
    if hood:
        a = math.radians(yaw)
        fx = on_ball(hx, hy, r, 0, -8, yaw, pitch)[0]
        rim_shape = D.path_diff(ellipse(hx - math.sin(a) * r * .12, hy - r * .06, r * 1.3, r * 1.3), ellipse(fx * .7 + hx * .3, hy + r * .2, r * .93, r * .98))
        rim_shape = D.path_and(rim_shape, poly([(hx - r * 2, hy - r * 2), (hx + r * 2, hy - r * 2), (hx + r * 2, hy + r * .55), (hx - r * 2, hy + r * .55)]))
        form(p, rim_shape, coral, light=L, shade=coral_sh, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=6, ink=ink, R=r * .35)
    return dict(spec=sp)

def max_hero(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), look="warm", pose="stand", arms=(), hood=False,
             holds=None, keyring=None, bottom=None, ink=13, rim=RIM, head=True, legs=None, ground=None, feet="trainer", snow=0.0, duffel=None,
             hunch=None, lean=0.0, step=0.0, **hooks):
    """MAX, chest-up by default (bottom = head radii of body, default 6.5; shotutil.chest_up(hy, r) runs it off the frame). About 30, tall,
    a little broad, open posture; white ball head, flat face, big open smile, round eyes, the two fixed pink cheek marks, the curly brown mop.
    CORAL RED quilted jacket (his alone). look in MAX_LOOK:
      warm     the coral jacket OPEN over a CHARCOAL hoodie (hood bunched at the neck, strings), dark jeans, white trainers
      pyjamas  pale blue cloud pyjamas, the coral jacket thrown over (open), bedhead curls, the sleep mask pushed up
      worn     the jacket a little faded, scuffed and ZIPPED to the chin, a duffel strap across the chest (duffel=False hides it), stubble,
               under-eye curves, heavier lids, shoulders dropped, smaller cheek marks; hood=True puts the hood up (snow)
      feet     the coral jacket clean and open over a DARK NAVY shirt, a plain lanyard with a BLANK card, sleeves pushed up (bare forearms)
    pose: a POSES preset (pose_arms) used when arms=() ; arms: person() arm dicts. holds = (hold_near, hold_far) callables for the preset.
    keyring=callable(p) drawn last (e.g. his key ring in a hand). legs: None (chest-up) | a legs() pose with ground=y. snow 0..1 on the
    shoulders and hood. hooks: front_fn(p, bm), back_fn(p). Returns anchors: head (hx, hy, r), chest, hands [(x, y, hr)], arms, bm, mask."""
    if look not in MAX_LOOK: raise KeyError("max_hero: look %r not in %s" % (look, MAX_LOOK))
    coral, coral_sh = MAX_COL[look]
    bottom = bottom if bottom is not None else (4.0 if legs else 6.5)
    if not arms:
        hn, hf_ = (holds or (None, None)) if isinstance(holds, (tuple, list)) else (holds, None)
        arms = pose_arms(pose, hx, hy, r, yaw, hold=hn, hold2=hf_)
    arms = [dict(a_, quilt=a_.get("quilt", True), cuff=a_.get("cuff", mix(coral, "#3a3040", .25)), **({"bare_from": .72} if look == "feet" and "bare_from" not in a_ else {})) for a_ in arms]
    if look == "pyjamas": arms = [dict(a_, col=PAL["pyjama_blue"], shade=_sh(PAL["pyjama_blue"], .35), quilt=False, cuff=None) for a_ in arms]
    def hf(p_, x, y):
        if not head: return {}
        return max_head(p_, x, y, r, yaw, pitch, spec, L, rd, look, hood, ink, rim)
    def front(p_, bm):
        X = lambda u: _yx(hx, r, yaw, u)
        sg = 1 if yaw >= 0 else -1
        qclip = bm
        if not _front(yaw): return
        if look in ("warm", "feet", "pyjamas"):
            under = {"warm": PAL["max_hoodie"], "feet": PAL["navy_shirt"], "pyjamas": PAL["pyjama_blue"]}[look]
            u0, u1 = (-.42, .5) if look != "pyjamas" else (-.62, .7)
            panel = _bell(hx, hy, r, yaw, u0, u1, .78, bottom + .5, bottom)
            m = form(p_, panel, under, light=L, shade=_sh(under, .4), core=.1, grad=.8, rim=None, ink=0, R=r * .8, clip=bm)
            pm = m.full() * bm
            qclip = bm * (1 - np.clip(pm * 1.2, 0, 1))
            if look == "pyjamas":
                r_ = np.random.default_rng(11)
                for _ in range(14):
                    cx, cy = r_.uniform(X(-.6), X(.6)), r_.uniform(hy + r * 1.1, min(H, hy + r * bottom))
                    for j in range(3): p_.flat(ellipse(cx + (j - 1) * r * .1, cy - (j == 1) * r * .05, r * .09, r * .07), PAL["pyjama_cloud"], alpha=.85, clip=pm)
                p_.stroke([(X(.05), hy + r * .9), (X(.05), hy + r * bottom)], ink * .4, ink * .4, _sh(PAL["pyjama_blue"], .5), clip=pm, taper=(0, 0))
                for j in range(4): p_.flat(ellipse(X(.15), hy + r * (1.5 + .9 * j), r * .05, r * .05), "#f4f6fa", clip=pm)
            elif look == "warm":
                hood_ = spline([(X(-.9), hy + r * .95), (X(-.3), hy + r * .7), (X(.4), hy + r * .7), (X(1.0), hy + r * .95), (X(.5), hy + r * 1.32), (X(-.45), hy + r * 1.3)], t=.6)
                form(p_, hood_, PAL["max_hoodie"], light=L, shade="#1e2026", core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .3, clip=bm)
                for u in (-.12, .22):
                    p_.stroke([(X(u), hy + r * 1.2), (X(u + .03), hy + r * 2.3)], r * .045, r * .045, "#b8b8bc", taper=(0, 0))
                    p_.flat(ellipse(X(u + .03), hy + r * 2.34, r * .05, r * .06), "#8a8a90")
                p_.multiply(poly([(X(-.42), hy + r * 3.3), (X(.5), hy + r * 3.3), (X(.55), hy + r * 3.5), (X(-.47), hy + r * 3.5)]), (.6, .6, .66), alpha=.7, clip=pm)
            else:   # feet: the navy shirt collar, buttons, and the lanyard with the BLANK card
                for sg2 in (-1, 1):
                    cpt = poly([(X(.04), hy + r * .85), (X(.04 + sg2 * .38), hy + r * .8), (X(.04 + sg2 * .3), hy + r * 1.3)])
                    p_.flat(cpt, mix(PAL["navy_shirt"], "#ffffff", .1), clip=bm); p_.ink(cpt, ink * .45, INK_W, clip=bm)
                for j in range(4): p_.flat(ellipse(X(.04), hy + r * (1.6 + .8 * j), r * .04, r * .04), "#5a6480", clip=pm)
                p_.stroke([(X(-.32), hy + r * .9), (X(-.05), hy + r * 2.4), (X(.38), hy + r * .9)], r * .06, r * .06, PAL["lanyard"], taper=(0, 0))
                cd = poly([(X(-.2), hy + r * 2.4), (X(.12), hy + r * 2.4), (X(.12), hy + r * 2.95), (X(-.2), hy + r * 2.95)])
                form(p_, cd, PAL["card_blank"], light=L, shade="#9aa0aa", core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .1)
            # the open jacket's front edges, its stand collar and the quilting
            for u in (u0, u1):
                e = [(X(u), hy + r * .82), (X(u * (1.15 if bottom > 5.5 else 1.0)), hy + r * bottom)]
                p_.stroke(e, ink * .9, ink * .9, INK_W, clip=bm, taper=(0, 0))
                p_.stroke([(X(u + (.08 if u < 0 else -.08)), hy + r * .9), (X(u + (.1 if u < 0 else -.1)), hy + r * bottom)], r * .09, r * .09, mix(coral, "#1a1018", .35), alpha=.5, clip=bm, blur=2)
        else:      # worn: zipped to the chin
            p_.stroke([(X(.05), hy + r * .8), (X(.06), hy + r * bottom)], ink * .6, ink * .6, INK_W, clip=bm, taper=(0, 0))
            p_.stroke([(X(.12), hy + r * .8), (X(.13), hy + r * bottom)], r * .05, r * .05, "#c8c4c8", alpha=.5, clip=bm, taper=(0, 0))
            col_ = spline([(X(-.75), hy + r * .7), (X(.05), hy + r * .95), (X(.85), hy + r * .7), (X(.8), hy + r * 1.05), (X(.05), hy + r * 1.25), (X(-.7), hy + r * 1.05)], t=.6)
            form(p_, col_, coral, light=L, shade=coral_sh, core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .2, clip=bm)
            r_ = np.random.default_rng(2)
            for _ in range(6):
                p_.multiply(ellipse(r_.uniform(X(-1), X(1)), r_.uniform(hy + r * 1.6, hy + r * 4.5), r * r_.uniform(.12, .25), r * r_.uniform(.06, .1), rot=r_.uniform(0, 180)), (.75, .7, .72), alpha=.6, clip=bm, blur=2)
            if duffel is not False:
                st_ = [(X(-1.1), hy + r * 1.0), (X(.2), hy + r * 2.4), (X(1.25), hy + r * 3.9)]
                form(p_, D.taper_poly(st_, r * .28, r * .28, (0, 0)), PAL["duffel"], light=L, shade=_sh(PAL["duffel"], .5), core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .1, clip=bm)
        quilt_rows = np.arange(1.7, bottom, .85)
        for yq in quilt_rows:
            y0 = hy + r * yq
            p_.stroke([(X(-1.8), y0 + r * .05), (X(-.9), y0 + r * .14), (X(.1), y0 + r * .17), (X(1.0), y0 + r * .14), (X(1.9), y0 + r * .05)], r * .035, r * .035,
                      mix(coral_sh, "#1a1018", .3), alpha=.65, clip=qclip, taper=(0, 0))
            p_.add(poly([(X(-1.8), y0 - r * .25), (X(1.9), y0 - r * .25), (X(1.9), y0 - r * .05), (X(-1.8), y0 - r * .05)]), "#ffd8c8", alpha=.13, blur=r * .08, clip=qclip)
        if snow > 0:
            sh_ = _anchors(hx, hy, r, yaw)
            snow_cap(p_, [sh_["left"], ((sh_["left"][0] + hx) / 2, sh_["left"][1] - r * .25), ((sh_["right"][0] + hx) / 2, sh_["right"][1] - r * .25), sh_["right"]], r * 1.4, snow, seed=3)
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    hunch = hunch if hunch is not None else (.18 if look == "worn" else 0.0)
    out = person(p, hx, hy, r, yaw, pitch, L, rd, hf, coral, coral_sh, arms=arms, bottom=bottom, w=1.06, hunch=hunch, shrug=-.15 if look == "worn" else 0.0,
                 lean=lean, ink=ink, rim=rim, legs_pose=legs, leg_col=PAL["max_jeans"] if look != "pyjamas" else PAL["pyjama_blue"], ground=ground,
                 feet=feet, back_fn=hooks.get("back_fn"), front_fn=front, seed=21, step=step)
    if keyring: keyring(p)
    out["mask"] = p.a.copy()
    return out


# ====================================================================== THEO
def theo_head(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), snow=0.0, ink=13, rim=RIM):
    """Theo's head: white ball, SMALL CALM EYES, STRAIGHT LEVEL BROWS, a small closed smile at most; short dark hair showing under the
    DARK FOREST-GREEN KNIT BEANIE (always on); snow 0..1 on the beanie"""
    base = dict(mouth="flat", brows="calm", lid=.22, eye_k=.82, brow_w=1.25); base.update(spec or {}); sp = HSPEC(**base)
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
    fn = lambda lon, lat: D.smoothstep(-1.5, 1.5, lat - np.where(np.abs(lon) < 60, 26, np.where(np.abs(lon) < 105, 8, -40)))
    paint_hair(p, hx, hy, r, yaw, pitch, PAL["theo_hair"], fn, L, rim=rim, rim_dir=rd, ink=ink, vol=1.03, locks=3, seed=12)
    beanie(p, hx, hy, r, yaw, pitch, PAL["beanie"], L, rim=rim, rim_dir=rd, ink=ink, cuff_lo=24, cuff_hi=44, seed=3)
    draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    if snow > 0:
        pts = [on_ball(hx, hy, r * 1.1, lo, 72 + 8 * math.cos(math.radians(lo)), yaw, pitch) for lo in range(-80, 81, 32)]
        snow_cap(p, [q[:2] for q in pts if q[2] > -.3], r * 1.3, snow, seed=7)
    return dict(spec=sp)

def carabiner(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, keys=True, swing=0.0, cord=True):
    """THEO'S STEEL CARABINER on his belt loop: a D-shaped steel clip (gate line) holding his own key on a short loop of the SAME
    tan-and-green rope cord (key_loop). (x, y) = the top of the clip; s = its height in px. swing: the key loop's angle (deg)."""
    sh = spline([(x - s * .22, y), (x + s * .2, y - s * .02), (x + s * .3, y + s * .4), (x + s * .12, y + s * .95), (x - s * .2, y + s * .98), (x - s * .32, y + s * .5)], t=.8)
    ring = D.path_diff(sh, spline([(x - s * .12, y + s * .12), (x + s * .12, y + s * .1), (x + s * .17, y + s * .42), (x + s * .05, y + s * .84), (x - s * .12, y + s * .86), (x - s * .2, y + s * .5)], t=.8))
    form(p, ring, PAL["carabiner"], light=L, shade="#6a7078", core=.2, grad=.8, rim=rim, rim_dir=rd, rim_px=2, ink=ink, R=s * .06, spec=(.5, 30),
         env=("#e8f0f8", "#9aa4b0", "#4a5058"))
    p.stroke([(x - s * .14, y + s * .14), (x - s * .22, y + s * .55)], max(1.5, s * .03), max(1.5, s * .03), "#4a5058", taper=(0, 0))
    if keys:
        key_loop(p, x + s * .02, y + s * .92, s * 1.25, swing, L, rd, ink=ink, rim=rim)

def theo(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", arms=(), winter=False, snow=0.0,
         knot=False, bottom=None, ink=13, rim=RIM, head=True, legs=None, ground=None, holds=None, carab=None, knot_kw=None, lean=0.0, hunch=0.0,
         **hooks):
    """THEO, chest-up by default. About 30, medium height, STURDY and SQUARE (a wider, straighter body), always planted; small calm eyes,
    straight level brows; DARK FOREST-GREEN KNIT BEANIE (always on); a plain FOREST-GREEN crewneck sweater (his colour), dark jeans, worn
    brown work boots. winter=True: a plain grey canvas jacket open over the sweater; snow 0..1 on the beanie and shoulders.
    knot=True: the rope's end tied round his waist in a big knot (knot(), from the payoff only; knot_kw passes cinched= etc.).
    carab=(x, y, s[, swing]): his steel carabiner + his own key on the rope-cord loop at that spot (default: at the belt when legs are drawn
    or the waist is in frame). pose / arms / holds as max_hero. Returns anchors as max_hero (+ waist)."""
    bottom = bottom if bottom is not None else (4.0 if legs else 6.5)
    top, top_sh = (PAL["canvas_grey"], _sh(PAL["canvas_grey"], .42)) if winter else (PAL["theo_green"], PAL["theo_green_sh"])
    if not arms:
        hn, hf_ = (holds or (None, None)) if isinstance(holds, (tuple, list)) else (holds, None)
        arms = pose_arms(pose, hx, hy, r, yaw, hold=hn, hold2=hf_)
    arms = [dict(a_, cuff=a_.get("cuff", PAL["theo_green"] if not winter else None)) for a_ in arms]
    def hf(p_, x, y):
        if not head: return {}
        return theo_head(p_, x, y, r, yaw, pitch, spec, L, rd, snow, ink, rim)
    waist = hy + r * 3.85
    def front(p_, bm):
        X = lambda u: _yx(hx, r, yaw, u)
        if _front(yaw):
            if winter:
                panel = _bell(hx, hy, r, yaw, -.48, .56, .8, bottom + .5, bottom)
                m = form(p_, panel, PAL["theo_green"], light=L, shade=PAL["theo_green_sh"], core=.1, grad=.8, ink=0, R=r * .8, clip=bm)
                pm = m.full() * bm
                knit(p_, pm, (int(X(-.6)), int(hy + r), int(X(.7)), int(min(H, hy + r * bottom))), "#10200e", step=int(max(10, r * .13)), a=.2)
                for u in (-.48, .56):
                    p_.stroke([(X(u), hy + r * .82), (X(u * (1.15 if bottom > 5.5 else 1)), hy + r * bottom)], ink * .9, ink * .9, INK_W, clip=bm, taper=(0, 0))
                for sg2 in (-1, 1):   # canvas jacket collar
                    cpt = poly([(X(sg2 * .3), hy + r * .72), (X(sg2 * 1.0), hy + r * .8), (X(sg2 * .55), hy + r * 1.5)])
                    form(p_, cpt, mix(PAL["canvas_grey"], "#ffffff", .06), light=L, shade=_sh(PAL["canvas_grey"], .4), core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .15, clip=bm)
                for yq in (2.1, 3.3):   # chest pockets / seams
                    p_.stroke([(X(-1.3), hy + r * yq), (X(-.65), hy + r * (yq + .03))], ink * .4, ink * .4, mix(PAL["canvas_grey"], "#2a2a30", .5), alpha=.7, clip=bm, taper=(0, 0))
            else:
                knit(p_, bm, (int(hx - 3 * r), int(hy + r), int(hx + 3 * r), int(min(H, hy + r * bottom))), "#10200e", step=int(max(10, r * .13)), a=.2)
                p_.multiply(poly([(X(-1.9), hy + r * 3.55), (X(1.9), hy + r * 3.55), (X(1.9), hy + r * 3.85), (X(-1.9), hy + r * 3.85)]), (.7, .72, .72), alpha=.6, clip=bm, blur=2)
            neck = spline([(X(-.62), hy + r * .78), (X(.05), hy + r * 1.02), (X(.7), hy + r * .78), (X(.66), hy + r * .98), (X(.05), hy + r * 1.24), (X(-.58), hy + r * .98)], t=.6)
            form(p_, neck, mix(PAL["theo_green"], "#000000", .1), light=L, shade=PAL["theo_green_sh"], core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .15, clip=bm)
            for u in np.arange(-.55, .7, .1):
                p_.stroke([(X(u), hy + r * (.85 + .2 * (1 - abs(u) / .7))), (X(u), hy + r * (1.05 + .2 * (1 - abs(u) / .7)))], max(1.5, r * .02), max(1.5, r * .02), "#10200e", alpha=.35, clip=bm, taper=(0, 0))
        if snow > 0:
            sh_ = _anchors(hx, hy, r * 1.08, yaw)
            snow_cap(p_, [sh_["left"], ((sh_["left"][0] + hx) / 2, sh_["left"][1] - r * .25), ((sh_["right"][0] + hx) / 2, sh_["right"][1] - r * .25), sh_["right"]], r * 1.4, snow, seed=9)
        if knot:
            kk = dict(knot_kw or {})
            _knot_fn(p_, kk.pop("x", X(.05)), kk.pop("y", waist), kk.pop("w", r * 3.4), L, rd, **kk)
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    out = person(p, hx, hy, r, yaw, pitch, L, rd, hf, top, top_sh, arms=arms, bottom=bottom, w=1.12, hunch=hunch, lean=lean, ink=ink, rim=rim,
                 legs_pose=legs, leg_col=PAL["theo_jeans"], ground=ground, feet="boot", back_fn=hooks.get("back_fn"), front_fn=front, seed=31,
                 spread=.15, flare=.3 if bottom > 5.5 else 0.0)
    cb = carab
    if cb is None and (legs or waist + r * 1.2 < H) and not knot and bottom >= 4.0:
        cb = (_yx(hx, r, yaw, -.95 if yaw >= 0 else 1.0), waist - r * .05, r * .7)
    if cb: carabiner(p, cb[0], cb[1], cb[2], L, rd, ink=ink * .7, rim=rim, swing=cb[3] if len(cb) > 3 else 0.0)
    out["waist"] = (_yx(hx, r, yaw, .05), waist)
    out["mask"] = p.a.copy()
    return out


# ====================================================================== THE SIX (one colour mark + one excuse prop each, constant)
SIX = dict(
    gym=dict(top=("gym_hoodie", "#5e6066"), hair=("#2a201c", "buzz"), skin_arms=True, w=1.22, legs="#3a3e48"),
    selfie=dict(top=("selfie_puffer", "#8a74a8"), hair=("#3a2420", "long"), w=.98, legs="#2e3040"),
    suit=dict(top=("suit_navy", "#141c30"), hair=("#2a201c", "side"), w=1.02, legs="#26324e"),
    boba=dict(top=("boba_cardigan", "#a8957a"), hair=("#4a3424", "messy"), w=1.1, legs="#4a4a44"),
    gamer=dict(top=("gamer_purple", "#3e2a66"), hair=("#1e1a24", "bob"), w=.98, legs="#2a2a34"),
    beats=dict(top=("beats_sequin", "#868a98"), hair=("#2a1c18", "puff"), w=1.0, legs="#22222a"),
)

def six_head(kind, p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), ink=13, rim=RIM, hat=False, phones_on=False):
    """the head of one of the six with its hair and its head mark (sweatband, bucket hat, earbud, glasses, headset; BEATS' headphones
    over the ears when phones_on). hat=True: the party hat in its party colour on top."""
    d = SIX[kind]; hc, style = d["hair"]
    base = dict(mouth="smile", lid=.1); base.update(spec or {}); sp = HSPEC(**base)
    if style == "puff":
        hair_back(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, kind="puff")
    head(p, hx, hy, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=sp, face=False)
    if style == "buzz": short_hair(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, hl=38, vol=1.02, locks=0, seed=1)
    elif style == "side": short_hair(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, hl=36, vol=1.06, locks=5, seed=2, quiff=(-25, 46))
    elif style == "messy":
        short_hair(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, hl=34, vol=1.09, locks=9, seed=8, quiff=(15, 50))
        bun = on_ball(hx, hy, r * 1.1, -10, 80, yaw, pitch)
        form(p, ellipse(bun[0], bun[1] - r * .12, r * .26, r * .2), hc, light=L, shade=_sh(hc, .5), core=.15, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .8, R=r * .15)
    elif style == "long": bob_hair(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, seed=3, fringe=34, length=-60)
    elif style == "bob": bob_hair(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, seed=4, fringe=24, length=-40)
    elif style == "puff": short_hair(p, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, hl=40, vol=1.06, locks=6, seed=5)
    if kind == "gym": sweatband(p, hx, hy, r, yaw, pitch, PAL["gym_band"], L, rd, ink, rim)
    if kind == "selfie" and not hat: bucket_hat(p, hx, hy, r, yaw, pitch, PAL["selfie_hat"], L, rd, ink, rim)
    draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    if kind == "suit": earbud(p, hx, hy, r, yaw, pitch, side=1 if yaw >= 0 else -1)
    if kind == "boba": round_glasses(p, hx, hy, r, yaw, pitch)
    if kind == "gamer": headset(p, hx, hy, r, yaw, pitch, L, rd, ink, rim)
    if kind == "beats" and phones_on: over_ear_phones(p, 0, 0, r, L, rd, ink, rim, on_head=(hx, hy, r), yaw=yaw, pitch=pitch)
    if hat: party_hat(p, hx, hy, r, yaw, pitch, PAL[FRIEND_MARKS[kind]["hat"]], L, rd, ink, rim)
    return dict(spec=sp)

def friend(kind, p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", arms=(), hat=False, prop=True,
           bottom=None, ink=13, rim=RIM, head=True, legs=None, ground=None, holds=None, phones_on=False, step=0.0, lean=0.0, hunch=0.0, **hooks):
    """one of THE SIX, kind in FRIENDS (also the rope order and the release order). Each has ONE colour mark and ONE excuse prop
    (FRIEND_MARKS), the same in every shot; selfish, never cruel.
      gym     CYAN SWEATBAND, grey sleeveless hoodie, big bare arms; prop: the huge SHAKER on a shoulder strap (at the hip)
      selfie  LIME BUCKET HAT, lilac cropped puffer, long dark hair; prop: the phone in a sparkly case with a clip-on RING LIGHT (hand)
      suit    WHITE EARBUD, navy suit, white shirt, dark tie, neat side part; prop: the glowing SMARTWATCH (on the near wrist)
      boba    ROUND TINTED GLASSES, oversized oatmeal cardigan, messy curls; prop: the BUBBLE TEA with a fat straw (hand)
      gamer   HEADSET with a mic arm, purple hoodie, black bob; prop: the handheld CONSOLE on a lanyard round the neck
      beats   BIG WHITE OVER-EAR HEADPHONES round the neck (phones_on=True: over the ears), silver sequin bomber, a high puff bun
    prop=True draws the excuse prop in its home place (shaker at the hip, console on its lanyard, watch on the wrist, headphones at the
    neck); the hand-held props (selfie's phone, boba's tea) go in a hand: pass holds=(prop_hold('ringlight'), None) or draw them yourself
    with prop(). hat=True: the party hat. Returns anchors as max_hero."""
    if kind not in SIX: raise KeyError("friend: kind %r not in %s" % (kind, FRIENDS))
    d = SIX[kind]; top = PAL[d["top"][0]]; top_sh = d["top"][1]
    bottom = bottom if bottom is not None else (4.0 if legs else 6.5)
    if not arms:
        hn, hf_ = (holds or (None, None)) if isinstance(holds, (tuple, list)) else (holds, None)
        arms = pose_arms(pose, hx, hy, r, yaw, hold=hn, hold2=hf_)
    arms = [dict(a_) for a_ in arms]
    for i, a_ in enumerate(arms):
        if kind == "gym": a_.setdefault("bare_from", .06); a_.setdefault("w", r * .4)
        if kind == "selfie": a_.setdefault("quilt", True); a_.setdefault("cuff", _sh(top, .2))
        if kind == "suit":
            a_.setdefault("cuff", "#eef0f4")
            if i == 0 and prop:
                prev = a_.get("hand_under")
                def wu(p_, hand, prev=prev, hr=a_.get("hr", r * .3)):
                    smartwatch(p_, hand[0], hand[1] - hr * .95, hr, L, rd, glow=1.0)
                    if prev: prev(p_, hand)
                a_["hand_under"] = wu
        if kind == "boba": a_.setdefault("wide", 1.25); a_.setdefault("cuff", _sh(top, .15))
        if kind == "gamer": a_.setdefault("cuff", _sh(top, .2))
        if kind == "beats": a_.setdefault("cuff", "#3a3a44")
    def hf(p_, x, y):
        if not head: return {}
        return six_head(kind, p_, x, y, r, yaw, pitch, spec, L, rd, ink, rim, hat=hat, phones_on=phones_on)
    def back(p_):
        hc, style = d["hair"]
        if style in ("long", "bob") and head:     # long hair hangs BEHIND the body: the torso covers its middle
            hair_back(p_, hx, hy, r, yaw, pitch, hc, L, rd, ink, rim, kind=style)
        if hooks.get("back_fn"): hooks["back_fn"](p_)
    def front(p_, bm):
        X = lambda u: _yx(hx, r, yaw, u)
        fr = _front(yaw)
        if kind == "gym":
            if fr:
                for sg in (-1, 1):   # sleeveless: the arm holes, the hood bunched, pocket
                    p_.stroke([(X(sg * 1.3), hy + r * .9), (X(sg * 1.05), hy + r * 1.6), (X(sg * 1.35), hy + r * 2.2)], ink * .7, ink * .7, INK_W, clip=bm, taper=(0, 0))
                hood_ = spline([(X(-.85), hy + r * .9), (X(.05), hy + r * .7), (X(.9), hy + r * .9), (X(.5), hy + r * 1.3), (X(-.4), hy + r * 1.3)], t=.6)
                form(p_, hood_, top, light=L, shade=top_sh, core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .3, clip=bm)
                pk = poly([(X(-.75), hy + r * 3.3), (X(.85), hy + r * 3.3), (X(1.0), hy + r * 4.1), (X(-.9), hy + r * 4.1)])
                p_.multiply(pk, (.85, .85, .9), alpha=.8, clip=bm); p_.ink(pk, ink * .4, INK_W, clip=bm)
            if prop:
                st_ = [(X(-1.05), hy + r * .9), (X(.3), hy + r * 2.6), (X(1.25), hy + r * 3.6)]
                p_.stroke(st_, r * .14, r * .14, "#2a2a30", clip=bm, taper=(0, 0))
                shaker(p_, X(1.5), hy + r * 3.9, r * 1.5, -12, L, rd, ink=ink, rim=rim)
        elif kind == "selfie":
            if fr:
                p_.stroke([(X(.05), hy + r * .8), (X(.05), hy + r * bottom)], ink * .5, ink * .5, INK_W, clip=bm, taper=(0, 0))
            for yq in np.arange(1.6, min(bottom, 3.6), .65):
                y0 = hy + r * yq
                p_.stroke([(X(-1.9), y0), (X(0), y0 + r * .14), (X(1.9), y0)], r * .04, r * .04, mix(top_sh, "#1a1018", .3), alpha=.7, clip=bm, taper=(0, 0))
                p_.add(poly([(X(-1.9), y0 - r * .3), (X(1.9), y0 - r * .3), (X(1.9), y0 - r * .1), (X(-1.9), y0 - r * .1)]), "#ffffff", alpha=.12, blur=r * .08, clip=bm)
            if bottom > 3.7:   # the cropped puffer ends: a dark top under it
                crop = poly([(X(-3), hy + r * 3.7), (X(3), hy + r * 3.7), (X(3), hy + r * 12), (X(-3), hy + r * 12)])
                form(p_, crop, "#2e2a3a", light=L, shade="#16141e", core=.1, rim=rim, rim_dir=rd, rim_px=6, ink=0, R=r, clip=bm)
                p_.stroke([(X(-2), hy + r * 3.7), (X(2), hy + r * 3.75)], ink * .7, ink * .7, INK_W, clip=bm, taper=(0, 0))
        elif kind == "suit" and fr:
            sh_ = poly([(X(-.45), hy + r * .8), (X(.5), hy + r * .8), (X(.08), hy + r * 2.7)])
            p_.flat(sh_, "#eef0f4", clip=bm); p_.ink(sh_, ink * .4, INK_W, clip=bm)
            tie = poly([(X(-.06), hy + r * .95), (X(.18), hy + r * .95), (X(.22), hy + r * 2.4), (X(.06), hy + r * 2.65), (X(-.1), hy + r * 2.4)])
            form(p_, tie, "#2a2a3a", light=L, shade="#121218", core=.12, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .5, R=r * .1, clip=bm)
            for sg in (-1, 1):
                lap = poly([(X(.06 + sg * .5), hy + r * .8), (X(.06 + sg * .95), hy + r * 1.1), (X(.06 + sg * .55), hy + r * 1.7), (X(.06 + sg * .1), hy + r * 2.75)])
                form(p_, lap, mix(top, "#ffffff", .04), light=L, shade=top_sh, core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .2, clip=bm)
            for j in range(2): p_.flat(ellipse(X(.2), hy + r * (3.2 + .8 * j), r * .055, r * .055), "#0e1220", clip=bm)
        elif kind == "boba":
            if fr:
                for sg in (-1, 1):
                    e = [(X(.05 + sg * .45), hy + r * .85), (X(.05 + sg * .3), hy + r * 2.2), (X(.05 + sg * .45), hy + r * bottom)]
                    p_.stroke(e, r * .22, r * .22, mix(top, "#ffffff", .1), clip=bm, taper=(0, 0))
                    p_.stroke(e, ink * .5, ink * .5, INK_W, clip=bm, taper=(0, 0))
                inner = _bell(hx, hy, r, yaw, -.3, .38, .9, bottom + .5, bottom)
                p_.flat(inner, "#6a7a66", clip=bm)
                for j in range(3): p_.flat(ellipse(X(.4), hy + r * (2.4 + .8 * j), r * .06, r * .06), "#7a6a50", clip=bm)
            knit(p_, bm, (int(hx - 3 * r), int(hy + r), int(hx + 3 * r), int(min(H, hy + r * bottom))), "#5a4a3a", step=int(max(10, r * .14)), a=.22)
        elif kind == "gamer":
            if fr:
                hood_ = spline([(X(-.95), hy + r * .95), (X(-.3), hy + r * .7), (X(.4), hy + r * .7), (X(1.0), hy + r * .95), (X(.5), hy + r * 1.3), (X(-.45), hy + r * 1.3)], t=.6)
                form(p_, hood_, top, light=L, shade=top_sh, core=.12, rim=rim, rim_dir=rd, rim_px=4, ink=ink * .7, R=r * .3, clip=bm)
                pk = poly([(X(-.8), hy + r * 3.4), (X(.9), hy + r * 3.4), (X(1.05), hy + r * 4.3), (X(-.95), hy + r * 4.3)])
                p_.multiply(pk, (.8, .8, .88), alpha=.8, clip=bm); p_.ink(pk, ink * .4, INK_W, clip=bm)
            if prop:
                p_.stroke([(X(-.5), hy + r * .95), (X(.05), hy + r * 2.6), (X(.6), hy + r * .95)], r * .045, r * .045, "#1a1a20", clip=bm, taper=(0, 0))
                console(p_, X(.05), hy + r * 2.95, r * 1.2, 0, L, rd, ink=ink, rim=rim)
        elif kind == "beats":
            r_ = np.random.default_rng(6)
            for _ in range(70):
                x, y = r_.uniform(hx - 2.6 * r, hx + 2.6 * r), r_.uniform(hy + r, min(H, hy + r * bottom))
                p_.flat(ellipse(x, y, r * .045, r * .045), "#ffffff" if r_.random() < .5 else "#6a6e7a", alpha=.55, clip=bm)
            if fr:
                p_.stroke([(X(.05), hy + r * .8), (X(.05), hy + r * bottom)], ink * .5, ink * .5, INK_W, clip=bm, taper=(0, 0))
                rib = spline([(X(-.75), hy + r * .75), (X(.05), hy + r * 1.0), (X(.85), hy + r * .75), (X(.8), hy + r * 1.0), (X(.05), hy + r * 1.22), (X(-.7), hy + r * 1.0)], t=.6)
                form(p_, rib, "#3a3a44", light=L, shade="#1a1a20", core=.12, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, R=r * .15, clip=bm)
            if prop and not phones_on: over_ear_phones(p_, X(.05), hy + r * .95, r, L, rd, ink, rim)
        if hooks.get("front_fn"): hooks["front_fn"](p_, bm)
    out = person(p, hx, hy, r, yaw, pitch, L, rd, hf, top, top_sh, arms=arms, bottom=bottom, w=d["w"], hunch=hunch, lean=lean, ink=ink, rim=rim,
                 legs_pose=legs, leg_col=d["legs"], ground=ground, feet={"suit": "shoe", "beats": "heel"}.get(kind, "trainer"), back_fn=back,
                 front_fn=front, seed=40 + FRIENDS.index(kind), step=step)
    out["mask"] = p.a.copy()
    return out


# ====================================================================== THE ROPE (the running device)
def _rope_frame(pts, n):
    s = D.sample_spline(pts, n)
    return [(x, y, tx, ty) for x, y, tx, ty in s]

TUFT_AT = (.16, .3, .44, .58, .72, .86)      # default places of the six fray tufts along a rope path (FRIENDS order, from the start)

def rope(p, path_pts, w, L=(-.4, -.5, .75), rd=(1, -.3), state=None, held=(), w1=None, tufts=None, end=None, shadow=None, ink=None,
         rim=RIM, seed=0, tuft_px=54, twist=1.0, sag=None, spider=True, **hooks):
    """THE ROPE: a thick three-strand hemp rope in NATURAL TAN with ONE FOREST-GREEN TRACER STRAND, a thick warm-ink outline and a round
    shaded body, along path_pts (a spline through the points, start -> end). w = its width in px at the start, w1 at the end (perspective;
    default w). Keep w >= ROPE_MIN_PX (27) where it passes Max; the green strand is ~.55 w wide (>= GREEN_STRAND_MIN_PX from w >= 12).
    state = rope_state(frays, cobwebs, slack, snow, knot): frays 0..6 = FAT FRAY TUFTS (bursts of loose fibres, tuft_px+ long, a short ink
    tick each) at tufts (fractions along the path, default TUFT_AT, the first `frays` of them in FRIENDS order); cobwebs strings sagging
    webs between the drawn tufts and a small web on each, one small spider on GYM's tuft (spider=False hides it); snow 0..1 sits on top.
    slack only adds the contact shadow on the ground (lay the path in S-curves yourself); shadow=(dx, dy, alpha) for any rope on the ground.
    end='fray': the rope's own end as a frayed brush. held: [(x, y)] grips (a pressed shadow ring; draw the ball hands over it).
    Returns anchors: pts [(x, y, tx, ty)], tufts [(x, y)], at(u) -> (x, y), width(u)."""
    st = state or rope_state()
    w1 = w if w1 is None else w1
    Ln = 0.0
    for a_, b_ in zip(path_pts, path_pts[1:]): Ln += math.hypot(b_[0] - a_[0], b_[1] - a_[1])
    n = int(max(20, min(900, Ln / max(2.0, min(w, w1) * .25))))
    S = _rope_frame(path_pts, n)
    ink = ink if ink is not None else max(3.0, min(16.0, (w + w1) * .5 * .2))
    wid = lambda u: w + (w1 - w) * u
    if shadow:
        dx, dy, al = shadow
        sh_ = D.taper_poly([(x + dx, y + dy) for x, y, _, _ in S], w * 1.1, w1 * 1.1, taper=(0, 0), n=max(60, n // 2))
        p.multiply(sh_, (.42, .4, .36), alpha=al, blur=max(2, (w + w1) * .25))
    body = D.taper_poly([(x, y) for x, y, _, _ in S], w, w1, taper=(0, 0), n=max(60, n))
    m = form(p, body, PAL["rope_tan"], light=L, shade=PAL["rope_tan_sh"], core=.05, grad=.8, rim=rim, rim_dir=rd, rim_px=max(2, w * .12),
             ink=ink, ink_col=INK_W, R=max(2, (w + w1) * .25), bounce="#8a7a6a", bounce_k=.3)
    bm = m.full()
    # the three strands: diagonal bands, every third one green
    acc = 0.0; i = 0; seg = []
    pos = [0.0]
    for k in range(1, len(S)): pos.append(pos[-1] + math.hypot(S[k][0] - S[k - 1][0], S[k][1] - S[k - 1][1]))
    tot = pos[-1] if pos[-1] > 0 else 1.0
    def at_len(d):
        j = int(np.searchsorted(pos, d)); j = min(max(j, 1), len(S) - 1)
        t = (d - pos[j - 1]) / max(1e-6, pos[j] - pos[j - 1])
        x = S[j - 1][0] + (S[j][0] - S[j - 1][0]) * t; y = S[j - 1][1] + (S[j][1] - S[j - 1][1]) * t
        tx, ty = S[j][2], S[j][3]
        return x, y, tx, ty, d / tot
    green_k = np.array(D.C(PAL["rope_green"]), np.float32) / np.array(D.C(PAL["rope_tan"]), np.float32)
    d = 0.0
    while d < tot:
        x0, y0, tx, ty, u = at_len(d); ww = wid(u); pitch = max(3.0, ww * .5 * twist)
        x1, y1, tx1, ty1, _ = at_len(min(tot, d + pitch))
        sk = ww * .75
        nx, ny = -ty, tx; nx1, ny1 = -ty1, tx1
        hw = ww * .5
        quad = [(x0 - nx * hw, y0 - ny * hw), (x1 - nx1 * hw, y1 - ny1 * hw), (x1 + tx1 * sk + nx1 * hw, y1 + ty1 * sk + ny1 * hw), (x0 + tx * sk + nx * hw, y0 + ty * sk + ny * hw)]
        if i % 3 == 0:
            p.multiply(poly(quad), tuple(np.clip(green_k * 1.05, 0, 1)), alpha=1.0, clip=bm)
        elif i % 3 == 1:
            p.add(poly(quad), "#fff2d8", alpha=.13, clip=bm)
        if ww > 5:
            e0, e1 = quad[1], quad[2]          # the trailing edge of this strand: a groove shadow, then the next strand's lit crown
            p.stroke([e0, e1], max(1.5, ww * .2), max(1.5, ww * .2), (.42, .3, .22), alpha=.38, clip=bm, taper=(.25, .25), blur=max(.6, ww * .06))
            p.stroke([quad[0], quad[3]], max(1.0, ww * .08), max(1.0, ww * .08), mix(PAL["rope_tan_sh"], "#2a1a10", .35), alpha=.8, clip=bm, taper=(.2, .2))
            cx_, cy_ = (quad[0][0] + quad[2][0]) / 2, (quad[0][1] + quad[2][1]) / 2
            p.add(ellipse(cx_ - L[0] * ww * .12, cy_ - abs(L[1]) * ww * .12, ww * .22, ww * .12, rot=math.degrees(math.atan2(quad[3][1] - quad[0][1], quad[3][0] - quad[0][0]))),
                  "#fff4dc", alpha=.3, clip=bm, blur=max(.5, ww * .05))
        d += pitch; i += 1
    # the dome again over the strands (round), a highlight streak, the outline on top
    lx, ly = L[0], L[1]; ln_ = math.hypot(lx, ly) + 1e-6
    hl = [(x - (-ty) * wid(k / (len(S) - 1)) * .22 * (lx / ln_ * -ty + ly / ln_ * tx), y - tx * wid(k / (len(S) - 1)) * .22 * (lx / ln_ * -ty + ly / ln_ * tx)) for k, (x, y, tx, ty) in enumerate(S)]
    p.stroke(hl, max(1.0, w * .12), max(1.0, w1 * .12), "#fff0d0", alpha=.35, clip=bm, taper=(.05, .05), blur=max(.5, w * .04))
    p.ink(body, ink, INK_W)
    for hx_, hy_ in held:
        p.multiply(ellipse(hx_, hy_, w * 1.1, w * .7), (.6, .52, .5), alpha=.6, blur=w * .2, clip=bm)
    out_tufts = []
    tus = list(tufts if tufts is not None else TUFT_AT)
    r_ = np.random.default_rng(seed + 17)
    for j in range(min(st["frays"], len(tus))):
        x, y, tx, ty, u = at_len(tus[j] * tot); ww = wid(u)
        out_tufts.append((x, y))
        fray_tuft(p, x, y, tx, ty, ww, seed=seed + j, px=tuft_px * max(.62, min(1.3, ww / 27.0)), ink=ink)
    cw = 3 if st["cobwebs"] is True else int(st["cobwebs"] or 0)
    if cw and len(out_tufts) >= 1:
        for j, (x, y) in enumerate(out_tufts[:2] if cw == 1 else out_tufts):
            ww = wid(tus[j])
            web(p, x, y - ww * .9, max(14, ww * 1.6), seed=seed + j)
            if cw >= 3 and j + 1 < len(out_tufts):
                x2, y2 = out_tufts[j + 1]; ww2 = wid(tus[j + 1])
                for k in range(3):
                    off = ww * (1.0 + .6 * k); sagk = (25 + 18 * k) * max(.3, ww / 27)
                    p.stroke([(x, y - off), ((x + x2) / 2, (y + y2) / 2 - (off + ww2 * (1 + .6 * k)) / 2 + sagk), (x2, y2 - ww2 * (1.0 + .6 * k))],
                             max(1.0, ww * .06), max(1.0, ww2 * .06), PAL["cobweb"], alpha=.75 - .15 * k, taper=(.05, .05))
        if spider and out_tufts and cw >= 2:
            x, y = out_tufts[0]; ww = wid(tus[0]); s_ = max(5, ww * .35)
            sx, sy = x + ww * .4, y - ww * 1.25
            p.stroke([(sx, sy - s_ * 3), (sx, sy)], max(1, s_ * .08), max(1, s_ * .08), PAL["cobweb"], alpha=.8, taper=(0, 0))
            for sg in (-1, 1):
                for k in range(4):
                    a0 = math.radians(-50 + k * 33)
                    p.stroke([(sx, sy), (sx + sg * s_ * 1.2 * math.cos(a0), sy - s_ * .5 + s_ * .9 * math.sin(a0)), (sx + sg * s_ * 1.9 * math.cos(a0), sy + s_ * .6 * math.sin(a0) + s_ * .4)],
                             max(1, s_ * .14), max(1, s_ * .1), "#2a2026", taper=(0, .3))
            p.flat(ellipse(sx, sy, s_ * .7, s_ * .55), "#2a2026"); p.flat(ellipse(sx, sy - s_ * .55, s_ * .4, s_ * .35), "#2a2026")
            p.flat(ellipse(sx - s_ * .2, sy - s_ * .2, s_ * .18, s_ * .12), "#8a7a80", alpha=.8)
    if st["snow"] > 0:
        d = 0.0; k = 0
        while d < tot:
            x, y, tx, ty, u = at_len(d); ww = wid(u)
            if (k * 7919 % 10) / 10.0 < st["snow"]:
                nx, ny = -ty, tx
                if ny > 0: nx, ny = -nx, -ny
                cx, cy = x + nx * ww * .42, y + ny * ww * .42
                e = spline([(cx + tx * ww * a_ * .5 + nx * ww * b_ * .3, cy + ty * ww * a_ * .5 + ny * ww * b_ * .3) for a_, b_ in ((-1, 0), (-.5, .7 * r_.uniform(.6, 1.3)), (0, 1.0 * r_.uniform(.6, 1.2)), (.6, .6 * r_.uniform(.6, 1.3)), (1, 0))], t=.7)
                p.flat(e, PAL["snow"]); p.ink(e, max(1, ww * .05), "#7a8aa0", alpha=.55)
            d += max(4.0, ww * .9); k += 1
    if end == "fray":
        x, y, tx, ty = S[-1]
        rope_end(p, x, y, tx, ty, w1, seed=seed, ink=ink)
    return dict(pts=S, tufts=out_tufts, at=lambda u: at_len(u * tot)[:2], width=wid, mask=bm, length=tot)

def fray_tuft(p, x, y, tx, ty, ww, seed=0, px=40, ink=6):
    """one FAT FRAY TUFT where a friend let go: a burst of loose tan fibres both sides of the rope, the rope chewed paler there, a short ink
    tick at the base"""
    r_ = np.random.default_rng(seed + 101)
    nx, ny = -ty, tx
    p.flat(ellipse(x, y, max(ww * .9, px * .25), max(ww * .62, px * .18), rot=math.degrees(math.atan2(ty, tx))), PAL["fray"], alpha=.9, blur=1)
    for k in range(24):
        side = 1 if k % 2 else -1
        a0 = r_.uniform(-.9, .9)
        dx, dy = nx * side * math.cos(a0) + tx * math.sin(a0), ny * side * math.cos(a0) + ty * math.sin(a0)
        Lf = px * r_.uniform(.55, 1.15)
        b = (x + tx * r_.uniform(-ww * .5, ww * .5) + nx * side * ww * .3, y + ty * r_.uniform(-ww * .5, ww * .5) + ny * side * ww * .3)
        bend = r_.uniform(-.25, .25)
        pts = [b, (b[0] + dx * Lf * .5 - dy * Lf * bend, b[1] + dy * Lf * .5 + dx * Lf * bend), (b[0] + dx * Lf, b[1] + dy * Lf)]
        col = PAL["fray"] if k % 3 else mix(PAL["rope_tan"], "#ffffff", .15)
        p.stroke(pts, max(4.0, ww * .26, px * .11), 1.2, INK_W, alpha=.85, taper=(0, .7))
        p.stroke(pts, max(2.6, ww * .16, px * .07), .9, col, taper=(0, .7))
    for k in range(2):
        side = -1 if k == 0 else 1
        t0 = (x + nx * side * ww * .55, y + ny * side * ww * .55)
        p.stroke([t0, (t0[0] + nx * side * px * .28 + tx * px * .08, t0[1] + ny * side * px * .28 + ty * px * .08)], max(2.0, ink * .7), 1.0, INK_W, taper=(0, .6))

def rope_end(p, x, y, tx, ty, ww, seed=0, ink=6):
    """the rope's own end: a short whipping band and a frayed brush of fibres beyond it"""
    r_ = np.random.default_rng(seed + 55); nx, ny = -ty, tx
    band = D.taper_poly([(x - tx * ww * .45, y - ty * ww * .45), (x - tx * ww * .05, y - ty * ww * .05)], ww * 1.08, ww * 1.08, (0, 0))
    form(p, band, PAL["rope_green"], light=(-.4, -.5, .75), shade=_sh(PAL["rope_green"], .45), core=.1, ink=ink * .7, ink_col=INK_W, R=ww * .2)
    for k in range(22):
        o = r_.uniform(-.5, .5) * ww; Lf = ww * r_.uniform(.7, 1.5); sp_ = r_.uniform(-.5, .5)
        b = (x + nx * o, y + ny * o)
        e = (b[0] + tx * Lf + nx * Lf * sp_, b[1] + ty * Lf + ny * Lf * sp_)
        col = PAL["fray"] if k % 4 else PAL["rope_green"]
        p.stroke([b, e], max(2.0, ww * .12), 1.0, mix(col, "#4a3020", .5), taper=(0, .7))
        p.stroke([b, e], max(1.5, ww * .08), .8, col, taper=(0, .7))

def web(p, x, y, s, seed=0):
    """a small cobweb: spokes and two sagging rings"""
    r_ = np.random.default_rng(seed + 33)
    sp = [math.radians(a) for a in np.linspace(-170, 10, 6) + r_.uniform(-8, 8, 6)]
    for a in sp: p.stroke([(x, y), (x + math.cos(a) * s, y + math.sin(a) * s)], max(1, s * .04), max(1, s * .03), PAL["cobweb"], alpha=.75, taper=(0, 0))
    for rr in (.45, .8):
        pts = [(x + math.cos(a) * s * rr, y + math.sin(a) * s * rr) for a in sp]
        for a_, b_ in zip(pts, pts[1:]):
            mid = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + s * .06)
            p.stroke([a_, mid, b_], max(1, s * .035), max(1, s * .03), PAL["cobweb"], alpha=.7, taper=(0, 0))

def knot(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), cinched=False, out=None, tail=True, wraps=True, ink=None, rim=RIM, seed=0, **hooks):
    """THE BIG KNOT round Theo's waist (60 %+ of the frame width in its close-up): the rope's end wrapped twice round the waist (two bands
    across, curving with the body), a fat knot at (x, y) with the green strand twisting through it, the standing part running off toward
    `out` (default: off to the right) and a short tail hanging down to a frayed end. w = the waist width in px. cinched=True: tighter."""
    rw = w * (.115 if not cinched else .108)
    k = 1.12 if cinched else 1.3
    st = rope_state()
    if wraps:
        for j, dy in enumerate((-.62, .58)):
            yy = y + rw * dy * k
            rope(p, [(x - w * .56, yy - rw * .2), (x - w * .25, yy + rw * .35), (x + w * .25, yy + rw * .35), (x + w * .56, yy - rw * .2)], rw, L, rd, st, rim=rim, seed=seed + j, ink=ink)
    ox, oy = out if out is not None else (x + w * 1.1, y - rw * .3)
    rope(p, [(x + rw * .4, y), (x + w * .35, y - rw * .1), (ox, oy)], rw, L, rd, st, rim=rim, seed=seed + 5, ink=ink)
    if tail:
        rope(p, [(x - rw * .3, y + rw * .4), (x - rw * .9, y + rw * 2.0), (x - rw * 1.1, y + rw * 3.6)], rw * .95, L, rd, st, end="fray", rim=rim, seed=seed + 6, ink=ink)
    # the knot body: three fat loops over each other
    loops = [[(x - rw * 1.4 * k, y + rw * .5), (x - rw * .9 * k, y - rw * 1.1 * k), (x + rw * .3, y - rw * 1.25 * k), (x + rw * 1.2 * k, y - rw * .2)],
             [(x - rw * 1.25 * k, y - rw * .4), (x - rw * .4, y + rw * 1.2 * k), (x + rw * .7 * k, y + rw * 1.05 * k), (x + rw * 1.35 * k, y + rw * .2)],
             [(x - rw * .7 * k, y - rw * .7 * k), (x + rw * .1, y + rw * .1), (x + rw * .9 * k, y + rw * .75 * k)]]
    for j, lp in enumerate(loops):
        rope(p, lp, rw * (1.0 if j < 2 else .95), L, rd, st, rim=rim, seed=seed + 10 + j, ink=ink)
    p.multiply(ellipse(x, y + rw * .2, rw * 1.6 * k, rw * 1.2 * k), (.7, .62, .6), alpha=.35, blur=rw * .4)
    return dict(center=(x, y), rw=rw, out=(ox, oy))

_knot_fn = lambda *a, **k: knot(*a, **k)

def key_loop(p, x, y, w, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, key=True, **hooks):
    """THE SPARE KEY on a short loop of the SAME tan-and-green rope cord, tied in a small knot: (x, y) = the top of the loop (a carabiner,
    a key ring or a hand), w = its whole length in px, ang = swing in degrees (0 hangs straight down). A plain key, no tag, no letters."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    T = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    cw = max(4.0, w * .075)
    st = rope_state()
    rope(p, [T(-w * .02, 0), T(-w * .16, w * .18), T(-w * .12, w * .42), T(0, w * .52)], cw, L, rd, st, rim=rim, ink=max(2, cw * .3), twist=1.3)
    rope(p, [T(w * .02, 0), T(w * .16, w * .18), T(w * .12, w * .42), T(0, w * .52)], cw, L, rd, st, rim=rim, ink=max(2, cw * .3), twist=1.3, seed=2)
    kx, ky = T(0, w * .52)
    form(p, ellipse(kx, ky, cw * 1.25, cw * 1.05), PAL["rope_tan"], light=L, shade=PAL["rope_tan_sh"], core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=max(2, cw * .3), ink_col=INK_W, R=cw)
    p.flat(ellipse(kx + cw * .2, ky + cw * .1, cw * .5, cw * .4), PAL["rope_green"], alpha=.9)
    if not key: return dict(knot=(kx, ky))
    # the key: a round bow with a hole, a shank, plain teeth
    rx, ry = T(0, w * .64)
    br = w * .12
    bow = D.path_diff(ellipse(rx, ry, br, br), ellipse(rx, ry - br * .25, br * .35, br * .35))
    env = ("#fff4d8", "#c8a050", "#6a5020")
    form(p, bow, "#d8b464", light=L, shade="#8a6a30", core=.2, grad=.8, rim=rim, rim_dir=rd, rim_px=2, ink=max(2, cw * .3), ink_col=INK_W, R=br * .5, spec=(.5, 30), env=env)
    sh_ = poly([T(-br * .2, w * .64 + br * .9), T(br * .2, w * .64 + br * .9), T(br * .2, w), T(-br * .2, w)])
    teeth = poly([T(br * .18, w * .64 + br * 1.9), T(br * .55, w * .64 + br * 2.0), T(br * .5, w * .64 + br * 2.5), T(br * .7, w * .64 + br * 2.7),
                  T(br * .6, w * .64 + br * 3.1), T(br * .18, w * .97)])
    shank = D.path_union(sh_, teeth)
    form(p, shank, "#d8b464", light=L, shade="#8a6a30", core=.2, grad=.8, rim=rim, rim_dir=rd, rim_px=2, ink=max(2, cw * .3), ink_col=INK_W, R=br * .3, spec=(.4, 30), env=env)
    return dict(knot=(kx, ky), key=(rx, ry), tip=T(0, w))


# ====================================================================== the phone, the bubble and the icons
def phone(p, x, y, w, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), face="up", glow=0.0, cobweb=False, dust=0.0, case="#2a2a32", ring=False,
          cobweb_to=None, ink=None, rim=RIM, **hooks):
    """a generic phone, no logo: (x, y) its centre, w its width (height 2 w), ang turned. face 'up' shows the screen: a BLANK GLOW
    (glow 0..1; 0 = dark glass with one reflection streak), never an app; 'down' shows the plain back and the camera bump. case = the case
    colour (SELFIE's sparkly lilac-pink: case='sparkle'); ring=True clips SELFIE's ring light on top. cobweb: a web from its corner to
    cobweb_to=(x, y); dust 0..1 a grey film and specks."""
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    T = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    ink = ink if ink is not None else max(3, w * .06)
    hw, hh = w * .5, w
    def rrect(hw_, hh_, rr):
        pts = []
        for cx, cy, a0 in ((hw_ - rr, -hh_ + rr, -90), (hw_ - rr, hh_ - rr, 0), (-hw_ + rr, hh_ - rr, 90), (-hw_ + rr, -hh_ + rr, 180)):
            for t in np.linspace(0, 90, 6): pts.append(T(cx + rr * math.cos(math.radians(a0 + t)), cy + rr * math.sin(math.radians(a0 + t))))
        return poly(pts)
    sparkle = case == "sparkle"
    ccol = "#d8a8d8" if sparkle else case
    body = rrect(hw, hh, w * .16)
    m = form(p, body, ccol, light=L, shade=_sh(ccol, .45), core=.15, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=w * .15, spec=(.25, 24))
    bm = m.full()
    if sparkle:
        r_ = np.random.default_rng(4)
        for _ in range(40):
            u, v = r_.uniform(-hw, hw), r_.uniform(-hh, hh); cx, cy = T(u, v)
            p.flat(ellipse(cx, cy, w * .025, w * .025), "#ffffff" if r_.random() < .6 else "#f6d0f0", alpha=.85, clip=bm)
    if face == "up":
        sc = rrect(hw * .86, hh * .9, w * .1)
        gcol = mix("#141822", PAL["phone_glow"], glow)
        p.flat(sc, gcol)
        if glow > .05:
            p.add(sc, "#ffffff", alpha=.25 * glow, blur=w * .1, clip=rast(sc).full())
        a0, b0 = T(-hw * .5, -hh * .7), T(hw * .1, -hh * .1)
        p.stroke([a0, b0], w * .1, w * .02, "#ffffff", alpha=.18 + .1 * (1 - glow), clip=rast(sc).full(), taper=(.2, .4))
    else:
        cam_ = rrect(hw * .3, hh * .22, w * .08)
        cam_ = poly([(q.x() - T(0, 0)[0] + T(-hw * .45, -hh * .62)[0], q.y() - T(0, 0)[1] + T(-hw * .45, -hh * .62)[1]) for q in []]) if False else None
        cc = T(-hw * .38, -hh * .66)
        p.flat(ellipse(cc[0], cc[1], w * .17, w * .17), _sh(ccol, .35)); p.ink(ellipse(cc[0], cc[1], w * .17, w * .17), ink * .5, INK_W)
        for k in (-1, 1): p.flat(ellipse(cc[0] + k * w * .05, cc[1] + k * w * .05, w * .05, w * .05), "#101014")
    if ring:
        rc = T(0, -hh - w * .32)
        rg = D.path_diff(ellipse(rc[0], rc[1], w * .62, w * .62), ellipse(rc[0], rc[1], w * .44, w * .44))
        form(p, rg, PAL["ringlight"], light=L, shade="#b8b4d0", core=.2, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .7, ink_col=INK_W, R=w * .08)
        p.add(rg, "#ffffff", alpha=.6, blur=w * .05)
        cl = T(0, -hh + w * .02)
        p.flat(poly([T(-w * .1, -hh - w * .02), T(w * .1, -hh - w * .02), T(w * .08, -hh - w * .16), T(-w * .08, -hh - w * .16)]), "#2a2a30")
    if dust > 0:
        p.multiply(body, (.82, .8, .78), alpha=.5 * dust, clip=bm)
        p.add(body, "#c8c4bc", alpha=.35 * dust, clip=bm)
        r_ = np.random.default_rng(9)
        for _ in range(int(40 * dust)):
            u, v = r_.uniform(-hw, hw), r_.uniform(-hh, hh); cx, cy = T(u, v)
            p.flat(ellipse(cx, cy, w * .015, w * .015), "#d8d4cc", alpha=.8, clip=bm)
    if cobweb:
        c0 = T(hw * .9, -hh * .95); c1 = cobweb_to or (c0[0] + w * 2.2, c0[1] - w * 1.0)
        for k in range(4):
            mid = ((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2 + w * (.15 + .12 * k))
            p.stroke([(c0[0], c0[1] - k * w * .08), mid, (c1[0], c1[1] + k * w * .06)], max(1, w * .02), max(1, w * .015), PAL["cobweb"], alpha=.8, taper=(0, 0))
        web(p, c0[0], c0[1], w * .5, seed=3)
    return dict(screen=T(0, 0), top=T(0, -hh), m=bm)

def bubble(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), text=None, kind="plain", tail=-1, ink=None, rim=RIM, **hooks):
    """'plain' = THE ONE message bubble (the text "I'm not okay" exactly as spoken; text=None gives it), white with a soft shadow and a tail
    toward tail (-1 lower left, +1 lower right); 'blank' = a small grey reply bubble with NO words; 'heart' = a small heart icon; 'seen' =
    a small blank glance icon (an eye in a circle). (x, y) = the centre, w = the width. Plain cartoon shapes, no app look."""
    ink = ink if ink is not None else max(3, w * .025)
    if kind in ("plain", "blank"):
        h = w * (.34 if kind == "plain" else .4)
        col = "#f8f6f2" if kind == "plain" else "#c8ccd4"
        rr = h * .5
        pts = []
        for cx, cy, a0 in ((x + w / 2 - rr, y - h / 2 + rr, -90), (x + w / 2 - rr, y + h / 2 - rr, 0), (x - w / 2 + rr, y + h / 2 - rr, 90), (x - w / 2 + rr, y - h / 2 + rr, 180)):
            for t in np.linspace(0, 90, 7): pts.append((cx + rr * math.cos(math.radians(a0 + t)), cy + rr * math.sin(math.radians(a0 + t))))
        shp = poly(pts)
        tx_ = x + tail * w * .36
        tl = poly([(tx_ - w * .06, y + h * .35), (tx_ + w * .08, y + h * .3), (tx_ + tail * w * .08, y + h * .78)])
        shp = D.path_union(shp, tl)
        p.multiply(shp, (.4, .38, .45), alpha=.35, blur=w * .04) if False else None
        form(p, shp, col, light=L, shade=mix(col, "#8a8aa0", .5), core=-.3, grad=.5, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=h * .5)
        if kind == "plain":
            text = "I'm not okay" if text is None else text
            surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
            sz = h * .42
            f = font(sz, "ARLRDBD.TTF")
            while f.measureText(text) > w * .8 and sz > 8: sz *= .94; f = font(sz, "ARLRDBD.TTF")
            tw = f.measureText(text)
            c.drawString(text, x - tw / 2, y + sz * .36, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.16, .14, .2, 1)))
            a_ = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
            p.over_box(Mask(a_[..., 3], 0, 0), np.full((H, W, 3), (.16, .14, .2), np.float32), a_[..., 3])
        return dict(box=(x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    if kind == "heart":
        s = w * .5
        shp = spline([(x, y + s * .9), (x - s * 1.0, y - s * .05), (x - s * .55, y - s * .75), (x, y - s * .35), (x + s * .55, y - s * .75), (x + s * 1.0, y - s * .05)], t=.55)
        form(p, shp, "#e8506a", light=L, shade="#9a2a40", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink * 1.5, ink_col=INK_W, R=s * .5, spec=(.3, 20))
        return dict(box=(x - s, y - s, x + s, y + s))
    if kind == "seen":
        s = w * .5
        form(p, ellipse(x, y, s, s), "#e8eef4", light=L, shade="#9aa6b4", core=-.2, rim=rim, rim_dir=rd, rim_px=2, ink=ink * 1.2, ink_col=INK_W, R=s * .5)
        p.flat(spline([(x - s * .6, y), (x, y - s * .35), (x + s * .6, y), (x, y + s * .35)], t=.7), "#ffffff"); p.ink(spline([(x - s * .6, y), (x, y - s * .35), (x + s * .6, y), (x, y + s * .35)], t=.7), ink * .8, INK_W)
        p.flat(ellipse(x, y, s * .18, s * .18), "#2a3040")
        return dict(box=(x - s, y - s, x + s, y + s))
    raise KeyError("bubble: kind %r" % kind)

def smartwatch(p, x, y, hr, L=(-.4, -.5, .75), rd=(1, -.3), glow=1.0, icon=False, ink=8):
    """SUIT's smartwatch round the wrist at (x, y) (just above the ball hand of radius hr): dark band, a square face glowing watch_glow"""
    p.flat(ellipse(x, y, hr * 1.0, hr * .38), "#1c1c22"); p.ink(ellipse(x, y, hr * 1.0, hr * .38), ink * .5, INK_W)
    f = poly([(x - hr * .42, y - hr * .4), (x + hr * .42, y - hr * .4), (x + hr * .42, y + hr * .4), (x - hr * .42, y + hr * .4)])
    form(f, None, None) if False else None
    p.flat(f, "#16161c"); p.ink(f, ink * .5, INK_W)
    sc = poly([(x - hr * .32, y - hr * .3), (x + hr * .32, y - hr * .3), (x + hr * .32, y + hr * .3), (x - hr * .32, y + hr * .3)])
    p.flat(sc, mix("#1a2a34", PAL["watch_glow"], glow))
    if glow > 0: p.add(ellipse(x, y, hr * .9, hr * .9), PAL["watch_glow"], alpha=.3 * glow, blur=hr * .3)
    if icon: bubble(p, x, y, hr * .5, L, rd, kind="seen")

def duck(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), look="down", facing=-1, water=True, ink=None, rim=RIM, **hooks):
    """THE MALLARD, a real duck: (x, y) = where its feet meet the water (it stands ANKLE-DEEP: orange legs, water at the ankles, ripple
    rings), s = its body length in px, facing -1 (beak to screen left) | +1. look 'down' (calm, beak level) | 'up' (head tilted back, one
    eye up at whatever is above). Green head, yellow bill, white neck ring, chestnut breast, grey-brown back, the blue wing patch."""
    f = facing; ink = ink if ink is not None else max(3, s * .025)
    leg_h = s * .2
    by = y - leg_h - s * .2
    for k, dx in enumerate((-.05, .1)):
        lx = x + dx * s * f
        p.stroke([(lx, by + s * .12), (lx + f * s * .02, y)], max(2, s * .035), max(2, s * .03), "#e08a30", taper=(0, 0))
        p.ink(D.taper_poly([(lx, by + s * .12), (lx + f * s * .02, y)], max(2, s * .035), max(2, s * .03), (0, 0)), ink * .4, INK_W)
    if water:
        for k in range(3):
            e = ellipse(x + f * s * .03, y + k * s * .012, s * (.18 + .09 * k), s * (.035 + .012 * k))
            p.ink(e, max(1.5, s * .012), "#d8eef0", alpha=.55 - .15 * k)
    tail = [(x - f * s * .5, by - s * .05), (x - f * s * .64, by - s * .16), (x - f * s * .5, by + s * .06)]
    body = spline([(x - f * s * .55, by - s * .08), (x - f * s * .3, by - s * .2), (x + f * s * .2, by - s * .2), (x + f * s * .42, by - s * .05),
                   (x + f * s * .35, by + s * .15), (x - f * s * .1, by + s * .2), (x - f * s * .5, by + s * .08)], t=.75)
    body = D.path_union(body, poly(tail))
    bm = form(p, body, "#9a8a7a", light=L, shade="#5a4c44", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .2).full()
    p.flat(ellipse(x + f * s * .28, by + s * .02, s * .17, s * .15), "#7a4630", clip=bm)
    wing = spline([(x - f * s * .35, by - s * .12), (x + f * s * .12, by - s * .14), (x + f * s * .15, by + s * .03), (x - f * s * .3, by + s * .05)], t=.7)
    form(p, wing, "#7a6a5c", light=L, shade="#4a3e36", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .6, ink_col=INK_W, R=s * .08, clip=bm)
    p.flat(poly([(x - f * s * .22, by - s * .02), (x - f * s * .05, by - s * .03), (x - f * s * .06, by + s * .02), (x - f * s * .22, by + s * .03)]), "#3a5ab0", clip=bm)
    p.flat(ellipse(x - f * s * .62, by - s * .15, s * .04, s * .03), "#1a1a1a")
    up = look == "up"
    nx_, ny_ = x + f * s * .32, by - s * .18
    hx, hy = nx_ + f * s * (.06 if up else .1), ny_ - s * (.28 if up else .24)
    neck = D.taper_poly([(nx_, ny_ + s * .05), (hx, hy + s * .05)], s * .17, s * .14, (0, 0))
    form(p, neck, "#2a6a4a", light=L, shade="#123a26", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .8, ink_col=INK_W, R=s * .07)
    p.stroke([(nx_ - s * .08, ny_ + s * .02), (nx_ + s * .08, ny_ - s * .01)], s * .035, s * .035, "#f4f2ea", taper=(0, 0))
    hd = ellipse(hx, hy, s * .14, s * .12, rot=(-35 * f if up else 0))
    form(p, hd, PAL["duck_green"], light=L, shade="#12382a", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .1, spec=(.35, 18))
    if up:
        bill = spline([(hx + f * s * .08, hy - s * .02), (hx + f * s * .2, hy - s * .2), (hx + f * s * .24, hy - s * .17), (hx + f * s * .13, hy + s * .04)], t=.6)
        ex, ey = hx + f * s * .04, hy - s * .05
    else:
        bill = spline([(hx + f * s * .1, hy - s * .03), (hx + f * s * .3, hy + s * .0), (hx + f * s * .3, hy + s * .05), (hx + f * s * .1, hy + s * .05)], t=.6)
        ex, ey = hx + f * s * .04, hy - s * .03
    form(p, bill, PAL["duck_bill"], light=L, shade="#a07010", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .8, ink_col=INK_W, R=s * .04)
    p.flat(ellipse(ex, ey, s * .028, s * .032), "#101010")
    p.flat(ellipse(ex - s * .008, ey - (s * .015 if up else s * .01), s * .01, s * .01), "#ffffff")
    return dict(head=(hx, hy), body=(x, by))

def duckling(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), look="up", facing=-1, water=True, ink=None, rim=RIM, **hooks):
    """a fluffy yellow-brown duckling paddling (x, y = the water line under it, s = its length); look 'up' tips the head back to look up"""
    f = facing; ink = ink if ink is not None else max(2.5, s * .04)
    if water:
        for k in range(2): p.ink(ellipse(x, y + k * s * .03, s * (.55 + .2 * k), s * (.09 + .04 * k)), max(1.2, s * .02), "#d8eef0", alpha=.5 - .2 * k)
    body = spline([(x - f * s * .5, y), (x - f * s * .45, y - s * .3), (x, y - s * .38), (x + f * s * .4, y - s * .22), (x + f * s * .45, y)], t=.8)
    form(p, body, "#e8c860", light=L, shade="#a88a3a", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .2)
    p.flat(ellipse(x - f * s * .15, y - s * .22, s * .2, s * .09), "#8a6a3a", alpha=.6)
    up = look == "up"
    hx, hy = x + f * s * (.28 if up else .32), y - s * (.6 if up else .5)
    form(p, ellipse(hx, hy, s * .2, s * .19), "#f0d470", light=L, shade="#a88a3a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .15)
    bill = poly([(hx + f * s * .14, hy - (s * .08 if up else 0)), (hx + f * s * .32, hy - (s * .2 if up else -.01 * s)), (hx + f * s * .15, hy + s * .06)])
    form(p, bill, "#e09a3a", light=L, shade="#a06020", core=.1, ink=ink * .7, ink_col=INK_W, R=s * .04)
    ey = hy - (s * .07 if up else s * .03)
    p.flat(ellipse(hx + f * s * .06, ey, s * .045, s * .05), "#101010"); p.flat(ellipse(hx + f * s * .05, ey - s * .02, s * .015, s * .015), "#ffffff")
    return dict(head=(hx, hy))

def party_hat(p, hx, hy, r, yaw=0.0, pitch=0.0, col="#28b8c8", L=(-.4, -.5, .75), rd=(1, -.3), ink=12, rim=RIM, tilt=8.0):
    """a party hat on a ball head (its party colour, never green or red): a striped cone with a pompom and the elastic under the chin"""
    b = on_ball(hx, hy, r, -tilt * 1.5, 72, yaw, pitch)
    t = math.radians(tilt + yaw * .1)
    tip = (b[0] + math.sin(t) * r * 1.05, b[1] - math.cos(t) * r * 1.05)
    base_l, base_r = (b[0] - math.cos(t) * r * .45, b[1] - math.sin(t) * r * .45), (b[0] + math.cos(t) * r * .45, b[1] + math.sin(t) * r * .45)
    cone = poly([base_l, tip, base_r])
    m = form(p, D.path_union(cone, ellipse(b[0], b[1], r * .45, r * .12, rot=math.degrees(t))), col, light=L, shade=_sh(col, .45), core=.1, grad=.8,
             rim=rim, rim_dir=rd, rim_px=4, ink=ink * .8, ink_col=INK_W, R=r * .2)
    mm = m.full()
    for k in range(3):
        u = .25 + k * .25
        a_ = (base_l[0] + (tip[0] - base_l[0]) * u, base_l[1] + (tip[1] - base_l[1]) * u); b_ = (base_r[0] + (tip[0] - base_r[0]) * u, base_r[1] + (tip[1] - base_r[1]) * u)
        p.stroke([a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + r * .05), b_], r * .07, r * .07, "#ffffff", alpha=.8, clip=mm, taper=(0, 0))
    form(p, ellipse(tip[0], tip[1], r * .13, r * .13), "#fff4e0", light=L, shade="#c8b8a0", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .6, ink_col=INK_W, R=r * .1)
    for sg in (-1, 1):
        e0 = on_ball(hx, hy, r * 1.01, sg * 70, 40, yaw, pitch); e1 = on_ball(hx, hy, r * 1.01, sg * 50, -70, yaw, pitch)
        if e0[2] > 0 and e1[2] > 0: p.stroke([e0[:2], e1[:2]], max(1.5, r * .015), max(1.5, r * .015), "#3a3040", alpha=.6, taper=(0, 0))
    return dict(tip=tip)


# ====================================================================== the six's props and the story props (prop(name, ...))
def _T(x, y, ang):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    return lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)

def _cyl(p, T, w, h, col, shade, L, rd, ink, rim=RIM, top=None, R=None):
    """an upright cylinder in local coords: centre bottom (0, 0), width w, height h; top ellipse colour top"""
    e = h * .0 + w * .18
    side = spline([T(-w / 2, -h), T(-w / 2, 0), T(-w * .35, e * .7), T(0, e), T(w * .35, e * .7), T(w / 2, 0), T(w / 2, -h)], t=.25)
    m = form(p, side, col, light=L, shade=shade, core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=R or w * .4)
    c = T(0, -h)
    if top: form(p, ellipse(c[0], c[1], w / 2, e), top, light=L, shade=_sh(top, .35), core=-.5, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .8, ink_col=INK_W, R=w * .2)
    return m

def shaker(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=10, rim=RIM, **k):
    """GYM's HUGE SHAKER bottle: (x, y) its bottom centre, s its height. Pale translucent body, dark screw cap with a spout, scale ticks"""
    T = _T(x, y, ang); w = s * .5
    m = _cyl(p, T, w, s * .8, PAL["shaker"], "#a8acb8", L, rd, ink, rim)
    mm = m.full()
    p.multiply(poly([T(-w / 2, -s * .3), T(w / 2, -s * .3), T(w / 2, 0), T(-w / 2, 0)]), (.92, .86, .8), alpha=.7, clip=mm)
    for k_ in range(4):
        a_, b_ = T(-w * .3, -s * (.25 + k_ * .12)), T(-w * .15, -s * (.25 + k_ * .12))
        p.stroke([a_, b_], max(1.5, s * .015), max(1.5, s * .015), "#7a8090", clip=mm, taper=(0, 0))
    cap = poly([T(-w * .54, -s * .8), T(w * .54, -s * .8), T(w * .46, -s * .97), T(-w * .46, -s * .97)])
    form(p, cap, "#2a2a32", light=L, shade="#121216", core=.12, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .8, ink_col=INK_W, R=w * .2)
    form(p, poly([T(w * .05, -s * .97), T(w * .25, -s * .97), T(w * .22, -s * 1.08), T(w * .08, -s * 1.08)]), "#2a2a32", light=L, shade="#121216", core=.1, ink=ink * .6, ink_col=INK_W, R=w * .05)
    lp = T(-w * .5, -s * .9)
    p.stroke([lp, T(-w * .85, -s * 1.05), T(-w * .55, -s * 1.18)], max(2, s * .04), max(2, s * .04), "#2a2a32", taper=(0, 0))
    return dict(top=T(0, -s))

def console(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=10, rim=RIM, glow=.7, **k):
    """GAMER's handheld CONSOLE: (x, y) its centre, s its width; dark rounded body, a small glowing screen, a d-pad and two buttons"""
    T = _T(x, y, ang); hw, hh = s * .5, s * .24
    body = spline([T(-hw, -hh * .6), T(-hw * .8, -hh), T(hw * .8, -hh), T(hw, -hh * .6), T(hw, hh * .7), T(hw * .75, hh), T(-hw * .75, hh), T(-hw, hh * .7)], t=.5)
    form(p, body, PAL["console"], light=L, shade="#16161c", core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .1, spec=(.2, 20))
    sc = poly([T(-hw * .42, -hh * .62), T(hw * .42, -hh * .62), T(hw * .42, hh * .62), T(-hw * .42, hh * .62)])
    p.flat(sc, mix("#141a2a", "#8a7ae8", glow)); p.ink(sc, ink * .4, INK_W)
    if glow > 0: p.add(sc, "#ffffff", alpha=.2 * glow, blur=s * .02)
    c = T(-hw * .7, 0)
    p.flat(poly([T(-hw * .78, -hh * .1), T(-hw * .62, -hh * .1), T(-hw * .62, hh * .1), T(-hw * .78, hh * .1)]), "#0e0e12")
    p.flat(poly([T(-hw * .74, -hh * .3), T(-hw * .66, -hh * .3), T(-hw * .66, hh * .3), T(-hw * .74, hh * .3)]), "#0e0e12")
    for (u, v, cc) in ((.66, -.15, "#e05a7a"), (.78, .18, "#5ac8e0")):
        q = T(hw * u, hh * v); p.flat(ellipse(q[0], q[1], s * .035, s * .035), cc); p.ink(ellipse(q[0], q[1], s * .035, s * .035), ink * .3, INK_W)
    return dict(c=(x, y))

def boba(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=10, rim=RIM, **k):
    """BOBA's BUBBLE TEA: (x, y) the cup's bottom centre, s its height; clear tapering cup, milk tea, dark pearls at the bottom, a dome lid
    and a FAT STRAW"""
    T = _T(x, y, ang); w0, w1 = s * .4, s * .52
    cup = poly([T(-w0 / 2, 0), T(w0 / 2, 0), T(w1 / 2, -s * .8), T(-w1 / 2, -s * .8)])
    m = form(p, cup, PAL["boba_tea"], light=L, shade="#8a6a4a", core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .2)
    mm = m.full(); r_ = np.random.default_rng(2)
    for _ in range(9):
        q = T(r_.uniform(-w0 * .38, w0 * .38), -r_.uniform(.03, .2) * s)
        p.flat(ellipse(q[0], q[1], s * .045, s * .045), "#2a1a14", clip=mm)
    p.add(poly([T(-w0 * .4, -s * .05), T(-w0 * .25, -s * .05), T(-w1 * .3, -s * .75), T(-w1 * .44, -s * .75)]), "#ffffff", alpha=.35, clip=mm)
    c = T(0, -s * .8)
    form(p, ellipse(c[0], c[1] - s * .04, w1 * .55, s * .12), "#f4f0ea", light=L, shade="#b8b4b0", core=-.3, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .8, ink_col=INK_W, R=s * .1)
    st_ = [T(s * .02, -s * .82), T(s * .08, -s * 1.15)]
    p.stroke(st_, s * .11, s * .11, "#e85a8a", taper=(0, 0)); p.ink(D.taper_poly(st_, s * .11, s * .11, (0, 0)), ink * .6, INK_W)
    return dict(top=T(0, -s))

def ringlight_phone(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, face="up", glow=.8, **k):
    """SELFIE's phone in its sparkly case with the clip-on RING LIGHT (lit): phone(case='sparkle', ring=True)"""
    return phone(p, x, y, s, ang, L, rd, face=face, glow=glow, case="sparkle", ring=True, ink=ink, rim=rim)

def mug(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, col="#e8e4da", fill="#4a2a1a", steam=False, **k):
    T = _T(x, y, ang)
    m = _cyl(p, T, s, s * .9, col, _sh(col, .3), L, rd, ink, rim, top=fill)
    h = [T(s * .5, -s * .7), T(s * .85, -s * .62), T(s * .82, -s * .3), T(s * .5, -s * .22)]
    p.stroke(h, s * .1, s * .1, col, taper=(0, 0)); p.ink(D.taper_poly(h, s * .1, s * .1, (0, 0)), ink * .6, INK_W)
    if steam:
        for k_ in (-1, 1):
            c = T(k_ * s * .15, -s * 1.0)
            p.stroke([c, (c[0] + k_ * s * .1, c[1] - s * .3), (c[0] - k_ * s * .05, c[1] - s * .6)], s * .08, s * .02, "#ffffff", alpha=.5, taper=(.3, .6), blur=2)

def coffee_cup(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    """a plain paper coffee cup with a lid and a sleeve (no logo)"""
    T = _T(x, y, ang)
    cup = poly([T(-s * .3, 0), T(s * .3, 0), T(s * .4, -s), T(-s * .4, -s)])
    form(p, cup, "#f2ece2", light=L, shade="#b8b0a4", core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .2)
    sl = poly([T(-s * .33, -s * .3), T(s * .33, -s * .3), T(s * .37, -s * .65), T(-s * .37, -s * .65)])
    form(p, sl, "#a87a4a", light=L, shade="#6a4a2a", core=.12, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .7, ink_col=INK_W, R=s * .2)
    lid = poly([T(-s * .45, -s), T(s * .45, -s), T(s * .4, -s * 1.12), T(-s * .4, -s * 1.12)])
    form(p, lid, "#f4f0ea", light=L, shade="#b8b4ac", core=.12, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .7, ink_col=INK_W, R=s * .05)

def box3(p, x, y, w, h, d, col, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, side=1, top_col=None, shade=None, open_top=False):
    """a box seen a little from above: front face w x h with its bottom centre at (x, y), a side face (depth d px toward side) and the top"""
    s = side
    fr = poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h), (x - w / 2, y - h)])
    sd = poly([(x + s * w / 2, y), (x + s * (w / 2 + d * .55), y - d * .45), (x + s * (w / 2 + d * .55), y - h - d * .45), (x + s * w / 2, y - h)])
    tp = poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + s * d * .55, y - h - d * .45), (x - w / 2 + s * d * .55, y - h - d * .45)])
    sh = shade or _sh(col, .35)
    form(p, sd, sh, light=L, shade=_sh(col, .5), core=-.5, grad=.5, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=w * .1)
    m = form(p, fr, col, light=L, shade=sh, core=-.5, grad=.6, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=w * .15)
    form(p, tp, top_col or mix(col, "#ffffff", .15), light=L, shade=sh, core=-.5, grad=.4, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=w * .1)
    if open_top: p.flat(poly([(x - w / 2 + 6, y - h - 2), (x + w / 2 - 6, y - h - 2), (x + w / 2 + s * d * .45, y - h - d * .38), (x - w / 2 + s * d * .45 + 6, y - h - d * .38)]), _sh(col, .6))
    return dict(front=fr, top=(x + s * d * .27, y - h - d * .22))

def cardboard_box(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, taped=True, open_top=False, side=1, **k):
    b = box3(p, x, y, w, w * .7, w * .6, "#c49a64", L, rd, ink, rim, side=side, open_top=open_top)
    if taped:
        p.flat(poly([(x - w * .08, y - w * .7), (x + w * .08, y - w * .7), (x + w * .08, y - w * .45), (x - w * .08, y - w * .45)]), "#e0c890", alpha=.9)
        tp = b["top"]
        p.stroke([(x - w * .5 + side * w * .3 * .55 + w * .5, y - w * .7 - w * .6 * .45 * .5), (x + side * w * .3 * .55, y - w * .7)], w * .12, w * .12, "#e0c890", alpha=.7, taper=(0, 0))
    return b

def office_box(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    """the box of desk things: an open white box with a mug, a small plant and a frame poking out (no logos)"""
    T = lambda u, v: (x + u * w, y - v * w)
    mug(p, *T(-.22, .55), w * .22, 0, L, rd, ink=ink * .8, rim=rim)
    pot = T(.18, .55); form(p, poly([(pot[0] - w * .1, pot[1]), (pot[0] + w * .1, pot[1]), (pot[0] + w * .12, pot[1] - w * .16), (pot[0] - w * .12, pot[1] - w * .16)]), "#c0704a", light=L, shade="#7a3a2a", ink=ink * .7, ink_col=INK_W, R=w * .05)
    for a_ in (-50, -20, 10, 40):
        t = math.radians(a_ - 90); c = (pot[0], pot[1] - w * .16)
        p.stroke([c, (c[0] + math.cos(t) * w * .25, c[1] + math.sin(t) * w * .25)], w * .07, w * .02, "#4a8a4a", taper=(.1, .7))
    box3(p, x, y, w, w * .55, w * .5, "#e6e2d8", L, rd, ink, rim, open_top=False)

def grocery_bag(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, kind="bread", **k):
    """a brown paper grocery bag (bottom centre x, y; height s): kind 'bread' (a baguette and a loaf poking out) | 'oranges' (oranges and a
    milk carton). No labels."""
    if kind == "bread":
        p.stroke([(x - s * .05, y - s * .8), (x + s * .18, y - s * 1.35)], s * .14, s * .12, "#d8a050"); p.ink(D.taper_poly([(x - s * .05, y - s * .8), (x + s * .18, y - s * 1.35)], s * .14, s * .12), ink * .7, INK_W)
        form(p, ellipse(x - s * .15, y - s * .9, s * .2, s * .14), "#c88a40", light=L, shade="#8a5a2a", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .1)
    else:
        form(p, poly([(x + s * .05, y - s * .7), (x + s * .3, y - s * .7), (x + s * .3, y - s * 1.1), (x + s * .17, y - s * 1.2), (x + s * .05, y - s * 1.1)]), "#f2f0ea", light=L, shade="#b8bcc4", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .05)
        for dx in (-.2, -.02):
            form(p, ellipse(x + dx * s, y - s * .88, s * .13, s * .13), "#f09a2a", light=L, shade="#b05a10", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .1, spec=(.2, 20))
    bag = poly([(x - s * .35, y), (x + s * .35, y), (x + s * .33, y - s * .85), (x - s * .33, y - s * .85)])
    m = form(p, bag, "#c8a070", light=L, shade="#8a6a44", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .25)
    for k_ in range(5):
        p.stroke([(x - s * .33, y - s * (.85 - .02 * k_) + k_ * 2), (x + s * .33, y - s * (.85 - .02 * k_))], 1, 1, "#8a6a44", alpha=.0)
    p.stroke([(x - s * .33, y - s * .78), (x + s * .33, y - s * .78)], ink * .5, ink * .5, "#8a6a44", alpha=.8, taper=(0, 0))

def tissue_box(p, x, y, w, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    box3(p, x, y, w, w * .4, w * .45, "#8ab0c8", L, rd, ink, rim)
    t = (x + w * .12, y - w * .58)
    p.flat(spline([(t[0] - w * .12, t[1] + w * .05), (t[0] - w * .05, t[1] - w * .18), (t[0] + w * .1, t[1] - w * .12), (t[0] + w * .12, t[1] + w * .05)], t=.7), "#fbf8f2")
    p.ink(spline([(t[0] - w * .12, t[1] + w * .05), (t[0] - w * .05, t[1] - w * .18), (t[0] + w * .1, t[1] - w * .12), (t[0] + w * .12, t[1] + w * .05)], t=.7), ink * .6, INK_W)

def ice_cream(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    """an ice cream tub (no label) with two spoons in it"""
    T = _T(x, y, 0)
    _cyl(p, T, s, s * .7, "#f0e4d0", "#b8a890", L, rd, ink, rim, top="#f6e8c8")
    for dx, a_ in ((-.12, -20), (.12, 15)):
        c = T(dx * s, -s * .72); t = math.radians(a_ - 90)
        p.stroke([c, (c[0] + math.cos(t) * s * .55, c[1] + math.sin(t) * s * .55)], s * .06, s * .07, "#c8ccd4", taper=(0, 0))

def wallet(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    T = _T(x, y, ang)
    b = poly([T(-s * .5, -s * .35), T(s * .5, -s * .35), T(s * .5, s * .35), T(-s * .5, s * .35)])
    form(p, b, "#5a3a2a", light=L, shade="#2a1a14", core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .12)
    p.stroke([T(-s * .46, -s * .05), T(s * .46, -s * .05)], ink * .4, ink * .4, "#8a6a4a", alpha=.7, taper=(0, 0))

def blank_card(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, **k):
    T = _T(x, y, ang)
    form(p, poly([T(-s * .5, -s * .32), T(s * .5, -s * .32), T(s * .5, s * .32), T(-s * .5, s * .32)]), PAL["card_blank"], light=L, shade="#9aa0aa", core=.12, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .1)
    p.flat(poly([T(-s * .4, -s * .12), T(-s * .15, -s * .12), T(-s * .15, s * .05), T(-s * .4, s * .05)]), "#c8a850")

def bill_folder(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, open_=False, **k):
    """the restaurant bill folder (dark leather, no writing); open_=True shows a blank slip"""
    T = _T(x, y, ang)
    form(p, poly([T(-s * .32, -s * .5), T(s * .32, -s * .5), T(s * .32, s * .5), T(-s * .32, s * .5)]), "#3a2420", light=L, shade="#1a100e", core=.12, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .1)
    if open_:
        form(p, poly([T(-s * .22, -s * .4), T(s * .25, -s * .42), T(s * .25, s * .3), T(-s * .22, s * .32)]), "#f4efe4", light=L, shade="#c8c0b0", core=-.3, ink=ink * .6, ink_col=INK_W, R=s * .05)

def cake(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, lit=True, candles=5, **k):
    """a birthday cake on a plate (bottom centre x, y; width s): two layers, white icing drips, berries, candles (lit=True: flames)"""
    T = _T(x, y, 0)
    form(p, ellipse(x, y, s * .62, s * .13), PAL["plate"], light=L, shade="#b8b0a4", core=-.3, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .1)
    _cyl(p, T, s * .9, s * .45, "#e8b8a0", "#b07a6a", L, rd, ink, rim, top="#fbf4ec")
    for k_ in range(7):
        u = -.4 + k_ * .135; c = T(u * s, -s * .45)
        p.flat(ellipse(c[0], c[1] + s * .05, s * .04, s * .07), "#fbf4ec")
    out = []
    for k_ in range(candles):
        u = -.3 + k_ * (.6 / max(1, candles - 1)); v = ((k_ % 2) - .5) * .08
        c = T(u * s, -s * (.48 + v))
        p.stroke([c, (c[0], c[1] - s * .2)], s * .035, s * .035, "#8ac0e8" if k_ % 2 else "#f0a0c0", taper=(0, 0))
        if lit:
            f_ = (c[0], c[1] - s * .26)
            p.flat(spline([(f_[0], f_[1] - s * .07), (f_[0] + s * .025, f_[1]), (f_[0], f_[1] + s * .025), (f_[0] - s * .025, f_[1])], t=.8), "#ffc860")
            p.flat(ellipse(f_[0], f_[1] + s * .003, s * .01, s * .025), "#fff6e0")
            out.append(f_)
        else:
            p.stroke([(c[0], c[1] - s * .21), (c[0] + s * .03, c[1] - s * .32), (c[0] - s * .01, c[1] - s * .42)], s * .02, s * .005, "#c8c8cc", alpha=.6, taper=(.2, .6))
    return dict(flames=out)

def blower(p, x, y, s, ang=0.0, unroll=1.0, col="#f09a3a", L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, droop=0.0, **k):
    """a party blower from the mouth at (x, y): unroll 0 (a tight curl) .. 1 (straight out, s long), droop 0..1 bends it down limp"""
    T = _T(x, y, ang)
    pts = [T(0, 0)]
    Lr = s * (.25 + .75 * unroll); seg = 14; th = 0.0
    cx, cy = 0.0, 0.0
    for i in range(seg):
        th += (1 - unroll) * .5 + droop * .12 * (i / seg)
        cx += math.cos(th) * Lr / seg; cy += math.sin(th) * Lr / seg
        pts.append(T(cx, cy))
    p.stroke(pts, s * .09, s * .07, col, taper=(0, 0)); p.ink(D.taper_poly(pts, s * .09, s * .07, (0, 0)), ink, INK_W)
    for i in range(2, seg, 3): p.stroke([pts[i], pts[i + 1]], s * .09, s * .07, "#ffffff", alpha=.5, taper=(0, 0))

def calendar(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, flip=0.0, **k):
    """a wall calendar: a picture page over a grid page with NO numerals (blank squares); flip 0..1 = a page lifting up"""
    form(p, poly([(x - s * .5, y - s * .7), (x + s * .5, y - s * .7), (x + s * .5, y + s * .7), (x - s * .5, y + s * .7)]), PAL["calendar_paper"], light=L, shade="#b8b0a0", core=-.4, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .1)
    p.flat(poly([(x - s * .42, y - s * .62), (x + s * .42, y - s * .62), (x + s * .42, y - s * .08), (x - s * .42, y - s * .08)]), "#8ab0a0")
    p.flat(spline([(x - s * .42, y - s * .2), (x - s * .1, y - s * .4), (x + s * .2, y - s * .25), (x + s * .42, y - s * .35), (x + s * .42, y - s * .08), (x - s * .42, y - s * .08)], t=.4), "#6a8a5a")
    for i in range(4):
        for j in range(5):
            q = (x - s * .38 + j * s * .18, y + s * .02 + i * s * .15)
            p.ink(poly([(q[0], q[1]), (q[0] + s * .14, q[1]), (q[0] + s * .14, q[1] + s * .11), (q[0], q[1] + s * .11)]), max(1, s * .008), "#a89a88")
    p.flat(ellipse(x, y - s * .74, s * .03, s * .03), "#3a3030")
    if flip > 0:
        yy = y + s * .7 - flip * s * 1.3
        p.flat(spline([(x - s * .5, y - s * .7), (x + s * .5, y - s * .7), (x + s * .48, yy), (x - s * .48, yy + s * .05)], t=.3), PAL["calendar_paper"])
        p.ink(spline([(x - s * .5, y - s * .7), (x + s * .5, y - s * .7), (x + s * .48, yy), (x - s * .48, yy + s * .05)], t=.3), ink, INK_W)

def printouts(p, x, y, s, n=3, L=(-.4, -.5, .75), rd=(1, -.3), ink=5, rim=RIM, **k):
    """a stack of job printouts (n sheets; grey lines for text, no letters)"""
    r_ = np.random.default_rng(n)
    for i in range(n):
        dy = -i * max(2, s * .012); a_ = r_.uniform(-6, 6)
        T = _T(x + r_.uniform(-4, 4), y + dy, a_)
        q = poly([T(-s * .35, -s * .25), T(s * .35, -s * .25), T(s * .35, s * .25), T(-s * .35, s * .25)])
        p.flat(q, PAL["printout"]); p.ink(q, ink, INK_W)
        if i == n - 1:
            for j in range(5): p.stroke([T(-s * .27, -s * .17 + j * s * .08), T(s * (.15 + .1 * (j % 2)), -s * .17 + j * s * .08)], max(1, s * .015), max(1, s * .015), "#a8a4a0", taper=(0, 0))

def lamp(p, x, y, s, on=1.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    """THEO'S LAMP (the first warm light): a floor/table lamp, (x, y) its base, s its height; the drum shade glows when on"""
    form(p, ellipse(x, y, s * .16, s * .04), "#3a3030", light=L, shade="#1a1414", core=.1, ink=ink * .7, ink_col=INK_W, R=s * .03)
    p.stroke([(x, y), (x, y - s * .72)], s * .03, s * .025, "#3a3030", taper=(0, 0))
    shade = poly([(x - s * .15, y - s * .98), (x + s * .15, y - s * .98), (x + s * .22, y - s * .7), (x - s * .22, y - s * .7)])
    form(p, shade, mix("#e8d8b0", PAL["lamp_warm"], on * .6), light=L, shade="#a89060", core=-.6, grad=.4, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .1)
    if on > 0: p.add(shade, "#ffe8b0", alpha=.45 * on, blur=s * .02)
    return dict(bulb=(x, y - s * .8))

def pot_plant(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, grow=1.0, **k):
    form(p, poly([(x - s * .25, y), (x + s * .25, y), (x + s * .32, y - s * .4), (x - s * .32, y - s * .4)]), "#c0704a", light=L, shade="#7a3a2a", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .1)
    r_ = np.random.default_rng(5)
    for i in range(int(6 + 5 * grow)):
        a_ = math.radians(-90 + r_.uniform(-60, 60)); Lf = s * r_.uniform(.4, .9) * (.6 + .4 * grow)
        c = (x + r_.uniform(-s * .1, s * .1), y - s * .4)
        e = (c[0] + math.cos(a_) * Lf, c[1] + math.sin(a_) * Lf)
        lf = D.taper_poly([c, ((c[0] + e[0]) / 2 + s * .05, (c[1] + e[1]) / 2), e], s * .16, s * .02, (.1, .6))
        form(p, lf, "#4a8a4a", light=L, shade="#2a4a2a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink * .6, ink_col=INK_W, R=s * .04)

def folder(p, x, y, s, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, **k):
    T = _T(x, y, ang)
    form(p, poly([T(-s * .5, -s * .38), T(s * .5, -s * .38), T(s * .5, s * .38), T(-s * .5, s * .38)]), "#3a5a8a", light=L, shade="#1e2e4a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .1)
    p.flat(poly([T(-s * .45, -s * .42), T(s * .4, -s * .42), T(s * .4, -s * .38), T(-s * .45, -s * .38)]), PAL["printout"])

def tie(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, col="#7a3a4a", **k):
    """the borrowed tie (worn over Max's dark shirt): knot at (x, y), s long; plain dark plum with a faint diagonal stripe"""
    kn = poly([(x - s * .07, y - s * .05), (x + s * .07, y - s * .05), (x + s * .05, y + s * .07), (x - s * .05, y + s * .07)])
    bl = poly([(x - s * .05, y + s * .06), (x + s * .05, y + s * .06), (x + s * .1, y + s * .85), (x, y + s), (x - s * .1, y + s * .85)])
    m = form(p, bl, col, light=L, shade=_sh(col, .45), core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .05)
    for j in range(5): p.stroke([(x - s * .1, y + s * (.2 + .15 * j)), (x + s * .1, y + s * (.12 + .15 * j))], s * .02, s * .02, mix(col, "#ffffff", .3), alpha=.6, clip=m.full(), taper=(0, 0))
    form(p, kn, col, light=L, shade=_sh(col, .45), core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .04)

def duffel(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, **k):
    body = spline([(x - s * .5, y), (x - s * .55, y - s * .3), (x - s * .35, y - s * .45), (x + s * .35, y - s * .45), (x + s * .55, y - s * .3), (x + s * .5, y)], t=.6)
    form(p, body, PAL["duffel"], light=L, shade=_sh(PAL["duffel"], .5), core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .2)
    p.stroke([(x - s * .45, y - s * .3), (x + s * .45, y - s * .3)], ink * .5, ink * .5, "#2a3020", alpha=.8, taper=(0, 0))
    p.stroke([(x - s * .25, y - s * .45), (x - s * .1, y - s * .7), (x + s * .1, y - s * .7), (x + s * .25, y - s * .45)], s * .05, s * .05, "#2a3020", taper=(0, 0))

def confetti_popper(p, x, y, s, ang=0.0, popped=False, L=(-.4, -.5, .75), rd=(1, -.3), ink=6, rim=RIM, **k):
    T = _T(x, y, ang)
    form(p, poly([T(-s * .12, 0), T(s * .12, 0), T(s * .2, -s), T(-s * .2, -s)]), "#e8c040", light=L, shade="#a08020", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=s * .05)
    if popped:
        r_ = np.random.default_rng(8)
        for _ in range(30):
            q = T(r_.uniform(-s * .8, s * .8), -s * r_.uniform(1.1, 2.4))
            p.flat(ellipse(q[0], q[1], s * .05, s * .025, rot=r_.uniform(0, 180)), ["#28b8c8", "#f2d04a", "#3c6ee0", "#f0a0c0", "#9a6ad8", "#f09a3a"][r_.integers(6)])

def blanket(p, x, y, w, h, L=(-.4, -.5, .75), rd=(1, -.3), ink=8, rim=RIM, col="#8a6a8a", folded=False, **k):
    if folded:
        box3(p, x, y, w, h * .3, h * .5, col, L, rd, ink, rim)
        return
    shp = spline([(x - w / 2, y), (x - w * .45, y - h * .9), (x, y - h), (x + w * .45, y - h * .85), (x + w / 2, y)], t=.5)
    m = form(p, shp, col, light=L, shade=_sh(col, .45), core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=4, ink=ink, ink_col=INK_W, R=h * .3)
    for j in range(3): p.stroke([(x - w * .3 + j * w * .25, y - h * .85), (x - w * .25 + j * w * .25, y - h * .1)], w * .03, w * .015, _sh(col, .4), alpha=.5, clip=m.full(), taper=(.2, .3))


def orange(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, **k):
    """one orange (centre x, y; diameter s), a tiny leaf"""
    ink = ink if ink is not None else max(2, s * .05)
    form(p, ellipse(x, y, s * .5, s * .48), "#f0902a", light=L, shade="#b04a16", core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=max(2, s * .05),
         ink=ink, ink_col=INK_W, R=s * .3, spec=(.25, 14))
    p.flat(ellipse(x + s * .1, y - s * .46, s * .14, s * .06, rot=-25), "#4a7a3a")

def fruit_bowl(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, **k):
    """a wide ochre bowl of oranges and two green apples (x, y = the bowl's foot; s = its width)"""
    ink = ink if ink is not None else max(2, s * .03)
    for (dx, dy, c1, c2) in ((-.22, -.42, "#f0902a", "#b04a16"), (.2, -.44, "#8ab84a", "#4a7a2a"), (0, -.55, "#f0902a", "#b04a16"), (-.05, -.38, "#f09a3a", "#b04a16")):
        form(p, ellipse(x + dx * s, y + dy * s, s * .2, s * .19), c1, light=L, shade=c2, core=.1, grad=.8, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .12)
    bowl = poly([(x - s * .5, y - s * .38), (x + s * .5, y - s * .38), (x + s * .3, y - s * .04), (x + s * .12, y), (x - s * .12, y), (x - s * .3, y - s * .04)])
    form(p, bowl, PAL["fruit_bowl"], light=L, shade="#8a4a1a", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=s * .2)

def dash_clock(p, x, y, h, text="4:00", col=None):
    """the dashboard clock's glowing digits (the ONE allowed in-world text with the bubble): centre x, y, digit height h"""
    col = col or PAL["dash_clock"]
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    f = font(h * 1.35, "ARLRDBD.TTF"); tw = f.measureText(text)
    c.drawString(text, x - tw / 2, y + h * .5, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, 1)))
    a_ = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)[..., 3] / 255
    glow = cv2.GaussianBlur(a_, (0, 0), max(2, h * .25))
    p.over_box(Mask(np.clip(glow * .6, 0, 1), 0, 0), np.full((H, W, 3), D.C(col), np.float32), np.clip(glow * .6, 0, 1))
    p.over_box(Mask(a_, 0, 0), np.full((H, W, 3), mix(col, "#ffffff", .5), np.float32), a_)

PROPS = dict(orange=orange, fruit_bowl=fruit_bowl, shaker=shaker, console=console, boba=boba, ringlight_phone=ringlight_phone, mug=mug, travel_mug=lambda p, x, y, s, *a, **k: mug(p, x, y, s * .8, *a, col="#3a6a8a", **k),
             coffee_cup=coffee_cup, box=cardboard_box, office_box=office_box, grocery_bag=grocery_bag, tissue_box=tissue_box, ice_cream=ice_cream,
             wallet=wallet, blank_card=blank_card, bill_folder=bill_folder, cake=cake, blower=blower, calendar=calendar, printouts=printouts,
             lamp=lamp, pot_plant=pot_plant, folder=folder, tie=tie, duffel=duffel, confetti_popper=confetti_popper, blanket=blanket,
             phone=phone, smartwatch=smartwatch, key_loop=key_loop, headphones=lambda p, x, y, s, *a, **k: over_ear_phones(p, x, y, s, k.get("L", (-.4, -.5, .75)), k.get("rd", (1, -.3))))

def prop(name, p, *a, **k):
    """prop(name, plane, x, y, size, ...): every story prop by name (PROPS): shaker, console, boba, ringlight_phone, mug, travel_mug,
    coffee_cup, box (taped cardboard), office_box, grocery_bag (kind bread|oranges), tissue_box, ice_cream, wallet, blank_card, bill_folder,
    cake (lit, candles), blower (unroll, droop, col), calendar (flip), printouts (n), lamp (on), pot_plant (grow), folder, tie, duffel,
    confetti_popper (popped), blanket (w, h, folded), phone, smartwatch, key_loop, headphones. See each function for its arguments."""
    if name not in PROPS: raise KeyError("prop: unknown %r (one of %s)" % (name, ", ".join(sorted(PROPS))))
    return PROPS[name](p, *a, **k)

class prop_hold:
    """a hold= callable for an arm dict: draws prop `name` at the ball hand (+dx, dy px), args after (x, y) as given (stable repr: kept
    figure keys use it)"""
    def __init__(self, name, dx=0.0, dy=0.0, *a, **k): self.name, self.dx, self.dy, self.a, self.k = name, dx, dy, a, k
    def __call__(self, p, hand): prop(self.name, p, hand[0] + self.dx, hand[1] + self.dy, *self.a, **self.k)
    def __repr__(self): return "prop_hold(%r,%r,%r,%r,%r)" % (self.name, self.dx, self.dy, self.a, sorted(self.k.items()))


# ====================================================================== the named drawings (beats_full.json actor drawings -> cast kwargs)
class key_hold:
    """a hold for the spare key on its tan-and-green rope-cord loop: kind 'in_palm' (lying on an open palm), 'closed' (only the cord
    peeking out of a closed ball hand), 'turned' (in a lock, the loop swinging: ang)"""
    def __init__(self, kind="in_palm", ang=0.0, w=None): self.kind, self.ang, self.w = kind, ang, w
    def __call__(self, p, hand):
        x, y, hr = hand[0], hand[1], hand[2] if len(hand) > 2 else 40
        w = self.w or hr * 1.6
        if self.kind == "closed":
            p.stroke([(x + hr * .4, y + hr * .55), (x + hr * .75, y + hr * 1.1), (x + hr * .55, y + hr * 1.5)], max(3, w * .07), max(3, w * .07), PAL["rope_tan"], taper=(0, 0))
            p.stroke([(x + hr * .45, y + hr * .6), (x + hr * .8, y + hr * 1.12)], max(1.5, w * .03), max(1.5, w * .03), PAL["rope_green"], taper=(0, 0))
        else:
            key_loop(p, x, y - hr * (.75 if self.kind == "in_palm" else 0), w, ang=self.ang if self.kind == "turned" else -70)
    def __repr__(self): return "key_hold(%r,%r,%r)" % (self.kind, self.ang, self.w)

def drawing(actor, name, hx=None, hy=None, r=None):
    """the cast kwargs for a named drawing in beats_full.json (actor: max | theo | gym .. beats | six), merged over each actor's defaults.
    Pass them on: FC.max_hero(p, hx, hy, r, **FC.drawing('max', 'orange_hold')). Unknown names raise KeyError (the list is DRAWINGS).
    Shot-specific camera angles (yaw, pitch) are in the entries; position, size, L, rd stay the shot's."""
    d = DRAWINGS[actor][name]
    return dict(d)

DRAWINGS = dict(
    max=dict(
        hang_brace_34FR_low=dict(pose="hang", yaw=30, pitch=-12, spec=HSPEC(mouth="smile", eyes="open", look=(.2, -.6))),
        hang_grin_34FR_low=dict(pose="hang", yaw=30, pitch=-12, spec=HSPEC(mouth="laugh", eyes="happy", look=(.2, -.6))),
        drop_oh=dict(pose="hang", yaw=30, pitch=-12, spec=HSPEC(mouth="o", eyes="wide", brows="up", look=(.1, -.7))),
        slip_drop=dict(pose="hang", yaw=20, pitch=-14, spec=HSPEC(mouth="o", eyes="wide", brows="up", look=(0, -.8))),
        pyjamas_wheel_34FR=dict(look="pyjamas", pose="wheel", yaw=30, spec=HSPEC(mouth="smile", eyes="happy")),
        pyjamas_wheel_free=dict(look="pyjamas", pose="offer", yaw=30, spec=HSPEC(mouth="smile", eyes="happy"), holds=(prop_hold("travel_mug", 0, -10, 70), None)),
        cake_carry_34FL=dict(look="warm", pose="carry", yaw=-30, spec=HSPEC(mouth="laugh", eyes="happy")),
        box_sit_photo_down=dict(look="worn", pose="phone", yaw=20, pitch=18, spec=HSPEC(mouth="flat", eyes="half", lid=.45, brows="sad", look=(0, .8))),
        hand_closed=dict(look="worn", pose="palm", yaw=15, spec=HSPEC(mouth="flat", eyes="open", brows="up", look=(0, .7)), holds=(key_hold("closed"), None)),
        key_in_palm=dict(look="worn", pose="palm", yaw=15, spec=HSPEC(mouth="o", eyes="open", brows="up", look=(0, .7)), holds=(key_hold("in_palm"), None)),
        door_key_turned=dict(look="feet", pose="offer", yaw=25, spec=HSPEC(mouth="smile", eyes="happy"), holds=(key_hold("turned", 25), None)),
        smile_half=dict(look="feet", pose="mug", yaw=20, spec=HSPEC(mouth="smirk", eyes="happy", lid=.2)),
        orange_hold=dict(look="worn", pose="hold", yaw=-20, spec=HSPEC(mouth="smile", eyes="open", look=(0, .5)), holds=(prop_hold("orange", 0, -14, 95), None)),
    ),
    theo=dict(
        hidden_willow=dict(pose="tug", yaw=-35, spec=HSPEC(mouth="flat", eyes="half")),
        brace=dict(pose="tug", yaw=-30, spec=HSPEC(mouth="flat", eyes="open", brows="calm")),
        brace_deep=dict(pose="haul", yaw=-30, lean=-.15, spec=HSPEC(mouth="grit", eyes="squint", brows="calm")),
        brace_face_light=dict(pose="tug", yaw=-15, pitch=-6, spec=HSPEC(mouth="flat", eyes="open", brows="calm", look=(.3, -.2))),
        sleeve_regrip=dict(pose="regrip", yaw=-25, spec=HSPEC(mouth="flat", eyes="open", brows="calm")),
        ots_regrip=dict(pose="regrip", yaw=-150, spec=HSPEC(mouth="flat", eyes="open")),
        ots_orange_given=dict(pose="offer", yaw=-150, spec=HSPEC(mouth="smile", eyes="open"), holds=(prop_hold("orange", 0, -14, 95), None)),
        plant_lean=dict(pose="haul", yaw=-20, lean=-.2, spec=HSPEC(mouth="flat", eyes="open", brows="calm")),
        pat_knot=dict(pose="pat", yaw=-10, knot=True, spec=HSPEC(mouth="smile", eyes="open", brows="calm", look=(0, .6))),
        haul=dict(pose="haul", yaw=-10, knot=True, lean=-.12, knot_kw=dict(cinched=True), spec=HSPEC(mouth="grit", eyes="squint", brows="calm")),
    ),
    six=dict(
        tug=dict(pose="tug", yaw=-30, spec=HSPEC(mouth="grit", eyes="squint", brows="angry")),
        tug_heroic=dict(pose="tug", yaw=-30, lean=-.1, spec=HSPEC(mouth="grit", eyes="squint", brows="angry")),
        pocket=dict(pose="pocket", yaw=-20, spec=HSPEC(mouth="smile", eyes="half", look=(.6, .3))),
        blowers_half=dict(pose="blow", yaw=0, hat=True, spec=HSPEC(mouth="purse", eyes="happy")),
        blowers=dict(pose="blow", yaw=0, hat=True, spec=HSPEC(mouth="purse", eyes="happy")),
    ),
)
# 'blowers_half': the blower itself is the shot's: FC.blower(p, x, y, s, unroll=.5) at the mouth (anchors['head']); 'pocket': the phone
# half into the hip pocket is FC.phone(...) at the near hand, rotated 80 degrees, the lower half clipped by the jeans (draw it before the body).

def _todo(name):
    raise NotImplementedError("friends_cast.%s: Artist A has not delivered it yet" % name)

class _Layout:
    CAMS = (); TOD = ()
    def cam(self, name): _todo("%s.cam" % type(self).__name__)
    def render(self, cam, tod, **opts): _todo("%s.render" % type(self).__name__)

# ====================================================================== THE ROPE WORLD (one 3D layout; A)
# world: metres, y up, the water surface y = 0 (pond floor -0.22: SHALLOW, ankle-deep for the duck), the bank top y = BANK_H (about 1 m),
# the bank's water edge runs along x at z = _zedge(x) (the pond is z < edge, toward the R_CAM side); the bank face rises over .35 m of z.
# NOTE the Cam convention: looking along +z, world +x is screen LEFT.
BANK_H = 1.0
POND_FAR = -26.0                 # the far shore of the pond (a low grass bank at y .35 beyond it)
def _zedge(x): return .18 * np.sin(np.asarray(x, np.float64) * .37 + 1.1) + .06 * np.sin(np.asarray(x, np.float64) * 1.3)
LINE_DIR = unit(v3(.697, 0, .717))      # the line of seven along the bank top, from the lip away to the willow (R_CAM: up-left)
N_IN = unit(v3(-.717, 0, .697))         # level, at right angles to the line, inland (away from the pond); -N_IN = toward the pond
LIP = v3(0.0, BANK_H, float(_zedge(0.0)) + .33)    # where the rope comes over the bank lip (R_CAM about x 560, y 600)
MAX_HEAD = LIP + v3(.32, -.55, -.4)     # Max hanging on the bank face: his head (R_CAM about x 340, y 840), hands up at the lip
MAX_HANG = MAX_HEAD + v3(-.02, -.3, .05)  # his chest
MAX_FEET = v3(.28, .3, float(_zedge(.28)) - .02 + .29 * .52)   # his trainers braced on the muddy face
MAX_STAND = LIP + v3(.25, 0, .25)       # Max standing dry on the bank top by the lip (45, 52)
def station(i):
    """the rope stations on the bank top: 0..5 = the six (FRIENDS order, gym nearest the lip), 6 = Theo at the willow end"""
    d = 1.55 + 1.35 * i if i < 6 else 10.6
    return LIP + LINE_DIR * d
WILLOW = station(6) + LINE_DIR * 2.2 - N_IN * .3
DUCK = v3(-1.0, 0.0, -1.1)
ROPE_SUN = {   # tod -> sun direction (world, TO the sun), colour, strength, sky stops (top, mid, horizon), ambient, haze
    "golden":      dict(sun=None, col="#ffcf8a", k=1.0, sky=("#7d9ab8", "#f0c890", "#ffe4b0"), amb="#8a8aa8", haze="#ffdcaa", snow=0.0),
    "golden_snow": dict(sun=None, col="#ffd8a0", k=.9, sky=("#8aa0bc", "#ecc8a0", "#fbe6c8"), amb="#9a9ab4", haze="#f4e2cc", snow=1.0),
    "timelapse":   dict(sun=None, col="#ffcf8a", k=1.0, sky=("#7d9ab8", "#f0c890", "#ffe4b0"), amb="#8a8aa8", haze="#ffdcaa", snow=0.0),
}

class RopeWorld(_Layout):
    """THE ROPE WORLD as ONE 3D layout: a park duck pond at golden hour. A LOW grassy bank (BANK_H, about 1 m) with its muddy face and
    roots over a SHALLOW pond (ankle-deep: the duck stands in it, pebbles show through), reeds and lily pads at the edge, the WILLOW at the
    far end of the line, a ring of soft far trees; the low sun behind the willow (each lens may cheat the sun behind its subject: CAMS).
    NEVER height, drops, clouds below, bridges, rooftops, windows, tracks or deep water. The water under the bank lies in the bank's COOL
    SHADOW (the caption field under LET GO, SOON, WON'T).
    RopeWorld.cam(name) -> Cam for ROPE_CAMS; RopeWorld.cam_at(eye, target, f, cx, cy). RopeWorld().render(cam, tod, rope=None,
    footprints=0, snow=None, sun=None, sun_k=1.0, front_depth=None, willow=True, reeds=True, show_duck=False, phase=0.0, lily=True) -> dict(img (H, W, 3
    float), occl (bright sky/light mask for the light pass), depth, pts (named screen points), L (light-pass dict), cam, sun_xy, horizon,
    front (rgb, a) = layout pieces nearer than front_depth to draw OVER the figures (reeds, fronds), sky_mask, water_mask).
    pts: lip, max_hang, st0..st6 (stations), willow, duck, line_far, lip_l, lip_r. world points: station(i), LIP, MAX_HANG, WILLOW, DUCK.
    rope_path(cam, world_pts) -> screen points; RopeWorld.pt(cam, P)."""
    _S6 = station(6)
    CAMS = {  # name: (eye, target, f, sun override or None = behind the target as seen from the eye)
        "R_CAM":      ((-1.25, .21, -2.10), (1.84, .21, 4.04), 1295.0, None),
        "TOE_CAM":    ((0.0, .10, -1.10), (.2, .32, .30), 1000.0, None),
        "LINE_FRONT": (tuple(station(0) - N_IN * 1.7 + v3(0, 1.3, 0)), tuple(station(0) + LINE_DIR * .5 + v3(0, 1.25, 0)), 1000.0, None),
        "FAR_END":    (tuple(_S6 - LINE_DIR * 2.4 - N_IN * .6 + v3(0, .3, 0)), tuple(_S6 + v3(0, 1.5, 0)), 1000.0, None),
        "FAR_OTS":    (tuple(_S6 + LINE_DIR * .5 + N_IN * .3 + v3(0, 2.3, 0)), tuple(LIP + LINE_DIR * 3.0), 1000.0, None),
        "BANK_HIGH":  (tuple(LIP + LINE_DIR * 7.0 + N_IN * 3.0 + v3(0, 4.5, 0)), tuple(LIP + LINE_DIR * 2.5), 900.0, None),
        "LOW_WATER":  ((-.2, .12, -1.0), tuple(MAX_HEAD + v3(0, .2, 0)), 1000.0, None),
        "ROPE_HIGH":  (tuple(_S6 + LINE_DIR * .8 - N_IN * 2.2 + v3(0, 5.0, 0)), tuple(LIP + LINE_DIR * 2.0), 820.0, None),
        "THEO_LOW":   (tuple(_S6 + N_IN * 1.5 - LINE_DIR * .4 + v3(0, .45, 0)), tuple(_S6 + v3(0, 1.95, 0)), 950.0, None),
        "KNOT_CLOSE": (tuple(_S6 + N_IN * 1.15 - LINE_DIR * .3 + v3(0, 1.1, 0)), tuple(_S6 + v3(0, 1.15, 0)), 1100.0, None),
    }
    del _S6

    @staticmethod
    def cam(name, cx=540.0, cy=960.0, zoom=1.0):
        c = RopeWorld.CAMS[name]
        cm = Cam(c[0], c[1], f=c[2] * zoom, cx=cx, cy=cy); cm.name = name; cm.sun = c[3]; return cm

    @staticmethod
    def cam_at(eye, target, f=1000.0, cx=540.0, cy=960.0, roll=0.0, up=(0, 1, 0), sun=None):
        cm = Cam(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll); cm.name = "custom"; cm.sun = sun; return cm

    @staticmethod
    def pt(cam, P): return cam.pt(P) if cam.depth(P) > .02 else (-9999.0, -9999.0)

    @staticmethod
    def rope_path(cam, pts): return [RopeWorld.pt(cam, P) for P in pts]

    def _sky(self, d, S):
        """sky colour for unit ray directions d (..., 3): banded gradient, soft cloud streaks, the sun's warm halo"""
        el = np.clip(d[..., 1], -.2, 1)
        top, mid, hor = (np.array(D.C(c), np.float32) for c in S["sky"])
        t = np.clip(el / .45, 0, 1)[..., None]
        col = hor * (1 - np.clip(t * 2.2, 0, 1)) + mid * np.clip(t * 2.2, 0, 1)
        col = col * (1 - np.clip((t - .45) * 1.8, 0, 1)) + top * np.clip((t - .45) * 1.8, 0, 1)
        az = np.arctan2(d[..., 0], d[..., 2])
        n1 = _vn(az * 3.0, el * 9.0, 2) * .6 + _vn(az * 7.0, el * 26.0, 5) * .4
        band = np.clip(np.sin(el * 34 + n1 * 3.0) * .5 + .5, 0, 1) ** 3 * np.clip(1 - el * 3.0, 0, 1) * np.clip(el * 12, 0, 1)
        col = col * (1 - .1 * band[..., None]) + np.array([1.0, .86, .7], np.float32) * (.12 * band[..., None])
        sd = unit(v3(*S["sun"])).astype(np.float32)
        cs = np.clip(d[..., 0] * sd[0] + d[..., 1] * sd[1] + d[..., 2] * sd[2], -1, 1)
        halo = (np.exp((cs - 1) * 9) * .55 + np.exp((cs - 1) * 60) * .6)[..., None]
        col = col + np.array(D.C(S["col"]), np.float32) * halo * S["k"]
        col = col * (1 + .045 * (n1[..., None] - .5))
        return col

    def render(self, cam, tod="golden", rope=None, footprints=0, snow=None, sun=None, sun_k=1.0, front_depth=None, willow=True, reeds=True,
               show_duck=False, phase=0.0, lily=True, lipgrass=True):
        S = dict(ROPE_SUN[tod])
        sv = sun or getattr(cam, "sun", None)
        if sv is None:      # the depthlight rule: the low sun BEHIND the subject, a little off-axis so it never sits dead behind a head
            fh = unit(v3(cam.fwd[0], 0, cam.fwd[2])); fh = rotv(fh, v3(0, 1, 0), 14)
            sv = tuple(fh * .985 + v3(0, .17, 0))
        S["sun"] = sv
        if tod == "timelapse":       # one swing of the light: never under 45 % of golden in linear light
            S["k"] = 1.0 - .5 * math.sin(math.pi * phase)
        S["k"] *= sun_k
        snow_k = S["snow"] if snow is None else snow
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        d = cam.fwd.astype(np.float32)[None, None, :] + cam.r.astype(np.float32)[None, None, :] * dx[..., None] + cam.u.astype(np.float32)[None, None, :] * dy[..., None]
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = cam.e.astype(np.float32)
        INF = np.float32(1e9)
        best = np.full((H, W), INF, np.float32); mat = np.zeros((H, W), np.int8)
        def take(t, ok, mid):
            ok = ok & (t > 1e-3) & (t < best)
            best[ok] = t[ok]; mat[ok] = mid
        with np.errstate(divide="ignore", invalid="ignore"):
            # 1 water (y = 0) between the far shore and the bank edge
            t = -e[1] / d[..., 1]; P = e + d * t[..., None]
            take(t, (P[..., 2] < _zedge(P[..., 0]) + .02) & (P[..., 2] > POND_FAR) & (e[1] > 0), 1)
            # 2 the bank top (y = BANK_H), seen only from above it
            if e[1] > BANK_H:
                t = (BANK_H - e[1]) / d[..., 1]; P = e + d * t[..., None]
                take(t, P[..., 2] > _zedge(P[..., 0]) + .35, 2)
            # 3 the bank face: z - .29 (y + .22) = edge(x) - .02 ; two fixed-point passes for the wiggle
            ze = np.full((H, W), float(_zedge(e[0])), np.float32)
            for _ in range(3):
                den = d[..., 2] - .29 * d[..., 1]
                t = (ze - .02 + .29 * (e[1] + .22) - e[2]) / den; P = e + d * t[..., None]
                ze = _zedge(P[..., 0]).astype(np.float32)
            take(t, (P[..., 1] >= -.25) & (P[..., 1] <= BANK_H + .01) & (np.abs(P[..., 0]) < 80), 3)
            # 4 the far shore (y = .35 beyond the pond)
            t = (.35 - e[1]) / d[..., 1]; P = e + d * t[..., None]
            take(t, (P[..., 2] <= POND_FAR) & (e[1] > .35), 4)
            if e[1] <= .35:
                t = (POND_FAR - e[2]) / d[..., 2]; P = e + d * t[..., None]
                take(t, (P[..., 1] < .35) & (P[..., 1] > -.2), 4)
            # 5 the ring of far trees: a cylinder about the scene, height varies with the angle
            c0 = np.array([2.0, 0, 2.0], np.float32); Rr = 48.0
            ox, oz = e[0] - c0[0], e[2] - c0[2]
            a_ = d[..., 0] ** 2 + d[..., 2] ** 2; b_ = 2 * (ox * d[..., 0] + oz * d[..., 2]); cc = ox * ox + oz * oz - Rr * Rr
            t = (-b_ + np.sqrt(np.maximum(b_ * b_ - 4 * a_ * cc, 0))) / (2 * a_); P = e + d * t[..., None]
            ang = np.arctan2(P[..., 0] - c0[0], P[..., 2] - c0[2])
            th = 4.2 + 2.6 * _vn(ang * 6, 0 * ang, 7) + 1.6 * _vn(ang * 19, 0 * ang, 3) + 1.2 * np.abs(np.sin(ang * 23))
            gy = np.where(np.cos(ang) < -.3, .35, BANK_H)
            take(t, (P[..., 1] < gy + th) & (P[..., 1] > gy - .5), 5)
        P = e + d * np.where(best < INF, best, 400)[..., None]
        Px, Py, Pz = P[..., 0], P[..., 1], P[..., 2]
        sd = unit(v3(*S["sun"])).astype(np.float32)
        sun_col = np.array(D.C(S["col"]), np.float32) * S["k"]
        amb = np.array(D.C(S["amb"]), np.float32)
        img = self._sky(d, S).astype(np.float32)
        n_a = _vn(Px * 1.3, Pz * 1.3, 1); n_b = _vn(Px * 4.1 + 9, Pz * 4.1, 2); n_c = _vn(Px * 13.0, Pz * 13.0 + 4, 3)
        # ---- grass (top and far shore): albedo noise, blade streaks, back light, the willow's shadow, snow
        gm = (mat == 2) | (mat == 4)
        if gm.any():
            g0, g1, g2 = (np.array(D.C(c), np.float32) for c in (PAL["grass_gold"], PAL["grass_sh"], "#cfd070"))
            alb = g0 * (1 - .35 * n_a[..., None]) + g1 * (.35 * n_a[..., None])
            alb = alb * (.86 + .22 * n_b[..., None])
            dist = np.clip(best / 30.0, 0, 1)
            streak = _vn(xx * .9 / (1 + best * .02), yy * .12 / (1 + best * .02), 11)
            alb = alb * (1 + (streak[..., None] - .5) * .32 * (1 - dist[..., None]))
            alb = alb + (g2 - alb) * (np.clip(n_c - .6, 0, 1)[..., None] * .45 * (1 - dist[..., None]))
            sh = np.ones((H, W), np.float32)
            if willow:
                wc = WILLOW + v3(0, 3.6, 0)
                v = wc.astype(np.float32) - P; tt = (v * sd).sum(-1); q = v - sd * tt[..., None]
                dd = np.sqrt((q ** 2).sum(-1))
                sh = np.where(tt > 0, 1 - .62 * (1 - D.smoothstep(2.6, 3.6, dd + .5 * _vn(Px * 2, Pz * 2, 8))), 1)
            lit = amb * .55 + sun_col * (.62 * sh)[..., None]
            col = alb * lit * 1.25
            if snow_k > 0:
                sn = np.clip((_vn(Px * 2.2, Pz * 2.2, 13) - .35) * 3.0, 0, 1) * snow_k
                scol = np.array(D.C(PAL["snow"]), np.float32) * (amb * .5 + sun_col * .5 * sh[..., None]) * 1.15
                col = col * (1 - sn[..., None]) + scol * (.92 + .1 * n_b[..., None]) * sn[..., None]
            img = np.where(gm[..., None], col, img)
        # ---- the bank face: mud, roots, a grass lip; in the bank's own shade (the sun is behind it)
        fm = mat == 3
        if fm.any():
            strata = _vn(Px * .8, Py * 14.0, 21) * .6 + _vn(Px * 6.0, Py * 30.0, 22) * .4
            streak = _vn(Px * 22.0, Py * 1.5, 23)
            mud = np.array(D.C(PAL["bank_mud"]), np.float32) * (.62 + .5 * strata[..., None]) * (.85 + .3 * streak[..., None])
            lip = D.smoothstep(BANK_H - .14, BANK_H - .02, Py)[..., None]
            gr = np.array(D.C(PAL["grass_sh"]), np.float32) * (.85 + .3 * n_c[..., None])
            alb = mud * (1 - lip) + gr * lip
            wet = (1 - D.smoothstep(.0, .18, Py))[..., None]
            alb = alb * (1 - .35 * wet)
            col = alb * (amb * .62 + sun_col * .1) * 1.2
            img = np.where(fm[..., None], col, img)
        # ---- water: sky mirror, ripples, the bottom through shallow water, the bank's cool shadow, lily pads
        wm = mat == 1
        if wm.any():
            rip = _vn(Px * 2.5, Pz * 7.0, 31) * .6 + _vn(Px * 7.0, Pz * 18.0, 32) * .4
            rd_ = d.copy(); rd_[..., 1] = np.abs(rd_[..., 1]); rd_[..., 0] += (rip - .5) * .09; rd_[..., 2] += (rip - .5) * .05
            rd_ /= np.linalg.norm(rd_, axis=2, keepdims=True)
            refl = self._sky(rd_, S)
            fres = (.25 + .75 * (1 - np.abs(d[..., 1])) ** 4)[..., None]
            bot = np.array(D.C("#6a6448"), np.float32) * (.75 + .35 * _vn(Px * 5, Pz * 5, 33)[..., None])
            peb = (_vn(Px * 14, Pz * 14, 34) > .72)[..., None]
            bot = np.where(peb, bot * 1.35, bot)
            col = refl * fres + bot * (1 - fres) * (amb * .6 + sun_col * .3)
            edge_d = _zedge(Px) - Pz
            shade = (1 - D.smoothstep(.0, 3.6, edge_d)) * .75 + .25
            cool = np.array(D.C(PAL["water_shade"]), np.float32)
            col = col * (1 - shade[..., None] * .78) + cool * (shade[..., None] * .78) * (.85 + .3 * rip[..., None])
            glint = np.clip((rip - .74) * 6, 0, 1) * (1 - shade) * S["k"]
            col = col + np.array([1.0, .85, .6], np.float32) * (glint[..., None] * .35)
            col = col * (1 - .05 * D.smoothstep(4, 30, best)[..., None])
            img = np.where(wm[..., None], col, img)
        # ---- the far trees: soft, hazy, warm rims on the sun side
        tm = mat == 5
        if tm.any():
            tc = np.array(D.C("#4e6a46"), np.float32) * (.75 + .45 * _vn(Px * .9 + Pz * .9, Py * 1.4, 41)[..., None])
            hz = np.array(D.C(S["haze"]), np.float32)
            col = tc * (amb * .7 + sun_col * .25) * 1.1
            col = col * .45 + hz * .55 * (amb * .3 + sun_col * .75)
            img = np.where(tm[..., None], col, img)
        # distance haze over everything not sky
        dist = np.clip(best / 60.0, 0, 1)
        hz = np.array(D.C(S["haze"]), np.float32) * (.5 + .5 * S["k"])
        img = np.where((mat > 0)[..., None], img * (1 - .45 * dist[..., None]) + hz * (.45 * dist[..., None]), img)
        # ink where materials meet (a drawn place)
        edge = cv2.Canny((mat.astype(np.uint8) * 40), 10, 20) > 0
        edge = cv2.GaussianBlur(cv2.dilate(edge.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), .8) * .5
        edge *= (best < 30).astype(np.float32)
        img = img * (1 - edge[..., None]) + np.array(INK_W, np.float32) * edge[..., None]
        depth = np.where(best < INF, best, 1e4).astype(np.float32)
        # ---- objects, painter's order: the willow, reeds, lily pads, footprints, the duck
        back, front = Plane(), Plane()
        fd = front_depth if front_depth is not None else -1.0
        objs = []
        Lc = cam.light(sd)
        rdc = (Lc[0], Lc[1])
        if willow and cam.depth(WILLOW) > .3: objs.append((cam.depth(WILLOW), "willow", WILLOW))
        if reeds:
            for i, rx_ in enumerate(np.arange(-9.0, 12.0, 1.35)):
                if abs(rx_ - .3) < 1.0: continue          # a gap where Max hangs
                z0 = float(_zedge(rx_)) - .08 - .35 * ((i * 7) % 3) / 2
                P0 = v3(rx_ + .3 * math.sin(i * 2.3), 0, z0)
                if cam.depth(P0) > 1.6: objs.append((cam.depth(P0), "reeds", (P0, i)))
        if lily:
            for i in range(14):
                P0 = v3(-7 + 1.3 * i + .6 * math.sin(i * 3.1), 0.0, float(_zedge(-7 + 1.3 * i)) - 1.2 - 2.4 * ((i * 5) % 4) / 3)
                if cam.depth(P0) > .3: objs.append((cam.depth(P0), "lily", (P0, i)))
        for i in range(footprints):
            P0 = station(i)
            if cam.depth(P0) > .3: objs.append((cam.depth(P0) + 50, "prints", (P0, i)))   # flat on the ground: under everything else
        if show_duck and cam.depth(DUCK) > .3: objs.append((cam.depth(DUCK), "duck", DUCK))
        if lipgrass: objs.append((1e5, "bankface", None))
        objs.sort(key=lambda o: -o[0])
        for dep, kind, arg in objs:
            pl = front if (0 < dep < fd and kind != "prints") else back
            if kind == "willow": self._willow(pl, cam, arg, S, Lc, rdc, snow_k)
            elif kind == "reeds": self._reeds(pl, cam, arg[0], arg[1], S, Lc, rdc)
            elif kind == "lily": self._lily(pl, cam, arg[0], arg[1], S)
            elif kind == "prints": self._prints(pl, cam, arg[0], arg[1], snow_k)
            elif kind == "bankface": self._bankface(pl, cam, S, snow_k)
            elif kind == "duck":
                xy = cam.pt(arg); s_ = cam.rad(arg, .5)
                duck(pl, xy[0], xy[1], s_, Lc, rdc, look="down", facing=1)
        img = D.compose([(back, {})], base=img)
        sky_mask = (mat == 0).astype(np.float32)
        occl = np.clip(1 - cv2.GaussianBlur(sky_mask, (0, 0), 3), 0, 1)
        occl = np.clip(np.maximum(occl, back.a), 0, 1)
        sx, sy = cam.pt(cam.e + sd * 100) if (sd @ cam.fwd) > 0 else (-9999.0, -9999.0)
        hz_y = cam.pt(cam.e + unit(v3(cam.fwd[0], 0, cam.fwd[2])) * 300)[1]
        pts = dict(lip=self.pt(cam, LIP), max_hang=self.pt(cam, MAX_HANG), max_head=self.pt(cam, MAX_HEAD), max_feet=self.pt(cam, MAX_FEET),
                   max_stand=self.pt(cam, MAX_STAND), willow=self.pt(cam, WILLOW), duck=self.pt(cam, DUCK),
                   line_far=self.pt(cam, LIP + LINE_DIR * 12), willow_top=self.pt(cam, WILLOW + v3(0, 5.2, 0)))
        for i in range(7): pts["st%d" % i] = self.pt(cam, station(i))
        L = dict(core=[], glow=[], haze=[[int(hz_y - 260), int(hz_y + 140), tuple(np.array(D.C(S["haze"]), float) * 1.0), .18]], vig=.14)
        if -300 < sx < W + 300 and -300 < sy < H + 300:
            L["glow"].append((sx, sy, 620, tuple(np.array(D.C(S["col"]), float)), .45 * S["k"]))
            L["core"].append((sx, sy, 110, (1.0, .95, .8), .7 * S["k"]))
            L["rays"] = dict(src=(sx, sy), mask=sky_mask * (1 - back.a), k=.32 * S["k"], length=.6, tint=(1, .82, .55))
        return dict(img=np.clip(img, 0, 1.5).astype(np.float32), occl=occl.astype(np.float32), depth=depth, pts=pts, L=L, cam=cam,
                    sun_xy=(float(sx), float(sy)), horizon=float(hz_y), front=(front.rgb, front.a), sky_mask=sky_mask, water_mask=wm.astype(np.float32),
                    mat=mat, light=Lc, rim_dir=rdc, sun=tuple(float(v) for v in sd), S=S)

    def _willow(self, pl, cam, P0, S, Lc, rdc, snow_k):
        """the WILLOW: a leaning trunk, a broad dark crown and a curtain of hanging fronds lit gold at their edges"""
        base = cam.pt(P0); top = cam.pt(P0 + v3(.6, 3.4, .2)); rr = cam.rad(P0, 1.0)
        if base[0] < -9000: return
        tr = D.taper_poly([base, ((base[0] + top[0]) / 2 + rr * .15, (base[1] + top[1]) / 2), top], rr * .5, rr * .26, taper=(0, 0))
        form(pl, tr, "#4a3a2e", light=Lc, shade="#241a16", core=.1, grad=.8, rim=S["col"], rim_dir=rdc, rim_px=max(2, rr * .04), ink=max(2, rr * .05), ink_col=INK_W, R=rr * .2)
        for k in range(3):
            pl.stroke([(base[0] + rr * (-.1 + .1 * k), base[1] - rr * .2), (top[0] + rr * (-.05 + .08 * k), top[1] + rr * .5)], max(1.5, rr * .02), 1, "#1e1612", alpha=.6, taper=(.2, .3))
        c = cam.pt(P0 + v3(.5, 4.6, .2)); cr = cam.rad(P0, 2.4)
        r_ = np.random.default_rng(12)
        crown = []
        for k in range(16):       # the crown: soft lumps, dark inside, warm-rimmed toward the low sun
            q = (c[0] + r_.uniform(-1, 1) * cr * .85, c[1] + r_.uniform(-.55, .35) * cr * .55)
            crown.append(ellipse(q[0], q[1], cr * r_.uniform(.3, .5), cr * r_.uniform(.22, .32), rot=r_.uniform(-20, 20)))
        shp = crown[0]
        for e_ in crown[1:]: shp = D.path_union(shp, e_)
        form(pl, shp, PAL["willow"], light=Lc, shade=PAL["willow_sh"], core=.05, grad=.9, rim=S["col"], rim_dir=rdc,
             rim_px=max(3, cr * .04), ink=max(2, cr * .012), ink_col=mix(PAL["willow_sh"], "#101008", .5), R=cr * .5)
        for k in range(26):       # leaf clusters inside the crown (texture, not outlines)
            q = (c[0] + r_.uniform(-1, 1) * cr * .8, c[1] + r_.uniform(-.5, .3) * cr * .5)
            pl.stroke([(q[0] - cr * .12, q[1]), (q[0], q[1] + cr * .06), (q[0] + cr * .12, q[1])], max(2, cr * .03), max(1, cr * .01),
                      mix(PAL["willow"], "#d8d070", r_.uniform(0, .5)), alpha=.55, taper=(.3, .3))
        for k in range(240):      # the hanging curtain of fronds, long and thin, gold at the sun side
            x0 = c[0] + r_.uniform(-1.0, 1.0) * cr * .95; y0 = c[1] + r_.uniform(-.1, .3) * cr
            ln = cr * r_.uniform(.6, 1.25); sw = r_.uniform(-.06, .06) * cr
            lit_ = r_.random() < .3
            col = mix(PAL["willow"], "#e0d878" if lit_ else PAL["willow_sh"], r_.uniform(.2, .6))
            pts = [(x0, y0), (x0 + sw * .4, y0 + ln * .5), (x0 + sw, y0 + ln)]
            pl.stroke(pts, max(1.5, cr * .022), max(1, cr * .006), mix(col, "#1a2010", .5), taper=(.05, .6))
            pl.stroke([(x + cr * .003, y) for x, y in pts], max(1, cr * .014), max(1, cr * .004), col, taper=(.05, .6))
        if snow_k > 0:
            for k in range(14):
                q = (c[0] + r_.uniform(-.9, .9) * cr, c[1] - cr * r_.uniform(.25, .4))
                pl.flat(ellipse(q[0], q[1], cr * .12, cr * .04), PAL["snow"], alpha=.85 * snow_k)

    def _bankface(self, pl, cam, S, snow_k):
        """the bank face drawn: roots hanging from the lip, a few stones and mud strata, and the grass overhang tufts along the lip
        (back-lit gold at their tips); skipped where the lens looks down on the bank (the top hides the face)"""
        if cam.e[1] > BANK_H + .4: return
        r_ = np.random.default_rng(41)
        for x in np.arange(-6.0, 9.0, .11):
            ze = float(_zedge(x)) - .02 + .29 * (BANK_H + .22)
            P0 = v3(x, BANK_H, ze); dep = cam.depth(P0)
            if dep < .2: continue
            a = cam.pt(P0); s_ = cam.rad(P0, .16)
            if not (-200 < a[0] < W + 200): continue
            for k in range(2):
                hx_ = r_.uniform(-.6, .6) * s_; hy_ = -r_.uniform(.4, 1.0) * s_
                col = mix(PAL["grass_sh"], PAL["grass_gold"], r_.uniform(.2, .8))
                pts = [(a[0] + r_.uniform(-.2, .2) * s_, a[1] + s_ * .25), (a[0] + hx_ * .5, a[1] + hy_ * .5), (a[0] + hx_, a[1] + hy_)]
                pl.stroke(pts, max(2, s_ * .14), max(1, s_ * .03), mix(col, "#1a2010", .55), taper=(0, .8))
                pl.stroke(pts, max(1.5, s_ * .09), max(1, s_ * .02), col, taper=(0, .8))
                pl.stroke(pts[1:], max(1, s_ * .05), max(1, s_ * .015), S["col"], alpha=.6, taper=(0, .8))
            if r_.random() < .28:      # a root hanging down the face
                L_ = cam.rad(P0, r_.uniform(.15, .4)); w_ = max(1.5, s_ * .05)
                pts = [(a[0], a[1] + s_ * .1), (a[0] + r_.uniform(-.3, .3) * L_, a[1] + L_ * .5), (a[0] + r_.uniform(-.5, .5) * L_, a[1] + L_)]
                pl.stroke(pts, w_ * 1.6, w_ * .4, "#2a1c14", alpha=.8, taper=(0, .8)); pl.stroke(pts, w_, w_ * .3, "#7a5a3e", alpha=.7, taper=(0, .8))
            if r_.random() < .08:      # a stone in the mud
                Q = v3(x, r_.uniform(.1, .7), 0); Q[2] = float(_zedge(x)) - .02 + .29 * (Q[1] + .22) - .02
                c = cam.pt(Q); rr = cam.rad(Q, r_.uniform(.04, .09))
                if cam.depth(Q) > .2:
                    form(pl, ellipse(c[0], c[1], rr, rr * .7), "#7a7064", light=(0, -.6, .6), shade="#3a342e", ink=max(1.5, rr * .12), ink_col=INK_W, R=rr * .5)
            if snow_k > 0 and r_.random() < .5 * snow_k:
                pl.flat(ellipse(a[0], a[1] - s_ * .2, s_ * .5, s_ * .18), PAL["snow"], alpha=.9)

    def _reeds(self, pl, cam, P0, i, S, Lc, rdc):
        r_ = np.random.default_rng(100 + i)
        for k in range(r_.integers(5, 9)):
            Pb = P0 + v3(r_.uniform(-.3, .3), 0, r_.uniform(-.15, .15)); h = r_.uniform(.7, 1.25)
            b = cam.pt(Pb); t = cam.pt(Pb + v3(r_.uniform(-.15, .15), h, 0)); w = cam.rad(Pb, .025)
            if b[0] < -9000 or t[0] < -9000: continue
            col = mix(PAL["reeds"], "#d8c060", r_.uniform(0, .35))
            pts = [b, ((b[0] + t[0]) / 2 + w * 2, (b[1] + t[1]) / 2), t]
            pl.stroke(pts, max(2, w * 1.6), max(1, w * .4), mix(col, "#202010", .5), taper=(0, .6))
            pl.stroke(pts, max(1.5, w), max(1, w * .3), col, taper=(0, .6))
            if k % 3 == 0:
                hd = cam.pt(Pb + v3(0, h * .82, 0)); hw = cam.rad(Pb, .05)
                pl.flat(ellipse(hd[0], hd[1], hw * .6, hw * 2.4), "#6a4a2a"); pl.ink(ellipse(hd[0], hd[1], hw * .6, hw * 2.4), max(1, hw * .25), INK_W)
        b = cam.pt(P0); w = cam.rad(P0, .5)
        if b[0] > -9000:
            for k in range(2): pl.ink(ellipse(b[0], b[1] + k * w * .05, w * (1 + .4 * k), w * (.12 + .05 * k)), max(1, w * .03), "#d8eef0", alpha=.35)

    def _lily(self, pl, cam, P0, i, S):
        c = cam.pt(P0); rx = cam.rad(P0, .32)
        if c[0] < -9000 or rx < 1.5: return
        ry = rx * max(.12, abs(cam.fwd[1]) * 1.1 + .1)
        shp = D.path_diff(ellipse(c[0], c[1], rx, ry, rot=(i * 37) % 30 - 15), poly([(c[0], c[1]), (c[0] + rx * 1.2, c[1] - ry * .3), (c[0] + rx * 1.2, c[1] + ry * .3)]))
        pl.flat(shp, mix(PAL["lily"], "#2a4a3a", .3)); pl.ink(shp, max(1, rx * .05), mix(PAL["lily"], "#102010", .6))
        pl.flat(ellipse(c[0] - rx * .2, c[1] - ry * .2, rx * .4, ry * .3), "#8ab86a", alpha=.5)

    def _prints(self, pl, cam, P0, i, snow_k):
        """an empty pair of footprints at a station (pressed grass, or prints in the snow)"""
        for sg in (-1, 1):
            for k, off in enumerate((-.25, .0)):
                Q = P0 + v3(sg * .14, .0, off) - LINE_DIR * .2
                c = cam.pt(Q); rx = cam.rad(Q, .07); ry = cam.rad(Q, .13) * max(.25, abs(cam.fwd[1]))
                if c[0] < -9000: continue
                col = "#8a98b0" if snow_k > .3 else "#4a5a2a"
                pl.flat(ellipse(c[0], c[1], rx, ry), col, alpha=.75, blur=max(.5, rx * .15))

def _vn(x, z, seed=0):
    """smooth value noise 0..1 on (x, z) arrays"""
    x = np.asarray(x, np.float32); z = np.asarray(z, np.float32)
    xi, zi = np.floor(x), np.floor(z); fx, fz = x - xi, z - zi
    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    ux = fx * fx * (3 - 2 * fx); uz = fz * fz * (3 - 2 * fz)
    a = h(xi, zi); b = h(xi + 1, zi); c = h(xi, zi + 1); d = h(xi + 1, zi + 1)
    return (a + (b - a) * ux) * (1 - uz) + (c + (d - c) * ux) * uz
# ====================================================================== the box-room engine (Bistro, Car, MaxFlat, TheoFlat, NewFlat; A)
# One ray-cast box per place (floor, walls, ceiling or open sky), axis-aligned furniture boxes, windows and doors cut into the walls with
# their own outside, point lights (lamp, candle, sconce, dash glow) plus each window's light, contact shade in corners and under furniture,
# and the warm ink line where any two surfaces meet. The hand-drawn props (the lamp, the calendar, the cake, the plates) are cast props the
# layout paints in 2D at projected points (deco). Everything returns dict(img, occl, depth, pts, L, cam, ids, front, window_mask).
def _box_mat(col, pat="plain", col2=None, scale=1.0, line=None, k_line=.35, rail=None, gloss=0.0):
    return dict(col=col, pat=pat, col2=col2 or _sh(col, .25), scale=scale, line=line, k_line=k_line, rail=rail, gloss=gloss)

OUTSIDE = {   # what a window shows: (top, bottom) gradient, glow strength, extras
    "night":   dict(top="#141c30", bot="#2a3450", k=.25, lights=True),
    "club":    dict(top="#2a1840", bot="#a03a8a", k=.6, lights=True, neon=True),
    "dusk":    dict(top="#3a4a6a", bot="#c89a8a", k=.5, lights=True),
    "day":     dict(top="#a8bcd0", bot="#e8eef2", k=1.0),
    "winter":  dict(top="#9aa8b8", bot="#dfe6ee", k=.95, snow=True),
    "snow_dusk": dict(top="#2e3a56", bot="#8a92a8", k=.45, snow=True, lights=True),
    "summer":  dict(top="#f2c87a", bot="#fff0c8", k=1.35, trees=True),
}

class _Box(_Layout):
    """the shared box-room engine. Subclasses define CAMS {name: (eye, target, f[, opts])}, spec(tod, **opts) -> dict(room, mats, windows,
    doors, boxes, lights, amb, sky, pts, open_top, out) and deco(pl, cam, S, opts) for the 2D cast props."""
    CAMS = {}
    def cam(self, name, cx=540.0, cy=960.0, zoom=1.0):
        c = self.CAMS[name]
        cm = Cam(c[0], c[1], f=c[2] * zoom, cx=cx, cy=cy); cm.name = name; cm.opts = dict(c[3]) if len(c) > 3 else {}; return cm
    def cam_at(self, eye, target, f=900.0, cx=540.0, cy=960.0, roll=0.0, **opts):
        cm = Cam(eye, target, f=f, cx=cx, cy=cy, roll=roll); cm.name = "custom"; cm.opts = opts; return cm
    @staticmethod
    def pt(cam, P): return cam.pt(P) if cam.depth(P) > .02 else (-9999.0, -9999.0)

    def deco(self, pl, cam, S, opts): pass

    def render(self, cam, tod=None, **opts):
        tod = tod or self.TOD[0]
        o = dict(getattr(cam, "opts", {}) or {}); o.update(opts)
        S = self.spec(tod, **o); self.S = S
        x0, x1, h, z0, z1 = S["room"]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        d = cam.fwd.astype(np.float32)[None, None] + cam.r.astype(np.float32)[None, None] * dx[..., None] + cam.u.astype(np.float32)[None, None] * dy[..., None]
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = cam.e.astype(np.float32)
        INF = np.float32(1e9)
        best = np.full((H, W), INF, np.float32); ids = np.zeros((H, W), np.int16); nrm = np.zeros((H, W, 3), np.float32)
        hide = set(o.get("hide", ()))
        holes = {}                                   # wall -> list of (a0, a1, y0, y1, kind, index)
        for i, wd in enumerate(S.get("windows", ())): holes.setdefault(wd["wall"], []).append((wd["a"][0], wd["a"][1], wd["y"][0], wd["y"][1], "win", i))
        for i, dd_ in enumerate(S.get("doors", ())):
            if dd_.get("open", 0) > 0: holes.setdefault(dd_["wall"], []).append((dd_["a"][0], dd_["a"][1], dd_["y"][0], dd_["y"][1], "door", i))
        walls = dict(floor=(1, 0.0, (0, 1, 0)), ceil=(1, h, (0, -1, 0)), w=(0, x0, (1, 0, 0)), e=(0, x1, (-1, 0, 0)), s=(2, z0, (0, 0, 1)), n=(2, z1, (0, 0, -1)))
        WID = dict(floor=1, ceil=2, w=3, e=4, s=5, n=6)
        hole_hit = {}
        with np.errstate(divide="ignore", invalid="ignore"):
            for name, (ax, val, nv) in walls.items():
                if name in hide or (name == "ceil" and S.get("open_top")): continue
                t = (val - e[ax]) / d[..., ax]; P = e + d * t[..., None]
                ok = (t > 1e-3) & np.isfinite(t)
                ext = S.get("extent", {}).get(name)
                for a2 in (0, 1, 2):
                    if a2 == ax: continue
                    lo, hi = {0: (x0, x1), 1: (0.0, h), 2: (z0, z1)}[a2]
                    if ext and a2 in ext: lo, hi = ext[a2]
                    ok &= (P[..., a2] >= lo - 1e-4) & (P[..., a2] <= hi + 1e-4)
                if name in holes:
                    ha = 2 if ax == 0 else 0
                    for (a0, a1, hy0, hy1, kind, i) in holes[name]:
                        inh = ok & (P[..., ha] > a0) & (P[..., ha] < a1) & (P[..., 1] > hy0) & (P[..., 1] < hy1)
                        hole_hit[(name, kind, i)] = (inh, t)
                        ok &= ~inh
                win = ok & (t < best); best[win] = t[win]; ids[win] = WID[name]; nrm[win] = nv
            for i, b in enumerate(S.get("boxes", ())):
                lo, hi = np.array(b["lo"], np.float32), np.array(b["hi"], np.float32)
                t0 = (lo - e) / d; t1 = (hi - e) / d
                tn = np.minimum(t0, t1); tf = np.maximum(t0, t1)
                tin = tn.max(-1); tout = tf.min(-1)
                ok = (tin <= tout) & (tout > 1e-3) & (tin > 1e-3)
                win = ok & (tin < best)
                if not win.any(): continue
                face = tn.argmax(-1)
                n3 = np.zeros((H, W, 3), np.float32)
                for ax in range(3):
                    m = face == ax; n3[..., ax] = np.where(m, -np.sign(d[..., ax]), 0)
                best[win] = tin[win]; ids[win] = 20 + i; nrm[win] = n3[win]
        # outside seen through windows and open doors (painted where nothing nearer is hit)
        win_mask = np.zeros((H, W), np.float32)
        Pt = e + d * np.where(best < INF, best, 50)[..., None]
        img = np.zeros((H, W, 3), np.float32)
        out_img = self._outside(d, S, o)
        for (name, kind, i), (inh, t) in hole_hit.items():
            vis = inh & (t <= best + 1e-4)
            win_mask = np.maximum(win_mask, vis.astype(np.float32))
        sky = (ids == 0)
        win_mask = np.maximum(win_mask, sky.astype(np.float32))
        img = np.where((win_mask > 0)[..., None], out_img, img)
        # albedo
        alb = np.zeros((H, W, 3), np.float32)
        Px, Py, Pz = Pt[..., 0], Pt[..., 1], Pt[..., 2]
        def pattern(mat, m, u, v):
            c1 = np.array(D.C(mat["col"]), np.float32); c2 = np.array(D.C(mat["col2"]), np.float32); sc = mat["scale"]
            pat = mat["pat"]; out = np.broadcast_to(c1, (int(m.sum()), 3)).copy(); line = np.zeros(int(m.sum()), np.float32)
            uu, vv = u[m] / sc, v[m] / sc
            nz = _vn(uu * 3.1, vv * 3.1, 3)
            if pat == "boards":
                row = np.floor(vv / .16); off = _vn(row * 1.7, row * .3, 4) * 3
                col_ = np.floor(uu / 1.2 + off)
                k_ = _vn(row * 2.3, col_ * 1.9, 5)
                out = c1 * (1 - .45 * k_[:, None]) + c2 * (.45 * k_[:, None])
                fr = np.minimum(np.abs(vv / .16 - np.round(vv / .16)), 1) * .16
                fc = np.abs((uu / 1.2 + off) - np.round(uu / 1.2 + off)) * 1.2
                line = np.maximum(1 - D.smoothstep(.004, .012, fr), 1 - D.smoothstep(.004, .012, fc))
                grain = _vn(uu * 1.5, vv * 40, 6); out = out * (.92 + .14 * grain[:, None])
            elif pat == "tiles":
                g = .3; fu = np.abs(uu / g - np.round(uu / g)) * g; fv = np.abs(vv / g - np.round(vv / g)) * g
                line = 1 - D.smoothstep(.004, .012, np.minimum(fu, fv))
                k_ = _vn(np.floor(uu / g) * 1.3, np.floor(vv / g) * 1.7, 7); out = c1 * (1 - .25 * k_[:, None]) + c2 * (.25 * k_[:, None])
            elif pat == "stripes":
                s_ = (np.sin(uu * math.pi / .12) > .2).astype(np.float32); out = c1 * (1 - .5 * s_[:, None]) + c2 * (.5 * s_[:, None])
                out = out * (.95 + .1 * nz[:, None])
            elif pat == "brick":
                g = .09; row = np.floor(vv / g); uo = uu / .24 + (row % 2) * .5
                fu = np.abs(uo - np.round(uo)) * .24; fv = np.abs(vv / g - np.round(vv / g)) * g
                line = 1 - D.smoothstep(.005, .013, np.minimum(fu, fv))
                k_ = _vn(row * 1.9, np.floor(uo) * 2.3, 8); out = c1 * (1 - .4 * k_[:, None]) + c2 * (.4 * k_[:, None])
            elif pat == "panel":
                g = mat.get("rail") or .6; fu = np.abs(uu / g - np.round(uu / g)) * g
                line = 1 - D.smoothstep(.006, .016, fu); out = out * (.94 + .1 * nz[:, None])
            elif pat == "fabric":
                out = out * (.9 + .18 * _vn(uu * 9, vv * 9, 9)[:, None])
            else:
                out = out * (.94 + .1 * nz[:, None])
            if mat.get("rail") and pat != "panel":           # a wainscot: col2 below the rail height, a dark rail line on it
                below = (v[m] < mat["rail"]).astype(np.float32)
                wood = c2[None, :] * (.9 + .12 * _vn(uu * 6, vv * .5, 10))[:, None]
                out = out * (1 - below[:, None]) + wood * below[:, None]
                line = np.maximum(line, 1 - D.smoothstep(.008, .02, np.abs(v[m] - mat["rail"])))
            lc = np.array(D.C(mat["line"] or _sh(mat["col"], .6)), np.float32)
            out = out * (1 - mat["k_line"] * line[:, None]) + lc * (mat["k_line"] * line[:, None])
            return out
        mats = S["mats"]
        for name, wid in WID.items():
            m = ids == wid
            if not m.any(): continue
            mat = mats.get(name, mats.get("wall"))
            u, v = {"floor": (Px, Pz), "ceil": (Px, Pz), "w": (Pz, Py), "e": (Pz, Py), "s": (Px, Py), "n": (Px, Py)}[name]
            alb[m] = pattern(mat, m, u, v)
        for i, b in enumerate(S.get("boxes", ())):
            m = ids == 20 + i
            if not m.any(): continue
            mat = b.get("mat") or _box_mat(b["col"], b.get("pat", "plain"))
            ny = np.abs(nrm[..., 1]) > .5; nx = np.abs(nrm[..., 0]) > .5
            u = np.where(ny, Px, np.where(nx, Pz, Px)); v = np.where(ny, Pz, Py)
            alb[m] = pattern(mat, m, u, v)
        # light
        amb_c = np.array(D.C(S["amb"][0]), np.float32) * S["amb"][1]
        lit = np.broadcast_to(amb_c, (H, W, 3)).copy()
        lit *= (.75 + .25 * np.clip(nrm[..., 1:2], 0, 1)) + .0
        lights = list(S.get("lights", ()))
        for wd in S.get("windows", ()):
            if wd.get("light", 1.0) <= 0: continue
            oc = OUTSIDE[wd.get("out", S.get("out", "day"))]
            ax = {"w": 0, "e": 0, "s": 2, "n": 2}[wd["wall"]]; val = {"w": x0, "e": x1, "s": z0, "n": z1}[wd["wall"]]
            inw = {"w": 1, "e": -1, "s": 1, "n": -1}[wd["wall"]]
            c_ = [0.0, (wd["y"][0] + wd["y"][1]) / 2, 0.0]; c_[ax] = val + inw * .5; c_[2 if ax == 0 else 0] = (wd["a"][0] + wd["a"][1]) / 2
            lights.append(dict(pos=tuple(c_), col=wd.get("col", oc["bot"]), k=oc["k"] * wd.get("light", 1.0) * 1.4, rad=2.4 + (wd["a"][1] - wd["a"][0]), soft=.5))
        for Lg in lights:
            Lp = np.array(Lg["pos"], np.float32); v_ = Lp - Pt; dist = np.linalg.norm(v_, axis=-1) + 1e-4
            ndl = np.clip((nrm * v_).sum(-1) / dist, 0, 1)
            sft = Lg.get("soft", .15); ndl = (ndl + sft) / (1 + sft)
            att = 1.0 / (1 + (dist / Lg.get("rad", 1.5)) ** 2)
            lit += np.array(D.C(Lg["col"]), np.float32) * (Lg["k"] * ndl * att)[..., None]
        # contact shade: room corners and the floor under furniture
        ao = np.ones((H, W), np.float32)
        fl = ids == 1
        dmin = np.minimum.reduce([Px - x0, x1 - Px, Pz - z0, z1 - Pz])
        ao = np.where(fl, .6 + .4 * D.smoothstep(0, .5, dmin), ao)
        wl = (ids >= 3) & (ids <= 6)
        ao = np.where(wl, (.7 + .3 * D.smoothstep(0, .35, Py)) * (.8 + .2 * D.smoothstep(0, .4, h - Py) if not S.get("open_top") else 1), ao)
        for b in S.get("boxes", ()):
            if b["lo"][1] > .05: continue
            ddx = np.maximum(np.maximum(b["lo"][0] - Px, Px - b["hi"][0]), 0); ddz = np.maximum(np.maximum(b["lo"][2] - Pz, Pz - b["hi"][2]), 0)
            dd_ = np.sqrt(ddx ** 2 + ddz ** 2)
            ao = np.where(fl, ao * (.55 + .45 * D.smoothstep(0, .3, dd_)), ao)
        shaded = alb * lit * ao[..., None]
        # glossy floors pick up a soft streak of each light
        g_ = mats.get("floor", {}).get("gloss", 0)
        if g_:
            for Lg in lights:
                sp = cam.pt(v3(Lg["pos"][0], -Lg["pos"][1], Lg["pos"][2])) if cam.depth(v3(Lg["pos"][0], -Lg["pos"][1], Lg["pos"][2])) > .05 else None
                if sp is None: continue
                gx = np.exp(-((xx - sp[0]) / 70) ** 2) * np.exp(-((yy - sp[1]) / 260) ** 2)
                shaded = shaded + np.array(D.C(Lg["col"]), np.float32) * (g_ * Lg["k"] * .35 * gx * fl)[..., None]
        img = np.where((win_mask > 0)[..., None], img, shaded)
        # the ink where two surfaces meet
        idm = (ids.astype(np.int32) * 37 % 251).astype(np.uint8)
        edge = (cv2.Canny(idm, 1, 2) > 0).astype(np.uint8)
        dep = np.log(np.where(best < INF, best, 60)).astype(np.float32)
        de = np.abs(cv2.Laplacian(dep, cv2.CV_32F)) > .05
        edge = np.maximum(edge, de.astype(np.uint8))
        edge = cv2.GaussianBlur(cv2.dilate(edge, np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), .9) * S.get("ink_k", .55)
        img = img * (1 - edge[..., None]) + np.array(INK_W, np.float32) * edge[..., None]
        depth = np.where(best < INF, best, 1e4).astype(np.float32)
        back, front = Plane(), Plane()
        self.deco(back, cam, S, o)
        img = D.compose([(back, {})], base=img)
        occl = np.clip(1 - cv2.GaussianBlur(win_mask, (0, 0), 3), 0, 1); occl = np.maximum(occl, back.a)
        L = dict(core=[], glow=[], haze=[], vig=.18)
        for Lg in lights:
            if cam.depth(Lg["pos"]) > .1:
                sx, sy = cam.pt(Lg["pos"])
                if -400 < sx < W + 400 and -400 < sy < H + 400:
                    L["glow"].append((sx, sy, Lg.get("glow_r", 260), tuple(np.array(D.C(Lg["col"]), float)), min(.6, .22 * Lg["k"])))
        for Lg in S.get("glows", ()):
            if cam.depth(Lg[0]) > .1:
                sx, sy = cam.pt(Lg[0]); L["glow"].append((sx, sy, Lg[1], tuple(np.array(D.C(Lg[2]), float)), Lg[3]))
        pts = {k: self.pt(cam, v3(*P)) for k, P in S.get("pts", {}).items()}
        return dict(img=np.clip(img, 0, 1.6).astype(np.float32), occl=occl.astype(np.float32), depth=depth, pts=pts, L=L, cam=cam, ids=ids,
                    front=(front.rgb, front.a), window_mask=win_mask, S=S)

    def _outside(self, d, S, o):
        """the outside through a window, an open door or the open sky: a gradient, soft far blocks, warm windows at night, snow, neon"""
        oc = OUTSIDE[S.get("out", "day")]
        el = np.clip(d[..., 1] * 1.6 + .5, 0, 1)[..., None]
        top, bot = np.array(D.C(oc["top"]), np.float32), np.array(D.C(oc["bot"]), np.float32)
        img = bot * (1 - el) + top * el
        az = np.arctan2(d[..., 0], d[..., 2])
        skyl = .05 + .18 * _vn(az * 4, az * 0, 21) + .1 * (np.sin(az * 37) > .3)
        bld = (d[..., 1] < skyl)
        bc = _sh(oc["top"], .2) if not oc.get("trees") else "#7a9a5a"
        bcol = np.array(D.C(bc), np.float32) * (.85 + .2 * _vn(az * 20, d[..., 1] * 20, 22))[..., None]
        img = np.where(bld[..., None], img * .45 + bcol * .55, img)
        if oc.get("lights"):
            wn = (np.sin(az * 160) > .55) & (np.sin(d[..., 1] * 140) > .4) & bld & (_vn(np.floor(az * 50), np.floor(d[..., 1] * 45), 23) > .55)
            img = np.where(wn[..., None], np.array(D.C("#ffc878"), np.float32) * .9, img)
        if oc.get("neon"):
            nb = np.exp(-((d[..., 1] - .02) / .05) ** 2)[..., None]
            img = img + np.array(D.C(PAL["club_pink"]), np.float32) * nb * .5
        if oc.get("snow"):
            fl = (_vn(az * 260, d[..., 1] * 260, 24) > .86).astype(np.float32)
            img = img * (1 - .6 * fl[..., None]) + np.array(D.C(PAL["snow"]), np.float32) * .6 * fl[..., None]
        if oc.get("trees"):
            tr = (_vn(az * 9, d[..., 1] * 9, 25) > .55) & (d[..., 1] > skyl) & (d[..., 1] < skyl + .25)
            img = np.where(tr[..., None], img * .55 + np.array(D.C("#9ab85a"), np.float32) * .45, img)
        return img * S.get("out_k", 1.0)


# ---------------------------------------------------------------- the bistro (B: 5, 6, 9, 42)
class Bistro(_Box):
    """the warm bistro: dark wood boards, a deep red-ochre wall over dark wood wainscot, the BOOTH (red leather bench back) behind the round
    table, pendant lamps, a CANDLE on the table (the key light), the waiter's door with its round porthole glowing at the right, the street
    window behind the lens (blue night). The BIRTHDAY CORNER: a small table by the right wall under a string of warm bulbs.
    tod 'candle' (5, 6) | 'cake_dim' (9, 42: the room down, the cake's candles carry it; candles=False when they are blown out).
    pts: table, candle, max_seat (Max's chest, booth centre), seat_l1..l3, seat_r1..r3 (the six, three each side round the table), waiter,
    door, corner_table, cake (on the corner table), corner_max, corner_selfie, corner_theo (the back, by the plates)."""
    CAMS = {
        "BOOTH_EYE":    ((0.0, 1.12, .55), (0.0, 1.05, 3.4), 950.0),
        "TABLE_HIGH":   ((.75, 2.25, .45), (0.0, .7, 2.3), 850.0),
        "CAKE_SIDE":    ((1.95, 1.35, 2.1), (2.35, 1.15, 4.4), 950.0),
        "CAKE_REVERSE": ((2.75, .98, 4.95), (1.2, 1.1, 2.9), 950.0),
    }
    TOD = BISTRO_TOD
    def spec(self, tod, candles=True, **o):
        dim = tod == "cake_dim"
        mats = dict(floor=_box_mat(PAL["bistro_wood"], "boards", "#4a2a18", gloss=.6),
                    wall=_box_mat(PAL["bistro_wall"], "stripes", "#7a3e2a", rail=1.05, line="#3a1e14"),
                    ceil=_box_mat("#3a2418", "panel", rail=.7))
        mats["wall"]["col2"] = "#5a321e"
        boxes = [
            dict(lo=(-.55, .72, 1.75), hi=(.55, .78, 2.75), col="#8a5a38"),                    # the table top (cloth-less, warm wood)
            dict(lo=(-.08, 0, 2.17), hi=(.08, .72, 2.33), col="#3a2418"),                      # its leg
            dict(lo=(-1.5, 0, 3.05), hi=(1.5, .46, 3.5), col="#7a2a26", pat="fabric"),         # booth seat
            dict(lo=(-1.5, .46, 3.35), hi=(1.5, 1.3, 3.6), col="#8a302a", mat=_box_mat("#8a302a", "panel", rail=.25, line="#4a1612", k_line=.5)),  # booth back, buttoned panels
            dict(lo=(-1.6, 0, 3.6), hi=(1.6, 1.36, 3.75), col="#4a2a18"),                      # booth frame
            dict(lo=(1.95, 0, 3.85), hi=(2.8, .74, 4.65), col="#7a4a2e"),                      # the corner table (birthday)
            dict(lo=(-2.9, 0, 3.3), hi=(-2.3, .74, 4.1), col="#6a3e24"),                       # a far table left
        ]
        k = .45 if dim else 1.0
        lights = [dict(pos=(0.0, .98, 2.25), col=PAL["candle"], k=(1.4 if not dim else .5), rad=.9, glow_r=180),
                  dict(pos=(0.0, 2.05, 2.25), col="#ffb860", k=1.1 * k, rad=1.4, glow_r=220),
                  dict(pos=(-2.85, 2.0, 2.0), col="#ffa850", k=.7 * k, rad=1.0), dict(pos=(2.85, 2.0, 2.4), col="#ffa850", k=.7 * k, rad=1.0)]
        if dim and candles: lights.append(dict(pos=(2.35, 1.05, 4.25), col="#ffc060", k=2.0, rad=1.2, glow_r=220))
        return dict(room=(-3.0, 3.0, 2.9, -1.0, 5.0), mats=mats, boxes=boxes, lights=lights, amb=("#6a4858", .32 if not dim else .25),
                    windows=[dict(wall="s", a=(-2.2, -.4), y=(.9, 2.3), out="night", light=.4), dict(wall="s", a=(.4, 2.2), y=(.9, 2.3), out="night", light=.4)],
                    doors=[], out="night", dim=dim, candles=candles,
                    pts=dict(table=(0, .78, 2.25), candle=(0, .9, 2.25), max_seat=(0, 1.0, 3.15), seat_l1=(.75, 1.0, 2.95), seat_l2=(.95, 1.0, 2.35),
                             seat_l3=(.85, 1.0, 1.75), seat_r1=(-.75, 1.0, 2.95), seat_r2=(-.95, 1.0, 2.35), seat_r3=(-.85, 1.0, 1.75),
                             waiter=(.6, 1.5, 1.2), door=(2.98, 1.1, 1.2), corner_table=(2.35, .74, 4.25), cake=(2.35, .74, 4.25),
                             corner_max=(1.75, 1.2, 3.7), corner_selfie=(2.55, 1.15, 3.6), corner_theo=(2.4, 1.25, 4.85)))
    def deco(self, pl, cam, S, o):
        # the waiter's door: a dark panel with a glowing round porthole
        def P(x, y, z): return cam.pt(v3(x, y, z)) if cam.depth(v3(x, y, z)) > .05 else None
        q = [P(2.99, 0, .7), P(2.99, 2.1, .7), P(2.99, 2.1, 1.7), P(2.99, 0, 1.7)]
        if all(q):
            pl.flat(poly(q), "#3a2016"); pl.ink(poly(q), 3, INK_W)
            c = P(2.99, 1.5, 1.2); r = cam.rad(v3(2.99, 1.5, 1.2), .17)
            if c: pl.flat(ellipse(c[0], c[1], r * .55, r), "#ffd8a0"); pl.ink(ellipse(c[0], c[1], r * .55, r), max(2, r * .12), "#8a6a4a")
        # a framed picture or two on the back wall
        for (xa, xb, ya, yb, col) in ((-2.4, -1.7, 1.45, 2.05, "#c89a5a"), (-.6, .6, 1.6, 2.3, "#a86a4a")):
            q = [P(xa, ya, 4.99), P(xa, yb, 4.99), P(xb, yb, 4.99), P(xb, ya, 4.99)]
            if all(q):
                pl.flat(poly(q), col); pl.ink(poly(q), 4, "#3a2416")
        # the pendant lamp shade over the table
        c = P(0, 2.1, 2.25)
        if c:
            r = cam.rad(v3(0, 2.1, 2.25), .22)
            pl.stroke([P(0, 2.9, 2.25) or c, c], 2, 2, "#2a1a14", taper=(0, 0))
            shp = poly([(c[0] - r * .35, c[1] - r * .5), (c[0] + r * .35, c[1] - r * .5), (c[0] + r, c[1] + r * .25), (c[0] - r, c[1] + r * .25)])
            form(pl, shp, "#3a4a3a", light=(0, 1, .3), shade="#1a2018", ink=max(2, r * .06), ink_col=INK_W)
            pl.flat(ellipse(c[0], c[1] + r * .25, r, r * .18), "#ffe0a0")
        # the string of warm bulbs over the birthday corner
        pts_ = [P(1.4 + .1 * i, 2.35 - .12 * math.sin(i / 8 * math.pi), 4.95) for i in range(9)]
        pts_ = [p for p in pts_ if p]
        if len(pts_) > 2:
            pl.stroke(pts_, 2, 2, "#2a1a14", taper=(0, 0))
            for p in pts_[::2]: pl.flat(ellipse(p[0], p[1] + 6, 5, 7), "#ffd890")
        # the candle on the table
        c = P(0, .78, 2.25)
        if c and o.get("candle", True):
            r = cam.rad(v3(0, .78, 2.25), .03)
            pl.flat(poly([(c[0] - r, c[1]), (c[0] - r, c[1] - r * 4), (c[0] + r, c[1] - r * 4), (c[0] + r, c[1])]), "#f2ead8")
            pl.flat(ellipse(c[0], c[1] - r * 5.2, r * .6, r * 1.3), "#ffd070")
            pl.flat(ellipse(c[0], c[1], r * 2.4, r * .7), "#d8c8a8")


# ---------------------------------------------------------------- the car (C: 7, 8, 32, 33, 34)
class Car(_Box):
    """Max's small generic hatchback (body car_body blue-grey). Interior: a short cabin (x -.75 .. .75; DRIVER on +x = screen LEFT seen from
    the passenger side), dark dash with a small glowing clock (CLUB NIGHT only: '4:00'), the steering wheel, two seats, a grey headliner,
    the windscreen and side windows onto the street (club_night: dark street, the club's pink-purple neon; winter_day: pale grey-blue day,
    snow on the verges). CURB_LOW is the exterior: the wet kerb, the car's side with the driver's window down, the club door glowing.
    pts: driver (chest), passenger (chest), wheel, clock, mug_pass (between the seats), wallet, window (the driver's window centre, CURB_LOW),
    door_glow (CURB_LOW). clock=False hides the dashboard clock."""
    CAMS = {
        "PASSENGER_SIDE": ((-1.15, .95, .05), (.45, .78, .25), 800.0, dict(hide=("w",))),
        "DRIVER_SWAP":    ((-1.15, .95, .05), (.45, .78, .25), 800.0, dict(hide=("w",))),
        "THEO_PROFILE":   ((-.25, .9, .25), (.7, .88, .3), 1000.0),
        "WALLET_CLOSE":   ((0.0, 1.18, -.55), (0.0, .5, .35), 900.0),
        "CURB_LOW":       ((-.15, .38, -2.3), (-.15, 1.0, 1.2), 860.0, dict(exterior=True)),
    }
    TOD = CAR_TOD
    def spec(self, tod, exterior=False, clock=True, **o):
        night = tod == "club_night"
        out = "club" if night else "winter"
        if exterior:      # the kerb: road, pavement, the club wall with its door; the car is a set of boxes
            mats = dict(floor=_box_mat("#2a2a34", "plain", gloss=1.2), n=_box_mat("#3a3048", "brick", "#2a2238", line="#1a1420"),
                        wall=_box_mat("#3a3048", "brick", "#2a2238"))
            boxes = [dict(lo=(-6.0, 0, 3.0), hi=(6.0, .14, 4.0), col="#5a5a64", pat="tiles")]                    # the pavement
            lights = [dict(pos=(.4, 1.4, 3.95), col=PAL["club_pink"], k=2.2 if night else .2, rad=1.6, glow_r=420),
                      dict(pos=(-2.5, 3.2, 2.8), col="#ffd8a0", k=1.0, rad=2.5, glow_r=260),
                      dict(pos=(1.5, 2.4, -1.6), col="#a8b8e0", k=.9, rad=2.5, glow_r=10)]          # the street lamp behind the lens: the body's fill
            return dict(room=(-6.0, 6.0, 8.0, -6.0, 4.0), open_top=True, extent={}, mats=mats, boxes=boxes, lights=lights, amb=("#3a3a5a", .35),
                        windows=[dict(wall="n", a=(-.1, .9), y=(.14, 2.3), out="club" if night else "day", light=0)], doors=[], out="night" if night else "winter", hide_walls=True,
                        pts=dict(window=(-.25, 1.12, .6), driver=(-.25, 1.0, 1.0), door_glow=(.4, 1.2, 4.0), wheel_front=(-1.25, .3, .6), wheel_back=(1.25, .3, .6),
                                 mirror=(-.95, 1.0, .5)))
        mats = dict(floor=_box_mat("#1e2024", "fabric"), wall=_box_mat("#3a3c44", "plain"), ceil=_box_mat("#8a8a88", "fabric"),
                    n=_box_mat("#24262c", "plain"), s=_box_mat("#3a3c44", "fabric"))
        boxes = [dict(lo=(-.75, 0, .75), hi=(.75, .66, 1.3), col=PAL["car_dash"]),
                 dict(lo=(.1, .0, -.35), hi=(.62, .42, .3), col="#2e3038", pat="fabric"),    # driver seat cushion
                 dict(lo=(.1, .42, -.45), hi=(.62, 1.05, -.3), col="#2e3038", pat="fabric"), # driver seat back
                 dict(lo=(-.62, .0, -.35), hi=(-.1, .42, .3), col="#2e3038", pat="fabric"),
                 dict(lo=(-.62, .42, -.45), hi=(-.1, 1.05, -.3), col="#2e3038", pat="fabric"),
                 dict(lo=(-.08, 0, -.3), hi=(.08, .5, .6), col="#22242a")]                       # the console between the seats
        lights = [dict(pos=(0, .75, .7), col=PAL["dash_clock"] if night else "#c8d4e0", k=.35, rad=.6)]
        if night: lights += [dict(pos=(-1.5, 1.0, 1.5), col=PAL["club_pink"], k=1.2, rad=1.6), dict(pos=(1.6, 1.4, .2), col="#ffb870", k=.5, rad=1.2)]
        else: lights += [dict(pos=(0, 2.0, .0), col="#e0e8f0", k=.9, rad=2.0)]
        return dict(room=(-.75, .75, 1.22, -.9, 1.3), mats=mats, boxes=boxes, lights=lights, amb=("#4a4a66" if night else "#9aa4b4", .3 if night else .5),
                    windows=[dict(wall="n", a=(-.75, .75), y=(.68, 1.2), out=out, light=.6), dict(wall="e", a=(-.5, .7), y=(.62, 1.15), out=out, light=.5),
                             dict(wall="w", a=(-.5, .7), y=(.62, 1.15), out=out, light=.5)],
                    doors=[], out=out, night=night, clock=clock and night,
                    pts=dict(driver=(.36, .82, -.1), passenger=(-.36, .82, -.1), wheel=(.36, .78, .55), clock=(-.25, .64, .78), mug_pass=(0, .55, .2),
                             wallet=(-.05, .6, .15), driver_head=(.36, 1.05, -.15), passenger_head=(-.36, 1.05, -.15)))
    def _car_side(self, pl, cam, S, z=.6):
        """the small hatchback's near side, drawn (front to screen right): body, the dark interior through the open driver's window (the
        shot draws Max in it), the rear side glass, mirror, wheels, headlight, the door seam"""
        Lc = cam.light(unit(v3(.3, .5, 1.0))); rd = (-.4, -.8)
        def Q(pts, zz=z): return [cam.pt(v3(x, y, zz)) for x, y in pts]
        body = [(-1.92, .32), (-1.97, .62), (-1.8, .84), (-1.05, .96), (-.48, 1.36), (1.15, 1.4), (1.7, 1.12), (1.9, .78), (1.88, .32)]
        bs = spline(Q(body), t=.35)
        r_ = cam.rad(v3(0, .8, z), 1.0)
        form(pl, bs, PAL["car_body"], light=Lc, shade=_sh(PAL["car_body"], .5), core=.05, grad=.75, rim=PAL["club_pink"] if S.get("out") == "night" else RIM,
             rim_dir=rd, rim_px=max(4, r_ * .02), ink=max(4, r_ * .012), ink_col=INK_W, R=r_ * .4, spec=(.35, 30))
        win = spline(Q([(-.86, .99), (-.44, 1.31), (.28, 1.33), (.28, .99)]), t=.2)
        pl.flat(win, "#141824"); pl.ink(win, max(3, r_ * .008), INK_W)
        rw = spline(Q([(.38, .99), (.38, 1.33), (1.08, 1.33), (1.55, 1.03)]), t=.2)
        pl.flat(rw, "#2a3448"); pl.add(poly(Q([(.55, 1.0), (.75, 1.3), (.85, 1.3), (.65, 1.0)])), "#8a9ac8", alpha=.35); pl.ink(rw, max(3, r_ * .008), INK_W)
        pl.stroke(Q([(.33, .42), (.33, 1.34)]), max(3, r_ * .02), max(3, r_ * .02), _sh(PAL["car_body"], .55), taper=(0, 0))
        pl.stroke(Q([(-.92, .45), (-.92, .98)]), max(2, r_ * .006), max(2, r_ * .006), INK_W, alpha=.6, taper=(0, 0))
        pl.stroke(Q([(-.75, .86), (-.55, .86)]), max(3, r_ * .012), max(3, r_ * .012), "#2a2e36", taper=(0, 0))     # door handle
        m = Q([(-1.0, .98), (-1.0, 1.1), (-1.22, 1.06), (-1.2, .96)], z - .1)
        form(pl, spline(m, t=.3), PAL["car_body"], light=Lc, shade=_sh(PAL["car_body"], .5), ink=max(3, r_ * .008), ink_col=INK_W, R=r_ * .05)
        hl = cam.pt(v3(-1.88, .7, z)); hr_ = cam.rad(v3(-1.88, .7, z), .1)
        pl.flat(ellipse(hl[0], hl[1], hr_ * .5, hr_ * .8), "#fff4d0"); pl.ink(ellipse(hl[0], hl[1], hr_ * .5, hr_ * .8), max(2, hr_ * .1), INK_W)
        for wx in (-1.25, 1.25):
            c = cam.pt(v3(wx, .3, z - .02)); r = cam.rad(v3(wx, .3, z), .3)
            pl.flat(ellipse(c[0], c[1] - r * .1, r * 1.18, r * 1.12), "#14141a")
            form(pl, ellipse(c[0], c[1], r, r), "#202026", light=Lc, shade="#0e0e12", ink=max(3, r * .05), ink_col=INK_W, R=r * .5)
            form(pl, ellipse(c[0], c[1], r * .52, r * .52), "#9a9ca4", light=Lc, shade="#5a5c64", ink=max(2, r * .04), ink_col=INK_W, R=r * .3)
        bot = cam.pt(v3(0, 0, z)); bw = cam.rad(v3(0, 0, z), 2.0)
        pl.flat(ellipse(bot[0], bot[1], bw, bw * .05), "#08080c", alpha=.6, blur=8)

    def deco(self, pl, cam, S, o):
        def P(x, y, z): return cam.pt(v3(x, y, z)) if cam.depth(v3(x, y, z)) > .05 else None
        if S.get("hide_walls"):     # CURB_LOW: the club door, the wheels, the open driver's window frame, the headlights
            self._car_side(pl, cam, S)
            return
        # the steering wheel at the driver's seat
        c = P(.36, .82, .6)
        if c:
            r = cam.rad(v3(.36, .82, .6), .19)
            n_ = cam.facing(v3(.36, .82, .6), v3(0, .35, -1)); ry = r * max(.15, abs(n_))
            pl.ink(ellipse(c[0], c[1], r, ry), max(3, r * .16), "#1a1a20"); pl.ink(ellipse(c[0], c[1], r, ry), max(1, r * .04), "#5a5a66", alpha=.6)
        if S.get("clock"):
            c = P(-.25, .64, .76)
            if c:
                r = cam.rad(v3(-.25, .64, .76), .06)
                pl.flat(poly([(c[0] - r * 1.6, c[1] - r * .7), (c[0] + r * 1.6, c[1] - r * .7), (c[0] + r * 1.6, c[1] + r * .7), (c[0] - r * 1.6, c[1] + r * .7)]), "#0e1418")
                dash_clock(pl, c[0], c[1], r * .9)


# ---------------------------------------------------------------- Max's studio and its steps (B: 14, 15)
class MaxFlat(_Box):
    """Max's small rented studio: one window (the day -> night light across the room), magnolia walls, a cheap laminate floor, single bed
    under the window, a radiator, a kettle on a shelf, TAPED BOXES stacked (props drawn by the shot: cardboard_box). STEPS_OUT is the outside:
    the front steps of his grey building in snow at dusk, the front door behind him (door=0..1 closing).
    tod 'winter_day_to_night' (phase 0 day .. 1 night through the window) | 'snow_dusk' (STEPS_OUT).
    pts: box_seat (the box he sits on, centre top), boxes_a, boxes_b, bed, window, door (STEPS_OUT), step_top, step_mid, lamp_post."""
    CAMS = {
        "BOX_SIT":   ((1.3, 2.35, .3), (-.1, .45, 2.1), 800.0),
        "STEPS_OUT": ((0.0, .55, -2.4), (0.0, 1.55, 1.2), 900.0, dict(exterior=True)),
    }
    TOD = MAXFLAT_TOD
    def spec(self, tod, exterior=False, phase=0.0, door=0.0, **o):
        if exterior or tod == "snow_dusk":
            mats = dict(floor=_box_mat(PAL["snow"], "plain"), n=_box_mat(PAL["apt_grey"], "brick", "#6a7282", line="#4a5262"), wall=_box_mat(PAL["apt_grey"], "brick"))
            boxes = [dict(lo=(-1.4, 0, .9), hi=(1.4, .18, 2.0), col="#b8c0cc"), dict(lo=(-1.4, .18, 1.25), hi=(1.4, .36, 2.0), col="#c4ccd6"),
                     dict(lo=(-1.4, .36, 1.6), hi=(1.4, .54, 2.0), col="#d0d6de")]
            lights = [dict(pos=(-1.6, 2.6, 1.7), col="#ffd8a0", k=1.0, rad=1.4, glow_r=240), dict(pos=(0, 1.6, 1.9), col="#ffc070", k=.6 * (1 - door), rad=1.0)]
            return dict(room=(-5, 5, 9, -6, 2.0), open_top=True, mats=mats, boxes=boxes, lights=lights, amb=("#5a6a8a", .5), windows=[], doors=[],
                        out="snow_dusk", snow_fall=True, door=door,
                        pts=dict(door=(0, 1.3, 2.0), step_top=(0, .54, 1.8), step_mid=(0, .36, 1.45), step_low=(0, .18, 1.1), lamp=(-1.6, 2.6, 1.7)))
        day = 1 - float(phase)
        out = "winter" if phase < .5 else "snow_dusk"
        mats = dict(floor=_box_mat("#b89a78", "boards", "#a08462"), wall=_box_mat("#e6dcc8", "plain"), ceil=_box_mat("#ece6da", "plain"))
        boxes = [dict(lo=(-1.9, 0, 2.0), hi=(-.9, .45, 2.95), col="#8a9ab0", pat="fabric"),     # the bed (stripped)
                 dict(lo=(1.2, 0, 2.85), hi=(1.95, .55, 2.98), col="#e8e8ea", mat=_box_mat("#e8e8ea", "panel", rail=.06)),   # radiator
                 dict(lo=(1.3, .95, 2.75), hi=(1.98, 1.0, 3.0), col="#8a6a4a")]                  # the shelf (kettle drawn)
        lights = [dict(pos=(1.6, 2.5, 1.2), col="#ffd8a8", k=.7 * (1 - day) * (phase > .7), rad=1.5)]
        return dict(room=(-2.0, 2.0, 2.5, -1.0, 3.0), mats=mats, boxes=boxes, lights=lights,
                    amb=(mix("#7a84a0", "#2a3248", phase), .26 * day + .12),
                    windows=[dict(wall="n", a=(-1.6, -.4), y=(.9, 2.2), out=out, light=.15 + .35 * day)], doors=[], out=out, out_k=.35 + .6 * day,
                    pts=dict(box_seat=(.0, .5, 1.6), boxes_a=(.8, 0, 2.2), boxes_b=(-.7, 0, 1.0), bed=(-1.4, .45, 2.45), window=(-1.0, 1.55, 3.0), kettle=(1.6, 1.0, 2.88)))
    def deco(self, pl, cam, S, o):
        def P(x, y, z): return cam.pt(v3(x, y, z)) if cam.depth(v3(x, y, z)) > .05 else None
        if "step_top" in S["pts"]:   # the front door (closing), the lamp, the snow
            q = [P(-.55, .54, 1.99), P(-.55, 2.6, 1.99), P(.55, 2.6, 1.99), P(.55, .54, 1.99)]
            if all(q):
                pl.flat(poly(q), "#4a3a3a"); pl.ink(poly(q), 4, INK_W)
                gap = S.get("door", 0)
                if gap < 1:
                    g = [P(.55 - .9 * (1 - gap), .54, 1.99), P(.55 - .9 * (1 - gap), 2.6, 1.99), P(.55, 2.6, 1.99), P(.55, .54, 1.99)]
                    if all(g): pl.flat(poly(g), "#ffcf8a", alpha=.9)
            c = P(-1.6, 2.6, 1.7)
            if c: r = cam.rad(v3(-1.6, 2.6, 1.7), .14); pl.flat(ellipse(c[0], c[1], r, r * 1.2), "#fff0c8"); pl.ink(ellipse(c[0], c[1], r, r * 1.2), 3, INK_W)
            return
        c = P(1.6, 1.0, 2.88)
        if c:
            r = cam.rad(v3(1.6, 1.0, 2.88), .09)
            form(pl, poly([(c[0] - r, c[1]), (c[0] - r * .8, c[1] - r * 1.8), (c[0] + r * .8, c[1] - r * 1.8), (c[0] + r, c[1])]), "#e8e4dc", light=(.3, -.5, .7), ink=max(2, r * .1), ink_col=INK_W)


# ---------------------------------------------------------------- Theo's flat (C: 30, 31)
class TheoFlat(_Box):
    """Theo's plain flat at night: warm-beige walls, a rug on the boards, THE WORN GREEN COUCH (couch_green) along the left wall with its
    folded blanket (the blanket is a cast prop the shot draws), a low coffee table, THE LAMP at the couch's end (lamp prop, on/off: the first
    warm light), a window behind (night blue), the WALL CALENDAR (no numerals) over the couch (calendar prop, flip 0..3).
    tod 'lamp_night' (lamp=1 on | 0 off) | 'cycle3' (phase 0..3: day-night three times in the window; lamp on in the nights).
    pts: couch (seat centre), couch_head (the pillow end), couch_feet, lamp (the lamp's base), lamp_bulb, table, calendar, window, theo_stand."""
    CAMS = {
        "COUCH_LAMP": ((1.55, 1.0, -.15), (-.6, .75, 2.0), 850.0),
        "COUCH_HIGH": ((1.1, 2.45, -.4), (-.4, .4, 1.7), 760.0),
    }
    TOD = THEOFLAT_TOD
    def spec(self, tod, lamp=1.0, phase=0.0, **o):
        if tod == "cycle3":
            day = .5 + .5 * math.cos(phase * 2 * math.pi); lamp = 1.0 if day < .5 else 0.0
        else: day = 0.0
        out = "day" if day > .5 else "night"
        mats = dict(floor=_box_mat("#7a5a3e", "boards", "#6a4a30", gloss=.3), wall=_box_mat(PAL["theo_wall"], "plain", rail=None), ceil=_box_mat("#d8ccb0", "plain"))
        boxes = [dict(lo=(-1.95, 0, .6), hi=(-1.1, .45, 2.6), col=PAL["couch_green"], pat="fabric"),     # seat
                 dict(lo=(-2.0, .45, .6), hi=(-1.75, .95, 2.6), col=PAL["couch_green"], pat="fabric"),   # back
                 dict(lo=(-1.95, .45, .45), hi=(-1.1, .7, .65), col="#3e5a3e", pat="fabric"),             # arm (head end)
                 dict(lo=(-1.95, .45, 2.55), hi=(-1.1, .7, 2.75), col="#3e5a3e", pat="fabric"),           # arm (feet end)
                 dict(lo=(-.85, 0, 1.0), hi=(-.15, .42, 2.0), col="#8a6a48"),                             # coffee table
                 dict(lo=(-1.9, 0, 2.8), hi=(-1.3, .6, 3.3), col="#6a5038"),                              # side table under the lamp
                 dict(lo=(-1.7, .001, .5), hi=(.2, .012, 2.9), col="#8a4a3a", pat="fabric")]              # the rug
        lights = [dict(pos=(-1.6, 1.25, 3.05), col=PAL["lamp_warm"], k=2.0 * lamp, rad=1.4, glow_r=300)]
        return dict(room=(-2.0, 2.0, 2.6, -1.5, 3.5), mats=mats, boxes=boxes, lights=lights, amb=(mix("#2a3048", "#a8a8b0", day), .28 + .35 * day),
                    windows=[dict(wall="n", a=(-.3, 1.2), y=(.95, 2.2), out=out, light=.25 + .8 * day)], doors=[], out=out, out_k=.6 + .4 * day,
                    lamp=lamp,
                    pts=dict(couch=(-1.5, .45, 1.6), couch_head=(-1.5, .6, .8), couch_feet=(-1.5, .5, 2.4), lamp=(-1.6, .6, 3.05),
                             lamp_bulb=(-1.6, 1.25, 3.05), table=(-.5, .42, 1.5), calendar=(-1.99, 1.6, 1.6), window=(.45, 1.55, 3.5), theo_stand=(-.9, 0, 2.9)))
    def deco(self, pl, cam, S, o):
        def P(x, y, z): return cam.pt(v3(x, y, z)) if cam.depth(v3(x, y, z)) > .05 else None
        c = P(-1.6, .6, 3.05)
        if c and o.get("draw_lamp", True):
            s_ = cam.rad(v3(-1.6, .6, 3.05), .75)
            lamp(pl, c[0], c[1], s_, on=S.get("lamp", 1.0) > .5)


# ---------------------------------------------------------------- the new flat (C: 35-41)
class NewFlat(_Box):
    """Max's new flat a year later in SUMMER GOLD: the sunny front steps and his door (STEPS_LOW, DOOR_KEY: exterior), and the bright little
    kitchen: warm cream walls, a tiled splashback, the counter along the left with the fruit bowl, a couple of unpacked boxes, and THE BIG
    WINDOW at the back (the party window: the six pop up from below its sill in 39; the sill height is pts['sill']).
    pts: step_top, step_mid, door, lock (STEPS / DOOR); counter, phone (on the counter, near), fruit_bowl, window, sill (centre of the sill),
    sill_l, sill_r (its ends), max_mark (where Max stands, KITCHEN_WIDE), kettle."""
    CAMS = {
        "STEPS_LOW":    ((0.0, .3, -2.3), (0.0, 1.45, 1.2), 850.0, dict(exterior=True)),
        "DOOR_KEY":     ((.35, 1.25, .9), (.05, 1.05, 2.0), 1000.0, dict(exterior=True)),
        "COUNTER_LOW":  ((-1.25, 1.0, -.6), (-.2, 1.1, 3.0), 900.0),
        "KITCHEN_WIDE": ((.9, 1.5, -1.2), (-.3, 1.3, 3.0), 800.0),
        "SMILE_CLOSE":  ((.3, 1.3, .5), (.6, 1.75, 2.5), 950.0),
        "TURN_WALK":    ((.2, 1.5, -1.0), (0.0, 1.35, 3.0), 850.0),
    }
    TOD = NEWFLAT_TOD
    def spec(self, tod, exterior=False, **o):
        if exterior:
            mats = dict(floor=_box_mat("#c8b090", "tiles", "#b89a78"), n=_box_mat("#e8c8a0", "brick", "#d8b088", line="#a87a58"), wall=_box_mat("#e8c8a0", "brick"))
            boxes = [dict(lo=(-1.3, 0, .9), hi=(1.3, .18, 2.0), col="#d8c8b0"), dict(lo=(-1.3, .18, 1.25), hi=(1.3, .36, 2.0), col="#e0d0b8"),
                     dict(lo=(-1.3, .36, 1.6), hi=(1.3, .54, 2.0), col="#e8d8c0")]
            lights = [dict(pos=(2.5, 3.5, -.5), col="#ffd890", k=1.6, rad=4.0)]
            return dict(room=(-5, 5, 9, -6, 2.0), open_top=True, mats=mats, boxes=boxes, lights=lights, amb=("#b8a898", .6), windows=[], doors=[],
                        out="summer", pts=dict(door=(0, 1.3, 2.0), lock=(.38, 1.05, 1.99), step_top=(0, .54, 1.8), step_mid=(0, .36, 1.45), step_low=(0, .18, 1.1)),
                        glows=[((2.5, 3.5, -.5), 600, "#ffd890", .35)])
        mats = dict(floor=_box_mat("#d8b890", "boards", "#c8a478", gloss=.5), wall=_box_mat(PAL["summer_wall"], "plain"),
                    w=_box_mat(PAL["kitchen_tile"], "tiles", "#d8c8a8", line="#b8a888", k_line=.3), ceil=_box_mat("#fbf0dc", "plain"))
        boxes = [dict(lo=(-2.0, 0, -.5), hi=(-1.4, .92, 2.6), col="#f2ead8", mat=_box_mat("#f2ead8", "panel", rail=.55)),  # counter base
                 dict(lo=(-2.02, .92, -.52), hi=(-1.35, .97, 2.62), col="#c8a070"),                                      # worktop
                 dict(lo=(-1.25, .9, 3.25), hi=(1.25, .98, 3.5), col=PAL["window_frame"]),                                # the sill
                 dict(lo=(.9, 0, 2.4), hi=(1.5, .45, 2.9), col="#c89a6a", pat="plain"), dict(lo=(.95, .45, 2.45), hi=(1.45, .8, 2.85), col="#d0a472")]
        lights = [dict(pos=(0, 1.9, 3.0), col="#ffd890", k=.55, rad=1.6, glow_r=500)]
        return dict(room=(-2.0, 2.0, 2.7, -1.5, 3.5), mats=mats, boxes=boxes, lights=lights, amb=("#c0a490", .4),
                    windows=[dict(wall="n", a=(-1.2, 1.2), y=(.98, 2.35), out="summer", light=.55)], doors=[], out="summer", out_k=.92,
                    pts=dict(counter=(-1.68, .97, 1.0), phone=(-1.65, .97, .3), fruit_bowl=(-1.68, .97, 1.4), kettle=(-1.7, .97, 2.2), window=(0, 1.65, 3.5),
                             sill=(0, .98, 3.3), sill_l=(1.2, .98, 3.3), sill_r=(-1.2, .98, 3.3), max_mark=(-.2, 0, 1.6), boxes=(1.2, 0, 2.6)))
    def deco(self, pl, cam, S, o):
        def P(x, y, z): return cam.pt(v3(x, y, z)) if cam.depth(v3(x, y, z)) > .05 else None
        if "lock" in S["pts"]:      # the front door: a sage-green door, brass handle and lock, a potted plant by the step
            q = [P(-.55, .54, 1.99), P(-.55, 2.6, 1.99), P(.55, 2.6, 1.99), P(.55, .54, 1.99)]
            if all(q):
                pl.flat(poly(q), "#7a9a7a"); pl.ink(poly(q), 4, INK_W)
                for k in range(2):
                    a, b = .2 + k * .95, .95 + k * .95
                    r_ = [P(-.4, .54 + a, 1.985), P(-.4, .54 + b, 1.985), P(.4, .54 + b, 1.985), P(.4, .54 + a, 1.985)]
                    if all(r_): pl.ink(poly(r_), 3, "#4a6a4a")
            c = P(.38, 1.05, 1.98)
            if c: r = cam.rad(v3(.38, 1.05, 1.98), .04); pl.flat(ellipse(c[0], c[1], r, r), "#d8b048"); pl.ink(ellipse(c[0], c[1], r, r), max(1.5, r * .15), INK_W)
            c = P(-1.0, .54, 1.75)
            if c: pot_plant(pl, c[0], c[1], cam.rad(v3(-1.0, .54, 1.75), .5))
            return
        # mullions on the big window
        for xw in (-.4, .4):
            q = [P(xw, .98, 3.49), P(xw, 2.35, 3.49)]
            if all(q): pl.stroke(q, 10, 10, PAL["window_frame"], taper=(0, 0)); pl.stroke(q, 2, 2, INK_W, alpha=.5, taper=(0, 0))
        q = [P(-1.2, 1.7, 3.49), P(1.2, 1.7, 3.49)]
        if all(q): pl.stroke(q, 8, 8, PAL["window_frame"], taper=(0, 0))
        c = P(-1.68, .97, 1.4)
        if c and o.get("draw_bowl", True): fruit_bowl(pl, c[0], c[1], cam.rad(v3(-1.68, .97, 1.4), .32))

def cast_hash():
    """the hash B and C put in their bake keys (Keeper already includes it)"""
    return _filehash(__file__, D.__file__)
