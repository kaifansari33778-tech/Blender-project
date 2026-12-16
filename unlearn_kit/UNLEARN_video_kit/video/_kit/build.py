"""python build.py [parts=4]   renders the whole video in parallel parts, joins them, adds ../voice.wav -> ../<story>_full.mp4
Run it in the background. Logs: out/p1.log ..."""
import os, sys, subprocess
import full
k = int(sys.argv[1]) if len(sys.argv) > 1 else 4
os.makedirs('out', exist_ok=True)
cut = [round(full.N * i / k) for i in range(k + 1)]
ps = [subprocess.Popen([sys.executable, '-u', 'full.py', 'part', str(cut[i]), str(cut[i + 1]), f'out/p{i + 1}.mp4'],
                       stdout=open(f'out/p{i + 1}.log', 'w'), stderr=subprocess.STDOUT) for i in range(k)]
bad = [i + 1 for i, p in enumerate(ps) if p.wait()]
if bad:
    sys.exit(f'parts failed: {bad}, read out/p*.log')
open('out/list.txt', 'w').write(''.join(f"file 'p{i + 1}.mp4'\n" for i in range(k)))
name = os.path.basename(os.path.dirname(os.getcwd()))
out = f'../{name}_full.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'out/list.txt', '-i', '../voice.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-af', 'apad', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(full.N / full.FPS), '-movflags', '+faststart', out], check=True)
print('done', out)
