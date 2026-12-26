import numpy as np,subprocess,json
from scipy.signal import butter,sosfilt
SR=44100
def load(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
from tl import *
N=int(TOTAL*SR);v=np.zeros(N)
for n,a,b,t in VOICE:
    x=load(f'aud/{n}.mp3');x=x[int(a*SR):int(b*SR)];f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    r=np.sqrt(np.mean(x[np.abs(x)>.02]**2));x*=.16/r
    i=int(t*SR);v[i:i+len(x)]+=x[:N-i]
np.save('voice.npy',v.astype(np.float32))
# original music: 112bpm pluck + bass + shaker, C-Am-F-G
rng=np.random.default_rng(4);m=np.zeros(N+SR*3);beat=60/112
def add(buf,t,x,g):
    i=int(t*SR)
    if i<len(buf): e=min(len(buf),i+len(x));buf[i:e]+=x[:e-i]*g
def pluck(f,d=.5):
    t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*7)*np.minimum(1,t/.003)
hz=lambda n:440*2**((n-69)/12)
ch=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]];mel=[76,None,79,76,None,74,72,None, 72,74,None,76,None,72,69,None, 69,None,72,74,None,77,76,None, 74,None,71,74,79,None,74,None]
hat=lambda:sosfilt(butter(2,7000,'hp',fs=SR,output='sos'),rng.normal(size=int(.05*SR)))*np.exp(-np.arange(int(.05*SR))/SR*80)
tk=np.arange(int(.18*SR))/SR;kick=np.sin(2*np.pi*(50*tk+6*(1-np.exp(-tk*30))))*np.exp(-tk*18)
nb=int(TOTAL/beat)+1
for b in range(nb):
    c=ch[(b//4)%4];t=b*beat
    add(m,t,pluck(hz(c[0]-12),.6),.5 if b%2==0 else 0);add(m,t,kick,.55 if b%2==0 else 0)
    for q in (.5,):
        for n in c[1:]:add(m,t+q*beat,pluck(hz(n),.3),.16)
    for e in range(2):
        k=mel[(b%16)*2+e]
        if k:add(m,t+e*beat/2,pluck(hz(k),.45),.2)
        add(m,t+e*beat/2,hat(),.10 if e else .05)
m=m[:N];m/=np.abs(m).max()
env=np.abs(v);k=int(.25*SR);from scipy.ndimage import uniform_filter1d;env=uniform_filter1d(env,k);duck=1-.55*np.clip(env/.04,0,1)
mus=m*.26*duck;fo=int(.9*SR);mus[-fo:]*=np.linspace(1,0,fo)
fx=np.zeros(N)
def pop(f=500):
    t=np.arange(int(.12*SR))/SR;return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*28)
def spark():
    x=np.zeros(int(.8*SR))
    for j,n in enumerate([84,88,91,96]):
        add(x,j*.06,pluck(hz(n),.5),.5)
    return x
def whoosh():
    n=int(.3*SR);x=sosfilt(butter(2,[500,3500],'bp',fs=SR,output='sos'),rng.normal(size=n));return x*np.sin(np.linspace(0,np.pi,n))**2
for t,k in SFX: add(fx,t,{'pop':pop(),'spark':spark(),'whoosh':whoosh()}[k],{'pop':.22,'spark':.14,'whoosh':.16}[k])
out=np.tanh((v+mus+fx)*1.15)
import soundfile as sf;sf.write('out/mix.wav',np.stack([out,out],1),SR)
