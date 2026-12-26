"""Original 120 bpm music bed and sound effects, synthesised from scratch."""
import numpy as np,os,soundfile as sf
from scipy.signal import butter,sosfilt
SR=44100;T=18.;N=int(T*SR);r=np.random.default_rng(7);B=.5
hz=lambda n:440*2**((n-69)/12)
def flt(x,f,k):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def add(b,t,x,g=1,pan=0):
    i=int(round(t*SR));e=min(N,i+len(x))
    if i<N:b[i:e,0]+=x[:e-i]*g*(1-pan);b[i:e,1]+=x[:e-i]*g*(1+pan)
tt=lambda d:np.arange(int(d*SR))/SR
def ep(n,d):
    t=tt(d);f=hz(n);return (np.sin(2*np.pi*f*t+1.6*np.exp(-t*7)*np.sin(2*np.pi*f*2*t))+.25*np.sin(4*np.pi*f*t)*np.exp(-t*6))*np.exp(-t*3.2)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)
def bass(n,d):
    t=tt(d);f=hz(n);return np.tanh(1.8*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)*np.exp(-t*1.6)
t=tt(.32);kick=np.sin(2*np.pi*(46*t+5.2*(1-np.exp(-t*32))))*np.exp(-t*11)
t=tt(.22);clap=flt(r.normal(size=len(t)),[900,5500],'bp')*(np.exp(-t*24)+.6*np.exp(-np.abs(t-.012)*400))
def hat(d):t=tt(d);return flt(r.normal(size=len(t)),8000,'hp')*np.exp(-t*5/d)
m=np.zeros((N,2));dr=np.zeros((N,2))
ch=[(41,[57,60,64,67]),(40,[55,59,62,64]),(38,[53,57,60,64]),(43,[53,57,59,64])]
mel=[79,None,76,79,None,81,79,None,76,None,74,76,None,None,72,74]
for b in range(int(T/B)):
    a=b*B;ro,c=ch[(b//4)%4];quiet=22<=b<26   # breakdown before the stamp
    if b%4==0:
        for j,n in enumerate(c):
            for o,g in((0,.16),(.75,.13),(1.5,.11)):add(m,a+o+j*.006,ep(n,.6),g,(j-1.5)*.2)
    if not quiet:
        add(dr,a,kick,.62)
        if b%2:add(dr,a,clap,.33)
        for o,n in((0,ro),(.25,ro+12 if b%2 else ro),):add(m,a+o,bass(n,.23),.26)
    for o in(0,.125,.25,.375):add(dr,a+o+(.018 if o in(.125,.375) else 0),hat(.05 if o!=.25 else .13),.10 if o==.25 else .045,.25)
    if b>=4:
        for e in(0,1):
            n=mel[(b*2+e)%16]
            if n:add(m,a+e*.25,ep(n,.4),.10,-.25)
pump=np.ones(N)
for b in range(int(T/B)):
    i=int(b*B*SR);n=int(.22*SR);pump[i:i+n]=np.linspace(.55,1,n)[:N-i]
mix=m*pump[:,None]+dr
def whoosh(d=.35):
    n=int(d*SR);x=flt(r.normal(size=n),[600,4500],'bp');return x*np.sin(np.linspace(0,np.pi,n))**3
def pop(f):t=tt(.11);return np.sin(2*np.pi*(f*t+f*3.5*t*t))*np.exp(-t*30)
def ting():t=tt(.9);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((2093,6),(3136,8),(4180,11)))
def thud():t=tt(.3);return np.sin(2*np.pi*(70*t+4*(1-np.exp(-t*40))))*np.exp(-t*13)+.5*flt(r.normal(size=len(t)),1800,'lp')*np.exp(-t*45)
def shutter():
    x=np.zeros(int(.12*SR))
    for o in(0,.055):
        n=int(.02*SR);i=int(o*SR);x[i:i+n]+=flt(r.normal(size=n),2500,'hp')*np.exp(-np.arange(n)/n*5)
    return x
for a in(.5,1,1.5,2):add(mix,a,shutter(),.32)
for a in(2.5,5,7,9,11,14.5):add(mix,a-.15,whoosh(),.3)
for a in(2.75,5.3,7.3,9.3,14.75,15,15.5,16):add(mix,a,pop(420),.26)
for a in(5.4,7.45,9.45):add(mix,a,ting(),.05)
for i,a in enumerate((11.5,12,12.5)):add(mix,a,pop(420+i*110),.32)
add(mix,13.03,thud(),.95)
x=np.tanh(mix*1.05);n=int(.02*SR);x[-n:]*=np.linspace(1,0,n)[:,None]
sf.write(os.path.dirname(os.path.abspath(__file__))+'/mix_raw.wav',x*.8,SR)
