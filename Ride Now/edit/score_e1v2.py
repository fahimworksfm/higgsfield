import json, sys
sys.path.insert(0,'/tmp/claude-0/s/715059960935/scratchpad/final4')
exec(open('/tmp/claude-0/s/715059960935/scratchpad/final4/score_mix.py').read().split('S="/tmp')[0])   # build() and dec()
S="/tmp/claude-0/s/715059960935/scratchpad/score2/"
CUES=[(S+"s1_hist.mp3",12.8,0,8,-9,0.6,2.5),(S+"s1_dawn.mp3",16.3,0,30.8,-8,1.5,2.5),(S+"s1_poster.mp3",51.77,0,6,2,0.1,1.5),
      (S+"s1_cello.mp3",81.3,0,6,-6,0.2,1.5),(S+"s1_chase.mp3",89.96,0,35,-10,0.3,0.4),(S+"s1_rim.mp3",142.0,0,17,-3,0.5,3.0),
      (S+"s1_stinger.mp3",156.12,0,12,-6,0.3,1.0)]
sp=json.load(open('speech_v2.json'))
pk=build('step3_clone.mov',CUES,sp,'E1-V2_UDOY_RAKIB_clone_score_AUDIO.wav','E1-V2_SCORE_stem.wav'); print('peak',round(pk,2))
