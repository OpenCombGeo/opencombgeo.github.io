#!/usr/bin/env python3
"""Check all rational comparisons used in the ambient-diameter transfer."""
from fractions import Fraction as Q

# Machin plus alternating-series inequalities.
a, q = Q(1, 5), Q(1, 239)
pi_lower = 16*(a - a**3/3 + a**5/5 - a**7/7) - 4*q
assert pi_lower > Q(157, 50)
x, b = Q(157, 350), Q(13, 20)
assert (1 - x**2/2 + x**4/24)/(x - x**3/6) < Q(25, 12)
assert 3*Q(26, 45)**2 > 1
assert Q(25, 12)*Q(26, 45) == Q(65, 54) < 1+b**2/2
u = b + b**3/(6*(1-b**2/20))
v = (1+b/4)/(1-b/4)
assert u < Q(7, 10) and v < Q(10, 7)
assert u*v < 1
assert 4*v**2*u < Q(40, 7) < 2*pi_lower
assert 4*b*v**2 < Q(260, 49) < 2*pi_lower
print("Exact diameter comparison, collar depths, and tube-area constants: verified")
