"""measure.py on every Artist B still, with a far box (sky / far wall) and a hero box per shot; prints one line each."""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
MEAS = os.path.join(PROJ, "video", "army", "work", "lookdev", "measure.py")
FAR = {8: [200, 0, 900, 300], 9: [0, 0, 400, 300], 10: [0, 0, 1080, 300], 11: [0, 0, 1080, 250], 12: [0, 0, 1080, 200],
       13: [600, 1500, 1080, 1900], 14: [0, 0, 1080, 300], 15: [0, 0, 1080, 150], 16: [0, 1300, 1080, 1700], 18: [0, 0, 1080, 400],
       34: [0, 0, 1080, 250], 35: [0, 0, 1080, 300], 36: [600, 1300, 1080, 1800], 37: [0, 0, 1080, 400]}
HERO = {8: [440, 520, 680, 780], 9: [250, 350, 800, 1100], 10: [350, 300, 750, 700], 11: [150, 600, 750, 1250], 12: [250, 900, 800, 1300],
        13: [300, 900, 780, 1300], 14: [300, 600, 650, 950], 15: [250, 100, 850, 700], 16: [250, 650, 850, 1100], 18: [350, 700, 800, 1000],
        34: [300, 350, 650, 650], 35: [350, 500, 760, 850], 36: [200, 0, 800, 500], 37: [200, 550, 1000, 1000]}
rows = json.load(open(os.path.join(HERE, "stills", "gates.json")))
out = []
for r in rows:
    m = subprocess.run([sys.executable, MEAS, r["path"], json.dumps(FAR[r["sid"]]), json.dumps(HERO[r["sid"]])], capture_output=True, text=True).stdout.strip().splitlines()
    line = m[-1] if m else ""
    r["measure"] = line; out.append(r)
    print(line, "|", r["flat"].split("[")[-1][:30] if r["flat"] else "")
json.dump(out, open(os.path.join(HERE, "stills", "gates.json"), "w"), indent=1)
