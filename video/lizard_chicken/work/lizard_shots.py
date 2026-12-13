# lizard_chicken: cast, places, sections and every shot. Read by director_shotlist_full.py (exec), which supplies C, B, G, NOGAG, A,
# W, WL, wf, find_seq. Director, 2026-12-13. Built on the Memer's meme_plan.md (G1, G2, G3, G4b, G5, G6b + the running device THE ROCK,
# R0-R9) with the lead's decisions ("Lead decisions (2026-12-13)" at the end of meme_plan.md) and the lead's brief of 2026-12-13, which
# overrides both: the kill is SHOWN on 'ate' (jaws clamp on the golden hen on the moonlit rock, a burst of feathers, flat cartoon blood on
# the rock, then a hard cut to her golden feather landing on the pile; no gag); the hen rescued at frame 0 IS the last chicken (golden
# ruff from frame 0); the nights montage is played cold; people (ball heads at a distance, the lizard's silhouette as their shadow) from
# 'Psychologists' (3291) to 'countries' (4109); from 'They don't need to fight you' the new flock and the new rock carry the lesson; four
# source tags only; red words over a cool or dark field for their whole span; readable text only in captions, tags and the mud-scratched
# HERO; the standard UNLEARN card from 5255 with no CTA captions; every shot a face; the lizard's head and chest 35-60 % of the width.
# Hard cuts only. Key gags land 0-3 frames BEFORE the stressed vowel (old_mountain lesson). Pose changes are latched swaps, never dissolves.

# ------------------------------------------------------------------------------------------------ orders for the state checks
FLOCK = [200, 199, 150, 120, 80, 25, 12, 4, 1, 0]                 # the old flock, never counted on screen: hundreds -> one -> none
GARLAND = ["none", "fresh", "wilting", "brown", "dead", "fresh2"] # fresh2 = the NEW flock's new daisy chain at the new bend (44 on)
LETTERS = ["none", "fresh", "faint", "washed"]                    # HERO in the mud at the front of THE ROCK
PILE_MAX = 13                                                     # pile stage on the old rock: 0 empty .. 13 = golden feather on top

# ------------------------------------------------------------------------------------------------ the leads, written once
LIZD = ("THE LIZARD (an Asian water monitor drawn as an animal: dark grey-brown to olive-black, ROWS OF PALE YELLOW RING-SPOTS across the "
        "back, cream-yellow throat, long neck, long narrow snout with the nostrils near the tip, small amber eye under a heavy brow, a long "
        "pink-violet forked tongue, five curved claws on sprawled legs, a long tail flat side to side; dull bead scales, never glossy)")
GOLDD = ("GOLDIE (the last chicken: a small golden-buff hen with a BLACK-LACED GOLDEN NECK RUFF, short single red comb, big eyes with brows "
         "and lids; the only golden hen in the film, readable at 270x480 in every shot she is in)")
PUBLIC = "PUBLIC face (head high, neck arched, eyes round with a bright catchlight, mouth line curving up like a kind smile)"
PRIVATE = "PRIVATE face (head low and level, lids dropped to half-slits, catchlight gone, mouth line flat)"
RCAM = ("R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big "
        "in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top "
        "in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the "
        "roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top")
NRCAM = ("NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower "
         "middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen "
         "house behind")

# ------------------------------------------------------------------------------------------------ cast, places, sections
CAST = [
    dict(who="lizard", name="The lizard (Asian water monitor)", hat="his PALE YELLOW RING-SPOT bands (the one mark; returned on the protector's cardigan)",
         colour="DARK OLIVE-BLACK with pale yellow rings, cream-yellow throat, pink-violet tongue (nobody else is dark or wears yellow rings). Faces: "
                "PUBLIC (hero) and PRIVATE (predator), two drawings each per view, never a tweak. Switches (lizard_cast): face, pose, garland "
                "(none -> fresh -> wilting -> brown -> dead -> fresh2), belly 0-2, tongue 0-3, wet",
         role="the hero who eats the flock: the rescue (1-4), the crowning (5-6), the rock (8, 10), the takes (13-14), the rescues (19-21), the "
              "silence (28), the kill (29), the crawl and the new rock (31-34), the new flock (44-55), the turn to the lens (55)",
         shots="1-6, 8, 10, 12-15 (behind), 19-23, 26, 28-29, 31-34, 44-47, 50-55"),
    dict(who="goldie", name="Goldie (the rescued hen = the last chicken)", hat="BLACK-LACED GOLDEN NECK RUFF (always on, always crisp)",
         colour="GOLDEN-BUFF (the one golden hen; her feather is the last on the pile). Switches: wet (1-4) / dry (5 on)",
         role="pulled from the river at frame 0, set down (4), crowds and nights in the front row, the only hen who looks UP at the rock (24-27), "
              "asks the question (26-27), eaten on 'ate' (29); her feather lands on top of the pile (30)",
         shots="1-5, 7, 9, 11, 16-18 (front row), 22-29, 30 (feather)"),
    dict(who="pearl", name="Pearl (the cheerleader)", hat="TALL RED COMB FLOPPED TO ONE SIDE", colour="PURE WHITE, plump",
         role="cheers loudest, scratches the last letter of HERO, drops the daisy chain on him (6), sleeps beside Dot (9); the first one missing (11-12: her white feather first on the pile)",
         shots="3, 5, 6, 7, 9"),
    dict(who="dot", name="Dot (the worrier)", hat="CROOKED COMB HANGING OVER ONE EYE", colour="BLACK-AND-WHITE BARRED",
         role="opens one eye at the tongue (10), notices the gap (11), first to turn toward the rock when the asking starts (16-17), pulled back by the splash (18); gone in the montage (22)",
         shots="9-11, 15-18, 22"),
    dict(who="rusty", name="Rusty (always pecking)", hat="always mid-peck, head low", colour="SMALL RED-BROWN",
         role="the first 'another wet chicken' (19: soaked, half-sized, furious little face); taken in the montage (23)", shots="5, 7, 15, 19, 22-23"),
    dict(who="flock", name="The old flock (about 200 village hens)", hat="red combs and wattles", colour="red-brown, gold, black, speckled, a few white; two roosters with dark green tail sickles",
         role="the crowd that cheers, sleeps on the roost log and shrinks: hundreds (1-10) -> one gap (11-14) -> fewer (15-19) -> a handful (21-22) -> one (24-29) -> none",
         shots="2, 5-9, 11, 15-23"),
    dict(who="newflock", name="The new flock (second bend)", hat="as the old flock, plus one SPECKLED GREY hen with a white crest (the hen who runs to him, 51-52)",
         colour="the same village palette (never golden: Goldie's colour is never reused)", role="admires him on the new rock (33-34), roosts at his feet (44-46), loses safety, freedom and self-worth (47-49), looks only at the river (50, 53), runs to him for help (51-52)",
         shots="33-34, 44-55"),
    dict(who="frog", name="The frog (G4b only)", hat="big round eyes", colour="BRIGHT POND GREEN on a lily pad", role="the flock's wrong suspect; sinks slowly (15)", shots="15"),
    dict(who="you", name="YOU (lesson, 35-43)", hat="white ball head, round ball hands, small calm eyes", colour="GOLDEN-BUFF SWEATER WITH A BLACK COLLAR (Goldie's colours, no label)",
         role="the one who depends: looks up at the protector (35-36), holds his sleeve (37), under his umbrella (38-39), at the window (41) and the office desk (42)", shots="35-42"),
    dict(who="protector", name="THE PROTECTOR (lesson, 35-43)", hat="white ball head, a kind calm face (never a monster, never a likeness), round ball hands",
         colour="OLIVE CARDIGAN WITH SMALL PALE-YELLOW RINGS (the monitor's bands, no label); his SHADOW is the lizard's silhouette (LIZARD_SHADOW)",
         role="the kind one whose shadow is the lizard: never shown hurting anyone; an unmarked adult (never 'father' or 'husband')", shots="35-40, 41-43 (as a shadow only)"),
]
PROPS = ("THE ROCK (running device, owner A, `LC.rock(..., letters=, daisies=, pile=, feathers=)`): one flat-topped grey boulder between the river "
         "and the chicken house; FRONT (flock side) = the mud-scratched HERO (the only readable world text, thick 60 px+ strokes) and daisies "
         "along its top edge; BACK (river side, R_CAM) = the hollow where THE FEATHER PILE grows one feather a night in each hen's colour "
         "(white first, golden last on top; never counted, reads at 270x480, each feather 60 px+ long at 1080 with a thick ink edge and a rim). "
         "THE NEW ROCK (44-55) has its own NEW PILE (`new_pile` 0-3). THE DAISY CHAIN (`garland`). THE WET HEN (half size, flat dark feathers, "
         "drips). The feather burst and the flat cartoon blood spatter (29). The bamboo hen-house gate (48). LIZARD_SHADOW (people shots).")
PLACES = [
    dict(id="P1", name="THE OLD BANK (A's RiverWorld, site 'old': slow brown river, water hyacinth, reeds, sand strip, bamboo, THE ROCK, the roost log, "
         "the bamboo-and-thatch chicken house on stilts, the forest edge)", uses="1-30: WATERLINE (1), RESCUE_LOW (2, 19, 20, 21: the same lens x4), EYE_CLOSE (3), "
         "SETDOWN (4), SURF_LOW (5), HERO_MUD (6, the front of the rock), LOG_SIDE (7), R_CAM (8, 12, 13, 22, 23: the back of the rock), LOG_OTS (9), "
         "ROCK_CLOSE (10, 28), LOG_HIGH (11), LOG_END (14), FROG_EDGE (15), DOT_TURN (16), FLOCK_HIGH (17), SPLASH_OTS (18), LAST_LOG (24), "
         "GOLDIE_LOW (25), GOLDIE_OTS (26), GOLDIE_CLOSE (27), KILL_LOW (29), PILE_CLOSE (30)"),
    dict(id="P2", name="THE FOREST (RiverWorld between the sites: fig roots, ferns, bamboo, green shade)", uses="31 FERN_LOW, 32 ROOTS_HIGH"),
    dict(id="P3", name="THE NEW BEND (RiverWorld site 'new': a second river bend, THE NEW ROCK, a new flock, a new bamboo hen house with a gate)",
         uses="33 NEW_ARRIVE, 34 SCAN (and the match cut into 35), 44 STILL_LOW, 45 ROOST_FOOT, 46 MOON_GUARD, 47 NR_CAM, 48 GATE, 49 REFLECT, 50 NR_CAM (rhyme), "
              "51 REEDS_RUN, 52 CHIN_TUCK, 53 NR_CAM_WIDE, 54 NR_CAM push, 55 LENS_TURN"),
    dict(id="P4", name="THE STREET AT NIGHT (C: a low garden wall, a house wall lit by one lamp, a wet street in rain)", uses="35 WALL_TWO (the match cut), 36 WALL_SHADOW (the reverse: the lamp side), 37 STREET_WALK, 38 UMBRELLA, 39 FACE_UMBRELLA, 40 STREET_SHADOW"),
    dict(id="P5", name="A HOME: front door and one lit curtained window (C)", uses="41"),
    dict(id="P6", name="AN OFFICE: a frosted-glass door with a clear strip and a blank lanyard on the handle (C)", uses="42"),
    dict(id="P7", name="A PLAIN COLUMNED BUILDING, no flag, no emblem, no words (C)", uses="43"),
]
SECTIONS = [
    dict(name="Hook: the rescue, the hero", colour="GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO"),
    dict(name="The first night", colour="BLUE MOONLIGHT (moon behind the rock: silver rims, deep blue-violet shade, never flat black; night mean >= 30)"),
    dict(name="Missing and the takes", colour="GREY-BLUE DAWN (11, 12, 15: pale cold sky, no warmth) and COLD NIGHT (13, 14)"),
    dict(name="The rescues that buy trust", colour="PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21)"),
    dict(name="Night after night, the last chicken, the kill", colour="COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold"),
    dict(name="The lizard moves on", colour="GREEN FOREST SHADE with one shaft of cold dawn (31-32), then a COOL CLEAR MORNING at the new bend (33-34)"),
    dict(name="The lesson: people at a distance", colour="NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43)"),
    dict(name="The new flock: they don't need to fight you", colour="NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK"),
    dict(name="End card", colour="the standard UNLEARN card"),
]

# ------------------------------------------------------------------------------------------------ shots
S = []
def shot(**k):
    for f, d in (("peak", None), ("big_poses", []), ("long_ok", None), ("colour_note", ""), ("beats", []), ("actors", []), ("overlays", []),
                 ("state", {}), ("mood", None), ("rhyme_ok", None), ("hero", None), ("hero_ok", None), ("noface_ok", None), ("letters_ok", None)):
        k.setdefault(f, d)
    S.append(k)

def TAG(tid, text, first=False, phrase=None, off=0, out=None):
    """screen-fixed source tag (lead's frames): top band, x 80, y 236, cream on a dark rounded plate, cap height 38 px; LC.source_tag"""
    d = dict(id=tid, kind="source_tag", text=text, x=80, y=236, cap_px=38, screen_fixed=True)
    if first: d["in_phrase"] = phrase; d["in_off"] = off; d["in"] = "slide from the left edge 10 f, eased"
    else: d["from_cut"] = True
    if out is not None: d["out_frame"] = out
    return d

def ST(site="old", tod="golden", flock=None, pile=None, garland=None, belly=None, letters=None, new_pile=None, wet=None, **extra):
    d = dict(site=site, tod=tod)
    for k, v in (("flock", flock), ("pile", pile), ("garland", garland), ("belly", belly), ("letters", letters), ("new_pile", new_pile), ("wet", wet)):
        if v is not None: d[k] = v
    d.update(extra); return d

QN = "quiet: cold (lead: the takes are played straight; the joke on this sentence waits for 'no one blamed him')"
QM = "quiet: the nights montage, played cold (lead decision 6)"
QL = "quiet: the last chicken, the silence and the kill (lead: no gag on the kill)"
QS = "sincere: from 'Psychologists' to the end (lead: no gag)"

# --- 1-6 hook: the rescue, the hero ------------------------------------------------------------------------------------------------
shot(id=1, cut="A lizard", section=0, peak="FIRST FRAME", batch="A", mood="lc_golden", hero=("lizard", .52),
  cam="WATERLINE CLOSE: the lens ON the brown water surface, half above and half below the line; the lizard's head and neck breaking the surface big at the centre with GOLDIE held in his jaws by her back feathers, her wings flapping, beak wide; a ring of splash drawings",
  cam_key="waterline",
  idea="Frame 0 is the whole story in one picture: a predator surfacing with a chicken in his jaws, and the hen's face says 'saved'. On 'pulled' he heaves up out of the water and lifts her clear; the double read (rescuer or eater?) is planted before the narrator says a word about it.",
  place="P1 old bank (WATERLINE, golden)", size="close: his head and neck 560 px wide; Goldie 300 px", angle="low (the lens on the waterline)",
  view="lizard three-quarter front-left, chin up; Goldie in profile hanging from his jaws, her face toward the lens",
  seen="Lens on the water surface: the lizard's long head and thick neck rise out of the brown river at the centre, three-quarter front-left, water sheeting off his jaw in three drawn sheets, his amber eye with a catchlight; GOLDIE hangs from the side of his closed jaws by a pinch of back feathers, wings out and flapping (two wing drawings), feet paddling, beak open, golden ruff soaked dark at its tips; the lower third is the brown-green water seen at its surface with ripples and hyacinth leaves; the far bank with the crowd of hens is a warm haze at the top. The heave drawing: his head and neck a full 220 px higher, her body clear of the water, dripping, her wings folding, her eyes opening in relief.",
  reason="Hook rule: the hero mid-action, close, plus one thing the narrator has not said yet (the predator's grip on 'drowning chicken'). The waterline lens makes him a heroic shape rising and keeps the jaws, the hen's face and the water in one read. [Trace: friends opened low over water on a held rope; ours opens ON the water with an animal in jaws; no reference Short opens on an animal rescue.]",
  top="The far bank in warm haze: the crowd of hens as a warm speckled band (y 210-520), bamboo and the forest edge above.",
  middle="His head x 520, y 760 (eye y 700); Goldie's face x 700, y 900.",
  bottom="The river surface and the water just under it (y 1150-1920): brown-green, ripples, hyacinth; the band holds water only.",
  eye="the jaws and the hen in them, then her face, then his eye", faces="lizard: calm hero, eye bright; Goldie: panic, then relief.",
  camera=C("push", 1.00, 1.06, [560, 820], "the one fast-ish push of the hook, eased (about 6 % a second), toward the jaws and the hen"),
  beats=[B("pulled", 1, "swap", "the heave: a NEW drawing latched on 'pulled' (2 f), his head and neck 220 px higher, Goldie clear of the water, dripping; her face goes from panic to relief", sets=[("lizard", "heave_up_34FL"), ("goldie", "hang_relief_wet")])],
  actors=[A("lizard", "surface_jaws_34FL"), A("goldie", "hang_flap_wet"), A("splash", "ring")],
  state=ST("old", "golden", flock=200, pile=0, garland="none", belly=0, letters="none", wet=["goldie"]),
  gag=G("G1", "irony: the rescue picture IS the predation picture", "a monitor lizard surfacing with a hen in his jaws while her face says 'saved'", "none", 1.9, "pulled", "the lizard's act (the hero who carries prey)", "Goldie: relief", True, "P", False, part="frame 0"),
  device="RUNNING THREAD: Goldie's golden ruff planted at frame 0 (the last chicken)", match="The rescue grip (by the back feathers) returns in 2, 19-21; Goldie's ruff in every shot she is in.",
  leave_out="Blood, teeth closing on flesh, any title or label; the far crowd must not be readable as more than a warm band.",
  clear="His head y 560-980; Goldie y 760-1120; the band y 1290-1440 holds river water and hyacinth only.",
  choreo="One latched heave swap with a small overshoot (comic double read, not a scare); the wings flap on twos; the water sheets fall on drawn paths.",
  lit="the low gold sun BEHIND him over the far bank (rim on his neck crest, the water sheets and Goldie's ruff), warm bounce from the water under his jaw",
  big_poses=["lizard surfacing with the hen in his jaws, three-quarter front-left, from the waterline", "lizard heaved up, the hen clear of the water", "Goldie hanging and flapping, wet", "Goldie hanging, relieved, wet"],
  drawings=["NEW RiverWorld layout (lizard_cast.RiverWorld, site 'old') with camera WATERLINE, light golden", "NEW lizard surfacing + heave (two drawings, wet)", "NEW Goldie hanging wet (flap + relief)", "NEW splash ring and water sheets"])

shot(id=2, cut="out of the river", section=0, batch="A", mood="lc_golden", hero=("lizard", .56), long_ok="the clause 'out of the river while hundreds of chickens' plus the crowd's head turn on 'hundreds' in one composition (2.43 s, one beat at 1.3 s)",
  cam="RESCUE_LOW: the low camera at the waterline on the bank; THE RESCUE POSE: the lizard high-walking out of the river toward the lens, chest-high, one front foot raised, water streaming off, chin up, Goldie dangling from his jaws; the bank behind him packed with hens",
  cam_key="rescue_low",
  idea="THE RESCUE POSE, the film's most important drawing (used four times, pixel-identical): the slow heroic exit with the prey in his jaws. Behind him the whole bank of hundreds of hens, at first pecking and milling; on 'hundreds' every head turns to him in the same frame.",
  place="P1 old bank (RESCUE_LOW, golden)", size="medium: his head and chest 600 px wide, the body behind him foreshortened into the water", angle="low (lens 20 cm over the wet sand)",
  view="lizard front three-quarter right, walking toward the lens; Goldie three-quarter front, hanging; the crowd three-quarter front",
  seen="From low on the wet sand at the waterline: the lizard comes out of the brown river toward us, three-quarter front right, chest lifted high off the ground in the 'high walk', the near front foot raised mid-stride with five curved claws, water streaming off his jaw, neck and chest, chin up, his eye bright; GOLDIE hangs from the side of his jaws by her back feathers, wings folded, feet dangling, golden ruff dripping, a relieved face. Behind him on the bank, rows of hens rising up the frame (8-12 big detailed hens in front, a dense speckled bank behind), at first heads down pecking; the turn drawing: every head up and turned to him, beaks open, Pearl in front with her wings half open.",
  reason="Low makes the hero's exit monumental for the length of a clause, so the double read sits there long enough to be seen; the crowd in the same frame gives 'hundreds' its staging without a cut. Four uses of one lens make the copy the joke later (19-21).",
  top="The bank of hens in rows (y 210-640), bamboo and the chicken house roof at the very top.",
  middle="His head x 470, y 720 (eye y 680); Goldie's face x 650, y 860; the raised foot x 330, y 1080.",
  bottom="His chest and the wet sand with his foot-prints and drips to y 1240; the river edge and its ripples under; the band holds wet sand and water.",
  eye="his raised chin and the hen, then the crowd turning", faces="lizard: chin-up hero, eyes half-proud; Goldie: relieved; crowd: pecking, then awed.",
  camera=C("pull", 1.04, 1.00, [540, 900], "slow pull back, about 2 % a second"),
  beats=[B("hundreds", 0, "swap", "every head in the crowd turns up to him in ONE frame (1 f latch, the crowd drawing 'awed'); Pearl's wings half open", sets=[("crowd", "awed_turned")])],
  actors=[A("lizard", "rescue_pose"), A("goldie", "hang_relief_wet"), A("crowd", "pecking_200")],
  state=ST("old", "golden", flock=200, pile=0, garland="none", belly=0, letters="none", wet=["goldie"]),
  gag=G("G1", "mock-heroic exit + crowd take", "a slow hero's exit from the river with a hen in his jaws; hundreds of hens look up in awe", "none", 2.4, "hundreds", "the lizard's hero act", "the crowd: awed", True, "P", False, part="the exit"),
  device="THE RESCUE POSE (one drawing, reused 19, 20, 21 pixel-identical)", match="RESCUE_LOW is the lens of 19, 20, 21 (rhyme); the crowd behind shrinks each time.",
  leave_out="Water deeper than his chest; any human or building; the hen's body in his mouth (held by feathers only).",
  clear="Head y 520-900; Goldie y 720-1060; raised foot y 1000-1180; the band y 1290-1440 holds wet sand and water.",
  choreo="The walk is on threes (slow-motion feel) with water sheets on drawn paths; the crowd turn is one latched frame; nothing new in the last 24 f.",
  lit="the gold sun BEHIND the bank and the crowd (rim on every hen and his back), his front in warm bounce from the sand",
  big_poses=["THE RESCUE POSE: the lizard high-walking out of the river toward the lens, one foot raised, hen in jaws (from RESCUE_LOW)", "the crowd pecking", "the crowd turned, awed"],
  drawings=["NEW camera RESCUE_LOW", "NEW THE RESCUE POSE drawing (lizard_cast drawing 'rescue_pose', frozen after this shot)", "NEW crowd of 200 pecking + awed-turned (two drawings)", "NEW Pearl in the front row, wings half open"])

shot(id=3, cut="watched", section=0, batch="A", mood="lc_golden", hero=("lizard", .58),
  cam="EYE_CLOSE: a tight profile close on the lizard's head while he walks, the hen in his jaws at the right edge, the crowd soft beyond; his eye has already slid sideways toward the crowd",
  cam_key="eye_close",
  idea="The second read, in close: while the crowd adores him, the hero's eye slides to them, and the corner of his mouth around the hen curls up a little more.",
  place="P1 old bank (EYE_CLOSE, golden)", size="close: head 620 px wide", angle="eye (his eye height)",
  view="lizard in profile facing right, eye turned toward the lens side", seen="Profile close of the lizard's head and the top of his neck, walking right, water still dripping off the jaw; the amber eye under the heavy brow is turned sideways toward the lens and the crowd (eyes first); Goldie's dangling feet and tail feathers at the right edge in his jaws; beyond him, soft and warm, the front row of the crowd looking up. The curl drawing: the jaw line around the hen lifted at its corner by a few pixels, the eye narrowing slightly.",
  reason="Profile is for an act at the mouth; the close lets a few pixels of mouth curl read as a plan. The viewer learns before the flock does.",
  top="The front row of hens soft and warm (y 210-560).", middle="His eye x 420, y 720; the mouth corner x 640, y 860.", bottom="His throat and neck in warm shade to y 1240; the band holds his dark neck scales.",
  eye="the eye sliding, then the mouth corner", faces="lizard: sly; crowd: adoring.",
  camera=C("push", 1.00, 1.03, [520, 760], "slow push to the eye"),
  beats=[B("watched", 33, "swap", "the mouth corner around the hen curls up a few pixels more and the eye narrows (latched swap, small overshoot)", sets=[("lizard", "profile_curl")])],
  actors=[A("lizard", "profile_eye_side"), A("goldie", "hang_feet_edge"), A("crowd", "front_row_soft")],
  state=ST("old", "golden", flock=200, pile=0, garland="none", belly=0, letters="none", wet=["goldie"]),
  gag=G("G1", "the second read (the eye slide)", "the hero's eye slides to the adoring crowd; his mouth corner curls", "none", 1.1, "watched", "the lizard", "lizard: sly", True, "P", False, part="the eye slide (lands on the cut at 'watched')"),
  device="none", match="This sly profile is the PRIVATE face's first trace; the full PRIVATE face comes in 10.",
  leave_out="A wink, a grin with teeth, anything cartoon-evil.", clear="Eye y 640-800; mouth y 800-920; the band holds his dark neck only (luma under 90).",
  choreo="Eyes lead by 3 f at the cut (already slid), the curl a latched swap; breathing 2 px.",
  lit="the gold sun BEHIND him (a bright rim along the head crest and the brow), cool reflected water light from below on the jaw",
  big_poses=["lizard head in profile, eye slid sideways", "the mouth-curl drawing"], drawings=["NEW camera EYE_CLOSE", "NEW lizard profile head close (eye side + curl)"])

shot(id=4, cut="He set it down", section=0, batch="B", mood="lc_golden", hero=("lizard", .50), long_ok="one clause with two beats (the set-down on 'safely' and the feather on 'them'), 2.30 s",
  cam="SETDOWN: three-quarter high over the bank, the lizard chest-high entering from the left, setting Goldie on her feet on the sand in front of the first row of hens",
  cam_key="setdown_high",
  idea="He sets her down 'safely' and she fluffs up adoring him; one small golden feather is stuck on his lip, and his tongue flicks it in (the first feather he takes is hers).",
  place="P1 old bank (SETDOWN, golden)", size="medium: his head and chest 540 px wide; Goldie 280 px", angle="high (lens 1.6 m, looking down 30 degrees)",
  view="lizard three-quarter front-right lowering his head; Goldie three-quarter front, then turned up to him",
  seen="From a little above: the lizard's head and chest at the left, three-quarter front-right, neck lowered, jaws opening; GOLDIE drops out onto her feet on the pale sand (new drawing: standing, feathers puffed wide, drops flying off, the ruff springing up), staring up at him; behind her the first row of hens, big and detailed, crowding in. The feather drawing: one small golden feather stuck to his lower lip; then the long forked tongue flicks out and back with it (3 drawings on twos).",
  reason="High makes the hen small and the hero kind; the set-down is a gift to the crowd. The feather on his lip is the plant for the pile (her colour is the last there).",
  top="The first rows of hens crowding in (y 210-560).", middle="His head x 330, y 700; Goldie x 620, y 960; the lip feather x 420, y 790.",
  bottom="Wet sand with drips and his front feet to y 1240; the band holds the sand in his shadow.",
  eye="Goldie landing, then his lip and the feather", faces="Goldie: adoring; lizard: kind (PUBLIC); hens: awed.",
  camera=C("push", 1.00, 1.04, [500, 820], "slow push"),
  beats=[B("safely", 1, "swap", "Goldie plops out onto her feet (latched), fluffs and stares up adoring; drops fly off", sets=[("goldie", "stand_fluff_adore"), ("lizard", "setdown_jaws_open")]),
         B("them", 2, "swap", "the stuck golden feather on his lip; the tongue flicks it in (3 drawings on twos, then the lip clean)", sets=[("lizard", "tongue_flick_feather")])],
  actors=[A("lizard", "setdown_hold_34FR_high"), A("goldie", "hang_relief_wet"), A("crowd", "front_rows_awed")],
  state=ST("old", "golden", flock=200, pile=0, garland="none", belly=0, letters="none", wet=["goldie"]),
  gag=G("G2", "plant: the first feather he swallows is hers", "a tiny golden feather on the hero's lip, tongued in while she adores him", "none", 1.2, "them", "the lizard", "Goldie: adoring (she does not see)", False, "P", False, part="set-down"),
  device="PLANT: Goldie's golden feather (paid off on the pile, 30)", match="Goldie's ruff and size as in 1-2; the crowd rows as in 2.",
  leave_out="Blood; hands of any kind (animals only).", clear="Head y 560-860; Goldie y 820-1110; the band y 1290-1440 holds sand in his shadow.",
  choreo="The set-down is a latched swap; the tongue flick on twos (out, fork spread, in); hold 30 f after.",
  lit="the gold sun BEHIND the crowd (rims on the hens and on his neck crest), warm sand bounce on Goldie",
  big_poses=["lizard lowering his head to set the hen down, from high", "Goldie standing, puffed up, adoring (wet, from high)", "tongue flick with the feather"],
  drawings=["NEW camera SETDOWN", "NEW lizard set-down pose + jaws open + tongue flick (3)", "NEW Goldie standing fluffed (wet -> drops flying)", "NEW the golden lip feather"])

shot(id=5, cut="and the chickens", section=0, batch="B", mood="lc_golden", hero=("lizard", .55),
  cam="SURF_LOW: a low wide-ish view across the bank: the flock rushes in and lifts the lizard; on 'called' he rides on the backs of dozens of hens like a crowd surf",
  cam_key="surf_low",
  idea="The flock hoists its own predator: he rides spread-eagled on a carpet of his future meals, PUBLIC face, chin up, eyes half shut in bliss.",
  place="P1 old bank (SURF_LOW, golden)", size="medium-wide: the lizard 600 px long across the middle, the hens under him 120-200 px each", angle="low (lens at hen height)",
  view="lizard side-on to three-quarter, belly flat on the flock; hens three-quarter front, heads up",
  seen="Low at hen height: the flock rushes from the right and left (first drawing: hens converging, wings up); the surf drawing: the lizard lifted flat on the backs of dozens of hens, legs splayed out to the sides, tail trailing, belly on their backs, chin up, eyes half shut, PUBLIC smile; under him a moving carpet of hens' backs, combs and beaks up, Rusty pecking even here; Pearl in front cheering with her wings open.",
  reason="Low under the crowd turns the hoist into a parade float; the flat lizard on many small bodies is a new silhouette that reads at 270x480.",
  top="The sky gold behind and the tip of the chicken-house roof (y 210-500).", middle="The lizard on the flock across y 640-900; his face x 640, y 700.",
  bottom="The carpet of hens' backs and heads to y 1220; their feet and the ground in shade below; the band holds hens' shaded backs.",
  eye="his blissful face, then the carpet of hens under him", faces="lizard: bliss (PUBLIC, eyes half shut); hens: cheering; Pearl: loudest.",
  camera=C("pull", 1.04, 1.00, [540, 820], "slow pull back"),
  beats=[B("called", 1, "swap", "the hoist: the lizard lifted flat onto the backs of dozens of hens (latched swap to the crowd-surf drawing)", sets=[("lizard", "crowd_surf"), ("crowd", "hoist")])],
  actors=[A("lizard", "lifted_start"), A("crowd", "rush_in"), A("pearl", "cheer")],
  state=ST("old", "golden", flock=200, pile=0, garland="none", belly=0, letters="none"),
  gag=G("G2", "mock-solemn honour: the crowd surf", "the predator rides on a carpet of his future meals", "none", 1.3, "called", "the lizard and the flock's blindness", "lizard: bliss", True, "P", False, part="the hoist"),
  device="none", match="Pearl's flopped comb as in 2; the crowd palette as in 2.",
  leave_out="Any human gesture; hens with hands; the lizard upright.", clear="The lizard y 600-920; hens' heads y 760-1180; the band holds shaded hen backs (no faces).",
  choreo="The hoist is one latched swap with a small comic overshoot, then the carpet bobs on twos.",
  lit="the gold sun BEHIND the crowd (rims), warm bounce on his throat",
  big_poses=["the flock rushing in", "THE CROWD SURF: lizard flat on dozens of hens, from low"], drawings=["NEW camera SURF_LOW", "NEW lizard crowd-surf drawing", "NEW crowd rushing + hoist carpet (2)", "NEW Pearl cheering"])

shot(id=6, cut="hero", section=0, batch="B", mood="lc_rock_shade", hero=("lizard", .45), letters_ok="HERO scratched in the mud (lead: the one readable world text, acted)",
  cam="HERO_MUD: low over the mud in front of THE ROCK (its front, flock side), the scratched HERO big across the middle, the lizard set down on top of the rock being crowned; the sun BEHIND the rock so the mud in front lies in the rock's cool shadow",
  cam_key="hero_mud",
  idea="The honour in chicken scratch: HERO scratched in the mud at the foot of the rock, Pearl finishing the last O with one foot; the daisy chain she dropped lands round his neck on 'hero', and he lifts his chin in bliss.",
  place="P1 old bank (HERO_MUD: THE ROCK's FRONT, golden but in the rock's shade)", size="medium: the lizard's head and chest 480 px on the rock top; HERO 800 px wide", angle="low (lens 30 cm over the mud)",
  view="lizard front three-quarter left on the rock, chin up; Pearl three-quarter front at the O",
  seen="Low over the trampled mud: HERO scratched in thick wobbly chicken-scratch strokes (60 px+ wide, wet dark grooves with lit edges) across the middle; behind it THE ROCK's flat grey front, daisies laid along its top edge; on the rock top the lizard, chest-up, front three-quarter left, the fresh DAISY CHAIN landing round his neck (4 f settle) as the shot opens; PEARL at the right, white and plump, one scaly foot raised scratching the final O, her flopped comb, looking up at him; a few hens at the left edge watching. The bliss drawing: chin higher, eyes closed, a slow smug smile.",
  reason="Low over the letters makes the honour monumental and puts the readable word above the caption band; the rock's shade keeps the band cool and dark for the red HERO (lead). This is the FRONT of the rock, the side every hen sees (the back with the pile is R_CAM).",
  top="The lizard on the rock, the warm sky and bamboo behind him (y 210-700).", middle="HERO across y 900-1120 (x 140-940); Pearl x 860, y 980.",
  bottom="The mud in the rock's COOL DARK shadow, hen footprints, to the bottom; the band y 1290-1440 holds dark shaded mud.",
  eye="HERO, then the garland on his neck, then his face", faces="lizard: smug bliss; Pearl: devoted; hens: proud.",
  camera=C("push", 1.00, 1.03, [540, 760], "slow push toward the rock"),
  beats=[B("hero", 44, "swap", "he lifts his chin and closes his eyes in bliss (latched swap)", sets=[("lizard", "rock_crowned_bliss")])],
  actors=[A("lizard", "rock_crowned"), A("pearl", "scratch_O"), A("rock", "front_letters_fresh")],
  state=ST("old", "golden_shade", flock=200, pile=0, garland="fresh", belly=0, letters="fresh"),
  gag=G("G2", "mock honour: HERO in chicken scratch, the daisy crown", "the honour scratched in the mud by the hens he will eat; the daisy chain crowns him", "HERO (in-world, scratched)", 1.4, "hero", "the lizard and the flock's blindness", "Pearl: devoted", True, "P", False, part="the crown"),
  device="RUNNING DEVICE R0 (plant): THE ROCK's FRONT: HERO + daisies; the garland 'fresh'", match="HERO and the daisies fade in 22-23 (R_CAM sees only the back); the garland wilts 13-30, dead 31-34, a new one 44 on.",
  leave_out="Any other text; HERO in the caption band; a warm sunset field under the band.",
  clear="Lizard y 260-700; HERO y 900-1120; Pearl y 880-1100; the band y 1290-1440 holds COOL DARK shaded mud behind the red HERO (luma under 90, r - b <= 10).",
  choreo="The garland settles 4 f from the cut (motion inside the landing drawing), the bliss a latched swap at 600; breathing.",
  lit="the gold sun BEHIND the rock (a hot rim on the lizard and the daisies), the front of the rock and the mud in its cool shadow with sky-blue bounce",
  big_poses=["lizard on the rock top, chest-up, garland landing, front three-quarter left from low", "lizard chin up, eyes closed (bliss)", "Pearl scratching the O"],
  drawings=["NEW camera HERO_MUD (the rock's FRONT)", "NEW THE ROCK front with HERO (fresh) and daisies", "NEW the daisy chain (fresh) on his neck", "NEW lizard rock-top crowned + bliss (2)", "NEW Pearl scratching"])

# --- 7-10 the first night -----------------------------------------------------------------------------------------------------------
shot(id=7, cut="That night", section=1, batch="B", mood="lc_night", hero=("goldie", .40),
  cam="LOG_SIDE: eye level along the roost log at night, the hens settling in a row toward the lens, Goldie nearest; on 'saw' every head lifts toward the rock off frame left",
  cam_key="log_side",
  idea="Night: the flock settles on the roost log, and on 'saw' they all look up toward the rock with sleepy, adoring eyes.",
  place="P1 old bank (LOG_SIDE, night)", size="close: Goldie chest-up (for a bird) 430 px; the row receding", angle="eye (hen height)",
  view="hens three-quarter front-left in a row receding right; Goldie nearest", seen="Eye level along the fallen log: a row of hens perched shoulder to shoulder receding into depth, Goldie nearest at the lower left, then Pearl and Dot leaning together, Rusty; soft night eyes (heavy lids, no catchlight), feathers fluffed; the look-up drawing: every head lifted and turned left toward the rock off frame, eyes softly adoring.",
  reason="Eye level at the hens' height puts us among the flock: what they see is what they trust. The row receding is the counter that will empty.",
  top="Moonlit sky and bamboo tips (y 210-520).", middle="Goldie's head x 330, y 720; the row of heads y 640-760 into depth.", bottom="The log and the hens' fluffed bodies to y 1240, the dark ground below; the band holds dark log bark.",
  eye="Goldie, then the row's heads turning", faces="hens: sleepy, then adoring.",
  camera=C("pull", 1.03, 1.00, [500, 760], "slow pull"),
  beats=[B("saw", 2, "swap", "every head lifts and turns left toward the rock (latched, one frame)", sets=[("flock", "log_row_look_left")])],
  actors=[A("goldie", "roost_34FL"), A("flock", "log_row_settle")],
  state=ST("old", "night", flock=200, pile=0, garland="fresh", belly=0, letters="fresh"),
  gag=NOGAG("none, straight", "the set-up of the first night (meme plan R1: straight)"), device="the roost log row = the counter that empties (11, 17, 22-24)",
  match="The log row returns in 9, 11, 14, 22-24.", leave_out="The lizard (he is off frame, seen in 8).", clear="Heads y 620-800; bodies y 760-1220; the band holds dark log bark and ground.",
  choreo="One latched look-up for all; breathing and slow blinks before it.", lit="the moon BEHIND the row (silver rims on combs and backs), cool blue fill",
  big_poses=["the hens roosting in a row, eye level", "the row looking up-left"], drawings=["NEW camera LOG_SIDE (night)", "NEW Goldie roosting (dry)", "NEW roost row settle + look-left (2)"])

shot(id=8, cut="sitting on a rock", section=1, batch="A", mood="lc_night", hero=("lizard", .46),
  cam=RCAM + "; first night: the hollow EMPTY and clean", cam_key="r_cam",
  idea="R_CAM established: the lizard settles on the rock beside them, PUBLIC pose, the flock on the log facing him with adoring eyes; on our side, at the rock's foot, the hollow is empty and clean.",
  place="P1 old bank (R_CAM, night)", size="medium: the lizard's head and chest 500 px on the rock; the log row behind", angle="low (lens just above the river's edge)",
  view="lizard three-quarter back with his head turned to profile toward the flock; hens front, facing the rock and the lens",
  seen=RCAM + ". First night: on 'rock' his settle drawing: belly down flat on the warm stone, chin up, PUBLIC face in profile, the fresh daisy chain round his neck; the hollow on our side is bare sand and one pale pebble.",
  reason="The back of the rock is the honest side: every later visit adds evidence here, and the flock never comes round. Low from the river makes the rock his throne and keeps the hollow in view.",
  top="The roost log with the row of hens facing us, the chicken house on stilts and the moon behind (y 210-640).", middle="His head in profile x 560, y 700; the rock y 740-1230.",
  bottom="The empty hollow at the rock's foot (front-left, above y 1230); the river edge and reeds below; the band holds dark wet stones.",
  eye="his profile, then the row of adoring hens, then the empty hollow", faces="lizard: kind (PUBLIC); hens: adoring, sleepy.",
  camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (R_CAM): life from breathing, reed sway, river ripples"),
  beats=[B("rock", -1, "swap", "he settles flat on the rock (latched swap: belly down, chin up)", sets=[("lizard", "rock_sit_public")])],
  actors=[A("lizard", "rock_climb_top"), A("flock", "log_row_facing"), A("rock", "back_pile0")],
  state=ST("old", "night", flock=200, pile=0, garland="fresh", belly=0, letters="fresh"),
  gag=NOGAG("none, straight", "R1: the establishing visit (meme plan)"), device="RUNNING DEVICE R1: R_CAM established, the hollow empty",
  match="R_CAM returns locked in 12, 13, 22, 23; the rock-sit drawing rhymes with 33 and 46.", leave_out="Feathers in the hollow (none yet); the HERO letters (on the far side).",
  clear="Head y 600-800; rock y 740-1230; the hollow y 1080-1230; the band y 1290-1440 holds dark wet stones and the river edge.",
  choreo="Locked camera; one settle swap; breathing; reeds and ripples on loops.", lit="the full moon BEHIND the roost log (silver rim on the lizard's spine and the rock's top edge), blue fill from the sky",
  big_poses=["lizard climbing onto the rock, three-quarter back", "lizard settled on the rock, PUBLIC, head in profile (rock_sit_public)", "the log row facing the lens"],
  drawings=["NEW camera R_CAM (the rock's BACK) + light state night", "NEW THE ROCK back with the hollow (pile 0)", "NEW lizard rock climb + rock_sit_public (2)", "NEW log row facing the lens (night)"])

shot(id=9, cut="He's watching", section=1, batch="B", mood="lc_night", hero=("pearl+dot", .48), hero_ok="the two hens together are the face (each about 24 %); the lizard is the small figure on the rock beyond",
  cam="LOG_OTS: over the shoulders of Pearl and Dot on the log (their cheeks, eyes and combs in three-quarter), up at the lizard on the rock in moonlight beyond",
  cam_key="log_ots",
  idea="'He's watching over us': the two hens lean on each other, adoring, eyes closing; the guardian on the rock beyond is backlit by the moon.",
  place="P1 old bank (LOG_OTS, night)", size="close: two hens' heads 260 px each in the lower half; the lizard 220 px beyond", angle="low (from the log up to the rock)",
  view="Pearl and Dot three-quarter back-right with cheeks and eyes showing; the lizard three-quarter front on the rock",
  seen="From just behind the log: PEARL (white, flopped comb) and DOT (barred, crooked comb over one eye) in the lower foreground, three-quarter from behind with their cheeks, an eye each and their combs clearly in view, leaning their heads together, eyes heavy and adoring; beyond them, up the frame, THE ROCK's front with the daisies and on top the lizard in his PUBLIC pose, moon behind him.",
  reason="Over the shoulder is the eyeline of trust: we see him as they do, the kind silhouette on a moonlit throne.",
  top="The lizard on the rock against the moon (y 260-640).", middle="Pearl's eye x 380, y 900; Dot's eye x 600, y 940.",
  bottom="Their fluffed backs and the log to y 1240; the band holds dark log and feathers in shade.",
  eye="the two hens' closing eyes, then him", faces="Pearl, Dot: adoring, eyes closing; lizard: kind.",
  camera=C("push", 1.00, 1.03, [520, 700], "slow push toward the rock"), actors=[A("pearl", "roost_ots_lean"), A("dot", "roost_ots_lean"), A("lizard", "rock_sit_public_far")],
  state=ST("old", "night", flock=200, pile=0, garland="fresh", belly=0, letters="fresh"),
  gag=G("G3", "set-up: the adoring eyeline", "two hens lean together, adoring the guardian above them", "none", 0.9, "watching", "the flock's blindness", "Pearl, Dot: adoring", False, "P", False, part="set-up"),
  device="none", match="Pearl and Dot as in 7; the rock front and daisies as in 6.", leave_out="Blank backs of heads (cheeks and eyes always in view).",
  clear="Hens' heads y 780-1060; the band holds their shaded backs and the log (no faces).", choreo="Breathing; a slow eye-close on twos.",
  lit="the moon BEHIND the lizard (his rim), silver rims on the hens' combs", big_poses=["Pearl and Dot leaning together, three-quarter back with cheeks", "the lizard on the rock seen from the log"],
  drawings=["NEW camera LOG_OTS", "NEW Pearl + Dot roosting, leaning (three-quarter back with cheek and eye)", "REUSE lizard rock_sit_public (seen far, front side)"])

shot(id=10, cut="us", section=1, batch="A", mood="lc_night", hero=("lizard", .55),
  cam="ROCK_CLOSE: a close three-quarter of the lizard's head and chest on the rock in moonlight, garland on; Dot's sleepy head in the lower left corner",
  cam_key="rock_close",
  idea="'they said': as they praise him, his PRIVATE face slides on and the long forked tongue tastes the air toward the log; Dot opens one eye, and in one frame he is the kind hero again.",
  place="P1 old bank (ROCK_CLOSE, night)", size="close: head and chest 590 px", angle="slightly low",
  view="lizard three-quarter front-left; Dot three-quarter front in the corner", seen="Close on the lizard on the rock top, three-quarter front-left, the fresh garland round his neck, PUBLIC face at the cut; the PRIVATE drawing: head dropped level, lids to slits, the long pink-violet forked tongue sliding out toward the log (out to 40 %+ of the frame width, thick ink edge, rim lit); DOT's head in the lower left corner (crooked comb, eyes shut), her one-eye-open drawing; his snap-back drawing: PUBLIC again, tongue gone.",
  reason="Close and slightly low makes the face change the whole event. Dot in the corner is the reactor who almost sees.",
  top="The moon-lit sky and bamboo (y 210-460).", middle="His eye x 520, y 640; the tongue across x 300-760 at y 760.", bottom="His chest and the garland, the rock top, Dot's head (x 200, y 1080); the band holds dark rock.",
  eye="his face change, the tongue, Dot's opening eye", faces="lizard: PUBLIC -> PRIVATE -> PUBLIC; Dot: asleep -> one eye open.",
  camera=C("pull", 1.03, 1.00, [540, 720], "slow pull"),
  beats=[B("said", 2, "swap", "PRIVATE face latched; the tongue slides out toward the log (3 drawings on twos: out, fork wide, slow flick)", sets=[("lizard", "private_tongue_out")]),
         B("said", 40, "swap", "Dot opens one eye (6 f slow blink) and in that frame he is PUBLIC again, tongue gone (1 f latch: the joke is the snap)", sets=[("dot", "one_eye_open"), ("lizard", "public_snap")])],
  actors=[A("lizard", "rock_close_public"), A("dot", "corner_asleep")],
  state=ST("old", "night", flock=200, pile=0, garland="fresh", belly=0, letters="fresh"),
  gag=G("G3", "caught out: the tongue toward the sleepers, then the snap back", "the guardian tastes the air toward the sleeping hens, then snaps back to the kind face when one eye opens", "none", 1.6, "said", "the lizard", "Dot: one sleepy eye", True, "P", False, part="the tongue and the snap"),
  device="none", match="The PUBLIC and PRIVATE faces are the two drawings of 28 and 55.", leave_out="Teeth, drool, glowing eyes (no 'night hunter' look: lead).",
  clear="Head y 520-820; tongue y 720-820; Dot y 1000-1200; the band holds dark rock and his shaded chest.",
  choreo="Tongue on twos; the snap is a 1 f latch; Dot's blink 6 f; hold 20 f after.", lit="the moon BEHIND him (a silver rim on the brow and throat), cool blue fill, the tongue's own pink rim",
  big_poses=["lizard close, PUBLIC", "lizard close, PRIVATE, tongue out (3)", "Dot one eye open"], drawings=["NEW camera ROCK_CLOSE", "NEW lizard close PUBLIC + PRIVATE + tongue (3) + snap", "NEW Dot corner asleep + one eye (2)"])

# --- 11-15 missing, the takes, the frog ---------------------------------------------------------------------------------------------
shot(id=11, cut="By morning", section=2, batch="B", mood="lc_dawn", hero=("dot", .38),
  cam="LOG_HIGH: high over the roost log at grey-blue dawn, the row of waking hens seen from above at an angle; one gap in the row",
  cam_key="log_high",
  idea="By morning: the row wakes, and where Pearl slept there is a gap; on 'one' Dot turns her head to the empty place beside her.",
  place="P1 old bank (LOG_HIGH, dawn)", size="medium: Dot 410 px; the row diagonal through the frame", angle="high (lens 2 m, looking down 40 degrees)",
  view="hens three-quarter front from above; Dot turning her head to the gap", seen="From above at an angle: the roost log runs diagonally up the frame, the hens waking in a row, stretching wings and shaking; one clear GAP where Pearl slept (a pressed hollow in the moss on the log, one tiny white down tuft); DOT beside the gap, the turn drawing: her head turned to the empty place, crooked comb, eyes round.",
  reason="High shows the row as a pattern so one missing piece reads at once; it is the plan seen from above, and the hens are small in it.",
  top="The log running up toward the chicken house (y 210-600).", middle="Dot x 560, y 820; the gap x 420, y 720.", bottom="The log and the bare ground to y 1240; the band holds cold grey ground.",
  eye="the gap, then Dot's turned head", faces="Dot: worried; the others: sleepy, unaware.",
  camera=C("push", 1.00, 1.04, [500, 760], "slow push to the gap"),
  beats=[B("one", 2, "swap", "Dot turns her head to the empty place beside her (latched; eyes lead 3 f)", sets=[("dot", "turn_to_gap")])],
  actors=[A("dot", "wake_34F_high"), A("flock", "log_row_wake_gap")],
  state=ST("old", "dawn", flock=199, pile=1, garland="fresh", belly=1, letters="fresh"),
  gag=NOGAG("none, cold", "R2: the first loss is played straight (meme plan)"), device="the counter: the first gap in the row",
  match="The row of 7 with one gap; the white down tuft is Pearl's colour (her feather in 12).", leave_out="Pearl herself; any sign of how.",
  clear="Dot y 700-960; the log y 500-1200; the band holds cold grey ground.", choreo="Quiet: eased 12 f, no overshoot.",
  lit="the pale dawn sky BEHIND the chicken house (cold rims), no warm light", big_poses=["the row waking from high, with a gap", "Dot turning to the gap"],
  drawings=["NEW camera LOG_HIGH (dawn)", "NEW roost row waking with one gap (from high)", "NEW Dot wake + turn (2)"])

shot(id=12, cut="missing", section=2, batch="A", mood="lc_dawn", hero=("lizard", .44),
  cam=RCAM + "; dawn: ONE white feather in the hollow on our side", cam_key="r_cam",
  idea="R_CAM at dawn: the lizard basks with his eyes shut, his belly a little rounder; in the hollow on our side, ONE white feather. It rocks once in the breeze and settles. Nobody on the log looks at it.",
  place="P1 old bank (R_CAM, dawn)", size="medium: as 8", angle="low (R_CAM)",
  view="as 8: lizard three-quarter back, head in profile, eyes shut", seen=RCAM + ". Dawn: the lizard flat on the rock, eyes shut, belly slightly rounder (belly 1), the garland fresh; on the log behind, the row of hens with ONE gap, all looking at him; in the hollow on our side ONE WHITE FEATHER (Pearl's), 90 px long, thick ink edge, bright cold rim, lying on the bare sand.",
  reason="The same locked lens as the first night makes the change the only thing that moves: a feather where there was none. The red MISSING sits on the cold dawn-blue river edge.",
  top="The log row with its gap, the chicken house, the pale sky (y 210-640).", middle="His head x 560, y 700; the rock y 740-1230.",
  bottom="THE WHITE FEATHER in the hollow (x 330, y 1150); the river edge in cool blue shade below; the band y 1290-1440 holds COOL blue-grey wet stones and water.",
  eye="the white feather, then his shut eyes", faces="lizard: content, eyes shut; hens: looking at him, not at us.",
  camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (R_CAM)"),
  beats=[B("missing", 24, "move", "the feather rocks once in the breeze and settles (a drawn rock, 20 f, no pop)")],
  actors=[A("lizard", "rock_bask_eyes_shut"), A("flock", "log_row_facing_gap"), A("rock", "back_pile1")],
  state=ST("old", "dawn", flock=199, pile=1, garland="fresh", belly=1, letters="fresh"),
  gag=NOGAG("none, cold", "R2: the cold plant (meme plan; the lead's beat after 'missing.')"), device="RUNNING DEVICE R2: the first feather on the pile (white)",
  match="R_CAM as 8; the pile only grows (state.pile).", leave_out="Any hen looking at the feather; blood.",
  clear="Feather y 1110-1200; rock y 740-1230; the band y 1290-1440 holds COOL DARK blue-grey stones and river water behind the red MISSING (luma under 90, r - b <= 10).",
  choreo="Locked; the feather's rock is the only move besides breathing and ripples. Hold through the 1.1 s beat.", lit="the pale dawn BEHIND the log (cold rims), no sun yet, blue bounce from the river",
  big_poses=["lizard basking eyes shut on the rock, belly 1"], drawings=["NEW lizard rock_bask_eyes_shut (belly 1)", "NEW pile stage 1 (one white feather)", "NEW R_CAM light state dawn"])

shot(id=13, cut="Every night", section=2, batch="A", mood="lc_night_cold", hero=("lizard", .44),
  cam=RCAM + "; night, the moon low BEHIND the rock: the lizard a rim-lit silhouette", cam_key="r_cam", rhyme_ok="the same locked lens a visit later: 'every night' is the same picture at night (R3)",
  idea="'Every night': the same lens, the moon behind the rock; the lizard, rim-lit, lowers his head off the far side of the rock toward the sleeping log, slow and level.",
  place="P1 old bank (R_CAM, night)", size="medium: as 8", angle="low (R_CAM)",
  view="as 8, his head lowering toward the far side", seen=RCAM + ". Night, the moon low behind: the lizard a dark shape with a silver rim along his spine, his head turned in profile; the lower drawing: neck stretched down off the far side of the rock toward the log, head level (PRIVATE), the row of sleeping hens beyond with heads tucked; in the hollow on our side the white feather.",
  reason="The locked lens says 'again'. Rim light keeps a dark animal readable on a phone (crow lesson) without making it a horror sting.",
  top="The sleeping row and the moon (y 210-640).", middle="His profile x 600, y 720 -> lowered x 640, y 820.", bottom="The hollow with one white feather; the band holds dark wet stones in blue night.",
  eye="his lowering head, then the sleeping row", faces="lizard: PRIVATE, level; hens: asleep.",
  camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (R_CAM)"),
  beats=[B("lizard", 0, "swap", "he lowers his head off the far side of the rock toward the log (one latched drawing, slow, level, no overshoot)", sets=[("lizard", "rock_lower_far")])],
  actors=[A("lizard", "rock_sit_private"), A("flock", "log_row_asleep"), A("rock", "back_pile1")],
  state=ST("old", "night", flock=199, pile=1, garland="wilting", belly=1, letters="fresh"),
  gag=NOGAG(QN, "the takes are cold"), device="R3: the take (1 of 2 shots)", match="R_CAM as 8 and 12.", leave_out="A snarl, glowing eyes.",
  clear="As 8: head y 640-880, rock y 740-1230; the band holds dark wet stones (night).", choreo="Quiet: one slow latched swap, no overshoot.",
  lit="the low moon BEHIND the rock (a silver rim on his spine), deep blue shade, night mean >= 30", big_poses=["lizard on the rock, PRIVATE, head lowered off the far side"],
  drawings=["NEW lizard rock_sit_private + lower_far (2)", "NEW R_CAM light state night_cold (moon low behind the rock)", "NEW the log row asleep (heads tucked)"])

shot(id=14, cut="took one", section=2, batch="B", mood="lc_night_cold", hero=("hen", .40), hero_ok="the speckled hen at the end of the log is the face (40 %); the lizard is only his snout entering",
  cam="LOG_END: low at the end of the roost log at night, a speckled hen asleep big in the foreground; the lizard's long dark snout entering from the dark at the frame's right edge behind her",
  cam_key="log_end",
  idea="'took one': cold and plain. A speckled hen asleep at the end of the row; the long snout has slid in from the dark beside her. On the beat the place is empty, and one speckled feather turns in the air where she was.",
  place="P1 old bank (LOG_END, night)", size="close: the hen 430 px; the snout 380 px", angle="eye (the sleeping hen's height on the log)",
  view="hen three-quarter front, asleep; the snout in profile from the right", seen="Low at the end of the log: a SPECKLED HEN asleep, head tucked half under a wing (one closed eye showing), big at the left; from the dark at the right edge the lizard's long narrow snout and nostrils, in profile, rim-lit silver, an inch from her; the empty drawing: the log end bare, a dent in the moss, ONE speckled feather turning in the air (on a drawn path down).",
  reason="The take is told by absence (lead: the kill is shown only on 'ate'): the snout says who, the empty log and the feather say what. Low and close keeps it cold and plain.",
  top="Dark bamboo and a few stars (y 210-520).", middle="The hen x 380, y 860; the snout tip x 700, y 830.", bottom="The log bark to y 1240; the band holds dark log and ground.",
  eye="the hen, the snout, then the empty place and the feather", faces="hen: peaceful sleep (one face, one beat).",
  camera=C("locked", 1.00, 1.00, [540, 900], "LOCKED (a held breath)"),
  beats=[B("took", 17, "swap", "the hen and the snout are gone (latched cut-in to the empty drawing); one speckled feather turns down through the air on a drawn path", sets=[("hen", "gone"), ("snout", "gone")])],
  actors=[A("hen", "speckled_asleep"), A("snout", "snout_profile_edge")],
  state=ST("old", "night", flock=199, pile=1, garland="wilting", belly=1, letters="fresh"),
  gag=NOGAG(QN, "the take is cold"), device="R3: the take (2 of 2)", match="The speckled feather is the pile's second colour (22).",
  leave_out="The jaws closing, blood (the kill is shown once: 29).", clear="Hen y 720-1020; snout y 780-880; the band holds dark log.",
  choreo="Quiet: one latched swap; the feather falls on a drawn path (frame by frame).", lit="the moon BEHIND the log (silver rims on the hen and the snout), blue fill",
  big_poses=["speckled hen asleep, low, close", "the snout entering in profile", "the empty log end with a falling feather"],
  drawings=["NEW camera LOG_END", "NEW speckled hen asleep", "NEW lizard snout in profile (edge entrance)", "NEW empty log end + falling feather path"])

shot(id=15, cut="and no one", section=2, batch="B", mood="lc_dawn", hero=("flock", .52), hero_ok="the glaring flock is the face (hens 160-260 px each); the frog 7 %+; the lizard soft behind",
  cam="FROG_EDGE: low at the river's edge at dawn: the flock (visibly fewer) gathered at the water's edge; on 'blamed' every head swings to glare at a small frog on a lily pad; behind them, on the rock, the lizard basks",
  cam_key="frog_edge",
  idea="Misplaced blame: the flock does look for a culprit, the smallest and most innocent one in sight. A frog on a lily pad holds still under two hundred glares, then sinks slowly, eyes last. Behind them the lizard basks, belly rounder, and sweeps his tail once.",
  place="P1 old bank (FROG_EDGE, dawn)", size="medium-wide: hens 160-260 px, the frog 110 px, the lizard 300 px behind", angle="low (frog height, from the water)",
  view="hens three-quarter front, heads lowered at the frog; the frog front; the lizard side-on, eyes shut",
  seen="Low from the water by the lily pad: the FROG (bright pond green, big round eyes) on a lily pad in the near foreground; the flock (fewer, gaps between them) at the edge above, heads low, searching; the glare drawing: every head swung to the frog in one frame, eyes narrowed, feathers puffed, two hens leaning out; Dot and Rusty at the front; behind them, on THE ROCK, the lizard flat with his eyes shut, garland wilting, belly rounder; the frog's sink drawings: eyes round, then lower, eyes last above the water.",
  reason="Low at the frog's height makes the flock a looming jury and the frog tiny; the real culprit sits in plain sight behind them, which is the joke and the point.",
  top="The lizard on the rock behind, soft (y 260-560).", middle="The flock's heads y 640-900; Dot x 420, y 720.", bottom="The frog x 560, y 1120 on its pad; the water to the bottom; the band holds the cool river.",
  eye="the glares, then the frog, then the basking lizard", faces="hens: accusing; frog: round-eyed; lizard: content.",
  camera=C("push", 1.00, 1.03, [540, 900], "slow push"),
  beats=[B("blamed", -2, "swap", "every head swings to glare at the frog in ONE frame (latched); the frog's eyes go round", sets=[("flock", "glare_frog"), ("frog", "eyes_round")]),
         B("him", 6, "swap", "the frog sinks straight down, slowly, eyes last (24 f on a drawn path); the lizard behind gives one lazy tail sweep", sets=[("frog", "sink"), ("lizard", "bask_tail_sweep")])],
  actors=[A("flock", "edge_search_150"), A("frog", "pad_sit"), A("lizard", "rock_bask_eyes_shut_far")],
  state=ST("old", "dawn", flock=150, pile=2, garland="wilting", belly=1, letters="fresh"),
  gag=G("G4b", "misplaced blame + disproportion", "a whole flock glares at a tiny frog while the culprit basks behind them", "none", 1.6, "blamed", "the flock's blindness (never a victim)", "the frog: round eyes", True, "P", False),
  device="none", match="The rock's front and daisies (wilting) as in 6.", leave_out="Any hen pointing a wing like a hand; any text.",
  clear="Hens y 600-960; frog y 1060-1200; the band holds cool river water.", choreo="Comic: the glare a 1 f latch; the frog holds 20 f still, then sinks 24 f; nothing after 1469.",
  lit="the pale dawn BEHIND the rock (rims on the lizard and the hens), cool water bounce on the frog", big_poses=["the flock searching at the edge", "the flock glaring at the frog (one drawing)", "the frog sitting, eyes round, sinking (3)"],
  drawings=["NEW camera FROG_EDGE", "NEW the frog on a lily pad + sink (3)", "NEW flock search + glare (2, about 150)", "REUSE lizard rock_bask_eyes_shut (far, front side) + tail sweep"])

# --- 16-21 the asking and the rescues -------------------------------------------------------------------------------------------------
shot(id=16, cut="Whenever", section=3, batch="B", mood="lc_overcast", hero=("dot", .42),
  cam="DOT_TURN: eye level, Dot chest-up (for a bird) in the near foreground on the bare earth by the chicken house, the thinned flock behind; on 'asking' she turns her head toward the rock",
  cam_key="dot_turn",
  idea="The question begins: Dot looks around at the gaps in the flock, then turns her head toward the rock, eyes first.",
  place="P1 old bank (DOT_TURN, overcast)", size="close: Dot 450 px", angle="eye (hen height)",
  view="Dot three-quarter front-right, turning to profile left", seen="Eye level on the scratched earth: DOT big in the near foreground, three-quarter front-right, crooked comb over one eye; behind her a thinner flock with clear gaps, a clay water dish, the chicken house on stilts with its plank ramp; the turn drawing: her head turned to profile left toward the rock off frame, eyes narrowed, beak open a little.",
  reason="Eye level and close on one hen makes the first doubt a face; the gaps behind her are the reason for it.",
  top="The chicken house on stilts and its thatch (y 210-560).", middle="Dot's head x 520, y 760.", bottom="Her body and the earth to y 1240; the band holds shaded earth.",
  eye="Dot's eye, then the gaps behind her", faces="Dot: doubt.", camera=C("pull", 1.03, 1.00, [520, 760], "slow pull"),
  beats=[B("asking", -2, "swap", "Dot turns her head toward the rock (eyes lead 3 f, latched)", sets=[("dot", "turn_to_rock")])],
  actors=[A("dot", "stand_34FR"), A("flock", "yard_120_gaps")],
  state=ST("old", "overcast", flock=120, pile=3, garland="wilting", belly=1, letters="fresh"),
  gag=G("G5", "set-up: the question starts", "one hen turns toward the rock", "none", 1.0, "asking", "the lizard's cover", "Dot: doubt", False, "P", False, part="set-up"),
  device="none", match="Dot as in 9-11.", leave_out="Any hen 'asking' with a gesture like a person.", clear="Dot y 600-1100; the band holds shaded earth.",
  choreo="Eyes lead the head by 3 f; one latched turn.", lit="the overcast sky BEHIND the chicken house (soft rims), flat cool fill",
  big_poses=["Dot standing close", "Dot turned to profile toward the rock"], drawings=["NEW camera DOT_TURN", "NEW the chicken house on stilts (RiverWorld) seen close", "NEW Dot stand + turn (2)", "NEW yard flock with gaps (about 120)"])

shot(id=17, cut="where their friends", section=3, batch="B", mood="lc_overcast", hero=("flock", .50), hero_ok="the flock from high is the face (hens 180-240 px, several faces turned up); the lizard is the target off-frame and on the rock top edge",
  cam="FLOCK_HIGH: high over the yard looking down at the thinned flock, several heads turning to look at the rock at the top edge, where the lizard's head is just in frame",
  cam_key="flock_high",
  idea="The question spreads: from above, the gaps in the flock are plain, and one by one hens turn toward the rock at the top of the frame, where the lizard opens one eye.",
  place="P1 old bank (FLOCK_HIGH, overcast)", size="medium-wide from high: hens 180-240 px", angle="high (lens 3 m, looking down 50 degrees)",
  view="hens from above three-quarter, faces turning up toward the rock", seen="From high above the yard: the thinned flock on scratched earth, wide gaps between hens, a few dropped feathers; Dot leading, two more hens turning their faces up toward the top of the frame where THE ROCK's front edge and the lizard's head lie (his eye a slit); the eye drawing: his one eye opens a little, the catchlight on.",
  reason="High shows the gaps as a pattern and makes the questioners small; the lizard at the top edge is the power in the frame.",
  top="The rock's edge and the lizard's head (y 210-440).", middle="The flock y 560-1100, Dot x 520, y 700.", bottom="Earth and a few feathers to y 1240; the band holds bare earth.",
  eye="the turning faces, then his opening eye", faces="hens: questioning; lizard: watchful.", camera=C("push", 1.00, 1.04, [540, 600], "slow push toward the rock"),
  beats=[B("friends", 2, "swap", "two more hens turn their faces up to the rock; the lizard's eye opens a little (latched)", sets=[("flock", "yard_turning"), ("lizard", "eye_open_slit")])],
  actors=[A("flock", "yard_120_gaps_high"), A("dot", "high_turned"), A("lizard", "edge_head_eyes_shut")],
  state=ST("old", "overcast", flock=120, pile=3, garland="wilting", belly=1, letters="fresh"),
  gag=G("G5", "set-up: the question spreads", "hens turn toward the rock; the culprit's eye opens", "none", 1.0, "friends", "the lizard's cover", "lizard: watchful", False, "P", False, part="set-up"),
  device="none", match="The yard and the house as in 16 from above.", leave_out="Counting; numbers.", clear="Hens y 560-1180; the band holds bare earth.",
  choreo="Quiet eases 10-12 f; one latched swap.", lit="the overcast sky BEHIND the rock (soft rims), flat cool fill", big_poses=["the flock from high, faces turning up", "lizard head at the frame edge, eye opening"],
  drawings=["NEW camera FLOCK_HIGH", "NEW yard flock from high + turning (2)", "NEW lizard head at the edge, eye slit + open (2)"])

shot(id=18, cut="the lizard came back", section=3, batch="B", mood="lc_overcast", hero=("flock", .48), hero_ok="the hens' faces in three-quarter over the shoulder are the face (4 hens 220-300 px); the splash is the target",
  cam="SPLASH_OTS: low over the shoulders of four hens in the foreground (cheeks, eyes, combs in three-quarter) toward the river, where a splash bursts in the reeds; on 'river' every head whips to the water",
  cam_key="splash_ots",
  idea="The answer to every question: a splash in the river. The hens' heads whip from the rock to the water in one frame; the question is dropped the instant the show starts.",
  place="P1 old bank (SPLASH_OTS, overcast)", size="close-medium: four hens 220-300 px; the splash 400 px", angle="eye (hen height)",
  view="hens three-quarter back-left with cheeks and eyes showing, turning to the river", seen="Low behind four hens (Dot among them) in the lower foreground, three-quarter from behind with cheeks, eyes and combs in view, still half-turned toward the rock at the left; beyond them the river, reeds and hyacinth, a white splash bursting up in the reeds; the whip drawing: every head turned to the river, necks stretched, eyes wide.",
  reason="Over the shoulder makes us look where they look; the whip is the flock's attention being taken.",
  top="The river and the splash (y 300-700), the far bank.", middle="The hens' heads y 840-1060.", bottom="Their backs and the bank edge to y 1240; the band holds shaded backs and mud.",
  eye="the splash, then the whipping heads", faces="hens: questioning -> riveted.", camera=C("push", 1.00, 1.04, [540, 600], "slow push to the splash"),
  beats=[B("river", 0, "swap", "every head whips to the river (1 f latch), Dot's included", sets=[("flock", "whip_to_river")])],
  actors=[A("flock", "ots_four_to_rock"), A("splash", "reeds_burst")],
  state=ST("old", "overcast", flock=120, pile=3, garland="wilting", belly=1, letters="fresh"),
  gag=G("G5", "bait-and-switch: the question dropped for the show", "every head leaves the rock for the splash in one frame", "none", 0.9, "river", "the flock's blindness", "hens: riveted", False, "P", False, part="the splash"),
  device="none", match="Dot's crooked comb as in 16.", leave_out="Blank backs of heads (cheeks, eyes and combs always in view).", clear="Hens' heads y 820-1080; the band holds their shaded backs and the mud.",
  choreo="One 1 f latched whip; the splash rises on drawn frames.", lit="the overcast sky BEHIND the river (bright rims on the splash and the reeds), cool fill",
  big_poses=["four hens three-quarter back with cheeks, toward the rock", "the same four whipped to the river"], drawings=["NEW camera SPLASH_OTS", "NEW four hens OTS + whip (2)", "NEW splash in the reeds (drawn frames)"])

shot(id=19, cut="another", section=3, batch="A", mood="lc_dawn_warm", hero=("lizard", .56), rhyme_ok=None,
  cam="RESCUE_LOW (the lens of 2): THE RESCUE POSE again, pixel-identical, in WARM DAWN PINK light, with a soaked half-sized Rusty in his jaws; the crowd behind him smaller",
  cam_key="rescue_low",
  idea="'another wet chicken': the exact same hero drawing as the first rescue, only the light, the hen in his jaws and the crowd behind are different. The copy is the joke.",
  place="P1 old bank (RESCUE_LOW, dawn)", size="as 2", angle="low (as 2)",
  view="as 2", seen="As 2, the lizard drawing IDENTICAL (lizard_cast 'rescue_pose'), the garland wilting on his neck as its own layer; RUSTY hangs from his jaws soaked and half her size (flat dark feathers, comb drooping, drips), a furious little face; behind him a smaller crowd on the bank (about 120, clear gaps), cheering, Dot at the front looking now at him.",
  reason="The same lens and the same drawing make the rescue read as a repeat performance (staged, implied: lead decision 7).",
  top="The smaller crowd on the bank (y 210-640).", middle="As 2: head x 470, y 720; Rusty x 650, y 860.", bottom="As 2: wet sand and water; the band holds wet sand.",
  eye="the soaked hen, then the crowd (smaller)", faces="lizard: chin-up hero; Rusty: furious; crowd: cheering.",
  camera=C("pull", 1.04, 1.00, [540, 900], "as 2"),
  actors=[A("lizard", "rescue_pose"), A("rusty", "hang_wet_furious"), A("crowd", "cheer_120")],
  state=ST("old", "dawn_warm", flock=120, pile=3, garland="wilting", belly=1, letters="fresh", wet=["rusty"]),
  gag=G("G5", "the same picture three times", "the identical hero exit with a different soaked hen; the crowd smaller", "none", 1.6, "another", "the lizard's staged rescues", "Rusty: furious", True, "P", False, part="rescue 1 (dawn)"),
  device="THE RESCUE POSE copy 1 of 3 (rule of three)", match="Pixel-identical lizard drawing as 2; the crowd smaller each time (state.flock).",
  leave_out="Showing how the hen got in the water (implied only: lead decision 7).", clear="As 2: head y 520-900, the hen y 720-1060; the band y 1290-1440 holds wet sand and water.",
  choreo="Comic: identical walk cycle on threes; the cut is the joke.", lit="a warm pink dawn sun BEHIND the bank (pink rims), cool water bounce",
  big_poses=["REUSE THE RESCUE POSE", "Rusty soaked and furious, hanging"], drawings=["REUSE camera RESCUE_LOW + THE RESCUE POSE", "NEW light state dawn_warm", "NEW Rusty hanging wet (half size)", "NEW crowd cheering (about 120)"])

shot(id=20, cut="Another rescue", section=3, batch="A", mood="lc_dusk", hero=("lizard", .56), rhyme_ok="rule of three: the same lens and drawing (19 -> 20 -> 21) on purpose (G5)",
  cam="RESCUE_LOW again: the same drawing in ORANGE DUSK light, a soaked black hen in his jaws; the crowd behind smaller still",
  cam_key="rescue_low",
  idea="'Another rescue': copy two, in orange dusk, a soaked black hen; the crowd behind him is visibly smaller and quieter.",
  place="P1 old bank (RESCUE_LOW, dusk)", size="as 2", angle="low (as 2)", view="as 2",
  seen="As 19 with the identical lizard drawing; a soaked BLACK HEN half-sized in his jaws, dripping; behind, about 80 hens in thinning rows, cheering a little less.",
  reason="Rule of three: the second repeat proves the pattern; the light change is the only clock.",
  top="Fewer hens on the bank (y 210-640).", middle="As 2.", bottom="As 2; the band holds wet sand.", eye="the hen, then the thinning crowd", faces="lizard: hero; black hen: dazed; crowd: cheering, fewer.",
  camera=C("push", 1.00, 1.03, [540, 900], "slow push (alternating with 19)"),
  actors=[A("lizard", "rescue_pose"), A("blackhen", "hang_wet_dazed"), A("crowd", "cheer_80")],
  state=ST("old", "dusk", flock=80, pile=4, garland="wilting", belly=1, letters="fresh", wet=["blackhen"]),
  gag=G("G5", "the same picture three times", "the identical hero exit, a different soaked hen, a smaller crowd", "none", 1.3, "rescue", "the lizard's staged rescues", "black hen: dazed", True, "P", False, part="rescue 2 (dusk)"),
  device="THE RESCUE POSE copy 2 of 3", match="As 19.", leave_out="As 19.", clear="As 2: head y 520-900, the hen y 720-1060; the band y 1290-1440 holds wet sand and water.", choreo="As 19.",
  lit="an orange dusk sun BEHIND the bank (orange rims), violet shade", big_poses=["REUSE THE RESCUE POSE", "the black hen hanging wet"],
  drawings=["NEW light state dusk on RESCUE_LOW", "NEW black hen hanging wet", "NEW crowd cheering (about 80)"])

shot(id=21, cut="Another reason", section=3, batch="A", mood="lc_moon", hero=("lizard", .56), rhyme_ok="rule of three: the third copy, with the twist (the handful tries to hoist him)",
  cam="RESCUE_LOW again: the same drawing in BLUE MOONLIGHT, a soaked speckled hen in his jaws; behind him only a handful of hens; on 'trust' four of them rush under his belly to hoist him and barely lift him",
  cam_key="rescue_low",
  idea="'Another reason to trust him': copy three, in moonlight; only a handful cheer now, and on 'trust' four of them try to hoist him as the hundreds once did. He barely leaves the ground.",
  place="P1 old bank (RESCUE_LOW, moon)", size="as 2", angle="low (as 2)", view="as 2",
  seen="As 19 in blue moonlight: the identical lizard drawing, a soaked SPECKLED HEN half-sized in his jaws; behind him only a handful of hens; the hoist drawing: four hens squeezed under his belly, legs trembling (2-drawing wobble), his body lifted a few pixels.",
  reason="The third copy turns: the crowd's honour has shrunk to four trembling hens, which is the arc of the flock in one gag.",
  top="The handful of hens and the moon (y 210-640).", middle="As 2.", bottom="The four hens under his belly and the sand; the band holds wet sand in blue night.",
  eye="the hen in his jaws, then the four under him", faces="lizard: hero (unchanged, the copy); the four: straining, devoted.",
  camera=C("pull", 1.03, 1.00, [540, 900], "slow pull"),
  beats=[B("trust", 3, "swap", "four hens rush under his belly and hoist: he barely leaves the ground (latched, then a 2-drawing wobble on twos)", sets=[("crowd", "hoist_four_wobble")])],
  actors=[A("lizard", "rescue_pose"), A("speckled", "hang_wet"), A("crowd", "cheer_25")],
  state=ST("old", "moon", flock=25, pile=5, garland="wilting", belly=1, letters="fresh", wet=["speckled"]),
  gag=G("G5", "the same picture three times: the twist", "the identical hero exit; now only four hens try to hoist him and can barely lift him", "none", 1.2, "trust", "the lizard's staged rescues and the flock's blindness", "the four: straining", True, "P", False, part="rescue 3 (moon) + hoist"),
  device="THE RESCUE POSE copy 3 of 3 (the twist)", match="As 19; the hoist rhymes with 5.", leave_out="As 19.", clear="As 2; the four hens y 1080-1230; the band holds wet sand (night).",
  choreo="Comic: the hoist a latched swap with a 2-drawing wobble; nothing new after 2052.", lit="the moon BEHIND the bank (silver rims), blue night fill",
  big_poses=["REUSE THE RESCUE POSE", "the speckled hen hanging wet", "four hens hoisting under his belly (wobble 2)"],
  drawings=["NEW light state moon on RESCUE_LOW", "NEW speckled hen hanging wet", "NEW handful crowd + four-hen hoist wobble (3)"])

# --- 22-30 night after night, the last chicken, the kill ------------------------------------------------------------------------------
shot(id=22, cut="He did this", section=4, batch="B", mood="lc_night_cold", hero=("lizard", .44),
  cam=RCAM + "; the montage, LOCKED: each 'night' a latched new night (the moon moved, the row thinner, the pile taller in a new colour)", cam_key="r_cam",
  idea="'He did this, night after...': the locked lens as a time-lapse. On 'night' a new night lands in one frame: the moon has moved, the row on the log is thinner, and the pile in the hollow has grown by a new colour (barred: Dot).",
  place="P1 old bank (R_CAM, night)", size="as 8", angle="low (R_CAM)", view="as 8",
  seen=RCAM + ". Night: the row on the log down to a handful; the pile in the hollow a small heap of colours (white, speckled, red-brown, black, speckled); the night-2 drawing: the moon further right, the row one hen thinner, the pile one feather taller with DOT'S BARRED feather on top; the lizard's belly rounder (belly 2), the garland brown.",
  reason="A locked lens is the honest clock: nothing moves but the evidence, which grows on our side while the hens face the other way (meme plan R4, played cold).",
  top="The thinning row and the moon (y 210-640).", middle="The lizard on the rock as 8.", bottom="THE PILE in the hollow (x 330, y 1120-1230, growing); the band holds dark wet stones (night).",
  eye="the pile, then the row", faces="lizard: content, PUBLIC (to the flock); the handful: sleepy.",
  camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (R_CAM) - the time-lapse"),
  beats=[B("night", 0, "swap", "a new night in one frame (latched): moon moved, the row one thinner, the pile + DOT'S BARRED feather", sets=[("night", "n2"), ("rock", "back_pile7"), ("flock", "log_row_12")])],
  actors=[A("lizard", "rock_sit_public"), A("flock", "log_row_handful"), A("rock", "back_pile6"), A("night", "n1")],
  state=ST("old", "timelapse", flock=12, pile=7, garland="brown", belly=2, letters="faint"),
  gag=NOGAG(QM, "the montage is played cold"), device="RUNNING DEVICE R4: the pile grows, one colour a night; the row thins",
  match="R_CAM as 8, 12, 13; the montage continues in 23.", leave_out="Counters, numbers, tally marks (never counted).",
  clear="As 8; the pile y 1080-1230; the band y 1290-1440 holds dark wet stones (night).", choreo="Locked; each night a latched swap of the whole frame (no dissolve); the moon never darker than 45 % of day (crow lesson).",
  lit="the moon BEHIND the log (it moves each night), silver rims, blue fill", big_poses=["R_CAM night states n1, n2 (moon positions)"],
  drawings=["NEW R_CAM montage nights n1-n2 (moon positions, row states)", "NEW pile stages 6-7 (barred on top)", "NEW lizard belly 2 + garland brown on rock_sit_public"])

shot(id=23, cut="night, until", section=4, batch="B", mood="lc_night_cold", hero=("lizard", .44), rhyme_ok="the montage on the locked lens: 22 -> 23 on purpose (R4)",
  cam=RCAM + "; the montage continues: on 'until' the row is down to four and the pile is a heap", cam_key="r_cam",
  idea="'...night, until only...': one more latched night: the row down to four hens (Goldie among them), the pile a heap with Rusty's red-brown on top, the moon low. The hollow now holds more than the log.",
  place="P1 old bank (R_CAM, night)", size="as 8", angle="low (R_CAM)", view="as 8",
  seen=RCAM + ". Night 3: four hens on the log, Goldie at the end; the pile a heap of mixed colours; the night-4 drawing on 'until': two hens left (Goldie and one more), the pile a full heap with RUSTY'S RED-BROWN feather on top, the moon low over the forest.",
  reason="The same lens a second time makes the change unmistakable: the heap behind is now bigger than the row in front.",
  top="The row of four, then two (y 210-640).", middle="As 8.", bottom="The pile heap (y 1040-1230); the band holds dark wet stones (night).",
  eye="the heap, then the last few on the log", faces="lizard: content; Goldie: looking up at him (the only one).",
  camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (R_CAM)"),
  beats=[B("until", 0, "swap", "one more night (latched): two left on the log, Goldie at the end; the pile + RUSTY'S RED-BROWN feather on top", sets=[("night", "n4"), ("rock", "back_pile11"), ("flock", "log_row_2")])],
  actors=[A("lizard", "rock_sit_public"), A("flock", "log_row_4"), A("rock", "back_pile9"), A("night", "n3")],
  state=ST("old", "timelapse", flock=4, pile=11, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QM, "the montage is played cold"), device="R4 continued", match="As 22.", leave_out="As 22.",
  clear="As 22: the pile y 1040-1230; the band y 1290-1440 holds dark wet stones (night).", choreo="As 22.", lit="the low moon BEHIND the forest edge (silver rims), blue fill",
  big_poses=["R_CAM night states n3, n4"], drawings=["NEW R_CAM montage nights n3-n4", "NEW pile stages 9-11 (red-brown on top)", "NEW the log row of 4 and of 2 (Goldie at the end)"])

shot(id=24, cut="one chicken was", section=4, batch="B", mood="lc_night_cold", hero=("goldie", .44), hero_ok="Goldie 44 % in the foreground; the lizard is small on the rock beyond (loneliness, the one 'wide-ish' feel)",
  cam="LAST_LOG: low along the empty roost log at night, Goldie alone and big at the near end, the long empty log running away into the dark, the rock and the lizard small in the moonlight at its far end",
  cam_key="last_log",
  idea="'only one chicken was left': Goldie alone on a log built for hundreds. On 'left' she turns her head and looks along the empty log.",
  place="P1 old bank (LAST_LOG, night)", size="close foreground, deep background: Goldie 470 px; the log receding; the lizard 160 px on the rock", angle="eye (Goldie's height on the log)",
  view="Goldie three-quarter front-right, turning to look along the log", seen="Low along the log: GOLDIE big at the near end (golden ruff crisp, soft night eyes), the long empty log running away into depth with the dents of the missing hens in its moss; at its far end THE ROCK in moonlight with the lizard on it, small and still; the turn drawing: Goldie's head turned to look down the empty log, ruff lifting.",
  reason="Close on her with the empty log in depth is loneliness without a wide shot; the small figure at the end of the log is the reason.",
  top="The moon over the rock at the log's far end (y 210-560).", middle="Goldie's head x 360, y 760; the rock x 760, y 640.", bottom="The log bark and her body to y 1240; the band holds dark log.",
  eye="Goldie, then the empty log, then the lizard at its end", faces="Goldie: alone, puzzled.", camera=C("push", 1.00, 1.04, [400, 760], "slow push toward her"),
  beats=[B("left", 0, "swap", "Goldie turns her head to look along the empty log (eyes first, eased 12 f, latched)", sets=[("goldie", "turn_along_log")])],
  actors=[A("goldie", "roost_alone_34FR"), A("lizard", "rock_sit_public_far")],
  state=ST("old", "night", flock=1, pile=12, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QM, "the last of the montage"), device="the counter at one", match="The log of 7, 11, 14; Goldie's ruff as 1.", leave_out="Other hens; feathers on this side of the rock (the pile is only on the back).",
  clear="Goldie y 600-1120; the band holds dark log bark.", choreo="Quiet: eased 12 f, no overshoot.", lit="the moon BEHIND the rock at the far end (silver rims on Goldie's ruff), blue fill",
  big_poses=["Goldie alone on the log, three-quarter front-right, low", "Goldie looking along the log"], drawings=["NEW camera LAST_LOG", "NEW the empty log with dents", "NEW Goldie roost alone + turn (2)"])

shot(id=25, cut="The last chicken", section=4, batch="B", mood="lc_night_cold", hero=("goldie", .50), long_ok="2.20 s with one beat on 'looked up'",
  cam="GOLDIE_LOW: a low close of Goldie on the log at night, the moon behind her; on 'looked up' she raises her head toward the rock above the frame",
  cam_key="goldie_low",
  idea="The only hen who ever looks UP at the rock: Goldie raises her head to him, eyes first.",
  place="P1 old bank (GOLDIE_LOW, night)", size="close: Goldie 540 px", angle="low (below her, looking up)",
  view="Goldie three-quarter front-left, then her head tilted up", seen="From below the log: GOLDIE big, three-quarter front-left, the moon behind her making a silver-gold rim on her ruff and comb; the look-up drawing: her head tilted up toward the top-left (the rock), eyes wide and catching the moon, beak slightly open as if to speak.",
  reason="Low makes the small hen brave for one line; her ruff must be crisp: this is her face's big moment.",
  top="The dark sky and the moon behind her (y 210-520).", middle="Her eye x 520, y 700.", bottom="Her body and the log to y 1240; the band holds dark log.",
  eye="her eyes going up", faces="Goldie: brave question.", camera=C("pull", 1.03, 1.00, [520, 720], "slow pull"),
  beats=[B("looked up", 1, "swap", "she raises her head to the rock (eyes lead 3 f, latched, eased 12 f)", sets=[("goldie", "look_up_rock")])],
  actors=[A("goldie", "roost_34FL_low")],
  state=ST("old", "night", flock=1, pile=12, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QL, "the last chicken"), device="none", match="Her look up becomes YOU's look up in 35 (the match cut).", leave_out="The lizard (the question goes up out of frame first).",
  clear="Goldie y 520-1180; the band holds dark log.", choreo="Quiet: eased 12 f, no overshoot.", lit="the moon BEHIND her (a silver-gold rim on the ruff), blue fill",
  big_poses=["Goldie close from low, three-quarter front-left", "Goldie looking up"], drawings=["NEW camera GOLDIE_LOW", "NEW Goldie close from low + look-up (2)"])

shot(id=26, cut="do you know", section=4, batch="B", mood="lc_night_cold", hero=("lizard", .40), hero_ok="over the shoulder: Goldie's cheek and eye in the lower left (30 %), the lizard 40 % on the rock above",
  cam="GOLDIE_OTS: over Goldie's shoulder (her cheek, eye and ruff in three-quarter, lower left) up at the lizard on the rock in moonlight",
  cam_key="goldie_ots",
  idea="'do you know where my friends': the question asked to his face, from her height; he looks down at her, PUBLIC face, kind.",
  place="P1 old bank (GOLDIE_OTS, night)", size="over the shoulder: Goldie 330 px lower left, the lizard's head and chest 430 px above", angle="low (her eye line)",
  view="Goldie three-quarter back-right with cheek and eye; the lizard three-quarter front looking down", seen="From just behind Goldie: her golden ruff, cheek, one eye and comb in the lower left, looking up; above, on THE ROCK's front (the HERO letters washed away, brown daisies), the lizard's head and chest three-quarter front, looking down at her, PUBLIC face, the brown garland, the moon behind him.",
  reason="The over-the-shoulder is the classic pleading frame (section 4); he is higher, so he holds the power.",
  top="The lizard and the moon (y 260-760).", middle="His eye x 600, y 560; her eye x 300, y 1000.", bottom="Her ruff and back to y 1230; the band holds her shaded back feathers and dark rock.",
  eye="his face, then hers", faces="Goldie: asking; lizard: kind (PUBLIC).", camera=C("push", 1.00, 1.03, [540, 700], "slow push"),
  actors=[A("goldie", "ots_ask"), A("lizard", "rock_look_down_public")],
  state=ST("old", "night", flock=1, pile=12, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QL, "the question"), device="CHARACTER LINE (the hen's spoken question; staged on her face)", match="The rock's front as 6, letters washed, daisies brown.", leave_out="A beak 'talking' cartoon-style; the mouth only opens a little.",
  clear="Her eye y 960-1040; her back y 1040-1230; the band holds dark shaded feathers.", choreo="Quiet: Goldie's beak opens slightly with the words, no gesture.",
  lit="the moon BEHIND him (silver rim), a gold rim on her ruff", big_poses=["Goldie three-quarter back with cheek and eye, looking up", "lizard on the rock looking down, PUBLIC"],
  drawings=["NEW camera GOLDIE_OTS", "NEW Goldie OTS ask", "NEW lizard rock look-down PUBLIC", "NEW the rock front with letters washed + daisies brown"])

shot(id=27, cut="went", section=4, batch="B", mood="lc_night_cold", hero=("goldie", .52),
  cam="GOLDIE_CLOSE: a close front three-quarter of Goldie waiting for the answer in the silence; on the beat she tilts her head a little, still looking up",
  cam_key="goldie_close",
  idea="The question hangs (the lead's 1.2 s beat): Goldie waits, then tilts her head a little. Nothing answers.",
  place="P1 old bank (GOLDIE_CLOSE, night)", size="close: Goldie's head and chest 560 px", angle="eye (her eye)",
  view="Goldie three-quarter front-right, eyes up-left", seen="Close at her eye level: GOLDIE's head and chest, three-quarter front-right, eyes up to the left (the rock), the ruff crisp, moon catchlights; the tilt drawing: head tilted 12 degrees, eyes still up.",
  reason="Eye level and close: the silence belongs to her face.", top="Dark sky (y 210-460).", middle="Her eye x 500, y 700.", bottom="Her chest to y 1240; the band holds her shaded breast feathers (dark, cool).",
  eye="her eyes", faces="Goldie: waiting.", camera=C("locked", 1.00, 1.00, [540, 760], "LOCKED (the silence)"),
  beats=[B("went", 42, "swap", "she tilts her head a little, still looking up (eased 12 f, latched)", sets=[("goldie", "tilt_wait")])],
  actors=[A("goldie", "close_34FR_up")],
  state=ST("old", "night", flock=1, pile=12, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QL, "the silence"), device="none", match="Her ruff as 1.", leave_out="Tears or human crying.", clear="Head y 520-860; the band holds her shaded chest.",
  choreo="Quiet: one eased tilt; breathing; no blink until the tilt.", lit="the moon BEHIND her (silver-gold rim)", big_poses=["Goldie close, waiting", "Goldie tilt"],
  drawings=["NEW camera GOLDIE_CLOSE", "NEW Goldie close + tilt (2)"])

shot(id=28, cut="The lizard didn't", section=4, batch="A", mood="lc_night_cold", hero=("lizard", .58),
  cam="ROCK_CLOSE (the lens of 10, a different night): close on the lizard on the rock; on 'didn't' the PUBLIC face is simply gone: the PRIVATE face, lids at half, catchlight out, still",
  cam_key="rock_close",
  idea="'The lizard didn't answer.': he does not move. On 'didn't' the kind face goes out like a light: lids drop, the catchlight is gone. He stays still.",
  place="P1 old bank (ROCK_CLOSE, night)", size="close: as 10", angle="slightly low (as 10)",
  view="lizard three-quarter front-left, looking down at her (off frame lower left)", seen="As 10, the brown garland, belly 2: PUBLIC face at the cut; the PRIVATE drawing on 'didn't': head level, lids dropped to half-slits, the catchlight gone, the mouth line flat. Nothing else moves.",
  reason="The same lens as the tongue gag turns the joke cold: the face we laughed at is now the answer.",
  top="Dark sky (y 210-460).", middle="His eye x 520, y 640.", bottom="His chest and the brown garland; the band holds dark rock.",
  eye="his eye", faces="lizard: PUBLIC -> PRIVATE (still).", camera=C("push", 1.00, 1.03, [520, 660], "very slow push"),
  beats=[B("didn't", 6, "swap", "PRIVATE face latched: lids to half-slits, catchlight out (no overshoot)", sets=[("lizard", "private_still")])],
  actors=[A("lizard", "rock_close_public")],
  state=ST("old", "night", flock=1, pile=12, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QL, "the silence"), device="none", match="ROCK_CLOSE as 10.", leave_out="Teeth, a snarl.", clear="As 10: head y 520-820; the band y 1290-1440 holds dark rock.",
  choreo="Quiet: one latched swap; then nothing moves except breathing (2 px); the darkness is the stillness.", lit="the moon BEHIND him, a thin silver rim only",
  big_poses=["REUSE lizard close PUBLIC (10)", "lizard close PRIVATE still (no tongue)"], drawings=["NEW lizard close PRIVATE still (garland brown, belly 2)"])

shot(id=29, cut="He ate", section=4, peak="MAIN TURN (the kill, the darkest frame)", batch="A", mood="lc_kill", hero=("lizard", .58),
  cam="KILL_LOW: low on the moonlit rock top, side-on three-quarter: the lizard looming over Goldie, jaws open; on 'ate' the strike drawing: his jaws clamped on her, a burst of golden feathers, flat cartoon blood spattered on the grey rock",
  cam_key="kill_low",
  idea="'He ate the last chicken.': shown happening (user rule, lead). He looms, jaws open, over the hen who is still looking up at him; on the stressed vowel of 'ate' his jaws clamp on her: a burst of golden feathers in the moonlight and flat cartoon blood across the rock.",
  place="P1 old bank (KILL_LOW, night: the rock top)", size="close: his head and neck 620 px, Goldie 300 px", angle="low (the rock-top height)",
  view="lizard three-quarter front-right, head striking down-right; Goldie three-quarter front-left, looking up", seen="Low on THE ROCK's top in moonlight: the lizard's head and neck big at the upper left, three-quarter front-right, jaws open wide over GOLDIE (pink mouth, no teeth detail), PRIVATE eye; Goldie at the lower right on the rock, still looking up at him, ruff crisp. The strike drawing (latched on the vowel): his head down, jaws clamped round her body, only her tail and one wing visible at the jaws; a BURST of golden feathers flying out on drawn paths; flat cartoon-red blood spattered in three splashes across the grey rock and a few drops on the feathers.",
  reason="A peak shows the action itself (dog_farmer lesson): the jaws visibly clamped, near frame centre, the victim's whole face in frame until the strike. Low on the rock top makes him loom; the moon behind gives one hard silver rim, the darkest frame of the film with no flat black.",
  top="The moon and his head (y 210-700).", middle="The jaws over her (x 560, y 760-980).", bottom="The rock top with the blood spatter (y 980-1230); the rock face below in shadow; the band holds dark rock.",
  eye="her face looking up, then the jaws, then the burst", faces="Goldie: trusting, looking up (her face, one beat); lizard: PRIVATE, cold.",
  camera=C("locked", 1.00, 1.00, [540, 860], "LOCKED: the strike is the movement"),
  beats=[B("ate", -1, "swap", "THE STRIKE: wind-up already in place at the cut, 4 f anticipation drawing (jaws widest, head back) at 2810, the strike drawing latched at 2814 (2 f before the vowel): jaws clamped on her, golden feather burst, flat red blood spatter on the rock; one 1 f bump (8 px) on impact, no shake", sets=[("lizard", "strike_clamp"), ("goldie", "in_jaws"), ("burst", "feathers_blood")])],
  actors=[A("lizard", "loom_jaws_open"), A("goldie", "rock_look_up"), A("burst", "none")],
  state=ST("old", "night", flock=1, pile=12, garland="brown", belly=2, letters="washed"),
  gore="flat cartoon-red blood: three splashes on the grey rock and drops on the flying golden feathers at the strike; no bone or tissue detail (user rule: the kill named by the narrator is shown happening)",
  gag=NOGAG(QL, "the kill (lead: no gag, no comic timing)"), device="THE ONE IMPACT BEAT of the video (wind-up, anticipation, strike; one 1 f bump)", match="Her golden feathers land on the pile in 30.",
  leave_out="A shadow-only version (lead: not used); any joke; teeth detail.", clear="Jaws y 700-1000; blood y 980-1230 on the rock; the band y 1290-1440 holds the dark rock face.",
  choreo="The biggest beat of the video: wind-up held at the cut, anticipation 4 f, strike latched 2 f before the vowel (2816), feathers on drawn paths outward, blood splashes appear in the strike frame; hold to the cut.",
  lit="the moon BEHIND him (one hard silver rim on the head, the jaws and the burst), deep blue night, never flat black",
  big_poses=["lizard looming, jaws open, three-quarter front-right from low", "anticipation (jaws widest, head back)", "THE STRIKE: jaws clamped on the hen", "Goldie on the rock looking up", "feather burst + blood spatter"],
  drawings=["NEW camera KILL_LOW (the rock top)", "NEW lizard loom + anticipation + strike (3)", "NEW Goldie on the rock looking up", "NEW golden feather burst (paths) + flat blood spatter"])

shot(id=30, cut="chicken", section=4, batch="A", mood="lc_night_cold", hero=("pile", .50), hero_ok="the pile and her falling feather are the subject (a close insert after the kill); the lizard's chin and garland at the top edge are the face",
  cam="PILE_CLOSE: a close top-down insert of the feather pile in the hollow on the river side of the rock; her golden feather drifts down and lands on top; the lizard's chin and brown garland at the top edge",
  cam_key="pile_close",
  idea="Hard cut: her golden feather drifts down on a slow path and lands on top of the pile. Hold.",
  place="P1 old bank (PILE_CLOSE, night: the rock's back)", size="close: the pile 560 px wide", angle="high (top-down over the hollow, 70 degrees)",
  view="the pile from above in the hollow; the lizard's chin three-quarter at the top edge, looking down", seen="From above the hollow: THE PILE, a heap of feathers in many colours (white, speckled, barred, red-brown, black...) in the hollow at the rock's foot, rim-lit; the lizard's chin and the brown garland just in frame at the top edge, three-quarter, his eye's lower lid; ONE GOLDEN-BUFF FEATHER drifting down through the frame on a drawn path and settling on top.",
  reason="A top-down insert is for the object that carries the plot (section 4): the pile answers 'where did my friends go?' without words.",
  top="The lizard's chin and garland (y 210-420).", middle="The falling golden feather (path x 520 -> 560, y 460 -> 900).", bottom="The pile y 860-1230; the sand and stones below; the band holds dark wet sand.",
  eye="the golden feather, then the heap", faces="lizard: the chin only, still (no expression on a death beat).", camera=C("pull", 1.03, 1.00, [540, 1000], "very slow pull"),
  beats=[B("chicken", 30, "move", "the golden feather lands on top of the pile and settles (a drawn path, 30 f, no pop)", sets=[("rock", "back_pile13")])],
  actors=[A("rock", "back_pile12_close"), A("feather", "golden_fall"), A("lizard", "chin_edge")],
  state=ST("old", "night", flock=0, pile=13, garland="brown", belly=2, letters="washed"),
  gag=NOGAG(QL, "after the kill (one neutral beat)"), device="RUNNING DEVICE R5: the golden feather on top (pays off the plant in 4)", match="The pile colours in their order; the golden feather is Goldie's.",
  leave_out="Blood here (the cut moves on); counting.", clear="Pile y 860-1230; the band holds dark wet sand.",
  choreo="Quiet: the feather falls on a frame-by-frame path; hold through the lead's 0.95 s beat.", lit="the moon BEHIND the rock (rims on the feather edges), blue fill",
  big_poses=["the pile close, low"], drawings=["NEW camera PILE_CLOSE", "NEW the pile close (stages 12-13)", "NEW golden feather fall path", "NEW lizard chin at the edge (brown garland)"])

# --- 31-34 the lizard moves on --------------------------------------------------------------------------------------------------------
shot(id=31, cut="Then he crawled", section=5, batch="B", mood="lc_forest", hero=("lizard", .56),
  cam="FERN_LOW: ground level in the ferns at the forest edge, the lizard crawling toward the lens in his PRIVATE gait, belly low, the dead daisy chain round his neck brushing the fronds",
  cam_key="fern_low",
  idea="'Then he crawled off': the hero is gone; the low PRIVATE gait, tail swinging, the dead daisy chain still round his neck, a fern brushing it.",
  place="P2 forest (FERN_LOW, green shade)", size="close: head and chest 600 px", angle="low (ground level)",
  view="lizard front three-quarter left, crawling toward the lens", seen="Ground level among ferns: the lizard crawls toward us, three-quarter front-left, belly on the ground, legs sprawled (the near front foot planted, five claws), head low and level, lids half, the DEAD daisy chain (brown, limp, petals gone) round his neck; fern fronds in the foreground at both edges; the step drawing on 'crawled': the next stride, the fern bending over the garland.",
  reason="Low and front makes the crawl a threat coming toward the viewer, the opposite of the hero's high walk out of the river (2).",
  top="Green forest shade, fig roots, a shaft of cold dawn light (y 210-560).", middle="His head x 520, y 760.", bottom="Ferns and leaf litter to the bottom; the band holds dark ferns.",
  eye="his eye, then the dead garland", faces="lizard: PRIVATE, cold.", camera=C("pull", 1.04, 1.00, [540, 800], "slow pull back as he comes"),
  beats=[B("crawled", 2, "swap", "the next stride (latched gait drawing); a fern bends over the dead garland", sets=[("lizard", "crawl_stride_b")])],
  actors=[A("lizard", "crawl_stride_a")],
  state=ST("forest", "forest", flock=0, pile=13, garland="dead", belly=2),
  gag=G("G6b", "bathos: the predator's commute", "the hero's crown, now dead, on a predator crawling to the next job", "none", 1.3, "crawled", "the lizard", "lizard: cold", False, "P", False, part="the crawl"),
  device="none", match="The garland dead (it stays until the new bend gives him a new one).", leave_out="Blood on him (the cut moved on).", clear="Head y 600-920; the band holds dark ferns.",
  choreo="Cold: gait drawings on threes, no overshoot.", lit="a cold dawn shaft BEHIND him through the canopy (green-gold rim on the spine), deep green shade",
  big_poses=["lizard crawling toward the lens, PRIVATE gait (2 strides)"], drawings=["NEW RiverWorld forest cameras (FERN_LOW)", "NEW lizard crawl stride a + b (front three-quarter, low)", "NEW the dead garland"])

shot(id=32, cut="the forest and", section=5, batch="B", mood="lc_forest", hero=("lizard", .48),
  cam="ROOTS_HIGH: high over a fig tree's roots, the lizard's whole body crossing the frame in a diagonal through a shaft of cold light, tail last",
  cam_key="roots_high",
  idea="'the forest': seen from above, the long body winds between fig roots and out of the light, tail last.",
  place="P2 forest (ROOTS_HIGH)", size="medium: his body 900 px long on the diagonal, head 260 px", angle="high (top-down 60 degrees)",
  view="lizard from above three-quarter, head toward the upper right", seen="From high above: fig roots like ribs, ferns, a shaft of cold light across the floor; the lizard's long body crossing on the diagonal from lower left to upper right, head turned a little toward the lens so the eye and mouth line read, the dead garland; the tail swinging (2 drawings).",
  reason="High makes him a shape moving through a maze, small against the forest for the only time; the eye still reads.",
  top="His head entering the shadow (x 760, y 420).", middle="His body through the shaft of light.", bottom="The tail and roots to y 1240; the band holds dark roots.",
  eye="his head, then the tail leaving the light", faces="lizard: cold.", camera=C("push", 1.00, 1.03, [600, 700], "slow push"),
  actors=[A("lizard", "crawl_top")],
  state=ST("forest", "forest", flock=0, pile=13, garland="dead", belly=2),
  gag=G("G6b", "bathos (cont.)", "the long crawl to the next river", "none", 1.2, "forest", "the lizard", "lizard: cold", False, "P", False, part="the forest"),
  device="none", match="Forest palette as 31.", leave_out="Other animals.", clear="Head y 360-520; body y 400-1200; the band holds dark roots.",
  choreo="Tail swing on threes; no beat.", lit="the cold shaft of light BEHIND the canopy (a rim along the spine where it crosses), green shade",
  big_poses=["lizard from high, crawling between roots"], drawings=["NEW camera ROOTS_HIGH (fig roots)", "NEW lizard crawl from top (tail swing 2)"])

shot(id=33, cut="waited", section=5, batch="C", mood="lc_newmorning", hero=("lizard", .46),
  cam="NEW_ARRIVE: a new river bend in cool morning light, eye level from the bank: the NEW ROCK with the lizard settled on it in his PUBLIC pose (the rock-sit drawing of 8), a new flock pecking on the bank; on 'next' one new hen looks up at him and fluffs, admiring",
  cam_key="new_arrive",
  idea="'waited for the next': a new bend, a new flock, a new rock, and the same pose: the hero is back on duty. One new hen looks up and fluffs her feathers, admiring.",
  place="P3 new bend (NEW_ARRIVE, cool morning)", size="medium: his head and chest 500 px; the new hen 300 px", angle="eye (bank level)",
  view="lizard three-quarter front-left on the new rock, chin up; the new hen three-quarter front-right", seen="Eye level on a new bank: a second bend of a slow brown river, a new bamboo hen house beyond, THE NEW ROCK (rounder, a little smaller), the lizard on it in the PUBLIC rock-sit pose (the same drawing as 8, seen from the front), chin up, the dead garland; a new flock pecking on the bank around it; the admire drawing on 'next': the SPECKLED GREY HEN with a white crest near the lens looks up at him and fluffs her feathers.",
  reason="Eye level and the same pose say 'again': the rhyme with the first night is the point; the new hen's admiration restarts the cycle.",
  top="The new hen house and bamboo (y 210-560).", middle="His head x 600, y 700; the new hen x 300, y 980.", bottom="The bank and pecking hens to y 1240; the band holds shaded bank.",
  eye="him on the rock, then the admiring hen", faces="lizard: PUBLIC; new hen: admiring.", camera=C("pull", 1.03, 1.00, [540, 800], "slow pull"),
  beats=[B("next", -2, "swap", "the new speckled grey hen looks up at him and fluffs her feathers, admiring (latched)", sets=[("newhen", "admire_fluff")])],
  actors=[A("lizard", "rock_sit_public_front"), A("newhen", "peck"), A("newflock", "peck_bank")],
  state=ST("new", "morning", new_pile=0, garland="dead", belly=2),
  gag=G("G6b", "rhyme: the same pose at a new rock", "the hero sits the same way on a new rock; a new hen admires him", "none", 1.2, "next", "the lizard", "new hen: admiring", True, "P", False, part="new rock"),
  device="THE NEW ROCK planted (the rock-sit rhyme with 8)", match="The rock-sit pose of 8; the new hen runs to him in 51-52.", leave_out="Golden hens (Goldie's colour is never reused).",
  clear="Head y 560-860; hen y 860-1150; the band holds shaded bank.", choreo="Cold: one latched swap, no overshoot.", lit="the cool morning sun BEHIND the new rock (pale gold rim), blue river bounce",
  big_poses=["lizard on the new rock, PUBLIC, front three-quarter (rock-sit)", "new speckled grey hen pecking + admiring (2)"],
  drawings=["NEW RiverWorld site 'new' (the new bend, the new rock, the new hen house) + camera NEW_ARRIVE", "NEW lizard rock_sit_public seen from the front", "NEW speckled grey hen (peck + admire)", "NEW the new flock pecking"])

shot(id=34, cut="drowning chicken", section=5, batch="C", mood="lc_newmorning", hero=("lizard", .55),
  cam="SCAN: a three-quarter close of the lizard on the new rock looking out over the river like a lifeguard; on 'drowning' his head turns slowly left across the water, holds, then slowly right; the admiring hen at the lower left looking up at him",
  cam_key="scan_close",
  idea="The predator punches in: he scans the water like a lifeguard for the next one to 'save'. The admiring hen at his feet looks up at him. Hold into the tonal turn.",
  place="P3 new bend (SCAN, cool morning)", size="close: head and chest 590 px; the hen 280 px", angle="slightly low",
  view="lizard three-quarter front-right, head turning left then right; the hen three-quarter back-left with cheek and eye, looking up", seen="Slightly low: the lizard's head and chest on the new rock, three-quarter front-right, chin up, PUBLIC, eyes on the water; the scan drawings: head turned left across the water (4 drawings on threes), hold, then right (4 drawings); the SPECKLED GREY HEN in the lower left, three-quarter from behind with her cheek and eye showing, looking up at him (this composition is the match cut into 35).",
  reason="Slightly low keeps him the guardian; the hen's upward eyeline at the lower left is the composition the lesson's first frame copies.",
  top="The river and the far bank (y 210-560).", middle="His eye x 600, y 700.", bottom="The hen (x 300, y 1080) and the rock to y 1240; the band holds the rock in shade.",
  eye="his scanning eye, then the hen looking up", faces="lizard: dutiful (PUBLIC); hen: admiring.", camera=C("locked", 1.00, 1.00, [540, 800], "LOCKED: the scan is the move"),
  beats=[B("drowning", 16, "swap", "the scan left (the first frame the 15 f window allows after the cut; the stressed vowel sits at the cut): head turns slowly across the water (4 drawings on threes), eyes first", sets=[("lizard", "scan_left")]),
         B("chicken", 26, "swap", "after a 20 f hold, the scan right (4 drawings on threes); hold into the breath before 'Psychologists'", sets=[("lizard", "scan_right")])],
  actors=[A("lizard", "scan_centre"), A("newhen", "ots_look_up")],
  state=ST("new", "morning", new_pile=0, garland="dead", belly=2),
  gag=G("G6b", "bathos: the lifeguard scan", "a predator scanning the river like a lifeguard for the next one to save", "none", 1.9, "drowning", "the lizard", "the new hen: admiring", True, "P", False, part="the scan"),
  device="MATCH CUT OUT: the composition (him high right, a small admirer low left looking up) becomes 35", match="35 copies this composition with the protector and YOU.", leave_out="A whistle, a lifeguard prop (the gag is the head turn only).",
  clear="Head y 540-860; the hen y 980-1200; the band holds the rock in shade.", choreo="Cold: 4 drawings each way on threes, 20 f holds at each end, no overshoot.", lit="the morning sun BEHIND him over the river (pale gold rim), cool fill",
  big_poses=["lizard close on the new rock, scan centre / left / right (9)", "speckled grey hen three-quarter back with cheek, looking up"],
  drawings=["NEW camera SCAN", "NEW lizard scan drawings (centre + 4 left + 4 right)", "NEW speckled grey hen OTS look-up"])

# --- 35-43 the lesson: people at a distance, the lizard as their shadow ---------------------------------------------------------------
PEOPLE = ("YOU (white ball head, round ball hands, golden-buff sweater with a black collar) and THE PROTECTOR (white ball head, a kind calm face, "
          "round ball hands, an olive cardigan with small pale-yellow rings), both adults, drawn redrawn for this camera")
shot(id=35, cut="Psychologists", section=6, batch="C", mood="lc_people_night", hero=("you+protector", .36), hero_ok="the lead: people at a distance; the two figures waist-up together fill 36 % of the width",
  cam="WALL_TWO (MATCH CUT from 34): a dusk street seen from across the pavement: THE PROTECTOR sits on a low garden wall upper right (where the lizard sat on the rock), YOU stands lower left looking up at him (where the admiring hen was), the same eyeline as 34",
  cam_key="wall_two",
  idea="The match cut says 'this is you' without a word: the admiring hen becomes a person looking up at a kind person on a wall. On 'name' the street lamp behind him comes on.",
  place="P4 street (WALL_TWO, dusk)", size="medium-wide two: the protector waist-up 300 px wide upper right, YOU waist-up 260 px lower left", angle="eye (across the pavement)",
  view="protector three-quarter front-left, looking down at her; YOU three-quarter back-right with cheek, eye and smile showing, looking up", seen="From across a quiet pavement at dusk: a low brick garden wall with a hedge behind, a terraced house wall beyond; THE PROTECTOR sits on the wall at the upper right, three-quarter front-left, ball hands on his knees, kind face looking down; YOU stands at the lower left, three-quarter from behind with her cheek, eye and a small smile in view, looking up at him (the eyeline of 34). The lamp drawing: the street lamp behind the wall lit, a warm pool on the pavement.",
  reason="A match cut is the cleanest bridge from fable to people; at a distance (lead) and at eye level the pair stays ordinary, never a scene of harm.",
  top="The house wall and the dusk sky (y 210-560).", middle="Protector's face x 700, y 640; YOU's face x 320, y 880.", bottom="The pavement and the wall's base to y 1240; the band holds the dark pavement.",
  eye="his kind face, then her upward look", faces="protector: kind; YOU: trusting.", camera=C("push", 1.00, 1.03, [540, 760], "slow push"),
  beats=[B("name", -2, "light", "the street lamp behind the wall comes on (light state latched, a warm pool eased 14 f)")],
  actors=[A("protector", "wall_sit_34FL"), A("you", "stand_look_up_34BR")],
  state=ST("street", "dusk_lamp"),
  gag=NOGAG(QS, "the lesson"), device="MATCH CUT from 34 (composition and eyeline)", match="34's composition; YOU's colours = Goldie's; his rings = the lizard's.",
  leave_out="Any harm, any argument, any child; any likeness; text on the street.", clear="Protector y 520-900; YOU y 760-1150; the band holds the dark pavement.",
  choreo="Sincere: eased 14 f, no overshoot; the lamp comes on as a light state (no flicker).", lit="the dusk sky BEHIND the house and the lamp BEHIND the wall (rims), cool blue fill",
  big_poses=["protector sitting on a low wall, three-quarter front-left", "YOU standing, three-quarter back with cheek, looking up"],
  drawings=["NEW THE STREET set (C: wall, hedge, house wall, lamp, pavement) + camera WALL_TWO", "NEW protector wall-sit", "NEW YOU stand look-up (three-quarter back with cheek)"])

shot(id=36, cut="Betrayal", section=6, peak="REVEAL (the protector's shadow is the lizard)", batch="C", mood="lc_people_night", hero=("protector", .32), hero_ok="the lead: people at a distance; the lizard shadow fills 70 % of the wall above them",
  cam="WALL_SHADOW: the reverse, from the lamp's side: the lit house wall fills the top two-thirds; THE PROTECTOR and YOU in the middle band, waist-up; on the wall behind them his shadow is the lizard's silhouette, huge",
  cam_key="wall_shadow",
  idea="'Betrayal blindness': what she sees is his kind face; what is behind him, on the wall, is the lizard. On 'blindness' she closes her eyes contentedly and leans her head on his arm, her back to the wall.",
  place="P4 street (WALL_SHADOW, night)", size="medium-wide: the pair waist-up 340 px; the shadow 760 px", angle="slightly low",
  view="protector three-quarter front-right; YOU three-quarter front-left, looking up at him", seen="From the lamp's side: the house wall lit warm, and across it, cast by the protector, the LIZARD_SHADOW: the monitor's head, long neck, sprawled front leg and a curve of tail in flat dark blue-black, sharp-edged, rising from his shoulders to the top of the frame; in the middle band THE PROTECTOR sits on the wall, three-quarter front-right, kind face, and YOU stands beside him three-quarter front-left looking up at his face; the lean drawing: her eyes closed, head resting on his arm, content.",
  reason="The front-and-back of THE ROCK in one frame: the kind face in front, the truth on the wall behind, and her eyes never on it. Slightly low lets the shadow tower. Dark field for the red BETRAYAL / BLINDNESS (lead).",
  top="The lizard shadow's head and neck on the wall (y 210-760).", middle="The pair: protector's face x 640, y 900; YOU's face x 380, y 960.", bottom="The shadow's body and the dark hedge base to the bottom; the band y 1290-1440 holds the DARK shadow and hedge.",
  eye="the shadow on the wall, then her face turned away from it", faces="protector: kind; YOU: content, then eyes closed (trust).",
  camera=C("pull", 1.04, 1.00, [540, 800], "slow pull back to show more of the shadow"),
  beats=[B("blindness", -1, "swap", "YOU closes her eyes contentedly and leans her head on his arm (latched, eased 14 f, no overshoot)", sets=[("you", "lean_eyes_closed")])],
  actors=[A("protector", "wall_sit_34FR"), A("you", "stand_look_up_34FL"), A("shadow", "lizard_shadow_wall")],
  state=ST("street", "night_lamp"),
  overlays=[TAG("tag_freyd96", "Freyd, 1996", first=True, phrase="Betrayal")],
  gag=NOGAG(QS, "the lesson"), device="REVEAL: LIZARD_SHADOW (the lesson's device); source tag Freyd, 1996", match="The shadow silhouette is the lizard's rock-sit profile; it returns in 39-43.",
  leave_out="Any harm; the shadow attacking; any text but the tag.", clear="Faces y 820-1040; the band y 1290-1440 holds the DARK lizard shadow and the hedge (luma under 90, r - b <= 10) behind the red BETRAYAL / BLINDNESS.",
  choreo="Sincere: one eased lean (14 f), no overshoot; the shadow stays perfectly still.", lit="the moon BEHIND the house (cool rims on the roof), the street lamp low at the left casting the shadow on the wall",
  big_poses=["protector seated, three-quarter front-right", "YOU looking up at him, three-quarter front-left", "YOU leaning, eyes closed", "LIZARD_SHADOW on a wall"],
  drawings=["NEW camera WALL_SHADOW (the street's lamp side)", "NEW LIZARD_SHADOW silhouette (lizard_cast, A)", "NEW protector + YOU from this side + the lean (3)"])

shot(id=37, cut="When we depend", section=6, batch="C", mood="lc_people_rain", hero=("you+protector", .36), hero_ok="the lead: people at a distance (a two-shot walking)",
  cam="STREET_WALK: across a wet night street, the pair walking along the far pavement under street lamps, YOU holding his sleeve with one ball hand",
  cam_key="street_walk",
  idea="'When we depend on someone': she walks holding his sleeve; he walks a half step ahead, sure and calm.",
  place="P4 street (STREET_WALK, night, first rain)", size="medium-wide: the pair waist-up 380 px", angle="eye (across the street)",
  view="both three-quarter front-left walking toward the left of frame", seen="Across a wet street at night: the pair on the far pavement, three-quarter front-left, walking; THE PROTECTOR a half step ahead, kind face forward; YOU beside him, one ball hand on his cardigan sleeve, looking up at him; lamps in a row receding; wet reflections on the road in front of them (lamp streaks, puddle rings).",
  reason="Across the street keeps the distance (lead); the hand on the sleeve is the whole idea of 'depend'.",
  top="House fronts and lit windows (y 210-560).", middle="Faces y 700-800.", bottom="The wet road with lamp reflections to the bottom; the band holds dark wet road.",
  eye="the hand on the sleeve, then her face", faces="YOU: reliant; protector: calm.", camera=C("push", 1.00, 1.03, [540, 760], "slow push"),
  actors=[A("protector", "walk_34FL"), A("you", "walk_hold_sleeve_34FL")],
  state=ST("street", "night_rain"),
  overlays=[TAG("tag_freyd13", "Freyd & Birrell, 2013", first=True, phrase="When we depend")],
  gag=NOGAG(QS, "the lesson"), device="source tag Freyd & Birrell, 2013 (to 3849)", match="The street of 35-36 from across the road.", leave_out="Any harm; brand signs.",
  clear="Faces y 680-820; hands y 860-960; the band holds dark wet road.", choreo="A walk cycle on threes, small; no beat.", lit="the street lamps BEHIND them (rims), cool rain light",
  big_poses=["the pair walking, she holds his sleeve"], drawings=["NEW camera STREET_WALK (wet road, lamps)", "NEW the pair walking (cycle 2)"])

shot(id=38, cut="to keep us safe", section=6, batch="C", mood="lc_people_rain", hero=("you+protector", .40), hero_ok="the lead: people at a distance (medium two-shot)",
  cam="UMBRELLA: a medium two-shot from slightly above, rain falling; he holds an umbrella over her; on 'safe' she tucks closer under it, smiling up",
  cam_key="umbrella_high",
  idea="'to keep us safe': the umbrella over her, the rain on it; she tucks in closer and smiles up at him.",
  place="P4 street (UMBRELLA, rain)", size="medium: the umbrella 520 px, the pair chest-up", angle="high (slightly above)",
  view="both three-quarter front, she looking up at him", seen="From slightly above: a dark umbrella held by THE PROTECTOR over both, rain streaks and drops bouncing off its rim (drawn), his kind face looking down at her; YOU three-quarter front looking up; the tuck drawing: she steps closer under the umbrella, shoulders up, smiling.",
  reason="Slightly high makes them small under the rain and the umbrella a roof; the protection is real-looking, which is the point.",
  top="The umbrella dome and the rain (y 210-620).", middle="Faces: protector x 620, y 720; YOU x 400, y 800.", bottom="Their coats and the wet pavement to y 1240; the band holds the dark wet pavement.",
  eye="the umbrella, then her smile", faces="YOU: safe, smiling; protector: kind.", camera=C("pull", 1.03, 1.00, [540, 760], "slow pull"),
  beats=[B("safe", -2, "swap", "she tucks closer under the umbrella, smiling up (latched, eased 14 f)", sets=[("you", "tuck_smile")])],
  actors=[A("protector", "umbrella_hold"), A("you", "under_umbrella")],
  state=ST("street", "night_rain"), overlays=[TAG("tag_freyd13", "Freyd & Birrell, 2013")],
  gag=NOGAG(QS, "the lesson"), device="source tag carried", match="The umbrella returns in 39-40.", leave_out="Any harm.",
  clear="Faces y 640-880; the band holds dark wet pavement.", choreo="Sincere: one eased swap; rain on loops.", lit="a street lamp BEHIND the umbrella (a warm rim on its edge), cool rain fill",
  big_poses=["protector holding an umbrella over YOU, from slightly above", "YOU tucked closer"], drawings=["NEW camera UMBRELLA", "NEW the umbrella (prop)", "NEW the pair under the umbrella + tuck (2)", "NEW rain streaks and drop bounces"])

shot(id=39, cut="we often", section=6, batch="C", mood="lc_people_rain", hero=("you", .42),
  cam="FACE_UMBRELLA: a medium-close of YOU under the umbrella, looking up and off frame at his face; behind her, on the lit wet wall, the lizard shadow's tail slides past on 'see'; she does not turn",
  cam_key="face_umbrella",
  idea="'we often can't see': her eyes are on his kind face; behind her, on the wall, the lizard's tail slides past. She never turns.",
  place="P4 street (FACE_UMBRELLA, rain)", size="medium-close: YOU chest-up 450 px", angle="eye",
  view="YOU three-quarter front-right, eyes up-right", seen="YOU chest-up under the dark umbrella's rim, three-quarter front-right, golden sweater, black collar, eyes up to the right (his face, off frame), a soft smile; behind her a lit wall with rain streaks; the tail drawing: the LIZARD_SHADOW's tail curving across the wall behind her head.",
  reason="Her eyeline away from the wall is the 'can't see'; we see what she does not. Eye level and close-ish is still respectful.",
  top="The umbrella rim and rain (y 210-420).", middle="Her eyes x 520, y 640; the wall behind.", bottom="Her sweater to y 1240; the band holds her dark collar and the shaded umbrella handle side (dark).",
  eye="her eyes, then the tail on the wall", faces="YOU: trusting.", camera=C("push", 1.00, 1.03, [520, 680], "slow push"),
  beats=[B("see", 0, "swap", "the lizard shadow's tail slides across the wall behind her (latched shadow drawing, eased 14 f path)", sets=[("shadow", "tail_on_wall")])],
  actors=[A("you", "umbrella_close_34FR"), A("shadow", "none")],
  state=ST("street", "night_rain"), overlays=[TAG("tag_freyd13", "Freyd & Birrell, 2013")],
  gag=NOGAG(QS, "the lesson"), device="LIZARD_SHADOW (tail)", match="YOU's colours as 35.", leave_out="Fear on her face (she does not know).",
  clear="Face y 480-820; the band holds her dark collar and shade.", choreo="Sincere: the tail slides on an eased path, no pop.", lit="the lamp BEHIND her (a warm rim on her head and the umbrella), cool fill",
  big_poses=["YOU close under the umbrella, three-quarter front-right"], drawings=["NEW camera FACE_UMBRELLA", "NEW YOU close under the umbrella", "NEW LIZARD_SHADOW tail drawing"])

shot(id=40, cut="the one hurting", section=6, batch="C", mood="lc_people_rain", hero=("you+protector", .30), hero_ok="the lead: people at a distance (the pair from high across the street; their faces read)",
  cam="STREET_SHADOW: high across the wet street: the pair under the umbrella in a lamp's pool; on the wet pavement their long shadows, and his is the lizard; on 'hurting' its head lowers over her shadow",
  cam_key="street_shadow",
  idea="'the one hurting us': on the wet pavement, the lizard-shaped shadow lowers its head over her shadow, while above, under the umbrella, she smiles at him.",
  place="P4 street (STREET_SHADOW, rain)", size="medium-wide from high: the pair 320 px; the shadows 700 px across the pavement", angle="high (from a first-floor window across the street)",
  view="the pair three-quarter front from above, faces up to each other", seen="From high across the street: the pair under the umbrella in the lamp's pool, faces visible (her smile up at him, his kind look down); on the wet pavement in front of them their two long shadows stretch toward us: hers a small person, his the LIZARD_SHADOW; the lower drawing: the lizard shadow's head lowered over her shadow's head (no jaws closing).",
  reason="High turns the pavement into the page where the truth is written; the shadows say what the faces hide. Nobody is shown hurt (factsheet).",
  top="The pair under the umbrella in the lamp pool (y 260-720).", middle="The shadows on the wet pavement (y 760-1200).", bottom="Wet road and reflections; the band holds dark wet road.",
  eye="the faces, then the shadows", faces="YOU: happy; protector: kind.", camera=C("push", 1.00, 1.03, [540, 900], "slow push"),
  beats=[B("hurting", -2, "swap", "the lizard shadow's head lowers over her shadow (latched shadow drawing, eased 14 f, no jaws)", sets=[("shadow", "lizard_shadow_lower")])],
  actors=[A("protector", "umbrella_high_view"), A("you", "umbrella_high_view"), A("shadow", "lizard_shadow_ground")],
  state=ST("street", "night_rain"), overlays=[TAG("tag_freyd13", "Freyd & Birrell, 2013", out=3849)],
  gag=NOGAG(QS, "the lesson"), device="LIZARD_SHADOW (on the ground); the tag ends at 3849 (end of 'us')", match="The umbrella and lamp of 38.", leave_out="Jaws closing, any harm.",
  clear="The pair y 300-700; shadows y 760-1220; the band holds dark wet road.", choreo="Sincere: one eased shadow swap; rain loops.", lit="the street lamp BEHIND the pair (their shadows cast toward us), cool rain fill",
  big_poses=["the pair under the umbrella from high", "LIZARD_SHADOW on the ground + lowered (2)"], drawings=["NEW camera STREET_SHADOW", "NEW the pair from high", "NEW LIZARD_SHADOW on the ground + head lowered (2)"])

shot(id=41, cut="It happens", section=6, batch="C", mood="lc_window", hero=("you", .30), hero_ok="the lead: homes seen from a distance (a lit curtained window); YOU's face at the glass is the face",
  cam="HOME: a front door and one lit curtained window at night, from across the street; YOU at the window, face at the glass looking up at someone beside her; on 'homes' a lamp inside comes on and the lizard's shadow lands on the curtain beside her",
  cam_key="home_window",
  idea="'in homes': an ordinary lit window; YOU's face at the glass; on 'homes' the lamp inside comes on and the shadow on the curtain is the lizard.",
  place="P5 a home (night)", size="medium-wide: the window 620 px; YOU chest-up 320 px", angle="eye (across the street)",
  view="YOU three-quarter front-left at the glass", seen="Across a dark street: a plain front door with a step and a lit window beside it, a pale curtain half drawn; YOU chest-up behind the glass, three-quarter front-left, looking up and to the right at someone off the curtain; the lamp drawing: the room's lamp on, and on the curtain beside her the LIZARD_SHADOW's head and neck.",
  reason="From across the street (factsheet: a lit curtained window, no scene of abuse); the face at the glass keeps the shot human.",
  top="The roof edge and a dark sky (y 210-460).", middle="The window, YOU's face x 420, y 760; the shadow x 700, y 700.", bottom="The door step and dark garden to y 1240; the band holds the dark garden.",
  eye="her face, then the shadow on the curtain", faces="YOU: ordinary, trusting.", camera=C("push", 1.00, 1.04, [540, 760], "slow push"),
  beats=[B("homes", -2, "light", "the lamp inside comes on; the lizard's shadow lands on the curtain (latched light state + shadow drawing)", sets=[("shadow", "lizard_shadow_curtain")])],
  actors=[A("you", "window_34FL"), A("shadow", "none")],
  state=ST("home", "night_window"), overlays=[TAG("tag_smith14", "Smith & Freyd, 2014", first=True, phrase="homes")],
  gag=NOGAG(QS, "the lesson"), device="LIZARD_SHADOW (curtain); source tag Smith & Freyd, 2014", match="YOU's colours as 35.", leave_out="Family scenes of harm; any child; house numbers.",
  clear="Face y 680-860; the band holds the dark garden.", choreo="Sincere: the lamp a latched light state, eased glow 14 f.", lit="the lamp inside BEHIND the curtain (the warm window), cool night outside",
  big_poses=["YOU at a window, three-quarter front-left"], drawings=["NEW HOME set (door, lit curtained window) + camera", "NEW YOU at the window", "NEW LIZARD_SHADOW on a curtain"])

shot(id=42, cut="in offices", section=6, batch="C", mood="lc_office", hero=("you", .32), hero_ok="the lead: offices seen through a frosted door from the corridor; YOU's face through the clear strip is the face",
  cam="OFFICE: a frosted-glass office door from the corridor, a blank lanyard hanging on its handle; through the door's clear strip, YOU at a desk looking up; on the frosted glass the lizard's shadow",
  cam_key="office_door",
  idea="'in offices': the same shape behind a different door: a frosted office door, YOU at the desk behind it looking up, the lizard's shadow on the glass.",
  place="P6 an office (cool)", size="medium: the door 700 px; YOU chest-up 340 px through the strip", angle="eye (corridor)",
  view="YOU three-quarter front-right through the glass", seen="From the corridor: a frosted-glass door with a vertical clear strip; a blank lanyard card on its handle (no words); through the clear strip YOU at a desk, chest-up, three-quarter front-right, looking up; on the frosted glass the LIZARD_SHADOW's head and shoulders, cast from inside, soft-edged.",
  reason="A door between us keeps the distance; the frosted glass shows only the shape, which is the idea.",
  top="The corridor ceiling lights (y 210-420).", middle="YOU's face x 460, y 720; the shadow x 640, y 620.", bottom="The door's lower panel and the corridor floor to y 1240; the band holds the dark lower door panel.",
  eye="the shadow, then her face", faces="YOU: attentive, trusting.", camera=C("pull", 1.03, 1.00, [540, 760], "slow pull"),
  actors=[A("you", "desk_look_up_34FR"), A("shadow", "lizard_shadow_frosted")],
  state=ST("office", "office_cool"), overlays=[TAG("tag_smith14", "Smith & Freyd, 2014")],
  gag=NOGAG(QS, "the lesson"), device="LIZARD_SHADOW (frosted glass); the tag carried, ending on the cut to 43 ('even')", match="The shadow silhouette as 36.", leave_out="Logos, names on the door, any text on the lanyard.",
  clear="Face y 640-820; the band holds the dark lower door panel.", choreo="No beat (1.05 s); a slow pull.", lit="the office light BEHIND the frosted glass (the glow and the shadow), cool corridor",
  big_poses=["YOU at a desk seen through a clear strip"], drawings=["NEW OFFICE door set + camera", "NEW YOU at the desk (through glass)", "NEW LIZARD_SHADOW on frosted glass"])

shot(id=43, cut="even in whole", section=6, batch="C", mood="lc_building", hero=("crowd", .30), hero_ok="the one wide of the lesson: a plain building with tiny people on its steps (their faces turned up read)",
  cam="BUILDING: a plain columned building at dusk, no flag, no emblem, no words, from low across a square; small ball-head people on the steps looking up; on 'countries' the lights below come on and the lizard's shadow stretches up the columns",
  cam_key="building_low",
  idea="'even in whole countries': a generic seat of power, faceless; on 'countries' floodlights come on from below and the lizard's shadow climbs its front, over the small people looking up.",
  place="P7 a plain columned building (dusk)", size="wide: the building 1000 px; people 60-90 px", angle="low (across the square)",
  view="the building front-on but tilted up from low; the people three-quarter front, faces up", seen="From low across an empty square at dusk: a plain stone building with six columns and wide steps, NO FLAG, no emblem, no words, no statue; small ball-head people standing on the steps, faces turned up to the building; the lights drawing: floodlights in the steps come on and the LIZARD_SHADOW stretches up across the columns and the pediment.",
  reason="Low makes the building power; the people small (the one planned wide); no real country, building or leader (lead, factsheet).",
  top="The pediment and the dusk sky (y 210-560).", middle="The columns and the climbing shadow (y 560-1050).", bottom="The steps with the small people (y 1050-1240); the square below; the band holds the dark square.",
  eye="the shadow climbing, then the small faces", faces="the people: looking up, trusting.", camera=C("push", 1.00, 1.03, [540, 760], "slow push"),
  beats=[B("countries", -1, "light", "floodlights below come on; the lizard's shadow stretches up the columns (latched light state + shadow drawing)", sets=[("shadow", "lizard_shadow_building")])],
  actors=[A("crowd", "steps_look_up"), A("shadow", "none")],
  state=ST("building", "dusk_flood"),
  gag=NOGAG(QS, "the lesson (no tag: analogy, not studied as such)"), device="LIZARD_SHADOW (building)", match="The shadow as 36.", leave_out="Flags, emblems, words, statues, any real building, country or leader.",
  clear="Building y 210-1050; people y 1050-1200; the band holds the dark square.", choreo="Sincere: the floodlights a latched light state with a 14 f glow.", lit="the dusk sky BEHIND the building (a cool rim on the pediment), then floodlights from below",
  big_poses=["the columned building from low", "small people on the steps looking up"], drawings=["NEW BUILDING set + camera", "NEW small people on the steps (8-12)", "NEW LIZARD_SHADOW climbing a building"])

# --- 44-55 the new flock carries the lesson; the payoff -------------------------------------------------------------------------------
shot(id=44, cut="They don't need", section=7, batch="C", mood="lc_new_dusk", hero=("lizard", .52),
  cam="STILL_LOW: low at the foot of the new rock at dusk, the lizard lying still on top, PUBLIC, a new fresh daisy chain round his neck; the new flock pecking close around the rock, unafraid; on 'fight' one slow blink",
  cam_key="still_low",
  idea="'They don't need to fight you': he never moves. The new flock pecks right up to his claws; the menace is the stillness. One slow blink.",
  place="P3 new bend (STILL_LOW, dusk)", size="medium: head and chest 560 px; hens 200-260 px around the rock", angle="low",
  view="lizard three-quarter front-right, lying flat; hens three-quarter front", seen="Low at the foot of the new rock at dusk: the lizard lying flat along its top, three-quarter front-right, PUBLIC face, a NEW FRESH daisy chain round his neck (the new flock's gift); new hens pecking around the rock's foot, one right by his front claws; the blink drawing: lids closed (3 f), then open.",
  reason="Low under him keeps him powerful without a single threat pose; the fresh garland says the cycle has started again.",
  top="The violet-orange dusk sky and bamboo (y 210-520).", middle="His eye x 600, y 700.", bottom="Hens pecking at the rock's foot (y 960-1230); the band holds the shaded bank.",
  eye="his still face, then the hen at his claws", faces="lizard: kind (PUBLIC), still; hens: unafraid.", camera=C("push", 1.00, 1.03, [560, 760], "very slow push"),
  beats=[B("fight", 8, "swap", "one slow blink (lids closed 3 f, then open); nothing else moves", sets=[("lizard", "still_blink")])],
  actors=[A("lizard", "rock_lie_public_34FR"), A("newflock", "peck_round_rock")],
  state=ST("new", "dusk", new_pile=0, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the lesson"), device="the new garland (the cycle restarts)", match="The new rock as 33; the garland 'fresh2' from here.", leave_out="Any fight pose.",
  clear="Head y 560-860; hens y 960-1220; the band holds the shaded bank.", choreo="Sincere: stillness; one blink; breathing.", lit="the dusk sky BEHIND the new rock (a violet-orange rim on his spine), cool shade in front",
  big_poses=["lizard lying still on the new rock, PUBLIC, from low", "new flock pecking round the rock"], drawings=["NEW camera STILL_LOW + light state dusk (new site)", "NEW lizard rock lie PUBLIC + blink (2)", "NEW the fresh2 daisy chain", "NEW new flock pecking round the rock"])

shot(id=45, cut="They only need", section=7, batch="C", mood="lc_new_dusk", hero=("lizard", .40), hero_ok="from high, the lizard and the roosting flock round him share the frame (his head and chest 40 %)",
  cam="ROOST_FOOT: high over the new rock at late dusk: the new flock settles to roost around its foot; on 'believe' one hen tucks in against his tail to sleep",
  cam_key="roost_high",
  idea="'They only need you to believe': the flock beds down around the rock as if it were the safest place on the bank; one hen tucks in against his tail.",
  place="P3 new bend (ROOST_FOOT, late dusk)", size="medium from high: his body 700 px on the rock; hens 160-220 px", angle="high (looking down 45 degrees)",
  view="lizard from above three-quarter, head turned up to the lens side; hens three-quarter front, settling", seen="From high: the new rock with the lizard along it, head turned toward the lens so the eye reads, the fresh2 garland; the new flock settling in a ring round the rock's foot, fluffing; the tuck drawing: one red-brown hen pressed against his tail, eyes closed.",
  reason="High shows the ring of trust around the danger as a shape; the tuck is the belief in one picture.",
  top="The far bank and the hen house (y 210-460).", middle="His head x 620, y 620; the ring of hens y 760-1150.", bottom="Hens at the rock's foot to y 1230; the band holds the dark bank.",
  eye="his eye, then the hen at his tail", faces="lizard: kind; the tucked hen: trusting.", camera=C("pull", 1.03, 1.00, [540, 800], "slow pull"),
  beats=[B("believe", -2, "swap", "one hen tucks in against his tail to sleep (latched)", sets=[("newflock", "ring_roost_tuck")])],
  actors=[A("lizard", "rock_lie_top_view"), A("newflock", "ring_roost")],
  state=ST("new", "late_dusk", new_pile=0, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the lesson"), device="none", match="The new rock as 33, 44.", leave_out="Any human gesture.", clear="Head y 540-720; hens y 760-1230; the band holds the dark bank.",
  choreo="Sincere: eased 14 f, no overshoot.", lit="the last dusk light BEHIND the far bank (rims), blue shade", big_poses=["lizard on the rock from high", "the ring of hens roosting + the tuck"],
  drawings=["NEW camera ROOST_FOOT", "NEW lizard on the rock seen from high", "NEW new flock ring roost + tuck (2)"])

shot(id=46, cut="protecting", section=7, batch="C", mood="lc_new_night", hero=("lizard", .50),
  cam="MOON_GUARD: low under the new rock at night, the lizard sitting up chin high against the moon like a guardian, the flock asleep round his feet",
  cam_key="moon_guard",
  idea="'protecting you': the image they believe: a dark guardian against the moon, chin up, the flock asleep at his feet.",
  place="P3 new bend (MOON_GUARD, night)", size="medium: head and chest 540 px", angle="low",
  view="lizard three-quarter front-left, chin up (the rock-sit PUBLIC pose); hens asleep", seen="Low under the rock: the lizard in the rock-sit PUBLIC pose (the drawing of 8 and 33 from this camera), chin up, dark against a big moon with a silver rim, the fresh2 garland; the sleeping new flock in a dark heap round the rock's base, heads tucked.",
  reason="Low against the moon is the hero image of 6, now as the lie: grand and calm. A dark, cool field for the red PROTECTING (lead).",
  top="The moon and his head (y 210-700).", middle="His chest and the rock (y 700-1100).", bottom="The sleeping flock and the rock's base in DARK blue shadow to the bottom; the band y 1290-1440 holds the dark rock base and sleeping shapes.",
  eye="his silhouette, then the sleeping flock", faces="lizard: kind, watchful; hens: asleep.", camera=C("push", 1.00, 1.03, [540, 700], "slow push"),
  actors=[A("lizard", "rock_sit_public_low"), A("newflock", "asleep_heap")],
  state=ST("new", "night", new_pile=0, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the lesson"), device="none", match="The rock-sit pose of 8, 33.", leave_out="Glowing eyes.",
  clear="Head y 300-640; the band y 1290-1440 holds the DARK cool rock base and sleeping shapes behind the red PROTECTING (luma under 90, r - b <= 10).",
  choreo="Sincere: stillness and breathing; a slow push.", lit="the moon BEHIND him (a silver rim), deep blue night (mean >= 30)", big_poses=["lizard rock-sit PUBLIC from low against the moon", "the new flock asleep heap"],
  drawings=["NEW camera MOON_GUARD + light state night (new site)", "NEW lizard rock-sit from low", "NEW new flock asleep heap"])

shot(id=47, cut="Then they take", section=7, batch="C", mood="lc_new_night", hero=("lizard", .44),
  cam=NRCAM + "; night: on 'safety' a feather drifts down into the NEW hollow, the first of a new pile", cam_key="nr_cam",
  idea="'your safety': the back of the new rock, the honest side again; on 'safety' a feather drifts down into the new hollow. The pile starts over.",
  place="P3 new bend (NR_CAM, night)", size="as 8 (at the new rock)", angle="low (NR_CAM)", view="as 8",
  seen=NRCAM + ". Night: the new hollow empty at the cut; on the beat ONE red-brown feather drifts down on a drawn path and lands in it.",
  reason="The same composition as R_CAM at a new rock: the device repeats because the pattern repeats (Stark: the slow taking).",
  top="The new flock behind, asleep, and the moon (y 210-640).", middle="The lizard on the new rock (y 560-1230).", bottom="The new hollow (front-left above y 1230); the band holds dark wet stones.",
  eye="the falling feather", faces="lizard: content, PUBLIC (to the flock).", camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (NR_CAM)"),
  beats=[B("safety", 9, "move", "a red-brown feather drifts down into the new hollow and settles (drawn path, 20 f)", sets=[("newrock", "back_newpile1")])],
  actors=[A("lizard", "rock_sit_public"), A("newflock", "behind_asleep"), A("newrock", "back_newpile0")],
  state=ST("new", "night", new_pile=1, garland="fresh2", belly=1),
  overlays=[TAG("tag_stark07", "Stark, 2007", first=True, phrase="Then they take")],
  gag=NOGAG(QS, "the lesson"), device="RUNNING DEVICE R7: the NEW pile; source tag Stark, 2007", match="R_CAM's composition (8) at the new rock; 50 and 53-54 return here.", leave_out="Counting.",
  clear="As 8: rock y 740-1230, the new hollow y 1080-1230; the band y 1290-1440 holds dark wet stones.", choreo="Sincere: the feather on a drawn path; locked.", lit="the moon BEHIND the new flock (rims), blue night",
  big_poses=["REUSE rock_sit_public from NR_CAM"], drawings=["NEW camera NR_CAM (the new rock's back) + night", "NEW the new rock back + new hollow (new_pile 0-1)", "NEW falling feather path"])

shot(id=48, cut="your freedom", section=7, batch="C", mood="lc_new_night", hero=("hen", .36), hero_ok="the hen's face behind the gate's gaps (36 %); the gate is the subject",
  cam="GATE: eye level at the new bamboo hen house: its woven gate ajar, a hen's face looking out through a gap; on 'freedom' the gate swings shut on its own and the latch drops",
  cam_key="gate_eye",
  idea="'your freedom': the gate swings shut by itself with the hens inside; one hen's face behind the woven gaps.",
  place="P3 new bend (GATE, night)", size="medium: the gate 700 px; the hen's head 300 px", angle="eye (hen height)",
  view="the gate front-on, a hen three-quarter front behind it", seen="Eye level: the new bamboo-and-thatch hen house on short stilts, its plank ramp, the woven gate ajar; a hen's face (white crest, speckled grey) looking out through the gap; the shut drawing: the gate closed, the wooden latch dropped, her face now behind the woven gaps.",
  reason="Eye level at the hen's height: the closing gate is her world getting smaller.",
  top="The thatch eave (y 210-460).", middle="The gate and her face x 540, y 760.", bottom="The ramp and the ground to y 1240; the band holds the dark ground under the stilts.",
  eye="the gate, then her face behind it", faces="hen: unaware.", camera=C("push", 1.00, 1.03, [540, 760], "slow push"),
  beats=[B("freedom", 11, "swap", "the gate swings shut on its own and the latch drops (2 latched drawings: swinging, shut)", sets=[("gate", "shut")])],
  actors=[A("gate", "ajar"), A("newhen", "gate_peek")],
  state=ST("new", "night", new_pile=1, garland="fresh2", belly=1), overlays=[TAG("tag_stark07", "Stark, 2007")],
  gag=NOGAG(QS, "the lesson"), device="source tag carried", match="The new hen house as 33.", leave_out="Any person or hand closing it.",
  clear="Face y 660-880; the band holds the dark ground under the stilts.", choreo="Sincere: two latched gate drawings, no bounce.", lit="the moon BEHIND the hen house (a rim on the thatch), cool fill",
  big_poses=["the gate ajar with a hen's face", "the gate shut"], drawings=["NEW camera GATE", "NEW the new hen house gate (ajar, swinging, shut: 3)", "NEW speckled grey hen behind the gate"])

shot(id=49, cut="your self-worth", section=7, batch="C", mood="lc_new_night", hero=("hen", .42),
  cam="REFLECT: low at the river's edge at night: a hen drinking, her reflection in the still water below her; on 'self-worth' ripples break the reflection and it is gone while she still drinks",
  cam_key="reflect_low",
  idea="'your self-worth': a hen drinks; her reflection in the water breaks up and is gone, and she does not notice.",
  place="P3 new bend (REFLECT, night)", size="close: the hen 420 px; the reflection 420 px", angle="low (the waterline)",
  view="hen in profile, drinking; the reflection mirrored", seen="Low at the waterline: a red-brown hen in profile drinking at the river edge, the moonlit water below her holding her clear reflection; the break drawings: ripples spread through the reflection (latched drawing 1), then the water shows only the moon's streak and no hen (latched drawing 2) while she still drinks.",
  reason="Low at the water makes the reflection half the frame; its loss is the idea, drawn as two latched states (never a dissolve).",
  top="Reeds and the moonlit far bank (y 210-560).", middle="The hen x 520, y 760.", bottom="The water and the reflection (y 900-1240); the band holds dark river water.",
  eye="the hen, then the empty water", faces="hen: unaware.", camera=C("pull", 1.03, 1.00, [540, 900], "slow pull"),
  beats=[B("self-worth", 23, "swap", "ripples break the reflection, then the water holds no hen (2 latched drawings 6 f apart)", sets=[("reflection", "gone")])],
  actors=[A("newhen2", "drink_profile"), A("reflection", "clear")],
  state=ST("new", "night", new_pile=1, garland="fresh2", belly=1), overlays=[TAG("tag_stark07", "Stark, 2007")],
  gag=NOGAG(QS, "the lesson"), device="source tag carried, ending on the cut at 'nobody' (4699)", match="Night river palette as 46.", leave_out="A dissolve on the reflection (latched states only).",
  clear="Hen y 640-900; the band holds dark river water.", choreo="Sincere: two latched water states; the drinking on loops.", lit="the moon BEHIND the hen (a rim), its streak on the water",
  big_poses=["a hen drinking in profile with her reflection"], drawings=["NEW camera REFLECT", "NEW red-brown hen drinking (profile)", "NEW reflection clear / broken / gone (3)"])

shot(id=50, cut="nobody", section=7, batch="C", mood="lc_bluehour", hero=("lizard", .44), rhyme_ok=None,
  cam=NRCAM + "; blue hour: the new flock on its log all facing the river (and the lens), nobody looking at the rock", cam_key="nr_cam",
  idea="'and nobody looks at them': the new flock faces the river, waiting for the next rescue; nobody looks at the rock. On 'looks' the lizard's eye opens and slides over them.",
  place="P3 new bend (NR_CAM, blue hour)", size="as 47", angle="low (NR_CAM)", view="as 47; the hens front, facing the river and the lens",
  seen=NRCAM + ". Blue hour: the new flock on its log facing the river and the lens, eyes on the water, none on the rock; the new pile in the hollow (two feathers); the eye drawing: the lizard's eye opens and slides across the flock.",
  reason="The same lens as 47 a little later: the pile has grown, the flock still faces away.",
  top="The new flock facing us, the pale band of the horizon (y 210-640).", middle="The lizard on the new rock.", bottom="The new pile (two feathers); the band holds dark wet stones.",
  eye="the hens' faces, then his opening eye", faces="hens: waiting for the river; lizard: watchful.", camera=C("locked", 1.00, 1.00, [540, 960], "LOCKED (NR_CAM)"),
  beats=[B("looks", 2, "swap", "his eye opens and slides across the flock (eyes only, latched, eased 10 f)", sets=[("lizard", "eye_slide_flock")])],
  actors=[A("lizard", "rock_sit_public_eyes_half"), A("newflock", "log_facing_river"), A("newrock", "back_newpile2")],
  state=ST("new", "bluehour", new_pile=2, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the lesson (no tag: 'nobody' overclaims)"), device="R7 continued", match="NR_CAM as 47.", leave_out="Counting.",
  clear="As 47: rock y 740-1230; the band y 1290-1440 holds dark wet stones.", choreo="Sincere: one eye move.", lit="the blue pre-dawn sky BEHIND the flock (cool rims), no sun",
  big_poses=["new flock on the log facing the river", "lizard eye slide"], drawings=["NEW NR_CAM light state bluehour", "NEW new flock on the log facing the river", "NEW new pile stage 2", "NEW lizard eye slide (rock-sit)"])

shot(id=51, cut="We even run", section=7, batch="C", mood="lc_bluehour", hero=("hen", .42),
  cam="REEDS_RUN: low at the reeds: a splash (a fish jumping) startles the speckled grey hen; on 'run' she runs toward the rock off frame right",
  cam_key="reeds_run",
  idea="'We even run to them': a splash startles a hen, and the safe place she runs to is the lizard.",
  place="P3 new bend (REEDS_RUN, blue hour)", size="close: the hen 420 px", angle="eye (hen height)",
  view="hen three-quarter front-left startled, then running right in three-quarter", seen="Low by the reeds: a small fish leaps with a splash behind (drawn); the SPECKLED GREY HEN with the white crest startles (feathers up, eyes wide); the run drawing: wings half out, legs mid-stride, running right toward the rock off frame.",
  reason="Low at hen height makes the startle big and the flight urgent.", top="Reeds and the splash (y 210-600).", middle="The hen x 480, y 800.", bottom="Mud and reed stems to y 1240; the band holds dark mud.",
  eye="the splash, then the hen running", faces="hen: startled.", camera=C("push", 1.00, 1.03, [540, 800], "slow push"),
  beats=[B("run", -2, "swap", "she runs toward the rock (latched run drawing)", sets=[("newhen", "run_right")])],
  actors=[A("newhen", "startle"), A("splash", "fish_jump")],
  state=ST("new", "bluehour", new_pile=2, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the lesson (no tag: Main & Hesse dropped by the lead)"), device="none", match="The speckled grey hen of 33-34.", leave_out="A child or a person (factsheet: chickens run to the lizard).",
  clear="Hen y 640-1000; the band holds dark mud.", choreo="Sincere: one latched run drawing; the fish on a drawn path.", lit="the blue pre-dawn sky BEHIND the reeds (cool rims)",
  big_poses=["speckled grey hen startled", "speckled grey hen running"], drawings=["NEW camera REEDS_RUN", "NEW the hen startle + run (2)", "NEW fish jump splash"])

shot(id=52, cut="them for help", section=7, batch="C", mood="lc_bluehour", hero=("lizard", .52),
  cam="CHIN_TUCK: close at the foot of the new rock: the hen tucked in under the lizard's chin; on 'help' he lifts his head over her kindly, the rescue pose's chin-up on land",
  cam_key="chin_tuck",
  idea="'for help': she tucks herself under his chin; he lifts his head over her, the hero's chin-up from the river, now on land.",
  place="P3 new bend (CHIN_TUCK, blue hour)", size="close: head and chest 580 px; the hen 260 px", angle="low (the hen's height, looking up at his raised chin)",
  view="lizard three-quarter front-right; the hen three-quarter front under his chin", seen="Close at the rock: the lizard's head and chest, three-quarter front-right, PUBLIC face, fresh2 garland; the speckled grey hen pressed in under his chin, eyes closed, relieved; the lift drawing: his chin raised high over her, eyes half closed, kind (the chin-up of THE RESCUE POSE).",
  reason="Eye level and close: comfort and danger in one shape; the chin-up rhymes the rescue.",
  top="The blue sky (y 210-460).", middle="His eye x 560, y 640; the hen x 480, y 920.", bottom="His chest and the rock to y 1240; the band holds dark rock.",
  eye="the tucked hen, then his lifted chin", faces="hen: relieved; lizard: kind.", camera=C("pull", 1.03, 1.00, [540, 760], "slow pull"),
  beats=[B("help", -2, "swap", "he lifts his head over her, chin up (latched, eased 14 f, no overshoot)", sets=[("lizard", "chin_up_over_hen")])],
  actors=[A("lizard", "rock_foot_close_public"), A("newhen", "tucked_under_chin")],
  state=ST("new", "bluehour", new_pile=2, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the lesson"), device="RHYME: the rescue pose's chin-up (2)", match="The chin-up of 2; the hen of 33, 51.", leave_out="A tongue, a jaw opening.",
  clear="Head y 500-800; hen y 820-1060; the band holds dark rock.", choreo="Sincere: one eased swap.", lit="the blue pre-dawn sky BEHIND him (a cool rim on the crest)",
  big_poses=["lizard close at the rock's foot, hen tucked under his chin", "chin lifted over her"], drawings=["NEW camera CHIN_TUCK", "NEW lizard close + chin-up over the hen (2)", "NEW hen tucked under the chin"])

shot(id=53, cut="The chickens never", section=7, batch="A", mood="lc_bluehour", hero=("lizard", .40), hero_ok="the payoff wide-ish: the flock in front 200-280 px each, the lizard on the rock behind them 40 %",
  cam="NR_CAM_WIDE: the payoff composition, low from the river side: the new flock in the foreground on the sand facing the river and the lens, their backs to the rock; behind them the new rock with the lizard on top and the new pile in its hollow",
  cam_key="nr_cam_wide",
  idea="'The chickens never looked at who was': every hen faces the river, toward us, waiting for the next rescue; behind them, the one they never look at. On 'looked' he raises his head.",
  place="P3 new bend (NR_CAM_WIDE, blue hour)", size="medium-wide: hens 200-280 px in front; the lizard's head and chest 420 px behind", angle="low (the river edge)",
  view="hens front three-quarter facing the lens; the lizard three-quarter front on the rock", seen="Low from the river edge: six to eight new hens on the sand in the lower foreground, front three-quarter, looking past the lens at the river, calm; behind them THE NEW ROCK with the lizard on top, three-quarter front, PUBLIC face, and the new pile (two feathers) in its hollow between the hens' legs; the raise drawing: his head up, chin high.",
  reason="The hens face us so their blindness has faces (never blank backs); the lizard looms behind them: we look at him for them.",
  top="The pale horizon band and his head (y 210-620).", middle="The rock and the lizard (y 620-1000); hens' heads y 900-1150.", bottom="Hens' bodies and the wet sand to y 1240; the band holds the hens' shaded chests (no faces) and dark sand.",
  eye="the hens' faces, then him behind them", faces="hens: waiting, calm; lizard: kind.", camera=C("push", 1.00, 1.03, [540, 760], "slow push toward the rock"),
  beats=[B("looked", 0, "swap", "he raises his head on the rock, chin high (latched, eased 12 f)", sets=[("lizard", "rock_sit_public_chin_high")])],
  actors=[A("lizard", "rock_sit_public_front"), A("newflock", "front_facing_river")],
  state=ST("new", "bluehour", new_pile=3, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the payoff (sincere)"), device="RUNNING DEVICE R8 (payoff set-up)", match="The rock-sit of 8, 33, 46; the pile of 47, 50.", leave_out="Hens looking at the rock.",
  clear="Hens' faces y 900-1150; the band y 1290-1440 holds shaded chests and dark sand (cool).", choreo="Sincere: one eased swap; a slow push.", lit="the blue pre-dawn sky BEHIND the rock (a cool rim on him), no warm light",
  big_poses=["the new flock facing the lens", "lizard on the new rock, PUBLIC, chin high (front)"], drawings=["NEW camera NR_CAM_WIDE (river side, flock in front)", "NEW new flock front row facing the lens", "NEW new pile stage 3", "NEW lizard chin-high drawing"])

shot(id=54, cut="sitting on the rock", section=7, batch="A", mood="lc_bluehour", hero=("lizard", .48), rhyme_ok=None,
  cam="NR_CAM_PUSH: the same payoff lens pushing in over the hens' heads toward the rock and the lizard; the pile in the hollow catches the first cold light on 'rock'",
  cam_key="nr_cam_push",
  idea="'sitting on the rock.': the lens does what the hens never did: it goes to him. On 'rock' the pile at his feet catches the first cold light.",
  place="P3 new bend (NR_CAM_PUSH, blue hour)", size="medium: his head and chest 520 px at the end of the push", angle="low",
  view="lizard three-quarter front-left on the rock, looking down at the flock", seen="The 53 lens pushed in: the hens' heads at the bottom edge (y 1050-1230), the rock and the lizard filling the middle, three-quarter front-left, looking down at the flock, PUBLIC; the pile in the hollow at the rock's foot; the glint drawing: a cold pale glint along the pile's feather edges.",
  reason="The push is the viewer looking for the first time; the night-blue field keeps the red ROCK readable (lead: never a warm sunset).",
  top="The pale horizon band (y 210-460).", middle="His face x 560, y 620; the rock y 700-1150.", bottom="The pile and the hens' heads (y 1000-1230); the band y 1290-1440 holds COOL DARK rock base and wet sand.",
  eye="his face, then the pile", faces="lizard: kind (PUBLIC), looking down at them.", camera=C("push", 1.00, 1.10, [540, 700], "the payoff push, eased, about 5 % a second, then settled 30 f before the cut"),
  beats=[B("rock", -2, "light", "the first cold light catches the pile's feather edges (light state, eased 14 f)")],
  actors=[A("lizard", "rock_sit_public_look_down"), A("newflock", "heads_bottom_edge"), A("newrock", "front_newpile3")],
  state=ST("new", "bluehour", new_pile=3, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the payoff"), device="R8: the payoff push", match="53's lens.", leave_out="Warm light.",
  clear="Face y 520-760; hens' heads y 1050-1230; the band y 1290-1440 holds the COOL DARK rock base and wet sand behind the red ROCK (luma under 90, r - b <= 10).",
  choreo="Sincere: the push eased in and out, still 30 f before the cut; the glint eased 14 f.", lit="the blue pre-dawn sky BEHIND the rock (cool rim), the first pale light on the pile",
  big_poses=["lizard on the rock looking down at the flock, three-quarter front-left"], drawings=["NEW camera NR_CAM_PUSH (push from 53)", "NEW lizard rock-sit look-down", "NEW pile glint light state"])

shot(id=55, cut="Now you will", section=7, peak="LAST FRAME (he looks back)", batch="A", mood="lc_bluehour", hero=("lizard", .56),
  cam="LENS_TURN: a close three-quarter of the lizard on the new rock looking at the flock off frame left; on 'you' his eyes slide to the lens, on 'will' his head has turned and he looks straight at us, the public smile not quite forming; held to the card",
  cam_key="lens_turn",
  idea="'Now you will.': the viewer is the first one who looks at him, and he looks back. The kind smile does not quite form.",
  place="P3 new bend (LENS_TURN, blue hour)", size="close: head and chest 600 px", angle="eye (the lens at his eye)",
  view="lizard three-quarter front-left -> front, eyes to the lens", seen="Close at his eye height: the lizard's head and chest on the new rock, three-quarter front-left, looking left at the flock, the fresh2 garland, blue hour behind; the eye drawing: amber eyes slid to the lens; the turn drawings (head yaw 64, 50, 38, 30, 26 degrees, 2 f apart, ease out): his head turned to us, eyes on the lens, catchlight on, the mouth line's kind curve only half there. Held still.",
  reason="The look to camera (1 in the video) is the payoff: the narrator's 'you' becomes a gaze. Eye level and close; no snap, no overshoot (meme plan: not a jump scare). [Trace: frame 0 is the same animal from the waterline mid-rescue; the last frame is the same face, still, at our eye level: the first answers 'hero?', the last says 'look'.]",
  top="The blue sky (y 210-460).", middle="His eyes x 540, y 640.", bottom="His chest, garland and the rock top to y 1240; the band holds the dark rock and his shaded chest.",
  eye="his eyes", faces="lizard: the public smile not quite forming; a look straight at us.", camera=C("locked", 1.00, 1.00, [540, 760], "LOCKED for the look (deadpan stare rule)"),
  beats=[B("you", 0, "swap", "his eyes slide to the lens (latched, eased 8 f), the head still", sets=[("lizard", "eyes_to_lens")]),
         B("will", -2, "swap", "the head turn to the lens lands (new drawings at each yaw, 2 f apart, ease out); hold perfectly still to the card", sets=[("lizard", "look_at_lens")])],
  actors=[A("lizard", "close_34FL_look_flock")],
  state=ST("new", "bluehour", new_pile=3, garland="fresh2", belly=1),
  gag=NOGAG(QS, "the payoff (sincere)"), device="LOOK TO CAMERA (the one look of the video)", match="Frame 0's animal and eye; the PUBLIC face of 10.", leave_out="A wink, a grin, glowing eyes, any text.",
  clear="Eyes y 560-720; the band holds his dark chest and the rock.", choreo="The eyes lead by 3+ f; turn drawings 2 f apart; then 14-24 f of total stillness and hold to 5255.",
  lit="the blue pre-dawn sky BEHIND him (a cool rim), a soft fill on the face so the eye reads", big_poses=["lizard close looking at the flock", "eyes to the lens", "head turn drawings (5) + look at lens"],
  drawings=["NEW camera LENS_TURN", "NEW lizard close three-quarter + eyes to lens + 5 turn drawings + the look"])

shot(id="end", cut="Follow UNLEARN", section=8, batch="-", mood=None, hero=None,
  cam="THE STANDARD UNLEARN CARD (scenelib.end_card), no CTA captions", cam_key="end_card",
  idea="The standard UNLEARN end card from the spoken 'Follow' to the last frame.", place="-", size="-", angle="-", view="-", seen="-", reason="User rule: the channel card after the pay-off.",
  top="-", middle="-", bottom="-", eye="-", faces="-", camera=C("locked", 1.0, 1.0, [540, 960], "-"), state={},
  gag=NOGAG("none", "end card"), device="END CARD", match="-", leave_out="CTA captions over the card (lead).", clear="-", choreo="-", lit="-", drawings=[])

# ------------------------------------------------------------------------------------------------ the rest of the list
LIGHTS = {s["id"]: s["lit"] for s in S if s["id"] != "end"}

VERSION = ("full-v1 (built on the Memer's meme_plan.md G1, G2, G3, G4b, G5, G6b + the running device THE ROCK, and the lead's decisions and brief "
           "of 2026-12-13: the kill SHOWN on 'ate' (jaws, feather burst, flat cartoon blood on the rock, then the golden feather on the pile); "
           "the frame-0 hen is the last chicken (golden ruff); the montage cold; people at a distance with the lizard's shadow from "
           "'Psychologists' to 'countries', then the new flock and the new rock; four source tags; red words on cool or dark fields; readable "
           "text only captions, tags and the mud HERO; standard UNLEARN card from 5255 with no CTA captions)")
CAPNOTE = ("no overrides: the Editor's captions.json as is; the CTA phrases (from frame 5255) are hidden by captions.py, so the end card stays "
           "clean (lead). Red words HERO (556-642, shot 6), MISSING (1142-1198, 12), BETRAYAL / BLINDNESS (3422-3542, 36), PROTECTING "
           "(4356-4441, 46), ROCK (5081-5167, 54) sit over cool or dark fields (each shot's 'clear' line).")
MD_INTRO = ("Director, 2026-12-13. Source of truth: `video/lizard_chicken/work/director_shotlist_full.py` + `lizard_shots.py` (writes this file, "
            "`shotlist_full.json`, `artist_requests.md` and `motion_notes.md`; re-run after any words.json change). Built on the Memer's "
            "`meme_plan.md` (G1, G2, G3, G4b, G5, G6b and the running device THE ROCK) with the lead's decisions and brief (see Notes).")
ONE_SENTENCE = ("A water monitor pulls a drowning hen out of the river, is crowned the flock's hero, and eats them one a night from the rock "
                "beside them, staging a rescue whenever they start to ask, until the hen he first saved is the last one left; then he crawls "
                "off to a new river and a new rock, and the lesson names what kept them blind: betrayal blindness.")
LASTFIRST = ("**Last picture first, then the first:** the last story frame (55) is the lizard's face at our eye level on THE NEW ROCK in blue "
             "hour: he has just turned from the new flock to the lens and looks straight at us, the kind smile not quite forming. Frame 0 (1) "
             "is the same animal from the waterline, mid-rescue, a hen in his jaws, her face relieved. The first asks 'hero or eater?'; the "
             "last answers by looking back at the only one who finally looks at him. The thing that rhymes: his face and eye (heroic and "
             "bright at frame 0, still and level at the end), and the rock-sit pose (8, 33, 46, 53). Chosen by the half-second test over (a) "
             "the pile alone (it answers 'where did they go' but gives the viewer nothing to do) and (b) the new flock's backs to the rock "
             "(blank backs of heads; the lead: never).")
MARKS = [
    "**Numbers:** 'hundreds of chickens' (2: a crowd of about 200 behind the hero, never counted); 'one chicken was missing' (11-12: one gap on the log, ONE white feather); 'took one' (14: one hen, then one feather); 'only one chicken was left' (24: Goldie alone on the empty log). No digits anywhere (lead); the pile is never counted (lead).",
    "**Time spans:** 'That night' (7: night falls on the log), 'By morning' (11: grey-blue dawn), 'Every night' (13: the same locked R_CAM at night), 'night after night' (22-23: the locked R_CAM as a time-lapse, one latched night per 'night' and per 'until'), 'waited' (33-34: a new morning at the new bend).",
    "**Lists:** 'another wet chicken / Another rescue / Another reason' (19, 20, 21: the same drawing three times in three lights, the crowd smaller each time, the third with the twist: four hens try to hoist him); 'homes / offices / countries' (41, 42, 43: one shot per item, the third changes in scale: a whole building); 'safety / freedom / self-worth' (47, 48, 49: one shot per item, each a thing taken from the chickens' side: a feather on the new pile, the gate shutting, the reflection gone).",
    "**Idioms and literal lines:** 'watching over us' (9-10: he watches, with his tongue); 'came back from the river' (19-21: the rescue pose); 'crawled off' (31-32: the PRIVATE gait); 'waited for the next drowning chicken' (34: the lifeguard scan); 'can't see' (39: the shadow's tail passes behind her); 'run to them for help' (51-52: a hen runs to the lizard); 'never looked at who was sitting on the rock' (53-54: the lens goes to him); 'Now you will' (55: he looks back).",
    "**'But' and turns:** no 'but' in the script; the turns are 'By morning' (11: the first loss, the colour slam golden -> dawn blue), 'He ate' (29: the kill, the darkest frame), 'Psychologists' (35: the match cut from fable to people), 'They don't need to fight you' (44: back to the new flock).",
    "**Questions:** 'do you know where my friends went?' (26-27: asked to his face, then held in silence; answered without words by 28 (his face goes out), 29 (the kill) and 30 (the pile)).",
    "**Names:** none spoken; the term 'Betrayal blindness' (36: the reveal of the protector's shadow, the first tag). The hens' names (Goldie, Pearl, Dot, Rusty) are internal only.",
    "**A spoken character line:** the hen's question (26-27), staged on her face (the beak opens a little), no bubble.",
]
NOTES = [
    "The Memer's six gags are all kept, in order: G1 (1-3), G2 (4-6), G3 (9-10), G4b (15), G5 (16-21), G6b (31-34). No seventh (lead decision 11). No gag on the takes, the montage, the last chicken, the kill or anything from 'Psychologists' on (lead).",
    "Moved: G1's crowd head-turn on 'hundreds' sits INSIDE the rescue-pose shot (2), with the crowd behind him, instead of a reverse shot: a cut on 'hundreds' would leave the turn no 15 f window, and the crowd behind the hero is the composition the three later rescues shrink (19-21).",
    "Moved: G1's eye slide on 'watched' lands ON the cut at 261 (3 opens with the eye already slid); the mouth curl follows at 294. A beat on the vowel of 'watched' would break the 15 f window.",
    "Moved: G2's daisy-chain drop lands ON the cut at 'hero' (556): 6 opens with the chain landing (a 4 f settle inside the landing drawing), because 'hero' is the stressed word and a beat 15 f later would be late; the bliss beat follows at 600. The HERO letters are in 6 (the rock's front, in its cool shade) rather than in the crowd surf (5), so the red HERO caption sits on a cool dark field (lead).",
    "Moved: G3's tongue lands on 'said' (962, 2 f after the word start), in a shot cut on 'us' (920): a cut on 'they' (953) left the tongue no 15 f window. The snap back is a second beat at 1000 (Dot's eye).",
    "Moved: G5's three rescues land ON their cuts ('another' 1776, 'Another' 1871, 'Another' 1951): the cut must sit on the word's first frame, which is 5-6 f before the vowel, not 0-3. The 'trust' hoist lands 2 f before its vowel (2008).",
    "Moved: G6b's lifeguard scan starts at 3191 ('drowning' + 16), the first frame the 15 f window allows after the cut on 'drowning chicken' (3175); the gag is 11 f after the vowel. The admiring new hen moved to 'next' (3150) in 33.",
    "Dropped: the Memer's reverse shot of the cheering crowd after each rescue (G5): the crowd is in the rescue frame itself, behind him, so no reverse is needed and no shot falls under 0.8 s.",
    "Changed (lead brief): the kill is SHOWN on 'ate' (29): wind-up at the cut, anticipation 4 f, the strike latched 2 f before the vowel (2814): jaws clamped on the golden hen, a golden feather burst, flat cartoon blood spatter on the rock; then a hard cut (30) to her golden feather landing on the pile. No shadow version.",
    "Changed (lead brief): the lesson's people run from 'Psychologists' (35, the match cut from 34) to 'countries' (43); the Memer's R6 (front and back of the rock on 'Betrayal blindness') becomes the people version in one frame (36): the protector's kind face in front, his shadow on the wall behind him is the lizard, and her eyes never go to it.",
    "Changed: from 'They don't need to fight you' (44) the new flock and THE NEW ROCK carry the lesson; the new flock gives him a NEW daisy chain (garland 'fresh2', 44 on): the cycle has restarted, without a word.",
    "Kept: the rescue drawing identical in 2, 19, 20, 21 (one owner: A); the rock-sit pose in 8, 33, 46, 53; the PUBLIC and PRIVATE faces as drawings, never tweaks.",
    "R_CAM (the back of the old rock) is LOCKED in 8, 12, 13, 22, 23; NR_CAM (the back of the new rock) in 47 and 50; the payoff lens (53) and its push (54) look from the river side at the flock's faces with the rock behind.",
    "Readable text: captions, the four tags, and HERO scratched in the mud (6; faint in 26). No digits, signs, flags, labels or logos anywhere (the lanyard card in 42 is blank; the building in 43 has no flag, emblem or words).",
    "End card: the standard scenelib.end_card from 5255, no CTA captions (captions.py hides every phrase from the card's first frame).",
]
FACTS = [
    "The story is an invented parable: no 'true story' text or tag on 0-3291 (factsheet 1, 7).",
    "The lizard is drawn as an Asian water monitor (factsheet 2): dark grey-brown, pale yellow ring-spots, cream throat, forked tongue, flat paddle tail, four sprawled legs; he carries hens only in his jaws. No 'night hunter' look (lead decision 8: no glowing eyes, the catchlight only from the moon).",
    "Village chickens, not broilers; a wet chicken looks half its size (factsheet 2): the rescued hens are drawn so.",
    "Tags only where the lead kept them: Freyd, 1996 (3422-3542); Freyd & Birrell, 2013 (3542-3849); Smith & Freyd, 2014 (3909-4029, off before 'even'); Stark, 2007 (4441-4699). Main & Hesse, 1990 dropped (lead). No tag on 'countries', 'fight', 'protecting', 'nobody looks', 'run to them' or the payoff (overclaims or analogy).",
    "Sensitivity (factsheet 3): no person is ever shown being hurt; the lesson's harm is carried by the lizard's shadow only; no child; 'run to them for help' is a hen running to the lizard; 'safety, freedom, self-worth' are things taken from the chickens' side.",
]
TRACE = [
    dict(against="friends (the last video: a fable with a running prop and a locked lens)", result="friends locked one lens on a rope over a pond and paid off on the knot with the rope's end offered to the viewer; ours locks the BACK of a rock where evidence piles up, and pays off with the villain turning to the lens. No run of four shots matches in who is big, where, and what enters; the shared device is only 'a locked lens revisited', which is ours across videos, not a reference's."),
    dict(against="crow_resentment and dog_farmer (animal fables with a death)", result="the crow died by a cut to a new drawing; the dog's jaw clamped on a hand. Our kill is a predator's strike on a rock seen low, with feathers and flat blood, then an insert of the pile: a different camera, a different act, a different after-picture."),
    dict(against="the five reference Shorts (03-shot-tables.md)", result="no reference opens on an animal surfacing with prey, uses a same-drawing-three-times rescue, or casts a villain's shadow over people; the Kings video's death-by-poison and watchers-behind are not used."),
]
SHARED = [
    "| THE LIZARD in every pose and state (faces PUBLIC / PRIVATE; poses incl. THE RESCUE POSE, rock_sit, crawl, scan, strike; garland, belly, tongue, wet) | A | lizard_cast.py | A, B, C |",
    "| THE HENS: Goldie (wet/dry, golden ruff), Pearl, Dot, Rusty, the black and speckled hens, the speckled grey new hen, the old and new flocks (crowd sizes), the frog | A | lizard_cast.py | A, B, C |",
    "| THE ROCK (front: HERO letters + daisies; back: the hollow and THE FEATHER PILE 0-13), THE NEW ROCK (new_pile 0-3), the daisy chain, the feather burst + blood spatter, falling feathers | A | lizard_cast.py | A, B, C |",
    "| THE PEOPLE: YOU, THE PROTECTOR, small step people, LIZARD_SHADOW (wall, curtain, frosted glass, ground, building) | A | lizard_cast.py | C (35-43) |",
    "| THE RIVER WORLD as ONE 3D layout: site 'old' (river, THE ROCK, the roost log, the bamboo-and-thatch chicken house on stilts, the forest edge), the forest, site 'new' (the new bend, THE NEW ROCK, the new hen house with its gate); RIVER_CAMS x RIVER_TOD | A | lizard_cast.RiverWorld | A, B, C |",
    "| THE STREET, THE HOME WINDOW, THE OFFICE DOOR, THE COLUMNED BUILDING | C | cast_C.py | C |",
    "| PAL (one palette for every shared place) | Director (A may refine values once, then frozen) | lizard_cast.PAL | everyone |",
]
SETS = {"A": "Builds lizard_cast.RiverWorld: ONE 3D layout with site 'old' (cameras WATERLINE, RESCUE_LOW, EYE_CLOSE, SETDOWN, SURF_LOW, HERO_MUD, LOG_SIDE, R_CAM, LOG_OTS, ROCK_CLOSE, LOG_HIGH, LOG_END, FROG_EDGE, DOT_TURN, FLOCK_HIGH, SPLASH_OTS, LAST_LOG, GOLDIE_LOW, GOLDIE_OTS, GOLDIE_CLOSE, KILL_LOW, PILE_CLOSE), the forest (FERN_LOW, ROOTS_HIGH) and site 'new' (NEW_ARRIVE, SCAN, STILL_LOW, ROOST_FOOT, MOON_GUARD, NR_CAM, GATE, REFLECT, REEDS_RUN, CHIN_TUCK, NR_CAM_WIDE, NR_CAM_PUSH, LENS_TURN) with the light states in RIVER_TOD. Order: cast sheet and the 270x480 tests first (the rescue pose, the pile at stages 1, 7, 13, Goldie's ruff, the tongue), then site 'old' (B needs it first), then the forest and site 'new' (C needs them by its second week).",
        "B": "No layouts of its own: renders A's RiverWorld site 'old' read-only (all B shots are there). Starts with 4-7 (golden and the first night) while A finishes R_CAM.",
        "C": "Builds cast_C.py: THE STREET (WALL_TWO, WALL_SHADOW, STREET_WALK, UMBRELLA, FACE_UMBRELLA, STREET_SHADOW), THE HOME (HOME), THE OFFICE (OFFICE), THE BUILDING (BUILDING); renders A's forest and site 'new' read-only. Starts with the people places (35-43) while A builds the forest and the new bend."}
KITS = {"A": "the whole shared cast first (cast sheet: the lizard PUBLIC and PRIVATE in three-quarter, profile and front; THE RESCUE POSE; the rock-sit; Goldie wet and dry; Pearl, Dot, Rusty, the black, speckled and speckled-grey hens; the crowds at 200 / 150 / 120 / 80 / 25 / 12 / 4; the frog; THE ROCK front and back with the pile stages; THE NEW ROCK; the daisy chain in five states; YOU, THE PROTECTOR, LIZARD_SHADOW), the 270x480 tests, then the RiverWorld, then shots 1-3, 8, 10, 12-13, 19-21, 28-30, 47, 50, 52-55.",
        "B": "poses A's hens and lizard in the daytime hero scenes, the first night, the dawn and the asking: shots 4-7, 9, 11, 14-18, 22-27 (B also renders A's R_CAM in 22-23 with A's montage states).",
        "C": "poses A's lizard and new flock in the forest and the new bend, and A's people in C's own street, home, office and building: shots 31-46, 48, 49, 51."}
QUESTIONS = [
    "Readability (lead): A tests at 270x480 before anything renders: THE RESCUE POSE (2), the pile at stages 1 (12), 7 (22) and 13 (30), Goldie's ruff in a crowd (7) and alone (24), the tongue (10), HERO in the mud (6), the frog (15), the LIZARD_SHADOW on the wall (36). Each feather 60 px+ at 1080 with a thick ink edge and a rim.",
    "Face rule exceptions, each with a face: 9, 18, 26 over-the-shoulder (cheeks, eyes, combs in view); 14 the hen at the log end (the snout entering); 15, 17, 45 group shots from low or high; 24 Goldie big with the lizard small far behind; 30 the pile insert with his chin at the top edge; 35-43 people at a distance (lead); 43 the one wide; 48 a hen's face behind the gate.",
    "Short shots forced by the voice: 51 (0.88 s), 9 (0.87 s), 48 (0.97 s), 14 (1.05 s), 29 (1.05 s), 42 (1.05 s), 26 (1.12 s), 37 (1.13 s), 3 (1.13 s): all over 0.8 s.",
    "Red words: every red span over a named cool or dark field in 'clear' (6 HERO: the rock's cool shade on the mud; 12 MISSING: dawn-blue stones; 36 BETRAYAL / BLINDNESS: the dark lizard shadow and hedge; 46 PROTECTING: the night rock base; 54 ROCK: blue-hour rock base). Measure with shotutil.red_field on rendered frames across the whole span (luma < 90, r - b <= 10).",
    "The rescue pose is used by A only (2, 19, 20, 21): one drawing, frozen after 2. If A changes it after 19-21 have rendered, A re-renders all four (friends lesson).",
    "B renders A's R_CAM in 22-23 (the montage): A delivers R_CAM's light states and the pile stages 6-11 before B starts them; if A changes R_CAM after B has rendered, B re-renders 22-23 with --force.",
    "C renders A's NR_CAM in 47 and 50 (the new pile on the new rock): A delivers NR_CAM, its night and blue-hour states and new_pile 1-3 before C starts them; A's own 53-54 use the same lens, so any later change to NR_CAM means C re-renders 47 and 50 with --force.",
]
MOTION_RULES = [
    "Hard cuts only; no whips, spins, shakes or dissolves (crab, old_mountain lessons). One 1 f bump (8 px) on the strike in 29, the only impact in the video.",
    "LATCH SWAPS ONLY: every pose, face, eye, gate, light and shadow change is a swap to a new drawing that holds from its landing frame (shotutil.latched); NO cross-dissolve between poses, ever (the fading reflection in 49 is two latched water states); run shotutil.pop_scan AND shotutil.ghost_scan on every sheet.",
    "Key gags land 0-3 frames BEFORE the stressed vowel (old_mountain lesson): 'pulled' f37, 'hundreds' f191, 'safely' f368, 'called' f513, 'said' f962, 'blamed' f1416 (vowel 1418), 'asking' f1556, 'river' f1745, 'trust' f2008 (vowel 2010), 'crawled' f2980, 'next' f3150 (vowel 3152). Gags that land on a cut ('watched' 261, 'hero' 556, 'another' 1776, 'Another' 1871 and 1951) are drawn complete at the cut. Overrides go in the shot file, never in beats_full.json, when artists work in parallel.",
    "THE KILL (29): wind-up drawing held from the cut 2798, anticipation drawing (jaws widest, head back) at 2810, the strike drawing latched at 2814 (vowel of 'ate' 2816); the feather burst on drawn outward paths from 2814; the blood splashes appear whole in the strike frame (no growing); one 1 f 8 px bump; hold to the cut 2861. No comic overshoot.",
    "Comic stretches (1-6, 9-10, 15-21, 31-34): latched swaps with a small overshoot and a 4-8 f settle. Cold and sincere stretches (7-8, 11-14, 22-30, 35-55): eased 12-14 f, NO overshoot, no pop.",
    "Falling feathers travel on paths drawn frame by frame (12, 14, 29, 30, 47); the frog sinks on a 24 f path (15); never a jump to the resting place.",
    "R_CAM (8, 12, 13, 22, 23) and NR_CAM (47, 50) are LOCKED; 27, 29, 34, 55 are locked for a held beat. Every other camera drifts or pushes about 3-4 % a second, alternating directions. 54 is the payoff push (to 1.10, eased, still 30 f before the cut); 1 is the one faster push (6 % a second).",
    "THE LOOK (55): eyes to the lens at 5183 (eased 8 f), the head-turn drawings 2 f apart landing at 5199, then total stillness (no blink, no breathing beyond 1 px) to 5255.",
    "Light changes inside a shot (22, 23 nights; 35, 41, 43 lamps; 54 the glint) are latched states with a 14 f glow in linear light, keeping 45 %+ of the start brightness; nights keep mean >= 30, moon rims always on (lead: never flat black).",
    "Holds stay alive: breathing 2-3 px over 120-150 f, blinks of 3 f (never on the kill, the silence of 28 or the look of 55), river ripples, reeds, rain, hyacinth; at most 21 % fully still frames per shot.",
    "Nothing new starts in the last 24 frames before a cut or in the first 15 after it (the generator checks it).",
]
REQ_INTRO = ("From the Director, 2026-12-13. Shot list: `video/lizard_chicken/shotlist.md` (`shotlist_full.json`). Look: the depthlight look "
             "of crab_pulls, fish_market, dog_farmer, old_mountain and friends (the pipeline helpers are copied into `build/lizard_cast.py`): "
             "animals drawn as animals with expressive eyes, brows and lids; white ball-head people with round ball hands for the lesson; painted "
             "planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rim) with a warm front fill, one fixed "
             "grade baked per shot. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` section 6).")
HOUSE_RULES = ("**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. "
    "**Animals are animals**: the lizard on four sprawled legs, carrying hens only in his jaws; hens on two feet with folded wings, carrying "
    "nothing; no hands, arms or upright poses (the generator fails a lizard or hen shot that mentions them). **Big heroes**: the lizard's head "
    "and chest 35-60 % of the frame width (the shot's `hero` field; flagged exceptions in 'Questions'); hens readable at 270x480 and GOLDIE "
    "always identifiable by her black-laced golden ruff. **Every shot has a face; never a blank back of head**: every rear three-quarter shows "
    "cheek, eye and comb (hens) or the eye and mouth line (lizard). **Readable text only in captions, the four source tags and HERO scratched "
    "in the mud** (lead): no letters, digits, signs, flags, labels or logos anywhere else (the lanyard card is blank; the building has no flag). "
    "**Continuity only through lizard_cast's named switches** (`shot['state']`): the old flock size, the pile stage, the garland, the belly, the "
    "HERO letters, the new pile, wet hens; the generator fails if any goes back. **Lessons from crab, fish, dog_farmer, old_mountain and "
    "friends:** (1) LATCH SWAPS ONLY, no dissolves; run `shotutil.pop_scan` AND `shotutil.ghost_scan` on every sheet; (2) key gags land 0-3 f "
    "BEFORE the stressed vowel (beats already set so); (3) PUSH IN: no long full-length figures over empty ground; the lower 40 % is never empty "
    "floor; (4) PEAK BEATS SHOW THE ACTION ITSELF (29: the jaws visibly clamped on the hen near frame centre, her whole face in frame until the "
    "strike); (5) NEVER pass the flat gate with noise or mottle paint: scales, feathers and cloth stay clean; break flat areas with DRAWN detail "
    "(river ripples, reeds, water hyacinth, bamboo, stars, moon haze, rain, plaster); (6) NIGHT: moonlight rims and a blue night palette, never "
    "flat black, mean >= 30; (7) blacks measured on the camera area: luma p0.5 <= 13, darkest 2 % < 20 per channel, neutral "
    "(`shotutil.blacks`, `neutral_darks`, `lift_rows`); (8) the caption band y 1290-1440 checked THROUGH THE SHOT CAMERA at its largest scale, "
    "push-ins included (`shotutil.band_hits`); safe box x 60-960, y 210-1600; (9) red caption words over a cool or dark field for their whole "
    "span (`shotutil.red_field`): HERO 556-642 (6), MISSING 1142-1198 (12), BETRAYAL / BLINDNESS 3422-3542 (36), PROTECTING 4356-4441 (46), "
    "ROCK 5081-5167 (54); (10) COUNT LIMBS on every pose (four legs, two wings, two hen feet; people two arms, two ball hands); (11) small gags "
    "(the tongue, the lip feather, the daisy chain, the feathers, the frog) BIG, BRIGHT, THICK-STROKED and tested at 270x480 before rendering; "
    "(12) big state changes (the kill, the crawl, the gate, a face going out) are NEW DRAWINGS, cut or latched on the word. **Grade:** one fixed "
    "grade per shot (`lizard_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `keep_mix` inside the "
    "lizard's dark body so the warm grade never turns him brown; `grade.SHOT_LIZARD` is None for every shot. **Bake cache:** keyed on "
    "`lizard_cast.cast_hash()` + `shotutil.consts_key(globals())`. **Gore (29):** flat cartoon-red blood on the rock and feathers at the strike "
    "(user rule: the kill the narrator names is shown happening).")
BATCH_NAMES = {
    "A": "Artist A - the hook and the rescue pose (1-3, FIRST FRAME; 19-21 the three copies), R_CAM (8, 12, 13), the tongue and the silence on ROCK_CLOSE (10, 28), the kill and the pile (29 MAIN TURN, 30) and the payoff (53, 54, 55 LAST FRAME); OWNS build/lizard_cast.py: the lizard, the hens and flocks, the frog, THE ROCK and THE NEW ROCK with the piles, the daisy chain, the burst, the people and LIZARD_SHADOW, and the RiverWorld layout with every named camera (B and C import it read-only)",
    "B": "Artist B - the old bank by day and night: the set-down and the crowning (4-6), the first night (7, 9), missing and the take (11, 14), the frog (15), the asking (16-18), the montage on A's R_CAM (22-23), the last chicken and her question (24-27), the crawl through the forest (31-32)",
    "C": "Artist C - the new bend (33-34, 44-52: the new flock, the new pile on A's NR_CAM 47 and 50, the run and the chin tuck) and the people (35-43: the street, the home, the office, the building in cast_C.py)",
}
MN_INTRO = ("Director, 2026-12-13, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read "
            "by `build/timeline.py` through LIZARD_BEATS; format: video/musashi/beats_spec.md section M; model: video/friends/beats_full.json) "
            "and your own motion notes for the Artists. Global frames at 60 fps; voice locked v2 (5441 frames, end card from 5255).")

def SELFCHECK(st, story, gg):
    return [
     "Shots: %d story + the end card = %d (brief: about 46-56, 1.5-2.2 s each): story average %.2f s; %d shots are under 1.5 s and %d over 2.2 s because the voice's clauses fall that way (the hook's crowd beat 2, the set-down 4; lists one item per word); none under 0.8 s." % (len(story), len(story) + 1, st["average_story_shot_s"], sum(1 for s in story if s["seconds"] < 1.5), sum(1 for s in story if s["seconds"] > 2.2)),
     "Gags: %d (%.1f a minute) by the lead's decision (6 light gags; the reference 10-14 is MISSED BY DESIGN: a dark fable with a cold montage, a shown kill and a sincere lesson from 54.9 s). All %d picture-only; strong: %s." % (len(st["gags"]), st["gags_a_minute"], len(st["picture_only"]), ", ".join(st["strong"])),
     "Gaps over 5 s without a gag outside the quiet zones: %s (the first night's set-up 7-8 is straight by the meme plan; the Memer's six-gag cap holds)." % (st["gag_gaps_over_5s_outside_quiet"] or "none"),
     "Look to camera: 1 (55, the payoff). Over-the-shoulder: %s. Low: %d shots; high or top-down: %d; eye level: %d; front-on eye level: %s." % (st["over_shoulder"], len(st["low"]), len(st["high_or_top"]), len(st["eye_level"]), st["front_on_eye"] or "none"),
     "Wides with tiny figures: 1 (43, the building). Target 1-3: met at the bottom on purpose (lead: push in; animal heroes framed big).",
     "Chat or screen formats: 0. Modern formats: 0 (MISSED BY DESIGN: no labels or overlays; the jokes are acted, as the Memer planned).",
     "Places: %d (target 9-14): MISSED; the old bank is one 3D layout seen from 22 named cameras (the front and the back of the rock are two different worlds: what they see, what is behind), the forest from 2, the new bend from 13, and the four lesson places." % st["places"],
     "Running device: THE ROCK: planted with HERO and daisies on its front (6), its back established empty (8), one white feather (12), the pile growing a colour a night (22-23), the golden feather on top (30); the new rock, a new garland (44) and a new pile (47, 50); the lens finally goes to the one on the rock (53-54) and he looks back (55).",
     "Peaks: 1 FIRST FRAME, 29 MAIN TURN (the kill, the darkest frame), 36 REVEAL (the protector's shadow is the lizard), 55 LAST FRAME (he looks back). 2 (THE RESCUE POSE, used 4 times) is not a peak but gets best effort and a 270x480 test.",
     "Every shot has a face. Hero widths: %s." % ", ".join("%s %s %.0f%%" % (k, v[0], v[1] * 100) for k, v in st["hero_width"].items()),
     "Batch balance on NEW items (A also owns the whole cast, the rock, the piles, the people and the RiverWorld, counted in the shared table): %s." % st["new_items_by_batch"],
    ]
