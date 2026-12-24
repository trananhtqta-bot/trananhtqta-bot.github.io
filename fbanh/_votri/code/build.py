import json,random,hashlib,os,sys,math,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
import sims
from content import *
H=lambda x:hashlib.md5(x.encode()).hexdigest()[:8]
DUMMY=[]
def clipd(x):
    p=f'clip/{H(x)}.json'
    if os.path.exists(p):return json.load(open(p))
    DUMMY.append(x);n=len(x.split());return dict(cap=x,dur=n*.235+.2,w=[k*.235 for k in range(n)])
CNT={'race':29,'elim':20,'plinko':20,'esc':15,'mul':12,'grow':11,'pour':12}
def order():
    left=dict(CNT);idx={k:0 for k in CNT};out=[('race0',0)];r=random.Random(7)
    for n in range(119):
        last=[t.replace('0','')for t,_ in out[-3:]];c=[k for k in left if left[k]and k not in last]or[k for k in left if left[k]]
        k=max(c,key=lambda k:left[k]/CNT[k]*1.0+left[k]/40+r.random()*.12);out.append((k,idx[k]));idx[k]+=1;left[k]-=1
    return out
ORD=order()
SIG=['CẤM SUY NGHĨ','KHÔNG AI HỎI','CẦU THANG. THẾ THÔI.','SẮP TỚI RỒI (KHÔNG)','VẪN CÒN XEM À?','CÒN 2 KM NỮA (ĐIÊU)','ĐOẠN NÀY VÔ NGHĨA','ĐỪNG HỎI VÌ SAO','ĐANG LÀM GÌ THẾ','KHÔNG CÓ GÌ Ở ĐÂY','ĐI ĐÂU MÀ VỘI','UỐNG NƯỚC CHƯA?','XIN LỖI VÌ ĐOẠN NÀY','CHỖ NÀY HƠI TRƠN','BIỂN BÁO CHO CÓ','NGỒI THẲNG LƯNG LÊN','NHÌN GÌ MÀ NHÌN','MẸ GỌI KÌA','CÓ CÁI NÀY HAY LẮM (KHÔNG)','DỪNG LẠI. ĐÙA THÔI.','ĐƯỜNG NÀY MỘT CHIỀU','QUÊN KHÓA CỬA CHƯA?']
BYE=['HẾT RỒI ĐÓ','CHỈ CÓ VẬY THÔI','ĐẤT. HẾT.','VỀ ĐI','THẾ LÀ XONG']
class TL:
    def __init__(s,r):s.L=[];s.r=r
    def say(s,x,t,slack=1.6,pre=.3):
        if s.L:
            m=s.L[-1]['e']+pre
            if t<m:
                if m-t>slack:return False
                t=m
        c=clipd(x);s.L.append(dict(s=round(t,3),e=round(t+c['dur'],3),cap=c['cap'],w=c['w'],f=f'clip/{H(x)}.wav'));return True
    @property
    def end(s):return s.L[-1]['e']
    def fin(s):
        for i,l in enumerate(s.L):l['h']=round(min(.55,s.L[i+1]['s']-l['e']-.06),3) if i<len(s.L)-1 else 1.5
        return s.L
def pick(r,k,used):
    p=[x for x in P[k] if x not in used];x=r.choice(p or P[k]);used.add(x);return x
def ep(no):
    typ,i=ORD[no-1];r=random.Random(no*101);u=set();tl=TL(r);d=dict(no=no,type=typ,pal=(no*3+no//10)%10,T0=0)
    if typ=='race':
        hook,ch=RACE[i][0],RACE[i][1].split();r.shuffle(ch);h=clipd(hook);st=pick(r,'start',u);best=None
        for s in range(no*1000,no*1000+130):
            q=sims.race(s)
            if not q or len(q['fin'])<3:continue
            F=q['F'];w=min(q['fin'],key=q['fin'].get);e=q['fin'][w];rk=lambda k:sorted(range(5),key=lambda j:-F[k][j][1])
            ld=[rk(k)[0]for k in range(0,e,10)];lt=next((j for j in range(len(ld)-1,-1,-1) if ld[j]!=w),0)*10
            sp=np.mean([max(F[k][j][1]for j in range(5))-min(F[k][j][1]for j in range(5))for k in range(0,e,15)])
            sc=lt/e*2-abs(e/30-21)/6-sp/900+len(set(ld))*.15+(len(q['fin'])==5)*.3
            if best is None or sc>best[0]:best=(sc,q,w,e,lt,rk)
        _,q,w,e,lt,rk=best;F=q['F'];tl.say(hook,.25);tl.say(st,tl.end+.3);T0=round((tl.L[-1]['s']+tl.L[-1]['w'][-1])*30)/30;d['T0']=T0;A=lambda k:T0+k/30
        foc=[]
        k1=int(max(3.0,e/30*.17)*30);a=rk(k1)[0];sa=sum(rk(k1+x)[0]==a for x in(0,20,40,60))
        tl.say(C[ch[a]][1],A(k1),2);foc.append((k1,a))
        k2=int((tl.end-T0+1.2)*30);z=rk(min(k2,len(F)-1))[4]
        if A(k2)+3<A(e)-5:tl.say(C[ch[z]][2],A(k2));foc.append((k2,z))
        ok=lt if lt/e>.5 and lt<e-40 else None
        k3=int((tl.end-T0+1.3)*30)
        lim=(A(ok) if ok else A(e))-.4
        while A(k3)+3.2<lim:
            tl.say(pick(r,'mid',u),A(k3));foc.append((k3,None));k3=int((tl.end-T0+2.2)*30)
        if ok and A(ok)>tl.end-.8:tl.say(pick(r,'over',u),A(ok)+.1,1.2);foc.append((ok-20,w))
        tl.say(C[ch[w]][3],A(e)+.45,3);tl.say(pick(r,'end',u),tl.end+.7)
        T=tl.end+1.5;n=int(T*30)+3;tg=[]
        Y=lambda j,k:F[max(0,min(len(F)-1,k))][j][1]
        cap=q['FL']-1130
        for j in range(n):
            k=j-round(T0*30)
            if k<0:y=382-960
            elif k>=e-6:y=cap
            else:
                f=None
                for a_,b_ in foc:
                    if k>=a_-8 and k<a_+85:f=b_
                ys=sorted((Y(j_,k)for j_ in range(5)),reverse=True)
                y=(Y(f,k)-900) if f is not None else ys[0]*.55+ys[1]*.3+ys[2]*.15-960
            tg.append(min(y,cap))
        # chars never cut: full simulated length covers the ending
        d['cam']=[round(float(x),1)for x in gf(np.array(tg,float),13)]
        while len(F)<n:F.append(F[-1])
        bs=[(j,s)for j,s in enumerate(q['st'])if s[0]=='bump'];bp=[]
        for ev in q['ev']:
            for j,s in bs:
                if math.hypot(s[1]-ev[3],s[2]-ev[4])<s[3]+46+22:bp.append([ev[0],j]);break
        sec=q['sec'];sg=r.sample(SIG,len(sec));y=0;cs=list(range(10));r.shuffle(cs)
        d.update(ch=ch,nm=[C[c][0]for c in ch],F=F,st=q['st'],mov=q['mov'],bump=bp,fin=[q['fin'].get(j,99999)for j in range(5)],win=w,end=e,FIN=q['FIN'],FL=q['FL'],bye=r.choice(BYE),bands=[[-3000,cs[0]]]+[[s-60,cs[(j+1)%10]]for j,s in enumerate(sec)][1:]+[[q['FIN']-420,cs[8]]],signs=[[s-2,t,min(118,int(1750/len(t)))]for s,t in zip(sec,sg)][1:],ev=q['ev'],wt=A(e))
        d['q']=hook
    elif typ=='elim':
        hook,ch=ELIM[i][0],ELIM[i][1].split();r.shuffle(ch);h=clipd(hook)['dur'];best=None
        for s in range(no*1000,no*1000+400):
            q=sims.elim(s)
            if not q:continue
            o=[x[1]/30 for x in q['out']];
            if o[0]<1.5:continue
            g=np.diff(o);sc=-abs(o[-1]-25)/3-sum(x>7 for x in g)*1.2-sum(x<.8 for x in g)*.5+(o[-1]-o[-2]>4)*1.5-(o[-1]-o[-2]>9)*2
            if best is None or sc>best[0]:best=(sc,q,o)
            if sc>.3:break
        _,q,o=best;tl.say(hook,.25)
        for j,t in enumerate(o[:-1]):
            if j==len(o)-2:tl.say(pick(r,'two',u),t+.5,2.2)
            elif t>tl.end+.2 and o[-2]-t>3.0:tl.say(pick(r,'elim',u),t+.35)
        w=q['win'];tl.say(C[ch[w]][3],o[-1]+.5,3);tl.say(pick(r,'endel',u),tl.end+.7);d.update(q,ch=ch,q=hook,wt=o[-1])
    elif typ=='esc':
        hook,c=ESC[i];best=None
        for s in range(no*1000,no*1000+500):
            q=sims.esc(s)
            if not q:continue
            o=[x[1]/30 for x in q['brk']];g=np.diff([0]+o);sc=-abs(o[-1]-24)/3-sum(x>8 for x in g)-sum(x<.7 for x in g)*.5+(3<g[-1]<8)-(o[0]<2.5)*.6
            if best is None or sc>best[0]:best=(sc,q,o)
            if sc>.8:break
        _,q,o=best;tl.say(hook,.25);t=max(tl.end+1.2,o[0]+.4)
        while t+3<o[-2]+.2:
            nb=sum(x<t for x in o);x=pick(r,'esc',u)
            if x.startswith('Qua được') and not 1<=nb<=3:x=pick(r,'esc',u)
            if x.startswith('Sắp được') and nb<2:x='Nó đập đầu rất nhiệt tình.' if 'Nó đập đầu rất nhiệt tình.' not in u else pick(r,'esc',u)
            u.add(x);tl.say(x,t);t=tl.end+2.4
        if o[-1]-o[-2]>2:tl.say(pick(r,'last',u),o[-2]+.3,1.5)
        tl.say(pick(r,'out',u),o[-1]+.5,3);tl.say(pick(r,'endes',u),tl.end+.7);d.update(q,ch=[c],q=hook,wt=o[-1])
    elif typ=='mul':
        hook,c=MUL[i];s=no*1000;cap=r.choice((150,160,175,190));rb={150:31.5,160:30.5,175:29,190:28}[cap]
        while True:
            q=sims.mul(s,rb=rb,cap=cap);s+=1
            if q and 18<q['end']/30<33:break
        b=q['born'];tl.say(hook,.25);first=True
        for n in(12,cap//3,cap*3//4):
            if b[n]+2.6<q['end']/30:tl.say('Bắt đầu hơi đông rồi.' if n==12 else pick(r,'mul',u|{'Bắt đầu hơi đông rồi.'}),b[n],1.2)
        tl.say(pick(r,'full',u),q['end']/30+.4,3);tl.say(pick(r,'endmu',u),tl.end+.7);d.update(q,ch=[c],q=hook,wt=q['end']/30)
    elif typ=='grow':
        hook,c=GROW[i];s=no*1000
        while True:
            q=sims.grow(s);s+=1
            if q and 20<q['end']/30<27:break
        e=q['end']/30;tl.say(hook,.25)
        for f in(.3,.55,.8):
            if e*f+2.8<e+.2:tl.say(pick(r,'gro',u),e*f)
        tl.say(pick(r,'fit',u),e+.5,3);tl.say(pick(r,'endgr',u),tl.end+.7);d.update(q,ch=[c],q=hook,wt=e)
    elif typ=='pour':
        hook,c,rb=POUR[i];s=no*1000;rb=int(rb)*.95
        while True:
            q=sims.pour(s,rb);s+=1
            if q and q['end']/30>15:break
        e=q['end']/30;tl.say(hook,.25);t=tl.end+1.6
        while t+3<e:tl.say(pick(r,'pou',u),t);t=tl.end+2.6
        a=e+.9;tl.say(pick(r,'ans',u),a,3);rev=tl.L[-1]['s']+.35;tl.say(pick(r,'endpo',u),max(tl.end+.7,rev+1.8));d.update(q,ch=[c],q=hook,rev=rev,wt=rev)
    elif typ=='plinko':
        hook,c,op,tg,res=PLIN[i];tg=int(tg);def_=[]
        ss=[x for x in(sims.plinko(no*1000+k,r.uniform(220,860))for k in range(300)) if x and 4.6<x['land']/30<9]
        a=next(x for x in ss if abs(x['slot']-tg)>=1 and op.split(';')[x['slot']]!=op.split(';')[tg]);b=max((x for x in ss if x['slot']==tg),key=lambda x:x['land'] if x['land']/30<8.2 else 0)
        tl.say(hook,.25);t1=round((tl.end+.35)*30)/30;l1=t1+a['land']/30;m1=pick(r,'plm',u)
        if t1+1.2+clipd(m1)['dur']<l1+.4:tl.say(m1,t1+1.0)
        tl.say(pick(r,'redo',u),l1+.75,2);t2=round((tl.end+.7)*30)/30;l2=t2+b['land']/30;m2=pick(r,'plm',u);tl.say(m2,t2+1.0)
        tl.say(res,l2+.6,2.5);tl.say(pick(r,'endpl',u),tl.end+.7)
        d.update(ch=[c],q=hook,opts=op.split(';'),peg=a['peg'],drops=[dict(t=t1,till=t2-.9,F=a['F'],ev=a['ev'],land=a['land'],slot=a['slot']),dict(t=t2,till=9999,F=b['F'],ev=b['ev'],land=b['land'],slot=b['slot'])],F=[],end=round(l2*30),wt=l2,ev=[])
    d['L']=tl.fin();d['T']=round((tl.end+1.5)*30)/30
    if typ not in('race','plinko'):
        need=int(d['T']*30)+2
        while len(d['F'])<need:d['F'].append(d['F'][-1])
    d['F']=d['F'][:int(d['T']*30)+3]
    return d
if __name__=='__main__':
    os.makedirs('ep',exist_ok=True)
    for n in map(int,sys.argv[1:]):
        d=ep(n);json.dump(d,open(f'ep/{n:03d}.json','w'),ensure_ascii=False);print(n,d['type'],round(d['T'],1),round(d['wt'],1),[ (l['s'],l['cap'])for l in d['L']],flush=True)
