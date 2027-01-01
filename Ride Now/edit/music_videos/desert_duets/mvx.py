"""python3 mvx.py N check|still|test K|render J   -> music video cut on the song's own bar grid; the director's choices live in ed/N.py"""
import sys,os,subprocess,json,numpy as np,cv2,importlib.util
from eng import *
from multiprocessing import Pool
FN="/home/user/higgsfield/Ride Now/edit/fonts/"
n=int(sys.argv[1]);AUD=ROOT+f"mv/a/s{n}.mp3"
_s=importlib.util.spec_from_file_location("ed",ROOT+f"mv/ed/{n}.py");ED=importlib.util.module_from_spec(_s);_s.loader.exec_module(ED)
T=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",AUD],capture_output=True,text=True).stdout);NF=int(T*FPS)
PB,P0={5:(3,1),6:(4,0),7:(3,0),8:(4,0)}[n]
_g=json.load(open(ROOT+f"mv/a/s{n}_grid.json"))["beats"][P0::PB]
_d0=np.median(np.diff(_g[:8]));_g=[_g[0]-_d0*k for k in range(int(_g[0]/_d0),0,-1)]+_g
def bt(b):   # bar number -> seconds (bar 0 = first downbeat of the song)
    return float(np.interp(b,range(len(_g)),_g)) if b<=len(_g)-1 else _g[-1]+(b-len(_g)+1)*float(np.median(np.diff(_g[-8:])))
ALLOW={c for c,*_ in json.load(open(ROOT+("mv/cat8.json" if n==8 else "mv/cat.json")))}
def parse():
    L=[];b=0
    for tk in ED.E.replace("\n",";").split(";"):
        p=tk.split()
        if not p:continue
        c,s=p[1].split(".");o=dict(c=int(c),s=int(s),fl="",sp=None,off=None,d=0,x=None,y=.4,b=b)
        for f in p[2:]:
            if f[0]in"hrfmk":o['fl']+=f[0]
            elif f[0]=="x":o['x']=tuple(map(int,f[1:].split(".")))
            elif f=='w':o['w']=1
            elif f[0]=='g':o['g']=float(f[1:])
            else:o[{'s':'sp','o':'off','d':'d','y':'y'}[f[0]]]=float(f[1:])
        L.append(o)
        if p[0]!="E":b+=float(p[0])
    for o in L:
        for c in [o['c']]+([o['x'][0]] if o['x'] else []):assert c in ALLOW,('clip not allowed',c)
    for i,o in enumerate(L):
        o['f0']=0 if i==0 else round(bt(o['b'])*FPS)
    for i,o in enumerate(L):
        o['f1']=L[i+1]['f0'] if i+1<len(L) else NF
        bar=lambda q:bt(q['b']+q['d'])-bt(q['b']);o['df']=round(bar(o)*FPS) if o['d'] else 0;o['tail']=round(bar(L[i+1])*FPS) if i+1<len(L) and L[i+1]['d'] else 0
        a,z=shot(o['c'],o['s']);a+=.1 if o['s'] else .05;z-=.12;need=(o['f1']-o['f0']+o['tail']+2)/FPS;L_=z-a
        off=o['off'] or 0;sp=o['sp'] or min(1,(L_-off)/need)
        if not o['sp'] and sp<.8:sp=min(.8,L_/need)
        if off:o['off']=max(0,min(off,L_-need*sp))   # never run past the end of the shot
        o['sp']=sp;sl=max(0,L_-need*sp);o['a']=a+(o['off'] if o['off'] is not None else sl*.4);o['sl']=sl
    return L
L=parse()
def grade(x,o,t):
    if o.get('g'):x=cv2.LUT(x,np.clip(255*(np.arange(256)/255)**(1/o['g']),0,255).astype(np.uint8))
    return ED.grade(x,o,t)
def fx(x,o,j,N,F):
    z=1.01+.035*j/max(N,1)
    if 'h' in o['fl']:z+=getattr(ED,'HIT',.05)*np.exp(-j/3.0)
    x=zoom(x,z)
    if 'm' in o['fl']:x=mirror(x)
    if 'k' in o['fl']:x=kaleido(x,rot=.25*j/FPS)
    if hasattr(ED,'extra'):x=ED.extra(x,o,j,N,F/FPS)   # per-shot effect, runs before the grade
    return x
def frames(o,extra=0,only=None):
    N=o['f1']-o['f0'];tot=N+extra
    F=load(o['c'],o['a'],tot,sp=o['sp'],cy=o['y'],rev='r' in o['fl'],flip='f' in o['fl'])
    if o['x']:
        a,z=shot(*o['x']);G=load(o['x'][0],a+.1,tot,sp=min(1,(z-a-.2)/(tot/FPS+.1)))
        F=[screen(cv2.convertScaleAbs(f,alpha=.85),g,.55) for f,g in zip(F,G)]
    return F
def ttl():
    A=[textimg([tx],sz,FN+f,y=y,track=tr) for tx,sz,f,y,tr in ED.TITLE];al=np.maximum.reduce([a[1] for a in A]);return np.full_like(A[0][0],getattr(ED,'TITLE_BGR',(214,232,240))),al
def end():return textimg(["RIDE NOW"],120,FN+"Rye-Regular.ttf",(240,232,214),y=455,track=8)
def ramp(t,a,b,f=.6):return float(np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1))
def work(a):
    k,ids=a;out=ROOT+f"mv/out/p{n}_{k}.mp4"
    p=subprocess.Popen(["ffmpeg","-hide_banner","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-threads","2","-preset","veryfast","-crf","18","-maxrate","12M","-bufsize","24M","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out],stdin=subprocess.PIPE)
    TT=ttl();EE=end();cache={}
    prev=None
    for i in ids:
        o=L[i];N=o['f1']-o['f0']
        if o['df'] and prev is None and i:
            q=L[i-1];M=q['f1']-q['f0'];P=frames(q,o['df'])[M:];prev=(q,M,P)
        F=frames(o,o['tail'])
        for j in range(N):
            f=o['f0']+j;t=f/FPS;x=fx(F[j],o,j,N,f)
            if j<o['df'] and prev and j<len(prev[2]):
                q,M,P=prev;w=(j+1)/(o['df']+1);w=w*w*(3-2*w);x=cv2.addWeighted(fx(P[j],q,M+j,M,f),1-w,x,w,0)
            x=finish(grade(x,o,t),f,grain=getattr(ED,'GRAIN',5),vig=getattr(ED,'VIG',1))
            fade=min(1,t/getattr(ED,'FADE_IN',1.2))*float(np.clip((T-3.9-t)/1.8,0,1))
            if fade<1:x=(x*fade).astype(np.uint8)
            c=np.zeros((H,W,3),np.uint8);c[Y0:Y0+BH]=x
            u=ramp(t,*getattr(ED,'TITLE_T',(1.6,6.6)),.9)
            if u:c=over(c,TT,u)
            u=float(np.clip((t-(T-3.7))/.9,0,1)*np.clip((T-.15-t)/.7,0,1))
            if u:c=over(c,EE,u)
            if hasattr(ED,'overlay'):c=ED.overlay(c,t)   # drawn on the whole 1920x1080 frame
            p.stdin.write(c.tobytes())
        prev=(o,N,F[N:]) if o['tail'] else None;F=None
        print(n,"shot",i,"done",flush=True)
    p.stdin.close();p.wait();return out
if __name__=="__main__":
    if sys.argv[2]=="check":
        print(f"T {T:.2f} bars {len(_g)} cuts {len(L)} last starts bar {L[-1]['b']}")
        for i,o in enumerate(L):
            if o['sp']<.85 or o['f1']<=o['f0']:print(f"  {o['c']}.{o['s']} bar {o['b']} at {o['f0']/FPS:.1f}s len {(o['f1']-o['f0'])/FPS:.1f}s speed {o['sp']:.2f}")
        ds=[(o['c'],o['s']) for o in L];print("  repeats",{d for d in ds if ds.count(d)>1})
    elif sys.argv[2]=="still":
        from multiprocessing.pool import ThreadPool
        def g(i):
            o=dict(L[i]);N=o['f1']-o['f0'];h=N//2;t=(o['f0']+h)/FPS;a=o['a']+h/FPS*o['sp']
            x=load(o['c'],a,1,cy=o['y'])[0]
            if o['x']:x=screen(cv2.convertScaleAbs(x,alpha=.85),load(o['x'][0],shot(*o['x'])[0]+1,1)[0],.55)
            x=cv2.resize(finish(grade(fx(x,o,h,N,o['f0']+h),o,t),h),(300,126),interpolation=cv2.INTER_AREA)
            cv2.putText(x,f"{i}: {o['c']}.{o['s']} {o['f0']/FPS:.0f}s",(3,11),0,.38,(0,255,255),1);return x
        with ThreadPool(5) as P:I=P.map(g,range(len(L)))
        while len(I)%7:I.append(np.zeros((126,300,3),np.uint8))
        cv2.imwrite(ROOT+f"mv/st{n}.jpg",np.vstack([np.hstack(I[k:k+7]) for k in range(0,len(I),7)]))
        print("stills in",ROOT+f"mv/st{n}.jpg")
    elif sys.argv[2]=="test":   # one full shot as finished frames: test K -> mv/t{n}_K.jpg (6 frames)
        k=int(sys.argv[3]);o=L[k];N=o['f1']-o['f0'];F=frames(o);I=[]
        for j in np.linspace(0,N-1,6).astype(int):
            f=o['f0']+j;c=np.zeros((H,W,3),np.uint8);c[Y0:Y0+BH]=finish(grade(fx(F[j],o,j,N,f),o,f/FPS),f,grain=getattr(ED,'GRAIN',5),vig=getattr(ED,'VIG',1))
            u=ramp(f/FPS,*getattr(ED,'TITLE_T',(1.6,6.6)),.9)
            if u:c=over(c,ttl(),u)
            if hasattr(ED,'overlay'):c=ED.overlay(c,f/FPS)
            I.append(cv2.resize(c,(800,450),interpolation=cv2.INTER_AREA))
        cv2.imwrite(ROOT+f"mv/t{n}_{k}.jpg",np.vstack([np.hstack(I[q:q+2]) for q in(0,2,4)]));print(ROOT+f"mv/t{n}_{k}.jpg")
    else:
        os.makedirs(ROOT+"mv/out",exist_ok=True);J=int(sys.argv[3]) if len(sys.argv)>3 else 4;cuts=[NF*k/J for k in range(J+1)]
        G=[[i for i,o in enumerate(L) if cuts[k]<=o['f0']<cuts[k+1]] for k in range(J)]
        only=[int(v) for v in sys.argv[4].split(",")] if len(sys.argv)>4 else range(J)   # render N J 2,3 = only these parts, then join
        with Pool(min(len(only),4)) as P:P.map(work,[(k,G[k]) for k in only],1)
        R=[ROOT+f"mv/out/p{n}_{k}.mp4" for k in range(J)]
        open(ROOT+f"mv/out/l{n}.txt","w").write("".join(f"file '{r}'\n" for r in R))
        subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",ROOT+f"mv/out/l{n}.txt","-i",AUD,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-movflags","+faststart",ROOT+f"mv/out/mv{n}.mp4"],check=True)
        for r in R:os.remove(r)
        print("FINISHED",n)
