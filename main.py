import json,os,urllib.request as U
Z=-1000000000
S=[];J=[];PM=[];PK=[];Q=((0,1),(2,3),(0,1,2,3))
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);s=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df
  s.append(a*4+(b>>1)if 0<=a<8 and 0<=b<8 and(a+b)%2==0 else-1)
  c=r+2*dr;d=f+2*df
  j.append((c*4+(d>>1),a*4+(b>>1))if 0<=c<8 and 0<=d<8 and(c+d)%2==0 else(-1,-1))
 S.append(s);J.append(j)
 c=2 if q&3 in(1,2)else 0
 PM.append(100+(6 if r==0 else 2*r-2+c));PK.append(300+2*min(r,7-r)+c)
def D(u,kg,cp,oc,en,out,st,t):
 f=0
 for d in Q[2 if kg else t]:
  l,o=J[u][d]
  if l<0 or oc>>l&1:continue
  if en>>o&1:
   if not kg and(t==0 and l>=28 or t==1 and l<4):out.append((st,l,cp|1<<o));f=1;continue
   D(l,kg,cp|1<<o,oc&~(1<<o),en&~(1<<o),out,st,t);f=1
 if not f and cp:out.append((st,u,cp))
def W(bm,bk,wm,wk,t):
 om,ok,em,ek=(bm,bk,wm,wk)if t==0 else(wm,wk,bm,bk)
 oc=bm|bk|wm|wk;en=em|ek;cp=[];m=om|ok
 while m:
  s=(m&-m).bit_length()-1;m&=m-1
  D(s,(ok>>s)&1,0,oc&~(1<<s),en,cp,s,t)
 return cp
def G(bm,bk,wm,wk,t):
 cp=W(bm,bk,wm,wk,t)
 if cp:return cp
 om,ok,em,ek=(bm,bk,wm,wk)if t==0 else(wm,wk,bm,bk)
 oc=bm|bk|wm|wk;qu=[];m=om|ok
 while m:
  s=(m&-m).bit_length()-1;m&=m-1
  kg=(ok>>s)&1
  for d in Q[2 if kg else t]:
   l=S[s][d]
   if l>=0 and not oc>>l&1:qu.append((s,l,0))
 return qu
def A(bm,bk,wm,wk,t,v):
 s,e,c=v
 if t==0:
  if bm>>s&1:
   bm&=~(1<<s)
   if e>=28:bk|=1<<e
   else:bm|=1<<e
  else:bk&=~(1<<s);bk|=1<<e
  wm&=~c;wk&=~c
 else:
  if wm>>s&1:
   wm&=~(1<<s)
   if e<4:wk|=1<<e
   else:wm|=1<<e
  else:wk&=~(1<<s);wk|=1<<e
  bm&=~c;bk&=~c
 return bm,bk,wm,wk
def L(m,P,z):
 s=0
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;s+=P[q^z]
 return s
def V(bm,bk,wm,wk,t):
 s=L(bm,PM,0)+L(bk,PK,0)-L(wm,PM,31)-L(wk,PK,31)
 return s if t==0 else -s
T={};N=0
class E(Exception):pass
def H(bm,bk,wm,wk,t,d,a,b,p):
 global N
 N+=1
 if N>30000:raise E
 k=bm|bk<<32|wm<<64|wk<<96|t<<128
 e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:
  m=W(bm,bk,wm,wk,t)
  if not m:return V(bm,bk,wm,wk,t)
 else:
  m=G(bm,bk,wm,wk,t)
  if not m:return-100000+p
 if e and e[3] in m:m.remove(e[3]);m.insert(0,e[3])
 elif m[0][2]:m.sort(key=lambda x:-x[2].bit_count())
 a0=a;b0=b;bs=Z;bv=None;i=0
 for v in m:
  x=A(bm,bk,wm,wk,t,v)
  if i:
   y=-H(x[0],x[1],x[2],x[3],1-t,d-1,-a-1,-a,p+1)
   if a<y<b:y=-H(x[0],x[1],x[2],x[3],1-t,d-1,-b,-a,p+1)
  else:y=-H(x[0],x[1],x[2],x[3],1-t,d-1,-b,-a,p+1)
  i+=1
  if y>bs:bs=y;bv=v
  if bs>a:a=bs
  if a>=b:break
 f=2*(bs<=a0)+(bs>=b0)
 if len(T)>500000:T.clear()
 T[k]=(d,f,bs,bv)
 return bs
def C(bm,bk,wm,wk,t):
 global N
 m=G(bm,bk,wm,wk,t)
 if len(m)==1:return m[0]
 m.sort(key=lambda x:-x[2].bit_count())
 N=0;bs=m[0];d=1
 while 1:
  try:
   b2=Z;bb=None
   for v in m:
    x=A(bm,bk,wm,wk,t,v)
    y=-H(x[0],x[1],x[2],x[3],1-t,d-1,Z,-Z,1)
    if y>b2:b2=y;bb=v
   bs=bb;d+=1
  except E:break
 return bs
def R(bm,bk,wm,wk,t,v):
 s,e,c=v
 if not c:return[s,e]
 oc=bm|bk|wm|wk;oc&=~(1<<s);kg=(bk if t==0 else wk)>>s&1
 def F(u,rem,oc,q):
  if u==e and not rem:return q
  for d in Q[2 if kg else t]:
   l,o=J[u][d]
   if l<0 or oc>>l&1:continue
   if rem>>o&1:
    if not kg and(t==0 and l>=28 or t==1 and l<4):
     if l==e and rem&~(1<<o)==0:return q+[l]
     continue
    r=F(l,rem&~(1<<o),oc&~(1<<o),q+[l])
    if r:return r
  return None
 p=F(s,c,oc,[s])
 return p or[s,e]
def n(q):
 r=q>>2;return"abcdefgh"[(q&3)*2+(r&1)]+str(r+1)
def P(p,d):
 r=U.Request(os.environ['MAKEFUN_ENV_URL']+p,data=json.dumps(d).encode())
 return json.loads(U.urlopen(r).read())
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 b=g['position'].split();w=b[0];t=0 if b[1]=='b' else 1
 bm=bk=wm=wk=0
 for i,ch in enumerate(w):
  if ch=='b':bm|=1<<i
  elif ch=='B':bk|=1<<i
  elif ch=='w':wm|=1<<i
  elif ch=='W':wk|=1<<i
 v=C(bm,bk,wm,wk,t)
 ms=''.join(n(q)for q in R(bm,bk,wm,wk,t,v))
 if ms not in g['legal_moves']:ms=g['legal_moves'][0]
 P('/move',{'game':g['game'],'move':ms})
