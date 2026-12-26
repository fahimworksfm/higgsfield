"""Clip 6c1388fc, far shot: four riders and the white horse. The fifth rider is the last horseman three seconds earlier, on the same path (the camera does not move)."""
import subprocess,numpy as np
def G(a,s):
    r=int(3*s+.5); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2).astype(np.float32); k/=k.sum()
    for ax in(0,1):
        q=np.pad(a.astype(np.float32),[(r,r) if j==ax else (0,0) for j in(0,1)],'edge'); n=a.shape[ax]
        a=sum(w*(q[j:j+n] if ax==0 else q[:,j:j+n]) for j,w in enumerate(k))
    return a
D=72; T0=5.3; N=150; Z=2.235
p=subprocess.run(['ffmpeg','-v','error','-ss','16.9','-i','src/6c1388fc.mp4','-vf','fps=24,format=rgb24','-frames:v',str(int(T0*24)+N+2),'-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(p,np.uint8).reshape(-1,1080,1920,3)
o=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset fast -crf 9 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 edl/ep10_fifth.mkv'.split(),stdin=subprocess.PIPE)
KS=[2.3,2.47,3.4,4.38,6.47,8.34,8.6]      # where the last horse's front line runs, from the rider's head: (y, x) at seven points, read off the frames
P=np.array([[(0,60),(105,103),(190,108),(275,122),(290,118),(302,92),(340,92)]]*2+[[(0,45),(105,78),(180,84),(230,92),(262,86),(282,68),(330,64)],[(0,35),(110,52),(142,61),(182,69),(235,68),(262,42),(322,36)],[(0,45),(75,67),(117,69),(147,71),(192,66),(210,42),(280,42)]]+[[(0,30),(57,52),(97,53),(132,58),(177,65),(190,48),(250,48)]]*2,float)
HY=np.array([[2.3,2.47,3.4,4.38,5.4,6.47,7.4,8.34,8.6],[430,430,440,437,439,442,444,442,446]],float)
x=np.arange(1920); F=[]; H=[]
def head(r,x0,x1):                                                       # the top of a head against the bright sky: darker than the sky beside it
    l=G(r[395:560,x0:x1].astype(np.float32).mean(2),1.2); sky=np.percentile(l,85,axis=1)[:,None]; q=l<sky*.80
    y=int(np.where(q.sum(1)>=7)[0][0]); w=np.where(q[y+12])[0]; cx=float(np.median(w))+x0; return [y+395,cx,*r[y+405:y+417,int(cx)-6:int(cx)+7].reshape(-1,3).mean(0)]
for i in range(N):
    t=int(T0*24)+i; c=A[t]; d=A[t-D]; s=t/24
    b=np.interp(s,[0,2.5,4,5.5,7,9,12],[45,265,340,387,430,490,545])*Z-3
    y0,y1=380,980; X=int(b)+2; a=c[y0:y1,:X].astype(np.float32); e=d[y0:y1,:X].astype(np.float32)
    k=G(a.mean(2),1.6)-G(e.mean(2),1.6); k=np.where(np.arange(y0,y1)[:,None]>800,k-8,k); m=np.clip((k-7)/16,0,1); m=G(m,.8)*np.clip((b-x[:X])/14,0,1)
    core=np.repeat(np.repeat(G((k>14).astype(np.float32)[::4,::4],2.2),4,0),4,1)[:k.shape[0],:X]; q=s-D/24; e2=np.interp(q,[2.47,4.38,6.47,8.34],[856,957,1088,1178]); pr=np.array([[np.interp(q,KS,P[:,j,v]) for v in(0,1)] for j in range(7)]); yh=np.interp(q,HY[0],HY[1]); xh=np.interp((q-2.3)*24,range(0,151,15),[715,776,826,877,912,950,983,1028,1066,1106,1144])
    lim=xh+np.interp(np.arange(y0,y1),yh+pr[:,0],pr[:,1])[:,None]; lim=lim+np.clip(np.arange(y0,y1)[:,None]-(yh+pr[6,0]),0,60)
    m*=np.clip(core*5,0,1)*np.clip((lim-x[:X])/8+.5,0,1)*np.clip((y1-np.arange(y0,y1)[:,None])/90,0,1)          # specks of grass stay out, the solid rider stays in
    r=c.copy(); r[y0:y1,:X]=np.clip(a*(1-m[...,None])+e*m[...,None]+.5,0,255).astype(np.uint8); F.append(r); H.append([*head(r,int(e2)-240,int(e2)-10),*head(r,int(b)+4,int(b)+int(np.interp(s,[5.5,11.5],[160,95])))])
H=np.array(H); print(H[::15].round())
K=np.pad(H,((6,6),(0,0)),'edge'); H=np.stack([np.median(K[i:i+13],0) for i in range(len(H))]); K=np.pad(H,((6,6),(0,0)),'edge'); H=np.stack([K[i:i+13].mean(0) for i in range(len(H))])
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32)
for i,r in enumerate(F):
    for j,(y,cx,*hc) in enumerate((H[i,:5],H[i,5:])):
        k=np.interp(i,[0,N],[1,.8] if j==0 else [.86,.7]); a,b2=int(y)-22,int(y)+44; c0,c1=int(cx)-45,int(cx)+45
        X_,Y_=(xx[a:b2,c0:c1]-cx)/k,(yy[a:b2,c0:c1]-y)/k; th=np.arctan2(Y_-13,X_); R=1+.035*np.sin(4*th+j*2)+.025*np.sin(9*th+1+j)
        d2=np.sqrt((X_/15.6)**2+((Y_-13.5)/16)**2)/R; w=np.clip((1-d2)*5+.5,0,1)*np.clip((30-Y_)/14,0,1); p=r[a:b2,c0:c1].astype(np.float32)
        col=np.array(hc,np.float32)*.66; w=(w*.9)[...,None]; r[a:b2,c0:c1]=np.minimum(p,p*(1-w)+col*w).astype(np.uint8)
    o.stdin.write(r.tobytes())
o.stdin.close(); o.wait()
