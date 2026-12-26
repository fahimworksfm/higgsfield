"""Cut list of Ep 10: python3 plan/ep10_build.py writes edl/ep10.json"""
import json
W='/tmp/claude-0/s/715059960935/scratchpad/s1'; Q=lambda t:round(round(t*24)/24,4)
S=[]
def s(name,clip,a,b,**k):
    z=k.get('speed',1); d={'name':name,'clip':clip,'in':Q(a),'out':Q(b)}; d.update(k); S.append(d)
def ln(who,at,to,text): return [{'at':at,'to':to,'who':who,'text':text}]
def plate(n): return f"null[g{n}];movie='{W}/edl/ep10_{n}.mkv',setpts=PTS-STARTPTS,format=yuv420p[o{n}];[g{n}]format=yuv420p[h{n}];[h{n}][o{n}]overlay=0:0:eof_action=repeat"
def whistle(at,db): return {'clip':'100394d7','in':8.05,'out':9.9,'at':at,'db':db,'fade':.3}
WARM='colorbalance=rm=.008:bm=-.012:rh=.022:bh=-.035'
# the guard in the door behind him wears cavalry blue: make him another grey railroad man
GUARD="split[ga][gb];[gb]hue=s=0.25,format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*between(X,760,960)*clip((Y-120)/30,0,1)*lte(Y,640)*clip((960-X)/40,0,1)'[gm];[ga][gm]overlay=0:0"
PAPER='huesaturation=colors=y+r:saturation=-0.35:strength=1.5,eq=gamma_r=.97'   # the cream paper Agnes gave him in Ep 9
# 1 title: weather going over, the train far off
s('title','bb5c3931',9.17,13.75,fin=14,title={'at':.5,'dur':3.6,'style':'center'},grade='eq=gamma=1.1',bed='b_rimwind',over=[whistle(2.0,-9)])
# 2 the creek
b='b_creek'
s('balls','4f7b3920',.08,2.3,bed=b)
s('breakfast','4f7b3920',2.96,9.88,bed=b,lines=ln('Rakib',8.4,9.1,"That's our breakfast."))
s('trout','4f7b3920',10.08,12.0,bed=b)
s('zero','4f7b3920',17.7,20.96,bed=b,lines=ln('Udoy',18.8,20.45,'Fish. Zero.'))
s('flat','4f7b3920',21.3,23.8,bed=b)
s('one','4f7b3920',25.04,29.7,bed=b,lines=ln('Rakib',27.45,27.8,'One.'))
# 3 Fahim's tea
s('pour','b62d7665',.38,2.6,bed=b)
s('good','b62d7665',193/24,12.38,bed=b,grade=plate('tea2'),lines=ln('Rakib',11.85,12.1,'Good.'))
s('drinks','b62d7665',13.4,16.5,bed=b)
s('strong','b62d7665',16.95,21.96,bed=b,lines=ln('Cutter',21.05,21.7,'Strong.'))
s('tastes','b62d7665',22.3,26.2,bed=b,over=[whistle(2.35,-3)],tail=0)
# 4 the train
N=dict(bed=None)
s('loco','7e5307b9',.04,4.58,grade=WARM,**N)
s('rods','7e5307b9',4.85,5.9,**N)
s('fahim','23ac23e0',.1,4.25,**N)
s('rosa','7e5307b9',10.85,13.4,**N)
s('rakib','23ac23e0',12.1,15.4,**N)
s('fire','7e5307b9',8.4,9.5,crop='1760:990:0:40',**N)
s('grab','23ac23e0',5.15,7.6,**N)
s('boots','23ac23e0',7.96,11.75,**N)
s('kid','7e5307b9',15.75,17.38,**N)
s('brakeman','23ac23e0',17.3,20.0,**N)
s('club','23ac23e0',20.2,21.75,**N)
s('leap','23ac23e0',23.46,29.1,**N)
s('duck','23ac23e0',21.95,22.85,**N)
s('roar','5447646b',.75,2.6,**N)
s('lift','5447646b',3.79,7.3333,**N)
s('empty','5447646b',7.4167,7.83,**N)
s('sand','5447646b',7.96,11.2,grade='colorbalance=rm=-.03:rh=-.03,eq=saturation=.92',**N)
s('soles','060cfa7f',15.88,19.42,**N)
s('niloy','060cfa7f',20.1,25.96,gain=-4,lines=[{'at':23.0,'to':24.35,'who':'Niloy','text':'Is this the one to San Francisco?'},{'at':25.3,'to':25.55,'who':'Rakib','text':'No.'}],**N)
s('reach','060cfa7f',8.7,9.95,crop='1440:810:110:270',**N)
s('pin','5447646b',12.5,15.2,**N)
s('gap','5447646b',16.1,17.6,grade='eq=saturation=.85:contrast=.96',**N)
s('run','060cfa7f',12.9,14.65,**N)
s('gap2','5447646b',17.95,18.95,grade='eq=saturation=.85:contrast=.96',**N)
s('jump','5447646b',21.4,24.46,grade=WARM,**N)
s('lands','5447646b',25.0,28.7,**N)
s('alone','060cfa7f',628/24,29.9,grade=plate('car'),**N)
# 5 for 1887
b='b_prairie'
s('clerks','7e5307b9',26.1,29.7,bed=b)
s('mind','7a66860a',4.5,8.0,bed=b,lines=ln('Rosa',5.55,7.75,'Afternoon, gentlemen. Mind your step.'))
s('sack','7a66860a',8.62,12.62,bed=b,lines=ln('Fahim',11.45,12.45,'For eighteen eighty-seven.'))
s('widows','7a66860a',14.3,18.15,bed=b,lines=ln('Udoy',15.15,17.55,'Forty-one widows. Forty-one shares.'))
s('comeback','7a66860a',19.0,21.75,bed=b,lines=ln('Rosa',20.2,21.5,'The railroad will come back.'))
s('sowill','7a66860a',22.4,25.05,bed=b,grade=GUARD,lines=ln('Fahim',23.85,24.4,'So will we.'))
s('shake','7a66860a',25.2,29.95,bed=b,fout=16)
S.append({'black':.8,'name':'black1'})
# 6 the last entry
b='b_prairie'
s('twonotes','82e0ef07',.04,4.58,bed=b,gain=-4,fin=10,lines=ln('Rakib',.45,1.5,'(two notes)'))
s('nothorse','82e0ef07',4.7,9.28,bed=b,lines=ln('Rakib',6.05,6.8,"That's not a horse."))
s('write','82e0ef07',9.42,13.83,bed=b,lines=[{'at':9.95,'to':10.95,'who':'Rosa','text':"You'll write this time?"},{'at':12.75,'to':13.4,'who':'Fahim','text':'Udoy will.'}])
s('where','82e0ef07',14.15,18.78,bed=b,lines=[{'at':14.75,'to':15.35,'who':'Sumit','text':'Where to?'},{'at':17.05,'to':18.3,'who':'Fahim','text':"Somewhere they've never heard of us."}])
s('lastentry','82e0ef07',21.3,26.24,bed=b,lines=[{'at':22.95,'to':23.65,'who':'Udoy','text':'Last entry.'},{'at':25.15,'to':25.75,'who':'Udoy','text':'For all of us.'}])
s('riders','82e0ef07',26.375,29.95,speed=.72,bed=b,grade=plate('riders'),fout=22)
S.append({'black':1.5,'name':'black2'})
# 7 the seventh name: not a note
b='b_camp'
s('onefire','d02f9233',.08,3.5,bed=b,fin=16,grade=PAPER)
s('blanket','d02f9233',3.79,5.8,bed=b,grade='eq=gamma=1.12')
s('reads','d02f9233',7.3,11.5,bed=b,grade=PAPER)
s('arafat','d02f9233',16.5,18.75,bed=b,lines=ln('Udoy',17.5,18.35,'Arafat?'))
s('cup','d02f9233',12.1,15.08,bed=b,gain=-3)
s('asleep','d02f9233',5.7,7.04,bed=b,gain=-5,grade='eq=gamma=1.12')
s('putaway','d02f9233',19.3,24.33,bed=b,gain=-6,lines=ln('Fahim',23.05,23.6,'Put it away.'))
s('rider','d02f9233',24.5,29.96,bed=None,grade='curves=all=\'0/0.015 0.12/0.2 0.4/0.5 1/1\'',gain=3,tail=.9)
S.append({'black':1.6,'name':'black3'}); S.append({'card':'end','name':'end'})
M=[]
def m(file,frm,to,offset=0,end_offset=0,cue_in=0,db=-5,fin=.03,fout=.6): M.append(dict(file=file,cue_in=cue_in,**{'from':frm},offset=offset,to=to,end_offset=end_offset,db=db,fin=fin,fout=fout))
exec(open(f'{W}/plan/ep10_music.py').read())
json.dump({'title':'The Last Ride','bed':'b_prairie','shots':S,'music':M,'fx':[]},open(f'{W}/edl/ep10.json','w'),indent=1)
