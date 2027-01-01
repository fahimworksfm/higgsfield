"""A Little Way Behind. Hers = lantern amber, his = moon blue. Six are counted away, six come back, and her light follows them."""
import numpy as np,cv2
E="""
4 201.0 o.1
2 42.0 d.5
3 201.1 d1
3 139.0 d1
3 135.0 g1.6
3 25.2 o1.2
2 122.2
2.5 31.1 o.9
2 133.3 g1.9
2 227.0 o.3
2.5 227.4 o.2
2.5 205.1 o.35 g1.45
1.5 205.2 o.5 g1.3
3 42.1 o.9
3 284.8 g1.2
2 147.3
2.5 42.2 d.5
2.5 180.0 d.5
2 180.4 o.8
3 137.6 d.5
4.5 200.5 y1 d1 s.5
1.5 138.2 g1.3
.5 222.0 o.9
1 123.3 o.6 g1.2
1 127.0 o2 g1.4
1 126.0 o.8 g1.3
1 182.4 g1.2
1 148.1 g1.3
1 184.4 h o.2
1 284.7 h
1 183.2 h g1.2
1 157.2 h g1.5
1 156.6 h o1.5 g1.2
2 183.3 g1.4 h
1 135.1 o1.5 g1.35
2.5 265.0 g1.25
2 265.1 o1.9 g1.15
2 75.0 g.72
3 137.4 d.5
2 137.5 o.9
2 265.3 o.1
2.5 265.6 o2 g1.2
2.5 128.3
3.5 188.3 y.2
2.5 182.0 h g.8
2.5 182.2 o.6
3.5 201.4 d1 g.85
2.5 177.2 d1 x138.0 o.5
4 198.0 x138.4 d1
2 130.5 d1 o.5
3.5 287.0 d1
5 30.0 d1 o.1 y.6 g1.35
3 42.0 d1
2.5 138.5 d1 g1.9
2.5 202.6 d1 g2.3
2.5 138.6 d1 g1.4
E 200.5 d1.5 y1 o0 s.2"""
TITLE=[("A Little Way Behind",92,"PlayfairDisplay-Italic.ttf",232,3)];TITLE_T=(1.4,5.6);TITLE_BGR=(196,222,244)
FADE_IN=2.0;GRAIN=4;HIT=.045
# ---- which world each shot belongs to: A hers, B his, M both (her lamp kept warm inside his night)
A={(201,1),(139,0),(122,2),(227,0),(227,4),(147,3),(180,4),(130,5),(137,6),(137,4),(137,5),(128,3),(188,3)}
M={(180,0),(201,0),(42,0),(25,2),(42,2),(265,0),(265,3),(265,6),(177,2),(198,0),(287,0),(30,0)}
def lut(p):
    i=np.arange(256)/255;return np.stack([np.clip(np.interp(i,[0,.25,.6,1],[q[c] for q in p]),0,255) for c in range(3)],-1).astype(np.uint8)[None]
BL=lut([(26,16,9),(104,70,40),(206,168,122),(255,246,226)])
NI=lut([(26,16,9),(100,66,37),(164,116,74),(238,214,180)])
AM=lut([(8,10,22),(24,56,112),(84,156,226),(196,236,255)])
def tone(x,L,m):return cv2.addWeighted(cv2.LUT(cv2.merge([cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)]*3),L),m,x,1-m,0)
yy,xx=np.mgrid[0:804,0:1920].astype(np.float32)
R2=(((xx-960)/960)**2+((yy-402)/470)**2);R2=cv2.resize(R2,(480,201))
def oil(t):   # her lamp: the pool of light draws in through the song
    return np.interp(t,[0,54,77,107,140,165],[.10,.16,.24,.30,.38,.42])
def flick(t):return 1+.035*np.sin(t*9.1)*np.sin(t*5.3+1)+.02*np.sin(t*23)
def mul(x,m):   # m = 201x480 float gain
    m=cv2.resize(m,(1920,804));return cv2.multiply(x,cv2.merge([m,m,m]),dtype=cv2.CV_8U)
def warm(x):   # 0..1 map of lamp coloured light, quarter size
    s=cv2.resize(x,(480,201),interpolation=cv2.INTER_AREA).astype(np.int16);return cv2.GaussianBlur(np.clip((s[...,2]-s[...,0]-4)/38.,0,1).astype(np.float32),(0,0),1.6)
def blend(a,b,m):
    m=cv2.resize(m.astype(np.float32),(1920,804));return cv2.blendLinear(a,b,m,1-m)
def look(x,o,t):
    if o.get('G'):x=cv2.LUT(x,np.clip(255*(np.arange(256)/255)**(1/o['G']),0,255).astype(np.uint8))
    k=(o['c'],o['s'])
    if k==(200,5):
        if t<100:return tone(x,AM,.35)
        return tone(x,NI,.95)
    if k in A:return mul(tone(x,AM,.5),(flick(t)*(1.1-oil(t)*R2)).astype(np.float32))
    if k in M:
        w=warm(x);return blend(cv2.convertScaleAbs(tone(x,AM,.3),alpha=flick(t)),tone(x,BL,.6),w)
    return tone(x,BL,.74 if t<166 else .96)   # once the lamp is out no amber is left until the last shot
# ---- the count: plate 200.5 is locked off, six riders on a clean field
X0=np.array([770,904,1038,1150,1266,1336.]);X1=np.array([926,1022,1138,1226,1314,1384.])
def riders(x,o,j,N,al):
    """al[0..5] = how present each rider is, hindmost first"""
    z=1.01+.035*j/max(N,1);ts=o['a']-SH0+j/24*o['sp'];c=X0+(X1-X0)*np.clip((ts-.3)/3.2,-.1,1.05);c=(c-960)*z+960
    a=int(c[0]-112);b=int(c[5]+62);y0=455;w=b-a;S=x[y0:].astype(np.float32)
    L=S[:,a-60:a].mean(1);R=S[:,b:b+60].mean(1);u=np.linspace(0,1,w,dtype=np.float32)[None,:,None];low=cv2.GaussianBlur(L,(1,9),0)[:,None]*(1-u)+cv2.GaussianBlur(R,(1,9),0)[:,None]*u
    src=S[:,b:b+460];src=np.concatenate([src,src[:,::-1]],1)[:,:w];bg=low+(src-cv2.GaussianBlur(src,(0,0),14))
    e=np.concatenate([[a],(c[1:]*.52+c[:-1]*.48),[b]]);col=np.arange(a,b,dtype=np.float32);m=np.zeros(w,np.float32)
    for i in range(6):
        g=np.clip((col-e[i])/10+.5,0,1)*np.clip((e[i+1]-col)/10+.5,0,1);m+=g*(1-al[i])
    m=np.clip(m,0,1);f=np.clip(np.minimum(col-a,b-1-col)/18,0,1);v=np.clip(np.arange(S.shape[0])/14,0,1)[:,None]*np.clip((S.shape[0]-np.arange(S.shape[0])-60)/30,0,1)[:,None]
    M=(v*(m*f)[None]).astype(np.float32)[...,None];y=x.copy();y[y0:,a:b]=np.clip(S[:,a:b]*(1-M)+bg*M,0,255).astype(np.uint8);return y
from eng import shot
SH0=shot(200,5)[0]
sm=lambda q:float(np.clip(q,0,1)**2*(3-2*np.clip(q,0,1)))
BAR=1.39
FIN=178.6
def follow(y,t):   # her light, a little way behind the sixth rider
    k=sm((t-FIN-8.4)/1.6)
    if k<=0:return y
    px=505+11*(t-FIN-8);py=612+2.5*np.sin(t*4.2);fl=flick(t*1.3)*k;a=max(0,int(px)-430);R=np.s_[250:804,a:int(px)+430]
    X=xx[R]-px;Y=yy[R];r=np.hypot(X,Y-py)
    g=(np.exp(-(r/7)**2)+.62*np.exp(-(r/34)**2)+.26*np.exp(-(r/120)**1.4)*np.clip((430-np.abs(X))/120,0,1)*np.clip((Y-250)/100,0,1))*fl
    p=np.exp(-((X/105)**2+((Y-660)/26)**2))*fl;f=y[R].astype(np.float32);l=f.mean(2,keepdims=True)
    f+=(p[...,None]*(12+l*.55)+g[...,None]*255)*np.array([.20,.62,1.0],np.float32);y=y.copy();y[R]=np.clip(f,0,255).astype(np.uint8);return y
WIN=np.array([103,171,250,307,362,421.])*2
def grade(x,o,t):return follow(x,t) if (o['c'],o['s'])==(200,5) and t>FIN else x   # everything else is done per shot in extra
def extra(x,o,j,N,t):   # the look goes on here, per shot, so dissolves never make colour or brightness jump
    if 'g' in o:o['G']=o.pop('g')
    return look(act(x,o,j,N,t),o,t)
def act(x,o,j,N,t):
    k=(o['c'],o['s']);u=j/24
    if k==(200,5):
        if t<100:   # chorus one: they go, the leader first; the hindmost is left
            al=[1]+[1-sm((u-1.5-.8*(5-i))/.55) for i in range(1,6)]
        else:al=[sm((u-1.8-1.05*(5-i))/.9) for i in range(6)]
        return riders(x,o,j,N,al) if min(al)<1 else x
    if k in FACES and j>N-12:return cv2.convertScaleAbs(x,alpha=max(.3,1-.7*(j-N+12)/10))
    if k==(30,0):   # the whispered count: six lights in her house
        z=1.01+.035*j/max(N,1);s=cv2.resize(x,(480,201),interpolation=cv2.INTER_AREA).astype(np.int16)
        W=cv2.GaussianBlur(cv2.dilate(np.clip((s[...,2]-s[...,0])/22.,0,1).astype(np.float32),np.ones((3,3))),(0,0),2);col=np.arange(480)*4.;c=(WIN-960)*z+960;e=np.concatenate([[-99],(c[1:]+c[:-1])/2,[1100]]);m=np.zeros(480,np.float32)
        for i in range(6):m+=sm((u-1.0-.82*i)/.35)*((col>=e[i])&(col<e[i+1]))
        m=cv2.GaussianBlur(m[None],(5,1),0);W[:95]=0;W*=m
        d=cv2.LUT(cv2.merge([cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)]*3),DARK);return blend(d,x,W)
    if k==(42,0) and t>100:   # the oil is gone
        q=sm((u-1.3)/1.5);q=q*(1-.35*np.exp(-((u-2.1)/.12)**2))
        g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY);d=cv2.LUT(cv2.merge([g]*3),DARK);return cv2.addWeighted(d,q,x,1-q,0)
    return x
_i=np.arange(256)/255.;_v=np.minimum(_i*1.35,.15+.12*_i)
DARK=np.clip(np.stack([_v*330,_v*235,_v*165],-1),0,255).astype(np.uint8)[None]
FACES={(156,6),(183,2),(157,2),(284,7),(184,4)}
