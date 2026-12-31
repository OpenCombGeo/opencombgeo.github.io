#!/usr/bin/env python3
"""Finite diagnostics of the common-anchor counting, not a proof by enumeration."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod

cases = [
    (5, (1,), 2), (6, (2,), 2), (6, (1, 1), 2),
    (7, (2, 1), 2), (7, (1, 2), 1), (8, (2, 2), 2)
]
perm_count = 0
assignment_count = 0
for n, aa, q in cases:
    s = sum(aa)
    R = s + q
    B = factorial(R) // (factorial(q)*prod(factorial(x) for x in aa))
    M = (n-s)//q
    counters = [Counter() for _ in range(M)]
    successful = 0
    unions = set()
    for perm in permutations(range(n)):
        perm_count += 1
        anchors = []
        off = 0
        for a in aa:
            anchors.append(tuple(sorted(perm[off:off+a])))
            off += a
        for i in range(M):
            F = tuple(sorted(perm[s+i*q:s+(i+1)*q]))
            S = tuple(sorted(x for part in anchors for x in part) + list(F))
            S = tuple(sorted(S))
            counters[i][(S, tuple(anchors), F)] += 1
            if sum(S) % 2 == 0:
                unions.add(S)
                k = 0
                expected = []
                for a in aa:
                    expected.append(S[k:k+a])
                    k += a
                if tuple(expected) == tuple(anchors) and F == S[k:]:
                    successful += 1
    expected_count = factorial(n)//(comb(n,R)*B)
    for count in counters:
        assert len(count) == comb(n,R)*B
        assert set(count.values()) == {expected_count}
        assignment_count += len(count)
    alpha = Fraction(len(unions),comb(n,R))
    assert Fraction(successful,factorial(n)) == M*alpha/B

formula_count = 0
for a in range(1,8):
    for R in range(a+1,20):
        q = R-a
        B = comb(R,a)
        for m in range(1,31):
            N = a+q*(B*(m-1)+1)
            assert N >= R and Fraction((N-a)//q,B)>m-1
            for alpha in (Fraction(1,7),Fraction(2,3),Fraction(1)):
                M = (B*(m-1)//alpha)+1
                N = a+q*M
                assert Fraction(M)*alpha/B > m-1
                assert Fraction(M-1)*alpha/B <= m-1
                formula_count += 1
print(f"templates={len(cases)} permutations={perm_count} assignments={assignment_count} thresholds={formula_count}")
print("PASS: exact finite diagnostics of averaging and rounding only")