"""1887: the giver's cuff goes near black, the taker's sleeve goes Mizan's pale grey. Shot 100394d7 from IN, tracked; output edl/ep08_1887.mkv"""
import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFilter
IN,N=float(2.65),124; W,H=1920,1080
r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',f'{IN:.4f}','-i','src/100394d7.mp4','-frames:v',str(N),'-vf','scale=1920:1080:flags=lanczos,fps=24,format=yuv444p','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout
v=np.frombuffer(r,np.uint8).reshape(-1,3,H,W); print(v.shape); N=len(v)
ref=int(round((5.375-IN)*24)); Q=4
def small(i): return v[i,:,::Q,::Q].astype(np.float32)          # every 4th pixel
R=small(ref)
def crop(a,x0,y0,x1,y1): return a[:,y0//Q:y1//Q,x0//Q:x1//Q]
def track(box,frames,edge):
    x0,y0,x1,y1=box; T=crop(R,*box); out={ref:(0,0)}
    for seq in frames:
        px,py=0,0
        for i in seq:
            a=small(i); best=None
            for dy in range(py-10,py+11):
                for dx in range(px-16,px+17):
                    X0,Y0=x0//Q+dx,y0//Q+dy; X1,Y1=X0+T.shape[2],Y0+T.shape[1]
                    sx0,sy0,sx1,sy1=max(0,X0),max(0,Y0),min(a.shape[2],X1),min(a.shape[1],Y1)
                    if (sx1-sx0)*(sy1-sy0)<.12*T.shape[1]*T.shape[2]: continue
                    e=np.abs(a[:,sy0:sy1:2,sx0:sx1:2]-T[:,sy0-Y0:sy1-Y0:2,sx0-X0:sx1-X0:2]).mean()
                    if best is None or e<best[0]: best=(e,dx,dy)
            if best is None: break
            _,px,py=best; out[i]=(px*Q,py*Q); 
    return out
fr=[range(ref+1,N),range(ref-1,-1,-1)]
gl=track((1340,376,1640,720),fr,'r'); hd=track((420,400,700,740),fr,'l')
for i in range(0,N,6): print(round(IN+i/24,2),gl.get(i),hd.get(i))
import json; json.dump([{str(k):list(map(int,q)) for k,q in z.items()} for z in(gl,hd)],open('tmp/ed08/track.json','w'))
RP=[(1592,403),(1640,455),(1672,520),(1692,600),(1690,660),(1680,760),(1800,738),(1920,705),(2500,560),(2500,262),(1920,362)]
LP=[(498,424),(528,470),(540,540),(534,640),(504,765),(446,858),(402,886),(300,872),(150,850),(0,815),(-700,700),(-700,270),(0,350),(130,350),(235,386),(400,402)]
PIPE_=subprocess.PIPE
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','yuv444p','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','8','-pix_fmt','yuv444p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','edl/ep08_1887.mkv'],stdin=PIPE_)
enc.stdin.close() if 0 else None
def poly(P,d,f):
    m=Image.new('L',(W+800,H+400),0); ImageDraw.Draw(m).polygon([(x+d[0]+400,y+d[1]+200) for x,y in P],fill=255)
    return np.asarray(m.crop((400,200,400+W,200+H)).filter(ImageFilter.GaussianBlur(f)),np.float32)/255
import io
bl=lambda a,f: np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(f)),np.float32)
for i in range(N):
    y,u,w=(v[i,k].astype(np.float32) for k in range(3)); k=IN+i/24
    if i in gl and gl[i][0]<345 and k>3.45:
        g=34*np.interp(k,[3.9,4.35,4.75,5,6.5,6.8],[1,1,.5,0,0,.6]); m=poly([(x-g,y_) if x<1700 else (x,y_) for x,y_ in RP],gl[i],3); lum=bl(y,4)
        m*=np.clip((172-lum)/20,0,1)                                   # never the white cuff or the glove
        skin=np.clip((bl(w,4)-140)/5,0,1); m*=1-skin
        y=y*(1-m)+(16+(y-16)*.30)*m; u=u*(1-.8*m)+128*.8*m+m*1.0; w=w*(1-.8*m)+128*.8*m
    if i in hd and hd[i][0]>-560 and k>3.7:
        g=np.interp(k,[4.7,5.1,6.2,6.6],[45,8,8,40]); m=poly([(x+g*(x>390),y_) for x,y_ in LP],hd[i],5); cb,cr=bl(u,5),bl(w,5)
        m*=np.clip((9-(cb-128))/7,0,1)*np.clip((139.5-cr)/5,0,1)            # not the blue night, not the hand
        y=y*(1-m)+np.clip(16+np.maximum((y-16)/219,0)**.80*219*1.16,0,215)*m; u=u*(1-m)+129.5*m; w=w*(1-m)+126.6*m
    enc.stdin.write(np.clip(np.stack([y,u,w])+.5,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
