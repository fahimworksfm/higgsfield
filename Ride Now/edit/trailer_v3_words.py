import numpy as np; SR=48000; s=lambda t:int(round(t*SR))
def stretch(x,a,b,add):
    "lengthen x[a:b] by `add` s with waveform-matched overlap-add, so pitch and tone stay"
    seg=x[s(a)-s(.02):s(b)+s(.02)]; H=s(.012); L=2*H; w=np.hanning(L+1)[:L]; T=s(b-a+add); out=np.zeros(T+2*L); k=0; base=s(.02); prev=None
    while k*H<T+L:
        c=base+int(min(1,k*H/T)*(s(b-a))); r=s(.0065)
        if prev is None: p=c
        else:
            ref=seg[prev+H:prev+H+L]; best=(-9,c)
            for q in range(max(0,c-r),min(len(seg)-L-H,c+r)):
                y=seg[q:q+L]; n=min(len(ref),L); v=float(np.dot(ref[:n],y[:n])/(np.linalg.norm(ref[:n])*np.linalg.norm(y[:n])+1e-9))
                if v>best[0]: best=(v,q)
            p=best[1]
        p=min(p,len(seg)-L-1); out[k*H:k*H+L][:len(out)-k*H]+=(seg[p:p+L]*w)[:len(out)-k*H]; prev=p; k+=1
    # join: cross-fade the stretched middle into the untouched sound on both sides
    mid=out[H:H+T]; f=s(.010); r=np.linspace(0,1,f); L0=x[:s(a)+f].copy(); m=mid.copy()
    def lag(ref,src,at):
        return max(range(-s(.005),s(.005)),key=lambda d:float(np.dot(ref,src[at+d:at+d+f])) if at+d>=0 and at+d+f<=len(src) else -1e9)
    d=max(0,lag(L0[-f:],m,s(.006))+s(.006)); m=m[d:]; L0[-f:]=L0[-f:]*(1-r)+m[:f]*r; z=np.concatenate([L0,m[f:]]); d=lag(z[-f:],x,s(b)); R=x[s(b)+d:].copy(); z[-f:]=z[-f:]*(1-r)+R[:f]*r
    return np.concatenate([z,R[f:]])
def amma(y,a0,add=.10,dip=-2.5):
    a,b=.325-a0,.395-a0; z=stretch(y,a,b,add); g=np.interp(np.arange(len(z))/SR,[a-.01,a+.03,b+add-.03,b+add+.01],[0,dip,dip,0]); return z*10**(g/20)
def wait_up(y,a0,c1=.045,c2=.055):
    t=35.648-a0; u=35.688-a0; f=lambda n:np.linspace(0,1,s(n)); A=y[:s(t)].copy(); A[-s(.006):]*=1-f(.006); B=y[s(t):s(u)].copy(); B[:s(.001)]*=f(.001); B[-s(.012):]*=1-f(.012); C=y[s(u):].copy(); C[:s(.006)]*=f(.006)
    return np.concatenate([A,np.zeros(s(c1)),B,np.zeros(s(c2)),C])
def hp(y,fc):
    n=len(y)+4096; F=np.fft.rfft(y,n); f=np.fft.rfftfreq(n,1/SR); return np.fft.irfft(F*(1/(1+(fc/np.maximum(f,1))**6)),n)[:len(y)]
def wait_up2(y,a0,c1=.03,c2=.05,cut=.012,burst=.022,fc=2500,g=1.8,te=35.648,us=35.690):
    f=lambda n:np.linspace(0,1,s(n)); A=y[:s(te-a0)].copy(); m=s(cut); A[-m:]*=np.cos(np.linspace(0,np.pi/2,m)); C=y[s(us-a0):].copy(); C[:s(.008)]*=f(.008)
    if not burst: return np.concatenate([A,np.zeros(s(c1+c2)),C])
    b0=s(35.653-a0); B=g*hp(y[b0-s(.004):b0+s(burst)],fc); B[:s(.001)]*=f(.001); B[-s(.012):]*=1-f(.012); return np.concatenate([A,np.zeros(s(c1)),B,np.zeros(s(c2)),C])
def wait_up3(y,a0,X,c1=.04,c2=.03,g=.8,te=35.640,us=35.690,bl=.06):
    "borrow the clear t of 'plate' (34.0) from the same take X"
    f=lambda n:np.linspace(0,1,s(n)); A=y[:s(te-a0)].copy(); m=s(.018); A[-m:]*=np.cos(np.linspace(0,np.pi/2,m)); C=y[s(us-a0):].copy(); C[:s(.008)]*=f(.008)
    B=g*X[s(34.000):s(34.000+bl)]; B=B.copy(); B[:s(.002)]*=f(.002); B[-s(.025):]*=1-f(.025); return np.concatenate([A,np.zeros(s(c1)),B,np.zeros(s(c2)),C])
