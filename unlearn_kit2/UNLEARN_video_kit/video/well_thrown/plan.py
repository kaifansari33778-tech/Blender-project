"""python plan.py      the shot plan + words.json -> shotlist_full.json and captions.json. Run again after every change here or in words.json.
One line per shot: (number, first word's number, zoom from, zoom to, what we see). A shot runs to the next shot's first word."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SHOTS = [
    (1, 1, 1.00, 1.05, "SAMPLE: high angle into the well, the boy on the rope, the father leaning over, lantern on the rim"),
    (91, 16, 1.00, 1.00, "placeholder (sample stage)"),
    (2, 26, 1.00, 1.04, "SAMPLE: the mother begs, over the father's shoulder, torch behind"),
    (92, 33, 1.00, 1.00, "placeholder (sample stage)"),
    (3, 43, 1.00, 1.05, "SAMPLE: You monster! low angle, shouting villager pointing, the mob with torches"),
    (93, 51, 1.00, 1.00, "placeholder (sample stage)"),
    (4, 135, 1.00, 1.05, "SAMPLE: the father from below in moonlight, knife on the taut rope"),
    (94, 146, 1.00, 1.00, "placeholder (sample stage)"),
    (5, 172, 1.00, 1.04, "SAMPLE: sunrise, the father lifts and hugs his son"),
    (95, 187, 1.00, 1.00, "placeholder (sample stage)"),
]
RED = {"monster", "butcher", "shield"}                  # words shown in red (a few a minute)
BIG = set()                               # word numbers whose caption is shown half as big again

W = json.load(open("words.json", encoding="utf8")); total = json.load(open("total_frames.json"))
clean = lambda w: w.strip(".,!?;:\"“”").upper()
follow = [w for w in W if clean(w["w"]) == "FOLLOW"]
end = follow[-1]["f0"] if follow else max(W[-1]["f1"] + 6, total - 120)
first = {w["i"]: w["f0"] for w in W}
cut = [0] + [first[s[1]] for s in SHOTS[1:]] + [end]
shots = [dict(id=n, f0=a, f1=b, idea=note, zoom_from=z0, zoom_to=z1) for (n, _, z0, z1, note), a, b in zip(SHOTS, cut, cut[1:])]
for s in shots:
    sec = (s["f1"] - s["f0"]) / 60
    print(f"{s['id']:>3}  f{s['f0']}-{s['f1']}  {sec:.2f} s" + ("   TOO SHORT" if sec < .8 else "   LONG: split it" if sec > 3 else ""), "", s["idea"])
json.dump(dict(total_frames=total, end_card_from=end, shots=shots), open("shotlist_full.json", "w", encoding="utf8"), indent=1)
groups, g = [], []
for w in W:                                                             # up to 3 words, never across a sentence, a comma or a pause
    if g and (len(g) == 3 or g[-1]["w"][-1] in ".,?!;:" or w["t0"] - g[-1]["t1"] > .3 or len(" ".join(clean(x["w"]) for x in g + [w])) > 20 or w["f0"] == end):
        groups.append(g); g = []
    g.append(w)
groups.append(g); ph = []
for n, g in enumerate(groups, 1):
    out = groups[n][0]["f0"] if n < len(groups) else total
    words = [dict(i=w["i"], text=clean(w["w"]), frame=w["f0"], t0=w["t0"], red=clean(w["w"]).lower() in RED) for w in g]
    ph.append(dict(n=n, sentence=g[0]["sentence"], text=" ".join(w["text"] for w in words), n_words=len(g), emphasis=[], **{"in": g[0]["f0"], "out": out},
                   lines=[dict(text=" ".join(w["text"] for w in words), scale=1.5 if any(w["i"] in BIG for w in g) else 1.0, words=words)]))
json.dump(dict(fps=60, total_frames=total, end_card_from=end, phrases=ph), open("captions.json", "w", encoding="utf8"), indent=0)
print(len(shots), "shots,", len(ph), "caption phrases, end card from", end, "of", total)
