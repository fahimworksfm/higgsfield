# Builds the wall LUTs. Lab hue-keyed: skin (hue under T) is untouched by construction.
import numpy as np,json
N=65
g=np.linspace(0,1,N); b,gr,r=np.meshgrid(g,g,g,indexing="ij"); P=np.stack([r,gr,b],-1).reshape(-1,3)
M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]);W=np.array([.95047,1,1.0883]);M=M/M.sum(1,keepdims=True)*W[:,None]
def ss(x,a,c): t=np.clip((x-a)/(c-a),0,1); return t*t*(3-2*t)
def tolab(P):
    c=np.where(P<=.04045,P/12.92,((P+.055)/1.055)**2.4); x=c@M.T/W
    f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116); return 116*f[:,1]-16,500*(f[:,0]-f[:,1]),200*(f[:,1]-f[:,2])
def torgb(L,a,b):
    fy=(L+16)/116; f=np.stack([fy+a/500,fy,fy-b/200],-1); x=np.where(f**3>.008856,f**3,(f-16/116)/7.787)*W
    c=np.clip(x@np.linalg.inv(M).T,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def make(name,T,keep,chroma,dark,cool,hi,coolmax=45):
    L,a,b=tolab(P); h=np.degrees(np.arctan2(b,a))%360; C=np.hypot(a,b)
    w=ss(h,T,T+12)*(1-ss(h,*hi))              # sunlit yellow-green stone; the green gamchha (over 120) kept
    h2=np.where((h>T)&(h<180),h-(h-T)*(1-keep)*(1-ss(h,*hi)),h)
    C2=C*(1+(chroma-1)*w); L2=L*(1+(dark-1)*w*ss(C,3,9))
    k=ss(h,150,180)*(1-ss(h,275,300))*(1-ss(L,coolmax-15,coolmax)); C2=C2*(1+(cool-1)*k)   # teal/blue shade only
    q=torgb(L2,C2*np.cos(np.radians(h2)),C2*np.sin(np.radians(h2)))
    same=(np.abs(h2-h)<1e-9)&(np.abs(C2-C)<1e-9)&(np.abs(L2-L)<1e-9); q[same]=P[same]
    with open(name+".cube","w") as f:
        f.write(f"LUT_3D_SIZE {N}\n"); np.savetxt(f,q,"%.6f")
make("wall_wide",76,.5,1,1,.62,(105,160))
make("wall_sun",74,.3,.9,.97,.6,(100,145))
make("wall_rakib",76,.45,.95,.92,1,(110,185))
make("wall_dusk",80,.4,.85,.97,1,(110,170))
