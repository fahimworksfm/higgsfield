import json
W="/tmp/claude-0/s/715059960935/scratchpad/s1"; S=[]
EYE=open(W+"/tmp/ed06/eye.txt").read().strip()
FIST="format=yuv420p,split[p][q];[q]crop=420:300:1500:780,lutyuv=v='min(val,152)'[r];[p][r]overlay=1500:780,format=yuv420p"
def s(n,c,i,o,L=None,**k):
    d=dict(name=n,clip=c,**{"in":i,"out":o})
    if L: d["lines"]=[dict(at=a,to=b,who=w,text=t) for a,b,w,t in L]
    d.update(k); S.append(d)
P="b_prairie"
# 1 the mule
s("practice","881aaf7e",4.04,7.95,[(4.55,5.25,"Luis","Mister Mizan."),(5.8,6.3,"Luis","I quit.")],bed=P,fin=6)
s("mule","881aaf7e",8.3,10.45,bed=P)
s("again","881aaf7e",11.95,16.35,[(12.55,12.8,"Luis","Sir."),(13.35,13.8,"Luis","I quit.")],bed=P)
s("behind","881aaf7e",16.75,19.3,bed=P)
s("louder","881aaf7e",21.5,24.5,[(23.8,24.25,"Cutter","Louder.")],bed=P)
s("chin","881aaf7e",24.75,29.3,bed=P)
# 2 the gate
s("title","27ade673",0.04,3.62,speed=0.8,title=dict(at=.35,dur=3.9,style="left"),bed=P)
s("key","27ade673",3.85,7.1,bed=P)
s("strain","27ade673",7.45,9.7,bed=P)
s("lift","27ade673",10.8,14.45,bed=P)
s("loosened","27ade673",14.65,21.08,[(17.15,18.0,"Rakib","I loosened it."),(20.0,20.3,"Fahim","Yes.")],bed=P)
# 3 arrival
s("arrive","03ed05e3",0.1,4.3)
s("rosa","03ed05e3",4.95,8.35)
s("eat","03ed05e3",8.55,14.05,[(9.2,10.3,"Fahim","There's men behind us."),(12.5,13.5,"Rosa","Then tonight you eat.")])
s("doc","03ed05e3",14.3,17.3)
s("nudge","03ed05e3",22.9,25.5)
s("shut","03ed05e3",25.75,29.95)
# 4 supper
s("tortilla","9cdaac2c",7.0,9.75,bed=None)
s("hungry","2359a3e1",0.2,2.7,bed=None)
s("written","2359a3e1",3.7,6.92,[(4.55,6.7,"Rosa","Twelve years, Fahim. You could have written.")],bed=None)
s("notmuch","2359a3e1",7.08,10.75,[(8.9,9.85,"Fahim","I'm not much for writing.")],bed=None)
s("noglasses","2359a3e1",10.96,15.9,[(13.15,15.5,"Rosa","No. That's your friend with the glasses.")],bed=None)
s("cup","2359a3e1",16.04,18.67,bed=None)
s("fedus","2359a3e1",18.85,23.6,[(19.6,20.65,"Rosa","Did your mother teach you that?"),(22.8,23.35,"Rakib","She fed us.")],bed=None)
s("twonotes","2359a3e1",23.75,29.98,[(24.82,25.42,"Rakib","(two notes)"),(27.55,28.1,"Rakib","Two notes."),(28.75,29.6,"Rakib","He'd come through a wall.")],bed=None)
# 5 the creek
k=dict(bed="b_creek")
s("pot","695b2008",0.06,5.3,**k)
s("niloy","695b2008",5.45,9.5,[(6.75,7.15,"Rakib","Niloy?")],**k)
s("evening","695b2008",9.75,13.55,[(12.85,13.25,"Niloy","Evening.")],**k)
s("beanpot","695b2008",13.72,17.75,[(15.9,17.05,"Rakib","That's Rosa's bean pot.")],**k)
s("beans","695b2008",18.15,22.1,**k)
s("tries","695b2008",22.5,25.5,[(23.48,24.35,"Niloy","(two notes, wrong)")],**k)
s("chews","695b2008",26.1,29.95,**k)
# 6 the map, the porch
s("map","9cdaac2c",0.3,6.15,xf=20)
s("porch","d75ded97",26.5,29.95)
# 7 the fire
f=dict(bed=None)
s("torches","ad0e6ec9",0.08,4.3,lead=1.6,**f)
s("thrown","ad0e6ec9",4.5,6.35,**f)
s("cutter","ad0e6ec9",7.88,11.6,**f)
s("bar","ad0e6ec9",12.1,13.0,**f)
s("eats","ad0e6ec9",6.55,7.35,**f)
s("corral","ad0e6ec9",13.75,15.4,**f)
s("inside","ad0e6ec9",15.72,16.6,**f)
s("goesin","ad0e6ec9",25.13,29.3,**f)
s("stall","44198f26",0.1,1.6,**f)
s("horse1","9cdaac2c",17.05,18.15,**f)
s("horses","ad0e6ec9",17.0,18.5,**f)
s("lookup","44198f26",2.95,3.92,**f)
s("beam","f1399b0b",1.9,4.18,**f)
s("pinned","f1399b0b",5.5,7.95,crop="1440:810:0:0",grade=FIST,**f)
s("push","44198f26",5.7,7.62,**f)
s("whistle","44198f26",7.95,10.25,[(8.62,9.22,"Rakib","(two notes)")],grade=EYE,**f)
s("ears","44198f26",11.72,14.6,**f)
s("gallop","f1399b0b",8.12,11.1,**f)
s("hears","44198f26",10.3,11.5,grade=EYE,**f)
s("plunge","44198f26",16.2,18.45,**f)
s("sparks","f1399b0b",12.42,15.4,**f)
s("found","44198f26",19.7,21.5,**f)
s("free","44198f26",22.3,23.9,**f)
s("drag","f1399b0b",16.35,18.5,**f)
s("struck","f1399b0b",20.38,24.25,**f)
s("still","f1399b0b",18.8,20.15,**f)
s("out","f1399b0b",24.72,29.85,**f)
# 8 the grass
s("grass","09d81168",0.1,3.95)
s("muzzle","09d81168",4.15,7.75)
s("laughs","09d81168",7.95,12.75)
s("embrace","09d81168",13.55,16.5)
s("mad","09d81168",16.68,21.15,[(18.82,19.98,"Rakib","You mad Toofan.")])
s("redhand","09d81168",21.6,24.7)
s("looks","09d81168",24.9,30.0,tail=.3,fout=0)
for x in S[-7:]: x['grade']='eq=gamma=0.88:saturation=0.94'
S.append(dict(name="dark",black=1.8,over=[dict(clip="09d81168",**{"in":5.2,"out":7.6},at=0.0,db=-2,fade=.5)]))
S.append(dict(name="end",card="end"))
def m(file,a,b,**k): return dict(file=file,**{"from":a,"to":b},**k)
M=[m("new_score/m_valley_t1","title","key",cue_in=0,offset=.2,end_offset=.2,db=-7,fin=.02,fout=1.6),
 m("score2/o1_camp","hungry","cup",cue_in=1,offset=.3,end_offset=.3,db=-11,fin=.5,fout=2.5),
 m("score2/s1_dawn","map","porch",cue_in=2,offset=1.0,end_offset=-1.6,db=-10,fin=.5,fout=1.5),
 m("new_score/n_build_t1","cutter","inside",cue_in=0,offset=0,end_offset=0,db=-7,fin=.05,fout=.4),
 m("new_score/m_strain_t1","goesin","push",cue_in=2.2,offset=0,end_offset=-.25,db=-6,fin=.05,fout=.2),
 m("new_score/p_chase_t1","gallop","struck",cue_in=9.5,offset=0,end_offset=-2.8,db=-5,fin=.02,fout=.1),
 m("score2/o5b_brother","embrace","mad",cue_in=9,offset=.6,end_offset=.3,db=-8,fin=.3,fout=1.8),
 m("new_score/n_end_t2","end","end",offset=.4,db=-30,fin=.02,fout=1.5)]
for x in S:
    if x["name"]=="tries": x["lines"][0]["db"]=-6
json.dump(dict(title="Rosa",bed="b_camp",shots=S,music=M,fx=[]),open(W+"/edl/ep06.json","w"),indent=1)
# check cuts
for x in S:
    if "clip" in x:
        c=json.load(open(f"{W}/info/{x['clip']}.json"))["cuts"]
        for q in c[1:-1]:
            if x["in"]-.02<q<x["out"]+.02: print("CUT",x["name"],q)
        if x["clip"]=="ad0e6ec9" and x["out"]>19.55 and x["in"]<25.04: print("REJECTED",x["name"])
