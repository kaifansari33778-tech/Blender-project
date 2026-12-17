"""python plan.py      the shot plan + words.json -> shotlist_full.json and captions.json. Run again after every change here or in words.json.
One line per shot: (number, first word's number, zoom from, zoom to, what we see). A shot runs to the next shot's first word."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SHOTS = [
    (1, 1, 1.00, 1.05, 'high angle into the well: the father lowers the boy'),
    (2, 13, 1.00, 1.04, 'from the bottom looking up: the father at the rim, leaves'),
    (3, 21, 1.00, 1.04, 'the boy alone at the bottom, only ten'),
    (4, 26, 1.00, 1.04, "the mother begs, over the father's shoulder"),
    (5, 34, 1.00, 1.04, "he wouldn't listen: the father turns away"),
    (6, 37, 1.00, 1.04, 'the village gathers round the well'),
    (7, 43, 1.00, 1.04, 'You monster! the shouting villager, the mob'),
    (8, 47, 1.00, 1.04, "That's your own child! a woman points"),
    (9, 51, 1.00, 1.04, 'the father drags the board over the well (above)'),
    (10, 60, 1.00, 1.04, 'and said only this: the father faces them'),
    (11, 64, 1.00, 1.04, 'Hide your children: low angle, finger up'),
    (12, 67, 1.00, 1.04, 'Dangerous days: the father and the dark hills'),
    (13, 71, 1.00, 1.04, 'lost his mind: two villagers, the cuckoo finger'),
    (14, 77, 1.00, 1.04, 'first night: bread dropped into the dark (above)'),
    (15, 86, 1.00, 1.04, 'feeding fish: bread rains on the boy (below)'),
    (16, 91, 1.00, 1.04, 'second night: the board shut, the boy looks up'),
    (17, 97, 1.00, 1.06, 'Father, please let me out! close, shouting up'),
    (18, 102, 1.00, 1.04, 'not a sound: the father kneels, finger at lips'),
    (19, 108, 1.00, 1.04, 'the mother screams'),
    (20, 115, 1.02, 1.08, "you're a butcher! she points"),
    (21, 118, 1.00, 1.04, 'third night: she creeps out with a rope'),
    (22, 127, 1.00, 1.04, 'the boy climbs (above)'),
    (23, 135, 1.00, 1.04, 'the father steps out of the dark'),
    (24, 143, 1.04, 1.12, 'and cut it: the knife through the rope'),
    (25, 146, 1.00, 1.04, 'that same night: the boy back at the bottom'),
    (26, 149, 1.00, 1.03, 'horsemen across the moon'),
    (27, 155, 1.00, 1.04, 'screams: the village burns'),
    (28, 159, 1.00, 1.04, 'by morning: the emptied village at dawn'),
    (29, 165, 1.00, 1.04, 'every young boy: the grieving'),
    (30, 169, 1.00, 1.04, 'but one: the boy under the board, dawn slits'),
    (31, 172, 1.00, 1.04, 'the board pulled away, light floods in'),
    (32, 181, 1.00, 1.05, 'lifted into the light: the hug'),
    (33, 188, 1.00, 1.04, 'the mother finally understood'),
    (34, 192, 1.00, 1.04, 'not all strictness is love: the father'),
    (35, 197, 1.00, 1.04, 'the no you hated: finger wag, the son sulks'),
    (36, 205, 1.00, 1.04, 'a shield: the father, arms out, riders far behind'),
]
RED = {"monster", "butcher", "shield", "horsemen", "dangerous"}                  # words shown in red (a few a minute)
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
