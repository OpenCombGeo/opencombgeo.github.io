#!/usr/bin/env python3
"""Exact finite check of the cyclic restricted-Radon counterexample."""
from itertools import combinations
from collections import Counter
A = tuple(range(7))
E = tuple(combinations(A, 2))
T = tuple(combinations(A, 3))
base = (((0,1),(2,3)), ((0,1),(2,4)), ((0,2),(1,5)),
        ((0,4),(1,3)), ((0,3),(1,5)))
def shift(e,k):
    return tuple(sorted((x+k)%7 for x in e))
B = sorted({tuple(sorted((shift(e,k),shift(f,k))))
            for e,f in base for k in A})
assert len(B)==35
assert Counter(tuple(sorted(e+f)) for e,f in B)==Counter(combinations(A,4))
for g in E:
    degree = Counter(x for e,f in B for g1,g2 in ((e,f),(f,e))
                     if g1==g for x in g2)
    assert max(degree.values(),default=0)<=2
assert len(E)==21 and len(T)==35
points = [('a',a) for a in A]+[('c',e) for e in E]+[('b',(e,f)) for e,f in B]
gen_index={g:i for i,g in enumerate(E+T)}
N=[]
for tp,val in points:
    if tp=='a':
        nbr=[e for e in E if val in e]+[f for f in T if val in f]
    elif tp=='c':
        nbr=[val]+list(T)
    else:
        e,f=val
        nbr=[e,f]+[g for g in T if set(g)&(set(e)|set(f))]
    N.append(sum(1<<gen_index[x] for x in nbr))
assert len(N)==len(set(N))==63
def hull(indices):
    common=(1<<len(gen_index))-1
    for i in indices: common &= N[i]
    return sum(1<<j for j in range(len(N)) if N[j]&common==common)
H={(i,j):hull([i,j]) for i,j in combinations(range(len(N)),2)}
balanced_count=0
for a,b,c,d in combinations(range(len(N)),4):
    assert H[a,b]&H[c,d] or H[a,c]&H[b,d] or H[a,d]&H[b,c],(a,b,c,d)
    balanced_count+=1
# A triple with no prescribed two-point Radon partition proves R>=4.
assert not any(hull([x])&hull([y for y in (0,1,2) if y!=x]) for x in (0,1,2))
# Enumerate unordered three-part partitions of the original seven points.
partition_count=0
for a in range(1,1<<7):
    if not a&1: continue
    rem=((1<<7)-1)^a
    b=rem
    while b:
        c=rem^b
        if c and b<c:
            parts=[[i for i in A if m>>i&1] for m in (a,b,c)]
            assert not (hull(parts[0])&hull(parts[1])&hull(parts[2])),parts
            partition_count+=1
        b=(b-1)&rem
assert balanced_count==595665 and partition_count==301
# Old CHJL model with all 3 pairings per four-subset: explicit balanced failure.
old=[(g,tuple(sorted(f))) for g in E for f in E if g<f and not set(g)&set(f)]
assert len(old)==105
old_N=[]
old_points=[('a',a) for a in A]+[('c',e) for e in E]+[('b',b) for b in old]
for tp,val in old_points:
    if tp=='a': nbr=[e for e in E if val in e]+[f for f in T if val in f]
    elif tp=='c': nbr=[val]+list(T)
    else:
        e,f=val
        nbr=[e,f]+[g for g in T if set(g)&(set(e)|set(f))]
    old_N.append(sum(1<<gen_index[x] for x in nbr))
def old_hull(indices):
    g=(1<<len(gen_index))-1
    for i in indices:g &= old_N[i]
    return sum(1<<j for j in range(len(old_N)) if old_N[j]&g==g)
u,v,w=[old_points.index(('b',((0,1),(2,x)))) for x in (3,4,5)]
assert not (old_hull([2,u])&old_hull([v,w]) or old_hull([2,v])&old_hull([u,w]) or old_hull([2,w])&old_hull([u,v]))
print("old_CHJL_balanced_failure=PASS")
print("cyclic_pairings=35 points=63 generators=56")
print(f"balanced_quadruples={balanced_count} unpartitionable_3_partitions={partition_count}")
print("PASS: R=4; ordinary and prescribed-size r_3>=8")
