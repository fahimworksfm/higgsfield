"""5 Widow's Well. The water tells it. Dry world = bone; her world = deep. She rises through the frame, and the man above is answered below by the brother who never came home."""
import numpy as np,cv2
from eng import load,shot,textimg,W,H,BH,FPS
E="""
4 139.1
3 148.6 d1
5 287.6 d1
1.5 291.4 o2.45 s.55
2.5 51.4 h
2.5 42.0
1.5 273.5
2 290.1 h
3 290.3 o.5 s.9
2.5 290.4
3 188.3 o.1
3 193.2 d.5
3 75.0 d1
2.5 123.4
2 148.5 d.5
2.5 286.6 o.02 s.6
2.5 183.0 d.5
2.5 265.3 o.3
2.5 183.3 o.3
2.5 140.3 d1
2.5 139.2 d1 y.85
3 139.5 d.5
1.5 169.2 o1.4
1.25 124.3 o.1
1.25 50.6
1.25 43.1 o1.6
1.25 202.3 o1.2
3 198.3 d.5 o.3
4 290.6
2.5 284.7 d.5
2 202.6 g1.5
2 284.8
1 290.0 h
1 290.2 o1.2 h
0.5 222.0 o1 h
0.5 122.2 o1 h
1.5 292.0 o1.2 h
1 292.1 h
1 186.2 o2.5 h
1 292.2 o2 h
0.5 135.4 o1.5 h
1 51.3 h
1.5 126.0 o1 h
2 292.3 h
2.5 292.4
3 292.5 o.6
3 65.2 o.3 d.5
3 209.3 d1 o.1
3 148.0
2.5 64.2
2.5 288.2
2.5 135.0
2.5 135.1 o.0 s.62
2.5 140.1 d.5
2 201.4 d1
2.5 138.1 d1
2.5 273.0
3 157.5
2.75 294.1 o3.75 s.6
3.5 138.2
1.75 188.1 o1.1 s.85 h
4 294.2
3 198.1 d1
E 290.4 d1"""
TITLE=[("WIDOW'S WELL",92,"PlayfairDisplay.ttf",418,30)]
TITLE_T=(.9,5.5);TITLE_BGR=(238,244,240)
FN="/home/user/higgsfield/Ride Now/edit/fonts/"
GRAIN=5;VIG=0;HIT=.04
B,D='bone','deep'
# (clip,shot): world, gamma, effect, arguments
FX={(139,1):(D,1.15),(148,6):(D,1.2,'well',215,330,1000,330,330),(287,6):(B,1),(291,4):(B,1.25),(51,4):(B,1.3),(42,0):(D,1.5,'out'),(273,5):(B,1.2),
(290,1):(B,1.1),(290,3):(B,1),(290,4):(B,1),(188,3):(B,1.35),(193,2):(B,1.35),
(75,0):(B,1.1,'well',370,105,690,330,300),(123,4):(D,1.5),(148,5):(D,1.5),(286,6):(B,1.02),(183,0):(D,1.7),(265,3):(D,1.35),(183,3):(D,1.6),(140,3):(D,1.3,'under'),
(139,2):('life',1.05),(139,5):('life',1.15),(169,2):(D,1.7,'flip'),(124,3):(D,1.5,'under'),(50,6):(D,1.2,'flip'),(43,1):(D,1.35,'flip'),(202,3):(D,1.6,'flip'),
(198,3):(D,2.1,'well',230,395,990,330,350),(290,6):(B,1.05,'face'),(284,7):(D,1.35,'under'),(202,6):(D,2.0),(284,8):(D,1.35),
(222,0):(D,1.2),(186,2):(D,1.2),(122,2):(D,1.5),(135,4):(D,1.25),(51,3):(D,1.3),(126,0):(D,1.5),(292,5):(B,1.1,'line',1.05,.5),(65,2):(D,1.5),
(209,3):(D,1.7,'line',.93,.8),(148,0):(D,1.6,'line',.8,.68),(64,2):(D,1.7,'line',.68,.58),(288,2):(D,1.2,'line',.58,.47),(135,0):(D,1.9,'line',.47,.3),(135,1):(D,1.8,'sink',.34,-.06),(140,1):(D,1.3,'under'),
(201,4):(B,1.1),(138,1):(D,2.1),(273,0):(B,1),(157,5):(D,2.1),(294,1):(D,1.7),(138,2):(D,1.5),(188,1):(D,1.5),(294,2):(D,1.5),(198,1):(B,1.1)}
Xf,Yf=[a.astype(np.float32) for a in np.meshgrid(np.arange(W),np.arange(BH))]
def lut(g,pts):
    a=(np.arange(256)/255)**(1/g)*255;return np.interp(a,[p[0] for p in pts],[p[1] for p in pts])
_L={}
def bone(x,g=1):
    if ('b',g) not in _L:
        k=lut(g,[(0,8),(35,30),(95,118),(150,202),(195,240),(255,253)]);_L['b',g]=np.stack([np.clip(k*a,0,255) for a in(.955,.99,1.0)],1).astype(np.uint8)[None]
    y=cv2.cvtColor(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.LUT(cv2.addWeighted(x,.38,y,.62,0),_L['b',g])
def deep(x,g=1):
    if ('d',g) not in _L:
        k=lut(g,[(0,0),(50,36),(128,126),(200,212),(255,255)]);_L['d',g]=k.astype(np.uint8)
        q=np.arange(256);_L['tone']=np.stack([np.interp(q,[0,60,140,210,255],v) for v in([30,84,160,222,246],[16,56,128,206,248],[5,17,64,158,232])],1).astype(np.uint8)[None]
    x=cv2.LUT(x,_L['d',g]);y=cv2.cvtColor(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.addWeighted(x,.32,cv2.LUT(y,_L['tone']),.70,0)
def life(x,g=1):   # the only true colour in the film: two shots, when she remembers being sweet water
    if ('l',g) not in _L:_L['l',g]=lut(g,[(0,6),(60,58),(200,212),(255,255)]).astype(np.uint8)
    return cv2.LUT(x,_L['l',g])
LOOK={B:bone,D:deep,'life':life}
# ---- water
def caustic(t):
    X=Xf[::6,::6]/130;Y=Yf[::6,::6]/70;v=0
    for a,b,c in((1,.6,1.1),(-.7,1,.8),(.5,-1.2,1.3)):v=v+np.sin(a*X+b*Y+c*t+1.4*np.sin(.9*Y*a-.7*X*b+c*t*.6))
    v=np.exp(-np.abs(v)*2.6);return cv2.resize(v,(W,BH),interpolation=cv2.INTER_CUBIC)[...,None]
def swim(x,t,a=9,flip=False):
    y=Yf[:,0];dx=a*np.sin(y/46+t*1.5)+a*.5*np.sin(y/19-t*2.3);dy=a*.5*np.sin(y/60+t*1.1)
    yy=(BH-1-y if flip else y)+dy;mx=Xf+dx[:,None]+(a*.5*np.sin(Xf[:1]/130+t));my=np.repeat(yy[:,None],W,1)+a*.4*np.sin(Xf[:1]/90-t*1.3)
    return cv2.remap(x,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def under(x,t,a=9,flip=False,c=34):
    x=swim(x,t,a,flip).astype(np.float32);x+=caustic(t)*np.float32([1,.95,.7])*c*(1.1-Yf[:,:1,None]/BH);return np.clip(x,0,255).astype(np.uint8)
def join(top,src,yl,t,g,k=1.0,anchor=None,calm=1):
    """top above the water, src (ungraded) seen upside down below it. anchor = row of src that touches the line"""
    an=yl if anchor is None else anchor
    d=np.maximum(Yf[:,0]-yl,0);amp=(2+d*.035)*calm;ph=70*np.log1p(d/55)*(.45 if calm<1 else 1)
    sy=an-d*k+amp*.5*np.sin(ph*1.3-t*2.2);dx=amp*np.sin(ph+t*2.6)+amp*.6*np.sin(ph*.43-t*1.7)
    mx=Xf+dx[:,None]*(1+.35*np.sin(Xf[:1]/210+t*.9));R=cv2.remap(src,mx.astype(np.float32),np.repeat(sy[:,None],W,1).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    R=deep(R,g).astype(np.float32)*(.97-.25*np.clip(d/500,0,1))[:,None,None]
    edge=yl+3*np.sin(Xf[:1]/170+t*1.3)+2*np.sin(Xf[:1]/61-t*1.9);q=Yf-edge;m=np.clip(q/3+.5,0,1)[...,None]
    o=top.astype(np.float32)*(1-.35*np.exp(-np.abs(q)/16)*(q<0))[...,None]*(1-m)+R*m+(np.exp(-(q-2)**2/7)*120)[...,None]*np.float32([1,.98,.9])
    return np.clip(o,0,255).astype(np.uint8)
# ---- the shaft: noon is a coin of light above, the wet wall around it holds a bent reflection of it
_w={}
def well(x,R,t,look,g,fx=960,fy=402,vis=400):
    cx,cy=W/2,BH*.47
    if 'p' not in _w:
        X=Xf-cx;Y=Yf-cy;_w['p']=(np.hypot(X,Y)+1e-3,np.arctan2(Y,X))
    r,a=_w['p'];q=np.maximum(r/R,1e-3);s=np.minimum(1,1/(q*q))             # circle inversion outside the rim
    wob=1+.012*np.sin(a*7+t*1.4);fit=vis/R   # the coin always holds the same piece of the day, however deep we are
    f=np.where(q<1,1,s)*fit*wob;mx=fx+(Xf-cx)*f;my=fy+(Yf-cy)*f
    src=LOOK[look](x,g);I=cv2.remap(src,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if 'n' not in _w:
        G=np.random.default_rng(3);_w['n']=[cv2.resize(G.normal(0,1,z).astype(np.float32),(W,BH),interpolation=cv2.INTER_CUBIC) for z in((9,21),(34,80),(130,310))]
    n1,n2,n3=_w['n'];lg=np.log2(np.maximum(q,1))*3.2+.05*n1+.025*n2;ring=np.abs((lg+.5)%1-.5);row=np.floor(lg);b=a/(2*np.pi)*18+.5*(row%2)+.13*np.sin(row*9)+.03*n1+.012*n2;ja=np.abs((b+.5)%1-.5)
    joint=np.maximum(np.exp(-(ring/.07)**2),np.exp(-(ja/.03)**2));tone=.9+.10*np.sin(row*12.9+np.floor(b)*78.2)+.10*n2+.07*n3+.10*np.sin(a*23+3*n1)**6
    wall=deep(cv2.GaussianBlur(cv2.remap(x,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[::2,::2],(0,0),5),g)
    wall=cv2.resize(wall,(W,BH)).astype(np.float32);wall=wall*.45+np.float32([86,66,30])*.55
    wall=wall*(tone*(1-.42*joint)*np.clip(1.25-.30*lg/3.2*1.3,.42,1.2))[...,None]
    m=np.clip((r-R*(1+.008*np.sin(a*5)+.006*np.sin(a*13)))/3+.5,0,1)[...,None]
    o=I*(1-m)+wall*m+(np.exp(-((r-R)/5)**2)*70)[...,None];return np.clip(o,0,255).astype(np.uint8)
# ---- a second strip of film, whole 16:9 picture
_C={}
def strip(c,s,n,w,h,o0=.1):
    k=(c,s,w)
    if k not in _C or len(_C[k])<n:
        while len(_C)>3:_C.pop(next(iter(_C)),None)
        a,z=shot(c,s);m=int((z-a-o0-.15)*FPS);_C[k]=load(c,a+o0,min(n,m),sp=min(1,m/max(n,1)) if n>m else 1,w=w,h=h)if n<=m else load(c,a+o0,n,sp=m/n,w=w,h=h)
    return _C[k]
def place(f,cx,frac):
    """put a 1120-wide picture on a 1920 canvas with its fraction frac at cx; the soft snow background is carried on sideways"""
    h,w=f.shape[:2];L=int(cx-frac*w);r=W-L-w;g=f
    if r<0:g=g[:,:w+r];r=0
    o=cv2.copyMakeBorder(g,0,0,L,r,cv2.BORDER_REPLICATE);b=cv2.GaussianBlur(o[:,:8],(1,61),0);o[:,:L]=b[:,:1];m=np.linspace(0,1,90,dtype=np.float32)[None,:,None];o[:,L:L+90]=(b[:,:1]*(1-m)+o[:,L:L+90]*m).astype(np.uint8);return o
def face(j,n,t):
    F=strip(290,6,n,1120,630);N=strip(290,5,n,1120,630);yl=412-10*j/n
    f=place(F[min(j,n-1)],1500,.445);q=place(N[min(j,n-1)],1500,.69)
    M=np.float32([[1,0,0],[0,1,yl-505]]);top=cv2.warpAffine(f,M,(W,BH),borderMode=cv2.BORDER_REPLICATE)
    return join(bone(top,1.05),q,yl,t,1.5,anchor=440,calm=.45)
def last(j,n,t):
    """the first picture of the two brothers again: he is gone from the ice, and the water still has him"""
    F=strip(290,4,86,W,BH);P=2*len(F)-2;k=j%P;f=F[k if k<len(F) else P-k]
    if 'e' not in _w:
        q=F[0].astype(np.float32);x=np.arange(W);up=q[:,np.where(x>1335,2670-x,x)];dn=q[:,1745+np.abs((x-1420)%340-170)]   # clean hills and ice from either side of him
        l=cv2.blur(q[:,1285:1330].mean(1),(1,31));rr=cv2.blur(q[:,1745:1830].mean(1),(1,31));c=cv2.blur(dn[:,1400:1700].mean(1),(1,31));e=np.clip((Xf-1340)/390,0,1)[...,None]
        dn=dn*((l[:,None]*(1-e)+rr[:,None]*e)/np.maximum(c[:,None],1));lo=np.clip((Yf-372)/44,0,1)[...,None];bg=np.clip(up*(1-lo)+dn*lo,0,255)
        k=(np.clip((Xf-1338)/14,0,1)*np.clip((1735-Xf)/40,0,1))[...,None];pl=bg*k+q*(1-k)
        m=np.zeros((BH,W),np.float32);cv2.rectangle(m,(1338,196),(1815,512),1,-1);_w['e']=(pl,cv2.GaussianBlur(m,(0,0),6)[...,None])
    bg,m=_w['e']
    sec=j/FPS;v=float(np.clip((sec-1.5)/1.8,0,1));gone=(f*(1-m*v)+bg*m*v).astype(np.uint8)
    w=float(np.clip((sec-2.6)/3.0,0,1));w=w*w*(3-2*w);yl=BH*1.06+(508-BH*1.06)*w;z=1+.03*min(sec/10,1)
    M=np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*508]]);f=cv2.warpAffine(f,M,(W,BH),borderMode=cv2.BORDER_REFLECT);gone=cv2.warpAffine(gone,M,(W,BH),borderMode=cv2.BORDER_REFLECT)
    return join(bone(gone),f,yl,t,1.25,k=1.04,anchor=505,calm=.6)
def extra(x,o,j,N,t):
    p=FX.get((o['c'],o['s']),(B,1));w,g=p[:2];e=p[2] if len(p)>2 else None;u=j/max(N+o.get("tail",0),1);s=u*u*(3-2*u)
    if (o['c'],o['s'])==(290,4) and o['b']>100:return last(j,N,t)
    if e=='out':
        cap=255-205*float(np.clip((u-.15)/.55,0,1))**.5;y=x.astype(np.float32);l=y.max(2,keepdims=True);y=y*np.where(l>cap,(cap+(l-cap)*.10)/np.maximum(l,1),1);return LOOK[w](np.clip(y,0,255).astype(np.uint8),g)
    if e=='well':return well(x,p[3]*(p[4]/p[3])**s,t,w,g,*p[5:])
    if e=='under':return under(LOOK[w](x,g),t)
    if e=='flip':return under(LOOK[w](x,g),t,7,True,26)
    if e=='line':yl=BH*(p[3]+(p[4]-p[3])*u);return join(LOOK[w](x,g),x,yl,t,g*.9,k=float(np.clip(yl/(BH-yl+1),.6,1)))
    if e=='sink':yl=BH*(p[3]+(p[4]-p[3])*u);return join(LOOK[w](x,g),x,yl,t,g*1.02,k=-1,calm=.35)   # he is under now: seen through her, upright
    if e=='face':return face(j,N+o['tail'],t)
    return LOOK[w](x,g)
def grade(x,o,t):return x
_T=[]
def overlay(c,t):
    a,z=TITLE_T;u=float(np.clip((t-a-.5)/1.2,0,1)*np.clip((z-t)/.9,0,1))
    if u<=0:return c
    if not _T:_T.append(textimg([TITLE[0][0]],TITLE[0][1],FN+TITLE[0][2],y=TITLE[0][3],track=TITLE[0][4])[1][...,0])
    A=_T[0];yl=540;h=150;y=np.arange(h,dtype=np.float32);amp=1.5+y*.09
    mx=np.arange(W,dtype=np.float32)[None]+(amp*np.sin(y/5.5+t*3.2)+amp*.6*np.sin(y/13-t*2))[:,None];my=np.repeat((yl-y*1.05)[:,None],W,1)
    R=cv2.remap(A,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR)*(u*.62*(1-y/h*.55))[:,None];q=c[yl:yl+h].astype(np.float32)
    c[yl:yl+h]=(q*(1-R[...,None])+np.float32([236,224,190])*R[...,None]).astype(np.uint8);return c
