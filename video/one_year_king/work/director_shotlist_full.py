"""Director: one_year_king (UNLEARN, 'The One-Year King', a parable), the whole video.
Writes ../shotlist_full.json, ../shotlist.md, ../artist_requests.md, ../motion_notes.md and runs the checks.
Run: python3 video/one_year_king/work/director_shotlist_full.py

Timing: ../words.json (Editor, voice v1, locked: 6488 frames, end card from 'Follow' = frame 6286). Every cut, beat and gag trigger is a
phrase searched in order in words.json, so a re-issued words.json re-times the whole list: re-run and read PROBLEMS.
Shot data: king_shots.py (exec). Copied in form from video/two_frogs/work/director_shotlist_full.py (2026-12-11)."""
import json, os, re, sys, collections, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FPS = 60; CAP = (1290, 1440); MIN_SHOT = 48; CARD_EXPECTED = 6286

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

exec(open(os.path.join(HERE, "king_shots.py"), encoding="utf-8").read())

for s in S:
    sec = SECTIONS[s["section"]]
    s["colour"] = (s["colour_note"] + "; " if s["colour_note"] else "") + sec["colour"]
    s["section"] = sec["name"]
    if s["id"] != "end": s["light"] = LIGHT[s["id"]]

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
    g = s["gag"]
    if g["n"] != "none":
        try: i, n = find_seq(WL, g["trigger_phrase"], s["first"]); g["trigger_index"] = i; g["trigger_frame"] = wf(i) + 1
        except KeyError: problems.append("shot %s gag trigger not found" % s["id"])

# ------------------------------------------------------------------------------------------------ checks
LAST = S[-1]["id"]; story = S[:-1]
for s in story:
    if s["seconds"] < MIN_SHOT / FPS: problems.append("shot %s is %.2f s (< 0.8 s)" % (s["id"], s["seconds"]))
    if s["seconds"] > 2.7 and not s.get("long_ok"): problems.append("shot %s is %.2f s (over 2.7 s)" % (s["id"], s["seconds"]))
    if len(s["beats"]) > 3: problems.append("shot %s has more than 3 beats" % s["id"])
    for b in s["beats"]:
        if "frame" in b and not (s["f0"] + 15 <= b["frame"] <= s["f1"] - 24):
            problems.append("shot %s beat '%s' at f%d outside [cut+15=%d, next cut-24=%d]" % (s["id"], b["phrase"], b["frame"], s["f0"] + 15, s["f1"] - 24))
    if s["seconds"] > 2.0 and not s["beats"]: problems.append("shot %s over 2 s with no beat" % s["id"])
    if not s.get("cam") or not s.get("reason") or not s["camera"].get("move"): problems.append("shot %s missing named angle, reason or camera move" % s["id"])
    if len(s.get("seen", "")) < 40: problems.append("shot %s: no 'seen' line" % s["id"])
    if "one source" not in s.get("light", ""): problems.append("shot %s: light does not name its one source" % s["id"])
    if "dutch" in s["cam_key"]: problems.append("shot %s: Dutch tilt" % s["id"])
    if s["view"].startswith("front") and s["angle"].startswith("eye"): problems.append("shot %s: front-on at eye level" % s["id"])
    if not re.search(r"\d{3,4}", s["clear"]): problems.append("shot %s: no caption-band clearance numbers" % s["id"])
    if not s.get("mood"): problems.append("shot %s: no grade mood name" % s["id"])
    if not s.get("space"): problems.append("shot %s: no SIZE BY SPACE note" % s["id"])
    if s.get("face_px") is None: problems.append("shot %s: no face size" % s["id"])
    # size by space: closes and mediums show big faces; wides say true scale
    sz = s["size"].split(":")[0]
    if sz.startswith(("close", "medium")) and not sz.startswith("medium-wide") and (s.get("face_px") or 0) < 200 and "locked" not in s["cam_key"]:
        problems.append("shot %s: a %s with a face of %s px (want 200+)" % (s["id"], sz, s.get("face_px")))
    if sz.startswith("wide") and "TRUE SCALE" not in s["space"]: problems.append("shot %s: a wide without TRUE SCALE" % s["id"])
    for d in s["drawings"] + [s["seen"]]:
        if re.search(r"\bfingers?\b|thumbs?\b|pointing finger", d, re.I): problems.append("shot %s: fingers/thumbs (ball hands): %.60s" % (s["id"], d))
    ids = {a["id"] for a in s.get("actors", [])}
    for b in s["beats"]:
        for x in b.get("set", []):
            if x["id"] not in ids: problems.append("shot %s: beat sets actor '%s' not in the shot's actors" % (s["id"], x["id"]))
    if s["gag"].get("text", "none") not in ("none", ""): problems.append("shot %s: on-screen words (Memer: none)" % s["id"])
for a, b in zip(S, S[1:]):
    if a["cam_key"] == b["cam_key"]: problems.append("shots %s-%s same named angle (%s)" % (a["id"], b["id"], a["cam_key"]))
    if a["size"].split(":")[0] == b["size"].split(":")[0] and a["angle"].split(" ")[0] == b["angle"].split(" ")[0]:
        problems.append("shots %s-%s same size and angle (%s / %s)" % (a["id"], b["id"], a["size"].split(":")[0], a["angle"].split(" ")[0]))
# one_year_king checks --------------------------------------------------------------------------------------------------------
BACK_OF_HEAD = re.compile(r"back of (his|her|the|a|their) heads?|rear view|from behind (him|her|the king|the crowd|them)|over (his|her|the [a-z]+'s) shoulder,? (we|toward)|\bOTS\b|over-the-shoulder", re.I)
for s in story:
    if s["faces"].strip() in ("", "-") or not s.get("actors"): problems.append("shot %s: no named face / no actors" % s["id"])
    for fld in ("seen", "view", "cam"):
        txt = re.sub(r"(never|no|not) (the )?back of (a|his|her|the) heads?|back of heads \(|Back of (his|her|anyone's|heads)[^.]*", "", s.get(fld, ""))
        if BACK_OF_HEAD.search(txt): problems.append("shot %s: back-of-head wording in %s" % (s["id"], fld))
    if re.search(r"scythe", s["seen"], re.I) and not re.search(r"never (raised |held )?(up )?(diagonally )?like a scythe|never held like a scythe|never raised like a scythe", s["seen"], re.I):
        problems.append("shot %s: a scythe in 'seen'" % s["id"])
    if re.search(r"\b(skull|skeleton|bones?|grave)\b", s["seen"], re.I): problems.append("shot %s: death imagery in 'seen'" % s["id"])
# the runner: every Year Glass return in the one locked camera, never adjacent
runner = [s for s in story if s.get("runner")]
for s in runner:
    if s["cam_key"] != "locked_throne": problems.append("runner shot %s is not on the locked camera" % s["id"])
    if s["camera"]["z0"] != 1.0 or s["camera"]["z1"] != 1.0: problems.append("runner shot %s: the locked camera moves" % s["id"])
for s in story:
    if s["cam_key"] == "locked_throne" and not s.get("runner"): problems.append("shot %s on the locked camera without a runner tag" % s["id"])
# the island never goes back (wild -> smoke -> lights -> built)
ORDER = {"wild": 0, "smoke": 1, "lights": 2, "built": 3}; prev = 0
for s in story:
    v = s["state"].get("island")
    if v is None: continue
    if ORDER[v] < prev: problems.append("shot %s: the island goes back (%s)" % (s["id"], v))
    prev = max(prev, ORDER[v])
# the sincere zone: from 'The young king said' to the card, no gags
SINC = wf(find_seq(WL, "The young king said")[0])
for s in story:
    if s["f0"] >= SINC and s["gag"]["n"] != "none": problems.append("shot %s: a gag in the sincere zone (reveal/moral)" % s["id"])
# the last frame rhymes the first
if S[0]["cam_key"] != story[-1]["cam_key"]: problems.append("the last story shot does not reuse frame 1's camera")
if [s["id"] for s in S if s.get("peak")] != [1, 40, 46, 59]: problems.append("peaks are not 1, 40, 46, 59")
if S[-1]["first"] != find_seq(WL, "Follow Unlearn")[0]: problems.append("end card not on 'Follow'")
if S[-1]["f0"] != CARD_EXPECTED: problems.append("end card from f%d, timing.md says %d" % (S[-1]["f0"], CARD_EXPECTED))
if S[0]["f0"] != 0 or S[-1]["f1"] != END or END != 6488: problems.append("shots do not tile 0..6488")
for a, b in zip(S, S[1:]):
    if a["f1"] != b["f0"]: problems.append("gap/overlap between %s and %s" % (a["id"], b["id"]))
# gags: gaps outside the quiet zones
gg = [s["gag"] for s in S if s["gag"]["n"] != "none"]
CARD = S[-1]["f0"]
QUIET = [(wf(find_seq(WL, "No one who went")[0]), wf(find_seq(WL, "So, every king")[0])), (SINC, CARD)]
gf = sorted(g["trigger_frame"] for g in gg if "trigger_frame" in g)
gaps = []
pts = sorted(set([0] + gf + [q for qq in QUIET for q in qq]))
for a, b in zip(pts, pts[1:]):
    if any(q0 <= a and b <= q1 for q0, q1 in QUIET): continue
    if b - a > 5 * FPS: gaps.append((round(a / FPS, 1), round(b / FPS, 1)))

# ------------------------------------------------------------------------------------------------ stats
changes = sorted([s["f0"] for s in S[1:]] + [b["frame"] for s in S for b in s["beats"] if "frame" in b])
per_sec = collections.Counter(f // FPS for f in changes)
named_gags = [g for g in gg if not g.get("minor") and not g.get("warm")]
JOKE_END = wf(find_seq(WL, "But he walked")[0])
stats = dict(timing_source=TIMING, length_frames=END, length_s=round(END / FPS, 2), end_card_from=CARD, shots=len(S), story_shots=len(story),
    average_story_shot_s=round(CARD / FPS / len(story), 2), shortest=min((s["seconds"], s["id"]) for s in story), longest=max((s["seconds"], s["id"]) for s in story),
    beats=sum(len(s["beats"]) for s in S), timed_changes=len(changes), changes_a_second=round(len(changes) / (END / FPS), 2), most_in_one_second=max(per_sec.values()),
    gags=[g["n"] for g in gg], gags_main=[g["n"] for g in named_gags], gags_a_minute=round(len(named_gags) / (JOKE_END / 3600), 1), gags_minor=[g["n"] for g in gg if g.get("minor")], gags_warm=[g["n"] for g in gg if g.get("warm")],
    strong=[g["n"] for g in gg if g["strong"]], strong_a_minute=round(len([g for g in gg if g["strong"] and not g.get("warm")]) / (JOKE_END / 3600), 1), picture_only_share=round(len([g for g in gg if g["source_kind"] in ("P", "B")]) / max(1, len(gg)), 2),
    modern=[g["n"] for g in gg if g["modern"]], picture_only=[g["n"] for g in gg if g["source_kind"] in ("P", "B")],
    gag_gaps_over_5s_outside_quiet=gaps,
    low=[s["id"] for s in story if s["angle"].startswith(("low", "worm", "slightly low"))],
    high_or_top=[s["id"] for s in story if s["angle"].startswith(("high", "top"))],
    eye_level=[s["id"] for s in story if s["angle"].startswith("eye")],
    wides=[s["id"] for s in story if s["size"].startswith(("wide", "full")) and s["cam_key"] != "locked_throne"],
    locked_runner=[s["id"] for s in story if s["cam_key"] == "locked_throne"],
    over_shoulder=[s["id"] for s in story if "ots" in s["cam_key"]],
    profile=[s["id"] for s in story if "profile" in s["cam_key"]],
    front_on_eye=[s["id"] for s in story if s["view"].startswith("front") and s["angle"].startswith("eye")],
    looks_to_camera=[s["id"] for s in story if "LOOK TO CAMERA" in s["device"]],
    face_px={str(s["id"]): s["face_px"] for s in story},
    island_by_shot={str(s["id"]): s["state"].get("island") for s in story if s["state"].get("island")},
    places=len(PLACES) - 1, peaks=[(s["id"], s["peak"]) for s in S if s["peak"]])
nb = collections.Counter(s["batch"] for s in S for d in s["drawings"] if d.startswith("NEW"))
for _b, _items in CAST_NEW.items(): nb[_b] += len(_items)
stats["new_items_by_batch"] = dict(sorted(nb.items()))
stats["shots_by_batch"] = {b: [s["id"] for s in S if s["batch"] == b] for b in "ABC"}
stats["frames_by_batch"] = {b: sum(s["f1"] - s["f0"] for s in S if s["batch"] == b) for b in "ABC"}
def ranges(b):
    out = []
    for s in S:
        if s["batch"] != b: continue
        if out and out[-1][1] == s["f0"]: out[-1][1] = s["f1"]
        else: out.append([s["f0"], s["f1"]])
    return ["%d-%d" % (a, z - 1) for a, z in out]
stats["frame_ranges_by_batch"] = {b: ranges(b) for b in "ABC"}
out = dict(title="one_year_king: full shot list", version="full-v1 (built on the Memer's meme_plan.md + the lead decisions of 2026-12-11)", fps=FPS, timing_source=TIMING,
    total_frames=END, frames=[0, END - 1], end_card=[CARD, END - 1], end_card_from=CARD,
    caption_band=dict(y0=CAP[0], y1=CAP[1]), safe_box=dict(x0=60, x1=960, y0=210, y1=1600), min_shot_frames=MIN_SHOT,
    captions=dict(overrides=[], note="no overrides: the Editor's captions.json as is; every phrase from frame 6286 (the CTA) is hidden by captions.py (end card)"),
    locked_camera=LOCKED, notes=NOTES, cast=CAST, places=PLACES, sections=SECTIONS, trace_check=TRACE, facts_to_confirm=FACTS,
    stats=stats, problems=problems, shots=S)
json.dump(out, open(os.path.join(ROOT, "shotlist_full.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ------------------------------------------------------------------------------------------------ md
def brief(s):
    L = ["```", "SHOT %s   %.2f-%.2f s (frames %d-%d, %.2f s)   PEAK: %s   BATCH: %s%s" % (s["id"], s["t0"], s["t1"], s["f0"], s["f1"] - 1, s["seconds"], s["peak"] or "no", s["batch"], ("   RUNNER: " + s["runner"]) if s.get("runner") else ""),
         "WORDS: \"%s\"   (cut on '%s', i %d)" % (s["words"], W[s["first"]]["w"], s["first"]), "IDEA: " + s["idea"], "PLACE: " + s["place"],
         "CINEMATIC ANGLE: " + s["cam"], "SIZE / ANGLE / VIEW: %s | %s | %s" % (s["size"], s["angle"], s["view"]),
         "SIZE BY SPACE: %s (face %s px)" % (s.get("space", "-"), s.get("face_px")),
         "HOW EACH BODY IS SEEN (draw fresh for this camera): " + s.get("seen", "-"), "REASON: " + s["reason"]]
    L += ["TOP: " + s["top"], "MIDDLE: " + s["middle"], "BOTTOM: " + s["bottom"], "EYE GOES: " + s["eye"], "FACES: " + s["faces"]]
    if s.get("actors"): L.append("ACTORS AT THE CUT: " + "; ".join("%s = %s%s" % (a["id"], a["drawing"], (" (" + a["note"] + ")") if a["note"] else "") for a in s["actors"]))
    if s.get("state"): L.append("STATE: " + "; ".join("%s: %s" % kv for kv in s["state"].items() if kv[1] not in ("", None)))
    L.append("BEATS:")
    for b in s["beats"]: L.append("  f%s  i%s \"%s\"%+d [%s] %s" % (b.get("frame", "?"), b.get("word_index", "?"), b["phrase"], b["off"], b["kind"], b["what"]))
    if not s["beats"]: L.append("  none (complete at the cut; the camera move carries it)")
    g = s["gag"]
    if g["n"] == "none": L.append("GAG: %s | reason: %s" % (g["type"], g["reason"]))
    else: L += ["GAG %s: %s | %s | text: %s | hold %.1f s | trigger \"%s\" f%s | kind %s%s%s%s" % (g["n"], g["type"], g["drawn"], g["text"], g["hold_s"], g["trigger_phrase"], g.get("trigger_frame", "?"), g["source_kind"], ", modern" if g["modern"] else "", ", STRONG" if g["strong"] else "", ", warm" if g.get("warm") else ""),
                "  BUTT: %s | REACTOR: %s" % (g["butt"], g["reactor"])]
    L += ["DEVICE: " + s["device"], "LIGHT: " + s.get("light", "-"), "COLOUR: " + s["colour"] + ("  (bake mood: %s)" % s["mood"] if s.get("mood") else ""),
          "CAMERA: %s %.2f -> %.2f about %s. %s" % (s["camera"]["move"], s["camera"]["z0"], s["camera"]["z1"], s["camera"]["about"], s["camera"]["note"]),
          "MATCH: " + s["match"], "LEAVE OUT: " + s["leave_out"], "CLEAR OF BAND: " + s["clear"], "FOR THE CHOREOGRAPHER: " + s["choreo"]]
    if s.get("long_ok"): L.append("LONG OK: " + s["long_ok"])
    if s["big_poses"]: L.append("BIG POSES (own drawings): " + "; ".join(s["big_poses"]))
    L += ["DRAWINGS: " + "; ".join(s["drawings"]), "```", ""]
    return L
M = ["# one_year_king: full shot list", "", "Director, 2026-12-11. Source of truth: `video/one_year_king/work/director_shotlist_full.py` + `king_shots.py` (writes this file, `shotlist_full.json`, `artist_requests.md` and `motion_notes.md`; re-run after any words.json change). Built on the Memer's `meme_plan.md` with the lead's decisions of 2026-12-11 (G16 plain warm staging; the Year Glass runner; the plank lift; the portrait gallery; G20b kept; the sincere glass on 'one year on the throne'; the timekeeper's smile as a cut-in).", "",
     "**Timing:** " + TIMING + ". **Length:** %d frames (%.2f s); end card from frame %d. Shots tile 0..%d exactly." % (END, END / FPS, CARD, END), "",
     "**One-sentence story:** every one-year king partied and was dragged to the boat crying, until one quiet king spent his year building the island he would have to live on, and walked to the boat smiling.", "",
     "**Look:** the house look of two_frogs v3 (LOOK_FIX.md, lead brief): thick even warm-dark ink on every shape, figures hard cel and sharp, sets painterly 3D in true perspective, outlined clouds in golden-hour and sunrise skies, no blur/haze/glow over figures. **SIZE BY SPACE:** wides at true scale (the king small on the throne in a huge hall, the boat small on the sea), closes with faces 300-380 px across.", "",
     "**The locked camera (Year Glass runner):** " + LOCKED, "",
     LASTFIRST, "",
     "**Shots:** %d (%d story + end card), story average %.2f s, shortest %.2f s (shot %s), longest %.2f s (shot %s). **Changes:** %d (%.2f a second, at most %d in one second). **Gags:** %d main in the joke layer (%.1f a minute over 0-%.0f s; strong %d), %d minor, %d warm; none from 'The young king said' to the end." % (
        len(S), len(story), stats["average_story_shot_s"], stats["shortest"][0], stats["shortest"][1], stats["longest"][0], stats["longest"][1], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"],
        len(named_gags), stats["gags_a_minute"], JOKE_END / FPS, len([g for g in gg if g["strong"] and not g.get("warm")]), len(stats["gags_minor"]), len(stats["gags_warm"])), "",
     "**Artist split:** " + "; ".join("%s = shots %s (%d frames; ranges %s)" % (b, ", ".join(str(x) for x in stats["shots_by_batch"][b]), stats["frames_by_batch"][b], ", ".join(stats["frame_ranges_by_batch"][b])) for b in "ABC") + ".", "",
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
M += ["## Counts", "", "```", json.dumps({k: v for k, v in stats.items() if k != "face_px"}, ensure_ascii=False, indent=1), "```", "", "## Self-check against DIRECTOR.md (where the list misses a target, and why)", ""] + ["- " + x for x in SELFCHECK(stats, story, gg)] + [
      "", "## Checks run by the generator", ""] + (["- " + p for p in problems] if problems else ["- none failed."])
open(os.path.join(ROOT, "shotlist.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")

# ------------------------------------------------------------------------------------------------ artist requests
R = ["# one_year_king: drawings for the Artists (A / B / C)", "", "From the Director, 2026-12-11. Shot list: `video/one_year_king/shotlist.md` (`shotlist_full.json`). LOOK: the house look approved on two_frogs v3 (`video/two_frogs/LOOK_FIX.md`, `video/one_year_king/LEAD_BRIEF.md`; A's lookdev in `video/one_year_king/lookdev/`): thick even warm-dark ink (#2a1d1f) on EVERY shape, figures hard cel with one hard shadow shape, a small sharp gloss and inner ink at overlaps, SHARP (no blur, haze or glow over a figure); sets painterly 3D with smooth form shading from one source in believable perspective; golden-hour or sunrise skies with outlined clouds. People: white ball heads, flat acting faces, ROUND BALL HANDS, big and chest-up in closes. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` 4.1).", "",
     "**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **SIZE BY SPACE**: wides at true scale against the set (field `space`), closes with the face as big as the field `face_px` says (300-380 px across). **Every shot has a face; never the back of a head.** **No figure cut by the frame edge** unless the row names a near shape cut on purpose (big things are cut: the glass in 5, the portraits in 3, the food pile in 28, his legs at mid-thigh in 40). **Big changes are new drawings.** **Caption band y 1290-1440** clear of faces, hands, crowns and the glass; safe box x 60-960, y 210-1600. **The boatman is never Death**: round kind face, hood pushed back, plain oar never raised like a scythe. **The Year Glass and its locked camera belong to A**: one plate, never moved. No grain. Hard cuts only. **Bake the grade once per shot** (grade.SHOT_ONEYEAR is None for every story shot).", "",
     "Split by world so each artist owns whole places and models: " + "; ".join("%s = shots %s (%d frames; %d NEW items)" % (b, ", ".join(str(x) for x in stats["shots_by_batch"][b]), stats["frames_by_batch"][b], nb.get(b, 0)) for b in "ABC") + ".", "",
     "## Shared models (one owner; the others import read-only and ask the owner for changes)", "", "| Model | Owner | File | Used by |", "|---|---|---|---|"] + SHARED + [""]
BN = {"A": "Artist A - the palace: the hook (1-10), the party kings in the hall (16, 20-22), every LOCKED-camera return (7, 10, 16, 20, 22, 26, 29, 34, 38, 56) and the timekeeper's cut-in (39); OWNS build/cast_king.py and build/sets_king.py (the cast, the hall, the gallery, the bakery, the harbour plate, the Island function, the Year Glass)",
      "B": "Artist B - the young king's year and the shore: the feast verbs (17-19), the quay at dusk (23), the young king's first days (24-25, 27-28), the sending (30-33), the last day at the shore (35-37, 40), the boatman's question (41-43); build/cast_B.py",
      "C": "Artist C - every island and sea shot: the crossing and the wild island (11-15), the answer and the reveal (44-52), the moral with the modern young man (53-55, 57-59) and the end card; build/cast_C.py (C builds the modern young man; A's 56 imports him)"}
for bt in "ABC":
    R += ["## Batch %s: %s" % (bt, BN[bt]), "", "**Sets:** " + SETS[bt], "", "**Cast and props to build:** " + KITS[bt], ""]
    if CAST_NEW.get(bt): R += ["**Model work counted in this batch's load:** " + "; ".join(CAST_NEW[bt]), ""]
    R += ["**Frame ranges:** " + ", ".join(stats["frame_ranges_by_batch"][bt]), ""]
    for s in S:
        if s["batch"] != bt or s["id"] == LAST: continue
        R += ["### Shot %s  (%.2f s, frames %d-%d)  %s" % (s["id"], s["seconds"], s["f0"], s["f1"] - 1, s["cam"]), "",
              "- **Idea:** " + s["idea"], "- **Who / view:** " + s["seen"], "- **Place:** %s. **Size / angle:** %s; %s." % (s["place"], s["size"], s["angle"]),
              "- **Size by space:** %s" % s["space"],
              "- **Bands:** top: %s | middle: %s | bottom: %s" % (s["top"], s["middle"], s["bottom"]),
              "- **Faces:** " + s["faces"], "- **Light:** " + s["light"], "- **Colour:** " + s["colour"] + " (bake mood `%s`)" % s["mood"]]
        if s["big_poses"]: R.append("- **Big poses (own drawings):** " + "; ".join(s["big_poses"]))
        R.append("- **Drawings:** " + "; ".join(s["drawings"]))
        R.append("- **Actors at the cut:** " + "; ".join("%s = %s" % (a["id"], a["drawing"]) for a in s["actors"]))
        swaps = ["%s -> %s (f%s)" % (x["id"], x["drawing"], b.get("frame", "?")) for b in s["beats"] for x in b.get("set", [])]
        if swaps: R.append("- **Swap drawings on beats:** " + "; ".join(swaps))
        R.append("- **Leave out:** " + s["leave_out"]); R.append("- **Clear of band:** " + s["clear"]); R.append("")
R += ["## Questions and checks", ""] + ["%d. %s" % (k, q) for k, q in enumerate(QUESTIONS, 1)]
open(os.path.join(ROOT, "artist_requests.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")

# ------------------------------------------------------------------------------------------------ motion notes (for the Choreographer)
MN = ["# one_year_king: motion notes for the Choreographer (from the Director)", "",
      "Director, 2026-12-11, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`; models: video/two_frogs/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v1 locked (6488 frames, end card from 6286).", "",
      "## Rules for this video", ""] + ["- " + r for r in MOTION_RULES] + ["", "## The beats and frames, shot by shot", "",
      "Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset. Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).", ""]
for s in S:
    if s["id"] == LAST:
        MN += ["### End card  f%d-%d" % (s["f0"], s["f1"] - 1), "", "Card whole on its first frame (6286); nothing but the ring glint loop. No caption from 6286.", ""]; continue
    MN += ["### Shot %s  f%d-%d (%.2f s)  %s" % (s["id"], s["f0"], s["f1"] - 1, s["seconds"], s["cam"]), "",
           "- Words: \"%s\"" % s["words"], "- Camera: %s %.2f -> %.2f about %s (%s)" % (s["camera"]["move"], s["camera"]["z0"], s["camera"]["z1"], s["camera"]["about"], s["camera"]["note"]),
           "- Actors at the cut: " + ("; ".join("%s = `%s`%s" % (a["id"], a["drawing"], (" (" + a["note"] + ")") if a["note"] else "") for a in s["actors"]) or "none")]
    for b in s["beats"]:
        MN.append("- **f%s** (i%s '%s' f%s %+d) [%s] %s%s" % (b.get("frame", "?"), b.get("word_index", "?"), b.get("word", b["phrase"]), b.get("word_frame", "?"), b["off"], b["kind"], b["what"],
                  ("  -> set " + ", ".join("%s=`%s`" % (x["id"], x["drawing"]) for x in b["set"])) if b.get("set") else ""))
    if not s["beats"]: MN.append("- no beat: the picture is complete at the cut")
    MN += ["- Notes: " + s["choreo"]]
    if s["gag"]["n"] == "none" and re.search(r"sincere|quiet", s["gag"]["type"]): MN.append("- Quiet: yes (no bounce, no pop, no gag)")
    MN.append("")
MN += ["## Counts", "", "- Cuts %d, beats %d, timed changes %d (%.2f a second, at most %d in one second)." % (len(S) - 1, stats["beats"], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"])]
open(os.path.join(ROOT, "motion_notes.md"), "w", encoding="utf-8").write("\n".join(MN) + "\n")

print(json.dumps({k: stats[k] for k in ("timing_source", "length_s", "end_card_from", "shots", "average_story_shot_s", "shortest", "longest", "timed_changes", "changes_a_second", "most_in_one_second", "gags_main", "gags_a_minute", "strong_a_minute", "gag_gaps_over_5s_outside_quiet", "new_items_by_batch", "shots_by_batch", "frames_by_batch", "frame_ranges_by_batch", "low", "high_or_top", "eye_level", "wides", "locked_runner", "profile", "picture_only_share")}, indent=1, ensure_ascii=False))
print("PROBLEMS:"); [print(" -", p) for p in problems]
