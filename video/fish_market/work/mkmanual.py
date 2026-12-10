# fish_market: hand starts on voice v1 (narration_v1.wav). Front-cut test results (step_a.json, on final_words_snap_pass1.json):
# the first offset where the clip opens on the word itself, minus 10 ms. Spectrogram checks (specs/) override where noted.
import json
P1={w["i"]:w["t0"] for w in json.load(open("final_words_snap_pass1.json"))}
ST={int(k):v for k,v in json.load(open("step_a.json")).items()}
M={1:0.000,      # Stand: s hiss from the first sample (head trimmed to onset - 12 ms)
   82:27.572,    # And: a click at 27.555, voicing from 27.575 (specs/s82.png)
   149:51.595,   # UNLEARN: 'Follow' voiced to 51.55, dip 51.56-51.59, voicing again from 51.60 (specs/s_cta.png); aligner was 104 ms early
   }
KEEP={141}      # company: test passes only at +0.13 ('in/and company' = the k release), but the k burst is at 47.685 = aligner time (specs/s141.png)
HAND={8:0.08,    # to (night): 'tonight' from +0.08
      21:0.04,   # you (with you): 'Yeah' from +0.04 (the th of 'with' before)
      51:0.04,   # it (chose it): linked after the z; 'Is it' to +0.04, gone at +0.06
      72:0.0,79:0.0,124:0.0,   # 'or four', 'or building', 'Yeah' = homophones at 0
      106:0.07,  # you (forces you): the z runs into it; never a clean clip
      119:0.02,  # at (look at): 'Get who's' at +0.02 (the clip at 0 still has 'Look')
      134:0.07}  # you (teach you): 'Choose something' to +0.06, 'Do something' from +0.08
for i,(o,txt) in ST.items():
    if i in M or i in KEEP: continue
    o=HAND.get(i,o)
    if o: M[i]=round(P1[i]+o-0.010,3)
json.dump({str(k):v for k,v in sorted(M.items())},open("manual.json","w"),indent=0); print(len(M),"manual starts")
