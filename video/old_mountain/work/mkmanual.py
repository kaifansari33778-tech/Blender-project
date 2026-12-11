# old_mountain: starts from the front-cut test (step_a.json: first clean clip - 10 ms) plus hand-set starts read on the spectrograms (specs/).
import json
P1={w["i"]:w["t0"] for w in json.load(open("final_words_snap_pass1.json"))}
ST={int(k):v for k,v in json.load(open("step_a.json")).items()}
M={
   97:40.121,   # placeholder kept: he (day he) h noise from 40.11 (specs/s97.png)
   98:40.255,   # got: 'he' voiced to 40.235, g closure, burst 40.257 (s97.png)
   128:51.020,  # gives (once gives): s of 'once' 50.84-50.98, g closure, burst 51.023 (s128.png); aligner 130 ms early
   152:59.345,  # walked: breath 59.19-59.34 (noise, no voicing), w voicing from 59.345 (s152.png)
   153:59.545,  # straight: 'walked' k/t closure 59.51-59.54 (quiet -52 dB), s hiss from 59.55 (s152.png)
   246:96.385,  # and (up and read): 30 ms inhale 96.36-96.39, voicing from 96.39 (s246.png)
}
M.pop(97)
EXTRA=json.load(open("hand.json")) if __import__("os").path.exists("hand.json") else {}
M.update({int(k):v[0] for k,v in EXTRA.items()})
out={}
for i,(o,txt) in ST.items():
    if o not in (None,0.0): out[str(i)]=round(P1[i]+o-0.01,3)
for i,t in M.items(): out[str(i)]=t
json.dump(out,open("manual.json","w"),indent=0); json.dump(sorted(M),open("exact.json","w"))
print(len(out),"manual starts,",len(M),"hand-set")
