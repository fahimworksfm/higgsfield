import subprocess, numpy as np, wave, sys
SR=48000
def dec(p,ch=2):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
def speech_frames(x):
    h=SR//20; r=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)])+1e-9; d=20*np.log10(r)
    return d, h
def speech_db(x):
    d,_=speech_frames(x); return float(np.median(d[d>d.max()-12]))
def spectrum(x):
    N=2048; hop=512; win=np.hanning(N); S=[]
    d,h=speech_frames(x); thr=d.max()-12
    for i in range(0,len(x)-N,hop):
        if d[min(len(d)-1,i//h)]>thr: S.append(np.abs(np.fft.rfft(x[i:i+N]*win)))
    return np.mean(S,0)
def eq_curve(ref,tgt):
    N=2048; f=np.fft.rfftfreq(N,1/SR); ratio=(ref+1e-9)/(tgt+1e-9)
    g=np.ones_like(f)
    for k,fc in enumerate(f):
        if fc<100: continue
        lo,hi=fc/2**(1/6),fc*2**(1/6); m=(f>=lo)&(f<=hi); g[k]=np.sqrt(np.mean(ratio[m]**2))
    gdb=np.clip(20*np.log10(g),-6,6); gdb[f<100]=0; gdb[f>9000]=np.clip(gdb[f>9000],-6,0)
    gdb-=np.median(gdb[(f>300)&(f<3000)])   # tone only; level handled separately
    return 10**(gdb/20)
def apply_eq(x,G):
    N=2048; hop=512; win=np.hanning(N); out=np.zeros(len(x)+N); wsum=np.zeros(len(x)+N)
    xp=np.concatenate([x,np.zeros(N)])
    for i in range(0,len(x),hop):
        seg=xp[i:i+N]*win; y=np.fft.irfft(np.fft.rfft(seg)*G,N)*win
        out[i:i+N]+=y; wsum[i:i+N]+=win**2
    return (out/np.maximum(wsum,1e-6))[:len(x)]
src, dst, base_level_trim = sys.argv[1], sys.argv[2], -1.5
a=dec(src); n=len(a); m=a.mean(1)
S0,S1=int(63.0*SR),int(67.8*SR)       # Udoy "That's from the ship..."
T0,T1=int(75.6*SR),int(79.9*SR)       # Udoy "বারো বছর..."
ref=m[S0:S1]; tgt=m[T0:T1]
G=eq_curve(spectrum(ref),spectrum(tgt))
seg=a[T0:T1].copy()
seg=np.stack([apply_eq(seg[:,0],G),apply_eq(seg[:,1],G)],1)
gain=speech_db(ref)+base_level_trim-speech_db(seg.mean(1))
seg*=10**(gain/20)
# a touch of outdoor air: short, quiet early reflections
d1,d2=int(0.023*SR),int(0.041*SR); air=np.zeros_like(seg); air[d1:]+=0.12*seg[:-d1]; air[d2:]+=0.08*seg[:-d2]; seg=seg+air
xf=int(0.08*SR); env=np.ones(len(seg),np.float32); env[:xf]=np.linspace(0,1,xf); env[-xf:]=np.linspace(1,0,xf)
a[T0:T1]=a[T0:T1]*(1-env[:,None])+seg*env[:,None]

# continuous camp ambience under the whole line (river and air from the 10:14 close-up, 1.6-7.6 s, no speech)
amb=dec("/tmp/claude-0/s/715059960935/scratchpad/clips_raw/UdoyCU_1014.mp4")[int(1.6*SR):int(7.6*SR)]
A0,A1=int(75.4*SR),int(80.2*SR); amb=amb[:A1-A0]*10**(-6.0/20)
fz=int(0.5*SR); ae=np.ones(len(amb),np.float32); ae[:fz]=np.linspace(0,1,fz); ae[-fz:]=np.linspace(1,0,fz)
a[A0:A0+len(amb)]+=amb*ae[:,None]
print('ambience laid under 75.4-80.2 s')
print(f'12 years: level gain {gain:+.1f} dB; EQ range {20*np.log10(G.min()):+.1f}..{20*np.log10(G.max()):+.1f} dB')
# ---- train tail into the history card (0:10.08) and pre-lap of the dawn (0:17.08)
C0=int(10.08*SR); D0=int(17.08*SR)
tail_src=a[int(8.4*SR):C0].copy()                     # last of the lantern shot: rain + whistle
L=int(7.4*SR); tail=np.zeros((L,2),np.float32)
for k,(dl,gn) in enumerate([(0,1.0),(0.31,0.55),(0.67,0.38),(1.13,0.26),(1.71,0.18),(2.43,0.12),(3.3,0.08)]):
    s=int(dl*SR); seg=tail_src[:max(0,min(len(tail_src),L-s))]*gn; tail[s:s+len(seg)]+=seg
rain=a[int(0.6*SR):int(7.6*SR)].copy()                # rain bed from the cold open
rain=np.concatenate([rain,rain])[:L]
fade=np.linspace(1,0,L)**1.2
tail=(0.55*tail+0.45*rain)*fade[:,None]
a[C0:C0+L]+=tail
pre=a[D0:D0+int(1.4*SR)].copy()                       # birds and river from the dawn, 1.2 s early
pl=len(pre); ramp=np.linspace(0,1,pl)[:,None]**1.5
a[D0-pl:D0]+=pre*ramp*0.8
pk=np.max(np.abs(a))
if pk>0.97: a*=0.97/pk
with wave.open(dst,'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes())
