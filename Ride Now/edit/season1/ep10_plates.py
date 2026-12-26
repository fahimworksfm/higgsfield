"""Three repaired plates for Ep 10 (local numpy/ffmpeg only), written beside the cut list: python3 plan/ep10_plates.py [tea|car|riders|rider]"""
import subprocess,sys,numpy as np
W='/tmp/claude-0/s/715059960935/scratchpad/s1'; H,V=1080,1920
def rd(c,a,n):
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{a-.005:.4f}','-i',f'{W}/src/{c}.mp4','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for k in range(n):
        b=p.stdout.read(H*V*3)
        if len(b)<H*V*3: break
        yield k,np.frombuffer(b,np.uint8).reshape(H,V,3)
def wr(o): return subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','10','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{W}/edl/{o}.mkv'],stdin=subprocess.PIPE)
Y=np.array([.2126,.7152,.0722],np.float32)
def tea():                                     # the flung tea is a red arc: make it brown
    q=wr('ep10_tea2')
    for k,x in rd('b62d7665',193/24,104):
        t=193/24+k/24
        if 8.6<t<9.35:
            r=x[500:960,900:1500].astype(np.float32); w=np.clip((r[...,0]-1.45*r[...,1])/28,0,1)*np.clip((r[...,0]-r[...,2]*1.9)/20,0,1); xs=np.arange(900,1500); w*=np.maximum(np.clip((1350-xs)/30,0,1)[None],np.clip((r[...,1]-1.25*r[...,2]-2)/12,0,1)*np.clip((r[...,0]-95)/30,0,1))
            y=(r@Y)[...,None]*np.array([1.22,.96,.70],np.float32)*.8; r=r*(1-w[...,None])+y*w[...,None]; x=x.copy(); x[500:960,900:1500]=np.clip(r,0,255).astype(np.uint8)
        q.stdin.write(x.tobytes())
    q.stdin.close(); q.wait()
KEY={26.1:[(276,204),(556,258),(556,310),(276,272)],27.0:[(319,216),(570,266),(570,312),(319,278)],28.0:[(340,222),(592,273),(592,314),(340,281)],29.9:[(343,224),(592,272),(592,315),(343,283)]}
def car():                                     # the payroll car is a coach with windows in this one take: board them up
    from PIL import Image,ImageDraw,ImageFilter
    q=wr('ep10_car'); ks=sorted(KEY); lim=None
    for k,x in rd('060cfa7f',628/24,90):
        t=628/24+k/24; P=[(float(np.interp(t,ks,[KEY[z][j][0] for z in ks]))*2,float(np.interp(t,ks,[KEY[z][j][1] for z in ks]))*2) for j in range(4)]
        m=Image.new('L',(V,H),0); ImageDraw.Draw(m).polygon(P,fill=255); m=np.asarray(m.filter(ImageFilter.GaussianBlur(2)),np.float32)/255
        r=x.astype(np.float32); y=r@Y; s=m>.9
        if lim is None: lim=float(np.percentile(y[s],30)); col=np.median(r[s&(y<lim*1.1)&(y>lim*.8)],0); print('wall',lim,col)
        g=np.clip((y-lim*1.05)/8,0,1)*m; tgt=col*(.94+.05*np.sin(np.arange(V)/5))[None,:,None]; r=r*(1-g[...,None])+tgt*g[...,None]
        q.stdin.write(np.clip(r,0,255).astype(np.uint8).tobytes())
    q.stdin.close(); q.wait()
def riders():                                  # the last ride, one breath longer: true in-between frames, 0.72 speed
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-ss','26.33','-t','3.68','-i',f'{W}/src/82e0ef07.mp4','-an','-vf','setpts=PTS/0.72,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p',f'{W}/edl/ep10_riders.mkv'],check=True)
for a in sys.argv[1:]: globals()[a](); print(a)
