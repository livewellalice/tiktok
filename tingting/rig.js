// Chibi character rig + props (canvas 2D)
const W=1080,H=1920,INK='#1d1722';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), lerp=(a,b,p)=>a+(b-a)*p;
const ease=p=>{p=cl(p);return p*p*(3-2*p)}, out=p=>1-Math.pow(1-cl(p),3);
const seg=(p,a,b)=>cl((p-a)/(b-a));
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
function P(c,d,fill,stroke=INK,w=5){const p=typeof d==='string'?new Path2D(d):d;if(fill){c.fillStyle=fill;c.fill(p)}if(stroke){c.strokeStyle=stroke;c.lineWidth=w;c.lineJoin=c.lineCap='round';c.stroke(p)}}
function E(c,x,y,rx,ry,fill,stroke=INK,w=5,rot=0){c.beginPath();c.ellipse(x,y,Math.abs(rx),Math.abs(ry),rot,0,7);if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=w;c.stroke()}}
function R(c,x,y,w,h,fill,stroke,lw=5,r=0){c.beginPath();c.roundRect(x,y,w,h,r);if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=lw;c.stroke()}}
function L(c,pts,col=INK,w=5){c.beginPath();c.moveTo(...pts[0]);for(const q of pts.slice(1))q.length==4?c.quadraticCurveTo(...q):c.lineTo(...q);c.strokeStyle=col;c.lineWidth=w;c.lineCap=c.lineJoin='round';c.stroke()}
const SK='#ffe3cf',SK2='#f6c8ae';
const WHO={
 ting:{hair:'#2a2438',hi:'#57496e',robe:'#a8d5f2',robe2:'#86bde2',trim:'#ffffff',sash:'#4d86c4',style:'long',iris:'#3b6ea8',shoe:'#e9f3fb'},
 jom:{hair:'#1a1720',hi:'#444056',robe:'#2b2a38',robe2:'#1e1d29',trim:'#d3daea',sash:'#8d2434',style:'high',iris:'#5a3a2a',shoe:'#15141c'},
 han:{hair:'#231d22',hi:'#4d424a',robe:'#5b6072',robe2:'#474b5b',trim:'#a8443f',sash:'#a8443f',style:'pony',iris:'#4a3030',shoe:'#26252c'},
 abao:{hair:'#3b2a22',hi:'#6b4f40',robe:'#7f9a78',robe2:'#68825f',trim:'#efe6cf',sash:'#4c5f45',style:'bob',iris:'#4a3524',shoe:'#2f2c26'},
 zhu:{hair:'#5a3b28',hi:'#85603f',robe:'#c79a62',robe2:'#ab814e',trim:'#f4e7cc',sash:'#7a5230',style:'bun',iris:'#5b3b20',shoe:'#3a2c20'},
 serv:{hair:'#2c2622',hi:'#50463d',robe:'#d9cbb0',robe2:'#bfb092',trim:'#8c7650',sash:'#8c7650',style:'bun1',iris:'#3a2c20',shoe:'#3a2c20'}};
const XR=['#8e9ab0','#9c8fae','#8aa39a','#b09a86','#a98f8f'],XH=['#2a2430','#3a2c26','#1f1f2a','#4a352a'],XS=['pony','bob','bun1','bun','pony'];
for(let i=0;i<20;i++)WHO['x'+i]={hair:XH[i%4],hi:'#5b5060',robe:XR[i%5],robe2:'#6f7488',trim:'#ece6da',sash:'#55586a',style:XS[(i*3)%5],iris:'#3a3030',shoe:'#26252c'};

function backHair(c,k,t,sway=0,wet=0){ // origin head centre
 const a=Math.sin(t*3)*6+sway;
 if(k.style=='long'){P(c,`M-98 -20 C-122 90 ${-120+a} 210 ${-84+a} 262 Q${a} 285 ${84+a} 262 C${120+a} 210 122 90 98 -20 Z`,k.hair);
  L(c,[[-70,120],[-80+a,180,-62+a,240]],k.hi,5);L(c,[[72,110],[86+a,180,60+a,242]],k.hi,5)}
 if(k.style=='high'||k.style=='pony'){const l=k.style=='high'?230:190;
  P(c,`M-14 -112 C60 -160 ${128-a} -110 ${134-a} -10 C${142-a} 70 ${120-a} ${l-60} ${92-a*1.6} ${l-20} C${98-a} 90 70 20 34 -60 Z`,k.hair);
  L(c,[[60,-100],[118-a,-40,112-a,80]],k.hi,5)}
 if(k.style=='bob')P(c,`M-100 -10 C-116 60 -104 92 -84 100 L84 100 C104 92 116 60 100 -10Z`,k.hair);
}
function headTop(c,k,turn,back){ // cap + fringe
 const q=turn*16, top=`M-99 18 C-112 -70 -62 -112 0 -112 C62 -112 112 -70 99 18 `;
 if(back){P(c,`M-99 10 C-112 -70 -62 -112 0 -112 C62 -112 112 -70 99 10 C96 70 50 96 0 96 C-50 96 -96 70 -99 10Z`,k.hair);L(c,[[-50,-70],[-70,-30,-66,20]],k.hi,6)}
 else{
 const f={long:`C92 -10 78 -34 ${40+q} -52 Q${12+q} -60 ${q} -78 Q${-12+q} -60 ${-40+q} -52 C-78 -34 -92 -10 -99 18Z`,
  high:`C94 -14 74 -40 ${30+q} -50 C${44+q} -30 ${40+q} -10 ${30+q} 2 C${20+q} -24 ${-10+q} -46 ${-34+q} -52 C-76 -36 -92 -12 -99 18Z`,
  pony:`C94 -24 70 -56 ${q+10} -62 C-64 -58 -92 -24 -99 18Z`,
  bob:`L84 -6 L${64+q} -20 L${46+q} -8 L${26+q} -22 L${6+q} -8 L${-16+q} -22 L${-36+q} -8 L${-58+q} -20 L-84 -6Z`,
  bun:`C92 -16 82 -34 ${56+q} -40 L${44+q} -20 L${26+q} -46 L${4+q} -24 L${-16+q} -48 L${-44+q} -26 L${-60+q} -44 C-84 -32 -94 -10 -99 18Z`,
  bun1:`C94 -24 70 -56 ${q} -60 C-64 -58 -92 -24 -99 18Z`}[k.style];
 P(c,top+f,k.hair);L(c,[[-58,-82],[-30,-98,4,-98]],k.hi,7);}
 if(k.style=='high'){R(c,-18,-136,36,26,'#d3daea',INK,4,6);P(c,'M-8 -134 Q-26 -166 6 -168 Q30 -160 18 -132Z',k.hair)}
 if(k.style=='pony'){R(c,-16,-128,32,20,k.trim,INK,4,6)}
 if(k.style=='bun'){E(c,4,-124,38,32,k.hair);L(c,[[-26,-134],[-46,-152]],k.hair,7);L(c,[[34,-140],[52,-154]],k.hair,7);L(c,[[-44,-124],[54,-132]],'#d9a441',7)}
 if(k.style=='bun1'){E(c,0,-122,26,24,k.hair);R(c,-18,-112,36,12,k.trim,INK,4,4)}
 if(k.style=='long'&&!0){E(c,0,-116,24,18,k.hair);R(c,-20,-108,40,12,'#cfe6f8',INK,4,5)}
}
function eye(c,x,y,w,o,k,side){const st=o.eyes||'open',lk=o.look||[0,0];
 if(st=='closed'){L(c,[[x-16*w,y+4],[x,y+16,x+16*w,y+4]],INK,7);return}
 if(st=='happy'){L(c,[[x-16*w,y+10],[x,y-12,x+16*w,y+10]],INK,7);return}
 if(st=='squeeze'){L(c,[[x-14*side*w*-1,y-10],[x+10*side*w*-1,y+3],[x-14*side*w*-1,y+14]],INK,7);return}
 const ry=st=='wide'?27:st=='half'||st=='angry'?16:22,rx=(st=='wide'?22:18)*w;
 c.save();c.beginPath();c.ellipse(x,y,rx,ry,0,0,7);c.fillStyle='#fff';c.fill();c.clip();
 const ir=st=='wide'?10:15,ix=x+lk[0]*7,iy=y+lk[1]*8+(st=='half'?2:1);
 E(c,ix,iy,ir*w,ir*1.25,k.iris,null);E(c,ix,iy+1,ir*.55*w,ir*.75,'#140f16',null);E(c,ix-5*w,iy-7,5*w,6,'#fff',null);E(c,ix+5*w,iy+7,2.5,3,'#fff',null);
 c.restore();
 if(st=='wide')E(c,x,y,rx,ry,null,INK,5);
 else L(c,[[x-rx-3,y-ry*.35],[x,y-ry*1.5,x+rx+3,y-ry*.35]],INK,8);
}
function face(c,o,k){const u=o.turn||0,dx=u*28,b=o.blush??.25;
 const wl=1-cl(-u)*.35,wr=1-cl(u)*.35, lx=-38+dx,rx=38+dx,ey=16+(o.pitch||0)*12;
 if(b>.5){c.save();c.globalAlpha=(b-.5)*1.3;c.fillStyle='#ff4a4a';c.beginPath();c.ellipse(0,30,92,62,0,0,7);c.fill();c.restore()}
 c.save();c.globalAlpha=cl(b*1.2+.1);E(c,lx-16,ey+32,19*wl,11,'#ff8f8f',null);E(c,rx+16,ey+32,19*wr,11,'#ff8f8f',null);c.restore();
 eye(c,lx,ey,wl,o,k,-1);eye(c,rx,ey,wr,o,k,1);
 const br=o.brow||0,by=ey-38-(o.eyes=='wide'?10:0),bw=k===WHO.han?10:8; // brow: + angry, - worried
 L(c,[[lx-18*wl,by-br*8],[lx,by-5,lx+17*wl,by+br*9]],k.hair,bw);L(c,[[rx-17*wr,by+br*9],[rx,by-5,rx+18*wr,by-br*8]],k.hair,bw);
 if(k===WHO.han)E(c,rx+20,ey+20,3,3,INK,null);
 const mx=dx*1.15,my=ey+46,m=o.mouth||'flat';
 L(c,[[mx*1.1-2,ey+25],[mx*1.1+3,ey+28]],'#d99a80',5);
 if(m=='flat')L(c,[[mx-9,my],[mx+9,my]],INK,5);
 if(m=='smile')L(c,[[mx-17,my-4],[mx,my+13,mx+17,my-4]],INK,6);
 if(m=='soft')L(c,[[mx-12,my-2],[mx,my+7,mx+12,my-2]],INK,5);
 if(m=='smirk')L(c,[[mx-15,my+3],[mx+4,my+10,mx+20,my-8]],INK,6);
 if(m=='pout')L(c,[[mx-11,my+5],[mx,my-6,mx+11,my+5]],INK,5);
 if(m=='o')E(c,mx,my+4,10,13,'#7d2b33',INK,5);
 if(m=='open'){P(c,`M${mx-22} ${my-8} Q${mx} ${my-14} ${mx+22} ${my-8} Q${mx+18} ${my+30} ${mx} ${my+30} Q${mx-18} ${my+30} ${mx-22} ${my-8}Z`,'#7d2b33');E(c,mx,my+20,10,6,'#f28b8b',null)}
 if(m=='laugh')P(c,`M${mx-24} ${my-8} L${mx+24} ${my-8} Q${mx+18} ${my+24} ${mx} ${my+24} Q${mx-18} ${my+24} ${mx-24} ${my-8}Z`,'#7d2b33');
 if(m=='grit'){R(c,mx-22,my-8,44,20,'#fff',INK,5,7);for(const i of[-10,2,13])L(c,[[mx+i,my-8],[mx+i,my+12]],INK,3)}
 if(m=='wavy')L(c,[[mx-18,my],[mx-9,my-9,mx,my],[mx+9,my+9,mx+18,my]],INK,5);
 if(o.sweat)P(c,`M${78+dx*.3} -34 q-15 22 0 27 q15 -5 0 -27Z`,'#bfe6ff',INK,4);
}
function earring(c,k,t){if(k===WHO.ting){const a=Math.sin(t*4)*4;L(c,[[94,48],[96+a,64]],'#cfd8e6',4);for(let i=0;i<5;i++){const g=i*1.256-1.57;E(c,96+a+Math.cos(g)*11,76+Math.sin(g)*11,9,9,'#5aa7ee',INK,3)}E(c,96+a,76,5,5,'#fff6b0',null)}
 if(k===WHO.han){E(c,-96,56,9,11,null,INK,8);E(c,-96,56,9,11,null,'#e6ebf5',4)}}
function headFront(c,o,k,t){
 if(!o.back){E(c,-95,24,15,20,o.earRed?'#ff6a5e':SK);E(c,95,24,15,20,o.earRed?'#ff6a5e':SK);
  P(c,'M-93 -10 C-98 52 -62 96 0 98 C62 96 98 52 93 -10 C90 -118 -90 -118 -93 -10Z',SK);face(c,o,k)}
 headTop(c,k,o.turn||0,o.back);
 if(!o.back){
  if(k.style=='long'){P(c,'M-97 0 C-108 60 -100 120 -88 152 C-82 110 -82 60 -84 20Z',k.hair);P(c,'M97 0 C108 60 104 110 92 140 C84 100 82 60 84 20Z',k.hair)}
  if(k.style=='high')P(c,'M-96 0 C-106 50 -98 84 -90 104 C-86 70 -84 40 -86 10Z',k.hair);
  if(k.style=='bob'){P(c,'M-99 -6 C-112 50 -106 84 -92 92 C-80 70 -80 30 -84 -8Z',k.hair);P(c,'M99 -6 C112 50 106 84 92 92 C80 70 80 30 84 -8Z',k.hair)}
  if(k.style=='pony'){L(c,[[-66,-50],[-90,0,-78,60]],k.hair,6);L(c,[[60,-52],[76,-10,70,40]],k.hair,5)}
  earring(c,k,t)}
 if(o.wet){c.save();c.globalAlpha=.85;for(let i=0;i<6;i++){const x=-80+i*32,y=-60+((t*160+i*57)%170);E(c,x,y,6,10,'#bfe6ff','#5b8fb8',3)}c.restore();
  L(c,[[-40,-60],[-34,-10,-44,20]],k.hair,8);L(c,[[24,-62],[30,-20,22,6]],k.hair,7)}
}
function headSide(c,o,k,t){ // faces right; lips tip at x=106
 if(k.style=='pony')P(c,'M-20 -104 C-120 -150 -170 -40 -150 90 C-144 130 -130 150 -120 160 C-124 80 -110 0 -50 -60Z',k.hair);
 if(k.style=='bob')P(c,'M-90 -30 C-116 60 -100 100 -70 104 L10 96 L10 0Z',k.hair);
 const b=o.blush||0;
 const d='M-40 -80 C20 -100 80 -70 84 -20 C84 -4 88 8 97 18 C103 26 94 33 88 36 C92 44 92 56 86 64 C86 82 68 98 40 96 C-20 96 -80 60 -80 0Z';
 P(c,d,SK);c.save();c.clip(new Path2D(d));c.globalAlpha=cl(b)*.75;c.fillStyle='#ff4a4a';c.fillRect(-120,-100,260,220);c.restore();
 c.save();c.globalAlpha=.7;E(c,42,44,22,12,'#ff7d7d',null);c.restore();
 E(c,94,46,11,6,'#d9505f',INK,3.5,-.12);E(c,93,56,10,6,'#d9505f',INK,3.5,.12);
 eye(c,52,8,.8,o,k,1);
 L(c,[[36,-36-(o.eyes=='wide'?8:0)],[54,-46-(o.eyes=='wide'?8:0),72,-34]],k.hair,k===WHO.han?9:6);
 const hh=k.style=='bob'?'M-96 20 C-116 -70 -50 -116 10 -112 C60 -108 92 -70 88 -16 L70 -26 L56 -14 L38 -28 L22 -14 L16 40 L0 90 C-50 100 -90 80 -96 20Z':'M-92 30 C-112 -70 -50 -114 10 -110 C60 -106 88 -70 84 -30 C60 -66 20 -60 6 -20 L-4 20 C-20 70 -60 90 -92 30Z';
 P(c,hh,k.hair);L(c,[[-50,-76],[-14,-96,24,-92]],k.hi,7);
 if(k.style=='pony'){E(c,-10,24,16,21,o.blush>.4?'#ff8a7e':SK);E(c,-12,58,9,11,null,INK,8);E(c,-12,58,9,11,null,'#e6ebf5',4);E(c,66,28,3,3,INK,null);R(c,-46,-120,34,20,k.trim,INK,4,6)}
}
function arm(c,k,sx,sy,h,hold){ // sleeve from shoulder to hand
 const[x,y]=h,a=Math.atan2(y-sy,x-sx),n=a+Math.PI/2,w0=17,w1=29,co=Math.cos,si=Math.sin;
 const ex=x-co(a)*12,ey=y-si(a)*12;
 const cov=y<-205&&y>-240&&Math.abs(x)<34;if(!cov)E(c,x+co(a)*4,y+si(a)*4,15,14,SK,INK,5);
 P(c,`M${sx+co(n)*w0} ${sy+si(n)*w0} L${ex+co(n)*w1} ${ey+si(n)*w1} L${ex-co(n)*w1} ${ey-si(n)*w1} L${sx-co(n)*w0} ${sy-si(n)*w0} Z`,k.robe);
 L(c,[[ex+co(n)*w1,ey+si(n)*w1],[ex-co(n)*w1,ey-si(n)*w1]],k.trim,8);
 if(cov){const d=sx>0?-1:1;c.save();c.translate(x+(sx>0?-8:8),y);c.rotate(d*-.12);for(const i of[-15,-5,5,15])E(c,d*24,i,22,8,SK,INK,4);E(c,-d*4,0,25,23,SK,INK,5);R(c,-d*2-10,-15,22,30,SK,null);c.restore()}
 if(hold){c.save();c.translate(x,y);hold(c);c.restore()}
}
/* o:{x,y,s,flip,rot,who,turn,eyes,mouth,brow,look,blush,lh,rh,top(l/r arms over head),crouch,bend,walk,back,wet,side,head:false,lhold,rhold,t} */
function char(c,o){const k=WHO[o.who],t=o.t||0,cr=o.crouch||0,s=o.s||1;
 c.save();c.translate(o.x,o.y);if(o.rot){c.translate(0,-150*s);c.rotate(o.rot);c.translate(0,150*s)}
 c.scale(s*(o.flip?-1:1),s*(o.sq||1));
 const wk=o.walk||0,bob=wk?-Math.abs(Math.sin(wk))*9:0;c.translate(0,bob);
 const bh=185*(1-.5*cr),sh=-(30+bh),hy=sh-68,hip=-(30+bh*.5),lean=o.bend||0;
 const up=f=>{c.save();c.translate(0,hip);c.rotate(lean);c.translate((o.lx||0),-hip);f();c.restore()};
 if(!o.noShadow&&!o.rot){c.save();c.globalAlpha=.25;E(c,0,-bob+2,84,14,'#000',null);c.restore()}
 if(!o.back&&!o.side)up(()=>{c.save();c.translate(0,hy);c.rotate(o.tilt||0);backHair(c,k,t,o.sway||0);c.restore()});
 if(k===WHO.jom&&!o.noSword){c.save();c.translate(-40,hip+6);c.rotate(.5);R(c,-9,-70,18,160,'#3a3a4a',INK,5,6);R(c,-17,-78,34,11,'#d3daea',INK,4,4);R(c,-7,-120,14,44,'#8d2434',INK,4,5);c.restore()}
 // feet
 const fa=Math.sin(wk)*20;
 if(cr<.9){R(c,-44+fa,-20-Math.max(0,Math.cos(wk))*(wk?10:0),40,22,k.shoe,INK,5,10);R(c,6-fa,-20-Math.max(0,-Math.cos(wk))*(wk?10:0),40,22,k.shoe,INK,5,10)}
 // skirt
 const sw=Math.sin(t*3)*3+fa*.3,wd=78+cr*26;
 P(c,`M-50 ${hip-8} L50 ${hip-8} Q${wd-6} -60 ${wd+sw} -14 Q0 2 ${-wd+sw} -14 Q${-wd+6} -60 -50 ${hip-8}Z`,k.robe);
 if(!o.back){L(c,[[6,hip+20],[12,-40,4+sw,-10]],k.trim,8);L(c,[[-34,hip+24],[-44,-50,-46+sw,-16]],k.robe2,6)}
 L(c,[[-wd+sw+6,-20],[0,-5,wd+sw-6,-20]],k.trim,7);
 up(()=>{
  const SL=[-44,sh+20],SR=[44,sh+20],lh=o.lh||[-66,hip+24],rh=o.rh||[66,hip+24];
  const AL=()=>arm(c,k,...SL,lh,o.lhold),AR=()=>arm(c,k,...SR,rh,o.rhold);
  if(o.armsBack){AL();AR()}
  P(c,`M-50 ${hip+4} C-60 ${sh+40} -58 ${sh+6} -30 ${sh-2} L30 ${sh-2} C58 ${sh+6} 60 ${sh+40} 50 ${hip+4}Z`,k.robe);
  if(!o.back){P(c,`M-22 ${sh-2} L2 ${sh+46} L24 ${sh-2}Z`,SK,INK,4);L(c,[[-27,sh],[14,hip-10]],k.trim,11);L(c,[[27,sh],[0,sh+48]],k.trim,11)}
  R(c,-54,hip-14,108,24,k.sash,INK,5,6);if(!o.back)P(c,`M14 ${hip+8} l-6 44 l16 4 l2 -48Z`,k.sash,INK,4);
  if(o.hanky){c.save();c.translate(-4,sh+44);c.scale(.5,.5);hanky(c,0);c.restore()}
  if(!o.armsBack&&!o.top){AL();AR()}
  if(!o.armsBack&&o.top=='r')AL();if(!o.armsBack&&o.top=='l')AR();
  if(o.head!==false){c.save();c.translate(0,hy);c.rotate(o.tilt||0);
   if(o.side)headSide(c,o,k,t);else headFront(c,o,k,t);
   if(o.back)if(k.style!='bob')backHair(c,k,t,o.sway||0);
   if(o.back)headTop(c,k,0,true);c.restore()}
  if(o.onHead){c.save();c.translate(0,hy);o.onHead(c);c.restore()}
  if(!o.armsBack&&o.top){if(o.top!='r')AL();if(o.top!='l')AR()}
 });
 c.restore()}
// ---------- props
function bucket(c,x,y,s,rot,o={}){c.save();c.translate(x,y);c.rotate(rot||0);c.scale(s,s);
 const col=o.col||['#d8472f','#b63421','#f0bf4c'];
 if(!o.noHandle){c.beginPath();c.ellipse(0,-62,66,54,0,Math.PI,0);c.strokeStyle=INK;c.lineWidth=12;c.stroke();c.strokeStyle='#8a6a48';c.lineWidth=5;c.stroke()}
 P(c,'M-78 -62 L-56 64 Q0 80 56 64 L78 -62Z',col[0]);for(const i of[-34,0,34])L(c,[[i*1.25,-56],[i*.95,68]],col[1],4);
 P(c,'M-74 -36 L-70 -14 Q0 2 70 -14 L74 -36 Q0 -20 -74 -36Z',col[2],INK,4);P(c,'M-64 24 L-60 42 Q0 58 60 42 L64 24 Q0 38 -64 24Z',col[2],INK,4);
 E(c,0,-62,78,17,o.water?'#8fd0f5':'#7c2317');c.restore()}
const GREY=['#9a8468','#7c6850','#5d6470'];
function peach(c,x,y,s,rot,bite){c.save();c.translate(x,y);c.rotate(rot||0);c.scale(s,s);
 P(c,'M0 -30 C-20 -48 -56 -34 -54 4 C-52 36 -22 50 0 58 C22 50 52 36 54 4 C56 -34 20 -48 0 -30Z','#ffb199');
 c.save();c.globalAlpha=.6;E(c,20,10,24,30,'#ff7d86',null);c.restore();L(c,[[0,-30],[-16,0,-4,36]],'#e0705f',5);E(c,-28,-8,8,12,'#fff3ea',null,0,.4);
 P(c,'M0 -32 C10 -66 44 -62 54 -52 C40 -32 16 -28 0 -32Z','#79b75a');
 if(bite){c.save();c.clip(new Path2D('M0 -30 C-20 -48 -56 -34 -54 4 C-52 36 -22 50 0 58 C22 50 52 36 54 4 C56 -34 20 -48 0 -30Z'));for(const[x,y]of[[50,-14],[40,4],[50,20]])E(c,x,y,19,16,'#fff0cf',INK,4);E(c,56,4,26,26,'#fff0cf',null);c.restore()}c.restore()}
function hanky(c,f){const a=Math.sin(f)*10;P(c,`M-56 -30 Q${-10} ${-44+a} 50 -32 Q${62+a} 6 54 38 Q0 ${50-a} -52 36 Q${-64+a} 0 -56 -30Z`,'#fff');
 for(let i=0;i<5;i++){const g=i*1.256-1.57;E(c,22+Math.cos(g)*11,12+Math.sin(g)*11,9,9,'#5aa7ee',INK,2.5)}E(c,22,12,5,5,'#fff6b0',null);L(c,[[12,22],[-12,32,-30,18]],'#7a5a48',4)}
function tray(c){R(c,-62,-16,124,16,'#b98a55',INK,5,6);E(c,-24,-26,26,13,'#fff',INK,4);E(c,-24,-36,22,14,'#fffdf4',INK,4);R(c,16,-46,26,30,'#8fc0a4',INK,4,5)}
function water(c,x,y,p,n=60,sp=1,seed=0){ // burst, p in seconds
 for(let i=0;i<n;i++){const a=rnd(i+seed)*6.28,v=(250+rnd(i+50+seed)*620)*sp,px=x+Math.cos(a)*v*p,py=y+Math.sin(a)*v*p*.7-260*p*sp+900*p*p;const r=(5+rnd(i+9+seed)*15)*cl(1.5-p);E(c,px,py,r*.8,r,'#a9defa','#4f8fbd',3)}}
function sfx(c,txt,x,y,sz,rot,p,col='#ffe14a'){const s=p<.12?lerp(.3,1.25,p/.12):p<.2?lerp(1.25,1,(p-.12)/.08):1;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.font=`800 ${sz}px Kx`;c.textAlign='center';c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=sz*.24;c.strokeText(txt,0,0);if(col!='#fff'){c.strokeStyle='#fff';c.lineWidth=sz*.1;c.strokeText(txt,0,0)}c.fillStyle=col;c.fillText(txt,0,0);c.restore()}
function sub(c,who,txt,col,dy=0){c.save();c.translate(0,dy);c.textAlign='center';c.lineJoin='round';c.font='600 42px Kx';c.strokeStyle='#000';c.lineWidth=10;c.strokeText(who,540,1452);c.fillStyle=col;c.fillText(who,540,1452);
 c.font='700 74px Kx';c.lineWidth=16;c.strokeText(txt,540,1540);c.fillStyle='#fff';c.fillText(txt,540,1540);c.restore()}
function tag(c,txt,x,y,p,col){const a=out(p*4);c.save();c.globalAlpha=a;c.translate(x-(1-a)*60,y);c.font='700 58px Kx';const w=c.measureText(txt).width+60;R(c,0,-62,w,88,col,'#fff',6,14);c.fillStyle='#fff';c.fillText(txt,30,2);c.restore()}
function lines(c,x,y,t,col='rgba(255,255,255,.8)',r0=420){c.save();c.fillStyle=col;for(let i=0;i<46;i++){const a=i/46*6.283+rnd(i+Math.floor(t*12)*7)*.1,w=.006+rnd(i+3)*.018,r=r0+rnd(i+Math.floor(t*12)*13)*220;c.beginPath();c.moveTo(x+Math.cos(a)*r,y+Math.sin(a)*r);c.lineTo(x+Math.cos(a-w)*1800,y+Math.sin(a-w)*1800);c.lineTo(x+Math.cos(a+w)*1800,y+Math.sin(a+w)*1800);c.fill()}c.restore()}
function heart(c,x,y,s,col,a=1){c.save();c.globalAlpha=a;c.translate(x,y);c.scale(s,s);P(c,'M0 30 C-60 -10 -34 -46 0 -18 C34 -46 60 -10 0 30Z',col,INK,5);c.restore()}
