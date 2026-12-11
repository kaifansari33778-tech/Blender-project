import json, re, subprocess, sys
subprocess.run(["ffmpeg","-v","error","-y","-i","tight.wav","-af","dynaudnorm=f=300:g=7:p=0.5:m=4,acompressor=threshold=-22dB:ratio=3:attack=300:release=2000:knee=6:makeup=1,volume=8dB,alimiter=limit=-3.2dB:attack=5:release=50:level=false:latency=true,pan=stereo|c0=c0|c1=c0","-c:a","pcm_s24le","tight_st.wav"],check=True)
src,dst="tight_st.wav",sys.argv[1] if len(sys.argv)>1 else __import__("os").environ.get("NARR","narration_v1.wav"); I,TP,LRA=-14.0,-1.5,11.0
base=f"loudnorm=I={I}:TP={TP}:LRA={LRA}"
p1=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",src,"-af",base+":print_format=json","-f","null","-"],capture_output=True,text=True)
m=json.loads(re.findall(r"\{[^{}]*\}",p1.stderr)[-1]); print(m)
af=(f"{base}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json,aresample=48000")
p2=subprocess.run(["ffmpeg","-hide_banner","-nostats","-y","-i",src,"-af",af,"-c:a","pcm_s24le",dst],capture_output=True,text=True)
r=json.loads(re.findall(r"\{[^{}]*\}",p2.stderr)[-1]); print(r)
assert r["normalization_type"]=="linear"
