# Voice v1 -> v2 for genius_habits (adapted from video/mouse_jar/work/apply_pauses.py).
# Input: pauses.json = [{"after_word": N, "at_v1_frame": F0, "add_frames": F, "id", "why"}] (word numbers and frames of voice v1, 60 fps)
# Source: narration_v1.wav + final_words_snap_v1.json (the locked v1, kept untouched).
# Each pause goes on a frame boundary inside the silent gap after word N (never inside a word, never between a breath and its word):
# the requested frame if the 60 ms around it is room tone (under -85 dB); otherwise the nearest frame boundary in the gap that is.
# The room tone around the insertion point is repeated, with 10 ms crossfades at both joins (same as the tighten joins), so no click
# and no level step.
# genius_habits: a pause may carry "floor" (dB) and "src" [t0, t1] (v1 seconds) where the gap has no room tone under -85 dB
# (after "mess." the whole gap is the quiet end of the exhale at -67 to -71 dB): the insert then repeats that 150 ms of the same gap. Because every insertion sits on a frame boundary, the v1-to-v2 frame map is exact: f2 = f1 + sum(F for F0 <= f1).
import json, subprocess, numpy as np
SR = 48000; SPF = SR // 60; XF = int(SR * 0.010); FLOOR = -85.0
P = sorted(json.load(open("pauses.json")), key=lambda p: p["after_word"])
W = json.load(open("final_words_snap_v1.json"))
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "narration_v1.wav", "-f", "f64le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.float64).reshape(-1, 2).copy()
assert np.array_equal(x[:, 0], x[:, 1]) and len(x) % SPF == 0
idx = {w["i"]: k for k, w in enumerate(W)}
lvl = lambda s0, s1: 10 * np.log10(np.mean(x[s0:s1, 0] ** 2) + 1e-20)
ins = []
for p in P:
    k = idx[p["after_word"]]; a, b = W[k]["t1"], W[k + 1]["t0"]
    lo, hi = int(np.ceil((a * SR + 3 * XF) / SPF)), int(np.floor((b * SR - 3 * XF - 0.03 * SR) / SPF))   # keep 30 ms clear of the word end and 60 ms clear of the next word
    ok = [F for F in range(lo, hi + 1) if lvl(F * SPF - 3 * XF, F * SPF + 3 * XF) < p.get("floor", FLOOR)]
    assert ok, f"no room-tone frame in the gap after word {p['after_word']}"
    F = min(ok, key=lambda F: (abs(F - p["at_v1_frame"]), F))
    m = F * SPF; L = lvl(m - 3 * XF, m + 3 * XF)
    # breath check: a breath before the next word must stay with its word, so nothing over -60 dB may lie between the word's tail
    # (50 ms after its end) and the insertion point; a breath after the insertion point is reported (it stays joined to its word)
    w10 = lambda s0, s1: [(j / SR, 10 * np.log10(np.mean(x[j:j + XF, 0] ** 2) + 1e-20)) for j in range(s0, s1 - XF, XF)]
    before = w10(int((a + 0.05) * SR), m); after = w10(m, int((b - 0.02) * SR))
    assert all(l < -60 for _, l in before), f"sound before the insertion point after word {p['after_word']}"
    br = [t for t, l in after if l > -60]
    print(f"   breath/onset after the insertion: {'from %.3f s (%.0f ms before the word), kept with the word' % (br[0], (b - br[0]) * 1000) if br else 'none'}")
    ins.append(dict(p=p, F=F, m=m, n=p["add_frames"] * SPF, floor=L, gap=(a, b)))
    print(f"{p['id']} after {p['after_word']} {W[k]['w']!r} / {W[k+1]['w']!r}: asked f{p['at_v1_frame']}, placed f{F} ({m/SR:.3f} s), tone {L:.1f} dB, gap {a:.3f}-{b:.3f}")
out = []; pos = 0; f = np.linspace(0, 1, XF)[:, None]
for d in ins:
    m, n = d["m"], d["n"]
    out.append(x[pos:m])
    tone = x[int(d["p"]["src"][0] * SR):int(d["p"]["src"][1] * SR)] if "src" in d["p"] else x[m - 3 * XF:m + 3 * XF]; tile = np.resize(tone, (n, 2))
    tile[:XF] = x[m:m + XF] * (1 - f) + tile[:XF] * f          # the signal flows into the tone
    tile[-XF:] = tile[-XF:] * (1 - f) + x[m - XF:m] * f        # and back, ending on the samples just before x[m], so x[m:] follows smoothly
    out.append(tile); pos = m
out.append(x[pos:]); y = np.concatenate(out)
assert len(y) == len(x) + sum(d["n"] for d in ins) and len(y) % SPF == 0
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", "../narration.wav"], input=y.tobytes())
assert r.returncode == 0
for w in W:
    w["t0"] = round(w["t0"] + sum(d["n"] for d in ins if d["m"] / SR <= w["t0"]) / SR, 3)
    w["t1"] = round(w["t1"] + sum(d["n"] for d in ins if d["m"] / SR < w["t1"]) / SR, 3)
    if "raw_t0" in w: w["raw_t0"] = round(w["raw_t0"] + sum(d["n"] for d in ins if d["m"] / SR <= w["raw_t0"]) / SR, 3)
json.dump(W, open("final_words_snap.json", "w"), indent=0)
json.dump([{"id": d["p"]["id"], "after_word": d["p"]["after_word"], "between": f"{W[idx[d['p']['after_word']]]['w']} / {W[idx[d['p']['after_word']] + 1]['w']}",
            "asked_v1_frame": d["p"]["at_v1_frame"], "at_v1_frame": d["F"], "at_v1_s": round(d["m"] / SR, 3), "add_frames": d["p"]["add_frames"],
            "tone_db": round(d["floor"], 1), "v1_gap_s": round(d["gap"][1] - d["gap"][0], 3),
            "v2_gap_s": round(d["gap"][1] - d["gap"][0] + d["n"] / SR, 3), "why": d["p"]["why"]} for d in ins], open("pauses_applied.json", "w"), indent=1)
print("added", sum(d["n"] for d in ins) // SPF, "frames; new length", len(y) / SR, "s =", len(y) // SPF, "frames")
