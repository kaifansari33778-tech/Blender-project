
# ============================================================================================================================
# ====================================================================== THE FROGS (Artist A)
# ============================================================================================================================
# A frog is a real 3D model (ellipsoids, leg tubes, toe chains, a webbing plane), RAY-CAST per pixel through any Cam (exact
# hits, a z-buffer, true normals), the trunk's normals blended so head and body read as one soft form, then painted in the
# depthlight recipe (soft gradient, one core shadow, cool bounce, warm rim, front fill, wet gloss) with the face (gold eyes with
# horizontal pupils and real 3D lids, tympanum, brows, mouth) and a warm ink line. Frog frame: x = the frog's LEFT, y up,
# z = where its face points. Units: the head is about 2.5 wide; a sitting frog is about 2.7 tall and 4.5 long.

def _rot(yaw=0.0, pitch=0.0, roll=0.0):
    """frog-frame rotation: yaw about y (+ turns the face to ITS left), pitch about x (+ = nose DOWN), roll about z"""
    a, p, r = math.radians(yaw), math.radians(pitch), math.radians(roll)
    Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    Rx = np.array([[1, 0, 0], [0, math.cos(p), -math.sin(p)], [0, math.sin(p), math.cos(p)]])
    Rz = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1]])
    return Ry @ Rx @ Rz

def _perp(u):
    a = np.array([0, 1.0, 0]) if abs(u[1]) < .9 else np.array([1.0, 0, 0])
    v = unit(np.cross(u, a)); w = np.cross(u, v); return v, w

def E(c, ax, grp, part, R=None):
    """an ellipsoid primitive: centre c, semi-axes ax (3 numbers along R's columns, default frog axes)"""
    R = np.eye(3) if R is None else np.asarray(R, float)
    return dict(c=np.array(c, float), A=R * np.array(ax, float)[None, :], grp=grp, part=part)

def tube(A, B, ra, rb, grp, part, n=3):
    """a tapered limb segment A->B as overlapping ellipsoids + round ends"""
    A, B = np.array(A, float), np.array(B, float); d = B - A; L = np.linalg.norm(d) + 1e-9; u = d / L; v, w = _perp(u)
    out = []
    for k in range(n):
        t = (k + .5) / n; r = ra + (rb - ra) * t
        out.append(dict(c=A + d * t, A=np.stack([u * (L / n * .5 * 1.55 + r * .25), v * r, w * r], 1), grp=grp, part=part))
    out.append(E(A, (ra, ra, ra), grp, part)); out.append(E(B, (rb, rb, rb), grp, part))
    return out

# ---------------------------------------------------------------- species (the cast's colours and build)
SPECIES = {
  # hero: leaf green, cream throat/belly, gold eyes, brown mask stripe over the tympanum, ORANGE webbed toes; lean and springy
  "frog2": dict(back="#58c040", back_sh="#1f5a3a", mark="#3f8a2c", belly="#f2e6c2", belly_sh="#a89a8a", toe="#ff8f2e", toe_sh="#b04a26",
                iris="#f4b62c", iris_dk="#a8640e", pupil="h", mask="#5a3018", lid=.22, brow=6, build=(1.0, .96, 1.04), head=(1.0, 1.0, 1.0),
                eye=1.0, tymp=1.0, leg=1.0, pad=1.0, spots=7, scale=1.0, gloss=.32, rim="#ffd890"),
  # frog 1: dusty olive-grey, blue-grey belly, grey toes, rounder and softer, heavy lids, brows down at the outer ends
  "frog1": dict(back="#98a070", back_sh="#3c4450", mark="#6e7458", belly="#b9c2c8", belly_sh="#7a7c8c", toe="#a3a29a", toe_sh="#5e5c62",
                iris="#e6cc84", iris_dk="#b08a44", pupil="h", lid=.3, pup_h=.3, brow=-10, build=(1.08, 1.02, 1.0), head=(1.02, 1.04, 1.0),
                eye=.96, tymp=.95, leg=1.02, pad=.9, spots=5, scale=1.0, gloss=.2, rim="#ffd890"),
  # C1 Top Comment: American bullfrog: biggest, olive-brown, heavy jowls, huge tympanum, half lids
  "c1": dict(back="#8c8a2a", back_sh="#4a4022", mark="#5e5a2c", belly="#ece0b2", belly_sh="#9a8c7a", toe="#8c8a4a", toe_sh="#4a4230",
             iris="#d2a03c", iris_dk="#7a5418", pupil="h", lid=.5, brow=0, build=(1.15, 1.0, 1.0), head=(1.12, 1.0, 1.0), jowl=1.25,
             eye=.92, tymp=1.75, leg=1.1, pad=.8, spots=9, scale=1.55, gloss=.22, rim="#ffd890"),
  # C2 Reply Guy: red-eyed tree frog: small, bright green, red eyes (vertical pupils), big sticky toe pads, blue flanks
  "c2": dict(back="#55c246", back_sh="#1e5a40", mark="#3e9a38", belly="#f0e8b8", belly_sh="#a09880", toe="#c8c84a", toe_sh="#6a7030",
             iris="#e8321e", iris_dk="#8a1410", pupil="v", flank="#3a6ad0", lid=.0, brow=8, build=(.9, .95, .95), head=(1.0, 1.0, 1.0),
             eye=1.25, tymp=.6, leg=.8, pad=1.7, spots=0, scale=.6, gloss=.3, rim="#ffd890"),
  # C3 Concern Troll: glass frog: pale translucent lime, big soft face, silver eyes
  "c3": dict(back="#cfe6a0", back_sh="#6a8a70", mark="#b8d888", belly="#ecf4dc", belly_sh="#a8b8a8", toe="#d8eab8", toe_sh="#8aa088",
             iris="#e8e2c8", iris_dk="#8a8a7a", pupil="h", lid=.15, brow=-14, build=(.95, .95, .95), head=(1.12, 1.08, 1.05),
             eye=1.12, tymp=.6, leg=.85, pad=1.3, spots=14, scale=1.0, gloss=.35, trans=.55, rim="#fff0b0"),
  # C4 ALL CAPS: poison dart frog: the smallest, blue with black spots, dark eyes
  "c4": dict(back="#3a78dc", back_sh="#162a64", mark="#0e1222", belly="#2e5cc0", belly_sh="#14244c", toe="#2a4a9a", toe_sh="#101a3a",
             iris="#3a3046", iris_dk="#100c16", pupil="h", lid=.0, brow=18, build=(.95, .95, .95), head=(1.05, 1.0, 1.0),
             eye=1.05, tymp=.6, leg=.85, pad=1.1, spots=16, big_spots=True, scale=.5, gloss=.4, rim="#ffd890"),
  # C5 The Doomer: old grey warty toad, heavy brow ridges, eyes shut
  "c5": dict(back="#a8745c", back_sh="#5a3438", mark="#8a5a48", belly="#d4ccba", belly_sh="#8a8078", toe="#9a9284", toe_sh="#5a5250",
             iris="#c8903a", iris_dk="#6a4418", pupil="h", lid=1.0, brow=-4, build=(1.15, .95, .95), head=(1.05, .95, .95),
             eye=.85, tymp=.8, leg=1.0, pad=.6, spots=0, warts=60, ridge=True, scale=1.2, gloss=.12, rim="#ffd890"),
  # C6 The Latecomer: froglet, sandy tan, big head, thin legs, a short tail stump
  "c6": dict(back="#e8a03c", back_sh="#8a4a2a", mark="#c88030", belly="#f0e2c0", belly_sh="#9a8a78", toe="#c8a87a", toe_sh="#6a5444",
             iris="#e0b040", iris_dk="#7a5a18", pupil="h", lid=.0, brow=4, build=(.85, .9, .85), head=(1.2, 1.15, 1.1),
             eye=1.2, tymp=.7, leg=.65, pad=.9, spots=4, tail=True, scale=.6, gloss=.28, rim="#ffd890"),
}

# ---------------------------------------------------------------- faces: lids, brows, mouth
FACES = {
    #            lid   tilt  brow  bdy    mouth     open corners  look         lower
    "calm":     (None, 0,    None, 0,     "line",   0,   .25,   (0, 0)),
    "hopeful":  (.12,  -6,   -12,  .06,   "smile",  0,   .6,    (0, .5)),
    "bright":   (.05,  -4,   -16,  .08,   "smile",  0,   .75,   (0, .6)),
    "smile":    (.25,  -4,   -8,   .04,   "smile",  0,   .9,    (0, 0)),
    "warm":     (.38,  -6,   -10,  .02,   "smile",  0,   .85,   (0, 0)),
    "dazed":    (.5,   8,    -14,  0,     "wavy",   0,   -.1,   (.3, .2)),
    "sleepy":   (.62,  4,    -6,   0,     "line",   0,   .2,    (0, -.2)),
    "blank":    (.1,   0,    0,    .06,   "line",   0,   0,     (0, 0)),
    "curious":  (.0,   0,    -8,   .08,   "o",      .25, 0,     (0, -.6)),
    "down":     (.1,   0,    -4,   .04,   "line",   0,   0,     (0, -1)),
    "wide":     (.0,   0,    -18,  .14,   "o",      .3,  0,     (0, -.8)),
    "gasp":     (.0,   0,    -20,  .14,   "o",      .55, 0,     (0, -.4)),
    "shout":    (.15,  18,   22,   -.02,  "open",   .75, -.3,   (0, -.7)),
    "scream":   (.0,   14,   26,   -.04,  "open",   1.0, -.5,   (0, -.7)),
    "furious":  (.22,  22,   30,   -.06,  "open",   .85, -.6,   (0, -.7)),
    "straining":(.55,  18,   26,   -.04,  "open",   .7,  -.4,   (0, -.5)),
    "bored":    (.52,  0,    0,    0,     "line",   0,   -.1,   (0, -.6)),
    "speak":    (.52,  2,    2,    0,     "open",   .35, -.1,   (0, -.6)),
    "eager":    (.0,   -4,   -10,  .1,    "smile",  .3,  .6,    (0, -.6)),
    "pity":     (.3,   -16,  -26,  .1,    "frown",  0,   -.45,  (0, -.7)),
    "pity_blink":(1.0, -16,  -26,  .1,    "frown",  0,   -.45,  (0, -.7)),
    "weary":    (1.0,  -6,   -14,  -.02,  "frown",  0,   -.6,   (0, 0)),
    "exhale":   (1.0,  -6,   -16,  -.02,  "o",      .3,  -.5,   (0, 0)),
    "unmoved":  (.55,  0,    0,    0,     "line",   0,   -.15,  (0, -.6)),
    "hope_look":(.0,   -6,   -14,  .1,    "smile",  .2,  .5,    (0, -1)),
    "deflated": (.35,  -10,  -18,  .02,   "frown",  0,   -.6,   (0, -1)),
    "cheer":    (.0,   -14,  -30,  .14,   "open",   .75, .9,    (0, -.7)),
    "cheer_wide":(.0,  -14,  -30,  .14,   "open",   1.0, .9,    (0, -.7)),
    "watch":    (.0,   -6,   -16,  .1,    "smile",  0,   .45,   (0, .9)),
    "calm_up":  (.18,  -4,   -8,   .04,   "smile",  0,   .4,    (0, .9)),
    "lockin":   (.42,  20,   26,   -.06,  "line",   0,   -.1,   (0, .3)),
    "closed":   (1.0,  0,    -6,   0,     "smile",  0,   .4,    (0, 0)),
}
def FACE(name="calm", **kw):
    """a face spec: FACE('shout', look=(0, -1), lid=.3). lid None = the species' own resting lid; blink=True shuts the eyes"""
    lid, tilt, brow, bdy, mouth, op, cor, look = FACES[name]
    f = dict(lid=lid, tilt=tilt, brow=brow, brow_dy=bdy, mouth=mouth, open=op, corners=cor, look=look, blink=False, name=name)
    f.update(kw); return f

# ---------------------------------------------------------------- poses: the body and the leg joints (per side, s = +1 the frog's left)
def _pose(pose, s, P):
    """returns dict(body=[...ellipsoid specs], pivot=head pivot, legs: hip/knee/ankle/foot/fdir, arm: sh/el/wr/hdir)"""
    bw, bh, bl = P["build"]
    if pose in ("sit", "lookup", "lean"):
        body = [((0, 1.22, -.3), (1.12 * bw, .95 * bh, 1.38 * bl), -22), ((0, .92, -1.35), (1.08 * bw, .84 * bh, .95), -8),
                ((0, 1.15, .55), (.98 * bw, .85 * bh, .8), -25)]
        piv = (0, 1.62, .62)
        leg = dict(hip=(s * .78, .95, -1.45), knee=(s * 1.62, .72, -.15), ankle=(s * 1.25, .3, -1.72), foot=(s * 1.72, .1, -.62),
                   fdir=(s * .45, 0, 1.0), spread=1.0)
        arm = dict(sh=(s * .72, 1.18, .72), el=(s * 1.0, .72, .86), wr=(s * .86, .16, 1.28), hdir=(s * .35, 0, 1.0))
    elif pose == "flat":        # belly flat, legs splayed (dazed after the fall)
        body = [((0, .72, -.35), (1.28 * bw, .66 * bh, 1.45 * bl), -3), ((0, .6, -1.4), (1.15 * bw, .6 * bh, .95), 0),
                ((0, .72, .55), (1.05 * bw, .62 * bh, .8), -4)]
        piv = (0, 1.05, .72)
        leg = dict(hip=(s * .85, .62, -1.45), knee=(s * 2.15, .38, -1.05), ankle=(s * 2.55, .2, -2.35), foot=(s * 3.05, .08, -3.15),
                   fdir=(s * .55, 0, -1.0), spread=1.15)
        arm = dict(sh=(s * .8, .72, .72), el=(s * 1.5, .4, 1.0), wr=(s * 1.95, .12, 1.55), hdir=(s * .8, 0, .6))
    elif pose == "lounge":      # C1: belly flat on the rim, legs tucked, hands under the chin
        body = [((0, .8, -.4), (1.22 * bw, .74 * bh, 1.42 * bl), -6), ((0, .66, -1.4), (1.12 * bw, .66 * bh, .95), 0),
                ((0, .8, .55), (1.02 * bw, .7 * bh, .8), -8)]
        piv = (0, 1.12, .72)
        leg = dict(hip=(s * .8, .7, -1.45), knee=(s * 1.55, .48, -.35), ankle=(s * 1.3, .22, -1.75), foot=(s * 1.75, .08, -.85),
                   fdir=(s * .5, 0, 1.0), spread=.9)
        arm = dict(sh=(s * .75, .78, .75), el=(s * 1.15, .38, .75), wr=(s * .62, .12, 1.42), hdir=(s * .1, 0, 1.0))
    elif pose == "lifted":      # hanging under a balloon sac: legs dangling and paddling
        body = [((0, 1.22, -.3), (1.05 * bw, .95 * bh, 1.3 * bl), -48), ((0, .7, -1.05), (1.0 * bw, .84 * bh, .9), -40),
                ((0, 1.25, .5), (.95 * bw, .85 * bh, .8), -50)]
        piv = (0, 1.72, .55)
        ph = P.get("_paddle", 0.0); k = 1 if s > 0 else -1; sw = math.sin(ph * math.pi + (0 if s > 0 else math.pi))
        leg = dict(hip=(s * .7, .55, -1.2), knee=(s * 1.15, -.35 + .25 * sw, -1.0 + .3 * sw), ankle=(s * 1.0, -1.25 + .2 * sw, -1.35 - .2 * sw),
                   foot=(s * 1.15, -1.95 + .15 * sw, -1.0), fdir=(s * .3, -.8, .5), spread=1.2)
        arm = dict(sh=(s * .7, 1.05, .62), el=(s * 1.05, .45, .85 - .25 * sw), wr=(s * .95, -.15, 1.1 + .2 * sw), hdir=(s * .3, -.7, .6))
    elif pose == "leap":        # stretched out in the air, hind legs straight back
        body = [((0, 1.4, -.3), (1.0 * bw, .85 * bh, 1.55 * bl), 0), ((0, 1.35, -1.55), (.95 * bw, .78 * bh, .9), 0),
                ((0, 1.42, .6), (.95 * bw, .8 * bh, .8), 0)]
        piv = (0, 1.62, .9)
        leg = dict(hip=(s * .7, 1.3, -1.75), knee=(s * 1.05, 1.15, -3.2), ankle=(s * .95, 1.05, -4.55), foot=(s * 1.05, 1.0, -5.3),
                   fdir=(s * .25, 0, -1.0), spread=1.2)
        arm = dict(sh=(s * .72, 1.2, .8), el=(s * 1.0, .8, 1.25), wr=(s * .95, .62, 2.0), hdir=(s * .25, -.2, 1.0))
    elif pose == "splat":       # spread-eagled (on a wall / belly up): every leg out in the body plane
        body = [((0, .62, -.3), (1.3 * bw, .55 * bh, 1.5 * bl), 0), ((0, .55, -1.45), (1.18 * bw, .5 * bh, .95), 0),
                ((0, .62, .6), (1.05 * bw, .52 * bh, .8), 0)]
        piv = (0, .95, .95)
        leg = dict(hip=(s * .85, .55, -1.5), knee=(s * 2.2, .45, -2.0), ankle=(s * 2.35, .3, -3.25), foot=(s * 2.95, .2, -3.95),
                   fdir=(s * .5, 0, -1.0), spread=1.25)
        arm = dict(sh=(s * .82, .6, .7), el=(s * 1.75, .45, 1.05), wr=(s * 2.25, .3, 1.75), hdir=(s * .7, 0, .8))
    elif pose == "lockin":      # low crouch, coiled, ready to spring
        body = [((0, .98, -.35), (1.16 * bw, .86 * bh, 1.4 * bl), -12), ((0, .78, -1.38), (1.1 * bw, .78 * bh, .95), -4),
                ((0, .95, .52), (1.0 * bw, .78 * bh, .8), -14)]
        piv = (0, 1.3, .7)
        leg = dict(hip=(s * .8, .8, -1.45), knee=(s * 1.75, .62, -.25), ankle=(s * 1.3, .24, -1.8), foot=(s * 1.85, .08, -.72),
                   fdir=(s * .5, 0, 1.0), spread=1.05)
        arm = dict(sh=(s * .74, .95, .72), el=(s * 1.12, .5, .82), wr=(s * .92, .12, 1.32), hdir=(s * .35, 0, 1.0))
    else:
        raise ValueError(pose)
    return body, piv, leg, arm

# ---------------------------------------------------------------- the model
class Frog:
    """Frog(kind, pose='sit', head=(yaw, pitch, roll), face=FACE(...), sac=0..2.2 (0 none, .55 shout, 1 balloon = head size,
    1.9 bigger than the body), sac_empty=False (C1's limp bag), joints={...} (override any leg joint: e.g. {'L': dict(knee=(..)),
    'armR': dict(wr=(..))}), paddle=0..1 (lifted pose), mud=0..1 (sunk: the mud plane at that fraction of the body height), seed.
    kind: 'frog2', 'frog1', 'c1'..'c6' or a SPECIES-like dict."""
    def __init__(self, kind="frog2", pose="sit", head=(0, 0, 0), face=None, sac=0.0, sac_empty=False, joints=None, paddle=0.0,
                 mud=0.0, seed=0, ink=None):
        self.P = dict(SPECIES[kind]) if isinstance(kind, str) else dict(kind)
        self.kind = kind if isinstance(kind, str) else "custom"
        self.P["_paddle"] = paddle
        self.pose, self.head, self.sac, self.sac_empty, self.joints, self.mud, self.seed = pose, head, sac, sac_empty, joints or {}, mud, seed
        self.face = face or FACE("calm")
        self.build()

    def build(self):
        P = self.P; hw, hh, hl = P["head"]
        prims = []
        body, piv, _, _ = _pose(self.pose, 1, P)
        for c, ax, tilt in body:
            prims.append(E(c, ax, "trunk", "body", _rot(0, tilt, 0)))
        if P.get("tail"):
            prims.append(E((0, .62, -2.2), (.28, .24, .62), "trunk", "tail", _rot(0, 18, 0)))
        # the head, built about its pivot then turned (yaw, pitch, roll) and placed at the pose's pivot
        HR = _rot(*self.head); self.HR = HR; self.piv = np.array(piv, float)
        B0 = np.array((0, 1.5, .6))                     # the head was modelled with its pivot here
        def hp(p): return self.piv + HR @ (np.array(p, float) - B0)
        def hE(c, ax, part, R=None, grp="trunk"):
            R0 = np.eye(3) if R is None else R
            return dict(c=hp(c), A=HR @ R0 * np.array(ax, float)[None, :], grp=grp, part=part)
        self.hp = hp
        jw = P.get("jowl", 1.0)
        self.head_ell = [((0, 1.9, 1.02), (1.22 * hw, .64 * hh, 1.05 * hl)), ((0, 1.8, 1.7), (.86 * hw, .5 * hh, .62 * hl)),
                         ((0, 1.5, 1.0), (1.12 * hw * jw, .52 * hh * (1 + (jw - 1) * .6), .98 * hl))]
        prims += [hE(self.head_ell[0][0], self.head_ell[0][1], "head"), hE(self.head_ell[1][0], self.head_ell[1][1], "head"),
                  hE(self.head_ell[2][0], self.head_ell[2][1], "jaw")]
        er = .45 * P["eye"]; self.er = er
        self.eyes = []
        for s in (1, -1):
            ec = (s * .68 * hw, 2.32 + (er - .45) * .5, 1.22 * hl)
            prims.append(hE(ec, (er, er, er), "eye", grp="eye"))
            self.eyes.append((s, hp(ec)))
            # the lid skin around the eye's base (a ring that hides the eye's lower half in the head)
            prims.append(hE((s * .62 * hw, 2.12, 1.12 * hl), (er * .95, er * .62, er * 1.02), "head"))
            if P.get("ridge"):     # the toad's heavy brow ridge and the parotoid gland behind the eye
                prims.append(hE((s * .66 * hw, 2.55, 1.15 * hl), (er * 1.05, er * .32, er * .9), "head", _rot(0, 0, -s * 8)))
                prims.append(hE((s * .82 * hw, 2.12, .25), (.38, .3, .62), "head", _rot(s * 12, 0, 0)))
        # the vocal sac under the chin
        self.sac_r = 0.0
        if self.sac_empty:
            prims.append(hE((0, 1.08, 1.45), (.78 * hw, .45, .5), "sac", grp="sac"))
            self.sac_c = hp((0, 1.08, 1.45)); self.sac_r = .6
        elif self.sac > .05:
            r = hw * (.35 + .62 * self.sac); self.sac_r = r
            c = (0, 1.38 - r * .82, 1.5 + r * .32)
            prims.append(hE(c, (r * 1.02, r, r * .96), "sac", grp="sac")); self.sac_c = hp(c)
        # face anchors (head-local -> frog frame)
        self.tymp = [(s, hp(self.surf((0, 1.98, .42 * hl), (s, .05, -.12), .01)), HR @ unit(np.array((s * 1.0, .12, -.3)))) for s in (1, -1)]
        self.nose = [hp(self.surf((s * .2 * hw, 1.85, 1.7 * hl), (s * .3, .75, .6), .0)) for s in (1, -1)]
        self.mouth_y = 1.6; self.mouth_zc = 1.08 * hl; self.HW = hw; self.HL = hl
        # legs
        lp = P["leg"]
        self.feet = []
        for s, nm in ((1, "L"), (-1, "R")):
            _, _, leg, arm = _pose(self.pose, s, P)
            leg = dict(leg); leg.update(self.joints.get(nm, {})); arm = dict(arm); arm.update(self.joints.get("arm" + nm, {}))
            g = "leg" + nm
            prims += tube(leg["hip"], leg["knee"], .5 * lp, .36 * lp, g, "thigh")
            prims += tube(leg["knee"], leg["ankle"], .34 * lp, .22 * lp, g, "shin")
            prims += tube(leg["ankle"], leg["foot"], .2 * lp, .15 * lp, g, "foot")
            fd = unit(np.array(leg["fdir"], float)); self._toes(prims, g, np.array(leg["foot"], float), fd, 5, .95 * lp * (1.0 + .15 * (self.kind == "c2")),
                                                                 leg.get("spread", 1.0), web=True)
            ga = "arm" + nm
            prims += tube(arm["sh"], arm["el"], .3 * lp, .24 * lp, ga, "arm")
            prims += tube(arm["el"], arm["wr"], .23 * lp, .17 * lp, ga, "arm")
            hd = unit(np.array(arm["hdir"], float)); self._toes(prims, ga, np.array(arm["wr"], float), hd, 4, .55 * lp, 1.0, web=False)
        self.prims = prims

    def surf(self, o, v, out=.015):
        """the head's outer surface (modelled coords) from inside point o along direction v"""
        o = np.array(o, float); v = unit(np.array(v, float)); tm = 0.0
        for c, ax in self.head_ell:
            c = np.array(c, float); ax = np.array(ax, float)
            oo = (o - c) / ax; vv = v / ax
            a = vv @ vv; b = 2 * oo @ vv; cc = oo @ oo - 1
            disc = b * b - 4 * a * cc
            if disc > 0:
                t = (-b + math.sqrt(disc)) / (2 * a)
                if t > tm and cc < 0: tm = t
        return o + v * (tm + out)

    def _toes(self, prims, g, F, fd, n, ln, spread, web):
        P = self.P; pad = .11 * P["pad"]; tips = []
        up = np.array([0, 1.0, 0]) if abs(fd[1]) < .9 else np.array([1.0, 0, 0])
        side = unit(np.cross(up, fd)); upn = unit(np.cross(fd, side))
        angs = np.linspace(-48, 48, n) * spread if n == 5 else np.linspace(-55, 55, n) * spread
        lens = [.62, .85, 1.0, .9, .7] if n == 5 else [.7, 1.0, 1.0, .75]
        for a, lk in zip(angs, lens):
            d = unit(fd * math.cos(math.radians(a)) + side * math.sin(math.radians(a)))
            tip = F + d * ln * lk - upn * .03
            prims += tube(F + d * .1, tip, .085 * (ln / .95) ** .3 * P["leg"], .06 * P["leg"], g, "toe", n=2)
            prims.append(E(tip + d * pad * .4, (pad, pad * .8, pad), g, "pad"))
            tips.append(tip)
        if web: self.feet.append((g, F, tips, upn))

    # ---------------------------------------------------------------- the ray-cast
    def render(self, cam, M=None, ss=1.0):
        """ray-cast the model through cam. M = (origin, R 3x3 or heading deg, scale) places the frog frame in the world.
        Returns a dict of per-pixel buffers in a screen box (x0, y0): zb, pid, n (world), loc (frog frame), grp names, etc."""
        if M is None: M = ((0, 0, 0), 0.0, 1.0)
        O = np.array(M[0], float); Rm = M[1]; sc = float(M[2])
        Rw = _rot(Rm, 0, 0) if np.isscalar(Rm) else np.asarray(Rm, float)
        self.O, self.Rw, self.sc = O, Rw, sc
        def Wp(p): return O + Rw @ (np.asarray(p, float) * sc)
        self.Wp = Wp
        prims = []
        for pr in self.prims:
            prims.append(dict(pr, cw=Wp(pr["c"]), Aw=Rw @ pr["A"] * sc))
        # webbing planes
        webs = []
        for g, F, tips, upn in self.feet:
            pts = [F]
            for i, t in enumerate(tips):
                pts.append(t)
                if i < len(tips) - 1:
                    m = (t + tips[i + 1]) / 2; pts.append(F + (m - F) * .68)
            webs.append((g, [Wp(p) for p in pts], Rw @ upn))
        # screen box
        boxes = []
        for pr in prims:
            if cam.depth(pr["cw"]) < .05: pr["box"] = None; continue
            r = float(np.max(np.linalg.norm(pr["Aw"], axis=0)))
            x, y = cam.pt(pr["cw"]); rp = cam.rad(pr["cw"], r) * 1.15 + 3
            pr["box"] = (x - rp, y - rp, x + rp, y + rp); boxes.append(pr["box"])
        if not boxes: return None
        X0 = int(max(-40, math.floor(min(b[0] for b in boxes)))); Y0 = int(max(-40, math.floor(min(b[1] for b in boxes))))
        X1 = int(min(W + 40, math.ceil(max(b[2] for b in boxes)))); Y1 = int(min(H + 40, math.ceil(max(b[3] for b in boxes))))
        if X1 - X0 < 4 or Y1 - Y0 < 4: return None
        h, w = Y1 - Y0, X1 - X0
        yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float64) + .5
        d = (cam.fwd[None, None, :] + ((xx - cam.cx) / cam.f)[..., None] * cam.r[None, None, :] - ((yy - cam.cy) / cam.f)[..., None] * cam.u[None, None, :])
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = cam.e
        zb = np.full((h, w), np.inf); pid = np.full((h, w), -1, np.int32); N = np.zeros((h, w, 3))
        for i, pr in enumerate(prims):
            if pr["box"] is None: continue
            bx0, by0, bx1, by1 = pr["box"]
            sx0, sy0 = max(0, int(bx0) - X0), max(0, int(by0) - Y0); sx1, sy1 = min(w, int(bx1) + 2 - X0), min(h, int(by1) + 2 - Y0)
            if sx1 <= sx0 or sy1 <= sy0: continue
            Ai = np.linalg.inv(pr["Aw"])
            o = Ai @ (e - pr["cw"]); dd = d[sy0:sy1, sx0:sx1] @ Ai.T
            a = np.einsum("ijk,ijk->ij", dd, dd); b = 2 * dd @ o; c = o @ o - 1
            if c < 0: continue
            disc = b * b - 4 * a * c; ok = disc > 0
            t = np.where(ok, (-b - np.sqrt(np.maximum(disc, 0))) / (2 * a), np.inf)
            sub = zb[sy0:sy1, sx0:sx1]; win = ok & (t > 0) & (t < sub)
            if not win.any(): continue
            sub[win] = t[win]; pid[sy0:sy1, sx0:sx1][win] = i
            q = o[None, :] + dd[win] * t[win][:, None]
            nn = q @ Ai          # A^-T q
            nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12
            N[sy0:sy1, sx0:sx1][win] = nn
        # webbing: ray-plane hits inside the projected fan
        WEB0 = len(prims)
        for wi, (g, pts, nrm) in enumerate(webs):
            sp = [cam.pt(p) for p in pts]
            m = rast(spline([sp[0]] + sp[1:] + [sp[0]], closed=True, t=.25), pad=2)
            n0 = unit(nrm); P0 = pts[0]
            den = d @ n0; t = ((P0 - e) @ n0) / np.where(np.abs(den) < 1e-6, 1e-6, den)
            mm = np.zeros((h, w), np.float32)
            x0m, y0m = m.x0 - X0, m.y0 - Y0
            a0x, a0y = max(0, x0m), max(0, y0m); a1x, a1y = min(w, x0m + m.a.shape[1]), min(h, y0m + m.a.shape[0])
            if a1x > a0x and a1y > a0y: mm[a0y:a1y, a0x:a1x] = m.a[a0y - y0m:a1y - y0m, a0x - x0m:a1x - x0m]
            win = (mm > .5) & (t > 0) & (t < zb - .002 * sc)
            zb[win] = t[win]; pid[win] = WEB0 + wi
            nf = n0 if (n0 @ (e - P0)) > 0 else -n0
            N[win] = nf
        self.prims_w = prims; self.webs = webs
        groups = [pr["grp"] for pr in prims] + [g for g, _, _ in webs]
        parts = [pr["part"] for pr in prims] + ["web"] * len(webs)
        hit = pid >= 0
        P = e[None, None, :] + d * np.where(hit, zb, 0)[..., None]
        loc = ((P - O) @ Rw) / sc           # frog frame
        return dict(x0=X0, y0=Y0, w=w, h=h, zb=zb, pid=pid, n=N, P=P, loc=loc, d=d, groups=groups, parts=parts, hit=hit, cam=cam)

    # ---------------------------------------------------------------- paint
    def paint(self, pl, cam, M=None, Lw=(-.6, .45, -.65), fill=(0, .25, 1.0), fill_k=.75, rim=None, rim_k=1.0, ink=None,
              glow=None, mud_col=None, detail=1.0, sat=1.0, tint=None):
        """paint the frog onto Plane pl through cam. Lw: world direction TO the key light (the sun, usually behind: back light);
        fill: camera-space direction of the warm front fill (x right, y down, z to the viewer), fill_k its strength;
        rim: rim colour (default the species' rim), glow: (colour, k) light through thin skin and sacs (back-lit);
        tint: optional (colour, k) multiplied over everything (light colour of the scene).
        Returns an info dict (screen points: eyes, head, mouth, sac, the alpha box)."""
        R = self.render(cam, M)
        if R is None: return None
        Pp = self.P; x0, y0, h, w = R["x0"], R["y0"], R["h"], R["w"]
        pid, hit, N = R["pid"], R["hit"], R["n"]
        groups, parts = R["groups"], R["parts"]
        gid = np.full(pid.shape, "", object)
        grp_of = np.array(groups + [""], object)[np.where(hit, pid, len(groups))]
        part_of = np.array(parts + [""], object)[np.where(hit, pid, len(parts))]
        trunk = (grp_of == "trunk"); eye = (grp_of == "eye"); sac = (grp_of == "sac")
        # head size on screen sets blur radii and ink
        hpx = cam.rad(self.Wp(self.hp((0, 1.9, 1.0))), 1.22 * self.HW * self.sc)
        self.hpx = hpx
        inkw = ink if ink is not None else float(np.clip(hpx * .065, 4.5, 11.0))          # house ink: thick and even (6-9 px on a hero)
        # ---- blend the trunk into one soft form (closing + normalised blur of the normals)
        Nc = np.stack([N @ cam.r, -(N @ cam.u), -(N @ cam.fwd)], -1).astype(np.float32)     # camera space: x right, y down, z to viewer
        def smooth_group(msk, sig, close=0):
            m = msk.astype(np.float32)
            if close > 1:
                k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * close + 1, 2 * close + 1))
                mc = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
            else: mc = m
            wsum = cv2.GaussianBlur(m, (0, 0), sig) + 1e-6
            out = np.stack([cv2.GaussianBlur(Nc[..., i] * m, (0, 0), sig) / wsum for i in range(3)], -1)
            out /= np.linalg.norm(out, axis=2, keepdims=True) + 1e-6
            return mc > .5, out
        tclose, tN = smooth_group(trunk, max(1.5, hpx * .09), int(hpx * .07))
        newpix = tclose & ~hit
        # pixels filled by the closing take the trunk's look; legs in front keep theirs
        Nn = Nc.copy(); Nn[trunk] = tN[trunk]; Nn[newpix] = tN[newpix]
        grp_of = np.where(newpix, "trunk", grp_of); part_of = np.where(newpix, "body", part_of)
        for g in set(groups):
            if g.startswith("leg") or g.startswith("arm"):
                gm = (grp_of == g)
                if gm.any():
                    _, gN = smooth_group(gm, max(1.0, hpx * .025))
                    Nn[gm] = gN[gm]
        if sac.any():
            _, sN = smooth_group(sac, max(1.0, hpx * .02)); Nn[sac] = sN[sac]
        alpha = (hit | newpix).astype(np.float32)
        # fill the local coords of new pixels from their neighbours
        loc = R["loc"].copy()
        if newpix.any():
            m = hit & (grp_of == "trunk"); wsum = cv2.GaussianBlur(m.astype(np.float32), (0, 0), max(2, hpx * .08)) + 1e-6
            for i in range(3):
                v = cv2.GaussianBlur((loc[..., i] * m).astype(np.float32), (0, 0), max(2, hpx * .08)) / wsum
                loc[..., i] = np.where(newpix, v, loc[..., i])
        # ---- albedo
        alb = self._albedo(loc, grp_of, part_of, Nn, R, cam, hpx)
        # ---- shade
        L = np.array(cam.light(Lw), np.float32)
        nx, ny, nz = Nn[..., 0], Nn[..., 1], Nn[..., 2]
        ndl = nx * L[0] + ny * L[1] + nz * L[2]
        s = D.smoothstep(-.7, 1.0, ndl)[..., None]
        grad = .55                                                  # v3b: a soft gradient inside the form (light to shade), under sharp ink
        lit = alb * (1 - grad * .32 + grad * .5 * s)
        hard = D.smoothstep(.06 - .03, .06 + .03, ndl)[..., None]          # ONE core shadow, a clean shape
        shm = np.array((.74, .67, .74), np.float32)
        shadow = alb * shm * (.86 + .22 * D.smoothstep(-1.0, .1, ndl)[..., None])      # the shade side deepens away from the terminator
        F = D.norm3(fill); ff = np.clip(nx * F[0] + ny * F[1] + nz * F[2], 0, 1)[..., None]
        shadow = shadow + alb * np.array(D.C("#ffd9b0"), np.float32) * ff * fill_k * .22
        lit = lit + alb * np.array(D.C("#ffd9b0"), np.float32) * ff * fill_k * .06
        out = shadow * (1 - hard) + lit * hard
        # contact / occlusion: the body darkens where a limb presses on it, and under the jaw
        limb_m = (np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm")).astype(np.float32)
        if limb_m.any():
            occ = cv2.GaussianBlur(limb_m, (0, 0), max(2.0, hpx * .07)) * (1 - limb_m) * (grp_of == "trunk")
            out = out * (1 - np.clip(occ * .55, 0, .35))[..., None] * np.array([1, .97, 1.0], np.float32) ** occ[..., None]
        # bounce from below (moss / mud): cool-green on the undersides
        bb = np.clip(ny, 0, 1)[..., None] * (1 - hard) * .0
        out = out + (np.array(D.C("#7a9a7a"), np.float32) * alb - out * .2) * bb
        # translucency (glass frog skin, sacs): the back light through thin skin
        gcol, gk = glow if glow is not None else (Pp.get("rim", "#ffd890"), .0)
        trans = Pp.get("trans", 0.0)
        back = np.clip(-(nx * L[0] + ny * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * 0 + np.clip(-L[2], 0, 1)
        if trans:
            t_ = (trans * (.35 + .65 * (1 - np.abs(nz)) ** 1.5))[..., None] * (trunk | (grp_of == "trunk"))[..., None]
            out = out + (np.array(D.C(gcol), np.float32) * .9 - out) * np.clip(t_ * (.4 + .6 * back)[..., None], 0, .75)
        if sac.any():
            st = ((.25 + .75 * (1 - np.abs(nz)) ** 1.2) * (.45 + .55 * back))[..., None] * sac[..., None] * (.55 + .5 * max(gk, .3))
            out = out + (np.array(D.C(gcol), np.float32) - out) * np.clip(st, 0, .8) * .35
        # wet gloss: a soft spec from the fill side + a hot one from the key
        for Ld, k, pw in ((L, Pp.get("gloss", .25) * .5, 30),):          # cel: one small wet highlight from the key
            Hh = D.norm3(np.array(Ld, np.float32) + np.array([0, 0, 1.0], np.float32))
            sp = np.clip(nx * Hh[0] + ny * Hh[1] + nz * Hh[2], 0, 1) ** pw
            sp = cv2.GaussianBlur((sp > .76).astype(np.float32), (0, 0), .8) * (~eye) * (~sac)          # cel: a crisp-edged highlight shape (the sac has its own)
            sp = sp * np.where(np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm"), 0.0, 1.0)
            out = out + (1 - out) * sp[..., None] * min(1.0, k * 3.2) * detail
        # rim (screen direction toward the light), measured from the silhouette
        rimc = np.array(D.C(rim or Pp.get("rim", RIM)), np.float32)
        rd = np.array([L[0], L[1]], np.float32); rdn = rd / (np.linalg.norm(rd) + 1e-6)
        nl = np.hypot(nx, ny) + 1e-6
        side = np.clip((nx * rdn[0] + ny * rdn[1]) / nl, 0, 1)
        dist = cv2.distanceTransform((alpha > .5).astype(np.uint8), cv2.DIST_L2, 5)
        rpx = max(2.5, hpx * .035)
        band = cv2.GaussianBlur((dist - inkw * .5 < rpx).astype(np.float32), (0, 0), .8)      # the rim: a clean line of light
        rimk = (D.smoothstep(.1, .7, side) * band * rim_k * (.55 + .45 * np.clip(-L[2] + .3, 0, 1)))[..., None]
        out = out + (rimc - out) * np.clip(rimk, 0, 1)
        # ---- the eyes (iris, horizontal pupil, 3D lids)
        out = self._eyes(out, R, Nn, eye, cam, hpx, inkw)
        if tint is not None:
            out = out * (1 - tint[1]) + out * np.array(D.C(tint[0]), np.float32) * tint[1]
        if sat != 1.0:
            l_ = D.lum(out)[..., None]; out = l_ + (out - l_) * sat
        out = np.clip(out, 0, .985)
        # cel: fill pin-holes in the silhouette (seams between limbs and body) so the ink does not ring them as dots
        hk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        holes = (cv2.morphologyEx((alpha > .5).astype(np.uint8), cv2.MORPH_CLOSE, hk) > 0) & (alpha <= .5)
        if holes.any():
            wv = cv2.GaussianBlur((alpha > .5).astype(np.float32), (0, 0), 2.0) + 1e-6
            fillc = np.stack([cv2.GaussianBlur((out[..., i] * (alpha > .5)).astype(np.float32), (0, 0), 2.0) / wv for i in range(3)], -1)
            out = np.where(holes[..., None], fillc, out); alpha = np.where(holes, 1.0, alpha).astype(np.float32)
        # ---- composite: soft edge, then the overlays and the ink
        a = alpha.copy()
        a = cv2.GaussianBlur(a, (0, 0), .6) * (a > 0) + (a > 0) * 0
        a = np.clip(cv2.GaussianBlur(alpha, (0, 0), .55), 0, 1)
        m = Mask(a, x0, y0)
        pl.over_box(m, out.astype(np.float32), a)
        info = dict(box=(x0, y0, x0 + w, y0 + h), hpx=hpx, ink=inkw, mask=m)
        self._overlays(pl, R, cam, hpx, inkw, alpha, info)
        # internal edges: a depth jump between groups
        zb = np.where(hit, R["zb"], np.nan)
        zf = np.nan_to_num(zb, nan=1e9)
        dz = np.maximum(np.abs(np.diff(zf, axis=1, append=zf[:, -1:])), np.abs(np.diff(zf, axis=0, append=zf[-1:, :])))
        zr = np.nanmedian(zb) if np.isfinite(zb).any() else 1.0
        gchg = np.zeros_like(hit)
        gi = np.array([hash(g) % 100000 for g in groups] + [-1])[np.where(hit, pid, len(groups))]
        gchg[:, :-1] |= gi[:, :-1] != gi[:, 1:]; gchg[:-1, :] |= gi[:-1, :] != gi[1:, :]
        edge = (dz > zr * .018) & hit & gchg & (grp_of != "eye")
        # cel: a clean inner line where a limb crosses the body (from a smoothed limb mask, so it is solid, not dotted)
        limb = (np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm")).astype(np.float32)
        if limb.any():
            ls = cv2.GaussianBlur(limb, (0, 0), max(1.2, inkw * .3)) > .5
            ring = cv2.dilate(ls.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))).astype(bool) & ~ls
            edge = edge | (ring & (grp_of == "trunk") & (alpha > .5))
        if edge.any():
            k = max(1, int(round(inkw * .38)))
            em = cv2.dilate(edge.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))).astype(np.float32)
            em = cv2.GaussianBlur(em, (0, 0), .7) * (alpha > 0)
            mm = Mask(em, x0, y0)
            pl.over_box(mm, np.broadcast_to(np.array(INK_W, np.float32), em.shape + (3,)), em * .9)
        # eye outlines
        if eye.any():
            ink_mask(pl, Mask(eye.astype(np.float32), x0, y0), inkw * .55, INK_W)
        # the silhouette
        ink_mask(pl, Mask(alpha, x0, y0), inkw, INK_W)
        return info

    def _albedo(self, loc, grp_of, part_of, Nn, R, cam, hpx):
        Pp = self.P; h, w = grp_of.shape
        back = np.array(D.C(Pp["back"]), np.float32); belly = np.array(D.C(Pp["belly"]), np.float32)
        mark = np.array(D.C(Pp["mark"]), np.float32); toe = np.array(D.C(Pp["toe"]), np.float32)
        out = np.zeros((h, w, 3), np.float32) + back
        x, y, z = loc[..., 0], loc[..., 1], loc[..., 2]
        # head-local coordinates (undo the head turn) for the jaw line and the mask stripe
        B0 = np.array((0, 1.5, .6))
        hl_ = (loc - self.piv[None, None, :]) @ self.HR + B0[None, None, :]
        hx, hy, hz = hl_[..., 0], hl_[..., 1], hl_[..., 2]
        trunk = grp_of == "trunk"; legs = np.char.startswith(grp_of.astype(str), "leg") | np.char.startswith(grp_of.astype(str), "arm")
        # belly + throat: the underside of the body and the head below the lip line
        Rb = self.Rw
        # world-normal -> frog-frame normal (for "underside")
        Nw = np.stack([Nn[..., 0], Nn[..., 1], Nn[..., 2]], -1)
        nw = Nw[..., 0:1] * cam.r - Nw[..., 1:2] * cam.u - Nw[..., 2:3] * cam.fwd
        nl = nw @ Rb
        under = D.smoothstep(-.4, -.46, nl[..., 1])                      # cel: a clean belly edge, not a blend
        throat = D.smoothstep(self.mouth_y - .06, self.mouth_y - .1, hy) * D.smoothstep(.55, .65, hz)
        bel = np.clip(np.maximum(under, throat), 0, 1) * trunk
        out = out * (1 - bel[..., None]) + belly * bel[..., None]
        # flank colour (tree frog: blue flanks)
        if Pp.get("flank"):
            fl = D.smoothstep(.55, .95, np.abs(nl[..., 0])) * D.smoothstep(1.4, .6, y) * trunk * (1 - bel) * (z < .6)
            out = out * (1 - fl[..., None]) + np.array(D.C(Pp["flank"]), np.float32) * fl[..., None]
        # spots on the back (3D positions on the body)
        rng = np.random.default_rng(7 + self.seed)
        nsp = Pp.get("spots", 0)
        if nsp:
            sm = np.zeros((h, w), np.float32)
            for i in range(nsp):
                c = np.array([rng.uniform(-1.0, 1.0), rng.uniform(1.0, 2.0), rng.uniform(-1.9, .6)])
                r = rng.uniform(.18, .32) * (1.25 if Pp.get("big_spots") else 1.0)
                dd = np.sqrt((x - c[0]) ** 2 + ((y - c[1]) * .5) ** 2 + (z - c[2]) ** 2)
                sm = np.maximum(sm, D.smoothstep(r, r * .93, dd))          # cel: crisp spot shapes
            if Pp.get("big_spots"):     # dart frog: spots on the head too
                for i in range(6):
                    c = np.array([rng.uniform(-1.0, 1.0), rng.uniform(1.9, 2.3), rng.uniform(.4, 1.8)])
                    dd = np.sqrt((hx - c[0]) ** 2 + ((hy - c[1]) * .6) ** 2 + (hz - c[2]) ** 2)
                    sm = np.maximum(sm, D.smoothstep(.2, .186, dd))
            sm = sm * trunk * (1 - bel * .8)
            out = out * (1 - sm[..., None] * .85) + mark * sm[..., None] * .85
        # leg cross-bands
        if Pp.get("spots", 0) and not Pp.get("big_spots"):
            for pr_i in range(1):
                pass
        lgm = legs & ~np.isin(part_of, ["toe", "pad", "web"])
        if lgm.any():
            bands = (np.sin((x * 1.7 + z * 2.6) * 2.2) > .55) * lgm * (nl[..., 1] > -.1) * (self.kind == "frog2")
            bands = cv2.GaussianBlur(bands.astype(np.float32), (0, 0), .7)
            out = out * (1 - bands[..., None] * .55) + mark * bands[..., None] * .55
            und = D.smoothstep(-.3, -.36, nl[..., 1]) * lgm
            out = out * (1 - und[..., None] * .8) + belly * und[..., None] * .8
        # toes, pads and webbing
        tm = np.isin(part_of, ["toe", "pad", "web"]) | (np.isin(part_of, ["foot"]) & (self.kind == "frog2"))
        tcol = toe
        out = np.where(tm[..., None], tcol, out)
        out = np.where((part_of == "web")[..., None], tcol * np.array([.9, .82, .8], np.float32), out)
        out = np.where((part_of == "pad")[..., None], np.clip(tcol * 1.12 + .04, 0, .97), out)
        # the mask stripe (frog 2): from behind the eye over the tympanum, dark brown
        if Pp.get("mask"):
            for s in (1, -1):
                a = np.array([s * .7 * self.HW, 2.15, 1.25]); b = np.array([s * 1.18 * self.HW, 1.86, -.05])
                ab = b - a; t = np.clip(((hx - a[0]) * ab[0] + (hy - a[1]) * ab[1] + (hz - a[2]) * ab[2]) / (ab @ ab), 0, 1)
                dd = np.sqrt((hx - a[0] - ab[0] * t) ** 2 + (hy - a[1] - ab[1] * t) ** 2 + (hz - a[2] - ab[2] * t) ** 2)
                st = D.smoothstep(.3, .2, dd) * trunk * (1 - bel)
                out = out * (1 - st[..., None]) + np.array(D.C(Pp["mask"]), np.float32) * st[..., None]
        # a pale lip line along the jaw (the upper lip edge)
        lip = D.smoothstep(.07, .0, np.abs(hy - (self.mouth_y + .05))) * D.smoothstep(.5, 1.0, hz) * trunk * .0
        # glass frog: lighter, with a hint of the inside showing (the moss glows through)
        if Pp.get("trans"):
            out = out * .92 + .06
        # toad warts: darker freckles with a pale top
        if Pp.get("warts"):
            wm = np.zeros((h, w), np.float32)
            for i in range(Pp["warts"]):
                c = np.array([rng.uniform(-1.3, 1.3), rng.uniform(.9, 2.5), rng.uniform(-2.0, 1.5)])
                dd = np.sqrt((x - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2)
                wm = np.maximum(wm, D.smoothstep(.17, .1, dd))
            wm *= trunk * (1 - bel)
            out = out * (1 - wm[..., None] * .5) + np.array(D.C("#5a5244"), np.float32) * wm[..., None] * .5
            self._warts = wm
        else: self._warts = None
        # mud on the lower body
        if self.mud > 0:
            mu = D.smoothstep(.35 + self.mud * 1.6, .1 + self.mud * 1.6, y)
            out = out * (1 - mu[..., None] * .75) + np.array(D.C("#4a3a2a"), np.float32) * mu[..., None] * .75
        sac = grp_of == "sac"
        if sac.any():
            sc_ = np.clip(belly * 1.04 + .03, 0, .96)
            out = np.where(sac[..., None], sc_, out)
        return out

    def _eyes(self, out, R, Nn, eye, cam, hpx, inkw):
        if not eye.any(): return out
        Pp = self.P; f = self.face
        lid = f["lid"] if f["lid"] is not None else Pp["lid"]
        if f.get("blink"): lid = 1.0
        if Pp.get("lid", 0) >= 1.0 and f["lid"] is None: lid = 1.0
        N = R["n"]; pid = R["pid"]
        iris = np.array(D.C(Pp["iris"]), np.float32); irisd = np.array(D.C(Pp["iris_dk"]), np.float32)
        skin = np.array(D.C(Pp["back"]), np.float32)
        Lc = D.norm3((-.3, -.5, .8))
        for s, ec in self.eyes:
            ecw = self.Wp(ec)
            # this eye's pixels: nearest eye centre
            P = R["P"]
            de = np.linalg.norm(P - ecw[None, None, :], axis=2)
            mine = eye & (de < self.er * self.sc * 1.2)
            if not mine.any(): continue
            n = N[mine]                                 # world normals
            HRw = self.Rw @ self.HR
            fwd = unit(HRw @ np.array([s * .55, .12, 1.0]))      # rest gaze: out and forward
            look = f.get("look", (0, 0))
            g = unit(fwd + HRw @ np.array([-s * 0 + look[0] * .8, look[1] * .75, 0]))
            up = HRw @ np.array([0, 1.0, 0])
            up = unit(up - (up @ g) * g)
            side = np.cross(g, up)
            # lid tilt: inner end down for + (angry). inner = toward the frog's centre line
            tilt = math.radians(f.get("tilt", 0)) * (1 if s > 0 else -1)
            upt = unit(up * math.cos(tilt) + side * math.sin(tilt))
            ng = n @ g; nu = n @ up; ns = n @ side; nut = n @ upt
            ir = D.smoothstep(.08, .16, ng)                      # the big gold iris
            col = irisd[None, :] * (1 - ir[:, None]) + iris[None, :] * ir[:, None]
            # darker ring toward the iris edge, a lighter flare below the pupil, fine dark veins
            ring = D.smoothstep(.5, .2, ng)
            col = col * (1 - .35 * ring[:, None])
            col = col + (np.array([1, .95, .7], np.float32) - col) * (D.smoothstep(-.1, -.45, nu) * ir * .18)[:, None]
            # pupil: horizontal (or vertical for the tree frog) dark lozenge
            if Pp["pupil"] == "h": pa, pb = ns / .5, nu / Pp.get("pup_h", .2)
            else: pa, pb = ns / .2, nu / .5
            pup = D.smoothstep(1.05, .9, np.sqrt(pa ** 2 + pb ** 2)) * D.smoothstep(.2, .4, ng)
            col = col * (1 - pup[:, None]) + np.array([.05, .04, .05], np.float32) * pup[:, None]
            # wet highlight (camera space)
            nc = np.stack([n @ cam.r, -(n @ cam.u), -(n @ cam.fwd)], -1)
            hl = np.clip(nc @ Lc, 0, 1) ** 60
            hl2 = np.clip(nc @ D.norm3((.35, .25, .9)), 0, 1) ** 140
            col = col + (1 - col) * (D.smoothstep(.45, .5, hl) * .97 + D.smoothstep(.55, .6, hl2) * .7)[:, None]
            # lids: the upper lid closes down (plane through the eye at height 1 - 2*lid along the tilted up), the lower lid a little
            lidcut = 1 - 2 * lid
            ul = D.smoothstep(lidcut - .012, lidcut + .012, nut) if lid > 0 else np.zeros_like(nut)
            ll = D.smoothstep(-.665, -.68, nu)
            lc = np.clip(skin * (.62 + .3 * np.clip(nc[:, 1] * -1 + .4, 0, 1))[:, None], 0, 1) if False else skin[None, :] * (.85 + .2 * np.clip(-nc[:, 1:2], 0, 1))
            k = np.clip(ul + ll, 0, 1)
            col = col * (1 - k[:, None]) + lc * k[:, None]
            # the lid line
            ln = np.exp(-((nut - lidcut) / .05) ** 2) * (lid > 0) * (lid < .98)
            ln = np.maximum(ln, np.exp(-((nu + .67) / .045) ** 2) * .7)
            if lid >= .98: ln = np.maximum(ln, np.exp(-((ns) / .06) ** 2) * 0 + np.exp(-((nut + .05) / .07) ** 2) * (np.abs(ns) < .9))
            col = col * (1 - ln[:, None] * .85) + np.array(INK_W, np.float32) * ln[:, None] * .85
            out[mine] = col
        return out

    def _overlays(self, pl, R, cam, hpx, inkw, alpha, info):
        """tympanum, nostrils, brows, mouth: 3D curves projected, kept only where the surface faces us and is not hidden"""
        Pp = self.P; f = self.face; zb = R["zb"]; x0, y0 = R["x0"], R["y0"]; h, w = zb.shape
        HRw = self.Rw @ self.HR
        def vis(pw, nw=None, tol=.04):
            if nw is not None and (unit(nw) @ unit(cam.e - pw)) < .05: return False
            sx, sy = cam.pt(pw); ix, iy = int(sx) - x0, int(sy) - y0
            if not (0 <= ix < w and 0 <= iy < h): return False
            dd = cam.depth(pw) / max(1e-6, (cam.fwd @ unit(pw - cam.e)))
            z = zb[max(0, iy - 1):iy + 2, max(0, ix - 1):ix + 2]
            return bool(np.isfinite(z).any() and dd <= np.nanmin(np.where(np.isfinite(z), z, np.nan)) + tol * self.sc * 3)
        alph_full = Mask(alpha, x0, y0).full()
        # tympanum: a round drum behind the eye (frog 2: under the brown mask, ringed and clear)
        for s, c, nrm in self.tymp:
            cw = self.Wp(c); nw = self.Rw @ nrm
            if not vis(cw, nw, .08): continue
            r = .27 * Pp["tymp"]
            u1, u2 = _perp(unit(nrm))
            pts = [cam.pt(self.Wp(c + (u1 * math.cos(t) + u2 * math.sin(t)) * r)) for t in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
            shp = poly(pts)
            base = D.mix(Pp.get("mask") or Pp["back"], "#ffffff", .12)
            pl.flat(shp, D.mix(base, Pp["back_sh"], .25), clip=alph_full)
            ctr = cam.pt(cw); rr = np.mean([math.hypot(p[0] - ctr[0], p[1] - ctr[1]) for p in pts])
            pl.add(ellipse(ctr[0] - rr * .3, ctr[1] - rr * .3, rr * .22, rr * .14, -30), "#ffffff", alpha=.5, blur=1.0, clip=alph_full)
            pl.ink(shp, max(1.5, inkw * .45), INK_W, clip=alph_full)
            pl.ink(poly([cam.pt(self.Wp(c + (u1 * math.cos(t) + u2 * math.sin(t)) * r * .55)) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)]),
                   max(1.0, inkw * .18), INK_W, alpha=.45, clip=alph_full)
        # nostrils
        for p in self.nose:
            pw = self.Wp(p)
            if vis(pw, HRw @ np.array([0, .6, .8])):
                x, y = cam.pt(pw); rr = max(1.2, hpx * .035)
                pl.flat(ellipse(x, y, rr * 1.2, rr * .8), INK_W, alpha=.8)
        # brows: a thick stroke on the eye bulge's top
        if f.get("brow") is not None and hpx > 18:
            for s, ec in self.eyes:
                er = self.er
                ang = f.get("brow", 0) + Pp.get("brow", 0) * .5
                dy = f.get("brow_dy", 0)
                inner = ec + np.array([-s * er * .75, er * (1.05 + dy) - math.sin(math.radians(ang)) * er * .42, -er * .1])
                mid = ec + np.array([-s * er * .05, er * (1.22 + dy), -er * .05])
                outer = ec + np.array([s * er * .72, er * (1.0 + dy) + math.sin(math.radians(ang)) * er * .32, -er * .25])
                hp = self.hp
                # ec is already a frog-frame point (placed): turn the offsets with the head
                def place(q): return ec + self.HR @ (q - ec)
                pts = [place(inner), place(mid), place(outer)]
                pw = [self.Wp(q) for q in pts]
                nb = HRw @ np.array([0, 1, .35])
                if (unit(nb) @ unit(cam.e - pw[1])) < -.25: continue
                sp = [cam.pt(q) for q in pw]
                bw = max(2.5, cam.rad(pw[1], er * self.sc * .22))
                pl.stroke(sp, bw * 1.1, bw * .7, D.mix(Pp["back_sh"], INK_W, .6), alpha=.95, taper=(.15, .35))
        # the mouth: a curve around the front of the head at the lip line
        self._mouth(pl, cam, hpx, inkw, vis, alph_full, info)
        # sac: a wet sheen and a few stretch lines
        if self.sac_r > 0 and hpx > 14:
            cw = self.Wp(self.sac_c); x, y = cam.pt(cw); rr = cam.rad(cw, self.sac_r * self.sc)
            info["sac"] = (x, y, rr)
            if self.sac_empty:
                for k in range(3):
                    pl.stroke([(x - rr * .5, y - rr * .1 + k * rr * .25), (x, y + rr * .05 + k * rr * .28), (x + rr * .5, y - rr * .1 + k * rr * .25)],
                              max(1.5, inkw * .3), max(1, inkw * .15), INK_W, alpha=.5)
            else:
                pl.add(ellipse(x - rr * .4, y - rr * .45, rr * .2, rr * .1, -30), "#ffffff", alpha=.9, blur=1.0)          # cel: one crisp wet highlight
                for a0 in (-.6, .1, .7):
                    pl.stroke([(x + math.cos(a0 + 1.6) * rr * .9, y + math.sin(a0 + 1.6) * rr * .9), (x + math.cos(a0 + 1.6) * rr * .45, y + math.sin(a0 + 1.6) * rr * .55)],
                              max(1.2, rr * .025), 1, D.mix(Pp["belly_sh"], "#c08070", .3), alpha=.35, taper=(.3, .3))
        info["eyes"] = [cam.pt(self.Wp(ec)) for s, ec in self.eyes]
        info["eye_r"] = [cam.rad(self.Wp(ec), self.er * self.sc) for s, ec in self.eyes]
        info["head"] = cam.pt(self.Wp(self.hp((0, 1.9, 1.1))))

    def _mouth(self, pl, cam, hpx, inkw, vis, clipm, info):
        f = self.face; HR = self.HR; hp = self.hp
        mouth = f.get("mouth", "line"); op = f.get("open", 0.0); cor = f.get("corners", 0.0)
        # the lip curve in head-local coords: an ellipse just outside the head at the lip height
        hw, hl = self.HW, self.HL
        jw = self.P.get("jowl", 1.0)
        top, bot, vis_ok = [], [], []
        n = 41
        for i in range(n):
            u = -1 + 2 * i / (n - 1)
            ph = u * math.radians(112)
            yv = self.mouth_y + cor * .2 * abs(u) ** 2.2
            if mouth == "smile": yv += .08 * abs(u) ** 2 - .02
            if mouth == "frown": yv -= .1 * abs(u) ** 2
            if mouth == "wavy": yv += .035 * math.sin(u * 9)
            if mouth == "open" and cor > .5: yv += (cor - .5) * 1.5 * abs(u) ** 1.6      # a cheer: the open mouth is a big grin, corners high
            if mouth == "open" and f.get("down", 0): yv -= f["down"] * abs(u) ** 1.5          # a shout: the corners dragged DOWN
            if mouth == "open" and f.get("up", 0): yv += f["up"] * abs(u) ** 1.5              # a beaming open smile: corners pulled UP
            if mouth == "smile" and f.get("grin", 0): yv += f["grin"] * min(1.0, (u / .5) ** 2)   # a content smile across the front
            nrm = np.array([math.sin(ph), 0, math.cos(ph)])
            p_top = self.surf((0, yv, self.mouth_zc), nrm, .012)
            drop = op * .95 * (1 - abs(u) ** 2.2) * (1.0 if mouth == "open" else .7)
            if mouth == "o": drop = op * .9 * max(0, 1 - (u / .45) ** 2)
            p_bot = p_top + np.array([0, -drop, -drop * .25])
            pw_t = self.Wp(hp(p_top)); pw_b = self.Wp(hp(p_bot)); nw = self.Rw @ HR @ nrm
            ok = vis(pw_t, nw, .06)
            top.append(cam.pt(pw_t)); bot.append(cam.pt(pw_b)); vis_ok.append(ok)
        vis_ok = np.array(vis_ok)
        if vis_ok.sum() < 3: return
        idx = np.nonzero(vis_ok)[0]; i0, i1 = idx[0], idx[-1]
        T = top[i0:i1 + 1]; Bm = bot[i0:i1 + 1]
        info["mouth"] = T[len(T) // 2]
        if op > .02 and mouth in ("open", "o"):
            if mouth == "o":
                sel = [k for k in range(len(T)) if abs((i0 + k) / (n - 1) * 2 - 1) < .5]
                if len(sel) < 3: sel = list(range(len(T)))
                T2 = [T[k] for k in sel]; B2 = [Bm[k] for k in sel]
            else: T2, B2 = T, Bm
            shp = spline(T2 + B2[::-1], closed=True, t=.6)
            pl.flat(shp, "#4a1418")
            # the tongue and the inside shading
            mx = np.mean([p[0] for p in B2]); my = np.mean([p[1] for p in B2]); wmo = abs(B2[-1][0] - B2[0][0]) + 1
            hmo = max(2.0, np.mean([abs(B2[k][1] - T2[k][1]) for k in range(len(T2))]))
            mm = rast(shp).full()
            pl.flat(ellipse(mx, my - hmo * .2, wmo * .3, hmo * .45), "#e0707a", clip=mm)
            pl.multiply(ellipse(mx, my - hmo * .95, wmo * .6, hmo * .4), (.4, .3, .35), alpha=.6, blur=max(1, hmo * .2), clip=mm)
            pl.ink(shp, max(2.0, inkw * .6), INK_W)
        else:
            pl.stroke(T, max(2.0, inkw * (.62 + f.get("grin", 0) * 2)), max(1.5, inkw * .45), INK_W, taper=(.12, .12))
            if mouth in ("smile",) and len(T) > 6:
                for e_ in (T[0], T[-1]):
                    pass

# ---------------------------------------------------------------- placing and viewing
def frog_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 1.4, .3), f=2600.0, roll=0.0):
    """a camera that sees a frog standing at the origin (frog frame = world) from view_yaw (0 = in front of its face,
    +90 = at ITS left side: profile facing screen LEFT, -90: facing screen RIGHT) and view_pitch (+ from above, - from below),
    the anchor point at screen (cx, cy), px_per_unit pixels per unit there."""
    a, p = math.radians(view_yaw), math.radians(view_pitch)
    d = f / px_per_unit
    A = np.array(anchor, float)
    eye = A + d * np.array([math.sin(a) * math.cos(p), math.sin(p), math.cos(a) * math.cos(p)])
    up = (0, 1, 0) if abs(view_pitch) < 89 else (0, 0, -1 if view_pitch > 0 else 1)
    return Cam(tuple(eye), tuple(A), up=up, f=f, cx=cx, cy=cy, roll=roll)

def place(origin, heading=0.0, pitch=0.0, roll=0.0, scale=1.0):
    """M for Frog.paint: the frog frame at a world origin, turned heading degrees about y (0 = facing world +z), pitched
    (+ = nose down, about the frog's own x) and rolled; scale multiplies the species' own scale"""
    return (tuple(origin), _rot(heading, pitch, roll), scale)

def frog_plane(frog, cam, M=None, **kw):
    """paint one frog onto a fresh Plane (ink weight by its own size). Returns (Plane, info)."""
    pl = Plane(); pl.ink_k = 1.0
    if M is not None:
        M = (M[0], M[1], M[2] * frog.P["scale"])
    else: M = ((0, 0, 0), np.eye(3), frog.P["scale"])
    info = frog.paint(pl, cam, M, **kw)
    return pl, info
