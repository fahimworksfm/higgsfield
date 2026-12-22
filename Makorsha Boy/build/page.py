"""Builds web/data.json for the prompt page from the generated Markdown files."""
import re,json,pathlib,markdown
R=pathlib.Path(__file__).resolve().parent.parent
rd=lambda f:(R/f).read_text()
D={}
B=[]
for m in re.finditer(r"^## Page (\d+): (.*?)\n```\n(.*?)\n```",rd("07_STORYBOARDS.md"),re.S|re.M):
    n,t,p=int(m[1]),m[2],m[3]
    tm=re.match(r"(.*) \((\S+) to (\S+)\)$",t)
    fr=[]
    if n:
        for x in re.finditer(r"^Panel \d+ \((.*?)\), (.*?): (.*)$",p,re.M): fr.append([x[2],x[3],x[1]])
    at=[] if n==0 else ["Sketch cast page"]+([f"Storyboard page {n-1}"] if n>1 else [])+(["3D house picture"] if "the family's street" in p else [])
    B.append(dict(id=f"p{n}",n=n,title=tm[1] if tm else "The sketch cast",range=f"{tm[2]} to {tm[3]}" if tm else "",attach=at,frames=fr,prompt=p))
D["boards"]=B
K=[];sec="";
for part in re.split(r"^(?=##+ )",rd("05_REFERENCE_KIT.md"),flags=re.M):
    h=part.split("\n",1)[0]
    if h.startswith("## "): sec=h[3:]
    m=re.search(r"```\n(.*?)\n```",part,re.S)
    if not m: continue
    hm=re.match(r"### `(.*?)`:? ?(.*)",h); i,t=(hm[1],hm[2]) if hm else (sec,"")
    note=re.sub(r"\s+"," ",part[len(h):m.start()]).strip()
    g="places" if sec.startswith(("Loc","The web")) else "props" if sec=="Props" else "cast"
    K.append(dict(id=i,title=t or i[4:].replace("_"," ").capitalize(),note=note,prompt=m[1],group=g))
D["kit"]=K
S=[]
for f in sorted((R/"06_SHOT_PROMPTS").glob("*.md")):
    for part in re.split(r"^(?=## )",f.read_text(),flags=re.M)[1:]:
        h=part.split("\n",1)[0][3:].split(" · "); c=re.findall(r"```\n(.*?)\n```",part,re.S)
        ref=re.search(r"\*\*References:\*\* (.*)",part); mot=re.search(r"\*\*Motion\*\* \((.*?)\)",part)
        tail=part.rsplit("```",1)[1].strip()
        S.append(dict(id=h[0],scene=h[1],size=h[2],dur=h[3].replace(" in the edit",""),model=h[4],refs=ref[1].replace("`","") if ref else "",still=c[0],motion=c[1],gen=mot[1] if mot else "",tail=re.sub(r"[*`]","",tail)))
D["shots"]=S
docs=[("Script","02_SCREENPLAY.md"),("Story","01_STORY.md"),("Look","03_LOOK_BIBLE.md"),("Anime Studio style pack","13_STYLE_PACK.md"),("Voices, music, sound","08_SOUND.md"),("Plan and budget","09_PLAN_AND_BUDGET.md"),("Which Higgsfield model","11_HIGGSFIELD_MODELS.md"),("Edit and transitions","12_EDIT_AND_TRANSITIONS.md"),("Critics' notes","10_CRITICS.md")]
D["docs"]=[dict(t=t,h=markdown.markdown(rd(f),extensions=["tables","fenced_code","sane_lists","nl2br" if f.startswith("02") else "tables"])) for t,f in docs]
(R/"web").mkdir(exist_ok=True)
(R/"web/data.json").write_text(json.dumps(D,ensure_ascii=False,indent=0))
print({k:len(v) for k,v in D.items()}, sum(len(b["frames"]) for b in B),"frames")
assert sum(len(b["frames"]) for b in B)==len(S)
