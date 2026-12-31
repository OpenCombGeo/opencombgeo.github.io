#!/usr/bin/env python3
"""Exact finite checks of rank-cost inequalities and the schematic.
The all-parameter theorem is analytic, not computational."""
from itertools import permutations
from math import ceil

# Dynamic program: relax geometry to the necessary exclusive-point
# counts, dimension restrictions and unique big-block condition.
def min_cost(q,k,t):
    E=(q**k-q**t)//(q-1)
    d=k-t
    types=[]
    for a in range(1,k):
        for c in range(max(0,a-d),a):
            r=2*a-c
            if r<=k:
                types.append((a,(q**a-q**c)//(q-1),r-1))
    ans=None
    for A in range(1,k):
        allowed=[(a,e,cost) for a,e,cost in types if a<=min(A,k-A)]
        for a0,e0,c0 in types:
            if a0!=A or e0>E: continue
            dp={e0:c0}
            for e in range(e0,E+1):
                if e not in dp: continue
                for a,w,c in allowed:
                    if e+w<=E:
                        dp[e+w]=min(dp.get(e+w,10**18),dp[e]+c)
            if E in dp:
                ans=dp[E] if ans is None else min(ans,dp[E])
    return ans
# Limited finite sanity checks only. Larger parameter cases are
# established by the analytic inequalities in the manuscript.
cases=0
for q in (2,3,4):
    for k in range(2,8):
        for t in range(k):
            ans=min_cost(q,k,t)
            target=2*k-t
            if (q,k)==(2,2):
                assert ans==target-1
            else:
                assert ans is None or ans>=target,(q,k,t,ans,target)
            cases+=1

# Actual binary vectors in F_2^4 illustrating the conflict diagram.
xs=(1,2,3); ys=(4,8,12); zs=tuple(x^y for x,y in zip(xs,ys))
rows=tuple(tuple(v) for v in zip(xs,ys,zs))
assert len(set(sum(rows,())))==9
assert all(a^b^c==0 for a,b,c in rows)
assert all(a^b^c==0 for a,b,c in (xs,ys,zs))
assert tuple(a^b for a,b in zip(rows[0],rows[1]))==rows[2]
assert sum(1 for _ in permutations(rows[1]))==6
print(f"PASS: {cases} exact finite rank-cost relaxation checks and the binary conflict example.")
print("The general rank-cost and matching arguments are proved analytically in the manuscript.")
