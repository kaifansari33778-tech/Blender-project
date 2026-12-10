import subprocess, numpy as np
def read(path, sr=48000):
    raw=subprocess.run(["ffmpeg","-v","error","-i",path,"-ac","1","-ar",str(sr),"-f","f64le","-"],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float64).copy(), sr
def write(path, x, sr=48000):
    p=subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(sr),"-ac","1","-i","-","-c:a","pcm_s24le",path],input=np.asarray(x,dtype=np.float64).tobytes())
    assert p.returncode==0
