import numpy as np, wave, json
SR=48000; x=np.load('tmp/road.npy'); d=json.load(open('tmp/ep05_chacha.json'))
q=[s for s in d['shots'] if s.get('name')=='chacha'][0]; D=round((q['out']-q['in'])*24)/24
a=int(9.6*SR); y=np.concatenate([x[:a],x[a+round(D*SR):]])   # the join falls inside the cue's own silence, 9.51 to 15.54
w=wave.open('cues/e5_road_nochacha.wav','wb'); w.setparams((2,2,SR,0,'NONE','')); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes()); w.close()
d['shots'].remove(q)
for s in d['shots']:
    if s.get('name')=='paper': s.pop('over')
    if s.get('name')=='nothim': s.pop('sub')
for m in d['music']:
    if m['file']=='cues/e5_road': m['file']='cues/e5_road_nochacha'
json.dump(d,open('edl/ep05.json','w'),indent=1,ensure_ascii=False); print(D)
