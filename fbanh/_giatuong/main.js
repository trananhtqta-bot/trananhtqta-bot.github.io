
window.META={T,EV,CUT,MUSIC,RAIN};
window.draw=t=>{window.tt=t;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.textBaseline='alphabetic';g.fillStyle='#000';g.fillRect(0,0,W,H);
 let s=0;while(s<CUT.length-2&&t>=CUT[s+1])s++;const u=t-CUT[s],d=CUT[s+1]-CUT[s];g.save();SC[s](g,t,u,d);g.restore();g.globalAlpha=1;
 g.fillStyle=lg(g,0,1360,0,1920,[0,`rgba(${SHD},0)`],[.3,`rgba(${SHD},.55)`],[1,`rgba(${SHD},.8)`]);g.fillRect(0,1360,W,560);
 g.fillStyle=rg(g,540,900,1250,[0,'rgba(0,0,0,0)'],[.6,'rgba(0,0,0,.03)'],[1,`rgba(0,0,0,${VIG})`]);g.fillRect(0,0,W,H);
 if(window.OVER)OVER(g,t);cap(g,t);g.globalCompositeOperation='overlay';g.drawImage(grain[(t*15|0)%4],0,0,W,H);g.globalCompositeOperation='source-over';
 if(s>0&&u<.1&&FADE){g.fillStyle=`rgba(${FADE},${1-u/.1})`;g.fillRect(0,0,W,H)}
 if(t>T-.35){g.fillStyle=`rgba(0,0,0,${es((t-T+.35)/.33)})`;g.fillRect(0,0,W,H)}};
