"""Exact replay of the old CEG18 bases and their spectral matrix transfer.

No graph search, numerical eigenvalue calculations, or external dependencies.
The coordinates are the original Eqs. (1)-(9) of Cabello et al. (1996).
The paper proves the bound analytically; this is a redundant exact data check.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations

BASES = [
    [(0,0,0,1),(0,0,1,0),(1,1,0,0),(1,-1,0,0)],
    [(0,0,0,1),(0,1,0,0),(1,0,1,0),(1,0,-1,0)],
    [(1,-1,1,-1),(1,-1,-1,1),(1,1,0,0),(0,0,1,1)],
    [(1,-1,1,-1),(1,1,1,1),(1,0,-1,0),(0,1,0,-1)],
    [(0,0,1,0),(0,1,0,0),(1,0,0,1),(1,0,0,-1)],
    [(1,-1,-1,1),(1,1,1,1),(1,0,0,-1),(0,1,-1,0)],
    [(1,1,-1,1),(1,1,1,-1),(1,-1,0,0),(0,0,1,1)],
    [(1,1,-1,1),(-1,1,1,1),(1,0,1,0),(0,1,0,-1)],
    [(1,1,1,-1),(-1,1,1,1),(1,0,0,1),(0,1,-1,0)],
]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def canonical(ray):
    sign=1 if next(v for v in ray if v)>0 else -1
    return tuple(sign*v for v in ray)

def rotation_rows(q):
    w,x,y,z=q
    d=dot(q,q)
    return tuple(tuple(Fraction(v,d) for v in row) for row in [
        (d-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)),
        (2*(x*y+z*w), d-2*(x*x+z*z), 2*(y*z-x*w)),
    ])

def saturated(A,B):
    M=[[dot(a,b)+(i==j) for j,b in enumerate(B)] for i,a in enumerate(A)]
    return M[0][0]*M[1][1]==M[0][1]*M[1][0]

assert len(BASES)==9
assert all(len(B)==4 and all(dot(q,q)>0 for q in B) for B in BASES)
assert all(dot(q,p)==0 for B in BASES for q,p in combinations(B,2))
rays=Counter(canonical(q) for B in BASES for q in B)
assert len(rays)==18 and set(rays.values())=={2}
matrices={q:rotation_rows(q) for q in rays}
assert len(set(matrices.values()))==18
assert all(dot(a,a)==dot(b,b)==1 and dot(a,b)==0 for a,b in matrices.values())
pairs=list(combinations(rays,2))
assert len(pairs)==153
assert all(saturated(matrices[a],matrices[b])==(dot(a,b)==0) for a,b in pairs)
print("PASS: 9 orthogonal bases, 18 projective rays each occurring twice.")
print("PASS: 18 distinct rational coisometries; 153 exact determinant equivalences.")
print("Each strict diameter subset meets at most one ray per base, hence at most 4 rays.")
