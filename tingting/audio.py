"""Music + SFX for the 44.26 s short, with optional Thai dialogue.
python3 audio.py out.wav [voice.mp3]   without voice.mp3 the characters mumble"""
import sys,wave,subprocess,numpy as np
VOICE=sys.argv[2] if len(sys.argv)>2 else None
SR=44100;D=44.26;N=int(SR*D);rng=np.random.default_rng(4)
M=np.zeros((N,2));F=np.zeros((N,2))
def put(b,t,x,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,N-i)]*g;b[i:i+len(x),0]+=x*(1-max(0,pan));b[i:i+len(x),1]+=x*(1+min(0,pan))
T=lambda d:np.arange(int(d*SR))/SR
def pluck(f,d=1.1,br=.5):
    n=int(SR/f);b=rng.uniform(-1,1,n);b=br*b+(1-br)*np.roll(b,1);o=np.empty(int(d*SR));k=0
    while k<len(o):
        m=min(n,len(o)-k);o[k:k+m]=b[:m];b=.996*.5*(b+np.roll(b,1));k+=n
    o*=np.minimum(1,np.arange(len(o))/60);o[-800:]*=np.linspace(1,0,800);return o
def tone(f0,f1,d,g=3,shape='sin'):
    t=T(d);f=f0*(f1/f0)**(t/d);p=2*np.pi*np.cumsum(f)/SR;x=np.sin(p)
    if shape=='tri':x=2/np.pi*np.arcsin(x)
    return x*np.exp(-g*t/d)*np.minimum(1,t*300)
def noise(d,lo,hi,env):
    n=int(d*SR);X=np.fft.rfft(rng.normal(size=n));f=np.fft.rfftfreq(n,1/SR);X[(f<lo)|(f>hi)]=0;x=np.fft.irfft(X,n);x/=abs(x).max();return x*env(T(d)/d)
decay=lambda g:lambda p:np.exp(-g*p)*np.minimum(1,p*60);hump=lambda p:np.sin(np.pi*p)**2
splash=lambda t,g=1:(put(F,t,noise(1.1,400,7000,decay(5)),.55*g),put(F,t,tone(140,50,.3,4),.5*g),[put(F,t+.15+i*.07,tone(500+rng.random()*900,1400,.07,3),.1*g) for i in range(7)])
knock=lambda t,f=420,g=.7:(put(F,t,tone(f,f*.6,.16,7,'tri'),g),put(F,t,noise(.05,800,5000,decay(6)),.4*g))
whoosh=lambda t,d=.5,g=.4:put(F,t,noise(d,500,3500,hump),g)
def babble(t,d,f,n):                       # cartoon mumble, used only without a voice track
    if VOICE:return
    for i in range(n):
        q=f*(1+.16*rng.uniform(-1,1));x=T(d/n*.8);v=sum(np.sin(2*np.pi*q*k*x)*a for k,a in((1,1),(2,.7),(3,.5),(4,.25),(6,.12)));put(F,t+i*d/n,v*np.sin(np.pi*x/x[-1])**.6,.13)
def laugh(t,d,g=.1,n=26):
    for _ in range(n):
        f=rng.uniform(220,520);s=t+rng.random()*d*.5;p=rng.uniform(-.8,.8)
        for k in range(5):
            x=T(.085);put(F,s+k*.13,sum(np.sin(2*np.pi*f*(1-.04*k)*h*x)/h for h in(1,2,3))*np.sin(np.pi*x/.085),g*.45,p)
# music: pentatonic guzheng, D major pentatonic
S=[293.66,329.63,369.99,440,493.88];nt=lambda i:S[i%5]*2**(i//5)
def tune(t0,t1,step,pat,g=.3,bass=True,drum=True):
    i=0;t=t0
    while t<t1-.05:
        n=pat[i%len(pat)]
        if n is not None:put(M,t,pluck(nt(n)),g,.3*(-1)**i)
        if bass and i%4==0:put(M,t,pluck(nt([-10,-7,-8,-6][(i//4)%4]),1.3,.2),g*.9)
        if drum and i%2==0:put(M,t,tone(110 if i%4==0 else 210,55,.16,6),g*.55)
        i+=1;t+=step
sneak=[0,None,2,None,3,2,0,None,-1,None,1,None,2,1,-1,None]
bounce=[5,3,2,3,5,7,5,3,4,2,1,2,4,5,4,2];love=[2,4,5,7,9,7,5,4,3,5,7,8,7,5,4,2]
tune(0,.67,.17,sneak,.26);put(M,1.0,pluck(nt(5),2),.3)
tune(5.1,8.75,.19,bounce,.24);tune(8.8,12.7,.2,sneak,.24);tune(12.75,16.7,.17,sneak,.26)
for i in range(6):put(M,17.7+i*.3,pluck(nt(3+i*2),1.6),.13)       # soft run over the kiss
tune(22.46,26.9,.165,bounce,.26);put(M,27.0,pluck(nt(2),2.2),.3);put(M,28.0,pluck(nt(1),2),.3);put(M,28.5,pluck(nt(4),1.6),.22)
tune(29.3,31.25,.25,love,.24,True,False);tune(31.3,34.9,.13,[0,0,3,0,2,0,1,0],.25)
tune(37.95,39.1,.28,love,.2,False,False);tune(39.1,44.2,.21,love,.28,True,True)
# sfx
laugh(0,.5,.05,4);put(F,.68,noise(.55,200,1800,hump),.4);put(F,1.15,tone(880,880,.4,4),.08)
whoosh(2.35,.45);whoosh(2.8,.9,.35);put(F,2.8,tone(900,1500,.85,1),.06);knock(3.88,520,.9);put(F,3.9,tone(300,700,.3,2),.12);splash(4.3,1.1);knock(4.92,230,.6)
put(F,5.1,tone(1318,1318,.5,5),.15);put(F,5.9,tone(1760,1760,.5,5),.12);babble(6.8,.35,120,2);laugh(6.9,.6,.05,8);put(F,7.66,noise(.5,90,420,hump),.5)
for i in range(3):whoosh(9+i*.22,.3,.1)
put(F,10.0,tone(180,420,1,1,'tri'),.16);babble(11.3,.95,165,6);put(F,14.5,tone(700,500,.12,5),.3);knock(14.68,700,.4)
knock(15.6,300,.35)
for i in range(8):put(F,16.0+i*.09,tone(150,70,.07,5),.45)
put(F,16.78,tone(300,1100,.5,1),.2);whoosh(16.75,.55,.5)
put(F,17.38,tone(700,1700,.09,1),.4);put(F,17.45,noise(.05,1500,6000,decay(4)),.35)
for k in(18.25,18.6,18.95,19.25):put(F,k,tone(75,45,.14,4),.8);put(F,k+.13,tone(65,42,.12,4),.5)
put(F,19.55,tone(900,300,.35,2),.15);put(F,20.5,tone(500,900,.2,2),.12);babble(21.3,.4,230,2);put(F,21.28,tone(95,50,.5,4),.6);laugh(21.9,1,.06,16);laugh(22.5,2.2,.1,50);laugh(24.2,2.3,.06,30)
put(F,24.9,tone(1318,1568,.6,4),.12);put(F,28.0,tone(440,360,.3,2,'tri'),.16)
put(F,29.9,noise(.3,2000,7000,hump),.08);put(F,30.4,tone(1568,1568,.5,5),.1)
for i in range(11):put(F,31.3+i*.095,tone(130,60,.08,5),.55)
put(F,32.3,noise(.14,300,3000,decay(5)),.6);put(F,32.3,tone(120,50,.2,4),.6);babble(32.45,1.35,185,9)
for i in range(7):knock(35.0+i*.07,260-i*8,.14)
put(F,35.48,tone(400,1500,.3,1),.25);knock(35.85,160,.5);put(F,35.6,tone(500,1100,.45,1),.12);put(F,36.1,tone(1500,500,.6,.6),.14)
knock(36.73,190,1.2);put(F,36.73,tone(330,320,.9,4),.35);splash(36.78,1.2);babble(37.3,.5,150,3);laugh(37,.8,.05,10)
put(F,38.5,tone(1568,1568,.4,5),.08)
for i,n in enumerate((5,7,9,12)):put(F,40.5+i*.1,tone(nt(n)*2,nt(n)*2,.7,5),.1)
babble(42.0,.55,260,4);knock(42.6,240,.25);knock(43.0,250,.25)
put(F,43.58,tone(1100,1900,.12,1),.2);put(F,43.62,tone(75,45,.14,4),.6);put(F,43.75,tone(65,42,.12,4),.4);babble(43.4,.5,210,4);whoosh(43.85,.4,.3)
# light reverb on music
for dl,g in((.031,.25),(.053,.2),(.089,.14)):
    k=int(dl*SR);M[k:]+=M[:-k,::-1]*g
V=np.zeros((N,2));duck=np.ones(N)
# turn start/end in voice.mp3, time in film, longest allowed, pitch, in-bucket, gain
TURNS=[(0,1.503,6.8,.85,.86,0,.8),(1.503,4.062,11.2,1.5,1,0,1),(4.062,5.045,16.78,.65,1.18,0,1),(5.045,5.662,21.3,.9,1,0,1.15),
 (5.662,7.421,32.35,1.85,1,0,1.1),(7.421,8.383,37.08,.8,1,1,1),(8.383,9.317,41.95,1.0,1.18,0,.95),(9.317,10.53,43.2,1.02,1.08,0,.95)]
def tighten(y,keep=.1):                       # shorten pauses inside a line
    w=int(.01*SR);e=np.array([np.sqrt(np.mean(y[i:i+w]**2)) for i in range(0,len(y)-w,w)]);q=e<.06*e.max();o=[];run=0
    for i,z in enumerate(q):
        run=run+1 if z else 0
        if run*.01<=keep:o.append(y[i*w:(i+1)*w])
    return np.concatenate(o)
def shift(y,af):
    c=['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
def dec(a,b):
    c=['ffmpeg','-v','error','-i',VOICE,'-af',f'atrim={a}:{b},asetpts=N/SR/TB','-ar',str(SR),'-ac','1','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
if VOICE:
    for a,b,t,mx,pitch,tub,g in TURNS:
        raw=dec(a,b);k=np.flatnonzero(abs(raw)>.03*abs(raw).max())
        raw=tighten(raw[max(0,k[0]-800):k[-1]+2600]);sp=max(1,len(raw)/SR/mx)   # only ever speed up, to fit the shot
        af=f'asetrate={int(SR*pitch)},aresample={SR},atempo={sp/pitch:.4f}'
        if tub:af+=',highpass=f=180,lowpass=f=1700,aecho=0.8:0.75:23|41:0.55|0.35'
        y=shift(raw,af);y*=.17/np.sqrt(np.mean(y[abs(y)>.05*abs(y).max()]**2))*g
        f=min(200,len(y)//4);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);put(V,t,y)
        duck[int((t-.06)*SR):int((t+len(y)/SR+.1)*SR)]=.45
        print(f'{t:6.2f}-{t+len(y)/SR:6.2f}  speed x{sp:.2f}')
    h=int(.05*SR);duck=np.convolve(duck,np.ones(h)/h,'same')
x=(M*.55+F*.8)*duck[:,None]+V*1.15;x=np.tanh(x*1.25);x*=.89/abs(x).max();x[-400:]*=np.linspace(1,0,400)[:,None]
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
