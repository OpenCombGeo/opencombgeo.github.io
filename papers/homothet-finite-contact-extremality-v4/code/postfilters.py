"""Useful separator and charged pentagon-pair refinements."""
from integer_sieve import *
def sp(n,m):return [m]*(n//m)+[n%m]
from itertools import combinations, permutations
def fittest(m,L,V,p,Q,z,k,w):
 n=len(m)
 axes=list(range(n));pairs=list(combinations(axes,2))
 def struc(t,g):
  if not t:yield []
  for a in range(min(t,g),0,-1):
   for r in struc(t-a,a):
    yield [a]+r

 for R in product(*(struc(v,a//2) for v,a in zip(V,m))):
  cap=[sum(x*y for x,y in zip(R[i],R[j])) for i,j in pairs]
  if sum(cap)<Q:continue
  C=[[h for h,a in enumerate(l) for _ in range(a)]+[-1]*(L[i]-V[i]) for i,l in enumerate(R)]
  sites=[(i,x,y) for i in axes for x,y in combinations(range(L[i]),2) if C[i][x]!=C[i][y] or C[i][x]<0]
  if 2*len(sites)<p+z:continue
  def cost(i,j,used):
   A=R[i];B=R[j]
   if len(A)<len(B):return cost(j,i,used)
   return max(sum(A[a]*B[b]-sum(C[i][x]==a and C[j][y]==b and (i,x,j,y) in used for x in range(V[i]) for y in range(V[j])) for b,a in enumerate(pp)) for pp in permutations(range(len(A)),len(B)))
  def rec(left,idx,used,bs):
   if not left:
    if k==p:
     if sum(len(x)==1 for x in bs.values())<z:return False
     for i in axes:
      SI=[s for s,x in bs.items() if s[0]==i and len(x)==1]
      if len(SI)<max(zmin(m[i],L[i]),2*L[i]-m[i]):return False
    return True
   for u in range(idx,len(sites)):
    s=sites[u];i,x,y=s
    if len(bs.get(s,()))==2:continue
    for j in axes:
     if j==i:continue
     for a in range(L[j]):
      if (i,x,j,a) in used or (i,y,j,a) in used:continue
      U=used|{(i,x,j,a),(i,y,j,a),(j,a,i,x),(j,a,i,y)}
      if sum(cost(i0,j0,U) for i0,j0 in pairs)<Q:continue
      if rec(left-1,u,U,{**bs,s:bs.get(s,())+((j,a),)}):return True
   return False
  if rec(p,0,set(),{}):return True
 return False
def pentagon_rows(d):
 for _,D,k,r,m,L,w in rows(0,d):
  n=len(m)
  if n<3 or tuple(sorted(zip(m,L)))!=tuple(zip(m,L)):continue
  p=max(0,2*r-k);Q=d*d//4+1-r
  if p and max(L)==1:continue
  M=[i//2 for i in m]
  z=sum(zmin(a,x) for a,x in zip(m,L))
  if k-p<=2:z=max(z,sum(max(0,2*x-a) for a,x in zip(m,L))-(k-p)//2)
  pairs=[(i,j) for i in range(n) for j in range(i)]
  for V in product(*(range(x+1) for x in L)):
   C=sum(sum(a*b for a,b in zip(sp(V[i],M[i]),sp(V[j],M[j]))) for i,j in pairs)
   if C<Q:continue
   if 2*sum(V)-sum(m)+2*z>2*w+k-2*p:continue
   zu=sum(zmin(a,x) for a,x in zip(m,V))
   if sum(max(0,2*x-a) for a,x in zip(m,V))+z+zu>2*w+k-2*p:continue
   if p>2*sum(x*(x-1)//2 for x in L)-z:continue
   if p and not fittest(m,L,V,p,Q,z,k,w):continue
   yield D,k,r,m,L,w,z,V
