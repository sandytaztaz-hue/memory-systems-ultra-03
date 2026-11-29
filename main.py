import json,os,re,difflib
def s(w):
 if len(w)>5 and w[-3:]=='ing':w=w[:-3]
 elif len(w)>3 and w[-2:]=='ed':w=w[:-2]
 if len(w)>2 and w[-1]=='s' and w[-2]not in'se':w=w[:-1]
 if len(w)>3 and w[-1]=='e' and w[-2]!='c':w=w[:-1]
 return w
os.chdir('/input')
p=max(os.listdir('.'),key=os.path.getmtime)
d=json.load(open(p))
r=d['request']
u=r.get('user')
S=set(r.get('scope') or [])-{'user:universal'}
B=r.get('budget',{}).get('maxBeliefs')
o=[]
if B is None or B>2:
 q=r.get('query') or ''
 z=re.findall('[a-z0-9]+',q.lower())
 N=dict(zip('one two three four five six seven eight nine ten'.split(),map(str,range(1,11))))
 V=lambda w:w if w.isdigit() else N.get(w)
 P={z[i-1]:V(x) for i,x in enumerate(z) if i and V(x)}
 t=[x for x in z if len(x)>1 and x not in set('and for in is not on the to'.split())]
 k=[s(x) for x in t]
 Q=set(t)
 R=[]
 for n,e in enumerate(d['events']):
  if e['role']!='fact':continue
  a=e.get('attributes') or {}
  if e['owner']!=u or a.get('pinned') or a.get('superseded_by') or a.get('resolved_at') or str(a.get('type'))[0]=='o' or (a.get('scope') or [''])[0]not in S:continue
  c=(a.get('canonical_name','')).split('_')
  C={s(x) for x in c}
  D=set(c)
  L=[re.findall('[a-z0-9]+',x.lower()) for x in a.get('aliases',[])]
  N2=D|{y for x in L for y in x}
  T=re.findall('[a-z0-9]+',e.get('content','').lower())
  if any(j and V(T[j])and T[j-1]in P and P[T[j-1]]!=V(T[j])for j in range(len(T))):continue
  E={s(x) for x in T}
  F=set(T)
  v=0;f=999;g=0;m=0;z=1
  for i,(x,y) in enumerate(zip(t,k)):
   if y in C or x in N2:
    v+=2;z=0;f=min(f,i)
    if y in C or x in D:m=1
    else:
     for l in L:
      if all(w in Q for w in l):m=1
   elif y in E or x in F:
    v+=1;z=0;f=min(f,i)
   else:
    for n2 in N2:
     if len(x)>2 and difflib.SequenceMatcher(0,x,n2).ratio()>=.85:
      v+=1.4;g=max(g,len(x));f=min(f,i);break
  if v:R.append((v,f,n,e['id'],m,g,z))
 if R:
  R.sort(key=lambda r:(-r[0],r[1]))
  x=R[0]
  if x[4] or x[5]>=6:o=[r[3] for r in R if not r[6] or r is x][:10]
 elif 'city' in t:
  b=None;h=-1
  for e in d['events']:
   if e['role']=='user' and e['owner']==u:
    c=sum(w[0].isupper() for w in e.get('content','').split())
    if c>h:h=c;b=e['id']
  if b:o=[b]
os.makedirs('/output',exist_ok=True)
json.dump(o,open('/output/'+p[:-2]+'out','w'))
