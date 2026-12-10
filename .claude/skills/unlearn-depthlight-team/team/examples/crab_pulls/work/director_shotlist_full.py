"""Director: crab_pulls (UNLEARN, the crab bucket, motivational), the whole video.
Writes ../shotlist_full.json, ../shotlist.md, ../artist_requests.md and runs the checks.
Run: python video/crab_pulls/work/director_shotlist_full.py

Timing: ../words.json (Editor). While the voice is still v1 (work/voice_version.txt != v2 and the last word ends before
frame 3960) the generator applies the Memer's v1->v2 shift itself (meme_plan.md section 5: P1, P3, P4, P5 = 80 f), so the list is
planned on the v2 timeline. When the Editor's v2 words.json lands, re-run: every cut and beat is a phrase anchor and re-times itself.
Shot data: crab_shots.py (exec)."""
import json, os, re, sys, collections, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FPS = 60; CAP = (1290, 1440); MIN_SHOT = 48
TILT_ALLOWED = set()          # no Dutch tilt in this video

# Memer's pauses (meme_plan.md section 5): after word i, add frames
PAUSES = [(31, 18, "watch."), (66, 24, "goes."), (131, 18, "now?"), (137, 20, "bucket.")]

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
vv = ""
for p in (os.path.join(ROOT, "voice_version.txt"), os.path.join(HERE, "voice_version.txt")):
    if os.path.exists(p): vv += open(p, encoding="utf-8").read()
IS_V2 = ("v2" in vv) or WL[-1]["f1"] > 3960
if IS_V2:
    TIMING = "words.json (Editor, voice v2)"
    m = re.search(r"=\s*\**(\d+)\s*frames", open(os.path.join(ROOT, "timing.md"), encoding="utf-8").read()) if os.path.exists(os.path.join(ROOT, "timing.md")) else None
    END = int(m.group(1)) if m else WL[-1]["f1"] + 29
else:
    TIMING = "words.json voice v1 + the Memer's v1->v2 shift (P1 +18, P3 +24, P4 +18, P5 +20 = 80 f) applied by this generator; RE-RUN when the Editor's v2 words.json lands"
    sh = 0; add = dict((i, f) for i, f, _ in PAUSES)
    for w in WL:
        w["f0"] += sh; w["f1"] += sh; sh += add.get(w["i"], 0)
    END = 3959 + 80
W = {w["i"]: w for w in WL}
CURSOR = [1]
def at(phrase):
    k, n = find_seq(WL, phrase, CURSOR[0]); CURSOR[0] = k; return k
def wf(i): return W[i]["f0"]

def G(n, type, drawn, text, hold_s, trigger, butt, reactor, strong, kind, modern, carried=""):
    return dict(n=n, type=type, drawn=drawn, text=text, hold_s=hold_s, trigger_phrase=trigger, butt=butt, reactor=reactor, strong=strong, source_kind=kind, modern=modern, carried=carried)
def NOGAG(why, reason): return dict(n="none", type=why, reason=reason)
def C(move, z0, z1, about, note): return dict(move=move, z0=z0, z1=z1, zoom_from=z0, zoom_to=z1, about=about, note=note)
def B(phrase, off, kind, what, sets=None):
    d = dict(phrase=phrase, off=off, kind=kind, what=what)
    if sets: d["set"] = [dict(id=a, drawing=b) for a, b in sets]
    return d
def A(id, drawing, note=""): return dict(id=id, drawing=drawing, note=note, at="chest")

exec(open(os.path.join(HERE, "crab_shots.py"), encoding="utf-8").read())

# the shot-18 light recipe, per shot: where the source sits BEHIND the subject, glow, haze, rim, fill
LIGHT = {
 1: "sun behind the crab's left claw (x 230, y 820): glow + rays, haze over the sea, orange rim on shell and beanie, warm bounce fill from the boards",
 2: "sun low behind the bucket at the top left: rim on the hand and the rim ellipse, glow on the water, haze in the bucket",
 3: "sun straight behind his arm (x 300, y 600): the arm and lid in silhouette with a hot rim, glow, haze over the sea; fill from the yellow bib",
 4: "sky ring reflected in the water behind the crabs (the source 'behind' from above): glow on the water, haze, rims on every shell",
 5: "sun behind the passer-by over the land end (x 820, y 520): rim on him and on the fisherman's beanie, haze on the far pier",
 6: "sun behind him (x 900, y 300): rim on hair and lid edge, glow, haze over the sea; soft front fill",
 7: "sun behind his right shoulder (x 820, y 560): rim on beanie and beard, glow, haze; warm fill on the face",
 8: "the sky ring and sun at the top behind the crab: glow, haze in the bucket air, rim on the shell",
 9: "light from the rim above-behind: rim on the claws, wet sheen, haze; violet fill from the wall",
 10: "the sun just over the rim behind him: flare, rays, rim, haze",
 11: "the rose ring above-behind the puller: rim on the stalks and claw, haze, dim violet fill",
 12: "the ring at the top behind the hero: glow; rim on the long claw; haze down the wall",
 13: "the ring behind the camera reflected in the water below: the puller rim-lit from the water glow, haze; the hero rimmed from above",
 14: "the ring above-behind the climber: rim, glow, haze",
 15: "the ring above, behind the hero's shell: rim on the legs and claws, haze",
 16: "dark: the last rose light reflected in the water behind the pile, thin rims on shells, haze (the darkest frame)",
 17: "the sun behind the pier on the sea (top of frame): glitter path, haze, rims on the tiny figures",
 18: "the ring's glow reflected on the water behind the small crab: rim, haze",
 19: "the sun touching the sea behind them, between their heads (x 420, y 560): glow, rims on both, haze; warm fill",
 20: "sun behind his face (right): rim on beard and steam, glow through the steam, haze",
 21: "the ring of sky reflected in the water behind the crabs: rims on every shell, haze",
 22: "the lamp in the centre and the sunset window behind the far diners: glow, rims on heads, haze",
 23: "the sunset window behind his head: glow, rays through the frame bars, rim, haze; warm floor fill",
 24: "the gym window behind the hero (lookdev 4): rims on both, glow, haze",
 25: "string lights and the dusk sky behind him: glow, rim, haze",
 26: "the dusk sky behind the hero and the sign: rim on the uncle's cap and stalks, glow, haze",
 27: "the round skylight glow behind him (top): rim on the stack and his profile, haze",
 28: "the skylight above-behind the hero: rims on the legs and the claws, haze",
 29: "the lamp behind the row: rims on caps, bun and stalks, glow, haze",
 30: "the rose sky ring at the top behind everything: glow down the wall, haze, rims",
 31: "the sky ring behind the camera reflected... no: the ring behind his head (from above, the rim glow frames him), haze down the drop",
 32: "the ring glow above-behind his head: cool rim on the stalks and claw, haze",
 33: "the ring glow behind them from above: cold rim, the shadow sliding up; warm fill from the rug",
 34: "the dawn ring above-behind: pale gold glow, rim, haze",
 35: "the dawn sun behind him at the top: glow, rays, rim; the foreground stalks in silhouette",
 36: "the sun breaking over the rim behind the hero: flare, rays, rim; warm glow down the wall",
 37: "the sunrise behind the rim: rim on the profile, haze",
 38: "the sunrise behind the crab's left claw (x 230, y 820, frame 1's spot): glow, rays, rim, haze over the sea",
}
LIGHT[31] = "the sky ring behind his head (he climbs toward it; from above the rim glow frames him): rim on hair and hand, haze down the drop"

for s in S:
    sec = SECTIONS[s["section"]]
    s["colour"] = (s["colour_note"] + "; " if s["colour_note"] else "") + sec["colour"]
    s["section"] = sec["name"]
    if s["id"] != "end": s["light"] = LIGHT18 + LIGHT[s["id"]]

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
    if s["transition_out"]:
        t = s["transition_out"]; i, n = find_seq(WL, t["phrase"], s["first"]); t["frames"] = [wf(i) + t["off"], s["f1"] + 6]
    g = s["gag"]
    if g["n"] != "none":
        try: i, n = find_seq(WL, g["trigger_phrase"], s["first"]); g["trigger_index"] = i; g["trigger_frame"] = wf(i)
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
    if "behind" not in s.get("light", ""): problems.append("shot %s: light does not name a source behind (shot-18 recipe)" % s["id"])
    if "dutch" in s["cam_key"] and s["id"] not in TILT_ALLOWED: problems.append("shot %s: Dutch tilt" % s["id"])
    if s["view"].startswith("front") and s["angle"].startswith("eye"): problems.append("shot %s: front-on at eye level" % s["id"])
    if not re.search(r"\d{3,4}", s["clear"]): problems.append("shot %s: no caption-band clearance numbers" % s["id"])
    for d in s["drawings"]:
        if re.search(r"\bfingers?\b|thumbs?-?up|pointing finger", d, re.I) and not re.search(r"no fingers|ball hand", d, re.I):
            problems.append("shot %s: drawing mentions fingers: %s" % (s["id"], d))
    ids = {a["id"] for a in s.get("actors", [])}
    for b in s["beats"]:
        for x in b.get("set", []):
            if x["id"] not in ids: problems.append("shot %s: beat sets actor '%s' not in the shot's actors" % (s["id"], x["id"]))
    txt = " ".join([s["seen"]] + s["drawings"]).lower()
    if any(c in s["seen"].lower() for c in ("crab",)) and re.search(r"crab[^.;]*\b(arm|hand|finger)s?\b", txt) and s["id"] not in (1, 2, 24, 26, 28, 29, 32, 33):
        problems.append("shot %s: a crab with arms/hands?" % s["id"])
    if re.search(r"\b(fact|science|proven)\b", (s["gag"].get("text", "") + " " + s["device"]).lower()): problems.append("shot %s: on-screen 'fact/science/proven'" % s["id"])
for a, b in zip(S, S[1:]):
    if a["cam_key"] == b["cam_key"]: problems.append("shots %s-%s same named angle (%s)" % (a["id"], b["id"], a["cam_key"]))
    if a["size"].split(":")[0] == b["size"].split(":")[0] and a["angle"].split(" ")[0] == b["angle"].split(" ")[0]:
        problems.append("shots %s-%s same size and angle" % (a["id"], b["id"]))
# carcinization never goes back; tally marks never go back
order = ["ball hands", "RIGHT HAND", "eye stalks + RIGHT HAND", "eye stalks + BOTH"]
def lvl(v): return max(k for k, o in enumerate(order) if v.startswith(o))
prev = {}
for s in story:
    for who in ("friend", "uncle", "aunt"):
        if who in s["state"]:
            l = lvl(s["state"][who])
            if l < prev.get(who, 0): problems.append("shot %s: carcinization of %s goes back" % (s["id"], who))
            prev[who] = l
TALLY = ["none", "I", "I + two slide scratches", "I, II + slide scratches", "I, II + slide scratches + the puller's own I at the bottom"]
tl = 0
for s in story:
    t = s["state"].get("tally")
    if t:
        k = TALLY.index(t)
        if k < tl: problems.append("shot %s: tally goes back" % s["id"])
        tl = k
if S[-1]["first"] != find_seq(WL, "Follow Unlearn")[0]: problems.append("end card not on 'Follow'")
if S[0]["seconds"] > 2.0: problems.append("hook frame longer than 2 s")
# gags: gaps
gg = [s["gag"] for s in S if s["gag"]["n"] != "none"]
CARD = S[-1]["f0"]
QUIET_FROM = wf(find_seq(WL, "When you climb")[0])
gf = sorted(g["trigger_frame"] for g in gg if "trigger_frame" in g)
gaps = []
pts = [0] + gf + [QUIET_FROM]
for a, b in zip(pts, pts[1:]):
    if b - a > 5 * FPS: gaps.append((round(a / FPS, 1), round(b / FPS, 1)))

# ------------------------------------------------------------------------------------------------ stats
changes = sorted([s["f0"] for s in S[1:]] + [b["frame"] for s in S for b in s["beats"] if "frame" in b])
per_sec = collections.Counter(f // FPS for f in changes)
named_gags = [g for g in gg if not g["n"].endswith(("a", "b"))]
stats = dict(timing_source=TIMING, length_frames=END, length_s=round(END / FPS, 2), end_card_from=CARD, shots=len(S), story_shots=len(story),
    average_story_shot_s=round(CARD / FPS / len(story), 2), shortest=min((s["seconds"], s["id"]) for s in story), longest=max((s["seconds"], s["id"]) for s in story),
    beats=sum(len(s["beats"]) for s in S), timed_changes=len(changes), changes_a_second=round(len(changes) / (END / FPS), 2), most_in_one_second=max(per_sec.values()),
    gags=[g["n"] for g in gg], gags_main=[g["n"] for g in named_gags], gags_a_minute=round(len(named_gags) / (CARD / 3600), 1),
    strong=[g["n"] for g in gg if g["strong"]], strong_a_minute=round(len([g for g in gg if g["strong"]]) / (CARD / 3600), 1),
    modern=[g["n"] for g in gg if g["modern"]], picture_only=[g["n"] for g in gg if g["source_kind"] in ("P", "B")],
    gag_gaps_over_5s_before_quiet=gaps,
    low=[s["id"] for s in story if s["angle"].startswith(("low", "worm", "ground"))],
    high_or_top=[s["id"] for s in story if s["angle"].startswith(("high", "top"))],
    wides=[s["id"] for s in story if s["size"].startswith("wide")], over_shoulder=[s["id"] for s in story if s["cam_key"].startswith("ots")],
    profile=[s["id"] for s in story if "profile" in s["cam_key"] or s["view"].startswith(("hero profile", "fisherman profile", "uncle profile", "small crab profile"))],
    back=[s["id"] for s in story if "back" in s["view"].split(";")[0] or s["cam_key"].startswith(("back", "behind", "rear"))],
    front_on_eye=[s["id"] for s in story if s["view"].startswith("front") and s["angle"].startswith("eye")],
    looks_to_camera=[s["id"] for s in story if "LOOK TO CAMERA" in s["device"]],
    spoken_lines=[s["id"] for s in story if s.get("spoken")],
    transitions=[(s["id"], s["transition_out"]["kind"]) for s in S if s["transition_out"]],
    places=len(PLACES) - 1, peaks=[(s["id"], s["peak"]) for s in S if s["peak"]])
nb = collections.Counter(s["batch"] for s in S for d in s["drawings"] if d.startswith("NEW"))
stats["new_items_by_batch"] = dict(sorted(nb.items()))
stats["shots_by_batch"] = {b: [s["id"] for s in S if s["batch"] == b] for b in "ABC"}
out = dict(title="crab_pulls: full shot list", version="full-v1 (built on the Memer's meme_plan.md, lead decisions 1-4)", fps=FPS, timing_source=TIMING,
    total_frames=END, frames=[0, END - 1], end_card=[CARD, END - 1], end_card_from=CARD,
    caption_band=dict(y0=CAP[0], y1=CAP[1]), min_shot_frames=MIN_SHOT, notes=NOTES,
    cast=CAST, places=PLACES, sections=SECTIONS, trace_check=TRACE, facts_to_confirm=FACTS,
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
    if s.get("state"): L.append("STATE: " + "; ".join("%s: %s" % kv for kv in s["state"].items()))
    if s.get("spoken"): L.append("SPOKEN LINE: " + s["spoken"] + ("  -> text '%s' at %s" % (s["speech"]["text"], s["speech"]["at"]) if s.get("speech") else ""))
    L.append("BEATS:")
    for b in s["beats"]: L.append("  f%s  i%s \"%s\" [%s] %s" % (b.get("frame", "?"), b.get("word_index", "?"), b["phrase"], b["kind"], b["what"]))
    if not s["beats"]: L.append("  none (complete at the cut; the camera move carries it)")
    g = s["gag"]
    if g["n"] == "none": L.append("GAG: %s | reason: %s" % (g["type"], g["reason"]))
    else: L += ["GAG %s: %s | %s | text: %s | hold %.1f s | trigger \"%s\" f%s | kind %s%s%s" % (g["n"], g["type"], g["drawn"], g["text"], g["hold_s"], g["trigger_phrase"], g.get("trigger_frame", "?"), g["source_kind"], ", modern" if g["modern"] else "", ", STRONG" if g["strong"] else ""),
                "  BUTT: %s | REACTOR: %s%s" % (g["butt"], g["reactor"], (" | carried: " + g["carried"]) if g["carried"] else "")]
    L += ["DEVICE: " + s["device"], "LIGHT: " + s.get("light", "-"), "COLOUR: " + s["colour"] + ("  (grade mood: %s)" % s["mood"] if s.get("mood") else ""),
          "CAMERA: %s %.2f -> %.2f about %s. %s" % (s["camera"]["move"], s["camera"]["z0"], s["camera"]["z1"], s["camera"]["about"], s["camera"]["note"]),
          "MATCH: " + s["match"], "LEAVE OUT: " + s["leave_out"], "CLEAR OF BAND: " + s["clear"], "FOR THE CHOREOGRAPHER: " + s["choreo"]]
    if s["transition_out"]: L.append("TRANSITION OUT: %s, frames %d-%d. %s" % (s["transition_out"]["kind"], s["transition_out"]["frames"][0], s["transition_out"]["frames"][1], s["transition_out"]["note"]))
    if s["big_poses"]: L.append("BIG POSES (own drawings): " + "; ".join(s["big_poses"]))
    L += ["DRAWINGS: " + "; ".join(s["drawings"]), "```", ""]
    return L
M = ["# crab_pulls: full shot list", "", "Director, 2026-12-09. Source of truth: `video/crab_pulls/work/director_shotlist_full.py` + `crab_shots.py` (writes this file, `shotlist_full.json` and `artist_requests.md`). Built around the Memer's `meme_plan.md` (M1-M21) with the lead's decisions 1-4.", "",
     "**Timing:** " + TIMING + ". **Length:** %d frames (%.2f s); end card from frame %d." % (END, END / FPS, CARD), "",
     "**One-sentence story:** a crab that keeps climbing out of a bucket that holds itself shut is you, and the people who pull you back are only the bucket.", "",
     LASTFIRST, "",
     "**Shots:** %d (%d story + end card), story average %.2f s, shortest %.2f s (shot %s), longest %.2f s (shot %s). **Changes:** %d (%.2f a second, at most %d in one second). **Gags:** %d main (%.1f a minute over the story; strong %d = %.1f a minute; picture-only %d of %d)." % (
        len(S), len(story), stats["average_story_shot_s"], stats["shortest"][0], stats["shortest"][1], stats["longest"][0], stats["longest"][1], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"],
        len(named_gags), stats["gags_a_minute"], len(stats["strong"]), stats["strong_a_minute"], len(stats["picture_only"]), len(gg)), "",
     "## Shots in one line", ""]
for s in S: M.append("%s. %.2f-%.2f s (%.2f s) \"%s\" - **%s** - %s" % (s["id"], s["t0"], s["t1"], s["seconds"], s["words"], s["cam"], s["idea"]))
M += ["", "## Script marks and their staging", ""] + ["- " + m for m in MARKS]
M += ["", "## Cast (one hat, one colour)", ""] + ["- **%s**: %s; %s. %s. Shots %s." % (c["name"], c["hat"], c["colour"], c["role"], c["shots"]) for c in CAST]
M += ["", "## Places (reuse and side)", ""] + ["- **%s** (%s): %s" % (p["id"], p["name"], p["uses"]) for p in PLACES]
M += ["", "## Colour plan by section", ""] + ["- **%s**: %s" % (c["name"], c["colour"]) for c in SECTIONS]
M += ["", "## Peaks (best effort)", ""] + ["- Shot %s: %s" % p for p in stats["peaks"]]
M += ["", "## Notes", ""] + ["- " + n for n in NOTES]
M += ["", "## Facts", ""] + ["- " + f for f in FACTS]
M += ["", "## Trace check", ""] + ["- **%s**: %s" % (t["against"], t["result"]) for t in TRACE]
M += ["", "## Briefs", ""]
for s in S: M += brief(s)
M += ["## Counts", "", "```", json.dumps(stats, ensure_ascii=False, indent=1), "```", "", "## Self-check against DIRECTOR.md", ""] + ["- " + x for x in SELFCHECK(stats, story, gg)] + [
      "", "## Checks run by the generator", ""] + (["- " + p for p in problems] if problems else ["- none failed."])
open(os.path.join(ROOT, "shotlist.md"), "w", encoding="utf-8").write("\n".join(M) + "\n")

# ------------------------------------------------------------------------------------------------ artist requests
BN = {"A": "Artist 1 - the pier and the people on it (fisherman, passer-by, lid, mug, the held crab, the first and last frames)",
      "B": "Artist 2 - inside the bucket (every crab, the wall, the tally marks, the dawn close)",
      "C": "Artist 3 - the people section (the young man, the three doubters and their carcinization, table, gym, stall, the living room that is a bucket)"}
R = ["# crab_pulls: drawings for the Artists", "", "From the Director, 2026-12-09. Shot list: `video/crab_pulls/shotlist.md` (`shotlist_full.json`). Look: the approved lookdev frames 1-4 and sheets (`lookdev/`), built with `build/crab_cast.py`; every shot lit to the shot-18 recipe (source behind, glow, haze, rim, front fill). Motion: `agents/REFERENCE_MOTION_RULES.md` and the Memer's acting notes (`meme_plan.md` section 3).", "",
     "**Every shot's characters are REDRAWN for that shot's camera** (real foreshortening, never one rig tilted or warped); each row says how. **Crabs are real crabs** (8 walking legs, 2 claws, eyes on stalks; no arms, hands or worn props). **Round ball hands** on every person, except the deliberate carcinization claws (new drawings, the puller's rust, swapped on the beat, never morphed; clean and cartoony, no body horror). **Big changes are new drawings.** **Caption band y 1290-1440** clear of faces, claws, stalks, signs and props. **Nothing cut by the frame edge** unless the row names a near shape cut on purpose. Characters grounded with contact shadows. No grain. Bloodless: no leg ever comes off.", "",
     "Split by world so each artist owns whole places and models: " + "; ".join("%s = shots %s (%d NEW items)" % (b, ", ".join(str(x) for x in stats["shots_by_batch"][b]), nb.get(b, 0)) for b in "ABC") + ".", "",
     "## Shared models (one owner; the others wait for the sheet)", "", "| Model | Owner | Owner's shots | Used by others |", "|---|---|---|---|"] + SHARED + [""]
for bt in "ABC":
    R += ["## Batch %s: %s" % (bt, BN[bt]), ""]
    for s in S:
        if s["batch"] != bt or s["id"] == LAST: continue
        R += ["### Shot %s  (%.2f s, frames %d-%d)  %s" % (s["id"], s["seconds"], s["f0"], s["f1"] - 1, s["cam"]), "",
              "- **Who / view:** " + s["seen"], "- **Place:** %s. **Size / angle:** %s; %s." % (s["place"], s["size"], s["angle"]),
              "- **Bands:** top: %s | middle: %s | bottom: %s" % (s["top"], s["middle"], s["bottom"]),
              "- **Faces:** " + s["faces"], "- **Light:** " + s["light"]]
        if s["big_poses"]: R.append("- **Big poses (own drawings):** " + "; ".join(s["big_poses"]))
        R.append("- **Drawings:** " + "; ".join(s["drawings"]))
        swaps = ["%s -> %s (f%s)" % (x["id"], x["drawing"], b.get("frame", "?")) for b in s["beats"] for x in b.get("set", [])]
        if swaps: R.append("- **Swap drawings on beats:** " + "; ".join(swaps))
        R.append("- **Clear of band:** " + s["clear"]); R.append("")
R += ["## Questions and checks", ""] + ["%d. %s" % (k, q) for k, q in enumerate(QUESTIONS, 1)]
open(os.path.join(ROOT, "artist_requests.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")
print(json.dumps({k: stats[k] for k in ("timing_source", "length_s", "end_card_from", "shots", "average_story_shot_s", "shortest", "longest", "timed_changes", "changes_a_second", "most_in_one_second", "gags_a_minute", "strong_a_minute", "gag_gaps_over_5s_before_quiet", "new_items_by_batch", "low", "high_or_top", "wides", "over_shoulder", "profile", "back", "looks_to_camera", "spoken_lines")}, indent=1, ensure_ascii=False))
print("PROBLEMS:"); [print(" -", p) for p in problems]
