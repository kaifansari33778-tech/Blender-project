# dog_farmer: starts from the front-cut test (step_a.json: first clean clip - 10 ms) plus hand-set starts read on the spectrograms (specs/).
import json
P1={w["i"]:w["t0"] for w in json.load(open("final_words_snap_pass1.json"))}
ST={int(k):v for k,v in json.load(open("step_a.json")).items()}
M={
   5:1.035,     # bone (a bone): voiced b closure 0.85-1.04, release 1.04 (specs/rev/r0.png); aligner in the closure murmur
   41:15.085,   # bones: b release 15.10 after the dip (r2)
   42:15.675,   # lying: the z of 'bones' runs to 15.66, l from 15.67 (r2); aligner 180 ms early, in the z
   53:18.535,   # farmer (The farmer): f hiss from 18.53 (s52.png)
   63:21.335,   # bread (him bread): b release 21.35 (r3)
   77:27.295,   # brought: b release 27.30 (r4)
   95:34.245,   # bad: b release 34.25 after the closure (r5)
   102:37.060,  # farmer (The farmer couldn't): hiss from 36.99 (dh + f run together); set 70 ms into it so 'The' keeps 4 frames (r5)
   113:41.755,  # bone (one bone): 'one' voiced to 41.72, b closure, release 41.76 (r6); aligner 190 ms early, inside 'one'
   120:43.765,  # smile: s from 43.77 (r6); aligner 90 ms late
   127:46.575,  # that (hand that): 'hand' voiced to 46.55, dh from 46.58 (kC.png); aligner 75 ms early
   143:51.915,  # bread (the bread): b release 51.92 (r8)
   148:53.470,  # single: s from 53.47 (r8); aligner 90 ms late
   149:53.935,  # night: l of 'single' to 53.92, n from 53.93 (r8)
   172:64.060,  # start: s from 64.06 (kC.png)
   174:65.165,  # bit (every bit): b closure 65.13-65.16, release 65.17 (r10); aligner 125 ms early, inside 'every'
   195:74.625,  # expected (becomes expected): 'comes' to ~74.62, ks 74.67-74.78 (kD.png); aligner 110 ms late; +-2 frames
   198:76.960,  # day (one day): n of 'one' to 76.96, d release 76.97 (kF.png)
   203:77.975,  # 80% (give 80%): 'eighty' voiced from 77.98 (kD.png); aligner 260 ms late (the test passes on '-ty percent')
   207:80.015,  # see (don't see): s from 80.02 (kF.png); aligner 125 ms late
   209:80.375,  # 80% (the 80%): 'the' to 80.35, 'eighty' from 80.38 (kE.png); aligner 105 ms late
   229:89.105,  # it (Sometimes, it): z of 'Sometimes' to 89.00, pause, 'it' from 89.11 (s229.png); aligner 350 ms early, in 'times'
   230:89.190,  # only: t of 'it' at 89.18, 'only' from 89.19 (s229.png)
   7:1.575,     # his (into his): h noise 1.53-1.58, vowel from 1.60 (specs/s7.png); aligner at the vowel
   13:3.750,    # bit (dog bit him): 'dog' voiced to 3.63, b closure 3.66-3.755, burst 3.755 (specs/c1.png); aligner 220 ms early, on 'dog'
   38:13.590,   # dying: z of 'was' to 13.49, d closure to 13.595 (specs/k38.png); aligner on the z
   47:16.715,   # the (by the side): dh burst 16.72 (specs/s48.png); aligner 100 ms late
   48:16.840,   # side: s from 16.84 (specs/s48.png); aligner 130 ms late, mid-s
   54:18.995,   # picked: 'farmer' voiced to 18.93, p closure, burst 19.00 (specs/k54.png)
   80:28.115,   # meat (fresh meat): sh to 28.11, m from 28.12 (specs/s80.png); test 'Meet' from +0.10
   90:31.885,   # ate (and ate): d release of 'and' 31.78, quiet 31.80-31.89, vowel from 31.89 (specs/k90.png)
   103:37.415,  # couldn't: k closure 37.37-37.42, burst 37.42 (specs/k103.png)
   124:45.815,  # bit (dog bit the hand): g release 45.55, b closure 45.71-45.82, burst 45.82 (specs/c126.png); aligner 270 ms early
   166:61.380,  # call: '-ists' hiss to 61.36, k closure 61.37-61.40 (specs/s166.png); test 'Call this' at +0.13
   178:66.185,  # like (feels like): z of 'feels' to 66.18 (specs/s178.png); test 'Like a gift' at +0.13
   182:67.795,  # effort (Extra effort): 'extra' voiced to 67.75, glottal dip 67.76-67.80, vowel from 67.80 (specs/effort.png); the gag frame
   186:69.820,  # time (extra time): t closure 69.77-69.82, burst 69.82 (specs/k186.png)
   194:74.130,  # becomes (normal becomes): b release 74.13, k closure 74.34-74.43 (specs/kB.png); aligner 90 ms late
   218:83.805,  # didn't (you didn't): d closure 83.78-83.81, vowel from 83.81 (specs/kB.png); aligner 130 ms late
   232:89.920,  # their (raises their): z of 'raises' to 89.87, dip 89.90-89.92, 'their' voiced from 89.93 (r13); test passes at +0.13 = 89.92
   235:92.410,  # UNLEARN: 'Follow' voiced to 92.37, dip 92.38-92.415, onset 92.415 (specs/cta.png); aligner 110 ms early (lesson 32)
   }
HAND={3:0.06,    # threw: 'or through' to +0.04, 'through' (homophone) from +0.06
      24:0.0,78:0.0,104:0.0,   # hand -> 'And', him -> 'and', afford -> 'Ford': the weak h / a is heard as a homophone at 0
      49:0.02,   # of (side of): 'End of' at 0 (the d of 'side'), 'Another road' at +0.02
      55:0.06,   # him (picked him): 'Dim up' (the t of 'picked') to +0.04, 'I'm up' from +0.06
      62:0.02,   # him (gave him): 'VIMBREAD' at 0 (the v of 'gave'), 'and bread' from +0.02
      74:0.0,    # evening (single evening): the l runs in ('Believing'); kept at the F2 rise (specs/s74.png)
      116:0.0}   # it (held it): d release into the vowel at 43.28 (specs/s116.png); aligner kept
for i,(o,txt) in ST.items():
    if i in M: continue
    o=HAND.get(i,o)
    if o: M[i]=round(P1[i]+o-0.010,3)
json.dump({str(k):v for k,v in sorted(M.items())},open("manual.json","w"),indent=0); print(len(M),"manual starts")
EX=[k for k in M if k not in ST or k in {7,13,38,47,48,54,80,90,103,124,166,178,182,186,194,218,232,235} or True]
json.dump(sorted(set([5,7,13,38,41,42,47,48,53,54,63,77,80,90,95,102,103,113,120,124,127,143,148,149,166,172,174,178,182,186,194,195,198,203,207,209,218,229,230,232,235])),open("exact.json","w"))
