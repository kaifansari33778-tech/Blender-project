"""Choreographer: per-frame voicing (150-900 Hz) and hiss (4-9 kHz) levels in dB -> lo60.npy, hi60.npy"""
import numpy as np, wave, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
w=wave.open(os.path.join(ROOT,'narration.wav')); sr=w.getframerate(); n=w.getnframes(); ch=w.getnchannels(); sw=w.getsampwidth()
raw=np.frombuffer(w.readframes(n),dtype=np.uint8).reshape(-1,sw)
pad=np.zeros((raw.shape[0],4),dtype=np.uint8); pad[:,1:1+sw]=raw
x=pad.view('<i4').reshape(-1,ch).mean(1)/2**31
X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/sr)
def band(a,b):
    Y=X.copy(); Y[(fr<a)|(fr>b)]=0; y=np.fft.irfft(Y,len(x)); hop=sr//60; m=len(y)//hop
    e=np.sqrt((y[:m*hop]**2).reshape(m,hop).mean(1)); return 20*np.log10(e+1e-7)
np.save(os.path.join(HERE,'lo60.npy'),band(150,900)); np.save(os.path.join(HERE,'hi60.npy'),band(4000,9000))
