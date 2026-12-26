import json,wave,numpy as np
SR=48000; r=np.random.default_rng(4); x=np.zeros((int(3.3*SR),2)); t=.15      # water falling from a wet man into the puddle: small ringing bubbles
while t<3.05:
    f=r.uniform(900,2300); d=r.uniform(.012,.028); n=int(.12*SR); u=np.arange(n)/SR; b=np.sin(2*np.pi*(f*u+f*3*u*u))*np.exp(-u/d)*np.minimum(1,u/.0008); b[:300]+=r.normal(0,.25,300)*np.exp(-np.arange(300)/60)
    a=r.uniform(.25,1)*(1 if r.random()<.35 else .45); i=int(t*SR); x[i:i+n,0]+=a*.85*b[:len(x)-i]; x[i:i+n,1]+=a*b[:len(x)-i]; t+=r.uniform(.11,.42)
x/=abs(x).max()*1.05; w=wave.open('edl/ep02_drip.wav','wb'); w.setparams((2,2,SR,0,'NONE','')); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
e=json.load(open('tmp/ep02_nofish.json')); c=lambda n,a,b,**k:dict(clip='5c78ccdb',**{'in':a,'out':b},name=n,bed='b_creek',**k)
F=[c('fish_wait',.9,3.4,fin=10),c('fish_ready',5.1,7.45,lines=[dict(at=6.35,to=7.1,who='Udoy',text="Whenever you're ready.")]),c('fish_rock',9.0,11.35),c('fish_go',13.2,15.0),c('fish_pole',15.3,17.7),
   c('fish_sky',21.25,24.6,lines=[dict(at=23.45,to=24.1,who='Udoy',text="It's a good fish.")]),c('fish_back',26.05,29.95)]
e['shots']=F+e['shots']; e['fx']=(e.get('fx') or [])+[dict(file='edl/ep02_drip.wav',shot='fish_sky',offset=0,db=-27)]
json.dump(e,open('edl/ep02.json','w'),indent=1,ensure_ascii=False)
