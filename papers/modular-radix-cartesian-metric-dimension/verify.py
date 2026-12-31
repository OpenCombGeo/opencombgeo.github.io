#!/usr/bin/env python3
"""Exact arithmetic witnesses and finite exclusions for modular radix bounds."""
from itertools import combinations

# The downset consists of empty, singles, and 13 pairs.
F = [()] + [(i,) for i in range(6)] + [
    p for p in combinations(range(6),2) if p not in {(1,4),(2,3)}
]
assert len(F)==20
a=(5,3,11,19,7,10)
assert sorted(sum(a[i] for i in S)%20 for S in F)==list(range(20))
print("20-vertex modular score: all residues", list(range(20)))

# Consecutive labels imply empty has value zero and all singleton
# scores are six distinct nonzero integers in an interval of length 20.
# Reflection reduces the possible intervals to starts -9,...,0.
# It suffices to check a stronger necessary condition: ALL 15 pair sums
# must cover the 13 labels remaining after removing zero and the singles.
count=0
for lo in range(-9,1):
    U=set(range(lo,lo+20))-{0}
    bad=0
    for A in combinations(sorted(U),6):
        count+=1
        remaining=U-set(A)
        pair_sums={x+y for x,y in combinations(A,2)}
        if remaining <= pair_sums:
            bad+=1
    assert bad==0
    print("interval start", lo, ": candidates with required pair-sum coverage", bad)
assert count==271320
print("20-vertex consecutive-score exclusion: checked",count,"unordered six-sets")

# J(7,2) modular radix 28.
A=(0,1,2,4,8,15,20)
assert len({(x+y)%28 for x,y in combinations(A,2)})==21
print("J(7,2) modular 28 witness PASS")

# An old JP interval score has the form pair sums, up to scale and offset.
# If its normalized span <=28, translate the ground labels to min zero.
# Then max ground label <=28; all six nonzero labels lie in [1,28].
count=0
for B in combinations(range(1,29),6):
    C=(0,)+B
    if C[-2]+C[-1]-C[1]>28:
        continue
    count+=1
    assert len({x+y for x,y in combinations(C,2)}) <21
B=(0,5,7,9,10,13,21)
p={x+y for x,y in combinations(B,2)}
assert len(p)==21 and max(p)-min(p)==29
print("J(7,2) minimum JP interval length 30: checked",count,"range-eligible lists")

# Corroboration of Graham--Sloane's OLD modular minimum, Table IV.
# Translate one underlying label to 0; distinct residues of all pair
# sums are invariant under a common translation.
mod_counts=[]
for R in range(21,29):
    nvalid=0
    for B in combinations(range(1,R),6):
        C=(0,)+B
        if len({(x+y)%R for x,y in combinations(C,2)})==21:
            nvalid+=1
    mod_counts.append(nvalid)
assert mod_counts==[0,0,0,0,0,0,0,126]
print("Graham--Sloane classical modulus corroboration:",mod_counts)
