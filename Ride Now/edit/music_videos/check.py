import sys,subprocess,re,numpy as np,cv2
n=sys.argv[1];MODE=sys.argv[2];src=f"out/mv{n}.mp4";sys.argv=["mv.py",n,"none"]
import importlib
m=importlib.import_module("mv")if False else None
code=open("mv.py").read().split('if __name__=="__main__":')[0];g={};exec(code,g);L=g['L'];NF=g['NF'];B=g['B'];ph=g['D']['ph']
if MODE=="data":
    print(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size,bit_rate:stream=codec_name,width,height,nb_frames,duration","-of","compact",src],capture_output=True,text=True).stdout)
    r=subprocess.run(["ffmpeg","-v","info","-i",src,"-an","-filter_complex","[0:v]scale=320:180,split[a][b];[a]blackdetect=d=0.25:pix_th=0.06[a1];[b]freezedetect=n=0.0008:d=0.7[b1]","-map","[a1]","-f","null","-","-map","[b1]","-f","null","-"],capture_output=True,text=True).stderr
    print("detector tail:",r[-160:].strip().splitlines()[-1]);print("\n".join(l.split("] ")[-1] for l in r.splitlines() if re.search("black_start|freeze_(start|dur)",l)))
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-vf","scale=160:90,format=gray","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(-1,90,160).astype(np.float32)[:,12:78]
    print("frames",len(x),"expected",NF);d=np.r_[0,np.abs(np.diff(x,axis=0)).mean((1,2))]
    bad=[];hard=0
    for o in L[1:]:
        if o['df']:continue
        hard+=1;f=o['f0'];w=d[max(0,f-4):f+5];p=int(np.argmax(w))-4
        if p:bad.append((f"{o['c']}.{o['s']}",o['b'],p,round(float(d[f]),1)))
        t=f/24;assert abs(t-(o['b']+ph)*B)<.022
    print("hard cuts",hard,"not strongest on planned frame:",bad)
    pl={o['f0']+j for o in L for j in range(-1,o['df']+2)}
    med=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
    print("cuts inside a shot:",[(round(i/24,2),next(f"{o['c']}.{o['s']}" for o in L if o['f0']<=i<o['f1']),round(float(d[i]),1)) for i in range(2,len(d)-2) if i not in pl and d[i]>max(2.5,.16*float(x[i].mean())) and d[i]>3*med[i]+1])
    print("darkest shots",sorted((round(float(x[o['f0']+3:o['f1']-3].mean()),1),f"{o['c']}.{o['s']}",o['b']) for o in L)[:6])
else:
    I=[]
    for o in L:
        for q in (.12,.88):
            I.append((o['f0']+(o['f1']-o['f0'])*q)/24)
    import concurrent.futures as cf
    def fr(t):
        b=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",src,"-frames:v","1","-vf","scale=260:-2","-f","image2pipe","-c:v","bmp","-"],capture_output=True).stdout;return cv2.imdecode(np.frombuffer(b,np.uint8),1)
    with cf.ThreadPoolExecutor(4) as P:K=list(P.map(fr,I))
    while len(K)%8:K.append(np.zeros_like(K[0]))
    cv2.imwrite(f"qc{n}.jpg",np.vstack([np.hstack(K[k:k+8]) for k in range(0,len(K),8)]),[1,82])
