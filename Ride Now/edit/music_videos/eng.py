"""Music-video engine: reads an EDL counted in beats, cuts on the grid, grades, and writes H.264 with the song."""
import subprocess,json,glob,os,sys,numpy as np,cv2
cv2.setNumThreads(1)
FPS=24;W,H=1920,1080;BH=804;Y0=(H-BH)//2
ROOT="/tmp/claude-0/s/715059960935/scratchpad/"
V=json.load(open(ROOT+"mv/all.json"));LOC={}
for f in glob.glob(ROOT+"**/*.mp4",recursive=True):
    b=os.path.basename(f)
    if len(b)==12:LOC.setdefault(b[:8],f)
def src(i):return LOC.get(V[i]['id'][:8]) or V[i]['result_url']
def shot(i,q):   # shot q of clip i -> start,end
    S=json.load(open(ROOT+f"mv/db/{V[i]['id'][:8]}.json"))['S'][q];return S['a'],S['b']
def load(i,s,n,sp=1.0,w=W,h=BH,cy=.5,cx=.5,rev=False,flip=False):
    need=int(np.ceil(n*sp))+2
    vf=f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}:(iw-{w})*{cx}:(ih-{h})*{cy}"
    for _ in range(3):
        r=subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","2","-ss",f"{s:.3f}","-i",src(i),"-t",f"{need/FPS+.1:.3f}","-vf",vf,"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
        F=np.frombuffer(r,np.uint8).reshape(-1,h,w,3)
        if len(F):break
    if not len(F):raise SystemExit(f"no frames from clip {i} at {s}")
    if len(F)<need-3:print(f"  short: clip {i} at {s:.2f} has {len(F)} of {need}",flush=True)
    o=[]
    for k in range(n):
        p=min(k*sp,len(F)-1);a=int(p);f=p-a
        x=F[a] if f<.08 or a+1>=len(F) else cv2.addWeighted(F[a],1-f,F[a+1],f,0)
        o.append(x)
    if rev:o=o[::-1]
    if flip:o=[cv2.flip(x,1) for x in o]
    return o
def zoom(x,z,dx=0,dy=0):
    if abs(z-1)<1e-4 and not dx and not dy:return x
    h,w=x.shape[:2];M=np.float32([[z,0,(1-z)*w/2+dx],[0,z,(1-z)*h/2+dy]]);return cv2.warpAffine(x,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_g=np.random.default_rng(5);GR=[cv2.resize(_g.normal(0,1,(BH//2,W//2)).astype(np.float32),(W,BH)) for _ in range(8)]
yy,xx=np.mgrid[0:BH,0:W];VG=1-.42*np.clip((((xx/W-.5)/.62)**2+((yy/BH-.5)/.72)**2),0,1.3)**1.4;VG=VG.astype(np.float32)[...,None]
def curve(c):return np.clip(np.interp(np.arange(256),[p[0] for p in c],[p[1] for p in c]),0,255).astype(np.uint8)
def luma(x):return cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
def finish(x,k,grain=5,vig=1):
    y=x.astype(np.float32)
    if vig:y*=VG
    if grain:y+=(GR[k%8]*grain)[...,None]
    return np.clip(y,0,255).astype(np.uint8)
def mirror(x):
    w=x.shape[1]//2;return np.concatenate([x[:,:w],x[:,:w][:,::-1]],1)
def kaleido(x,rot=0,n=6):
    h,w=x.shape[:2];X=(xx-W/2).astype(np.float32);Y=(yy-BH/2).astype(np.float32);r=np.hypot(X,Y);a=np.arctan2(Y,X)+rot;s=2*np.pi/n;a=np.abs((a%s)-s/2)
    return cv2.remap(x,(w/2+r*np.cos(a)*.9).astype(np.float32),(h/2+r*np.sin(a)*.9-h*.12).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def screen(a,b,m=1.0):return 255-((255-a.astype(np.uint16))*(255-(b*m).astype(np.uint16))//255).astype(np.uint8)
from PIL import Image,ImageDraw,ImageFont
def textimg(lines,size,font,color=(255,255,255),w=W,h=H,y=None,sp=1.25,track=0,feat=None):
    im=Image.new("RGBA",(w,h),(0,0,0,0));d=ImageDraw.Draw(im);yy0=y if y is not None else h/2-len(lines)*size*sp/2
    for l in lines:
        f=ImageFont.truetype(font,size)
        if track:
            tw=sum(d.textlength(c,font=f)+track for c in l)-track;xp=(w-tw)/2
            for c in l:d.text((xp,yy0),c,font=f,fill=color+(255,));xp+=d.textlength(c,font=f)+track
        else:d.text(((w-d.textlength(l,font=f))/2,yy0),l,font=f,fill=color+(255,))
        yy0+=size*sp
    a=np.asarray(im).astype(np.float32);return a[...,:3][...,::-1],a[...,3:]/255
def over(x,t,al=1.0):
    c,a=t;a=a*al;return np.clip(x*(1-a)+c*a,0,255).astype(np.uint8)
def writer(out,audio,crf=16):
    return subprocess.Popen(["ffmpeg","-nostdin" if 0 else "-hide_banner","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,"-map","0:v","-map","1:a","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf",str(crf),"-maxrate","24M","-bufsize","40M","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","320k","-movflags","+faststart","-shortest",out],stdin=subprocess.PIPE)
