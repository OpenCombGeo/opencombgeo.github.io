#!/usr/bin/env python3
"""Exact arithmetic illustrations of the analytic formulas, not a proof substitute."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb

def kappa(n):
    return Q(comb(n-1,(n-1)//2), 2**(n-1))

def cycle(n):
    return Q(n-1,(n+1)//2)

def hub(n):
    return 2-kappa(n)

def signs(n):
    return product((-1,1), repeat=n)

# Formula and both parity examples.
assert [hub(n) for n in range(1,6)] == [1,Q(3,2),Q(3,2),Q(13,8),Q(13,8)]
assert [cycle(n) for n in range(3,7)] == [1,Q(3,2),Q(4,3),Q(5,3)]
for n in range(1,13):
    assert Q(sum(abs(sum(e)) for e in signs(n)), n*2**n) == kappa(n)
for n in range(3,21):
    a=Q(1,n-1)
    assert a*(n-1)==1
    assert min(a*k*(n-k)/min(k,n-k) for k in range(1,n))==1/cycle(n)
# Weighted median coarea on short examples.
for w in [(1,2,4),(1,3,2,5),(2,2,1,1)]:
    for x in product(range(-1,2),repeat=len(w)):
        direct=min(sum(wi*abs(xi-t) for wi,xi in zip(w,x)) for t in x)
        p=sorted(range(len(w)),key=lambda i:x[i])
        coarea=sum((x[p[k+1]]-x[p[k]])*
                   min(sum(w[i] for i in p[:k+1]),sum(w[i] for i in p[k+1:]))
                   for k in range(len(w)-1))
        assert direct==coarea

# Explicit hub map: all small integer test charges and its sharp lower witnesses.
for n in range(1,6):
    a=1/hub(n)
    signlist=list(signs(n))
    def N(x,z):
        return (1-a)*sum(abs(t) for t in x)+a*Q(sum(abs(z+sum(ei*xi for ei,xi in zip(e,x))) for e in signlist),2**n)
    for x in product((-1,0,1),repeat=n):
        for z in range(-2,3):
            q=max(sum(abs(t) for t in x),abs(z))
            val=N(x,z)
            assert a*q<=val<=q
    assert N([0]*n,1)==a
    assert N([1]*n,0)==a*n
    assert N([1]+[0]*(n-1),1)==1

# Group-constant orbit formula: probability via integer counts versus direct cuts.
for m,n in [(1,2),(2,3),(3,3)]:
    for r in range(m+1):
        for s in range(n+1):
            # group masses need not be balanced here: identity is pointwise algebraic.
            vals=(Q(2,3),Q(1,5),Q(4,7),Q(3,8))
            P,A,B,C=(v if count else Q(0) for v,count in zip(vals,(r,m-r,s,n-s)))
            x=[P/r]*r if r else []
            x+=([-A/(m-r)]*(m-r) if m-r else [])
            y=[B/s]*s if s else []
            y+=([-C/(n-s)]*(n-s) if n-s else [])
            for i in range(m+1):
                for j in range(n+1):
                    direct=sum(abs(sum(x[k] for k in I)+sum(y[k] for k in J))
                               for I in combinations(range(m),i)
                               for J in combinations(range(n),j))/Q(comb(m,i)*comb(n,j))
                    weighted=Q(0)
                    for ip in range(r+1):
                        im=i-ip
                        if not 0<=im<=m-r: continue
                        for jp in range(s+1):
                            jm=j-jp
                            if not 0<=jm<=n-s: continue
                            z=(Q(ip,r)*P if r else 0)-(Q(im,m-r)*A if m-r else 0)+(Q(jp,s)*B if s else 0)-(Q(jm,n-s)*C if n-s else 0)
                            weighted+=abs(z)*Q(comb(r,ip)*comb(m-r,im)*comb(s,jp)*comb(n-s,jm),comb(m,i)*comb(n,j))
                    assert direct==weighted
print("PASS: exact parity formulas, uniform cycle capacities, weighted median coarea, explicit hub norm and sharp witnesses, hypergeometric orbit formula.")
