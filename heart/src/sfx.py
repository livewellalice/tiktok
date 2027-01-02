"""Synthesised effects + clip sound, placed on the picture. Writes sfx.wav (48k stereo)."""
import numpy as np, subprocess
from scipy.signal import butter, sosfilt
SR=48000; T=28.5; rng=np.random.default_rng(7)
mix=np.zeros(int(SR*(T+1)))
def bp(x,lo,hi): return sosfilt(butter(3,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(3,f,fs=SR,output='sos'),x)
def t(d): return np.arange(int(SR*d))/SR
def put(x,at,g=1.0):
    i=int(at*SR); x=x[:len(mix)-i]; mix[i:i+len(x)]+=x*g
def norm(x): return x/(np.abs(x).max()+1e-9)
def load(f,ss,to,tempo=1.0):
    a=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-to',str(to),'-i',f,'-af',f'atempo={tempo}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(a,np.float32).astype(float).copy(); n=min(len(x)//4,480)
    x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
def zip_(d=.34,up=1):
    k=t(d); s=k/d; f=1400*(2.6**(s*up)); ph=2*np.pi*np.cumsum(f)/SR
    teeth=(np.sin(2*np.pi*np.cumsum(70+60*s)/SR)>.2)
    x=bp(rng.normal(size=len(k)),1800,8000)*.8*teeth+np.sin(ph)*.16+np.sin(ph*2.76)*.08
    return norm(x*np.sin(np.pi*s)**.6)
def creak(d=.5):
    k=t(d); x=np.zeros(len(k)); p=0
    while p<d:
        i=int(p*SR); n=int(.02*SR); q=np.arange(min(n,len(k)-i))/SR
        x[i:i+len(q)]+=np.exp(-q*260)*np.sin(2*np.pi*(620+500*p/d)*q)*(.5+.5*rng.random()); p+=.011+.008*rng.random()
    return norm(x*np.sin(np.pi*k/d)**.5)
def click():
    k=t(.35); return norm(np.exp(-k*55)*np.sin(2*np.pi*2150*k)*.6+np.exp(-k*80)*np.sin(2*np.pi*3480*k)*.4+np.exp(-k*28)*np.sin(2*np.pi*150*k)*.9+np.exp(-k*300)*rng.normal(size=len(k))*.5)
def whoosh(d=.8,peak=.6):
    k=t(d); s=k/d; e=np.where(s<peak,(s/peak)**2.2,((1-s)/(1-peak))**1.6)
    return norm((bp(rng.normal(size=len(k)),250,1400)+.5*bp(rng.normal(size=len(k)),1400,5000)*e)*e)
def thud():
    k=t(.9); return norm(np.exp(-k*6)*np.sin(2*np.pi*np.cumsum(48+50*np.exp(-k*22))/SR)+.15*lp(rng.normal(size=len(k)),500)*np.exp(-k*40))
def squish(d=.45):
    k=t(d); s=k/d; f=260+220*np.sin(2*np.pi*(2.2*s+rng.random()))
    x=np.sin(2*np.pi*np.cumsum(f)/SR)*.3*(rng.random()+.4)+bp(rng.normal(size=len(k)),300,1500)
    am=np.interp(np.arange(len(k)),np.linspace(0,len(k),14),rng.random(14))
    return norm(x*am*np.sin(np.pi*s))
def crackle(d,rate=42):
    k=t(d); x=np.zeros(len(k))
    for i in range(int(d*rate)):
        p=(rng.random()**.75)*(d-.03); j=int(p*SR); q=np.arange(int(.02*SR))/SR
        x[j:j+len(q)]+=np.exp(-q*(300+500*rng.random()))*np.sin(2*np.pi*(1800+4500*rng.random())*q)*rng.random()**2
    return norm(x)
def shimmer(f0,d=1.1):
    k=t(d); return norm(sum(np.sin(2*np.pi*f0*m*k)*np.exp(-k*(3+m))/m for m in (1,2,3.01))*np.minimum(k/.015,1))
# clip 1: saw loop over the cut, then its own retractor + heartbeats
def xf(x,a_,b_):
    x=x.copy(); n=int(a_*SR); m=int(b_*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m); return x
C='../clip1/c.mp4'
put(xf(load(C,.05,2.1),.05,.3),0,1.0); put(xf(load(C,.5,2.4),.3,.05),1.75,1.0); put(xf(load(C,1.5,2.4),.3,.05),3.4,1.0)
put(whoosh(.9,.45),0,.38)
put(load(C,2.7,4.6),4.3,1.1); put(thud(),4.55,.35); put(load(C,4.7,6.54,1.25),5.85,1.0)
# clip 2
put(load('c2.mp4',0.04,1.15),7.35,.7); put(creak(.6),8.4,.16)
for i,a in enumerate([9.35,9.72,10.08,10.44,10.8,11.16]): put(zip_(.34),a,.24+.015*i)
put(creak(.9),11.1,.24); put(click(),12.05,.8); put(thud(),12.05,.45)
# clip 3
put(whoosh(1.7,.8),13.95,.34); put(load('c3.mp4',0,4,.8),13.9,1.1)
for a in (15.8,16.4,17.1,17.7,18.3): put(squish(.5),a,.18)
# clip 4
put(crackle(2.6),20.6,.34); put(thud(),22.75,.6)
# clip 5b
put(whoosh(.9,.62),22.75,.5)
put(load('c5b.mp4',0,4,.78),23.35,.55)
for i,f in enumerate([523,587,659,784,880,1047]): put(shimmer(f),25.45+i*.31,.10)
mix=np.tanh(mix*1.05)*.9
mix[int(SR*(T-.35)):int(SR*T)]*=np.linspace(1,0,int(SR*T)-int(SR*(T-.35)))
out=np.stack([mix[:int(SR*T)]]*2,1).astype(np.float32)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','sfx.wav'],input=out.tobytes(),check=True)
print('peak',np.abs(out).max())
