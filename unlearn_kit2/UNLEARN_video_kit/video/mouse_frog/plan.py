"""python plan.py      the shot plan + words.json -> shotlist_full.json and captions.json. Run again after every change here or in words.json.
One line per shot: (number, first word's number, zoom from, zoom to, what we see). A shot runs to the next shot's first word."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SHOTS = [
    (1, 1, 1.00, 1.05, "pond bank: the mouse ties a red string from its ankle to the frog's ankle"),
    (45, 6, 1.00, 1.05, "close on the knot: the bow pulled tight between the frog's ankle and the mouse's"),
    (2, 10, 1.00, 1.04, "the mouse hugs the frog, the bow between them: friendship"),
    (3, 14, 1.00, 1.05, "close: the mouse dreamy, never apart"),
    (4, 21, 1.00, 1.04, "a daydream: the two of them sharing life on the bank"),
    (5, 26, 1.00, 1.05, "the frog sees the pond, eyes wide"),
    (6, 33, 1.00, 1.03, "the frog leaps, the string snaps taut"),
    (7, 35, 1.00, 1.05, "the frog swims round, happy and free"),
    (8, 42, 1.00, 1.04, "the frog at home among the lily pads"),
    (9, 45, 1.00, 1.04, "split waterline: frog happy on top, the mouse drowning below"),
    (10, 50, 1.00, 1.04, "the mouse kicks"),
    (11, 52, 1.00, 1.04, "the mouse fights"),
    (12, 54, 1.00, 1.05, "every bit of strength: straining close-up"),
    (13, 62, 1.00, 1.04, "never made for deep water: the mouse tiny in the deep"),
    (42, 69, 1.00, 1.05, "deep water: darker, the mouse sinking, bubbles rising"),
    (14, 71, 1.00, 1.05, "the mouse goes still"),
    (15, 76, 1.00, 1.04, "it floats up to the surface"),
    (16, 81, 1.00, 1.05, "high above, the eagle soars"),
    (17, 86, 1.00, 1.04, "low at the water: the eagle dives, talons at the limp mouse"),
    (18, 95, 1.00, 1.04, "the string, still tied, runs down into the water"),
    (19, 101, 1.00, 1.04, "the frog ripped out of the water"),
    (20, 111, 1.00, 1.05, "high in the sky: eagle, mouse, the frog dangling on the string"),
    (21, 116, 1.00, 1.04, "the frog twists"),
    (22, 118, 1.00, 1.04, "the frog pulls"),
    (23, 120, 1.00, 1.04, "it cannot break free"),
    (24, 124, 1.00, 1.04, "in the end"),
    (25, 130, 1.00, 1.04, "both fall onto the rocks below"),
    (26, 135, 1.00, 1.04, "you might think the eagle killed them"),
    (27, 142, 1.00, 1.04, "it didn't"),
    (28, 144, 1.00, 1.05, "the string did: the red string on the rocks"),
    (29, 147, 1.00, 1.04, "two lives tied together"),
    (30, 152, 1.00, 1.04, "never meant to live the same way"),
    (31, 161, 1.00, 1.04, "we do this all the time"),
    (32, 168, 1.00, 1.04, "a man's wrist tied by the red string to someone pulling away"),
    (33, 173, 1.00, 1.04, "friendships, places"),
    (43, 175, 1.00, 1.04, "places that were never right: tied to a lamp post"),
    (34, 183, 1.00, 1.04, "the tighter we hold, the harder to breathe"),
    (44, 189, 1.00, 1.05, "harder to breathe: the string round his chest"),
    (35, 195, 1.00, 1.04, "nobody has to be the bad guy"),
    (36, 202, 1.00, 1.04, "the frog wasn't evil"),
    (37, 206, 1.00, 1.04, "the mouse wasn't weak"),
    (38, 210, 1.00, 1.04, "they just didn't belong in the same water"),
    (39, 218, 1.00, 1.04, "if you have to tie a knot to keep someone"),
    (40, 228, 1.00, 1.04, "let go of the string"),
    (41, 233, 1.00, 1.05, "find the people you can breathe with"),
]
RED = {"friendship", "drowning", "rocks", "string", "breathe"}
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
    if g and (len(g) == 3 or g[-1]["w"][-1] in ".,?!;:" or w["t0"] - g[-1]["t1"] > .3 or len(" ".join(clean(x["w"]) for x in g + [w])) > 17 or w["f0"] == end):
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
