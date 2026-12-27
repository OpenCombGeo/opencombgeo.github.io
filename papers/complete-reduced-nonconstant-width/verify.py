"""Exact verifier for the finite arithmetic in Theorem 4.

No packages beyond the Python standard library. Run without -O.
The proof of the general width-ratio theorem is analytical.
"""
from fractions import Fraction as Q
from itertools import combinations
from functools import reduce
from math import gcd

P = [(2,0,0),(-2,0,2),(-2,2,-2),(-1,1,-2),(-2,1,2),(1,2,-1)]
FACETS = [
    ((-2,-2,-1),(1,2,3),-5,2),
    ((-1,-7,-2),(0,1,3),-13,-2),
    ((-1,0,0),(1,2,4),-2,2),
    ((-1,12,3),(2,4,5),-2,20),
    ((1,0,2),(0,1,4),-6,2),
    ((1,1,-3),(2,3,5),-8,6),
    ((3,-1,-5),(0,3,5),-17,6),
    ((5,6,7),(0,4,5),-13,10),
]
DATA = [
    (2,3,(3,3,4),(6,2,-8,-8,5,5),Q(8,31),Q(30,31)),
    (0,5,(-2,-1,0),(-4,4,2,1,3,-4),Q(4,23),Q(22,23)),
    (0,5,(-4,-3,-2),(-8,4,6,5,1,-8),Q(4,23),Q(22,23)),
    (1,4,(1,0,-3),(2,-8,4,5,-8,4),Q(14,37),Q(36,37)),
    (2,3,(1,1,2),(2,2,-4,-4,3,1),Q(8,31),Q(30,31)),
    (1,4,(2,0,-3),(4,-10,2,4,-10,5),Q(14,37),Q(36,37)),
]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def values(a): return tuple(dot(a,x) for x in P)
def gauge(v): return max(Q(abs(dot(a,v)),hi-lo) for a,_,lo,hi in FACETS)

assert dot(cross(sub(P[1],P[0]),sub(P[2],P[0])),sub(P[4],P[0])) != 0
found=set()
for i,j,k in combinations(range(6),3):
    a=cross(sub(P[j],P[i]),sub(P[k],P[i]))
    if not any(a): continue
    g=reduce(gcd,a);a=tuple(x//g for x in a)
    v=values(a)
    if v[i]==min(v):
        a=neg(a);v=values(a)
    if v[i]!=max(v): continue
    face=tuple(i for i,x in enumerate(v) if x==max(v))
    found.add((a,face,min(v),max(v)))
assert found == set(FACETS)
print('All 20 supporting-triple tests: 8 exact facets.')

for i,(a,b,u,dots,t,m) in enumerate(DATA):
    assert values(u)==dots
    assert tuple(j for j,x in enumerate(dots) if x==max(dots))==(i,)
    assert tuple(j for j,x in enumerate(dots) if x==min(dots))==(a,b)
    y=tuple((1-t)*x+t*z for x,z in zip(P[a],P[b]))
    v=sub(P[i],y)
    assert 0<=t<=1 and gauge(v)==m
    scaled=tuple(Q(37,36)*x for x in v)
    assert gauge(scaled)<=1
    print('vertex',i,'witness gauge',m)
assert max(row[-1] for row in DATA)==Q(36,37)

# Lower bound using x_5: every other vertex lies on an opposite inherited slab,
# and all nonincident edges except 04,14,24 do too.
def opposite_slab(face,row):
    a,_,lo,hi=FACETS[row-1]
    d=values(a)
    return (d[5]==lo and all(d[j]==hi for j in face)) or (d[5]==hi and all(d[j]==lo for j in face))
for j,row in enumerate([2,1,1,1,7]):
    assert opposite_slab((j,),row)
edges={e for _,F,_,_ in FACETS for e in combinations(F,2)}
assert {e for e in edges if 5 not in e}=={(0,1),(0,3),(0,4),(1,2),(1,3),(1,4),(2,3),(2,4)}
for e,row in [((0,1),2),((0,3),2),((1,2),1),((1,3),1),((2,3),1)]:
    assert opposite_slab(e,row)
# Every normal of each of these edges is a nonnegative combination of
# its two incident facet normals. A single competitor defeats x_5 at both.
for edge,rows,competitor in [((0,4),(5,8),2),((2,4),(3,4),0)]:
    actual=tuple(i+1 for i,(_,F,_,_) in enumerate(FACETS) if set(edge)<=set(F))
    assert actual==rows
    for row in rows:
        a=FACETS[row-1][0]
        assert dot(a,P[competitor])<dot(a,P[5])

# Affine functions along the remaining edge 14.
v0=sub(P[5],P[1])
dv=sub(P[1],P[4])
for row,intercept,slope in [(6,Q(1),-Q(1,14)),(7,Q(22,23),Q(1,23))]:
    a,_,lo,hi=FACETS[row-1]
    assert Q(dot(a,v0),hi-lo)==intercept
    assert Q(dot(a,dv),hi-lo)==slope
t=Q(14,37)
assert 1-t/14==(22+t)/23==Q(36,37)
assert 0<=t<=1
print('Lower witness x_5: all other eligible faces excluded; min max = 36/37.')
print('PASS: exact m(K)=36/37 and width/diameter interval [36/37,1].')
