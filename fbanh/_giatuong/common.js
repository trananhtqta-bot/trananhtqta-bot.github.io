const W=1080,H=1920,cv=document.getElementById('c'),g=cv.getContext('2d');
const TL=__TL__;const L=TL.L,T=TL.T;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lp=(a,b,t)=>a+(b-a)*t,es=t=>{t=cl(t);return t*t*(3-2*t)},eo=t=>1-Math.pow(1-cl(t),3);
const back=t=>{t=cl(t);const c=1.5;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
const rnd=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
const mk=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
function lg(c,x0,y0,x1,y1,...s){const q=c.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,k])=>q.addColorStop(o,k));return q}
function rg(c,x,y,r,...s){const q=c.createRadialGradient(x,y,0,x,y,r);s.forEach(([o,k])=>q.addColorStop(o,k));return q}
function rr(c,x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,r)}
function glow(c,x,y,r,col,a){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=a;c.fillStyle=rg(c,x,y,r,[0,col],[1,'rgba(0,0,0,0)']);c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
const grain=[0,1,2,3].map(k=>mk(540,960,(c,w,h)=>{const d=c.createImageData(w,h);for(let i=0;i<w*h;i++){const v=Math.random()*255;d.data[4*i]=d.data[4*i+1]=d.data[4*i+2]=v;d.data[4*i+3]=16}c.putImageData(d,0,0)}));
function rain(c,x,y,w,h,t,n,len,a,sp=1){c.save();c.beginPath();c.rect(x,y,w,h);c.clip();c.strokeStyle='#bcd6ff';for(let i=0;i<n;i++){const z=.5+rnd(i)*.8,v=(1500+900*z)*sp;const yy=((rnd(i+500)*h*1.3+t*v)%(h+len*2))-len+y;const xx=x+rnd(i+900)*w*1.1-(yy-y)*.06;c.globalAlpha=a*z*.6;c.lineWidth=1.3*z;c.beginPath();c.moveTo(xx,yy);c.lineTo(xx-len*.06*z,yy+len*z);c.stroke()}c.restore()}
function cloud(c,x,y,s,a){c.save();c.globalAlpha=a;for(let i=0;i<9;i++){const X=x+(rnd(i+x|0)-.5)*420*s,Y=y+(rnd(i+40)-.5)*70*s,R=(90+rnd(i+80)*110)*s;c.fillStyle=rg(c,X,Y,R,[0,'rgba(86,108,150,.55)'],[1,'rgba(86,108,150,0)']);c.fillRect(X-R,Y-R,2*R,2*R)}c.restore()}

let CAPC='#ffd35c';
function poly(c,p,f){c.beginPath();p.forEach(q=>c.lineTo(...q));c.closePath();c.fillStyle=f;c.fill()}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=f;c.fill()}
function box(c,x,y,w,h,r,f){rr(c,x,y,w,h,r);c.fillStyle=f;c.fill()}
function txt(c,s,x,y,f,k,o,lw=16,al='center'){c.font=f;c.textAlign=al;if(o){c.lineJoin='round';c.lineWidth=lw;c.strokeStyle=o;c.strokeText(s,x,y)}c.fillStyle=k;c.fillText(s,x,y)}
function at(c,x,y,s,r,f){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore()}
function title(c,t,a,b,k,end=3.2){const al=1-es((t-end)/.3);if(al<=0)return;c.save();c.globalAlpha=al;const p=lp(1.08,1,eo((t+.1)/.4));at(c,540,330,p,0,()=>{let f=128;c.font=f+'px Anton';while(c.measureText(a).width>900)c.font=(f-=6)+'px Anton';txt(c,a,0,0,c.font,'#fff','rgba(10,8,20,.92)',26);f=176;c.font=f+'px Anton';while(c.measureText(b).width>920)c.font=(f-=6)+'px Anton';txt(c,b,0,204,c.font,k,'rgba(10,8,20,.92)',26)});c.restore()}
function choice(c,t,t0,a,b,ca='#e8385a',cb='#2f6df0',y=1230){const q=t-t0;c.font='900 64px Inter';const wa=c.measureText(a).width+130,wb=c.measureText(b).width+130,g=40,x0=540-(wa+wb+g)/2;[[a,x0+wa/2,wa,ca,0],[b,x0+wa+g+wb/2,wb,cb,.25]].forEach(([s,x,w,k,d],i)=>{if(q<d)return;const e=back((q-d)/.3)*(1+.025*Math.sin(t*5+i*3));at(c,x,y,e,0,()=>{c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=30;box(c,-w/2,-70,w,140,70,k);c.shadowBlur=0;c.strokeStyle='rgba(255,255,255,.85)';c.lineWidth=6;c.stroke();txt(c,s,0,24,'900 64px Inter','#fff')})});if(q>1.3){c.globalAlpha=es((q-1.3)/.3);txt(c,'Bình luận cho mình biết nhé',540,y+145,'800 44px Inter','#fff','rgba(10,8,20,.85)',12);c.globalAlpha=1}}
function sticker(c,t,t0,s,x,y,r,f,k,dur=1){const e=t-t0;if(e<0||e>dur+.3)return;c.save();c.globalAlpha=1-es((e-dur)/.3);at(c,x,y,back(e/.15),r,()=>txt(c,s,0,0,f+'px Anton',k,'#14102a',24));c.restore()}
const Lend=()=>L[L.length-1];
function doorPanel(c,x,y,w,h,hx,ang){c.fillStyle=lg(c,x,y,x+w,y,[0,'#4a2f2a'],[.5,'#5d3a30'],[1,'#38211f']);c.fillRect(x,y,w,h);for(let i=0;i<26;i++){c.fillStyle=`rgba(20,8,8,${.05+.09*rnd(i)})`;c.fillRect(x+rnd(i+9)*w,y,1+rnd(i+2)*w*.012,h)}
 const p=(a,b,q,r)=>{const X=x+a*w,Y=y+b*h,A=q*w,B=r*h;c.fillStyle='rgba(15,6,8,.35)';c.fillRect(X,Y,A,B);c.fillStyle='rgba(255,190,150,.09)';c.fillRect(X+w*.025,Y+w*.025,A-w*.05,B-w*.05);c.strokeStyle='rgba(12,4,6,.6)';c.lineWidth=w*.012;c.strokeRect(X,Y,A,B);c.strokeStyle='rgba(255,200,160,.14)';c.strokeRect(X+w*.025,Y+w*.025,A-w*.05,B-w*.05)};
 p(.12,.06,.33,.36);p(.55,.06,.33,.36);p(.12,.55,.33,.38);p(.55,.55,.33,.38);
 c.fillStyle='#0c0608';c.beginPath();c.arc(x+w/2,y+h*.27,w*.022,0,7);c.fill();c.strokeStyle='#c9a35d';c.lineWidth=w*.008;c.stroke();
 c.save();c.translate(x+w*.9,y+h*.5);c.fillStyle='#8d6c33';rr(c,-w*.035,-w*.1,w*.07,w*.24,w*.03);c.fill();c.fillStyle='#120a08';c.beginPath();c.arc(0,w*.09,w*.013,0,7);c.fill();c.rotate(-ang);c.fillStyle=lg(c,0,-w*.02,0,w*.03,[0,'#ffe2a0'],[1,'#96702f']);rr(c,-w*.19,-w*.022,w*.21,w*.046,w*.023);c.fill();c.restore()}
// ---------- CAPTION
function cap(c,t){const l=L.find((q,i)=>t>=q.s-.05&&t<Math.min(q.e+.35,L[i+1]?L[i+1].s-.05:1e9));if(!l)return;const ws=l.cap.split(' ');c.font='800 60px Inter';c.textAlign='left';const sp=c.measureText(' ').width,rows=[[]];let w=0;
 // balance
 const tw=c.measureText(l.cap).width,n=Math.ceil(tw/880),mx=n>1?Math.min(900,tw/n+110):900;ws.forEach((x,i)=>{const m=c.measureText(x).width;if(w+m>mx&&w){rows.push([]);w=0}rows[rows.length-1].push([x,m,i]);w+=m+sp});
 const y0=1520-(rows.length-1)*0;const a=eo((t-l.s+.05)/.16);c.save();c.globalAlpha=a;rows.forEach((r,j)=>{let x=540-(r.reduce((s,q)=>s+q[1]+sp,-sp))/2;const y=y0+j*80+(1-a)*20;r.forEach(([s,m,i])=>{const on=t>=l.s+l.w[i]-.04;c.lineJoin='round';c.lineWidth=16;c.strokeStyle='rgba(4,7,18,.92)';c.strokeText(s,x,y);c.fillStyle=on?(i==ws.length-1||t<l.s+(l.w[i+1]??99)?CAPC:'#fff'):'rgba(205,215,240,.62)';c.fillText(s,x,y);x+=m+sp})});c.restore()}
