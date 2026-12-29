// node nshot.js full EP k0 k1 OUT | node nshot.js k EP [t...]  (thay shot.py, khong can Chrome)
const fs=require('fs'),vm=require('vm'),{spawn}=require('child_process');
const {createCanvas,Path2D,GlobalFonts,loadImage}=require('/home/claude/nd/node_modules/@napi-rs/canvas');
GlobalFonts.registerFromPath('/root/.fonts/Montserrat-900.ttf','Montserrat');GlobalFonts.registerFromPath('/root/.fonts/Montserrat-700.ttf','Montserrat');
process.chdir('/home/claude/phim');const [mode,ep]=process.argv.slice(2,4);
const m=JSON.parse(fs.readFileSync(`meta${ep}.json`));
const cv=createCanvas(1080,1920);
const ctx={document:{getElementById:()=>cv,fonts:{load:async()=>{}}},Path2D,console,Math,JSON,Object,Array,String,Number,Date,Map,Set};ctx.globalThis=ctx;ctx.window=ctx;vm.createContext(ctx);
for(const f of['nv','lib','lib2','pin','pin2','phim','ep'+ep])vm.runInContext(fs.readFileSync(f+'.js','utf8'),ctx,{filename:f+'.js'});
ctx.__m=m;vm.runInContext('M=__m;L=M.lines;N=L.length',ctx);
const x=cv.getContext('2d');
function fr(t){ctx.__t=t;vm.runInContext('draw(__t)',ctx);x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=.95;x.font='700 34px Montserrat';x.textAlign='center';x.textBaseline='middle';x.lineWidth=6;x.lineJoin='round';x.strokeStyle='rgba(0,0,0,.55)';x.strokeText('thaibinh.shop',540,184);x.fillStyle='#ffd54a';x.fillText('thaibinh.shop',540,184);x.restore();return cv.toBuffer('image/jpeg',92)}
(async()=>{
if(mode=='full'){const k0=+process.argv[4],k1=+process.argv[5],o=process.argv[6];
 const ff=spawn('ffmpeg',`-y -v error -f mjpeg -framerate 30 -i - -vf format=yuv420p -c:v libx264 -crf 24 -maxrate 1500k -bufsize 3000k -preset veryfast -threads 1 ${o}.tmp.mp4`.split(' '),{stdio:['pipe','inherit','inherit']});
 for(let k=k0;k<k1;k++){if(!ff.stdin.write(fr(k/30)))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',c=>{if(c)process.exit(1);r()}));fs.renameSync(o+'.tmp.mp4',o+'.mp4')}
else{const l=m.lines;let ts=l.map((q,i)=>[i,q.a+(q.b-q.a)*.8]);l.slice(0,-1).forEach((q,i)=>{const y=l[i+1];if(y.a-q.b>.85)ts.push([i,q.b+Math.min(1.2,y.a-q.b-.2)])});ts.push([l.length-1,m.T-.3]);
 if(process.argv.length>4)ts=process.argv.slice(4).map(v=>[0,+v]);
 const ims=[];for(const[,t]of ts)ims.push(await loadImage(fr(t)));
 for(let q=0;q<ims.length;q+=10){const S=createCanvas(1800,1280),s=S.getContext('2d');ims.slice(q,q+10).forEach((im,j)=>s.drawImage(im,j%5*360,Math.floor(j/5)*640,360,640));fs.writeFileSync(`w/s${q/10}.jpg`,S.toBuffer('image/jpeg',85))}
 console.log(JSON.stringify(ts.map(([i,t])=>[i,+t.toFixed(1)])))}
})();
