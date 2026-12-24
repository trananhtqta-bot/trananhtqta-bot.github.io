import pymunk,math,random,numpy as np
FPS=30;DT=1/240
def ang(b):return round(b.angle,3)
def r1(x):return round(float(x),1)
# ---------------- RACE on a randomly assembled track
def race(seed,T=48):
    r=random.Random(seed);S=pymunk.Space();S.gravity=(0,1500);S.iterations=20;st=[];mov=[];RB=46
    def seg(x1,y1,x2,y2,w=14,e=.25,f=.6):
        s=pymunk.Segment(S.static_body,(x1,y1),(x2,y2),w);s.elasticity=e;s.friction=f;S.add(s);st.append(['bar',r1(x1),r1(y1),r1(x2),r1(y2),w])
    def peg(x,y,rad=20,e=.5,k='peg'):
        s=pymunk.Circle(S.static_body,rad,(x,y));s.elasticity=e;s.friction=.4;S.add(s);st.append([k,r1(x),r1(y),rad])
    def rot(x,y,L,n,spd,w=13,osc=0,ph=0):
        b=pymunk.Body(body_type=pymunk.Body.KINEMATIC);b.position=(x,y);b.angle=ph if not osc else 0;S.add(b)
        for i in range(n):
            a=math.pi*i/n;s=pymunk.Segment(b,(-L*math.cos(a),-L*math.sin(a)),(L*math.cos(a),L*math.sin(a)),w);s.elasticity=.3;s.friction=.5;S.add(s)
        mov.append((b,dict(x=x,y=y,L=L,n=n,w=w,spd=spd,osc=osc,ph=ph)))
    X=lambda x,m:1080-x if m else x
    def zig(y,m):
        for k in range(2):
            q=m^(k%2);seg(X(40,q),y+90+k*300,X(800,q),y+225+k*300)
            if r.random()<.5:peg(X(420,q),y+90+k*300+60,13,.3)
        return 640
    def pegs(y,m):
        n=r.choice((4,5))
        for j in range(n):
            yy=y+110+j*185
            if j%2:
                for i in range(4):peg(277+i*175,yy)
                seg(30,yy-50,100,yy,12,.4);seg(1050,yy-50,980,yy,12,.4)
            else:
                for i in range(5):peg(190+i*175,yy)
        return 110+n*185
    def spin(y,m):
        s=-1 if m else 1;rot(285,y+230,140,2,2.1*s);rot(795,y+230,140,2,-2.1*s);rot(540,y+600,150,2,1.7*s);peg(44,y+600,60,.9,'bump');peg(1036,y+600,60,.9,'bump');return 830
    def fun(y,m):
        seg(40,y+90,455,y+380);seg(1040,y+90,625,y+380);rot(540,y+555,r.choice((115,145)),r.choice((2,3)),1.4*(-1 if m else 1));return 780
    def stair(y,m):
        for k in range(5):seg(X(40+k*165,m),y+90+k*90,X(205+k*165,m),y+105+k*90,14,.45)
        return 640
    def bump(y,m):
        for x,yy in((270,200),(540,90),(810,200),(200,480),(427,460),(653,460),(880,480)):peg(x,y+yy,46,1.0,'bump')
        return 640
    def plank(y,m):
        for k in range(2):rot(X(360,m^(k%2)),y+150+k*280,190,1,0,14,.42,1.5*k)
        return 600
    def gates(y,m):
        for k in range(3):
            c=(330,750,540)[k] if not m else (750,330,540)[k];yy=y+100+k*230
            seg(40,yy,c-105,yy+max(30,(c-145)*.17));seg(1040,yy,c+105,yy+max(30,(935-c)*.17))
        return 740
    st0=pymunk.Segment(S.static_body,(40,440),(1040,440),12);st0.friction=.8;S.add(st0)
    seg(40,560,390,640);seg(1040,560,690,640)
    y=700;sec=[];M=[zig,pegs,spin,fun,stair,bump,plank,gates];r.shuffle(M)
    for f in M[:6]:
        h=f(y,r.random()<.5);sec.append(int(y));y+=h+90
    FIN=y+330;FL=FIN+360
    for x in(20,1060):
        s=pymunk.Segment(S.static_body,(x,-900),(x,FL+300),24);s.elasticity=.4;s.friction=.2;S.add(s)
    fl=pymunk.Segment(S.static_body,(0,FL),(1080,FL),20);fl.elasticity=.2;fl.friction=.9;S.add(fl)
    B=[]
    for i,x in enumerate((180,360,540,720,900)):
        b=pymunk.Body(1,pymunk.moment_for_circle(1,0,RB));b.position=(x+r.uniform(-25,25),382);s=pymunk.Circle(b,RB);s.elasticity=.42;s.friction=.55;S.add(b,s);s.i=i;B.append(b)
    ev=[];now=[0];lt={}
    def ps(a,s,d):
        if a.is_first_contact and a.total_impulse.length>90:
            for q in a.shapes:
                if hasattr(q,'i'):
                    if now[0]-lt.get(q.i,-1)>.07:lt[q.i]=now[0];ev.append([round(now[0],3),q.i,int(a.total_impulse.length),int(q.body.position.x),int(q.body.position.y)])
                    break
    S.on_collision(post_solve=ps);S.remove(st0);F=[];fin={}
    for k in range(int(T/DT)):
        t=k*DT;now[0]=t
        for b,m in mov:
            b.angular_velocity=(m['osc']*math.sin(1.6*(t+DT)+m['ph'])-b.angle)/DT if m['osc'] else m['spd']
        if k%8==0:F.append([[r1(b.position.x),r1(b.position.y),ang(b)]for b in B]+[[ang(b)for b,_ in mov]])
        for i,b in enumerate(B):
            if i not in fin and b.position.y>FIN:fin[i]=k//8
        S.step(DT)
        if k%8==0 and k>0:
            if not fin and t>33:return None
            if k%480==0 and t>7 and not fin and max(b.position.y for b in B)-max(F[-150][i][1]for i in range(5))<120:return None
            if fin and k//8>min(fin.values())+300:break
    if not fin:return None
    return dict(F=F,fin=fin,st=st,mov=[m for _,m in mov],sec=sec,FIN=FIN,FL=FL,ev=ev)
# ---------------- ring helpers: hand-made circle physics
CX,CY=540,880
def elim(seed,n=8,RR=440,rb=48):
    r=random.Random(seed);S=pymunk.Space();S.gravity=(0,900);S.iterations=15
    gap=r.uniform(.46,.54);w0=r.choice((-1,1))*r.uniform(.55,.8);ring=pymunk.Body(body_type=pymunk.Body.KINEMATIC);ring.position=(CX,CY);S.add(ring);ring.angle=r.uniform(0,6);ring.angular_velocity=w0
    N=72;P=[gap/2+(2*math.pi-gap)*i/N for i in range(N+1)]
    for a,b in zip(P,P[1:]):
        s=pymunk.Segment(ring,(RR*math.cos(a),RR*math.sin(a)),(RR*math.cos(b),RR*math.sin(b)),14);s.elasticity=1;s.friction=.3;S.add(s)
    B=[]
    for i in range(n):
        b=pymunk.Body(1,pymunk.moment_for_circle(1,0,rb));a=2*math.pi*i/n;b.position=(CX+230*math.cos(a),CY+230*math.sin(a));b.velocity=(r.uniform(-500,500),r.uniform(-500,200));b.angular_velocity=r.uniform(-3,3);s=pymunk.Circle(b,rb);s.elasticity=.98;s.friction=.3;S.add(b,s);s.i=i;B.append(b)
    ev=[];now=[0];lt={}
    def ps(a,s,d):
        if a.is_first_contact:
            for q in a.shapes:
                if hasattr(q,'i') and now[0]-lt.get(q.i,-1)>.09:lt[q.i]=now[0];ev.append([round(now[0],3),q.i,int(a.total_impulse.length),int(q.body.position.x),0]);break
    S.on_collision(post_solve=ps);F=[];out=[];done=None
    for k in range(int(48/DT)):
        t=k*DT;now[0]=t
        if k%8==0:F.append([[r1(b.position.x),r1(b.position.y),ang(b)]for b in B]+[[ang(ring)]])
        ins=[b for i,b in enumerate(B) if i not in [o[0]for o in out]]
        for i,b in enumerate(B):
            if i in[o[0]for o in out]:continue
            d=math.hypot(b.position.x-CX,b.position.y-CY)
            if d>RR+rb*.9:out.append([i,k//8]);continue
            v=b.velocity.length
            if v>900:b.velocity=b.velocity*(900/v)
            elif v<330 and k%60==0:b.velocity=(b.velocity.x+r.uniform(-160,160),b.velocity.y-240)
        if len(out)>=n-1 and done is None:done=k
        if done is not None and k==done:
            a,b=-gap/2,gap/2;s=pymunk.Segment(ring,(RR*math.cos(a),RR*math.sin(a)),(RR*math.cos(b),RR*math.sin(b)),14);s.elasticity=1;S.add(s)
        if done is not None and t>done*DT+9:break
        S.step(DT)
    if done is None or len(out)>=n:return None
    return dict(F=F,out=out,gap=gap,RR=RR,rb=rb,ev=ev,win=[i for i in range(n) if i not in[o[0]for o in out]][0],end=done//8)
def esc(seed,rb=36,n=6):
    r=random.Random(seed);R=[124+62*i for i in range(n)];gap=[max(.62,2*math.asin(min(.95,(rb+17)/q))*1.12) for q in R]
    a=[r.uniform(0,6.28)for _ in R];w=[r.choice((-1,1))*r.uniform(.7,1.5) for _ in R];x,y=0.,0.;an=r.uniform(0,6.28);vx,vy=420*math.cos(an),420*math.sin(an);g=700;rot=0;om=2;F=[];ev=[];brk=[];cur=0;h=1/600;k=0;t=0;ex=None
    while t<44:
        if k%20==0:F.append([[r1(CX+x),r1(CY+y),round(rot,3)],[round(q,3)for q in a]])
        vy+=g*h;x+=vx*h;y+=vy*h;rot+=om*h
        for i in range(n):a[i]+=w[i]*h
        d=math.hypot(x,y)
        if cur<n:
            if d>R[cur]-9-rb:
                th=(math.atan2(y,x)-a[cur]+math.pi)%(2*math.pi)-math.pi
                if abs(th)<gap[cur]/2-(rb*.55)/R[cur]:
                    if d>R[cur]+4:brk.append([cur,len(F)]);cur+=1
                else:
                    nx,ny=x/d,y/d;vn=vx*nx+vy*ny
                    if vn>0:
                        vx-=2*vn*nx;vy-=2*vn*ny;sp=math.hypot(vx,vy);tg=min(640,max(sp,360));z=r.uniform(-.12,.12);vx,vy=((vx*math.cos(z)-vy*math.sin(z))*tg/sp,(vx*math.sin(z)+vy*math.cos(z))*tg/sp);om=-om*.6+r.uniform(-2,2)
                        if not ev or t-ev[-1][0]>.06:ev.append([round(t,3),cur,int(vn),int(CX+x),0])
                    x,y=nx*(R[cur]-9-rb),ny*(R[cur]-9-rb)
        else:
            if ex is None:ex=t
            if y>400 and vy>0:y=400;vy=-vy*.62 if vy>60 else 0;vx*=.8;om=vx/rb;ev.append([round(t,3),5,200,int(CX+x),0]) if vy<-80 else None
            if abs(x)>470:x=math.copysign(470,x);vx=-vx*.6
            if t>ex+9:break
        t+=h;k+=1
    if ex is None:return None
    return dict(F=F,R=R,gap=gap,brk=brk,ev=ev,rb=rb,end=int(ex*30))
def mul(seed,RR=440,rb=29,cap=175):
    r=random.Random(seed);S=pymunk.Space();S.gravity=(0,700);S.iterations=10;S.use_spatial_hash(60,400)
    N=80
    for i in range(N):
        a,b=2*math.pi*i/N,2*math.pi*(i+1)/N;s=pymunk.Segment(S.static_body,(CX+(RR+20)*math.cos(a),CY+(RR+20)*math.sin(a)),(CX+(RR+20)*math.cos(b),CY+(RR+20)*math.sin(b)),24);s.elasticity=.97;s.friction=.3;s.w=1;S.add(s)
    B=[];born=[];last=[];ev=[];now=[0.];q=[]
    def new(x,y,vx,vy):
        b=pymunk.Body(1,pymunk.moment_for_circle(1,0,rb));b.position=(x,y);b.velocity=(vx,vy);b.angular_velocity=r.uniform(-4,4);s=pymunk.Circle(b,rb);s.elasticity=.9;s.friction=.3;s.i=len(B);S.add(b,s);B.append(b);born.append(round(now[0],3));last.append(now[0])
    new(CX,CY-150,r.choice((-1,1))*330,0)
    cd=1.15
    def ps(a,s,d):
        if not a.is_first_contact:return
        p=[z for z in a.shapes if hasattr(z,'i')]
        if len(p)==1 and now[0]-last[p[0].i]>cd and len(B)+len(q)<cap:last[p[0].i]=now[0];q.append(p[0].i)
    S.on_collision(post_solve=ps);F=[];full=None
    for k in range(int(46/DT)):
        now[0]=k*DT
        if k%8==0:F.append([[r1(b.position.x),r1(b.position.y),ang(b)]for b in B])
        S.step(DT)
        while q:
            i=q.pop();b=B[i];dx,dy=CX-b.position.x,CY-b.position.y;d=math.hypot(dx,dy)or 1;new(b.position.x+dx/d*rb*1.6,b.position.y+dy/d*rb*1.6,dx/d*260+r.uniform(-120,120),dy/d*260+r.uniform(-120,120));ev.append([round(now[0],3),len(B),500,int(b.position.x),0])
        if len(B)<30:
            for b in B:
                v=b.velocity.length
                if v<420 and k%40==0:b.velocity=b.velocity*1.15+pymunk.Vec2d(r.uniform(-40,40),-60)
        if len(B)>=cap and full is None:full=k*DT
        if full is not None and k*DT>full+9:break
    if full is None:return None
    return dict(F=F,ev=ev,born=born,rb=rb,RR=RR,end=int(full*30),n=cap)
def grow(seed,RR=440):
    r=random.Random(seed);rb=40.;x,y=r.uniform(-120,120),-120.;vx,vy=r.choice((-1,1))*r.uniform(260,420),0.;g=900;h=1/960;t=0;k=0;F=[];ev=[];mk=[];rot=0;om=1.5;end=None;inc=r.uniform(8.2,10.5)
    while t<50:
        if k%32==0:F.append([[r1(CX+x),r1(CY+y),round(rot,3),r1(rb)]])
        if end is None:
            vy+=g*h;x+=vx*h;y+=vy*h;rot+=om*h;d=math.hypot(x,y)
            if d>RR-rb:
                nx,ny=x/d,y/d;vn=vx*nx+vy*ny
                if vn>0:
                    vx-=2*vn*nx;vy-=2*vn*ny;z=r.uniform(-.25,.25);sp=math.hypot(vx,vy);tg=max(480,min(sp,820));vx,vy=(vx*math.cos(z)-vy*math.sin(z))*tg/sp,(vx*math.sin(z)+vy*math.cos(z))*tg/sp;om=r.uniform(-2.5,2.5)*(1-rb/RR)
                    if not ev or t-ev[-1][0]>.045:ev.append([round(t,3),len(ev),int(vn),int(CX+x),0]);mk.append([r1(CX+x),r1(CY+y),r1(rb),len(F)]);rb+=inc
                m=max(0,RR-rb);x,y=nx*m,ny*m
            if rb>=RR-4:rb=RR;x=y=0;end=t
        else:
            rot*=.995
            if t>end+9:break
        t+=h;k+=1
    if end is None:return None
    return dict(F=F,ev=ev,mk=mk,RR=RR,end=int(end*30))
def pour(seed,rb):
    r=random.Random(seed);S=pymunk.Space();S.gravity=(0,1500);S.iterations=12;L,Rr,T0,B0=225,855,560,1320
    for a,b in(((L,T0),(L,B0)),((L,B0),(Rr,B0)),((Rr,B0),(Rr,T0))):
        s=pymunk.Segment(S.static_body,a,b,16);s.friction=.5;s.elasticity=.2;S.add(s)
    B=[];born=[];ev=[];now=[0.];F=[];gap=.60*(rb/40)**2*.55;nx=.2;full=None;lt=[-1]
    def ps(a,s,d):
        if a.is_first_contact and a.total_impulse.length>250 and now[0]-lt[0]>.045:lt[0]=now[0];ev.append([round(now[0],3),len(B),int(a.total_impulse.length),int(a.shapes[0].body.position.x if hasattr(a.shapes[0],'i') else 540),0])
    S.on_collision(post_solve=ps)
    for k in range(int(45/DT)):
        t=now[0]=k*DT
        if k%8==0:F.append([[r1(b.position.x),r1(b.position.y),ang(b)]for b in B])
        if full is None and t>=nx:
            nx+=gap;b=pymunk.Body(1,pymunk.moment_for_circle(1,0,rb));b.position=(540+190*math.sin(t*1.3)+r.uniform(-15,15),330);b.velocity=(r.uniform(-60,60),350);b.angular_velocity=r.uniform(-4,4);s=pymunk.Circle(b,rb);s.elasticity=.25;s.friction=.35;s.i=1;S.add(b,s);B.append(b);born.append(round(t,3))
            low=[b for b in B if b.position.y<T0+rb*.6 and abs(b.velocity.y)<60 and b.position.y>T0-60]
            if len(low)>=3 or any(b.position.x<L or b.position.x>Rr for b in B):full=t
        S.step(DT)
        if full is not None and t>full+10:break
    if full is None:return None
    n=sum(L<b.position.x<Rr for b in B)
    if n!=len(B):return None
    return dict(F=F,ev=ev,born=born,rb=rb,n=n,end=int(full*30),box=[L,T0,Rr,B0])
def plinko(seed,x0,rb=42):
    r=random.Random(seed);S=pymunk.Space();S.gravity=(0,520);S.iterations=15;peg=[];top=520
    for x in(20,1060):
        s=pymunk.Segment(S.static_body,(x,0),(x,1500),24);s.elasticity=.6;S.add(s)
    for j in range(6):
        for i in range(5 if j%2==0 else 4):
            p=(140+i*200,top+j*128) if j%2==0 else (240+i*200,top+j*128);peg.append(p);s=pymunk.Circle(S.static_body,17,p);s.elasticity=.72;s.friction=.3;S.add(s)
    for i in range(1,5):
        s=pymunk.Segment(S.static_body,(40+i*200,1270),(40+i*200,1500),9);s.elasticity=.3;S.add(s)
    s=pymunk.Segment(S.static_body,(0,1470),(1080,1470),14);s.elasticity=.15;s.friction=.9;S.add(s)
    b=pymunk.Body(1,pymunk.moment_for_circle(1,0,rb));b.position=(x0,395);b.angular_velocity=r.uniform(-2,2);s=pymunk.Circle(b,rb);s.elasticity=.7;s.friction=.3;s.i=0;S.add(b,s)
    ev=[];now=[0.];lt=[-1];F=[]
    def ps(a,s,d):
        if a.is_first_contact and now[0]-lt[0]>.06 and a.total_impulse.length>40:lt[0]=now[0];ev.append([round(now[0],3),0,int(a.total_impulse.length*1.6),int(b.position.x),int(b.position.y)])
    S.on_collision(post_solve=ps);land=None
    for k in range(int(14/DT)):
        t=now[0]=k*DT
        if k%8==0:F.append([r1(b.position.x),r1(b.position.y),ang(b)])
        S.step(DT)
        if land is None and b.position.y>1385:land=k//8
        if land is not None and k//8>land+30:break
    if land is None:return None
    return dict(F=F,ev=ev,land=land,slot=int((b.position.x-40)//200),peg=peg)
