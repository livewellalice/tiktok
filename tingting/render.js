// node render.js out.mp4            full silent render
// node render.js --sheet dir t1 t2  preview frames
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const b=await chromium.launch(),pg=await b.newPage();pg.on('pageerror',e=>{console.error(e);process.exit(1)});
const f=fs.readFileSync(path.join(__dirname,'../fonts/Kanit-Bold.ttf')).toString('base64');
await pg.setContent(`<style>@font-face{font-family:Kx;src:url(data:font/ttf;base64,${f});font-weight:100 900}</style><canvas id=c width=1080 height=1920></canvas>`);
for(const s of['rig.js','scenes.js'])await pg.addScriptTag({path:path.join(__dirname,s)});
await pg.evaluate(async()=>{await document.fonts.load('700 40px Kx','กa');window.cx=document.getElementById('c').getContext('2d')});
const shot=async t=>Buffer.from(await pg.evaluate(t=>{draw(cx,t);return document.getElementById('c').toDataURL('image/jpeg',.94).split(',')[1]},t),'base64');
if(process.argv[2]=='--sheet'){const d=process.argv[3];for(const t of process.argv.slice(4))fs.writeFileSync(path.join(d,`f${(+t).toFixed(2).padStart(5,'0')}.jpg`),await shot(+t))}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r','24','-i','-','-c:v','libx264','-crf','18','-preset','medium','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',process.argv[2]],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<1062;i++){if(!ff.stdin.write(await shot((i+.01)/24)))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close()})();
