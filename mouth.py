import cv2,numpy as np,json
from multiprocessing import Pool
# reference nose templates
def run(a):
    tag,i0,i1,ref,box=a
    x,y,w,h=box;T=cv2.imread(f'fr/{tag}{ref:04d}.png')[y:y+h,x:x+w]
    out={};px,py=x,y;order=list(range(ref,i1+1))+list(range(ref-1,i0-1,-1))
    for i in order:
        if i==ref-1:px,py=x,y
        im=cv2.imread(f'fr/{tag}{i:04d}.png');X0=max(0,px-40);Y0=max(0,py-40)
        R=im[Y0:py+h+40,X0:px+w+40];best=None
        for s in ([1.0] if tag=='a' else [.9,.95,1,1.05,1.1,1.15,1.2,1.25]):
            t=cv2.resize(T,None,fx=s,fy=s);m=cv2.matchTemplate(R,t,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(m)
            if best is None or v>best[0]:best=(v,l,s)
        v,l,s=best;px,py=X0+l[0],Y0+l[1]
        cx=px+w*s/2;by=py+h*s
        M=im[int(by+(8 if tag=='a' else 22*s)):int(by+(62 if tag=='a' else 110*s)),int(cx-(30 if tag=='a' else 45*s)):int(cx+(30 if tag=='a' else 45*s))].astype(int);lum=M.mean(2)
        out[i]=(round(float(((lum<135)).mean()),3),int(cx),int(by),round(v,2),s)
    return tag+str(ref),out
if __name__=='__main__':
    J=[('a',73,243,150,(335,398,64,32)),('b',12,95,70,(337,317,72,44))]
    res=dict(Pool(3).map(run,J));json.dump(res,open('mouth.json','w'))
    for k,o in res.items():
        print(k,[(i,o[i][0],o[i][1],o[i][2],o[i][3]) for i in sorted(o)][::5])
