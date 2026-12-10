# starts set by hand: front-cut tests (fronttest.py, front_s*.json: the first cut offset where the clip opens exactly on the word,
# minus 10 ms) and breath checks on the zoom sheets (z_a, zd, zc: the word goes on the voicing after the breath)
import json
W=json.load(open("final_words_raw.json"))   # aligner / onset times before snap
OFF={3:.11,4:.02,7:.02,8:.02,12:.02,19:.02,20:.05,22:.05,26:.02,29:.10,40:.02,51:-.04,56:.02,65:.05,68:.05,72:.02,75:.02,80:.02,
 90:.11,93:.02,94:.05,97:.05,100:.02,104:.05,108:.05,109:.02,111:.02,115:.02,119:.05,129:.05,134:.05,147:.02,151:.08,152:.02,
 154:.02,155:.02,171:.02,175:.05,185:.02,188:.02,189:.02}
ABS={16:5.045,43:16.06,73:26.50,138:47.72,159:54.83,172:58.665}
M={}
for i,o in OFF.items(): M[str(i)]=round(W[i-1]["t0"]+o,3)
for i,t in ABS.items(): M[str(i)]=t
json.dump(M,open("manual.json","w"),indent=0); print(len(M))
