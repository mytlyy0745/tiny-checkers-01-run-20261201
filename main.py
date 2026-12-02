import json as j,os,random
from urllib.request import Request as R,urlopen as U
E=os.environ['MAKEFUN_ENV_URL']
S=[];T=[]
for q in range(32):
 r,k=q//4,q%4;f=2*k+r%2
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  c,d=r+a,f+b;e,g=r+2*a,f+2*b
  S+=[c*4+d//2 if 0<=c<8 and 0<=d<8 else -1]
  T+=[e*4+g//2 if 0<=e<8 and 0<=g<8 else -1]
G=tuple((q//4)**2+(8 if q<4 else 0) for q in range(32))
r=random.Random(7)
Z=[[r.getrandbits(64) for _ in range(32)] for _ in range(5)]
Y=r.getrandbits(64)
N=0;L=14000;TT={};K={};HI={}
def C(b,s):
 o=[]
 for q in range(32):
  p=b[q]
  if p*s<=0:continue
  d=(0,1,2,3) if abs(p)==2 else((0,1) if s==1 else(2,3))
  def f(c,a,t,w):
   n=False
   for i in d:
    m=S[c*4+i];l=T[c*4+i]
    if m<0 or l<0:continue
    v=b[m]
    if v*s>=0 or b[l] or m in t:continue
    n=True;b[c]=0;b[m]=0;b[l]=w
    if w==1 and l>=28 or w==-1 and l<4:o.append((q,l,t+(m,)))
    else:f(l,a+(l,),t+(m,),w)
    b[c]=w;b[m]=v;b[l]=0
   if not n and len(a)>1:o.append((q,c,t))
  f(q,(q,),(),p)
 return o
def V(b,s):
 c=C(b,s)
 if c:return c
 o=[]
 for q in range(32):
  p=b[q]
  if p*s<=0:continue
  d=(0,1,2,3) if abs(p)==2 else((0,1) if s==1 else(2,3))
  for i in d:
   t=S[q*4+i]
   if t>=0 and not b[t]:o.append((q,t,()))
 return o
def D(b,m,h):
 f,t,c=m;p=b[f];u=[];h^=Z[p+2][f];b[f]=0
 for v in c:u.append(b[v]);h^=Z[b[v]+2][v];b[v]=0
 w=p==1 and t>=28 or p==-1 and t<4
 n=(2 if p>0 else-2) if w else p;b[t]=n;h^=Z[n+2][t]^Y
 return(p,u,w),h
def W(b,m,u):
 f,t,c=m;p,v,w=u;b[t]=0
 for k,z in zip(c,v):b[k]=z
 b[f]=p
EV=((-300,)*32,tuple(-100-G[28-q//4*4+q%4]for q in range(32)),(0,)*32,tuple(100+G[q]for q in range(32)),(300,)*32)
def e(b):
 s=0
 for q,p in enumerate(b):
  if p:s+=EV[p+2][q]
 return s
def Q(b,s,a,be,q,h):
 global N;N+=1
 if N>L:raise StopIteration
 v=e(b)*s
 if v>=be:return be
 if v>a:a=v
 if q<=0:return a
 for m in C(b,s):
  u,z=D(b,m,h)
  try:v=-Q(b,-s,-be,-a,q-1,z)
  finally:W(b,m,u)
  if v>=be:return be
  if v>a:a=v
 return a
def O(m,t,s,b,d):
 def k(m):
  f,n,c=m;v=0
  if m==t:v+=100000
  if c:v+=10000+sum(300 if abs(b[z])==2 else 100 for z in c)*10
  else:
   z=K.get(d)
   if z and m in z:v+=5000
   v+=HI.get((f,n),0)
  return-v
 m.sort(key=k);return m
def A(b,s,d,a,be,h,p):
 global N;N+=1
 if N>L:raise StopIteration
 if d<=0:return Q(b,s,a,be,8,h)
 z=TT.get(h);t=None
 if z and z[0]>=d:
  _,v,g,m=z
  if g==0:return v
  if g==1 and v>a:a=v
  elif g==2 and v<be:be=v
  if a>=be:return v
  t=m
 m=V(b,s)
 if not m:return-100000-d
 O(m,t,s,b,p);y=-10**9;w=m[0];a0=a
 for x in m:
  u,hh=D(b,x,h)
  try:v=-A(b,-s,d-1,-be,-a,hh,p+1)
  finally:W(b,x,u)
  if v>y:y=x if False else v;w=x
  if y>a:a=y
  if a>=be:
   if not x[2]:
    k=K.setdefault(p,[])
    if x not in k:k.insert(0,x);del k[2:]
    HI[(x[0],x[1])]=HI.get((x[0],x[1]),0)+d*d
   break
 TT[h]=(d,y,2 if y<=a0 else 1 if y>=be else 0,w)
 return y
def B(b,s,ms):
 global N,TT,K,HI;TT={};K={};HI={}
 if len(ms)==1:return ms[0]
 h=Y*(s==1)
 for q in range(32):
  p=b[q]
  if p:h^=Z[p+2][q]
 z=None
 for d in range(2,15):
  N=0
  try:
   O(ms,None,s,b,0);w=ms[0];v=-10**9;a=-10**9
   for x in ms:
    u,hh=D(b,x,h)
    try:n=-A(b,-s,d-1,-10**9,-a,hh,1)
    finally:W(b,x,u)
    if n>v:v=n;w=x
    if n>a:a=n
   z=w
   if N>L*.7:break
  except StopIteration:break
 return z
def pm(mv):
 q=[(int(mv[i+1])-1)*4+("abcdefgh".index(mv[i])>>1) for i in range(0,len(mv),2)];c=[]
 for a,b in zip(q,q[1:]):
  if abs(a-b)>5:
   x,y=a//4,a%4;u,v=b//4,b%4;w=(x+u)//2
   c.append(w*4+((((y*2+x%2)+(v*2+u%2))//2)-w%2)//2)
 return(q[0],q[-1],tuple(c))
def po(p,y):
 q=R(E+p,data=j.dumps(y).encode())
 try:
  with U(q) as r:return j.load(r)
 except Exception as ex:raise SystemExit(f"{p}: {ex}")
def bd(p):return[(0,1,2,-1,-2)['.bBwW'.index(c)] for c in p[:32]]
while True:
 g=po('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b=bd(g['position']);s=1 if g['position'][33]=='b' else-1
  st={pm(x):x for x in g['legal_moves']};ms=list(st)
  g=po('/move',{'game':g['game'],'move':st[B(b,s,ms)]})
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost")
