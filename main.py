import json as j,os,random
from urllib.request import Request as R,urlopen as U
E=os.environ['MAKEFUN_ENV_URL']
S=[]
for q in range(32):
 r,k=q//4,q%4
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  c,d=r+a,2*k+r%2+b
  S+=[c*4+d//2 if 0<=c<8 and 0<=d<8 else-1]
T=[S[m*4+k%4]if m>=0 else-1 for k,m in enumerate(S)]
G=tuple((q//4)**2+(q<4)*16 for q in range(32))
r=random.Random(7);g=r.getrandbits
Z=[[g(64)for _ in range(32)]for _ in range(5)]
Y=g(64)
N=0;L=14000;TT={};K={};HI={}
def H(p,s):return(0,1,2,3)if abs(p)==2 else((0,1)if s>0 else(2,3))
def C(b,s):
 o=[]
 for q in range(32):
  p=b[q]
  if p*s<=0:continue
  d=H(p,s)
  def f(c,a,t,w):
   n=False
   for i in d:
    m=S[c*4+i];l=T[c*4+i]
    if m<0 or l<0:continue
    v=b[m]
    if v*s>=0 or b[l] or m in t:continue
    n=True;b[c]=0;b[m]=0;b[l]=w
    if w==1 and l>27 or w==-1 and l<4:o.append((q,l,t+(m,)))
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
  for i in H(p,s):
   t=S[q*4+i]
   if t>=0 and not b[t]:o.append((q,t,()))
 return o
def D(b,m,h):
 f,t,c=m;p=b[f];u=[];h^=Z[p+2][f];b[f]=0
 for v in c:u.append(b[v]);h^=Z[b[v]+2][v];b[v]=0
 w=p==1 and t>27 or p==-1 and t<4
 n=w and(2 if p>0 else-2)or p;b[t]=n;h^=Z[n+2][t]^Y
 return(p,u,w),h
def W(b,m,u):
 f,t,c=m;p,v,w=u;b[t]=0
 for k,z in zip(c,v):b[k]=z
 b[f]=p
P=tuple((0,2,4,6,6,4,2,0)[2*(q%4)+q//4%2]for q in range(32))
EV=(tuple(-200-2*P[q]for q in range(32)),tuple(-100-G[31-q]-P[31-q]for q in range(32)),(0,)*32,tuple(100+G[q]+P[q]for q in range(32)),tuple(200+2*P[q]for q in range(32)))
def e(b):return sum(EV[p+2][q]for q,p in enumerate(b)if p)
def Q(b,s,a,be,q,h):
 global N;N+=1
 if N>L:raise StopIteration
 v=e(b)*s
 if v>=be:return be
 a=max(a,v)
 if q<=0:return a
 for m in C(b,s):
  u,z=D(b,m,h)
  v=-Q(b,-s,-be,-a,q-1,z)
  W(b,m,u)
  if v>=be:return be
  a=max(a,v)
 return a
def O(m,t,s,b,d):
 def k(m):
  f,n,c=m;v=HI.get((f,n),0)
  if m==t:v+=100000
  if c:v+=10000+sum(300 if abs(b[z])==2 else 100 for z in c)*10
  elif m in(K.get(d)or()):v+=5000
  return-v
 m.sort(key=k)
def A(b,s,d,a,be,h,p):
 global N;N+=1
 if N>L:raise StopIteration
 if d<=0:return Q(b,s,a,be,8,h)
 z=TT.get(h);t=None
 if z and z[0]>=d:
  _,v,g,m=z
  if g==0:return v
  if g==1:a=max(a,v)
  elif g==2:be=min(be,v)
  if a>=be:return v
  t=m
 m=V(b,s)
 if not m:return-100000-d
 O(m,t,s,b,p);y=-10**9;w=m[0];a0=a
 for x in m:
  u,hh=D(b,x,h)
  v=-A(b,-s,d-1,-be,-a,hh,p+1)
  W(b,x,u)
  if v>y:y=v;w=x
  if y>a:a=y
  if a>=be:
   if not x[2]:
    k=K.setdefault(p,[])
    if x not in k:k[:]=[x]+k[:1]
    HI[x[:2]]=HI.get(x[:2],0)+d*d
   break
 TT[h]=(d,y,(y<=a0)*2 or(y>=be),w)
 return y
def B(b,s,ms):
 global N,TT,K,HI;TT,K,HI={},{},{}
 if len(ms)==1:return ms[0]
 h=Y*(s==1)
 for q,p in enumerate(b):
  if p:h^=Z[p+2][q]
 z=None
 for d in range(2,15):
  N=0
  try:
   O(ms,z,s,b,0);w=ms[0];v=a=-10**9
   for x in ms:
    u,hh=D(b,x,h)
    n=-A(b,-s,d-1,-10**9,-a,hh,1)
    W(b,x,u)
    if n>v:v=n;w=x
    if n>a:a=n
   z=w
   if N>L*.7:break
  except StopIteration:break
 return z
def pm(mv):
 q=[(int(mv[i+1])-1)*4+(ord(mv[i])-97>>1) for i in range(0,len(mv),2)];c=[]
 for a,b in zip(q,q[1:]):
  if abs(a-b)>5:
   x,y=a//4,a%4;u,v=b//4,b%4;w=(x+u)//2
   c.append(w*4+(y+v)//2+x%2)
 return(q[0],q[-1],tuple(c))
def po(p,y):
 try:return j.load(U(R(E+p,data=j.dumps(y).encode())))
 except Exception as e:raise SystemExit(f"{p}: {e}")
def bd(p):return[(0,1,2,-1,-2)['.bBwW'.index(c)] for c in p[:32]]
g=po('/game',{})
while g['status']!='done':
 while g['status']=='your_move':
  b=bd(g['position']);s=2*(g['position'][33]=='b')-1
  st={pm(x):x for x in g['legal_moves']};ms=list(st)
  g=po('/move',{'game':g['game'],'move':st[B(b,s,ms)]})
 g=po('/game',{})
print(g.get('wins'),g.get('draws'),g.get('losses'))
