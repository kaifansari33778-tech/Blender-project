# exec'd at the end of make_beats_full.py (shares its globals): checks through the real build/timeline.py on every frame, writes selfcheck_full.json,
# the Choreographer section of motion_notes.md and swaps_full.txt (every swap frame per shot, for the lead's render checks).
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = [w for w in tl.warn if not ("actor 'crow' in beats.json is not in the shot list" in w and w.startswith("shot 35"))]
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)

# ---------------------------------------------------------------- landings
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None; lo_ = max(f0, b["L"] - 8)
    if b["kind"] in ("swap", "half"):
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) >= 0.5), None)
    elif b["kind"] in ("twos", "ease"):
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) >= 1 - 1e-6), None)
    elif b["kind"] == "reactstart":
        g = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) > 1e-6), None); got = g - 1 if g else None
    elif b["kind"] == "chan":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((ast(sid, b["actor"], f).get(b["ch"]) or 0) - b["v"]) < 1e-6), None)
    elif b["kind"] == "light":
        got = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) >= b["v"] - 1e-6), None)
    elif b["kind"] == "lightstart":
        g = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) > 1e-6), None); got = g - 1 if g else None
    elif b["kind"] == "overlay":
        got = next((f for f in range(lo_, f1) if tl.state(f)["overlays"][b["actor"]].get("p", 0) >= 1 - 1e-6), None)
    S_ = b["S"]
    if b["rule"] == "free" or S_ is None: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["rule"] == "gag": lo, hi = S_, S_ + 3
    elif b["rule"] == "react": lo, hi = b["act"] + 1, b["act"] + 4
    else: lo, hi = S_ - 3, S_ + 1
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, rule=b["rule"], planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"],
                     actor=b["actor"], what=b["what"], ok=got is not None and lo <= got <= hi and got == b["L"]))
bad_land = [x for x in land if not x["ok"]]
gags = sorted([(x["shown"], x["shot"], x["gag"]) for x in land if x["gag"] and x["shown"] is not None])
gag_quiet = [x for x in land if x["gag"] and x["shown"] and QUIET[0] <= x["shown"] < QUIET[1]]

# ---------------------------------------------------------------- every frame
def sig(st_, cam=True):
    parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in st_["camera"].items()))] if cam else []
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    for oid, o in sorted(st_["overlays"].items()): parts.append((oid, tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(o.items()) if k != "since_in" and not isinstance(v, dict))))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str({k: {c: round(x, 4) for c, x in v.items()} for k, v in st_["bg"].items()}))
    return parts
def camxy(cm):
    s = cm.get("scale", 1.0); cx = cm.get("cx", 540); cy = cm.get("cy", 960)
    return cx + s * (GX - cx) + (cm.get("pan_x") or 0), cy + s * (GY - cy) + (cm.get("pan_y") or 0)
errors, still, camonly, drift, bigsteps, pxsteps, frames_in = [], {}, {}, {}, [], [], {}
prev = None
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); prev = None; continue
    if f >= END: continue
    sid = str(st_["id"]); frames_in[sid] = frames_in.get(sid, 0) + 1
    if prev is not None and str(prev["id"]) == sid:
        if sig(st_) == sig(prev): still[sid] = still.get(sid, 0) + 1
        if sig(st_, False) == sig(prev, False): camonly[sid] = camonly.get(sid, 0) + 1
        x1, y1 = camxy(st_["camera"]); x0, y0 = camxy(prev["camera"]); d = float(np.hypot(x1 - x0, y1 - y0).mean())
        drift.setdefault(sid, []).append(d)
        for aid, a in st_["actors"].items():
            pa = prev["actors"].get(aid, {})
            bl, pb = a.get("blend"), pa.get("blend")
            if isinstance(bl, float) and isinstance(pb, float) and a.get("drawing_b") == pa.get("drawing_b") and a.get("drawing") == pa.get("drawing") and abs(bl - pb) > 0.6:
                bigsteps.append((sid, aid, f, round(pb, 3), round(bl, 3)))
            for ch in ("dx", "dy"):
                if abs((a.get(ch) or 0) - (pa.get(ch) or 0)) > 8: pxsteps.append((sid, aid, ch, f, round((a.get(ch) or 0) - (pa.get(ch) or 0), 2)))
    prev = st_
shot_stats = {}
for sid in ALL:
    n = frames_in.get(sid, 0); d = drift.get(sid, [0])
    shot_stats[sid] = dict(frames=n, still_pct=round(100 * still.get(sid, 0) / max(1, n), 1), camera_only_pct=round(100 * camonly.get(sid, 0) / max(1, n), 1),
                           drift_min_px=round(min(d), 3), drift_mean_px=round(float(np.mean(d)), 3), cam=CAMS.get(sid))
drift_low = {k: v["drift_min_px"] for k, v in shot_stats.items() if v["drift_min_px"] < 0.5}
still_high = {k: v["still_pct"] for k, v in shot_stats.items() if v["still_pct"] > 21}

# ---------------------------------------------------------------- rules on the keys
edge = []
for t in CHANGES + MOVES:
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 15 or f1 - t["start"] <= 24: edge.append((t["sid"], t["actor"], t.get("b") or t.get("ch"), t["start"], f"starts lf {t['start'] - f0}, {f1 - t['start']} f before the cut"))
quiet_bad = [(t["sid"], t["actor"], t["b"], t["over"]) for t in CHANGES if in_quiet(t["L"]) and t["over"]]
quiet_fast = [(t["sid"], t["actor"], t["b"], t["n"]) for t in CHANGES if in_quiet(t["L"]) and t["n"] < 8 and t["kind"] != "react"]
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
shake_shots = sorted({sid for sid, sh in ALL.items() if sh.get("shake")}, key=int)
LOCK_HOLD = {}
for t in CHANGES:
    if t["kind"] == "lockon": LOCK_HOLD.setdefault(t["sid"], []).append((t["L"], t["L"] + 40))
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"], "near a cut"))
            for t in CHANGES:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t["end"] + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
            for a_, b_ in LOCK_HOLD.get(sid, []):
                if a_ <= bk["f"] <= b_: blink_bad.append((sid, aid, bk["f"], "in a lock-on hold"))
ids_add = sorted({(d["shot"], d["who"], d["id"]) for d in STATES.values() if d["add"]}, key=lambda x: int(x[0]))
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
tags = {}
for sid, sh in ALL.items():
    for o in sh.get("overlays", []): tags.setdefault(o["id"], []).append((sid, o["f_in"], o["f_out"]))
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), gags=gags, gag_in_quiet_zone=gag_quiet, changes=len(CHANGES), moves=len(MOVES),
              drawings=len(STATES), drawings_added=ids_add, landing_problems=bad_land, frames_evaluated=TOTAL, evaluation_errors=errors[:5],
              blend_steps_over_0_6=bigsteps[:40], px_steps_over_8=pxsteps[:40], edge_moves=edge, overshoot_in_quiet=quiet_bad, fast_in_quiet=quiet_fast,
              size_keys_on_actors=size_keys, shake_shots=shake_shots, blinks_badly_placed=blink_bad, drift_under_0_5px=drift_low, still_over_21pct=still_high,
              tags=tags, timeline_warnings=warns, shot_stats=shot_stats, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "shot_stats", "drawings_added", "gags", "tags")}, indent=0, default=str, ensure_ascii=False))
print("ADD drawings:", ids_add)
print("drift min/mean px, still %, camera-only %:", {k: (v["drift_min_px"], v["drift_mean_px"], v["still_pct"], v["camera_only_pct"]) for k, v in shot_stats.items()})

# ---------------------------------------------------------------- swap frames per shot (B first on screen) for the lead
SW = {}
for t in CHANGES:
    if t["kind"] == "twos": SW.setdefault(t["sid"], []).append((t["L"] - 2, t["actor"], t["b"] + " (blend .5: the middle drawing, or B)", "twos"))
    SW.setdefault(t["sid"], []).append((t["L"] if t["kind"] not in ("eased", "dissolve", "sincere", "reset", "react") else t["start"] + t["n"] // 2, t["actor"], t["b"], t["kind"]))
lines = []
for sid in ORDER:
    if sid in SW: lines.append(f"{sid}: " + ", ".join(f"{f} {a}->{b}" + ("" if k in ("swap", "lockon", "twos", "membrane") else f" ({k}, mid)") for f, a, b, k in sorted(SW[sid])))
open(os.path.join(HERE, "swaps_full.txt"), "w").write("\n".join(lines) + "\n")

# ---------------------------------------------------------------- the Choreographer section of motion_notes.md
by_shot = {}
for d in STATES.values(): by_shot.setdefault(d["shot"], []).append(d)
MARK = "<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->"
MD = [MARK, "", "# Choreographer: how everything moves (for Artists A, B, C), 2026-12-10", "",
      "From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py`; `CROW_BEATS` or the default next to "
      "shotlist_full.json) and `work/choreo/selfcheck_full.json`, `work/choreo/swaps_full.txt`. Voice v1, 4979 frames, end card from 4804. Global frames at 60 fps. "
      "The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.", "",
      "## How to read the beats (every shot)", "",
      "- **drawing / drawing_b / blend.** Every actor carries `drawing` (A), `drawing_b` (B) and `blend`. **blend >= .5 means drawing B is on screen** (a swap). "
      "Where a row below says *eased* (glances, the gust, the reset in 16, the sincere L5 in 29, the quiet-zone turns, dissolves), draw the in-between by blend "
      "(lerp the head tilt, pupils, lids, feathers; cross-fade a dissolve) instead of switching at .5. blend may run a little past 1 (1.04-1.06) for 6 f after a swap: "
      "that is the settle; draw B there (a parametric artist may extrapolate). Ids are the Director's (shotlist_full.json); ADD marks one new id.",
      "- **Swaps** are 2 f: blend 0 on L-1, .5 on L (B on screen), 1.0x on L+1. **The lock-on** (3, 7, 13, 16, 24 and the holder in 48) adds `crest` 0 -> 1.08 (4 f, out_cubic) "
      "-> 1 (by L+10): the crest feather layer (the holder: shoulders up to the ears). After a lock-on nothing moves on that actor (no breath, no blink).",
      "- **Ones.** Every actor is on ones (`on` 1); every channel changes on every frame it is keyed; draw at sub-pixel positions. Cycles are `cyc` saw channels 0-1 "
      "(drawing = floor(cyc x n)): crawl, dribble, tiptoe, dive, wings, pecking, replay, bell. `shiv` / `tremble` saws: +offset when < .5, -offset when >= .5 (on twos).",
      "- **dx, dy** are screen px added to the placed actor (breath 1.5-3 px on 120-150 f; landing dips; bounces). There are NO size keys on any actor and no shake. "
      "`blink` True = shut (3 f). `mouth` = 'laugh_open' / 'laugh_mid' / 'open' / 'wide' / None (None = the drawing's own mouth).",
      "- **Light** (`st['light']`): `days` (15, 41: frac = time of day, 0 noon, .5 midnight), `snow` (17 yard whitening), `backlight` (24), `sun`, `glitter` (31, 35), "
      "`window` flicker (27, 44), `band` (38), `flare` (40). **bg loops** (`st['bg']`): `snow_near/mid/far/sparse` and `leaves_near/far` -> `fall` phase 0-1; `door_leaf` -> `tap` (16).",
      "- **Overlays**: the three source tags slide in from the left over 10 f (`p` 0-1) on their word and are static (p = 1) on the shots they are carried over; off on the cut.",
      "- **Camera** through `scenelib.camera(c, st)`: every shot drifts linearly (push or pull, scale never under 1.0), fast enough that the mean picture point moves "
      ">= 0.5 px a frame (lead rule), including the Director's locked shots (2, 11, 15, 22-24, 33, 41). 4 and 24 add the eased push-ins (+0.05 out_cubic, 30 f / 18 f). "
      "22, 23, 24 open on the identical framing (scale 1.0, same about, same rate).", ""]
for batch, title in (("A", "Batch A - Artist A: shots 1-12"), ("B", "Batch B - Artist B: shots 13-30"), ("C", "Batch C - Artist C: shots 31-49")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]; c_ = CAMS[sid]
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s['words']}\"   camera {c_['direction']} {c_['z0']} -> {c_['z1']} about {c_['about']} ({c_['pct_per_s']} %/s)", "",
               "| actor | drawing | what |", "|---|---|---|"]
        for d in by_shot.get(sid, []): MD.append(f"| {d['who']} | `{d['id']}`{' **ADD**' if d['add'] else ''} | {d['what']} |")
        MD += ["", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Swap frames (B first on screen):** " + (", ".join(f"{f} {a} `{b}`" + ("" if k in ("swap", "lockon", "twos", "membrane") else f" ({k}: mid of the ease)") for f, a, b, k in sorted(SW.get(sid, []))) or "none"),
               "", "**Reads:** " + "; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: the standard UNLEARN card; no beats.", "",
       "## Changes from the Director's plan", "",
       "- Every beat moved from word start + 1 to the stressed vowel (+1 for jokes, -1 for the rest; table below). s/f/th/st words moved 7-15 f.",
       "- Locked shots (2, 11, 15, 22-24, 33, 41) now drift (lead: >= 0.5 px a frame on every shot); the rule-of-three shots share one framing and rate.",
       "- 1: the throw lands on the vowel of 'stone' (64), 16 f before the cut (inside the last 24 f; a 2 f swap + 5 f smear). 4: the membrane on cut + 15 (308 = S + 2).",
       "- 9: the eye dart lands on 'stepped' (862): 'out-SIDE' (892) is inside the last 24 f. 14: crack on 1361, bottle down 1376, door shut 1396.",
       "- 18: the double-take lands on 'seeds' (1812) and holds only 14 f to the cut (the Memer asked 30). 25: window 2321 and birds 2345 as the Director placed them (no word in the pause).",
       "- 34: the wind starts on 'never' (3230), the stone is clean by 3250, before 'touched'. 35: the crow's closed eye added at the lower left (lead decision, ADD id `dead_eye_corner`).",
       "- 39: the tag slides in from cut + 15 (3799-3809): 'wound' is inside the first 15 f. 48: the payoff snap is 21 f before the cut (on 'friend') and is held across it.",
       "- Lock-ons: one recipe for all (no wind-up), so G12 copies the crow exactly. The quiet zone has no overshoot anywhere.", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED): MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | rule | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['rule']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {x['gag'] or ''} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
path = os.path.join(ROOT, "motion_notes.md"); txt = open(path, encoding="utf-8").read()
if MARK in txt: txt = txt[:txt.index(MARK)]
open(path, "w", encoding="utf-8").write(txt.rstrip() + "\n\n" + "\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md section + swaps_full.txt;", len(BEATS), "beats,", len(STATES), "drawings,", len(CHANGES), "changes")
