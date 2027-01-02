import cv2,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
R='/home/user/tiktok/heart/'
im=cv2.imread(R+'image3_wired_shut.png').astype(np.float32); H,W=im.shape[:2]
# generous wound outline (coords measured on the 500x889 preview, x2.16)
p=np.array([[192,72],[310,72],[375,118],[368,190],[336,262],[338,420],[348,560],[345,650],[318,715],[262,850],[240,850],[188,715],[152,640],[150,560],[168,430],[170,262],[135,190],[126,118]],np.float32)*2.16
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[p.astype(int)],255)
# membrane fill at low res
s=6; w,h=W//s,H//s
lo=cv2.resize(cv2.GaussianBlur(im,(0,0),4),(w,h),interpolation=cv2.INTER_AREA); ml=cv2.resize(m,(w,h),interpolation=cv2.INTER_NEAREST)>0
ml=cv2.dilate(ml.astype(np.uint8),np.ones((3,3)))>0
idx=-np.ones((h,w),int); ys,xs=np.where(ml); idx[ys,xs]=range(len(ys))
r,c,v=[],[],[]; b=np.zeros((len(ys),3))
for k,(y,x) in enumerate(zip(ys,xs)):
    r.append(k);c.append(k);v.append(4)
    for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
        j=idx[y+dy,x+dx]
        if j>=0: r.append(k);c.append(j);v.append(-1)
        else: b[k]+=lo[y+dy,x+dx]
A=coo_matrix((v,(r,c))).tocsc(); f=lo.copy()
for ch in range(3): f[ys,xs,ch]=spsolve(A,b[:,ch])
fill=cv2.resize(f,(W,H),interpolation=cv2.INTER_CUBIC)
# skin texture borrowed from the intact left chest
tx=im[300:1100,20:260]; tx=tx-cv2.GaussianBlur(tx,(0,0),8)
t=np.concatenate([tx,tx[:,::-1]],1); t=np.concatenate([t,t[::-1]],0); t=np.tile(t,(H//t.shape[0]+1,W//t.shape[1]+1,1))[:H,:W]
fill+=t
a=cv2.GaussianBlur(m,(0,0),9).astype(np.float32)[...,None]/255; a=np.clip(a*1.6,0,1)
sk=im*(1-a)+fill*a
# scar
Y,X=np.mgrid[0:H,0:W].astype(np.float32); cx=540+3*np.sin(Y/90)+1.5*np.sin(Y/31)
t0,t1=190,1720; env=np.clip((Y-t0)/80,0,1)*np.clip((t1-Y)/120,0,1)
d=X-cx
core=(np.exp(-(d/5)**2)*env)[...,None]; halo=(np.exp(-(d/17)**2)*env)[...,None]
sk=sk*(1-.30*halo)+np.array([150,165,222],np.float32)*.30*halo
sk=sk*(1-.55*core)+np.array([205,212,240],np.float32)*.55*core
sk-= (np.exp(-((d-7)/3)**2)*env)[...,None]*14
cv2.imwrite(R+'image6a_healed_skin.png',np.clip(sk,0,255).astype(np.uint8))
# X-ray
def draw(sc=4):
    c=np.zeros((H*2,W*2),np.uint8); k=2.16*2
    for a_,b_,d_ in [((170,214),(250,199),(331,215)),((188,289),(250,279),(314,289)),((186,384),(250,376),(315,383)),((180,471),(250,480),(320,473)),((172,561),(250,576),(328,564)),((190,651),(250,663),(313,651))]:
        x=np.array([a_[0],b_[0],d_[0]],float); q=np.polyfit(x,[a_[1],b_[1],d_[1]],2)
        for lo_,hi_ in((a_[0],236),(264,d_[0])):
            xs_=np.linspace(lo_,hi_,60); pts=np.stack([xs_,np.polyval(q,xs_)],1)*k
            cv2.polylines(c,[pts.astype(int)],False,255,15,cv2.LINE_AA)
        xs_=np.linspace(236,264,60); ph=(xs_-236)/28*3*np.pi
        for sg in(1,-1):
            pts=np.stack([xs_,np.polyval(q,xs_)+sg*3.2*np.sin(ph)],1)*k
            cv2.polylines(c,[pts.astype(int)],False,255,13,cv2.LINE_AA)
        y0=b_[1]
        for p0,p1 in(((262,y0-2),(276,y0-20)),((238,y0+2),(224,y0+20))):
            cv2.line(c,tuple(int(v*k) for v in p0),tuple(int(v*k) for v in p1),255,14,cv2.LINE_AA)
    return cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
wire=draw()
wm=cv2.GaussianBlur(wire,(0,0),1.6)[...,None]; gl=(cv2.GaussianBlur(wire,(0,0),9)*.9+cv2.GaussianBlur(wire,(0,0),32)*1.0)[...,None]
g=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
inner=cv2.erode(m,np.ones((45,45),np.uint8)); bone=cv2.GaussianBlur((inner>0).astype(np.float32),(0,0),12)[...,None]
bb=(inner>0).astype(np.float32); bb=cv2.GaussianBlur(bb,(0,0),9)[...,None]
lum=cv2.GaussianBlur(cv2.inpaint(g.astype(np.uint8),(cv2.dilate((wire>.05).astype(np.uint8),np.ones((17,17)))),9,cv2.INPAINT_TELEA).astype(np.float32),(0,0),2)[...,None]
lum=np.clip((lum-70)/150,0,1)
glow=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),90)[...,None]
dk=sk*(1-.30*glow)
crack=np.abs(X-540)<16
L2=lum[...,0].copy(); L2[crack]=np.nan
side=np.nanmean(np.where((np.abs(X-540)<45)&~crack,L2,np.nan),axis=1,keepdims=True); side=cv2.GaussianBlur(np.nan_to_num(side).astype(np.float32),(1,0),sigmaX=.1,sigmaY=12) if False else np.nan_to_num(side)
w_=np.clip((20-np.abs(X-540))/8,0,1)*.75
lum2=(lum[...,0]*(1-w_)+side*w_)[...,None]
pw=np.clip((lum2-.35)/.5,0,1)**1.2*bb
bn=cv2.morphologyEx(((pw[...,0]>.12)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((23,23)))
bn[1700:]=0
n,l,st,_=cv2.connectedComponentsWithStats(bn)
keep=np.zeros((H,W),np.float32)
for i in range(1,n):
    yy,xx=np.where(l==i)
    if st[i,4]>1500 and abs(xx.mean()-540)<60 and yy.min()>215: keep[l==i]=1
print([(st[i].tolist()) for i in range(1,n) if st[i,4]>1500])
keep=cv2.GaussianBlur(cv2.dilate(keep,np.ones((9,9))),(0,0),4)[...,None]
pw=pw*keep
dk=sk*(1-.42*glow)
o=dk*(1-.55*pw)+(np.array([255,222,185],np.float32)*(.35+.6*lum2))*.55*pw
o=np.maximum(o,0)
scr=lambda b,l:255-(255-b)*(1-np.clip(l,0,1))
o=scr(o,gl*np.array([1,.72,.42],np.float32)*.6)
o=o*(1-.85*wm)+np.array([255,250,232],np.float32)*.85*wm
cv2.imwrite(R+'image6b_xray_wires.png',np.clip(o,0,255).astype(np.uint8))
v=np.hstack([im,sk,o]+[cv2.cvtColor((wire*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)]); cv2.imwrite('v.jpg',cv2.resize(np.clip(v,0,255).astype(np.uint8),None,fx=.45,fy=.45))
