const cache={};
function layer(key,fn,blur=0){const k=key+blur;if(!cache[k]){const a=new OffscreenCanvas(W,H),c=a.getContext('2d');fn(c);if(blur){const b=new OffscreenCanvas(W,H),d=b.getContext('2d');d.filter=`blur(${blur}px)`;d.drawImage(a,-30,-50,W+60,H+100);cache[k]=b}else cache[k]=a}return cache[k]}
function bg(c,key,fn,o={}){const z=o.z||1,x=o.x??540,y=o.y??960;c.save();c.translate(540,960);c.scale(z,z);c.translate(-x,-y);c.drawImage(layer(key,fn,o.blur||0),0,0);c.restore()}
function blurred(c,px,fn){const a=new OffscreenCanvas(W,H),d=a.getContext('2d');fn(d);c.save();c.filter=`blur(${px}px)`;c.drawImage(a,0,0);c.restore()}
function grad(c,y0,y1,a,b){const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);g.addColorStop(1,b);return g}
function floor(c,y,a,b,line){R(c,0,y,W,H-y,grad(c,y,H,a,b));for(let i=0;i<7;i++){const q=y+Math.pow(i/7,1.6)*(H-y);L(c,[[0,q],[W,q]],line,4)}for(let i=-6;i<=6;i++)L(c,[[540+i*110,y],[540+i*260,H]],line,3);L(c,[[0,y],[W,y]],INK,7)}
function lattice(c,x,y,w,h,n=4,glow='#fbeecb'){R(c,x,y,w,h,glow,INK,8);for(let i=1;i<n;i++){L(c,[[x+w*i/n,y],[x+w*i/n,y+h]],'#7a4a2c',8);}for(let i=1;i<5;i++)L(c,[[x,y+h*i/5],[x+w,y+h*i/5]],'#7a4a2c',8);R(c,x,y,w,h,null,'#5c3420',14)}
function lantern(c,x,y,s=1){c.save();c.translate(x,y);c.scale(s,s);L(c,[[0,-200],[0,-50]],INK,5);E(c,0,0,60,52,'#e4523a');for(const i of[-26,0,26])L(c,[[i*.5,-48],[i*1.6,0,i*.5,48]],'#f4a04a',4);R(c,-24,-60,48,14,'#f0bf4c',INK,4);R(c,-24,46,48,14,'#f0bf4c',INK,4);L(c,[[0,60],[0,104]],'#e4523a',8);c.restore()}
// hall with door opening at left (80..470)
function hall(c){R(c,0,0,W,H,grad(c,0,1400,'#f3ddb0','#e6c48c'));R(c,0,0,W,170,'#8a4f30',INK,7);for(let i=0;i<9;i++)R(c,i*130-20,150,50,54,'#a8643c',INK,5);
 R(c,40,420,480,990,'#6d3d25',INK,8);R(c,80,470,400,940,grad(c,470,1410,'#bfe3c9','#8fc4a4'));P(c,'M80 1180 Q180 1060 300 1150 T480 1120 L480 1410 L80 1410Z','#6ea985',null);E(c,390,620,46,46,'#fff7da',null);
 lattice(c,700,420,330,420);floor(c,1410,'#c58e5a','#8f5c36','#a06d42');R(c,540,1380,540,32,'#7c4629',INK,6)}
function doorPanel(c,x){c.save();c.beginPath();c.rect(0,400,486,1012);c.clip();R(c,x,470,400,940,'#b97845',INK,8);lattice(c,x+50,530,300,430,3,'#fff4d8');R(c,x+50,1010,300,340,'#a5673a',INK,6);R(c,x+356,960,24,110,'#4b2b1b',INK,4,8);c.restore()}
function stage(c){R(c,0,0,W,H,grad(c,0,1300,'#f0d5a2','#dfb77c'));R(c,0,0,W,170,'#8a4f30',INK,7);R(c,150,300,780,760,'#fbf4e2',INK,9);R(c,120,270,840,50,'#6d3d25',INK,7,10);R(c,120,1040,840,50,'#6d3d25',INK,7,10);
 P(c,'M200 960 Q320 620 430 800 Q560 480 690 760 Q780 640 890 960Z','#b9c4bf',null);P(c,'M200 970 Q380 800 520 900 T890 880 L890 990 L200 990Z','#7f918c',null);E(c,760,480,50,50,'#d8472f',null);
 lantern(c,70,420,.9);lantern(c,1010,420,.9);floor(c,1330,'#c58e5a','#8f5c36','#a06d42')}
function dining(c){R(c,0,0,W,H,grad(c,0,1200,'#f6e3bd','#eccb95'));R(c,0,0,W,150,'#8a4f30',INK,7);for(const x of[60,420,780])lattice(c,x,330,240,420,4,'#fff8e2');lantern(c,360,360,.9);lantern(c,720,360,.9);R(c,0,960,W,120,'#9a5c38',INK,6);for(const x of[330,690])R(c,x,150,60,940,'#a8452f',INK,7);floor(c,1080,'#cfa06c','#96643c','#ab7a4c')}
function table(c,x,y,w,s=1){R(c,x+20,y,24*s,130*s,'#6d3d25',INK,5);R(c,x+w-44,y,24*s,130*s,'#6d3d25',INK,5);R(c,x,y-20*s,w,36*s,'#a8643c',INK,6,8)}
function bowls(c,x,y,n,g){for(let i=0;i<n;i++){E(c,x+i*g,y,24,12,'#fff',INK,4);E(c,x+i*g,y-7,18,8,'#f5d98a',INK,3)}}
function corr(c){const wall=grad(c,0,1400,'#ffb765','#ff9450');R(c,0,0,W,H,wall);R(c,0,0,W,190,'#5c2f27',INK,7);for(let i=0;i<9;i++)R(c,i*130-20,170,50,54,'#7c4030',INK,5);
 // open side: sunset
 R(c,0,230,470,880,grad(c,230,1110,'#ffd98a','#ff7f4c'),INK,6);E(c,210,760,110,110,'#fff3c4',null);P(c,'M0 960 Q140 800 260 920 T470 880 L470 1110 L0 1110Z','#b4583f',null);P(c,'M0 1030 Q200 930 470 1020 L470 1110 L0 1110Z','#8b4035',null);
 R(c,0,1100,470,30,'#7c3a2a',INK,6);for(let i=0;i<5;i++)R(c,20+i*100,1120,22,220,'#7c3a2a',INK,5);
 for(const x of[-10,440])R(c,x,190,64,1160,'#a33f2b',INK,7);
 R(c,504,230,580,1120,grad(c,230,1350,'#ffcf8e','#f2a063'),INK,6);P(c,'M560 230 L760 230 L1080 900 L1080 1350 L900 1350Z','rgba(255,240,190,.45)',null);
 floor(c,1340,'#c2653c','#6f3328','#9a4a30')}
const dusk=c=>{c.save();c.globalCompositeOperation='multiply';c.fillStyle='rgba(255,190,140,.42)';c.fillRect(0,0,W,H);c.restore()};
const shake=(c,a,t)=>c.translate(Math.sin(t*91)*a,Math.cos(t*77)*a);
const sketch=t=>c=>{R(c,-44,-52,88,64,'#fffaf0',INK,5,4);L(c,[[-26,-30],[-8,-42,4,-24],[16,-10,28,-32]],INK,4);const x=Math.sin(t*40)*18;L(c,[[x,-20],[x+22,-62]],'#7a4a2c',8)};
const broom=(c,x0,y0,x1,y1)=>{L(c,[[x0,y0],[x1,y1]],INK,22);L(c,[[x0,y0],[x1,y1]],'#d6a768',12)};

function trap(c,t,o){bg(c,'hall',hall);
 if(o.ting)char(c,{who:'ting',x:290,y:1440,s:1.42,t,turn:.5,mouth:'flat',...o.ting});
 doorPanel(c,lerp(80,-330,o.door));
 const g=o.g||0;if(!o.noBroom){broom(c,640,1400,600,690);P(c,'M560 650 L640 650 L628 700 L572 700Z','#e5c06a')}
 const f=o.f||{};
 char(c,{who:'zhu',x:965,y:1560,s:1.3,crouch:1,t,turn:-.6,eyes:'happy',mouth:'laugh',lh:[-40,-60],rh:[20,-60],rhold:sketch(t),...f});
 char(c,{who:'abao',x:800,y:1600,s:1.3,crouch:1,t,turn:-.5,eyes:'happy',mouth:'soft',rh:[-8,-128],top:'r',...f,...o.ab});
 char(c,{who:'han',x:640,y:1560,s:1.3,crouch:1,t,turn:-.5,eyes:'half',look:[-1,-1],mouth:'smirk',brow:.5,lh:[-20,-96],...f,...o.han});
 bucket(c,o.bx??600,o.by??560,1.45,o.br||0,{water:!o.dry});}
const heads=(c,y,t,laugh)=>{for(let i=0;i<4;i++)char(c,{who:'x'+(i*3+1),x:110+i*290,y:y+(laugh?Math.abs(Math.sin(t*16+i))*-18:0),s:1.5,back:true,t,noShadow:true})};
function floorView(c,t,o){bg(c,'dining',dining,{z:1.5,y:1280,blur:10});R(c,0,1180,W,740,grad(c,1180,1920,'#cfa06c','#96643c'));for(let i=-5;i<=5;i++)L(c,[[540+i*100,1180],[540+i*330,1920]],'#ab7a4c',5);L(c,[[0,1180],[W,1180]],INK,5);
 for(const x of[40,250])R(c,x,620,44,600,'#6d3d25',INK,6);R(c,-20,560,360,70,'#a8643c',INK,7);
 // ting feet
 const s=o.fs,fx=o.fx,fy=o.fy,w=o.w||0;c.save();c.translate(fx,fy);c.scale(s,s);
 R(c,-130+Math.sin(w)*18,-50-Math.max(0,Math.cos(w))*(w?24:0),115,54,'#e9f3fb',INK,6,22);R(c,15-Math.sin(w)*18,-50-Math.max(0,-Math.cos(w))*(w?24:0),115,54,'#e9f3fb',INK,6,22);
 P(c,`M-170 -900 L170 -900 L${190+Math.sin(w)*10} -40 Q0 -10 ${-190+Math.sin(w)*10} -40Z`,'#a8d5f2',INK,6);L(c,[[-180,-62],[0,-34,180,-62]],'#fff',16);L(c,[[30,-900],[40,-300,20,-50]],'#fff',14);c.restore();
 c.save();c.translate(360,1650);c.scale(1.7,1.1);hanky(c,1);c.restore();
 // han leg from right
 const e=o.leg;c.save();c.translate(lerp(760,0,e),0);
 P(c,'M1180 1120 L1180 1420 L760 1600 L700 1480Z','#474b5b',INK,8);P(c,'M770 1595 L700 1470 L600 1510 Q560 1560 520 1610 Q500 1660 560 1665 L760 1660Z','#26252c',INK,8);L(c,[[775,1590],[705,1474]],'#a8443f',18);c.restore();
 R(c,900,760,60,1160,'#6d3d25',INK,7);R(c,760,690,340,84,'#a8643c',INK,7)}
const crowd=(c,t,y,s,n,o={})=>{for(let i=0;i<n;i++)char(c,{who:'x'+(i+(o.k||0))%20,x:(i+.5)*W/n,y:y+(o.jump?-Math.abs(Math.sin(t*11+i*1.7))*o.jump:0),s,t:t+i,eyes:o.eyes||'open',mouth:o.mouth||'flat',turn:i<n/2?.4:-.4,look:[i<n/2?.6:-.6,0],...(o.up?{lh:[-80,-260],rh:[80,-260],armsBack:true}:{}),...(o.each?o.each(i):{})})};

const J='#3a394c',T='#4d86c4',HC='#ffb0a0',AC='#c9f0b8',ZC='#ffd99a';
const SHOTS=[
[0,.67,(c,p,t)=>trap(c,t,{door:0,br:Math.sin(t*9)*.05})],
[.67,1.96,(c,p,t)=>{const d=ease(p*1.7);bg(c,'hall',hall,{z:1.9,x:330,y:960});char(c,{who:'ting',x:560,y:1760,s:2.7,t,turn:.35,look:[.5,0],mouth:'flat',lh:[-60,-90],rh:[60,-90]});c.save();c.translate(540,960);c.scale(1.9,1.9);c.translate(-330,-960);doorPanel(c,lerp(80,-250,d));c.restore();if(p>.4)tag(c,'ถิงถิง',640,520,p-.4,T)}],
[1.96,2.75,(c,p,t)=>{bg(c,'stage',stage);const a=ease(seg(p,.25,.6));const hx=lerp(60,90,a),hy=lerp(-150,-330,a);
 char(c,{who:'jom',x:520,y:1560,s:2.1,t,back:true,rh:[hx,hy],top:'r',rhold:p<.55?c=>peach(c,12,-20,.5,0,1):null});
 if(p>=.55){const q=seg(p,.55,1);peach(c,720+q*520,760-q*420,1.1+q*2.2,q*8,1)}heads(c,2080,t);tag(c,'จอมยุทธ์',70,420,p,J)}],
[2.75,3.71,(c,p,t)=>{bg(c,'hall',hall,{blur:14,x:540+p*120-60,z:1.25});lines(c,540,860,t);peach(c,540+Math.sin(p*3)*40,860-Math.sin(p*3.1)*60,4.2,p*9,1);sfx(c,'ฟิ้ววว~',540,1420,130,-.08,p)}],
[3.71,4.21,(c,p,t)=>{const h=seg(p,.35,1);trap(c,t,{door:1,ting:{look:[1,-.6]},br:h*.9*-1,bx:600+h*30,by:560-Math.sin(h*3.1)*40});if(p<.35)peach(c,lerp(-60,520,p/.35),lerp(420,540,p/.35),1.1,p*20,1);else{peach(c,520-h*120,540+h*260,1.1,-h*5,1);sfx(c,'ป๊อก!',330,420,150,-.15,h*.5)}}],
[4.21,5.08,(c,p,t)=>{const s=p*.87;c.save();if(s<.45)shake(c,9,t);const by=Math.min(1500,560+s*s*3800);
 trap(c,t,{door:1,dry:1,ting:{eyes:'wide',mouth:'o'},br:-.9-s*6,bx:640-s*90,by:by>1490?1610:by,f:{eyes:'squeeze',mouth:'wavy',wet:s>.12}});
 if(s<.5){c.save();c.globalAlpha=cl(1-(s-.2)*3);P(c,`M540 ${640+s*600} C600 ${560+s*700} 900 ${560+s*700} 1020 ${700+s*700} L1080 ${1100+s*900} Q800 ${1200+s*700} 520 ${1080+s*900}Z`,'#a9defa','#4f8fbd',8);c.restore()}
 water(c,800,1150,s,90,1.1);sfx(c,'ซ่า!!',720,700,210,.1,s,'#7fd3ff');c.restore()}],
[5.08,6.5,(c,p,t)=>{bg(c,'hall',hall,{z:2,x:290,y:960,blur:8});const side=p>.55;char(c,{who:'ting',x:540,y:2080,s:3.6,t,turn:side?ease(seg(p,.55,.68))*.5:0,eyes:side?'open':'wide',look:side?[1,-.1]:[0,.4],mouth:'flat',rh:[10,-226],lh:[-60,-60],top:'r',blush:side?.45:.25,tilt:.04});if(p<.3)sfx(c,'!',860,640,260,.15,p)}],
[6.5,7.63,(c,p,t)=>{bg(c,'stage',stage);const co=p>.25&&p<.6;char(c,{who:'jom',x:540,y:1540+(co?Math.sin(t*40)*4:0),s:2.1,t,turn:-.2,eyes:co?'closed':'half',look:[p>.7?-1:.2,.1],mouth:co?'o':'flat',blush:.35,rh:co?[20,-218]:[56,-130],lh:[-36,-120],top:co?'r':undefined,sweat:p>.6,
 lhold:c=>{c.save();c.rotate(Math.PI+.06);P(c,'M-64 -36 Q-30 -48 0 -36 Q30 -48 64 -36 L64 34 Q30 22 0 34 Q-30 22 -64 34Z','#fbf4e2');L(c,[[0,-36],[0,34]],INK,5);c.restore();c.save();c.rotate(Math.PI);c.font='700 20px Kx';c.fillStyle='#8d2434';c.textAlign='center';c.fillText('ตำรากระบี่',0,8);c.restore()}});
 heads(c,2080,t,true);if(p>.25)sfx(c,'อะแฮ่ม',800,620,110,.08,p-.25,'#fff')}],
[7.63,8.79,(c,p,t)=>{bg(c,'hall',hall);char(c,{who:'ting',x:250,y:1440,s:1.5,t,turn:.4,look:[1,.5],rh:[14,-222],top:'r',eyes:'open'});
 char(c,{who:'zhu',x:960,y:1640,s:1.75,crouch:1,t,turn:-.2,eyes:'squeeze',mouth:'wavy',wet:1});char(c,{who:'abao',x:300,y:1700,s:1.75,crouch:1,t,turn:.3,eyes:'closed',mouth:'pout',wet:1,brow:-1});
 char(c,{who:'han',x:630+Math.sin(t*50)*3,y:1680,s:2.1,crouch:1,t,eyes:'angry',mouth:'grit',brow:1.6,wet:1,blush:.6,look:[-.5,0]});E(c,640,1715,420,26,'rgba(150,215,245,.55)',null);sfx(c,'แฮ่ก!',830,860,120,.12,p,'#ff8a6a')}],
// ---- round 2
[8.79,9.75,(c,p,t)=>{bg(c,'dining',dining);crowd(c,t,1130,.72,6,{});
 char(c,{who:'jom',x:lerp(640,380,p),y:1180,s:.92,t,flip:true,turn:.5,walk:t*9,mouth:'flat'});
 table(c,-30,1230,330);bowls(c,50,1196,3,90);table(c,790,1230,330);bowls(c,860,1196,3,90);
 c.save();c.translate(560+Math.sin(p*9)*40,lerp(1010,1360,ease(p)));c.rotate(Math.sin(p*9)*.4);c.scale(.75,.75);hanky(c,t*9);c.restore();
 char(c,{who:'abao',x:60+p*70,y:1560,s:1.25,t,turn:.5,walk:t*9+1,brow:1,eyes:'half',mouth:'smirk'});
 char(c,{who:'ting',x:260+p*90,y:1590,s:1.35,t,turn:.5,walk:t*9,rh:[40,-112],lh:[-30,-112],rhold:c=>{c.translate(-34,-4);tray(c)}});
 char(c,{who:'han',x:930,y:1580,s:1.35,crouch:.55,t,turn:-.6,eyes:'half',look:[-1,0],mouth:'smirk',brow:.8})}],
[9.75,11.13,(c,p,t)=>floorView(c,t,{leg:ease(p*1.25),fs:lerp(.42,.62,p),fx:480,fy:lerp(1290,1370,p),w:t*9})],
[11.13,12.75,(c,p,t)=>{bg(c,'dining',dining,{blur:12,z:1.3});c.save();const z=1+p*.07;c.translate(540,900);c.scale(z,z);c.translate(-540,-900);char(c,{who:'han',x:540,y:2120,s:3.9,t,turn:-.3,eyes:'closed',mouth:p>.12&&p<.75&&Math.sin(t*26)>0?'open':'smirk',brow:.7,tilt:-.05});c.restore();sub(c,'ศิษย์พี่หาน','คราวนี้ เจ้าจบแน่',HC)}],
[12.75,13.63,(c,p,t)=>{bg(c,'dining',dining,{blur:10,z:1.3});char(c,{who:'abao',x:330,y:1850,s:2.6,t,turn:.6,eyes:'half',look:[1,0],mouth:'smirk',brow:1,lh:[20,-170+Math.sin(t*14)*6],rh:[74,-180+Math.sin(t*14)*6],top:1});char(c,{who:'ting',x:850,y:2060,s:3.1,t,back:true})}],
[13.63,14.46,(c,p,t)=>{bg(c,'dining',dining,{blur:9,z:1.25});char(c,{who:'abao',x:200,y:1700,s:1.9,t,turn:.5,eyes:'half',mouth:'smirk',brow:1});const d=ease(seg(p,.2,.6));char(c,{who:'ting',x:580,y:1860,s:2.8,t,turn:.2,look:[.2,d],pitch:d*.8,tilt:d*.06,eyes:d>.5?'half':'open',rh:[36,-116],lh:[-36,-116],rhold:c=>{c.translate(-36,-4);tray(c)}})}],
[14.46,15.25,(c,p,t)=>{const q=out(p*3);floorView(c,t,{leg:1,fs:lerp(.85,1,q),fx:400,fy:lerp(1440,1500,q),w:p<.25?t*9:0});if(p>.28)sfx(c,'กึก',700,1010,130,.1,p-.28,'#fff')}],
[15.25,16.75,(c,p,t)=>{bg(c,'dining',dining);crowd(c,t,1130,.72,6,{});table(c,330,1300,330);const pl=seg(p,.18,.3);
 const b=ease(seg(p,.4,.62));
 c.save();c.translate(600,1590);c.scale(.8,.6);if(p<.72)hanky(c,1);c.restore();
 const ax=lerp(-120,210,ease(seg(p,.55,.98)));
 if(pl>=1){c.save();c.translate(480,1284);c.scale(1.3,1.3);tray(c);c.restore()}
 char(c,{who:'han',x:960,y:1590,s:1.45,crouch:.55,t,turn:-.6,eyes:'closed',mouth:'smirk',brow:.7});P(c,'M860 1560 L700 1600 L690 1570 L850 1510Z','#474b5b');R(c,660,1560,60,48,'#26252c',INK,5,14);
 char(c,{who:'ting',x:430,y:1620,s:1.5,t,turn:.5,look:[.6,1],eyes:'half',bend:b*1.35,rh:b>0?[lerp(66,60,b),lerp(-90,-260,b)]:[40,-112],lh:b>0?[-50,-100]:[-30,-112],rhold:pl<1?c=>{c.translate(-34,-4);tray(c)}:null});
 if(p>.5)char(c,{who:'abao',x:ax,y:1620,s:1.45,t,turn:.5,walk:t*18,brow:1.2,eyes:p>.88?'wide':'angry',mouth:p>.88?'o':'grit',rh:[120,-170],lh:[80,-180],top:1,rot:.15})}],
[16.75,17.33,(c,p,t)=>{bg(c,'dining',dining);lines(c,540,1100,t,'rgba(255,255,255,.55)',520);table(c,330,1300,330);c.save();c.translate(480,1284);c.scale(1.3,1.3);tray(c);c.restore();
 char(c,{who:'han',x:940,y:1590,s:1.5,crouch:.5,t,turn:-.6,eyes:p>.6?'wide':'closed',mouth:p>.6?'o':'smirk'});
 char(c,{who:'ting',x:430,y:1620,s:1.5,t,turn:.5,look:[.6,1],eyes:'half',bend:1.35,rh:[60,-260]});
 char(c,{who:'abao',x:lerp(260,690,p),y:lerp(1480,1440,p)-Math.sin(p*3.1)*220,s:1.45,rot:lerp(.5,1.25,p),t,turn:.3,eyes:'wide',mouth:'open',lh:[-100,-230],rh:[100,-230],armsBack:true});sfx(c,'เหวอ!',330,640,150,-.12,p,'#fff')}],
[17.33,19.5,(c,p,t)=>{bg(c,'dining',dining,{blur:16,z:1.4});const pl=1+p*.1+(p>.4?Math.max(0,Math.sin(t*9))*.018:0),bl=ease(seg(p,.25,.8)),e=p<.12?'closed':'wide';
 c.save();c.translate(540,880);c.scale(pl,pl);
 c.save();c.globalAlpha=.55*bl;const g=c.createRadialGradient(0,40,60,0,40,620);g.addColorStop(0,'#ff9fb5');g.addColorStop(1,'rgba(255,159,181,0)');c.fillStyle=g;c.fillRect(-700,-700,1400,1400);c.restore();
 const S=3.35;for(const[who,f]of[['han',-1],['abao',1]]){c.save();c.scale(f*S,S);c.translate(-105,-50);P(c,'M-70 84 L24 84 Q44 130 78 190 L90 420 L-260 420 L-130 160Z',WHO[who].robe);L(c,[[-50,92],[0,150],[20,330]],WHO[who].trim,12);headSide(c,{eyes:e,blush:bl,look:[.8,0]},WHO[who],t);c.restore()}
 c.restore();
 if(p>.45)for(let i=0;i<5;i++){const q=((p-.45)*1.5+i*.2)%1;heart(c,200+i*170+Math.sin(q*6+i)*30,560-q*360,1+rnd(i)*.8,'#ff6b8a',1-q)}
 if(p<.25)sfx(c,'จุ๊บ!',540,420,190,-.06,p*2,'#ff9ab0')}],
[19.5,21.25,(c,p,t)=>{bg(c,'dining',dining,{blur:5,z:1.1});crowd(c,t,1240,1.05,5,{eyes:'wide',mouth:'o'});const q=out(p*2.5);
 char(c,{who:'abao',x:lerp(430,300,q),y:1760+Math.sin(t*40)*3,s:2.25,t,turn:p>.55?-.4:.5,eyes:p>.55?'squeeze':'wide',look:[.8,0],blush:1,mouth:'flat',rh:[20,-222],lh:[-16,-218],top:1,rot:-.06});
 char(c,{who:'han',x:lerp(700,810,q),y:1760,s:2.25,t,turn:-.5,eyes:'wide',look:[-.8,0],blush:.95,mouth:'wavy'});}],
[21.25,22.46,(c,p,t)=>{bg(c,'dining',dining,{blur:12,z:1.35});lines(c,540,860,t,'rgba(255,255,255,.7)',560);c.save();shake(c,7,t);char(c,{who:'han',x:560,y:2040,s:3.5,t,turn:-.25,eyes:p>.5?'angry':'wide',look:[-.8,0],brow:1.3,blush:1,mouth:'flat',lh:[-14,-222],top:'l'});c.restore();sfx(c,'เฮ้ย!!',540,420,240,-.08,p,'#ff6a5a');sub(c,'ศิษย์พี่หาน','เฮ้ย!!',HC)}],
[22.46,23.63,(c,p,t)=>{R(c,0,0,W,H,grad(c,0,H,'#d9aa74','#a06d42'));for(let i=-6;i<=6;i++)L(c,[[540+i*130,0],[540+i*220,H]],'#b98854',4);
 for(let r=0;r<5;r++){const y=420+r*300,s=.62+r*.1;if(r!=2)crowd(c,t+r,y,s,r<2?7:6,{k:r*5,jump:46,up:true,eyes:'happy',mouth:'laugh'});else{char(c,{who:'abao',x:440,y:y+10,s:.95,t,turn:-.6,eyes:'squeeze',blush:1,rh:[16,-222],lh:[-16,-218],top:1});char(c,{who:'han',x:640,y:y+10,s:.95,t,turn:.6,eyes:'squeeze',blush:1,lh:[-14,-222],top:'l'});char(c,{who:'zhu',x:900,y:y+30,s:.95,t,turn:-.5,eyes:'happy',mouth:'laugh',lh:[-60,-120],rh:[10,-120],rhold:sketch(t)})}
  if(r!=2){table(c,40,y+60,1000,.9);bowls(c,110,y+36,7,140)}}
 sfx(c,'เฮ!!!',540,1480,200,-.05,p)}],
[23.63,25.79,(c,p,t)=>{bg(c,'dining',dining,{blur:3});crowd(c,t,1150,.8,6,{eyes:'happy',mouth:'laugh',jump:20});
 char(c,{who:'abao',x:800,y:1500,s:1.35,t,turn:-.1,tilt:-.1,look:[-1,.3],blush:.95,mouth:'wavy',lh:[-30,-100],rh:[10,-100]});char(c,{who:'han',x:975,y:1510,s:1.35,t,turn:.6,look:[1,0],blush:.95,mouth:'pout',brow:.6});
 const u=ease(p*3);char(c,{who:'ting',x:370,y:1740,s:2.2,t,turn:.15,bend:(1-u)*.9,look:[.2,1],pitch:.5,eyes:'half',mouth:p>.6?'soft':'flat',blush:p>.6?.48:.25,lh:[-26,-140],rh:[30,-140],rhold:u>.5?c=>{c.translate(-28,-14);c.scale(lerp(1,.8,p),lerp(1,.75,p));hanky(c,t*4)}:null})}],
[25.79,26.92,(c,p,t)=>{bg(c,'dining',dining);crowd(c,t,1180,.95,5,{k:4,eyes:'happy',mouth:'laugh',jump:24});table(c,-20,1260,1120);bowls(c,70,1226,8,132);char(c,{who:'ting',x:lerp(180,760,p),y:1660,s:1.75,t,turn:.55,walk:t*9,rh:[40,-112],lh:[-30,-112],rhold:c=>{c.translate(-34,-4);tray(c)}});heads(c,2130,t,true)}],
[26.92,29.25,(c,p,t)=>{bg(c,'dining',dining,{blur:9,z:1.25});blurred(c,p>.45?1.5:5,d=>{R(d,800,150,110,1400,'#a8452f',INK,8);char(d,{who:'jom',x:880,y:1560,s:1.55,t,turn:p>.55?.7:-.5,eyes:p>.55?'happy':'open',look:[-1,0],mouth:p>.55?'smile':'flat',blush:.45,rh:p>.6?[30,-218]:undefined,top:p>.6?'r':undefined})});
 const q=ease(p*3);char(c,{who:'ting',x:400,y:2060,s:3.1,t,turn:lerp(-.7,.05,q),brow:-1,look:[0,0],mouth:'pout',tilt:ease(seg(p,.35,.6))*.13});if(p>.35)sfx(c,'?',110,700,230,-.2,p-.35,'#fff')}],
// ---- round 3
[29.25,31.29,(c,p,t)=>{bg(c,'corr',corr,{blur:2});const q=ease(seg(p,.25,.55));c.save();c.translate(330,1390);P(c,'M-70 20 Q-84 -70 0 -84 Q84 -70 70 20 Q0 54 -70 20Z','#c9b2e0');L(c,[[0,-80],[60,-170,150,-210]],'#9f86bd',14);c.restore();char(c,{who:'ting',x:560,y:1680,s:2.25,t,turn:lerp(.1,-.3,ease(seg(p,.7,.95))),look:[0,p<.6?1:0],eyes:p<.6?'half':'open',mouth:p>.45?'soft':'flat',blush:.4,hanky:q>=1,lh:[-60,-90],rh:[lerp(60,4,q),lerp(-110,-178,q)],rhold:q<1?c=>{c.scale(.6,.6);hanky(c,t*4)}:null});
dusk(c)}],
[31.29,32.29,(c,p,t)=>{bg(c,'corr',corr);for(const[w,x,d]of[['zhu',150,.2],['abao',330,.1],['han',500,0]])char(c,{who:w,x:x+p*70,y:lerp(1400,1560,p)-d*200,s:lerp(.85,1.4,p)-d*.6,t,turn:.3,walk:t*17+d*9,eyes:'angry',brow:1.4,mouth:w=='han'?'grit':'open',lh:[-96,-150+Math.sin(t*17)*40],rh:[96,-150-Math.sin(t*17)*40]});
 char(c,{who:'ting',x:850,y:1660,s:1.7,t,turn:-.5*ease(p*2),look:[-1,0],walk:p<.4?t*8:0});dusk(c);sfx(c,'ตึก ตึก ตึก',360,560,110,-.08,p,'#fff')}],
[32.29,34.25,(c,p,t)=>{bg(c,'corr',corr,{blur:5,z:1.3,x:640});if(p<.25)c.save(),shake(c,10*(1-p*4),t);
 char(c,{who:'ting',x:850,y:1830,s:2.35,t,turn:-.45,look:[-1,0],mouth:'flat'});const sp=p>.08&&p<.85&&Math.sin(t*28)>-.2;
 char(c,{who:'han',x:300,y:1830,s:2.35,t,turn:.55,eyes:'angry',look:[1,0],brow:1.7,mouth:sp?'open':'grit',blush:.6,rh:[196,-160],lh:[168,-140],top:1,bend:.05});if(p<.25)c.restore();dusk(c);sub(c,'ศิษย์พี่หาน','นี่! ข้าทนไม่ไหวแล้วนะ!',HC)}],
[34.25,34.96,(c,p,t)=>{bg(c,'corr',corr,{blur:3});char(c,{who:'serv',x:200,y:1560,s:1.4+p*.15,t,turn:.1,walk:t*9,mouth:'flat',lh:[-30,-104],rh:[30,-104],rhold:c=>bucket(c,-30,10,.62,0,{water:1,col:GREY})});char(c,{who:'ting',x:930,y:1880,s:2.3,t,turn:-.4,look:[-1,-.2],eyes:'open'});char(c,{who:'han',x:630,y:2080,s:2.3,t,back:true,rh:[90,-170]});dusk(c)}],
[34.96,36.08,(c,p,t)=>{bg(c,'corr',corr);const s=seg(p,.45,.75);const px=p<.45?lerp(960,520,p/.45):lerp(520,980,seg(p,.45,.8));
 R(c,900,190,130,1210,'#a33f2b',INK,8);if(p<.5){c.save();c.beginPath();c.rect(0,0,900,H);c.clip();E(c,lerp(905,960,seg(p,.2,.45)),1270,26,22,SK);R(c,lerp(925,980,seg(p,.2,.45)),1235,90,70,WHO.jom.robe,INK,6,10);c.restore()}
 peach(c,px,1570-(p>.45?Math.sin(seg(p,.45,.8)*3.1)*90:0),.95,-p*22,1);
 const up=seg(p,.5,1);if(s<=0)char(c,{who:'serv',x:lerp(330,500,p/.45),y:1600,s:1.55,t,turn:.3,walk:t*10,lh:[-30,-104],rh:[30,-104],rhold:c=>bucket(c,-30,10,.62,0,{water:1,col:GREY})});
 else char(c,{who:'serv',x:500-s*60,y:1600,s:1.55,rot:-1.35*s,t,eyes:'wide',mouth:'open',lh:[-110,-230],rh:[110,-230],armsBack:true});
 if(up>0){bucket(c,500+up*260,1400-Math.sin(up*1.57)*1000,1.25,up*5,{water:1,col:GREY});water(c,560,1000,up*.35,18,.6)}
 dusk(c);if(s>0)sfx(c,'ปรื๊ด!',330,760,160,-.12,p-.45)}],
[36.08,36.71,(c,p,t)=>{bg(c,'corr',corr,{blur:6,z:1.4,x:640});char(c,{who:'ting',x:880,y:1960,s:2.6,t,turn:-.5,look:[-.3,-1],mouth:'flat'});char(c,{who:'han',x:290,y:1960,s:2.6,t,turn:.5,eyes:'angry',look:[1,0],brow:1.5,mouth:'grit',rh:[186,-160],top:'r'});
 c.save();c.globalAlpha=.55*p;c.fillStyle='#2a1420';c.beginPath();c.ellipse(290,900,lerp(160,420,p),lerp(140,520,p),0,0,7);c.fill();c.restore();bucket(c,290,lerp(-160,330,p*p),2.3,3.14,{noHandle:1,col:GREY});dusk(c)}],
[36.71,37.92,(c,p,t)=>{const s=p*1.21;bg(c,'corr',corr);c.save();if(s<.35)shake(c,12,t);const cr=ease(seg(p,.2,.6));
 char(c,{who:'serv',x:120,y:1470,s:1,crouch:1,t,eyes:'wide',mouth:'o'});for(const[w,x]of[['zhu',270],['abao',400]])char(c,{who:w,x,y:1500,s:1.15,t,turn:.4,eyes:'wide',mouth:'flat',rh:[16,-222],lh:[-16,-218],top:1});
 char(c,{who:'ting',x:860,y:1640,s:1.8,t,turn:-.5,look:[-1,.6],mouth:'flat'});
 char(c,{who:'han',x:600,y:1640,s:1.8,t,crouch:cr,wet:1,eyes:'squeeze',mouth:'grit',lh:[-90,-180+cr*80],rh:[90,-180+cr*80],onHead:c=>bucket(c,0,-30,1.55,3.14+Math.sin(t*20)*.04,{noHandle:1,col:GREY})});
 water(c,600,1080,s,80,.95,7);if(s<.7)sfx(c,'โป๊ก! ซ่า!',540,560,170,-.06,s,'#7fd3ff');c.restore();dusk(c);if(p>.3)sub(c,'ศิษย์พี่หาน (ในถัง)','โธ่เว้ย!',HC)}],
[37.92,39.04,(c,p,t)=>{bg(c,'corr',corr,{blur:4,z:1.2,x:620});const q=ease(p*2.4);char(c,{who:'ting',x:580,y:1840,s:2.6,t,turn:-.1,look:[-.2,1],pitch:.5,eyes:'half',hanky:1,mouth:'flat',blush:.35,lh:[lerp(-50,-22,q),lerp(-90,-176,q)],rh:[lerp(50,26,q),lerp(-90,-172+Math.sin(t*8)*4,q)]});char(c,{who:'han',x:150,y:1900,s:1.9,t,crouch:1,wet:1,onHead:c=>bucket(c,0,-30,1.55,3.14+Math.sin(t*9)*.05,{noHandle:1,col:GREY})});dusk(c)}],
[39.04,41.79,(c,p,t)=>{bg(c,'corr',corr,{blur:12,z:1.5,x:640});const a=ease(seg(p,.15,.3)),sm=p>.5,z=1+p*.07;c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);
 char(c,{who:'ting',x:540,y:2240,s:4.3,t,turn:lerp(-.1,.45,a),look:[lerp(0,1,a),lerp(1,-.1,a)],pitch:lerp(.6,0,a),eyes:p<.17?'closed':(p<.34?'half':'open'),mouth:p>.62?'smile':sm?'soft':'flat',blush:lerp(.3,.52,ease(seg(p,.45,.75))),tilt:lerp(.02,-.05,a),hanky:1});c.restore();dusk(c);
 if(sm)for(let i=0;i<9;i++){const q=(p*1.6+rnd(i))%1,x=90+rnd(i+4)*900,y=1300-q*1000,r=14*Math.sin(q*3.14);P(c,`M${x} ${y-r*2} L${x+r*.5} ${y-r*.5} L${x+r*2} ${y} L${x+r*.5} ${y+r*.5} L${x} ${y+r*2} L${x-r*.5} ${y+r*.5} L${x-r*2} ${y} L${x-r*.5} ${y-r*.5}Z`,'#fff6c8',null)}}],
[41.79,43.2,(c,p,t)=>{bg(c,'corr',corr);const pull=Math.sin(t*15);char(c,{who:'han',x:310,y:1580,s:1.35,t,crouch:1,wet:1,lh:[-76,-150],rh:[76,-150],top:1,onHead:c=>bucket(c,0,-34+pull*6,1.55,3.14+pull*.06,{noHandle:1,col:GREY})});
 char(c,{who:'abao',x:105,y:1540,s:1.35,t,turn:.5,rot:-.12+pull*.05,eyes:'squeeze',mouth:Math.sin(t*26)>0?'open':'grit',rh:[96,-170],lh:[60,-160],top:1,blush:.7});char(c,{who:'zhu',x:515,y:1540,s:1.35,t,turn:-.5,rot:.12-pull*.05,eyes:'squeeze',mouth:'grit',lh:[-96,-170],rh:[-50,-160],top:1});
 char(c,{who:'ting',x:lerp(830,850,p),y:lerp(1600,1820,p),s:lerp(1.5,2.05,p),t,turn:.25,look:[.6,0],walk:t*9,mouth:'smile',blush:.45,hanky:1});dusk(c);sub(c,'อาเปา','เร็ว ๆ เข้า!',AC)}],
[43.2,44.26,(c,p,t)=>{bg(c,'corr',corr,{blur:5,z:1.15});
 const tk=ease(seg(p,.1,.38)),got=p>.4,ps=seg(p,.58,1);
 char(c,{who:'jom',x:720,y:1800,s:2.35,t,turn:got?-.1:-.5,eyes:got?'wide':'half',look:[p>.5?-.9:-1,0],mouth:got?'soft':'smirk',blush:got?.75:.3,earRed:got,hanky:got,rh:[70,-150],lh:[lerp(-66,-120,ease(seg(p,.5,.66))),lerp(-90,-190,ease(seg(p,.5,.66)))],lhold:p<.58?c=>peach(c,-8,-22,.5,0,1):null});
 char(c,{who:'ting',x:lerp(430,-60,ease(p)*.8+p*.2),y:1880,s:2.45,t,turn:lerp(.5,-.35,ease(seg(p,.4,.7))),look:[p<.45?1:-.3,0],eyes:p>.55?'happy':'open',mouth:'smile',blush:.5,walk:t*7,rh:[lerp(70,150,tk*(1-ease(seg(p,.42,.6)))),lerp(-100,-190,tk*(1-ease(seg(p,.42,.6))))],rhold:got?null:c=>{c.scale(.55,.55);hanky(c,t*5)}});
 if(got&&p<.95)heart(c,930,lerp(1120,960,p),1.3+Math.sin(t*12)*.1,'#ff6b8a',1);
 dusk(c);if(ps>0)peach(c,lerp(430,600,ps),lerp(1300,560,out(ps)),lerp(1.2,1.6,ps),ps*6,1);sub(c,'เสี่ยวจู','เฮ้ย ไปกันเถอะ!',ZC,100)}],
];
function draw(c,t){let s=SHOTS.find(s=>t>=s[0]&&t<s[1])||SHOTS[SHOTS.length-1];c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';c.fillStyle='#000';c.fillRect(0,0,W,H);c.save();s[2](c,(t-s[0])/(s[1]-s[0]),t);c.restore()}
