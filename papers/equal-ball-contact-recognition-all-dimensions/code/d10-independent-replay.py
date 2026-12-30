"""Independent exact calculation for pinned D10 alternating bipyramid note.
No author verifier imports. Rational RREF, quotient by quadratic norm equation, root bracket.
"""
from fractions import Fraction as Q
from itertools import product, permutations
from collections import Counter
from time import perf_counter
start=perf_counter()
n=10
G=(Q(1,2),)*10+(Q(11,20),)
sgn=tuple(1 if i<5 else -1 for i in range(10))
def ip(x,y):return sum(a*b*c for a,b,c in zip(x,y,G))
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def times(a,x):return tuple(a*b for b in x)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def sq(x):return ip(x,x)
V=[tuple(Q(int(j==i))-Q(1,10)for j in range(10))+(Q(0),) for i in range(10)]
a=(Q(0),)*10+(Q(1),)
C=V+[a,times(-1,a)]+[plus(times(Q(-6,5),v),times(Q(sgn[i],5),a))for i,v in enumerate(V)]
assert len(set(C))==22
D={(i,j):minus(x,y)for (i,x),(j,y)in product(enumerate(C),repeat=2)}
assert len(D)==484
freq=Counter(sq(x)for x in D.values())
print('all 484 ordered squared distances:',sorted(freq.items()))
assert freq[Q(0)]==22 and min(t for t in freq if t)!=0 and min(t for t in freq if t)==1 and max(freq)==Q(11,5)
assert max(map(sq,C))==Q(67,100)
# directly check reflection contacts and actual initial simplex
for i,j in permutations(range(11),2):assert sq(D[i,j])==1
for j in range(10):assert sq(D[11,j])==1
for i in range(10):
 ii=12+i
 for j in range(10):
  if j!=i:assert sq(D[ii,j])==1
 assert sq(D[ii,10 if i<5 else 11])==1
print('all rigidity defining edges independently checked')
# Affine t(u)=v0+u*v1; use notation distinct from vertex labels.
v0=tuple(map(Q,['-5/6','0','0','25/36','25/36','-5/36','-11/18','-5/36','1/6','1/6','0']))
v1=tuple(map(Q,['-11/15','11/10','11/10','143/180','143/180','77/180','-22/9','77/180','-11/15','-11/15','1']))
assert sum(v0[:10])==sum(v1[:10])==0
A,B,E=sq(v1),2*ip(v0,v1),sq(v0)
assert (A,B,E)==(Q(103169,16200),Q(4609,1620),Q(689,648))
print('norm quadratic coefficients',A,B,E)
def N(u):return A*u*u+B*u+E
# enumerate *full* face exactly, no chamber constraints. Contact pairs at interior root are precisely affine slack identically zero.
lo=-Q(10**4);hi=Q(10**4);pairs=[];lo_w=[];hi_w=[]
for ij,delta in D.items():
 c=2*ip(v0,delta)+sq(delta);m=2*ip(v1,delta)
 # Need c + m*u >=0 for all ordered pairs; D symmetric.
 if not m:
  assert c>=0
  if c==0:pairs.append(ij)
 elif m>0:
  z=-c/m
  if z>lo:lo=z;lo_w=[ij]
  elif z==lo:lo_w.append(ij)
 else:
  z=-c/m
  if z<hi:hi=z;hi_w=[ij]
  elif z==hi:hi_w.append(ij)
assert (lo,hi)==(Q(-5,11),Q(-19,55))
assert (N(lo),N(hi))==(Q(215,198),Q(5778,6875))
print('full face',lo,hi,'lo/hi supporting pairs',lo_w,hi_w)
print('actual contact pairs',len(pairs),pairs)
assert len(pairs)==33
assert pairs==[(0,0),(0,8),(0,9),(0,17),(0,19),(1,1),(1,12),(2,2),(2,12),(3,3),(4,4),(5,5),(6,6),(7,7),(8,8),(9,9),(10,10),(10,12),(11,11),(12,12),(13,13),(14,14),(15,8),(15,9),(15,15),(16,8),(16,9),(16,16),(17,17),(18,18),(19,19),(20,20),(21,21)]
# exact Gaussian elimination independent; no SymPy rank

def rref(rows,b):
 x=[list(map(Q,list(row)+[rhs]))for row,rhs in zip(rows,b)];h=0;piv=[]
 for col in range(len(rows[0])):
  k=next((k for k in range(h,len(x))if x[k][col]),None)
  if k is None:continue
  x[h],x[k]=x[k],x[h];w=x[h][col];x[h]=[s/w for s in x[h]]
  for i in range(len(x)):
   if i!=h and x[i][col]:
    z=x[i][col];x[i]=[a-z*b for a,b in zip(x[i],x[h])]
  piv.append(col);h+=1
 assert all(not row[-1] for row in x[h:])
 return x[:h],piv
metric_row=lambda x:tuple(2*a*b for a,b in zip(G,x))
rows=[(1,)*10+(0,)]+[metric_row(D[ij]) for ij in pairs]
rhs=[0]+[-sq(D[ij])for ij in pairs]
X,piv=rref(rows,rhs)
assert piv==list(range(10))
assert tuple(x[-1]for x in X)==v0[:10]
assert tuple(-x[10]for x in X)==v1[:10]
print('identity affine rank',len(piv),'free physical parameter column 10')
# root bracket + exact root formula verification (quadratic discriminant)
assert B*B-4*A*(E-1)>0
root_center=-B/(2*A);root_sq=(B*B-4*A*(E-1))/(4*A*A)
assert root_center==Q(-2095,9379) and root_sq==Q(30,103169)**2*472582
rl=Q(-423270361605,10**12);rh=Q(-423270361604,10**12)
assert lo<rl<rh<hi and N(rl)>1>N(rh)
assert 2*A*rh+B<0
# Exact endpoints straddle, strictly convex N -> unique intersection on entire face.
# Map algebraic affine expressions to u bracket, no interval dependency for quadratic expressions.
def reduced(c0,c1,c2):return (c0-c2*(E-1)/A,c1-c2*B/A)
def bounds(p):
 x,y=p;return (min(x+y*rl,x+y*rh),max(x+y*rl,x+y*rh))
for ij,delta in D.items():
 p=(2*ip(v0,delta)+sq(delta),2*ip(v1,delta))
 if ij in pairs:assert p==(0,0)
 else:assert bounds(p)[0]>0
print('all other cross distances STRICT at exact unit root')
# Reflected alternative; verify rational transformation itself is isometry/involution on whole 11D metric.
normal=tuple(map(Q,sgn))+(Q(1),)
def refl(x):
 q=sum(a*b for a,b in zip(normal,x));return minus(x,times(q,tuple(Q(11,60)*a for a in sgn)+(Q(1,6),)))
std=[tuple(Q(int(i==j))for j in range(11))for i in range(11)]
assert all(refl(refl(x))==x for x in std)
assert all(ip(refl(x),refl(y))==ip(x,y)for x,y in product(std,repeat=2))
assert all(sum(refl(x)[:10])==0 for x in C)
assert all(sum(a*b for a,b in zip(normal,x)) in [-1,1]for x in C)
Ealt=[minus(refl(C[i]),C[j])for i,j in pairs]
rows=[(1,)*10+(0,),normal]+[metric_row(delta)for delta in Ealt]
rhs=[0,0]+[Q(11,60)-sq(delta)for delta in Ealt]
Y,piv=rref(rows,rhs);assert piv==list(range(11))
sol=tuple(x[-1]for x in Y)
print('reflection affine rank',len(piv),'sol',sol,'norm2',sq(sol),'difference',sq(sol)-Q(49,60))
assert sol==tuple(map(Q,['-79/240','-143/480','-143/480','509/960','509/960','-163/320','11/40','-163/320','73/240','73/240','-13/48']))
assert sq(sol)==Q(131203,153600) and sq(sol)-Q(49,60)==Q(1921,51200)
# Pair-lattice arithmetic in Q[u]/(norm(u)-1). Distances are affine exactly after reduction.
PB=[0,1,3,2,4,8,6,9,5,7,10];PS=[0,3,4,1,2,5,7,6,8,9,10]
for p in (PB,PS):
 assert sorted(p)==list(range(11)) and p[-1]==10 and all(sgn[p[i]]==sgn[i]for i in range(10))
for lab,P in [('b',PB),('s',PS)]:
 w0=tuple(v0[i]for i in P);w1=tuple(v1[i]for i in P)
 dot=reduced(ip(v0,w0),ip(v0,w1)+ip(v1,w0),ip(v1,w1))
 dd=bounds(dot);assert max(abs(x)for x in dd)<Q(1,10)
 print('dot',lab,f'{float(dd[0]):.15f}',f'{float(dd[1]):.15f}')
 checked=0
 for p,q in product(range(1,3),repeat=2):
  sb=[]
  for j in [-1,1]:
   S0=plus(times(p,v0),times(j*q,w0));S1=plus(times(p,v1),times(j*q,w1))
   for ij,delta in D.items():
    W0=plus(S0,delta)
    sq_minus1=reduced(sq(W0)-1,2*ip(W0,S1),sq(S1))
    lower,upper=bounds(sq_minus1)
    assert lower>0,(lab,p,q,j,ij,lower)
    sb.append((lower,upper,j,ij));checked+=1
  print('pair',lab,p,q,'lower floor1e6',min(sb)[0]*10**6//1,'witness sign, pair',min(sb)[2:])
 print('checked ordered signed differences',checked)
# reflection J swapping first two relevant labels, h section and strict normal. Compute gamma bracket >2/5.
assert v0[1]==v0[2] and v1[1]==v1[2] and v0[PS[1]]==v0[PS[2]] and v1[PS[1]]==v1[PS[2]]
bdiff=(v0[PB[2]]-v0[PB[1]],v1[PB[2]]-v1[PB[1]])
gam=bounds(times(Q(1,2),bdiff));assert gam[0]>Q(2,5) and gam[1]<Q(1,2)
print('gamma bounds',*[f'{float(x):.15f}'for x in gam])
# explicit constants for complete comb if desired: N=10,P=4,A0=N0=40,M=90, R<1.
assert 10*Q(2,5)>3 and 4*Q(99,100)>3
assert 1-Q(1,100)/Q(3,4)>Q(99,100)**2 and 1-Q(1,100)>Q(99,100)**2
assert 40*Q(99,100)>32 and (90-40)*Q(99,100)>32 and 90-40>32 and 90>31
print('explicit comb constants all strict: N=10 P=4 A0=N0=40 M=90')
print('exact cold replay PASS seconds',perf_counter()-start)
