# friends: starts from the front-cut test (step_a.json: first clean clip - 10 ms) plus hand-set starts read on the zoomed
# spectrograms (specs/) and the closure scan (stop bursts). Hand-set starts are exact (no re-snap).
import json
P1={w["i"]:w["t0"] for w in json.load(open("final_words_snap_pass1.json"))}
ST={int(k):v for k,v in json.load(open("step_a.json")).items()}
M={
   3:0.620,     # pulled: 'lizard' d to 0.55, p closure 0.57-0.62, burst 0.620 (z_pulled.png, closures)
   4:0.845,     # a: d release of 'pulled' into the schwa at 0.84 (z_pulled.png)
   28:8.555,    # called: k closure 8.51-8.55, burst 8.555 (z_him.png); the 8.225 burst is the k inside 'chickens'
   29:8.885,    # him: dip 8.85-8.88, h + voicing from 8.885 (z_him.png); aligner 100 ms early
   30:9.060,    # their: dh bursts 9.06/9.10 (z_hero.png, z_him.png)
   31:9.280,    # hero: breathy h from 9.28 (z_hero.png)
   34:11.490,   # they (That night, they): 'night' t release fades to 11.35, quiet, voicing 11.49 (z_theysaw.png); aligner 290 ms early
   42:13.335,   # beside: b burst 13.335 after the k of 'rock' (z_rock1.png, closures)
   48:15.900,   # they (us, they said): silence 15.75-15.89, voicing 15.90 (z_they2.png); aligner 170 ms early
   52:18.175,   # one (By morning, one): voicing blip 18.17 (z_one.png)
   53:18.500,   # chicken: ch noise from 18.50 after the n of 'one' (z_one.png); aligner 70 ms early
   55:19.050,   # missing: z of 'was' to 19.04, m from 19.05 (z_missing.png)
   60:21.630,   # took: silence 21.60-21.63, t burst 21.630 (z_took.png); aligner on the d of 'lizard'
   85:29.095,   # another: th of 'with' to 29.08, vowel from 29.095 (z_wet.png)
   87:29.778,   # chicken: t closure of 'wet' 29.72-29.77, ch from 29.778 (z_wet.png)
   88:30.675,   # Another: click at 30.651, voicing 30.675 (z_resc.png)
   99:35.405,   # after: t release of 'night' at 35.40 into the vowel (z_after.png); aligner 35 ms early
   100:35.745,  # night: n voicing from 35.745 after 'after' (z_after.png)
   111:40.435,  # up: t burst of 'looked' at 40.43 released into 'up' (z_up.png)
   126:45.930,  # ate: 'He' ends 45.80, 130 ms glottal pause, vowel 45.93 (z_ate.png); aligner 130 ms early
   127:46.250,  # the: t closure of 'ate' 46.12-46.25, dh 46.250 (z_ate.png)
   131:48.185,  # he (Then, he crawled): breath/h noise 48.02-48.18, h + vowel 48.185 (z_crawled.png)
   151:56.130,  # blindness: dip 56.10-56.13, b voicing 56.130 (z_betrayal.png)
   154:57.695,  # depend: d release 57.695 (z_depend.png); the 57.837 burst is the p inside
   159:58.925,  # us: p closure of 'keep' to 58.92, vowel 58.925 (z_us.png)
   173:63.440,  # in (happens in): s of 'happens' 63.38-63.43, voicing 63.44 (z_homes.png)
   174:63.555,  # homes: breathy h from 63.555 (z_homes.png)
   175:64.395,  # in (in offices): z of 'homes' to 64.24, silence, voicing 64.395 (z_homes.png); aligner 350 ms early
   176:64.495,  # offices: n -> o transition 64.495 (z_homes.png)
   180:66.205,  # countries: k closure 66.15-66.20, burst 66.205 (z_countries.png)
   197:72.875,  # they (Then they take): 'Then' n to 72.72, silence, voicing 72.875 (z_thentake.png); aligner 250 ms early
   198:73.015,  # take: t closure 72.98-73.01, burst 73.015 (z_thentake.png)
   200:73.345,  # safety: s noise from 73.345 (z_safety.png)
   201:74.172,  # your: onset blip 74.172 (z_safety.png)
   202:74.285,  # freedom: f noise from 74.285 (z_safety.png)
   203:75.130,  # your (your self-worth): 'freedom' m to 74.84, BREATH 74.87-75.06, voicing 75.130 (z_self.png); aligner 385 ms early
   204:75.228,  # self-worth: s from 75.228 (z_self.png)
   208:77.490,  # at (looks at them): s of 'looks' 77.40-77.48, vowel 77.49 (z_at.png) - uncertain
   221:81.965,  # at (looked at who): kt closure 81.89-81.96, vowel 81.965 (z_at2.png)
   232:86.035,  # UNLEARN: dip 85.98-86.04, voicing 86.035 inside 'Follow UNLEARN' (z_follow.png, lesson 32)
   233:86.680,  # for: f noise from 86.680 (z_follow.png)
   236:87.555,  # like: z of "stories" 87.47-87.55, l voicing 87.555 (z_this.png); aligner 60 ms early
   237:87.750,  # this: k release of "like" 87.735, dh 87.750 (z_this.png)
   66:23.475,   # him (blamed him): d release 23.455, h 23.475 (z_him2.png)
   165:60.975,  # that (see that): ee of "see" to 60.97, dh gap 60.98 (z_see.png) - uncertain, up to 3 frames
   166:61.250,  # they're: weak blip 61.21, voicing 61.255 (z_see.png) - uncertain
   129:46.695,  # chicken (the last chicken): s of "last" 46.57-46.65, t closure, ch burst 46.695 (z_chick3.png)
   143:51.970,  # chicken (drowning chicken): ng to 51.94, closure, ch burst 51.970 (z_chick4.png)
   195:71.405,  # you (protecting you): dip 71.36-71.40, voicing 71.405 (z_prot.png); front-cut passed only at +0.08
   116:42.032,  # know: front-cut hears "You know" to +0.06, "Where" from +0.08 (fs.log)
   120:42.790,  # went: s of "friends" heard ("Swint", "Twinned") to +0.06 (fs.log)
}
EXTRA=json.load(open("hand.json")) if __import__("os").path.exists("hand.json") else {}
M.update({int(k):v[0] for k,v in EXTRA.items()})
out={}
for i,(o,txt) in ST.items():
    if o not in (None,0.0): out[str(i)]=round(P1[i]+o-0.01,3)
for i,t in M.items(): out[str(i)]=t
json.dump(out,open("manual.json","w"),indent=0); json.dump(sorted(M),open("exact.json","w"))
print(len(out),"manual starts,",len(M),"hand-set")
