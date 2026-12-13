"""Director: lizard_chicken (UNLEARN, 'Why Nobody Suspected the Hero': a water monitor rescues a hen, then eats the flock one by one;
betrayal blindness), the whole video. Writes ../shotlist_full.json, ../shotlist.md, ../artist_requests.md, ../motion_notes.md and runs the checks.
Run: python3 video/lizard_chicken/work/director_shotlist_full.py

Timing: ../words.json (Editor, voice v2 locked 2026-12-13: 5441 frames, end card from 'Follow' = frame 5255). Every cut, beat, tag entrance and
gag trigger is a phrase searched in order in words.json, so a re-issued words.json re-times the whole list: re-run and read PROBLEMS.
Shot data: lizard_shots.py (exec). Copied in form from video/friends/work/director_shotlist_full.py (2026-12-13)."""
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
TIMING = "words.json (Editor, voice v2 locked 2026-12-13)"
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

exec(open(os.path.join(HERE, "lizard_shots.py"), encoding="utf-8").read())
CARD_FRAME = 5255; TOTAL = 5441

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
        if re.search(r"\b(back of (the )?head|from behind)\b", d, re.I) and not re.search(r"cheek|ear|three-quarter", d, re.I):
            problems.append("shot %s: a back-of-head view with no cheek/ear: %s" % (s["id"], d))
    ids = {a["id"] for a in s.get("actors", [])}
    for b in s["beats"]:
        for x in b.get("set", []):
            if x["id"] not in ids: problems.append("shot %s: beat sets actor '%s' not in the shot's actors" % (s["id"], x["id"]))
    txt = " ".join([s["gag"].get("text", "")] + [o.get("text", "") for o in s["overlays"] if isinstance(o, dict) and o.get("kind") != "source_tag"])
    if txt.strip() and txt.strip().lower() not in ("none",) and not (s.get("letters_ok") and txt.startswith("HERO")):
        problems.append("shot %s: readable text outside captions, tags and the mud HERO (lead): %r" % (s["id"], txt))
    body = " ".join(s["drawings"]) + " " + s["idea"] + " " + s.get("seen", "")
    for pat, why in ((r"numerals?|\bdigits?\b|\blogos?\b|\bbrands?\b|\bsigns?\b|\bflags?\b|\bemblems?\b|\bwords\b|\btally|\bcounters?\b", "letters, numerals, logos, flags or signs in the picture (lead)"),
                     (r"chat screen|app screen|\bapp\b|\bemoji", "a chat or app screen (none in this video)"),
                     (r"\bshadow only\b|\bonly a shadow\b|implied kill", "the kill softened to a shadow (lead: shown)")):
        for m in re.finditer(pat, body, re.I):
            pre = body[max(0, m.start() - 40):m.start()].lower()
            if not re.search(r"(no|never|without|not|any|nothing|only)\W*(\w+\W+){0,6}$", pre): problems.append("shot %s: %s: ...%s..." % (s["id"], why, body[max(0, m.start() - 30):m.end() + 20]))
    # animals are animals: no hands, arms or fingers on the lizard or the hens (people shots use ball hands)
    if s["state"].get("site") in ("old", "new", "forest"):
        for d in s["drawings"] + s["big_poses"] + [s.get("seen", "")]:
            if re.search(r"\b(hands?|arms?|fingers?|fists?)\b", d, re.I) and not re.search(r"no (hands|arms)|ball hand", d, re.I):
                problems.append("shot %s: an animal shot mentions hands/arms: %s" % (s["id"], d[:90])); break
    if s.get("hero") and not s.get("hero_ok"):
        who, w = s["hero"]
        if not (.35 <= w <= .60): problems.append("shot %s: the hero (%s) is %.0f %% of the width (lead: 35-60 %%)" % (s["id"], who, w * 100))
    if not s.get("hero") and not s.get("noface_ok"): problems.append("shot %s: no hero/face size given" % s["id"])
for a, b in zip(S, S[1:]):
    if b.get("rhyme_ok"): continue                                      # the rule of three (G10b): same layout x3 on purpose
    if a["cam_key"] == b["cam_key"]: problems.append("shots %s-%s same named angle (%s)" % (a["id"], b["id"], a["cam_key"]))
    if a["size"].split(":")[0] == b["size"].split(":")[0] and a["angle"].split(" ")[0] == b["angle"].split(" ")[0]:
        problems.append("shots %s-%s same size and angle (%s / %s)" % (a["id"], b["id"], a["size"].split(":")[0], a["angle"].split(" ")[0]))
# story time: the old flock and the pile never go back; the garland order; the HERO letters fade only; the new pile only grows
prev = dict(flock=10 ** 6, pile=-1, garland=-1, letters=-1, new_pile=-1)
for s in story:
    st = s["state"]
    if "flock" in st:
        if st["flock"] not in FLOCK: problems.append("shot %s: unknown flock size %s" % (s["id"], st["flock"]))
        if st["flock"] > prev["flock"]: problems.append("shot %s: the old flock grows back (%s > %s)" % (s["id"], st["flock"], prev["flock"]))
        prev["flock"] = st["flock"]
    for key, order in (("garland", GARLAND), ("letters", LETTERS)):
        if key in st:
            if st[key] not in order: problems.append("shot %s: unknown %s '%s'" % (s["id"], key, st[key])); continue
            if order.index(st[key]) < prev[key]: problems.append("shot %s: %s goes back (%s)" % (s["id"], key, st[key]))
            prev[key] = order.index(st[key])
    for key in ("pile", "new_pile"):
        if key in st:
            if st[key] < prev[key]: problems.append("shot %s: the %s shrinks (%s < %s)" % (s["id"], key, st[key], prev[key]))
            prev[key] = st[key]
    if st.get("pile", 0) > PILE_MAX: problems.append("shot %s: pile over %d" % (s["id"], PILE_MAX))
    if st.get("site") in ("old",) and "flock" not in st: problems.append("shot %s: an old-bank shot with no flock state" % s["id"])
    if "goldie" in (st.get("wet") or []) and not s["id"] <= 4: problems.append("shot %s: Goldie wet after 4" % s["id"])
# the golden hen: in every shot she is in, she is named with her ruff in 'seen'
for s in story:
    if any(a["id"] == "goldie" for a in s["actors"]) and not re.search(r"ruff", s.get("seen", ""), re.I) and "Goldie" not in s.get("seen", ""):
        problems.append("shot %s: Goldie in the shot but her ruff is not named" % s["id"])
# the kill: a cut on 'He' of 'He ate', a strike beat 0-3 f before the vowel of 'ate' (2816), gore named, no gag
k_ate = find_seq(WL, "He ate")[0]
ks = [s for s in story if s["first"] == k_ate]
if not ks: problems.append("no shot starts on 'He ate'")
else:
    ks = ks[0]; vf = 2816
    if not any(vf - 3 <= b.get("frame", -99) <= vf for b in ks["beats"]): problems.append("the strike is not 0-3 f before the vowel of 'ate' (2816)")
    if ks["gag"]["n"] != "none": problems.append("a gag on the kill")
    if "blood" not in ks.get("gore", ""): problems.append("the kill shot names no blood (user rule: shown)")
for s in story:
    if re.search(r"no gore", json.dumps(s), re.I): problems.append("shot %s says 'no gore' (user rule: never)" % s["id"])
# red caption words need a dark or cool field behind the band (fish lesson)
CAPS = json.load(open(os.path.join(ROOT, "captions.json"), encoding="utf-8"))
REDF = []
for ph in CAPS.get("phrases", CAPS if isinstance(CAPS, list) else []):
    reds = [w["frame"] for ln in ph.get("lines", []) for w in ln.get("words", []) if w.get("red")] if isinstance(ph, dict) else []
    if reds and ph["in"] < CARD_FRAME: REDF.append((min(reds), ph["out"]))
if len(REDF) != 5: problems.append("expected 5 red caption phrases (HERO, MISSING, BETRAYAL/BLINDNESS, PROTECTING, ROCK), found %d" % len(REDF))
for a0, a1 in REDF:
    for s in story:
        if s["f0"] < a1 and a0 < s["f1"] and not re.search(r"\b(dark|cool|DARK|COOL)\b", s["clear"]): problems.append("shot %s: a red caption word (f%s-%s) with no dark/cool field named in 'clear'" % (s["id"], a0, a1))
# source tags: on while each claim is spoken (factsheet + lead), ending on the cut that ends the claim; none in the advice / overclaim lines
TAGS = {"tag_freyd96": ("Freyd, 1996", 3422, 3542), "tag_freyd13": ("Freyd & Birrell, 2013", 3542, 3849),
        "tag_smith14": ("Smith & Freyd, 2014", 3909, 4029), "tag_stark07": ("Stark, 2007", 4441, 4699)}   # lead's frames
tag_span = {}
for s in story:
    for o in s["overlays"]:
        if isinstance(o, dict) and o.get("kind") == "source_tag":
            a0 = o.get("at_frame", s["f0"]); a1 = o.get("out_frame", s["f1"]); sp = tag_span.setdefault(o["id"], [a0, a1]); sp[0] = min(sp[0], a0); sp[1] = max(sp[1], min(a1, s["f1"]))
for tid, (txt, on, off) in TAGS.items():
    if tid not in tag_span: problems.append("source tag %s missing" % tid); continue
    sp = tag_span[tid]
    if sp[1] != off: problems.append("tag %s ends f%d, the lead says f%d" % (tid, sp[1], off))
    if not (on - 1 <= sp[0] <= on + 20): problems.append("tag %s enters f%d, the lead says f%d" % (tid, sp[0], on))
for tid in tag_span:
    if tid not in TAGS: problems.append("unknown source tag %s" % tid)
NO_TAG = [(0, wf(find_seq(WL, "Betrayal blindness")[0])), (wf(find_seq(WL, "even in whole")[0]), wf(find_seq(WL, "Then they take")[0])), (wf(find_seq(WL, "and nobody looks")[0]) + 7, END)]
for lo, hi in NO_TAG:
    for s in story:
        if s["f0"] >= lo and s["f1"] <= hi and any(isinstance(o, dict) and o.get("kind") == "source_tag" for o in s["overlays"]):
            problems.append("shot %s: a source tag on an untagged line (fable or overclaim; lead: four tags only)" % s["id"])
if S[-1]["first"] != find_seq(WL, "Follow UNLEARN")[0]: problems.append("end card not on 'Follow'")
if S[-1]["f0"] != CARD_FRAME: problems.append("end card from f%d, timing.md says %d" % (S[-1]["f0"], CARD_FRAME))
if END != TOTAL: problems.append("length %d, timing.md says %d" % (END, TOTAL))
RCUR = [1]
for ph, why in (("A lizard pulled", "frame 0"), ("hero", "the red HERO on a cut"), ("That night", "the first night"), ("missing", "the first loss"), ("Whenever", "the asking"), ("another wet", "rescue 1"), ("Another rescue", "rescue 2"), ("Another reason", "rescue 3"), ("He did this", "the montage"), ("The last chicken", "the last chicken"), ("He ate", "the kill"), ("chicken", "the golden feather on the pile"), ("Then he crawled", "the crawl"), ("Psychologists", "the lesson (people)"), ("Betrayal", "the term"), ("When we depend", "tag 2"), ("They don't need", "back to the new flock"), ("Then they take", "tag 4"), ("nobody", "tag 4 ends"), ("The chickens never", "the payoff"), ("Now you will", "the look")):
    k = find_seq(WL, ph, RCUR[0])[0]; RCUR[0] = k; fr = wf(k)
    if not any(s["f0"] == fr for s in story): problems.append("no cut on '%s' (%s)" % (ph, why))
if S[0]["seconds"] > 2.2: problems.append("hook frame longer than 2.2 s")
if S[0]["f0"] != 0 or S[-1]["f1"] != END: problems.append("shots do not tile 0..%d" % END)
for a, b in zip(S, S[1:]):
    if a["f1"] != b["f0"]: problems.append("gap/overlap between %s and %s" % (a["id"], b["id"]))
# gags: gaps outside the quiet zones
gg = [s["gag"] for s in S if s["gag"]["n"] != "none"]
CARD = S[-1]["f0"]
QUIET = [(wf(find_seq(WL, "By morning")[0]), wf(find_seq(WL, "and no one blamed")[0])),       # cold: missing, the takes (meme plan 1.1)
         (wf(find_seq(WL, "He did this")[0]), wf(find_seq(WL, "Then he crawled")[0])),          # lead: the montage cold, the last chicken, the kill
         (wf(find_seq(WL, "Psychologists")[0]), END)]                                           # lead: nothing from 'Psychologists' to the end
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
    wides=[s["id"] for s in story if s["size"].startswith(("wide", "full"))], over_shoulder=[s["id"] for s in story if re.search(r"(^|_)ots(_|$)", s["cam_key"])],
    profile=[s["id"] for s in story if "profile" in s["cam_key"] or "profile" in s["view"].split(";")[0]],
    front_on_eye=[s["id"] for s in story if s["view"].startswith("front") and s["angle"].startswith("eye")],
    looks_to_camera=[s["id"] for s in story if "LOOK TO CAMERA" in s["device"]],
    source_tags={k: [round(v[0] / FPS, 2), round(v[1] / FPS, 2)] for k, v in tag_span.items()},
    flock_by_shot={str(s["id"]): s["state"].get("flock") for s in story if "flock" in s["state"]},
    pile_by_shot={str(s["id"]): s["state"].get("pile") for s in story if "pile" in s["state"]},
    new_pile_by_shot={str(s["id"]): s["state"].get("new_pile") for s in story if "new_pile" in s["state"]},
    garland_by_shot={str(s["id"]): s["state"].get("garland") for s in story if "garland" in s["state"]},
    r_cam=[s["id"] for s in story if s["cam_key"] == "r_cam"], nr_cam=[s["id"] for s in story if s["cam_key"].startswith("nr_cam")],
    rescue_pose=[s["id"] for s in story if s["cam_key"] == "rescue_low"], people=[s["id"] for s in story if s["state"].get("site") in ("street", "home", "office", "building")],
    no_face=[s["id"] for s in story if s.get("noface_ok")],
    hero_width={str(s["id"]): (s["hero"][0], s["hero"][1], s.get("hero_ok") or "") for s in story if s.get("hero")},
    places=len(PLACES), peaks=[(s["id"], s["peak"]) for s in S if s["peak"]])
nb = collections.Counter(s["batch"] for s in S for d in s["drawings"] if d.startswith("NEW"))
stats["new_items_by_batch"] = dict(sorted(nb.items()))
stats["shots_by_batch"] = {b: [s["id"] for s in S if s["batch"] == b] for b in "ABC"}
out = dict(title="lizard_chicken: full shot list", version=VERSION, fps=FPS, timing_source=TIMING,
    total_frames=END, frames=[0, END - 1], end_card=[CARD, END - 1], end_card_from=CARD,
    caption_band=dict(y0=CAP[0], y1=CAP[1]), safe_box=dict(x0=60, x1=960, y0=210, y1=1600), min_shot_frames=MIN_SHOT,
    captions=dict(overrides=[], note=CAPNOTE),
    cast_props=PROPS,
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
    if s.get("gore"): L.append("GORE: " + s["gore"])
    if s.get("long_ok"): L.append("LONG OK: " + s["long_ok"])
    if s["big_poses"]: L.append("BIG POSES (own drawings): " + "; ".join(s["big_poses"]))
    L += ["DRAWINGS: " + "; ".join(s["drawings"]), "```", ""]
    return L
M = ["# lizard_chicken: full shot list", "", MD_INTRO, "",
     "**Timing:** " + TIMING + ". **Length:** %d frames (%.2f s); end card from frame %d. Shots tile 0..%d exactly." % (END, END / FPS, CARD, END), "",
     "**One-sentence story:** " + ONE_SENTENCE, "",
     LASTFIRST, "",
     "**Shots:** %d (%d story + end card), story average %.2f s, shortest %.2f s (shot %s), longest %.2f s (shot %s). **Changes:** %d (%.2f a second, at most %d in one second). **Gags:** %d main (%.1f a minute over the story; strong %d = %.1f a minute; picture-only %d of %d)." % (
        len(S), len(story), stats["average_story_shot_s"], stats["shortest"][0], stats["shortest"][1], stats["longest"][0], stats["longest"][1], stats["timed_changes"], stats["changes_a_second"], stats["most_in_one_second"],
        len(named_gags), stats["gags_a_minute"], len(stats["strong"]), stats["strong_a_minute"], len(stats["picture_only"]), len(named_gags)), "",
     "## Shots in one line", ""]
for s in S: M.append("%s. %.2f-%.2f s (f%d-%d, %.2f s) [%s] \"%s\" - **%s** - %s" % (s["id"], s["t0"], s["t1"], s["f0"], s["f1"] - 1, s["seconds"], s["batch"], s["words"], s["cam"], s["idea"]))
M += ["", "## Script marks and their staging", ""] + ["- " + m for m in MARKS]
M += ["", "## Cast (one hat, one colour)", ""] + ["- **%s**: %s; %s. %s. Shots %s." % (c["name"], c["hat"], c["colour"], c["role"], c["shots"]) for c in CAST] + ["- **Props:** " + PROPS]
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
R = ["# lizard_chicken: drawings for the Artists", "", REQ_INTRO, "",
     HOUSE_RULES, "",
     "Split by world so each artist owns whole places and models: " + "; ".join("%s = shots %s (%d NEW items)" % (b, ", ".join(str(x) for x in stats["shots_by_batch"][b]), nb.get(b, 0)) for b in "ABC") + ".", "",
     "## Shared models (one owner; the others import read-only and ask the owner for changes)", "", "| Model | Owner | File | Used by |", "|---|---|---|---|"] + SHARED + [""]
BN = BATCH_NAMES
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
        if s.get("gore"): R.append("- **Gore:** " + s["gore"])
        R.append("- **Clear of band:** " + s["clear"]); R.append("")
R += ["## Questions and checks", ""] + ["%d. %s" % (k, q) for k, q in enumerate(QUESTIONS, 1)]
open(os.path.join(ROOT, "artist_requests.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")

# ------------------------------------------------------------------------------------------------ motion notes (for the Choreographer)
MN = ["# lizard_chicken: motion notes for the Choreographer (from the Director)", "",
      MN_INTRO, "",
      "## Rules for this video", ""] + ["- " + r for r in MOTION_RULES] + ["", "## The beats and frames, shot by shot", "",
      "Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats land 0-3 f before the stressed vowel (old_mountain lesson). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).", ""]
for s in S:
    if s["id"] == LAST:
        MN += ["### End card  f%d-%d" % (s["f0"], s["f1"] - 1), "", "Card whole on its first frame (5255); nothing but the ring glint loop. No caption from 5255 (the CTA phrases hidden).", ""]; continue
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
