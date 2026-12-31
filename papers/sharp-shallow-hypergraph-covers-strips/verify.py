"""Finite arithmetic and grid sanity checks; not verification of the asymptotic proof."""
from fractions import Fraction
from math import ceil, floor

# Elementary strict margins in the Taylor exponents, using e < 11/4.
e_upper = Fraction(11, 4)
assert 24 + 7 * (1 - e_upper) > 7
assert 24 - 7 * (e_upper - 1) - Fraction(1, 2) > 5
# The bound e<11/4 follows from sum through k=4 and a geometric tail:
import math
bound = sum((Fraction(1, math.factorial(k)) for k in range(5)), Fraction(0))
bound += Fraction(1, math.factorial(5)) * Fraction(6,5)
assert bound < e_upper

# Exact combinatorial grid sandwich for representative finite n,m,s.
# Any legal spacing s<m is allowed here, not just logarithmic spacings.
cases = 0
for n in range(2, 45):
    for m in range(2, n+1):
        for s in range(1, m):
            starts = range(0,n,s)
            short = [(g,g+m-s) for g in starts if g+m-s<=n]
            long = [(g,min(n,g+m+s)) for g in starts if min(n,g+m+s)-g>=m]
            for a in range(n-m+1):
                assert any(a<=l and u<=a+m for l,u in short)
                assert any(l<=a and a+m<=u for l,u in long)
                cases += 1
            q = 2*((m+s+s-1)//s+1)
            assert all(sum(l<=p<u for l,u in short+long)<=q for p in range(n))
print(f"PASS: strict exponent margins and {cases} grid windows")
print("Sanity checks only; mathematical asymptotics follow from the paper.")
