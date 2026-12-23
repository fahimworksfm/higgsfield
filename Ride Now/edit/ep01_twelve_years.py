# Ride Now Ep 1: put a new take of the "12 years" line (1:14.7) into the voices track, matched to Udoy's "ship" line, then rebuild the mix.
# 6 = his own recording of 23 Dec, 7 = the same through his clone (used: Fahim's pick). Run in scratchpad/twelve. Recordings are not in the repo.
import sys; sys.path.insert(0,'/home/user/higgsfield/Ride Now/edit')
import numpy as np, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from ep02_sound import dec,put,S,amp,db,ramp,bed_loop
V='../v3r/voices_v3_udoy_mizan.wav'; y0=dec(V)
O={6:('new_memo.wav',[(.66,1.95),(2.00,3.62)],[.28],'highpass=f=80,afftdn=nr=8:nf=-60'),
   7:('new_sts.mp3',[(.66,1.95),(2.00,3.62)],[.28],'highpass=f=80')}
def loud(x):
    h=2400; d=np.array([db(x[i:i+h]) for i in range(0,len(x)-h,h)]); return float(np.median(d[d>d.max()-12]))
def spec(x):
    N=4096; m=x.mean(1); w=np.hanning(N); F=np.array([np.abs(np.fft.rfft(m[i:i+N]*w))**2 for i in range(0,len(m)-N,N//2)]); e=F.sum(1); return np.sqrt(F[e>e.max()*.06].mean(0))
ref=y0[S(62.07):S(66.47)]; f=np.fft.rfftfreq(4096,1/48000); bands=np.geomspace(110,9000,14)
def tone(x):
    a,b=spec(ref),spec(x); g=[]
    for c in bands:
        m=(f>c/1.35)&(f<c*1.35); g.append(20*np.log10(np.sqrt((a[m]**2).mean())/np.sqrt((b[m]**2).mean())))
    g=np.array(g); g=np.clip((g-np.median(g))*.7,-5,5)          # most of the way to the ship line, never drastic
    X=np.fft.rfft(x,axis=0); q=np.fft.rfftfreq(len(x),1/48000)
    return np.fft.irfft(X*amp(np.interp(np.log(np.maximum(q,50)),np.log(bands),g))[:,None],len(x),axis=0)
os.makedirs('out',exist_ok=True)
def make(k):
    n,ph,gap,af=O[k]; x=dec(n,af=af); parts=[]
    for i,(s,e) in enumerate(ph):
        p=x[S(s):S(e)].copy(); r=S(.05); p[:r]*=ramp(r); p[-S(.08):]*=ramp(S(.08),False); parts.append(p)
        if i<len(ph)-1: parts.append(np.zeros((S(gap[i]) if i<len(gap) else 0,2)))
    v=tone(np.concatenate(parts)); v*=amp(loud(ref)-1.5-loud(v))
    y=y0.copy(); p,q=S(74.38),S(79.30); air=bed_loop(y0[S(78.72):S(79.28)],q-p); r=S(.1)
    air[:r]=y0[p:p+r]*ramp(r,False)+air[:r]*ramp(r); air[-r:]=air[-r:]*ramp(r,False)+y0[q-r:q]*ramp(r); y[p:q]=air
    a=S(74.72); y[a:a+len(v)]+=v; put(f'out/v{k}.wav',y.astype(np.float32))
    P='..'; E='/home/user/higgsfield/Ride Now/edit'
    r=subprocess.run(['python3',E+'/ep01_sound_v5.py','--voices',f'out/v{k}.wav','--beds','../new_beds','--cues','../new_score:../score2','--speech','../v3r/speech_v3_mizan.json','--sweet','../clips_raw/C2_t2.mp4','--foley','../foley','--out',f'out/mix{k}.wav'],capture_output=True,text=True)
    return k,round(len(v)/48000,2),round(74.72+len(v)/48000,2),r.stdout.strip() or r.stderr[-300:]
with ThreadPoolExecutor(3) as ex: print(*ex.map(make,O),sep='\n')
