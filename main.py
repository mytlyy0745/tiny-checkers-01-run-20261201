import json as j,os,random
from urllib.request import Request as R,urlopen as U
E=os.environ['MAKEFUN_ENV_URL']
S=[q+4*a+(q//4%2+b)//2 if 0<=q//4+a<8 and 0<=q%4*2+q//4%2+b<8 else-1 for q in range(32)for a,b in((1,-1),(1,1),(-1,-1),(-1,1))]
T=[S[m*4+k%4]if m>=0 else-1 for k,m in enumerate(S)]
G=tuple((3*(q//4)**2)//4+(q<4)*18+(q<8)*18 for q in range(32))
r=random.Random(7);g=r.getrandbits
Z=[[g(64)for _ in[0]*32]for _ in[0]*5]
Y=g(64)
N=0;L=14000;TT={};K={};HI={}
def H(p,s):return(0,1,2,3)if p*p==4 else(0,1)if s>0 else(2,3)
def C(b,s):
 o=[]
 for q in range(32):
  p=b[q]
  if p*s<=0:continue
  d=H(p,s)
  def f(c,a,t,w):
   n=0
   for i in d:
    m,l=S[c*4+i],T[c*4+i]
    if m<0 or l<0:continue
    v=b[m]
    if v*s>=0 or b[l]or m in t:continue
    n=1;b[c],b[m],b[l]=0,0,w
    if w==1 and l>27 or w==-1 and l<4:o.append((q,l,t+(m,)))
    else:f(l,a+(l,),t+(m,),w)
    b[c],b[m],b[l]=w,v,0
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
 for v in c:u+=[b[v]];h^=Z[b[v]+2][v];b[v]=0
 w=p==1 and t>27 or p==-1 and t<4
 n=2*p*w or p;b[t]=n;h^=Z[n+2][t]^Y
 return(p,u,w),h
def W(b,m,u):
 f,t,c=m;p,v,w=u;b[t]=0
 for k,z in zip(c,v):b[k]=z
 b[f]=p
P=tuple((0,2,4,6,6,4,2,0)[q%4*2+q//4%2]for q in range(32))
M=tuple(100+G[q]+P[q]for q in range(32))
J=tuple(200+2*P[q]for q in range(32))
EV=(tuple(-x for x in J),tuple(-x for x in M[::-1]),(0,)*32,M,J)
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
  f,n,c=m
  return-(HI.get((f,n),0)+100000*(m==t)+(10000+sum(100+200*(abs(b[z])==2)for z in c)*10 if c else 5000*(m in(K.get(d)or()))))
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
 TT[h]=(d,y,2*(y<=a0)or(y>=be),w)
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
 q=[(int(b)-1)*4+(ord(a)-97>>1)for a,b in zip(mv[::2],mv[1::2])];c=[]
 for a,b in zip(q,q[1:]):
  if abs(a-b)>5:
   x,y,u,v=a//4,a%4,b//4,b%4;w=(x+u)//2
   c.append(w*4+(y+v)//2+x%2)
 return(q[0],q[-1],tuple(c))
def po(p,y):
 try:return j.load(U(R(E+p,data=j.dumps(y).encode())))
 except:raise SystemExit(p)
def bd(p):return[(0,1,2,-1,-2)['.bBwW'.index(c)]for c in p[:32]]
g=po('/game',{})
while g['status']!='done':
 while g['status']=='your_move':
  b=bd(g['position']);s=1-2*(g['position'][33]>'b')
  st={pm(x):x for x in g['legal_moves']};ms=list(st)
  g=po('/move',{'game':g['game'],'move':st[B(b,s,ms)]})
 g=po('/game',{})
print(g.get('wins'),g.get('draws'),g.get('losses'))
