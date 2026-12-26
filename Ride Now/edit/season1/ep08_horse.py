"""Mizan's horse stays white in the chase: tracked soft region per frame x colour condition -> grey, lifted. Writes edl/ep08_<shot>_white.mkv (picture before the shot's own grade).
python3 plan/ep08_horse.py [shot ...]   from W; needs tmp/ed08/h/trk.json (tmp/ed08/ht.py) for side, side2"""
import sys,json,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFilter
sys.path.insert(0,'tmp/ed08'); from hx import raw
W,H=1920,1080; c01=lambda x:np.clip(x,0,1); st=lambda x,a,b:(lambda t:t*t*(3-2*t))(c01((x-a)/(b-a)))
def bl(a,f,s=1.,o=0.): return np.asarray(Image.fromarray(np.clip(a*s+o,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(f)),np.float32)/s-o/s
def poly(P,f):
    m=Image.new('L',(W+600,H+600),0); ImageDraw.Draw(m).polygon([(float(x)+300,float(y)+300) for x,y in P],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(f)).crop((300,300,300+W,300+H)),np.float32)/255
def rs(P,n=72):
    P=np.array(P+[P[0]],float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,d[-1],n,endpoint=False); return np.stack([np.interp(t,d,P[:,k]) for k in(0,1)],1)
def key(K,i):
    k=sorted(K); a=max([x for x in k if x<=i] or [k[0]]); b=min([x for x in k if x>=i] or [k[-1]]); w=0 if a==b else (i-a)/(b-a); return rs(K[a])*(1-w)+rs(K[b])*w
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
TR=json.load(open('tmp/ed08/h/trk.json')) if True else None
ALL=[(262,440),(330,345),(395,362),(430,394),(455,414),(520,428),(600,446),(640,432),(700,445),(750,452),(850,468),(945,510),(945,615),(800,625),(790,655),(320,655),(320,585),(395,530),(385,490),(255,512)]
CORE=[(425,515),(470,430),(610,475),(650,458),(705,470),(722,510),(705,548),(650,548),(600,548),(540,566),(440,560)]
# every 3rd frame (0 = 7.9 s): tail below the grass line from x1 to x2, its tip x,y; right edge of the hind legs at the grass line and at y 600
TL={0:(830,875,890,592,745,778),3:(845,885,890,578,750,770),6:(800,890,880,553,705,690),9:(815,878,858,574,735,765),12:(815,860,858,585,755,805),15:(820,860,845,551,695,700),18:(775,832,808,566,702,706),
21:(795,845,845,582,735,790),24:(800,850,845,553,680,688),27:(755,830,790,563,672,672),30:(790,835,825,590,697,767),33:(780,820,805,551,673,665),36:(730,800,775,563,640,640),39:(772,807,805,578,702,742),
42:(763,813,790,573,688,682),45:(738,823,808,551,662,655),48:(790,825,828,578,720,760),51:(788,820,812,565,724,702),54:(752,832,820,551,682,645),57:(780,820,818,576,712,750),60:(803,838,820,578,736,722),
63:(789,865,850,565,692,668),66:(795,845,850,592,730,760),74:(800,870,825,571,697,700),77:(833,873,872,597,755,808),80:(842,902,885,570,752,747),83:(787,892,830,571,702,705),86:(835,905,910,598,780,825),
89:(858,908,908,595,779,772),92:(797,927,870,574,735,730),95:(876,951,950,598,811,846),98:(907,962,965,588,838,836),101:(833,993,900,567,776,770),104:(905,1000,990,592,845,875),107:(965,1015,1012,598,868,890),
110:(885,1025,960,565,838,815),113:(915,1025,990,590,880,915),116:(969,1024,1020,605,919,925),119:(937,1027,1025,595,852,845),122:(900,1020,980,596,850,885)}
for k,l0,l1 in((58,738,785),(88,790,832),(106,868,925),(31,705,752),(40,704,745),(49,738,778),(50,732,750),(59,745,782),(96,825,880),(97,828,870),(115,910,945)): TL[k]=tuple(np.interp(k,sorted(TL),[TL[z][j] for z in sorted(TL)]) for j in range(4))+(l0,l1)
def hor(f):
    a=f[2][480:620,20:180].mean(1)-128; return 480+int(np.argmax(a>5))
HZ={}
def side(f,i,off):
    q=i+off; dx=np.mean([TR[k][q][0] for k in(0,1)]); dy=np.mean([TR[k][q][1] for k in(0,1)])
    HZ[q]=hor(f) if q not in HZ else HZ[q]; g=[HZ[k] for k in range(q-3,q+1) if k in HZ]; hz=float(np.mean(g))
    ks=sorted(TL); xa,xb,tx,ty,l0,l1=[np.interp(q,ks,[TL[k][j] for k in ks]) for j in range(6)]
    U=bl(f[1]-128,2,4,128); V=bl(f[2]-128,2,4,64); r=U+V
    warm=st(V,3,8)*c01((-3-U)/3)
    body=poly([(x+dx,y+dy) for x,y in ALL],5); core=poly([(x+dx,y+dy) for x,y in CORE],6)
    up=body*st(xx,xb+34,xb+14); low=st(yy,hz-15,hz-9); pink=st(r,-.7,2.6)
    tail=poly([(xa-5,hz-26),(xb+7,hz-26),(xb+5,hz+2),(tx+9,ty+3),(tx-8,ty+5),(xa-5,hz+4)],3.5)*st(r,-2.5,1.)
    legs=poly([(300+dx,hz-40),(l0+12,hz-40),(l0+16,hz+4),(l1+14,602),(l1+14,680),(300+dx,680)],4)*pink*c01((13-r)/3.5)*(1-st(yy,592+dy,645+dy))
    m=warm*(up*(1-low)+low*np.maximum(np.maximum(tail,legs),core))
    m=bl(m,1.2,255); return m,m
LK={0:(260,795),2:(255,790),4:(365,705),6:(420,635),8:(358,680),10:(245,770),12:(215,745),14:(300,665),16:(360,590)}
HEAD=[(-78,232),(-15,215),(30,260),(60,700),(-60,560),(-120,490),(-200,425),(-218,372),(-130,280)]
EAR=[(0,-26),(56,50),(74,140),(62,225),(0,280),(-40,222),(-64,130),(-56,45)]
TOP=[(45,20),(120,60),(210,120),(300,190),(300,240),(150,215),(40,260)]
NECK=[(-10,330),(30,240),(70,212),(120,190),(190,176),(290,205),(420,275),(700,420),(700,760),(-40,760)]
def looks(f,i,off):
    k=sorted(LK); ex,ey=[np.interp(i,k,[LK[z][j] for z in k]) for j in(0,1)]; at=lambda P:[(x+ex,y+ey) for x,y in P]
    Y=bl(f[0],3); U=bl(f[1]-128,4,4,128); V=bl(f[2]-128,4,4,64)
    warm=st(V-U,3,10)
    fur=np.maximum(poly(at(NECK),9),poly(at(HEAD),8)*st(Y,86,108)); ear=np.maximum(poly(at(EAR),5),poly(at(TOP),12)*.8)
    mane=poly([(ex+50,ey-70),(ex+700,ey-120),(ex+700,ey+420),(ex+300,ey+260),(ex+50,ey+190)],25)*st(Y,112,146)*c01((22-V)/7)
    d=np.maximum(np.maximum(fur,ear),mane*.8)*warm; l=np.maximum(fur*(1-.6*mane),ear*.6)*warm
    return bl(d,2,255),bl(l,3,255)
LP={0:[(1790,370),(1930,370),(1930,560),(1790,520)],3:[(1710,325),(1930,325),(1930,600),(1780,592),(1710,500)],6:[(1560,280),(1930,280),(1930,600),(1760,645),(1640,640),(1560,480)],
9:[(1390,190),(1560,190),(1930,380),(1930,575),(1800,590),(1660,672),(1520,640),(1490,500),(1390,400)],12:[(1180,70),(1420,70),(1790,400),(1810,560),(1790,605),(1680,668),(1600,645),(1560,560),(1520,614),(1430,612),(1300,515),(1180,300)],
15:[(920,-20),(1200,-20),(1510,240),(1730,480),(1715,650),(1590,672),(1475,490),(1300,485),(1040,485),(920,250)],18:[(580,-20),(1100,-20),(1610,320),(1610,460),(1560,552),(1440,552),(1330,470),(1230,425),(980,415),(730,415),(580,150)],
21:[(180,-20),(1200,-20),(1470,330),(1430,445),(1290,485),(1100,485),(990,380),(650,350),(290,425),(180,120)],24:[(-20,-20),(810,-20),(1220,330),(1160,410),(900,460),(690,450),(600,330),(-20,395)],
27:[(-20,-20),(570,-20),(910,325),(860,360),(560,310),(300,425),(60,498),(-20,498)],30:[(-20,-20),(340,-20),(550,290),(480,325),(200,265),(-20,190)],33:[(-20,-20),(40,-20),(120,150),(100,200),(0,200),(-20,100)]}
def leap(f,i,off):
    if i>33: z=np.zeros((H,W),np.float32); return z,z
    U=bl(f[1]-128,3,4,128); V=bl(f[2]-128,3,4,64); P=poly(key(LP,i),6)*(1-.85*c01((i-31)/3)); m=P*st(V-U,1.5,7)*st(V,-1.5,2.5)
    g=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((W//2,H//2),Image.BILINEAR).filter(ImageFilter.MaxFilter(11)).resize((W,H),Image.BILINEAR),np.float32)/255
    return bl(m,1.2,255),bl(np.maximum(m,g*P),3,255)               # lift runs past the blurred edge; the curve leaves the sky's own tone alone
S=dict(side=(side,0),side2=(side,74),looks=(looks,0),leap=(leap,0))
GAIN=dict(side=(.66,.80),side2=(.66,.80),looks=(.70,.80),leap=(.62,.82))   # curve: power, fixed point (nothing brighter than it moves)
def tone(n,f,m,l):
    y,u,w=(f[k].astype(np.float32) for k in range(3)); t=np.maximum((y-16)/219,0); g,T=GAIN[n]
    up=np.where(t<T,T*(t/T)**g,t); up=t+(up-t)*st(bl(y,3),34,74)     # black leather stays black
    y2=16+219*up; k=1-.87*m; return np.stack([y*(1-l)+y2*l,128+(u-128)*k,128+(w-128)*k])
if __name__=='__main__':
    for n in sys.argv[1:] or S:
        fn,off=S[n]; v=raw(n); o=f'edl/ep08_{n}_white.mkv'
        e=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','yuv444p','-s','1920x1080','-r','24','-i','-','-threads','2','-c:v','libx264','-preset','veryfast','-crf','8','-pix_fmt','yuv444p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE)
        for i in range(len(v)):
            m,l=fn(v[i].astype(np.float32),i,off); e.stdin.write(np.clip(tone(n,v[i],c01(m),c01(l))+.5,0,255).astype(np.uint8).tobytes())
        e.stdin.close(); e.wait(); print(o,len(v),flush=True)
