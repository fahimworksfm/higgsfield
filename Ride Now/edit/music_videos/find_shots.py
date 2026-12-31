import json,os,glob,subprocess,sys,numpy as np,concurrent.futures as cf
from PIL import Image,ImageDraw
V=json.load(open("mv/all.json"));loc={}
for f in glob.glob("**/*.mp4",recursive=True):
    b=os.path.basename(f)
    if len(b)==12:loc.setdefault(b[:8],f)
W,H=256,144
def go(a):
    i,o=a;k=o['id'][:8];out=f"mv/db/{k}.json"
    if os.path.exists(out):return
    src=loc.get(k) or o['result_url']
    try:
        r=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",src,"-vf",f"fps=24,scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True,timeout=240).stdout
        F=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
        G=F[:,::4,::4].astype(np.int16);d=np.abs(np.diff(G,axis=0)).mean((1,2,3))
        hi=np.stack([np.histogram(g.reshape(-1,3)@np.array([64,8,1])//32,bins=64,range=(0,600))[0] for g in G]).astype(float);hd=np.abs(np.diff(hi,axis=0)).sum(1)/hi[0].sum()
        c=[0]
        for j in range(len(d)):
            m=np.median(d[max(0,j-8):j+9])
            if d[j]>max(9,3.2*m) and hd[j]>.25 and j+1-c[-1]>6:c.append(j+1)
        c.append(len(F));S=[]
        for a0,b0 in zip(c[:-1],c[1:]):
            S.append(dict(a=round(a0/24,3),b=round(b0/24,3),mot=round(float(d[a0:b0-1].mean()) if b0-a0>1 else 0,2),lum=round(float(G[a0:b0].mean()),1)))
        fr=[F[min(len(F)-1,int((s['a']*.45+s['b']*.55)*24))] for s in S]
        n=len(fr)
        if n<4:   # long takes: show several moments
            fr=[];lab=[]
            for q,s in enumerate(S):
                m=max(1,int((s['b']-s['a'])/4))
                for u in range(m):
                    t=s['a']+(u+.5)*(s['b']-s['a'])/m;fr.append(F[min(len(F)-1,int(t*24))]);lab.append(f"{q}@{t:.0f}")
        else:lab=[f"{q}:{s['b']-s['a']:.1f}s" for q,s in enumerate(S)]
        fr=fr[:16];im=Image.new("RGB",(W*8,14+H*((len(fr)+7)//8)))
        D=ImageDraw.Draw(im);D.text((3,1),f"#{i} {k} {o['params'].get('width')}x{o['params'].get('height')} {len(F)/24:.0f}s",fill="yellow")
        for q,x in enumerate(fr):
            im.paste(Image.fromarray(x),((q%8)*W,14+(q//8)*H));D.text(((q%8)*W+3,16+(q//8)*H),lab[q],fill="yellow")
        im.save(f"mv/sheets/{i:03d}_{k}.jpg",quality=80);json.dump(dict(i=i,k=k,dur=len(F)/24,S=S),open(out,"w"))
    except Exception as e:print(i,k,repr(e)[:150],flush=True)
if __name__=="__main__":
    with cf.ProcessPoolExecutor(4) as p:list(p.map(go,list(enumerate(V))))
    print("DONE",flush=True)
