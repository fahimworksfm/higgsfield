#!/usr/bin/env python3
"""Episode 2, the cut after Fahim's notes of 31 Dec 2026: ep02_with_fishing.json -> ep02.json, plus two cues.
No fishing, no "Bhoy peli na"; Rakib and Toofan at the cliff; "Says who?", the quarrel and the ride out from the locked v15
(src/lockE2.mp4 = v15 picture + its sound without music); horses drink and food is shared after the quarrel; dark score; the history card stands between the dust and the river, with hooves growing under it; a scene after the end card."""
import json,sys,subprocess
import numpy as np
W=sys.argv[1]; P=W+"/../"; e=json.load(open(W+"/edl/ep02_with_fishing.json")); S={s["name"]:s for s in e["shots"]}
def new(name,clip,a,b,**k): return dict(name=name,clip=clip,**{"in":a,"out":b},**k)
def lock(name,a,b,**k): return new(name,"lockE2",round(a-.004,4),round(b-.004,4),bed=None,**k)
def L(at,to,who,text): return dict(at=at,to=to,who=who,text=text)
R="abd5e6fb"; O="94fa37a2"
S["race1"]["fin"]=10
cliff=[new("shade",R,25.2,29.7),new("bread",R,.55,3.35),new("steal",R,3.6,6.7),new("whistle",O,1.2,5.3),new("comb",O,13.3,16.5),new("watch",O,17.3,19.7),
 new("splash",O,20.7,22.9),new("smile",O,23.1,28.4),S["hoof"],new("girth",R,20.35,24.6),S["gur"],S["dust"]]
card=[dict(name="history",clip="histcard",**{"in":0.25,"out":6.4},speed=.85,mute=True,bed=None)]
says=[lock("gallopin",25.8333,28.7083),lock("wrongway",28.7083,31.25,lines=[L(29.21,30.73,"Rakib","You're riding the wrong way, bhai.")]),lock("sayswho",31.25,34.5417,lines=[L(33.0,33.85,"Fahim","Says who?")]),
 lock("thirty",34.5417,37.7917,tail=.85,lines=[L(35.56,36.58,"Rakib","Says thirty riders."),L(37.55,38.5,"Rakib","And a white horse.")])]
quarrel=[lock("glasses",106.9167,110.75),lock("left1",110.75,113.1667,tail=.02,lines=[L(111.2,112.95,"Rakib","You left Apurbo with Mizan, Fahim.")]),
 lock("alive",113.1667,115.875,lead=.02,lines=[L(113.31,113.97,"Rakib","Twelve years."),L(114.8,115.63,"Fahim","I left him alive.")]),lock("left2",115.875,118.9583,lines=[L(117.24,117.8,"Rakib","You left him.")]),
 lock("takesit",118.9583,120.6667),lock("sideeye",120.6667,126.1667),
 dict(S["share"],grade="eq=saturation=0.9:gamma=0.97"),lock("fahimalone",126.1667,129.75),lock("sugar",129.75,132.9)]
out=[lock("out1",152.9167,154.125),lock("out2",154.125,157.625),lock("out3",157.625,164.5417),lock("sees",164.5417,167.25),lock("waiting",167.25,171.75),lock("whitehorse",171.75,177.6667),
 lock("myletter",177.6667,181.0833,lines=[L(178.57,179.6,"Udoy","Ammar chithi.")])]
tag=[dict(black=.8,name="black2"),lock("rubble",192.0,197.9,fin=14),new("prints","bb5c3931",5.4,8.0,bed="b_prairie",grade="eq=gamma=1.35:contrast=1.05"),new("ears","bb5c3931",13.95,17.9,bed="b_prairie"),dict(black=1.6,name="black3")]
at=lambda a,b:e["shots"][[s["name"] for s in e["shots"]].index(a):[s["name"] for s in e["shots"]].index(b)+1]
N=at("race1","title")+cliff+card+says+at("knows","three")+quarrel+at("alone","family")+out+[S["black"],S["end"]]+tag
seen=set()
for s in N: assert s["name"] not in seen,s["name"]; seen.add(s["name"]); [s.pop(k,None) for k in("i","n","t")]
f=lambda s:round((s["black"] if "black" in s else 5.5 if "card" in s else (s["out"]-s["in"])/s.get("speed",1))*24)/24
t=0; T={}
for s in N: T[s["name"]]=(t,f(s)); t+=f(s)
def dec(p,af=None): r=subprocess.run(["ffmpeg","-v","error","-i",p,*(["-af",af] if af else []),"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def save(n,x): subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar","48000","-i","-","-c:a","pcm_s24le",f"{W}/cues/{n}.wav"],input=x.astype(np.float32).tobytes(),check=True)
def fade(x,a,b): a,b=int(a*48000),int(b*48000); x[:a]*=np.linspace(0,1,a)[:,None]**2; x[-b:]*=np.linspace(1,0,b)[:,None]**2; return x
# the ridge: a slow leather drum every 1.71 s over low cello; its whistle held far back
D=dec(P+"score2/o5a_ridge.mp3","highshelf=f=700:g=-7"); a=14.52; dark=D[int(a*48000):int(46.9*48000)]; save("e2_dark",fade(dark,.004,.6)); hit=D[int(.80*48000):int(2.45*48000)]; save("e2_hit",fade(hit,.003,.7))
B=dec(P+"score2/o5b_brother.mp3","lowpass=f=6000"); save("e2_bond",fade(B[int(17.85*48000):int(26.3*48000)],.05,1.2))
def cue(file,shot,off,dur,db,**k):
    a=T[shot][0]+off; b=a+dur; to=max((n for n in T if T[n][0]<b),key=lambda n:T[n][0]); return dict(dict(file="cues/"+file,cue_in=0,**{"from":shot},offset=round(off,4),to=to,end_offset=round(b-sum(T[to]),4),db=db,fin=.002,fout=.01),**k)
old={m["file"][5:]:m for m in e["music"]}
M=[old["e2_race"],cue("e2_brother","embrace",.8,9.1,-8),cue("e2_bond","girth",.35,8.4,-12),cue("e2_dust","dust",-.0013,5.5,-12,fout=1.4),old["e2_pass"],old["e2_posse"],cue("e2_glasses","sideeye",2.6,9.05,-13),
 cue("e2_family","skyline",-.1663,5.0+.17+1.25,-7,fout=1.3),cue("e2_dark","out1",0,29.1,-4,fout=1.3),old["card"],cue("e2_hit","ears",1.42,1.6,-3,fout=.3)]
# many riders, from a rumble far off to right on top of us, cut dead by the splash
h=dec(W+"/sfx/gallop_many.wav"); n=int(T["history"][1]*48000); h=np.concatenate([h]*(n//len(h)+1))[:n]; lo=[dec(W+"/sfx/gallop_many.wav",f"lowpass=f={c},lowpass=f={c}") for c in(150,320,800)]; lo=[np.concatenate([x]*(n//len(x)+1))[:n] for x in lo]
u=np.linspace(0,1,n)[:,None]; k=[np.interp(u,[i/3-.34,i/3,i/3+.34],[0,1,0]) for i in range(4)]; y=sum(a*b for a,b in zip(lo+[h],k))*10**((-30+30*u**1.25)/20); save("e2_hooves",fade(y,.6,.012))
e["shots"]=N; e["music"]=M; e["fx"]=[dict(file="cues/e2_hooves",shot="history",offset=0,db=-9,fin=.01,fout=.012)]
json.dump(e,open(W+"/edl/ep02.json","w"),ensure_ascii=False,indent=1); print("seconds",t,{n:round(T[n][0],2) for n in("shade","girth","gallopin","knows","glasses","sideeye","family","out1","myletter","black","end","rubble","ears")})
