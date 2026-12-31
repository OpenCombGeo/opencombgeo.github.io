#!/usr/bin/env python3
"""Exact atom counts for q=4 categorical slices, with no numerical tolerance."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import comb

TYPES = ((0,0,0,0),(1,-1,0,0),(0,0,1,-1),(1,0,-1,0),(-1,0,1,0))

def check(L, expected):
    rows = [w for w in product(range(4), repeat=L)
            if sum(a < 2 for a in w) == L//2]
    assert len(rows) == comb(L,L//2)*2**L
    maxima = [0]*(L+1)
    profiles = 0
    for types in combinations_with_replacement(range(5), L):
        profiles += 1
        hist = Counter(sum(TYPES[t][a] for t,a in zip(types,w)) for w in rows)
        k = sum(t != 0 for t in types)
        maxima[k] = max(maxima[k], max(hist.values()))
    assert profiles == comb(L+4,4)
    assert maxima == expected, (L,maxima)
    print(f"L={L}, rows={len(rows)}, compositions={profiles}, maxima={maxima}")
    return len(rows), maxima

r4,m4 = check(4,[96,48,48,36,54])
r6,m6 = check(6,[1280,640,576,448,432,400,588])
assert 2*max(m4[2:]) > r4
assert 2*max(m6[2:]) < r6
assert 13**6-4**6 == 4822713
print("PASS: strict multiple-active gap for L=6, J=4822713 by the equivalence classification in the paper.")
