"""writes only the `music` lists. A cue is placed by episode time (s), stored against the shot it serves."""
import json,sys
W='/tmp/claude-0/s/715059960935/scratchpad/s1/'
f24=lambda t:int(round(t*24))
# file, episode start, length, db, anchor shot
CUES={'01':[('e1_1887',.35,6.85,-7,'lantern'),('e1_home',8.26,13.86,-8,'wash'),('e1_lucky',101.958-.17,3.45,-9,'toosweet'),('e1_title',114.208,6.9,-3,'title'),('e1_ford',118.907,18.5,-1.5,'title'),
 ('e1_rim',161.40,7.4,-8,'rim'),('e1_letter',174.117,9.42,-6,'empty'),('card',184.583,5.5,-10,'end')],
'02':[('e2_race',3.208,15.4,-3.5,'race2'),('e2_brother',14.55,9.1,-8,'embrace'),('e2_dust',41.582,7.25,-12,'dust'),('e2_pass',55.962,39.0,-1.5,'knows'),('e2_posse',114.959,5.1,-5,'stopped'),('e2_glasses',127.875-.17,9.05,-13,'glasses'),
 ('e2_family',157.292,12.1,-7,'skyline'),('e2_out',167.375,16.0,-3.5,'out1'),('card',191.0,5.5,-10,'end')],
'03':[('e3_face',3.909,7.03,-7,'title'),('e3_terms',19.793,10.4,-9,'terms'),('e3_toofan',89.253,6.4,-9,'forehead'),('e3_hut',124.683,6.95,-8,'hut'),('e3_away',145.663,12.79,-4,'bag'),('e3_ship',169.121,13.6,-10,'jacket'),
 ('boy_tune',189.21,8.08,-6,'ektara'),('e3_brothers',194.7,9.21,-4,'with_us'),('e3_dark',208.683,8.0,-10,'eyes'),('card',215.583,5.5,-10,'end')],
'06':[('e6_gate',20.583-.17,7.8,-8,'title'),('e6_supper',62.692,17.0,-12,'hungry'),('e6_dawn',118.492,8.25,-10,'map'),('e6_fire',133.192,23.6,-2,'cutter'),('e6_ride',162.292,17.15,0,'gallop'),('e6_toofan',200.392,5.4,-9,'embrace')],
'05':[('e5_sly',18.53,6.1,-9,'sleeper'),('e5_pulse',45.4,6.97,-9,'title'),('e5_fight',55.28,6.8,-2,'drop'),('boy_call2',83.42,2.96,-9,'jani'),('e5_page',98.419,8.6,-11,'silent'),('e5_road',132.58,31.4,-7,'ride1')],
'04':[('e4_hunt',0.0,14.9,-4,'scout'),('boy_call3',22.75,4.27,-8,'wall'),('e4_yard',44.2,4.35,-9,'title'),('e4_buggy',85.73,8.6,-8,'buggy'),('e4_slip',111.83,2.7,-11,'slip'),('e3_mizan',124.495,8.33,-12,'fahim'),('e4_pulse',133.65,13.5,-11,'looks'),('e4_breath',167.0,3.28,-13,'handle')],
'08':[('e8_dawn',9.72,3.25,-8,'title'),('e8_step',30.075,21.0,-2,'walk'),('e8_saw',51.845,13.1,-3,'slam'),('e8_dry',88.35,3.65,-8,'notme'),('e8_gallop',96.61,5.0,-2,'gate'),('e8_chase',121.328,12.5,0,'side'),('e8_church',138.75,10.65,-6,'church')],
'09':[('e9_ours',19.35,4.25,-9,'ours'),('e9_papers',78.05,8.6,-10,'samehand'),('e9_home',99.75,23.35,-8,'cups'),('e9_hat',138.54,8.1,-8,'puts'),('e9_pierce',159.88,6.33,-10,'black')],
'07':[('e7_drum',95.23,8.2,-5,'bay'),('e7_answer',140.15,5.65,-11,'iknow'),('e7_far',182.45,11.7,-12,'awake')],
'10':[('e10_breath',.30,2.3,-8,'title'),('e10_camp',13.72,3.3,-6,'trout'),('e10_train',52.45,28.0,-3,'fahim'),('e10_roof',79.078,10.2,-2,'leap'),('e10_jump',98.402,11.24,-3,'niloy'),('e10_hand',139.2,3.05,-7,'shake'),('e10_brothers',156.55,16.2,-3,'write')]}
def go(n):
    p=W+f'edl/ep{n}.json'; e=json.load(open(p)); at=0; t={}
    for s in e['shots']:
        k=f24(s['black']) if 'black' in s else f24(s.get('dur',5.5)) if 'card' in s else max(1,f24((s['out']-s['in'])/s.get('speed',1))); t[s['name']]=(at/24,k/24); at+=k/24*24
    m=[]
    for f,a,d,db,sh in CUES[n]:
        end='end' if f=='card' else None; b=a+d; to=sh
        for nm,(x,y) in t.items():
            if x<b: to=nm
        m.append(dict(file=('cues/')+f,cue_in=0,**{'from':sh},offset=round(a-t[sh][0],4),to=to,end_offset=round(b-t[to][0]-t[to][1],4),db=db,fin=.002,fout=.6 if end else .01))
    e['music']=m; json.dump(e,open(p,'w'),ensure_ascii=False,indent=1)
if __name__=="__main__":
    for n in sys.argv[1:]: go(n)
