# WHITE AS LIME, Toofan's video. See ed/8.md. Half of him was dark and went into the ground; the white half still walks.
import numpy as np,cv2
from eng import load,shot,BH,W,FPS
E="""
5 249.5 o0 y.7
3 138.1 d1 g1.5
3 209.2 d.5 g1.2
2.5 207.1 o1.1 d.5 g1.1
2.5 200.1 o1.2 d.5
3 138.2 o.4 g1.25
3 138.6 d.5 g1.4
3 264.5 o0 s1 g1.25
3 138.3 g1.2
3 138.0 d.5 g1.4
3 138.4 d1 g1.3
3 249.0 d1
2.5 249.1 h
2.5 249.2 o.65 s1
1 132.6
2 249.3 o.45 s1
1.5 249.3 o3.75 s1
3 249.4
3.5 249.5 d.5 y.7
3 208.6 d.5 g1.3
2 208.4 o1.8 g1.3
2 208.5 g1.2
2.5 119.1 o.7
2.5 211.5 o.4
2.5 76.1
3 211.6 o.3
1.5 211.0 o.6
2 211.1
2.5 76.2 o.2
2 174.3
1.5 266.5 h o.2
1.5 174.1 o.6
1.5 174.2 o.9
2 176.2 h o.6
1.5 174.4 o1
2 176.3 o.2
2.5 174.5 o.2
2 176.5 o0
2 176.6 o.4
2 175.1 o.7
1.5 175.2 o1.6
2.5 177.3 d.5
3 178.1
2 178.2 o1.2
2 182.0 o.4
2 182.2 o.2
2.5 182.4 g1.2
2.5 264.3 o1
2 139.1 d.5
1.5 150.5 o.2
2.5 150.6 o0 s1
2 178.5 d.5
1.5 200.0 o1 d.5
E 249.5 o0 s.4 d1 y.7
"""
TITLE=[(" ",20,"PlayfairDisplay.ttf",452,0)];TITLE_T=(1.6,1.7)   # the title is drawn in overlay, left of the tree
VIG=.55;GRAIN=5;HIT=.04;FADE_IN=1.6
S=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
def ss(v,a,b):
    v=S(v,a,b);return v*v*(3-2*v)
_i=np.arange(256,dtype=np.float32)/255
lut=lambda y:np.clip(255*y,0,255).astype(np.uint8)
cur=lambda *p:np.interp(_i,[a for a,_ in p],[b for _,b in p])
# ---- the two worlds. WARM = with him, true colour. PALE = without him, colour drained to silver.
_w=cur((0,.02),(.12,.135),(.5,.55),(.82,.84),(1,.95));WARM=np.dstack([lut(_w*.95),lut(_w),lut(_w**.97*1.01)])
_p=cur((0,.06),(.10,.19),(.35,.50),(.7,.79),(1,.94));PALE=np.dstack([lut(_p*1.0),lut(_p),lut(_p*.935)])
LIME=np.float32([226,244,246])
def warm(x,sat=1.12):
    y=cv2.cvtColor(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);z=cv2.LUT(cv2.addWeighted(x,sat,y,1-sat,0),WARM)
    b=cv2.GaussianBlur(cv2.resize(z,(W//8,BH//8),interpolation=cv2.INTER_AREA),(0,0),6);return cv2.addWeighted(z,1,cv2.resize(cv2.subtract(b,(150,150,150,0)),(W,BH)),.22,0)
def pale(x,sat=.30):
    y=cv2.cvtColor(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.LUT(cv2.addWeighted(x,sat,y,1-sat,0),PALE)
def shine(z,m,k=1.0,halo=.55):      # lay lime white light where m (0..1, full size) is, with a soft halo round it
    q=cv2.resize(m,(W//8,BH//8),interpolation=cv2.INTER_AREA);h=cv2.resize(cv2.GaussianBlur(q,(0,0),2.2)*.6+cv2.GaussianBlur(q,(0,0),9)*.9,(W,BH))*halo
    a=np.clip(m*k+h*k*(1-m),0,1);a=cv2.merge([a,a,a]);return np.clip(z*(1-a)+a*LIME,0,255).astype(np.uint8)
# ---- Toofan, cut out of 211.6: his shape, and inside it only what is white
POLY=np.int32([(560,120),(480,130),(400,150),(330,190),(302,240),(292,310),(297,380),(282,440),(302,560),(350,660),(362,700),(360,760),(385,790),(430,802),(432,792),(408,740),(406,645),(422,645),(428,695),(440,735),(475,772),(520,774),(521,760),(480,715),(458,660),(440,610),(455,560),(478,470),(518,410),(600,415),(700,441),(838,436),(855,470),(848,540),(836,610),(832,680),(850,698),(872,698),(885,722),(918,720),(922,708),(893,670),(903,590),(933,510),(982,430),(1026,320),(1058,270),(1138,182),(1185,210),(1215,250),(1252,250),(1260,210),(1240,130),(1224,70),(1232,18),(1200,40),(1132,16),(1122,42),(1000,92),(930,122),(872,102),(862,58),(832,72),(822,112),(740,126),(690,78),(652,74),(652,95),(602,97)])
BX=(262,0,1282,804)
TACK=np.int32([(550,135),(560,108),(600,88),(640,60),(700,62),(745,112),(815,100),(820,45),(870,45),(885,95),(945,170),(950,262),(915,275),(915,480),(840,470),(835,360),(800,350),(800,470),(730,465),(755,290),(620,225),(600,150)])   # saddle and straps stay out of the ghost
_G={}
def horse():      # 48 quiet frames (ears, tail, head), half size: [colour, shape, white]
    if 'h' not in _G:
        m=np.zeros((BH,W),np.uint8);cv2.fillPoly(m,[POLY],255,cv2.LINE_AA);m=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),np.uint8)),(0,0),2.2);me=cv2.GaussianBlur(cv2.erode(m,np.ones((9,9),np.uint8)),(0,0),2.5);tk=np.zeros_like(m);cv2.fillPoly(tk,[TACK],255,cv2.LINE_AA);tk=cv2.GaussianBlur(tk,(0,0),3)
        x0,y0,x1,y1=BX;sz=((x1-x0)//2,(y1-y0)//2);m=cv2.resize(m[y0:y1,x0:x1],sz,interpolation=cv2.INTER_AREA).astype(np.float32)/255;tk=cv2.resize(tk[y0:y1,x0:x1],sz,interpolation=cv2.INTER_AREA).astype(np.float32)/255;me=cv2.resize(me[y0:y1,x0:x1],sz,interpolation=cv2.INTER_AREA).astype(np.float32)/255;R=[]
        for f in load(211,shot(211,6)[0]+2.6,48,cy=.3):
            c=cv2.resize(f[y0:y1,x0:x1],sz,interpolation=cv2.INTER_AREA);h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);g=h[...,2].astype(np.float32)
            w=S(g,90,185)*(1-S(h[...,1].astype(np.float32),95,140))*(1-tk)*me;b=cv2.GaussianBlur(w,(0,0),3.5);R.append((c,m,m*np.clip(cv2.GaussianBlur(w,(0,0),1)*(.25+.72*g/255)+.22*b+.13*(.5+g/200),0,1)))   # white hide, its glow, and a breath of mist for the rest of him
        _G['h']=R
    return _G['h']
def toofan(j,cx,fy,ht,flip=False,sp=.5):   # he stands with his hoofs at (cx,fy), ht pixels high -> colour, shape, white (full frame)
    R=horse();k=j*sp%(2*len(R)-2);k=k if k<len(R) else 2*len(R)-2-k;c,m,w=R[int(k)];s=ht/402.;ww=c.shape[1]
    M=np.float32([[-s if flip else s,0,cx+(s*ww/2 if flip else -s*ww/2)],[0,s,fy-s*400]]);P=lambda v:cv2.warpAffine(v,M,(W,BH),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
    return P(c),P(m),P(w)
def push(x,z,ax,ay):   # zoom z that keeps the point (ax,ay) where it is, in fractions of the frame
    M=np.float32([[z,0,(1-z)*ax*W],[0,z,(1-z)*ay*BH]]);return cv2.warpAffine(x,M,(W,BH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
_O={}
def oak(x,u):      # the same tree with nobody under it; only the patch where they stood is rebuilt (locked camera: left of the seam from the first frame, right of it from the last), leaves and grass stay alive
    if not _O:
        a=shot(249,5)[0];A=load(249,a+.05,1,cy=.7)[0];B=load(249,a+4.9,1,cy=.7)[0].copy();B[:,:1407]=A[:,:1407];B[:,1399:1415]=(A[:,1399:1415].astype(np.float32)*.5+B[:,1399:1415]*.5).astype(np.uint8);_O['p']=B
        m=np.zeros((BH,W),np.float32);m[622:748,1262:1548]=1;m=cv2.GaussianBlur(m,(0,0),7);_O['m']=cv2.merge([m]*3)
    x=push(x,1/(1.01+.035*u),.5,.5);return (x*(1-_O['m'])+_O['p']*_O['m']).astype(np.uint8)   # undo the engine's small zoom first
def region(x,x0,y0,x1,y1,lo,hi,sat=300):   # bright hide inside a soft box
    h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV);b=np.zeros((BH//4,W//4),np.float32);b[int(y0*BH/4):int(y1*BH/4),int(x0*W/4):int(x1*W/4)]=1
    return S(h[...,2].astype(np.float32),lo,hi)*(1-S(h[...,1].astype(np.float32),sat-30,sat))*cv2.resize(cv2.GaussianBlur(b,(0,0),5),(W,BH))
_BK=np.clip(255*(.06+.48*_i**1.1),0,255).astype(np.uint8)   # he stands against the sun
_DK=np.clip(255*(_i**1.6)*.74,0,255).astype(np.uint8)
PALES={(138,1),(209,2),(207,1),(200,1),(138,2),(138,3),(138,6),(264,5),(138,0),(138,4),(264,3),(139,1),(200,0)}
YG=np.arange(BH,dtype=np.float32)[:,None]
def stand(z,j,cx,fy,ht,k,flip=False,grass=.10,halo=.45,soft=0):   # the ghost stands in a pale shot, hoofs lost in the grass
    _,_,w=toofan(j,cx,fy,ht,flip);w=cv2.GaussianBlur(w,(0,0),soft) if soft else w;return shine(z,w*(1-S(YG,fy-ht*grass,fy)),k,halo*k)
def extra(x,o,j,N,t):
    k=(o['c'],o['s']);b=o['b'];u=j/N;s=j/FPS
    if k==(249,5) and b==0:return push(pale(cv2.LUT(oak(x,u),_DK)),1.03+.05*u,.72,.9)
    if k==(249,5) and b>100:            # the end: nobody, then the white of him, then all of him, and the colour comes back
        p=oak(x,u);c,m,w=toofan(j,1352,750,112,True,.45);pg=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY).astype(np.float32);pg-=cv2.GaussianBlur(pg,(0,0),4);g=1-.97*ss(YG+pg*.9,718,747);full=float(ss(s,3.9,6.7));gh=float(ss(s,1.0,3.0))
        z=pale(cv2.LUT(p,_DK));wr=cv2.convertScaleAbs(warm(p,.9)*np.float32([1.02,.965,1.0]))
        if full>0:
            mm=cv2.merge([m*g*full]*3);wr=np.clip(wr*(1-mm)+cv2.GaussianBlur(cv2.LUT(c,_BK),(0,0),1.1)*np.float32([.64,.86,1.04])*mm,0,255).astype(np.uint8)
            z=cv2.addWeighted(z,1-full,wr,full,0)
        z=shine(z,w*g,gh*(1-.45*full),.5*gh*(1-.5*full));v=float(ss(s,0,9));return push(z,1.03+1.22*v,.735,.95)
    if k in PALES:
        z=pale(x)
        if k==(138,2):z=stand(z,j,640,612,120,float(ss(u,.12,.6)))
        if k==(138,0):z=stand(z,j,760,690,330,float(ss(u,.05,.45))*.95,True)
        if k==(138,3):z=shine(z,region(x,.745,.16,.93,.98,165,215),.9,.45)
        if k==(138,6):z=shine(z,region(x,.772,.82,.828,.94,85,135),1,.9)
        if k==(207,1):z=push(z,1.62+.06*u,1.0,1.0)   # the cord on his wrist is Toofan's own tail hair
        if k==(139,1):                   # him in the water: upside down, broken by the ripples
            _,_,w=toofan(j,880,640,600);w=cv2.flip(w,0);g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype(np.float32);d=cv2.GaussianBlur(g,(0,0),5)-cv2.GaussianBlur(g,(0,0),30)
            X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(BH,dtype=np.float32));w=cv2.remap(w,(X+d*1.1+4*np.sin(Y/13+s*3)).astype(np.float32),(Y-60+d*.8).astype(np.float32),cv2.INTER_LINEAR);w=cv2.GaussianBlur(w,(0,0),2.2)
            z=shine(cv2.addWeighted(z,.72,z,0,0),w,.8*float(ss(u,.0,.5)),.3)
        return z
    drain=float(np.interp(t,[141,150,160],[1.0,.72,.35])) if 140<t<161 or k==(182,4) else .6 if k==(178,5) else .85 if 78<b<95 else 1.05
    z=warm(x,drain)
    if k==(266,5):z=push(z,1.42+.04*u,.42,.0)   # the fire only: the figure in the doorway stays out of frame
    return z
def grade(x,o,t):return x
from eng import textimg,over,H
_T={}
def overlay(c,t):
    u=float(ss(t,1.5,2.7)*(1-ss(t,5.7,6.7)))
    if u:
        if not _T:
            F="/home/user/higgsfield/Ride Now/edit/fonts/PlayfairDisplay.ttf";k,a=textimg(["WHITE AS LIME"],74,F,(242,240,226),y=430,track=16);M=np.float32([[1,0,-385],[0,1,0]]);_T['a']=cv2.warpAffine(a,M,(W,H))[...,None];_T['c']=np.full((H,W,3),(226,240,242),np.float32)
        c=over(c,(_T['c'],_T['a']),u)
    return c
