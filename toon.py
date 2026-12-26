import cv2,numpy as np
from rembg import new_session,remove
from PIL import Image
im=Image.open('ref/tabby.jpg');im=im.resize((im.width*3,im.height*3),Image.LANCZOS)
s=new_session('isnet-general-use');a=np.array(remove(im,session=s,only_mask=True))
x=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR)
b=x.copy()
for _ in range(5): b=cv2.bilateralFilter(b,9,28,9)
b=cv2.edgePreservingFilter(b,flags=1,sigma_s=20,sigma_r=.25)
hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.35,0,255);n=9;v=hsv[...,2]/255*n;f=np.floor(v);fr=v-f;hsv[...,2]=np.clip((f+1/(1+np.exp(-(fr-.5)*9)))/n*255*1.05,0,255)
b=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
def xdog(s,p,e,phi):
    d=(1+p)*cv2.GaussianBlur(g,(0,0),s)-p*cv2.GaussianBlur(g,(0,0),s*1.6);return np.where(d>e,1,1+np.tanh(phi*(d-e)))
l=np.minimum(xdog(2.2,22,.28,3),1);l=np.clip(l,0.12,1)
out=b*l[...,None]+(1-l[...,None])*np.array([22,20,30])
m=(a>128).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15)));ln=cv2.dilate(m,np.ones((5,5)))-cv2.erode(m,np.ones((7,7)))
ln=cv2.GaussianBlur(ln.astype(np.float32),(0,0),1.2)[...,None]
out=out*(1-ln)+np.array([22,20,30])*ln
A=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))).astype(np.float32),(0,0),1)*255
cv2.imwrite('cut/tabby.png',np.dstack([np.clip(out,0,255),A]).astype(np.uint8))
bg=np.full(out.shape,(204,114,46),np.float32);cv2.imwrite('cut/tabby_prev.jpg',bg*(1-A[...,None]/255)+out*A[...,None]/255)
