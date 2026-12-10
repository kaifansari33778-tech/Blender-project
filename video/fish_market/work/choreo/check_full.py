# exec'd at the end of make_beats_full.py (shares its globals): checks through the real build/timeline.py on every frame, writes selfcheck_full.json,
# the Choreographer section of motion_notes.md and swaps_full.txt (every swap frame per shot, for the lead's render checks).
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = list(tl.warn)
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
    elif b["kind"] == "cam":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((tl.state(f)["camera"].get(b["ch"]) or 0) - b["v"]) < 1e-6 * max(1.0, abs(b["v"]))), None)
    elif b["kind"] == "light":
        got = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) >= b["v"] - 1e-6), None)
    elif b["kind"] == "lightstart":
        g = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) > 1e-6), None); got = g - 1 if g else None
    elif b["kind"] == "overlay":
        got = next((f for f in range(lo_, f1) if tl.state(f)["overlays"].get(b["actor"], {}).get("p", 0) >= 1 - 1e-6), None)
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
errors, still, camonly, drift, bigsteps, pxsteps, frames_in, quiet_over, states = [], {}, {}, {}, [], [], {}, [], {}
prev = None
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); prev = None; continue
    states[f] = st_
    if f >= END: continue
    sid = str(st_["id"]); frames_in[sid] = frames_in.get(sid, 0) + 1
    if in_quiet(f):
        for aid, a in st_["actors"].items():
            if isinstance(a.get("blend"), float) and a["blend"] > 1 + 1e-6: quiet_over.append((sid, aid, f, round(a["blend"], 4)))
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

# ---------------------------------------------------------------- the payoff calm (lead): shot 24 hero on shrug_smile, blend exactly 1, from 2381 to the cut
calm_bad = [f for f in range(2381, 2441) if states[f]["actors"]["hero"].get("drawing_b") != "shrug_smile" or abs((states[f]["actors"]["hero"].get("blend") or 0) - 1) > 1e-6]
# blinks on shocked / statue faces (drawing on screen at the blink)
SHOCKED = {"statue_34L_low", "price_read", "doubletake_lens"}
blink_face = []
for f in range(END):
    for aid, a in states[f]["actors"].items():
        if a.get("blink"):
            on = a.get("drawing_b") if (a.get("blend") or 0) >= 0.5 else a.get("drawing")
            if on in SHOCKED: blink_face.append((str(states[f]["id"]), aid, f, on))

# ---------------------------------------------------------------- rules on the keys
edge = []
for t in CHANGES + MOVES:
    if t["actor"] == "camera": continue
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 15 or f1 - t["start"] <= 24: edge.append((t["sid"], t["actor"], t.get("b") or t.get("ch"), t["start"], f"starts lf {t['start'] - f0}, {f1 - t['start']} f before the cut"))
quiet_bad = [(t["sid"], t["actor"], t["b"], t["over"]) for t in CHANGES if in_quiet(t["L"]) and t["over"]]
quiet_swaps = [(t["sid"], t["actor"], t["b"], t["kind"]) for t in CHANGES if in_quiet(t["L"]) and t["kind"] in ("swap", "twos")]
quiet_fast = [(t["sid"], t["actor"], t["b"], t["n"]) for t in CHANGES if in_quiet(t["L"]) and t["n"] < 8]
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
shake_shots = sorted({sid for sid, sh in ALL.items() if sh.get("shake")}, key=int)
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"], "near a cut"))
            for t in CHANGES:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t["end"] + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
ids_add = sorted({(d["shot"], d["who"], d["id"]) for d in STATES.values() if d["add"]}, key=lambda x: int(x[0]))
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
tags = {}
for sid, sh in ALL.items():
    for o in sh.get("overlays", []): tags.setdefault(o["id"], []).append((sid, o["f_in"], o["f_out"]))
# one accent per character per second: swaps of one actor under 60 f apart (listed, not failed: the words put them there)
acc = {}
for t in CHANGES: acc.setdefault((t["sid"], t["actor"]), []).append(t["L"])
close_accents = [(k[0], k[1], a, b) for k, v in acc.items() for a, b in zip(sorted(v), sorted(v)[1:]) if b - a < 60]
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), gags=gags, gag_in_quiet_zone=gag_quiet, changes=len(CHANGES), moves=len(MOVES),
              drawings=len(STATES), drawings_added=ids_add, landing_problems=bad_land, frames_evaluated=TOTAL, evaluation_errors=errors[:5],
              blend_steps_over_0_6=bigsteps[:40], px_steps_over_8=pxsteps[:40], edge_moves=edge, overshoot_in_quiet=quiet_bad, swaps_in_quiet=quiet_swaps,
              fast_in_quiet=quiet_fast, blend_over_1_in_quiet=quiet_over[:20], payoff_calm_breaks=calm_bad, blinks_on_shocked_faces=blink_face,
              size_keys_on_actors=size_keys, shake_shots=shake_shots, blinks_badly_placed=blink_bad, drift_under_0_5px=drift_low, still_over_21pct=still_high,
              accents_under_60f=close_accents, tags=tags, timeline_warnings=warns, shot_stats=shot_stats, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "shot_stats", "drawings_added", "gags", "tags")}, indent=0, default=str, ensure_ascii=False))
print("ADD drawings:", ids_add)
print("drift min/mean px, still %, camera-only %:", {k: (v["drift_min_px"], v["drift_mean_px"], v["still_pct"], v["camera_only_pct"]) for k, v in shot_stats.items()})

# ---------------------------------------------------------------- swap frames per shot (B first on screen) for the lead
SW = {}
for t in CHANGES:
    if t["kind"] == "twos": SW.setdefault(t["sid"], []).append((t["L"] - 2, t["actor"], t["b"] + " (blend .5: the middle drawing)", "twos-mid"))
    eased = t["kind"] in ("eased", "react")
    SW.setdefault(t["sid"], []).append((t["start"] + t["n"] // 2 if eased else t["L"], t["actor"], t["b"], t["kind"], t["L"]))
def swtxt(x):
    f, a, b, k = x[:4]
    if k in ("eased", "react"): return f"{f} {a}->{b} (eased {x[4] - (x[4] - f) * 2}-{x[4]}, mid)"
    return f"{f} {a}->{b}" + (" (twos)" if k == "twos" else "")
lines = []
for sid in ORDER:
    if sid in SW: lines.append(f"{sid}: " + ", ".join(swtxt(x) for x in sorted(SW[sid], key=lambda y: y[0])))
open(os.path.join(HERE, "swaps_full.txt"), "w").write("\n".join(lines) + "\n")

# ---------------------------------------------------------------- the Choreographer section of motion_notes.md
by_shot = {}
for d in STATES.values(): by_shot.setdefault(d["shot"], []).append(d)
MARK = "<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->"
MD = [MARK, "", "# Choreographer: how everything moves (for Artists A, B, C), 2026-12-10", "",
      "From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py`; `FISH_BEATS` or the default next to "
      "shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. Voice v2, 3348 frames, end card from 3189. Global frames at 60 fps. "
      "The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.", "",
      "## How to read the beats (every shot)", "",
      "- **drawing / drawing_b / blend.** Every actor carries `drawing` (A), `drawing_b` (B) and `blend`. **blend >= .5 means drawing B is on screen** (a swap). "
      "Where a row below says *eased* (head turns, the look down in 3, the phone turn, the quiet-zone changes 25-31), draw the in-between by blend "
      "(lerp the head, arms, pupils, lids; slide the strip in 6) instead of switching at .5. blend runs a little past 1 (1.04-1.06) for 4-6 f after a swap: "
      "that is the settle; draw B there. Never past 1 in the quiet zone (2441-3188). Ids are exactly the Director's (shotlist_full.json / artist_requests.md).",
      "- **Swaps** are 2 f: blend 0 on L-1, .5 on L (B on screen), 1.0x on L+1. **Turns on twos** (9 the look to the lens, 14 the blind tug): blend 0 / .5 / 1, "
      "each held 2 f; blend .5 is the MIDDLE drawing of the three (the quarter view in 9, the middle tug in 14).",
      "- **Ones.** Every actor is on ones (`on` 1); draw at sub-pixel positions. Cycles are `cyc` saw channels 0-1 (drawing = floor(cyc x n)): the fish tail "
      "flick (3), the dog's tail (4), the walk in place (5), the fly (10), the pullers' lean (11), the builders' work (16, 23, 27), the glue dab (18).",
      "- **dx, dy** are screen px added to the placed actor (breath 1.5-2.5 px on 120-150 f; the wind-ups in 7, 19, 24). There are NO size keys on any actor and "
      "no shake. `blink` True = shut (3 f). `mouth` = 'open' / 'mid' / 'shut' (13 the complainers, 20 the hero and the planner), from the voice on a 2 f grid.",
      "- **Other channels:** `pupil` (eyes lead: 0 rest, 1 the target; 19: -1 down to the glue gun, +1 up to the goggles), `pass` (1), `drop` / `splash` (3), "
      "`slide` (5, 17), `puff` (6, 13, 15), `rise` (8), `sniff` (8, 9: -1..1 shoulders), `shimmer` (10), `feet` (11, px), `bar` (14), `smoke` (16), `write` (17, 28), "
      "`circle` (22), all 0-1 unless noted.",
      "- **Light** (`st['light']`): `glitter` (1), `warm` (7, 26), `sun` (14), `spark` (16), `lamp` (24 flicker, 28), `dusk` (25), `glow` (29). Fit every light "
      "change in linear light; nothing flashes. **bg loops** (`st['bg']`): `mist` drift (6), `rain` fall (12, 13), `smoke` rise (29), phase 0-1.",
      "- **Camera** through `scenelib.camera(c, st)`: every shot drifts linearly (push or pull, scale never under 1.0), fast enough that the mean picture point "
      "moves >= 0.5 px a frame (lead rule), the Director's locked shots (2, 9, 19) included. 1 adds the eased pull (+0.04 out_cubic) and `rack` 0-1 to 'fish'; "
      "15 the pan `pan_x` 0 -> -1512 px (2.4x panorama) to 'four'; 22 the tilt `pan_y` 0 -> +40 px; 23 `rot` 0 -> 2 deg; 27 the reveal pull (+0.05 in_out) and `cx` +40.",
      "- **Overlays**: the source tags slide in from the left over 10 f from the Director's at_frame (`p` 0-1) and are static (p = 1) on the shots they are carried over.", ""]
for batch, title in (("A", "Batch A - Artist A: shots 1-4, 24"), ("B", "Batch B - Artist B: shots 5-15, 30"), ("C", "Batch C - Artist C: shots 16-23, 25-29, 31")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]; c_ = CAMS[sid]
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s['words']}\"   camera {c_['direction']} {c_['z0']} -> {c_['z1']} about {c_['about']} ({c_['pct_per_s']} %/s linear)", "",
               "| actor | drawing | what |", "|---|---|---|"]
        for d in by_shot.get(sid, []): MD.append(f"| {d['who']} | `{d['id']}`{' **ADD**' if d['add'] else ''} | {d['what']} |")
        MD += ["", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Swap frames (B first on screen):** " + (", ".join(swtxt(x) for x in sorted(SW.get(sid, []), key=lambda y: y[0])) or "none"),
               "", "**Reads:** " + "; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: the standard UNLEARN card; no beats.", "",
       "## Changes from the Director's plan", "",
       "- Every beat moved from word start + 1 to the stressed vowel (+1 for jokes, -1 for the rest; table below). s/st/th/sh words moved 8-25 f ('sticks' +25, 'thing' +14, 'still' +12, 'shop' +12, 'smell' +11, 'three' +14/+11, 'something' +17, 'yourself' +24).",
       "- Locked shots (2, 9, 19) drift (lead: >= 0.5 px a frame on every shot); 2 opens on 1's end framing, so the statue stays pixel-identical across the Gilligan cut.",
       "- 4: 'stink' and 'home' vowels are 13 f apart: the sniff lands S + 3 (357, 15 f after the pinch); the shrug moves from 380 to 389, the first silent frame after 'you.' (one accent a second).",
       "- 9: the look to the lens lands 830 (in the silence after 'wearing.'), then the hero is dead still to the cut (camera drift and the soft colleagues only).",
       "- 12: the 6 f shoulder bounce on the cut is dropped (nothing moves in the first 10 f after a cut); the landing reads from the drawing.",
       "- 14: the blind tug lands 1428 (the Director's 1422 + the late 'day' vowel would start inside the last 24 f).",
       "- 15: `pan_x` is keyed in px (scenelib: px of the whole picture): 0 -> -1512 for a 2592 px panorama, not 0 -> 1.",
       "- 19: the eyes go down at 1810 (cut + 17: 'yourself' starts inside the first 15 f) and up to the goggles on 'your-SELF' (1827).",
       "- 23: the chin rubs are 17 f apart on the measured vowels (2244, 2261; the Director had 25 on word starts).",
       "- 24 (payoff): the pinch on 'sticks' S + 1 = 2346; the hero's sniff 2361; the shrug-smile 2376, at rest from 2381: 60 f of calm to the cut.",
       "- 27: 'who's' is 20 f after the cut: the eased turn runs 2601-2611 with its middle on the vowel. Quiet zone (25-31): every change eased 10-12 f, no overshoot, no wind-up.", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED): MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | rule | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['rule']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {x['gag'] or ''} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
path = os.path.join(ROOT, "motion_notes.md"); txt = open(path, encoding="utf-8").read()
if MARK in txt: txt = txt[:txt.index(MARK)]
open(path, "w", encoding="utf-8").write(txt.rstrip() + "\n\n" + "\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md section + swaps_full.txt;", len(BEATS), "beats,", len(STATES), "drawings,", len(CHANGES), "changes")
