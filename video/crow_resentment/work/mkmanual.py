# chunk starts that the silent-run rule put on an in-breath (lesson 27): breath = quiet broadband ramp with no voicing bar, then a dip,
# then the word. Set to the onset after the dip (snap.py refines within +-30 ms). Times on narration.wav (locked v1).
import json
M={16:6.350,   # From: breath 6.15-6.30, dip 6.31-6.34
   34:13.550,  # Every: breath 13.29-13.47, dip 13.48-13.54 (checked by front-cut test)
   69:28.430,  # The: breath 28.20-28.38, dip 28.40-28.42
   90:36.890,  # still: breath 36.72-36.86 (-44..-50, HF 0.5-0.7), dip 36.88, the s hiss starts 36.89 like "still" (88) at 35.63
   141:59.815, # replaying: breath before the voiced r
   1:0.020,    # A: first voiced energy (-31 dB at 0.020 s)
   9:2.545,    # It: a lip click at 2.51 (-45 dB), then quiet, voice from 2.545 (lesson 30 scan)
   78:31.752}  # getting: a click at 31.71, the g burst at 31.75 (lesson 30 scan)
json.dump({str(k):v for k,v in M.items()},open("manual.json","w"),indent=0); print(len(M))
# front-cut tests (frontstep.py, step_a/step_b.json, on pass-1 times final_words_snap_pass1.json): the first offset where the clip opens
# on the word itself, minus 10 ms. Homophones at offset 0 ("Through", "Stay", "Watch", "than", "Carter", "dead", "For God", "Hidden side") keep their time.
P1={w["i"]:w["t0"] for w in json.load(open("final_words_snap_pass1.json"))}
ST={}
for f in ("step_a.json","step_b.json"): ST.update({int(k):v for k,v in json.load(open(f)).items()})
SKIP={58,59,182,183}            # chunks relabelled after the test ("fence | and waited", "fence | is you"): re-tested in pass 2
HAND={61:0.06,75:0.04,193:0.05} # passed: "to pass" from +0.06 (the z of "Days" ends there); seeds: "Seats" at +0.04; it: "Let go" to +0.04, "to go" at +0.06
for i,(o,txt) in ST.items():
    if i in SKIP or i in M: continue
    o=HAND.get(i,o)
    if o: M[i]=round(P1[i]+o-0.010,3)
json.dump({str(k):v for k,v in sorted(M.items())},open("manual.json","w"),indent=0); print(len(M),"manual starts")
