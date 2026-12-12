"""The colour grade and light pass of the one_year_king build (copied from video/two_frogs/build on 2026-12-11; SHOT_ONEYEAR: story shots 1-59 None = baked). Before: the two_frogs build (copied from video/genius_habits/build on 2026-12-10; SHOT_ONEYEAR: every story shot None = baked by its artist). Before: the genius_habits build (copied from video/crab_pulls/build on 2026-12-09; SHOT_ONEYEAR: every story shot 1-42 None = baked by its artist, crab lesson). Before: the Army build (Editor, copied from video/butterfly_cockroach/build/grade.py on 2026-12-07: engine and the
Musashi/Dead Life moods kept; the mood table SHOT_ONEYEAR is empty until the shot list exists: every shot takes its shot-list "grade"/"mood" field, a place keyword, or neutral).
Musashi notes follow. The engine is video/emuwar/build/grade.py unchanged (the
lighting round of 2026-12-04: form light, light map, rays, saturation, one curve per channel with a mood tint; no grain, no dither); only the
mood table is new: the Musashi palettes (village sun, dojo warm, dawn purple-orange, sea blue, strike red, cave lamplight), keyed by shot id
with a sane default, the soft form light almost off on every mood (ao .03) so the hard cel shadows stay crisp.

Emu War notes on the engine (kept):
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

No grain anywhere (scenelib.GRAIN_ON = False). The end card is not graded (NO_GRADE). --nograde in render.py sets ON = False.
Cost: about 30 ms a frame on this machine (the old grade 12-18 ms).
"""
import os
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

# ---- the Musashi palettes (from agents/artist/kit/musashi_grade.py, approved sample frames 2026-12-05). HARD: the soft form light almost off
# (ao .03), so the hard cel shadow shapes stay crisp (REFERENCE_MOTION_RULES.md 5).
HARD = dict(ao=.03)
MOODS = {
    "village": dict(GOLD, gamma=1.06, sat=1.02, rays=.10, **HARD),                                  # village sun: warm afternoon, sun from the right
    "dojo":    dict(LAMP, sat=.92, gamma=1.0, rays=.06, ray_side=-1, **HARD),                        # dojo warm: honey wood, paper light from the left
    "dawn":    dict(DUSK, sat=1.0, gamma=1.02, rays=.0, mood=(.03, -.01, .02), **HARD),              # dawn purple-orange: indigo to rose (the pine)
    "sea":     dict(MORNING, sat=1.04, gamma=1.08, rays=.08, ray_side=1, mood=(-.01, .006, .02), **HARD),   # sea blue: the crossing, the island
    "strike":  dict(BASE, sat=1.05, gamma=1.0, con=.14, rays=0, **HARD),                             # strike red: the graphic impact frame (the red is drawn)
    "cave":    dict(LAMP, sat=.95, gamma=.98, bp=24, rays=0, bot=.16, **HARD),                       # cave lamplight: black rock, one amber lamp
    "neutral": dict(BASE, **HARD),                                                                   # the sane default: the base curve, no mood tint
}
# ---- Dead Life moods (Choreographer 2026-12-05, from the Artist's GRADE_15S in build/shots_15s.py and the Director's colour notes). Approved-grade
# spirit: deep blacks (bp 20-24), richer colour, WARM shadows - so the funeral and day-after moods keep their cool mood tint in the mids but get a
# warm shadow tint (sh) instead of MORNING's teal shadows.
WARM_SH = (.012, .004, -.004)
MOODS.update({
    "judged":         dict(BASE, gamma=1.0, sat=.92, con=.10, mood=(.010, 0, 0), vig=.30, **HARD),                              # plum room, one warm amber beam (shot 1)
    "judged_cold":    dict(BASE, gamma=1.0, sat=.88, mood=(-.006, 0, .016), vig=.32, **HARD),                                   # reverse: blue phone glow on the judges (2)
    "judged_close":   dict(BASE, gamma=1.0, sat=.92, con=.10, mood=(.016, 0, -.006), vig=.36, **HARD),                          # warm amber face, dark plum vignette (3)
    "casket":         dict(BASE, gamma=1.0, sat=.90, con=.10, sh=WARM_SH, mood=(.014, .004, -.006), vig=.32, **HARD),           # full-v2 shot 1: top-down casket, warm amber beam on YOU and the satin, room dark grey-green
    "casket_wake":    dict(BASE, gamma=1.02, sat=.88, con=.12, sh=WARM_SH, mood=(.012, .004, -.006), vig=.24, **HARD),          # full-v2 shot 16: the casket beam hard and bright on YOU, mourners pale and flat
    "funeral_window": dict(MORNING, gamma=1.02, sat=.86, sh=WARM_SH, rays=.06, ray_side=1, mood=(0, .004, .004), vig=.26, **HARD),   # funeral room by window light: grey-green daylight, warm window glow (4)
    "funeral_amber":  dict(DUSK, gamma=1.04, sat=.88, rays=.08, ray_side=1, mood=(.030, 0, -.030), vig=.28, **HARD),            # one hour later: low amber afternoon across the rows (5)
    "funeral_lamp":   dict(MORNING, gamma=1.02, sat=.88, sh=WARM_SH, rays=.05, ray_side=1, mood=(.016, .006, -.008), vig=.26, **HARD),  # buttery lamp over the food table (6)
    "day_after_grey": dict(MORNING, gamma=1.04, sat=.80, sh=(.008, .004, 0), mood=(-.010, .002, .014), vig=.26, **HARD),       # one day later: flat cold grey morning, phone glows (7, 8)
    "plaza_night":    dict(BASE, bp=24, gamma=.96, sat=.92, con=.12, sh=(.020, .006, -.010), hi=(.014, .008, -.010),            # plaza at night: deep blue-violet mids,
                           mood=(-.020, -.004, .030), vig=.38, bot=.16, rays=0, **HARD),                                           # warm sodium-lamp highlights and shadows
    # full video (shotlist_full.json full-v1, Choreographer 2026-12-05): same spirit - deep blacks, warm shadows, one mood tint per place and time
    "office":         dict(BASE, gamma=1.04, sat=.86, sh=WARM_SH, hi=(-.004, 0, .008), mood=(-.008, .006, .010), vig=.26, **HARD),        # cool white strip light (9, 10)
    "cafe_dusk":      dict(LAMP, gamma=1.0, sat=.92, bp=22, mood=(.020, .006, -.010), vig=.34, **HARD),                               # cafe at dusk/night: honey inside, blue outside (11)
    "cafe_warm":      dict(LAMP, gamma=1.02, sat=.94, rays=.04, ray_side=1, vig=.28, **HARD),                                         # inside, warm honey lamp (12, 13, 36)
    "cafe_stage":     dict(DUSK, gamma=1.04, sat=.96, rays=.06, ray_side=-1, mood=(.040, -.004, -.030), vig=.32, **HARD),               # stage amber, sunset window (38)
    "graveyard":      dict(BASE, gamma=1.04, sat=.80, sh=WARM_SH, mood=(.008, -.006, .012), vig=.28, **HARD),                          # overcast mauve-grey, ochre trees (14, 15)
    "screen":         dict(BASE, gamma=1.0, sat=1.0, vig=.12, ao=0.0),                                                                 # GAME OVER screen: flat, gold stays gold (16)
    "room_night":     dict(BASE, bp=24, gamma=.96, sat=.84, sh=(.016, .004, -.006), mood=(-.016, -.004, .030), vig=.38, bot=.16, **HARD),  # YOU's room at night, cold moon (17, 19, 21)
    "room_lamp":      dict(LAMP, bp=22, gamma=.98, sat=.90, mood=(.030, .006, -.030), vig=.34, **HARD),                                # night, lamp gold on him / the wardrobe (18, 20)
    "room_grey":      dict(MORNING, gamma=1.02, sat=.70, sh=(.008, .004, 0), mood=(-.006, .002, .010), vig=.28, **HARD),               # daylight dulled to grey (24; the shot drains further itself)
    "room_rain":      dict(BASE, bp=24, gamma=.94, sat=.76, sh=(.010, .004, -.002), mood=(-.020, 0, .030), vig=.40, bot=.16, **HARD),  # the darkest frame, blue-grey rain (26)
    "room_dawn":      dict(GOLD, gamma=1.08, sat=1.0, rays=.12, ray_side=-1, vig=.24, **HARD),                                         # morning sun through the window (27, 28, 29, 34)
    "bus_stop":       dict(DUSK, gamma=1.06, sat=.92, rays=.08, ray_side=1, mood=(.030, .008, -.024), vig=.28, **HARD),                # peach late afternoon (22, 35)
    "courtroom":      dict(REDROOM, gamma=.98, sat=.90, vig=.42, mood=(.020, -.004, .004), **HARD),                                    # imagined court: brown wood, red curtain (23)
    "street_grey":    dict(MORNING, gamma=1.02, sat=.66, sh=(.008, .004, 0), mood=(-.010, .002, .014), vig=.28, **HARD),               # the paused grey pavement (25)
    "street_sunrise": dict(DAYLIGHT, gamma=1.06, sat=.96, sh=WARM_SH, mood=(.008, .004, .002), rays=.08, vig=.24, **HARD),            # clear morning, warm stone (30-33)
    "street_sunset":  dict(DUSK, gamma=1.08, sat=1.02, rays=.14, ray_side=1, mood=(.050, -.004, -.040), vig=.30, **HARD),             # orange sunset, golden backlight (37, 39)
})
DEFAULT = "neutral"
SUN = MOODS["village"]                                                                     # a cover grades with SUN

# ---- per shot, keyed by shot id (str(id) or the id as written): a mood name, a mood name + changes as (name, {...}), a full dict, or None (never graded).
# Fill this when shotlist.json is final. A shot not listed here takes its shot-list field "grade" or "mood" (a mood name), then a keyword of its
# "place" (village, dojo, pine/dawn, sea/boat/island/shore, strike/impact, cave), then DEFAULT. The end card is never graded (NO_GRADE, set by render.py).
SHOT_15S = {
    # shotlist_15s.json v1 (ids 1-9, the Director's 'colour' notes). Redo this table when the full shotlist.json is final (its ids may differ).
    "1": "village", "2": "village",                       # noon ochre and sky blue
    "3": "strike",                                        # flat red, white speed lines
    "4": "village",                                       # road drained 40 % toward grey with the blood pool kept: the Artist drains (selective); the grade stays village
    "5": "dawn",                                          # gold sky to crimson, the boy dark with a warm rim
    "6": ("sea", dict(rays=0)), "7": ("sea", dict(rays=0)),   # cool slate-blue dusk field: the cool mood, no sun shafts
    "8": "dawn", "9": "dawn",                             # pale lilac to peach dawn, ember orange
}
# shotlist_school.json school-v2 (30 shots, frames 0-1368; Choreographer 2026-12-05): montage K1-K9 = 7-15 (moods from montage2.MOOD),
# old 11-17 = 16-22 (unchanged moods), Kyoto D1-D8 = 23-30 (the approved stills' grades: kyoto2 FR "cold" D1-D4, "hot" D5-D8, as fight_frames_a.MOODS)
COLD = dict(MORNING, gamma=1.06, sat=.9, rays=.06, ray_side=1, **HARD)                    # = fight_frames_a "cold" (approved stills D1-D4)
HOT = dict(DUSK, sat=1.04, rays=0, mood=(.05, -.02, -.04), **HARD)                        # = fight_frames_a "hot" (approved stills D5-D8)
SHOT_SCHOOL = {
    "1": "village", "2": "village", "3": "village",                   # gold noon road; the boy's face lightest
    "4": "strike",                                                    # gold sun centre, crimson edge, black silhouettes: drawn colour kept, contrast up
    "5": "village", "6": "village",                                   # ochre drained (drawn), the blood saturated; dusty ochre, cool shadow
    # K1-K9 (montage2.MOOD 1-9)
    "7": "sea", "8": "sea", "9": "neutral", "10": "neutral", "11": "sea", "12": "village", "13": "village", "14": "sea", "15": "strike",
    "16": ("sea", dict(rays=0)), "17": ("sea", dict(rays=0)),         # old 11-12: dusk sun gold behind slate; warm wood against cool dusk
    "18": "dawn", "19": "dawn",                                       # old 13-14: lilac dawn, ember orange
    "20": "dojo", "21": "dojo", "22": "dojo",                         # old 15-17: warm amber gate; warm wood hall, white-gold door
    "23": COLD, "24": COLD, "25": COLD, "26": COLD,                   # D1-D4 Rendaiji, cold pale morning
    "27": HOT, "28": HOT, "29": HOT, "30": HOT,                       # D5-D8 the temple, hot dusk
}
# shotlist_full.json full-v1 (79 shots + end card; Choreographer 2026-12-05 from the Director's 'colour' notes): 1-30 = SHOT_SCHOOL, 31-79 here
SEA0 = ("sea", dict(rays=0))
SHOT_FULL = dict(SHOT_SCHOOL)
SHOT_FULL.update({
    "31": HOT,                                                        # the temple hall after D8: warm boards, blood
    "32": "dawn", "33": "dawn", "34": SEA0, "35": SEA0,               # Ichijoji before dawn: indigo / blue-grey; moonlit blue; black with one blue band
    "36": SEA0, "37": SEA0, "38": SEA0,                               # the ambush cuts: steel blue, flat red
    "39": "strike",                                                   # orange sky, black figures (drawn colour, contrast up)
    "40": SEA0, "41": SEA0, "42": "village",                          # blue dawn; blue-grey; the sun breaks gold
    "43": "neutral", "44": "sea", "45": "sea",                        # white noon poster; blue sky, Kojiro red
    "46": "sea", "47": "sea", "48": "sea", "49": "village",           # Ganryujima, the strait; warm wood, his face in sun
    "50": "sea", "51": "sea", "52": "village",                        # red on blue sea; warm wood on blue
    "53": "dojo", "54": "dojo", "55": "dojo",                         # the EARLIER flashback: sepia wood (dojo = warm honey)
    "56": SEA0, "57": SEA0, "58": "neutral", "59": "neutral", "60": "strike", "61": "neutral",   # slate sea; white sand / sky; the hit; drained sand
    "62": "dojo", "63": "sea", "64": "neutral", "65": "village", "66": "neutral", "67": "village", "68": "village",   # lamp through paper; clear blue; pale wall; warm; teal panel; gold
    "69": "dawn", "70": "cave", "71": "cave", "72": "cave",           # violet dusk; Reigando cave amber
    "73": SEA0, "74": "neutral",                                      # cool train; cool office
    "75": "cave", "76": "cave", "77": "cave",                         # amber (77 drops to blue in the light keys)
    "78": "village", "79": "village",                                 # pale gold mist; gold band
})
SHOT_DEADLIFE_EXAMPLE = {}   # (Dead Life's table removed; see video/dead_life/build/grade.py)
# ---- Army moods: none yet. The Choreographer/Director add MOODS entries here and fill SHOT_ONEYEAR (shot id -> mood name,
# or (mood, overrides)) once shotlist_full.json exists. Until then every shot takes its shot-list "grade"/"mood" field, a place keyword, or neutral.
SHOT_ONEYEAR = {}
# Director, 2026-12-09 (crab lesson): every artist bakes ONE fixed grade per shot (its shot-list "mood" names it), so grade.py grades
# nothing in shots 1-42 (None = never graded here). The end card is never graded (NO_GRADE). Change only together with the shot's artist.
SHOT_ONEYEAR.update({str(i): None for i in range(1, 60)})   # one_year_king (Director, 2026-12-11): story shots 1-59 all baked by their artist (A/B/C); the end card is never graded
def _table_for(path):
    return SHOT_ONEYEAR   # the Musashi tables above are kept only as examples of the format
def _default_shotlist_path():
    env = os.environ.get("ONEYEAR_SHOTLIST")
    if env: return env
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for n in ("shotlist_full.json", "shotlist_15s.json", "shotlist.json"):
        if os.path.exists(os.path.join(root, n)): return n
    return None
SHOT = _table_for(_default_shotlist_path())                                               # the table of the shot list in use (same rule as timeline.py)
NO_GRADE = set()                                                                           # str(shot id): render.py adds the end card
KEYWORDS = (("strike", "strike"), ("impact", "strike"), ("cave", "cave"), ("reigando", "cave"), ("dojo", "dojo"), ("yoshioka", "dojo"),
            ("pine", "dawn"), ("dawn", "dawn"), ("ichijoji", "dawn"), ("sea", "sea"), ("boat", "sea"), ("island", "sea"), ("shore", "sea"),
            ("ganryu", "sea"), ("village", "village"), ("harima", "village"),
            ("judge_room", "judged"), ("funeral", "funeral_window"), ("plaza", "plaza_night"), ("day_after", "day_after_grey"),
            ("office", "office"), ("cafe", "cafe_warm"), ("graveyard", "graveyard"), ("you_room", "room_night"), ("courtroom", "courtroom"), ("screen", "screen"), ("street", "street_sunrise"))
_SHOTS = {}                                                                                # str(id) -> the shot's dict from the shot list (render.py: register())


def register(shots):
    """render.py hands over the shot list's shot dicts so a shot without a SHOT entry can take its mood from its own fields"""
    global SHOT
    _SHOTS.clear(); _SHOTS.update({str(s["id"]): s for s in shots})
    SHOT = _table_for(_default_shotlist_path())                     # re-picked here: --shotlist sets the env after this module is imported


def mood_of(sid):
    """the mood name (or 'table' / None) a shot gets, and why: for checks and the sheet"""
    k = str(sid)
    if k in NO_GRADE: return None, "end card / not graded"
    v = SHOT.get(k, SHOT.get(sid, "_none_"))
    if v is None: return None, "SHOT table: None"
    if v != "_none_": return (v if isinstance(v, str) else v[0] if isinstance(v, tuple) else "table"), "SHOT table"
    sh = _SHOTS.get(k) or {}
    for f in ("grade", "mood", "palette"):
        if isinstance(sh.get(f), str) and sh[f] in MOODS: return sh[f], f"shot list '{f}'"
    place = " ".join(str(sh.get(f, "")) for f in ("place", "place_note")).lower()
    for word, m in KEYWORDS:
        if word in place: return m, f"place keyword '{word}'"
    return DEFAULT, "default"


def params(sid):
    k = str(sid)
    if k in NO_GRADE: return None
    v = SHOT.get(k, SHOT.get(sid, "_none_"))
    if v is None: return None
    p = dict(BASE)
    if v == "_none_": p.update(MOODS[mood_of(sid)[0]])
    elif isinstance(v, str): p.update(MOODS[v])
    elif isinstance(v, tuple): p.update(MOODS[v[0]]); p.update(v[1])
    else: p.update(v)
    return p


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
