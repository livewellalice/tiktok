"""HEYTEA brown sugar boba "lab" review. python3 render.py [test t t ...]"""
import cv2,numpy as np,sys,math,subprocess,os
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=os.path.dirname(os.path.abspath(__file__));W,H,FPS,TOTAL=1080,1920,30,18.0
INK=(28,24,22);PAPER=(246,241,232);BROWN=(150,84,34);RED=(190,44,34)
K=1932/1500  # layout coords are on a 1500px wide photo
P={k:cv2.imread(f'{D}/ref/{k}.jpg') for k in('lab','box','wall')}
def F(s,w='Bold'):return ImageFont.truetype(f'{D}/../fonts/Kanit-{w}.ttf',s)
clamp=lambda x:max(0.,min(1.,x))
ease=lambda x:1-(1-clamp(x))**3
def back(x):x=clamp(x)-1;return 1+2.7*x**3+1.7*x**2
smooth=lambda x:clamp(x)**2*(3-2*clamp(x))
# --- lock the cup: similarity transform from each photo to the lab photo, fitted on the printed cup
CUP={'lab':(290,1070,620,1430),'box':(780,720,1000,930),'wall':(460,900,780,1250)}
def align(k):
    if k=='lab':return np.eye(3)
    s=cv2.SIFT_create(6000,contrastThreshold=.01);r=[]
    for n in(k,'lab'):
        g=cv2.cvtColor(P[n],cv2.COLOR_BGR2GRAY);m=np.zeros_like(g);a,b,c,d=[int(v*K) for v in CUP[n]];m[b:d,a:c]=255
        r.append(s.detectAndCompute(g,m))
    M=[a for a,b in cv2.BFMatcher().knnMatch(r[0][1],r[1][1],k=2) if a.distance<.75*b.distance]
    A,i=cv2.estimateAffinePartial2D(np.float32([r[0][0][m.queryIdx].pt for m in M]),np.float32([r[1][0][m.trainIdx].pt for m in M]),ransacReprojThreshold=6)
    if __name__=='__main__' and len(sys.argv)>1:print(k,'matches',len(M),'inliers',int(i.sum()),'scale %.3f rot %.1f'%(np.hypot(A[0,0],A[1,0]),np.degrees(np.arctan2(A[1,0],A[0,0]))))
    return np.vstack([A,[0,0,1]])
AL={k:align(k) for k in P}
def view(k,cx,cy,s,fx=540,fy=960,rot=0,locked=False,size=(W,H)):
    """photo point (cx,cy) lands on frame point (fx,fy) at scale s"""
    M=np.vstack([cv2.getRotationMatrix2D((cx*K,cy*K),rot,s),[0,0,1]]);M[0,2]+=fx-cx*K;M[1,2]+=fy-cy*K
    if locked:M=M@AL[k]
    return cv2.warpAffine(P[k],M[:2],size,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def over(bg,im,cx,cy,s=1,rot=0,a=1):
    if s<.02 or a<=0:return bg
    h,w=im.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,s);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)  # premultiplied
    al=o[...,3:]*a;return bg*(1-al)+o[...,:3]*a
def pm(img):
    x=np.asarray(img.convert('RGBA')).astype(np.float32);al=x[...,3:]/255
    return np.dstack([x[...,2::-1]*al,al])
def shadowed(im,pad=40,blur=14,op=.38):
    w,h=im.size;c=Image.new('RGBA',(w+2*pad,h+2*pad));m=Image.new('L',c.size,0);m.paste(im.getchannel('A'),(pad,pad+10))
    c.putalpha(m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*op)));c.alpha_composite(im,(pad,pad));return c
@lru_cache(None)
def strip(txt,size,fg=INK,bg=PAPER,w='Bold'):
    f=F(size,w);ls=txt.split('|');bb=[f.getbbox(l,anchor='ls') for l in ls];lh=int(size*1.42)
    tw=max(b[2]-b[0] for b in bb);px,py=int(size*.45),int(size*.3)
    im=Image.new('RGBA',(tw+2*px,lh*len(ls)+2*py),bg+(255,));d=ImageDraw.Draw(im)
    for i,l in enumerate(ls):d.text((im.width/2,py+i*lh+int(size*1.12)),l,font=f,fill=fg,anchor='ms')
    return pm(shadowed(im))
@lru_cache(None)
def lens(R):
    n=R*2+700;im=Image.new('RGBA',(n*2,n*2));d=ImageDraw.Draw(im);c=n;r=R*2
    h=Image.new('RGBA',im.size);e=ImageDraw.Draw(h)
    e.rectangle((c-22,c+r,c+22,c+r+110),fill=(176,172,166,255));e.rectangle((c-10,c+r,c-2,c+r+110),fill=(240,238,234,255))
    e.rounded_rectangle((c-44,c+r+90,c+44,c+r+640),40,fill=INK+(255,));e.rounded_rectangle((c-28,c+r+120,c-16,c+r+600),6,fill=(92,86,82,255))
    im.alpha_composite(h.rotate(38,center=(c,c)))
    d.ellipse((c-r-40,c-r-40,c+r+40,c+r+40),fill=(120,116,112,255));d.ellipse((c-r-32,c-r-36,c+r+30,c+r+28),fill=(214,210,204,255));d.ellipse((c-r-8,c-r-8,c+r+8,c+r+8),fill=(96,92,88,255));d.ellipse((c-r,c-r,c+r,c+r),fill=(0,0,0,0))
    im=im.resize((n,n),Image.LANCZOS);return pm(im)
def magnify(bg,src,x,y,R):
    Y,X=np.mgrid[0:H,0:W];r=np.hypot(X-x,Y-y);a=np.clip(R-r+.5,0,1)[...,None]
    sh=np.clip(1-np.abs(r-R-10)/60,0,1)[...,None]*.35*(r>R)[...,None]
    e=1-.28*np.clip((r/R-.8)/.2,0,1)[...,None]
    return bg*(1-sh)*(1-a)+src*e*a
@lru_cache(None)
def report(n):
    w,h=860,1010;im=Image.new('RGBA',(w,h),PAPER+(255,));d=ImageDraw.Draw(im)
    d.text((60,120),'ผลแล็บ',font=F(100,'ExtraBold'),fill=INK,anchor='ls');d.text((62,190),'บราวน์ชูการ์โบบ้า · HEYTEA',font=F(42,'SemiBold'),fill=BROWN,anchor='ls')
    d.line((60,232,w-60,232),fill=INK,width=5)
    for i,(a,b) in enumerate([('ลายเสือ','ชัดเต็มแก้ว'),('ไข่มุก','แน่นก้นแก้ว'),('หน้าตา','ถ่ายมุมไหนก็สวย')]):
        y=370+i*165
        d.text((60,y-62),a,font=F(38,'SemiBold'),fill=BROWN,anchor='ls')
        if i<n:
            d.text((60,y),b,font=F(66),fill=INK,anchor='ls')
            x=w-130;d.line((x,y-34,x+24,y-6,x+72,y-68),fill=RED,width=14,joint='curve')
        d.line((60,y+38,w-60,y+38),fill=(205,196,182),width=3)
    return pm(shadowed(im))
@lru_cache(None)
def stamp():
    im=Image.new('RGBA',(520,250));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,512,242),26,outline=RED+(255,),width=14)
    d.text((260,176),'ผ่าน!',font=F(150,'ExtraBold'),fill=RED,anchor='ms');return pm(im)
def pop(bg,im,cx,cy,t,rot=0,d=.22):
    return over(bg,im,cx,cy,.55+.45*back(t/d),rot,clamp(t/.07)) if t>=0 else bg
def frame(t):
    if t<2.5:
        q=int(t/.5+1e-6);u=t-q*.5;k=['lab','box','wall','box','lab'][q]
        s=.80+.012*q+.05*(1-ease(u/.3));f=view(k,450,1250,s,430,1270,locked=True).astype(np.float32)
        f=over(f,strip('ชานมแก้วนี้',92),470,205,1,2);z=1+.09*(1-ease(t/.3)) if t>0 else 1.09
        return over(f,strip('ต้องส่งเข้าแล็บ!',122,PAPER,INK,'ExtraBold'),540,447,z,-2)
    if t<5:
        u=t-2.5;pts=[(1040,600),(1105,920),(1140,1255)];q=min(2,int(u/.75));v=u-q*.75;a=pts[max(0,q-1)];b=pts[q];m=ease(v/.35) if q else 1
        cx=a[0]+(b[0]-a[0])*m;cy=a[1]+(b[1]-a[1])*m
        f=view('lab',cx+12,cy,1.06+.03*u,540,1130,rot=-7).astype(np.float32)
        f=pop(f,strip('บนผนังร้าน HEYTEA',70),520,215,u,1.5)
        return pop(f,strip('มีตั้ง 3 แล็บ!',112,PAPER,INK,'ExtraBold'),540,420,u-.25,-2)
    if t<11:
        u=t-5;pts=[(470,850,.98),(590,1080,1.12),(505,1700,1.3)];q=min(2,int(u/2));v=u-q*2
        a=pts[max(0,q-1)];b=pts[q];m=smooth(v/.45) if q else 1;cx,cy,s=[a[i]+(b[i]-a[i])*m for i in range(3)]
        cx+=14*math.sin(u*1.7);cy+=10*math.sin(u*2.3)
        x,y=540,1130+(0 if q==0 else 40*m if q==1 else 40+190*m);R=330
        sc=s+.02*v;f=view('lab',cx,cy,sc,x,y).astype(np.float32)*.8
        dy=(1-ease(u/.4))*900 if q==0 else 0
        mag=1.65-(.35*m if q==2 else 0)+.06*v
        g=view('lab',cx,cy+dy/(sc*K),sc*mag,x,y+dy).astype(np.float32)
        if q==2:g=255*(np.clip(g,0,255)/255)**(1-.38*m)  # light the dark pearls
        f=magnify(f,g,x,y+dy,R);f=over(f,lens(R),x,y+dy)
        T=['ชั้นนมขาวนวล|ลอยอยู่ด้านบน','ลายเสือบราวน์ชูการ์|ไหลเต็มแก้ว','ไข่มุกเม็ดโต|อัดแน่นก้นแก้ว'][q]
        f=pop(f,strip(T,92,INK,PAPER,'ExtraBold'),540,420,v-.3,-1.5)
        return pop(f,strip(f'ส่องจุดที่ {q+1}',52,PAPER,BROWN),300,215,v-.12,-3)
    if t<14.5:
        u=t-11;f=view('box',800,1000,.95+.02*u,540,960)
        f=cv2.GaussianBlur(f,(0,0),14).astype(np.float32)*.72
        n=sum(u>=x for x in(.5,1,1.5));yy=930+(1-back(u/.35))*1300
        sh=9*math.sin(u*70)*math.exp(-(u-2.12)*14) if u>2.12 else 0
        f=over(f,report(n),500+sh,yy,1,1.5)
        if u>2:f=over(f,stamp(),640,1335,1+1.3*(1-ease((u-2)/.13)),11,clamp((u-2)/.06))
        return f
    u=t-14.5;h=W//2;w1=math.sin(u*4*math.pi)*4
    a=view('box',870,840,1.12,270,1060,rot=w1);b=view('wall',560,1080,.72,270,1060)
    off=int((1-ease(u/.3))*1100);f=np.zeros((H,W,3),np.float32)+np.float32(PAPER[::-1])
    A=np.roll(a[:,:h-6],0,0);yA=-off;yB=off
    if off<H:f[:H-off,:h-6]=A[off:];f[off:,h+6:]=b[:H-off,:h-6]
    f=pop(f,strip('แล้วคุณทีมไหน?',118,PAPER,INK,'ExtraBold'),540,290,u-.25,-1.5)
    f=pop(f,strip('คนให้เข้ากัน|ก่อนดื่ม',66),272,560,u-.5,-2);f=pop(f,strip('ดูดเลย|ไม่ต้องคน',66),800,560,u-1,2)
    return pop(f,strip('คอมเมนต์บอกหน่อย!',84,PAPER,RED,'ExtraBold'),500,1420,u-1.5,-2)
def out(t):return np.clip(frame(t),0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[2:]];n=7
        r=[cv2.resize(out(t),(405,720),interpolation=cv2.INTER_AREA) for t in ts];r+=[r[0]*0]*(-len(r)%n)
        cv2.imwrite(sys.argv[1],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)]))
    else:
        from multiprocessing import Pool
        N=int(TOTAL*FPS);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{D}/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','slow','-crf','18','-maxrate','12M','-bufsize','24M','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{D}/heytea_lab_9x16.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as q:
            for f in q.imap(out,[i/FPS for i in range(N)],4):p.stdin.write(f.tobytes())
        p.stdin.close();assert p.wait()==0
