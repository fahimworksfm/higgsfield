"""Trailer v4: v3 plan with four Muse shots replaced by their 1080p remakes; timing, voice and music unchanged. Then run trailer.py --work SCRATCH/tr4w"""
import json,sys
P='/tmp/claude-0/s/715059960935/scratchpad/'; N=P+'muse/src/'
d=json.load(open(P+'tr3w/trailer/plan.json')); S={s['name']:s for s in d['shots']}
new=dict(train=(N+'7e5307b9.mp4',0.0),coupling=(N+'5447646b.mp4',13.36),fire=(P+'new30/ad0e6ec9.mp4',17.0),eight=(N+'82e0ef07.mp4',26.45))
S['coupling']['grade']="curves=all='0/0 0.25/0.30 0.6/0.68 1/1'"
S['eight']['grade']="curves=all='0/0 0.15/0.05 0.35/0.27 0.70/0.68 1/1',eq=saturation=1.08"
opt=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
for k,v in {**new,**{a:tuple(b) for a,b in opt.items()}}.items(): 
    if v[0]: S[k]['src'],S[k]['in']=v
def fx(src,a,b,at,g,fi=.04,fo=.25): return {'src':src,'in':a,'out':b,'at':round(at,3),'gain_db':g,'fade_in':fi,'fade_out':fo}
F=[]
for e in d['sfx']:
    if 'fb6aae8e' in e['src']: e=fx(S['train']['src'],S['train']['in'],S['train']['in']+1.6,S['train']['at'],-8,.03,.8); 
    elif '8659f777' in e['src']: e=fx(S['coupling']['src'],S['coupling']['in'],S['coupling']['in']+1.4,S['coupling']['at'],-1)
    elif '86bf62e6' in e['src']: e=fx(S['fire']['src'],S['fire']['in']-.05,S['fire']['in']+1.0,S['fire']['at']-.05,-4,.04,.25)
    F.append(e)
F.sort(key=lambda e:e['at']); d['sfx']=F
json.dump(d,open(P+'tr4w/trailer/plan.json','w'),indent=1)
