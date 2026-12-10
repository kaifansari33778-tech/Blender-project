# hand-set word ends after fix_ends.py: "endings." ends at 44.67 (a breath fills 44.77-44.98 before "It's", so fix_ends ran to the chunk end)
import json
W=json.load(open("final_words_snap.json")); B={w["i"]:w for w in W}
B[110]["t1"]=44.67
json.dump(W,open("final_words_snap.json","w"),indent=0)
