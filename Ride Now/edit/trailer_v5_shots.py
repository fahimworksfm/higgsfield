"""Trailer v5: every shot from the original Seedance clips with the season's colours; no Muse left; canyon run warmed to the canyon talk. Same length, words and music as v4.
Then: python3 trailer.py --work SCRATCH/tr5w"""
import json
P='/tmp/claude-0/s/715059960935/scratchpad/'; N=P+'s1/src/'
d=json.load(open(P+'tr4w/trailer/plan.json')); S={s['name']:s for s in d['shots']}
G={}                                                  # the season's own grade for a clip, from the cut lists
for n in range(1,11):
    for s in json.load(open(f'{P}s1/edl/ep{n:02d}.json'))['shots']:
        if s.get('clip') and 'movie=' not in (s.get('grade') or ''): G.setdefault(s['clip'],[]).append((s['in'],s['out'],s.get('grade') or ''))
def season(c,t): return next((g for a,b,g in G.get(c,[]) if a-.6<=t<=b),'')
CAN='colorbalance=rs=.05:rm=.08:rh=.03:bs=-.06:bm=-.10:bh=-.03,eq=saturation=0.74:gamma=1.10'; CAMP='eq=gamma=1.18:saturation=1.03'
new=dict(write=('80b38430',.25,'eq=gamma=1.16:saturation=1.03'),amma=('56767240',21.3,'colorbalance=rm=.05:bm=-.06,eq=gamma=1.05:saturation=0.85'),photo=('9d1b6b3d',17.0,"hue=s=0,colorbalance=rs=.05:rm=.09:rh=.04:bs=-.05:bm=-.10:bh=-.06,curves=all='0/0 0.12/0.17 0.35/0.50 0.7/0.83 1/1'"),
 boat=('56767240',1.0,'colorbalance=rm=.05:rh=.04:bm=-.06:bh=-.05'),coins=('7e5307b9',7.88,''),glove=('100394d7',3.08,''),tea=('80b38430',9.0,CAMP),rider=('9aaa6f32',2.6,'eq=gamma=1.12'),
 boots=('80831fbe',11.75,'eq=saturation=0.92'),poster=('f07d71bd',4.6,'eq=gamma=0.95'),fahim=('6e044cea',8.72,CAMP),canyon=('2074d539',2.9,None),udoy_ride=('f574e5c1',9.0,CAN),behind=('f574e5c1',.2,CAN),look=('51f5ac76',1.0,''),
 skyline=('39006605',1.4,None),family=('48cba7bc',9.0417,None),plate=('7f73dced',7.6,''),gallop=('f574e5c1',11.15,CAN),strain=('08feeeff',7.6,'eq=saturation=0.8:gamma=0.9'),wallfall=('6aa454ff',16.9,'colorbalance=rm=.05:bm=-.06,eq=gamma=1.12:saturation=0.85'),
 punch=('23ac23e0',24.0,None),burst=('5447646b',22.35,None))
for k,(c,t,g) in new.items(): S[k].update(src=N+c+'.mp4',**{'in':t},grade=season(c,t) if g is None else g); (k!='glove') and S[k].pop('crop',None)
for k,s in S.items():
    if k not in new and s.get('src') and k not in('eight','train','coupling','card','fire'):
        c=s['src'].split('/')[-1][:8]
        if c in G: s['src']=N+c+'.mp4'; s['grade']=season(c,s['in']) or s.get('grade') or ''
S['eight'].update(src=P+'s1/edl/riders_five.mkv',**{'in':.12})   # five riders: Mizan is under arrest (season1/ep10_five.py)
def fx(c,a,b,at,g,fi=.04,fo=.3): return {'src':N+c+'.mp4','in':a,'out':b,'at':round(at,3),'gain_db':g,'fade_in':fi,'fade_out':fo}
F=[e for e in d['sfx'] if '49864a79' not in e['src'] and 'EP02_production' not in e['src'] and 'V8_fx' not in e['src']]   # old mixes: the shots' own sound is used
F+=[fx('7e5307b9',7.88,9.6,S['coins'].get('at',12.75),-14,.3),fx('7f73dced',7.6,9.2,44.79,-10,.15),fx('23ac23e0',23.95,25.1,61.0,-5),fx('5447646b',22.3,24.0,68.55,-4)]
F+=[fx('9aaa6f32',2.6,4.2,23.25,-8),fx('80831fbe',11.7,12.9,24.73,-6),fx('2074d539',2.6,5.7,28.45,-7),fx('f574e5c1',9.0,10.1,31.12,-6),fx('f574e5c1',.2,1.3,32.12,-6),fx('f574e5c1',11.1,12.5,57.58,-5),fx('08feeeff',7.55,8.45,58.83,-5),fx('6aa454ff',16.8,20.1,59.52,-5)]
d['sfx']=sorted(F,key=lambda e:e['at']); json.dump(d,open(P+'tr5w/trailer/plan.json','w'),indent=1)
