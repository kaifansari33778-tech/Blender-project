"""Artist B: render the middle and key frames of shots 8-16, 18, 34-37 with build/render.py still, gate each with
measure.py and the flat gate, and build work/sheet_B.jpg (shot 18 of the reference channel first, for comparison).
python work/B/stills_B.py [shot ids...]"""
import os, sys, subprocess, json
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.dirname(HERE); ROOT = os.path.dirname(WORK)
PROJ = os.path.dirname(os.path.dirname(ROOT))
OUT = os.path.join(HERE, "stills"); os.makedirs(OUT, exist_ok=True)
MEAS = os.path.join(PROJ, "video", "army", "work", "lookdev", "measure.py")
FLAT = os.path.join(PROJ, "video", "army", "work", "redo5", "flatcheck.py")
KEYS = {8: [(720, "climb L, stalks on the wall"), (775, "climb R, stalks follow")],
        9: [(830, "R grip, drops"), (875, "L grip")],
        10: [(915, "reach below"), (965, "hook, tally I, flare")],
        11: [(995, "hunched, bored"), (1012, "stalks to the hero"), (1038, "lean back, claw half up")],
        12: [(1050, "smear"), (1066, "claw up, open"), (1100, "clamp, eyes wide")],
        13: [(1130, "peel"), (1162, "fall belly-up"), (1186, "splash")],
        14: [(1240, "climb, past tally I"), (1288, "scratch II, eye-roll"), (1325, "deflated")],
        15: [(1355, "spread"), (1390, "three clamps"), (1422, "grip lost")],
        16: [(1450, "pile, stalks up"), (1505, "stalks droop")],
        18: [(1660, "small crab looks up"), (1700, "claw on the wall"), (1745, "four claws")],
        34: [(3300, "dawn climb"), (3340, "past tally II")],
        35: [(3374, "looking up"), (3420, "kind look down")],
        36: [(3480, "reach, puller flat"), (3560, "over, puller looks up"), (3592, "puller's own I")],
        37: [(3620, "claw rising"), (3690, "clamp"), (3730, "slips off")]}


def run(ids):
    rows = []
    for sid in ids:
        for f, label in KEYS[sid]:
            p = os.path.join(OUT, "b%02d_%d.png" % (sid, f))
            r = subprocess.run([sys.executable, os.path.join(ROOT, "build", "render.py"), "still", str(f), p], cwd=ROOT, capture_output=True, text=True)
            if not os.path.exists(p): print("FAILED", sid, f, r.stderr[-800:]); continue
            m = subprocess.run([sys.executable, MEAS, p], capture_output=True, text=True).stdout.strip().splitlines()
            fl = subprocess.run([sys.executable, FLAT, p], capture_output=True, text=True).stdout.strip().splitlines()
            rows.append(dict(sid=sid, f=f, label=label, path=p, measure=m[-1] if m else "", flat=fl[-1] if fl else ""))
            print(sid, f, label, "|", rows[-1]["measure"], "|", rows[-1]["flat"], flush=True)
    json.dump(rows, open(os.path.join(OUT, "gates.json"), "w"), indent=1)
    return rows


def sheet(rows):
    th_w, th_h = 270, 480
    ref = os.path.join(PROJ, "agents", "artist", "frames")
    refs = sorted([os.path.join(ref, x) for x in os.listdir(ref) if x.startswith("pair_")])[:1] if os.path.isdir(ref) else []
    tiles = []
    for rp in refs:
        im = cv2.imread(rp)
        if im is not None:
            h, w = im.shape[:2]; im = im[:, :w // 2] if w > h else im
            tiles.append((cv2.resize(im, (th_w, th_h), interpolation=cv2.INTER_AREA), "REFERENCE"))
    for r in rows:
        im = cv2.imread(r["path"])
        tiles.append((cv2.resize(im, (th_w, th_h), interpolation=cv2.INTER_AREA), "%d  f%d  %s" % (r["sid"], r["f"], r["label"])))
    cols = 8; n = len(tiles); rws = (n + cols - 1) // cols
    S = np.full((rws * (th_h + 34) + 10, cols * (th_w + 8) + 8, 3), 24, np.uint8)
    for i, (im, lab) in enumerate(tiles):
        x = 8 + (i % cols) * (th_w + 8); y = 8 + (i // cols) * (th_h + 34)
        S[y:y + th_h, x:x + th_w] = im
        cv2.putText(S, lab[:40], (x + 2, y + th_h + 22), cv2.FONT_HERSHEY_SIMPLEX, .42, (230, 230, 230), 1, cv2.LINE_AA)
    out = os.path.join(WORK, "sheet_B.jpg"); cv2.imwrite(out, S, [cv2.IMWRITE_JPEG_QUALITY, 90]); print("wrote", out)


if __name__ == "__main__":
    ids = [int(a) for a in sys.argv[1:] if a.isdigit()] or sorted(KEYS)
    rows = run(ids)
    if len(ids) == len(KEYS): sheet(rows)
    else:
        old = os.path.join(OUT, "gates_all.json")
        allr = {(r["sid"], r["f"]): r for r in (json.load(open(old)) if os.path.exists(old) else [])}
        for r in rows: allr[(r["sid"], r["f"])] = r
        json.dump(sorted(allr.values(), key=lambda r: (r["sid"], r["f"])), open(old, "w"), indent=1)
