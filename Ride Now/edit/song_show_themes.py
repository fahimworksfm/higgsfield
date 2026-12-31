#!/usr/bin/env python3
"""Ride Now: puts the show's own themes on a song clip. Amma's harmonica (G E D E) opens, Rakib's two-note whistle closes, both moved to the song's key.

    python3 song_show_themes.py SONG.mp3 e1_home.wav whistle.wav OUT.mp3 [seconds before the song enters, 9.15] [seconds of harmonica to skip, 0] [semitones to move the themes, for a dark song whose key is misread: E minor 0, D minor -2]
"""
import subprocess,sys
import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt,stft
SR=48000;NN="C C# D D# E F F# G G# A A# B".split()
def dec(p,af=None):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p]+(["-af",af] if af else [])+["-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
def tuning(x):    # cents away from concert pitch
    f,_,Z=stft(x.mean(1),fs=SR,nperseg=32768,noverlap=16384);S=abs(Z).mean(1);b=(f>150)&(f<1200);m=69+12*np.log2(f[b]/440);w=S[b]**2;return np.angle((w*np.exp(2j*np.pi*m)).sum())/(2*np.pi)*100
def key(x,t):     # best major scale, as its major tonic, and how sure; a minor song gives its relative major
    f,_,Z=stft(x.mean(1),fs=SR,nperseg=16384,noverlap=8192);S=abs(Z).sum(1);ch=np.zeros(12)
    for i,fr in enumerate(f):
        if 80<fr<2000:m=69+12*np.log2(fr/440)-t/100;ch[int(round(m))%12]+=S[i]*np.exp(-((m-round(m))/.2)**2)
    M=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);m=np.array([6.33,2.68,3.52,5.38,2.6,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
    r=sorted([(np.corrcoef(np.roll(T,k),ch)[0,1],NN[k]+n,(k+a)%12) for k in range(12) for T,n,a in((M,"",0),(m,"m",3))],reverse=True);return r[:3]
def level(x):return np.sqrt((x[abs(x).max(1)>.1*abs(x).max()]**2).mean())
def master(o,out):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","2","-i","-","-af","loudnorm=I=-15:TP=-1.2:LRA=14,aresample=48000","-b:a","320k",out],input=o.astype(np.float32).tobytes(),check=True)
def main(song,harm,whis,out,enter=9.15,skip=0,move=None):
    g=dec(song);t=tuning(g);k=key(g,t);e=np.array([np.sqrt((g[i:i+2400]**2).mean()) for i in range(0,len(g)-2400,2400)])/level(g)
    first=np.argmax(e>.1)*.05;last=(len(e)-np.argmax(e[::-1]>.12))*.05
    r=max((a for a in k if a[2]==7),default=k[0]);r=r if r[0]>k[0][0]-.06 else k[0]    # the songs are ordered in G; the themes fit G and D as they are
    s=(r[2]-7+6)%12-6 if move is None else int(move);h0=dec(harm);tr=2**((s+(t-tuning(h0))/100)/12);n=int(2.2*SR)
    print(song,"key",[(a[1],round(a[0],2)) for a in k],"tuning %.0f cents"%t,"starts %.2f ends %.2f"%(first,last),"themes moved",s)
    h=dec(harm,f"rubberband=tempo=1.2:pitch={tr:.6f}:pitchq=quality")[int(float(skip)*SR):];f=int(.03*SR);h[:f]*=np.linspace(0,1,f)[:,None];w=dec(whis,f"rubberband=tempo=.85:pitch={2**((-4+s+t/100)/12):.6f}:pitchq=quality,highpass=f=450")
    rv=np.random.default_rng(2);ir=np.stack([rv.standard_normal(n) for _ in'LR'],1)*np.exp(-np.arange(n)/SR*3.2)[:,None];ir[:int(.03*SR)]=0;ir=sosfilt(butter(2,[300,4000],"band",fs=SR,output="sos"),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
    def room(x,a):
        y=np.zeros((len(x)+n,2));y[:len(x)]=x
        for c in(0,1):z=fftconvolve(x[:,c],ir[:,c]);y[:len(z),c]+=a*z
        return y
    s0=float(enter)-first;we=s0+min(last+.5,len(g)/SR-1.2);T=int((we+5)*SR);o=np.zeros((T,2))
    def put(x,at,db):
        x=x*level(g)/level(x)*10**(db/20);a=int(at*SR);x=x[:T-a];o[a:a+len(x)]+=x
    gg=g.copy();f=int(.4*SR);gg[-f:]*=np.linspace(1,0,f)[:,None];put(gg,s0,0);put(room(h,.25),.1,-6);put(room(w,.5),we,-11)
    f=int(1.6*SR);o[-f:]*=(np.cos(np.linspace(0,np.pi/2,f))**2)[:,None];master(o,out)
if __name__=="__main__":main(*sys.argv[1:])
