#!/usr/bin/env python3
"""Exhaustive exact finite certificate, Python 3 standard library only."""
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run without -O: assertions check this certificate.")

N = 18
V = frozenset(range(N))
S = frozenset([1, 2, 4, 5, 6, 12, 13, 14, 16, 17])
CS = frozenset(s for s in S if (s + 1) % N in S)
assert S == frozenset(-s % N for s in S)
assert CS == frozenset([1, 4, 5, 12, 13, 16])

def independent(a):
    return all((x-y) % N not in S for x,y in combinations(a,2))

def shift(a,h):
    return frozenset((x+h) % N for x in a)

triples = sorted([frozenset(a) for a in combinations(V,3) if independent(a)],key=lambda a:tuple(sorted(a)))
assert len(triples) == 36
assert not any(independent(a) for a in combinations(V,4))
A = frozenset([0,3,10])
B = frozenset([0,3,11])
assert set(triples) == {shift(a,h) for a in (A,B) for h in V}
assert len({shift(A,h) for h in V}) == len({shift(B,h) for h in V}) == 18

# Exact size-seven covering search, sufficient to rule out all covers by at
# most seven translates: extend a smaller translation set to size seven.
# We may translate the entire covering to contain the zero shift. All max
# independent triples are translates of A or B. Smaller independent sets
# cover at most 14 points by seven translates. No probabilistic search.
tests=0
for a in (A,B):
    for others in combinations(range(1,N),6):
        T=(0,)+others
        U=frozenset.union(*(shift(a,h) for h in T))
        assert U != V
        tests += 1
assert tests == 24752
assert frozenset.union(*(shift(A,h) for h in range(8))) == V

# Generate every unordered partition into six independent triples:
# at every step the next triple contains the least uncovered residue.
partitions=[]
def partition(rem,P):
    if not rem:
        assert len(P)==6
        partitions.append(tuple(P))
        return
    j=min(rem)
    for a in triples:
        if j in a and a<=rem:
            partition(rem-a,P+[a])
partition(V,[])
assert len(partitions)==24
assert len({frozenset(p) for p in partitions})==24

explicit=tuple(map(frozenset,[(0,3,10),(1,4,11),(2,9,12),(5,8,15),(6,13,16),(7,14,17)]))
assert explicit in partitions

def compatible(a,b):
    # a at smaller fractional coordinate, b at the larger
    return all((y-x)%N not in CS for x in a for y in b)

followers={a:tuple(b for b in triples if compatible(a,b)) for a in triples}
count=0
# For each partition P, enumerate all ordered compatible partitions Q.
# Every labeling of P is obtained by a common color permutation, so this
# covers arbitrary labeled partitions, not only the normalized ones.
for p in partitions:
    out=[]
    def follow(rem,q):
        if not rem:
            assert len(q)==6
            out.append(tuple(q))
            return
        for b in followers[p[len(q)]]:
            if b<=rem:
                follow(rem-b,q+[b])
    follow(V,[])
    assert set(out)=={p,tuple(shift(a,-1) for a in p)}
    assert len(out)==2
    count+=len(out)
assert count==48
print("independent triples: 36; independent four-sets: 0")
print("seven-translate covers tested (two representatives, zero shift): 24752; none")
print("six-triple partitions: 24; compatible ordered followers total: 48")
print("each follower is identical or shifted by -1; an eight-translate cover exists")
print("PASS")
