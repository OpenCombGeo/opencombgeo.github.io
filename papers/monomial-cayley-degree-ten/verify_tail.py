#!/usr/bin/env python3
"""Exact verification of the full finite tail of the degree-ten theorem.
Standard library only. Complete proof of the bounding step is in proof note.
"""
ROWS = [
    (-4,-10,5,131,[47,80,47,44,44],False),
    (-4,2,10,3,[1,2,2,2,1],True),
    (-1,-6,7,433,[274,258,258,274,260,148,260],False),
    (-1,-2,5,61,[28,24,28,21,21],False),
    (0,-5,7,139,[54,83,83,54,48,47,48],False),
    (0,-4,16,449,[209,221,269,180,228,240,285,285],True),
    (0,-3,5,3,[2,1,1,1,1],False),
    (1,-5,16,17,[6,9,8,7,11,11,10,6],True),
    (1,-3,16,353,[195,133,133,195,186,131,222,167],True),
    (3,-8,10,71,[42,45,24,47,26],True),
    (3,0,5,3,[2,1,1,1,1],False),
    (8,7,10,101,[45,65,40,65,45],True),
]

def norm(A,B):
    return A*A-A*B-B*B

def signed_norms(c,v):
    return norm(7-v-2*c,c-2*v+2),norm(5-v+2*c,-c-2*v+2)

survivors = set()
for c in range(-12,13):
    for v in range(-25,26):
        if (1-4*c)**2-8*v*v not in (1,-7):
            continue
        P,Q = signed_norms(c,v)
        if max(abs(P),abs(Q)) <= 468:
            survivors.add((c,v-4))

assert len(ROWS) == len(survivors) == 12
assert set((c,b) for c,b,*_ in ROWS) == survivors
# Expand x^5 F(x+x^-1) directly in a coefficient dictionary, independently
# of the closed formula in the note; compare all 11 coefficients.
from math import comb
shifts=0
for c,b,m,q,seq,half in ROWS:
    # y(y²-4)(2y²+cy+b)+1 =
    # 2y^5 + cy^4 +(b-8)y^3 - 4cy² - 4by + 1
    F={5:2,4:c,3:b-8,2:-4*c,1:-4*b,0:1}
    expanded=[0]*11
    for degree,value in F.items():
        for j in range(degree+1):
            expanded[5+degree-2*j] += value*comb(degree,j)
    a=[2,c,b+2,0,-b-4,1-2*c,-b-4,0,b+2,c,2]
    assert expanded == a, (c,b,expanded,a)
    if half:
        seq=seq+[q-k for k in seq]
    assert len(seq) == m
    assert all(q<=3*k<=2*q for k in seq)
    for j in range(m):
        assert sum(a[k]*seq[(j+k)%m] for k in range(11)) % q == 0, (c,b,j)
        shifts+=1
    print(c,b,m,q,min(seq),max(seq),'PASS')
print(len(survivors),'complete survivor pairs;',shifts,'cyclic equations: PASS')
