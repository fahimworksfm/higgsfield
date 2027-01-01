# tracked beat grid: follows the performance. writes a/sN_grid.json {beats, strength, low}
import sys,subprocess,json,numpy as np
from scipy.signal import stft
for n,bpm in ((5,148.2),(6,168.9),(7,130.4)):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"a/s{n}.mp3","-ac","1","-ar","24000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    f,t,Z=stft(x,fs=24000,nperseg=1024,noverlap=784);S=np.log1p(100*abs(Z));fl=np.maximum(np.diff(S,axis=1),0);lo=fl[f<180].sum(0);al=fl.sum(0)
    o=lo/lo.std()+al/al.std();o-=np.convolve(o,np.ones(100)/100,'same');o=np.maximum(o,0);o=np.convolve(o,np.hanning(7)/np.hanning(7).sum(),'same')
    o/=np.sqrt(np.convolve(o**2,np.ones(600)/600,'same'))+1e-3
    for B in(bpm,):
        T=6000/B;C=np.zeros(len(o));bp=np.full(len(o),-1);a=np.arange(-int(T*1.6),-int(T*.6));w=-120*np.log(-a/T)**2
        for i in range(len(o)):
            p=i+a;ok=p>=0
            if ok.any() and i>T*1.6:
                s=C[p[ok]]+w[ok];k=s.argmax();C[i]=o[i]+s[k];bp[i]=p[ok][k]
            else:C[i]=o[i]
        i=len(o)-int(T)+C[-int(T):].argmax();b=[]
        while i>=0:b.append(i);i=bp[i]
        b=np.array(b[::-1]);bt=b/100+.01;L=np.array([lo[max(0,i-3):i+5].max() for i in b]);A=np.array([al[max(0,i-3):i+5].max() for i in b]);d=np.diff(bt)
        print(n,'pulses',len(b),'median bpm',round(60/np.median(d),1),'spread',np.round(np.percentile(d,[5,50,95]),3))
        for m in(2,3,4,6):print('  mod',m,'low',[round(float(L[k::m].mean()/L.mean()),2) for k in range(m)],'all',[round(float(A[k::m].mean()/A.mean()),2) for k in range(m)])
        json.dump(dict(beats=[round(float(z),3) for z in bt],low=[round(float(z/L.mean()),2) for z in L],all=[round(float(z/A.mean()),2) for z in A]),open(f"a/s{n}_grid.json","w"))
