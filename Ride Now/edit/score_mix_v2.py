import subprocess, numpy as np, wave, json, sys
SR=48000
def dec(p,ch=2):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
def build(base_video, cues, speech, out_wav, music_wav=None):
    base=dec(base_video); n=len(base); mus=np.zeros_like(base)
    for f,st,tf,L,g,fi,fo in cues:
        m=dec(f)[int(tf*SR):int((tf+L)*SR)]*10**(g/20)
        a=max(1,int(fi*SR)); b=max(1,int(fo*SR)); m[:a]*=np.linspace(0,1,a)[:,None]; m[-b:]*=np.linspace(1,0,b)[:,None]
        i0=int(st*SR); k=min(len(m),n-i0); mus[i0:i0+k]+=m[:k]
    duck=np.ones(n,np.float32)
    for s,e in speech: duck[max(0,int((s-0.3)*SR)):min(n,int((e+0.3)*SR))]=10**(-8/20)
    k=int(0.25*SR); duck=np.convolve(duck,np.ones(k)/k,'same').astype(np.float32); mus*=duck[:,None]
    mix=base+mus; pk=float(np.max(np.abs(mix)))
    if pk>0.95: g=0.95/pk; mix*=g; mus*=g
    def wr(p,y):
        with wave.open(p,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    wr(out_wav,mix)
    if music_wav: wr(music_wav,mus)
    return pk
S="/tmp/claude-0/s/715059960935/scratchpad/score2/"
E1=[(S+"s1_hist.mp3",12.8,0,8,-9,0.6,2.5),(S+"s1_dawn.mp3",16.3,0,30.8,-8,1.5,2.5),(S+"s1_poster.mp3",52.1,0,6,2,0.1,1.5),
    (S+"s1_cello.mp3",81.6,0,6,-6,0.2,1.5),(S+"s1_chase.mp3",87.1,0,35,-10,0.3,0.4),(S+"s1_rim.mp3",133.5,0,17,2,0.5,3.0),(S+"s1_stinger.mp3",143.86,0,12,-6,0.3,1.0)]
E1speech=[[57.0,58.6],[60.7,61.9],[63.2,67.6],[69.6,70.4],[75.9,79.6],[82.0,84.0],[86.3,87.4],[108.6,109.3],[122.6,125.7],[127.6,130.2],[141.1,142.9]]
OLD=[(S+"o1_camp.mp3",0.0,0,18,-7,0.3,2.0),(S+"o2_canyon.mp3",19.6,0,34,-9,0.3,2.0),(S+"o3_mizan.mp3",53.35,0,30,-5,1.0,2.0),
     (S+"o4_mission.mp3",84.9,0,23.5,-1,1.0,1.5),(S+"o5a_ridge.mp3",107.9,0,48,-11,0.5,3.0),(S+"o5b_brother.mp3",156.0,0,42,3,1.0,3.0),
     (S+"o7_stampede.mp3",238.9,0,33.6,-7,0.5,0.3),(S+"o8_end.mp3",272.4,0,10,-6,0.3,1.5)]
OLDspeech=[[u['start'],u['end']] for u in json.load(open('/tmp/claude-0/s/715059960935/scratchpad/clip2/utterances.json'))]
J=[("rk/E1V1_clone_voices_rakibnew.mov",E1,E1speech,"Ep1_E1V1_CLONE_newscore"),("rk/E1V1_noclone_voices_rakibnew.mov",E1,E1speech,"Ep1_E1V1_NOCLONE_newscore"),
   ("clip2/out/RideNow_oldcut_clonevoices_v4.mp4",OLD,OLDspeech,"OldCut_CLONE_newscore"),("/mnt/user-data/uploads/002103de-09d3-4e58-b0d2-67b595462c20/lv_0_20261219050434.mp4",OLD,OLDspeech,"OldCut_NOCLONE_newscore")]
for v,c,sp,name in [j for j in J if j[3].startswith("Ep1")]:
    pk=build(v,c,sp,f"final4/{name}_AUDIO.wav", f"final4/{name.split('_')[0]}_SCORE_stem.wav" if 'NOCLONE' in name else None)
    print(name,'peak',round(pk,2))
