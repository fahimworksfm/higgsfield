"""26 December: the newly shot clips go into episodes 2, 5, 6, 7, 8, 9 and 10. Run once, from WORK, on the cut lists of tmp/edl_before_new."""
import json,os
W=os.getcwd()
CUTS={'378e8ca0':[4.875,8.708,13.0,15.875,19.917,24.58],'4ae8608b':[4.54,11.13,14.708,18.833,22.667],'ae33a17c':[5.08,9.17,12.71,16.917,20.83,24.79]}
class Ep:
    def __init__(s,n): s.n=n; s.d=json.load(open(f'tmp/edl_before_new/ep{n:02d}.json')); s.L=s.d['shots']
    def i(s,n): return next(k for k,x in enumerate(s.L) if x['name']==n)
    def g(s,n): return s.L[s.i(n)]
    def dur(s,n): x=s.g(n); return round((x['out']-x['in'])/x.get('speed',1)*24)/24
    def swap(s,n,clip,a,b=None,keep=(),**k):                                  # same name; b None = the old length, so the music stays true
        o=s.g(n); b=a+s.dur(n) if b is None else b; new={'name':n,'clip':clip,'in':round(a,4),'out':round(b,4)}
        for q in ('bed',*keep):
            if q in o: new[q]=o[q]
        new.update(k); s.L[s.i(n)]=new
    def after(s,n,*new):
        k=s.i(n)+1; s.L[k:k]=[dict(name=a,clip=c,**{'in':x,'out':y},**z) for a,c,x,y,z in new]
    def cue(s,f): return next(m for m in s.d['music'] if m['file']==f'cues/{f}')
    def save(s):
        for x in s.L:                                                          # no shot may run over a change of shot inside its clip
            if 'clip' not in x or not os.path.exists(f"info/{x['clip']}.json"): continue
            for c in CUTS.get(x['clip']) or json.load(open(f"info/{x['clip']}.json")).get('cuts',[]):
                if x['clip'] in NEW and x['in']-.02<c<x['out']+.01: print('CUT INSIDE',s.n,x['name'],x['in'],c,x['out'])
        json.dump(s.d,open(f'edl/ep{s.n:02d}.json','w'),indent=1,ensure_ascii=False)
NEW='472a9c6e c1d97875 ae33a17c 378e8ca0 1183a3a6 73614fc7 8d10344a 9a2ef244 1462822c cb6521e2 4ae8608b 4c4c44b9 7cdef445 6c1388fc'.split()
line=lambda a,b,w,t,**k:dict(at=a,to=b,who=w,text=t,**k); sub=lambda a,b,t:dict(at=a,to=b,text=t)

e=Ep(2); B='4ae8608b'; CAN='colorbalance=rs=.03:rm=.03:bm=-.05:bs=-.03,eq=saturation=0.8:gamma=1.12'
e.swap('knows',B,.35,grade=CAN); e.swap('posse',B,6.92,grade=CAN,lead=.4)
e.swap('ride',B,12.33,grade=CAN,lines=[line(13.85,14.65,'Fahim','RIDE!')])
e.swap('niloy1',B,22.8,grade=CAN); e.swap('udoyrun',B,15.2,grade=CAN); e.swap('fahimrun',B,19.6,grade=CAN)
for n,g in(('flee',1.14),('white',1.14),('hooves',1.05)): e.g(n)['grade']=f'colorbalance=rs=.04:rm=.05:gm=.01:bs=-.06:bm=-.09,eq=saturation=0.78:gamma={g}'
Q='1183a3a6'
e.swap('glasses',Q,.15); e.swap('share',Q,4.7)
e.swap('left1',Q,8.84,12.84,lines=[line(10.2,12.84,'Rakib','You left Apurbo with Mizan, Fahim. Twelve years.')],tail=.06)
e.swap('alive',Q,13.62,lines=[line(15.4,16.2,'Fahim','I left him alive.')]); e.swap('left2',Q,17.3,lines=[line(19.3,19.9,'Rakib','You left him.')])
e.swap('between',Q,21.2); e.swap('family',Q,24.8,lines=[line(26.1,27.9,'Rakib',"No. That's family.")]); e.save()

e=Ep(5); C='c1d97875'; R=dict(bed=None)
e.after('deri',('m_boy',C,1.0,3.0,dict(R,lead=.35)),('m_reach',C,5.9,7.9,R),('m_bhai',C,8.7,11.4,dict(R,lines=[line(9.8,11.3,'Boy','Bhai!')],sub=[sub(9.75,11.4,'Brother!')])),
 ('m_hands',C,11.7,14.4,R),('m_turns',C,17.0,19.9,R),('m_alone',C,26.2,28.8,dict(R,tail=.5)))
C='7cdef445'
e.after('nothim',('growl',C,.7,3.9,{}),('hold',C,4.7,7.5,{}),('nothungry',C,9.1,11.8,dict(lines=[line(10.4,11.05,'Apurbo',"I'm not hungry.")])),
 ('ammasays',C,12.75,15.2,dict(lines=[line(13.65,14.6,'Fahim','Amma says eat.')])),('takes',C,16.0,20.7,{}),
 ('slowly',C,22.1,25.58,dict(lines=[line(22.8,23.55,'Rakib','Aste kha.'),line(24.45,25.5,'Rakib','Keu nebe na.')],sub=[sub(22.75,24.2,'Eat slowly.'),sub(24.4,25.58,'Nobody will take it.')])),
 ('rideon',C,25.85,29.0,{}))
for x in e.L:
    if x.get('clip')==C: x['bed']='b_prairie'
m=e.cue('e5_road_nochacha'); k=e.d['music'].index(m); a=dict(m,to='paper',end_offset=-.33,fout=.05); b=dict(m,cue_in=9.6,**{'from':'tomorrow'},offset=-2.155,fin=.01); e.d['music'][k:k+1]=[a,b]; e.save()

e=Ep(6); C='ae33a17c'; T='9a2ef244'; F=dict(bed=None)
e.after('porch',('thekey',C,.4,4.4,dict(lines=[line(2.9,3.75,'Fahim','You kept the key there.')])),('youlooked',C,5.6,9.0,dict(lines=[line(7.3,7.9,'Rosa','You looked.')])))
e.after('torches',('runsout',C,9.9,12.6,F)); e.after('thrown',('mask',T,4.35,8.3,F))
e.swap('horses',C,13.3)
e.after('push',('rakibbhai',C,17.0,20.6,dict(F,lines=[line(17.1,20.5,'Apurbo','Rakib bhai!',db=2)],sub=[sub(17.3,20.5,'Brother Rakib!')],tail=.35)))
e.after('out',('rosabarn',C,21.0,23.7,F),('cross',C,26.6,29.9,F)); e.save()

e=Ep(7); C='472a9c6e'
e.after('trough',('hands',T,16.5,19.7,dict(bed='b_creek2')),('kneels',T,21.4,25.5,dict(bed='b_creek2')))
e.swap('creek',C,1.88,gain=4); e.after('opens',('lives',C,18.75,23.3,dict(bed='b_creek2')))
e.swap('scarf',C,23.8,29.6); e.save()

e=Ep(8); C='73614fc7'; Y='eq=gamma=1.12:saturation=0.95'
e.after('trough',('yard',C,.8,3.5,dict(grade=Y)),('nod',C,5.2,8.8,dict(grade=Y)),('looksup',C,9.7,12.5,dict(grade=Y)))
e.after('mercy',('breath',C,13.0,15.9,dict(grade=Y)),('letsgo',C,17.3,21.6,dict(grade=Y)))
e.after('saves',('lost',C,25.8,28.9,dict(grade=Y)))
C='cb6521e2'; M='eq=saturation=0.84:gamma=0.94,colorbalance=rh=-.03:bm=.04:bh=.06'
o=e.dur('knot'); e.swap('knot',C,.4,4.6,grade=M); e.cue('e8_dry')['end_offset']=round(e.cue('e8_dry')['end_offset']+o-e.dur('knot'),4)
e.after('knot',('mz_clean',C,5.2,8.7,dict(grade=M)),('mz_book',C,11.4,15.0,dict(grade=M)),('mz_up',C,15.35,18.7,dict(grade=M)),('mz_away',C,19.4,23.4,dict(grade=M)),('follows',C,25.0,26.9,dict(grade=M,bed=None))); e.save()

e=Ep(9); C='4c4c44b9'
e.swap('charge',C,1.75); e.swap('pew',C,6.4); e.swap('cuffs',C,18.0,21.2,keep=('mute','over')); e.swap('ledger',C,24.9)
C='8d10344a'; o=sum(map(e.dur,('sap','home')))
e.swap('sap',C,1.4,xf=20); e.L[e.i('home'):e.i('home')+1]=[dict(name='plates',clip=C,**{'in':4.1,'out':7.7},bed=None),dict(name='bhalo',clip=C,**{'in':8.9,'out':13.15},bed=None,lines=[line(12.35,12.75,'Mizan','Bhalo.')],sub=[sub(12.2,13.15,'Good.')]),
 dict(name='holdsit',clip=C,**{'in':13.45,'out':16.6},bed=None),dict(name='home',clip=C,**{'in':25.6,'out':29.6},bed=None)]
m=e.cue('e9_home'); m['offset']=round(m['offset']+sum(map(e.dur,('sap','plates','bhalo','holdsit','home')))-o,4); e.save()

e=Ep(10); C='1462822c'
e.after('tastes',('cup',C,1.5,3.5,{}),('stopit',C,4.3,6.9,dict(lines=[line(4.95,5.75,'Rosa','Where do you stop it?')])),('wedont',C,9.2,11.3,dict(lines=[line(10.1,10.5,'Fahim',"We don't.")])),
 ('slide',C,12.2,16.0,{}),('ours',C,21.0,23.8,dict(lines=[line(21.6,22.25,'Fahim',"That one's ours.")])),('tremble',C,26.5,29.4,dict(tail=0)))
for x in e.L:
    if x.get('clip')==C: x['bed']='b_creek'
C='378e8ca0'; G='colorbalance=rm=.008:bm=-.012:rh=.022:bh=-.035'
e.swap('loco',C,.1); e.swap('rakib',C,5.1,8.4); e.L[e.i('rakib')]['out']=round(5.1+Ep(10).dur('rakib'),4)
old=e.g('leap'); n1=4.17; k=e.i('leap'); e.L[k:k+1]=[dict(name='flies',clip=C,**{'in':8.77,'out':8.77+n1},bed=None),dict(old,**{'in':round(old['in']+round(n1*24)/24,4)})]
m=e.cue('e10_roof'); m['offset']=round(m['offset']-round(n1*24)/24,4)
e.swap('roar',C,13.95,gain=-2); e.swap('gap',C,16.2,gain=-2); e.swap('gap2',C,18.75,gain=-2); e.swap('jump',C,20.0,gain=-2); e.swap('alone',C,26.1)
C='6c1388fc'; mv=f"null[gfive];movie='{W}/edl/ep10_fifth.mkv',setpts=PTS-STARTPTS,format=yuv420p[ofive];[gfive]format=yuv420p[hfive];[hfive][ofive]overlay=0:0:eof_action=repeat"
e.after('lastentry',('saddle',C,.6,5.7,{}),('takesrein',C,6.6,10.9,{}),('beside',C,11.35,13.95,dict(crop='1280:720:640:150')))
e.swap('riders',C,22.2,27.1,grade=mv,fout=22)
for x in e.L:
    if x.get('clip')==C: x['bed']='b_prairie'
m=e.cue('e10_brothers'); m.update({'from':'saddle','offset':0}); T_=0                # the song now begins as the hand takes the empty horse's rein
for x in e.L:
    x['_t']=T_; T_+=round(x['black']*24)/24 if 'black' in x else 0 if 'card' in x else round((x['out']-x['in'])/x.get('speed',1)*24)/24
end=e.g('onefire')['_t']+e.dur('onefire')+m['end_offset']; m['offset']=round(end-16.1-e.g('saddle')['_t'],4); print('song starts',m['offset'],'s into the saddle shot')
for x in e.L: x.pop('_t')
e.save()
