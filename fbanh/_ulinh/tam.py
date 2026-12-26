import json,sys
d=sys.argv[1];t=.05;r=[]
for i,l in enumerate(open(d+'/loi.txt').read().split('\n'),1):
    if l.strip(): n=len(l.split())*.27;r.append(dict(i=i,loi=l,a=round(t,3),b=round(t+n,3)));t+=n+.32
json.dump(r,open(d+'/t.json','w'),ensure_ascii=False)
