"""Intro camera move: fast push-in to the saw, follow the cut, pull back for the heart."""
import cv2,numpy as np,subprocess
W,H=1080,1920; fr=[]
for f,n in (('r1',126),('r2',54),('r3',39)):
    c=cv2.VideoCapture(f's2/{f}.mp4'); q=[]
    while True:
        ok,x=c.read()
        if not ok: break
        q.append(x)
    q=q[:n]; q+=[q[-1]]*(n-len(q)); fr+=q
ss=lambda t,a,b:(lambda u:u*u*u*(u*(6*u-15)+10))(np.clip((t-a)/(b-a),0,1))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','unsharp=5:5:0.7','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','s2/intro.mp4'],stdin=subprocess.PIPE)
h,w=fr[0].shape[:2]; base=W/w; off=(h*base-H)/2; rng=np.random.default_rng(3); cy=None
for i,x in enumerate(fr):
    t=i/30
    z=1.06+.44*ss(t,-.35,1.15)+.07*ss(t,1.1,3.9); z=z+(1-z)*ss(t,3.75,5.5)
    src=.35+t/2.1 if t<4.2 else 2.35
    saw=np.interp(src,[0,.5,1,1.5,2,2.35],[.10,.165,.33,.58,.87,.9])*H
    ty=np.clip(saw-.36*H/z,0,H-H/z); cy=ty if cy is None else cy+(ty-cy)*.16; cy=np.clip(cy,0,H-H/z)
    shake=1.6*(1-ss(t,3.3,3.9)); dx,dy=rng.normal(size=2)*shake
    cx=(W-W/z)/2; s=base*z
    M=np.array([[s,0,-cx*z+(dx if z>1.02 else 0)],[0,s,-(cy+off)*z+(dy if z>1.02 else 0)]],np.float64)
    p.stdin.write(cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close(); p.wait()
