"""Director: fish_market (UNLEARN, 'Your Friends Are a Room Too'), the whole video.
Writes ../shotlist_full.json, ../shotlist.md, ../artist_requests.md, ../motion_notes.md and runs the checks.
Run: python3 video/fish_market/work/director_shotlist_full.py

Timing: ../words.json (Editor, voice v2, locked 2026-12-10: 3348 frames, end card from 'Follow' = frame 3189). Every cut, beat, tag entrance and
gag trigger is a phrase searched in order in words.json, so a re-issued words.json re-times the whole list: re-run and read PROBLEMS.
Shot data: fish_shots.py (exec). Copied in form from video/crow_resentment/work/director_shotlist_full.py (2026-12-10)."""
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
TIMING = "words.json (Editor, voice v2, locked 2026-12-10)"
W = {w["i"]: w for w in WL}
CURSOR = [1]
def at(phrase):
    k, n = find_seq(WL, phrase, CURSOR[0]); CURSOR[0] = k; return k
def wf(i): return W[i]["f0"]

def G(n, type, drawn, text, hold_s, trigger, butt, reactor, strong, kind, modern, carried="", part=""):
    return dict(n=n, type=type, drawn=drawn, text=text, hold_s=hold_s, trigger_phrase=trigger, butt=butt, reactor=reactor, strong=strong, source_kind=kind, modern=modern, carried=carried, part=part)
def NOGAG(why, reason): return dict(n="none", type=why, reason=reason)
def C(move, z0, z1, about, note): return dict(move=move, z0=z0, z1=z1, zoom_from=z0, zoom_to=z1, about=about, note=note)
def B(phrase, off, kind, what, sets=None):
    d = dict(phrase=phrase, off=off, kind=kind, what=what)
    if sets: d["set"] = [dict(id=a, drawing=b) for a, b in sets]
    return d
def A(id, drawing, note=""): return dict(id=id, drawing=drawing, note=note, at="chest")

exec(open(os.path.join(HERE, "fish_shots.py"), encoding="utf-8").read())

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
            try: i, n = find_seq(WL, o["in_phrase"], s["first"]); o["at_frame"] = max(wf(i), s["f0"]) + o.get("in_off", 0)
            except KeyError: problems.append("shot %s overlay phrase not found: %r" % (s["id"], o["in_phrase"]))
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
        if re.search(r"\bdog\b[^;]*\b(hands?|arms?|fingers?)\b", d, re.I): problems.append("shot %s: the dog with hands/arms? %s" % (s["id"], d))
        if re.search(r"\b(back of (the )?head|from behind)\b", d, re.I) and not re.search(r"cheek|ear|three-quarter", d, re.I):
            problems.append("shot %s: a back-of-head view with no cheek/ear: %s" % (s["id"], d))
    ids = {a["id"] for a in s.get("actors", [])}
    for b in s["beats"]:
        for x in b.get("set", []):
            if x["id"] not in ids: problems.append("shot %s: beat sets actor '%s' not in the shot's actors" % (s["id"], x["id"]))
    txt = " ".join([s["gag"].get("text", "")] + [o.get("text", "") for o in s["overlays"] if isinstance(o, dict) and o.get("kind") != "source_tag"])
    if txt.strip() and txt.strip().lower() not in ("none", "my 5-year plan (the cover, readable)", "my 5-year plan (the cover)"):
        problems.append("shot %s: readable text other than MY 5-YEAR PLAN: %r" % (s["id"], txt))
    if re.search(r"\b(1\.7|25 ?%|57 ?%|average of the five)\b", " ".join(s["drawings"]) + s["idea"]): problems.append("shot %s: an unsupported number on screen" % s["id"])
for a, b in zip(S, S[1:]):
    if b.get("rhyme_ok"): continue                                      # the rule of three (G10b): same layout x3 on purpose
    if a["cam_key"] == b["cam_key"]: problems.append("shots %s-%s same named angle (%s)" % (a["id"], b["id"], a["cam_key"]))
    if a["size"].split(":")[0] == b["size"].split(":")[0] and a["angle"].split(" ")[0] == b["angle"].split(" ")[0]:
        problems.append("shots %s-%s same size and angle (%s / %s)" % (a["id"], b["id"], a["size"].split(":")[0], a["angle"].split(" ")[0]))
# the notebook and the hero's look never go back
for key, order in (("notebook", NOTEBOOK), ("look", HERO_LOOK)):
    prev = -1
    for s in story:
        v = s["state"].get(key)
        if v is None: continue
        if v not in order: problems.append("shot %s: unknown %s '%s'" % (s["id"], key, v)); continue
        if order.index(v) < prev: problems.append("shot %s: %s goes back (%s)" % (s["id"], key, v))
        prev = order.index(v)
# source tags: on while each claim is spoken (factsheet + lead), ending on the cut that ends the claim; none in the advice / overclaim lines
TAGS = {"tag_proverb": ("Based on an old proverb", "Don't touch", "Now do the same"),
        "tag_hatfield": ("Hatfield et al., 1993", "And your friends", "Sit with three people who complain"),
        "tag_smr": ("Schwartz-Mette & Rose, 2012", "Sit with three people who complain", "And soon"),
        "tag_nanda": ("Nanda & Sørensen, 2010", "catch yourself", "You pick up"),
        "tag_mas": ("Mas & Moretti, 2009", "You pick up", "Nobody forces"),
        "tag_chartrand": ("Chartrand & Bargh, 1999", "Nobody forces", "So before")}
tag_span = {}
for s in story:
    for o in s["overlays"]:
        if isinstance(o, dict) and o.get("kind") == "source_tag":
            a0 = o.get("at_frame", s["f0"]); sp = tag_span.setdefault(o["id"], [a0, s["f1"]]); sp[0] = min(sp[0], a0); sp[1] = max(sp[1], s["f1"])
for tid, (txt, inw, offw) in TAGS.items():
    if tid not in tag_span: problems.append("source tag %s missing" % tid); continue
    sp = tag_span[tid]; on = wf(find_seq(WL, inw)[0]); off = wf(find_seq(WL, offw)[0])
    if sp[1] != off: problems.append("tag %s ends f%d, expected the cut at f%d" % (tid, sp[1], off))
    if not (on <= sp[0] <= on + 20): problems.append("tag %s enters f%d, expected within 20 f of its first word f%d" % (tid, sp[0], on))
for tid in tag_span:
    if tid not in TAGS: problems.append("unknown source tag %s" % tid)
NO_TAG = [(wf(find_seq(WL, "And soon")[0]), wf(find_seq(WL, "Sit with three people who are")[0])), (wf(find_seq(WL, "So before")[0]), END)]
for lo, hi in NO_TAG:
    for s in story:
        if s["f0"] >= lo and s["f1"] <= hi and any(isinstance(o, dict) and o.get("kind") == "source_tag" for o in s["overlays"]):
            problems.append("shot %s: a source tag on an overclaim or advice line (fact sheet: none)" % s["id"])
if S[-1]["first"] != find_seq(WL, "Follow UNLEARN")[0]: problems.append("end card not on 'Follow'")
if S[-1]["f0"] != 3189: problems.append("end card from f%d, timing.md says 3189" % S[-1]["f0"])
night = wf(find_seq(WL, "night.")[0])
if not any(s["f0"] == night for s in story): problems.append("no cut on 'night.' (G1's Gilligan cut)")
if S[0]["seconds"] > 2.1: problems.append("hook frame longer than 2.1 s")   # fish: the Gilligan cut must sit on 'night.' (f125 = 2.08 s)
if S[0]["f0"] != 0 or S[-1]["f1"] != END: problems.append("shots do not tile 0..%d" % END)
for a, b in zip(S, S[1:]):
    if a["f1"] != b["f0"]: problems.append("gap/overlap between %s and %s" % (a["id"], b["id"]))
# gags: gaps outside the quiet zones
gg = [s["gag"] for s in S if s["gag"]["n"] != "none"]
CARD = S[-1]["f0"]
QUIET = [(wf(find_seq(WL, "So before")[0]), END)]
gf = sorted(g["trigger_frame"] for g in gg if "trigger_frame" in g)
gaps = []
pts = sorted(set([0] + gf + [q for qq in QUIET for q in qq]))
for a, b in zip(pts, pts[1:]):
    if any(q0 <= a and b <= q1 for q0, q1 in QUIET): continue
    if b - a > 5 * FPS: gaps.append((round(a / FPS, 1), round(b / FPS, 1)))
for s in story:
    if s["gag"]["n"] != "none" and any(q0 <= s["f0"] < q1 for q0, q1 in QUIET):
        problems.append("shot %s: a gag in a quiet zone" % s["id"])

# ------------------------------------------------------------------------------------------------ stats
changes = sorted([s["f0"] for s in S[1:]] + [b["frame"] for s in S for b in s["beats"] if "frame" in b])
per_sec = collections.Counter(f // FPS for f in changes)
named_gags = list({g["n"]: g for g in gg}.values())            # one entry per gag (a gag split over shots counts once)
stats = dict(timing_source=TIMING, length_frames=END, length_s=round(END / FPS, 2), end_card_from=CARD, shots=len(S), story_shots=len(story),
    average_story_shot_s=round(CARD / FPS / len(story), 2), shortest=min((s["seconds"], s["id"]) for s in story), longest=max((s["seconds"], s["id"]) for s in story),
    beats=sum(len(s["beats"]) for s in S), timed_changes=len(changes), changes_a_second=round(len(changes) / (END / FPS), 2), most_in_one_second=max(per_sec.values()),
    gags=[g["n"] for g in named_gags], gags_minor=[g["n"] for g in named_gags if g["n"].endswith("b")], gags_a_minute=round(len(named_gags) / (CARD / 3600), 1),
    strong=[g["n"] for g in named_gags if g["strong"]], strong_a_minute=round(len([g for g in named_gags if g["strong"]]) / (CARD / 3600), 1),
    modern=[g["n"] for g in named_gags if g["modern"]], picture_only=[g["n"] for g in named_gags if g["source_kind"] in ("P", "B")],
    gag_shots={g: [s["id"] for s in S if s["gag"]["n"] == g] for g in [x["n"] for x in named_gags]},
    gag_gaps_over_5s_outside_quiet=gaps,
    low=[s["id"] for s in story if s["angle"].startswith(("low", "worm"))],
    high_or_top=[s["id"] for s in story if s["angle"].startswith(("high", "top"))],
    eye_level=[s["id"] for s in story if s["angle"].startswith("eye")],
    wides=[s["id"] for s in story if s["size"].startswith(("wide", "full"))], over_shoulder=[s["id"] for s in story if "ots" in s["cam_key"]],
    profile=[s["id"] for s in story if "profile" in s["cam_key"] or "profile" in s["view"].split(";")[0]],
    front_on_eye=[s["id"] for s in story if s["view"].startswith("front") and s["angle"].startswith("eye")],
    looks_to_camera=[s["id"] for s in story if "LOOK TO CAMERA" in s["device"]],
    source_tags={k: [round(v[0] / FPS, 2), round(v[1] / FPS, 2)] for k, v in tag_span.items()},
    notebook_by_shot={str(s["id"]): s["state"].get("notebook") for s in story},
    look_by_shot={str(s["id"]): s["state"].get("look") for s in story},
    workshop_cameras=[s["id"] for s in story if s["cam_key"].startswith("ws_")],
    places=len(PLACES) - 1, peaks=[(s["id"], s["peak"]) for s in S if s["peak"]])
nb = collections.Counter(s["batch"] for s in S for d in s["drawings"] if d.startswith("NEW"))
stats["new_items_by_batch"] = dict(sorted(nb.items()))
stats["shots_by_batch"] = {b: [s["id"] for s in S if s["batch"] == b] for b in "ABC"}
out = dict(title="fish_market: full shot list", version="full-v1 (built on the Memer's meme_plan.md + lead decisions: hero male, newcomer woman in the close, 1.2 s beat after 'sticks.', MY 5-YEAR PLAN the only prop text, G6b drops first, G8 one continuous pan, cheerful market, quiet zone from 'So before', one Mas & Moretti tag over 30.0-34.3 s, standard UNLEARN card from 3189; G10 payoff moved to 'It just sticks.')", fps=FPS, timing_source=TIMING,
    total_frames=END, frames=[0, END - 1], end_card=[CARD, END - 1], end_card_from=CARD,
    caption_band=dict(y0=CAP[0], y1=CAP[1]), safe_box=dict(x0=60, x1=960, y0=210, y1=1600), min_shot_frames=MIN_SHOT,
    captions=dict(overrides=[], note="no overrides: the Editor's captions.json as is; the CTA phrases 58-59 (from frame 3189) are hidden by captions.py, so the end card stays clean (lead)"),
    notes=NOTES, cast=CAST, places=PLACES, sections=SECTIONS, trace_check=TRACE, facts_to_confirm=FACTS,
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
M = ["# fish_market: full shot list", "", "Director, 2026-12-10. Source of truth: `video/fish_market/work/director_shotlist_full.py` + `fish_shots.py` (writes this file, `shotlist_full.json`, `artist_requests.md` and `motion_notes.md`; re-run after any words.json change). Built on the Memer's `meme_plan.md` (G1-G9, the running gag THE NOTEBOOK R0-R5 and its payoff G10) with the lead's decisions (see Notes).", "",
     "**Timing:** " + TIMING + ". **Length:** %d frames (%.2f s); end card from frame %d. Shots tile 0..%d exactly." % (END, END / FPS, CARD, END), "",
     "**One-sentence story:** you take the smell of whatever room you stand in, and the people you sit with are a room too, so pick the room you want to turn into.", "",
     LASTFIRST, "",
     "**Shots:** %d (%d story + end card), story average %.2f s, shortest %.2f s (shot %s), longest %.2f s (shot %s). **Changes:** %d (%.2f a second, at most %d in one second). **Gags:** %d main (%.1f a minute over the story; strong %d = %.1f a minute; picture-only %d of %d)." % (
        len(S), len(story), stats["average_story_shot_s"], stats["shortest"][0], stats["shortest"][1], stats["longest"][0], stats["longest"][1], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"],
        len(named_gags), stats["gags_a_minute"], len(stats["strong"]), stats["strong_a_minute"], len(stats["picture_only"]), len(named_gags)), "",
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
R = ["# fish_market: drawings for the Artists", "", "From the Director, 2026-12-10. Shot list: `video/fish_market/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of genius_habits, crab_pulls and crow_resentment (`video/crow_resentment/build/crow_cast.py`, `video/genius_habits/sheets/`): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. The dog is a REAL dog on four legs; the fish are real fish on ice. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` 2 and 4.2).", "",
     "**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big figures**: the hero is 35-60 % of the frame width in every shot he leads; people chest-up and overlapping, never side by side at equal size. **Never a back of head as a blank white egg**: every rear three-quarter shows cheek, ear and hair (the hero's curls, the tinkerer's goggles strap, the sigher's beanie). **Every shot has a face.** **Round ball hands**, no digits; held props sink into the ball (bottles, pencils, the glue gun, the marker, the notebook). **The only readable prop text is MY 5-YEAR PLAN** on the notebook cover (cap 60 px+ wherever it must read); shop signs are silhouettes, screens are blank glows, pages and whiteboards are lines only, bottles have blank labels, no brands. **The fish market is bright, wet and cheerful**, the fishmonger smiling: the smell is the only joke. **Crow lessons:** (1) a warm grade turns black and warm-dark things brown: use `fish_cast.keep_mix` inside the masks of the assistants' black uniforms, the black elastic, the dog, the mustard hoodie and the kraft notebook (keep .7-.85); (2) backlit figures from behind become faceless silhouettes: every back light gets a front-side fill, eye catchlights and a brow rim; (3) flat white fails the 4 % flat gate: ice, tiles, perfume-shop gloss, office walls, the whiteboard, the cafe window and the cover need gradients, reflections, mottle and contact shadows (gate the rendered part); (4) light changes inside a shot (2 vs 1, 7 'all day', 14 sunbeam, 25-31 dusk) are fitted in linear light and the night/dusk keeps 45 %+ of the day's brightness, so nothing flashes; (5) key moral pictures (24, 28, 31) are staged big from the cut. **Grade:** one fixed grade per shot (`fish_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `grade.SHOT_FISH` is None for 1-31. Caption band y 1290-1440 holds nothing the story needs; safe box x 60-960, y 210-1600.", "",
     "Split by world so each artist owns whole places and models: " + "; ".join("%s = shots %s (%d NEW items)" % (b, ", ".join(str(x) for x in stats["shots_by_batch"][b]), nb.get(b, 0)) for b in "ABC") + ".", "",
     "## Shared models (one owner; the others import read-only and ask the owner for changes)", "", "| Model | Owner | File | Used by |", "|---|---|---|---|"] + SHARED + [""]
BN = {"A": "Artist A - the fish market and home (1-4); OWNS build/fish_cast.py: the hero (plain and builder looks), THE NOTEBOOK in all its states, the fishmonger, the two perfume assistants, the complainer trio, the builder trio, the newcomer, the source-tag plate, and the WORKSHOP as one 3D layout with named cameras (B and C render it read-only)",
      "B": "Artist B - the perfume shop, the office, the street of rooms (two doors; the tug; the view from the workshop door in 30) and the complainers' cafe (5-15, 30); B owns the street and the cafe sets (cast_B.py)",
      "C": "Artist C - the builders' workshop (16-23, 25-29, 31): arrival, the planner's sketch, the double-take, the list, the quiet advice, the newcomer (the payoff 24 is A's: it reuses A's nose-pinch and shrug drawings); C draws in A's Workshop layout (cast_C.py for C's own props)"}
for bt in "ABC":
    R += ["## Batch %s: %s" % (bt, BN[bt]), "", "**Sets:** " + SETS[bt], "", "**Cast and props to build:** " + KITS[bt], ""]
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
MN = ["# fish_market: motion notes for the Choreographer (from the Director)", "",
      "Director, 2026-12-10, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; model: video/crow_resentment/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v2 locked (3348 frames, end card from 3189).", "",
      "## Rules for this video", ""] + ["- " + r for r in MOTION_RULES] + ["", "## The beats and frames, shot by shot", "",
      "Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).", ""]
for s in S:
    if s["id"] == LAST:
        MN += ["### End card  f%d-%d" % (s["f0"], s["f1"] - 1), "", "Card whole on its first frame (3189); nothing but the ring glint loop. No caption from 3189 (CTA phrases 58-59 hidden).", ""]; continue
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

print(json.dumps({k: stats[k] for k in ("timing_source", "length_s", "end_card_from", "shots", "average_story_shot_s", "shortest", "longest", "timed_changes", "changes_a_second", "most_in_one_second", "gags_a_minute", "strong_a_minute", "gag_gaps_over_5s_outside_quiet", "new_items_by_batch", "shots_by_batch", "low", "high_or_top", "eye_level", "wides", "over_shoulder", "profile", "looks_to_camera", "source_tags")}, indent=1, ensure_ascii=False))
print("PROBLEMS:"); [print(" -", p) for p in problems]
