from itertools import product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import isqrt
# Doubled integer coordinates everywhere. Distance sqrt(2) corresponds to squared 8.
D=9; Z=(0,)*D; E=[tuple(2*(i==j) for j in range(D))for i in range(D)];ap=(1,)*8+(0,)
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
neg=lambda x:tuple(-a for a in x)
sub=lambda x,y:add(x,neg(y))
sc=lambda k,x:tuple(k*a for a in x)
sq=lambda x:sum(a*a for a in x)
def inL(x):
 return all(a%2==0 for a in x) and sum(x)%4==0 or all(a%2 for a in x[:8]) and x[8]%2==0 and (sum(x)-8)%4==0
inO=lambda x:inL(sub(x,E[0]))
C=lambda o:{add(o,sc(sig,e))for e in E for sig in (-1,1)}
assert len(C(Z))==18 and len(C(ap))==18 and not C(Z)&C(ap)
ctr=Counter(sq(sub(x,y)) for x in C(Z) for y in C(ap))
print('actual cross squared-distance distribution (doubled):',sorted(ctr.items()))
assert min(ctr)==8
for i in range(9):
 for sig in [-1,1]:assert sq(sub(sc(sig,E[i]),add(ap,sc(sig,E[i]))))==8
for i in range(8):
 assert sq(sub(E[i],sub(ap,E[i])))==16
 assert sq(sub(neg(E[i]),add(ap,E[i])))==32
 for j in range(8):
  if i!=j:assert sq(sub(E[i],sub(ap,E[j])))==8
# Case I exact gamma/norm alternatives and Case II exact rational group obstruction.
g=F(7,9);r=F(5,18);s=F(13,18)
assert 8*r*r+(8*r)**2==F(50,9)!=2*g
assert 7*r*r+s*s+(7*r-s)**2==F(23,9)!=2*g
g=F(5,7);r=g-F(1,2)
assert 8*r*r==F(18,49)!=2*g and 7*r>g
# Allowed horizontal generators.
def a_minus(S):return tuple(-1 if i in S else 1 for i in range(8))+(0,)
G={a_minus(S)for n in range(0,9,2)for S in combinations(range(8),n)}
assert len(G)==128 and all(inL(x) and sq(x)==8 for x in G)
def rootsteps(i,j,plus=False):
 if plus:return [ap,neg(a_minus([i,j]))]
 k=next(k for k in range(8)if k not in (i,j));return [a_minus([j,k]),neg(a_minus([i,k]))]
def horiz_path(x,y):
 assert inO(x) and inO(y) and x[8]==y[8]
 delta=sub(y,x);moves=[]
 if delta[0]%2:moves.append(ap);delta=sub(delta,ap)
 assert all(a%2==0 for a in delta) and sum(delta)%4==0
 z=[a//2 for a in delta]
 for i in range(7):
  rst=rootsteps(i,7)
  for _ in range(abs(z[i])):moves.extend(rst if z[i]>=0 else [neg(t)for t in rst])
 count=sum(z[:8])//2
 rst=rootsteps(7,6,True)+rootsteps(7,6,False)
 for _ in range(abs(count)):moves.extend(rst if count>=0 else [neg(t)for t in rst])
 path=[x]
 for v in moves:
  assert v in G; path.append(add(path[-1],v));assert inO(path[-1])
 assert path[-1]==y
 return set(path)
t=sub(E[0],E[1]);s=sub(E[2],E[3]);b=sc(2,E[8]);o=E[0]
req=defaultdict(set,{0:{o,add(o,t),add(o,s)},2:{add(o,b)}})
base={0:o,1:E[8],2:add(o,b)}
for j in range(1,3):
 up=base[j]
 for i in range(8):
  for sign in (-1,1):req[j-1].add(sub(add(up,sc(sign,E[i])),E[8]))
 req[j-1].add(add(sub(up,E[8]),E[0]))
cent={};P=set()
for j in range(3):
 assert all(x[8]==2*j and inO(x)for x in req[j])
 cent[j]=set().union(*(horiz_path(base[j],p)for p in req[j]|{base[j]}))
 Q=set().union(*(C(p)for p in cent[j]))
 if j:
  fixed=C(base[j])&P
  must={sub(base[j],E[8])}|{add(base[j],sc(sig,e))for e in E[:8]for sig in(-1,1)}
  assert len(must)==17 and must<=fixed
 P|=Q
 print('height',j,'centres',len(cent[j]),'layer points',len(Q),'cumulative',len(P))
assert all(inL(x)for x in P)
J=lambda x:x[:8]+(-x[8],)
P|={J(x)for x in P}
Q={x for x in P if x[8]==0}
assert all(C(add(o,v))<=P for v in [Z,t,s,b]) and all(J(x)in P for x in P)
assert Z in Q and C(o)&Q=={add(o,sc(sig,e))for e in E[:8]for sig in(-1,1)}
R=isqrt(max(sq(x)for x in P))//2+1
assert all(sq(x)<=(2*R)**2 for x in P)
A=N=4*R+4;M=2*A;K=2*R+2;alpha=sc(M,t);beta=sc(K,b)
trans=lambda S,v:{add(x,v)for x in S}
T=set().union(*(trans(P,sc(j,b)) for j in range(K+1)))
T0=T&trans(T,neg(beta));assert P<=T0
assert trans({J(x)for x in T},beta)==T
assert min(x[8]for x in trans(T,sc(2,beta)))-max(x[8]for x in T)>2*F(3,2) # 2sqrt2 < 3
assert all(inL(x)for x in T)
print('P points',len(P),'Q_h',len(Q),'R',R,'T',len(T),'T0',len(T0),'constants',A,N,M,K)
for m in (1,2):
 lo=-A;hi=(m-1)*M+A
 V=set().union(*(trans(Q,sc(k,t))for k in range(lo,hi+1)))
 centers={add(sc(k,t),sc(u,s))for k in (lo,hi)for u in range(N+1)}|{add(sc(k,t),sc(N,s))for k in range(lo,hi+1)}
 U=set().union(*(trans(P,x)for x in centers));W=U-V;B=U|V
 assert all(inL(x)for x in B) and all(x[8]==0 for x in V)and all(abs(x[8])<=2*R for x in W)
 assert all(trans(Q,sc(k,t))<=V for k in (lo,hi)) and all(trans(Q,sc(k,t))<=U for k in(lo,hi))
 for i in range(m):assert trans(Q,sc(i,alpha))<=(trans(T0,sc(i,alpha))&V)
 # Independent lower line clearances for ALL actual W and outer V, nearest relevant slot.
 # Work with doubled coordinates. Need clearance to reference axis >2*(2R+sqrt2),
 # because later account point offset already exact and line minimizer offset <=R.
 # Prove stronger >2*(2R+3/2).
 for x in W:
  ax=F(x[0]-x[1],4*M);nearest=ax.numerator//ax.denominator
  for i in (nearest,nearest+1):
   off=x[:8];y=sc(i,alpha)[:8];assert sq(sub(off,y))>(4*R+3)**2
 for i in(-1,m):
  # outside all further slots are even farther along t: verify extremal physical projection.
  for x in V:
   assert sq(sub(x[:8],sc(i,alpha)[:8]))>(4*R+3)**2
   ax=F(x[0]-x[1],4*M);assert -1<ax<m
 print('m',m,'V',len(V),'W',len(W),'B',len(B),'all exact checks pass')
