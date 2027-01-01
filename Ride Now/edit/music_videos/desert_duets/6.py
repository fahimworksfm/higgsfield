# WHITE AS LIME. See ed/6.md. White is the disease: LIME(t) goes from 0 to 1 over the song and drives the whole look.
import numpy as np,cv2
from eng import load,shot,BH,W,FPS
E="""
4.5 188.0 o0 s1
3 138.2 d1.5
3 201.0 d1
3.5 266.0 d.5 g1.15
3 177.2
3 201.2
2 160.6 o1.1 s.9
2 205.5 o.9
2 180.2
2 180.6 o.6
2 138.3
2.5 138.6 g1.2
2.5 205.6 d.5
2 173.4
1.5 182.4 h
2 277.1 o1.6
2.5 118.0 o4.5 s1
3 118.1
2 227.0
2 124.3
1.5 130.5
1.5 121.2
1.5 42.0 d.5
1.5 208.1 o.9
2 201.1 o1.5
2 208.0 o.5
2 72.0
2.5 273.5 o2.2
2.5 31.0 o.2
2.5 293.2 o.9
2.5 268.1 o.5
2 193.2
2.5 185.6 o2.1
2 207.4 o.9
1.5 189.0 h o.5
1 189.1 o1.5
1.5 189.2
1 123.3
1 189.5 o.7
1 266.3
1.5 189.4 o.5
2 189.6 o1.8
1 275.1 o.9
1 190.1 o.9
1 275.0
1 290.0 h
1 290.2 o.8
1 286.4 o.5
3.5 201.4 d.5
2 286.0 o1.2
1.5 290.1 o1.2
2.5 273.3
2.5 273.4 o1.1
2.5 136.1 o1.2
2 277.0 o1.5
3 135.2 d.5
3 178.3 d.5
2.5 292.5 o.6
2 136.3 o.7
2.75 188.0 o0 s.5
E 188.3 s.36 d.75 y0
"""
TITLE=[("WHITE AS LIME",84,"PlayfairDisplay.ttf",452,30)]
TITLE_T=(1.3,6.3);TITLE_BGR=(228,244,244)
VIG=.0;GRAIN=6;HIT=.05;FADE_IN=1.0
QH,QW=BH//4,W//4
S=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
def LIME(t):return float(np.interp(t,[0,23,53,76,112,141,160,175,179,184],[.0,.06,.2,.28,.42,.64,.8,.92,1,2.2]))
# --- plaster: slow fractal noise for the lime that creeps in from the frame edge, and a fine grain for its surface
_r=np.random.default_rng(6);_n=np.zeros((QH,QW),np.float32)
for k,a in((4,.45),(9,.28),(22,.17),(60,.10)):_n+=a*cv2.resize(_r.random((max(2,k*QH//QW+2),k+2)).astype(np.float32),(QW,QH),interpolation=cv2.INTER_CUBIC)
_n=(_n-_n.min())/(_n.max()-_n.min())
_y,_x=np.mgrid[0:QH,0:QW].astype(np.float32);_e=np.maximum(abs(_x/QW-.5)*2,abs(_y/QH-.5)*2*.93);_e=.5*_e+.5*np.sqrt(((_x/QW-.5)*2)**2+((_y/QH-.5)*2)**2)/1.2
CREEP=_e*.75+_n*.45
PL=1-.07*cv2.resize(_n,(QW,QH))-.05*_r.random((QH,QW)).astype(np.float32)
DV=1-.38*np.clip(_e,0,1.1)**2.6          # ordinary dark vignette, used while the world is still dark
LC=np.float32([230,247,245])              # lime white, BGR
MAN=np.zeros((QH,QW),np.float32);cv2.ellipse(MAN,(int(.722*QW),int(.24*QH)),(int(.05*QW),int(.20*QH)),0,0,360,1,-1);cv2.ellipse(MAN,(int(.737*QW),int(.17*QH)),(int(.085*QW),int(.07*QH)),0,0,360,1,-1);cv2.rectangle(MAN,(int(.605*QW),int(.31*QH)),(int(.885*QW),QH),1,-1);MAN=cv2.GaussianBlur(MAN,(0,0),5)
def _sm(v):return v*v*(3-2*v)
def grade(x,o,t):
    wc=LIME(t);w=min(wc,1.05);q=cv2.resize(x,(QW,QH),interpolation=cv2.INTER_AREA);h=cv2.cvtColor(q,cv2.COLOR_BGR2HSV)
    g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;s=h[...,1].astype(np.float32)/255;hu=h[...,0]
    skin=((hu<20)|(hu>172)).astype(np.float32)*S(s,.18,.32)*(1-S(g,.46,.66));skin=cv2.GaussianBlur(skin,(0,0),2)
    if (o['c'],o['s'])==(188,3):skin=skin*float(np.interp(t,[178.7,181.5],[1,.1]))   # eased, so the grade does not jump at the dissolve
    lo=.60-.22*w;p=_sm(S(g,lo,lo+.30))*(1-S(s,.35+.45*w,.75+.45*w))*(1-.85*skin)
    p=np.maximum(p,0);b1=cv2.GaussianBlur(p,(0,0),3);b2=cv2.resize(cv2.GaussianBlur(cv2.resize(p,(QW//4,QH//4),interpolation=cv2.INTER_AREA),(0,0),5.5),(QW,QH))
    # lime crust creeping from the edges, held back by anything dark (men, horses, posts stay dark)
    c=_sm(S(CREEP+wc*.62,1.16,1.36))*S(g,.07+.10*(1-w),.42-.1*w)*(1-.9*skin)*w**.5
    c=cv2.GaussianBlur(c,(0,0),1.2)
    a=np.clip(np.maximum(p*(.30+.55*w),c),0,1);glow=np.clip(b1*(.10+.18*w)+b2*(.16+.42*w),0,.9)*(.30+.70*S(g,.10,.40))
    glow*=1-.6*skin;a=1-(1-a)*(1-glow)
    if (o['c'],o['s'])==(188,3):a=a*(1-.9*float(np.interp(t,[178.6,179.5],[0,1]))*MAN*(1-_sm(S(g,.58,.80))))      # the last man stays dark, the only thing the lime cannot take
    a=cv2.resize(a,(W,BH),interpolation=cv2.INTER_LINEAR)
    sat=.50-.24*w;y=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
    y3=cv2.merge([cv2.LUT(y,_TB),cv2.LUT(y,_TG),cv2.LUT(y,_TR)]);z=cv2.addWeighted(x,sat,y3,1-sat,0)
    z=cv2.LUT(z,_CU)
    k=cv2.resize(1-(1-DV)*(1-.8*w),(W,BH),interpolation=cv2.INTER_LINEAR)
    pl=cv2.resize(PL,(W,BH),interpolation=cv2.INTER_LINEAR)
    ia=(1-a)*k;la=a*pl
    out=cv2.multiply(z.astype(np.float32),cv2.merge([ia,ia,ia]))
    out+=cv2.merge([la*LC[0],la*LC[1],la*LC[2]])
    return np.clip(out,0,255).astype(np.uint8)
_i=np.arange(256,dtype=np.float32)/255
_TB=np.clip(255*(_i*.90+.0),0,255).astype(np.uint8);_TG=np.clip(255*(_i*.985),0,255).astype(np.uint8);_TR=np.clip(255*(_i*1.02+.010*np.sin(np.pi*_i)),0,255).astype(np.uint8)
_CU=np.clip(np.interp(np.arange(256),[0,18,60,128,200,255],[6,24,74,146,214,250]),0,255).astype(np.uint8)
# --- shots built by hand
_C={}
def clip(c,q,a,n,**k):
    if (c,q) not in _C:_C[c,q]=load(c,shot(c,q)[0]+a,n,**k)
    return _C[c,q]
def warp(x,z,ax,ay,bx,by):   # scale z about so that the point (ax,ay) lands on (bx,by); fractions of the frame
    M=np.float32([[z,0,bx*W-z*ax*W],[0,z,by*BH-z*ay*BH]]);return cv2.warpAffine(x,M,(W,BH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def extra(x,o,j,N,t):
    k=(o['c'],o['s'])
    if k==(188,0) and o['b']==0:          # the shut door, a thread of white in the crack, slow push
        d=clip(188,0,.06,30,cy=.4)[0];return warp(d,1.30+.30*j/N,CX,.55,IX,.55)   # the crack of light is the I of LIME
    if k==(188,0):                        # the same door, last time: held shut, thrown open, him in the light; pushes until the door is the next door
        F=clip(188,0,.06,30,cy=.4);s=j/FPS;u=min(1,j/N);f=max(0,s-DOOR_T)*FPS*.45;f0=(N/FPS-DOOR_T)*FPS*.45;f=min(len(F)-1,f if f<f0 else f0+(f-f0)*.15)
        i=int(f);r=f-i;d=F[i] if r<.05 or i+1>=len(F) else cv2.addWeighted(F[i],1-r,F[i+1],r,0)
        v=u*u*(3-2*u);return warp(d,1.18+.35*v,.72,.55,.62+.19*v,.55)
    if k in((178,3),(277,1)):             # the white beside my brother is not empty: faint in chorus 1, plain in the last verse
        late=k[0]==178;F=clip(118,1,.4,126,w=W//2,h=BH//2,cy=.4);g=F[min(j,len(F)-1)];g=cv2.cvtColor(cv2.flip(g,1) if late else g,cv2.COLOR_BGR2GRAY)
        m=cv2.resize(1-np.clip((g.astype(np.float32)-30)/110,0,1),(W,BH));al=(.85 if late else .62)*float(np.clip((j/N-.1)/.5,0,1))
        m=cv2.GaussianBlur(m,(0,0),3)*al*(_LEFT if late else _RIGHT);return np.clip(x*(1-m[...,None]),0,255).astype(np.uint8)
    if k==(201,2):                        # the only white thing in the night
        y=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype(np.float32);m=cv2.GaussianBlur(S(y,30,88),(0,0),2)[...,None]
        x=cv2.LUT(x,_G15);y=255*(y/255)**.42*1.0;return np.clip(x*(1-m)+y[...,None]*np.float32([.98,1,.99])*m,0,255).astype(np.uint8)
    return x
_G15=np.clip(255*(np.arange(256)/255)**(1/1.5),0,255).astype(np.uint8)
CX,IX=.709,.642
DOOR_T=1.5
_LEFT=np.tile(1-S(np.arange(W,dtype=np.float32)/W,.42,.56),(BH,1)).astype(np.float32);_RIGHT=np.tile(S(np.arange(W,dtype=np.float32)/W,.46,.58),(BH,1)).astype(np.float32)
