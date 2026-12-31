"""Exact rational grid coefficient for positive heterogeneous rays.
Usage: python3 cycle_rate.py M a1 a2 ... (ratios given as positive rationals).
Karp maximum cycle mean on origin-reachable states; all such states are
strongly connected via zero-weight resets and all positive cycles are reachable.
"""
from functools import lru_cache
from fractions import Fraction
from itertools import product
import sys

@lru_cache(None)
def maximum_mean(L):
    r=len(L);states=[(0,)*r]; index={states[0]:0};edges=[]
    for u in states:
        for c in range(r):
            for t in range(1+min(L[i]-u[i] for i in range(r) if i!=c)):
                v=tuple(0 if i==c else u[i]+t for i in range(r))
                if v not in index:
                    index[v]=len(states);states.append(v)
                edges.append((index[u],index[v],t))
    N=len(states)
    assert N<=r*(max(L)+1)**(r-1)
    dp=[[0]+[None]*(N-1)]
    for _ in range(N):
        row=[None]*N
        for i,j,w in edges:
            if dp[-1][i] is None:continue
            val=dp[-1][i]+w
            if row[j] is None or val>row[j]:row[j]=val
        dp.append(row)
    result=max(min(Fraction(dp[N][j]-dp[k][j],N-k)
                   for k in range(N) if dp[k][j] is not None)
               for j in range(N) if dp[N][j] is not None)
    return result

def grid(M,a):
    a=tuple(map(Fraction,a));r=len(a)
    assert M>=1 and r>=2 and min(a)>0
    best=Fraction(-1);winner=None
    for L in product(range(M+1),repeat=r):
        if not M<=sum(L)<=M+r:continue
        value=maximum_mean(L)/sum(x*y for x,y in zip(L,a))
        if value>best:best=value;winner=L
    k=r*max(a)/min(a)**2+1/min(a)
    return best,best+k/M,winner

def self_test():
    for M in range(1,7):
        for a,lo in [((1,1),Fraction(1,2)),((1,3),Fraction(1,2)),
                     ((2,5),Fraction(1,4)),((1,1,1),Fraction(1,6)),
                     ((1,2,3),Fraction(1,9)),((1,1,2),Fraction(1,6)),
                     ((1,2,10),Fraction(1,9))]:
            b,u,L=grid(M,a)
            assert b==lo,(M,a,b,lo,L)
            assert b<=u
    L=(14,1,1)
    assert maximum_mean(L)>=Fraction(14,15)
    assert Fraction(14,15*214)>Fraction(1,303)
    print('PASS: grid values for 42 small tests; exact disparate-ray feasible cycle')

if __name__=='__main__':
    if len(sys.argv)==2 and sys.argv[1]=='--self-test':self_test()
    else:
        M=int(sys.argv[1]);a=tuple(map(Fraction,sys.argv[2:]))
        lo,hi,L=grid(M,a)
        print('V lower:',lo,'V upper:',hi,'maximizing grid caps:',L)
        if lo>0:print('Leading f/T interval:',1/hi,1/lo)
