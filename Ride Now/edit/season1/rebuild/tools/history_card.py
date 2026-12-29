import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1920,1080;f=ImageFont.truetype("/home/user/higgsfield/Ride Now/edit/fonts/PlayfairDisplay.ttf",58);f.set_variation_by_axes([450])
L=[("In the late 1800s and early 1900s,",0),("Bengali peddlers and seamen made their way to America.",84),("Many settled into Black communities",204),("from New Orleans to Harlem.",288),("Their story was almost forgotten. This one is imagined.",408)]
m=Image.new("L",(W,H),0);d=ImageDraw.Draw(m)
for t,y in L: d.text((W/2,336+y),t,font=f,fill=255,anchor="mm")
m=np.asarray(m,np.float32)[...,None]/255*np.float32((240,230,206))
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","24","-i","-"][:2][:1]+["-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","24","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-r","24","-c:v","libx264","-g","24","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","4","-preset","medium","-crf","17","-maxrate","14000k","-bufsize","28000k","-movflags","+faststart","v2/card/card.mp4"],stdin=subprocess.PIPE)
for n in range(166): p.stdin.write((m*ss(n/12)*(1-ss((n-154)/12))+.5).astype(np.uint8).tobytes())
p.stdin.close();assert p.wait()==0
