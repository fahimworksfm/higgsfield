"""Sound-only helper files for the mix of Eps 4, 8, 10. python3 make_layers.py  -> edl/ep04_heart_mid.wav, ep08_heart_mid.wav, ep04_bootaud.mp4, ep10_ride_mono.wav"""
import sys,json,subprocess,numpy as np
sys.path.insert(0,"/home/user/higgsfield/Ride Now/edit"); W="/tmp/claude-0/s/715059960935/scratchpad/s1"; sys.argv=["x",W,"04","x"]
import season as Q; from shim import *; SR=48000; S=lambda t:int(round(t*SR)); db=lambda x:20*np.log10(np.sqrt(np.mean(np.square(x)))+1e-9); eq=Q.C.eq
def save(f,x,*codec): subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","f32le","-ar","48000","-ac","2","-i","-",*(codec or ("-c:a","pcm_s16le")),f"{W}/edl/{f}"],input=x.astype(np.float32).tobytes(),check=True)
def mid(x,drive=5):                                    # overtones only: what a phone speaker can play of a heartbeat
    m=x.mean(1); m=sosfilt(butter(4,[30,150],"band",fs=SR),m); m/=np.abs(m).max(); y=np.tanh(drive*m+.5)-np.tanh(.5); y=sosfilt(butter(4,[190,650],"band",fs=SR),y); y*=.8/np.abs(y).max(); return np.stack([y,y],1)
h=Q.dec(Q.audio_file("cues/n_ep04_heart")); save("ep04_heart_mid.wav",mid(h)); h=Q.dec(Q.audio_file("sfx/human_heartbeat.wav"))[:S(3.95)]; save("ep08_heart_mid.wav",mid(h))
# the boot shot (Ep 4) as season.py slows it, with the clip's own drone notched out; file time .5 = start of the shot
e=json.load(open(W+"/score3/ep04_locked_before.json")); s=[z for z in e["shots"] if z.get("name")=="boot"][0]; s.pop("_c",None)
cx,cy=Q.curve(s); d=cy[-1]; u=np.arange(S(.5+d+.5))/SR-.5; at=np.where(u<0,s["in"]+u,np.where(u>d,cx[-1]+u-d,np.interp(u,cy,cx))); src=Q.dec(f"{W}/src/{s['clip']}.mp4"); j=np.clip(at*SR,0,len(src)-2); k=j.astype(int); w=(j-k)[:,None].astype(np.float32); x=src[k]*(1-w)+src[k+1]*w
def notch(x,fs,wd=.07):
    n=len(x); X=np.fft.rfft(x,2**21,axis=0); f=np.fft.rfftfreq(2**21,1/SR); g=np.zeros(len(f))
    for c,a in fs: g-=a*np.exp(-.5*(np.log2(np.maximum(f,1)/c)/wd)**4)
    return np.fft.irfft(X*(10**(g/20))[:,None],2**21,axis=0)[:n]
y=notch(x,[(108.3,14),(216,14),(431,9),(648,8)]); t=u; r=np.clip((t-2.6)/.4,0,1)*np.clip((d-.0-t)/.3+1,0,1); r=(.5-.5*np.cos(np.pi*np.clip((t-2.6)/.4,0,1)))[:,None]; z=x*(1-r)+y*r   # notches fade in 2.6-3.0 s into the shot, before the slow part under the title
save("ep04_bootaud.mp4",z,"-c:a","alac"); print("boot",d,"rms title part",db(x[S(4.2):S(6.8)]),db(z[S(4.2):S(6.8)]))
# the last ride: the whistle's side signal turned down above 700 Hz so it keeps its level in mono
m=Q.dec(Q.audio_file("cues/n_ep10_ride")); M=m.mean(1); D=(m[:,0]-m[:,1])/2; hi=sosfilt(butter(2,700,"high",fs=SR),D); lo=D-hi; D=lo+hi*10**(-6/20); Mh=sosfilt(butter(2,700,"high",fs=SR),M); M=M+Mh*(10**(1/20)-1); o=np.stack([M+D,M-D],1); print("ride peak",np.abs(o).max()); o/=max(1,np.abs(o).max()/.97); save("ep10_ride_mono.wav",o,"-c:a","pcm_s24le")
for a,b in((4.3,8),(8.2,12.8),(13,16)):
    for q,n in((m,"old"),(o,"new")): v=sosfilt(butter(4,[900,2500],"band",fs=SR),q[S(a):S(b)],0); print(a,n,"level",db(v).round(1),"mono loss",(db(v.mean(1))-db(v)).round(1))
# Ep 7: the wrist. The slap squeezed so it is loud by body, not by one needle peak; rumble below 90 Hz out
w=Q.dec(Q.audio_file("sfx/wrist_slap_grip.wav")); print("slap",len(w)/SR,"peak",np.abs(w).max(),"peak at",np.abs(w).max(1).argmax()/SR)
v=sosfilt(butter(3,90,"high",fs=SR),w,0); v/=np.abs(v).max(); v=eq(v,[(20,0),(300,0),(900,5),(2500,6),(6000,2),(20000,0)]); v/=np.abs(v).max(); v=np.tanh(5*v)/np.tanh(5); v=v[:S(1.6)]; v[-S(.4):]*=np.linspace(1,0,S(.4))[:,None]
env=np.abs(w).max(1); print("tail level before peak",db(v[:S(.02)]),"after .5 s",db(v[S(.5):S(.7)])); save("ep07_wrist.wav",v.astype(np.float32)*.95)
# Ep 8 fall, Ep 10 landing: same squeeze, a little gentler
def squeeze(f,out,drive,cut=45,n=1.8):
    v=Q.dec(Q.audio_file(f)); v=sosfilt(butter(3,cut,"high",fs=SR),v,0); v/=np.abs(v).max(); v=eq(v,[(20,0),(120,-2),(250,1),(700,4),(2500,3),(6000,0),(20000,-3)]); v/=np.abs(v).max(); v=np.tanh(drive*v)/np.tanh(drive); v=v[:S(n)].copy(); m=min(S(.5),len(v)//2); v[-m:]*=np.linspace(1,0,m)[:,None]
    print(out,"attack at",(np.abs(v).max(1)>.5).argmax()/SR,"rms of first .2 s after it",db(v[(np.abs(v).max(1)>.5).argmax():][:S(.2)])); save(out,v*.95)
squeeze("sfx/body_slam_earth_2.wav","ep08_fall.wav",3.5); squeeze("edl/ep10_land.wav","ep10_land2.wav",3)
# Ep 7 wrist, second build: the slap plus a short driven drum under it, so the hit has 0.3 s of body
b=Q.dec(Q.audio_file("sfx/drum_low.wav")); i=(np.abs(b).max(1)>.3*np.abs(b).max()).argmax(); b=b[max(0,i-S(.004)):][:S(.7)].copy(); b/=np.abs(b).max(); b=np.tanh(4*b+.4)-np.tanh(.4); b=sosfilt(butter(3,[80,900],"band",fs=SR),b,0); b*=np.exp(-np.arange(len(b))/SR/.22)[:,None]; b/=np.abs(b).max()
v=v0=Q.dec(W+"/edl/ep07_wrist.wav"); j=(np.abs(v).max(1)>.5).argmax(); o=np.zeros((S(1.0),2),np.float32); m=min(len(v),len(o)); o[:m]+=v[:m]*.75; p=max(0,j-S(.002)); o[p:p+len(b)]+=b*.8; o=np.tanh(1.6*o)/np.tanh(1.6); o/=np.abs(o).max(); print("wrist2 attack",j/SR,"rms .2 s",db(o[j:j+S(.2)]),"above 200:",db(sosfilt(butter(4,200,"high",fs=SR),o,0)[j:j+S(.2)])); save("ep07_wrist2.wav",o*.95)
