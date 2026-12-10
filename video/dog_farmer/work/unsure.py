import json
U={7:"his (into his): h noise 1.53-1.58 may be the end of 'into'; set 1.575, 2 frames before the vowel; up to 2 frames uncertain",
 49:"of (side of): the d of 'side' runs into it; set at the first clean clip (+0.02); about 1 frame uncertain",
 74:"evening (single evening): the l of 'single' runs into it ('Believing' until +0.06); kept at the F2 rise; up to 2 frames uncertain",
 82:"every (and every): the d of 'and' and the vowel run together; aligner time kept; about 2 frames uncertain",
 102:"farmer (The farmer couldn't): 'The' and the f run together (one hiss from 36.99); set 70 ms in so THE keeps its frames; FARMER may be up to 3 frames late",
 104:"afford: heard as 'Ford' at every cut; a short schwa may sit 2-3 frames before the f",
 149:"night (single night): l to n with no dip; set at the formant change; about 2 frames",
 182:"effort (the gag word): 'extra' voiced to 67.75, glottal dip 67.76-67.80, vowel from 67.80; set 67.795 (frame 4067); the rough file had both words at one onset",
 195:"expected (becomes expected, red word): 'comes' and the first vowel run together; set before the ks at 74.67; up to 2 frames early",
 223:"doesn't (more doesn't): voiced throughout, no visible boundary; aligner time kept; up to 2-3 frames uncertain",
 232:"their (raises their): set after the dip at 89.92 (test passes there too); if 'their' is the z-adjacent stretch it would be 3 frames earlier",
 235:"UNLEARN: all aligners put it 110 ms early inside 'Follow'; set by hand at the dip-and-onset 92.41 (lesson 32)",
 240:"this.: the th is weak (first 30 ms under -40 dB); may be 1 frame early"}
json.dump(U,open("unsure.json","w"),indent=0)
