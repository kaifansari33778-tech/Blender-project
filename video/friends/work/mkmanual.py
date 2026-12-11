# friends: starts from the front-cut test (step_a.json: first clean clip - 10 ms) plus hand-set starts read on the zoomed
# spectrograms (specs/) and the closure scan (stop bursts). Hand-set starts are exact (no re-snap).
import json
P1={w["i"]:w["t0"] for w in json.load(open("final_words_snap_pass1.json"))}
ST={int(k):v for k,v in json.load(open("step_a.json")).items()}
M={
   14:5.262,    # by (one by one): 'one' voiced to 5.21, b closure 5.21-5.26, burst 5.262 (s13.png, closures); aligner 220 ms early
   22:8.337,    # paid: p closure 8.28-8.34, burst 8.337 (closures)
   34:11.755,   # The (The one who came): breath 11.50-11.72 (noise, no voicing), voicing from 11.755 (s34.png)
   59:22.635,   # He (He sent): breath 22.40-22.62, dip, voicing 22.635 (s59.png)
   81:30.655,   # The (The rest wrote): breath 30.43-30.62, dip, voicing 30.655 (s81.png)
   83:31.008,   # wrote: front-cut test passes at +0.06 ('Rode'), homophone
   91:34.540,   # came: k closure 34.51-34.54, burst 34.540 (closures)
   94:36.069,   # Theo (Except for Theo): heard as 'CEO' from +0.02 (homophone)
   98:38.095,   # the (the one they): breath 37.90-38.07, voicing 38.095 (s98.png)
   105:40.475,  # He (He showed up): breath 40.27-40.46, dip at 40.465, h noise 40.475 (s105.png)
   120:45.259,  # his (on his couch): whisper hears 'this' from the aligner time, 'his' lost from +0.04
   125:47.262,  # Theo (Theo drove): breath 47.10-47.25, dip 47.255, th from 47.262 (s125.png)
   143:53.280,  # Max (later, Max): 'later' tail to 53.15, 120 ms quiet, m voicing 53.28 (s145.png); aligner 250 ms early
   145:53.840,  # back: b closure 53.79-53.84, burst 53.840 (s145.png, closures)
   148:54.324,  # feet: 'Feed' from +0.02 (homophone)
   151:55.765,  # the (suddenly, the): 'suddenly' ends 55.67, quiet, voicing 55.765 (s151.png); aligner 240 ms early
   152:55.885,  # group: g closure 55.85-55.88, burst 55.885 (s151.png)
   189:70.660,  # Find: breath 70.50-70.65, dip 70.655, f from 70.660 (s189.png)
   203:75.295,  # You (You need one): breath 75.11-75.28, voicing 75.295 (s203.png)
   217:79.891,  # me (Tell me): 'Tell me' still heard at +0.02, 'me' lost at +0.04
   222:81.395,  # UNLEARN: dip in 'Follow UNLEARN' at 81.385-81.40 (s221.png); aligners 65 ms early inside 'Follow' (lesson 32)
}
EXTRA=json.load(open("hand.json")) if __import__("os").path.exists("hand.json") else {}
M.update({int(k):v[0] for k,v in EXTRA.items()})
out={}
for i,(o,txt) in ST.items():
    if o not in (None,0.0): out[str(i)]=round(P1[i]+o-0.01,3)
for i,t in M.items(): out[str(i)]=t
json.dump(out,open("manual.json","w"),indent=0); json.dump(sorted(M),open("exact.json","w"))
print(len(out),"manual starts,",len(M),"hand-set")
