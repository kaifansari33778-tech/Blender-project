# starts set by hand: front-cut tests (fronttest.py, front0/front1.json): the first cut offset where the clip opens exactly on the word
# (homophones and digits count: "Study", "4", "too", "1", "Close", "that's"), minus 10 ms. Chunk starts checked on zoom sheets
# (zs_breath.png): "Clothes", "Parties", "quiet" open on their own burst plus aspiration, not a breath, so they stay.
import json
W=json.load(open("final_words_raw.json"))
OFF={5:.02,9:.05,18:.02,27:.11,28:.05,43:.02,45:.02,47:.02,56:.05,57:.05,58:.05,61:.02,67:.05,69:.05,71:.05,79:.02,80:.01,
 82:.02,83:.08,84:.05,87:.08,89:.02,90:.05,93:.05,94:.02,96:.02,98:.02,107:.02,109:.02,115:.02,117:.05,118:.05,119:.08,
 121:.02,124:.02,127:.02,130:.05,131:.02,133:.02,134:.02,135:.05,137:.05,139:.05,142:.05,145:.02,146:.02,148:.05,152:.02,
 157:.05,162:.05,166:.01,167:.04,169:.05,178:.02,179:.02,180:.02,186:.02}
ABS={101:41.060}   # "everything": the aligners put it on the k release of "overthink"; real start after the 150 ms silence (zs_every.png)
M={str(i):round(W[i-1]["t0"]+o,3) for i,o in OFF.items()}
M.update({str(i):t for i,t in ABS.items()}); OFF.pop(101,None)
json.dump(M,open("manual.json","w"),indent=0); print(len(M))
