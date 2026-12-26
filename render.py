import cv2,numpy as np,json,sys,math,subprocess
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
from tl import *
W,H=1080,1920
MO=json.load(open('mouth.json'));V=np.load('voice.npy');SR=44100
NAVY=(16,34,74);YEL=(255,221,51);BLUE=(46,114,204)
def F(s,w='ExtraBold'):return ImageFont.truetype(f'fonts/Kanit-{w}.ttf',s)
nF=int(round(TOTAL*FPS))
E=np.array([np.sqrt(np.mean(V[max(0,int((i-.3)/FPS*SR)):int((i+1.3)/FPS*SR)]**2)) if i<nF else 0 for i in range(nF)])
E=np.clip(E/.2,0,1)
def dp(t0,t1,tag,a,b,ref):
    """choose footage frames so mouth openness follows the voice"""
    o=MO[f'{tag}{ref}'];ids=np.arange(a,b+1);op=np.array([o[str(i)][0] for i in ids]);op=(op-op.min())/(np.percentile(op,95)-op.min());op=np.clip(op,0,1)
    p=np.array([[o[str(i)][1],o[str(i)][2]] for i in ids],float)
    D=np.abs(ids[:,None]-ids[None]);P=np.abs(p[:,None]-p[None]).sum(2)
    J=np.where(D==1,0,np.where(D==0,.12,np.where(D==2,.05,.9+P*.08)))
    f0,f1=round(t0*FPS),round(t1*FPS);en=E[f0:f1];n=len(en)
    c=2.2*np.abs(op-en[0]);B=[]
    for k in range(1,n):
        m=c[:,None]+J;q=m.argmin(0);B.append(q);c=m[q,np.arange(len(ids))]+2.2*np.abs(op-en[k])
    s=[int(c.argmin())]
    for q in B[::-1]:s.append(int(q[s[-1]]))
    return [int(ids[k]) for k in s[::-1]]
def rt(t0,t1,kn):
    f0,f1=round(t0*FPS),round(t1*FPS);x=[k[0] for k in kn];y=[k[1] for k in kn]
    return [int(round(np.interp(i/FPS-t0,x,y)*FPS))+1 for i in range(f0,f1)]
SEQ={}
def put(t0,L,tag):
    for k,i in enumerate(L):SEQ[round(t0*FPS)+k]=(tag,i)
put(0,rt(0,1.75,[(0,.2),(1.65,1.7),(1.75,1.8)]),'a')
put(1.75,rt(1.75,7.4,[(0,3.05),(.24,3.25),(2.3,5.03),(2.4,5.55),(5.2,8.2),(5.65,8.75)]),'a')
put(7.4,rt(7.4,10.6,[(0,.2),(.14,.31),(.75,.89),(.9,1.37),(2.75,3.24),(3.2,3.75)]),'b')
q=11.47-10.6
put(10.6,rt(10.6,19.2,[(0,4.1),(q,4.9),(q+2.88,7.87),(q+2.96,8.51),(q+4.6,9.85),(q+4.75,10.5),(q+5.45,11.38),(q+5.6,11.87),(q+7.4,13.33),(8.6,13.85)]),'b')
put(19.2,dp(19.2,24.3,'b',34,95,70),'b')
put(24.3,dp(24.3,29.0,'a',113,215,150),'a')
put(29.0,dp(29.0,36.4,'a',113,205,150),'a')
put(38.55,dp(38.55,42.2,'a',128,206,150),'a');put(42.2,rt(42.2,42.8,[(0,8.6),(.6,9.35)]),'a')
put(42.8,dp(42.8,48.5,'a',113,206,150),'a')
put(48.5,dp(48.5,50.25,'a',128,206,150),'a')
put(50.25,rt(50.25,51.5,[(0,3.2),(1.25,4.45)]),'a');put(51.5,dp(51.5,54.25,'a',108,206,150),'a');put(54.25,rt(54.25,55.8,[(0,8.6),(.8,9.4),(1.55,10.0)]),'a')
def sharp(x):return np.clip(cv2.addWeighted(x,1.45,cv2.GaussianBlur(x,(0,0),1.6),-.45,0),0,255)
def foot(tag,i,z=1,cx=384,cy=672,flip=False,pre=None,dy=0):
    im=cv2.imread(f'fr/{tag}{i:04d}.png')
    if pre is not None:im=pre(im)
    s=H/1344*z
    cx=min(max(cx,W/2/s),768-W/2/s);cy=min(max(cy,H/2/s),1344-H/2/s)
    M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s+dy]])
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    o=sharp(o)
    return (o[:,::-1] if flip else o).copy()
def over(bg,rgba,x,y,a=1.):
    h,w=rgba.shape[:2];x,y=int(round(x)),int(round(y));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return bg
    r=rgba[y0-y:y1-y,x0-x:x1-x];al=r[...,3:].astype(np.float32)/255*a
    bg[y0:y1,x0:x1]=(bg[y0:y1,x0:x1]*(1-al)+r[...,:3]*al).astype(np.uint8);return bg
def place(bg,rgba,cx,cy,s=1,rot=0,a=1):
    if s<=.01:return bg
    h,w=rgba.shape[:2];D=int(math.hypot(w,h)*s)+4
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,s);M[0,2]+=D/2-w/2;M[1,2]+=D/2-h/2
    pm=rgba.astype(np.float32);pm[...,:3]*=pm[...,3:]/255
    r=cv2.warpAffine(pm,M,(D,D),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR);r[...,:3]=r[...,:3]*255/np.maximum(r[...,3:],1)
    return over(bg,np.clip(r,0,255).astype(np.uint8),cx-D/2,cy-D/2,a)
def ease(t,d=.38):
    """pop with overshoot"""
    if t<=0:return 0
    u=min(1,t/d);return 1+2.2*(u-1)**3+1.2*(u-1)**2
def bgr(im):return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
@lru_cache(None)
def bag(n,w):
    b=cv2.imread(f'cut/{n}.png',-1);s=w/b.shape[1];b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    p=16;b=cv2.copyMakeBorder(b,p,p,p,p,cv2.BORDER_CONSTANT);a=b[...,3]
    wh=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(2,(15,15))),(0,0),1);dk=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(2,(23,23))),(0,0),1)
    o=np.zeros_like(b,np.float32);o[...,:3]=(74,34,16)
    for al,c in((wh,np.float32([255,255,255])),(a,b[...,:3].astype(np.float32))):
        k=al[...,None]/255.;o[...,:3]=o[...,:3]*(1-k)+c*k
    o[...,3]=dk;return o.astype(np.uint8)
@lru_cache(None)
def cap(txt,hl,big):
    L=txt.split('|');s=170 if big else 84
    d=ImageDraw.Draw(Image.new('RGBA',(9,9)))
    while max(d.textlength(l,font=F(s)) for l in L)>(960 if big else 900):s-=3
    f=F(s);lh=int(s*1.38);im=Image.new('RGBA',(W,lh*len(L)+80));d=ImageDraw.Draw(im)
    for k,l in enumerate(L):
        x=(W-d.textlength(l,font=f))/2;y=20+k*lh
        d.text((x+5,y+8),l,font=f,fill=NAVY,stroke_width=max(9,s//9),stroke_fill=NAVY)
        d.text((x,y),l,font=f,fill='white',stroke_width=max(9,s//9),stroke_fill=NAVY)
        if hl and hl in l:
            d.text((x+d.textlength(l[:l.index(hl)],font=f),y),hl,font=f,fill=YEL)
    return bgr(im)
def icon(d,k,x,y,r):
    o=dict(outline=NAVY,width=5)
    if k=='drop':
        P=[(x+r*.72*math.sin(a)*(math.sin(a/2)**1.3),y-r*math.cos(a)) for a in np.linspace(0,2*math.pi,60)]
        d.polygon(P,fill=(255,150,60),outline=NAVY,width=5);d.arc([x-r*.45,y,x+r*.3,y+r*.7],90,180,fill='white',width=7)
    if k=='berry':
        for dx,dy in((-.45,.25),(.45,.3),(0,-.35)):
            c=[x+dx*r-r*.5,y+dy*r-r*.5,x+dx*r+r*.5,y+dy*r+r*.5];d.ellipse(c,fill=(214,32,58),**o);d.ellipse([c[0]+r*.22,c[1]+r*.18,c[0]+r*.42,c[1]+r*.36],fill='white')
    if k=='bug':
        for dx,dy,c in((-.4,-.3,(255,196,46)),(.35,-.05,(120,205,90)),(-.2,.5,(90,190,235))):
            d.rounded_rectangle([x+dx*r-r*.52,y+dy*r-r*.26,x+dx*r+r*.52,y+dy*r+r*.26],r*.26,fill=c,**o)
    if k=='husk':
        for a in(-50,-18,18,50):
            q=math.radians(a);ex,ey=x+math.sin(q)*r*.6,y-math.cos(q)*r*.6+r*.3
            d.line([x,y+r*.9,ex,ey],fill=NAVY,width=5);d.ellipse([ex-r*.2,ey-r*.36,ex+r*.2,ey+r*.3],fill=(222,178,96),**o)
    if k=='hair':
        d.ellipse([x-r*.8,y-r*.7,x+r*.8,y+r*.7],fill=(190,140,95),**o)
        for q in(.2,.4,.6):d.arc([x-r*q*1.1,y-r*q,x+r*q*1.1,y+r*q],20+q*300,250+q*300,fill=NAVY,width=5)
    if k=='leaf':
        for a in(-60,-30,0,30,60):
            q=math.radians(a);t=(x+math.sin(q)*r,y+r*.7-math.cos(q)*r*1.5);n=(math.cos(q)*r*.17,math.sin(q)*r*.17)
            m=((x+t[0])/2,(y+r*.7+t[1])/2);d.polygon([(x,y+r*.8),(m[0]-n[0],m[1]-n[1]),t,(m[0]+n[0],m[1]+n[1])],fill=(96,186,86),outline=NAVY,width=5)
@lru_cache(None)
def card(k,l1,l2,w=880):
    im=Image.new('RGBA',(w+20,250));d=ImageDraw.Draw(im)
    d.rounded_rectangle([12,16,w+12,236],46,fill=NAVY);d.rounded_rectangle([4,4,w+2,222],46,fill=(255,255,255),outline=NAVY,width=7)
    d.ellipse([28,24,206,202],fill=YEL,outline=NAVY,width=6);icon(d,k,117,113,60)
    s=66
    while d.textlength(l1,font=F(s))>w-250:s-=2
    d.text((230,68),l1,font=F(s),fill=BLUE,anchor='lm')
    s=46
    while d.textlength(l2,font=F(s,'SemiBold'))>w-250:s-=2
    d.text((230,152),l2,font=F(s,'SemiBold'),fill=NAVY,anchor='lm');return bgr(im)
@lru_cache(None)
def pill(t,s,fg,bg):
    f=F(s);d=ImageDraw.Draw(Image.new('RGBA',(9,9)));w=int(d.textlength(t,font=f))+90;h=int(s*1.75)
    im=Image.new('RGBA',(w+16,h+18));d=ImageDraw.Draw(im);d.rounded_rectangle([10,12,w+10,h+12],h//2,fill=NAVY);d.rounded_rectangle([3,3,w+3,h+3],h//2,fill=bg,outline=NAVY,width=7)
    d.text((w/2+3,h/2+3),t,font=f,fill=fg,anchor='mm');return bgr(im)
@lru_cache(None)
def star():
    im=Image.new('RGBA',(120,120));d=ImageDraw.Draw(im);P=[]
    for k in range(8):
        r=56 if k%2==0 else 15;P.append((60+r*math.sin(k*math.pi/4),60-r*math.cos(k*math.pi/4)))
    d.polygon(P,fill=(255,250,205),outline=NAVY,width=3);return bgr(im)
@lru_cache(None)
def arrow():
    im=Image.new('RGBA',(300,300));d=ImageDraw.Draw(im)
    P=[(40,260),(56,110),(98,152),(214,36),(264,86),(148,202),(190,244)];d.polygon([(x+9,y+11) for x,y in P],fill=NAVY);d.polygon(P,fill=YEL,outline=NAVY,width=10);return bgr(im)
@lru_cache(None)
def rays_base():
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);return np.arctan2(yy-900,xx-540),xx,yy
def stage(t,c1=(204,114,46),c2=(222,140,72),floor=1400,fc=(69,219,245)):
    th,xx,yy=rays_base();k=np.clip(np.sin(th*9+t*.35)*40+.5,0,1)[...,None]
    b=np.float32(c1)*(1-k)+np.float32(c2)*k
    e=floor+((xx-540)/540)**2*50;f=np.clip(yy-e,0,1)[...,None];b=b*(1-f)+np.float32(fc)*f
    ln=np.clip(5-np.abs(yy-e),0,1)[...,None];return (b*(1-ln)+np.float32([74,34,16])*ln).astype(np.uint8)
def catcut(i,z,flip=False):
    im=cv2.imread(f'fr/a{i:04d}.png');a=cv2.imread(f'mt/a{i:04d}.png',0)
    a=np.clip((a.astype(np.float32)-90)*2.2,0,255).astype(np.uint8)
    r=np.dstack([im,a]);r=cv2.resize(r,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC);r[...,:3]=sharp(r[...,:3]);return r[:,::-1].copy() if flip else r
rg=np.random.default_rng(3);BER=sorted([(285+194*(.5+.46*math.sqrt(rg.random())*math.cos(u)),1106+20*math.sin(u)*rg.random()-rg.random()*26) for u in rg.random(60)*6.28],key=lambda p:p[1])
def berries(im):
    for x,y in BER:
        c=(int(x*8),int(y*8));cv2.circle(im,c,16*8,(38,20,30),-1,cv2.LINE_AA,3);cv2.circle(im,c,int(13.5*8),(52,34,206),-1,cv2.LINE_AA,3);cv2.circle(im,(c[0]-36,c[1]-40),28,(225,215,255),-1,cv2.LINE_AA,3)
    return im
@lru_cache(None)
def tabby():
    t=cv2.imread('cut/tabby.png',-1);return t[:1400]
def tab(op,z):
    t=tabby().copy()
    if op>.12:
        c=(664,628);ax=(int(34+16*op),int(8+44*op));cy=c[1]+ax[1]//2+4
        cv2.ellipse(t,(c[0],cy),(ax[0]+5,ax[1]+5),18,0,360,(26,20,24,255),-1,cv2.LINE_AA);cv2.ellipse(t,(c[0],cy),ax,18,0,360,(48,24,96,255),-1,cv2.LINE_AA)
        cv2.ellipse(t,(c[0]-4,cy+int(ax[1]*.45)),(int(ax[0]*.62),max(2,int(ax[1]*.42))),18,0,360,(140,120,235,255),-1,cv2.LINE_AA)
    return t
def frame(n):
    t=n/FPS;sc=max((v,k) for k,v in S.items() if v<=t+1e-6)[1];u=t-S[sc];s=SEQ.get(n)
    if sc=='s1':
        o=foot(*s) if t<1.75 else foot(*s,z=1.04+.012*(t-1.75),cy=650)
    elif sc=='s2':o=foot(*s)
    elif sc=='s2b':
        o=foot(*s,cx=384)
        k=ease(t-14.0)
        o=place(o,bag('chicken',430),835,1010+6*math.sin(t*3),k,-3+1.5*math.sin(t*2.2))
        if t>16.4:o=place(o,pill('ทำจากเนื้อแท้',66,YEL,(214,32,58)),540,215,ease(t-16.4),-3)
    elif sc=='s3':
        o=foot(*s,flip=True,dy=330)
        o=place(o,card('drop','น้ำมันปลาแซลมอน','Omega 3, EPA & DHA'),540,330,ease(t-20.6))
        for j,(x,y) in enumerate([(200,900),(860,760),(300,1250),(800,1150),(560,1020),(150,620)]):
            q=(u*1.1+j*.37)%1;o=place(o,star(),x,y,1.0*math.sin(q*math.pi),q*60)
    elif sc=='s4':
        o=foot(*s,z=1.03,pre=berries,dy=190);o=place(o,card('berry','แครนเบอร์รี่','บำรุงระบบทางเดินปัสสาวะ'),540,300,ease(u-.55)*.92)
    elif sc=='s5':
        o=stage(t,floor=1560);c=catcut(s[1],1.62);o=over(o,c,540-376*1.62,470);
        for j,(tt,a) in enumerate([(29.15,('bug','พรีไบโอติก + โพสต์ไบโอติก','ดูแลลำไส้')),(31.6,('husk','ไซเลี่ยมฮัสก์','ใยอาหาร ช่วยขับก้อนขน'))]):
            o=place(o,card(*a),540,270+j*245,ease(t-tt)*.94,0)
    elif sc=='s6':
        o=stage(t,(69,219,245),(120,232,250),floor=2100);z=1.02;yy=640+(1-min(1,ease(u,.3)))*500+8*math.sin(t*9)
        o=place(o,tab(float(E[n]),z),520,yy+550,.98,2*math.sin(t*5))
    elif sc=='s7':
        o=foot(*s,z=1.55+.03*u,cx=375,cy=520,flip=True,dy=300);o=place(o,card('leaf','ยัคคา (Yucca)','ช่วยลดกลิ่นจากการขับถ่าย'),540,290,ease(u-.5)*.94)
    elif sc=='s8':
        o=stage(t);c=catcut(s[1],.92);o=over(o,c,540-376*.92,1010)
        for j,(nm,tt) in enumerate([('chicken',45.2),('lamb',45.74),('salmon',46.32),('tuna',47.58)]):
            e=t-tt;b=1+.16*max(0,1-abs(e-.25)/.25) if e>0 else 1
            if e>0:o=place(o,bag(nm,262),172+j*243,760+(j%2)*26,ease(e)*b,[-4,2,-2,4][j])
        o=place(o,pill('พรามี่ คาร์นิวอร์ 4 รส',72,NAVY,YEL),540,330,ease(u-.2))
    elif sc=='s9':o=foot(*s,z=1.5,cx=375,cy=560)
    else:
        o=stage(t);c=catcut(s[1],1.16);o=over(o,c,690-376*1.16,460)
        o=place(o,bag('salmon',330),215,1070,ease(u-.05),-5+1.5*math.sin(t*3));
        o=place(o,pill('กดตะกร้าเลย!',104,YEL,(214,32,58)),540,340,ease(u-.3)*(1+.035*math.sin(t*8)),-2)
        o=place(o,pill('สูตรสำหรับแมวโต',40,NAVY,(255,255,255)),540,480,ease(u-.9))
        b=abs(math.sin(t*5))*34;o=place(o,arrow(),190+b,1560-b,ease(u-.35)*.95)
    for a,b,tx,hl,big in CAP:
        if a<=t<b:
            c=cap(tx,hl,big);y=dict(s5=1530,s6=1530,s8=1590,s9b=1350,s3=1450,s4=1420,s7=1500).get(sc,1390)
            o=place(o,c,540 if sc!='s9b' else 620,y,.6+.4*min(1.05,ease(t-a,.2)));break
    return o
if __name__=='__main__':
    if sys.argv[1]=='test':
        T=[float(x) for x in sys.argv[2:]];I=[cv2.resize(frame(round(x*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in T]
        while len(I)%6:I.append(I[0]*0)
        cv2.imwrite('clip/test.jpg',np.vstack([np.hstack(I[k:k+6]) for k in range(0,len(I),6)]))
    else:
        cv2.setNumThreads(1);k,m=int(sys.argv[1]),int(sys.argv[2]);a,b=nF*k//m,nF*(k+1)//m
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -threads 1 -preset veryfast -crf 16 -pix_fmt yuv420p out/p{k}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();p.wait()
