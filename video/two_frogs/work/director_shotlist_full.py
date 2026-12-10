"""Director: two_frogs (UNLEARN, 'The two frogs in the pit', a parable), the whole video.
Writes ../shotlist_full.json, ../shotlist.md, ../artist_requests.md, ../motion_notes.md and runs the checks.
Run: python3 video/two_frogs/work/director_shotlist_full.py

Timing: ../words.json (Editor, voice v1, locked: 5087 frames, end card from 'Follow' = frame 4905). Every cut, beat and gag trigger is a
phrase searched in order in words.json, so a re-issued words.json re-times the whole list: re-run and read PROBLEMS.
Shot data: frogs_shots.py (exec). Copied in form from video/genius_habits/work/director_shotlist_full.py (2026-12-10)."""
import json, os, re, sys, collections, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FPS = 60; CAP = (1290, 1440); MIN_SHOT = 48

def norm(w):
    w = unicodedata.normalize("NFKD", w.replace("’", "'")); w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", w.lower())

def find_seq(WL, phrase, start=1):
    best = None
    nw = [norm(w["w"]) for w in WL]
    for alt in phrase.split("||"):
        target = norm(alt)
        for k in range(len(WL)):
            if WL[k]["i"] < start or not nw[k] or not target.startswith(nw[k]): continue
            acc = ""; j = k
            while j < len(WL) and len(acc) < len(target):
                acc += nw[j]; j += 1
            if acc == target:
                if best is None or WL[k]["i"] < best[0]: best = (WL[k]["i"], j - k)
                break
    if best is None: raise KeyError("phrase not found after i%d: %r" % (start, phrase))
    return best

WL = json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))
m = re.search(r"=\s*\**(\d+)\s*frames", open(os.path.join(ROOT, "timing.md"), encoding="utf-8").read())
END = int(m.group(1)) if m else WL[-1]["f1"] + 29
TIMING = "words.json (Editor, voice v1, locked)"
W = {w["i"]: w for w in WL}
CURSOR = [1]
def at(phrase):
    k, n = find_seq(WL, phrase, CURSOR[0]); CURSOR[0] = k; return k
def wf(i): return W[i]["f0"]

def G(n, type, drawn, text, hold_s, trigger, butt, reactor, strong, kind, modern, carried="", minor=False, warm=False):
    return dict(n=n, type=type, drawn=drawn, text=text, hold_s=hold_s, trigger_phrase=trigger, butt=butt, reactor=reactor, strong=strong, source_kind=kind, modern=modern, carried=carried, minor=minor, warm=warm)
def NOGAG(why, reason): return dict(n="none", type=why, reason=reason)
def C(move, z0, z1, about, note): return dict(move=move, z0=z0, z1=z1, zoom_from=z0, zoom_to=z1, about=about, note=note)
def B(phrase, off, kind, what, sets=None):
    d = dict(phrase=phrase, off=off, kind=kind, what=what)
    if sets: d["set"] = [dict(id=a, drawing=b) for a, b in sets]
    return d
def A(id, drawing, note=""): return dict(id=id, drawing=drawing, note=note, at="chest")

exec(open(os.path.join(HERE, "frogs_shots.py"), encoding="utf-8").read())

for s in S:
    sec = SECTIONS[s["section"]]
    s["colour"] = (s["colour_note"] + "; " if s["colour_note"] else "") + sec["colour"]
    s["section"] = sec["name"]
    if s["id"] != "end": s["light"] = "depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; " + LIGHTS[s["id"]]

problems = []
CURSOR[0] = 1
for k, s in enumerate(S):
    s["first"] = at(s["cut"]); s["f0"] = 0 if k == 0 else wf(s["first"])
for k, s in enumerate(S):
    s["f1"] = S[k + 1]["f0"] if k + 1 < len(S) else END
    nxt = S[k + 1]["first"] if k + 1 < len(S) else max(W) + 1
    s["words"] = " ".join(W[i]["w"] for i in range(s["first"], nxt))
    s["t0"] = round(s["f0"] / FPS, 3); s["t1"] = round(s["f1"] / FPS, 3); s["seconds"] = round((s["f1"] - s["f0"]) / FPS, 2)
    for b in s["beats"]:
        try: i, n = find_seq(WL, b["phrase"], s["first"])
        except KeyError: problems.append("shot %s beat phrase not found: %r" % (s["id"], b["phrase"])); continue
        b["word_index"] = i; b["word"] = W[i]["w"]; b["word_frame"] = wf(i); b["frame"] = wf(i) + b["off"]
    for o in s["overlays"]:
        if isinstance(o, dict) and o.get("in_phrase"):
            b = next((b for b in s["beats"] if b["phrase"] == o["in_phrase"] and "frame" in b), None)
            if b: o["at_frame"] = b["frame"]
    g = s["gag"]
    if g["n"] != "none":
        try: i, n = find_seq(WL, g["trigger_phrase"], s["first"]); g["trigger_index"] = i; g["trigger_frame"] = wf(i) + 1
        except KeyError: problems.append("shot %s gag trigger not found" % s["id"])

# ------------------------------------------------------------------------------------------------ checks
LAST = S[-1]["id"]; story = S[:-1]
for s in S:
    if s["id"] == LAST: continue
    if s["seconds"] < MIN_SHOT / FPS: problems.append("shot %s is %.2f s (< 0.8 s)" % (s["id"], s["seconds"]))
    if s["seconds"] > 2.7 and not s.get("long_ok"): problems.append("shot %s is %.2f s (over 2.7 s)" % (s["id"], s["seconds"]))
    if len(s["beats"]) > 3: problems.append("shot %s has more than 3 beats" % s["id"])
    for b in s["beats"]:
        if "frame" in b and not (s["f0"] + 15 <= b["frame"] <= s["f1"] - 24):
            problems.append("shot %s beat '%s' at f%d outside [cut+15=%d, next cut-24=%d]" % (s["id"], b["phrase"], b["frame"], s["f0"] + 15, s["f1"] - 24))
    if s["seconds"] > 2.0 and not s["beats"]: problems.append("shot %s over 2 s with no beat" % s["id"])
    if not s.get("cam") or not s.get("reason") or not s["camera"].get("move"): problems.append("shot %s missing named angle, reason or camera move" % s["id"])
    if len(s.get("seen", "")) < 40: problems.append("shot %s: no 'seen' line" % s["id"])
    if "behind" not in s.get("light", ""): problems.append("shot %s: light does not name a source behind" % s["id"])
    if "dutch" in s["cam_key"]: problems.append("shot %s: Dutch tilt" % s["id"])
    if s["view"].startswith("front") and s["angle"].startswith("eye"): problems.append("shot %s: front-on at eye level" % s["id"])
    if not re.search(r"\d{3,4}", s["clear"]): problems.append("shot %s: no caption-band clearance numbers" % s["id"])
    if not s.get("mood"): problems.append("shot %s: no grade mood name" % s["id"])
    for d in s["drawings"]:
        if re.search(r"\bfingers?\b|thumbs?\b|pointing finger", d, re.I) and not re.search(r"no fingers|ball hand|no digits", d, re.I):
            problems.append("shot %s: drawing mentions fingers/thumbs: %s" % (s["id"], d))
        if not s.get("people") and re.search(r"\b(hands?|arms?|fingers?|forearms?)\b", d, re.I):
            problems.append("shot %s: a frog shot's drawing mentions hands/arms: %s" % (s["id"], d))
    ids = {a["id"] for a in s.get("actors", [])}
    for b in s["beats"]:
        for x in b.get("set", []):
            if x["id"] not in ids: problems.append("shot %s: beat sets actor '%s' not in the shot's actors" % (s["id"], x["id"]))
    txt = " ".join([s["gag"].get("text", "")] + [o.get("text", "") for o in s["overlays"] if isinstance(o, dict)]).lower()
    if re.search(r"\b(fact|science|proven|no sleep)\b", txt): problems.append("shot %s: on-screen 'fact/science/proven/no sleep'" % s["id"])
    if re.search(r"\b[2-5]:\d\d ?am\b", txt): problems.append("shot %s: a clock past 2 AM (fact flag: staying up late, not skipping sleep)" % s["id"])
for a, b in zip(S, S[1:]):
    if a["cam_key"] == b["cam_key"]: problems.append("shots %s-%s same named angle (%s)" % (a["id"], b["id"], a["cam_key"]))
    if a["size"].split(":")[0] == b["size"].split(":")[0] and a["angle"].split(" ")[0] == b["angle"].split(" ")[0]:
        problems.append("shots %s-%s same size and angle (%s / %s)" % (a["id"], b["id"], a["size"].split(":")[0], a["angle"].split(" ")[0]))
# two_frogs checks ----------------------------------------------------------------------------------------------------------
BACK_OF_HEAD = re.compile(r"back of (his|her|the|a|their) heads?|rear view|from behind the (frog|crowd|people|climber|man|woman)|over (his|her|c\d|the [a-z]+'s) shoulder", re.I)
for s in story:
    if s["faces"].strip() in ("", "-") or not s.get("actors") and not s["people"]: problems.append("shot %s: no named face / no actors" % s["id"])
    for fld in ("seen", "view", "cam"):
        if BACK_OF_HEAD.search(s.get(fld, "")): problems.append("shot %s: back-of-head wording in %s" % (s["id"], fld))
    if not s.get("people"):
        if re.search(r"\b(hands?|arms?|fingers?)\b", s["seen"], re.I): problems.append("shot %s: a frog with hands/arms in 'seen'" % s["id"])
    else:
        if re.search(r"\bfingers?\b|thumbs?\b", s["seen"] + " ".join(s["drawings"]), re.I): problems.append("shot %s: fingers on a person (ball hands)" % s["id"])
    if re.search(r"\bear (prop|phones?)|earphones?|headphones?|cupped ear", " ".join(s["drawings"]) + s["seen"], re.I): problems.append("shot %s: an ear prop" % s["id"])
    if s["size"].startswith("close") and any(a["id"] == "frog2" for a in s.get("actors", [])) and s["id"] != 47:
        hw = s.get("hero_w")
        if hw is None or not (0.35 <= hw <= 0.60): problems.append("shot %s: frog 2 leads a close shot but hero_w=%s (35-60 %%)" % (s["id"], hw))
    if re.search(r"\b(huh|squint|cupped)\b", s["faces"], re.I): problems.append("shot %s: a 'huh?/squint' face (lead rule 1)" % s["id"])
# the sun clock: falls in the story (1-38, memory and payoff off the clock = None), rises in the moral (42-47)
prev = None
for s in story:
    v = s["state"].get("sun")
    if v is None: continue
    if s["section"].startswith("Moral"):
        continue
    if prev is not None and v > prev: problems.append("shot %s: the sun goes back up (%s > %s)" % (s["id"], v, prev))
    prev = v
prev = None
for s in story:
    if s["section"].startswith("Moral"):
        v = s["state"].get("sun")
        if prev is not None and v < prev: problems.append("shot %s: the dawn goes back down (%s < %s)" % (s["id"], v, prev))
        prev = v
turn = [s for s in story if s.get("peak") == "MAIN TURN"]
if not turn or turn[0]["state"].get("sun") != 0: problems.append("the main turn is not where the sun sits on the rim line (sun 0)")
for key in ("f1_mud", "wall"):
    prev = None
    for s in story:
        v = s["state"].get(key)
        if v is None: continue
        if prev is not None and v < prev: problems.append("shot %s: %s goes back (%s < %s)" % (s["id"], key, v, prev))
        prev = v
# the payoff reuse: 11, 39, 41 share one cam_key; the cut into 41 is on 'keep'
ck = {s["id"]: s["cam_key"] for s in S}
if not (ck.get(11) == ck.get(39) == ck.get(41)): problems.append("payoff reuse: 11, 39, 41 must share one camera")
if W[[s for s in S if s["id"] == 41][0]["first"]]["w"].lower().strip(".,") != "keep": problems.append("41 does not cut on 'keep'")
# lead decision 2: no waving legs in the payoff; 3: no climbing prints in 26
if re.search(r"foot-flag|wave", " ".join(x.get("what", "") for x in [b for s in S if s["id"] == 41 for b in s["beats"]]), re.I): problems.append("41: waving legs (lead decision 2)")
if any(re.search(r"\bNEW\b.*print", d) for s in S if s["id"] == 26 for d in s["drawings"]): problems.append("26: climbing prints (lead decision 3)")
f2_moral = [s["id"] for s in story if s["section"].startswith("Moral") and any(a["id"] == "frog2" for a in s["actors"])]
if not (1 <= len(f2_moral) <= 2): problems.append("frog 2 in the moral: %s (lead decision 4: one or two shots)" % f2_moral)
if S[-1]["first"] != find_seq(WL, "Follow UNLEARN")[0]: problems.append("end card not on 'Follow'")
if S[-1]["f0"] != 4905: problems.append("end card from f%d, timing.md says 4905" % S[-1]["f0"])
if S[0]["f0"] != 0 or S[-1]["f1"] != END: problems.append("shots do not tile 0..%d" % END)
for a, b in zip(S, S[1:]):
    if a["f1"] != b["f0"]: problems.append("gap/overlap between %s and %s" % (a["id"], b["id"]))
# gags: gaps outside the quiet zone
gg = [s["gag"] for s in S if s["gag"]["n"] != "none"]
CARD = S[-1]["f0"]
QUIET = [(wf(find_seq(WL, "How did you do that")[0]), CARD)]
gf = sorted(g["trigger_frame"] for g in gg if "trigger_frame" in g)
gaps = []
pts = sorted(set([0] + gf + [q for qq in QUIET for q in qq]))
for a, b in zip(pts, pts[1:]):
    if any(q0 <= a and b <= q1 for q0, q1 in QUIET): continue
    if b - a > 5 * FPS: gaps.append((round(a / FPS, 1), round(b / FPS, 1)))
for s in story:
    if s["gag"]["n"] != "none" and not s["gag"].get("warm") and any(q0 <= s["f0"] < q1 for q0, q1 in QUIET):
        problems.append("shot %s: a gag in the quiet zone" % s["id"])

# ------------------------------------------------------------------------------------------------ stats
changes = sorted([s["f0"] for s in S[1:]] + [b["frame"] for s in S for b in s["beats"] if "frame" in b])
per_sec = collections.Counter(f // FPS for f in changes)
named_gags = [g for g in gg if not g.get("minor") and not g.get("warm")]
stats = dict(timing_source=TIMING, length_frames=END, length_s=round(END / FPS, 2), end_card_from=CARD, shots=len(S), story_shots=len(story),
    average_story_shot_s=round(CARD / FPS / len(story), 2), shortest=min((s["seconds"], s["id"]) for s in story), longest=max((s["seconds"], s["id"]) for s in story),
    beats=sum(len(s["beats"]) for s in S), timed_changes=len(changes), changes_a_second=round(len(changes) / (END / FPS), 2), most_in_one_second=max(per_sec.values()),
    gags=[g["n"] for g in gg], gags_main=[g["n"] for g in named_gags], gags_a_minute=round(len(named_gags) / (CARD / 3600), 1), gags_minor=[g["n"] for g in gg if g.get("minor")], gags_warm=[g["n"] for g in gg if g.get("warm")],
    strong=[g["n"] for g in gg if g["strong"]], strong_a_minute=round(len([g for g in gg if g["strong"]]) / (CARD / 3600), 1), picture_only_share=round(len([g for g in gg if g["source_kind"] in ("P", "B")]) / max(1, len(gg)), 2),
    modern=[g["n"] for g in gg if g["modern"]], picture_only=[g["n"] for g in gg if g["source_kind"] in ("P", "B")],
    gag_gaps_over_5s_outside_quiet=gaps,
    low=[s["id"] for s in story if s["angle"].startswith(("low", "worm"))],
    high_or_top=[s["id"] for s in story if s["angle"].startswith(("high", "top"))],
    eye_level=[s["id"] for s in story if s["angle"].startswith("eye")],
    wides=[s["id"] for s in story if s["size"].startswith(("wide", "full"))], over_shoulder=[s["id"] for s in story if "ots" in s["cam_key"]],
    profile=[s["id"] for s in story if "profile" in s["cam_key"] or "profile" in s["view"].split(";")[0]],
    front_on_eye=[s["id"] for s in story if s["view"].startswith("front") and s["angle"].startswith("eye")],
    looks_to_camera=[s["id"] for s in story if "LOOK TO CAMERA" in s["device"]],
    sun_by_shot={str(s["id"]): s["state"].get("sun") for s in story},
    wall_by_shot={str(s["id"]): s["state"].get("wall") for s in story if s["state"].get("wall") is not None},
    hero_w={str(s["id"]): s["hero_w"] for s in story if s.get("hero_w")},
    places=len(PLACES) - 1, peaks=[(s["id"], s["peak"]) for s in S if s["peak"]])
nb = collections.Counter(s["batch"] for s in S for d in s["drawings"] if d.startswith("NEW"))
for _b, _items in CAST_NEW.items(): nb[_b] += len(_items)
stats["new_items_by_batch"] = dict(sorted(nb.items()))
stats["shots_by_batch"] = {b: [s["id"] for s in S if s["batch"] == b] for b in "ABC"}
out = dict(title="two_frogs: full shot list", version="full-v1 (built on the Memer's meme_plan.md + the lead decisions of 2026-12-10)", fps=FPS, timing_source=TIMING,
    total_frames=END, frames=[0, END - 1], end_card=[CARD, END - 1], end_card_from=CARD,
    caption_band=dict(y0=CAP[0], y1=CAP[1]), safe_box=dict(x0=60, x1=960, y0=210, y1=1600), min_shot_frames=MIN_SHOT,
    captions=dict(overrides=[], note="no overrides: the Editor's captions.json as is; every phrase from frame 4905 (84-86, the CTA) is hidden by captions.py (end card)"),
    notes=NOTES, rim_order=RIM_ORDER, cast=CAST, places=PLACES, sections=SECTIONS, trace_check=TRACE, facts_to_confirm=FACTS,
    stats=stats, problems=problems, shots=S)
json.dump(out, open(os.path.join(ROOT, "shotlist_full.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------------------------------------ md
def brief(s):
    L = ["```", "SHOT %s   %.2f-%.2f s (frames %d-%d, %.2f s)   PEAK: %s   BATCH: %s" % (s["id"], s["t0"], s["t1"], s["f0"], s["f1"] - 1, s["seconds"], s["peak"] or "no", s["batch"]),
         "WORDS: \"%s\"   (cut on '%s', i %d)" % (s["words"], W[s["first"]]["w"], s["first"]), "IDEA: " + s["idea"], "PLACE: " + s["place"],
         "CINEMATIC ANGLE: " + s["cam"], "SIZE / ANGLE / VIEW: %s | %s | %s" % (s["size"], s["angle"], s["view"]),
         "HOW EACH BODY IS SEEN (draw fresh for this camera): " + s.get("seen", "-"), "REASON: " + s["reason"]]
    L += ["TOP: " + s["top"], "MIDDLE: " + s["middle"], "BOTTOM: " + s["bottom"], "EYE GOES: " + s["eye"], "FACES: " + s["faces"]]
    if s.get("actors"): L.append("ACTORS AT THE CUT: " + "; ".join("%s = %s%s" % (a["id"], a["drawing"], (" (" + a["note"] + ")") if a["note"] else "") for a in s["actors"]))
    if s.get("state"): L.append("STATE: " + "; ".join("%s: %s" % kv for kv in s["state"].items() if kv[1] not in ("", None)))
    if s.get("overlays"): L.append("OVERLAYS: " + "; ".join("%s '%s'%s" % (o.get("kind"), o.get("text", o.get("icon", "")), (" in at f%d" % o["at_frame"]) if "at_frame" in o else " (carried from the cut)") for o in s["overlays"]))
    L.append("BEATS:")
    for b in s["beats"]: L.append("  f%s  i%s \"%s\"%+d [%s] %s" % (b.get("frame", "?"), b.get("word_index", "?"), b["phrase"], b["off"], b["kind"], b["what"]))
    if not s["beats"]: L.append("  none (complete at the cut; the camera move carries it)")
    g = s["gag"]
    if g["n"] == "none": L.append("GAG: %s | reason: %s" % (g["type"], g["reason"]))
    else: L += ["GAG %s: %s | %s | text: %s | hold %.1f s | trigger \"%s\" f%s | kind %s%s%s" % (g["n"], g["type"], g["drawn"], g["text"], g["hold_s"], g["trigger_phrase"], g.get("trigger_frame", "?"), g["source_kind"], ", modern" if g["modern"] else "", ", STRONG" if g["strong"] else ""),
                "  BUTT: %s | REACTOR: %s" % (g["butt"], g["reactor"])]
    L += ["DEVICE: " + s["device"], "LIGHT: " + s.get("light", "-"), "COLOUR: " + s["colour"] + ("  (bake mood: %s)" % s["mood"] if s.get("mood") else ""),
          "CAMERA: %s %.2f -> %.2f about %s. %s" % (s["camera"]["move"], s["camera"]["z0"], s["camera"]["z1"], s["camera"]["about"], s["camera"]["note"]),
          "MATCH: " + s["match"], "LEAVE OUT: " + s["leave_out"], "CLEAR OF BAND: " + s["clear"], "FOR THE CHOREOGRAPHER: " + s["choreo"]]
    if s.get("long_ok"): L.append("LONG OK: " + s["long_ok"])
    if s["big_poses"]: L.append("BIG POSES (own drawings): " + "; ".join(s["big_poses"]))
    L += ["DRAWINGS: " + "; ".join(s["drawings"]), "```", ""]
    return L
M = ["# two_frogs: full shot list", "", "Director, 2026-12-10. Source of truth: `video/two_frogs/work/director_shotlist_full.py` + `frogs_shots.py` (writes this file, `shotlist_full.json`, `artist_requests.md` and `motion_notes.md`; re-run after any words.json change). Built on the Memer's `meme_plan.md` with the lead's decisions of 2026-12-10 (the wave stays, no 'huh?' frame; the payoff = gold re-light and brows/mouths up only; the wall print stays, no climbing prints; frog 2 small and still in the moral; the aura landing acted, no label).", "",
     "**Timing:** " + TIMING + ". **Length:** %d frames (%.2f s); end card from frame %d. Shots tile 0..%d exactly." % (END, END / FPS, CARD, END), "",
     "**One-sentence story:** a frog climbs out of a pit that a whole crowd says is impossible, because he is deaf and took every 'give up' for 'keep going'.", "",
     "**Set and palette:** one deep earthen pit in a forest at golden hour, lit from behind by one low sun on the west rim (warm gold at the rim, cool damp teal and blue-grey below, umber mud); the sun sinks as the story clock and sits on the rim line exactly at the escape (28). The moral moves to a person's pit at dawn: blue-violet below, sunrise gold over the rim at 'climb out'.", "",
     "**Crowd order on the rim (fixed):** " + RIM_ORDER, "",
     LASTFIRST, "",
     "**Shots:** %d (%d story + end card), story average %.2f s, shortest %.2f s (shot %s), longest %.2f s (shot %s). **Changes:** %d (%.2f a second, at most %d in one second). **Gags:** %d main (%.1f a minute over the story; strong %d = %.1f a minute; picture-only %d of %d)." % (
        len(S), len(story), stats["average_story_shot_s"], stats["shortest"][0], stats["shortest"][1], stats["longest"][0], stats["longest"][1], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"],
        len(named_gags), stats["gags_a_minute"], len(stats["strong"]), stats["strong_a_minute"], len(stats["picture_only"]), len(gg)), "",
     "## Shots in one line", ""]
for s in S: M.append("%s. %.2f-%.2f s (f%d-%d, %.2f s) [%s] \"%s\" - **%s** - %s" % (s["id"], s["t0"], s["t1"], s["f0"], s["f1"] - 1, s["seconds"], s["batch"], s["words"], s["cam"], s["idea"]))
M += ["", "## Script marks and their staging", ""] + ["- " + m for m in MARKS]
M += ["", "## Cast (one hat, one colour)", ""] + ["- **%s**: %s; %s. %s. Shots %s." % (c["name"], c["hat"], c["colour"], c["role"], c["shots"]) for c in CAST]
M += ["", "## Places (reuse and side)", ""] + ["- **%s** (%s): %s" % (p["id"], p["name"], p["uses"]) for p in PLACES]
M += ["", "## Colour plan by section", ""] + ["- **%s**: %s" % (c["name"], c["colour"]) for c in SECTIONS]
M += ["", "## Peaks (best effort)", ""] + ["- Shot %s: %s" % p for p in stats["peaks"]]
M += ["", "## Notes", ""] + ["- " + n for n in NOTES]
M += ["", "## Facts on screen", ""] + ["- " + f for f in FACTS]
M += ["", "## Trace check", ""] + ["- **%s**: %s" % (t["against"], t["result"]) for t in TRACE]
M += ["", "## Briefs", ""]
for s in S: M += brief(s)
M += ["## Counts", "", "```", json.dumps(stats, ensure_ascii=False, indent=1), "```", "", "## Self-check against DIRECTOR.md (where the list misses a target, and why)", ""] + ["- " + x for x in SELFCHECK(stats, story, gg)] + [
      "", "## Checks run by the generator", ""] + (["- " + p for p in problems] if problems else ["- none failed."])
open(os.path.join(ROOT, "shotlist.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")

# ------------------------------------------------------------------------------------------------ artist requests
R = ["# two_frogs: drawings for the Artists (A / B / C)", "", "From the Director, 2026-12-10. Shot list: `video/two_frogs/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of crab_pulls and genius_habits (`video/crab_pulls/build/crab_cast.py`, `video/genius_habits/build/genius_cast.py`): painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot; people are white ball heads with dot eyes and lids and round ball hands. Frogs: the Memer's designs (`meme_plan.md` section 2) drawn in this look. Motion: `motion_notes.md` (Choreographer) and the Memer's acting notes (`meme_plan.md` 4.1).", "",
     "**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big, close framing**: frog 2 is 35-60 % of the frame width in every close shot he leads (field hero_w; crouched body, toes excluded). **Every shot has a face; never a back-of-head view** (the crowd is always seen from the pit side or along the rim; the three people in 46 are shadows only). **Frogs are real frogs**: crouched on four legs, big folded back legs, webbed toes with round pads, horizontal pupils, a visible round tympanum behind the eye, a vocal sac under the chin; no hands, nothing held or worn; the face acts. **People: round ball hands**, no digits, no ear props. **Big changes are new drawings** (falls, flips, landings, the mud depths, the rise out). **Caption band y 1290-1440** clear of faces, feet, sacs and toes; safe box x 60-960, y 210-1600. **Nothing cut by the frame edge** unless the row names a near shape cut on purpose. Grounded figures, contact shadows. No grain. Hard cuts only. **Bake the grade once per shot** (crab lesson: build/grade.py has every shot set to None; one tone fit per shot, never per state).", "",
     "Split by world so each artist owns whole places and models: " + "; ".join("%s = shots %s (%d NEW items)" % (b, ", ".join(str(x) for x in stats["shots_by_batch"][b]), nb.get(b, 0)) for b in "ABC") + ".", "",
     "## Shared models (one owner; the others import read-only and ask the owner for changes)", "", "| Model | Owner | File | Used by |", "|---|---|---|---|"] + SHARED + [""]
BN = {"A": "Artist A - the crowd's world: the crowd shouts down (4-11), the crowd gets louder (22-24) and the payoff frames (39-41); OWNS build/frogs_cast.py (frog 2, frog 1, the six crowd frogs with every sac size, the pit layout, the kept frame of 11)",
      "B": "Artist B - the pit floor and wall: frog 1 gives up (12-16), frog 2 keeps going (17-21), the escape (25-29); build/cast_B.py",
      "C": "Artist C - the fall in the forest (1-3), the rim after the escape and the reveal (30-38), the moral with people at dawn (42-47) and the end card; build/cast_C.py"}
for bt in "ABC":
    R += ["## Batch %s: %s" % (bt, BN[bt]), "", "**Sets:** " + SETS[bt], "", "**Cast and props to build:** " + KITS[bt], ""]
    if CAST_NEW.get(bt): R += ["**Model work counted in this batch's load:** " + "; ".join(CAST_NEW[bt]), ""]
    for s in S:
        if s["batch"] != bt or s["id"] == LAST: continue
        R += ["### Shot %s  (%.2f s, frames %d-%d)  %s" % (s["id"], s["seconds"], s["f0"], s["f1"] - 1, s["cam"]), "",
              "- **Idea:** " + s["idea"], "- **Who / view:** " + s["seen"], "- **Place:** %s. **Size / angle:** %s; %s." % (s["place"], s["size"], s["angle"]),
              "- **Bands:** top: %s | middle: %s | bottom: %s" % (s["top"], s["middle"], s["bottom"]),
              "- **Faces:** " + s["faces"], "- **Light:** " + s["light"], "- **Colour:** " + s["colour"] + " (bake mood `%s`)" % s["mood"]]
        if s["overlays"]: R.append("- **Overlays:** " + "; ".join("%s '%s'" % (o.get("kind"), o.get("text", o.get("icon", ""))) for o in s["overlays"]))
        if s["big_poses"]: R.append("- **Big poses (own drawings):** " + "; ".join(s["big_poses"]))
        R.append("- **Drawings:** " + "; ".join(s["drawings"]))
        R.append("- **Actors at the cut:** " + "; ".join("%s = %s" % (a["id"], a["drawing"]) for a in s["actors"]))
        swaps = ["%s -> %s (f%s)" % (x["id"], x["drawing"], b.get("frame", "?")) for b in s["beats"] for x in b.get("set", [])]
        if swaps: R.append("- **Swap drawings on beats:** " + "; ".join(swaps))
        R.append("- **Clear of band:** " + s["clear"]); R.append("")
R += ["## Questions and checks", ""] + ["%d. %s" % (k, q) for k, q in enumerate(QUESTIONS, 1)]
open(os.path.join(ROOT, "artist_requests.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")

# ------------------------------------------------------------------------------------------------ motion notes (for the Choreographer)
MN = ["# two_frogs: motion notes for the Choreographer (from the Director)", "",
      "Director, 2026-12-10, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; models: video/crab_pulls/beats_full.json and video/genius_habits/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v1 locked (5087 frames, end card from 4905).", "",
      "## Rules for this video", ""] + ["- " + r for r in MOTION_RULES] + ["", "## The beats and frames, shot by shot", "",
      "Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule) unless the shot's notes say why not. Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).", ""]
for s in S:
    if s["id"] == LAST:
        MN += ["### End card  f%d-%d" % (s["f0"], s["f1"] - 1), "", "Card whole on its first frame (4905); nothing but the ring glint loop. No caption from 4905.", ""]; continue
    MN += ["### Shot %s  f%d-%d (%.2f s)  %s" % (s["id"], s["f0"], s["f1"] - 1, s["seconds"], s["cam"]), "",
           "- Words: \"%s\"" % s["words"], "- Camera: %s %.2f -> %.2f about %s (%s)" % (s["camera"]["move"], s["camera"]["z0"], s["camera"]["z1"], s["camera"]["about"], s["camera"]["note"]),
           "- Actors at the cut: " + ("; ".join("%s = `%s`%s" % (a["id"], a["drawing"], (" (" + a["note"] + ")") if a["note"] else "") for a in s["actors"]) or "none (drawn from the shot's fields)")]
    for b in s["beats"]:
        MN.append("- **f%s** (i%s '%s' f%s %+d) [%s] %s%s" % (b.get("frame", "?"), b.get("word_index", "?"), b.get("word", b["phrase"]), b.get("word_frame", "?"), b["off"], b["kind"], b["what"],
                  ("  -> set " + ", ".join("%s=`%s`" % (x["id"], x["drawing"]) for x in b["set"])) if b.get("set") else ""))
    if not s["beats"]: MN.append("- no beat: the picture is complete at the cut")
    for o in s["overlays"]:
        if isinstance(o, dict): MN.append("- Overlay `%s` (%s '%s'): %s" % (o["id"], o.get("kind"), o.get("text", o.get("icon", "")), ("in at f%d, %s" % (o["at_frame"], o.get("in", "eased 10 f"))) if "at_frame" in o else "on from the cut (carried, screen-fixed, no re-entrance)"))
    MN += ["- Notes: " + s["choreo"], "- Quiet: yes (no bounce, no pop, no gag)" if s["gag"]["n"] == "none" and ("sincere" in s["gag"]["type"] or "quiet" in s["gag"]["type"]) else "", ""]
MN += ["## Counts", "", "- Cuts %d, beats %d, timed changes %d (%.2f a second, at most %d in one second)." % (len(S) - 1, stats["beats"], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"])]
open(os.path.join(ROOT, "motion_notes.md"), "w", encoding="utf-8").write("\n".join(x for x in MN if x is not None) + "\n")

print(json.dumps({k: stats[k] for k in ("timing_source", "length_s", "end_card_from", "shots", "average_story_shot_s", "shortest", "longest", "timed_changes", "changes_a_second", "most_in_one_second", "gags_a_minute", "strong_a_minute", "gag_gaps_over_5s_outside_quiet", "new_items_by_batch", "shots_by_batch", "low", "high_or_top", "eye_level", "wides", "over_shoulder", "profile", "looks_to_camera", "sun_by_shot", "gags_main", "gags_minor", "picture_only_share")}, indent=1, ensure_ascii=False))
print("PROBLEMS:"); [print(" -", p) for p in problems]
