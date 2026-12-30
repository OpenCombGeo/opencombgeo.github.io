#!/usr/bin/env python3
"""Exact arithmetic audit of the analytic Green identities, not a proof by tests."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

def det(u,v):return u[0]*v[1]-u[1]*v[0]
def neg(v):return (-v[0],-v[1])
def c(v):return sum(det(p,q) for i,p in enumerate(v) for q in v[i+1:])
def err_gap(u,w,V):
 d=det(u,w);assert d>0
 return Q(sum(det(u,v) for v in V)*sum(det(v,w) for v in V),d)-c(V)
def outer(V,R):
 W=V+[neg(v) for v in V]; rr=list(R)+[R[0]+len(V)]
 return sum(err_gap(W[a],W[b],W[a+1:b]) for a,b in zip(rr,rr[1:]))
def weighted_record(V):return [(Q(v[0]),Q(v[1],v[0])) for v in V]
def green(V,a,b):
 # finite Green kernel on [a,b]. Include self-terms explicitly.
 return sum(t*s*(min(x,y)-a)*(b-max(x,y))/(b-a) for t,x in V for s,y in V)
def finite_variance(V,a,b):
 X=sorted(set([a,b]+[x for _,x in V]));vals=[(q-p,sum(t for t,x in V if x<=p)) for p,q in zip(X,X[1:])]
 I=sum(l*y for l,y in vals);J=sum(l*y*y for l,y in vals)
 return J-I*I/(b-a)
def left_integral(V,b):
 return sum(t*s*(b-max(x,y)) for t,x in V for s,y in V)
def right_integral(V,a):
 return sum(t*s*(min(x,y)-a) for t,x in V for s,y in V)
def wrap(Vtail,Vhead,a,b):
 R=sum(t*(x-a) for t,x in Vtail);L=sum(t*(b-x) for t,x in Vhead)
 return right_integral(Vtail,a)+left_integral(Vhead,b)+(R+L)**2/(a-b)
def ref_error(V,splits,reps):
 W=weighted_record(V);X=[x for _,x in W]; out=Q(0)
 for st,en,r in zip(splits,splits[1:],reps):
  block=W[st:en];out+=left_integral([p for p in block if p[1]<X[r]],X[r])+right_integral([p for p in block if p[1]>X[r]],X[r])
 return out

def random_vecs(m,rng):
 # first coordinate positive, slopes distinct in increasing order
 X=sorted(rng.sample(range(-20,21),m))
 return [(Q(t),Q(t*x)) for x in X for t in [rng.randrange(1,8)]]

def check_finite(V):
 W=weighted_record(V);n=len(V)
 for a,b in combinations(range(n),2):
  wa,wb=W[a][1],W[b][1];block=W[a+1:b]
  assert err_gap(V[a],V[b],V[a+1:b])==green(block,wa,wb)==finite_variance(block,wa,wb)
  tail=W[b+1:];head=W[:a];z=V[b:]+[neg(v) for v in V[:a+1]]
  assert err_gap(z[0],z[-1],z[1:-1])==wrap(tail,head,wb,wa)

def test_cyclic(V,splits):
 n=len(V);W=weighted_record(V);m=[sum(t for t,x in W[st:en]) for st,en in zip(splits,splits[1:])]
 I=sum(c(V[st:en]) for st,en in zip(splits,splits[1:]));Eref=Q(0);Ediff=Q(0)
 for r in product(*[range(st,en) for st,en in zip(splits,splits[1:])]):
  p=Q(1)
  L=[];R=[];a=[]
  for j,(st,en,i) in enumerate(zip(splits,splits[1:],r)):
   t,x=W[i];p*=t/m[j];a.append(x)
   L.append(sum(t0*(x-x0) for t0,x0 in W[st:i]));R.append(sum(t0*(x0-x) for t0,x0 in W[i+1:en]))
  ref=ref_error(V,splits,r);actual=outer(V,r)
  correction=(R[-1]+L[0])**2/(a[-1]-a[0])-sum((L[j+1]-R[j])**2/(a[j+1]-a[j]) for j in range(len(r)-1))
  assert actual-ref==correction
  Eref+=p*ref;Ediff+=p*(actual-I)
 assert Eref==I
 return Ediff

def test_anchored(V,splits):
 # Anchor u=(0,-1), with det(u,(1,x))=1. It is the initial direction,
 # corresponds to x=-infinity; the signed endpoint -u has +infinity.
 # Chart transformation algebra is independent of perpendicularity of the axes.
 n=len(V);u=(Q(0),Q(-1));F=[u]+V;W=weighted_record(V)
 I=sum(c(V[st:en]) for st,en in zip(splits,splits[1:]));Eref=Q(0);Eout=Q(0)
 m=[sum(t for t,x in W[st:en]) for st,en in zip(splits,splits[1:])]
 for r in product(*[range(st,en) for st,en in zip(splits,splits[1:])]):
  p=Q(1)
  for j,i in enumerate(r):p*=W[i][0]/m[j]
  ref=ref_error(V,splits,r);actual=outer(F,[0]+[i+1 for i in r]);
  expected=left_integral(W[:r[0]],W[r[0]][1])+right_integral(W[r[-1]+1:],W[r[-1]][1])+sum(green(W[i+1:j],W[i][1],W[j][1]) for i,j in zip(r,r[1:]))
  assert expected==actual<=ref
  Eref+=p*ref;Eout+=p*actual
 assert Eref==I and Eout<=I
 if len(splits)>=3 and any(en-st>1 for st,en in zip(splits,splits[1:])):assert Eout<I
 return Eout

if __name__=='__main__':
 rng=Random(13981);nfinite=ncyclic=nanchor=0;bad=0;badexample=None
 for n in range(3,10):
  for _ in range(12):
   V=random_vecs(n,rng);check_finite(V);nfinite+=1
   for a,b in combinations(range(1,n),2):
    E=test_cyclic(V,[0,a,b,n]);ncyclic+=1
    if E>0:
     bad+=1
     if badexample is None:badexample=(V,[0,a,b,n],E)
   for m in range(2,min(n,4)+1):
    for r in combinations(range(1,n),m-1):test_anchored(V,[0,*r,n]);nanchor+=1
 print('Exact finite and wrap Green identities:',nfinite,'integer half-vector sets')
 print('Exact cyclic reference plus signed square identities:',ncyclic,'partitions')
 print('Exact anchored random expectation and strictness:',nanchor,'partitions')
 print('Positive cyclic correction examples for this fixed chart:',bad)
 print('First exact positive example:',badexample)
 # A fixed-chart obstruction even for an actual cyclically optimal partition.
 V=[(Q(x),Q(y)) for x,y in [(1,6),(3,21),(6,60),(1,12),(3,42),(6,102)]]
 VV=V+[neg(v) for v in V];n=len(V);s=[0,2,4,6]
 def icost(W,a,b):return c(W[:a])+c(W[a:b])+c(W[b:])
 C=min(icost(VV[i:i+n],a,b) for i in range(n) for a,b in combinations(range(1,n),2))
 assert C==icost(V,2,4)==69
 E=test_cyclic(V,s);assert E==Q(1803,280)>0
 print('Exact optimal 12-gon fixed-chart obstruction: normalized inner deficit',C,'expected outer excess minus deficit',E)
 print('Minimum deterministic representative excess among the 8 choices:',min(outer(V,r) for r in product(range(2),range(2,4),range(4,6))))
 # A projectively cyclic deterministic-median rule also fails for a genuine
 # globally optimal partition, although ordinary nonmedian choices work.
 V=[(Q(x),Q(y)) for x,y in [(3,-60),(2,-36),(7,-56),(5,-10),(4,0),(3,6),(6,24),(6,42),(4,56)]]
 n=len(V);W=V+[neg(v) for v in V];s=[0,3,7,n]
 C=min(icost(W[i:i+n],a,b) for i in range(n) for a,b in combinations(range(1,n),2))
 assert C==icost(V,3,7)==1008
 vals=[]
 for st,spl in [(0,s),(3,[0,4,6,n]),(7,[0,2,5,n])]:
  Z=W[st:st+n]
  A=tuple(map(sum,zip(*Z[:spl[1]])));B=tuple(map(sum,zip(*Z[spl[2]:])))
  u=tuple(x-y for x,y in zip(A,B));choices=[]
  for a,b in zip(spl,spl[1:]):
   ws=[det(u,v) for v in Z[a:b]];assert min(ws)>=0;M=sum(ws);assert M>0
   choices.append([i+a for i in range(len(ws)) if 2*sum(ws[:i+1])>=M and 2*sum(ws[:i])<=M])
  vals.append(min(outer(Z,r) for r in product(*choices)))
 assert vals==[Q(5136,5),Q(470799,440),Q(8117,8)] and min(vals)>C
 actual,r=min((outer(V,r),r) for r in product(range(3),range(3,7),range(7,9)))
 assert actual==Q(525191,900)<C
 print('Exact optimal 18-gon cyclic-divider median obstruction:',C,vals,'nonmedian excess',actual,'representatives',r)
 # Recheck the common-quantile coupling independently of the earlier
 # independent-choice expectation, over every interval of distinct choices.
 V=[(Q(x),Q(y)) for x,y in [(1,6),(3,21),(6,60),(1,12),(3,42),(6,102)]]
 endpoints=list(map(Q,[0,Q(1,4),Q(1,3),Q(6,7),1]))
 reps=[(0,2,4),(1,2,4),(1,2,5),(1,3,5)]
 vals=[outer(V,r) for r in reps]
 assert vals==[Q(625,4),Q(1131,7),Q(231,10),Q(551,10)]
 gap=sum((b-a)*v for a,b,v in zip(endpoints,endpoints[1:],vals))-69
 assert gap==Q(1959,560)
 print('Common-quantile example: exact mean excess minus deficit',gap)
