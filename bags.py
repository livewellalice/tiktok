import cv2,numpy as np
im=cv2.imread('ref/bags.jpg');h,w=im.shape[:2]
# polygons per bag (eyeballed), refined with grabCut
P={'chicken':[(75,92),(344,96),(345,190),(396,622),(394,640),(125,667),(28,642),(30,610),(72,170)],
'lamb':[(378,98),(626,104),(628,185),(673,590),(670,606),(425,631),(394,622),(384,300),(350,240),(378,170)],
'salmon':[(660,103),(893,105),(893,185),(939,565),(936,580),(706,602),(674,592),(645,235),(660,165)],
'tuna':[(918,108),(1139,112),(1140,190),(1182,540),(1180,556),(962,579),(938,570),(905,225),(918,165)]}
for n,p in P.items():
    m=np.full((h,w),cv2.GC_BGD,np.uint8);poly=np.zeros((h,w),np.uint8);cv2.fillPoly(poly,[np.array(p)],255)
    big=cv2.dilate(poly,np.ones((13,13)));small=cv2.erode(poly,np.ones((15,15)))
    m[big>0]=cv2.GC_PR_BGD;m[poly>0]=cv2.GC_PR_FGD;m[small>0]=cv2.GC_FGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5)));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9)))
    x,y,ww,hh=cv2.boundingRect(a);s=2
    c=cv2.resize(im[y:y+hh,x:x+ww],None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);A=cv2.resize(a[y:y+hh,x:x+ww],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);A=cv2.GaussianBlur(A,(0,0),1.5)
    cv2.imwrite(f'cut/{n}.png',np.dstack([c,A]))
    print(n,c.shape)
