"""Exact verifier for the finite arithmetic certificate in the paper.

Requires only the Python standard library. No data downloads or floating-point
geometry. The minimal-body existence and forced-region implications are proved
analytically in the text.
"""
from collections import defaultdict
from fractions import Fraction as F

def residue(p):
    x, y, z = p
    return (x + 35*y + 41*z) % 95

def add(p,q):
    return tuple(x+y for x,y in zip(p,q))

def sub(p,q):
    return tuple(x-y for x,y in zip(p,q))

def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))

rows = defaultdict(list)
classes = defaultdict(list)
for z in range(9):
    for y in range(9-z):
        lo = residue((0,y,z))
        hi = lo+8-y-z
        rows[z].append((lo,hi))
        for x in range(9-y-z):
            p = (x,y,z)
            assert residue(p) == (lo+x)%95
            classes[residue(p)].append(p)
expected = [
 [(0,8),(35,42),(70,76),(10,15),(45,49),(80,83),(20,22),(55,56),(90,90)],
 [(41,48),(76,82),(16,21),(51,55),(86,89),(26,28),(61,62),(1,1)],
 [(82,88),(22,27),(57,61),(92,95),(32,34),(67,68),(7,7)],
 [(28,33),(63,67),(3,6),(38,40),(73,74),(13,13)],
 [(69,73),(9,12),(44,46),(79,80),(19,19)],
 [(15,18),(50,52),(85,86),(25,25)],
 [(56,58),(91,92),(31,31)],
 [(2,3),(37,37)],
 [(43,43)],
]
assert [rows[z] for z in range(9)] == expected
assert set(classes) == set(range(95))
assert sum(map(len,classes.values())) == 165
a,b,c,d,e = (8,0,0),(0,1,0),(0,0,4),(0,8,0),(0,1,6)
for r,u in zip((8,35,69,90,91),(a,b,c,d,e)):
    assert classes[r] == [u]
D = [(1,1,1),(0,1,1),(1,0,1),(1,1,0)]
V = {add(u,v) for u in (a,b,c,d,e) for v in D}
p1,p2,p3,p4 = (0,3,2),(1,1,6),(2,8,0),(6,4,1)
assert all(residue(p)==92 for p in (p1,p2,p3,p4))
assert det(sub(p2,p1),sub(p3,p1),sub(p4,p1)) == -95
A,B,C,E = (9,1,1),(0,2,1),(1,0,5),(1,1,7)
assert det(sub(A,B),sub(C,B),sub(E,B)) == -70

def combination(target,vs,weights,strict=False):
    assert set(vs)<=V
    assert sum(weights)==1
    assert all(w>0 if strict else w>=0 for w in weights)
    assert tuple(sum(w*v[j] for v,w in zip(vs,weights)) for j in range(3))==target

combination(p1,[(0,2,1),(0,1,5),(0,9,1)],[F(4,7),F(1,4),F(5,28)])
combination(p3,[(9,1,0),(1,9,0)],[F(1,8),F(7,8)])
combination(p4,[(9,1,1),(1,9,1)],[F(5,8),F(3,8)])
combination(p2,[A,B,C,E],[F(1,70),F(8,70),F(8,70),F(53,70)],strict=True)
print("PASS: 45 residue intervals, all 95 residues, five unique representatives; unimodular and positive interior certificates.")
