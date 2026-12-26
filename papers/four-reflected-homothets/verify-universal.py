#!/usr/bin/env python3
"""Verify four moving translations, four boundary switches and two triple intersections.
Usage: python3 verify-universal.py universal-witness.json. Standard library only, exact integers."""
import json,sys,itertools,math,collections
from fractions import Fraction as F
E=range(3); pairs=list(itertools.permutations(E,2)); bits=list(itertools.product(range(2),repeat=3))
bi=list(itertools.product(range(4),repeat=3)); th=list(itertools.product(range(4),repeat=2))
bbindex={x:k for k,x in enumerate(itertools.combinations_with_replacement(range(4),3))}
ti={x:k for k,x in enumerate(itertools.combinations_with_replacement(range(4),2))}
bgrp=[bbindex[tuple(sorted(t))] for t in bi];tgrp=[ti[tuple(sorted(pair))] for pair in th]
bm=collections.Counter(bgrp);tm=collections.Counter(tgrp)
def frustum(A,C):
 def levels(t):return [(t,F(0),F(0)),(t/2,t/2,F(0)),(t/3,t/3,t/3)]
 l=levels(A);h=levels(C);return [[l[0],l[1],l[2],h[2]],[l[0],l[1],h[1],h[2]],[l[0],h[0],h[1],h[2]]]
def ctet(perm):
 t=[F(0)]*3;v=[tuple(t)]
 for i in perm:t[i]=F(1);v.append(tuple(t))
 return v
def split(V,i,j):
 assert type(i)==type(j)==int and 0<=i<j<=3
 w=tuple((a+b)/2 for a,b in zip(V[i],V[j]));L=list(V);R=list(V);L[i]=w;R[j]=w;return L,R
edges=[(2,0,(2,0)),(2,1,(2,1)),(0,1,(0,3)),(1,0,(1,3))]
queries=[('outer',i,j,-1,i) for i,j in pairs]+[('switch',i,j,m,site) for m,(i,j,sites) in enumerate(edges) for site in sites]+[('junction',i,-1,-1,site) for i in [0,1] for site in (2,i,3)]
def check(V,T,X,M):
 H=math.lcm(*(t.denominator for v in V for t in v),*((v[i]*q[i]).denominator for v in V for q in T for i in E));V=[[int(t*H) for t in v] for v in V]
 B=[[H-t for t in v] for v in V];S=[2*H-sum(v) for v in V]
 a,b=numerator,denominator;assert M%b==0;lam=a*M//b
 assert len(X)==4 and all(len(xx)==4 and all(len(v)==16 and all(type(t)==int for t in v) for v in xx) for xx in X)
 Q=[[[[0]*3 for i in E] for f in range(4)] for h in range(4)]
 for h in range(4):
  for f,t in enumerate(T):
   for i in E:
    Q[h][f][i][i]=B[h][i];Q[h][f][i][(i+1)%3]=int(V[h][i]*t[i]);Q[h][f][i][(i+2)%3]=V[h][i]-Q[h][f][i][(i+1)%3]
 for h in range(4):
  for f in range(4):
   w=X[h][f]
   for m,(i,j,sites) in enumerate(edges):
    assert M*V[h][j]<=H*w[8+m]<=M*B[h][i]
   assert w[10]+w[11]>=M
 small=F(10);ncoef=ax=0
 for typ,i,j,m,site in queries:
  k=3-i-j;outer=typ=='outer';U=[[] for h in range(4)]
  for h in range(4):
   for f in range(4):
    w=X[h][f];Y=[0,0,0]
    if outer:Y[i]=M*B[h][i];Y[j]=M*V[h][i]
    elif typ=='switch':Y[i]=H*w[8+m];Y[j]=H*(M-w[8+m])
    else:
     jq=w[12+2*i:14+2*i];Y=[H*jq[0],H*jq[1],H*(M-sum(jq))]
    t0,t1=w[2*site:2*site+2];t2=M+lam-t0-t1
    U[h].append(tuple(H*t-y for t,y in zip((t0,t1,t2),Y)))
    for c in E:
     assert 0<=U[h][f][c]<=lam*B[h][c],('axis',typ,i,j,m,site,h,f,c)
     ax+=2
  for x,z in pairs:
   L=[[0 if outer and x==i and z==k else Q[h][f][x][z] for f in range(4)] for h in range(4)]
   P=[[0 if outer and x==k and z==i else Q[h][f][z][x] for f in range(4)] for h in range(4)]
   coeff=[[0]*10 for h in range(20)]
   for (r,h,c),bg in zip(bi,bgrp):
    row=coeff[bg];ww=[(S[r]-H)*B[h][x]+H*P[h][f] for f in range(4)]
    sl=[S[r]*l for l in L[h]];co=[lam*H*l for l in L[h]]
    for (f,g),tg in zip(th,tgrp):
     u=U[c][g];row[tg]+=ww[f]*u[z]-sl[f]*u[x]+co[f]*(B[c][x]-P[c][g])
   for r in range(20):
    for t in range(10):
     val=coeff[r][t];assert val>=0,(typ,i,j,m,site,x,z,r,t,val)
     small=min(small,F(val,H**3*M*bm[r]*tm[t]));ncoef+=1
 return ncoef,ax,small
if __name__=='__main__':
 D=json.load(open(sys.argv[1]));assert not D['bad'] and D['Amin']==[3,5] and D['Amax']==[77,100]
 assert D['lambda']==[7,8] and D['den']==10**6; numerator,denominator=D['lambda']
 roots=frustum(F(*D['Amin']),F(*D['Amax']));L=D['witnesses'];Z=D['branches'];seen=set();internal=set()
 stack=[(str(j)+str(u),b,ctet(pm)) for j,b in enumerate(roots) for u,pm in enumerate(itertools.permutations(E))]
 NN=AA=0;SS=F(10)
 while stack:
  p,V,T=stack.pop()
  if p in L:
   r,X=L[p];assert r==0;n,a,s=check(V,T,X,D['den']);NN+=n;AA+=a;SS=min(SS,s);seen.add(p);print('leaf',p,n,a,s,flush=True)
  else:
   mode,i,j=Z[p];assert mode in ('b','t');internal.add(p)
   for r,c in enumerate(split(V if mode=='b' else T,i,j)):stack.append((p+mode+str(r),c if mode=='b' else V,c if mode=='t' else T))
 assert set(L)==seen and set(Z)==internal and seen.isdisjoint(internal)
 print('PASS',len(seen),'leaves',NN,'angular coefficients',AA,'axis tests, smallest angular coefficient',SS)
