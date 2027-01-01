import numpy as np,subprocess
P='/tmp/claude-0/s/715059960935/scratchpad/';D=P+'s1/work/07/';sr=48000
def d(f,af=None):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,*(['-af',af] if af else []),'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
x,c,m=d(D+'mix.wav'),d(D+'stem_clips.wav'),d(D+'stem_music.wav');s=lambda t:int(t*sr)

G=10**(9.72/20)
y=x.copy();a,b=s(66.5),s(77.54);y[a:b]-=G*m[a:b]                 # old harmonica cue out
env=np.interp(np.arange(len(y))/sr,[57.6,60.4,77.0,77.54,77.541],[1,.45,.35,.35,1]).astype(np.float32);y*=env[:,None]
S=d(P+'mv/a/s8.mp3');d0=49.89+.0;L=s(77.54)-s(57.08);q=S[s(d0):s(d0)+L].copy();f=s(2.2);q[:f]*=np.linspace(0,1,f)[:,None]**1.5;k=s(.03);q[-k:]*=np.linspace(1,0,k)[:,None]
def db(v):return 10*np.log10((v**2).mean()+1e-12)
g=10**((-17.5-db(q[s(4):]))/20);y[s(57.08):s(57.08)+L]+=q*g
print('song gain',round(20*np.log10(g),1),'peak',abs(y).max())
pk=abs(y).max(1);w=s(.004);pk=np.array([0]);y=np.clip(y,-.89,.89)
z=y[s(38):s(92)];subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar','48000','-i','-',P+'mv/grave.wav'],input=z.tobytes())
print([round(db(y[s(t):s(t+2)]),0) for t in range(50,90,2)])
