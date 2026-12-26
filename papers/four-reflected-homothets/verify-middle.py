#!/usr/bin/env python3
"""Check exact Bernstein certificates for four negative homothets, without dependencies.
Usage: python3 verify-middle.py middle-witness.json. This checker rederives each angular corner inequality
in truncated-simplex barycentric coordinates. Every calculation that tests the theorem is integral."""
import json,sys,itertools,math,collections
from fractions import Fraction as F
E=range(3); pairs=list(itertools.permutations(E,2)); bits=list(itertools.product(range(2),repeat=3))
bi=list(itertools.product(range(4),repeat=3)); th=list(itertools.product(range(8),repeat=2))
bbindex={x:k for k,x in enumerate(itertools.combinations_with_replacement(range(4),3))}
ti={x:k for k,x in enumerate(itertools.product(range(3),repeat=3))}
bgrp=[bbindex[tuple(sorted(t))] for t in bi];tgrp=[ti[tuple(x+y for x,y in zip(bits[r],bits[q]))] for r,q in th]
bm=collections.Counter(bgrp);tm=collections.Counter(tgrp)
def frustum(A,C):
 def levels(t):return [(t,F(0),F(0)),(t/2,t/2,F(0)),(t/3,t/3,t/3)]
 l=levels(A);h=levels(C);return [[l[0],l[1],l[2],h[2]],[l[0],l[1],h[1],h[2]],[l[0],h[0],h[1],h[2]]]
def check(V,X,M):
 H=math.lcm(*(t.denominator for v in V for t in v));V=[[int(t*H) for t in v] for v in V]
 B=[[H-t for t in v] for v in V];S=[2*H-sum(v) for v in V]
 a,b=7999,10000;assert M%b==0;lam=a*M//b
 assert len(X)==4 and all(len(xx)==8 and all(len(v)==14 and all(type(t)==int for t in v) for v in xx) for xx in X)
 Q=[[[[0]*3 for i in E] for f in bits] for h in range(4)]
 for h in range(4):
  for f,t in enumerate(bits):
   for i in E:
    Q[h][f][i][i]=B[h][i];Q[h][f][i][(i+1)%3]=V[h][i]*t[i];Q[h][f][i][(i+2)%3]=V[h][i]*(1-t[i])
 for h in range(4):
  for f in range(8):
   w=X[h][f]
   for m,(i,j) in enumerate(pairs):
    assert M*V[h][j]<=H*w[8+m]<=M*B[h][i];assert w[8+m]+w[8+pairs.index((j,i))]>=M
 small=F(10);ncoef=0; ax=0
 for m,(i,j) in enumerate(pairs):
  k=3-i-j
  for site,outer in ((i,True),(i,False),(3,False)):
   U=[[] for h in range(4)]
   for h in range(4):
    for f in range(8):
     w=X[h][f];Y=[0,0,0]
     if outer:Y[i]=M*B[h][i];Y[j]=M*V[h][i]
     else:Y[i]=H*w[8+m];Y[j]=H*(M-w[8+m])
     t0,t1=w[2*site:2*site+2];t2=M+lam-t0-t1
     U[h].append(tuple(H*t-y for t,y in zip((t0,t1,t2),Y)))
     for t in E:
      assert 0<=U[h][f][t]<=lam*B[h][t]
      ax+=2
   for x,z in pairs:
    L=[[0 if outer and x==i and z==k else Q[h][f][x][z] for f in range(8)] for h in range(4)]
    P=[[0 if outer and x==k and z==i else Q[h][f][z][x] for f in range(8)] for h in range(4)]
    coeff=[[0]*27 for h in range(20)]
    for (r,h,c),bg in zip(bi,bgrp):
     row=coeff[bg]; ww=[(S[r]-H)*B[h][x]+H*P[h][f] for f in range(8)]
     sl=[S[r]*l for l in L[h]]; co=[lam*H*l for l in L[h]]
     for (f,g),tg in zip(th,tgrp):
      u=U[c][g];row[tg]+=ww[f]*u[z]-sl[f]*u[x]+co[f]*(B[c][x]-P[c][g])
    for r in range(20):
     for t in range(27):
      val=coeff[r][t];assert val>=0,(m,site,outer,x,z,r,t,val)
      small=min(small,F(val,H**3*M*bm[r]*tm[t]));ncoef+=1
 return ncoef,ax,small
if __name__=='__main__':
 D=json.load(open(sys.argv[1]));assert D['lambda']==[7999,10000]
 T=frustum(F(*D['Amin']),F(*D['Amax']));NN=0;SS=F(10)
 assert len(D['witnesses'])==len(T)==3
 for i in range(3):
  n,a,s=check(T[i],D['witnesses'][i],D['den']);NN+=n;SS=min(SS,s);print('tetrahedron',i,':',n,'nonnegative angular coefficients,',a,'axis tests, min',s)
 print('PASS:',NN,'angular coefficients. Overall exact angular slack >=',SS)
