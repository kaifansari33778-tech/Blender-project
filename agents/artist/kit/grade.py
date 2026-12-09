"""The colour grade and light pass of the Great Emu War build (Artist, lighting round 2026-12-04; replaces the Mithridates grade + Editor table).

Measured against ten reference Shorts (agents/artist/work/lighting/LIGHTING_STUDY.md). The user: "no grains, it should be smooth; fix the lighting,
the colour grading, the highlights". What the reference does and this file now does, per frame, on the BGRA picture (after the shot, before the caption):

  1. FORM LIGHT (new). The reference's forms are soft-shaded: a white face darkens softly toward its lower contour, a body toward its bottom and sides,
     the ground round a figure. Every one of our forms has a dark outline, so the soft shade is made from the outlines themselves: the ink (dark pixels)
     at half size, blurred (sigma 8 px full size), moved up a little (light from above, so the shade sits inside the lower edge of each form and
     the lit top stays clean), and laid on as a rose-violet multiply (the reference's face shadows lean pink, a +2..+8; ours were lavender-blue).
     Crisp shadow shapes stay as drawn; this only adds the soft turn of the form the reference has on top of them.
  2. LIGHT MAP (kept per mood, one multiply with 1.: the edge lift (edges ~0.95-1.1 of the centre, as before), a soft darkening of the lowest
     third (the reference's grounds darken toward the viewer; it also seats the caption), and on sunlit shots a sky-side brightening.
  3. RAYS (kept image per mood, one saturating add): soft sun shafts from the light's corner on outdoor shots, as in the reference's outdoor frames.
     Very low strength; never on interiors without a window.
  4. Saturation matrix (luma-preserving; white stays white).
  5. One curve per channel: a deeper black point with a soft toe (our ink #392D34 sat at luma 45-50 after the old grade, the reference's lines at 5-20),
     a per-mood mid gamma (our sunlit places were p50 ~200, the reference's 100-180), a highlight shoulder that keeps 255 = 255 (faces stay white),
     split toning, and a MOOD tint that is 0 at black and at white (so the white heads never take the mood) - the colour of each place.
  No dither and no noise: the gain map and the rays are smooth by construction (made small, scaled up, rounded), so skies stay smooth
  (measured high-pass noise in flat areas 0.14-0.25, the reference 0.19-0.25 after its encoder; the old grain gave 2-6).

No grain anywhere (scenelib.GRAIN_ON = False). The end card (49) is not graded. --nograde in render.py sets ON = False.
Cost: about 30 ms a frame on this machine (the old grade 12-18 ms).
"""
import numpy as np
import cv2

ON = True
VIG = [1.0]                      # the current shot's vignette factor (read by scenelib.finish)

# tints are (r, g, b) offsets in 0..1 units at the weight's peak (shadows peak at 1/3, highlights at 2/3, mood at 1/2; all 0 at 0 and 1)
BASE = dict(bp=20, toe=.20, wp=250, gamma=.98, con=.10, shoulder=.10, sat=.96, sh=(.016, .000, .000), hi=(-.004, .000, .012), mood=(0, 0, 0),
            vig=.30, lift=1.06, bot=.10, sky=0.0, ao=.13, ao_col=(.80, 1.0, .70), rays=0.0, ray_col=(255, 244, 214), ray_side=1)

# ---- moods (each a place's colour; the Critic: colour must move through the video, reference 8.5-12.7 % change between seconds, ours 3.5 %)
NOON = dict(gamma=1.12, shoulder=.14, sat=0.92, sh=(.020, .004, -.010), mood=(-.002, .002, .010), hi=(-.004, 0, .010), bot=.12, sky=.04, rays=.10, ray_col=(255, 250, 236))   # white-hot noon: bleached, neutral
GOLD = dict(gamma=1.12, shoulder=.14, sat=1.00, sh=(.040, .012, -.044), mood=(.034, .018, -.056), bot=.12, sky=.04, rays=.12, ray_col=(255, 228, 170))   # rich gold wheat
MORNING = dict(gamma=1.06, shoulder=.14, sat=0.98, sh=(-.030, .006, .044), mood=(-.026, .006, .036), hi=(-.010, 0, .014), bot=.14, rays=.10, ray_col=(214, 236, 255), ray_side=-1)   # cool dam morning: teal shadows
HAZE = dict(gamma=.98, shoulder=.12, con=.02, sat=0.80, sh=(.010, .012, .020), mood=(.004, .008, .018), bot=.08, rays=.08, ray_col=(250, 250, 244))      # pale midday haze: washed, flat
DUST = dict(gamma=1.10, shoulder=.14, sat=0.88, sh=(.064, .008, -.050), mood=(.060, .000, -.064), bot=.18, rays=.08, ray_col=(255, 206, 150))           # dust orange
DUSK = dict(gamma=1.10, sat=0.88, sh=(.050, .000, -.020), mood=(.052, -.008, -.050), hi=(.010, 0, -.010), bot=.20, rays=.12, ray_col=(255, 196, 140))  # amber sunset
DRAIN = dict(gamma=1.08, sat=0.72, sh=(-.004, .002, .016), mood=(-.010, 0, .014), bot=.12, ao=.14)                                                    # drained shots
BROCHURE = dict(gamma=1.04, sat=0.98, sh=(.030, .010, -.030), mood=(.024, .012, -.030), bot=.14, rays=.10, ray_col=(255, 240, 200))                    # the deed's gold
OFFICE = dict(gamma=1.04, sat=0.84, sh=(-.010, .012, .006), mood=(-.022, .012, .004), hi=(-.004, .002, .006), bot=.12)                                # cool grey-green government
SEPIA = dict(gamma=1.02, sat=0.86, sh=(.010, .016, -.006), mood=(.002, .018, -.016), bot=.12)                                                         # 1919 sepia-green counter
PAGE = dict(gamma=1.00, sat=0.92, sh=(.020, .006, -.020), mood=(.008, .004, -.010), bot=.10, ao=.12)                                                  # forms on the counter: cream stays cream
LAMP = dict(gamma=.96, sat=0.74, sh=(.044, .010, -.050), mood=(.040, .010, -.050), hi=(.010, .006, -.006), bot=.12, lift=1.04)                       # warm lamp, oak
REDROOM = dict(gamma=.96, sat=0.76, sh=(.050, -.004, -.030), mood=(.040, -.006, -.030), bot=.12, lift=1.04)                                         # deep red-brown office
OLIVE = dict(gamma=1.04, sat=0.86, sh=(-.004, .016, -.010), mood=(-.014, .016, -.012), bot=.14)                                                       # cool olive office
GREEN = dict(gamma=1.04, sat=0.90, sh=(-.010, .022, -.008), mood=(-.016, .022, -.016), hi=(0, .004, 0), bot=.14)                                     # Parliament green leather
DAYLIGHT = dict(gamma=1.04, sat=0.92, sh=(.000, .006, .012), mood=(-.004, .004, .012), bot=.12, rays=.10, ray_col=(255, 248, 228), ray_side=1)        # 1934 daylight door
SUN = GOLD                                                                                 # cover.py grades the cover with SUN
SHOT = {
    1: dict(NOON), 2: dict(NOON), 3: dict(DRAIN), 4: dict(DRAIN),
    5: dict(SEPIA),
    6: dict(BROCHURE), 7: dict(DUST, sat=.76), 8: dict(DUSK), 9: dict(GOLD), 10: dict(GOLD), 11: dict(DUST, rays=0), 12: dict(GOLD),
    13: dict(PAGE), 14: dict(PAGE), 15: dict(LAMP, mood=(.030, .016, -.040)),
    16: dict(NOON), 17: dict(NOON), 18: dict(MORNING, mood=(.006, .010, -.006), sh=(.010, .006, .006)), 19: dict(DUST), 20: dict(MORNING), 21: dict(MORNING, mood=(-.012, .004, .016)),
    22: dict(DRAIN), 23: dict(HAZE), 24: dict(NOON), 25: dict(DUST), 26: dict(DUST),
    27: dict(LAMP), 28: dict(DUSK), 29: dict(PAGE, sh=(.020, .010, -.010)), 30: dict(GREEN, ao=.14),
    31: dict(GREEN), 32: dict(GREEN), 33: dict(GREEN), 34: dict(GREEN),
    35: dict(HAZE), 36: dict(HAZE),
    37: dict(REDROOM), 38: dict(REDROOM), 39: dict(OLIVE), 40: dict(OLIVE), 41: dict(OLIVE),
    42: dict(OFFICE), 43: dict(OFFICE), 44: dict(OFFICE, sat=.72), 45: dict(PAGE, mood=(-.004, .004, .008)), 46: dict(PAGE, mood=(.020, .010, -.020)),
    47: dict(DAYLIGHT), 48: dict(LAMP, mood=(.034, .016, -.044)),
    49: None,                                                                              # the end card: never graded
}


def params(sid):
    if sid in SHOT and SHOT[sid] is None: return None
    p = dict(BASE); p.update(SHOT.get(sid) or {}); return p


def begin(sid):
    """call before the shot function draws: sets the vignette factor scenelib.finish uses"""
    p = params(sid) if ON else None
    VIG[0] = p["vig"] if p else 1.0


_LUT, _MAT, _GAIN, _RAYS = {}, {}, {}, {}
H_, W_ = 1920, 1080


def light_map(p):
    """the kept light map (float32 H x W): edge lift x bottom darkening x sky-side brightening. 1.0 = unchanged."""
    k = (p["lift"], p["bot"], p["sky"])
    if k not in _GAIN:
        yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
        r = np.sqrt(((xx - W_ / 2) / (W_ * .62)) ** 2 + ((yy - H_ * .46) / (H_ * .62)) ** 2)
        t = np.clip((r - .45) / .6, 0, 1); t = t * t * (3 - 2 * t)
        g = 1 + (p["lift"] - 1) * t
        v = np.clip((yy / H_ - .60) / .40, 0, 1); v = v * v * (3 - 2 * v)                 # the lowest 40 %: darker toward the viewer
        g = g * (1 - p["bot"] * v)
        s = np.clip(1 - yy / (H_ * .35), 0, 1); g = g * (1 + p["sky"] * s * s)          # the top third a touch brighter on sunlit shots
        _GAIN[k] = g.astype(np.float32)
    return _GAIN[k]


def rays(p):
    """soft sun shafts (uint8 BGR, added): three or four long soft wedges from the light's top corner, fading down the frame."""
    k = (p["rays"], tuple(p["ray_col"]), p["ray_side"])
    if k not in _RAYS:
        sw, sh = W_ // 4, H_ // 4                                                      # drawn small, blurred, scaled up: smooth by nature
        yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
        ox, oy = (sw * 1.15, -sh * .10) if p["ray_side"] > 0 else (-sw * .15, -sh * .10)
        ang = np.arctan2(yy - oy, (xx - ox) * (1 if p["ray_side"] > 0 else -1))
        dist = np.hypot(xx - ox, yy - oy) / sh
        m = np.zeros_like(xx)
        for a0, w, s in ((1.92, .05, 1.0), (2.10, .035, .7), (2.28, .06, .85), (2.50, .04, .55)):
            m += s * np.exp(-((ang - a0) / w) ** 2)
        m *= np.clip(1.15 - dist, 0, 1) ** 1.5
        m = cv2.GaussianBlur(m, (0, 0), 3)
        m = cv2.resize(m, (W_, H_), interpolation=cv2.INTER_CUBIC)
        col = np.array(p["ray_col"][::-1], np.float32) / 255                            # BGR
        img = np.clip(m[..., None] * col * p["rays"] * 255 + .5, 0, 255)
        _RAYS[k] = np.ascontiguousarray(img.astype(np.uint8))
    return _RAYS[k]


def curve(p):
    """the (1, 256, 3) BGR lookup table: toe'd black point, mid gamma, soft S, highlight shoulder (255 stays 255), split toning, mood."""
    key = tuple((k, p[k]) for k in ("bp", "toe", "wp", "gamma", "con", "shoulder", "sh", "hi", "mood"))
    if key not in _LUT:
        x = np.arange(256, dtype=np.float64) / 255
        bp, wp = p["bp"] / 255, p["wp"] / 255
        y = np.clip((x - bp) / (wp - bp), 0, 1)
        # soft toe: below bp*3 the line bends into black instead of clipping hard (keeps dark cloth readable)
        z = np.clip(x / (3 * bp), 0, 1); toe_y = (3 * bp - bp) / (wp - bp) * z ** (1 + 6 * p["toe"])
        y = np.where(x < 3 * bp, toe_y, y)
        y = y ** p["gamma"]
        y = y + p["con"] * (y * y * (3 - 2 * y) - y)                                    # soft S
        y = y - p["shoulder"] * y * (1 - y) * y * 1.5                                    # highlight shoulder: pulls the pale tones down, 1 stays 1
        ws = 6.75 * y * (1 - y) ** 2; wh = 6.75 * y * y * (1 - y); wm = 4 * y * (1 - y)
        out = []
        for i in (2, 1, 0):                                                             # B, G, R columns from (r, g, b) tints
            out.append(np.clip(y + p["sh"][i] * ws + p["hi"][i] * wh + p["mood"][i] * wm, 0, 1))
        lut = np.round(np.stack(out, -1) * 255).astype(np.uint8)
        lut[255] = 255
        _LUT[key] = np.ascontiguousarray(lut.reshape(1, 256, 3))
    return _LUT[key]


def matrix(s):
    if s not in _MAT:
        w = np.array([.0722, .7152, .2126])                                             # B, G, R luma weights (Rec. 709)
        _MAT[s] = ((1 - s) * np.tile(w, (3, 1)) + s * np.eye(3)).astype(np.float32)
    return _MAT[s]


_Q = 4                                                                                  # the gain is made at quarter size (it is smooth by nature)
_HALF = {}
def light_map_half(p):
    k = (p["lift"], p["bot"], p["sky"])
    if k not in _HALF: _HALF[k] = np.ascontiguousarray(cv2.resize(light_map(p), (W_ // _Q, H_ // _Q), interpolation=cv2.INTER_AREA) * 200)
    return _HALF[k]


def gain_map(bgr, p):
    """the per-pixel BGR gain (uint8, 200 = 1.0), made at quarter size and scaled up: the soft form shade from the outlines x the kept light map."""
    sm = cv2.resize(bgr, (W_ // _Q, H_ // _Q), interpolation=cv2.INTER_AREA)
    g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32)
    ink = np.clip((92 - g) * (1 / 40), 0, 1)                                           # outlines and the darkest shapes (ink #392D34 -> 1)
    ink = cv2.GaussianBlur(ink, (0, 0), 2)                                             # sigma 8 px at full size
    ink[:-2] = ink[2:]                                                                 # moved up 8 px: the shade sits inside the lower edge of each form
    a = np.minimum(ink * 1.8, 1) * p["ao"]
    Lh = light_map_half(p); c = p["ao_col"]
    gm = cv2.merge([Lh * (1 - c[2] * a), Lh * (1 - c[1] * a), Lh * (1 - c[0] * a)]) + .5    # B, G, R
    return cv2.resize(gm.astype(np.uint8), (W_, H_), interpolation=cv2.INTER_LINEAR)


def apply(buf, sid):
    """grade the opaque BGRA frame `buf` (H x W x 4 uint8) in place. Returns True when graded."""
    if not ON: return False
    p = params(sid)
    if p is None: return False
    bgr = cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)
    cv2.multiply(bgr, gain_map(bgr, p), dst=bgr, scale=1 / 200)
    if p["rays"] > 0: cv2.add(bgr, rays(p), dst=bgr)
    if abs(p["sat"] - 1) > 1e-6: cv2.transform(bgr, matrix(p["sat"]), dst=bgr)
    cv2.LUT(bgr, curve(p), dst=bgr)
    cv2.cvtColor(bgr, cv2.COLOR_BGR2BGRA, dst=buf)
    return True
