#!/usr/bin/env python3
"""Check the small prime-choice table in the exact M(r) supplement."""
from math import isqrt
def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))
groups = [
    (5,[6]),
    (7,[8,9,10]),
    (11,[12]),
    (13,[14,15,16]),
    (17,[18]),
    (19,[20,21,22]),
    (23,[24,25,26,27,28]),
    (29,[30]),
    (31,[32,33,34]),
]
seen = set()
for p,rr in groups:
    assert prime(p)
    for r in rr:
        assert r not in seen and not prime(r)
        delta = r-1-p
        assert p < r and delta >= 0 and p > 3*delta
        seen.add(r)
        print(r,p,delta)
assert seen == {r for r in range(5,35) if not prime(r)}
assert prime(2) and prime(3) and prime(5) and prime(7)
assert 3*(35-1) > 4*25  # for all r>=35, x=3(r-1)/4>25
print("PASS: all",len(seen),"composite values 5<=r<35")
