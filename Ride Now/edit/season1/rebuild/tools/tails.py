import json,subprocess,numpy as np,wave,os
SR=48000;rng=np.random.default_rng(3);S=lambda t:int(round(t*SR))
def rd(f):
    f=next(p for p in(f,f+".wav",f+".mp3",f+".mkv") if os.path.isfile(p))
    return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def wr(f,x):
    m=np.abs(x).max(); x=x/m*.95 if m>.95 else x
    w=wave.open(f,"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype("<i2").tobytes());w.close()
def rev(x,sec,wet):
    n=S(sec);t=np.arange(n)/SR;ir=rng.normal(size=(n,2))
    F=np.fft.rfft(ir,axis=0);f=np.fft.rfftfreq(n,1/SR)[:,None];F*=(f>150)/(1+(f/3500)**2);ir=np.fft.irfft(F,n,axis=0)*np.exp(-6.9*t/sec)[:,None]*np.minimum(1,t/.012)[:,None]
    ir/=np.sqrt((ir**2).sum(0));N=len(x)+n;M=1<<(N-1).bit_length()
    return np.fft.irfft(np.fft.rfft(x,M,axis=0)*np.fft.rfft(ir,M,axis=0),M,axis=0)[:N]*10**(wet/20)
def lv(x): 
    m=x;r=[10*np.log10((m[z:z+4800]**2).mean()+1e-12) for z in range(0,len(m)-4800,4800)];return np.percentile(r,80)
def times(e):
    t=0;o={}
    for s in e["shots"]: o[s["name"]]=t; t+=s["_n"]/24
    return o
def load(n):
    e=json.load(open(f"edl/ep{n}.json"));o={}
    for l in subprocess.run(["python3","/home/user/higgsfield/Ride Now/edit/season.py",".",n,"time"],capture_output=True,text=True).stdout.splitlines():
        p=l.split();o[p[2]]=(float(p[0]),float(p[1]))
    return e,o
def ends(o,m): return o[m["from"]][0]+m.get("offset",0), sum(o[m["to"]])+m.get("end_offset",0)
def tail(n,key,sec,wet,env=None):
    e,o=load(n);m=next(m for m in e["music"] if key in m["file"]);a,b=ends(o,m);raw=rd(m["file"]);x=raw[:S(b-a)].copy()
    if env: 
        t=np.arange(len(x))/SR+a;x*=(10**(np.interp(t,[p[0] for p in env],[p[1] for p in env])/20))[:,None]
    k=S(.012);x[-k:]*=np.linspace(1,0,k)[:,None];y=rev(x,sec,wet);y[:len(x)]=x+y[:len(x)]*.35 if False else x+y[:len(x)]*np.concatenate([np.zeros(max(0,len(x)-S(.4))),np.linspace(0,1,min(len(x),S(.4)))])[:,None]
    f=S(.05);y[-f:]*=np.linspace(1,0,f)[:,None];out=f"cues/{os.path.basename(m['file'])}_t";d=lv(raw);wr(out+".wav",y);d2=lv(rd(out))
    m["file"]=out;m["end_offset"]=m.get("end_offset",0)+sec;m["db"]=round(m["db"]+(d2-d if not env else d2-d),2);json.dump(e,open(f"edl/ep{n}.json","w"),indent=1,ensure_ascii=False);print(n,m)
if __name__=="__main__":
    tail("06","ep06_ride",.9,-7);tail("08","ep08_slam",.8,-8)
    tail("05","ep05_home",1.6,-7,[(98.6,0),(99.2,-2.5),(102.3,-2.5),(103,0)])
    tail("10","ep10_ride_mono",.3,-14,[(198.6,0),(200,2.5),(212,2.5)])
    x=rd("sfx/whistle_two_far.wav");y=rev(x,1.8,-6);y[:len(x)]+=x;wr("sfx/whistle_two_far_rev.wav",y)
    e=json.load(open("edl/ep10.json"))
    for q in e["fx"]:
        if q["shot"]=="b4": q["file"]="sfx/whistle_two_far_rev.wav"
    for s in e["shots"]:
        if s["name"]=="five": s["gain"]=-3
    json.dump(e,open("edl/ep10.json","w"),indent=1,ensure_ascii=False)
    e=json.load(open("edl/ep04.json"));m=e["music"][1];m["file"]="cues/n_ep04_title2";m["end_offset"]=0.05;m["fout"]=.35;json.dump(e,open("edl/ep04.json","w"),indent=1,ensure_ascii=False)
