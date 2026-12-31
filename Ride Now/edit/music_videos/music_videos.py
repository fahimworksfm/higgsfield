"""python3 mv.py N check | python3 mv.py N render   -> four Ride Now music videos cut on the beat"""
import sys,os,subprocess,json,numpy as np,cv2
from eng import *
from multiprocessing import Pool
FN="/home/user/higgsfield/Ride Now/edit/fonts/"
ED={}
# beats clip.shot flags:  sN speed  oN offset-in-shot  dN dissolve-in beats  h hit  r reverse  f flip  m mirror  k kaleidoscope  xC.S double exposure  yN crop
ED[1]=dict(bpm=65.45,ph=.2,title=("DIG HER DEEP","the work song"),pulse=(36,160),e="""
4 267.0;4 216.4 d1;4 194.4 d1;4 195.6 d1
4 132.3 d.5;2 216.1 o0 h;2 216.1 o3.7;2 197.3;2 71.2;4 194.0;2 194.1;2 267.1
2 216.0 h;2 267.2;2 194.3 h;2 195.0;2 195.1 h;2 194.6;2 197.1 h;2 194.2;2 197.5 h;2 195.3;2 194.5 h;2 267.5
2 222.0;2 222.1;2 135.2;2 135.4;2 201.1;2 180.4;2 43.3;2 177.3;2 175.5;2 60.1
2 171.0 g1.4 h;2 171.5 g1.25;2 77.1 h;2 77.2;2 71.1 h;2 176.1;2 176.4 h;2 170.5
2 122.2 h;2 123.3;2 214.0 h;2 214.1;2 126.0 h;2 127.2;2 123.1 h;2 49.1
4 231.0 g1.3 d.5;2 265.3;2 177.2;2 147.3;2 42.0;2 183.0 g1.3;2 61.0
4 264.5 d.5;2 137.4;2 191.0;2 157.4 g1.6;2 268.5;2 200.3;2 125.0
2 277.0 h;4 277.2;2 121.2 h;4 200.5 y1;4 132.2 d.5
E 277.3 d1""")
ED[2]=dict(bpm=70,ph=.45,title=("DIG HER DEEP","the outlaw ballad"),pulse=(24,108),e="""
4 43.0 w;4 156.4 w d1
4 184.0 w;4 155.0 w;4 147.0 g1.45 w;2 156.1;2 155.2
2 179.0 h;2 271.0;2 179.1 h;2 266.5;2 179.5 h;2 179.4;2 174.0 h;2 179.6
4 134.1;2 134.3 w;2 134.4 w;4 156.0 w;2 156.3 w;2 169.0 w
2 169.6 w;2 171.2 w;2 171.3 g1.35 w h;2 170.0;4 202.0 g1.5 w;2 173.1 w;2 171.6 w
2 186.0 h;2 186.1;2 187.0 h;2 187.1;2 212.5 h;2 128.0;4 282.0 h;4 282.6 h
2 176.2 h;2 176.3;4 176.5;2 174.3;2 174.4;2 266.4 h;2 201.3
4 201.4 d1;4 182.0 d1;4 182.1;4 209.0 d1;4 209.2 g1.4 d1;4 175.5 d1
4 182.3 g1.5 d1;4 182.4 g1.4;4 182.6 g2.1;4 271.2;4 184.2 w;4 160.0 g1.45 w
4 118.0 d.5;4 249.5 d1;4 185.4 d.5;4 284.8 d1
E 227.6 g1.4 w d1""")
ED[3]=dict(bpm=76.05,ph=.12,title=("DIG HER DEEP","the dark banjo"),pulse=(44,188),e="""
8 80.0
4 133.3 d1;4 133.4 d1;4 136.6 d1
4 61.0;4 135.0 g1.4;4 136.3;4 136.4;2 134.2;2 44.4;4 125.1 x136.2
2 73.0 g1.3 h;2 89.0;2 123.3 h;2 274.3;2 126.4 h;2 65.1;2 282.6 h;2 282.4;2 78.1 h g1.3;2 122.5 o0;2 214.2 h;2 214.3;2 222.2 h;2 222.3;2 222.4 h;2 222.5
4 126.5 h m;4 127.4 h x139.1;4 137.6 h x123.4;4 122.4 h
2 148.0 h;2 148.1;2 148.4 h;2 147.1 g1.6;2 147.5 h;2 157.3 g1.6;2 157.2 h g1.5;2 147.6
2 124.1 h;2 133.0;2 268.4 h;2 146.4;2 125.2 h;2 131.5;2 185.3 h;2 191.6
4 137.0 x139.1 d.5;4 265.1;4 265.4;4 138.3 g1.3
2 286.0 h;2 286.1;2 286.2 h;2 286.4;2 290.1 h;2 290.2;2 290.3 h;2 288.0
1 214.1 r h;1 123.3;1 222.0 h;1 49.1;1 274.3 o5 h;1 290.0;1 282.0 h;1 126.0;1 194.0 h;1 51.4;1 122.2 h;1 49.0 o6;1 267.1 h;1 194.5;1 71.2 h;1 127.2
4 81.0 g1.5 h;4 274.1;4 118.1;4 119.1
8 120.0 d1
E 130.5 d1""")
ED[4]=dict(bpm=66,ph=.9,title=("নদীর ওই পাশে","ACROSS THE RIVER"),pulse=None,e="""
8 139.0
4 72.1 d1;4 214.3 d1;4 182.2 d1;4 53.2 d1
4 136.0 d1;4 136.1 d1;4 138.0 d1;4 139.1 d1
4 137.6 d1;4 133.4 d1
4 135.0 d1;4 42.0 d1;4 265.0 d1;4 265.2 d.5
4 290.4 d1;4 264.0 d1;4 137.1 d1 x139.1;4 137.4 d1
4 140.0 d1
4 209.0 d1;4 138.1 g1.6 d1;4 43.1 d1;4 139.5 d1
4 57.0 d1
4 139.2 d1;4 139.3 d1;4 138.6 d1;4 287.6 d1
4 286.0 d1;4 290.0 d.5
4 287.0 d1;4 289.1 d.5;4 289.2 d1;4 289.3 d.5
4 289.4 d1;4 137.3 d1;4 137.2 d1
E 139.4 d1.5""")
SUB=[(8,"পথের কোনো নাম নাই","This road has no name"),(11.7,"ধুলায় ঢাকা দিন","The days lie under dust"),(15.3,"ঘরের মাটি হাতে নিয়া","With the soil of home in my hand"),(19,"বইয়া বেড়াই ঋণ","I carry what I owe"),
(23.5,"যাই রে যাই, দূরে যাই","I go, I go, far away"),(27.1,"আলো নিভে আসে","The light is going out"),(30.8,"কে যেন আজও ডাকে আমায়","Someone is calling me still"),(34.4,"নদীর ওই পাশে","From across the river"),
(44.4,"কুয়ার তলে চাঁদ ডুবেছে","The moon has drowned in the well"),(48.1,"নিভে গেছে বাতি","The lamp has gone out"),(51.7,"কত নামে ডাকলাম তারে","By so many names I called"),(55.2,"সাড়া দেয় না রাতি","The night gives no answer"),
(59.9,"যাই রে যাই, দূরে যাই","I go, I go, far away"),(63.5,"আলো নিভে আসে","The light is going out"),(67.2,"কে যেন আজও ডাকে আমায়","Someone is calling me still"),(70.8,"নদীর ওই পাশে","From across the river"),
(77.1,"কবর খুঁড়ি, নাম লিখি না","I dig a grave and write no name"),(80.4,"মাটি জানে সব","The earth knows everything"),(84.4,"নদী আমার সবই নিল","The river took all I had"),(88,"রাইখা গেল রব","And left me only its cry"),
(95.3,"আমার লাইগা কাইন্দো না মা","Do not weep for me, Ma"),(98.9,"দুয়ার রাইখো খোলা","Only leave the door open"),(102.6,"ফিরি যদি গায়ে থাকবে","If I come home, I will be wearing"),(106.2,"কাফন-রঙা ধুলা","Dust the colour of a shroud"),
(118,"যাই রে যাই, দূরে যাই","I go, I go, far away"),(121.7,"আলো নিভে আসে","The light is going out"),(125.3,"কে যেন আজও ডাকে আমায়","Someone is calling me still"),(128.9,"নদীর ওই পাশে","From across the river")]
BN=ROOT+"mv/font/bn400.ttf"
n=int(sys.argv[1]);D=ED[n];B=60/D['bpm'];AUD=ROOT+f"mv/a/s{n}.mp3"
T=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",AUD],capture_output=True,text=True).stdout);NF=int(T*FPS)
ALLOW=set(json.load(open(ROOT+'mv/allow0.json')))-{26,181,199,203,206,211,213,215,217,218,220,221,224,226,228,229,230,241,242,243,244,245,256,258,259,262,270,272,276,279,280,281,283,285}
def parse():
    L=[];b=0
    for tk in D['e'].replace("\n",";").split(";"):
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
        o['f0']=0 if i==0 else round((o['b']+D['ph'])*B*FPS)
    for i,o in enumerate(L):
        o['f1']=L[i+1]['f0'] if i+1<len(L) else NF
        o['df']=round(o['d']*B*FPS);o['tail']=round(L[i+1]['d']*B*FPS) if i+1<len(L) else 0
        a,z=shot(o['c'],o['s']);a+=.1 if o['s'] else .05;z-=.12;need=(o['f1']-o['f0']+o['tail']+2)/FPS;L_=z-a
        sp=o['sp'] or min(1,L_/need);o['sp']=sp;sl=max(0,L_-need*sp);o['a']=a+(o['off'] if o['off'] is not None else sl*.4);o['sl']=sl
    return L
L=parse()
C1=dict(b=curve([(0,2),(60,44),(128,112),(200,184),(255,232)]),g=curve([(0,2),(60,50),(128,126),(200,204),(255,248)]),r=curve([(0,4),(60,56),(128,140),(200,220),(255,255)]))
CB=curve([(0,0),(40,20),(110,104),(180,204),(255,255)])
C3=dict(b=curve([(0,12),(60,64),(128,136),(200,208),(255,246)]),g=curve([(0,4),(60,54),(128,128),(200,206),(255,250)]),r=curve([(0,0),(60,46),(128,122),(200,206),(255,252)]))
def ch(x,c):return cv2.merge([cv2.LUT(x[...,0],c['b']),cv2.LUT(x[...,1],c['g']),cv2.LUT(x[...,2],c['r'])])
def sat(x,s):
    y=luma(x)[...,None].astype(np.float32);return np.clip(y+(x-y)*s,0,255).astype(np.uint8)
def grade(x,o,t):
    x0=x
    if o.get('g'):x=cv2.LUT(x,np.clip(255*(np.arange(256)/255)**(1/o['g']),0,255).astype(np.uint8))
    if n==1:return ch(sat(x,.78),C1)
    if n==2:
        w=o.get('w');q=cv2.cvtColor(x0,cv2.COLOR_BGR2HSV);h=q[...,0].astype(np.float32);s=q[...,1].astype(np.float32);v=q[...,2].astype(np.float32)
        hh=np.where(h>90,h-180,h);m=np.clip(1-np.abs(hh-11)/14,0,1)*2
        m=np.clip(m,0,1)*np.clip((s-(70 if w else 165))/45,0,1)*np.clip((v-(185 if w else 165))/50,0,1);m=cv2.resize(m,(W//4,BH//4),interpolation=cv2.INTER_AREA);v4=cv2.resize(v,(W//4,BH//4),interpolation=cv2.INTER_AREA);m=np.maximum(m,np.clip(cv2.GaussianBlur(m,(0,0),16)*5,0,1)*np.clip((v4-205)/40,0,1));m=cv2.GaussianBlur(m,(0,0),2.2);m=cv2.resize(m,(W,BH))[...,None]
        g=cv2.LUT(luma(x),CB);g=cv2.merge([g,g,g]).astype(np.float32)
        return np.clip(g*(1-m)+x0*([.42,.86,1.12] if w else [.7,.98,1.12])*m,0,255).astype(np.uint8)
    if n==3:return ch(sat(x,.5),C3)
    # song 4: faded brown at first, colour returns by the end
    k=.25+.6*np.clip(t/T,0,1);y=luma(x).astype(np.float32);sp=np.stack([y*.80,y*.95,y*1.06],-1)
    z=sp*(1-k)+x*k;return np.clip(z*.93+6,0,255).astype(np.uint8)
def fx(x,o,j,N,F):
    z=1.01+.035*j/max(N,1)
    if 'h' in o['fl'] and n!=4:z+=.07*np.exp(-j/3.0)
    if D['pulse']:
        k=((F/FPS)/B-D['ph'])
        if D['pulse'][0]<=k<D['pulse'][1]:z+=.012*np.exp(-(k%2)*B*FPS/4)
    x=zoom(x,z)
    if 'm' in o['fl']:x=mirror(x)
    if 'k' in o['fl']:x=kaleido(x,rot=.25*j/FPS)
    return x
def frames(o,extra=0,only=None):
    N=o['f1']-o['f0'];tot=N+extra
    F=load(o['c'],o['a'],tot,sp=o['sp'],cy=o['y'],rev='r' in o['fl'],flip='f' in o['fl'])
    if o['x']:
        a,z=shot(*o['x']);G=load(o['x'][0],a+.1,tot,sp=min(1,(z-a-.2)/(tot/FPS+.1)))
        F=[screen(cv2.convertScaleAbs(f,alpha=.85),g,.55) for f,g in zip(F,G)]
    return F
def ttl():
    if n==4:a=textimg([D['title'][0]],92,BN,y=165);b=textimg([D['title'][1]],26,FN+"PlayfairDisplay.ttf",y=305,track=14)
    else:a=textimg([D['title'][0]],84,FN+"PlayfairDisplay.ttf",y=(735 if n==1 else 455),track=26);b=textimg([D['title'][1]],34,FN+"PlayfairDisplay-Italic.ttf",y=(862 if n==1 else 590),track=3)
    al=np.maximum(a[1],b[1]);c=np.full_like(a[0],(214,232,240));return c,al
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
            x=finish(grade(x,o,t),f,grain=7 if n==2 else 5)
            fade=min(1,t/1.2)*float(np.clip((T-3.9-t)/1.8,0,1))
            if fade<1:x=(x*fade).astype(np.uint8)
            c=np.zeros((H,W,3),np.uint8);c[Y0:Y0+BH]=x
            u=ramp(t,1.6,min(6.6,8*B),.9)
            if u:c=over(c,TT,u)
            u=float(np.clip((t-(T-3.7))/.9,0,1)*np.clip((T-.15-t)/.7,0,1))
            if u:c=over(c,EE,u)
            if n==4:
                for si,(s,b,e) in enumerate(SUB):
                    z=min(s+4.3,SUB[si+1][0]-.05 if si+1<len(SUB) else 999);u=ramp(t,s-.1,z,.3)
                    if u:
                        if si not in cache:
                            A=textimg([b.replace(",","").replace("-"," ")],35,BN,y=950);E=textimg([e],34,FN+"PlayfairDisplay-Italic.ttf",y=1008);al=np.maximum(A[1]*.72,E[1]);cache[si]=(np.full_like(A[0],(214,232,240)),al)
                        c=over(c,cache[si],u)
            p.stdin.write(c.tobytes())
        prev=(o,N,F[N:]) if o['tail'] else None;F=None
        print(n,"shot",i,"done",flush=True)
    p.stdin.close();p.wait();return out
if __name__=="__main__":
    if sys.argv[2]=="check":
        print(f"T {T:.2f} beats {T/B:.1f} cuts {len(L)} last starts beat {L[-1]['b']}")
        for i,o in enumerate(L):
            if o['sp']<.85 or o['f1']<=o['f0']:print(f"  {o['c']}.{o['s']} beat {o['b']} len {(o['f1']-o['f0'])/FPS:.1f}s speed {o['sp']:.2f}")
        ds=[(o['c'],o['s']) for o in L];print("  repeats",{d for d in ds if ds.count(d)>1})
    elif sys.argv[2]=="still":
        from multiprocessing.pool import ThreadPool
        def g(i):
            o=dict(L[i]);N=o['f1']-o['f0'];h=N//2;t=(o['f0']+h)/FPS;a=o['a']+h/FPS*o['sp']
            x=load(o['c'],a,1,cy=o['y'])[0]
            if o['x']:x=screen(cv2.convertScaleAbs(x,alpha=.85),load(o['x'][0],shot(*o['x'])[0]+1,1)[0],.55)
            x=cv2.resize(finish(grade(fx(x,o,h,N,o['f0']+h),o,t),h),(300,126),interpolation=cv2.INTER_AREA)
            cv2.putText(x,f"{o['c']}.{o['s']} b{o['b']:.0f}",(3,11),0,.38,(0,255,255),1);return x
        with ThreadPool(5) as P:I=P.map(g,range(len(L)))
        while len(I)%7:I.append(np.zeros((126,300,3),np.uint8))
        cv2.imwrite(ROOT+f"mv/st{n}.jpg",np.vstack([np.hstack(I[k:k+7]) for k in range(0,len(I),7)]))
    else:
        os.makedirs(ROOT+"mv/out",exist_ok=True);J=int(sys.argv[3]) if len(sys.argv)>3 else 4;cuts=[NF*k/J for k in range(J+1)]
        G=[[i for i,o in enumerate(L) if cuts[k]<=o['f0']<cuts[k+1]] for k in range(J)]
        with Pool(J) as P:R=P.map(work,list(enumerate(G)),1)
        open(ROOT+f"mv/out/l{n}.txt","w").write("".join(f"file '{r}'\n" for r in R))
        subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",ROOT+f"mv/out/l{n}.txt","-i",AUD,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","320k","-movflags","+faststart",ROOT+f"mv/out/mv{n}.mp4"],check=True)
        for r in R:os.remove(r)
        print("FINISHED",n)
