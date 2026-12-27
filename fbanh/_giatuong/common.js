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

let CAPC='#ffd35c',CAPS={f:'800 60px Inter',st:'rgba(4,7,18,.92)',lw:16,on:'#fff',off:'rgba(205,215,240,.62)',y:1520};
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
function cap(c,t){const l=L.find((q,i)=>t>=q.s-.05&&t<Math.min(q.e+.35,L[i+1]?L[i+1].s-.05:1e9));if(!l)return;const ws=l.cap.split(' ');c.font=CAPS.f;c.textAlign='left';const sp=c.measureText(' ').width,rows=[[]];let w=0;
 // balance
 const tw=c.measureText(l.cap).width,n=Math.ceil(tw/880),mx=n>1?Math.min(900,tw/n+110):900;ws.forEach((x,i)=>{const m=c.measureText(x).width;if(w+m>mx&&w){rows.push([]);w=0}rows[rows.length-1].push([x,m,i]);w+=m+sp});
 const y0=CAPS.y-(rows.length-1)*0;const a=eo((t-l.s+.05)/.16);c.save();c.globalAlpha=a;rows.forEach((r,j)=>{let x=540-(r.reduce((s,q)=>s+q[1]+sp,-sp))/2;const y=y0+j*80+(1-a)*20;r.forEach(([s,m,i])=>{const on=t>=l.s+l.w[i]-.04;c.lineJoin='round';if(CAPS.lw){c.lineWidth=CAPS.lw;c.strokeStyle=CAPS.st;c.strokeText(s,x,y)}c.fillStyle=on?(i==ws.length-1||t<l.s+(l.w[i+1]??99)?CAPC:CAPS.on):CAPS.off;c.fillText(s,x,y);x+=m+sp})});c.restore()}

// ---------- NGƯỜI NHÌN THẲNG: o={skin,hair,top,bot,skirt,long,bun,cap,glass,al,ar(góc vai),bl,br(góc khuỷu),walk,mood,sweat,tear,crown,back,look}
function ppl(c,x,y,s,o,t){at(c,x,y,s,o.r||0,()=>{const ph=(o.ph||0)+t*(o.walk||0),wk=o.walk?1:0,b=wk?-Math.abs(Math.sin(ph))*14:Math.sin(t*2.2+(o.ph||0))*2.5;if(!o.nosh){c.fillStyle='rgba(20,14,30,.22)';c.beginPath();c.ellipse(0,4,86,15,0,0,7);c.fill();}
 if(!o.noleg)[-1,1].forEach(k=>{const l=wk?Math.max(0,Math.sin(ph)*k)*34:0;box(c,k*26-17,-190,34,184-l,15,o.skirt?o.skin:o.bot);box(c,k*28-24+(k<0?-4:0),-22-l,52,26,12,o.shoe||'#4a3038')});
 c.translate(0,b);const hy=-478;
 if(o.long&&!o.back){c.fillStyle=o.hair;c.beginPath();c.moveTo(-66,hy-10);c.bezierCurveTo(-96,hy+70,-84+Math.sin(t*2.6+(o.walk?t*3:0))*8,hy+140,-70,hy+176);c.lineTo(70,hy+176);c.bezierCurveTo(84+Math.sin(t*2.6)*8,hy+140,96,hy+70,66,hy-10);c.fill()}
 const arm=(k,a,e)=>{c.save();c.translate(k*56,-384);c.rotate(-k*(a??.18));box(c,-18,-10,36,108,18,o.top2||o.top);c.translate(0,92);c.rotate(-k*(e??.12));box(c,-14,-8,28,92,14,o.sleeve?o.top2||o.top:o.skin);circ(c,0,88,18,o.skin);if(k>0&&o.hold)o.hold(c);if(k<0&&o.holdl)o.holdl(c);c.restore()};
 if(o.armback){arm(-1,o.al,o.bl);arm(1,o.ar,o.br)}
 c.fillStyle=o.top;c.beginPath();c.moveTo(-64,-382);c.quadraticCurveTo(-60,-410,-24,-414);c.lineTo(24,-414);c.quadraticCurveTo(60,-410,64,-382);c.lineTo(54,-230);if(o.skirt){const w=Math.sin(t*3+(wk?ph:0))*8;c.lineTo(108+w,-108);c.quadraticCurveTo(0,-84,-108+w,-108)}else c.lineTo(58,-168),c.lineTo(-58,-168);c.lineTo(-54,-230);c.closePath();c.fill();
 if(o.dots){c.save();c.clip();c.fillStyle=o.dots;for(let i=0;i<9;i++)for(let j=0;j<11;j++)circ(c,-110+i*28+(j%2)*14,-404+j*29,5,o.dots);c.restore()}
 if(!o.skirt){c.fillStyle=o.bot;c.fillRect(-58,-186,116,22)}
 c.fillStyle=o.skin;c.fillRect(-16,-432,32,30);c.beginPath();c.arc(0,-408,24,0,Math.PI);c.fill();
 if(o.body)o.body(c);
 if(!o.armback){arm(-1,o.al,o.bl);arm(1,o.ar,o.br)}
 c.save();c.translate(0,hy);c.rotate((o.tilt||0)+Math.sin(t*1.7+(o.ph||0))*.02);
 [-60,60].forEach(e=>circ(c,e,6,13,o.skin));c.beginPath();c.ellipse(0,0,60,64,0,0,7);c.fillStyle=o.skin;c.fill();
 if(o.back){c.fillStyle=o.hair;c.beginPath();c.ellipse(0,-8,66,68,0,0,7);c.fill();if(o.long)box(c,-64,-10,128,180,40,o.hair)}else{
 const lx=(o.look||0)*8,bk=(t+(o.ph||0)*.7)%3.4<.12,m=o.mood||'smile';c.strokeStyle='#3a2028';c.lineCap='round';c.lineWidth=5;
 [-23,23].forEach(e=>{c.beginPath();if(bk||m=='laugh'){c.arc(e+lx,8,9,Math.PI*1.1,Math.PI*1.9);c.stroke()}else{c.fillStyle='#3a2028';c.ellipse(e+lx,4,m=='shock'?9:7,m=='shock'?12:9.5,0,0,7);c.fill();circ(c,e+lx+2.5,0,2.6,'#fff')}c.beginPath();const q=m=='sad'?5:m=='evil'?-5:m=='shock'?2:0,yb=m=='shock'?-25:-19;c.moveTo(e+lx-11,yb+(e<0?q:-q));c.lineTo(e+lx+11,yb+(e<0?-q:q));c.stroke()});
 c.fillStyle='rgba(255,100,110,.3)';[-38,38].forEach(e=>{c.beginPath();c.ellipse(e+lx*.6,24,11,7,0,0,7);c.fill()});
 c.beginPath();if(m=='laugh'||m=='sing'){c.fillStyle='#8a2438';if(m=='sing')c.ellipse(lx,34,11,13+Math.sin(t*9)*4,0,0,7);else{c.arc(lx,26,17,0,Math.PI);c.closePath()}c.fill()}else if(m=='shock'){c.fillStyle='#8a2438';c.ellipse(lx,36,9,12,0,0,7);c.fill()}else if(m=='sad'){c.arc(lx,44,13,Math.PI*1.15,Math.PI*1.85);c.stroke()}else if(m=='evil'){c.arc(lx,18,24,Math.PI*.12,Math.PI*.88);c.stroke()}else{c.arc(lx,24,14,Math.PI*.15,Math.PI*.85);c.stroke()}
 const GA=c.globalAlpha;if(o.tear)[-24,24].forEach((e,i)=>{const p=(t*.6+i*.5)%1;c.globalAlpha=GA*(1-p);c.fillStyle='#7cc8f0';c.beginPath();c.ellipse(e+lx,18+p*44,5,8,0,0,7);c.fill()});c.globalAlpha=GA;
 if(o.glass){c.strokeStyle='#3a2a3a';c.lineWidth=4;[-23,23].forEach(e=>{c.beginPath();c.arc(e+lx,5,17,0,7);c.stroke()});c.beginPath();c.moveTo(-6+lx,4);c.lineTo(6+lx,4);c.stroke()}
 c.fillStyle=o.hair;c.beginPath();if(o.long||o.bun){c.moveTo(-66,20);c.bezierCurveTo(-80,-84,80,-84,66,20);c.bezierCurveTo(54,-20,30,-38,4,-42);c.bezierCurveTo(-24,-38,-50,-20,-66,20)}else{c.moveTo(-64,2);c.bezierCurveTo(-82,-88,78,-94,64,2);c.lineTo(54,-22);c.quadraticCurveTo(30,-30,18,-44);c.quadraticCurveTo(-10,-22,-52,-24)}c.fill();if(o.bun)circ(c,0,-76,28,o.hair);
 if(o.sweat)[-1,1].forEach((k,i)=>{const p=(t*.9+i*.5)%1;c.globalAlpha=GA*(1-p);c.fillStyle='#6fd0ff';c.beginPath();c.ellipse(k*56,-30+p*60,7,11,0,0,7);c.fill()});c.globalAlpha=GA}
 if(o.crown){poly(c,[[-44,-54],[-52,-104],[-22,-80],[0,-114],[22,-80],[52,-104],[44,-54]],'#ffcf3a');circ(c,0,-72,7,'#e0405a')}
 if(o.hat){box(c,-88,-52,176,16,8,o.hat);box(c,-52,-112,104,66,14,o.hat)}
 if(o.ribbon){c.fillStyle=o.ribbon;at(c,44,-50,1,.5,()=>{poly(c,[[0,0],[-26,-16],[-26,16]],o.ribbon);poly(c,[[0,0],[26,-16],[26,16]],o.ribbon);circ(c,0,0,7,'#fff')})}
 c.restore()})}
