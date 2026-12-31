#!/usr/bin/env python3
"""Finite diagnostics only; the general Helly theorems are analytical."""
from itertools import product, combinations
from fractions import Fraction

capacity = 0
for t in range(4, 10001):
    u = 3*t//2
    assert (u+1)//2 <= Fraction(5*t, 6)
    assert u >= Fraction(4*t, 3)
    capacity += 1
assert (3+1)//2 > Fraction(5*2, 6)  # t=2 uses disjoint stages
stages = 0
for h in range(2, 2001):
    t = 4
    budget = Fraction(2*h)
    while t < h:
        budget += Fraction(6*h, t)
        t = min(h, 3*t//2)
        stages += 1
    assert budget <= 8*h

grids = 0
for k in range(2, 6):
    for p in range(2, 5):
        points = list(product(range(p), repeat=k))
        fibers = [[{y for y in points if y[i] == a} for a in range(p)]
                  for i in range(k)]
        for row in fibers:
            assert all(row)
            for x,y in combinations(row, 2):
                assert not x & y
        for y in points:
            assert set.intersection(*(fibers[i][y[i]] for i in range(k))) == {y}
            grids += 1

words = 0
for p in range(2, 66):
    L = (p-1).bit_length()
    w = list(product(range(2),repeat=L))[:p]
    assert len(set(w)) == p
    for a,b in combinations(w,2):
        assert any(x != y for x,y in zip(a,b))
        words += 1

# Finite restrictions of the infinite star model.
stars = 0
for k in range(2,5):
    U = range(k+3)
    support = [frozenset(a) for j in range(k+1) for a in combinations(U,j)]
    pts = [frozenset(a) for a in combinations(U,k)]
    C = {A: frozenset(B for B in pts if A <= B) for A in support}
    assert len(set(C.values())) == len(C)
    for A,B in product(support, repeat=2):
        union = A | B
        assert C[A] & C[B] == (C[union] if len(union)<=k else frozenset())
        assert (C[A] <= C[B]) == (B <= A)
        stars += 1
print(f"capacity={capacity} stages={stages} grid_transversals={grids} binary_pairs={words} star_pairs={stars}")
print("PASS: finite diagnostic checks; no general theorem inferred by enumeration")
