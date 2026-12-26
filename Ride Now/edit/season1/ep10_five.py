"""The last ride came out with six riders; Mizan is under arrest, so five. Paints out the rider on the far right with grass from the same frame 82 px further right (still camera),
then makes the slow 0.72 version for Ep 10 (edl/ep10_riders5.mkv) and the straight one for the trailer (edl/riders_five.mkv). Local only. A stand-in until clip 17 is shot."""
import subprocess,numpy as np
W='/tmp/claude-0/s/715059960935/scratchpad/s1'; H,V=1080,1920; D=82; SS=26.32; N=89
KF=[0,8,16,24,32,40,48,56,64,72,80,88]; KC=[1332,1336.5,1342,1347,1353.5,1360,1366,1370,1375.5,1379,1381,1383]   # rider six, centre
C=np.convolve(np.pad(np.interp(np.arange(N),KF,KC),4,'reflect',reflect_type='odd'),np.ones(9)/9,'valid')
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(SS),'-i',f'{W}/src/82e0ef07.mp4','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb48le','-'],capture_output=True).stdout
F=np.frombuffer(p,np.uint16).reshape(-1,H,V,3); assert len(F)==N
Y0,Y1=790,956; ys=np.arange(Y0,Y1); xs=np.arange(V)
def smooth(a,s): k=np.exp(-.5*(np.arange(-3*s,3*s+1)/s)**2); k/=k.sum(); return np.stack([np.convolve(np.pad(a[:,i],3*s,'edge'),k,'valid') for i in range(3)],1)
off=[]
for k in range(N):
    c=int(round(C[k])); f=F[k][Y0:Y1].astype(np.float32); good=(ys<852)|(ys>930)
    L=np.median(f[:,c-39:c-34]-f[:,c-39+D:c-34+D],1); L=np.stack([np.interp(ys,ys[good],L[good,i]) for i in range(3)],1)
    R=np.median(f[:,c+44:c+56]-f[:,c+44+D:c+56+D],1); off.append((smooth(L,9),smooth(R,9)))
off=np.array(off); k=np.ones(13)/13; off=np.apply_along_axis(lambda v:np.convolve(np.pad(v,6,'edge'),k,'valid'),0,off)
q=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le','-c:v','libx264','-preset','veryfast','-crf','8','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{W}/edl/riders_five.mkv'],stdin=subprocess.PIPE)
for k in range(N):
    x=F[k].copy(); f=x[Y0:Y1].astype(np.float32); c=C[k]
    e=c-34.5-2.6*np.interp(k,[2,8,56,64],[0,1,1,0])*((ys>866)&(ys<920))          # reach a little further for the boot tip
    m=np.clip((xs[None]-e[:,None])/1.6,0,1)*np.clip((c+46-xs)/8,0,1)[None]; m=m*np.clip((ys-Y0)/8,0,1)[:,None]*np.clip((Y1-ys)/12,0,1)[:,None]
    a,b=int(c)-40,int(c)+50; u=np.clip((xs[a:b]-(c-36))/80,0,1)[None,:,None]
    fill=f[:,a+D:b+D]+off[k,0][:,None]*(1-u)+off[k,1][:,None]*u; w=m[:,a:b,None]
    x[Y0:Y1,a:b]=np.clip(f[:,a:b]*(1-w)+fill*w,0,65535).astype(np.uint16); q.stdin.write(x.tobytes())
q.stdin.close(); q.wait()
# slow motion: only the repaired patch is interpolated again and laid over the earlier slow plate (kept as tmp/ep10_riders_six.mkv)
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{W}/tmp/ep10_riders_six.mkv','-i',f'{W}/edl/riders_five.mkv','-filter_complex',
 "[1:v]crop=336:240:1168:752,setpts=PTS/0.72,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*min(1,min(min(max(0,X-(114+48*T/5.1))/3,(W-1-X)/16),min(Y,H-1-Y)/16))'[p];[0:v][p]overlay=1168:752:eof_action=repeat:format=yuv420",
 '-an','-c:v','libx264','-preset','veryfast','-crf','7','-pix_fmt','yuv420p',f'{W}/edl/ep10_riders5.mkv'],check=True)
